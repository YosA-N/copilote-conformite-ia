# Protocole de l'examen 3 (écrit le 27/12/2026, avant toute passe)

**État au 28/12/2026 : questions remises, examen en cours** (voir la section 8 et [`results_v11.md`](results_v11.md)). Aucune question de l'examen 3 n'avait été lue pour écrire les sections 1 à 7.

## 1. Ce que l'examen mesure

La qualité des réponses du **mode distant**, version 2 (juge par extrait), sur des questions jamais vues par Claude Code. C'est le premier chiffre officiel de cette version : la relecture partielle de `results_v9.md` portait sur des questions de réglage.

Le mode local n'est pas mesuré. L'examen 2 l'a déjà jugé non fiable, et la version 2 ne le change pas.

## 2. Questions

- Les questions existent déjà, hors du dépôt. L'auteur les fournit le jour de l'examen, dans `eval/questions_exam3.jsonl`, recopiées mot pour mot.
- **« le relecteur IA a vu les questions le 28/11, elles n'ont pas été transmises à Claude Code »**.
- Limite à garder en tête : si ce relecteur a conseillé des réglages ou préparé des verdicts après le 28/11, une influence indirecte est possible. À rappeler avec les résultats.
- Les 86 questions déjà connues (v0, v1, v2, auteur, examen 2) ne sont pas reposées.

## 3. Configuration figée

**Commit : `0f0ff792ffb9`** (`main` après la fusion des PR #20 à #23 et #25).

L'étiquette Git `exam3-config` est posée sur ce commit le jour de l'examen. Si l'auteur fusionne un autre changement de code d'ici là, ce numéro est remplacé ici **avant** de recevoir les questions.

| Réglage | Valeur |
|---|---|
| Modèle qui reformule, rédige et juge | `qwen/qwen3.8-27b` (Groq), température 0,1, 2 000 tokens au plus, `reasoning_effort` non envoyé |
| Contexte pris en compte | 8 192 tokens |
| Recherche | `bge-m3` sur CPU, recherche exacte, lexique `all`, reformulation, reranker sur 20 candidats, 5 passages, 2 au plus par article, 1er paragraphe ajouté |
| Reranker | `BAAI/bge-reranker-v2-m3`, révision `953dc6f` |
| Juge | par extrait (`ANSWER_JUDGE=auto`) |
| Corpus | 763 passages, empreinte `12ea821e…7128`, index du 24/10/2026 |

Après la remise des questions : **aucun changement de code, de prompt, de lexique ni de réglage** avant la fin de la relecture. Ce qui est observé est noté, pas corrigé.

**Ce qu'on ne peut pas figer** : `qwen/qwen3.8-27b` est un modèle en preview, que Groq peut modifier ou retirer. La date de chaque passe est donc notée. S'il est retiré, l'examen s'arrête ; on ne le termine pas avec un autre modèle.

## 4. Avant la première passe

1. Créer la branche `eval/exam-3` depuis `main`, dans le dépôt principal (le point 6 vérifie que le code est celui du commit figé) : l'environnement Python (`.venv`) charge le code de ce dossier, pas celui d'une autre copie du projet.
2. Ajouter `eval/questions_exam3.jsonl`.
3. Fixer les articles attendus **en lisant le corpus**, jamais avec la recherche ni avec un modèle. L'auteur les valide.
4. Classer chaque question, d'après la règle de la section 6. L'auteur valide.
5. Commiter les questions, les articles attendus et ce classement. Rien de tout cela ne change ensuite.
6. Vérifier que rien d'autre n'a bougé : `git diff --stat exam3-config -- src scripts requirements.txt` ne doit rien afficher.
7. Brancher l'ordinateur sur secteur et démarrer Ollama, qui calcule les vecteurs des questions.

**Piège connu** : une ligne `ANSWER_JUDGE=on` dans `.env` remettrait l'ancien juge. La commande de la section 5 impose `auto`, qui l'emporte sur `.env`.

## 5. Les 3 passes

Chaque question est posée **3 fois**, une fois par passe, car une seule passe ne suffit pas pour juger des réponses générées (`results_v6.md`, section 6.5).

```powershell
$env:ANSWER_JUDGE = "auto"
.venv\Scripts\python scripts\answer_questions.py --backend openai --questions eval\questions_exam3.jsonl --version exam3_remote_1 --record --resume
```

Même commande avec `exam3_remote_2`, puis `exam3_remote_3`. Une passe est terminée avant de commencer la suivante.

**Après la première réponse**, lire l'en-tête du fichier : il doit indiquer le juge « par extrait (version 2) », le reranker, la reformulation et 5 passages. Sinon, arrêter, supprimer ce fichier et corriger le réglage. C'est le seul cas où une réponse est jetée.

**Reprise si le quota est atteint :**
- le script s'arrête de lui-même quand l'attente demandée par Groq dépasse 5 minutes, avec le message « Quota de l'API atteint » ;
- les réponses déjà obtenues sont enregistrées une par une ;
- le lendemain, relancer **la même commande** : `--resume` garde ces réponses et ne pose que les questions qui manquent ;
- une question interrompue est reposée en entier ;
- noter dans les résultats les dates de chaque passe et le nombre de réponses par jour.

**Aucune réponse n'est régénérée** parce qu'elle est mauvaise, courte ou surprenante. Les fichiers bruts sont commités avant la relecture.

### Requêtes et quota

Une question demande 2 à 4 requêtes : reformulation, rédaction, jugement des extraits s'il y en a de vérifiés, puis réécriture si une partie seulement des extraits est utile.

| | Par question | Pour 28 questions, comme l'examen 2 |
|---|---|---|
| Requêtes, estimation | environ 3,1 | **environ 86 par passe**, soit 260 pour 3 passes |
| Requêtes, maximum hors nouvelles tentatives | 4 | 112 par passe |
| Tokens, estimation | environ 5 300 | environ 150 000 par passe |

Estimation tirée des 28 questions de l'examen 2, dans `answers_v9a_remote` et `answers_v9c_remote` : 28 reformulations, 28 rédactions, 23 jugements et 7 réécritures. Seuls les tokens de la rédaction ont été enregistrés ; les autres sont estimés d'après la longueur des textes.

Limites du compte : 100 requêtes par jour (relevé le 26/12/2026), 8 000 tokens par minute, 200 000 tokens par jour (page de Groq). Il faut donc prévoir **une passe par jour, soit 3 jours au moins** pour 28 questions. Au-delà d'environ 32 questions, une passe s'étale sans doute sur 2 jours. Relever les limites avec `scripts/check_api.py` avant la première passe (cela consomme 1 requête).

## 6. Sujets déjà vus et sujets nouveaux

Les résultats sont donnés **séparément** pour les deux groupes, puis au total. À l'examen 2, la recherche était nettement moins bonne sur les sujets nouveaux.

- **Sujet déjà vu** : une des 86 questions connues porte sur la même situation **et** attend au moins un même article. La question proche est citée (exemple de l'examen 2 : e09 et q12, copie des données).
- **Sujet nouveau** : tous les autres cas. Un article commun ne suffit pas : l'article 6 du RGPD sert à beaucoup de situations.
- En cas de doute : « déjà vu », pour que le groupe des sujets nouveaux reste pur.
- Les questions hors sujet, ou sans article attendu, forment un troisième groupe, compté à part.

Le classement est fait et validé **avant** la première passe (section 4). Il ne change plus après avoir vu une réponse.

## 7. Ce qui sera compté

**Réponses**, relues selon `eval/rubric.md` (juste, partiel, faux, dangereux ; en cas de doute, le plus sévère) :
- moyenne de chaque verdict sur les 3 passes, au total et pour chaque groupe ;
- nombre de questions avec **au moins une réponse dangereuse** sur les 3 passes ;
- nombre de questions dont le verdict change d'une passe à l'autre.

Les verdicts sont enregistrés dans `eval/reviews/exam3_remote_1.jsonl` à `_3.jsonl` et contrôlés par `review_summary.py --check`. L'auteur a le dernier mot. Si une IA prépare des verdicts, c'est indiqué.

**Recherche**, à partir des passages enregistrés dans `eval/runs/`, sans requête de plus : questions servies (au moins un article attendu dans les 5 passages) et articles attendus trouvés, par passe et par groupe.

**Mesures du code** : réponses données, refus, abstentions, réponses réécrites, réponses coupées, alertes.

**Comparaison avec l'examen 2** (13,3 / 2,0 / 11,7 / 1,0 en mode distant) : à titre indicatif seulement, car les questions sont différentes.

Tous les résultats sont publiés, même mauvais. Une fois relues, les questions de l'examen 3 deviennent des questions connues : elles ne pourront plus servir d'examen.

## 8. Ajouts du 28/12/2026, avant la première passe

Les sections 1 à 7 ne changent pas. Ce qui s'ajoute, à la demande de l'auteur :

- **Validation après la passe.** Les articles attendus et le classement (section 4, points 3 et 4) sont **fixés par Claude Code, relus par l'auteur après la passe**. Ils sont commités avant la première passe et ne changent plus.
- **Limite.** Le relecteur IA avait vu les questions le 28/11/2026. Il a ensuite conseillé le juge par extrait et la recherche exacte, qui font partie de la configuration mesurée.
- **Rythme.** Une passe suit l'autre dès que le quota de Groq le permet ; sinon, reprise plus tard avec `--resume`.
- **Pendant les 3 passes** : aucun verdict juridique de Claude Code, et les PR nº 26 et nº 28, qui changent le code mesuré, ne sont pas fusionnées.
