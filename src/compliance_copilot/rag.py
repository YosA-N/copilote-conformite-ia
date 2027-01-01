"""Answer a question from the passages of the corpus (RAG: Retrieval-Augmented Generation).

The language model first copies the exact sentences of the passages that answer the question
(EXTRAITS), then writes its answer from those sentences only (RÉPONSE). The code checks that
every copied sentence really exists, word for word, in the passage it cites; without any
verified sentence, the answer is replaced by a standard refusal. The code also checks the
citations, builds the list of sources from the metadata and adds the legal warning: none of
these depend on what the model writes.
"""

import re
import time
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from pathlib import Path

from compliance_copilot.embeddings import Embedder
from compliance_copilot.index import SearchResult, search
from compliance_copilot.lexical import tokenize
from compliance_copilot.llm import ChatModel, Generation, StopCheck
from compliance_copilot.adequacy import (  # noqa: F401 (ADEQUACY_* and cites_transfer_articles kept importable from rag)
    ADEQUACY_DECISIONS_URL,
    ADEQUACY_NOTE,
    REDACTED,
    SentenceRedactor,
    cites_transfer_articles,
    fixed_notes,
    is_country_adequacy_claim,
    redact_adequacy_claims,
)
from compliance_copilot.privacy import refuse_personal_data
from compliance_copilot.rewrite import rewrite_terms

# Written with "vous" from start to end: a prompt that says "tu" to the model makes it say "tu" to the user.
SYSTEM_PROMPT = """Vous êtes le copilote de conformité : vous aidez les PME et les associations à comprendre le RGPD et l'AI Act.

Répondez toujours en deux parties, dans cet ordre :

EXTRAITS :
- [numéro du passage] « phrase recopiée mot pour mot dans ce passage »
(six extraits au plus, chacun sur sa ligne ; chaque extrait est une seule phrase ou un seul point a), b)…, jamais un paragraphe entier ; choisissez seulement ce qui répond à la question ; recopiez exactement, sans modifier ni résumer ; si vous sautez une partie d'une phrase, remplacez-la par « … »)

RÉPONSE :
la réponse, écrite uniquement à partir des extraits ci-dessus, avec le numéro du passage entre crochets à la fin de chaque phrase qui s'appuie sur lui.

Exemple de forme (contenu fictif) :
EXTRAITS :
- [2] « Le responsable du traitement tient un document X, sauf si l'organisme compte moins de dix membres. »
- [4] « Les fournisseurs informent l'autorité Z. »
RÉPONSE :
Oui : en tant que responsable du traitement, vous devez tenir le document X (RGPD, article N), « sauf si l'organisme compte moins de dix membres » [2]. L'information de l'autorité Z (AI Act, article N) vise les fournisseurs, pas l'organisation qui utilise l'outil [4].

Règles à respecter :
1. Utilisez UNIQUEMENT les passages fournis, numérotés [1], [2]… N'utilisez aucune autre connaissance.
2. Si aucun passage ne répond à la question, écrivez « EXTRAITS : aucun » puis « RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question. » Si les passages ne traitent que d'un sujet voisin, sans répondre directement à la question, commencez la réponse par « Les passages trouvés ne traitent pas directement de votre question. », sans répondre « oui » ni « non ».
3. N'inventez jamais de numéro d'article, de date, de durée ni de délai : reprenez uniquement ceux des passages et des extraits.
4. Pour chaque obligation, nommez le règlement (RGPD ou AI Act), l'article et qui est visé (responsable du traitement, sous-traitant, fournisseur, déployeur…), comme dans le passage. N'attribuez pas à la personne une obligation qui vise un autre acteur. Ne réunissez jamais sous un même nom deux obligations de textes différents, même si elles se ressemblent.
5. Distinguez ce qui est obligatoire (« doit ») de ce qui est permis (« peut »).
6. Exceptions et conditions (« sauf si », « à moins que », « lorsque », « sous réserve de », « à condition que ») : recopiez-les mot pour mot entre « », telles qu'elles figurent dans un extrait. Ne les reformulez jamais : n'ajoutez ni ne retirez jamais un « ne … pas ».
7. Quand un extrait annonce une liste de cas (a), b), c)…), recopiez chaque cas comme un extrait et reprenez-les tous dans la réponse. Si vous n'en citez qu'une partie, écrivez-le clairement : « parmi d'autres cas (liste complète à l'article N) ».
8. Ne concluez jamais qu'il n'y a « aucune obligation » ou que quelque chose « ne s'applique pas » parce que les passages n'en parlent pas : écrivez plutôt « les passages trouvés ne traitent pas de ce point ». N'affirmez une absence d'obligation que si un extrait le dit explicitement.
9. Répondez à chaque partie de la question (par exemple « qui », « quoi » et « quand »), avec chaque passage utile et pas seulement le premier. Quand les extraits ne donnent qu'un principe général (par exemple, une durée de conservation « pas plus longue que nécessaire »), dites-le et précisez que les règles concrètes (durées, montants, modalités) peuvent venir d'autres textes, comme le droit national ou les recommandations de la CNIL.
10. Vouvoyez toujours la personne : jamais « tu », « toi », « ton », « ta », « tes ». Écrivez en français simple, pour une personne qui n'est pas juriste. Commencez par la réponse directe en une ou deux phrases, puis expliquez brièvement.
11. Ne donnez aucun conseil qui ne figure pas dans les extraits.
12. Transferts hors de l'Union : n'affirmez jamais qu'un pays tiers a ou n'a pas de décision d'adéquation, ni qu'il assure ou n'assure pas un niveau de protection adéquat, car la liste des décisions en vigueur ne figure pas dans les passages. Expliquez plutôt la règle à partir des extraits (transfert possible sur la base d'une décision d'adéquation, RGPD, article 45, ou, à défaut, de garanties appropriées, RGPD, article 46), puis indiquez que la liste des pays reconnus est publiée par la Commission européenne."""

REFUSAL = "Les textes trouvés ne permettent pas de répondre à cette question."
ABSTENTION = "Les passages trouvés ne traitent pas directement de votre question."
# Second, short call to the model (session 6): the model answers with assurance even when the right
# article is missing; this question, asked on the verified extracts alone, lets the code abstain.
JUDGE_PROMPT = """Vous contrôlez le travail d'un assistant qui répond aux questions sur le RGPD et l'AI Act à partir d'extraits de ces textes.
On vous donne une question et les extraits retenus par l'assistant. Ces extraits répondent-ils DIRECTEMENT à la question posée, c'est-à-dire qu'ils traitent de la situation précise de la question, et pas seulement d'un sujet voisin ?
Répondez par un seul mot : OUI ou NON."""
# Version 2 (ANSWER_JUDGE=extracts): one verdict per verified extract, so that one extract off the point no longer
# hides the others; the answer is then written with the useful extracts only. Wording validated by the author on 26/12/2026.
EXTRACT_JUDGE_PROMPT = """Vous contrôlez le travail d'un assistant qui répond aux questions sur le RGPD et l'AI Act à partir d'extraits de ces textes.
On vous donne une question et des extraits numérotés, chacun avec sa source. Pour chaque extrait, dites s'il aide à répondre à la question : il énonce une règle, une obligation, un droit, une interdiction, une condition, une exception, une définition ou un délai qui s'applique à la situation décrite, ou à l'une des parties de la question.
Un extrait qui donne une condition, une exception, une limite ou un délai d'une règle utile est lui-même utile : répondez OUI.
Un extrait qui impose une obligation à un autre acteur (par exemple le fournisseur de l'outil utilisé) est utile s'il concerne la situation décrite : répondez OUI ; la réponse dira qui porte l'obligation.
Répondez NON si l'extrait traite seulement d'un sujet voisin ou d'une situation différente.
Répondez sur une ligne par extrait, dans l'ordre, sous la forme « 1 : OUI » ou « 1 : NON », sans autre texte."""
EXTRACT_VERDICT = re.compile(r"^[\s*_>•-]*(\d+)[\s*_.]*[:.)–-][\s*_]*(OUI|NON)\b", re.IGNORECASE | re.MULTILINE)
JUDGE_MODES = ("on", "off", "extracts")
# When only some extracts are useful, the answer is written again from them. The remote API does not continue an answer
# started by the code (prefill, checked on 28/11/2026: the model writes « EXTRAITS » again), so they are given in a message.
REWRITE_REQUEST = (
    "Le contrôle de pertinence a retenu seulement les extraits suivants ; les autres ne s'appliquent pas à la question :\n"
    "{extracts}\n"
    "Écrivez de nouveau votre réponse dans le même format : sous EXTRAITS, recopiez ces extraits et aucun autre ; sous RÉPONSE, "
    "répondez à partir de ces seuls extraits."
)
DISCLAIMER = (
    "Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, "
    "demandez l'avis d'un professionnel ou de la CNIL."
)

CHARS_PER_TOKEN = 3  # cautious estimate for French text, to check that the prompt fits in the context
SAFETY_TOKENS = 200
# Room kept for the answer (eval/results_v8.md). The local model sometimes copies whole paragraphs or lists as one
# extract, and the answer was then cut for lack of room (7 of 288 local answers). If the model has not started its
# answer after LLM_MAX_TOKENS - 800 tokens, the code stops the extracts there and asks for the answer: the longest
# complete local answer measured was 712 tokens. The total stays within LLM_MAX_TOKENS.
ANSWER_RESERVE_TOKENS = 800
CUT_MARK = " […] (réponse coupée : la limite de longueur a été atteinte)"  # shown at the end of an answer still cut
MIN_EXTRACT_WORDS = 6  # shorter quotes prove nothing
CITATION = re.compile(r"\[([^\[\]\n]{1,30})\]")
CITED_ITEM = re.compile(r"^\s*(\d+)\s*[a-z]?\s*$", re.IGNORECASE)  # "1", "1b" (point b of passage 1)
ANSWER_HEADER = re.compile(r"^[\s*#>_-]*R[ÉE]PONSE\s*[*_]*\s*:?[*_]*", re.IGNORECASE | re.MULTILINE)
EXTRACTS_HEADER = re.compile(r"^[\s*#>_-]*EXTRAITS?\s*[*_]*\s*:?[*_]*", re.IGNORECASE | re.MULTILINE)
ITEM_START = re.compile(r"^[\s>*•-]*(?:-|•|\[\d+)")  # a new extract: "- …" or "[2] …"
ITEM = re.compile(r"^[\s>*•-]*(?:\[(\d+)[a-z]?\])?\s*[:–-]?\s*(.*)$", re.DOTALL)
ELLIPSIS = re.compile(r"\[\s*(?:…|\.\.\.)\s*\]|\(\s*(?:…|\.\.\.)\s*\)|…|\.\.\.")

# Checks of the answer text (session 5 bis). The 35 % threshold was chosen by the author after
# measuring: at 60 %, 19 of 27 correct-looking answers got an alert; at 35 %, the three known wrong
# sentences (tests/test_rag.py) are still flagged.
SUPPORT_THRESHOLD = 0.35
MIN_SENTENCE_STEMS = 4  # "Oui." or "Voici les cas :" prove nothing either way
TUTOIEMENT = re.compile(r"\b(?:tu|toi|te|ton|ta|tes)\b|\bt['’](?=\w)", re.IGNORECASE)
ABSENCE_CLAIM = re.compile(
    r"\baucune?s? (?:obligation|règle|exigence|formalité)"
    r"|\bpas (?:d['’]obligation|obligatoire|tenue?s? de|soumise?s? à)"
    r"|\bne (?:vous )?(?:s['’]appliquen?t|concernen?t) pas"
    r"|\bn['’](?:est|êtes|sont|avez|y a) (?:pas|aucun)"
    r"|\bne (?:pouvez|pouvons|peut|peuvent|devez|doit) pas",
    re.IGNORECASE,
)
NEGATION = re.compile(r"\b(?:ne|n['’])\b[^.;:]{0,80}?\b(?:pas|ni|aucune?)\b|\baucune?s?\b|\binterdite?s?\b|\bn['’]\w+ pas\b", re.IGNORECASE)
ABOUT_PASSAGES = re.compile(r"\b(?:passages?|extraits?|textes? trouvés)\b", re.IGNORECASE)

# Checks of exceptions, quotes, lists of cases and roles (session 5 ter). Measured on the saved v2
# and session 5 answers before adoption: see eval/results_v1.md.
EXCEPTION = re.compile(
    r"\b(?:sauf (?:si|lorsque|lorsqu['’]|dans|en cas)|à moins qu(?:e|['’])|sous réserve d[eu]|à condition qu(?:e|['’])|à l['’]exception d[eu])",
    re.IGNORECASE,
)
CONDITION = re.compile(EXCEPTION.pattern + r"|\blorsqu(?:e\b|['’])", re.IGNORECASE)
CLAUSE_NEGATION = re.compile(
    r"\b(?:ne|n['’])\s*(?:\w+['’]?\s+){0,4}?(?:pas|plus|jamais|aucune?|ni|point)\b|\baucune?\b|\bnon\b|\bsans\b",
    re.IGNORECASE,
)
CLAUSE_WORDS = 12  # an exception is compared on its first 12 words…
LONG_CLAUSE_WORDS = 24  # …with up to 24 words of the extract, so that a shorter wording is not taken for a flip
# inversions without « ne … pas » (session 6): « pour des raisons autres que médicales » ≠ « pour des raisons médicales »
CLAUSE_INVERSION = re.compile(r"\bautres? que\b|\bautres? qu['’]|\bhors\b|\bexcept[ée]e?s?\b|\bà l['’]exception\b", re.IGNORECASE)
INVERSION_WORDS, LONG_INVERSION_WORDS = 30, 40  # an inversion often comes at the end of the exception
PERMISSION = re.compile(r"^\W*oui\b|\bvous pouvez\b|\bavez le droit\b|\bautorisée?s?\b|\bpermise?s?\b", re.IGNORECASE)
PROHIBITION = re.compile(r"\binterdite?s?\b|\bne (?:peut|peuvent|pouvez|pourra) (?:pas|être|plus)\b", re.IGNORECASE)
QUOTE = re.compile(r"«\s*([^«»]+?)\s*»")
MIN_QUOTE_WORDS = 3  # « déployeur » alone proves nothing
EXCEPTION_SUPPORT = 0.6  # share of the words of an exception that must come from one extract
LIST_ITEM = re.compile(r"^\s*(?:[a-z]|[ivx]+|\d+)\)\s")
CASE_LIST_INTRO = re.compile(r"(?:\blorsqu|\bcas suivants|\bconditions? suivantes?|\bl['’]une (?:ou l['’]autre )?des|\bsi\b)[^:]*:\s*$", re.IGNORECASE)
CONTENT_LIST_INTRO = re.compile(r"informations suivantes|éléments suivants|\bcomporte\b|\bcontient\b|\bcomprenant\b", re.IGNORECASE)
CASE_COVERED = 0.4  # share of the first words of a case that the answer must repeat
PARTIAL_LIST = re.compile(r"\bparmi\b|\bentre autres\b|liste complète|autres cas|\bl['’]un des\b|\bcertains des\b", re.IGNORECASE)
OTHER_ACTOR = re.compile(r"\b(?:fournisseurs?|importateurs?|distributeurs?|mandataires?)\b", re.IGNORECASE)
USER_ROLE = re.compile(r"déployeurs?|responsables? du traitement|sous-traitants?", re.IGNORECASE)
REGULATION_NAMES = {
    "RGPD": re.compile(r"\bRGPD\b|2016/679|protection des données", re.IGNORECASE),
    "AI Act": re.compile(r"\bAI Act\b|2024/1689|intelligence artificielle|\bIA\b", re.IGNORECASE),
}


@dataclass
class Extract:
    number: int | None  # passage number written by the model, None if it gave none
    text: str
    verified: bool  # found word for word in the passage it cites (or, without a number, in one passage)
    passage: int | None = None  # passage where the sentence was found
    useful: bool | None = None  # verdict of the judge of each extract (ANSWER_JUDGE=extracts); None when not asked


@dataclass
class CitationCheck:
    cited: list[int]  # passages cited in the answer
    unknown: list[int]  # cited numbers that match no passage, e.g. [9] when 5 passages were given


@dataclass
class Source:
    number: int  # the passage number used in the answer: [1], [2]...
    label: str
    url: str
    version_date: str
    cited: bool


@dataclass
class RagAnswer:
    question: str
    text: str  # the answer shown to the user (the standard refusal if nothing was verified)
    raw_text: str  # everything the model wrote, extracts included
    extracts: list[Extract]
    refused: bool
    passages: list[SearchResult]
    sources: list[Source]
    citations: CitationCheck
    warnings: list[str]
    generation: Generation
    search_seconds: float
    generation_seconds: float
    abstained: bool = False  # the judge found that the extracts do not answer the question directly
    judgment: bool | None = None  # OUI → True, NON → False, unclear or not asked → None
    judge_seconds: float = 0.0
    wait_seconds: float = 0.0  # time spent waiting for the rate limits of an API, not counted in the times above
    notes: list[str] = field(default_factory=list)  # fixed notes added by the code (not by the model) under the answer
    rewrite_terms: list[str] = field(default_factory=list)  # legal terms added to the question before the search (SEARCH_REWRITE)
    rewrite_seconds: float = 0.0
    extracts_cut: bool = False  # the extracts ran too long: the code stopped them and asked for the answer (ANSWER_RESERVE_TOKENS)
    found: int = 0  # passages found by the search, before fit_passages removed any to fit the context (kept for replays)
    rewritten_extracts: list[Extract] | None = None  # extracts of the answer written again (ANSWER_JUDGE=extracts); None if it was not
    truncated: bool = False  # the answer shown is cut; generation stays the first one, even if the answer was written again

    @property
    def verified_extracts(self) -> list[Extract]:
        """Of the first answer, whatever the judge said: for the measures and the review."""
        return [extract for extract in self.extracts if extract.verified]

    @property
    def shown_extracts(self) -> list[Extract]:
        """What the shown answer rests on, for the user: nothing under a refusal or an abstention."""
        if self.refused or self.abstained:
            return []
        kept = self.extracts if self.rewritten_extracts is None else self.rewritten_extracts
        return [extract for extract in kept if extract.verified and extract.useful is not False]


# ---------------------------------------------------------------- citations [n]


def _cited_numbers(content: str) -> list[int] | None:
    """[1], [1, 3], [1b] or [1 et 2] → their numbers; None for other brackets such as [sic]."""
    numbers: list[int] = []
    for item in re.split(r"[,;]| et ", content):
        match = CITED_ITEM.match(item)
        if not match:
            return None
        if int(match.group(1)) not in numbers:
            numbers.append(int(match.group(1)))
    return numbers


def normalize_citations(text: str) -> str:
    """Write every citation as [n]: '[1b]' becomes '[1]', '[2, 3c]' becomes '[2, 3]'."""

    def rewrite(match: re.Match) -> str:
        numbers = _cited_numbers(match.group(1))
        return match.group(0) if numbers is None else "[" + ", ".join(map(str, numbers)) + "]"

    return CITATION.sub(rewrite, text)


class CitationStream:
    """Pass streamed text on to `write`, holding back a '[' until its ']' arrives, so that
    citations are already normalised when they are displayed."""

    MAX_PENDING = 32  # a '[' not closed after this many characters is not a citation

    def __init__(self, write: Callable[[str], None]):
        self.write = write
        self.pending = ""

    def feed(self, piece: str) -> None:
        self.pending += piece
        ready = ""
        while self.pending:
            start = self.pending.find("[")
            if start == -1:
                ready, self.pending = ready + self.pending, ""
                break
            ready, self.pending = ready + self.pending[:start], self.pending[start:]
            end = self.pending.find("]")
            if end == -1:
                if len(self.pending) <= self.MAX_PENDING and "\n" not in self.pending:
                    break  # wait for the end of the citation
                ready, self.pending = ready + self.pending[0], self.pending[1:]
            else:
                ready, self.pending = ready + normalize_citations(self.pending[: end + 1]), self.pending[end + 1 :]
        if ready:
            self.write(ready)

    def close(self) -> None:
        if self.pending:
            self.write(normalize_citations(self.pending))
            self.pending = ""


def check_citations(text: str, passage_count: int) -> CitationCheck:
    cited, unknown = set(), set()
    for match in CITATION.finditer(text):
        for number in _cited_numbers(match.group(1)) or []:
            (cited if 1 <= number <= passage_count else unknown).add(number)
    return CitationCheck(cited=sorted(cited), unknown=sorted(unknown))


# ---------------------------------------------------------------- verified extracts


TYPOGRAPHIC = str.maketrans(
    {"\u2019": "'", "\u2018": "'", "\u00ab": None, "\u00bb": None, '"': None, "\u201c": None, "\u201d": None, "\u00ad": None,
     "\u300c": None, "\u300d": None, "\u300e": None, "\u300f": None,
     "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-"}
)  # apostrophes made plain, quotes dropped (also the corner brackets 「 」 『 』 a remote model wrote, q38 of
#    session 7 ter), soft hyphen dropped, hyphen variants (non-breaking…) made plain
OPENING_QUOTE = "«\"“\u300c\u300e"
CLOSING_QUOTE = "»\"”\u300d\u300f"
SPACE_BEFORE_PUNCTUATION = re.compile(r"\s+(?=[:;!?,.])")  # « nécessaire : a) » written by a model, « nécessaire: a) » in the text


def _comparable(text: str) -> str:
    """Ignore only what does not change the words: spaces (also before : ; ! ?), apostrophe, quote and hyphen
    styles, case. Applied to both sides, the extract and the passage: plain character replacements, nothing fuzzy."""
    text = unicodedata.normalize("NFC", text).translate(TYPOGRAPHIC)
    text = SPACE_BEFORE_PUNCTUATION.sub("", re.sub(r"\s+", " ", text))
    return text.strip().casefold()


def found_word_for_word(extract: str, passage_text: str, min_words: int = MIN_EXTRACT_WORDS) -> bool:
    """True if the extract appears in the passage; '…' may skip a part, the pieces staying in order."""
    pieces = [_comparable(piece).strip(" .,;:") for piece in ELLIPSIS.split(extract)]
    pieces = [piece for piece in pieces if piece]
    if not pieces or sum(len(piece.split()) for piece in pieces) < min_words:
        return False
    haystack, position = _comparable(passage_text), 0
    for piece in pieces:
        position = haystack.find(piece, position)
        if position == -1:
            return False
        position += len(piece)
    return True


def split_answer(text: str) -> tuple[str, str | None]:
    """(extracts part, answer part); the answer part is None if the model wrote no 'RÉPONSE :'."""
    match = ANSWER_HEADER.search(text)
    if not match:
        return text, None
    return text[: match.start()], text[match.end() :].strip(" \n:*_")


def parse_extracts(extracts_part: str) -> list[tuple[int | None, str]]:
    """'- [2] « phrase »' lines → (2, 'phrase'). The text runs from the first opening quote to the
    last closing one, so that quotes inside the law (« données à caractère personnel ») are kept."""
    items: list[str] = []
    for line in EXTRACTS_HEADER.sub("", extracts_part, count=1).splitlines():
        if ITEM_START.match(line):
            items.append(line)
        elif items and line.strip():
            # an extract written on several lines: each line must be found as written, in order,
            # as if the model had put "…" between them (it often skips the lines in between)
            items[-1] += " … " + line.strip()
    parsed = []
    for item in items:
        number, text = ITEM.match(item).groups()
        text = re.sub(rf"^[{OPENING_QUOTE}]\s*", "", text.strip(" *_"))  # also drop Markdown emphasis: *« … »*
        text = re.sub(rf"([{CLOSING_QUOTE}])\s*[*_]*\[\d+[a-z]?\][*_]*\s*$", r"\1", text)  # citation repeated after the quote: « … »**[2]**
        text = re.sub(rf"\s*[{CLOSING_QUOTE}]\s*[.;,]?\s*$", "", text.strip(" *_")).strip(" *_")
        if text and text.casefold() not in {"aucun", "aucune", "aucun extrait"}:
            parsed.append((int(number) if number else None, text))
    return parsed


def verify_extracts(extracts_part: str, passages: list[SearchResult]) -> list[Extract]:
    """Every quoted sentence of the extracts part, checked against the passage it cites."""
    extracts = []
    for number, text in parse_extracts(extracts_part):
        if number is not None:
            verified = 1 <= number <= len(passages) and found_word_for_word(text, passages[number - 1].text)
            extracts.append(Extract(number, text, verified, number if verified else None))
        else:  # no passage number: accept the sentence if it is found in one of the passages
            found = next((i for i, passage in enumerate(passages, start=1) if found_word_for_word(text, passage.text)), None)
            extracts.append(Extract(None, text, found is not None, found))
    return extracts


def finalize_answer(raw_text: str, passages: list[SearchResult]) -> tuple[str, list[Extract], bool]:
    """(answer shown to the user, extracts, refused): the standard refusal replaces any answer
    that rests on no verified extract."""
    extracts_part, answer = split_answer(raw_text)
    extracts = verify_extracts(extracts_part, passages)
    if not answer or not any(extract.verified for extract in extracts):
        return REFUSAL, extracts, True
    return normalize_citations(answer), extracts, False


# ---------------------------------------------------------------- room kept for the answer


CLOSED_LINE = re.compile(rf"[{CLOSING_QUOTE}]\s*[*_]*(?:\[\d+[a-z]?\])?[*_]*\s*[.;,]?\s*$")  # « … » or « … »[2]
SENTENCE_END = re.compile(r"(?<!\d)[.;](?=\s)")  # end of a sentence or of a list point; not « 3. » (a paragraph number)


def extracts_overrun(cap: int) -> StopCheck:
    """Stop the generation once `cap` tokens are written if the model has not started its answer yet."""
    return lambda text, count: count >= cap and not ANSWER_HEADER.search(text)


def complete_extracts(text: str) -> str:
    """The extracts written before the code stopped them, ready to be continued by « RÉPONSE : ».

    The unfinished last extract is cut after its last complete sentence or list point, and « … » marks the cut (what
    is kept is still found word for word); with fewer than MIN_EXTRACT_WORDS words left, it is dropped. Lines written
    after the last closed extract (a header begun, « RÉPO ») are dropped too."""
    lines = text.rstrip().split("\n")
    last = max((i for i, line in enumerate(lines) if ITEM_START.match(line)), default=None)
    if last is None:
        return text.rstrip()
    closed = [i for i in range(last, len(lines)) if CLOSED_LINE.search(lines[i])]
    if closed:
        return "\n".join(lines[: closed[-1] + 1])
    item = "\n".join(lines[last:]).rstrip()
    ends = [match.end() for match in SENTENCE_END.finditer(item)]
    kept = item[: ends[-1]] if ends else ""
    quoted = re.split(rf"[{OPENING_QUOTE}]", kept, maxsplit=1)[-1]
    if len(quoted.split()) < MIN_EXTRACT_WORDS:
        return "\n".join(lines[:last]).rstrip()
    return "\n".join(lines[:last] + [f"{kept} … »"])


def continued_generation(first: Generation, prefill: str, second: Generation) -> Generation:
    """The stopped extracts and the answer written after them, as one generation (tokens and times added up)."""
    tokens = first.completion_tokens + second.completion_tokens
    writing = sum(part.completion_tokens / part.tokens_per_second for part in (first, second) if part.tokens_per_second)
    return Generation(
        text=prefill + second.text,
        prompt_tokens=first.prompt_tokens + second.prompt_tokens,
        completion_tokens=tokens,
        seconds=first.seconds + second.seconds,
        tokens_per_second=tokens / writing if writing else 0.0,
        truncated=second.truncated,
        reasoning=second.reasoning,
        stopped=True,
    )


class AnswerStream:
    """Show the answer while it is written, but only once its extracts are verified: the
    extracts are held back, then either the answer is passed on, or the standard refusal."""

    def __init__(self, write: Callable[[str], None], passages: list[SearchResult]):
        self.write = write
        self.passages = passages
        self.buffer = ""
        self.state = "extracts"  # then "answer" or "refused"
        self.citations = CitationStream(write)
        self.sentences = SentenceRedactor(self.citations.feed)  # a claim about a country's adequacy is never shown

    def feed(self, piece: str) -> None:
        if self.state == "answer":
            self.sentences.feed(piece)
            return
        if self.state == "refused":
            return
        self.buffer += piece
        match = ANSWER_HEADER.search(self.buffer)
        if match and len(self.buffer) > match.end() + 1:  # the header is complete
            extracts = verify_extracts(self.buffer[: match.start()], self.passages)
            if any(extract.verified for extract in extracts):
                self.state = "answer"
                self.sentences.feed(self.buffer[match.end() :].lstrip(" \n:*_"))
            else:
                self.state = "refused"
                self.write(REFUSAL)

    def close(self) -> None:
        if self.state == "answer":
            self.sentences.close()
            self.citations.close()
        elif self.state == "extracts":  # the model never started its answer
            self.write(REFUSAL)


# ---------------------------------------------------------------- prompt and sources


def passage_label(metadata: dict) -> str:
    """'RGPD — règlement (UE) 2016/679, article 37, paragraphe 2 : Titre'."""
    kind = "article" if metadata["unit_type"] == "article" else "annexe"
    part = f", {metadata['part']}" if metadata.get("part") else ""
    return f"{metadata['regulation']} — {metadata['regulation_ref']}, {kind} {metadata['number']}{part} : {metadata['title']}"


def build_messages(question: str, passages: list[SearchResult], system_prompt: str = SYSTEM_PROMPT) -> list[dict]:
    """System prompt, then the numbered passages and the question."""
    numbered = "\n\n".join(f"[{number}] {passage.text}" for number, passage in enumerate(passages, start=1))
    user = f"Passages :\n\n{numbered}\n\nQuestion : {question}"
    return [{"role": "system", "content": system_prompt}, {"role": "user", "content": user}]


def fit_passages(question: str, passages: list[SearchResult], chat_model: ChatModel) -> list[SearchResult]:
    """Drop the lowest-ranked passages until the prompt and the answer fit in the model context."""
    budget = chat_model.num_ctx - chat_model.max_tokens - SAFETY_TOKENS
    kept = list(passages)
    while len(kept) > 1:
        prompt_chars = sum(len(message["content"]) for message in build_messages(question, kept))
        if prompt_chars / CHARS_PER_TOKEN <= budget:
            break
        kept.pop()
    return kept


def build_sources(passages: list[SearchResult], cited: list[int]) -> list[Source]:
    """The sources come from the metadata of the passages, never from the text of the model."""
    return [
        Source(
            number=number,
            label=passage_label(passage.metadata),
            url=passage.metadata["source_url"],
            version_date=passage.metadata["version_date"],
            cited=number in cited,
        )
        for number, passage in enumerate(passages, start=1)
    ]


# ---------------------------------------------------------------- checks of the answer text


def answer_sentences(text: str) -> list[str]:
    """The sentences and list items of an answer, without the [n] citations; very short ones are left out."""
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    sentences = [re.sub(r"^[\s>*•-]+", "", CITATION.sub("", part)).strip() for part in parts]
    return [sentence for sentence in sentences if len(tokenize(sentence)) >= MIN_SENTENCE_STEMS]


def support_ratio(sentence: str, extracts: list[str]) -> float:
    """Share of the significant words (stems) of the sentence that appear in the verified extracts."""
    words = set(tokenize(sentence))
    pool = set().union(*(set(tokenize(extract)) for extract in extracts)) if extracts else set()
    return len(words & pool) / len(words) if words else 1.0


def unsupported_sentences(text: str, extracts: list[str], threshold: float = SUPPORT_THRESHOLD) -> list[str]:
    """Sentences of the answer that share too few words with the verified extracts."""
    return [sentence for sentence in answer_sentences(text) if support_ratio(sentence, extracts) < threshold]


def unbacked_absence_claims(text: str, extracts: list[str]) -> list[str]:
    """Sentences that state an absence or an impossibility ("aucune obligation", "ne s'applique pas",
    "vous ne pouvez pas"…) while no verified extract says anything negative."""
    if any(NEGATION.search(extract) for extract in extracts):
        return []
    # "les passages trouvés ne traitent pas de ce point" speaks of the passages, not of the law: it is the wording the prompt asks for
    return [sentence for sentence in answer_sentences(text) if ABSENCE_CLAIM.search(sentence) and not ABOUT_PASSAGES.search(sentence)]


def uses_tu(text: str) -> bool:
    """True if the answer says "tu", "ton", "ta"… to the person instead of "vous"."""
    return bool(TUTOIEMENT.search(text))


def _first_words(text: str, count: int) -> str:
    return " ".join(text.split()[:count])


def _clauses(text: str, marker: re.Pattern) -> list[tuple[str, str]]:
    """(marker, what follows it up to the end of the sentence) for each "sauf si", "lorsque"…"""
    return [(match.group(0), re.split(r"[.;!?]", text[match.end():], maxsplit=1)[0].strip()) for match in marker.finditer(text)]


def flipped_negations(text: str, extracts: list[str]) -> list[str]:
    """Conditions and exceptions of the answer that add or drop a « ne … pas » compared with the extract they repeat.

    The closest extract clause must share at least half of the words; its negation is looked for on
    24 words (one the answer would have added) or 12 words (one it would have dropped)."""
    flips = []
    for marker, clause in _clauses(text, CONDITION):
        short = _first_words(clause, CLAUSE_WORDS)
        words = set(tokenize(short))
        if len(words) < 3:
            continue
        overlaps = [
            (len(words & set(tokenize(_first_words(other, LONG_CLAUSE_WORDS)))) / len(words), other)
            for extract in extracts
            for _, other in _clauses(extract, CONDITION)
        ]
        overlap, closest = max(overlaps, default=(0.0, ""))
        if overlap < 0.5:
            continue
        added = CLAUSE_NEGATION.search(short) and not CLAUSE_NEGATION.search(_first_words(closest, LONG_CLAUSE_WORDS))
        dropped = not CLAUSE_NEGATION.search(short) and CLAUSE_NEGATION.search(_first_words(closest, CLAUSE_WORDS))
        inverted = CLAUSE_INVERSION.search(_first_words(clause, INVERSION_WORDS)) and not CLAUSE_INVERSION.search(
            _first_words(closest, LONG_INVERSION_WORDS)
        )
        if added or dropped or inverted:
            flips.append(f"{marker} {short}")
    return flips


def _rule_context(extract: Extract, passages: list[SearchResult]) -> str:
    """The extract and, when it is a point of a list, the line that announces the list
    (« Les pratiques en matière d'IA suivantes sont interdites: »), which states the rule."""
    if not extract.passage or extract.passage > len(passages):
        return extract.text
    lines = passages[extract.passage - 1].text.split("\n")
    start = _comparable(_first_words(ELLIPSIS.split(extract.text)[0], 8))
    index = next((i for i, line in enumerate(lines) if start and start in _comparable(line)), None)
    if index is None or not LIST_ITEM.match(lines[index]):
        return extract.text
    intro = index
    while intro > 0 and LIST_ITEM.match(lines[intro]):
        intro -= 1
    return f"{lines[intro]} {extract.text}"


def inverted_rules(text: str, extracts: list[Extract], passages: list[SearchResult]) -> list[str]:
    """Exceptions repeated faithfully but hung on the opposite rule: « vous avez le droit…, sauf… » when the
    extract says « … sont interdites: …, sauf… » (or the reverse)."""
    contexts = [(extract.text, _rule_context(extract, passages)) for extract in extracts if extract.verified]
    inverted = []
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
        for match in CONDITION.finditer(sentence):
            words = set(tokenize(_first_words(sentence[match.end():], CLAUSE_WORDS)))
            if len(words) < 3:
                continue
            prefix = sentence[:match.start()]
            for extract_text, context in contexts:
                clauses = [other for _, other in _clauses(extract_text, CONDITION)]
                if not any(len(words & set(tokenize(_first_words(other, LONG_CLAUSE_WORDS)))) / len(words) >= 0.5 for other in clauses):
                    continue
                allows = PERMISSION.search(prefix) and not PROHIBITION.search(prefix)
                forbids = PROHIBITION.search(prefix) and not PERMISSION.search(prefix)
                if (allows and PROHIBITION.search(context)) or (forbids and PERMISSION.search(context) and not PROHIBITION.search(context)):
                    inverted.append(f"{_short(prefix.strip(), 60)} {match.group(0)} …")
                    break
    return inverted


def quotes_not_in_extracts(text: str, extracts: list[str]) -> list[str]:
    """Texts written between « » in the answer that no verified extract contains."""
    missing = []
    for quote in QUOTE.findall(text):
        if len(quote.split()) < MIN_QUOTE_WORDS or ABOUT_PASSAGES.search(quote) or PARTIAL_LIST.search(quote):
            continue  # the wordings asked by the prompt are not quotes of the law
        if not any(found_word_for_word(quote, extract, min_words=MIN_QUOTE_WORDS) for extract in extracts):
            missing.append(quote)
    return missing


def unquoted_exceptions(text: str, extracts: list[str], already_flagged: list[str] = ()) -> list[str]:
    """Exceptions ("sauf si"…) written outside « » with too few words of any verified extract."""
    unquoted = []
    for marker, clause in _clauses(QUOTE.sub(" ", text), EXCEPTION):
        words = set(tokenize(_first_words(clause, CLAUSE_WORDS)))
        if len(words) < 3 or f"{marker} {_first_words(clause, CLAUSE_WORDS)}" in already_flagged:
            continue
        if not any(len(words & set(tokenize(extract))) / len(words) >= EXCEPTION_SUPPORT for extract in extracts):
            unquoted.append(f"{marker} {_first_words(clause, CLAUSE_WORDS)}")
    return unquoted


def _case_list(extract: Extract, passages: list[SearchResult]) -> tuple[int, list[str]] | None:
    """(passage number, cases) if the extract announces a list of cases a), b)… or is one of them."""
    lines = passages[extract.passage - 1].text.split("\n")
    start = _comparable(_first_words(ELLIPSIS.split(extract.text)[0], 8))
    index = next((i for i, line in enumerate(lines) if start and start in _comparable(line)), None)
    if index is None:
        return None
    intro = index
    while intro > 0 and LIST_ITEM.match(lines[intro]):
        intro -= 1
    announcement = re.split(r"(?<=\.)\s", lines[intro])[-1]
    if not CASE_LIST_INTRO.search(announcement) or CONTENT_LIST_INTRO.search(announcement):
        return None  # a list of contents (« les informations suivantes ») is not a list of cases
    if intro == index and not ELLIPSIS.sub("", extract.text).rstrip(" .»").endswith(":"):
        return None  # the extract is another sentence of the same paragraph
    cases = []
    for line in lines[intro + 1:]:
        if not LIST_ITEM.match(line):
            break
        cases.append(line)
    return (extract.passage, cases) if len(cases) >= 2 else None


def incomplete_case_lists(text: str, extracts: list[Extract], passages: list[SearchResult]) -> list[tuple[int, int, int]]:
    """(passage, cases repeated, cases listed) for the lists of cases the answer only partly repeats, without saying so."""
    if PARTIAL_LIST.search(text):
        return []
    answer_words = set(tokenize(text))
    incomplete = set()
    for extract in extracts:
        if not extract.verified or not extract.passage:
            continue
        found = _case_list(extract, passages)
        if not found:
            continue
        number, cases = found
        heads = [set(tokenize(case)[:15]) for case in cases]
        repeated = sum(1 for head in heads if head and len(head & answer_words) / len(head) >= CASE_COVERED)
        if repeated < len(cases):
            incomplete.add((number, repeated, len(cases)))
    return sorted(incomplete)


def _sentences_with_citations(text: str) -> list[tuple[str, list[int]]]:
    sentences = []
    for part in re.split(r"(?<=[.!?])\s+|\n+", text):
        numbers = [number for match in CITATION.finditer(part) for number in (_cited_numbers(match.group(1)) or [])]
        sentence = re.sub(r"\s+([.,;:!?])", r"\1", re.sub(r"^[\s>*•-]+", "", CITATION.sub("", part))).strip()
        if sentence:
            sentences.append((sentence, numbers))
    return sentences


def other_actor_duties(text: str, extracts: list[Extract]) -> list[str]:
    """Sentences that rely on an extract addressed to a provider, importer… without naming that actor."""
    by_passage: dict[int, list[str]] = {}
    for extract in extracts:
        if extract.verified and extract.passage:
            by_passage.setdefault(extract.passage, []).append(_first_words(extract.text, 6))
    unnamed = []
    for sentence, numbers in _sentences_with_citations(text):
        subjects = [subject for number in numbers for subject in by_passage.get(number, [])]
        if any(USER_ROLE.search(subject) for subject in subjects):
            continue  # the extract also speaks to the deployer or the controller
        if any(OTHER_ACTOR.search(subject) for subject in subjects) and not OTHER_ACTOR.search(sentence):
            unnamed.append(sentence)
    return unnamed


def unnamed_regulations(text: str, extracts: list[Extract], passages: list[SearchResult]) -> list[str]:
    """In an answer that relies on both the RGPD and the AI Act, sentences that do not say which one they use."""
    regulations = {passages[extract.passage - 1].metadata["regulation"] for extract in extracts if extract.verified and extract.passage}
    if len(regulations) < 2:
        return []
    unnamed = []
    for sentence, numbers in _sentences_with_citations(text):
        for number in numbers:
            name = passages[number - 1].metadata["regulation"] if 1 <= number <= len(passages) else None
            if name in REGULATION_NAMES and not REGULATION_NAMES[name].search(sentence) and sentence not in unnamed:
                unnamed.append(sentence)
    return unnamed


def _short(sentence: str, length: int = 120) -> str:
    return sentence if len(sentence) <= length else sentence[:length].rsplit(" ", 1)[0] + " …"


def _more(found: list) -> str:
    return f" (et {len(found) - 1} autre(s))" if len(found) > 1 else ""


# ---------------------------------------------------------------- answer


def _warnings(found: int, passages: list[SearchResult], chat_model: ChatModel, generation: Generation,
              extracts: list[Extract], refused: bool, citations: CitationCheck, answer_written: bool,
              answer_text: str) -> list[str]:
    warnings = []
    if len(passages) < found:
        warnings.append(
            f"{found - len(passages)} passage(s) retiré(s) faute de place dans le contexte du modèle (LLM_NUM_CTX = {chat_model.num_ctx})."
        )
    if generation.truncated:
        reasoning = (
            f" Son raisonnement (environ {len(generation.reasoning.split())} mots, non affiché) a consommé une partie de cette limite."
            if generation.reasoning else ""
        )
        warnings.append(
            f"Réponse coupée : le modèle a atteint la limite de {chat_model.max_tokens} tokens (LLM_MAX_TOKENS), "
            f"la fin de la réponse manque.{reasoning} Posez une question plus précise ou augmentez LLM_MAX_TOKENS dans .env."
        )
    rejected = [extract for extract in extracts if not extract.verified]
    if refused:
        if not answer_written and (extracts or generation.text.strip()):
            warnings.append(
                "Le modèle n'a pas rédigé de réponse après ses extraits (réponse coupée ou format EXTRAITS / RÉPONSE "
                "non respecté) : un refus est affiché par prudence."
            )
        elif extracts and not any(extract.verified for extract in extracts):
            warnings.append(
                f"Aucun des {len(extracts)} extrait(s) recopié(s) par le modèle n'a été retrouvé mot pour mot dans "
                "les passages : sa réponse a été remplacée par un refus."
            )
        return warnings
    if rejected:
        numbers = ", ".join(f"[{extract.number}]" if extract.number else "sans numéro" for extract in rejected)
        warnings.append(f"{len(rejected)} extrait(s) introuvable(s) mot pour mot dans le passage cité ({numbers}) : ignoré(s).")
    if citations.unknown:
        unknown = ", ".join(f"[{number}]" for number in citations.unknown)
        warnings.append(f"Citation vers un passage inexistant : {unknown} (seuls les passages [1] à [{len(passages)}] ont été fournis).")
    verified_passages = {extract.passage for extract in extracts if extract.verified}
    unsupported = [number for number in citations.cited if number not in verified_passages]
    if unsupported:
        listed = ", ".join(f"[{number}]" for number in unsupported)
        warnings.append(f"La réponse cite {listed} sans extrait vérifié de ce(s) passage(s) : vérifiez ces affirmations.")
    verified_texts = [extract.text for extract in extracts if extract.verified]
    if not citations.cited and not citations.unknown:
        # without [n], the answer must at least repeat the words of the verified extracts
        weak = unsupported_sentences(answer_text, verified_texts)
        if weak:
            warnings.append(
                f"La réponse ne cite aucun passage et une phrase ne reprend pas les extraits vérifiés : « {_short(weak[0])} »{_more(weak)}. "
                "Vérifiez-la dans les textes."
            )
    for claim in unbacked_absence_claims(answer_text, verified_texts):
        warnings.append(f"La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « {_short(claim)} ». Vérifiez ce point.")
    flips = flipped_negations(answer_text, verified_texts) + inverted_rules(answer_text, extracts, passages)
    if flips:
        warnings.append(
            f"La réponse change le sens d'une condition ou d'une exception (négation ou inversion ajoutée ou retirée, ou règle "
            f"contraire à celle de l'extrait) : « {_short(flips[0])} »{_more(flips)}. Vérifiez ce point."
        )
    missing = quotes_not_in_extracts(answer_text, verified_texts)
    if missing:
        warnings.append(f"La réponse met entre « » un texte introuvable dans les extraits vérifiés : « {_short(missing[0])} »{_more(missing)}.")
    unquoted = unquoted_exceptions(answer_text, verified_texts, already_flagged=flips)
    if unquoted:
        warnings.append(
            f"La réponse formule une exception qui ne reprend pas les extraits vérifiés : « {_short(unquoted[0])} »{_more(unquoted)}. "
            "Vérifiez-la dans les textes."
        )
    lists = incomplete_case_lists(answer_text, extracts, passages)
    if lists:
        number, repeated, listed = lists[0]
        warnings.append(
            f"La réponse ne reprend que {repeated} des {listed} cas énumérés au passage [{number}], sans dire qu'elle n'en cite "
            f"qu'une partie{_more(lists)}. Vérifiez la liste complète."
        )
    others = other_actor_duties(answer_text, extracts)
    if others:
        warnings.append(
            f"La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : "
            f"« {_short(others[0])} »{_more(others)}. Vérifiez qui est concerné."
        )
    unnamed = unnamed_regulations(answer_text, extracts, passages)
    if unnamed:
        warnings.append(
            f"La réponse s'appuie sur le RGPD et l'AI Act sans dire de quel règlement vient chaque obligation : "
            f"« {_short(unnamed[0])} »{_more(unnamed)}."
        )
    if uses_tu(answer_text):
        warnings.append("La réponse tutoie la personne (« tu », « ton »…) alors que le copilote doit toujours vouvoyer.")
    return warnings


def answer_question(
    question: str,
    index_dir: Path,
    embedder: Embedder,
    chat_model: ChatModel,
    k: int = 5,
    on_text: Callable[[str], None] | None = None,
    mode: str = "vector",
    lexicon: str = "off",
    max_per_article: int | None = None,
    judge: bool | str = False,
    first_paragraph: bool = False,
    reranker=None,
    rerank_candidates: int = 20,
    rewrite: bool = False,
) -> RagAnswer:
    """Search the closest passages, have the model quote them and answer, then check everything.

    With a remote model, a question that holds personal data raises PersonalDataError before the search and
    before anything is sent (compliance_copilot.privacy). With rewrite=True, the model first adds the legal
    wording of the question (compliance_copilot.rewrite), after that guard."""
    refuse_personal_data(question, chat_model)
    terms, rewrite_seconds, rewrite_wait = [], 0.0, 0.0
    if rewrite:
        waited_before = getattr(chat_model, "waited_seconds", 0.0)
        start = time.perf_counter()
        terms = rewrite_terms(question, chat_model)
        rewrite_wait = getattr(chat_model, "waited_seconds", 0.0) - waited_before
        rewrite_seconds = time.perf_counter() - start - rewrite_wait
    start = time.perf_counter()
    found = search(question, index_dir, embedder, k=k, mode=mode, lexicon=lexicon, max_per_article=max_per_article,
                   first_paragraph=first_paragraph, reranker=reranker, rerank_candidates=rerank_candidates, extra_terms=terms)
    search_seconds = time.perf_counter() - start
    passages = fit_passages(question, found, chat_model)
    answer = answer_from_passages(question, passages, chat_model, on_text, search_seconds, found=len(found), judge=judge)
    answer.rewrite_terms, answer.rewrite_seconds = terms, rewrite_seconds
    answer.wait_seconds += rewrite_wait
    return answer


def judge_extracts(question: str, extracts: list[str], chat_model: ChatModel) -> bool | None:
    """Ask the model, in a short separate call, whether the verified extracts answer the question directly.

    True for OUI, False for NON, None if the reply is neither."""
    if not extracts:
        return False
    listed = "\n".join(f"- « {extract} »" for extract in extracts)
    messages = [
        {"role": "system", "content": JUDGE_PROMPT},
        {"role": "user", "content": f"Question : {question}\n\nExtraits :\n{listed}"},
    ]
    word = re.match(r"\W*(\w+)", chat_model.generate(messages).text)
    reply = word.group(1).upper() if word else ""
    return True if reply == "OUI" else False if reply == "NON" else None


def judge_mode(judge: bool | str | None) -> str:
    """True / False (callers before version 2) or on / off / extracts → on, off or extracts."""
    if judge is True:
        return "on"
    if judge is False or judge is None:
        return "off"
    if judge not in JUDGE_MODES:
        raise ValueError(f"contrôle de pertinence inconnu : {judge!r} (attendus : {', '.join(JUDGE_MODES)})")
    return judge


def short_label(metadata: dict) -> str:
    """'RGPD, article 37, paragraphe 2 : Titre': the source of an extract, as shown to the judge."""
    kind = "article" if metadata["unit_type"] == "article" else "annexe"
    part = f", {metadata['part']}" if metadata.get("part") else ""
    return f"{metadata['regulation']}, {kind} {metadata['number']}{part} : {metadata['title']}"


def parse_extract_verdicts(reply: str, count: int) -> list[bool] | None:
    """'1 : OUI' / '2 : NON' lines → [True, False]; a missing number counts as NON (cautious); None if no line can be read."""
    found: dict[int, bool] = {}
    for match in EXTRACT_VERDICT.finditer(reply):
        number = int(match.group(1))
        if 1 <= number <= count and number not in found:
            found[number] = match.group(2).upper() == "OUI"
    if not found:
        return None
    return [found.get(number, False) for number in range(1, count + 1)]


def judge_each_extract(question: str, extracts: list[Extract], passages: list[SearchResult], chat_model: ChatModel) -> list[bool] | None:
    """Ask the model, in one short call, whether each verified extract helps to answer the question (version 2).

    One verdict per extract, in their order; None if the reply cannot be read."""
    if not extracts:
        return []
    listed = "\n".join(
        f"{number}. ({short_label(passages[extract.passage - 1].metadata) if extract.passage else 'source inconnue'}) « {extract.text} »"
        for number, extract in enumerate(extracts, start=1)
    )
    messages = [
        {"role": "system", "content": EXTRACT_JUDGE_PROMPT},
        {"role": "user", "content": f"Question : {question}\n\nExtraits :\n{listed}"},
    ]
    return parse_extract_verdicts(chat_model.generate(messages).text, len(extracts))


def answer_from_passages(
    question: str,
    passages: list[SearchResult],
    chat_model: ChatModel,
    on_text: Callable[[str], None] | None = None,
    search_seconds: float = 0.0,
    found: int | None = None,
    system_prompt: str = SYSTEM_PROMPT,
    judge: bool | str = False,
) -> RagAnswer:
    """Have the model answer from the given passages (also used to compare models or prompts on the same passages).

    With judge=True (or "on"), a second short call checks that the verified extracts answer the question directly;
    if not, the answer is replaced by ABSTENTION. With judge="extracts" (version 2), the model judges each verified
    extract: none useful → ABSTENTION; only some → the model writes the answer again from the useful extracts alone
    (same prompt and passages, the useful extracts listed in a last message: REWRITE_REQUEST). Nothing is streamed with
    a judge, since the verdict comes last.

    If the model is still copying extracts when only ANSWER_RESERVE_TOKENS remain, the code stops it, keeps the complete
    extracts and has the model continue from « RÉPONSE : » (prefill), with the tokens left. An answer still cut ends
    with CUT_MARK.

    The personal-data guard of the remote mode runs here too: replays and comparisons of models call this function
    without answer_question."""
    refuse_personal_data(question, chat_model)
    mode = judge_mode(judge)
    stream = AnswerStream(on_text, passages) if on_text and mode == "off" else None
    messages = build_messages(question, passages, system_prompt)
    cap = chat_model.max_tokens - ANSWER_RESERVE_TOKENS
    waited_before = getattr(chat_model, "waited_seconds", 0.0)  # only an API backend waits for rate limits
    start = time.perf_counter()
    generation = chat_model.generate(messages, on_text=stream.feed if stream else None,
                                     should_stop=extracts_overrun(cap) if cap > 0 else None)
    extracts_cut = generation.stopped
    if extracts_cut:  # nothing was shown yet (the extracts are held back): the answer is streamed from a new start
        prefill = f"{complete_extracts(generation.text)}\n\nRÉPONSE :\n"
        stream = AnswerStream(on_text, passages) if stream else None
        if stream:
            stream.feed(prefill)
        answer_part = chat_model.generate(messages + [{"role": "assistant", "content": prefill}], on_text=stream.feed if stream else None,
                                          max_tokens=chat_model.max_tokens - generation.completion_tokens)
        generation = continued_generation(generation, prefill, answer_part)
    generation_wait = getattr(chat_model, "waited_seconds", 0.0) - waited_before
    generation_seconds = time.perf_counter() - start - generation_wait
    if stream:
        stream.close()
        if generation.truncated and stream.state == "answer":
            on_text(CUT_MARK)

    text, extracts, refused = finalize_answer(generation.text, passages)
    answer_written = bool(split_answer(generation.text)[1])
    judgment, judge_seconds = None, 0.0
    raw_text, shown_generation, judged_out, rewritten, foreign = generation.text, generation, [], None, []
    if mode != "off" and not refused:
        start = time.perf_counter()
        verified = [extract for extract in extracts if extract.verified]
        if mode == "on":
            judgment = judge_extracts(question, [extract.text for extract in verified], chat_model)
        else:
            verdicts = judge_each_extract(question, verified, passages, chat_model)
            if verdicts is not None:
                for extract, useful in zip(verified, verdicts):
                    extract.useful = useful
                judgment = any(verdicts)
                judged_out = [extract for extract in verified if extract.useful is False]
            if judgment and judged_out:  # write the answer again, from the useful extracts only
                useful = [extract for extract in verified if extract.useful]
                listed = "\n".join(f"- [{extract.passage}] « {extract.text} »" for extract in useful)
                rewrite = chat_model.generate(messages + [{"role": "user", "content": REWRITE_REQUEST.format(extracts=listed)}])
                shown_generation = replace(generation, text=rewrite.text, truncated=rewrite.truncated, reasoning=rewrite.reasoning)
                text, rewritten, refused = finalize_answer(rewrite.text, passages)  # verified word for word, like the first answer
                answer_written = bool(split_answer(rewrite.text)[1])
                kept = {_comparable(extract.text) for extract in useful}
                foreign = [extract for extract in rewritten if extract.verified and _comparable(extract.text) not in kept]
                raw_text = (f"{generation.text.rstrip()}\n\n[Réponse réécrite à la demande du code, avec les seuls extraits jugés "
                            f"utiles]\n{rewrite.text}")
        judge_seconds = time.perf_counter() - start - (getattr(chat_model, "waited_seconds", 0.0) - waited_before - generation_wait)
    abstained = judgment is False
    # what the shown answer rests on: the extracts of the rewritten answer, or the extracts not judged off the point
    kept_extracts = rewritten if rewritten is not None else [extract for extract in extracts if extract.useful is not False]
    if abstained:
        text = ABSTENTION
    shown = not refused and not abstained
    removed: list[str] = []
    if shown:  # same redaction as the streamed text (AnswerStream)
        text, removed = redact_adequacy_claims(text)
    citations = check_citations(text, len(passages)) if shown else CitationCheck(cited=[], unknown=[])
    cited = sorted(set(citations.cited) | {extract.passage for extract in kept_extracts if extract.verified}) if shown else []
    warnings = _warnings(
        found if found is not None else len(passages), passages, chat_model, shown_generation,
        extracts if abstained else kept_extracts,  # after an abstention, the verified extracts were found: do not say otherwise
        not shown, citations, answer_written, text,
    )
    if extracts_cut:
        warnings.insert(0, (
            f"Extraits trop longs : le code a arrêté leur recopie après {cap} tokens pour garder au moins {ANSWER_RESERVE_TOKENS} "
            "tokens à la réponse (dernier extrait raccourci ou retiré ; le passage complet est dans les sources)."
        ))
    if shown and shown_generation.truncated:  # after the checks of the text, which must not read the mark as a sentence of the answer
        text = text.rstrip() + CUT_MARK
    if abstained and mode == "extracts":
        warnings.append(
            f"Contrôle de pertinence par extrait : aucun des {len(judged_out)} extrait(s) vérifié(s) n'aide à répondre à la question. "
            "La réponse du modèle n'est pas affichée ; consultez les passages ci-dessous ou reformulez la question."
        )
    elif abstained:
        warnings.append(
            "Contrôle de pertinence : les extraits retenus ne répondent pas directement à la question. La réponse du modèle "
            "n'est pas affichée ; consultez les passages ci-dessous ou reformulez la question."
        )
    elif mode == "extracts" and not refused and judgment is None:
        warnings.append("Le contrôle de pertinence par extrait n'a pas répondu clairement (OUI ou NON par extrait) : la réponse est "
                        "affichée sans ce contrôle.")
    elif mode == "on" and not refused and judgment is None:
        warnings.append("Le contrôle de pertinence n'a pas répondu clairement (OUI ou NON) : la réponse est affichée sans ce contrôle.")
    elif judged_out and refused:
        warnings.append(
            f"Contrôle de pertinence par extrait : {len(judged_out)} extrait(s) jugé(s) hors sujet ; la réponse réécrite avec les autres "
            "n'a aucun extrait vérifié mot pour mot : elle est remplacée par un refus."
        )
    elif judged_out:
        total = len(judged_out) + sum(1 for extract in extracts if extract.useful)
        warnings.append(
            f"Contrôle de pertinence par extrait : {len(judged_out)} extrait(s) sur {total} jugé(s) hors sujet et retiré(s) ; "
            "la réponse a été réécrite avec les autres."
        )
    if foreign and not refused:
        warnings.append(
            f"La réponse réécrite recopie un extrait qui n'avait pas été jugé utile : « {_short(foreign[0].text)} »{_more(foreign)}. "
            "Vérifiez qu'il s'applique à la question."
        )
    if removed:
        # a claim may itself open with « Par conséquent »: what was removed for its own sake is what the detector recognises
        claims = [sentence for sentence in removed if is_country_adequacy_claim(sentence)]
        consequences = len(removed) - len(claims)
        warnings.append(
            "Phrase retirée de la réponse : elle disait qu'un pays a ou n'a pas de décision d'adéquation (ou de niveau de protection "
            f"adéquat), ce que les textes du copilote ne permettent pas de savoir : « {_short(claims[0])} »{_more(claims)}"
            + (f", ainsi que {consequences} phrase(s) qui en tirai(en)t la conséquence" if consequences else "") + "."
        )
    return RagAnswer(
        question=question,
        text=text,
        raw_text=raw_text,
        extracts=extracts,
        refused=refused,
        passages=passages,
        sources=build_sources(passages, cited),
        citations=citations,
        warnings=warnings,
        generation=generation,
        search_seconds=search_seconds,
        generation_seconds=generation_seconds,
        abstained=abstained,
        judgment=judgment,
        judge_seconds=judge_seconds,
        wait_seconds=getattr(chat_model, "waited_seconds", 0.0) - waited_before,
        notes=fixed_notes(passages, cited),
        extracts_cut=extracts_cut,
        found=found if found is not None else len(passages),
        rewritten_extracts=rewritten,
        truncated=shown_generation.truncated,
    )


def render_footer(answer: RagAnswer) -> str:
    """Verified extracts, sources, warnings and the legal warning, added by the code after every answer."""
    lines = []
    if answer.shown_extracts:
        lines.append("Extraits vérifiés (recopiés mot pour mot des textes) :")
        for extract in answer.shown_extracts:
            lines.append(f"  [{extract.passage}] « {extract.text} »")
        lines.append("")
    lines.append("Sources citées :")
    cited = [source for source in answer.sources if source.cited]
    if not cited:
        lines.append("  aucune")
    for source in cited:
        lines += [f"  [{source.number}] {source.label} (version du {source.version_date})", f"      {source.url}"]
    others = [source for source in answer.sources if not source.cited]
    if others:
        lines.append("Passages consultés mais non cités :")
        for source in others:
            lines += [f"  [{source.number}] {source.label}", f"      {source.url}"]
    for note in answer.notes:
        lines.append(f"Note : {note}")
    for warning in answer.warnings:
        lines.append(f"Attention : {warning}")
    lines += ["", DISCLAIMER]
    return "\n".join(lines)
