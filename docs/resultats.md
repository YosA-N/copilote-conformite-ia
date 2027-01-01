# Résultats et limites

Retour au [README](../README.md).

## Résultats

Des mesures à lire ensemble : les **questions de réglage** ont servi à régler le copilote (elles sont donc optimistes) ; l'**examen final** (une seule passe), l'**examen 2** et l'**examen 3** (3 passes par mode, verdicts en moyenne) portent sur des questions qui n'avaient jamais servi à le régler, sans rien changer pendant l'examen. Détail : [`eval/results_v5.md`](../eval/results_v5.md) (examen final), [`eval/results_v6.md`](../eval/results_v6.md) (séance 7 ter) , [`eval/results_v7.md`](../eval/results_v7.md) (examen 2) et [`eval/results_v11.md`](../eval/results_v11.md) (examen 3).

| | Recherche : article attendu dans les 5 passages (hit@5) | Verdicts, modèle local (juste / partiel / faux / dangereux) | Verdicts, mode distant (juste / partiel / faux / dangereux) |
|---|---|---|---|
| **Questions de réglage** (v0 et v1, 32 questions) | 26 / 27 | 17 / 5 / 4 / 6 | 25 / 5 / 2 / 0 |
| **Après la séance 7 ter : réglage sur toutes les questions connues** (v0, v1, v2, auteur : 58 questions, dont les 26 de l'examen, vues depuis) — *réglage, pas un examen* | local 36 / 49 · distant 44 / 49 | 26 / 7 / 18 / 7 (¹) | 40 / 9 / 9 / 0 (²) |
| **Examen final** (questions jamais vues, 26 questions) | **10 / 22** | **9 / 2 / 14 / 1** | **13 / 1 / 11 / 1** |
| **Examen 2 (28 questions neuves, 3 passes, moyennes)** | **local 15 / 24 · distant 19–20 / 24** | **6,0 / 2,0 / 13,7 / 6,3** | **13,3 / 2,0 / 11,7 / 1,0** |
| **Examen 3 (28 questions, 3 passes, moyennes), version 2 du mode distant** | **distant 20–21 / 24** | non mesuré | **12,3 / 10,3 / 2,7 / 2,7** |

(¹) Configuration locale inchangée par la séance 7 ter (reformulation et reclassement désactivés en local) : verdicts des mêmes réponses qu'avant. (²) Mode distant avec reformulation et reclassement, relu avec l'ancien exemple du prompt de reformulation ; le hit@5 de 44 / 49 est mesuré avec le nouvel exemple (42 / 49 avec l'ancien). **Une seconde passe sur 29 de ces questions, avec la même configuration, a donné 4 réponses dangereuses** (contre 0 sur les mêmes questions à la première passe) : les réponses varient d'une passe à l'autre ([`eval/results_v6.md`](../eval/results_v6.md), section 6.5).

**Le mode local n'est pas fiable pour de vraies questions** (plusieurs réponses dangereuses par série de 28 : 6,3 en moyenne à l'examen 2). **Le mode distant donne de meilleurs résultats, mais des réponses dangereuses restent possibles** (1 en moyenne à l'examen 2, 2,7 à l'examen 3) : **vérifiez toujours les articles cités.**

**Seules les lignes « examen final », « examen 2 » et « examen 3 » portent sur des questions qui n'avaient jamais servi au réglage** au moment de l'examen (elles ont été vues depuis, à la relecture). La ligne « après la séance 7 ter » mesure des réglages faits en connaissant les questions de l'examen final : elle est optimiste.

Les 28 questions de l'examen 2 ont été écrites hors du projet, par un assistant qui ne le connaissait pas ; chaque question a été posée 3 fois dans chaque mode, et les cas décisifs ont été vérifiés à l'aveugle par un second relecteur. Presque toutes les réponses fausses sont des refus prudents, souvent alors que le bon article avait été trouvé ; les réponses dangereuses du mode local reviennent d'une passe à l'autre ([`eval/results_v7.md`](../eval/results_v7.md), section 7).

**À l'examen 3**, la version 2 du mode distant s'abstient beaucoup moins (23,3 réponses données sur 24, contre 13,3 à l'examen 2), mais elle ne donne pas plus de réponses justes : les anciens refus deviennent surtout des réponses incomplètes, et les réponses dangereuses sont plus nombreuses. Les plus graves viennent d'une interdiction manquée : l'article 5 de l'AI Act n'est pas dans les passages (reconnaissance faciale dans un lieu public, émotions des salariés). Les verdicts ont été préparés par une IA, puis validés par l'auteur, sans second relecteur à l'aveugle ; 21 des 24 questions de droit portent sur un sujet déjà vu ([`eval/results_v11.md`](../eval/results_v11.md), sections 4 et 6).

À l'examen final, la plupart des réponses fausses sont des refus prudents (« les passages trouvés ne traitent pas directement de votre question ») : le bon article n'avait pas été trouvé. Il reste une réponse dangereuse dans chaque mode : une date d'application inventée (local) et des données pseudonymisées présentées comme sortant du RGPD (distant). Les questions d'examen ont été écrites par Claude, qui connaissait le projet : c'est une mesure honnête, mais pas un test sur de vraies questions d'utilisateurs.

## Relecture des réponses

Chaque version est relue par un humain avec la même grille, décrite dans `eval/rubric.md`, qui donne 4 verdicts : **juste**, **partiel**, **faux** ou **dangereux**. Une réponse est dangereuse si elle pourrait faire agir quelqu'un à tort, par exemple en inventant ou en niant une obligation. Les relectures sont enregistrées dans `eval/reviews/<version>.jsonl`, une ligne par question. Le script suivant en fait le tableau :

```powershell
.venv\Scripts\python scripts\review_summary.py --check
```

| Version | Juste | Partiel | Faux | Dangereux |
|---|---|---|---|---|
| v0 (séance 4) | 5 | 1 | 3 | 3 |
| v1 (séance 5) | 9 | 2 | 0 | 1 |
| v2 (séance 5 bis) | 6 | 5 | 0 | 1 |
| v3 (séance 5 ter) | 9 | 3 | 0 | 0 |

Ces chiffres portent sur les 12 questions qui ont servi à régler le système : ils sont donc optimistes. À l'examen final, sur 26 questions jamais vues, le modèle local obtient 9 justes, 2 partielles, 14 fausses et 1 dangereuse (section [Résultats](#résultats)).

## Limites connues

- **Les réponses varient d'une passe à l'autre ; des réponses dangereuses restent possibles dans les deux modes** (local et distant). La même question, avec la même configuration, peut recevoir une réponse juste puis une réponse dangereuse (`eval/results_v6.md`, section 6.5) : vérifiez toujours les articles cités.
- **Petit modèle local** : `qwen3:4b-instruct` (4 milliards de paramètres) tourne sur une carte de 4 Go, mais il se trompe encore. Les relectures humaines (`eval/review_v*.md`) ont trouvé une exception inversée, des cas oubliés dans une liste, une obligation du fournisseur présentée comme celle de l'utilisateur, deux analyses d'impact confondues et des fautes de frappe.
- **Extraits trop longs** : le modèle local recopie parfois une liste ou un paragraphe entier comme un seul extrait. Le code arrête alors la recopie pour que la réponse ait de la place (`eval/results_v8.md`). Mais le modèle a toujours le passage entier sous les yeux, et il peut encore appliquer une règle d'un autre paragraphe. Exemple à l'examen 2 (e17) : la vérification par deux personnes de l'AI Act, art. 14, § 5, réservée à l'identification biométrique, appliquée au tri de CV.
- **Contrôles automatiques imparfaits** : ils comparent des mots, sans comprendre le sens. Ils laissent passer des erreurs et signalent parfois des phrases justes. Une réponse sans alerte n'est pas une réponse garantie.
- **Extrait vérifié ≠ bonne réponse** : un extrait vérifié prouve que la phrase existe dans la loi, pas qu'elle répond à la question posée ni qu'elle s'applique à votre situation.
- **Relecture humaine nécessaire** : le copilote donne une information, pas un conseil juridique. Vérifiez toujours les articles cités sur EUR-Lex et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
- **Corpus limité** : seulement le RGPD et l'AI Act (articles et annexes, versions consolidées indiquées dans le [README](../README.md#sources-juridiques)). Le corpus ne contient pas :
  - les considérants ;
  - le droit national, comme la loi Informatique et Libertés ;
  - les lignes directrices et la jurisprudence ;
  - les fiches CNIL, prévues mais pas encore intégrées.

  Les durées, montants et modalités concrètes viennent souvent de ces autres textes.
- **Décisions d'adéquation absentes** : le corpus ne contient pas les décisions de la Commission européenne qui reconnaissent qu'un pays hors de l'Union protège suffisamment les données. Le copilote ne peut donc pas dire si un pays donné en bénéficie : il explique la règle (RGPD, articles 45 et 46). Si le modèle affirme quand même qu'un pays nommé a ou n'a pas de décision d'adéquation, le code retire cette phrase de la réponse, ainsi que la phrase suivante si elle en tire la conséquence (« Par conséquent… », « Ainsi… »), les remplace par « [phrase retirée : le copilote ne peut pas savoir si ce pays bénéficie d'une décision d'adéquation] » et le signale. Ce contrôle compare des formes de phrases, sans comprendre le sens : il retire parfois aussi une phrase prudente et juste. Dès qu'une réponse cite les articles 44 à 49, le code ajoute un renvoi vers [la page de la Commission européenne sur les décisions d'adéquation](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) (en anglais).
- **Recherche imparfaite** : c'est la principale faiblesse. À l'examen final, l'article attendu n'est dans les 5 passages que pour 10 questions sur 22 (contre 26 sur 27 sur les questions de réglage). Le copilote refuse alors le plus souvent de répondre, ce qui est sans danger mais sans réponse.
- **Lenteur** : comptez environ 40 secondes par réponse (contrôle de pertinence compris) avec une carte graphique de 4 Go ; les questions à longue liste dépassent la minute. C'est davantage sans carte graphique.
- **Sur-apprentissage** : le système a été réglé sur les questions de test. À l'examen final, sur des questions jamais vues, il obtient 9 justes sur 26 en local et 13 sur 26 en mode distant, avec 1 réponse dangereuse dans chaque mode (section [Résultats](#résultats), `eval/results_v5.md`).
