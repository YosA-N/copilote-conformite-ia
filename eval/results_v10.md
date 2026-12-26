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

## 2. Diagnostic : où se perdent les articles attendus

**Méthode** : les 73 questions, avec les termes de reformulation enregistrés, et les 5 passages réellement donnés au modèle dans `answers_v9a_remote`. Le rang est celui du meilleur passage de l'article. « Avant » : recherche par vecteurs. « Après » : ordre du reranker, qui ne lit que les 20 premiers candidats.

**Constat** : ces 73 questions attendent 99 articles. **28 manquent dans les 5 passages, sur 22 questions**, dont 10 questions sans aucun article attendu (q24, q38, q44, a01, a02, a03, a04, e01, e04, e23).

| Question | Article manquant | Rang avant le reranker | Rang après | Retiré par la limite de 2 par article | Rang BM25 | Autres articles attendus présents | Cause |
|---|---|---|---|---|---|---|---|
| q09 | AI Act art. 26 | 42 | non lu | non | 31 | 1 sur 2 | hors des 20 candidats |
| q14 | RGPD art. 6 | 20 | 7 | non | 10 | 1 sur 2 | écarté au reclassement |
| q24 | AI Act art. 5 | 81 | non lu | non | 20 | 0 sur 1 | hors des 20 candidats |
| q38 | RGPD art. 10 | 1 | 7 | non | 10 | 0 sur 1 | écarté au reclassement |
| q44 | AI Act art. 113 | 125 | non lu | non | 138 | 0 sur 1 | hors des 20 candidats |
| a01 | RGPD art. 9 | 15 | au-delà des places gardées (rang exact à calculer) | non | 3 | 0 sur 1 | écarté au reclassement |
| a02 | RGPD art. 6 | 18 | au-delà des places gardées (rang exact à calculer) | non | 14 | 0 sur 2 | écarté au reclassement |
| a02 | RGPD art. 5 | 9 | au-delà des places gardées (rang exact à calculer) | non | 46 | 0 sur 2 | écarté au reclassement |
| a03 | AI Act annexe III, point 4 | 2 | au-delà des places gardées (rang exact à calculer) | non | 29 | 0 sur 2 | écarté au reclassement |
| a03 | AI Act art. 26 | 24 | non lu | non | 26 | 0 sur 2 | hors des 20 candidats |
| a04 | RGPD art. 13 | 211 | non lu | non | 2 | 0 sur 2 | hors des 20 candidats |
| a04 | RGPD art. 6 | 464 | non lu | non | 11 | 0 sur 2 | hors des 20 candidats |
| a05 | RGPD art. 6 | 13 | au-delà des places gardées (rang exact à calculer) | non | 2 | 1 sur 2 | écarté au reclassement |
| e01 | RGPD art. 6 | 51 | non lu | non | 11 | 0 sur 2 | hors des 20 candidats |
| e01 | RGPD art. 13 | 3 | au-delà des places gardées (rang exact à calculer) | non | 1 | 0 sur 2 | écarté au reclassement |
| e04 | RGPD art. 32 | 53 | non lu | non | 2 | 0 sur 2 | hors des 20 candidats |
| e04 | RGPD art. 28 | 48 | non lu | non | 8 | 0 sur 2 | hors des 20 candidats |
| e08 | RGPD art. 6 | 17 | au-delà des places gardées (rang exact à calculer) | non | 12 | 1 sur 2 | écarté au reclassement |
| e10 | RGPD art. 5 | 2 | au-delà des places gardées (rang exact à calculer) | non | 8 | 1 sur 2 | écarté au reclassement |
| e11 | RGPD art. 87 | 18 | au-delà des places gardées (rang exact à calculer) | non | 125 | 1 sur 2 | écarté au reclassement |
| e12 | RGPD art. 6 | 21 | non lu | non | 2 | 1 sur 2 | hors des 20 candidats |
| e13 | RGPD art. 6 | 7 | au-delà des places gardées (rang exact à calculer) | non | 5 | 1 sur 2 | écarté au reclassement |
| e15 | RGPD art. 44 | 3 | au-delà des places gardées (rang exact à calculer) | non | 4 | 2 sur 3 | écarté au reclassement |
| e16 | AI Act art. 4 | 49 | non lu | non | 71 | 2 sur 3 | hors des 20 candidats |
| e17 | AI Act art. 26 | 32 | non lu | non | 9 | 1 sur 2 | hors des 20 candidats |
| e23 | RGPD art. 82 | 359 | non lu | non | 133 | 0 sur 2 | hors des 20 candidats |
| e23 | AI Act art. 26 | 14 | au-delà des places gardées (rang exact à calculer) | non | 42 | 0 sur 2 | écarté au reclassement |
| e25 | RGPD art. 29 | 6 | au-delà des places gardées (rang exact à calculer) | non | 37 | 1 sur 2 | écarté au reclassement |

### Causes, de la plus à la moins fréquente

1. **Écarté au reclassement : 15 articles sur 28.** L'article est parmi les 20 candidats, mais le reranker lui préfère d'autres passages. 5 étaient même dans les 5 premiers avant lui : q38 (RGPD art. 10), a03 (AI Act annexe III, point 4), e01 (RGPD art. 13), e10 (RGPD art. 5), e15 (RGPD art. 44).
2. **Hors des 20 candidats : 13 articles sur 28.** Le reranker ne les lit jamais. La recherche par mots-clés (BM25) en place **8 sur 13** dans ses 20 premiers résultats.
3. **Limite de 2 passages par article : 0 sur 28.** Au niveau de l'article, elle garde toujours les 2 meilleurs passages, donc elle ne peut pas faire disparaître un article.

**Deux observations qui traversent ces causes :**
- **L'article 6 du RGPD (base légale) représente 8 des 28 articles manquants** : q14, a02, a04, a05, e01, e08, e12 et e13. Ces questions demandent « ai-je le droit de… » sans parler de base légale.
- **Le reranker ne lit que 512 tokens** pour la question et le passage (`MAX_LENGTH`), alors que 111 des 763 passages dépassent 1 700 caractères. Il ne voit donc pas la fin des longs articles, comme l'art. 13 (3 834 caractères) et l'art. 5 (2 371 caractères) du RGPD. `results_v4.md`, section 7, dit que le reranker lit chaque paire « en entier » : c'est inexact pour ces longs passages.

**Vérifié** : les scores recalculés du reranker sont identiques à ceux enregistrés dans `answers_v9a_remote` (écart nul sur les 5 questions recalculées : q09, q14, q24, q38, q44). **Pas encore calculé** : le rang exact après le reranker des 13 autres articles écartés au reclassement.

## 3. Les 3 améliorations à tester, fixées avant toute mesure

Chacune est générale et testée seule, contre la référence de la section 1, dans cet ordre.

| | Amélioration | Cause visée | Paramètres fixés | Coût attendu |
|---|---|---|---|---|
| 1 | **Ordre combiné** : le classement final fusionne le rang des vecteurs et celui du reranker, au lieu du reranker seul | Écarté au reclassement | fusion RRF, constante 60, sur les mêmes 20 candidats | aucun |
| 2 | **Candidats élargis** : le reranker lit aussi les meilleurs résultats BM25 absents des 20 candidats | Hors des 20 candidats | 10 candidats BM25 au plus, en plus des 20 | jusqu'à 1,5 fois le temps du reranker |
| 3 | **Passages lus en entier** par le reranker | Longs passages coupés | 1 024 tokens au lieu de 512 | plus long, sur les longs passages seulement |

**Pourquoi reprendre BM25, déjà rejeté sur v1 ?** La version rejetée fusionnait les deux classements et choisissait directement les passages. Ici, BM25 ne fait qu'ajouter des candidats : c'est le reranker qui les classe. Le diagnostic le justifie : 8 des 13 articles jamais lus par le reranker sont dans les 20 premiers de BM25.
