# Copilote IA de conformité

[![Tests](https://github.com/YosA-N/copilote-conformite-ia/actions/workflows/tests.yml/badge.svg)](https://github.com/YosA-N/copilote-conformite-ia/actions/workflows/tests.yml)

Un assistant qui répond **en français** aux questions des PME et des associations sur le **RGPD** et l'**AI Act**, et qui montre **la phrase exacte de la loi** sur laquelle il s'appuie. Open source, gratuit, sur un ordinateur portable.

> Information, pas un conseil juridique. Le copilote se trompe encore : lisez les [résultats](#résultats) avant de l'utiliser.

## Le problème

Une petite structure doit appliquer deux règlements européens, souvent sans juriste. Un chatbot généraliste répond vite et avec assurance, mais il peut inventer une obligation ou une durée, et rien ne permet de le voir.

Ici, le modèle doit d'abord recopier les phrases de la loi qu'il utilise. Le code vérifie ensuite que chaque phrase existe **mot pour mot** dans le texte officiel. Si aucune n'est retrouvée, la réponse n'est pas affichée.

![Page web du copilote : réponse sur la feuille de gauche, extraits exacts du RGPD sur la feuille flottante de droite, onglets d'articles et alerte](docs/images/page-web.jpg)

*La page web locale du copilote (FastAPI + HTML/CSS/JS), visible de votre ordinateur seulement. La réponse affichée est une vraie réponse du mode distant (`q16`, enregistrée le 26/12/2026).*

## Comment ça marche

C'est un **RAG** (Retrieval-Augmented Generation) : chercher les bons passages de la loi, puis faire rédiger la réponse à partir de ces passages seulement.

```mermaid
flowchart LR
    Q[Question] --> R[Recherche<br/>5 passages de la loi]
    R --> M[Le modèle recopie<br/>les phrases utiles,<br/>puis rédige]
    M --> V{Phrases retrouvées<br/>mot pour mot ?}
    V -- non --> N[Refus]
    V -- oui --> J{Répondent-elles<br/>à la question ?}
    J -- non --> N
    J -- oui --> A[Réponse, extraits,<br/>liens EUR-Lex, alertes]
```

- **Recherche** sur votre ordinateur, dans 763 passages du RGPD et de l'AI Act (`bge-m3`, Chroma).
- **Rédaction**, au choix : un petit modèle **local** (`qwen3:4b-instruct`, avec Ollama), ou un modèle plus gros **distant** (`qwen/qwen3.8-27b`, offre gratuite de Groq).
- **Contrôles** faits par le code, pas par le modèle : extraits, citations, exceptions inversées, listes incomplètes, données personnelles.

L'architecture et les choix sont expliqués dans le [rapport technique](docs/rapport_technique.md).

## Résultats

Le copilote a passé trois examens sur des questions qui n'avaient **jamais servi à le régler**. Chaque réponse est relue avec une [grille](eval/rubric.md) à quatre verdicts. « Dangereuse » veut dire : pourrait faire agir quelqu'un à tort.

| Examen | Mode | Bon article trouvé | Justes | Partielles | Fausses | Dangereuses |
|---|---|---|---|---|---|---|
| Examen final, 26 questions, une passe | local | 10 / 22 | 9 | 2 | 14 | 1 |
| | distant | 10 / 22 | 13 | 1 | 11 | 1 |
| Examen 2, 28 questions, moyenne de 3 passes | local | 15 / 24 | 6,0 | 2,0 | 13,7 | **6,3** |
| | distant | 19 à 20 / 24 | 13,3 | 2,0 | 11,7 | **1,0** |
| Examen 3, 28 questions, moyenne de 3 passes, version 2 | distant | 20 à 21 / 24 | 12,3 | 10,3 | 2,7 | **2,7** |

- **Le mode local n'est pas fiable** pour de vraies questions. Il sert de démonstration hors ligne.
- **Le mode distant est meilleur, pas sûr** : vérifiez toujours l'article cité.
- **La version 2 refuse beaucoup moins, mais ne donne pas plus de réponses justes** : davantage de réponses incomplètes, et plus de réponses dangereuses. Les questions diffèrent d'un examen à l'autre : la comparaison est indicative.
- **Tout dépend de la recherche.** À l'examen 3, 23 réponses sur 38 sont justes quand tous les bons articles sont trouvés, aucune sur 11 quand il n'y en a aucun.
- Aux deux premiers examens, la plupart des réponses fausses étaient des **refus prudents** : le copilote s'était abstenu au lieu de répondre.
- Les verdicts de l'examen 3 ont été préparés par une IA, puis validés par l'auteur ([méthode et limites](eval/results_v11.md)).
- Sur les questions qui ont servi au réglage, le bon article était trouvé 26 fois sur 27. Sur des questions neuves, 10 fois sur 22 : c'est du **sur-apprentissage**, et c'est pour cela que seuls les examens comptent.

Le détail, les mesures de réglage et les limites sont dans [docs/resultats.md](docs/resultats.md).

## Installation

Il faut Python 3.11 ou plus récent et [Ollama](https://ollama.com). Une carte graphique de 4 Go suffit. Le projet est utilisé sous Windows 11 (commandes PowerShell ci-dessous) ; les tests passent aussi sous Linux.

```powershell
git clone https://github.com/YosA-N/copilote-conformite-ia.git
cd copilote-conformite-ia
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
ollama pull bge-m3
ollama pull qwen3:4b-instruct
```

Préparez les textes, une seule fois (environ 7 minutes pour l'index) :

```powershell
.venv\Scripts\python scripts\download_sources.py
.venv\Scripts\python scripts\build_corpus.py
.venv\Scripts\python scripts\build_index.py
```

Posez une question :

```powershell
.venv\Scripts\python scripts\ask.py "Dois-je désigner un DPO ?"
```

Ou ouvrez la page web :

```powershell
.venv\Scripts\python -m pip install -e .[web]
.venv\Scripts\python scripts\app.py
```

Comptez environ 40 secondes par réponse en mode local. Le [mode distant](docs/mode_distant.md) demande une clé gratuite et envoie votre question à Groq : n'y mettez aucune donnée personnelle.

## Limites principales

- Des réponses dangereuses restent possibles dans les deux modes, et la même question peut recevoir deux réponses différentes.
- Un extrait vérifié prouve que la phrase existe dans la loi, pas qu'elle s'applique à votre situation.
- Le corpus contient seulement les articles et les annexes du RGPD et de l'AI Act : ni droit national, ni considérants, ni recommandations de la CNIL.
- Les questions d'examen sont peu nombreuses et écrites par des assistants IA. Ce ne sont pas encore de vraies questions d'utilisateurs.

## Documentation

| Page | Contenu |
|---|---|
| [docs/rapport_technique.md](docs/rapport_technique.md) | Architecture, choix, idées écartées, évaluation |
| [docs/resultats.md](docs/resultats.md) | Tous les chiffres et toutes les limites connues |
| [docs/utilisation.md](docs/utilisation.md) | Installation détaillée, page web, recherche, réglages, mémoire de la carte graphique |
| [docs/mode_distant.md](docs/mode_distant.md) | Activer Groq, données envoyées, quota |
| [docs/securite.md](docs/securite.md) | Revue de sécurité |
| [docs/questions_entretien.md](docs/questions_entretien.md) | 20 questions pour comprendre le projet |
| [eval/](eval/README.md) | Questions, réponses brutes, relectures et mesures |

Le code a été écrit avec [Claude Code](https://claude.com/claude-code). L'auteur a fixé les objectifs, pris les décisions et validé les relectures.

## In English

A French-language RAG assistant that answers small organisations' questions about the GDPR and the EU AI Act. The model must first quote the law; the code checks every quote word for word and refuses to answer when none is found. It runs locally (Ollama, Chroma) or with a larger hosted model. Every answer, review and failed idea is in [`eval/`](eval/README.md). On its last completed exam (28 unseen questions, 3 runs), the hosted mode averaged 13.3 correct and 1.0 dangerous answers: useful, but always check the cited article.

## Sources juridiques

| Texte | Version consolidée utilisée | Contenu repris |
|---|---|---|
| [RGPD — règlement (UE) 2016/679](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504) | 4 mai 2016 (rectificatif de 2018 intégré) | 99 articles |
| [AI Act — règlement (UE) 2024/1689](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727) | 27 juillet 2026 (intègre le règlement (UE) 2026/1744, « omnibus numérique sur l'IA ») | 119 articles et 14 annexes |

Les considérants ne sont pas repris. Les fiches pratiques de la [CNIL](https://www.cnil.fr) viendront plus tard.

**Mention de source.** Source : EUR-Lex, https://eur-lex.europa.eu — © Union européenne, 1998-2026. Les textes consolidés sont réutilisés sous licence [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr), conformément à la [décision 2011/833/UE](https://eur-lex.europa.eu/eli/dec/2011/833/oj). Modifications apportées : découpage en extraits (articles, paragraphes, définitions, points d'annexe) et suppression des marques de consolidation (▼B, ▼M1, ►C1…). Les textes consolidés sont un outil de documentation : seul fait foi le texte publié au *Journal officiel de l'Union européenne*.

## Licence

MIT — voir [LICENSE](LICENSE).
