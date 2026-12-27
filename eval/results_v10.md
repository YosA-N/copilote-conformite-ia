# Résultats v10 : améliorer la recherche en mode distant (nuit du 26 au 27/12/2026)

Branche `v2/search`, créée depuis `v2/judge`. **Résultat : aucune des 3 améliorations testées ne passe le critère, ni l'essai suivant à 8 passages (section 7) ; rien n'est recommandé.** Le réglage par défaut ne change pas.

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
| a01 | RGPD art. 9 | 15 | 18 | non | 3 | 0 sur 1 | écarté au reclassement |
| a02 | RGPD art. 6 | 18 | 16 | non | 14 | 0 sur 2 | écarté au reclassement |
| a02 | RGPD art. 5 | 9 | 17 | non | 46 | 0 sur 2 | écarté au reclassement |
| a03 | AI Act annexe III, point 4 | 2 | 9 | non | 29 | 0 sur 2 | écarté au reclassement |
| a03 | AI Act art. 26 | 24 | non lu | non | 26 | 0 sur 2 | hors des 20 candidats |
| a04 | RGPD art. 13 | 211 | non lu | non | 2 | 0 sur 2 | hors des 20 candidats |
| a04 | RGPD art. 6 | 464 | non lu | non | 11 | 0 sur 2 | hors des 20 candidats |
| a05 | RGPD art. 6 | 13 | 5 (5 après la limite, 7 après l'ajout des 1ers paragraphes) | non | 2 | 1 sur 2 | poussé dehors par un 1er paragraphe ajouté |
| e01 | RGPD art. 6 | 51 | non lu | non | 11 | 0 sur 2 | hors des 20 candidats |
| e01 | RGPD art. 13 | 3 | 15 | non | 1 | 0 sur 2 | écarté au reclassement |
| e04 | RGPD art. 32 | 53 | non lu | non | 2 | 0 sur 2 | hors des 20 candidats |
| e04 | RGPD art. 28 | 48 | non lu | non | 8 | 0 sur 2 | hors des 20 candidats |
| e08 | RGPD art. 6 | 17 | 9 | non | 12 | 1 sur 2 | écarté au reclassement |
| e10 | RGPD art. 5 | 2 | 10 | non | 8 | 1 sur 2 | écarté au reclassement |
| e11 | RGPD art. 87 | 18 | 20 | non | 125 | 1 sur 2 | écarté au reclassement |
| e12 | RGPD art. 6 | 21 | non lu | non | 2 | 1 sur 2 | hors des 20 candidats |
| e13 | RGPD art. 6 | 7 | 5 (5 après la limite, 6 après l'ajout des 1ers paragraphes) | non | 5 | 1 sur 2 | poussé dehors par un 1er paragraphe ajouté |
| e15 | RGPD art. 44 | 3 | 7 | non | 4 | 2 sur 3 | écarté au reclassement |
| e16 | AI Act art. 4 | 49 | non lu | non | 71 | 2 sur 3 | hors des 20 candidats |
| e17 | AI Act art. 26 | 32 | non lu | non | 9 | 1 sur 2 | hors des 20 candidats |
| e23 | RGPD art. 82 | 359 | non lu | non | 133 | 0 sur 2 | hors des 20 candidats |
| e23 | AI Act art. 26 | 14 | 18 | non | 42 | 0 sur 2 | écarté au reclassement |
| e25 | RGPD art. 29 | 6 | 19 | non | 37 | 1 sur 2 | écarté au reclassement |

### Causes, de la plus à la moins fréquente

1. **Écarté au reclassement : 13 articles sur 28.** L'article est parmi les 20 candidats, mais le reranker le classe au 7e rang ou plus loin. 5 étaient pourtant dans les 5 premiers avant lui : q38 (RGPD art. 10), a03 (AI Act annexe III, point 4), e01 (RGPD art. 13), e10 (RGPD art. 5), e15 (RGPD art. 44).
2. **Hors des 20 candidats : 13 articles sur 28.** Le reranker ne les lit jamais. La recherche par mots-clés (BM25) en place **8 sur 13** dans ses 20 premiers résultats.
3. **Poussé dehors par un 1er paragraphe ajouté : 2 articles sur 28** (a05 et e13, RGPD art. 6). L'article est 5e après le reranker, puis l'ajout du 1er paragraphe d'autres articles découpés (`SEARCH_FIRST_PARAGRAPH`) prend sa place.
4. **Limite de 2 passages par article : 0 sur 28.** Au niveau de l'article, elle garde toujours les 2 meilleurs passages, donc elle ne peut pas faire disparaître un article.

**Deux observations qui traversent ces causes :**
- **L'article 6 du RGPD (base légale) représente 8 des 28 articles manquants** : q14, a02, a04, a05, e01, e08, e12 et e13. Ces questions demandent « ai-je le droit de… » sans parler de base légale.
- **Le reranker ne lit que 512 tokens** pour la question et le passage (`MAX_LENGTH`), alors que 111 des 763 passages dépassent 1 700 caractères. Il ne voit donc pas la fin des longs articles, comme l'art. 13 (3 834 caractères) et l'art. 5 (2 371 caractères) du RGPD. `results_v4.md`, section 7, dit que le reranker lit chaque paire « en entier » : c'est inexact pour ces longs passages.

**Vérifié** : la recherche recalculée redonne exactement les passages enregistrés pour 70 questions sur 73. q34 n'en avait reçu que 4, faute de place dans le contexte ; les autres écarts viennent sans doute de la base vectorielle (section 5).

## 3. Les 3 améliorations à tester, fixées avant toute mesure

Chacune est générale et testée seule, contre la référence de la section 1, dans cet ordre.

| | Amélioration | Cause visée | Paramètres fixés | Coût attendu |
|---|---|---|---|---|
| 1 | **Ordre combiné** : le classement final fusionne le rang des vecteurs et celui du reranker, au lieu du reranker seul | Écarté au reclassement | fusion RRF, constante 60, sur les mêmes 20 candidats | aucun |
| 2 | **Candidats élargis** : le reranker lit aussi les meilleurs résultats BM25 absents des 20 candidats | Hors des 20 candidats | 10 candidats BM25 au plus, en plus des 20 | jusqu'à 1,5 fois le temps du reranker |
| 3 | **Passages lus en entier** par le reranker | Longs passages coupés | 1 024 tokens au lieu de 512 | plus long, sur les longs passages seulement |

**Pourquoi reprendre BM25, déjà rejeté sur v1 ?** La version rejetée fusionnait les deux classements et choisissait directement les passages. Ici, BM25 ne fait qu'ajouter des candidats : c'est le reranker qui les classe. Le diagnostic le justifie : 8 des 13 articles jamais lus par le reranker sont dans les 20 premiers de BM25.

## 4. Résultats : aucune des 3 améliorations ne passe le critère

Mesures du 27/12/2026, `scripts/measure_search_variants.py`, au niveau de l'article. **0 requête à Groq.**

| | Référence | 1. Ordre combiné | 2. Candidats élargis (BM25) | 3. Passages lus en entier |
|---|---|---|---|---|
| Articles attendus trouvés (sur 99) | 71 | **73** | 72 | 71 |
| Questions servies (sur 73) | 63 | 63 | 63 | 63 |
| v0 (sur 10) | 10 | **9** | 10 | 10 |
| v1 (sur 17) | 16 | 16 | 16 | 16 |
| v2 (sur 17) | 15 | 16 | 15 | 14 |
| Questions de l'auteur (sur 5) | 1 | 2 | 0 | 1 |
| Examen 2 (sur 24) | 21 | 20 | 22 | 22 |
| Questions gagnées | — | q38, a03 | e04 | e01 |
| Questions perdues | — | q10, e12 | a05 | q34 |
| Temps du reranker, par rapport à la référence | 1 (36,7 s) | 1 (mêmes calculs) | 1,77 | 1,23 |
| **Conditions non remplies** | — | gain d'au moins 2 questions ; recul sur v0 ; trop de pertes | gain d'au moins 2 questions ; trop de pertes ; temps | gain d'au moins 2 questions ; trop de pertes |

**Lecture :**
- **Chaque amélioration fait entrer un ou deux bons articles, et en fait sortir autant.** Il n'y a que 5 places.
- **BM25 trouve bien les articles manquants, mais le reranker ne les retient pas tous.** Il apporte 7 articles attendus de plus parmi les candidats ; 3 seulement arrivent dans les 5 passages (e04 art. 32, e12 art. 6, e17 art. 26).
- **Lire les passages en entier ne change presque rien** : la limite de 512 tokens n'est pas une cause importante des oublis.

**Temps à prendre avec prudence** : mesuré sur 8 questions, l'une après l'autre. La charge de la batterie est tombée de 64 % à 18 % pendant ce chronométrage ; l'ordinateur a sans doute tourné en partie sur batterie. Aucun rejet ne dépend seulement du temps.

## 5. Autre constat : la base vectorielle n'est pas tout à fait stable

L'index de Chroma est **approximatif** (HNSW). Avec des vecteurs identiques, trois lancements ont oublié de vrais candidats parmi les 20 premiers pour 2, 3 et 0 questions sur 73, dont un candidat de rang 3 (q22). Aucun article attendu n'était touché ici.

Avec 763 passages seulement, une recherche exacte coûterait très peu. Ce ne serait pas une amélioration des résultats, mais une source de hasard en moins dans les mesures. Rien n'était changé à ce stade ; la suite est en section 8.

## 6. Recommandation

1. **Ne rien changer à la recherche** pour l'instant.
2. **Une seule piste à tester ensuite, si l'auteur est d'accord : donner 8 passages au lieu de 5 au modèle distant** (testée depuis : section 7, critère non rempli). Le diagnostic la suggère : après le reranker, 4 articles attendus manquants sont entre la 6e et la 8e place (e13, a05, q14, e15). Avec 8 passages, l'espace manque moins et rien n'a besoin de sortir.
   - 8 passages avaient été écartés en séance 6, mais pour le modèle local : plus lent, des passages retirés faute de contexte, et rien de plus trouvé sur les 32 questions d'alors (`CLAUDE.md`, « Recherche retenue »).
   - Risque : plus de texte peut distraire le modèle, et le quota de Groq serait consommé plus vite. Il faudrait donc générer des réponses et les relire avant d'adopter ce réglage.
3. **Piste de fond** : l'article 6 du RGPD manque dans 8 questions qui ne parlent pas de base légale. C'est un article implicite, que la recherche par ressemblance trouve mal.

**Limites** : une seule série de reformulations, celles enregistrées en v9a. D'autres termes donneraient d'autres rangs. Ces 73 questions ont déjà servi au réglage.

## 7. Essai suivant : 8 passages en mode distant (critère écrit avant les mesures)

L'auteur a donné son accord le 27/12/2026. Cette partie a été commitée avant toute mesure sur 8 passages.

**Ce qui change** : `SEARCH_K=8` au lieu de 5, en mode distant seulement. Les 5 premiers passages restent les mêmes ; 3 s'ajoutent.

**Contrainte réelle** : le niveau gratuit de Groq accepte 8 000 tokens par minute, donc une requête ne peut pas dépasser ce total, réponse comprise (2 000 tokens réservés). Sur les 86 prompts enregistrés, un token vaut au moins 3,74 caractères. La limite est donc fixée à `LLM_NUM_CTX=9600` pour cet essai : `fit_passages` retire les derniers passages qui ne tiennent pas, comme aujourd'hui.

**Étape A, la recherche, sans appel à Groq.** On compte les articles attendus présents **après** ce retrait. On passe à l'étape B seulement si :
- au moins **2 questions servies de plus** que les 63 de la référence ;
- aucune question perdue.

**Étape B, les réponses, dans la limite de 100 requêtes par jour.** Questions posées :
1. toutes celles qui gagnent un article attendu à l'étape A ;
2. les 13 questions sans article attendu, pour vérifier que plus de texte ne pousse pas à répondre hors sujet ;
3. un groupe témoin : une question sur 5 parmi les autres, dans l'ordre des fichiers.

Mêmes termes de reformulation enregistrés, même juge par extrait. La comparaison se fait avec les réponses à 5 passages de `answers_v9c_remote.md`. L'essai est jugé prometteur seulement si :
- les **13 questions sans article attendu sont toujours refusées** ;
- un extrait vérifié vient du nouvel article attendu dans **au moins la moitié** des questions du groupe 1 ;
- **au plus 1** question du groupe témoin passe d'une réponse à un refus ou à une abstention ;
- aucune réponse coupée.

**Même prometteur, l'essai ne change pas le réglage** : ces mesures ne disent pas si les réponses sont justes. L'auteur les relit, puis décide.

### Résultat de l'étape A : le critère n'est pas rempli, l'étape B n'est pas lancée

Mesure du 27/12/2026, avec les scores du reranker déjà en cache. **0 requête à Groq.**

| | 5 passages (référence) | 8 passages, `LLM_NUM_CTX=9600` | 8 passages, contexte actuel (8192) | 8 passages, sans limite |
|---|---|---|---|---|
| Articles attendus trouvés (sur 99) | 71 | **75** | 73 | 75 |
| Questions servies (sur 73) | 63 | **63** | 63 | 63 |
| Questions gagnées / perdues | — | 0 / 0 | 0 / 0 | 0 / 0 |
| Questions qui reçoivent bien les 8 passages | — | 70 sur 73 | 37 sur 73 | 73 sur 73 |

- **Aucune question servie de plus**, alors que le critère en demandait au moins 2.
- **4 articles attendus de plus, pour des questions déjà servies** : q14, a05 et e13 (RGPD art. 6), e15 (RGPD art. 44). Ces questions avaient déjà un de leurs articles attendus ; elles en auraient un second.
- **La limite du contexte compte** : avec le réglage actuel (8192), la moitié des questions ne recevraient pas les 8 passages.
- Pour 3 questions (q05, q26, e21), un candidat sur 20 n'avait pas de score en cache, à cause de l'index approximatif (section 5) ; il est ignoré.

**Recommandation : garder 5 passages.** 8 passages ne servent aucune question de plus. Ils pourraient rendre quelques réponses plus complètes, surtout sur la base légale, mais cela reste à prouver : seules des réponses générées puis relues le diraient, et le critère fixé d'avance ne prévoyait pas de les lancer dans ce cas.

## 8. Recherche exacte au lieu de l'index approximatif

À la demande de l'auteur, branche `fix/exact-search`, 27/12/2026. Suite de la section 5.

**Ce qui change** : la question est comparée aux 763 vecteurs, au lieu de passer par l'index approximatif de Chroma (HNSW). Chroma garde les vecteurs, l'index n'est pas reconstruit. À score égal, les passages sont rangés par identifiant. **Aucun autre réglage ne change.**

**Contrôle** : `scripts/check_exact_search.py`, les 86 questions connues (73 avec un article attendu), par la vraie fonction de recherche. Les termes de reformulation sont ceux enregistrés dans `eval/runs/answers_v9a_remote.jsonl`. **0 requête à Groq.** Chaque lancement a son propre processus et recalcule les vecteurs des questions.

| | Mode local | Mode distant |
|---|---|---|
| Questions dont les passages diffèrent entre deux lancements | **0 sur 86** | **0 sur 86** |
| Questions servies avant → après (sur 73) | 51 → 51 | 63 → 63 |
| Questions perdues / gagnées | 0 / 0 | 0 / 0 |
| Questions dont les passages changent par rapport à avant | 1 (a02) | 1 (e01) |

- **Les deux changements viennent de vrais candidats que l'ancien index oubliait.** Pour a02, l'art. 72 de l'AI Act entre à la 4e place : il est 6e par ressemblance, avant la limite de 2 par article. Pour e01, l'art. 80 du RGPD sort : il est 21e, et n'était parmi les 20 candidats que parce qu'un passage plus proche manquait. Aucun article attendu n'est concerné.
- **Temps** (146 vecteurs de question, 3 essais en alternance, sur secteur) : 4,3 à 4,9 ms par question, contre 5,2 à 5,3 ms avant. La première question prend environ 70 ms de plus, le temps de lire les vecteurs une fois. C'est négligeable : une question distante demande environ 30 s.

**Limites :**
- Au second lancement, les scores du reranker venaient du cache. Trois questions recalculées sans cache (q22, a05, e01) redonnent les mêmes passages.
- **En usage réel, le mode distant garde une part de hasard** : le modèle peut proposer d'autres termes de reformulation d'une fois à l'autre. Ici, ils étaient fixés.
- Le calcul compare tous les passages. Son temps augmente avec leur nombre : un corpus beaucoup plus grand demanderait de refaire cette mesure.
