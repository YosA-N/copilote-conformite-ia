"""Local-only FastAPI web server for the compliance copilot (optional dependency: pip install -e .[web]).

The server adds no legal rule: it delegates every question to compliance_copilot.copilot.make_copilot(settings).ask()
and formats the result via compliance_copilot.web. It keeps no history, never exposes API keys to the browser, refuses
non-localhost Host/Origin headers, and sets strict security headers (including a self-only Content-Security-Policy).
"""

from __future__ import annotations

import dataclasses
import logging
import os
import threading
import time
from pathlib import Path
from urllib.parse import urlsplit

import anyio
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from compliance_copilot import config, copilot, health, index, web
from compliance_copilot.llm import provider_name
from compliance_copilot.privacy import PersonalDataError
from compliance_copilot.rag import DISCLAIMER
from compliance_copilot.rerank import resolve_search

LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
MODES = {"remote": "openai", "local": "ollama"}
UNEXPECTED = "Une erreur inattendue s'est produite. Le détail est affiché dans la fenêtre où vous avez lancé la page."
RELIABILITY_NOTE = (
    "Pas sans vérifier l'article. À notre dernier examen relu (28 questions, posées 3 fois), le mode en ligne donnait "
    "en moyenne 13 réponses justes et 1 dangereuse ; le mode sur cet ordinateur, 6 justes et 6 dangereuses."
)
REMOTE_CAUTION = (  # same exam as RELIABILITY_NOTE, one mode only: shown under the question and with every answer
    "À notre dernier examen relu, 13 réponses sur 28 étaient justes et 1 dangereuse, en moyenne : lisez l'article avant d'agir."
)
LOCAL_CAUTION = (
    "À notre dernier examen relu, 6 réponses sur 28 étaient justes et 6 dangereuses, en moyenne : ne vous servez pas de ce mode "
    "pour décider."
)
LOCAL_NOTICE = "Rien ne sort de votre ordinateur. Ce petit modèle se trompe souvent : ne vous en servez pas pour décider."
STATIC_DIR = Path(__file__).resolve().parent / "static"

CSP_HEADER = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "img-src 'self' data:; "
    "connect-src 'self'; "
    "font-src 'self'; "
    "frame-ancestors 'none'; "
    "base-uri 'none'; "
    "form-action 'self'"
)

log = logging.getLogger("compliance_copilot.server")


class AskRequest(BaseModel):
    question: str = ""
    mode: str = "remote"


def is_local_host_header(host: str) -> bool:
    """True when an HTTP Host header names localhost, 127.0.0.1 or [::1] (with an optional port)."""
    raw = host.strip().lower()
    if not raw:
        return False
    try:
        parsed = urlsplit(f"http://{raw}")
    except ValueError:
        return False
    return parsed.hostname in LOCAL_HOSTS and parsed.username is None and parsed.path == ""


def is_local_origin(origin: str) -> bool:
    """True when an Origin header comes from http://localhost or http://127.0.0.1 (or [::1])."""
    try:
        parsed = urlsplit(origin.strip())
    except ValueError:
        return False
    return parsed.scheme == "http" and parsed.hostname in LOCAL_HOSTS and parsed.username is None


def ensure_local_bind(host: str) -> str:
    """Refuse to bind the server to a network-visible address."""
    cleaned = host.strip().lower()
    if cleaned not in LOCAL_HOSTS:
        raise ValueError(
            f"Adresse « {host} » refusée par sécurité : la page web ne doit être visible que sur cet ordinateur "
            f"(utilisez 127.0.0.1 ou localhost)."
        )
    return cleaned


class _RuntimeCache:
    """Keeps prepared Copilot instances per settings and briefly caches Ollama's readiness check."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._copilots: dict[config.Settings, copilot.Copilot] = {}
        self._ollama_cache: dict[str, tuple[float, bool]] = {}

    def get_copilot(self, settings: config.Settings) -> copilot.Copilot:
        with self._lock:
            instance = self._copilots.get(settings)
            if instance is None:
                instance = copilot.make_copilot(settings)
                self._copilots[settings] = instance
            return instance

    def ollama_ready(self, base_url: str, ttl: float = 30.0) -> bool:
        now = time.monotonic()
        cached = self._ollama_cache.get(base_url)
        if cached and now - cached[0] < ttl:
            return cached[1]
        ok = health.check_ollama(base_url).ok
        self._ollama_cache[base_url] = (now, ok)
        return ok

    def clear(self) -> None:
        with self._lock:
            self._copilots.clear()
            self._ollama_cache.clear()


def _resolve_mode_settings(mode: str) -> tuple[config.Settings, str]:
    backend = MODES.get(mode)
    if backend is None:
        raise HTTPException(status_code=400, detail="Mode inconnu : choisissez « remote » ou « local ».")
    return resolve_search(dataclasses.replace(config.load_settings(), llm_backend=backend))


def _status_items(settings: config.Settings, notice: str, ollama_ok: bool) -> list[dict]:
    manifest = index.read_manifest(config.INDEX_DIR)
    items = [
        {
            "ok": ollama_ok,
            "label": "Ollama est lancé" if ollama_ok else "Ollama est arrêté : lancez l'application",
        },
        {
            "ok": manifest is not None,
            "label": (
                f"Textes de loi prêts ({manifest['chunk_count']} passages)"
                if manifest is not None
                else "Textes de loi absents : lancez scripts\\build_index.py"
            ),
        },
    ]
    if settings.remote:
        env_name = settings.llm_api_key_env  # never read or send the value, only its presence
        has_key = bool(os.getenv(env_name, "").strip())
        items.append({
            "ok": has_key,
            "label": "Clé de l'API trouvée" if has_key else f"Clé de l'API absente : ajoutez {env_name} dans .env",
        })
    if notice:
        items.append({
            "ok": False,
            "label": "Recherche moins précise : installez le reranker (pip install -e .[rerank])",
        })
    return items


def wait_steps(settings: config.Settings) -> list[dict]:
    """What the copilot really does with these settings, with the usual time of each step (measured on the author's computer:
    eval/runs/answers_v9a_remote.jsonl for the remote mode, eval/answers_v8_local*.md for the local one)."""
    provider = provider_name(settings.llm_api_base_url)
    online = f"chez {provider}" if settings.remote else "sur cet ordinateur"
    steps = []
    if settings.search_rewrite:
        steps.append({"title": "Repérage des termes juridiques", "usual": f"environ 1 s, {online}", "seconds": 1,
                      "detail": "Le modèle propose des mots du RGPD et de l'AI Act proches de votre question."})
    if settings.search_rerank:
        steps.append({"title": "Recherche et classement des textes", "usual": "30 à 40 s, sur cet ordinateur", "seconds": 35,
                      "detail": "Votre question est comparée à tous les passages, puis les 20 plus proches sont classés."})
    else:
        steps.append({"title": "Recherche dans les textes", "usual": "environ 3 s, sur cet ordinateur", "seconds": 3,
                      "detail": "Votre question est comparée à tous les passages."})
    steps.append({"title": "Recopie des phrases exactes, puis rédaction",
                  "usual": f"environ 2 s, {online}" if settings.remote else "30 s à 1 min 30, sur cet ordinateur",
                  "seconds": 2 if settings.remote else 35,
                  "detail": "Le modèle recopie d'abord les phrases utiles de la loi, puis rédige à partir d'elles."})
    judged = settings.answer_judge != "off"
    steps.append({"title": "Contrôle de la réponse",
                  "usual": ("environ 1 s, " if settings.remote or not judged else "environ 5 s, ") + "sur cet ordinateur"
                  + (f" et {online}" if settings.remote and judged else ""),
                  "seconds": 1 if settings.remote or not judged else 5,
                  "detail": "Le code cherche chaque phrase recopiée dans le texte officiel"
                  + (" ; le modèle dit si elle répond à la question." if judged else ".")})
    return steps


def create_app() -> FastAPI:
    """Build the local-only FastAPI application."""
    app = FastAPI(title="Copilote de conformité", docs_url=None, redoc_url=None, openapi_url=None)
    cache = _RuntimeCache()
    app.state.cache = cache

    @app.middleware("http")
    async def security_guard(request: Request, call_next):
        host = request.headers.get("host", "")
        if not is_local_host_header(host):
            return JSONResponse(
                status_code=403,
                content={"kind": "error", "title": "Accès refusé par sécurité",
                         "message": "Cette page n'accepte que les requêtes locales (localhost ou 127.0.0.1)."},
            )
        if request.method in ("POST", "PUT", "PATCH", "DELETE"):
            origin = request.headers.get("origin")
            if origin is not None and not is_local_origin(origin):
                return JSONResponse(
                    status_code=403,
                    content={"kind": "error", "title": "Requête bloquée par sécurité",
                             "message": "Les requêtes venues d'un autre site sont refusées."},
                )
            sec_fetch_site = request.headers.get("sec-fetch-site", "").lower()
            if sec_fetch_site and sec_fetch_site not in ("same-origin", "same-site", "none"):
                return JSONResponse(
                    status_code=403,
                    content={"kind": "error", "title": "Requête bloquée par sécurité",
                             "message": "Les requêtes venues d'un autre site sont refusées."},
                )

        response = await call_next(request)
        response.headers["Content-Security-Policy"] = CSP_HEADER
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        if request.url.path.startswith("/api/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    @app.get("/", include_in_schema=False)
    def home() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html", media_type="text/html; charset=utf-8")

    @app.get("/api/status")
    async def api_status(mode: str = Query("remote")) -> JSONResponse:
        if mode not in MODES:
            return JSONResponse(
                status_code=400,
                content={"kind": "error", "title": "Mode inconnu",
                         "message": "Choisissez le mode « En ligne, chez Groq » ou « Sur cet ordinateur »."},
            )
        try:
            settings, notice = _resolve_mode_settings(mode)
            ollama_ok = await anyio.to_thread.run_sync(cache.ollama_ready, settings.ollama_base_url)
            states = _status_items(settings, notice, ollama_ok)
        except ValueError as error:
            return JSONResponse(
                status_code=200,
                content={
                    "kind": "config_error",
                    "title": "Réglage à corriger dans le fichier .env",
                    "message": str(error),
                    "disclaimer": DISCLAIMER,
                },
            )
        except Exception:  # noqa: BLE001
            log.exception("unexpected error while reading status")
            return JSONResponse(
                status_code=500,
                content={"kind": "error", "title": web.error_title(UNEXPECTED), "message": UNEXPECTED},
            )

        manifest = index.read_manifest(config.INDEX_DIR)
        return JSONResponse({
            "kind": "status",
            "mode": mode,
            "mode_label": web.REMOTE_LABEL if settings.remote else web.LOCAL_LABEL,
            "remote_label": web.REMOTE_LABEL,
            "local_label": web.LOCAL_LABEL,
            "remote": settings.remote,
            "notice": web.page_message(copilot.remote_notice(settings)) if settings.remote else LOCAL_NOTICE,
            "usual_wait": "Comptez environ 45 secondes" if settings.remote else "Comptez environ 40 secondes, parfois plus d'une minute",
            "steps": wait_steps(settings),
            "reliability": RELIABILITY_NOTE,
            "caution": REMOTE_CAUTION if settings.remote else LOCAL_CAUTION,
            "disclaimer": DISCLAIMER,
            "examples": list(web.EXAMPLES),
            "max_question_chars": web.MAX_QUESTION_CHARS,
            "chunk_count": manifest["chunk_count"] if manifest else 0,
            "states": states,
        })

    @app.post("/api/ask")
    async def api_ask(body: AskRequest) -> JSONResponse:
        if body.mode not in MODES:
            return JSONResponse(
                status_code=400,
                content={"kind": "error", "title": "Mode inconnu",
                         "message": "Choisissez le mode « En ligne, chez Groq » ou « Sur cet ordinateur »."},
            )
        question = body.question.strip()
        if not question:
            return JSONResponse({
                "kind": "error",
                "title": "Écrivez d'abord une question",
                "message": "Écrivez d'abord une question.",
            })
        if len(question) > web.MAX_QUESTION_CHARS:
            return JSONResponse({
                "kind": "error",
                "title": "Question trop longue",
                "message": f"Votre question dépasse {web.MAX_QUESTION_CHARS} caractères : raccourcissez-la avant de l'envoyer.",
            })

        try:
            settings, _ = _resolve_mode_settings(body.mode)
        except ValueError as error:
            return JSONResponse({
                "kind": "error",
                "title": "Réglage à corriger dans le fichier .env",
                "message": str(error),
            })

        def _run() -> dict:
            try:
                answer = cache.get_copilot(settings).ask(question)
                return web.answer_payload(answer, copilot.signature(settings), REMOTE_CAUTION if settings.remote else LOCAL_CAUTION)
            except PersonalDataError as refusal:
                return {
                    "kind": "personal_data_refusal",
                    "title": "Question non envoyée",
                    "message": web.page_message(refusal),
                }
            except copilot.COPILOT_ERRORS as error:
                message = web.page_message(error)
                return {
                    "kind": "error",
                    "title": web.error_title(message),
                    "message": message,
                }
            except Exception:  # noqa: BLE001 - never expose traceback or secrets on the page
                log.exception("unexpected error while answering")
                return {
                    "kind": "error",
                    "title": web.error_title(UNEXPECTED),
                    "message": UNEXPECTED,
                }

        payload = await anyio.to_thread.run_sync(_run)
        return JSONResponse(payload)

    return app
