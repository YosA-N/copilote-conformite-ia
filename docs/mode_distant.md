# Mode distant (optionnel)

Retour au [README](../README.md).

**Le copilote est local par défaut** (`LLM_BACKEND=ollama`) : vos questions ne quittent pas votre ordinateur.

Depuis la séance 7, un **mode distant** est proposé en option : la rédaction et le contrôle de pertinence sont confiés à `qwen/qwen3.8-27b`, servi par le niveau gratuit de [Groq](https://groq.com) (API compatible OpenAI). La recherche dans les textes reste locale.

**Pourquoi ce modèle** (`eval/results_v3.md`, relecture de l'auteur sur les 32 questions de réglage) : 0 réponse dangereuse contre 6 pour le modèle local, 25 justes contre 17, et un temps médian par question de 4 s contre 39 s. À l'examen final, sur 26 questions jamais vues : 13 justes contre 9 et 1 réponse dangereuse dans chaque mode (`eval/results_v5.md`). Le modèle plus gros `openai/gpt-oss-120b` a aussi été essayé et n'a pas été retenu (3 réponses dangereuses, et des extraits non retrouvés mot pour mot).

**Ce qu'il faut savoir avant de l'activer :**
- En mode distant, la recherche ajoute par défaut la **reformulation de la question** et le **reclassement des passages** (voir [plus bas](#reformulation-de-la-question-et-reclassement-des-passages)) : environ 25 s par question au lieu de 4 s (8 s de plus à la première), et `pip install -e .[rerank]` pour en profiter (sans quoi le copilote le signale et s'en passe).
- `qwen/qwen3.8-27b` est un modèle en **preview** chez Groq : il peut changer ou disparaître sans préavis (`llama-3.3-70b-versatile`, prévu au départ, a été retiré le 16/08/2026). Le copilote le dit alors clairement et propose de revenir au mode local.
- **Votre question et les extraits de loi sont envoyés à Groq.** Avant chaque réponse, une ligne le rappelle, et le modèle qui a rédigé la réponse est nommé sous celle-ci.
- **N'y mettez jamais de données personnelles** (nom, situation d'une personne, données de clients ou d'adhérents…). Un garde-fou, appliqué dans le cœur du copilote (`rag.answer_question`, donc pour toute interface, présente ou future), refuse d'envoyer une question qui contient une adresse e-mail, un numéro de téléphone, un IBAN ou un numéro de sécurité sociale français, par de simples expressions régulières (`src/compliance_copilot/privacy.py`). **Il ne détecte ni les noms ni les situations personnelles : c'est un filet de sécurité, pas une garantie.** En mode local, rien n'est bloqué, puisque rien ne sort de l'ordinateur.

**Ce que dit Groq de ses données** (page *Your Data in GroqCloud*, relue le 14/11/2026) : pas de conservation des requêtes par défaut ; des journaux (entrées et sorties) peuvent être gardés jusqu'à 30 jours pour la fiabilité et la lutte contre les abus, désactivables dans « Data Controls » ; l'option « Zero Data Retention » y est ouverte à tous ; les données conservées le sont aux États-Unis (Google Cloud). La page ne dit rien de l'entraînement des modèles.

**Limites du plan gratuit** (en-têtes de l'API) : 100 requêtes par jour relevées le 26/12/2026 (1 000 le 15/11/2026), 8 000 tokens par minute, et 200 000 tokens par jour d'après la page des limites. Une question prend environ 4 500 tokens : le copilote attend quand la limite par minute est atteinte, et s'arrête proprement quand le quota du jour l'est.

**Activer le mode distant :**
1. créez une clé sur la console Groq et mettez-la dans `.env`, ligne `GROQ_API_KEY=…` (ce fichier est ignoré par Git ; jamais la clé ailleurs) ;
2. pour une question : `.venv\Scripts\python scripts\ask.py --backend openai "Dois-je tenir un registre des traitements ?"` (le modèle distant est `qwen/qwen3.8-27b` par défaut : `LLM_API_MODEL`, ou `--model` pour une seule question) ;
3. pour en faire le mode par défaut : `LLM_BACKEND=openai` dans `.env`, et rien d'autre (`LLM_MODEL` reste le modèle local, `LLM_API_REASONING_EFFORT` vide vaut `none` pour ce modèle).

| Réglage | Valeur | Rôle |
|---|---|---|
| `LLM_BACKEND` ou `--backend` | `ollama` (défaut) ou `openai` | Mode local ou distant |
| `LLM_API_MODEL` ou `--model` (en mode distant) | `qwen/qwen3.8-27b` (défaut) | Modèle distant ; `LLM_MODEL` reste le modèle local |
| `LLM_API_BASE_URL` | `https://api.groq.com/openai/v1` | Adresse de l'API |
| `LLM_API_KEY_ENV` | `GROQ_API_KEY` | **Nom** de la variable de `.env` qui contient la clé |
| `SEARCH_REWRITE` et `SEARCH_RERANK` | `auto` (défaut), `on` ou `off` | Reformulation et reclassement : `auto` = activés en mode distant, désactivés en mode local |
| `LLM_API_REASONING_EFFORT` | vide (`none` pour qwen3.8-27b) | Réglage `reasoning_effort` envoyé à l'API ; l'option `--reasoning-effort` n'existe que dans `answer_questions.py` et `check_api.py`, pas dans `ask.py` |

`scripts\check_api.py` fait un appel d'essai avec `LLM_API_MODEL` (ou `--model`) et affiche les modèles ouverts à votre clé et les limites réelles de votre compte. Avant chaque commit, `scripts\scan_secrets.py` vérifie qu'aucune clé n'est sur le point d'être publiée. Les fichiers de réponses de l'expérience (`eval/answers_*_big_*.md`) et sa comparaison (`scripts\compare_answers.py`) restent dans le dépôt.

## Reformulation de la question et reclassement des passages

Deux étapes de recherche supplémentaires, décidées à la séance 7 ter (`eval/results_v6.md`) :

- **la reformulation** : le modèle ajoute à la question quelques termes juridiques avant la recherche (par exemple « marquage CE » pour « logo sur l'emballage d'un appareil »). Le code écarte tout terme qui contient une conclusion (« interdit », « autorisé », « obligatoire »…) ou un chiffre ;
- **le reclassement** : un **reranker** (**cross-encoder**) relit les 20 meilleurs passages trouvés et les reclasse selon leur pertinence par rapport à la question, avant de garder les 5 meilleurs. Le modèle est `BAAI/bge-reranker-v2-m3` (licence Apache-2.0), sur le processeur.

**Par défaut** (`SEARCH_REWRITE=auto` et `SEARCH_RERANK=auto`), les deux sont **activés en mode distant** et **désactivés en mode local**. Vous pouvez forcer `on` ou `off` dans `.env`. La reformulation n'est jamais activée seule par défaut : sans le reclassement, elle fait reculer certaines questions.

**Pourquoi en mode distant** : l'article attendu est trouvé pour 42 à 44 questions de réglage sur 49 au lieu de 36 (mesuré trois fois, sans recul). Sur les 58 questions relues par l'auteur, une première passe a donné 40 justes, 9 partielles, 9 fausses et aucune dangereuse (contre 38, 6, 13 et 1 sans ces étapes), mais une seconde passe sur 29 d'entre elles a donné 4 réponses dangereuses : **ces étapes améliorent la recherche ; rien ne montre qu'elles réduisent les réponses dangereuses**. Coût : environ 25 s par question au lieu de 4 s (le reclassement tourne sur votre ordinateur ; 30 s avant le tri des textes par longueur, `eval/results_v12.md`), et la question part une fois de plus chez Groq pour la reformulation (après le garde-fou des données personnelles).

**Pourquoi pas en mode local** : avec le petit modèle local, la recherche s'améliore aussi, mais **3 réponses deviennent dangereuses** (30 justes, 7 partielles, 16 fausses, 5 dangereuses, contre 26, 7, 18 et 7), et une question passe de 44 s à 74 s.

Le reclassement demande des bibliothèques supplémentaires (environ 1 Go : `torch`, `transformers`) et un modèle d'environ 2,3 Go, téléchargé une seule fois à la première utilisation :

```powershell
.venv\Scripts\python -m pip install -e .[rerank]   # torch et transformers (versions épinglées)
```

Sans ces bibliothèques, le copilote fonctionne normalement : en mode distant, il le signale et revient à la recherche sans reformulation ni reclassement.
