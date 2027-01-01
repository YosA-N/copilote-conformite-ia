"""Local-only FastAPI web server for the compliance copilot (optional dependency: pip install -e .[web]).

The server adds no legal rule: it delegates every question to compliance_copilot.copilot.make_copilot(settings).ask()
and formats the result via compliance_copilot.web. It keeps no history, never exposes API keys to the browser, refuses
non-localhost Host/Origin headers, and sets strict security headers (including a self-only Content-Security-Policy).
"""

from __future__ import annotations

import dataclasses
import hashlib
import logging
import os
import re
import threading
import time
from pathlib import Path

import anyio
from dotenv import dotenv_values, find_dotenv
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from compliance_copilot import config, copilot, health, index, web
from compliance_copilot.embeddings import EmbeddingError
from compliance_copilot.index import IndexNotReadyError
from compliance_copilot.llm import provider_name
from compliance_copilot.privacy import PersonalDataError
from compliance_copilot.rag import DISCLAIMER
from compliance_copilot.rerank import resolve_search
from compliance_copilot.sources import SOURCES

LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
LOCAL_HOST_HEADER = re.compile(r"(localhost|127\.0\.0\.1|\[::1\])(:\d{1,5})?")
MODES = {"remote": "openai", "local": "ollama"}
UNEXPECTED = "Une erreur inattendue s'est produite. Le détail est affiché dans la fenêtre où vous avez lancé la page."
# The last exam of each mode, 28 questions asked 3 times: exam 3 for the remote mode, exam 2 for the local one (other questions).
# tests/test_app.py compares these figures with the reviews of eval/reviews/.
RELIABILITY_NOTE = (
    "Pas sans vérifier l'article. Sur 28 questions d'examen, le mode en ligne donnait en moyenne 12 réponses justes, "
    "10 incomplètes et 3 dangereuses. Le mode sur cet ordinateur, à l'examen d'avant : 6 justes et 6 dangereuses."
)
REMOTE_CAUTION = (  # one mode only: shown under the question and with every answer
    "À son dernier examen relu, 12 réponses sur 28 étaient justes, 10 incomplètes et 3 dangereuses, en moyenne : "
    "lisez l'article avant d'agir."
)
LOCAL_CAUTION = (
    "À son dernier examen relu, 6 réponses sur 28 étaient justes et 6 dangereuses, en moyenne : ne vous servez pas de ce mode "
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
    """True when an HTTP Host header is exactly localhost, 127.0.0.1 or [::1], with an optional port."""
    return LOCAL_HOST_HEADER.fullmatch(host.strip().lower()) is not None


def is_same_origin(origin: str, host: str) -> bool:
    """True when an Origin header is the address of this page: another program of this computer (another port) is refused."""
    return origin.strip().lower() == f"http://{host.strip().lower()}"


def ensure_local_bind(host: str) -> str:
    """Refuse to bind the server to a network-visible address."""
    cleaned = host.strip().lower()
    if cleaned not in LOCAL_HOSTS:
        raise ValueError(
            f"Adresse « {host} » refusée par sécurité : la page web ne doit être visible que sur cet ordinateur "
            f"(utilisez 127.0.0.1 ou localhost)."
        )
    return cleaned


class _EnvFile:
    """Follows .env while the page runs: a key added or corrected there is used by the next question, without a restart.

    As with load_dotenv(), a variable already set in the terminal always wins, and PYTHON_DOTENV_DISABLED turns the file off."""

    def __init__(self) -> None:
        self._terminal = frozenset(os.environ)
        self._from_file: set[str] = set()

    def refresh(self) -> None:
        if os.getenv("PYTHON_DOTENV_DISABLED", "").casefold() in {"1", "true", "t", "yes", "y"}:
            return
        values = {name: value for name, value in dotenv_values(find_dotenv()).items()
                  if value is not None and name not in self._terminal}
        for name in self._from_file - values.keys():
            os.environ.pop(name, None)
        os.environ.update(values)
        self._from_file = set(values)


class _RuntimeCache:
    """The prepared copilot of each mode, and the last check of Ollama."""

    OLLAMA_TTL, OLLAMA_DOWN_TTL = 30.0, 2.0  # seconds; short after a failure, so that starting Ollama is seen at once

    def __init__(self) -> None:
        self._lock, self._ollama_lock = threading.Lock(), threading.Lock()
        self._copilots: dict[str, tuple[tuple, copilot.Copilot]] = {}
        self._ollama: dict[str, tuple[float, health.OllamaCheck]] = {}
        self.asking = threading.Lock()  # one question at a time: the models share their counters, the memory and the GPU

    def get_copilot(self, settings: config.Settings) -> copilot.Copilot:
        """One copilot per mode, made again when a setting or the key changes (only a fingerprint of the key is kept here)."""
        key = os.getenv(settings.llm_api_key_env, "") if settings.remote else ""
        identity = (settings, hashlib.sha256(key.encode("utf-8")).hexdigest())
        with self._lock:
            kept = self._copilots.get(settings.llm_backend)
            if kept is None or kept[0] != identity:
                kept = self._copilots[settings.llm_backend] = (identity, copilot.make_copilot(settings))
            return kept[1]

    def check_ollama(self, base_url: str) -> health.OllamaCheck:
        with self._ollama_lock:
            cached = self._ollama.get(base_url)
            if cached and time.monotonic() - cached[0] < (self.OLLAMA_TTL if cached[1].ok else self.OLLAMA_DOWN_TTL):
                return cached[1]
            check = health.check_ollama(base_url)
            self._ollama[base_url] = (time.monotonic(), check)
            return check

    def clear(self) -> None:
        with self._lock, self._ollama_lock:
            self._copilots.clear()
            self._ollama.clear()


def _resolve_mode_settings(mode: str) -> tuple[config.Settings, str]:
    backend = MODES.get(mode)
    if backend is None:
        raise HTTPException(status_code=400, detail="Mode inconnu : choisissez « remote » ou « local ».")
    return resolve_search(dataclasses.replace(config.load_settings(), llm_backend=backend))


def missing_models(settings: config.Settings, installed: list[str]) -> list[str]:
    """The models this mode needs from Ollama and that are not there (« bge-m3 » is listed as « bge-m3:latest »)."""
    needed = [settings.embedding_model] + ([] if settings.remote else [settings.llm_model])
    return [name for name in needed if name not in installed and f"{name}:latest" not in installed]


def local_label(settings: config.Settings) -> str:
    """The name of the local mode: never « Sur cet ordinateur » when Ollama runs on another one."""
    return f"Avec Ollama, sur {copilot.ollama_host(settings)}" if settings.ollama_elsewhere else web.LOCAL_LABEL


def _status_items(settings: config.Settings, notice: str, ollama: health.OllamaCheck, manifest: dict | None) -> list[dict]:
    where = f" sur {copilot.ollama_host(settings)}" if settings.ollama_elsewhere else ""
    items = [
        {
            "ok": ollama.ok,
            "label": f"Ollama est lancé{where}" if ollama.ok else f"Ollama est arrêté{where} : lancez l'application",
        },
        {
            "ok": manifest is not None,
            "label": (
                f"Textes de loi prêts ({manifest['chunk_count']} passages)"
                if manifest is not None
                else "Textes de loi absents : lancez scripts/build_index.py"
            ),
        },
    ]
    if ollama.ok:
        items += [{"ok": False, "label": f"Modèle {name} absent : lancez « ollama pull {name} »"}
                  for name in missing_models(settings, ollama.models)]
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
    6 searches on 01/01/2027 for the ranking, eval/runs/answers_v9a_remote.jsonl for the rest of the remote mode,
    eval/answers_v8_local*.md for the local one)."""
    provider = provider_name(settings.llm_api_base_url)
    here = "sur cet ordinateur"
    ollama = f"avec Ollama sur {copilot.ollama_host(settings)}" if settings.ollama_elsewhere else here
    search_place = f"{here} et {ollama}" if settings.ollama_elsewhere else here  # Ollama reads the question, the rest is done here
    online = f"chez {provider}" if settings.remote else ollama
    steps = []
    if settings.search_rewrite:
        steps.append({"title": "Repérage des termes juridiques", "usual": f"environ 1 s, {online}", "seconds": 1,
                      "detail": "Le modèle propose des mots du RGPD et de l'AI Act proches de votre question."})
    if settings.search_rerank:
        steps.append({"title": "Recherche et classement des textes", "usual": f"15 à 25 s, {search_place}", "seconds": 20,
                      "detail": "Votre question est comparée à tous les passages, puis les 20 plus proches sont classés."})
    else:
        steps.append({"title": "Recherche dans les textes", "usual": f"environ 3 s, {search_place}", "seconds": 3,
                      "detail": "Votre question est comparée à tous les passages."})
    steps.append({"title": "Recopie des phrases exactes, puis rédaction",
                  "usual": f"environ 2 s, {online}" if settings.remote else f"30 s à 1 min 30, {online}",
                  "seconds": 2 if settings.remote else 35,
                  "detail": "Le modèle recopie d'abord les phrases utiles de la loi, puis rédige à partir d'elles."})
    judged = settings.answer_judge != "off"
    steps.append({"title": "Contrôle de la réponse",
                  "usual": ("environ 1 s, " if settings.remote or not judged else "environ 5 s, ") + here
                  + (f" et {online}" if judged and online != here else ""),
                  "seconds": 1 if settings.remote or not judged else 5,
                  "detail": "Le code cherche chaque phrase recopiée dans le texte officiel"
                  + (" ; le modèle dit si elle répond à la question." if judged else ".")})
    return steps


def usual_wait(settings: config.Settings) -> str:
    """The usual time of a question: the sum of the steps shown while waiting, rounded up to 5 s."""
    total = -(-sum(step["seconds"] for step in wait_steps(settings)) // 5) * 5
    minutes, seconds = divmod(total, 60)
    text = f"{total} secondes" if not minutes else f"{minutes} min {seconds:02d}" if seconds else f"{minutes} minute{'s' if minutes > 1 else ''}"
    if not settings.remote:
        return f"Comptez environ {text}, parfois bien plus"
    return f"Comptez environ {text}" + (", un peu plus la première fois" if settings.search_rerank else "")  # the reranker loads: 8 s


def regulations() -> list[dict]:
    """The texts of the corpus, as the home page names them."""
    return [
        {"name": source.name, "detail": f"{source.reference[0].upper()}{source.reference[1:]}, {source.expected_articles} articles"
         + (f" et {source.expected_annexes} annexes" if source.expected_annexes else "")
         + f", version du {web.french_date(source.version_date)}"}
        for source in SOURCES
    ]


def create_app() -> FastAPI:
    """Build the local-only FastAPI application."""
    app = FastAPI(title="Copilote de conformité", docs_url=None, redoc_url=None, openapi_url=None)
    cache, env_file = _RuntimeCache(), _EnvFile()
    app.state.cache = cache

    def mode_settings(mode: str) -> tuple[config.Settings, str]:
        env_file.refresh()
        return _resolve_mode_settings(mode)

    @app.exception_handler(RequestValidationError)
    async def unreadable_request(request: Request, error: RequestValidationError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"kind": "error", "title": "Demande illisible",
                                                      "message": "La page a envoyé une demande incomplète : rechargez-la, puis réessayez."})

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
            if origin is not None and not is_same_origin(origin, host):
                return JSONResponse(
                    status_code=403,
                    content={"kind": "error", "title": "Requête bloquée par sécurité",
                             "message": "Les requêtes venues d'un autre site sont refusées."},
                )
            sec_fetch_site = request.headers.get("sec-fetch-site", "").lower()
            if sec_fetch_site and sec_fetch_site not in ("same-origin", "none"):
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
                         "message": "Choisissez le mode en ligne ou « Sur cet ordinateur »."},
            )
        try:
            settings, notice = mode_settings(mode)
            ollama = await anyio.to_thread.run_sync(cache.check_ollama, settings.ollama_base_url)
            manifest = index.read_manifest(config.INDEX_DIR)
            states = _status_items(settings, notice, ollama, manifest)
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

        remote_label = web.remote_label(provider_name(settings.llm_api_base_url))
        return JSONResponse({
            "kind": "status",
            "mode": mode,
            "mode_label": remote_label if settings.remote else local_label(settings),
            "remote_label": remote_label,
            "local_label": local_label(settings),
            "remote": settings.remote,
            "ollama_elsewhere": settings.ollama_elsewhere,
            "search_place": f"avec Ollama, sur {copilot.ollama_host(settings)}" if settings.ollama_elsewhere else "sur votre ordinateur",
            "notice": web.page_message(copilot.remote_notice(settings)) if settings.remote or settings.ollama_elsewhere else LOCAL_NOTICE,
            "usual_wait": usual_wait(settings),
            "steps": wait_steps(settings),
            "reliability": RELIABILITY_NOTE,
            "caution": REMOTE_CAUTION if settings.remote else LOCAL_CAUTION,
            "disclaimer": DISCLAIMER,
            "examples": list(web.EXAMPLES),
            "regulations": regulations(),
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
                         "message": "Choisissez le mode en ligne ou « Sur cet ordinateur »."},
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
            settings, _ = mode_settings(body.mode)
        except ValueError as error:
            return JSONResponse({
                "kind": "error",
                "title": "Réglage à corriger dans le fichier .env",
                "message": str(error),
            })

        def _answer() -> dict:
            try:
                answer = cache.get_copilot(settings).ask(question)
                return web.answer_payload(answer, copilot.signature(settings), REMOTE_CAUTION if settings.remote else LOCAL_CAUTION)
            except PersonalDataError as refusal:
                return {
                    "kind": "personal_data_refusal",
                    "title": "Question non envoyée",
                    "message": web.page_message(refusal, local_label(settings)),
                }
            except copilot.COPILOT_ERRORS as error:
                message = web.page_message(error, local_label(settings))
                return {
                    "kind": "error",
                    "title": web.error_title(message),
                    "message": message,
                    # Ollama and the texts are needed by both modes: the other one would stop on the same error.
                    "offer_local": settings.remote and not isinstance(error, (IndexNotReadyError, EmbeddingError)),
                }
            except Exception:  # noqa: BLE001 - never expose traceback or secrets on the page
                log.exception("unexpected error while answering")
                return {
                    "kind": "error",
                    "title": web.error_title(UNEXPECTED),
                    "message": UNEXPECTED,
                }

        def _run() -> tuple[int, dict]:
            if not cache.asking.acquire(blocking=False):
                return 409, {
                    "kind": "error",
                    "title": "Une question est déjà en cours",
                    "message": "Le copilote répond à une question à la fois. Attendez la réponse dans l'autre onglet, puis reposez la vôtre.",
                }
            try:
                return 200, _answer()
            finally:
                cache.asking.release()

        status, payload = await anyio.to_thread.run_sync(_run)
        return JSONResponse(payload, status_code=status)

    return app
