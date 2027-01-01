# Rapport technique : copilote IA de conformité

**Version du 27/12/2026.** Tous les chiffres viennent du dépôt ; le fichier source est indiqué à chaque fois.

## 1. Problème

Une PME ou une association doit appliquer le RGPD et l'AI Act, souvent sans juriste. Un modèle de langage généraliste répond vite et avec assurance, mais il peut inventer une durée, une obligation ou une date, et l'utilisateur ne peut pas le voir.

Le projet cherche donc à répondre en français à une question courante, en respectant trois contraintes :
- **chaque réponse cite l'article source**, et l'utilisateur peut vérifier la phrase exacte ;
- **le copilote s'abstient** plutôt que de répondre sans appui dans les textes ;
- **tout reste gratuit**, sur un ordinateur portable (16 Go de mémoire, carte graphique de 4 Go).

L'erreur la plus grave n'est pas l'absence de réponse, mais la réponse **dangereuse** : celle qui pourrait faire agir quelqu'un à tort (`eval/rubric.md`).

## 2. Architecture

Le copilote suit le principe du **RAG** (Retrieval-Augmented Generation) : chercher d'abord les bons passages, puis faire rédiger la réponse à partir de ces passages seulement.

```mermaid
flowchart TD
    Q[Question] --> P{Mode distant ?}
    P -- oui --> G[Contrôle des données personnelles]
    G --> W[Reformulation en termes juridiques]
    P -- non --> R[Recherche par vecteurs et lexique]
    W --> R2[Recherche par vecteurs et lexique]
    R2 --> K[Reranker : 20 candidats reclassés]
    R --> S[5 passages au plus]
    K --> S
    S --> M[Le modèle recopie des extraits puis rédige]
    M --> V[Vérification des extraits mot pour mot]
    V -- aucun extrait vérifié --> N[Refus]
    V --> J[Juge de pertinence]
    J -- extraits hors sujet --> A[Abstention]
    J --> C[Contrôles de la réponse par le code]
    C --> F[Réponse, extraits, sources, alertes]
```

| Étape | Rôle | Fichier |
|---|---|---|
| Corpus | RGPD et AI Act découpés par article, en passages de 4 000 caractères au plus | `corpus.py` |
| Index | Vecteurs `bge-m3`, base Chroma, sur l'ordinateur ; la question est comparée à tous les passages (recherche exacte) | `index.py`, `embeddings.py` |
| Lexique | Ajoute à la question les termes juridiques des mots courants | `lexicon.py` |
| Reformulation | Le modèle propose au plus 6 termes juridiques, filtrés par le code | `rewrite.py` |
| Reranker | Relit 20 candidats avec la question et les reclasse | `rerank.py` |
| Génération | Extraits recopiés, puis réponse écrite à partir d'eux | `rag.py`, `llm.py` |
| Contrôles | Extraits, citations, exceptions, listes, décisions d'adéquation | `rag.py`, `adequacy.py` |

**Deux modes :**
- **Local** (par défaut) : `qwen3:4b-instruct`, servi par Ollama. Aucune question ne quitte l'ordinateur.
- **Distant** (option) : `qwen/qwen3.8-27b`, par le niveau gratuit de Groq. La recherche se fait toujours sur l'ordinateur ; la question et les passages trouvés sont envoyés.

## 3. Choix principaux

**Le code garantit, le modèle propose.** Le modèle doit recopier les phrases sur lesquelles il s'appuie. Le code vérifie que chacune existe mot pour mot dans le passage cité ; sans extrait vérifié, la réponse devient un refus. Les sources et les avertissements sont construits par le code, jamais par le modèle.

**Découper par article.** L'unité de citation est l'article, qui est donc aussi l'unité de recherche. Les longs articles sont découpés en paragraphes, avec au plus 2 passages d'un même article, pour qu'un seul texte n'occupe pas toutes les places.

**Mesurer avant d'adopter.** Un changement de recherche n'est gardé que s'il ne fait reculer aucun des deux premiers jeux de questions et ne crée pas de réponse dangereuse en mode local (`CLAUDE.md`). Plusieurs idées ont été mesurées puis écartées :

| Idée écartée | Raison | Source |
|---|---|---|
| Recherche hybride, vecteurs et mots-clés | Moins bonne sur les questions v1 | `CLAUDE.md`, « Recherche retenue » |
| Extraits de 40 mots au plus | Réponses trop courtes, extraits vérifiés perdus | `eval/results_v2.md`, section 8 |
| Reformulation sans reranker | Recul sur le premier jeu de questions | `eval/results_v6.md`, section 2 |
| Entrée de lexique « ai-je le droit » | Crée une réponse dangereuse en mode local | `eval/results_v4.md`, section 6 |
| Ordre combiné : fusionner le rang des vecteurs et celui du reranker | 2 questions gagnées, 2 perdues, recul sur le premier jeu de questions | `eval/results_v10.md`, section 4 |
| Candidats élargis : 10 résultats par mots-clés de plus pour le reranker | 1 question gagnée, 1 perdue, reranker environ 1,8 fois plus long | `eval/results_v10.md`, section 4 |
| Passages lus en entier par le reranker (1 024 tokens au lieu de 512) | 1 question gagnée, 1 perdue | `eval/results_v10.md`, section 4 |
| 8 passages au lieu de 5 en mode distant | Aucune question gagnée ; 4 articles attendus de plus, pour des questions déjà servies | `eval/results_v10.md`, section 7 |

**Les quatre derniers essais** portent sur la recherche du mode distant, sur les 73 questions de réglage qui ont un article attendu. Le critère de choix était écrit avant les mesures : au moins 2 questions servies de plus. Les quatre essais en servent 63, comme la recherche actuelle. Une question est « servie » quand au moins un article attendu figure dans les passages. Les réponses n'ont pas été générées : ces essais ne disent rien de leur qualité.

**Juger chaque extrait (version 2, mode distant).** Le premier juge rendait un seul verdict pour tous les extraits, et s'abstenait parfois à tort. Le nouveau juge chaque extrait, et la réponse est réécrite avec les seuls extraits utiles. Sur une passe de 86 questions, les abstentions alors que l'article attendu était présent passent de 8 à 0. En contrepartie, les réponses données sans l'article attendu dans les passages passent de 3 à 6 (`eval/results_v9.md`, section 2).

## 4. Évaluation

### Méthode

- **Recherche** : hit@5, le nombre de questions dont au moins un article attendu figure dans les 5 passages. Les articles attendus sont fixés en lisant le corpus, jamais avec l'outil.
- **Réponses** : une relecture avec 4 verdicts, juste, partiel, faux et dangereux. En cas de doute, le plus sévère l'emporte (`eval/rubric.md`).
- **Réglage et examen séparés** : les questions qui ont servi à régler le système donnent des chiffres optimistes. Seuls les examens portent sur des questions jamais vues.

### Résultats des examens

| Examen | Recherche, hit@5 | Mode local (juste / partiel / faux / dangereux) | Mode distant |
|---|---|---|---|
| Examen final, 26 questions, une passe | 10 / 22 | 9 / 2 / 14 / 1 | 13 / 1 / 11 / 1 |
| Examen 2, 28 questions, moyenne de 3 passes | local 15 / 24, distant 19 à 20 / 24 | 6,0 / 2,0 / 13,7 / 6,3 | 13,3 / 2,0 / 11,7 / 1,0 |
| Examen 3, 28 questions, moyenne de 3 passes, version 2 | distant 20 à 21 / 24 | non mesuré | 12,3 / 10,3 / 2,7 / 2,7 |

Sources : `docs/resultats.md`, section « Résultats » ; `eval/results_v5.md` ; `eval/results_v7.md`, sections 5 et 7 ; `eval/results_v11.md`, sections 5 et 6.

**Ce que ces examens montrent :**
- **Le mode local n'est pas fiable pour de vraies questions** : 6,3 réponses dangereuses sur 28 en moyenne.
- **Le mode distant est meilleur, sans être sûr** : en moyenne 1 réponse dangereuse sur 28 à l'examen 2 et 2,7 à l'examen 3, avec 9,3 puis 8,3 réponses justes sur les 24 questions de droit.
- **Aux deux premiers examens, la plupart des réponses fausses sont des refus prudents**, parfois alors que le bon article avait été trouvé.
- **La recherche décide presque de tout** : à l'examen 3, 23 réponses sur 38 sont justes quand tous les articles attendus sont trouvés, aucune sur 11 quand il n'y en a aucun.
- **Le sur-apprentissage est réel** : le hit@5 passe de 26 / 27 sur les questions de réglage à 10 / 22 à l'examen final.

### Version 2

**À l'examen 3, le juge par extrait réduit beaucoup les refus, mais il n'apporte pas plus de réponses justes** : surtout des réponses incomplètes, et plus de réponses dangereuses (`eval/results_v11.md`, section 6). Les verdicts ont été préparés par une IA, puis validés par l'auteur, sans second relecteur à l'aveugle.

Avant l'examen, une relecture partielle des 22 réponses qui changent avait donné 7 / 10 / 5 / 0, contre 5 / 4 / 12 / 1 avec l'ancien juge (`eval/results_v9.md`, section 7). Ces verdicts ont été préparés par une IA, avec un second relecteur IA à l'aveugle, puis **validés par l'auteur le 27/12/2026**. Ils portaient sur une seule série de réponses et sur des questions de réglage : l'examen ne les a pas confirmés.

## 5. Limites

- **Des réponses dangereuses restent possibles** dans les deux modes. Le copilote informe, il ne donne pas de conseil juridique.
- **Les réponses varient** : la même question, avec la même configuration, peut recevoir une réponse juste puis une réponse dangereuse (`eval/results_v6.md`, section 6.5).
- **Un extrait vérifié n'est pas une bonne réponse** : la phrase existe dans la loi, mais elle peut ne pas s'appliquer à la situation.
- **La recherche reste la principale faiblesse** : quand le bon article manque dans les passages, la réponse ne peut pas être complète. En mode distant, sur les 73 questions de réglage, 28 des 99 articles attendus manquent (`eval/results_v10.md`, section 2). Quatre essais d'amélioration n'ont servi aucune question de plus.
- **Les articles implicites sont mal trouvés** : l'article 6 du RGPD (base légale) représente 8 de ces 28 articles manquants, car les questions demandent « ai-je le droit de… » sans parler de base légale.
- **Le mode distant garde une part de hasard dans la recherche** : le modèle peut reformuler la question autrement d'une fois à l'autre. À reformulation égale, les passages trouvés sont les mêmes (`eval/results_v10.md`, section 8).
- **Le corpus est limité** au RGPD et à l'AI Act. Il ne contient ni les considérants, ni le droit national, ni les recommandations de la CNIL, ni les décisions d'adéquation.
- **Les contrôles automatiques comparent des mots**, sans comprendre le sens.
- **Le contrôle des données personnelles** du mode distant reconnaît des formes simples (e-mail, téléphone, IBAN, numéro de sécurité sociale), pas les noms ni les situations.
- **Le mode distant dépend d'un modèle en preview** et d'un quota gratuit, qui peuvent changer sans préavis.
- **L'évaluation a ses propres limites** : peu de questions, écrites en partie par une IA, et des relectures qui ne remplacent pas celles d'un juriste.

## 6. Reproduire

Les commandes figurent dans `docs/utilisation.md` et `docs/mode_distant.md`. Les questions, les réponses brutes et les relectures sont dans `eval/`. Les réponses du modèle ne sont jamais retouchées.
