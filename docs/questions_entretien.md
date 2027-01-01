# 20 questions d'entretien sur ce projet

Des réponses courtes, à redire avec vos mots. Tous les chiffres viennent du dépôt ([résultats](resultats.md), [rapport technique](rapport_technique.md)).

## Le projet

**1. Présentez le projet en trente secondes.**
C'est un assistant qui répond en français aux questions des PME et des associations sur le RGPD et l'AI Act. Il cherche les bons passages de la loi, puis un modèle de langage rédige une réponse à partir de ces passages. Le code vérifie que chaque phrase citée existe mot pour mot dans la loi.

**2. Pourquoi ne pas simplement utiliser un chatbot généraliste ?**
Un chatbot peut inventer un article ou une durée avec beaucoup d'assurance. Sur un sujet juridique, c'est l'erreur la plus grave. Ici, l'utilisateur voit la phrase exacte et le lien vers l'article, et le copilote refuse de répondre s'il ne trouve pas d'appui.

**3. Quelle est votre part, et quelle est celle de l'IA ?**
Claude Code a écrit le code. J'ai fixé les objectifs et les règles, choisi entre les options, relu les réponses et décidé ce qui était gardé ou abandonné. Je peux expliquer chaque étape et pourquoi elle est là.

## Le RAG

**4. Qu'est-ce qu'un RAG ?**
Retrieval-Augmented Generation : on cherche d'abord des documents utiles, puis on les donne au modèle avec la question. Le modèle n'a pas besoin de connaître la loi par cœur, et on peut vérifier d'où vient la réponse.

**5. Qu'est-ce qu'un embedding ?**
Une liste de nombres qui représente le sens d'un texte. Deux textes proches par le sens ont des vecteurs proches. On mesure cette proximité avec la similarité cosinus. Le projet utilise `bge-m3`, un modèle multilingue qui tourne sur l'ordinateur.

**6. Comment avez-vous découpé les textes ?**
Par article, car c'est l'unité que l'on cite en droit. Un article trop long est découpé par paragraphe, avec 4 000 caractères au plus. On obtient 763 passages. On garde au plus 2 passages du même article, pour qu'un long article n'occupe pas toutes les places.

**7. Pourquoi une recherche exacte et pas un index approximatif ?**
Un index approximatif (HNSW) est utile avec des millions de vecteurs. Avec 763 passages, comparer la question à tous est aussi rapide. L'index approximatif oubliait parfois un bon passage d'un lancement à l'autre : la recherche exacte a supprimé cette variation.

**8. À quoi sert le reranker ?**
La recherche par vecteurs est rapide mais grossière. Le reranker (cross-encoder) lit la question et chaque candidat ensemble, puis reclasse les 20 meilleurs. Il est plus précis, mais plus lent : il est activé seulement en mode distant.

**9. Avez-vous essayé la recherche par mots-clés ?**
Oui, une recherche hybride avec BM25. Elle était moins bonne sur nos questions, donc elle n'est pas activée. À la place, un petit lexique ajoute les termes juridiques des mots courants, par exemple « DPO » vers « délégué à la protection des données ».

## La fiabilité

**10. Comment limitez-vous les hallucinations ?**
Le modèle recopie d'abord des phrases des passages, puis rédige. Le code compare chaque phrase au texte de la loi. Si aucune n'est retrouvée, la réponse est remplacée par un refus. Les sources sont construites par le code, jamais par le modèle.

**11. Est-ce suffisant ?**
Non. Un extrait vérifié prouve que la phrase existe, pas qu'elle répond à la question. Le modèle peut citer une vraie phrase et en tirer une mauvaise conclusion. C'est pourquoi il y a aussi des alertes, un juge de pertinence et surtout une relecture humaine.

**12. Qu'est-ce que le juge de pertinence ?**
Un deuxième appel au modèle, qui dit si les extraits répondent à la question. Au début, il donnait un seul avis pour tous les extraits et s'abstenait parfois à tort. En mode distant, il juge maintenant chaque extrait. Sur 86 questions, les abstentions alors que le bon article était présent sont passées de 8 à 0, mais les réponses données sans le bon article sont passées de 3 à 6.

## L'évaluation

**13. Comment mesurez-vous la qualité ?**
En deux temps. Pour la recherche, le hit@5 : le bon article est-il dans les 5 passages ? Pour les réponses, une relecture avec quatre verdicts : juste, partielle, fausse, dangereuse. En cas de doute, on garde le plus sévère.

**14. Quels sont vos résultats ?**
À l'examen 2, 28 questions neuves posées 3 fois : en moyenne 13,3 réponses justes et 1 dangereuse en mode distant, contre 6 justes et 6,3 dangereuses en mode local. Le mode local n'est donc pas fiable. Un troisième examen, sur la version 2 du mode distant, a donné 12,3 réponses justes et 2,7 dangereuses : elle refuse beaucoup moins, mais elle ne répond pas mieux. Le problème principal est la recherche du bon article.

**15. Qu'est-ce que le sur-apprentissage dans ce projet ?**
Le système était réglé sur les mêmes questions que celles qui le mesuraient. Le bon article était trouvé 26 fois sur 27 sur ces questions, mais 10 fois sur 22 sur des questions neuves. Depuis, chaque examen utilise des questions jamais vues et une configuration figée avant.

**16. Pourquoi poser trois fois la même question ?**
Parce que les réponses varient. Avec la même configuration, une première série ne contenait aucune réponse dangereuse, et une seconde passe sur 29 des mêmes questions en contenait 4. Une seule passe ne suffit pas pour comparer deux versions.

**17. Donnez un exemple d'idée abandonnée.**
Donner 8 passages au lieu de 5 en mode distant. Le critère était écrit avant la mesure : au moins 2 questions servies de plus. Le résultat était de 63 sur 73 dans les deux cas, donc rien n'a changé. Écrire le critère avant évite de se convaincre après coup.

## La technique et les limites

**18. Quelles contraintes de matériel aviez-vous ?**
Une carte graphique de 4 Go. Le modèle local occupe 3,68 Go avec un contexte de 8 192 tokens. Les embeddings des questions sont donc calculés sur le processeur, pour laisser la carte au modèle qui rédige.

**19. Que se passe-t-il pour les données personnelles et la sécurité ?**
En mode local, rien ne sort de l'ordinateur. En mode distant, le code refuse d'envoyer un e-mail, un téléphone, un IBAN ou un numéro de sécurité sociale qu'il reconnaît. Il ne reconnaît pas les noms : c'est un filet, pas une garantie. La clé de l'API reste dans un fichier ignoré par Git, et un contrôle automatique cherche les secrets avant chaque commit.

**20. Que feriez-vous ensuite ?**
D'abord améliorer la recherche, car c'est la principale faiblesse : l'article 6 du RGPD, sur la base légale, manque souvent parce que les questions n'en parlent pas directement. Ensuite, ajouter les fiches de la CNIL. Enfin, tester avec de vraies questions d'associations et une relecture par un juriste.
