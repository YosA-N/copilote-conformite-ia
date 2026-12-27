# Journal de la nuit du 27 au 28/12/2026

Travail en autonomie, à la demande de l'auteur. Début : 22 h 05. Heures locales.

## Avancement

- [x] 1. Figer la configuration de l'examen 3
- [ ] 2. Examen 3 : articles attendus, classement, passe 1 (**pas commencé : le fichier des questions n'était pas là**)
- [x] 3. Interface web (PR en brouillon, à ne pas fusionner avant la fin des 3 passes)
- [x] 4. Sécurité
- [x] 5. Vitrine : README, questions d'entretien, LinkedIn, vidéo
- [x] 6. Relecture comme un recruteur technique
- [x] Bilan final

## Notes

- 22 h 07 : PR #25 (recherche exacte) fusionnée dans `main`, commit `0f0ff79`.
- 22 h 10 : protocole de l'examen 3 mis à jour avec ce commit (PR #24), puis étiquette `exam3-config` posée sur `0f0ff79`.
- Examen 3 : `Documents\examen3.txt` n'existe pas (vérifié plusieurs fois). Aucune requête envoyée à Groq.
- Interface web : PR #26 en brouillon. Essayée pour de vrai en mode local (63 s pour une réponse). Le mode distant n'a pas été essayé depuis la page : Groq est réservé à l'examen 3.
- Sécurité : revue, tests et `.gitignore` fusionnés (PR #27). Corrections du code dans la PR #28, en brouillon, à fusionner après l'examen 3.
- Vitrine : README court, pages détaillées dans `docs/`, 20 questions d'entretien, 2 posts, script vidéo (PR #29, fusionnée). Rien n'est publié ailleurs que dans ce dépôt.
- Relecture comme un recruteur : guide du dossier `eval/`, résumé en anglais, tests des scripts d'installation, chiffres du README recalculés par un test à partir des relectures.
- Trouvé, non corrigé (code mesuré) : `answer_questions.py` remplace un fichier de réponses existant sans prévenir si `--resume` est oublié. Les exemples de la documentation ne risquent plus d'écraser une version relue. À corriger dans le script après l'examen 3.
- Vérification du code mesuré après chaque fusion : `git diff --stat exam3-config -- src scripts requirements.txt` ne montre rien.

## Bilan

- **Examen 3 : 0 passe sur 3, 0 requête à Groq.** `Documents\examen3.txt` n'existait pas. Le protocole et la configuration sont figés (étiquette `exam3-config`).
- **Fusionnées** : PR #25 (recherche exacte), #24 (protocole de l'examen 3), #27 (revue de sécurité), #29 (vitrine), #30 (relecture du dépôt).
- **En attente, en brouillon, à fusionner après les 3 passes** : PR #26 (page web), puis #28 (corrections de sécurité). Essayées ensemble dans un dossier temporaire : aucun conflit, 464 tests passent.

### Pas vérifié

- La page web en mode distant, avec un vrai appel à Groq.
- Les corrections de la PR #28 avec un vrai appel à Groq (`scripts\check_api.py`).
- La revue de sécurité par un spécialiste humain.

### À faire après l'examen 3

1. Fusionner la PR #26, puis la #28.
2. Empêcher `answer_questions.py` de remplacer un fichier de réponses existant sans l'option `--resume`.
3. Passer `transformers` de 5.23.0 à 5.25.0, puis remesurer la recherche distante.
