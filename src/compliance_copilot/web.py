"""What the web page shows, as plain functions: compliance_copilot.server calls them, tests check them without FastAPI.

Everything that comes from a question, a model or a passage is escaped here before it becomes HTML, and no link or image
written by a model is ever rendered: the only links of the page point to EUR-Lex and to the official pages of ALLOWED_HOSTS.
This module adds no rule about the law: it only lays out what the core returned (compliance_copilot.rag).
"""

import html
import re
from dataclasses import dataclass
from urllib.parse import urlsplit

from compliance_copilot.adequacy import ADEQUACY_DECISIONS_URL
from compliance_copilot.llm import LOCAL_MODE
from compliance_copilot.rag import DISCLAIMER, MIN_QUOTE_WORDS, Extract, RagAnswer, found_word_for_word

# Three questions known since session 1 (eval/questions_v0.jsonl): no question of an exam is shown here.
EXAMPLES = (
    "Que dois-je mettre dans la mention d'information d'un formulaire ?",
    "Mon chatbot doit-il dire aux clients qu'il est une IA ?",
    "Dois-je désigner un DPO ?",
)
MAX_QUESTION_CHARS = 600
LOCAL_LABEL = "Sur cet ordinateur"
LONG_EXTRACT_WORDS = 70  # a longer extract is folded: its beginning, then the whole text on demand
EXTRACT_PREVIEW_WORDS = 40
ALLOWED_HOSTS = {"eur-lex.europa.eu", urlsplit(ADEQUACY_DECISIONS_URL).hostname, "www.cnil.fr"}
MONTHS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre")

QUOTED = re.compile(r"(«[^«»]+»)")
CITED = re.compile(r"\s*\[(\d+(?:\s*,\s*\d+)*)\]")
BOLD = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*")
BULLET = re.compile(r"^\s*[-*•]\s+")
NUMBERED = re.compile(r"^\s*(\d{1,2})[.)]\s+")
URL = re.compile(r"https?://[^\s<>«»\"')]+")


# ---------------------------------------------------------------- small pieces


def escape(text: str) -> str:
    return html.escape(str(text), quote=True)


def remote_label(provider: str) -> str:
    """'En ligne, chez Groq': the name of the remote mode, with the provider set in .env."""
    return f"En ligne, chez {provider}"


def official_link(url: str) -> bool:
    """True for an https address of one of the official sites: the only links the page makes."""
    try:
        parts = urlsplit(url)
        return parts.scheme == "https" and parts.hostname in ALLOWED_HOSTS and parts.username is None and parts.port is None
    except ValueError:
        return False


def link(url: str, text: str) -> str:
    """A link that opens in a new tab, or the text alone when the address is not an official one."""
    if not official_link(url):
        return escape(text)
    return f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(text)}</a>'


def french_date(iso: str) -> str:
    """'2026-07-27' → '27 juillet 2026'; anything else is returned as it is."""
    match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", iso)
    if not match or not 1 <= int(match.group(2)) <= 12:
        return iso
    day = int(match.group(3))
    return f"{'1er' if day == 1 else day} {MONTHS[int(match.group(2)) - 1]} {match.group(1)}"


def linked(text: str) -> str:
    """A text written by the code (notes), with its official addresses made clickable."""
    pieces, position = [], 0
    for match in URL.finditer(text):
        url = match.group(0).rstrip(".,;:")
        pieces += [escape(text[position:match.start()]), link(url, url)]
        position = match.start() + len(url)
    return "".join(pieces) + escape(text[position:])


# ---------------------------------------------------------------- the answer


def shown_extracts(answer: RagAnswer) -> list[Extract]:
    """The verified extracts that support the answer: none after an abstention or a refusal, and never an
    extract that the relevance check found off the point."""
    if answer.abstained or answer.refused:
        return []
    return [extract for extract in answer.verified_extracts if extract.useful is not False]


def _inline(text: str, sources: set[int]) -> str:
    """Escaped text, with **bold** and the [n] citations turned into references to the source beside the answer
    (after a no-break space: a reference never stands alone at the start of a line)."""

    def reference(match: re.Match) -> str:
        numbers = [int(number) for number in match.group(1).split(",")]
        if not all(number in sources for number in numbers):
            return match.group(0)
        return "\u00a0" + "".join(
            f'<a class="cc-ref" href="#source-{number}" data-source="{number}" title="Voir la source {number}">{number}</a>'
            for number in numbers
        )

    return CITED.sub(reference, BOLD.sub(r"<strong>\1</strong>", escape(text)))


def _quoted(text: str, extracts: list[str], sources: set[int]) -> str:
    """A « quote » found word for word in a verified extract is highlighted, like the extract itself."""
    pieces = []
    for piece in QUOTED.split(text):
        quote = piece[1:-1].strip() if QUOTED.fullmatch(piece) else ""
        if quote and any(found_word_for_word(quote, extract, min_words=MIN_QUOTE_WORDS) for extract in extracts):
            pieces.append(f"<mark>« {_inline(quote, sources)} »</mark>")
        else:
            pieces.append(_inline(piece, sources))
    return "".join(pieces)


def _line(text: str, extracts: list[str], sources: set[int]) -> str:
    """One line of the answer. Bold around a whole « quote » is laid out first: cutting at the quotes would separate its stars."""
    pieces, position = [], 0
    for bold in BOLD.finditer(text):
        if QUOTED.search(bold.group(1)):
            pieces += [_quoted(text[position:bold.start()], extracts, sources),
                       f"<strong>{_quoted(bold.group(1), extracts, sources)}</strong>"]
            position = bold.end()
    return "".join(pieces) + _quoted(text[position:], extracts, sources)


def answer_html(answer: RagAnswer) -> str:
    """The answer as paragraphs and lists. Only bold, lists and [n] are understood: anything else written by the model,
    HTML, Markdown links or images included, is shown as plain characters."""
    extracts = [extract.text for extract in shown_extracts(answer)]
    sources = {source.number for source in answer.sources if source.cited}
    blocks: list[str] = []
    items: list[str] = []
    list_tag = ""

    def close_list() -> None:
        nonlocal list_tag
        if items:
            blocks.append(f"<{list_tag}>" + "".join(f"<li>{item}</li>" for item in items) + f"</{list_tag}>")
            items.clear()
        list_tag = ""

    for raw in answer.text.splitlines():
        line = raw.strip().lstrip("#").strip()
        if not line:
            continue
        tag = "ul" if BULLET.match(line) else "ol" if NUMBERED.match(line) else ""
        if tag != list_tag:
            close_list()
        if tag:
            list_tag = tag
            items.append(_line((BULLET if tag == "ul" else NUMBERED).sub("", line, count=1), extracts, sources))
        else:
            blocks.append(f"<p>{_line(line, extracts, sources)}</p>")
    close_list()
    return "".join(blocks)


# ---------------------------------------------------------------- the proof beside it


def place(metadata: dict) -> str:
    """'RGPD, article 13, paragraphe 2': where a passage is, without its title."""
    kind = "article" if metadata["unit_type"] == "article" else "annexe"
    part = f", {metadata['part']}" if metadata.get("part") else ""
    return f"{metadata['regulation']}, {kind} {metadata['number']}{part}"


def short_place(metadata: dict) -> str:
    """'Art. 13 §2', 'Art. 5 §1 bis', 'Art. 3 déf. 34' or 'Ann. III point 4': compact label for source navigation tabs."""
    prefix = "Art." if metadata["unit_type"] == "article" else "Ann."
    part = (metadata.get("part") or "").split(",")[0]  # 'paragraphe 2, points a) à i)' → 'paragraphe 2'
    part = part.replace("paragraphe ", "§").replace("définition ", "déf. ")
    return f"{prefix} {metadata['number']} {part}".rstrip()


def cited_label(places: list[dict]) -> str:
    """'2 articles et 1 annexe': two paragraphs of the same article count once."""
    units = {(metadata["regulation"], metadata["unit_type"], metadata["number"]) for metadata in places}
    articles = sum(1 for _, unit_type, _ in units if unit_type == "article")
    counts = [(articles, "article"), (len(units) - articles, "annexe")]
    return " et ".join(f"{count} {name}{'s' if count > 1 else ''}" for count, name in counts if count) or "Aucun article cité"


# ---------------------------------------------------------------- the whole result


@dataclass(frozen=True)
class NoAnswer:
    title: str
    explanation: str


def no_answer(answer: RagAnswer) -> NoAnswer | None:
    """Why there is no answer, in words for the user; None when there is one."""
    advice = "Reformulez la question avec plus de détails, ou lisez les articles proposés."
    if answer.abstained:
        return NoAnswer(
            "Le copilote préfère ne pas répondre",
            f"Il a trouvé des articles proches, mais aucun ne traite directement de votre question. {advice}",
        )
    if answer.refused:
        return NoAnswer(
            "Les textes trouvés ne permettent pas de répondre",
            f"Le copilote ne connaît que le RGPD et l'AI Act, et il ne répond que s'il peut recopier une phrase exacte de ces textes. {advice}",
        )
    return None


def total_seconds(answer: RagAnswer) -> float:
    return answer.rewrite_seconds + answer.search_seconds + answer.generation_seconds + answer.judge_seconds


def seconds_text(value: float) -> str:
    return f"{value:.0f} s" if value >= 10 else f"{value:.1f} s".replace(".", ",")


def times_text(answer: RagAnswer) -> str:
    """'Réponse en 43 s : recherche 12 s, rédaction 4,1 s…': only the steps that took place."""
    steps = [("reformulation", answer.rewrite_seconds), ("recherche", answer.search_seconds),
             ("rédaction", answer.generation_seconds), ("contrôle", answer.judge_seconds)]
    detail = ", ".join(f"{name} {seconds_text(value)}" for name, value in steps if value)
    waited = f" Attente des limites de l'API en plus : {seconds_text(answer.wait_seconds)}." if answer.wait_seconds >= 1 else ""
    return f"Réponse en {seconds_text(total_seconds(answer))} : {detail}.{waited}"


# ---------------------------------------------------------------- messages


def page_message(message: object) -> str:
    """A message of the core, with the options of the command line replaced by what to do on the page."""
    text = str(message)
    here = f"en choisissant « {LOCAL_LABEL} » en haut de la page"
    for command in (f"avec {LOCAL_MODE}", "avec --backend ollama"):
        text = text.replace(command, here)
    return text.replace("avec --model (ou LLM_MODEL)", "avec LLM_API_MODEL dans le fichier .env")


def error_title(message: str) -> str:
    """What happened, in a few words; the message of the core says what to do."""
    for sign, title in (
        ("Ollama ne répond pas", "Ollama est arrêté"),
        ("Clé absente", "La clé de l'API manque"),
        ("Clé refusée", "La clé de l'API est refusée"),
        ("Quota de l'API", "Le quota gratuit du jour est atteint"),
        ("retiré ou inconnu", "Le modèle distant n'existe plus"),
        ("L'index", "Les textes de loi ne sont pas encore préparés"),
        ("ne répond pas", "Le service distant ne répond pas"),
    ):
        if sign in message:
            return title
    return "Le copilote n'a pas pu répondre"


# ---------------------------------------------------------------- structured JSON payload for the web UI


def _extract_item(text: str) -> dict:
    """One verified extract as plain data (rendered as text in the browser, never raw HTML)."""
    words = text.split()
    folded = len(words) > LONG_EXTRACT_WORDS
    return {
        "text": text,
        "preview": " ".join(words[:EXTRACT_PREVIEW_WORDS]) if folded else text,
        "word_count": len(words),
        "folded": folded,
    }


def answer_payload(answer: RagAnswer, signature_text: str, caution: str = "") -> dict:
    """Safe, JSON-serializable view of a RagAnswer for the local web page.

    caution says how far the mode can be trusted; it is shown with every answer.
    Plain fields are rendered with textContent in the browser; only answer_html and note.html contain HTML, built by
    answer_html() and linked() where every model/user character is escaped and only ALLOWED_HOSTS links are emitted.
    """
    nothing = no_answer(answer)
    extracts = shown_extracts(answer)
    cited_sources: list[dict] = []
    other_sources: list[dict] = []
    regulations: list[str] = []

    for source in answer.sources:
        metadata = answer.passages[source.number - 1].metadata
        safe_url = source.url if official_link(source.url) else ""
        kind = "l'article" if metadata["unit_type"] == "article" else "l'annexe"
        entry = {
            "number": source.number,
            "regulation": metadata["regulation"],
            "place": place(metadata),
            "short_label": short_place(metadata),
            "title": metadata["title"],
            "url": safe_url,
            "link_label": f"Lire {kind} sur EUR-Lex",
            "version_date": french_date(source.version_date),
        }
        if source.cited and not nothing:
            entry["extracts"] = [_extract_item(ex.text) for ex in extracts if ex.passage == source.number]
            cited_sources.append(entry)
            if metadata["regulation"] not in regulations:
                regulations.append(metadata["regulation"])
        else:
            other_sources.append(entry)

    passages = [
        {
            "number": number,
            "place": place(passage.metadata),
            "title": passage.metadata["title"],
            "paragraphs": [line for line in passage.text.split("\n\n", 1)[-1].splitlines() if line.strip()],
        }
        for number, passage in enumerate(answer.passages, start=1)
    ]

    return {
        "kind": "answer",
        "question": answer.question,
        "refusal": (
            {"title": nothing.title, "explanation": nothing.explanation, "abstained": answer.abstained}
            if nothing else None
        ),
        "answer_html": "" if nothing else answer_html(answer),
        "sources": cited_sources,
        "others": other_sources,
        "passages": passages,
        "warnings": list(answer.warnings),
        "notes": [{"html": linked(note)} for note in answer.notes],
        "stats": {
            "cited_count": len(cited_sources),
            "cited_label": cited_label([answer.passages[entry["number"] - 1].metadata for entry in cited_sources]),
            "extract_count": sum(len(s["extracts"]) for s in cited_sources),
            "warning_count": len(answer.warnings),
            "other_count": len(other_sources),
            "regulations": regulations,
        },
        "caution": caution,
        "disclaimer": DISCLAIMER,
        "signature": signature_text,
        "times": times_text(answer),
    }
