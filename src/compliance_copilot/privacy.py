"""Guard of the remote mode: a question that holds personal data is never sent to the API.

Only simple, documented regular expressions, on four kinds of data that are easy to recognise: an e-mail
address, a French phone number, an IBAN and a French social security number (NIR). Names, situations
or health facts are NOT detected: this is a safety net, not a guarantee, as the README says.
In local mode nothing leaves the computer, so nothing is blocked.

The guard lives in the core: rag.answer_question calls refuse_personal_data() first, before the search and
before any call to the API, so every entry point (scripts/ask.py, a web interface…) is protected without
having to think of it. An entry point only has to show the PersonalDataError it receives. The two functions
that scripts call directly, rag.answer_from_passages and rewrite.rewrite_terms, call it first too.

The guard fails closed: if the check itself cannot be done, whatever the reason, nothing is sent
(PersonalDataCheckError), and a model that does not clearly say it is local (remote is False) counts as remote.
"""

import re
import unicodedata
from typing import Protocol

PERSONAL_DATA = {
    # user@example.org, prenom.nom+tag@sous.domaine.fr, user @ example.org, user(at)example.org, user [arobase] example.org
    "une adresse e-mail": re.compile(r"(?i)[\w.+-]+\s?(?:@|[(\[]\s?(?:at|arobase)\s?[)\]])\s?[\w-]+(?:\.[\w-]+)+"),
    # 06 12 34 56 78, 06.12.34.56.78, 0612345678, +33 6 12 34 56 78, +33 (0)6 12 34 56 78, 0033612345678; then the same
    # with one wider separator repeated (06/12/34/56/78, 06 - 12 - 34 - 56 - 78): repeated, so that « 01/02/2026 12 » is not one;
    # 06 123 456 78; and any international number written with its + (+32 470 12 34 56)
    "un numéro de téléphone": re.compile(
        r"(?<![\d/])(?:(?:\+|00\s?)33\s?(?:\(0\)\s?)?[1-9]|0[1-9])"
        r"(?:(?:[\s.-]?\d{2}){4}|(?P<separator>\s?[/.-]\s?)\d{2}(?:(?P=separator)\d{2}){3})(?![\d/])"
        r"|(?<![\d/])0[1-9]\s\d{3}\s\d{3}\s\d{2}(?!\d)|(?<![\w+])\+[1-9](?:[\s.-]?\d){8,13}(?!\d)"
    ),
    # FR76 3000 6000 0112 3456 7890 189 (two letters, two digits, then 11 to 30 letters or digits, spaces or hyphens allowed);
    # in small letters, only the French form, with its digits: « rg37 dans leur » is not an IBAN
    "un IBAN": re.compile(
        r"\b[A-Z]{2}\d{2}(?:[\s-]?[A-Z0-9]{4}){2,7}(?:[\s-]?[A-Z0-9]{1,4})?\b"
        r"|\b(?i:fr)\d{2}(?:[\s-]?\d{4}){2}(?:[\s-]?[A-Za-z0-9]{4}){3}[\s-]?[A-Za-z0-9]{3}\b"
    ),
    # 1 85 05 78 006 084 36 : sex, year, month (01-12 or 20-99 when unknown), département (2 digits or 2A/2B),
    # commune, order number, and the optional 2-digit key
    "un numéro de sécurité sociale": re.compile(
        r"(?<!\d)[12][\s.-]?\d{2}[\s.-]?(?:0[1-9]|1[0-2]|[2-9]\d)[\s.-]?(?:\d{2}|2[ABab])[\s.-]?\d{3}[\s.-]?\d{3}(?:[\s.-]?\d{2})?(?!\d)"
    ),
}


def plain(text: str) -> str:
    """The text as the eye reads it: full-width characters (＠) made ordinary, invisible characters removed."""
    return "".join(char for char in unicodedata.normalize("NFKC", text) if unicodedata.category(char) != "Cf")


def personal_data_found(text: str) -> list[str]:
    """The kinds of personal data found in the text, in a fixed order; empty when none is found."""
    text = plain(text)
    return [kind for kind, pattern in PERSONAL_DATA.items() if pattern.search(text)]


class PersonalDataError(ValueError):
    """The question holds personal data and the model is remote: nothing was sent. str() is the message to show."""

    def __init__(self, kinds: list[str], provider: str):
        super().__init__(refusal_message(kinds, provider))
        self.kinds = kinds
        self.provider = provider


class PersonalDataCheckError(PersonalDataError):
    """The check could not be done (unexpected error) and the model is remote: nothing was sent, out of caution."""

    def __init__(self, provider: str):
        super().__init__([], provider)
        self.args = (check_failure_message(provider),)


class RemoteOrLocal(Protocol):
    remote: bool
    provider: str


def refuse_personal_data(question: str, chat_model: RemoteOrLocal) -> None:
    """Raise PersonalDataError when the model is remote and the question holds personal data, or when the check
    fails (PersonalDataCheckError); nothing otherwise. Only a model whose remote is exactly False is local."""
    if getattr(chat_model, "remote", None) is False:
        return
    provider = getattr(chat_model, "provider", "l'API distante")
    try:
        kinds = personal_data_found(question)
    except Exception as error:  # any failure: without the check, nothing may leave the computer
        raise PersonalDataCheckError(provider) from error
    if kinds:
        raise PersonalDataError(kinds, provider)


def refusal_message(kinds: list[str], provider: str) -> str:
    """Why the question was not sent, and what to do; the data itself is never repeated."""
    found = " et ".join(kinds) if len(kinds) <= 2 else ", ".join(kinds[:-1]) + " et " + kinds[-1]
    if provider.startswith("Ollama"):  # Ollama on another computer: --backend ollama would change nothing
        return (
            f"La question contient {found} : rien n'a été envoyé à {provider}, qui est un autre ordinateur. Reformulez-la sans "
            "ces données, ou lancez Ollama sur cet ordinateur (OLLAMA_BASE_URL=http://localhost:11434 dans .env)."
        )
    return (
        f"La question contient {found} : en mode distant, rien n'a été envoyé à {provider}. "
        "Reformulez-la sans ces données (par exemple « un client » plutôt que ses coordonnées), "
        "ou passez en mode local avec --backend ollama."
    )


def check_failure_message(provider: str) -> str:
    """The check failed: what happened and what to do; the question is never repeated."""
    if provider.startswith("Ollama"):
        return (
            f"Le contrôle des données personnelles n'a pas pu être fait : rien n'a été envoyé à {provider}, qui est un autre "
            "ordinateur. Réessayez, ou lancez Ollama sur cet ordinateur (OLLAMA_BASE_URL=http://localhost:11434 dans .env)."
        )
    return (
        f"Le contrôle des données personnelles n'a pas pu être fait : rien n'a été envoyé à {provider}. "
        "Réessayez, ou passez en mode local avec --backend ollama."
    )
