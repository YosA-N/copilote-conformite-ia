# Résultats v10 : améliorer la recherche en mode distant (nuit du 26 au 27/12/2026)

Branche `v2/search`, créée depuis `v2/judge`. **Le réglage par défaut ne change pas** : ce document recommande, l'auteur décide.

## 1. Critère de choix, écrit avant les mesures

Cette section a été commitée avant toute mesure d'amélioration.

**Questions** : les 73 questions qui ont un article attendu (v0, v1, v2, questions de l'auteur, examen 2). Toutes ont déjà servi au réglage : ces chiffres ne sont pas ceux d'un examen.

**Configuration de référence** : le mode distant actuel, soit vecteurs `bge-m3`, lexique, reformulation, reranker sur 20 candidats, 2 passages au plus par article, 1er paragraphe ajouté, 5 passages. Les termes de reformulation sont ceux enregistrés dans `eval/runs/answers_v9a_remote.jsonl`, les mêmes pour toutes les variantes : aucun appel à Groq, et aucun hasard venant de la reformulation.

**Mesures, au niveau de l'article :**
1. **articles attendus trouvés** : nombre de couples (question, article attendu) présents dans les 5 passages. Une question peut attendre plusieurs articles ;
2. **questions servies** (hit@5) : nombre de questions avec au moins un article attendu dans les 5 passages ;
3. **questions perdues** : servies par la référence, plus servies par la variante ;
4. **temps** : secondes de recherche par question sur cette machine, médiane.

**Une variante est recommandée seulement si toutes ces conditions sont remplies :**
- au moins **2 questions servies de plus** que la référence (un écart d'une seule question peut être du hasard) ;
- **aucun recul** du hit@5 sur v0 ni sur v1 (règle de CLAUDE.md) ;
- **au plus 1 question perdue**, et au moins 3 gagnées pour 1 perdue ;
- le nombre d'articles attendus trouvés ne baisse pas ;
- temps de recherche médian au plus **1,5 fois** celui de la référence.

Si plusieurs variantes passent : celle qui trouve le plus d'articles attendus, puis la plus rapide. Si aucune ne passe, le document le dit et rien n'est recommandé.

**Règles :** 3 améliorations au plus, testées une à la fois, choisies d'après les causes du diagnostic et décrites avec leurs paramètres avant d'être mesurées. Aucune règle écrite pour une question précise. Tous les résultats sont écrits, même mauvais.

**Ce que ce critère ne dit pas** : trouver plus d'articles n'assure pas de meilleures réponses. Avant d'adopter une variante, il faudra générer des réponses et les faire relire par l'auteur (aucune réponse dangereuse créée).
