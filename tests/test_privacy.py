"""The guard of the remote mode: personal data is recognised by simple patterns, legal questions are not blocked."""

import pytest

from conftest import FakeChatModel

from compliance_copilot import llm, privacy, rag
from compliance_copilot.llm import OpenAICompatibleChatModel
from compliance_copilot.privacy import (
    PERSONAL_DATA,
    PersonalDataCheckError,
    PersonalDataError,
    personal_data_found,
    refusal_message,
    refuse_personal_data,
)
from compliance_copilot.rewrite import rewrite_terms


@pytest.mark.parametrize(
    ("question", "kind"),
    [
        ("Puis-je envoyer la newsletter à jean.dupont@example.org sans son accord ?", "une adresse e-mail"),
        ("Un client (prenom-nom+pro@mail.asso.fr) demande l'accès à ses données.", "une adresse e-mail"),
        ("Un adhérent joignable au 06 12 34 56 78 veut être effacé de nos fichiers.", "un numéro de téléphone"),
        ("Rappeler le +33 6 12 34 56 78 est-il de la prospection ?", "un numéro de téléphone"),
        ("Son numéro est 0612345678, puis-je le garder ?", "un numéro de téléphone"),
        ("Puis-je conserver l'IBAN FR76 3000 6000 0112 3456 7890 189 d'un donateur ?", "un IBAN"),
        ("Le RIB FR7630006000011234567890189 doit-il être chiffré ?", "un IBAN"),
        ("Un bénévole né en 1985, NIR 1 85 05 78 006 084 36, demande sa fiche.", "un numéro de sécurité sociale"),
        ("Numéro de sécurité sociale 285057800608436 : combien de temps le garder ?", "un numéro de sécurité sociale"),
        ("Corse : 1 90 12 2A 004 123 45", "un numéro de sécurité sociale"),
    ],
)
def test_each_kind_of_personal_data_is_found(question, kind):
    assert personal_data_found(question) == [kind]


def test_several_kinds_are_all_named_in_a_fixed_order():
    found = personal_data_found("Écrire à a@b.fr ou appeler le 06 12 34 56 78 ?")
    assert found == ["une adresse e-mail", "un numéro de téléphone"]
    assert list(PERSONAL_DATA) == ["une adresse e-mail", "un numéro de téléphone", "un IBAN", "un numéro de sécurité sociale"]


@pytest.mark.parametrize(
    "question",
    [
        "Dois-je désigner un DPO ?",
        "Que dit l'article 30 du règlement (UE) 2016/679 sur le registre des traitements ?",
        "L'AI Act (règlement (UE) 2024/1689) s'applique-t-il à un chatbot ?",
        "Combien de temps garder les données : 3 ans, 5 ans ou 10 ans après le dernier contact ?",
        "Une amende peut-elle atteindre 20 000 000 EUR ou 4 % du chiffre d'affaires ?",
        "Le délai de réponse est-il de 1 mois, prolongeable de 2 mois (article 12, paragraphe 3) ?",
        "Notre association compte 250 salariés et 12 000 adhérents : faut-il un registre ?",
        "La décision d'exécution (UE) 2023/1795 vaut-elle adéquation pour les États-Unis ?",
        "Puis-je filmer l'entrée du local, ouvert de 09h00 à 18h30 ?",
    ],
)
def test_ordinary_legal_questions_are_not_blocked(question):
    assert personal_data_found(question) == []


def test_refusal_message_names_the_kinds_and_the_way_out_without_the_data():
    message = refusal_message(["une adresse e-mail", "un IBAN"], "Groq")
    assert message.startswith("La question contient une adresse e-mail et un IBAN : en mode distant, rien n'a été envoyé à Groq.")
    assert "--backend ollama" in message and "@" not in message
    three = refusal_message(["une adresse e-mail", "un numéro de téléphone", "un IBAN"], "Groq")
    assert "une adresse e-mail, un numéro de téléphone et un IBAN" in three


class Remote:
    remote, provider = True, "Groq"


class Local:
    remote, provider = False, "Ollama"


def test_the_guard_refuses_only_a_remote_model_and_never_repeats_the_data():
    refuse_personal_data("Dois-je désigner un DPO ?", Remote())  # nothing to refuse
    refuse_personal_data("Écrire à a@b.fr ?", Local())  # local: nothing leaves the computer

    with pytest.raises(PersonalDataError) as error:
        refuse_personal_data("Écrire à a@b.fr ?", Remote())
    assert error.value.kinds == ["une adresse e-mail"] and error.value.provider == "Groq"
    assert str(error.value).startswith("La question contient une adresse e-mail : en mode distant, rien n'a été envoyé à Groq.")
    assert "a@b.fr" not in str(error.value)


# ---------------------------------------------------------------- the check itself fails: nothing is sent (fail closed)

QUESTION = "Dois-je désigner un DPO ?"  # holds no personal data: only the failure of the check may stop it


def broken_check(text):
    raise RuntimeError(f"unexpected failure on {text}")


def remote_fake() -> FakeChatModel:
    model = FakeChatModel(reply="EXTRAITS : aucun")
    model.remote, model.provider = True, "Groq"
    return model


def test_a_failed_check_is_a_refusal_that_says_so_without_repeating_the_question(monkeypatch):
    monkeypatch.setattr(privacy, "personal_data_found", broken_check)
    refuse_personal_data(QUESTION, Local())  # local: no check, nothing leaves the computer

    with pytest.raises(PersonalDataCheckError, match="n'a pas pu être fait : rien n'a été envoyé à Groq") as error:
        refuse_personal_data(QUESTION, Remote())
    assert isinstance(error.value, PersonalDataError)  # an interface that shows the refusal shows this one too
    assert QUESTION not in str(error.value) and "--backend ollama" in str(error.value)


def test_a_question_that_is_not_text_is_not_sent():
    with pytest.raises(PersonalDataCheckError):
        refuse_personal_data(None, Remote())


@pytest.mark.parametrize("remote", [None, "yes", 1])
def test_a_model_that_does_not_clearly_say_it_is_local_is_treated_as_remote(remote):
    class Unclear:
        provider = "API"

    model = Unclear()
    if remote is not None:
        model.remote = remote
    with pytest.raises(PersonalDataError):
        refuse_personal_data("Écrire à a@b.fr ?", model)


@pytest.mark.parametrize("send", [
    lambda model: rag.answer_question(QUESTION, None, None, model, rewrite=True, judge="extracts"),
    lambda model: rag.answer_from_passages(QUESTION, [], model, judge="extracts"),  # replays, comparison of models
    lambda model: rewrite_terms(QUESTION, model),  # comparison of searches
], ids=["answer_question", "answer_from_passages", "rewrite_terms"])
def test_no_entry_point_sends_anything_when_the_check_fails(monkeypatch, send):
    monkeypatch.setattr(privacy, "personal_data_found", broken_check)
    model = remote_fake()

    with pytest.raises(PersonalDataCheckError):
        send(model)
    assert model.requests == []


@pytest.mark.parametrize("send", [
    lambda model: rag.answer_from_passages("Écrire à a@b.fr ?", [], model),
    lambda model: rewrite_terms("Écrire à a@b.fr ?", model),
], ids=["answer_from_passages", "rewrite_terms"])
def test_every_entry_point_refuses_personal_data(send):
    model = remote_fake()

    with pytest.raises(PersonalDataError):
        send(model)
    assert model.requests == []


def test_the_real_api_client_opens_no_connection_when_the_check_fails(monkeypatch):
    opened = []
    monkeypatch.setattr(llm.urllib.request, "urlopen", lambda *args, **kwargs: opened.append(args))
    monkeypatch.setattr(privacy, "personal_data_found", broken_check)
    monkeypatch.setenv("FAKE_KEY_FOR_TESTS", "not-a-real-key")
    model = OpenAICompatibleChatModel("https://api.example.org/v1", "big-model", "FAKE_KEY_FOR_TESTS")

    with pytest.raises(PersonalDataCheckError):
        rag.answer_question(QUESTION, None, None, model, rewrite=True)
    assert opened == []
