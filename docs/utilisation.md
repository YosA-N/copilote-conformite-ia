# Installer et utiliser le copilote

Retour au [README](../README.md). Le mode distant a sa propre page : [mode_distant.md](mode_distant.md).

## Prérequis

- Python 3.11 ou plus récent
- [Ollama](https://ollama.com) installé et lancé, avec deux modèles :
  - `bge-m3` pour la recherche (`ollama pull bge-m3`, 1,2 Go) ;
  - `qwen3:4b-instruct` pour rédiger les réponses (`ollama pull qwen3:4b-instruct`, 2,5 Go), retenu après comparaison avec `ministral-3:3b` (voir `eval/results_v1.md`).
- Une carte graphique NVIDIA avec 4 Go de mémoire suffit (testé sur une GTX 1650) ; sans elle, tout fonctionne sur le processeur, mais plus lentement.

## Installation (Windows, PowerShell)

```powershell
git clone https://github.com/YosA-N/copilote-conformite-ia.git
cd copilote-conformite-ia
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
```

Le fichier `.env` contient votre configuration locale (adresse d'Ollama, modèles utilisés). Il n'est jamais envoyé sur GitHub.

## Vérifier l'environnement

```powershell
.venv\Scripts\python scripts\check_env.py   # Python et Ollama répondent-ils ?
.venv\Scripts\python -m pytest              # lancer les tests
```

## Préparer le corpus

```powershell
.venv\Scripts\python scripts\download_sources.py   # télécharge les textes dans data\raw\ (une seule fois)
.venv\Scripts\python scripts\build_corpus.py       # découpe les textes dans data\processed\chunks.jsonl
```

Chaque article devient un morceau de texte (**chunk**). Un article trop long (plus de 4 000 caractères) est découpé par paragraphe, par définition ou par point, et chaque morceau rappelle le règlement, l'article et son titre. Chaque chunk garde aussi ses métadonnées : règlement, article ou annexe, titre, chapitre, paragraphe, lien EUR-Lex vers l'article et date de version.

Les textes viennent de [Cellar](https://op.europa.eu/fr/web/cellar), le dépôt de l'Office des publications qui alimente EUR-Lex : EUR-Lex refuse les téléchargements faits par des scripts. Si le téléchargement échoue, le script explique comment enregistrer le fichier à la main depuis EUR-Lex.

## Chercher dans les textes

```powershell
.venv\Scripts\python scripts\build_index.py                          # construit l'index (environ 7 min la première fois)
.venv\Scripts\python scripts\search.py "Dois-je désigner un DPO ?"   # affiche les 5 passages les plus proches
.venv\Scripts\python scripts\evaluate_retrieval.py                   # mesure la qualité sur eval\questions_v0.jsonl
```

Chaque chunk est transformé en vecteur (**embedding**) par le modèle `bge-m3`, via Ollama, puis rangé dans une base [Chroma](https://www.trychroma.com) locale (`data/index/`). Une question est transformée de la même façon : elle est comparée à tous les passages, et ceux dont le vecteur est le plus proche (similarité cosinus) sont affichés avec leur score et leur lien EUR-Lex. L'index n'est recalculé que si `chunks.jsonl` ou le modèle changent. Le modèle et le matériel utilisé (carte graphique ou processeur) se règlent dans `.env`.

Un petit **lexique** ajoute à la question le vocabulaire juridique des mots courants (« mention d'information » → « informations à fournir à la personne concernée », « DPO » → « délégué à la protection des données »…). Une recherche hybride par mots-clés (BM25) a aussi été testée : moins bonne sur les questions de mesure, elle n'est pas activée (`SEARCH_MODE=vector`, `SEARCH_LEXICON=all` dans `.env`).

Un long article découpé en paragraphes pouvait occuper à lui seul les 5 passages et cacher un autre article utile. La recherche garde donc **au plus 2 passages d'un même article** (`SEARCH_MAX_PER_ARTICLE=2` dans `.env` ; vide = pas de limite).

`evaluate_retrieval.py` pose les 10 questions de `eval/questions_v0.jsonl` et indique, pour chacune, le rang du premier article attendu, puis le **hit@1** (l'article attendu arrive en premier) et le **hit@5** (il est dans les 5 premiers passages).

## Poser une question

```powershell
.venv\Scripts\python scripts\ask.py "Dois-je désigner un DPO ?"
.venv\Scripts\python scripts\ask.py "Dois-je désigner un DPO ?" --show-passages   # montre aussi les passages lus par le modèle
```

Le copilote cherche les 5 passages les plus proches, numérotés [1] à [5]. Le modèle `qwen3:4b-instruct` recopie d'abord les phrases exactes des passages qui répondent (**extraits**), puis rédige sa réponse à partir de ces seules phrases, en citant les passages.

**Contrôle de pertinence** : un second appel court demande au modèle si les extraits retenus répondent **directement** à la question (OUI ou NON). Si c'est NON, la réponse est remplacée par « Les passages trouvés ne traitent pas directement de votre question. », et les passages consultés restent affichés. Ce contrôle évite des réponses assurées alors que le bon article n'a pas été trouvé, mais il est imparfait : il laisse passer certaines erreurs et peut s'abstenir sur une réponse partiellement juste. Il se règle avec `ANSWER_JUDGE` dans `.env` (`auto` par défaut, `off` pour le désactiver).

En **mode distant**, `auto` utilise un **contrôle par extrait** : le modèle dit, pour chaque extrait, s'il aide à répondre. Si aucun n'est utile, le copilote s'abstient ; si une partie seulement l'est, la réponse est réécrite avec ces extraits, puis repasse par tous les contrôles. Il réduit les abstentions à tort, mais n'arrête presque plus rien : le copilote peut alors répondre alors que le bon article n'a pas été trouvé. Mesuré sur une seule série de réponses, avec des questions qui ont servi au réglage, et sur des verdicts préparés par une IA, avec un second relecteur IA à l'aveugle, puis validés par l'auteur ([`eval/results_v9.md`](../eval/results_v9.md)) : seul un prochain examen, sur des questions neuves, donnera un chiffre officiel. En mode local, ce contrôle par extrait n'a pas été mesuré : `auto` y garde le contrôle décrit plus haut.

Avec un contrôle de pertinence, la réponse s'affiche d'un bloc après le contrôle, et non au fil de l'écriture.

Le code, et non le modèle :
- **vérifie chaque extrait mot pour mot** dans le passage cité (seuls les espaces, le style des apostrophes et des guillemets, les majuscules et les coupures marquées « … » sont tolérés) ;
- **remplace la réponse par « Les textes trouvés ne permettent pas de répondre à cette question. »** si aucun extrait n'est vérifié : une réponse sans appui dans les textes n'est jamais affichée, même en partie ;
- affiche les extraits vérifiés, puis la liste des sources (règlement, article, titre, lien EUR-Lex, date de version), construite à partir des métadonnées ;
- signale un extrait introuvable, une citation sans extrait vérifié, une citation vers un passage inexistant ou une réponse coupée par la limite de longueur ;
- **garde de la place pour la réponse** : si le modèle recopie encore des extraits après 1 200 tokens (sur 2 000), le code arrête la recopie, garde les extraits complets et lui fait écrire sa réponse avec les tokens restants, puis le signale ; une réponse encore coupée se termine par « […] (réponse coupée : la limite de longueur a été atteinte) » ([`eval/results_v8.md`](../eval/results_v8.md)) ;
- relit la réponse elle-même et signale :
  - si elle ne cite aucun passage [n], une phrase dont moins de 35 % des mots se retrouvent dans les extraits vérifiés ;
  - une phrase qui affirme une absence ou une impossibilité (« aucune obligation », « ne s'applique pas », « vous ne pouvez pas »…) alors qu'aucun extrait vérifié ne contient de négation ;
  - le tutoiement (« tu », « ton »…) : le copilote doit toujours vouvoyer ;
  - une condition ou une exception (« sauf si », « lorsque »…) dont la négation a été ajoutée ou retirée par rapport à l'extrait ;
  - un texte entre « » qui ne figure dans aucun extrait vérifié, et une exception reformulée sans reprendre les extraits ;
  - une liste de cas a), b), c)… reprise seulement en partie, sans le dire ;
  - une obligation qui vise un fournisseur, un importateur ou un distributeur, présentée sans nommer cet acteur ;
  - une phrase qui ne dit pas de quel règlement elle vient, quand la réponse mêle RGPD et AI Act ;
- ajoute l'avertissement « Information, pas un conseil juridique ».

Limite : vérifier un extrait prouve que la phrase existe dans la loi, pas qu'elle répond bien à la question. Ces contrôles sont de simples signaux, sans compréhension du sens : ils peuvent laisser passer une erreur ou signaler une phrase juste. La relecture humaine reste nécessaire.

Comptez environ 40 secondes par question (jusqu'à 1 min 45 pour les longues listes) avec une carte graphique de 4 Go, ordinateur branché sur secteur (sur batterie, Windows peut brider la carte graphique et une réponse peut prendre plusieurs minutes).

`scripts\answer_questions.py --version essai` pose les 10 questions de test et 2 questions hors sujet, puis enregistre les réponses brutes dans `eval/answers_essai.md` pour relecture. L'option `--questions` pose un autre fichier de questions, par exemple `--questions eval\questions_v1.jsonl --version essai_v1`. **Donnez un nom de version nouveau** : si le fichier existe déjà, le script s'arrête sans rien modifier. `--resume` le complète (avec les mêmes questions), `--force` le remplace. Les versions existantes sont décrites dans [`eval/README.md`](../eval/README.md).

## Page web (sur votre ordinateur seulement)

```powershell
.venv\Scripts\python -m pip install -e .[web]   # une seule fois : ajoute FastAPI et uvicorn
.venv\Scripts\python scripts\app.py             # ouvre la page : http://127.0.0.1:8000
```

Ajoutez `--no-browser` si vous ne voulez pas ouvrir le navigateur automatiquement. Pour arrêter la page, appuyez sur Ctrl+C dans le terminal.

La page pose la question au même cœur que `ask.py`, avec les mêmes contrôles : elle n'ajoute aucune règle. Elle affiche la réponse sur la feuille principale, **les phrases exactes de la loi dans un volet flottant à droite** (avec aperçu au survol des citations et onglets par article), un lien EUR-Lex par article, les alertes, les notes officielles et l'avertissement juridique.

- **Deux modes, au choix en haut de la page.** « En ligne, chez Groq » est choisi au départ, car il a donné de meilleures réponses à l'examen 2 : la question part alors sur Internet (voir [Mode distant](mode_distant.md)). « Sur cet ordinateur » est une démo hors ligne, aux réponses peu fiables. Ce choix ne change pas `.env`.
- **Si Ollama tourne sur un autre ordinateur** (`OLLAMA_BASE_URL` changée), la page le dit : elle nomme cet ordinateur, prévient que la question y est envoyée, et refuse les données personnelles.
- **Fiabilité affichée** : la page donne les résultats du dernier examen relu de chaque mode, sur l'accueil et sous chaque réponse.
- **Aucune question ne part avant que le mode affiché soit confirmé.** Après un changement de mode, le bouton « Poser la question » attend la vérification (quelques secondes si l'état d'Ollama doit être relu).
- **Une question à la fois** : si une réponse est déjà en cours dans un autre onglet, la page demande d'attendre.
- **Une clé ajoutée ou corrigée dans `.env` est prise en compte** à la question suivante, sans relancer la page. Une variable définie dans le terminal garde la priorité.
- **Visible de votre ordinateur seulement** : le serveur n'écoute que `127.0.0.1` (`localhost`), refuse tout lancement sur une adresse ouverte au réseau, bloque les requêtes venant d'autres sites (`Host` / `Origin` / `Sec-Fetch-Site`) et applique une politique `Content-Security-Policy` locale (`default-src 'self'`).
- **Rien n'est gardé** : aucune question n'est enregistrée, aucune requête externe (police ou statistique) n'est faite par la page, et les réponses de l'API ne sont pas mises en cache (`Cache-Control: no-store`).
- **La clé de l'API reste dans `.env`** : la page dit seulement si elle est présente.
- Chaque question est indépendante : la page ne se souvient pas de la question précédente.

## Mémoire de la carte graphique

Le modèle de génération se règle dans `.env` :

| Réglage | Valeur par défaut | Rôle |
|---|---|---|
| `LLM_NUM_CTX` | `8192` | Taille du contexte en tokens : passages + question + réponse |
| `LLM_NUM_GPU` | `99` | Couches du modèle placées sur la carte graphique (99 = toutes, le plus rapide) |
| `LLM_TEMPERATURE` | `0.1` | Basse : réponses plus stables et plus fidèles aux passages |
| `LLM_MAX_TOKENS` | `2000` | Longueur maximale (extraits + réponse), dont 800 tokens toujours gardés pour la réponse ; une réponse coupée est signalée et marquée « […] » |

Avec ces valeurs, `qwen3:4b-instruct` occupe 3,68 Go sur une carte de 4 Go (`ministral-3:3b` : 3,87 Go). Si le copilote affiche « Mémoire insuffisante », par exemple parce qu'une autre application utilise la carte graphique, essayez dans cet ordre :
1. baissez `LLM_NUM_CTX` à `6144` (mesuré : 3,39 Go avec qwen, 3,66 Go avec ministral) ou `4096` (3,10 Go avec qwen, 3,45 Go avec ministral) ;
2. baissez `LLM_NUM_GPU`, par exemple à `20` : une partie du modèle passe alors sur le processeur ;
3. laissez `LLM_NUM_GPU` vide : Ollama choisit lui-même, mais la réponse est environ 4 fois plus lente.
