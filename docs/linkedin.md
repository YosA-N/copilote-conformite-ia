# Deux brouillons de posts LinkedIn

À relire et à adapter avant de publier. Rien n'a été publié. L'examen 3 est terminé (01/01/2027) : vérifier les chiffres dans [resultats.md](resultats.md) avant de publier.

## Brouillon 1 : le projet

Image conseillée : `docs/images/page-web.jpg`.

> Une petite association doit appliquer le RGPD, et maintenant l'AI Act. Elle n'a souvent pas de juriste. Elle peut poser la question à un chatbot, mais celui-ci peut inventer une obligation, et rien ne permet de le voir.
>
> J'ai donc construit un assistant open source qui répond en français et qui montre la phrase exacte de la loi. Le modèle recopie d'abord les phrases qu'il utilise. Le code vérifie ensuite que chacune existe mot pour mot dans le texte officiel. Si aucune n'est retrouvée, il refuse de répondre.
>
> Ce que j'en retiens :
> • Le plus difficile est de trouver le bon article. La rédaction vient après.
> • Un petit modèle sur mon ordinateur n'est pas assez fiable : environ 6 réponses dangereuses sur 28 à l'examen où je l'ai testé.
> • Un modèle plus gros fait mieux, avec 1 réponse dangereuse sur 28 en moyenne. Il faut donc toujours vérifier l'article cité.
>
> Je débute en programmation. Le code a été écrit avec Claude Code. J'ai fixé les règles, pris les décisions et validé les relectures.
>
> Le code, les questions et toutes les réponses, bonnes ou mauvaises, sont publics : https://github.com/YosA-N/copilote-conformite-ia
>
> Si vous travaillez sur la conformité dans une PME ou une association, je serais intéressé par votre avis.

## Brouillon 2 : la leçon sur l'évaluation

> Mon assistant juridique trouvait le bon article 26 fois sur 27. J'étais content du résultat.
>
> Puis je lui ai fait passer un examen, avec des questions qu'il n'avait jamais vues. Il a trouvé le bon article 10 fois sur 22.
>
> L'explication est simple : j'avais réglé le système sur les questions qui servaient à le mesurer. Cela s'appelle le sur-apprentissage.
>
> Depuis, je suis quatre règles :
> 1. Les questions d'examen sont écrites hors du projet et n'y entrent qu'au moment de l'examen.
> 2. La configuration est figée avant l'examen.
> 3. Chaque question est posée trois fois, car les réponses changent d'une fois à l'autre.
> 4. Le critère de choix est écrit avant la mesure. Quatre idées d'amélioration ont été abandonnées de cette façon.
>
> Un troisième examen vient de se terminer. La nouvelle version refuse beaucoup moins de répondre, mais elle ne donne pas plus de réponses justes, et elle en donne plus de dangereuses. Je publie ce résultat quand même : il montre où travailler ensuite.
>
> Le projet est un assistant open source sur le RGPD et l'AI Act, écrit avec l'aide de Claude Code : https://github.com/YosA-N/copilote-conformite-ia
