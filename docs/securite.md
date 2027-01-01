# Revue de sécurité du 27/12/2026

Revue faite par Claude Code, sans expert humain. Elle porte sur la clé, l'injection dans la question, l'affichage et les dépendances. Tous les essais ont été faits sur l'ordinateur, avec une fausse clé.

**En bref** : aucune clé n'a fuité et aucun défaut grave n'a été trouvé. Onze défauts mineurs ont été trouvés et corrigés : sept par cette revue, quatre par un second audit le 01/01/2027.

## Ce qui tient

| Point | Vérification |
|---|---|
| Aucune clé dans Git | Tout l'historique lu (543 versions de fichiers, toutes les branches) : aucune forme de clé, et seul `.env.example` a été suivi |
| Extrait inventé jamais affiché | Un faux modèle obéit en entier à une question piégée : la réponse est remplacée par un refus (`tests/test_injection.py`) |
| Prompt sans secret | Les règles restent dans le message système, et la clé n'est jamais dans le prompt |
| Pas d'exécution de code | Ni `eval`, ni `pickle`, ni commande construite avec du texte ; le modèle n'a accès à aucun outil |
| CI sans droits | Lecture seule, aucun secret, actions fixées par leur empreinte (`tests/test_repository.py`) |
| Page web fermée aux autres sites | Serveur FastAPI local : n'accepte que `127.0.0.1` / `localhost` au lancement (`ensure_local_bind`), refuse les en-têtes `Host` et `Origin` / `Sec-Fetch-Site` externes, y compris ceux d'une autre page du même ordinateur (autre port), applique une CSP `default-src 'self'` et `Cache-Control: no-store` (`tests/test_app.py`) |
| Texte du modèle affiché sans danger | Une balise HTML dans une réponse ou une question est affichée comme du texte (`tests/test_web.py`, `tests/test_app.py`) |
| Reranker fixé | Version exacte du modèle indiquée dans `rerank.py`, sans code distant |

## Défauts trouvés

| | Défaut | Quand cela arrive | Gravité | État |
|---|---|---|---|---|
| 1 | Si l'API répond par une redirection, Python renvoie **la clé** à l'autre site | API piratée, ou mauvaise adresse dans `.env` | moyenne | **corrigé** |
| 2 | Une adresse d'API en `http://` est acceptée : clé et question partent en clair | mauvaise adresse dans `.env` | moyenne | **corrigé** |
| 3 | Une clé coupée par un retour à la ligne apparaît dans le message d'erreur du terminal | clé mal collée dans `.env` | faible | **corrigé** |
| 4 | Si Ollama tourne sur un autre ordinateur, le mode reste dit « local » et le contrôle des données personnelles ne s'applique pas | `OLLAMA_BASE_URL` changée | faible | **corrigé** |
| 5 | Des écritures courantes échappent au contrôle des données personnelles : `+33 (0)6…`, `06/12/…`, IBAN en minuscules | mode distant | faible | **corrigé** |
| 6 | Une réponse illisible de l'API arrête le script avec une erreur technique | panne de l'API | faible | **corrigé** |
| 7 | Une copie comme `.env.bak` n'était pas ignorée par Git | copie faite à la main | moyenne | **corrigé** |
| 8 | Une redirection était suivie par une requête vide vers l'autre site (sans la question, ni la clé) | API piratée, ou mauvaise adresse dans `.env` | faible | **corrigé** : aucune redirection n'est suivie |
| 9 | Une adresse `file://` était acceptée pour l'API et pour Ollama | mauvaise adresse dans `.env` | faible | **corrigé** |
| 10 | Avec Ollama sur un autre ordinateur, `ask.py` signait encore « sans sortie de votre ordinateur », et `search.py` envoyait la question sans contrôle | `OLLAMA_BASE_URL` changée | moyenne | **corrigé** |
| 11 | Un fichier préparé pour un commit, avec un accent dans son nom, n'était pas lu par `scan_secrets.py` | nom de fichier accentué | faible | **corrigé** |

Les défauts 1 à 6 étaient dans `src/`. Leur correction a attendu la fin de l'examen 3, pour ne pas changer le code mesuré. Le contrôle des données personnelles élargi ne refuse aucune des questions des évaluations passées (`tests/test_privacy.py`).

Les règles d'adresse sont au même endroit pour l'API, Ollama et les embeddings (`net.py`, `tests/test_net.py`). Avec les réglages d'origine, ce qui est envoyé aux modèles n'a pas changé : requêtes comparées à celles du code d'avant, identiques.

## Dépendances

`pip-audit` a signalé des failles connues dans trois bibliothèques. D'après leur description, aucune n'est atteignable ici :

| Bibliothèque | Faille | Pourquoi elle ne nous touche pas |
|---|---|---|
| `chromadb` 1.5.9 | 4 failles du **serveur** Chroma (CVE-2026-45829, 45830, 45831, 45833) | Chroma est utilisé dans le programme, sans serveur. Pas de version corrigée |
| `orjson` 3.13.0 | 4 failles de lecture et d'écriture JSON | Installée par `chromadb`, qui ne l'utilise que pour son serveur et son client réseau |
| `transformers` 5.23.0 (option `rerank`) | Commande `serve` (CVE-2026-145808) | Commande jamais lancée. À passer en 5.25.0 après l'examen 3, puis à remesurer |

Limite : seules les dépendances directes ont une version fixée. Celles qu'elles installent à leur tour peuvent changer d'une installation à l'autre.

## Ce que le code ne peut pas garantir

- Une question piégée peut obtenir une **conclusion fausse** à côté d'un extrait vrai : le code compare des mots, il ne comprend pas le sens. La personne qui pose la question est la seule à lire la réponse.
- Le contrôle des données personnelles ne reconnaît ni les noms, ni les adresses, ni les situations.
- Cette revue ne remplace pas un audit fait par un spécialiste.
