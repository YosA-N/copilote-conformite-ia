# Le dossier d'évaluation

Tout est gardé tel quel, y compris les mauvais résultats. **Les réponses du modèle ne sont jamais retouchées.** Pour lire les conclusions sans ouvrir ces fichiers : [docs/resultats.md](../docs/resultats.md).

## Par où commencer

1. [`rubric.md`](rubric.md) : la grille de relecture et ses quatre verdicts.
2. [`results_v7.md`](results_v7.md) : l'examen 2, le dernier examen terminé.
3. [`results_v10.md`](results_v10.md) : des idées mesurées puis abandonnées, avec un critère écrit avant la mesure.
4. [`protocol_exam3.md`](protocol_exam3.md) : les règles de l'examen 3 : 3 passes faites, relecture à venir ([questions et articles attendus](results_v11.md)).

## Les fichiers

| Fichiers | Contenu |
|---|---|
| `questions_*.jsonl` | Les questions et les articles attendus, fixés en lisant la loi, jamais avec l'outil |
| `answers_<version>.md` | Les réponses brutes d'une version, avec extraits, sources, alertes et temps |
| `reviews/<version>.jsonl` | La relecture de ces réponses : un verdict et un commentaire par question |
| `results_v*.md` | Les mesures, les décisions et leurs raisons, une page par séance |
| `runs/` | Passages et texte brut du modèle, pour rejouer un contrôle sur les mêmes réponses |
| `prompts/` | Une variante de prompt testée puis abandonnée |
| `review_v0.md` à `review_v2.md` | Les premières relectures, avant la grille |

## Les jeux de questions

| Fichier | Questions | Rôle |
|---|---|---|
| `questions_v0.jsonl`, `questions_offtopic_v0.jsonl` | 10 + 2 hors sujet | Réglage |
| `questions_v1.jsonl` | 20 | Réglage, depuis la séance 6 |
| `questions_v2.jsonl`, `questions_author.jsonl` | 20 + 6 | Examen final (17/11/2026), puis réglage |
| `questions_exam2.jsonl` | 28 | Examen 2 (24 et 27/11/2026), vues depuis |
| `questions_exam3.jsonl` | 28 | Examen 3 (28 au 31/12/2026), relecture à venir : ne sert à aucun réglage |

Une question d'examen ne sert qu'une fois : après la relecture, elle est connue et ne mesure plus rien de neuf.

## Les noms des versions

- `v0` à `v4` : versions successives du mode local, sur les questions de réglage.
- `heldout_v3`, `heldout_v4` : les mêmes versions sur `questions_v1.jsonl`.
- `*_big_*`, `*_rerank`, `v6*` : essais d'un modèle plus gros, du reranker et de la reformulation.
- `final_*`, `exam2_*` : examens. Ce sont **les seuls chiffres sur des questions jamais vues**.
- `v8_*` : réponses coupées. `v9*` : juge par extrait (version 2).

Tableau de tous les verdicts, avec un contrôle de cohérence :

```powershell
.venv\Scripts\python scripts\review_summary.py --check
```
