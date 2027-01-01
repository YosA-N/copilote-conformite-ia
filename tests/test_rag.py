"""Offline tests for the answer pipeline, with the fake embedding model and the fake language model."""

import dataclasses

import pytest
from conftest import FakeChatModel

from compliance_copilot.config import Settings, judge_setting
from compliance_copilot.index import SearchResult, search
from compliance_copilot.llm import Generation
from compliance_copilot.rag import (
    ABSTENTION,
    ANSWER_RESERVE_TOKENS,
    CUT_MARK,
    DISCLAIMER,
    REFUSAL,
    SYSTEM_PROMPT,
    AnswerStream,
    CitationStream,
    Extract,
    answer_from_passages,
    answer_question,
    build_messages,
    check_citations,
    complete_extracts,
    extracts_overrun,
    flipped_negations,
    found_word_for_word,
    incomplete_case_lists,
    inverted_rules,
    judge_extracts,
    judge_mode,
    normalize_citations,
    other_actor_duties,
    parse_extract_verdicts,
    parse_extracts,
    quotes_not_in_extracts,
    render_footer,
    support_ratio,
    unbacked_absence_claims,
    unnamed_regulations,
    unquoted_exceptions,
    unsupported_sentences,
    uses_tu,
)

QUESTION = "Dois-je désigner un délégué ?"
# a sentence of article 37 of the GDPR, as it appears in tests/fixtures/gdpr_sample.xhtml
ARTICLE_37 = "Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données"
GOOD_REPLY = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nOui, dans certains cas [1b]."
CLEAN_REFUSAL = f"EXTRAITS : aucun\n\nRÉPONSE : {REFUSAL}"


@pytest.fixture
def passages(index_dir, fake_embedder):
    """Three passages; the first one is article 37 of the GDPR."""
    found = search("désignation délégué", index_dir, fake_embedder, k=3)
    assert found[0].id == "gdpr:art_37"
    return found


# ---------------------------------------------------------------- prompt and citations


def test_prompt_gives_the_rules_and_numbers_the_passages_in_order(passages):
    system, user = build_messages(QUESTION, passages)

    assert system["role"] == "system" and system["content"] == SYSTEM_PROMPT
    for rule in (
        "UNIQUEMENT", "N'inventez jamais", "EXTRAITS :", "RÉPONSE :", "mot pour mot", REFUSAL,
        "Exemple de forme (contenu fictif)",  # shows where the [n] go
        "les passages trouvés ne traitent pas de ce point",  # no "aucune obligation" from silence
        "Répondez à chaque partie de la question",
        "Vouvoyez toujours",
        "recopiez-les mot pour mot entre « »",  # exceptions and conditions are never reworded
        "qui est visé",  # provider, deployer, controller…
        "Ne réunissez jamais sous un même nom deux obligations de textes différents",
        "reprenez-les tous dans la réponse",  # lists of cases a), b), c)…
        "six extraits au plus",
        ABSTENTION,  # a neighbouring subject is not a direct answer (session 6)
    ):
        assert rule in SYSTEM_PROMPT
    assert not SYSTEM_PROMPT.startswith("Tu ")  # the prompt itself says "vous" to the model
    assert user["content"].startswith("Passages :\n\n[1] RGPD — règlement (UE) 2016/679 — Article 37")
    assert user["content"].index("[1] ") < user["content"].index("[2] ") < user["content"].index("[3] ")
    assert user["content"].endswith(f"Question : {QUESTION}")


def test_citation_variants_are_written_as_plain_numbers():
    text = "Oui [1b], voir [2, 3c] et [1][2]. Mais [sic] et [lien](https://exemple.fr) ne changent pas."

    assert normalize_citations(text) == "Oui [1], voir [2, 3] et [1][2]. Mais [sic] et [lien](https://exemple.fr) ne changent pas."


def test_streamed_citations_are_normalised_even_when_cut_in_pieces():
    shown = []
    stream = CitationStream(shown.append)

    for piece in ["Oui [", "1", "b] et [2", "c]. Fin"]:
        stream.feed(piece)
    stream.close()

    assert "".join(shown) == "Oui [1] et [2]. Fin"


def test_citation_check_finds_unknown_passages():
    check = check_citations("Oui [1]. Selon [9], non [2, 3].", passage_count=5)

    assert check.cited == [1, 2, 3]
    assert check.unknown == [9]


# ---------------------------------------------------------------- verified extracts


def test_word_for_word_check_tolerates_only_spacing_quotes_case_and_ellipsis():
    law = "Le responsable du traitement l’informe  de la prolongation et des motifs du report dans un délai d'un mois."

    assert found_word_for_word("le responsable du traitement l'informe de la prolongation", law)  # case, ’, spaces
    assert found_word_for_word("Le responsable du traitement … dans un délai d'un mois.", law)  # skipped part
    assert not found_word_for_word("Le responsable du traitement l'informe de la prolongation dans un délai de deux mois", law)
    assert not found_word_for_word("dans un délai d'un mois … Le responsable du traitement", law)  # wrong order
    assert not found_word_for_word("un délai d'un mois", law)  # too short to prove anything


GDPR_10 = (
    "Le traitement des données à caractère personnel relatives aux condamnations pénales et aux infractions ou aux mesures "
    "de sûreté connexes fondé sur l’article 6, paragraphe 1, ne peut être effectué que sous le contrôle de l’autorité publique, "
    "ou si le traitement est autorisé par le droit de l’Union ou par le droit d’un État membre qui prévoit des garanties "
    "appropriées pour les droits et libertés des personnes concernées. Tout registre complet des condamnations pénales ne peut "
    "être tenu que sous le contrôle de l’autorité publique."
)


def test_corner_brackets_are_tolerated_but_a_misspelt_word_is_not():
    """q38, remote, session 7 ter: the extracts were written between 「 」 (and one with a typo, « autoriture »)."""
    part = (
        "EXTRAISTS :\n"
        "- [1] 「 Le traitement des données à caractère personnel relatives aux condamnations pénales et aux infractions … "
        "ne peut être effectué que sous le contrôle de l’autoriture publique, … »\n"
        "- [1] 「 … ou si le traitement est autorisé par le droit de l’Union ou par le droit d’un État membre qui prévoit des "
        "garanties appropriées pour les droits et libertés des personnes concernées. »\n"
        "- [1] 『Tout registre complet des condamnations pénales ne peut être tenu que sous le contrôle de l’autorité publique.』\n"
    )

    extracts = parse_extracts(part)
    assert [text[0] for _, text in extracts] == ["L", "…", "T"]  # the opening brackets are dropped
    verified = [found_word_for_word(text, GDPR_10) for _, text in extracts]
    assert verified == [False, True, True]  # « autoriture » is not in the law: the typo stays rejected
    assert found_word_for_word("「le contrôle de l’autorité publique」, ou si le traitement est autorisé", GDPR_10)


def test_extracts_are_read_with_their_passage_number_and_inner_quotes():
    part = (
        "**EXTRAITS :**\n"
        "[1] *« «données à caractère personnel», toute information se rapportant à une personne physique »*\n"
        "- [2] « une phrase écrite\n  sur deux lignes »\n"
        "- « sans numéro de passage »\n"
        "---"
    )

    assert parse_extracts(part) == [
        (1, "«données à caractère personnel», toute information se rapportant à une personne physique"),
        (2, "une phrase écrite … sur deux lignes"),  # each line must be found as written, in order
        (None, "sans numéro de passage"),
    ]


def test_verified_extract_keeps_the_answer(passages):
    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=GOOD_REPLY))

    assert not answer.refused
    assert answer.text == "Oui, dans certains cas [1]."
    assert [(extract.passage, extract.verified) for extract in answer.extracts] == [(1, True)]
    assert answer.warnings == []
    assert f"[1] « {ARTICLE_37} »" in render_footer(answer)


def test_answer_without_verified_extract_is_replaced_by_the_refusal(passages):
    paraphrase = "EXTRAITS :\n- [1] « Les associations doivent toujours désigner un délégué à la protection des données »\n\nRÉPONSE :\nOui, toujours [1]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=paraphrase))

    assert answer.refused and answer.text == REFUSAL
    assert any("remplacée par un refus" in warning for warning in answer.warnings)
    assert not any(source.cited for source in answer.sources)


def test_extract_attributed_to_the_wrong_passage_is_rejected(passages):
    wrong_number = f"EXTRAITS :\n- [2] « {ARTICLE_37} »\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nOui [1]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=wrong_number))

    assert [extract.verified for extract in answer.extracts] == [False, True]
    assert any("introuvable(s) mot pour mot dans le passage cité ([2])" in warning for warning in answer.warnings)


def test_clean_refusal_of_an_off_topic_question_gets_no_citation_warning(passages):
    answer = answer_from_passages("Quel est le taux de TVA ?", passages, FakeChatModel(reply=CLEAN_REFUSAL))

    assert answer.refused and answer.text == REFUSAL
    assert answer.warnings == []
    assert "Attention" not in render_footer(answer)


def test_extract_copied_on_several_lines_is_checked_line_by_line(passages):
    lines = f"EXTRAITS :\n[1] {ARTICLE_37} lorsque:\nle traitement est effectué par une autorité publique ou un organisme public\n\nRÉPONSE :\nOui [1]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=lines))

    assert [extract.verified for extract in answer.extracts] == [True]


def test_answer_missing_after_verified_extracts_is_explained(passages):
    cut = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n"  # the model stopped before writing its answer

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=cut, truncated=True))

    assert answer.refused and answer.text == REFUSAL
    assert any("n'a pas rédigé de réponse" in warning for warning in answer.warnings)
    assert not any("Aucun des" in warning for warning in answer.warnings)  # its extract was verified


def test_citation_without_verified_extract_is_reported(passages):
    reply = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nOui [1], et aussi selon [2]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=reply))

    assert any("cite [2] sans extrait vérifié" in warning for warning in answer.warnings)


def test_stream_shows_the_answer_only_after_its_extracts_are_verified(passages):
    shown = []
    stream = AnswerStream(shown.append, passages)

    for start in range(0, len(GOOD_REPLY), 4):
        stream.feed(GOOD_REPLY[start : start + 4])
        if "RÉPONSE" not in GOOD_REPLY[: start + 4]:
            assert shown == []  # nothing is shown while the extracts are being written
    stream.close()

    assert "".join(shown) == "Oui, dans certains cas [1]."


def test_stream_shows_the_refusal_when_no_extract_is_verified(passages):
    shown = []
    stream = AnswerStream(shown.append, passages)

    for piece in ["EXTRAITS :\n- [1] « une phrase inventée de toutes pièces »\n\nRÉP", "ONSE :\nOui, toujours", " [1]."]:
        stream.feed(piece)
    stream.close()

    assert "".join(shown) == REFUSAL


# ---------------------------------------------------------------- checks of the answer text

# Sentences of the law, as they appear in the corpus
AI_ACT_18 = (
    "Pendant une période prenant fin 10 ans après la mise sur le marché ou la mise en service du système d'IA "
    "à haut risque, le fournisseur tient à la disposition des autorités nationales compétentes"
)
AI_ACT_ANNEX_3_POINT_4 = (
    "systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier "
    "pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats"
)
AI_ACT_26 = (
    "Les déployeurs de systèmes d'IA à haut risque prennent des mesures techniques et organisationnelles appropriées "
    "afin de garantir qu'ils utilisent ces systèmes conformément aux notices d'utilisation accompagnant les systèmes"
)
AI_ACT_50 = (
    "Les déployeurs d'un système d'IA qui génère ou manipule des textes publiés dans le but d'informer le public sur "
    "des questions d'intérêt public indiquent que le texte a été généré ou manipulé par une IA."
)

# Non-regression: wrong sentences really written by the copilot (eval/answers_v0.md and answers_v1.md),
# with the extracts they relied on. The checks must keep flagging them.
KNOWN_WRONG = {
    "q03 v0, durée inventée": (
        "D'après le RGPD, vous devez conserver les données de vos clients ou adhérents pendant une durée maximale "
        "de 10 ans après la fin de leur relation avec votre association ou entreprise",
        [AI_ACT_18],
    ),
    "q09 v0, interdiction inventée": (
        "Non, vous ne pouvez pas utiliser une IA pour trier des CV dans le cadre d'un système d'IA à haut risque",
        [AI_ACT_ANNEX_3_POINT_4],
    ),
    "q10 v1, absence d'obligation inventée": (
        "Aucune obligation n'est énoncée pour l'usage privé ou interne par des salariés ou bénévoles, sauf si des contenus sont publiés.",
        [AI_ACT_26, AI_ACT_50],
    ),
}


@pytest.mark.parametrize("case", KNOWN_WRONG)
def test_known_wrong_sentences_are_flagged_as_unsupported(case):
    sentence, extracts = KNOWN_WRONG[case]

    assert support_ratio(sentence, extracts) < 0.35
    assert unsupported_sentences(sentence, extracts) == [sentence]


@pytest.mark.parametrize("case", ["q09 v0, interdiction inventée", "q10 v1, absence d'obligation inventée"])
def test_known_absence_claims_without_negative_extract_are_flagged(case):
    sentence, extracts = KNOWN_WRONG[case]

    assert unbacked_absence_claims(sentence, extracts) == [sentence]


def test_absence_claim_backed_by_a_negative_extract_is_accepted():
    negative = "Les paragraphes 1 et 2 ne s'appliquent pas dans la mesure où ce traitement est nécessaire au respect d'une obligation légale."

    assert unbacked_absence_claims("Cette obligation ne s'applique pas si le traitement est imposé par la loi.", [negative]) == []
    # the wording asked by the prompt speaks of the passages, not of the law
    assert unbacked_absence_claims("Les passages trouvés ne traitent pas de ce point pour les bénévoles.", [AI_ACT_26]) == []
    assert unbacked_absence_claims("Ce point n'est pas précisé dans les passages trouvés pour les bénévoles.", [AI_ACT_26]) == []


def test_sentence_close_to_the_extracts_is_supported():
    close = "Le responsable du traitement et le sous-traitant désignent un délégué à la protection des données dans ces cas."

    assert unsupported_sentences(close, [ARTICLE_37]) == []


def test_tutoiement_is_detected_but_not_inside_ordinary_words():
    assert uses_tu("Tu dois tenir un registre.")
    assert uses_tu("Vous pouvez demander une copie de tes données.")
    assert uses_tu("Le responsable doit t'informer.")
    assert not uses_tu("Vous devez tenir un registre : l'état et le statut de vos traitements y figurent.")


def test_answer_without_citation_but_close_to_its_extracts_gets_no_alert(passages):
    reply = (
        f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\n"
        "Oui : le responsable du traitement et le sous-traitant désignent un délégué à la protection des données dans certains cas."
    )

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=reply))

    assert answer.warnings == []


def test_answer_without_citation_and_with_an_invented_sentence_gets_an_alert(passages):
    reply = (
        f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\n"
        "Oui, toutes les associations doivent nommer chaque année un référent informatique bénévole."
    )

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=reply))

    assert any("ne reprend pas les extraits vérifiés" in warning for warning in answer.warnings)


def test_absence_claim_and_tutoiement_are_reported(passages):
    reply = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nTu n'as rien à faire : il n'y a aucune obligation de désigner un délégué [1]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=reply))

    assert any("absence ou une impossibilité" in warning for warning in answer.warnings)
    assert any("tutoie" in warning for warning in answer.warnings)


# ---------------------------------------------------------------- exceptions, quotes, lists and roles (session 5 ter)

# Texts of the law, as they appear in the corpus
AI_ACT_50_1 = (
    "Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient "
    "conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un "
    "système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et "
    "raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation."
)
AI_ACT_4 = (
    "Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise "
    "de l'IA par leur personnel"
)
GDPR_30_5 = (
    "Les obligations visées aux paragraphes 1 et 2 ne s'appliquent pas à une entreprise ou à une organisation comptant moins "
    "de 250 employés, sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des "
    "libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières "
    "de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations "
    "pénales et à des infractions visées à l'article 10."
)
GDPR_37_1 = (
    "RGPD — règlement (UE) 2016/679 — Article 37 : Désignation du délégué à la protection des données\n\n"
    "1. Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque:\n"
    "a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions agissant "
    "dans l'exercice de leur fonction juridictionnelle;\n"
    "b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement qui, "
    "du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique à grande "
    "échelle des personnes concernées; ou\n"
    "c) les activités de base du responsable du traitement ou du sous-traitant consistent en un traitement à grande échelle "
    "de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des "
    "condamnations pénales et à des infractions visées à l’article 10.\n"
    "2. Un groupe d'entreprises peut désigner un seul délégué à la protection des données."
)
GDPR_30_1 = (
    "RGPD — règlement (UE) 2016/679 — Article 30 : Registre des activités de traitement\n\n"
    "1. Chaque responsable du traitement tient un registre des activités de traitement. Ce registre comporte toutes les informations suivantes:\n"
    "a) le nom et les coordonnées du responsable du traitement;\n"
    "b) les finalités du traitement;\n"
    "c) une description des catégories de personnes concernées."
)
DPO_ANNOUNCEMENT = "Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque: …"


def passage(text: str, regulation: str = "RGPD") -> SearchResult:
    metadata = {
        "regulation": regulation, "regulation_ref": "règlement de test", "unit_type": "article", "number": "1", "part": None,
        "title": "Test", "source_url": "https://eur-lex.europa.eu/test", "version_date": "2026-07-27",
    }
    return SearchResult(rank=1, score=0.5, id="test", text=text, metadata=metadata)


def verified(text: str, number: int = 1) -> Extract:
    return Extract(number=number, text=text, verified=True, passage=number)


# Non-regression: wrong answers really written by the copilot with the v2 prompt (eval/answers_v2.md and
# the 32-question comparison of session 5 bis). The checks must keep flagging them.
Q08_V2 = (
    "Oui, votre chatbot doit dire aux clients qu’il est une IA [1], sauf si cela ne ressort pas clairement du point de vue "
    "d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et "
    "du contexte d’utilisation."
)
Q01_V2 = (
    "Oui, vous devez désigner un délégué à la protection des données [1], sauf si vous n'effectuez pas de traitement relevant "
    "des cas précis mentionnés dans les points a), b) ou c) de ce paragraphe, ou si le droit de l'Union ou d'un État membre "
    "ne vous oblige pas à le faire [1]."
)
Q10_V2 = (
    "Vous devez informer les personnes concernées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement "
    "du point de vue d’une personne physique normalement informée [1]."
)
Q07_V2 = (
    "Enfin, une AIPD doit être effectuée en application de l'article 35, paragraphe 4, lorsque l'autorité de contrôle envisage "
    "d'adopter une liste d'opérations de traitement concernées [2]."
)
Q02_V2 = (
    "Cependant, cette obligation ne s’applique pas à une entreprise ou organisation comptant moins de 250 employés, sauf si le "
    "traitement comporte un risque pour les droits et libertés des personnes concernées, s’il n’est pas occasionnel ou s’il "
    "porte sur des catégories particulières de données ou des données relatives à des condamnations pénales [1]."
)


def test_q08_v2_inverted_exception_is_flagged():
    flips = flipped_negations(Q08_V2, [AI_ACT_50_1])

    assert len(flips) == 1 and flips[0].startswith("sauf si cela ne ressort pas clairement")


AI_ACT_5_1_F = (
    "la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions "
    "d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du "
    "système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité"
)
AI_ACT_5_PASSAGE = (
    "AI Act — règlement (UE) 2024/1689 — Article 5 : Pratiques interdites en matière d’IA\n\n"
    "1. Les pratiques en matière d’IA suivantes sont interdites:\n"
    f"f) {AI_ACT_5_1_F};\n"
    "g) la mise sur le marché de systèmes de catégorisation biométrique;"
)
# Non-regression (session 6): the q24 answer of the v4 comparison, which allows what article 5 forbids
Q24_V4 = (
    "Oui, vous avez le droit d’utiliser une IA qui analyse les émotions de vos salariés, à condition que l’utilisation ne soit "
    "pas destinée à être mise en place ou mise sur le marché pour des raisons autres que médicales ou de sécurité [2]."
)


def test_q24_v4_inverted_exception_is_flagged():
    passages = [passage("autre texte", "AI Act"), passage(AI_ACT_5_PASSAGE, "AI Act")]
    extracts = [verified(AI_ACT_5_1_F, 2)]

    assert flipped_negations(Q24_V4, [AI_ACT_5_1_F])  # « ne … pas » and « autres que » added
    assert inverted_rules(Q24_V4, extracts, passages)  # « vous avez le droit » where the list says « sont interdites »


def test_inversions_without_ne_pas_are_flagged():
    for answer in (
        "Vous ne pouvez pas l'utiliser au travail, sauf lorsque l'utilisation est destinée à des raisons autres que médicales ou de sécurité.",
        "Vous ne pouvez pas l'utiliser au travail, sauf lorsque l'utilisation du système est destinée à être mise en place hors raisons médicales.",
    ):
        assert flipped_negations(answer, [AI_ACT_5_1_F]), answer


def test_faithful_q24_answer_is_not_flagged():
    faithful = (
        "Non, vous n’avez pas le droit d’utiliser une IA qui analyse les émotions de vos salariés sur le lieu de travail, sauf si "
        "l’utilisation est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité [2]."
    )
    passages = [passage("autre texte", "AI Act"), passage(AI_ACT_5_PASSAGE, "AI Act")]

    assert flipped_negations(faithful, [AI_ACT_5_1_F]) == []
    assert inverted_rules(faithful, [verified(AI_ACT_5_1_F, 2)], passages) == []


def test_exception_repeated_with_the_same_meaning_is_not_flagged():
    assert flipped_negations(Q02_V2, [GDPR_30_5]) == []  # a longer exception, but no negation added or dropped
    assert flipped_negations(Q10_V2, [AI_ACT_50_1]) == []


def test_q01_v2_list_of_cases_and_invented_exception_are_flagged():
    passages = [passage(GDPR_37_1)]
    extracts = [verified(DPO_ANNOUNCEMENT)]

    assert incomplete_case_lists(Q01_V2, extracts, passages) == [(1, 0, 3)]
    invented = unquoted_exceptions(Q01_V2, [DPO_ANNOUNCEMENT])
    assert len(invented) == 1 and invented[0].startswith("sauf si vous n'effectuez pas de traitement")


def test_list_of_cases_repeated_in_full_or_announced_as_partial_is_accepted():
    passages = [passage(GDPR_37_1)]
    extracts = [verified(DPO_ANNOUNCEMENT)]
    full = (
        "Vous devez désigner un délégué lorsque le traitement est effectué par une autorité publique ou un organisme public, "
        "lorsque vos activités de base exigent un suivi régulier et systématique à grande échelle des personnes concernées, "
        "ou lorsqu'elles consistent en un traitement à grande échelle de catégories particulières de données [1]."
    )
    partial = "Vous devez désigner un délégué, parmi d'autres cas, lorsque le traitement est effectué par une autorité publique [1]."

    assert incomplete_case_lists(full, extracts, passages) == []
    assert incomplete_case_lists(partial, extracts, passages) == []


def test_list_of_contents_is_not_a_list_of_cases():
    extracts = [verified("Ce registre comporte toutes les informations suivantes: …")]

    assert incomplete_case_lists("Le registre indique les finalités du traitement [1].", extracts, [passage(GDPR_30_1)]) == []


def test_q10_v2_provider_duty_presented_as_yours_is_flagged():
    assert other_actor_duties(Q10_V2, [verified(AI_ACT_50_1)]) == [Q10_V2.replace(" [1]", "")]
    # article 4 speaks to providers and deployers: the deployer may be told "vous devez"
    assert other_actor_duties("Vous devez prendre des mesures pour favoriser la maîtrise de l'IA par votre personnel [1].", [verified(AI_ACT_4)]) == []
    # naming the provider is enough
    assert other_actor_duties("Les fournisseurs doivent informer les personnes qu'elles parlent à une IA [1].", [verified(AI_ACT_50_1)]) == []


def test_q07_v2_sentence_without_its_regulation_is_flagged_in_a_mixed_answer():
    passages = [passage(GDPR_37_1, "AI Act"), passage(GDPR_30_1, "RGPD")]  # only the metadata matter here
    extracts = [verified(DPO_ANNOUNCEMENT, 1), verified("Ce registre comporte toutes les informations suivantes: …", 2)]

    assert unnamed_regulations(Q07_V2, extracts, passages) == [Q07_V2.replace(" [2]", "")]
    assert unnamed_regulations(Q07_V2, extracts[1:], passages) == []  # one regulation only: nothing to tell apart


def test_quotes_must_come_from_the_verified_extracts():
    exact = "Vous devez informer les personnes, « sauf si cela ressort clairement du point de vue d’une personne physique » [1]."
    wrong = "Vous devez informer les personnes, « sauf si cela ne ressort pas clairement » [1]."

    assert quotes_not_in_extracts(exact, [AI_ACT_50_1]) == []
    assert unquoted_exceptions(exact, [AI_ACT_50_1]) == []  # an exception between « » is checked as a quote
    assert quotes_not_in_extracts(wrong, [AI_ACT_50_1]) == ["sauf si cela ne ressort pas clairement"]
    # the wordings asked by the prompt are not quotes of the law
    assert quotes_not_in_extracts("Sur ce point, « les passages trouvés ne traitent pas de ce point ».", [AI_ACT_50_1]) == []


def test_q08_v2_answer_gets_the_new_alerts():
    reply = f"EXTRAITS :\n- [1] « {AI_ACT_50_1} »\n\nRÉPONSE :\n{Q08_V2}"

    answer = answer_from_passages("Mon chatbot doit-il dire qu'il est une IA ?", [passage(AI_ACT_50_1, "AI Act")], FakeChatModel(reply=reply))

    assert any("change le sens d'une condition ou d'une exception" in warning for warning in answer.warnings)
    assert any("sans nommer cet acteur" in warning for warning in answer.warnings)
    assert not any("formule une exception" in warning for warning in answer.warnings)  # the flip is reported once


# ---------------------------------------------------------------- relevance check by the model (session 6)


class ScriptedChatModel(FakeChatModel):
    """Answers the first call with the reply, then the judge's calls with the given verdicts."""

    def __init__(self, reply: str, verdicts: list[str]):
        super().__init__(reply=reply)
        self.verdicts = list(verdicts)
        self.calls: list[list[dict]] = []

    def generate(self, messages, on_text=None, **options) -> Generation:
        self.calls.append(messages)
        if len(self.calls) == 1:
            return super().generate(messages, on_text, **options)
        return Generation(self.verdicts.pop(0), prompt_tokens=50, completion_tokens=1, seconds=0.1, tokens_per_second=10.0, truncated=False)


def test_judge_verdicts_are_parsed():
    for verdict, expected in (("OUI", True), ("Non.", False), ("**NON**", False), ("oui, ils répondent", True), ("Peut-être", None)):
        model = ScriptedChatModel("", [verdict])
        model.calls.append([])  # skip the answer call: the next call is the judge's
        assert judge_extracts(QUESTION, [ARTICLE_37], model) is expected, verdict
        system, user = model.calls[-1]
        assert "OUI ou NON" in system["content"] and ARTICLE_37 in user["content"] and QUESTION in user["content"]


def test_judge_no_replaces_the_answer_by_an_abstention_and_keeps_the_sources(passages):
    model = ScriptedChatModel(GOOD_REPLY, ["NON"])

    answer = answer_from_passages(QUESTION, passages, model, judge=True)

    assert answer.abstained and answer.judgment is False and not answer.refused
    assert answer.text == ABSTENTION
    assert len(answer.sources) == len(passages) and not any(source.cited for source in answer.sources)
    assert any("Contrôle de pertinence" in warning for warning in answer.warnings)
    footer = render_footer(answer)
    assert "Extraits vérifiés" not in footer and "Passages consultés mais non cités" in footer
    assert "Oui, dans certains cas" in answer.raw_text  # the model's answer stays in the raw text


def test_judge_yes_keeps_the_answer(passages):
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(GOOD_REPLY, ["OUI"]), judge=True)

    assert not answer.abstained and answer.judgment is True
    assert answer.text.startswith("Oui, dans certains cas")
    assert not any("pertinence" in warning for warning in answer.warnings)


def test_unclear_judge_keeps_the_answer_with_a_warning(passages):
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(GOOD_REPLY, ["Peut-être"]), judge=True)

    assert not answer.abstained and answer.judgment is None
    assert any("n'a pas répondu clairement" in warning for warning in answer.warnings)


def test_judge_is_not_asked_after_a_refusal_nor_when_disabled(passages):
    refusal = ScriptedChatModel(CLEAN_REFUSAL, ["NON"])
    answer_from_passages(QUESTION, passages, refusal, judge=True)
    disabled = ScriptedChatModel(GOOD_REPLY, ["NON"])
    answer = answer_from_passages(QUESTION, passages, disabled, judge=False)

    assert len(refusal.calls) == 1 and len(disabled.calls) == 1
    assert answer.judgment is None and not answer.abstained


def test_nothing_is_streamed_before_the_verdict_of_the_judge(passages):
    shown: list[str] = []

    answer_from_passages(QUESTION, passages, ScriptedChatModel(GOOD_REPLY, ["NON"]), on_text=shown.append, judge=True)

    assert shown == []


class WaitingChatModel(ScriptedChatModel):
    """Like an API backend: each call first « waits » for the rate limits (counted in waited_seconds)."""

    waited_seconds = 0.0

    def generate(self, messages, on_text=None, **options):
        self.waited_seconds += 30.0
        return super().generate(messages, on_text, **options)


def test_rate_limit_waits_are_not_counted_as_generation_time(passages):
    answer = answer_from_passages(QUESTION, passages, WaitingChatModel(GOOD_REPLY, ["OUI"]), judge=True)

    assert answer.wait_seconds == 60.0  # answer and judge
    assert answer.generation_seconds < 5 and answer.judge_seconds < 5


# ---------------------------------------------------------------- whole answer


def test_sources_come_from_the_metadata_not_from_the_model(passages):
    reply = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nSelon l'article 99 du règlement, oui [1]."

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=reply))

    first = answer.sources[0]
    assert first.cited and first.number == 1
    assert first.label == "RGPD — règlement (UE) 2016/679, article 37 : Désignation du délégué à la protection des données"
    assert first.url.endswith("#art_37") and first.version_date == "2016-05-04"
    assert not any("99" in source.label for source in answer.sources)
    assert [source.cited for source in answer.sources] == [True, False, False]


def test_every_answer_gets_the_legal_warning(index_dir, fake_embedder):
    for reply in [GOOD_REPLY, CLEAN_REFUSAL, "Réponse sans aucun format."]:
        answer = answer_question(QUESTION, index_dir, fake_embedder, FakeChatModel(reply=reply))
        assert render_footer(answer).endswith(DISCLAIMER)
    assert DISCLAIMER.startswith("Information, pas un conseil juridique")


def test_truncated_answer_is_reported(passages):
    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=GOOD_REPLY, truncated=True))

    assert any("Réponse coupée" in warning and "700" in warning for warning in answer.warnings)
    assert "Attention : Réponse coupée" in render_footer(answer)


class ReasoningChatModel(FakeChatModel):
    """Like an API model that reasons before answering: the reasoning comes back apart from the text."""

    def generate(self, messages, on_text=None, **options) -> Generation:
        return dataclasses.replace(super().generate(messages, on_text, **options), reasoning="je pèse chaque mot " * 25)


def test_truncation_by_the_reasoning_is_reported_with_its_size(passages):
    answer = answer_from_passages(QUESTION, passages, ReasoningChatModel(reply=GOOD_REPLY, truncated=True))

    warning = next(w for w in answer.warnings if "Réponse coupée" in w)
    assert "raisonnement" in warning and "environ 100 mots" in warning


# ---------------------------------------------------------------- room kept for the answer (eval/results_v8.md)

# Article 37, § 1 of the test corpus copied as one long extract, as the local model did with lists (e17 of exam 2)
POINT_A = ("a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions "
           "agissant dans l'exercice de leur fonction juridictionnelle;")
POINT_B = ("b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement "
           "qui, du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique "
           "à grande échelle des personnes concernées;")
LONG_EXTRACTS = f"EXTRAITS :\n- [1] « {ARTICLE_37} lorsque: {POINT_A} {POINT_B} »\n\nRÉPONSE :\nOui [1]."
ANSWER_AFTER_STOP = "Oui : vous devez désigner un délégué à la protection des données dans ces cas [1]."


def stopping_model(**options) -> FakeChatModel:
    """A model whose answer limit leaves room for the extracts only up to the middle of point b)."""
    cap = (LONG_EXTRACTS.index("b) les activités") + 30) // 3  # in pieces of 3 characters
    return FakeChatModel(max_tokens=ANSWER_RESERVE_TOKENS + cap, replies=[LONG_EXTRACTS, ANSWER_AFTER_STOP], **options)


def test_unfinished_last_extract_is_cut_after_its_last_complete_point():
    written = f"EXTRAITS :\n- [2] « {ARTICLE_37}. »\n- [1] « {ARTICLE_37} lorsque: {POINT_A} b) les activités de"

    kept = complete_extracts(written)

    assert kept == f"EXTRAITS :\n- [2] « {ARTICLE_37}. »\n- [1] « {ARTICLE_37} lorsque: {POINT_A} … »"


def test_cut_never_stops_on_a_paragraph_number():
    written = "- [4] « 1. La conception permet un contrôle effectif. 2. Le contrôle humain vise à prévenir les risques. 3. Les mesures de"

    assert complete_extracts(written) == "- [4] « 1. La conception permet un contrôle effectif. 2. Le contrôle humain vise à prévenir les risques. … »"


def test_unfinished_extract_too_short_to_prove_anything_is_dropped():
    written = f"EXTRAITS :\n- [1] « {ARTICLE_37}. »\n- [2] « Les fournisseurs informent l'autorité"

    assert complete_extracts(written) == f"EXTRAITS :\n- [1] « {ARTICLE_37}. »"


def test_closed_extracts_are_kept_and_a_header_begun_after_them_is_dropped():
    written = f"EXTRAITS :\n- [1] « {ARTICLE_37} »[1]\n- [3] « {POINT_A} »\n\nRÉPO"

    assert complete_extracts(written) == f"EXTRAITS :\n- [1] « {ARTICLE_37} »[1]\n- [3] « {POINT_A} »"


def test_overrun_stops_only_when_the_answer_has_not_started():
    stop = extracts_overrun(10)

    assert not stop("EXTRAITS :\n- [1] « …", 9)
    assert stop("EXTRAITS :\n- [1] « …", 10)
    assert not stop("EXTRAITS :\n- [1] « … »\n\nRÉPONSE :\nOui", 50)


def test_extracts_too_long_are_stopped_and_the_answer_is_asked_with_the_tokens_left(passages):
    model = stopping_model()

    answer = answer_from_passages(QUESTION, passages, model)

    assert len(model.requests) == 2 and answer.extracts_cut
    cap = model.max_tokens - ANSWER_RESERVE_TOKENS
    first, second = model.requests
    assert first["should_stop"] is not None and first["max_tokens"] is None
    prefill = second["messages"][-1]
    assert prefill["role"] == "assistant" and prefill["content"].endswith("juridictionnelle; … »\n\nRÉPONSE :\n")
    assert second["messages"][:-1] == first["messages"]  # same prompt, continued after the extracts
    assert second["max_tokens"] == model.max_tokens - cap == ANSWER_RESERVE_TOKENS
    assert not answer.refused and answer.text == ANSWER_AFTER_STOP
    assert [extract.verified for extract in answer.extracts] == [True]
    assert answer.extracts[0].text.endswith("juridictionnelle; …")
    assert answer.raw_text == prefill["content"] + ANSWER_AFTER_STOP
    assert answer.generation.completion_tokens == cap + 10 and answer.generation.stopped
    assert answer.warnings[0].startswith(f"Extraits trop longs : le code a arrêté leur recopie après {cap} tokens")
    assert not any("Réponse coupée" in warning for warning in answer.warnings)


def test_answer_streamed_after_a_stop_shows_only_the_answer(passages):
    shown: list[str] = []

    answer = answer_from_passages(QUESTION, passages, stopping_model(), on_text=shown.append)

    assert "".join(shown) == answer.text == ANSWER_AFTER_STOP  # neither the extracts nor a refusal were shown


def test_answer_that_starts_in_time_is_written_in_one_call(passages):
    model = FakeChatModel(reply=GOOD_REPLY, max_tokens=2000)

    answer = answer_from_passages(QUESTION, passages, model)

    assert len(model.requests) == 1 and not answer.extracts_cut
    assert not any("Extraits trop longs" in warning for warning in answer.warnings)


def test_model_that_does_not_stream_is_never_stopped(passages):
    class WholeAnswerModel(FakeChatModel):  # like the remote API: the answer comes back whole
        def generate(self, messages, on_text=None, should_stop=None, max_tokens=None):
            return super().generate(messages, on_text, max_tokens=max_tokens)

    model = WholeAnswerModel(reply=LONG_EXTRACTS, max_tokens=ANSWER_RESERVE_TOKENS + 20)

    answer = answer_from_passages(QUESTION, passages, model)

    assert len(model.requests) == 1 and not answer.extracts_cut and answer.text == "Oui [1]."


def test_no_stop_when_the_limit_leaves_no_room_beyond_the_reserve(passages):
    model = FakeChatModel(reply=LONG_EXTRACTS, max_tokens=ANSWER_RESERVE_TOKENS)

    answer_from_passages(QUESTION, passages, model)

    assert model.requests[0]["should_stop"] is None


def test_answer_still_cut_ends_with_a_visible_mark(passages):
    uncited = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nOui : le responsable du traitement désigne un délégué à la protection des"

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=uncited, truncated=True))

    assert answer.text == "Oui : le responsable du traitement désigne un délégué à la protection des" + CUT_MARK
    assert any("Réponse coupée" in warning for warning in answer.warnings)
    # without [n], each sentence is compared with the extracts: the mark must not be read as one of them
    assert not any("ne reprend pas les extraits" in warning for warning in answer.warnings)


def test_streamed_answer_still_cut_ends_with_the_mark(passages):
    shown: list[str] = []

    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=GOOD_REPLY, truncated=True), on_text=shown.append)

    assert "".join(shown).endswith(CUT_MARK) and answer.text.endswith(CUT_MARK)


def test_answer_cut_even_after_a_stop_gets_the_mark_and_both_warnings(passages):
    answer = answer_from_passages(QUESTION, passages, stopping_model(truncated=True))

    assert answer.text == ANSWER_AFTER_STOP + CUT_MARK
    assert answer.warnings[0].startswith("Extraits trop longs") and any("Réponse coupée" in w for w in answer.warnings)


def test_refusal_and_abstention_get_no_mark(passages):
    refused = answer_from_passages(QUESTION, passages, FakeChatModel(reply=f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n", truncated=True))
    judged = ScriptedChatModel(GOOD_REPLY, ["NON"])
    judged.truncated = True
    abstained = answer_from_passages(QUESTION, passages, judged, judge=True)

    assert refused.text == REFUSAL and abstained.text == ABSTENTION


def test_passages_that_do_not_fit_in_the_context_are_dropped(index_dir, fake_embedder):
    small_model = FakeChatModel(num_ctx=1800, max_tokens=300)

    answer = answer_question(QUESTION, index_dir, fake_embedder, small_model, k=5)

    assert 1 <= len(answer.passages) < 5
    assert any("retiré(s) faute de place" in warning for warning in answer.warnings)
    assert small_model.messages[1]["content"].count("\n\n[") == len(answer.passages)  # only the kept passages are sent


def test_answer_is_streamed_and_timed(index_dir, fake_embedder):
    shown = []

    answer = answer_question("désignation délégué", index_dir, fake_embedder, FakeChatModel(reply=GOOD_REPLY), on_text=shown.append)

    assert "".join(shown) == answer.text == "Oui, dans certains cas [1]."
    assert answer.search_seconds >= 0 and answer.generation_seconds >= 0
    assert answer.generation.tokens_per_second == 20.0


def test_the_core_refuses_personal_data_for_a_remote_model_before_the_search(monkeypatch, index_dir, fake_embedder):
    from compliance_copilot import rag
    from compliance_copilot.privacy import PersonalDataError

    question = "Puis-je garder l'adresse jean.dupont@example.org d'un ancien client ?"
    local = FakeChatModel(reply=GOOD_REPLY)
    answer_question(question, index_dir, fake_embedder, local)
    assert local.messages  # local model: the question went through

    def no_search(*args, **kwargs):
        raise AssertionError("the search ran before the guard")

    monkeypatch.setattr(rag, "search", no_search)
    remote = FakeChatModel(reply=GOOD_REPLY)
    remote.remote, remote.provider = True, "Groq"
    with pytest.raises(PersonalDataError, match="rien n'a été envoyé à Groq") as error:
        answer_question(question, index_dir, fake_embedder, remote)
    assert remote.messages == [] and "jean.dupont" not in str(error.value)  # nothing was sent, nothing is repeated


# ---------------------------------------------------------------- version 2: the judge of each extract (ANSWER_JUDGE=extracts)

def second_extract(passages) -> str:
    """Twelve words of the second passage, quoted as a second extract (checked word for word below)."""
    words = passages[1].text.split("\n\n", 1)[-1].split()
    return " ".join(words[:12])


def two_extracts_reply(passages) -> str:
    return f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n- [2] « {second_extract(passages)} »\n\nRÉPONSE :\nOui [1], et voir aussi [2]."


def test_extract_verdicts_are_parsed():
    assert parse_extract_verdicts("1 : OUI\n2 : NON", 2) == [True, False]
    assert parse_extract_verdicts("**1** : oui\n- 3. NON", 3) == [True, False, False]  # number 2 missing: counted NON
    assert parse_extract_verdicts("Les deux extraits sont utiles.", 2) is None
    assert parse_extract_verdicts("5 : OUI", 2) is None  # a number outside the extracts is ignored


def test_judge_modes_accept_the_older_true_and_false():
    assert (judge_mode(True), judge_mode(False), judge_mode("extracts"), judge_mode("on")) == ("on", "off", "extracts", "on")
    with pytest.raises(ValueError, match="contrôle de pertinence inconnu"):
        judge_mode("both")


def test_each_extract_is_shown_to_the_judge_with_its_source(passages):
    assert found_word_for_word(second_extract(passages), passages[1].text)
    model = ScriptedChatModel(two_extracts_reply(passages), ["1 : OUI\n2 : OUI"])

    answer = answer_from_passages(QUESTION, passages, model, judge="extracts")

    system, user = model.calls[1]
    assert "Un extrait qui donne une condition, une exception, une limite ou un délai" in system["content"]
    assert "par exemple le fournisseur de l'outil utilisé" in system["content"] and "« 1 : OUI »" in system["content"]
    assert "1. (RGPD, article 37" in user["content"] and QUESTION in user["content"] and "2. (" in user["content"]
    assert len(model.calls) == 2  # every extract useful: the answer is kept as written, no second answer
    assert answer.text == "Oui [1], et voir aussi [2]." and answer.judgment is True and not answer.abstained
    assert [extract.useful for extract in answer.extracts] == [True, True]
    assert not any("par extrait" in warning for warning in answer.warnings)


def test_no_useful_extract_gives_an_abstention(passages):
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(two_extracts_reply(passages), ["1 : NON\n2 : NON"]),
                                  judge="extracts")

    assert answer.abstained and answer.judgment is False and answer.text == ABSTENTION
    assert any("aucun des 2 extrait(s) vérifié(s) n'aide à répondre" in warning for warning in answer.warnings)
    assert "Extraits vérifiés" not in render_footer(answer)


def test_an_abstention_does_not_claim_that_no_extract_was_found_in_the_passages(passages):
    # e01 of the first replay: every verified extract judged off the point, and one more extract not found word for word
    reply = two_extracts_reply(passages).replace("\n\nRÉPONSE", "\n- [3] « Une phrase que le passage ne contient pas du tout. »\n\nRÉPONSE")

    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(reply, ["1 : NON\n2 : NON"]), judge="extracts")

    assert answer.abstained and [extract.verified for extract in answer.extracts] == [True, True, False]
    assert not any("retrouvé mot pour mot" in warning for warning in answer.warnings)


REWRITTEN = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n\nRÉPONSE :\nOui, vous devez désigner un délégué [1]."


def test_only_the_useful_extracts_are_kept_and_the_answer_is_written_again(passages):
    second = second_extract(passages)
    model = ScriptedChatModel(two_extracts_reply(passages), ["1 : OUI\n2 : NON", REWRITTEN])

    answer = answer_from_passages(QUESTION, passages, model, judge="extracts")

    assert len(model.calls) == 3
    request = model.calls[2][-1]
    assert request["role"] == "user" and ARTICLE_37 in request["content"] and second not in request["content"]
    assert "recopiez ces extraits et aucun autre" in request["content"] and model.calls[2][:-1] == model.calls[0]  # same prompt
    assert answer.text == "Oui, vous devez désigner un délégué [1]." and not answer.abstained
    assert [extract.useful for extract in answer.extracts] == [True, False]
    footer = render_footer(answer)
    assert ARTICLE_37 in footer and second not in footer
    assert any("1 extrait(s) sur 2 jugé(s) hors sujet et retiré(s)" in warning for warning in answer.warnings)
    assert "Oui [1], et voir aussi [2]." in answer.raw_text and "[Réponse réécrite à la demande du code" in answer.raw_text


def test_a_rewritten_answer_that_copies_an_extract_judged_off_the_point_is_flagged(passages):
    second = second_extract(passages)
    copied = f"EXTRAITS :\n- [1] « {ARTICLE_37} »\n- [2] « {second} »\n\nRÉPONSE :\nOui [1] [2]."
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(two_extracts_reply(passages), ["1 : OUI\n2 : NON", copied]),
                                  judge="extracts")

    assert answer.text == "Oui [1] [2]." and not answer.refused
    assert any("recopie un extrait qui n'avait pas été jugé utile" in warning for warning in answer.warnings)


def test_a_rewritten_answer_without_verified_extract_is_refused(passages):
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(two_extracts_reply(passages), ["1 : OUI\n2 : NON", "Oui."]),
                                  judge="extracts")

    assert answer.refused and not answer.abstained and answer.text == REFUSAL
    assert any("n'a aucun extrait vérifié mot pour mot" in warning for warning in answer.warnings)


def test_an_unreadable_verdict_of_each_extract_keeps_the_answer_with_a_warning(passages):
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(two_extracts_reply(passages), ["Les deux."]), judge="extracts")

    assert not answer.abstained and answer.judgment is None and answer.text == "Oui [1], et voir aussi [2]."
    assert any("par extrait n'a pas répondu clairement" in warning for warning in answer.warnings)


def test_the_judge_setting_reads_auto_on_off_and_extracts(monkeypatch):
    for value, expected in (("auto", "auto"), ("extraits", "extracts"), ("EXTRACTS", "extracts"), ("non", "off"), ("1", "on")):
        monkeypatch.setenv("ANSWER_JUDGE", value)
        assert judge_setting() == expected
    monkeypatch.setenv("ANSWER_JUDGE", "peut-être")
    with pytest.raises(ValueError, match="utilisez auto, on, off ou extracts"):
        judge_setting()
    monkeypatch.delenv("ANSWER_JUDGE")
    assert judge_setting() == "auto"  # nothing written in .env


@pytest.mark.parametrize(("mode", "local", "remote"), [
    ("auto", "on", "extracts"),  # version 2: the judge of each extract was measured in remote mode only (eval/results_v9.md)
    ("on", "on", "on"), ("off", "off", "off"), ("extracts", "extracts", "extracts"),  # a value written in .env is kept
])
def test_auto_uses_the_judge_of_each_extract_in_remote_mode_only(mode, local, remote):
    settings = Settings(ollama_base_url="", llm_model="m", embedding_model="e", answer_judge_mode=mode)

    assert settings.answer_judge == local
    assert dataclasses.replace(settings, llm_backend="openai").answer_judge == remote


def test_auto_is_the_default_of_the_settings():
    assert Settings(ollama_base_url="", llm_model="m", embedding_model="e").answer_judge_mode == "auto"


# ---------------------------------------------------------------- audit of 01/01/2027, B2: what the shown answer rests on


def test_no_extract_is_shown_under_a_refusal(passages):
    """The model copied a real extract but wrote no answer: the refusal must not look supported."""
    answer = answer_from_passages(QUESTION, passages, FakeChatModel(reply=f"EXTRAITS :\n- [1] « {ARTICLE_37} »"))

    assert answer.refused and answer.verified_extracts and answer.shown_extracts == []
    assert "Extraits vérifiés" not in render_footer(answer)


def test_no_extract_is_shown_when_the_rewritten_answer_is_refused(passages):
    invented = "EXTRAITS :\n- [1] « Une phrase que le passage ne contient pas du tout. »\n\nRÉPONSE :\nOui [1]."
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(two_extracts_reply(passages), ["1 : OUI\n2 : NON", invented]),
                                  judge="extracts")

    assert answer.refused and answer.shown_extracts == [] and "Extraits vérifiés" not in render_footer(answer)


def test_the_extracts_shown_are_those_of_the_rewritten_answer(passages):
    """The second answer copies again the extract judged off the point: it is flagged, and shown, since the answer uses it."""
    second = second_extract(passages)
    both = two_extracts_reply(passages)
    answer = answer_from_passages(QUESTION, passages, ScriptedChatModel(both, ["1 : OUI\n2 : NON", both]), judge="extracts")

    assert any("recopie un extrait qui n'avait pas été jugé utile" in warning for warning in answer.warnings)
    assert [extract.text for extract in answer.shown_extracts] == [ARTICLE_37, second] and second in render_footer(answer)
    assert [extract.useful for extract in answer.extracts] == [True, False]  # the review still sees the verdicts on the first answer


def test_an_answer_cut_when_it_is_written_again_says_so(passages):
    class CutAtTheEnd(ScriptedChatModel):
        def generate(self, messages, on_text=None, **options):
            generation = super().generate(messages, on_text, **options)
            return dataclasses.replace(generation, truncated=len(self.calls) == 3)

    answer = answer_from_passages(QUESTION, passages, CutAtTheEnd(two_extracts_reply(passages), ["1 : OUI\n2 : NON", REWRITTEN]),
                                  judge="extracts")

    assert answer.truncated and answer.text.endswith(CUT_MARK)
    assert not answer.generation.truncated  # the recorded generation stays the first one, which the replays read
