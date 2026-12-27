# Journal de la nuit du 27 au 28/12/2026

Travail en autonomie, à la demande de l'auteur. Début : 22 h 05. Heures locales.

## Avancement

- [x] 1. Figer la configuration de l'examen 3
- [ ] 2. Examen 3 : articles attendus, classement, passe 1
- [x] 3. Interface web (PR en brouillon, à ne pas fusionner avant la fin des 3 passes)
- [x] 4. Sécurité
- [ ] 5. Vitrine : README, questions d'entretien, LinkedIn, vidéo
- [ ] 6. Relecture comme un recruteur technique
- [ ] Bilan final

## Notes

- 22 h 07 : PR #25 (recherche exacte) fusionnée dans `main`, commit `0f0ff79`.
- 22 h 10 : protocole de l'examen 3 mis à jour avec ce commit (PR #24), puis étiquette `exam3-config` posée sur `0f0ff79`.
- Examen 3 : `Documents\examen3.txt` n'existe pas (vérifié plusieurs fois). Aucune requête envoyée à Groq.
- Interface web : PR #26 en brouillon. Essayée pour de vrai en mode local (63 s pour une réponse). Le mode distant n'a pas été essayé depuis la page : Groq est réservé à l'examen 3.
- Sécurité : revue, tests et `.gitignore` fusionnés (PR #27). Corrections du code dans la PR #28, en brouillon, à fusionner après l'examen 3.
- Vérification du code mesuré après chaque fusion : `git diff --stat exam3-config -- src scripts requirements.txt` ne montre rien.
