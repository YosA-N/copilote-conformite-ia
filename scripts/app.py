"""The web page of the copilot, for this computer only (Streamlit, optional dependency).

Usage, from the root of the repository:
    .venv\\Scripts\\python -m pip install -e .[web]
    .venv\\Scripts\\python -m streamlit run scripts\\app.py

The page adds no rule: it asks the same copilot as scripts/ask.py (compliance_copilot.copilot) and lays out what it
returns (compliance_copilot.web). It keeps no history: a question and its answer live in the memory of the page and
disappear when it is closed. The API key stays in .env: the page only says whether it is there.
"""

import dataclasses
import logging
import os
from pathlib import Path

import streamlit as st
from streamlit.delta_generator import DeltaGenerator

from compliance_copilot import web
from compliance_copilot.config import INDEX_DIR, Settings, load_settings
from compliance_copilot.copilot import COPILOT_ERRORS, Copilot, make_copilot, remote_notice, signature
from compliance_copilot.health import check_ollama
from compliance_copilot.index import read_manifest
from compliance_copilot.privacy import PersonalDataError
from compliance_copilot.rag import DISCLAIMER
from compliance_copilot.rerank import resolve_search

LOCAL_ADDRESSES = ("localhost", "127.0.0.1")
BACKENDS = {web.REMOTE_LABEL: "openai", web.LOCAL_LABEL: "ollama"}
UNEXPECTED = "Une erreur inattendue s'est produite. Le détail est affiché dans la fenêtre où vous avez lancé la page."
log = logging.getLogger("compliance_copilot.app")


@st.cache_resource(show_spinner=False)
def cached_copilot(settings: Settings) -> Copilot:
    """The models of one configuration, prepared once: the reranker takes 15 s to load."""
    return make_copilot(settings)


@st.cache_data(ttl=30, show_spinner=False)
def ollama_ready(base_url: str) -> bool:
    return check_ollama(base_url).ok


def ask(question: str, settings: Settings) -> dict:
    """The outcome of one question: an answer, a refusal to send personal data, or an error, always in plain words."""
    try:
        return {"answer": cached_copilot(settings).ask(question), "signature": signature(settings)}
    except PersonalDataError as refusal:  # raised by the core before the search and before anything is sent
        return {"refusal": web.page_message(refusal)}
    except COPILOT_ERRORS as error:
        return {"error": web.page_message(error)}
    except Exception:  # noqa: BLE001 - the page must never show a trace; the terminal gets it, without the question
        log.exception("unexpected error while answering")
        return {"error": UNEXPECTED}


def start(example: str | None = None) -> None:
    """A question was asked, typed or chosen among the examples: the page is locked until its answer is there."""
    question = (example or st.session_state.question).strip()
    st.session_state.question = question  # written back: without it, the field looked empty while the page was locked
    st.session_state.outcome = None if question else {"error": "Écrivez d'abord une question."}
    st.session_state.pending = question


def states_html(settings: Settings, notice: str) -> str:
    """What the copilot needs, and what is missing; notice is set when the reranker of the remote mode is not installed."""
    manifest = read_manifest(INDEX_DIR)
    states = [
        (ollama_ready(settings.ollama_base_url), "Ollama est lancé", "Ollama est arrêté : lancez l'application"),
        (manifest is not None, f"Textes de loi prêts ({manifest['chunk_count'] if manifest else 0} passages)",
         "Textes de loi absents : lancez scripts\\build_index.py"),
    ]
    if settings.remote:
        name = settings.llm_api_key_env  # the page only says whether a key is there, never its value
        states.append((bool(os.getenv(name, "").strip()), "Clé de l'API trouvée", f"Clé de l'API absente : ajoutez {name} dans .env"))
    if notice:
        states.append((False, "", "Recherche moins précise : installez le reranker (pip install -e .[rerank])"))
    return '<ul class="cc-state">' + "".join(
        f"<li>{web.escape(yes)}</li>" if ok else f'<li class="cc-off">{web.escape(no)}</li>' for ok, yes, no in states
    ) + "</ul>"


def sidebar(busy: bool) -> tuple[Settings, str, bool, DeltaGenerator]:
    """The mode and the options; the last value is the place of the states, filled at the end (Ollama may take 3 s to answer)."""
    with st.sidebar:
        st.html('<div class="cc-name"><strong>Copilote de conformité</strong><br>RGPD et AI Act, pour les PME et les associations</div>')
        choice = st.radio(
            "Où la réponse est-elle rédigée ?", list(BACKENDS), key="mode", disabled=busy,
            captions=["Recommandé. La question part sur Internet.", "Démo hors ligne : réponses peu fiables."],
        )
        settings, notice = resolve_search(dataclasses.replace(load_settings(), llm_backend=BACKENDS[choice]))
        states = st.empty()
        show_passages = st.toggle("Afficher les passages lus", key="show_passages", disabled=busy)
        st.markdown(
            "**Peut-on s'y fier ?**\n\n"
            "Pas sans vérifier l'article. À notre dernier examen relu (28 questions, posées 3 fois), le mode en ligne donnait "
            "en moyenne 13 réponses justes et 1 dangereuse ; le mode sur cet ordinateur, 6 justes et 6 dangereuses."
        )
    return settings, notice, show_passages, states


def show_outcome(outcome: dict, show_passages: bool) -> None:
    if "refusal" in outcome:
        st.html(web.message_html("Question non envoyée", outcome["refusal"]))
        return
    if "error" in outcome:
        st.html(web.message_html(web.error_title(outcome["error"]), outcome["error"]))
        return
    answer = outcome["answer"]
    st.html(web.result_html(answer))
    others = web.others_html(answer)
    if others:
        nothing = answer.refused or answer.abstained
        with st.expander("Articles lus" if nothing else "Autres articles lus, non cités", expanded=nothing):
            st.html(others)
    if show_passages and answer.passages:
        with st.expander("Passages donnés au modèle", expanded=True):
            st.html(web.passages_html(answer))
    st.html(
        f'<p class="cc-legal">{web.escape(DISCLAIMER)}</p>'
        f'<p class="cc-meta">{web.escape(outcome["signature"])} {web.escape(web.times_text(answer))}</p>'
    )


def main() -> None:
    st.set_page_config(page_title="Copilote de conformité", page_icon=":material/gavel:", layout="wide")
    st.html(Path(__file__).with_name("app.css"))
    if st.get_option("server.address") not in LOCAL_ADDRESSES:
        st.html(web.message_html("Page arrêtée par sécurité", "Elle ne doit être visible que de cet ordinateur. Lancez-la depuis la "
                                 "racine du projet : .venv\\Scripts\\python -m streamlit run scripts\\app.py"))
        st.stop()

    pending = st.session_state.get("pending", "")
    busy = bool(pending)
    try:
        settings, notice, show_passages, states = sidebar(busy)
    except ValueError as error:  # a wrong value in .env: the message names the variable
        st.html(web.message_html("Réglage à corriger dans le fichier .env", str(error)))
        st.stop()

    st.html(
        '<div class="cc-intro"><h1>Une question sur le RGPD ou l\'AI\u00a0Act\u00a0?</h1>'
        "<p>Posez-la avec vos mots. Vous lirez la réponse avec, en marge, "
        "<mark>les phrases exactes de la loi</mark> et le lien vers chaque article.</p></div>"
    )
    with st.form("ask", border=False):
        st.text_area("Votre question", key="question", max_chars=web.MAX_QUESTION_CHARS, height=100, disabled=busy,
                     placeholder="Exemple : une personne demande l'accès à ses données, quel délai pour répondre ?")
        st.form_submit_button("Poser la question", type="primary", on_click=start, disabled=busy)
    st.caption(web.page_message(remote_notice(settings)) if settings.remote else
               "Rien ne sort de votre ordinateur. Ce petit modèle se trompe souvent : ne vous en servez pas pour décider.")
    # Two places: while the first shows the wait, the second is really empty (in a single place, the old examples stayed
    # visible under the wait, because Streamlit keeps the previous elements of a container until the end of the run).
    waiting, result = st.empty(), st.empty()

    if busy:
        usual = "Comptez 45 secondes environ" if settings.remote else "Comptez 40 secondes environ, parfois plus d'une minute"
        with waiting, st.spinner(f"Recherche des articles, rédaction, puis contrôle des extraits. {usual}."):
            states.html(states_html(settings, notice))
            st.session_state.outcome = ask(pending, settings)
        st.session_state.pending = ""
        st.rerun()
    with result.container():
        if st.session_state.get("outcome"):
            show_outcome(st.session_state.outcome, show_passages)
        else:
            st.markdown("Ou essayez une de ces questions :")
            for number, example in enumerate(web.EXAMPLES):
                st.button(example, key=f"example_{number}", on_click=start, args=(example,))
    states.html(states_html(settings, notice))  # last: asking Ollama can take 4 s, and the rest of the page must not wait


try:
    main()
except Exception:  # noqa: BLE001 - in place of the message of Streamlit, in English and with links to other sites
    log.exception("unexpected error on the page")
    st.session_state.pending = ""  # the next question must not find the page locked
    st.html(web.message_html(web.error_title(UNEXPECTED), UNEXPECTED))
