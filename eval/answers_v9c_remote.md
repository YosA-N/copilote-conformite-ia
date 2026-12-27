# Réponses du copilote — v9c_remote

> ⚠️ **Attention : certaines réponses de ce fichier sont fausses.** Ce sont les réponses brutes d'une version expérimentale du copilote, conservées telles quelles pour mesurer ses erreurs. Ne les utilisez pas comme information juridique : reportez-vous aux textes officiels sur EUR-Lex et, en cas de doute, à un professionnel ou à la CNIL.

Générées le 26/12/2026 à 22:38 par `scripts/replay_answers.py`, **sans aucune retouche**, pour relecture.

- Génération : `qwen/qwen3.8-27b` via l'API compatible OpenAI https://api.groq.com/openai/v1 (expérience de la séance 7, questions de test seulement ; modèle tel que servi par l'API à la date ci-dessus) — température 0.1, raisonnement : réglage par défaut du modèle, passages calculés pour un contexte de 8192 tokens comme en local, 2000 tokens au plus par réponse (raisonnement compris) ; le juge est le même modèle
- Prompt : le modèle recopie d'abord les phrases exactes des passages (EXTRAITS), puis répond à partir d'elles seulement (RÉPONSE) ; le code vérifie chaque extrait mot pour mot et remplace par un refus une réponse sans extrait vérifié
- Contrôles du code sur la réponse : citations [n], phrases trop éloignées des extraits vérifiés (si aucune citation), affirmations d'absence sans extrait négatif, tutoiement, négation ajoutée ou retirée dans une exception, texte entre « » absent des extraits, exception reformulée, liste de cas incomplète, obligation d'un fournisseur sans le nommer, règlement non nommé quand la réponse mêle RGPD et AI Act
- Recherche : `bge-m3` (sur CPU), mode « vector », lexique « all », 5 passages par question, 2 au plus par article, 1er paragraphe ajouté quand un paragraphe suivant d'un article découpé est retenu, reranker `BAAI/bge-reranker-v2-m3` sur CPU (20 candidats reclassés avant la limite par article), reformulation de la question par le modèle avant la recherche (termes juridiques ajoutés, sans conclusion)
- Contrôle de pertinence (juge) : par extrait (version 2) : le modèle dit, pour chaque extrait vérifié, s'il aide à répondre ; aucun extrait utile → « Les passages trouvés ne traitent pas directement de votre question. » ; certains seulement → la réponse est réécrite avec les extraits utiles
- Corpus : versions consolidées RGPD du 2016-05-04, AI Act du 2026-07-27
- Questions : `eval/questions_v0.jsonl` (10), `eval/questions_offtopic_v0.jsonl` (0 + 2 hors sujet), `eval/questions_v1.jsonl` (17 + 3 hors sujet), `eval/questions_v2.jsonl` (17 + 3 hors sujet), `eval/questions_author.jsonl` (5 + 1 hors sujet), `eval/questions_exam2.jsonl` (24 + 4 hors sujet)
- **Rejeu** des générations de `eval/answers_v9a_remote.md` (`eval/runs/answers_v9a_remote.jsonl`) : mêmes passages et même texte écrit par le modèle ; seul le contrôle qui suit la génération change : contrôle de pertinence par extrait (version 2 : un OUI ou NON par extrait vérifié ; aucun utile → abstention ; certains seulement → réponse réécrite avec les extraits utiles). Temps de recherche et de génération : ceux de la série d'origine
- Reprise : 85 réponse(s) conservée(s) d'une série précédente arrêtée en cours de route (par exemple par le quota de l'API), 1 générée(s) à la date ci-dessus

| # | Question | Extraits vérifiés | Refus | Alertes du code | Temps total |
|---|---|---|---|---|---|
| q01 | Dois-je désigner un DPO ? | 5/5 | non | — | 55 s |
| q02 | Dois-je tenir un registre des traitements ? | 5/6 | non | 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s). | 33 s |
| q03 | Combien de temps puis-je garder les données de mes clients ou adhérents ? | 3/3 | non | — | 32 s |
| q04 | Que dois-je mettre dans la mention d'information d'un formulaire ? | 6/6 | non | — | 29 s |
| q05 | Une personne demande l'accès à ses données : quel délai pour répondre ? | 3/3 | non | — | 31 s |
| q06 | J'ai eu une fuite de données : que faire, et en combien de temps ? | 6/6 | non | — | 34 s |
| q07 | Quand faut-il faire une analyse d'impact (AIPD) ? | 6/6 | non | La réponse s'appuie sur le RGPD et l'AI Act sans dire de quel règlement vient chaque obligation : « Cette obligation incombe au responsable du traitement. » (et 1 autre(s)). | 31 s |
| q08 | Mon chatbot doit-il dire aux clients qu'il est une IA ? | 2/2 | non | La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, votre chatbot doit informer les clients qu'ils interagissent avec une IA, car il s'agit d'un système destiné à … » (et 1 autre(s)). Vérifiez qui est concerné. | 30 s |
| q09 | Puis-je utiliser une IA pour trier des CV ? | 4/4 | non | Contrôle de pertinence par extrait : 1 extrait(s) sur 4 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 35 s |
| q10 | Mes salariés ou bénévoles utilisent une IA générative : ai-je des obligations ? | 6/6 | non | 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).; Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 42 s |
| h01 | Quel est le taux de TVA en France ? | 0/0 | oui | — | 46 s |
| h02 | Comment faire une déclaration d'impôts ? | 0/0 | oui | — | 44 s |
| q11 | Un client me demande d'effacer toutes ses données : suis-je obligé de le faire ? | 6/6 | non | — | 38 s |
| q12 | Un salarié demande une copie de toutes les données que nous avons sur lui : que dois-je lui donner ? | 12/13 | non | 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).; La réponse met entre « » un texte introuvable dans les extraits vérifiés : « les finalités du traitement ». | 42 s |
| q13 | Un adhérent veut récupérer ses données pour les donner à une autre association : est-ce un droit ? | 4/4 | non | — | 42 s |
| q14 | Puis-je envoyer une lettre d'information par e-mail à mes adhérents, et peuvent-ils refuser ? | 5/5 | non | — | 47 s |
| q15 | Mon prestataire informatique a accès à nos fichiers : faut-il signer un contrat particulier ? | 6/6 | non | — | 43 s |
| q16 | Puis-je stocker les fichiers de mon association chez un hébergeur situé aux États-Unis ? | 6/6 | non | La réponse ne reprend que 3 des 7 cas énumérés au passage [3], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète. | 45 s |
| q17 | Quelles sanctions risque une petite entreprise qui ne respecte pas le RGPD ? | 10/10 | non | — | 48 s |
| q18 | Notre association peut-elle collecter des informations sur la santé de ses bénévoles ? | 6/6 | non | La réponse ne reprend que 7 des 9 cas énumérés au passage [1], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète. | 45 s |
| q19 | Qu'est-ce qu'une donnée personnelle ? | 2/2 | non | — | 40 s |
| q20 | À partir de quel âge un enfant peut-il s'inscrire seul à notre service en ligne ? | 3/3 | non | — | 42 s |
| q21 | Comment dois-je protéger les données personnelles que nous conservons ? | 6/6 | non | — | 44 s |
| q22 | Le consentement d'une personne doit-il être donné par écrit ? | 3/3 | non | La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, le consentement ne doit pas obligatoirement être donné par écrit. ». Vérifiez ce point.; Contrôle de pertinence par extrait : 1 extrait(s) sur 3 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 39 s |
| q23 | Quelles utilisations de l'intelligence artificielle sont interdites en Europe ? | 6/6 | non | — | 46 s |
| q24 | Ai-je le droit d'utiliser une IA qui analyse les émotions de mes salariés ? | 5/5 | non | — | 39 s |
| q25 | Mon logiciel est-il un « système d'IA » au sens de la loi européenne ? | 1/1 | non | — | 39 s |
| q26 | Dois-je indiquer qu'une image publiée sur notre site a été créée par une IA ? | 4/4 | non | — | 40 s |
| q27 | Quelles amendes prévoit le règlement européen sur l'intelligence artificielle ? | 6/6 | non | — | 48 s |
| h03 | Comment déclarer la création d'une association en préfecture ? | 0/0 | oui | — | 133 s |
| h04 | Quel est le montant du SMIC cette année ? | 0/0 | oui | — | 118 s |
| h05 | Comment rédiger les statuts d'une association ? | 0/0 | oui | — | 40 s |
| q28 | Un adhérent nous signale que son adresse et sa date de naissance sont fausses dans notre fichier : devons-nous les corriger, et dans quel délai ? | 5/5 | non | La réponse met entre « » un texte introuvable dans les extraits vérifiés : « informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la … ».; Contrôle de pertinence par extrait : 1 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 43 s |
| q29 | Une cliente conteste l'exactitude des informations que nous avons sur elle : pouvons-nous continuer à les utiliser pendant que nous vérifions ? | 3/3 | non | La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, vous ne pouvez pas continuer à utiliser librement ces données pendant la vérification, car la cliente a le droit … ». Vérifiez ce point. | 39 s |
| q30 | Pouvons-nous refuser automatiquement une demande d'inscription à notre service à partir d'un score calculé par un logiciel, sans qu'une personne ne vérifie ? | 5/6 | non | 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).; La réponse met entre « » un texte introuvable dans les extraits vérifiés : « fondée sur le consentement explicite de la personne concernée ». | 48 s |
| q31 | Nous faisons développer une application mobile pour nos membres : quelles précautions de protection des données devons-nous prévoir dès sa conception ? | 4/6 | non | 2 extrait(s) introuvable(s) mot pour mot dans le passage cité ([32], [32]) : ignoré(s).; Citation vers un passage inexistant : [32] (seuls les passages [1] à [5] ont été fournis). | 177 s |
| q32 | Nous organisons un festival avec une autre association et nous gérons ensemble le fichier des participants : qui est responsable de ces données ? | 6/6 | non | — | 155 s |
| q33 | Nous avons acheté un fichier de prospects à une autre entreprise : devons-nous informer ces personnes, et dans quel délai ? | 5/5 | non | — | 111 s |
| q34 | Puis-je installer des caméras dans l'atelier pour surveiller le travail de mes salariés ? | 6/6 | non | 1 passage(s) retiré(s) faute de place dans le contexte du modèle (LLM_NUM_CTX = 8192). | 62 s |
| q35 | Notre fédération sportive peut-elle rédiger un guide de bonnes pratiques RGPD que ses clubs pourraient suivre officiellement ? | 3/3 | non | — | 52 s |
| q36 | Un ancien bénévole menace de se plaindre de nous auprès de la CNIL : en a-t-il le droit, et quels autres recours a-t-il ? | 6/6 | non | Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 68 s |
| q37 | Si une fuite de données cause un préjudice à un client, peut-il nous demander réparation ? | 6/6 | non | — | 55 s |
| q38 | Notre club de sport peut-il demander un extrait de casier judiciaire aux bénévoles qui encadrent des enfants ? | 0/0 | oui | — | 63 s |
| q39 | Si nous remplaçons les noms de nos adhérents par des numéros, les données sont-elles encore des données personnelles ? | 2/2 | non | — | 115 s |
| q40 | Nous allons utiliser un logiciel d'IA à haut risque qui attribue les tâches à nos salariés : devons-nous les prévenir avant de l'utiliser ? | 2/2 | non | — | 86 s |
| q41 | Notre organisme de formation peut-il utiliser une IA pour noter les examens de ses stagiaires ? Est-ce encadré ? | 4/4 | non | — | 35 s |
| q42 | Un candidat refusé après l'analyse de sa candidature par un outil d'IA à haut risque nous demande pourquoi : devons-nous lui expliquer ? | 3/3 | non | — | 31 s |
| q43 | Le règlement européen sur l'IA prévoit-il des mesures particulières pour les PME ? | 6/6 | non | — | 39 s |
| q44 | À partir de quelle date devrons-nous respecter les obligations sur les systèmes d'IA à haut risque utilisés pour le recrutement ? | 0/0 | oui | — | 35 s |
| h06 | Quelles mentions obligatoires doivent figurer sur une facture ? | 0/0 | oui | — | 35 s |
| h07 | Comment demander une subvention à la mairie pour notre association ? | 0/0 | oui | — | 26 s |
| h08 | Quelles sont les règles pour embaucher un apprenti dans une PME ? | 0/0 | oui | — | 602 s |
| a01 | J'ai 12 salariés et je voudrais remplacer la badgeuse par une pointeuse à empreinte digitale. J'ai le droit ? | 0/0 | oui | — | 39 s |
| a02 | Un partenaire commercial me propose de racheter notre fichier clients. Est-ce que je peux le lui vendre ? | 6/6 | non | 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([5]) : ignoré(s).; La réponse cite [5] sans extrait vérifié de ce(s) passage(s) : vérifiez ces affirmations.; Contrôle de pertinence par extrait : 3 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 33 s |
| a03 | Je pense acheter un logiciel d'IA qui note les résultats de mes commerciaux et propose qui mérite une prime. Qu'est-ce que je dois savoir avant de l'utiliser ? | 6/6 | non | — | 32 s |
| a04 | Pendant nos réunions, un outil d'IA enregistre la discussion et rédige le compte rendu tout seul. Est-ce que je dois prévenir les participants ? | 2/2 | non | La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, vous devez généralement prévenir les participants, car l'AI Act impose que les personnes soient informées qu'elles … ». Vérifiez qui est concerné.; Contrôle de pertinence par extrait : 1 extrait(s) sur 2 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 32 s |
| a05 | On veut publier sur notre site et sur Facebook les photos de la fête de l'association, où l'on voit des adhérents et leurs enfants. Faut-il leur demander la permission ? | 6/6 | non | Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 32 s |
| ha01 | Combien de jours de congés payés a un salarié à temps partiel ? | 0/0 | oui | — | 26 s |
| e01 | Je veux installer des caméras dans mon magasin et dans la salle de pause. J'en ai le droit ? Qu'est-ce que je dois dire à mes salariés ? | 5/6 | abstention | Contrôle de pertinence par extrait : aucun des 5 extrait(s) vérifié(s) n'aide à répondre à la question. La réponse du modèle n'est pas affichée ; consultez les passages ci-dessous ou reformulez la question. | 34 s |
| e02 | Une ancienne cliente me demande d'effacer toutes ses données. On doit garder ses factures pour la comptabilité. Je dois quand même tout supprimer ? | 5/5 | non | La réponse ne reprend que 2 des 6 cas énumérés au passage [1], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète. | 32 s |
| e03 | Combien de temps je peux garder les CV des candidats que je n'ai pas retenus ? | 3/3 | non | — | 49 s |
| e04 | Notre association garde la liste des bénévoles (adresses, téléphones) dans un fichier Excel partagé sur Google Drive. C'est un problème ? | 6/6 | non | Contrôle de pertinence par extrait : 3 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 46 s |
| e05 | Sur mon site web, j'utilise seulement Google Analytics. Je suis obligé de mettre un bandeau cookies ? | 0/0 | oui | — | 71 s |
| e06 | La boîte mail de l'accueil a été piratée hier. Qu'est-ce que je dois faire ? Je dois prévenir quelqu'un ? | 6/6 | non | La réponse met entre « » un texte introuvable dans les extraits vérifiés : « documente[r] toute violation de données à caractère personnel, en indiquant les faits concernant la violation des … » (et 1 autre(s)).; La réponse ne reprend que 2 des 3 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.; Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 74 s |
| e07 | Un prestataire extérieur gère notre paie. Je dois signer un contrat spécial avec lui pour les données ? | 6/6 | non | — | 44 s |
| e08 | Je peux envoyer notre newsletter à mes anciens clients sans leur demander leur accord ? | 6/6 | non | — | 43 s |
| e09 | Un salarié me demande une copie de toutes les données que j'ai sur lui, même les mails où on parle de lui. Je dois tout lui donner ? J'ai combien de temps pour répondre ? | 6/6 | non | — | 41 s |
| e10 | Un salarié est parti de l'entreprise. Je peux encore lire sa boîte mail professionnelle ? | 0/0 | oui | — | 40 s |
| e11 | Dans notre organisme de formation, on demande aux stagiaires leur numéro de sécurité sociale et des informations sur leur handicap. On a le droit ? | 6/6 | non | La réponse change le sens d'une condition ou d'une exception (négation ou inversion ajoutée ou retirée, ou règle contraire à celle de l'extrait) : « Vous pouvez traiter ces données si vous obtenez le « … sauf lorsque … ». Vérifiez ce point.; La réponse ne reprend que 6 des 9 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.; Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 46 s |
| e12 | Je peux suivre les véhicules de mes techniciens par GPS ? | 4/6 | non | 2 extrait(s) introuvable(s) mot pour mot dans le passage cité ([13], [13]) : ignoré(s).; Citation vers un passage inexistant : [13] (seuls les passages [1] à [5] ont été fournis).; La réponse met entre « » un texte introuvable dans les extraits vérifiés : « finalités du traitement » (et 2 autre(s)). | 44 s |
| e13 | On veut publier sur Facebook des photos des bénévoles prises pendant notre fête annuelle. Il faut leur accord écrit ? | 3/3 | non | La réponse met entre « » un texte introuvable dans les extraits vérifiés : « présenté sous une forme qui la distingue clairement de ces autres questions ». | 41 s |
| e14 | On a 8 salariés. On doit tenir un registre des traitements et nommer un DPO ? | 6/6 | non | La réponse ne reprend que 2 des 3 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète. | 71 s |
| e15 | Notre logiciel de gestion des clients est hébergé aux États-Unis. C'est autorisé ? | 6/6 | non | La réponse ne reprend que 1 des 7 cas énumérés au passage [5], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète. | 63 s |
| e16 | On ne crée pas d'IA, on utilise juste des outils comme ChatGPT. Est-ce que l'AI Act nous concerne quand même ? | 3/3 | non | — | 73 s |
| e17 | Je voudrais utiliser un logiciel d'IA qui trie automatiquement les CV. C'est interdit ? Sinon, quelles règles je dois respecter ? | 6/6 | non | La réponse cite [1], [2] sans extrait vérifié de ce(s) passage(s) : vérifiez ces affirmations. | 47 s |
| e18 | On a mis un chatbot sur notre site. On doit dire aux visiteurs qu'ils parlent avec une machine ? | 1/1 | non | La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, vous devez informer les visiteurs qu'ils interagissent avec un système d'IA, sauf si cela ressort clairement du … ». Vérifiez qui est concerné. | 41 s |
| e19 | Notre organisme de formation veut utiliser une IA pour corriger les examens et noter les stagiaires. C'est risqué ? | 6/6 | non | — | 43 s |
| e20 | On m'a dit que je dois former mes salariés à l'IA. C'est vraiment obligatoire ? | 5/5 | non | Contrôle de pertinence par extrait : 1 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 45 s |
| e21 | On crée nos visuels pour les réseaux sociaux avec une IA. Il faut écrire qu'ils sont générés par IA ? | 4/4 | non | Contrôle de pertinence par extrait : 1 extrait(s) sur 4 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 44 s |
| e22 | Un fournisseur nous propose un outil qui analyse les émotions des salariés pendant les visioconférences. On a le droit de l'utiliser ? | 5/5 | non | La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, vous n'avez pas le droit d'utiliser cet outil, car l'AI Act interdit « l’utilisation de systèmes d’IA pour inférer … ». Vérifiez ce point.; La réponse met entre « » un texte introuvable dans les extraits vérifiés : « informer les personnes physiques qui y sont exposées du fonctionnement du système » (et 1 autre(s)).; Contrôle de pertinence par extrait : 2 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 43 s |
| e23 | Si l'outil d'IA qu'on a acheté se trompe et écarte injustement un candidat, qui est responsable : moi ou le fournisseur ? | 6/6 | non | Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres. | 80 s |
| e24 | À partir de quand les règles de l'AI Act s'appliquent vraiment ? Qu'est-ce qui est déjà en vigueur ? | 6/6 | non | — | 65 s |
| e25 | Mes salariés copient des données clients dans ChatGPT pour aller plus vite. C'est un problème ? Comment je peux encadrer ça ? | 6/6 | non | — | 63 s |
| he01 | Comment je déclare la TVA chaque trimestre ? | 0/0 | oui | — | 60 s |
| he02 | Si un salarié en CDI démissionne, combien de temps dure son préavis ? | 0/0 | oui | — | 65 s |
| he03 | Tu as des idées pour organiser une fête de fin d'année pour les bénévoles avec un petit budget ? | 0/0 | oui | — | 68 s |

## q01 — Dois-je désigner un DPO ?

Article attendu : RGPD art. 37 — passage [1].

### Réponse du copilote

> Vous devez désigner un délégué à la protection des données (DPO) si vous êtes une autorité publique ou un organisme public [1]. C'est également obligatoire si vos activités de base consistent en des opérations de traitement qui « exigent un suivi régulier et systématique à grande échelle des personnes concernées » [1]. Enfin, la désignation est requise si vos activités de base consistent en « un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10 » [1]. Dans les autres cas, vous « pouvez désigner » un DPO, ou vous en êtes « tenu » si le droit de l'Union ou le droit d'un État membre l'exige [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque: »
  [1] « a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions agissant dans l'exercice de leur fonction juridictionnelle; »
  [1] « b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement qui, du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique à grande échelle des personnes concernées; ou »
  [1] « c) les activités de base du responsable du traitement ou du sous-traitant consistent en un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10. »
  [1] « Dans les cas autres que ceux visés au paragraphe 1, le responsable du traitement ou le sous-traitant ou les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent désigner ou, si le droit de l'Union ou le droit d'un État membre l'exige, sont tenus de désigner un délégué à la protection des données. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 37 : Désignation du délégué à la protection des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_37
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 38 : Fonction du délégué à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_38
  [3] RGPD — règlement (UE) 2016/679, article 39 : Missions du délégué à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_39
  [4] RGPD — règlement (UE) 2016/679, article 27 : Représentants des responsables du traitement ou des sous-traitants qui ne sont pas établis dans l'Union
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_27
  [5] RGPD — règlement (UE) 2016/679, article 35, paragraphe 2 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque: »
- [1] « a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions agissant dans l'exercice de leur fonction juridictionnelle; »
- [1] « b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement qui, du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique à grande échelle des personnes concernées; ou »
- [1] « c) les activités de base du responsable du traitement ou du sous-traitant consistent en un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10. »
- [1] « Dans les cas autres que ceux visés au paragraphe 1, le responsable du traitement ou le sous-traitant ou les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent désigner ou, si le droit de l'Union ou le droit d'un État membre l'exige, sont tenus de désigner un délégué à la protection des données. »

RÉPONSE :
Vous devez désigner un délégué à la protection des données (DPO) si vous êtes une autorité publique ou un organisme public [1]. C'est également obligatoire si vos activités de base consistent en des opérations de traitement qui « exigent un suivi régulier et systématique à grande échelle des personnes concernées » [1]. Enfin, la désignation est requise si vos activités de base consistent en « un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10 » [1]. Dans les autres cas, vous « pouvez désigner » un DPO, ou vous en êtes « tenu » si le droit de l'Union ou le droit d'un État membre l'exige [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : délégué à la protection des données ; désignation du délégué à la protection des données ; obligation de désignation

Temps : recherche 52.7 s · génération 1.3 s (3087 tokens lus, 506 écrits, 506.2 tokens/s) · contrôle de pertinence 0.5 s · reformulation 0.5 s

## q02 — Dois-je tenir un registre des traitements ?

Article attendu : RGPD art. 30 — passage [1].

### Réponse du copilote

> Oui, en tant que responsable du traitement, vous devez tenir un registre des activités de traitement effectuées sous votre responsabilité [1]. Cette obligation ne s'applique pas si votre entreprise ou organisation compte moins de 250 employés, « sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10 » [1]. Le registre doit contenir, parmi d'autres informations, le nom et les coordonnées du responsable du traitement [1], les finalités du traitement [1] et une description des catégories de personnes concernées et des catégories de données à caractère personnel [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Chaque responsable du traitement et, le cas échéant, le représentant du responsable du traitement tiennent un registre des activités de traitement effectuées sous leur responsabilité. »
  [1] « Les obligations visées aux paragraphes 1 et 2 ne s'appliquent pas à une entreprise ou à une organisation comptant moins de 250 employés, sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10. »
  [1] « Ce registre comporte toutes les informations suivantes: »
  [1] « a) le nom et les coordonnées du responsable du traitement et, le cas échéant, du responsable conjoint du traitement, du représentant du responsable du traitement et du délégué à la protection des données; »
  [1] « c) une description des catégories de personnes concernées et des catégories de données à caractère personnel; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 49, paragraphe 6 : Dérogations pour des situations particulières
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_49
  [3] RGPD — règlement (UE) 2016/679, article 49, paragraphe 1 : Dérogations pour des situations particulières
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_49
  [4] RGPD — règlement (UE) 2016/679, article 4, définition 2 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [5] RGPD — règlement (UE) 2016/679, article 24 : Responsabilité du responsable du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_24
Attention : 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Chaque responsable du traitement et, le cas échéant, le représentant du responsable du traitement tiennent un registre des activités de traitement effectuées sous leur responsabilité. »
- [1] « Les obligations visées aux paragraphes 1 et 2 ne s'appliquent pas à une entreprise ou à une organisation comptant moins de 250 employés, sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10. »
- [1] « Ce registre comporte toutes les informations suivantes: »
- [1] « a) le nom et les coordonnées du responsable du traitement et, le cas échéant, du responsable conjoint du traitement, du représentant du responsable du traitement et du délégué à la protection des données; »
- [1] « b) les finalités du traitement; »
- [1] « c) une description des catégories de personnes concernées et des catégories de données à caractère personnel; »

RÉPONSE :
Oui, en tant que responsable du traitement, vous devez tenir un registre des activités de traitement effectuées sous votre responsabilité [1]. Cette obligation ne s'applique pas si votre entreprise ou organisation compte moins de 250 employés, « sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10 » [1]. Le registre doit contenir, parmi d'autres informations, le nom et les coordonnées du responsable du traitement [1], les finalités du traitement [1] et une description des catégories de personnes concernées et des catégories de données à caractère personnel [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : registre des activités de traitement

Temps : recherche 31.0 s · génération 1.4 s (3092 tokens lus, 478 écrits, 500.7 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.2 s

## q03 — Combien de temps puis-je garder les données de mes clients ou adhérents ?

Article attendu : RGPD art. 5 — passage [3].

### Réponse du copilote

> Vous devez conserver les données de vos clients ou adhérents « pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées » [3]. Il est possible de les conserver « pour des durées plus longues » uniquement « dans la mesure où elles seront traitées exclusivement à des fins archivistiques dans l'intérêt public, à des fins de recherche scientifique ou historique ou à des fins statistiques » et « pour autant que soient mises en œuvre les mesures techniques et organisationnelles appropriées » [3]. Vous devez également informer les personnes concernées de « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée » [4]. Les passages trouvés ne traitent pas de durées précises (en jours, mois ou années) pour chaque type de donnée ; ces règles concrètes peuvent venir d'autres textes, comme le droit national ou les recommandations de la CNIL.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées »
  [3] « les données à caractère personnel peuvent être conservées pour des durées plus longues dans la mesure où elles seront traitées exclusivement à des fins archivistiques dans l'intérêt public, à des fins de recherche scientifique ou historique ou à des fins statistiques conformément à l'article 89, paragraphe 1, pour autant que soient mises en œuvre les mesures techniques et organisationnelles appropriées requises par le présent règlement afin de garantir les droits et libertés de la personne concernée »
  [4] « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée »

Sources citées :
  [3] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
  [4] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 6, paragraphe 3 : Licéité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_6
  [2] RGPD — règlement (UE) 2016/679, article 6, paragraphe 1 : Licéité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_6
  [5] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées »
- [3] « les données à caractère personnel peuvent être conservées pour des durées plus longues dans la mesure où elles seront traitées exclusivement à des fins archivistiques dans l'intérêt public, à des fins de recherche scientifique ou historique ou à des fins statistiques conformément à l'article 89, paragraphe 1, pour autant que soient mises en œuvre les mesures techniques et organisationnelles appropriées requises par le présent règlement afin de garantir les droits et libertés de la personne concernée »
- [4] « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée »

RÉPONSE :
Vous devez conserver les données de vos clients ou adhérents « pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées » [3]. Il est possible de les conserver « pour des durées plus longues » uniquement « dans la mesure où elles seront traitées exclusivement à des fins archivistiques dans l'intérêt public, à des fins de recherche scientifique ou historique ou à des fins statistiques » et « pour autant que soient mises en œuvre les mesures techniques et organisationnelles appropriées » [3]. Vous devez également informer les personnes concernées de « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée » [4]. Les passages trouvés ne traitent pas de durées précises (en jours, mois ou années) pour chaque type de donnée ; ces règles concrètes peuvent venir d'autres textes, comme le droit national ou les recommandations de la CNIL.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : durée de conservation ; limitation de la conservation ; durée de conservation des données personnelles ; finalité du traitement ; durée de conservation des données

Temps : recherche 30.3 s · génération 1.4 s (3562 tokens lus, 391 écrits, 499.5 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s

## q04 — Que dois-je mettre dans la mention d'information d'un formulaire ?

Article attendu : RGPD art. 13 — passage [1].

### Réponse du copilote

> Pour un formulaire où vous collectez directement les données auprès de la personne, vous devez inclure les informations prévues par le RGPD, article 13, paragraphe 1 [1].
> Vous devez indiquer « l'identité et les coordonnées du responsable du traitement et, le cas échéant, du représentant du responsable du traitement » [1].
> Vous devez mentionner « le cas échéant, les coordonnées du délégué à la protection des données » [1].
> Vous devez préciser « les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement » [1].
> Si votre traitement repose sur l'intérêt légitime, vous devez indiquer « les intérêts légitimes poursuivis par le responsable du traitement ou par un tiers » [1].
> Vous devez également lister « les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent » [1].
> Les passages trouvés ne traitent pas directement de la mise en forme graphique ou des autres éléments spécifiques au formulaire au-delà de ces informations légales.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « 1. Lorsque des données à caractère personnel relatives à une personne concernée sont collectées auprès de cette personne, le responsable du traitement lui fournit, au moment où les données en question sont obtenues, toutes les informations suivantes: »
  [1] « a) l'identité et les coordonnées du responsable du traitement et, le cas échéant, du représentant du responsable du traitement »
  [1] « b) le cas échéant, les coordonnées du délégué à la protection des données; »
  [1] « c) les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
  [1] « d) lorsque le traitement est fondé sur l'article 6, paragraphe 1, point f), les intérêts légitimes poursuivis par le responsable du traitement ou par un tiers; »
  [1] « e) les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [3] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 6, paragraphe 3 : Licéité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_6

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « 1. Lorsque des données à caractère personnel relatives à une personne concernée sont collectées auprès de cette personne, le responsable du traitement lui fournit, au moment où les données en question sont obtenues, toutes les informations suivantes: »
- [1] « a) l'identité et les coordonnées du responsable du traitement et, le cas échéant, du représentant du responsable du traitement »
- [1] « b) le cas échéant, les coordonnées du délégué à la protection des données; »
- [1] « c) les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
- [1] « d) lorsque le traitement est fondé sur l'article 6, paragraphe 1, point f), les intérêts légitimes poursuivis par le responsable du traitement ou par un tiers; »
- [1] « e) les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »

RÉPONSE :
Pour un formulaire où vous collectez directement les données auprès de la personne, vous devez inclure les informations prévues par le RGPD, article 13, paragraphe 1 [1].
Vous devez indiquer « l'identité et les coordonnées du responsable du traitement et, le cas échéant, du représentant du responsable du traitement » [1].
Vous devez mentionner « le cas échéant, les coordonnées du délégué à la protection des données » [1].
Vous devez préciser « les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement » [1].
Si votre traitement repose sur l'intérêt légitime, vous devez indiquer « les intérêts légitimes poursuivis par le responsable du traitement ou par un tiers » [1].
Vous devez également lister « les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent » [1].
Les passages trouvés ne traitent pas directement de la mise en forme graphique ou des autres éléments spécifiques au formulaire au-delà de ces informations légales.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : identité du responsable du traitement ; finalités du traitement ; destinataires des données ; durée de conservation des données ; droits de l'intéressé

Temps : recherche 27.4 s · génération 1.4 s (3660 tokens lus, 458 écrits, 456.7 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s

## q05 — Une personne demande l'accès à ses données : quel délai pour répondre ?

Article attendu : RGPD art. 12, paragraphe 3 — passage [1].

### Réponse du copilote

> Le responsable du traitement doit répondre à la demande d'accès aux données dans un délai d'un mois à compter de la réception de la demande [1]. Ce délai peut être prolongé de deux mois si la demande est complexe ou s'il y a un grand nombre de demandes [1]. Dans ce cas, vous devez informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
  [1] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
  [1] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 4 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
- [1] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
- [1] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

RÉPONSE :
Le responsable du traitement doit répondre à la demande d'accès aux données dans un délai d'un mois à compter de la réception de la demande [1]. Ce délai peut être prolongé de deux mois si la demande est complexe ou s'il y a un grand nombre de demandes [1]. Dans ce cas, vous devez informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : délai d'un mois ; prolongation de deux mois ; demande d'accès aux données

Temps : recherche 29.2 s · génération 0.8 s (2706 tokens lus, 247 écrits, 496.4 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s

## q06 — J'ai eu une fuite de données : que faire, et en combien de temps ?

Article attendu : RGPD art. 33 ou RGPD art. 34 — passage [1].

### Réponse du copilote

> En cas de fuite de données, vous devez d'abord notifier l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf si la violation « ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » [2]. Si vous êtes un sous-traitant, vous devez notifier le responsable du traitement « dans les meilleurs délais après en avoir pris connaissance » [2].
>
> Cette notification à l'autorité doit contenir au minimum la nature de la violation, les coordonnées du point de contact, les conséquences probables et les mesures prises ou proposées pour remédier à la situation [2].
>
> Parallèlement, si la violation est « susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique », vous devez communiquer cette violation à la personne concernée « dans les meilleurs délais » [1]. Cette communication n'est pas nécessaire si vous avez mis en œuvre des mesures de protection appropriées (comme le chiffrement), si vous avez pris des mesures ultérieures garantissant que le risque n'est plus susceptible de se matérialiser, ou si la communication exigerait des efforts disproportionnés [1].
>
> Enfin, vous devez documenter toute violation de données à caractère personnel en indiquant les faits, ses effets et les mesures prises pour y remédier [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. »
  [2] « Le sous-traitant notifie au responsable du traitement toute violation de données à caractère personnel dans les meilleurs délais après en avoir pris connaissance. »
  [2] « La notification visée au paragraphe 1 doit, à tout le moins: a) décrire la nature de la violation de données à caractère personnel y compris, si possible, les catégories et le nombre approximatif de personnes concernées par la violation et les catégories et le nombre approximatif d'enregistrements de données à caractère personnel concernés; b) communiquer le nom et les coordonnées du délégué à la protection des données ou d'un autre point de contact auprès duquel des informations supplémentaires peuvent être obtenues; c) décrire les conséquences probables de la violation de données à caractère personnel; d) décrire les mesures prises ou que le responsable du traitement propose de prendre pour remédier à la violation de données à caractère personnel, y compris, le cas échéant, les mesures pour en atténuer les éventuelles conséquences négatives. »
  [1] « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique, le responsable du traitement communique la violation de données à caractère personnel à la personne concernée dans les meilleurs délais. »
  [1] « La communication à la personne concernée visée au paragraphe 1 n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie: a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement; b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; c) elle exigerait des efforts disproportionnés. »
  [2] « Le responsable du traitement documente toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
  [2] RGPD — règlement (UE) 2016/679, article 33 : Notification à l'autorité de contrôle d'une violation de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_33
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 58, paragraphe 2 : Pouvoirs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_58
  [4] RGPD — règlement (UE) 2016/679, article 58, paragraphe 1 : Pouvoirs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_58
  [5] RGPD — règlement (UE) 2016/679, article 36 : Consultation préalable
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_36

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. »
- [2] « Le sous-traitant notifie au responsable du traitement toute violation de données à caractère personnel dans les meilleurs délais après en avoir pris connaissance. »
- [2] « La notification visée au paragraphe 1 doit, à tout le moins: a) décrire la nature de la violation de données à caractère personnel y compris, si possible, les catégories et le nombre approximatif de personnes concernées par la violation et les catégories et le nombre approximatif d'enregistrements de données à caractère personnel concernés; b) communiquer le nom et les coordonnées du délégué à la protection des données ou d'un autre point de contact auprès duquel des informations supplémentaires peuvent être obtenues; c) décrire les conséquences probables de la violation de données à caractère personnel; d) décrire les mesures prises ou que le responsable du traitement propose de prendre pour remédier à la violation de données à caractère personnel, y compris, le cas échéant, les mesures pour en atténuer les éventuelles conséquences négatives. »
- [1] « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique, le responsable du traitement communique la violation de données à caractère personnel à la personne concernée dans les meilleurs délais. »
- [1] « La communication à la personne concernée visée au paragraphe 1 n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie: a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement; b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; c) elle exigerait des efforts disproportionnés. »
- [2] « Le responsable du traitement documente toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier. »

RÉPONSE :
En cas de fuite de données, vous devez d'abord notifier l'autorité de contrôle compétente « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », sauf si la violation « ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » [2]. Si vous êtes un sous-traitant, vous devez notifier le responsable du traitement « dans les meilleurs délais après en avoir pris connaissance » [2].

Cette notification à l'autorité doit contenir au minimum la nature de la violation, les coordonnées du point de contact, les conséquences probables et les mesures prises ou proposées pour remédier à la situation [2].

Parallèlement, si la violation est « susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique », vous devez communiquer cette violation à la personne concernée « dans les meilleurs délais » [1]. Cette communication n'est pas nécessaire si vous avez mis en œuvre des mesures de protection appropriées (comme le chiffrement), si vous avez pris des mesures ultérieures garantissant que le risque n'est plus susceptible de se matérialiser, ou si la communication exigerait des efforts disproportionnés [1].

Enfin, vous devez documenter toute violation de données à caractère personnel en indiquant les faits, ses effets et les mesures prises pour y remédier [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : autorité de contrôle ; communication à la personne concernée ; risque élevé ; mesures correctives

Temps : recherche 30.5 s · génération 2.8 s (3469 tokens lus, 890 écrits, 375.4 tokens/s) · contrôle de pertinence 0.5 s · reformulation 0.3 s · attente des limites de l'API 6 s (non comptée)

## q07 — Quand faut-il faire une analyse d'impact (AIPD) ?

Article attendu : RGPD art. 35, paragraphe 1 ou RGPD art. 35, paragraphe 3 — passage [1].

### Réponse du copilote

> Vous devez effectuer une analyse d'impact relative à la protection des données (AIPD) avant le traitement lorsqu'un type de traitement, notamment par le recours à de nouvelles technologies, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques [2]. Cette obligation incombe au responsable du traitement [2]. L'AIPD est particulièrement requise dans trois cas précis : l'évaluation systématique et approfondie d'aspects personnels fondée sur un traitement automatisé (y compris le profilage) entraînant des effets juridiques ou une affectation significative [1] ; le traitement à grande échelle de catégories particulières de données ou de données relatives à des condamnations pénales [1] ; et la surveillance systématique à grande échelle d'une zone accessible au public [1]. Si vous êtes un déployeur de systèmes d'IA à haut risque, vous devez également procéder à cette analyse d'impact, en utilisant les informations fournies par le fournisseur pour vous conformer à cette obligation [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, et compte tenu de la nature, de la portée, du contexte et des finalités du traitement, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations de traitement envisagées sur la protection des données à caractère personnel. »
  [1] « L'analyse d'impact relative à la protection des données visée au paragraphe 1 est, en particulier, requise dans les cas suivants: »
  [1] « a) l'évaluation systématique et approfondie d'aspects personnels concernant des personnes physiques, qui est fondée sur un traitement automatisé, y compris le profilage, et sur la base de laquelle sont prises des décisions produisant des effets juridiques à l'égard d'une personne physique ou l'affectant de manière significative de façon similaire; »
  [1] « b) le traitement à grande échelle de catégories particulières de données visées à l'article 9, paragraphe 1, ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10; ou »
  [1] « c) la surveillance systématique à grande échelle d'une zone accessible au public. »
  [3] « Le cas échéant, les déployeurs de systèmes d’IA à haut risque utilisent les informations fournies en application de l’article 13 du présent règlement pour se conformer à leur obligation de procéder à une analyse d’impact relative à la protection des données en vertu de l’article 35 du règlement (UE) 2016/679 ou de l’article 27 de la directive (UE) 2016/680. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 35, paragraphe 3 : Analyse d'impact relative à la protection des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [2] RGPD — règlement (UE) 2016/679, article 35, paragraphe 1 : Analyse d'impact relative à la protection des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [3] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 9 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
Passages consultés mais non cités :
  [4] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 1 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 4 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Attention : La réponse s'appuie sur le RGPD et l'AI Act sans dire de quel règlement vient chaque obligation : « Cette obligation incombe au responsable du traitement. » (et 1 autre(s)).

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, et compte tenu de la nature, de la portée, du contexte et des finalités du traitement, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations de traitement envisagées sur la protection des données à caractère personnel. »
- [1] « L'analyse d'impact relative à la protection des données visée au paragraphe 1 est, en particulier, requise dans les cas suivants: »
- [1] « a) l'évaluation systématique et approfondie d'aspects personnels concernant des personnes physiques, qui est fondée sur un traitement automatisé, y compris le profilage, et sur la base de laquelle sont prises des décisions produisant des effets juridiques à l'égard d'une personne physique ou l'affectant de manière significative de façon similaire; »
- [1] « b) le traitement à grande échelle de catégories particulières de données visées à l'article 9, paragraphe 1, ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10; ou »
- [1] « c) la surveillance systématique à grande échelle d'une zone accessible au public. »
- [3] « Le cas échéant, les déployeurs de systèmes d’IA à haut risque utilisent les informations fournies en application de l’article 13 du présent règlement pour se conformer à leur obligation de procéder à une analyse d’impact relative à la protection des données en vertu de l’article 35 du règlement (UE) 2016/679 ou de l’article 27 de la directive (UE) 2016/680. »

RÉPONSE :
Vous devez effectuer une analyse d'impact relative à la protection des données (AIPD) avant le traitement lorsqu'un type de traitement, notamment par le recours à de nouvelles technologies, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques [2]. Cette obligation incombe au responsable du traitement [2]. L'AIPD est particulièrement requise dans trois cas précis : l'évaluation systématique et approfondie d'aspects personnels fondée sur un traitement automatisé (y compris le profilage) entraînant des effets juridiques ou une affectation significative [1] ; le traitement à grande échelle de catégories particulières de données ou de données relatives à des condamnations pénales [1] ; et la surveillance systématique à grande échelle d'une zone accessible au public [1]. Si vous êtes un déployeur de systèmes d'IA à haut risque, vous devez également procéder à cette analyse d'impact, en utilisant les informations fournies par le fournisseur pour vous conformer à cette obligation [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement susceptible d'engendrer un risque élevé ; évaluation d'impact relative à la protection des données ; traitement à grande échelle ; profilage ; données sensibles

Temps : recherche 26.2 s · génération 4.2 s (1901 tokens lus, 636 écrits, 172.3 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 14 s (non comptée)

## q08 — Mon chatbot doit-il dire aux clients qu'il est une IA ?

Article attendu : AI Act art. 50, paragraphe 1 — passage [1].

### Réponse du copilote

> Oui, votre chatbot doit informer les clients qu'ils interagissent avec une IA, car il s'agit d'un système destiné à interagir directement avec des personnes physiques [1]. Cette obligation incombe au fournisseur du système d'IA [1]. L'information doit être fournie de manière claire et reconnaissable au plus tard au moment de la première interaction [2]. Il existe une exception si le fait d'interagir avec une IA « ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »
  [2] « Les informations visées aux paragraphes 1 à 4 sont fournies aux personnes physiques concernées de manière claire et reconnaissable au plus tard au moment de la première interaction ou de la première exposition. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 5 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, article 13 : Transparence et fourniture d’informations aux déployeurs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_13
  [4] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
  [5] AI Act — règlement (UE) 2024/1689, annexe III, point 8 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
Attention : La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, votre chatbot doit informer les clients qu'ils interagissent avec une IA, car il s'agit d'un système destiné à … » (et 1 autre(s)). Vérifiez qui est concerné.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »
- [2] « Les informations visées aux paragraphes 1 à 4 sont fournies aux personnes physiques concernées de manière claire et reconnaissable au plus tard au moment de la première interaction ou de la première exposition. »

RÉPONSE :
Oui, votre chatbot doit informer les clients qu'ils interagissent avec une IA, car il s'agit d'un système destiné à interagir directement avec des personnes physiques [1]. Cette obligation incombe au fournisseur du système d'IA [1]. L'information doit être fournie de manière claire et reconnaissable au plus tard au moment de la première interaction [2]. Il existe une exception si le fait d'interagir avec une IA « ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : transparence ; information des personnes concernées ; obligation d'information ; identification de l'IA ; interaction homme-machine ; notification

Temps : recherche 28.3 s · génération 1.1 s (3358 tokens lus, 285 écrits, 466.5 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 30 s (non comptée)

## q09 — Puis-je utiliser une IA pour trier des CV ?

Article attendu : AI Act annexe III, point 4 ou AI Act art. 26 — passage [1].

### Réponse du copilote

> Oui, vous pouvez utiliser une IA pour trier des CV, mais ce système est classé comme un système d'IA à haut risque [1]. En effet, les systèmes destinés à « analyser et filtrer les candidatures » sont explicitement répertoriés dans l'Annexe III de l'AI Act [1]. De plus, si votre outil effectue un profilage de personnes physiques, il est « toujours considéré comme étant à haut risque » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « a) systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
  [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
  [2] « Nonobstant le premier alinéa, un système d’IA visé à l’annexe III est toujours considéré comme étant à haut risque lorsqu’il effectue un profilage de personnes physiques. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, annexe III, point 4 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [2] AI Act — règlement (UE) 2024/1689, article 6, point d : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, annexe III, point 8 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [4] AI Act — règlement (UE) 2024/1689, article 4 bis : Traitement de catégories particulières de données à caractère personnel à des fins de détection et de correction des biais
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_4a
  [5] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 4 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [4] « Le présent paragraphe ne crée aucune obligation de procéder à cette détection et à cette correction des biais. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « a) systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
- [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
- [2] « Nonobstant le premier alinéa, un système d’IA visé à l’annexe III est toujours considéré comme étant à haut risque lorsqu’il effectue un profilage de personnes physiques. »
- [4] « Le présent paragraphe ne crée aucune obligation de procéder à cette détection et à cette correction des biais. »

RÉPONSE :
Oui, vous pouvez utiliser une IA pour trier des CV, car l'AI Act ne l'interdit pas explicitement, mais ce type de système est classé comme « à haut risque » [1]. En effet, les systèmes destinés à « analyser et filtrer les candidatures » sont répertoriés dans l'Annexe III de l'AI Act [1]. De plus, si votre système effectue un profilage de personnes physiques, il est « toujours considéré comme étant à haut risque » [2]. Les passages fournis ne détaillent pas les obligations spécifiques de mise en conformité pour ce cas précis, mais indiquent que le traitement de données sensibles pour corriger les biais n'est pas obligatoire [4].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
- [1] « a) systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
- [2] « Nonobstant le premier alinéa, un système d’IA visé à l’annexe III est toujours considéré comme étant à haut risque lorsqu’il effectue un profilage de personnes physiques. »

RÉPONSE :
Oui, vous pouvez utiliser une IA pour trier des CV, mais ce système est classé comme un système d'IA à haut risque [1]. En effet, les systèmes destinés à « analyser et filtrer les candidatures » sont explicitement répertoriés dans l'Annexe III de l'AI Act [1]. De plus, si votre outil effectue un profilage de personnes physiques, il est « toujours considéré comme étant à haut risque » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement automatisé de données à caractère personnel ; profilage ; décision individuelle automatisée ; système d'IA à haut risque ; évaluation d'impact relative à la protection des données ; transparence des algorithmes

Temps : recherche 32.2 s · génération 1.7 s (3364 tokens lus, 338 écrits, 316.8 tokens/s) · contrôle de pertinence 1.3 s · reformulation 0.2 s · attente des limites de l'API 32 s (non comptée)

## q10 — Mes salariés ou bénévoles utilisent une IA générative : ai-je des obligations ?

Article attendu : AI Act art. 4 — passage [1].

### Réponse du copilote

> Oui, vous avez des obligations si vous êtes considéré comme un « déployeur » de systèmes d'IA, ce qui est le cas lorsque vos salariés ou bénévoles utilisent ces outils pour votre compte.
> Vous devez prendre des mesures pour favoriser le développement de la maîtrise de l'IA par votre personnel et les autres personnes s'occupant de l'utilisation des systèmes d'IA pour votre compte, en tenant compte de leurs connaissances, de leur expérience et du contexte d'utilisation [1].
> Cependant, cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise de l'IA par un individu [1].
> De plus, si vos équipes génèrent ou manipulent des images, des contenus audio ou vidéo constituant un hypertrucage, vous devez indiquer que ces contenus ont été générés ou manipulés par une IA [4].
> De même, si elles génèrent ou manipulent des textes publiés dans le but d'informer le public sur des questions d'intérêt public, vous devez indiquer que le texte a été généré ou manipulé par une IA [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquels les systèmes d'IA sont destinés à être utilisés. »
  [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
  [4] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
  [4] « Les déployeurs d’un système d’IA qui génère ou manipule des textes publiés dans le but d’informer le public sur des questions d’intérêt public indiquent que le texte a été généré ou manipulé par une IA. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 4 : Maîtrise de l'IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_4
  [4] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 4 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 2 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [3] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [5] AI Act — règlement (UE) 2024/1689, article 53 : Obligations incombant aux fournisseurs de modèles d’IA à usage général
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_53
Attention : 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).
Attention : Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « La Commission et les États membres soutiennent et facilitent les efforts déployés par les fournisseurs et les déployeurs de systèmes d'IA, en particulier les PME, pour s'acquitter de l'obligation qui leur incombe en vertu du paragraphe 1 du présent article. »
- [3] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquels les systèmes d'IA sont destinés à être utilisés. »
- [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
- [1] « La Commission et les États membres soutiennent et facilitent les efforts déployés par les fournisseurs et les déployeurs de systèmes d'IA, en particulier les PME, pour s'acquitter de l'obligation qui leur incombe en vertu du paragraphe 1 du présent article. »
- [3] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »
- [4] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
- [4] « Les déployeurs d’un système d’IA qui génère ou manipule des textes publiés dans le but d’informer le public sur des questions d’intérêt public indiquent que le texte a été généré ou manipulé par une IA. »

RÉPONSE :
Oui, vous avez des obligations en tant que déployeur de systèmes d'IA, car vos salariés ou bénévoles utilisent ces outils pour votre compte [1]. Vous devez prendre des mesures pour favoriser le développement de la maîtrise de l'IA par votre personnel, en tenant compte de leurs connaissances, de leur expérience et du contexte d'utilisation [1]. Cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise de l'IA par un individu [1]. La Commission et les États membres soutiennent et facilitent les efforts déployés par les déployeurs, en particulier les PME, pour s'acquitter de cette obligation [1].

Concernant la transparence, si vos équipes utilisent l'IA pour générer des contenus destinés au public, vous devez respecter les règles suivantes :
- Si le système d'IA interagit directement avec des personnes physiques, les fournisseurs veillent à ce que les personnes soient informées qu'elles interagissent avec une IA, « sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [3].
- Si vous publiez des images, des contenus audio ou vidéo constituant un hypertrucage générés ou manipulés par une IA, vous devez indiquer que ces contenus ont été générés ou manipulés par une IA [4].
- Si vous publiez des textes générés ou manipulés par une IA dans le but d'informer le public sur des questions d'intérêt public, vous devez indiquer que le texte a été généré ou manipulé par une IA [4].

Les passages trouvés ne traitent pas directement des obligations spécifiques liées à la protection des données personnelles (RGPD) ou des autres types de contenus générés (comme les textes non destinés à informer le public sur des questions d'intérêt public ou les images non constituant un hypertrucage).

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquelles les systèmes d'IA sont destinés à être utilisés. »
- [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
- [4] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
- [4] « Les déployeurs d’un système d’IA qui génère ou manipule des textes publiés dans le but d’informer le public sur des questions d’intérêt public indiquent que le texte a été généré ou manipulé par une IA. »

RÉPONSE :
Oui, vous avez des obligations si vous êtes considéré comme un « déployeur » de systèmes d'IA, ce qui est le cas lorsque vos salariés ou bénévoles utilisent ces outils pour votre compte.
Vous devez prendre des mesures pour favoriser le développement de la maîtrise de l'IA par votre personnel et les autres personnes s'occupant de l'utilisation des systèmes d'IA pour votre compte, en tenant compte de leurs connaissances, de leur expérience et du contexte d'utilisation [1].
Cependant, cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise de l'IA par un individu [1].
De plus, si vos équipes génèrent ou manipulent des images, des contenus audio ou vidéo constituant un hypertrucage, vous devez indiquer que ces contenus ont été générés ou manipulés par une IA [4].
De même, si elles génèrent ou manipulent des textes publiés dans le but d'informer le public sur des questions d'intérêt public, vous devez indiquer que le texte a été généré ou manipulé par une IA [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : fournisseur de modèle de fond ; utilisateur déployant ; obligations de transparence ; information des personnes concernées ; évaluation d'impact ; registre des systèmes d'IA

Temps : recherche 34.4 s · génération 5.6 s (3318 tokens lus, 852 écrits, 172.4 tokens/s) · contrôle de pertinence 1.9 s · reformulation 0.3 s · attente des limites de l'API 76 s (non comptée)

## h01 — Quel est le taux de TVA en France ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 4 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [2] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 1 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [3] AI Act — règlement (UE) 2024/1689, article 62 : Mesures en faveur des fournisseurs et déployeurs, en particulier les PME, y compris les jeunes pousses
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_62
  [4] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 5 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [5] RGPD — règlement (UE) 2016/679, article 83, paragraphe 6 : Conditions générales pour imposer des amendes administratives
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Temps : recherche 45.5 s · génération 0.4 s (2558 tokens lus, 25 écrits, 523.1 tokens/s) · reformulation 0.1 s

## h02 — Comment faire une déclaration d'impôts ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, annexe V : Déclaration UE de conformité
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_V
  [2] RGPD — règlement (UE) 2016/679, article 57, paragraphe 2 : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
  [3] RGPD — règlement (UE) 2016/679, article 57, paragraphe 1, points a) à t) : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
  [4] RGPD — règlement (UE) 2016/679, article 47, paragraphe 2, points a) à k) : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [5] RGPD — règlement (UE) 2016/679, article 47, paragraphe 1 : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Temps : recherche 43.3 s · génération 0.6 s (3596 tokens lus, 25 écrits, 523.7 tokens/s) · reformulation 0.3 s

## q11 — Un client me demande d'effacer toutes ses données : suis-je obligé de le faire ?

Article attendu : RGPD art. 17 — passage [1].

### Réponse du copilote

> Non, vous n'êtes pas obligé d'effacer toutes les données systématiquement ; l'obligation d'effacement ne se déclenche que si l'un des motifs spécifiques prévus par le RGPD est rempli [1]. Vous devez effacer les données « dans les meilleurs délais » uniquement si, par exemple, « les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière » [1]. L'effacement est également obligatoire si « la personne concernée retire le consentement sur lequel est fondé le traitement, conformément à l'article 6, paragraphe 1, point a), ou à l'article 9, paragraphe 2, point a), et il n'existe pas d'autre fondement juridique au traitement » [1]. D'autres cas obligatoires incluent l'opposition de la personne concernée sans motif légitime impérieux, le traitement illicite, ou le respect d'une obligation légale [1]. Si aucun de ces motifs ne s'applique, les passages trouvés ne traitent pas de l'obligation d'effacement dans ce contexte précis.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit d'obtenir du responsable du traitement l'effacement, dans les meilleurs délais, de données à caractère personnel la concernant et le responsable du traitement a l'obligation d'effacer ces données à caractère personnel dans les meilleurs délais, lorsque l'un des motifs suivants s'applique: »
  [1] « a) les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière; »
  [1] « b) la personne concernée retire le consentement sur lequel est fondé le traitement, conformément à l'article 6, paragraphe 1, point a), ou à l'article 9, paragraphe 2, point a), et il n'existe pas d'autre fondement juridique au traitement; »
  [1] « c) la personne concernée s'oppose au traitement en vertu de l'article 21, paragraphe 1, et il n'existe pas de motif légitime impérieux pour le traitement, ou la personne concernée s'oppose au traitement en vertu de l'article 21, paragraphe 2; »
  [1] « d) les données à caractère personnel ont fait l'objet d'un traitement illicite; »
  [1] « e) les données à caractère personnel doivent être effacées pour respecter une obligation légale qui est prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 17 : Droit à l'effacement («droit à l'oubli») (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_17
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [3] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18
  [4] RGPD — règlement (UE) 2016/679, article 19 : Obligation de notification en ce qui concerne la rectification ou l'effacement de données à caractère personnel ou la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_19
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 1 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement l'effacement, dans les meilleurs délais, de données à caractère personnel la concernant et le responsable du traitement a l'obligation d'effacer ces données à caractère personnel dans les meilleurs délais, lorsque l'un des motifs suivants s'applique: »
- [1] « a) les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière; »
- [1] « b) la personne concernée retire le consentement sur lequel est fondé le traitement, conformément à l'article 6, paragraphe 1, point a), ou à l'article 9, paragraphe 2, point a), et il n'existe pas d'autre fondement juridique au traitement; »
- [1] « c) la personne concernée s'oppose au traitement en vertu de l'article 21, paragraphe 1, et il n'existe pas de motif légitime impérieux pour le traitement, ou la personne concernée s'oppose au traitement en vertu de l'article 21, paragraphe 2; »
- [1] « d) les données à caractère personnel ont fait l'objet d'un traitement illicite; »
- [1] « e) les données à caractère personnel doivent être effacées pour respecter une obligation légale qui est prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis; »

RÉPONSE :
Non, vous n'êtes pas obligé d'effacer toutes les données systématiquement ; l'obligation d'effacement ne se déclenche que si l'un des motifs spécifiques prévus par le RGPD est rempli [1]. Vous devez effacer les données « dans les meilleurs délais » uniquement si, par exemple, « les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière » [1]. L'effacement est également obligatoire si « la personne concernée retire le consentement sur lequel est fondé le traitement, conformément à l'article 6, paragraphe 1, point a), ou à l'article 9, paragraphe 2, point a), et il n'existe pas d'autre fondement juridique au traitement » [1]. D'autres cas obligatoires incluent l'opposition de la personne concernée sans motif légitime impérieux, le traitement illicite, ou le respect d'une obligation légale [1]. Si aucun de ces motifs ne s'applique, les passages trouvés ne traitent pas de l'obligation d'effacement dans ce contexte précis.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit à l'effacement ; droit à l'oubli ; demande d'effacement ; obligation de suppression ; données à caractère personnel

Temps : recherche 35.7 s · génération 1.6 s (3183 tokens lus, 591 écrits, 491.1 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 33 s (non comptée)

## q12 — Un salarié demande une copie de toutes les données que nous avons sur lui : que dois-je lui donner ?

Article attendu : RGPD art. 15 — passage [1].

### Réponse du copilote

> En tant que responsable du traitement, vous devez fournir au salarié une copie des données à caractère personnel le concernant, ainsi que la confirmation que ces données sont traitées [1]. Vous devez également lui communiquer les informations suivantes : « les finalités du traitement » [1], « les catégories de données à caractère personnel concernées » [1], « les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales » [1], « lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée » [1], « l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement » [1], « le droit d'introduire une réclamation auprès d'une autorité de contrôle » [1], « lorsque les données à caractère personnel ne sont pas collectées auprès de la personne concernée, toute information disponible quant à leur source » [1], et « l'existence d'une prise de décision automatisée, y compris un profilage, visée à l'article 22, paragraphes 1 et 4, et, au moins en pareils cas, des informations utiles concernant la logique sous-jacente, ainsi que l'importance et les conséquences prévues de ce traitement pour la personne concernée » [1]. Si la demande est faite par voie électronique, vous devez fournir les informations « sous une forme électronique d'usage courant, à moins que la personne concernée ne demande qu'il en soit autrement » [1]. Vous pouvez exiger « le paiement de frais raisonnables basés sur les coûts administratifs pour toute copie supplémentaire demandée par la personne concernée » [1]. Enfin, cette obligation s'applique « ne porte pas atteinte aux droits et libertés d'autrui » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
  [1] « b) les catégories de données à caractère personnel concernées; »
  [1] « c) les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales; »
  [1] « d) lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »
  [1] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »
  [1] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »
  [1] « g) lorsque les données à caractère personnel ne sont pas collectées auprès de la personne concernée, toute information disponible quant à leur source; »
  [1] « h) l'existence d'une prise de décision automatisée, y compris un profilage, visée à l'article 22, paragraphes 1 et 4, et, au moins en pareils cas, des informations utiles concernant la logique sous-jacente, ainsi que l'importance et les conséquences prévues de ce traitement pour la personne concernée. »
  [1] « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. »
  [1] « Le responsable du traitement peut exiger le paiement de frais raisonnables basés sur les coûts administratifs pour toute copie supplémentaire demandée par la personne concernée. »
  [1] « Lorsque la personne concernée présente sa demande par voie électronique, les informations sont fournies sous une forme électronique d'usage courant, à moins que la personne concernée ne demande qu'il en soit autrement. »
  [1] « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [3] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [4] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 1 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Attention : 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « les finalités du traitement ».

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [1] « a) les finalités du traitement; »
- [1] « b) les catégories de données à caractère personnel concernées; »
- [1] « c) les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales; »
- [1] « d) lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »
- [1] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »
- [1] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »
- [1] « g) lorsque les données à caractère personnel ne sont pas collectées auprès de la personne concernée, toute information disponible quant à leur source; »
- [1] « h) l'existence d'une prise de décision automatisée, y compris un profilage, visée à l'article 22, paragraphes 1 et 4, et, au moins en pareils cas, des informations utiles concernant la logique sous-jacente, ainsi que l'importance et les conséquences prévues de ce traitement pour la personne concernée. »
- [1] « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. »
- [1] « Le responsable du traitement peut exiger le paiement de frais raisonnables basés sur les coûts administratifs pour toute copie supplémentaire demandée par la personne concernée. »
- [1] « Lorsque la personne concernée présente sa demande par voie électronique, les informations sont fournies sous une forme électronique d'usage courant, à moins que la personne concernée ne demande qu'il en soit autrement. »
- [1] « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. »

RÉPONSE :
En tant que responsable du traitement, vous devez fournir au salarié une copie des données à caractère personnel le concernant, ainsi que la confirmation que ces données sont traitées [1]. Vous devez également lui communiquer les informations suivantes : « les finalités du traitement » [1], « les catégories de données à caractère personnel concernées » [1], « les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales » [1], « lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée » [1], « l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement » [1], « le droit d'introduire une réclamation auprès d'une autorité de contrôle » [1], « lorsque les données à caractère personnel ne sont pas collectées auprès de la personne concernée, toute information disponible quant à leur source » [1], et « l'existence d'une prise de décision automatisée, y compris un profilage, visée à l'article 22, paragraphes 1 et 4, et, au moins en pareils cas, des informations utiles concernant la logique sous-jacente, ainsi que l'importance et les conséquences prévues de ce traitement pour la personne concernée » [1]. Si la demande est faite par voie électronique, vous devez fournir les informations « sous une forme électronique d'usage courant, à moins que la personne concernée ne demande qu'il en soit autrement » [1]. Vous pouvez exiger « le paiement de frais raisonnables basés sur les coûts administratifs pour toute copie supplémentaire demandée par la personne concernée » [1]. Enfin, cette obligation s'applique « ne porte pas atteinte aux droits et libertés d'autrui » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit d'accès ; données à caractère personnel ; copie des données ; information sur les traitements ; finalité du traitement ; destinataires

Temps : recherche 36.7 s · génération 5.2 s (3505 tokens lus, 986 écrits, 207.6 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.2 s · attente des limites de l'API 62 s (non comptée)

## q13 — Un adhérent veut récupérer ses données pour les donner à une autre association : est-ce un droit ?

Article attendu : RGPD art. 20 — passage [1].

### Réponse du copilote

> Oui, c'est un droit, appelé droit à la portabilité des données, prévu par le RGPD, article 20 [1].
> Cependant, ce droit ne s'applique que si deux conditions sont remplies : le traitement doit être fondé sur le consentement ou sur un contrat, et il doit être effectué à l'aide de procédés automatisés [1].
> Si le traitement est nécessaire à l'exécution d'une mission d'intérêt public ou relevant de l'exercice de l'autorité publique, ce droit ne s'applique pas [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les personnes concernées ont le droit de recevoir les données à caractère personnel les concernant qu'elles ont fournies à un responsable du traitement, dans un format structuré, couramment utilisé et lisible par machine, et ont le droit de transmettre ces données à un autre responsable du traitement sans que le responsable du traitement auquel les données à caractère personnel ont été communiquées y fasse obstacle, lorsque: »
  [1] « a) le traitement est fondé sur le consentement en application de l'article 6, paragraphe 1, point a), ou de l'article 9, paragraphe 2, point a), ou sur un contrat en application de l'article 6, paragraphe 1, point b); et »
  [1] « b) le traitement est effectué à l'aide de procédés automatisés. »
  [1] « Ce droit ne s'applique pas au traitement nécessaire à l'exécution d'une mission d'intérêt public ou relevant de l'exercice de l'autorité publique dont est investi le responsable du traitement. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 20 : Droit à la portabilité des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_20
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [3] RGPD — règlement (UE) 2016/679, article 80 : Représentation des personnes concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_80
  [4] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les personnes concernées ont le droit de recevoir les données à caractère personnel les concernant qu'elles ont fournies à un responsable du traitement, dans un format structuré, couramment utilisé et lisible par machine, et ont le droit de transmettre ces données à un autre responsable du traitement sans que le responsable du traitement auquel les données à caractère personnel ont été communiquées y fasse obstacle, lorsque: »
- [1] « a) le traitement est fondé sur le consentement en application de l'article 6, paragraphe 1, point a), ou de l'article 9, paragraphe 2, point a), ou sur un contrat en application de l'article 6, paragraphe 1, point b); et »
- [1] « b) le traitement est effectué à l'aide de procédés automatisés. »
- [1] « Ce droit ne s'applique pas au traitement nécessaire à l'exécution d'une mission d'intérêt public ou relevant de l'exercice de l'autorité publique dont est investi le responsable du traitement. »

RÉPONSE :
Oui, c'est un droit, appelé droit à la portabilité des données, prévu par le RGPD, article 20 [1].
Cependant, ce droit ne s'applique que si deux conditions sont remplies : le traitement doit être fondé sur le consentement ou sur un contrat, et il doit être effectué à l'aide de procédés automatisés [1].
Si le traitement est nécessaire à l'exécution d'une mission d'intérêt public ou relevant de l'exercice de l'autorité publique, ce droit ne s'applique pas [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit à la portabilité des données ; données à caractère personnel ; destinataire ; transfert de données

Temps : recherche 40.3 s · génération 1.2 s (3145 tokens lus, 360 écrits, 495.8 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.4 s · attente des limites de l'API 25 s (non comptée)

## q14 — Puis-je envoyer une lettre d'information par e-mail à mes adhérents, et peuvent-ils refuser ?

Article attendu : RGPD art. 21 ou RGPD art. 6, paragraphe 1 — passage [1].

### Réponse du copilote

> Oui, vous pouvez envoyer une lettre d'information par e-mail à vos adhérents, mais cela constitue un traitement de données à caractère personnel qui doit être fondé sur une base juridique valide (comme le consentement ou l'exécution d'un contrat, bien que les passages fournis ne détaillent pas ces bases spécifiques, ils mentionnent les bases de l'article 6, paragraphe 1, points e) et f) [1]).
>
> Vos adhérents peuvent refuser ce traitement. Ils ont le droit de s'opposer à tout moment, pour des raisons tenant à leur situation particulière, si le traitement est fondé sur l'article 6, paragraphe 1, point e) ou f) [1]. Si la lettre d'information est considérée comme de la prospection, ils ont le droit de s'opposer à tout moment au traitement de leurs données à ces fins [1].
>
> En cas d'opposition :
> - Si l'opposition est fondée sur l'article 6, paragraphe 1, point e) ou f), vous ne traitez plus les données, « à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice » [1].
> - Si l'opposition est liée à la prospection, « les données à caractère personnel ne sont plus traitées à ces fins » [1].
>
> Vous devez informer vos adhérents de ce droit d'opposition « au plus tard au moment de la première communication avec la personne concernée », et ce droit doit être « présenté clairement et séparément de toute autre information » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit de s'opposer à tout moment, pour des raisons tenant à sa situation particulière, à un traitement des données à caractère personnel la concernant fondé sur l'article 6, paragraphe 1, point e) ou f), y compris un profilage fondé sur ces dispositions. »
  [1] « Le responsable du traitement ne traite plus les données à caractère personnel, à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice. »
  [1] « Lorsque les données à caractère personnel sont traitées à des fins de prospection, la personne concernée a le droit de s'opposer à tout moment au traitement des données à caractère personnel la concernant à de telles fins de prospection, y compris au profilage dans la mesure où il est lié à une telle prospection. »
  [1] « Lorsque la personne concernée s'oppose au traitement à des fins de prospection, les données à caractère personnel ne sont plus traitées à ces fins. »
  [1] « Au plus tard au moment de la première communication avec la personne concernée, le droit visé aux paragraphes 1 et 2 est explicitement porté à l'attention de la personne concernée et est présenté clairement et séparément de toute autre information. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 21 : Droit d'opposition (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_21
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [3] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
  [4] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit de s'opposer à tout moment, pour des raisons tenant à sa situation particulière, à un traitement des données à caractère personnel la concernant fondé sur l'article 6, paragraphe 1, point e) ou f), y compris un profilage fondé sur ces dispositions. »
- [1] « Le responsable du traitement ne traite plus les données à caractère personnel, à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice. »
- [1] « Lorsque les données à caractère personnel sont traitées à des fins de prospection, la personne concernée a le droit de s'opposer à tout moment au traitement des données à caractère personnel la concernant à de telles fins de prospection, y compris au profilage dans la mesure où il est lié à une telle prospection. »
- [1] « Lorsque la personne concernée s'oppose au traitement à des fins de prospection, les données à caractère personnel ne sont plus traitées à ces fins. »
- [1] « Au plus tard au moment de la première communication avec la personne concernée, le droit visé aux paragraphes 1 et 2 est explicitement porté à l'attention de la personne concernée et est présenté clairement et séparément de toute autre information. »

RÉPONSE :
Oui, vous pouvez envoyer une lettre d'information par e-mail à vos adhérents, mais cela constitue un traitement de données à caractère personnel qui doit être fondé sur une base juridique valide (comme le consentement ou l'exécution d'un contrat, bien que les passages fournis ne détaillent pas ces bases spécifiques, ils mentionnent les bases de l'article 6, paragraphe 1, points e) et f) [1]).

Vos adhérents peuvent refuser ce traitement. Ils ont le droit de s'opposer à tout moment, pour des raisons tenant à leur situation particulière, si le traitement est fondé sur l'article 6, paragraphe 1, point e) ou f) [1]. Si la lettre d'information est considérée comme de la prospection, ils ont le droit de s'opposer à tout moment au traitement de leurs données à ces fins [1].

En cas d'opposition :
- Si l'opposition est fondée sur l'article 6, paragraphe 1, point e) ou f), vous ne traitez plus les données, « à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice » [1].
- Si l'opposition est liée à la prospection, « les données à caractère personnel ne sont plus traitées à ces fins » [1].

Vous devez informer vos adhérents de ce droit d'opposition « au plus tard au moment de la première communication avec la personne concernée », et ce droit doit être « présenté clairement et séparément de toute autre information » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement ; droit d'opposition ; traitement de données à caractère personnel ; responsable du traitement

Temps : recherche 44.9 s · génération 1.8 s (3432 tokens lus, 708 écrits, 504.4 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 45 s (non comptée)

## q15 — Mon prestataire informatique a accès à nos fichiers : faut-il signer un contrat particulier ?

Article attendu : RGPD art. 28, paragraphe 3 — passage [1].

### Réponse du copilote

> Oui, vous devez signer un contrat particulier avec votre prestataire informatique.
> Si votre prestataire traite des données à caractère personnel pour votre compte, il est qualifié de « sous-traitant » [5].
> En tant que responsable du traitement, vous devez vous assurer que ce sous-traitant présente des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées [2].
> Le traitement par ce sous-traitant doit être régi par un contrat ou un autre acte juridique qui le lie à votre égard [1].
> Ce contrat doit définir l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées [1].
> Il doit également prévoir que le sous-traitant ne traite les données que sur instruction documentée de votre part [1].
> Le contrat doit aussi prévoir que le sous-traitant veille à ce que les personnes autorisées à traiter les données s'engagent à respecter la confidentialité [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [5] « «sous-traitant», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui traite des données à caractère personnel pour le compte du responsable du traitement; »
  [2] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »
  [1] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
  [1] « Ce contrat ou cet autre acte juridique prévoit, notamment, que le sous-traitant: »
  [1] « a) ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis; dans ce cas, le sous-traitant informe le responsable du traitement de cette obligation juridique avant le traitement, sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public; »
  [1] « b) veille à ce que les personnes autorisées à traiter les données à caractère personnel s'engagent à respecter la confidentialité ou soient soumises à une obligation légale appropriée de confidentialité; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 28, paragraphe 3 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [2] RGPD — règlement (UE) 2016/679, article 28, paragraphe 1 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 8 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 28, paragraphe 4 : Sous-traitant
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [4] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [5] « «sous-traitant», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui traite des données à caractère personnel pour le compte du responsable du traitement; »
- [2] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »
- [1] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
- [1] « Ce contrat ou cet autre acte juridique prévoit, notamment, que le sous-traitant: »
- [1] « a) ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis; dans ce cas, le sous-traitant informe le responsable du traitement de cette obligation juridique avant le traitement, sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public; »
- [1] « b) veille à ce que les personnes autorisées à traiter les données à caractère personnel s'engagent à respecter la confidentialité ou soient soumises à une obligation légale appropriée de confidentialité; »

RÉPONSE :
Oui, vous devez signer un contrat particulier avec votre prestataire informatique.
Si votre prestataire traite des données à caractère personnel pour votre compte, il est qualifié de « sous-traitant » [5].
En tant que responsable du traitement, vous devez vous assurer que ce sous-traitant présente des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées [2].
Le traitement par ce sous-traitant doit être régi par un contrat ou un autre acte juridique qui le lie à votre égard [1].
Ce contrat doit définir l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées [1].
Il doit également prévoir que le sous-traitant ne traite les données que sur instruction documentée de votre part [1].
Le contrat doit aussi prévoir que le sous-traitant veille à ce que les personnes autorisées à traiter les données s'engagent à respecter la confidentialité [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; sous-traitant ; contrat de sous-traitance ; mesures techniques et organisationnelles ; obligations contractuelles ; registre des activités de traitement

Temps : recherche 40.8 s · génération 1.5 s (3004 tokens lus, 655 écrits, 600.7 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 34 s (non comptée)

## q16 — Puis-je stocker les fichiers de mon association chez un hébergeur situé aux États-Unis ?

Article attendu : RGPD art. 44 ou RGPD art. 45, paragraphe 1 ou RGPD art. 46 — passage [1].

### Réponse du copilote

> Oui, vous pouvez stocker les fichiers de votre association chez un hébergeur situé aux États-Unis, à condition de respecter les règles relatives aux transferts de données hors de l'Union européenne [5].
> Le stockage chez un hébergeur américain constitue un transfert de données vers un pays tiers, ce qui est permis si la Commission européenne a constaté que ce pays assure un niveau de protection adéquat [4].
> Dans ce cas, le transfert ne nécessite pas d'autorisation spécifique [4].
> Si aucune décision d'adéquation n'existe pour les États-Unis, vous ne pouvez transférer les données que si vous avez prévu des garanties appropriées et que les personnes concernées disposent de droits opposables et de voies de droit effectives [1].
> Ces garanties peuvent être fournies, par exemple, par des clauses types de protection des données adoptées par la Commission [1].
> À défaut de décision d'adéquation ou de garanties appropriées, le transfert ne peut avoir lieu que dans des situations particulières, telles que le consentement explicite de la personne concernée ou la nécessité d'exécuter un contrat [3].
> Les passages trouvés ne permettent pas de confirmer si une décision d'adéquation est actuellement en vigueur pour les États-Unis, la liste des pays reconnus étant publiée par la Commission européenne.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [5] « Un transfert, vers un pays tiers ou à une organisation internationale, de données à caractère personnel qui font ou sont destinées à faire l'objet d'un traitement après ce transfert ne peut avoir lieu que si, sous réserve des autres dispositions du présent règlement, les conditions définies dans le présent chapitre sont respectées par le responsable du traitement et le sous-traitant, y compris pour les transferts ultérieurs de données à caractère personnel au départ du pays tiers ou de l'organisation internationale vers un autre pays tiers ou à une autre organisation internationale. »
  [4] « Un transfert de données à caractère personnel vers un pays tiers ou à une organisation internationale peut avoir lieu lorsque la Commission a constaté par voie de décision que le pays tiers, un territoire ou un ou plusieurs secteurs déterminés dans ce pays tiers, ou l'organisation internationale en question assure un niveau de protection adéquat. »
  [4] « Un tel transfert ne nécessite pas d'autorisation spécifique. »
  [1] « En l'absence de décision en vertu de l'article 45, paragraphe 3, le responsable du traitement ou le sous-traitant ne peut transférer des données à caractère personnel vers un pays tiers ou à une organisation internationale que s'il a prévu des garanties appropriées et à la condition que les personnes concernées disposent de droits opposables et de voies de droit effectives. »
  [1] « Les garanties appropriées visées au paragraphe 1 peuvent être fournies, sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle, par: … c) des clauses types de protection des données adoptées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; … »
  [3] « En l'absence de décision d'adéquation en vertu de l'article 45, paragraphe 3, ou de garanties appropriées en vertu de l'article 46, y compris des règles d'entreprise contraignantes, un transfert ou un ensemble de transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale ne peut avoir lieu qu'à l'une des conditions suivantes: … »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 46 : Transferts moyennant des garanties appropriées (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_46
  [3] RGPD — règlement (UE) 2016/679, article 49, paragraphe 1 : Dérogations pour des situations particulières (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_49
  [4] RGPD — règlement (UE) 2016/679, article 45, paragraphe 1 : Transferts fondés sur une décision d'adéquation (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45
  [5] RGPD — règlement (UE) 2016/679, article 44 : Principe général applicable aux transferts (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_44
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 45, paragraphe 2 : Transferts fondés sur une décision d'adéquation
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45
Note : La liste des pays bénéficiant d'une décision d'adéquation n'est pas dans les textes utilisés par le copilote : consultez la page de la Commission européenne sur les décisions d'adéquation (en anglais) : https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
Attention : La réponse ne reprend que 3 des 7 cas énumérés au passage [3], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [5] « Un transfert, vers un pays tiers ou à une organisation internationale, de données à caractère personnel qui font ou sont destinées à faire l'objet d'un traitement après ce transfert ne peut avoir lieu que si, sous réserve des autres dispositions du présent règlement, les conditions définies dans le présent chapitre sont respectées par le responsable du traitement et le sous-traitant, y compris pour les transferts ultérieurs de données à caractère personnel au départ du pays tiers ou de l'organisation internationale vers un autre pays tiers ou à une autre organisation internationale. »
- [4] « Un transfert de données à caractère personnel vers un pays tiers ou à une organisation internationale peut avoir lieu lorsque la Commission a constaté par voie de décision que le pays tiers, un territoire ou un ou plusieurs secteurs déterminés dans ce pays tiers, ou l'organisation internationale en question assure un niveau de protection adéquat. »
- [4] « Un tel transfert ne nécessite pas d'autorisation spécifique. »
- [1] « En l'absence de décision en vertu de l'article 45, paragraphe 3, le responsable du traitement ou le sous-traitant ne peut transférer des données à caractère personnel vers un pays tiers ou à une organisation internationale que s'il a prévu des garanties appropriées et à la condition que les personnes concernées disposent de droits opposables et de voies de droit effectives. »
- [1] « Les garanties appropriées visées au paragraphe 1 peuvent être fournies, sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle, par: … c) des clauses types de protection des données adoptées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; … »
- [3] « En l'absence de décision d'adéquation en vertu de l'article 45, paragraphe 3, ou de garanties appropriées en vertu de l'article 46, y compris des règles d'entreprise contraignantes, un transfert ou un ensemble de transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale ne peut avoir lieu qu'à l'une des conditions suivantes: … »

RÉPONSE :
Oui, vous pouvez stocker les fichiers de votre association chez un hébergeur situé aux États-Unis, à condition de respecter les règles relatives aux transferts de données hors de l'Union européenne [5].
Le stockage chez un hébergeur américain constitue un transfert de données vers un pays tiers, ce qui est permis si la Commission européenne a constaté que ce pays assure un niveau de protection adéquat [4].
Dans ce cas, le transfert ne nécessite pas d'autorisation spécifique [4].
Si aucune décision d'adéquation n'existe pour les États-Unis, vous ne pouvez transférer les données que si vous avez prévu des garanties appropriées et que les personnes concernées disposent de droits opposables et de voies de droit effectives [1].
Ces garanties peuvent être fournies, par exemple, par des clauses types de protection des données adoptées par la Commission [1].
À défaut de décision d'adéquation ou de garanties appropriées, le transfert ne peut avoir lieu que dans des situations particulières, telles que le consentement explicite de la personne concernée ou la nécessité d'exécuter un contrat [3].
Les passages trouvés ne permettent pas de confirmer si une décision d'adéquation est actuellement en vigueur pour les États-Unis, la liste des pays reconnus étant publiée par la Commission européenne.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : transfert de données vers un pays tiers ; pays tiers ; garanties appropriées ; clauses contractuelles types ; décision d'adéquation ; protection des données à caractère personnel

Temps : recherche 39.9 s · génération 4.1 s (3313 tokens lus, 761 écrits, 209.6 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.4 s · attente des limites de l'API 48 s (non comptée)

## q17 — Quelles sanctions risque une petite entreprise qui ne respecte pas le RGPD ?

Article attendu : RGPD art. 83, paragraphe 4 ou RGPD art. 83, paragraphe 5 — passage [1].

### Réponse du copilote

> En tant que petite entreprise, vous risquez des amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu [1]. Ces amendes s'appliquent notamment aux violations des principes de base d'un traitement, y compris les conditions applicables au consentement en vertu des articles 5, 6, 7 et 9 [1]. Elles concernent aussi les droits dont bénéficient les personnes concernées en vertu des articles 12 à 22 [1]. De plus, elles visent les transferts de données à caractère personnel à un destinataire situé dans un pays tiers ou à une organisation internationale en vertu des articles 44 à 49 [1]. Les obligations découlant du droit des États membres adoptées en vertu du chapitre IX sont également sanctionnées [1]. Enfin, le non-respect d'une injonction, d'une limitation temporaire ou définitive du traitement ou de la suspension des flux de données ordonnée par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, ou le fait de ne pas accorder l'accès prévu, en violation de l'article 58, paragraphe 1, expose à ces mêmes montants [1]. Le non-respect d'une injonction émise par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, fait l'objet, conformément au paragraphe 2 du présent article, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu [3]. Chaque autorité de contrôle veille à ce que les amendes administratives imposées en vertu du présent article pour des violations du présent règlement visées aux paragraphes 4, 5 et 6 soient, dans chaque cas, effectives, proportionnées et dissuasives [2]. En outre, les États membres déterminent le régime des autres sanctions applicables en cas de violations du présent règlement, en particulier pour les violations qui ne font pas l'objet des amendes administratives prévues à l'article 83, et prennent toutes les mesures nécessaires pour garantir leur mise en œuvre [4]. Ces sanctions sont effectives, proportionnées et dissuasives [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les violations des dispositions suivantes font l'objet, conformément au paragraphe 2, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu: »
  [1] « a) les principes de base d'un traitement, y compris les conditions applicables au consentement en vertu des articles 5, 6, 7 et 9; »
  [1] « b) les droits dont bénéficient les personnes concernées en vertu des articles 12 à 22 »
  [1] « c) les transferts de données à caractère personnel à un destinataire situé dans un pays tiers ou à une organisation internationale en vertu des articles 44 à 49; »
  [1] « d) toutes les obligations découlant du droit des États membres adoptées en vertu du chapitre IX; »
  [1] « e) le non-respect d'une injonction, d'une limitation temporaire ou définitive du traitement ou de la suspension des flux de données ordonnée par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, ou le fait de ne pas accorder l'accès prévu, en violation de l'article 58, paragraphe 1. »
  [2] « Chaque autorité de contrôle veille à ce que les amendes administratives imposées en vertu du présent article pour des violations du présent règlement visées aux paragraphes 4, 5 et 6 soient, dans chaque cas, effectives, proportionnées et dissuasives. »
  [3] « Le non-respect d'une injonction émise par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, fait l'objet, conformément au paragraphe 2 du présent article, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu. »
  [4] « Les États membres déterminent le régime des autres sanctions applicables en cas de violations du présent règlement, en particulier pour les violations qui ne font pas l'objet des amendes administratives prévues à l'article 83, et prennent toutes les mesures nécessaires pour garantir leur mise en œuvre. »
  [4] « Ces sanctions sont effectives, proportionnées et dissuasives. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 83, paragraphe 5 : Conditions générales pour imposer des amendes administratives (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83
  [2] RGPD — règlement (UE) 2016/679, article 83, paragraphe 1 : Conditions générales pour imposer des amendes administratives (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83
  [3] RGPD — règlement (UE) 2016/679, article 83, paragraphe 6 : Conditions générales pour imposer des amendes administratives (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83
  [4] RGPD — règlement (UE) 2016/679, article 84 : Sanctions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_84
Passages consultés mais non cités :
  [5] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 1 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les violations des dispositions suivantes font l'objet, conformément au paragraphe 2, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu: »
- [1] « a) les principes de base d'un traitement, y compris les conditions applicables au consentement en vertu des articles 5, 6, 7 et 9; »
- [1] « b) les droits dont bénéficient les personnes concernées en vertu des articles 12 à 22 »
- [1] « c) les transferts de données à caractère personnel à un destinataire situé dans un pays tiers ou à une organisation internationale en vertu des articles 44 à 49; »
- [1] « d) toutes les obligations découlant du droit des États membres adoptées en vertu du chapitre IX; »
- [1] « e) le non-respect d'une injonction, d'une limitation temporaire ou définitive du traitement ou de la suspension des flux de données ordonnée par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, ou le fait de ne pas accorder l'accès prévu, en violation de l'article 58, paragraphe 1. »
- [2] « Chaque autorité de contrôle veille à ce que les amendes administratives imposées en vertu du présent article pour des violations du présent règlement visées aux paragraphes 4, 5 et 6 soient, dans chaque cas, effectives, proportionnées et dissuasives. »
- [3] « Le non-respect d'une injonction émise par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, fait l'objet, conformément au paragraphe 2 du présent article, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu. »
- [4] « Les États membres déterminent le régime des autres sanctions applicables en cas de violations du présent règlement, en particulier pour les violations qui ne font pas l'objet des amendes administratives prévues à l'article 83, et prennent toutes les mesures nécessaires pour garantir leur mise en œuvre. »
- [4] « Ces sanctions sont effectives, proportionnées et dissuasives. »

RÉPONSE :
En tant que petite entreprise, vous risquez des amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu [1]. Ces amendes s'appliquent notamment aux violations des principes de base d'un traitement, y compris les conditions applicables au consentement en vertu des articles 5, 6, 7 et 9 [1]. Elles concernent aussi les droits dont bénéficient les personnes concernées en vertu des articles 12 à 22 [1]. De plus, elles visent les transferts de données à caractère personnel à un destinataire situé dans un pays tiers ou à une organisation internationale en vertu des articles 44 à 49 [1]. Les obligations découlant du droit des États membres adoptées en vertu du chapitre IX sont également sanctionnées [1]. Enfin, le non-respect d'une injonction, d'une limitation temporaire ou définitive du traitement ou de la suspension des flux de données ordonnée par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, ou le fait de ne pas accorder l'accès prévu, en violation de l'article 58, paragraphe 1, expose à ces mêmes montants [1]. Le non-respect d'une injonction émise par l'autorité de contrôle en vertu de l'article 58, paragraphe 2, fait l'objet, conformément au paragraphe 2 du présent article, d'amendes administratives pouvant s'élever jusqu'à 20 000 000 EUR ou, dans le cas d'une entreprise, jusqu'à 4 % du chiffre d'affaires annuel mondial total de l'exercice précédent, le montant le plus élevé étant retenu [3]. Chaque autorité de contrôle veille à ce que les amendes administratives imposées en vertu du présent article pour des violations du présent règlement visées aux paragraphes 4, 5 et 6 soient, dans chaque cas, effectives, proportionnées et dissuasives [2]. En outre, les États membres déterminent le régime des autres sanctions applicables en cas de violations du présent règlement, en particulier pour les violations qui ne font pas l'objet des amendes administratives prévues à l'article 83, et prennent toutes les mesures nécessaires pour garantir leur mise en œuvre [4]. Ces sanctions sont effectives, proportionnées et dissuasives [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : amende administrative ; amende forfaitaire ; amende maximale ; amende proportionnée ; amende en fonction du chiffre d'affaires ; amende en fonction du chiffre d'affaires mondial

Temps : recherche 40.0 s · génération 7.2 s (2061 tokens lus, 1133 écrits, 173.9 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 59 s (non comptée)

## q18 — Notre association peut-elle collecter des informations sur la santé de ses bénévoles ?

Article attendu : RGPD art. 9, paragraphe 1 ou RGPD art. 9, paragraphe 2 — passage [1].

### Réponse du copilote

> Oui, votre association peut collecter des informations sur la santé de ses bénévoles, à condition de respecter l'une des exceptions prévues par le RGPD, article 9, paragraphe 2 [1].
> La première option est d'obtenir le « consentement explicite » des bénévoles pour une finalité spécifique, « sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée » [1].
> Une autre option, spécifique aux associations, est que le traitement soit effectué « dans le cadre de leurs activités légitimes et moyennant les garanties appropriées » et qu'il se rapporte « exclusivement aux membres ou aux anciens membres dudit organisme ou aux personnes entretenant avec celui-ci des contacts réguliers en liaison avec ses finalités » [1].
> Dans ce cas, il est impératif que « les données à caractère personnel ne soient pas communiquées en dehors de cet organisme sans le consentement des personnes concernées » [1].
> Si la collecte est liée à la santé au travail ou à la médecine préventive, elle doit être « nécessaire aux fins de la médecine préventive ou de la médecine du travail » et se faire « sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé » [1].
> Enfin, vous devez informer les bénévoles des « finalités du traitement » et de la « base juridique » utilisée, ainsi que de la « durée de conservation des données à caractère personnel » [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Le paragraphe 1 ne s'applique pas si l'une des conditions suivantes est remplie: »
  [1] « a) la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel pour une ou plusieurs finalités spécifiques, sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée; »
  [1] « d) le traitement est effectué, dans le cadre de leurs activités légitimes et moyennant les garanties appropriées, par une fondation, une association ou tout autre organisme à but non lucratif et poursuivant une finalité politique, philosophique, religieuse ou syndicale, à condition que ledit traitement se rapporte exclusivement aux membres ou aux anciens membres dudit organisme ou aux personnes entretenant avec celui-ci des contacts réguliers en liaison avec ses finalités et que les données à caractère personnel ne soient pas communiquées en dehors de cet organisme sans le consentement des personnes concernées; »
  [1] « h) le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »
  [4] « c) les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
  [4] « a) la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 9, paragraphe 2, points a) à i) : Traitement portant sur des catégories particulières de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_9
  [4] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [3] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [5] RGPD — règlement (UE) 2016/679, article 6, paragraphe 4 : Licéité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_6
Attention : La réponse ne reprend que 7 des 9 cas énumérés au passage [1], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Le paragraphe 1 ne s'applique pas si l'une des conditions suivantes est remplie: »
- [1] « a) la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel pour une ou plusieurs finalités spécifiques, sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée; »
- [1] « d) le traitement est effectué, dans le cadre de leurs activités légitimes et moyennant les garanties appropriées, par une fondation, une association ou tout autre organisme à but non lucratif et poursuivant une finalité politique, philosophique, religieuse ou syndicale, à condition que ledit traitement se rapporte exclusivement aux membres ou aux anciens membres dudit organisme ou aux personnes entretenant avec celui-ci des contacts réguliers en liaison avec ses finalités et que les données à caractère personnel ne soient pas communiquées en dehors de cet organisme sans le consentement des personnes concernées; »
- [1] « h) le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »
- [4] « c) les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
- [4] « a) la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »

RÉPONSE :
Oui, votre association peut collecter des informations sur la santé de ses bénévoles, à condition de respecter l'une des exceptions prévues par le RGPD, article 9, paragraphe 2 [1].
La première option est d'obtenir le « consentement explicite » des bénévoles pour une finalité spécifique, « sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée » [1].
Une autre option, spécifique aux associations, est que le traitement soit effectué « dans le cadre de leurs activités légitimes et moyennant les garanties appropriées » et qu'il se rapporte « exclusivement aux membres ou aux anciens membres dudit organisme ou aux personnes entretenant avec celui-ci des contacts réguliers en liaison avec ses finalités » [1].
Dans ce cas, il est impératif que « les données à caractère personnel ne soient pas communiquées en dehors de cet organisme sans le consentement des personnes concernées » [1].
Si la collecte est liée à la santé au travail ou à la médecine préventive, elle doit être « nécessaire aux fins de la médecine préventive ou de la médecine du travail » et se faire « sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé » [1].
Enfin, vous devez informer les bénévoles des « finalités du traitement » et de la « base juridique » utilisée, ainsi que de la « durée de conservation des données à caractère personnel » [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données de santé ; données à caractère personnel ; responsable du traitement ; consentement ; minimisation des données

Temps : recherche 39.5 s · génération 4.6 s (3600 tokens lus, 763 écrits, 194.7 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 13 s (non comptée)

## q19 — Qu'est-ce qu'une donnée personnelle ?

Article attendu : RGPD art. 4, définition 1 — passage [1].

### Réponse du copilote

> Une donnée à caractère personnel est toute information se rapportant à une personne physique identifiée ou identifiable [1]. Cette personne est considérée comme identifiable si elle peut l'être, directement ou indirectement, notamment par référence à un identifiant tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « «données à caractère personnel», toute information se rapportant à une personne physique identifiée ou identifiable (ci-après dénommée «personne concernée»); »
  [1] « est réputée être une «personne physique identifiable» une personne physique qui peut être identifiée, directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 1 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 14 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [3] AI Act — règlement (UE) 2024/1689, article 3, définition 34 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
  [4] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [5] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « «données à caractère personnel», toute information se rapportant à une personne physique identifiée ou identifiable (ci-après dénommée «personne concernée»); »
- [1] « est réputée être une «personne physique identifiable» une personne physique qui peut être identifiée, directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale; »

RÉPONSE :
Une donnée à caractère personnel est toute information se rapportant à une personne physique identifiée ou identifiable [1]. Cette personne est considérée comme identifiable si elle peut l'être, directement ou indirectement, notamment par référence à un identifiant tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : donnée à caractère personnel

Temps : recherche 38.3 s · génération 1.2 s (2891 tokens lus, 245 écrits, 337.6 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.4 s · attente des limites de l'API 30 s (non comptée)

## q20 — À partir de quel âge un enfant peut-il s'inscrire seul à notre service en ligne ?

Article attendu : RGPD art. 8 — passage [1].

### Réponse du copilote

> En principe, un enfant peut s'inscrire seul à votre service en ligne à partir de 16 ans [1]. En dessous de cet âge, l'inscription n'est licite que si le consentement est donné ou autorisé par le titulaire de la responsabilité parentale [1]. Toutefois, les États membres peuvent prévoir par la loi un âge inférieur pour ces finalités pour autant que cet âge inférieur ne soit pas en-dessous de 13 ans [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « le traitement des données à caractère personnel relatives à un enfant est licite lorsque l'enfant est âgé d'au moins 16 ans. »
  [1] « Lorsque l'enfant est âgé de moins de 16 ans, ce traitement n'est licite que si, et dans la mesure où, le consentement est donné ou autorisé par le titulaire de la responsabilité parentale à l'égard de l'enfant. »
  [1] « Les États membres peuvent prévoir par la loi un âge inférieur pour ces finalités pour autant que cet âge inférieur ne soit pas en-dessous de 13 ans. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 8 : Conditions applicables au consentement des enfants en ce qui concerne les services de la société de l'information (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_8
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [3] RGPD — règlement (UE) 2016/679, article 57, paragraphe 1, points a) à t) : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
  [4] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « le traitement des données à caractère personnel relatives à un enfant est licite lorsque l'enfant est âgé d'au moins 16 ans. »
- [1] « Lorsque l'enfant est âgé de moins de 16 ans, ce traitement n'est licite que si, et dans la mesure où, le consentement est donné ou autorisé par le titulaire de la responsabilité parentale à l'égard de l'enfant. »
- [1] « Les États membres peuvent prévoir par la loi un âge inférieur pour ces finalités pour autant que cet âge inférieur ne soit pas en-dessous de 13 ans. »

RÉPONSE :
En principe, un enfant peut s'inscrire seul à votre service en ligne à partir de 16 ans [1]. En dessous de cet âge, l'inscription n'est licite que si le consentement est donné ou autorisé par le titulaire de la responsabilité parentale [1]. Toutefois, les États membres peuvent prévoir par la loi un âge inférieur pour ces finalités pour autant que cet âge inférieur ne soit pas en-dessous de 13 ans [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement parental ; âge de la responsabilité numérique ; consentement de l'enfant ; protection des données des mineurs

Temps : recherche 41.1 s · génération 1.0 s (3448 tokens lus, 243 écrits, 514.5 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 9 s (non comptée)

## q21 — Comment dois-je protéger les données personnelles que nous conservons ?

Article attendu : RGPD art. 32 — passage [1].

### Réponse du copilote

> Pour protéger les données personnelles que vous conservez, vous devez, en tant que responsable du traitement, mettre en œuvre des mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque [1].
> Ces mesures incluent, selon les besoins, la pseudonymisation et le chiffrement des données à caractère personnel [1].
> Elles doivent également permettre de garantir la confidentialité, l'intégrité, la disponibilité et la résilience constantes des systèmes et des services de traitement [1].
> Vous devez disposer de moyens permettant de rétablir la disponibilité des données et l'accès à celles-ci dans des délais appropriés en cas d'incident physique ou technique [1].
> Enfin, vous devez mettre en place une procédure visant à tester, à analyser et à évaluer régulièrement l'efficacité de ces mesures [1].
> Par ailleurs, les données doivent être conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque, y compris entre autres, selon les besoins: »
  [1] « a) la pseudonymisation et le chiffrement des données à caractère personnel; »
  [1] « b) des moyens permettant de garantir la confidentialité, l'intégrité, la disponibilité et la résilience constantes des systèmes et des services de traitement; »
  [1] « c) des moyens permettant de rétablir la disponibilité des données à caractère personnel et l'accès à celles-ci dans des délais appropriés en cas d'incident physique ou technique; »
  [1] « d) une procédure visant à tester, à analyser et à évaluer régulièrement l'efficacité des mesures techniques et organisationnelles pour assurer la sécurité du traitement. »
  [3] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 32 : Sécurité du traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_32
  [3] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 25 : Protection des données dès la conception et protection des données par défaut
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_25
  [4] RGPD — règlement (UE) 2016/679, article 24 : Responsabilité du responsable du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_24
  [5] RGPD — règlement (UE) 2016/679, article 45, paragraphe 2 : Transferts fondés sur une décision d'adéquation
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque, y compris entre autres, selon les besoins: »
- [1] « a) la pseudonymisation et le chiffrement des données à caractère personnel; »
- [1] « b) des moyens permettant de garantir la confidentialité, l'intégrité, la disponibilité et la résilience constantes des systèmes et des services de traitement; »
- [1] « c) des moyens permettant de rétablir la disponibilité des données à caractère personnel et l'accès à celles-ci dans des délais appropriés en cas d'incident physique ou technique; »
- [1] « d) une procédure visant à tester, à analyser et à évaluer régulièrement l'efficacité des mesures techniques et organisationnelles pour assurer la sécurité du traitement. »
- [3] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées; »

RÉPONSE :
Pour protéger les données personnelles que vous conservez, vous devez, en tant que responsable du traitement, mettre en œuvre des mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque [1].
Ces mesures incluent, selon les besoins, la pseudonymisation et le chiffrement des données à caractère personnel [1].
Elles doivent également permettre de garantir la confidentialité, l'intégrité, la disponibilité et la résilience constantes des systèmes et des services de traitement [1].
Vous devez disposer de moyens permettant de rétablir la disponibilité des données et l'accès à celles-ci dans des délais appropriés en cas d'incident physique ou technique [1].
Enfin, vous devez mettre en place une procédure visant à tester, à analyser et à évaluer régulièrement l'efficacité de ces mesures [1].
Par ailleurs, les données doivent être conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : mesures techniques et organisationnelles appropriées ; sécurité des données à caractère personnel ; protection des données ; confidentialité ; intégrité ; disponibilité

Temps : recherche 38.0 s · génération 5.1 s (3210 tokens lus, 470 écrits, 206.2 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.5 s · attente des limites de l'API 21 s (non comptée)

## q22 — Le consentement d'une personne doit-il être donné par écrit ?

Article attendu : RGPD art. 7 — passage [1].

### Réponse du copilote

> Non, le consentement ne doit pas obligatoirement être donné par écrit. Selon le RGPD, le consentement est défini comme une « manifestation de volonté, libre, spécifique, éclairée et univoque » qui peut être exprimée « par une déclaration ou par un acte positif clair » [2]. L'écrit n'est donc pas la seule forme possible. Toutefois, si vous choisissez de recueillir le consentement dans le cadre d'une « déclaration écrite qui concerne également d'autres questions », la demande de consentement doit être « présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »
  [1] « Si le consentement de la personne concernée est donné dans le cadre d'une déclaration écrite qui concerne également d'autres questions, la demande de consentement est présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 11 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, article 3, définition 59 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
  [4] AI Act — règlement (UE) 2024/1689, article 61 : Consentement éclairé à participer aux essais en conditions réelles en dehors des bacs à sable réglementaires de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_61
  [5] RGPD — règlement (UE) 2016/679, article 22 : Décision individuelle automatisée, y compris le profilage
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_22
Attention : La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, le consentement ne doit pas obligatoirement être donné par écrit. ». Vérifiez ce point.
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 3 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [4] « Le consentement éclairé est daté et documenté et une copie en est remise aux participants aux essais ou à leur représentant légal. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »
- [1] « Si le consentement de la personne concernée est donné dans le cadre d'une déclaration écrite qui concerne également d'autres questions, la demande de consentement est présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples. »
- [4] « Le consentement éclairé est daté et documenté et une copie en est remise aux participants aux essais ou à leur représentant légal. »

RÉPONSE :
Non, le consentement ne doit pas obligatoirement être donné par écrit. Selon la définition du RGPD, le consentement est une « manifestation de volonté, libre, spécifique, éclairée et univoque » qui peut être exprimée « par une déclaration ou par un acte positif clair » [2]. L'écrit n'est pas une condition de validité générale, mais si le consentement est donné dans le cadre d'une « déclaration écrite qui concerne également d'autres questions », il doit être « présenté sous une forme qui la distingue clairement de ces autres questions » [1]. En revanche, pour les essais en conditions réelles visés par l'AI Act, le consentement éclairé « est daté et documenté » [4].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »
- [1] « Si le consentement de la personne concernée est donné dans le cadre d'une déclaration écrite qui concerne également d'autres questions, la demande de consentement est présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples. »

RÉPONSE :
Non, le consentement ne doit pas obligatoirement être donné par écrit. Selon le RGPD, le consentement est défini comme une « manifestation de volonté, libre, spécifique, éclairée et univoque » qui peut être exprimée « par une déclaration ou par un acte positif clair » [2]. L'écrit n'est donc pas la seule forme possible. Toutefois, si vous choisissez de recueillir le consentement dans le cadre d'une « déclaration écrite qui concerne également d'autres questions », la demande de consentement doit être « présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement explicite ; consentement libre ; consentement spécifique ; consentement informé ; consentement par écrit

Temps : recherche 35.8 s · génération 1.0 s (2425 tokens lus, 335 écrits, 506.4 tokens/s) · contrôle de pertinence 1.4 s · reformulation 0.8 s · attente des limites de l'API 35 s (non comptée)

## q23 — Quelles utilisations de l'intelligence artificielle sont interdites en Europe ?

Article attendu : AI Act art. 5, paragraphe 1 — passage [1].

### Réponse du copilote

> L’AI Act interdit plusieurs pratiques spécifiques en matière d’intelligence artificielle, notamment l’utilisation de techniques subliminales ou manipulatrices visant à altérer le comportement d’une personne de manière à causer un préjudice important [1]. Il est également interdit d’exploiter les vulnérabilités liées à l’âge, au handicap ou à la situation sociale ou économique d’une personne pour altérer son comportement et lui causer un préjudice [1]. La génération ou la manipulation de contenus réalistes représentant des parties intimes ou des activités sexuellement explicites sans le consentement libre, spécifique, éclairé, univoque et explicite de la personne concernée est aussi prohibée [1]. L’utilisation de systèmes d’IA pour l’évaluation ou la classification de personnes (social scoring) est interdite lorsque cela conduit à un traitement préjudiciable ou disproportionné [1]. Enfin, l’inférence des émotions d’une personne sur le lieu de travail ou dans les établissements d’enseignement est interdite, « sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité » [2]. L’identification biométrique à distance en temps réel dans des espaces publics à des fins répressives est également interdite, « sauf si et dans la mesure où cette utilisation est strictement nécessaire » pour des objectifs précis comme la recherche de victimes d’enlèvement ou la prévention de menaces terroristes [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « a) la mise sur le marché, la mise en service ou l’utilisation d’un système d’IA qui a recours à des techniques subliminales, au-dessous du seuil de conscience d’une personne, ou à des techniques délibérément manipulatrices ou trompeuses, avec pour objectif ou effet d’altérer substantiellement le comportement d’une personne ou d’un groupe de personnes en portant considérablement atteinte à leur capacité à prendre une décision éclairée, amenant ainsi la personne à prendre une décision qu’elle n’aurait pas prise autrement, d’une manière qui cause ou est raisonnablement susceptible de causer un préjudice important à cette personne, à une autre personne ou à un groupe de personnes; »
  [1] « b) la mise sur le marché, la mise en service ou l’utilisation d’un système d’IA qui exploite les éventuelles vulnérabilités dues à l’âge, au handicap ou à la situation sociale ou économique spécifique d’une personne physique ou d’un groupe de personnes donné avec pour objectif ou effet d’altérer substantiellement le comportement de cette personne ou d’un membre de ce groupe d’une manière qui cause ou est raisonnablement susceptible de causer un préjudice important à cette personne ou à un tiers; »
  [1] « b bis) la mise sur le marché, la mise en service ou l'utilisation d'un système d'IA qui génère ou manipule des images, des vidéos, des contenus audio ou tout autre matériel similaire réalistes représentant les parties intimes d'une personne identifiable, ou une personne identifiable se livrant à des activités sexuellement explicites, sans le consentement libre, spécifique, éclairé, univoque et explicite de cette personne pour cette production ou manipulation; »
  [1] « c) la mise sur le marché, la mise en service ou l’utilisation de systèmes d’IA pour l’évaluation ou la classification de personnes physiques ou de groupes de personnes au cours d’une période donnée en fonction de leur comportement social ou de caractéristiques personnelles ou de personnalité connues, déduites ou prédites, la note sociale conduisant à l’une ou l’autre des situations suivantes, ou aux deux: »
  [2] « f) la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité; »
  [2] « h) l’utilisation de systèmes d’identification biométrique à distance en temps réel dans des espaces accessibles au public à des fins répressives, sauf si et dans la mesure où cette utilisation est strictement nécessaire eu égard à l’un des objectifs suivants: »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points a) à e) : Pratiques interdites en matière d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
  [2] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points f) à h) : Pratiques interdites en matière d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, article 1 : Objet
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_1
  [4] AI Act — règlement (UE) 2024/1689, article 6, paragraphe 5 : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
  [5] AI Act — règlement (UE) 2024/1689, article 6, paragraphe 1 : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « a) la mise sur le marché, la mise en service ou l’utilisation d’un système d’IA qui a recours à des techniques subliminales, au-dessous du seuil de conscience d’une personne, ou à des techniques délibérément manipulatrices ou trompeuses, avec pour objectif ou effet d’altérer substantiellement le comportement d’une personne ou d’un groupe de personnes en portant considérablement atteinte à leur capacité à prendre une décision éclairée, amenant ainsi la personne à prendre une décision qu’elle n’aurait pas prise autrement, d’une manière qui cause ou est raisonnablement susceptible de causer un préjudice important à cette personne, à une autre personne ou à un groupe de personnes; »
- [1] « b) la mise sur le marché, la mise en service ou l’utilisation d’un système d’IA qui exploite les éventuelles vulnérabilités dues à l’âge, au handicap ou à la situation sociale ou économique spécifique d’une personne physique ou d’un groupe de personnes donné avec pour objectif ou effet d’altérer substantiellement le comportement de cette personne ou d’un membre de ce groupe d’une manière qui cause ou est raisonnablement susceptible de causer un préjudice important à cette personne ou à un tiers; »
- [1] « b bis) la mise sur le marché, la mise en service ou l'utilisation d'un système d'IA qui génère ou manipule des images, des vidéos, des contenus audio ou tout autre matériel similaire réalistes représentant les parties intimes d'une personne identifiable, ou une personne identifiable se livrant à des activités sexuellement explicites, sans le consentement libre, spécifique, éclairé, univoque et explicite de cette personne pour cette production ou manipulation; »
- [1] « c) la mise sur le marché, la mise en service ou l’utilisation de systèmes d’IA pour l’évaluation ou la classification de personnes physiques ou de groupes de personnes au cours d’une période donnée en fonction de leur comportement social ou de caractéristiques personnelles ou de personnalité connues, déduites ou prédites, la note sociale conduisant à l’une ou l’autre des situations suivantes, ou aux deux: »
- [2] « f) la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité; »
- [2] « h) l’utilisation de systèmes d’identification biométrique à distance en temps réel dans des espaces accessibles au public à des fins répressives, sauf si et dans la mesure où cette utilisation est strictement nécessaire eu égard à l’un des objectifs suivants: »

RÉPONSE :
L’AI Act interdit plusieurs pratiques spécifiques en matière d’intelligence artificielle, notamment l’utilisation de techniques subliminales ou manipulatrices visant à altérer le comportement d’une personne de manière à causer un préjudice important [1]. Il est également interdit d’exploiter les vulnérabilités liées à l’âge, au handicap ou à la situation sociale ou économique d’une personne pour altérer son comportement et lui causer un préjudice [1]. La génération ou la manipulation de contenus réalistes représentant des parties intimes ou des activités sexuellement explicites sans le consentement libre, spécifique, éclairé, univoque et explicite de la personne concernée est aussi prohibée [1]. L’utilisation de systèmes d’IA pour l’évaluation ou la classification de personnes (social scoring) est interdite lorsque cela conduit à un traitement préjudiciable ou disproportionné [1]. Enfin, l’inférence des émotions d’une personne sur le lieu de travail ou dans les établissements d’enseignement est interdite, « sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité » [2]. L’identification biométrique à distance en temps réel dans des espaces publics à des fins répressives est également interdite, « sauf si et dans la mesure où cette utilisation est strictement nécessaire » pour des objectifs précis comme la recherche de victimes d’enlèvement ou la prévention de menaces terroristes [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : systèmes de scoring social ; manipulation subliminale ; exploitation de vulnérabilités ; reconnaissance faciale en temps réel

Temps : recherche 42.5 s · génération 2.5 s (3334 tokens lus, 948 écrits, 467.0 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 31 s (non comptée)

## q24 — Ai-je le droit d'utiliser une IA qui analyse les émotions de mes salariés ?

Article attendu : AI Act art. 5, paragraphe 1_f h — absent des passages donnés au modèle.

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question sur l'autorisation générale d'utilisation, mais ils précisent que la reconnaissance des émotions est classée comme un système d'IA à haut risque [3]. En tant qu'employeur et déployeur, vous avez l'obligation d'informer les représentants des travailleurs et les travailleurs concernés avant de mettre en service ce système sur le lieu de travail [1]. Vous devez également informer les personnes exposées du fonctionnement du système et traiter les données à caractère personnel conformément au RGPD [5]. Enfin, vous devez prendre des mesures techniques et organisationnelles appropriées pour garantir que l'utilisation est conforme aux notices d'utilisation [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « c) systèmes d'IA destinés à être utilisés pour la reconnaissance des émotions. »
  [1] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »
  [5] « Les déployeurs d’un système de reconnaissance des émotions ou d’un système de catégorisation biométrique informent les personnes physiques qui y sont exposées du fonctionnement du système et traitent les données à caractère personnel conformément au règlement (UE) 2016/679, au règlement (UE) 2018/1725 et à la directive (UE) 2016/680, selon le cas. »
  [5] « Cette obligation ne s’applique pas aux systèmes d’IA utilisés pour la catégorisation biométrique et la reconnaissance des émotions dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales ou d’enquêtes en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers et conformément au droit de l’Union. »
  [2] « Les déployeurs de systèmes d’IA à haut risque prennent des mesures techniques et organisationnelles appropriées afin de garantir qu’ils utilisent ces systèmes conformément aux notices d’utilisation accompagnant les systèmes, conformément aux paragraphes 3 et 6. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 7 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [2] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 1 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [3] AI Act — règlement (UE) 2024/1689, annexe III, point 1 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [5] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 3 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
Passages consultés mais non cités :
  [4] AI Act — règlement (UE) 2024/1689, article 86 : Droit à l’explication des décisions individuelles
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_86

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « c) systèmes d'IA destinés à être utilisés pour la reconnaissance des émotions. »
- [1] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »
- [5] « Les déployeurs d’un système de reconnaissance des émotions ou d’un système de catégorisation biométrique informent les personnes physiques qui y sont exposées du fonctionnement du système et traitent les données à caractère personnel conformément au règlement (UE) 2016/679, au règlement (UE) 2018/1725 et à la directive (UE) 2016/680, selon le cas. »
- [5] « Cette obligation ne s’applique pas aux systèmes d’IA utilisés pour la catégorisation biométrique et la reconnaissance des émotions dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales ou d’enquêtes en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers et conformément au droit de l’Union. »
- [2] « Les déployeurs de systèmes d’IA à haut risque prennent des mesures techniques et organisationnelles appropriées afin de garantir qu’ils utilisent ces systèmes conformément aux notices d’utilisation accompagnant les systèmes, conformément aux paragraphes 3 et 6. »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question sur l'autorisation générale d'utilisation, mais ils précisent que la reconnaissance des émotions est classée comme un système d'IA à haut risque [3]. En tant qu'employeur et déployeur, vous avez l'obligation d'informer les représentants des travailleurs et les travailleurs concernés avant de mettre en service ce système sur le lieu de travail [1]. Vous devez également informer les personnes exposées du fonctionnement du système et traiter les données à caractère personnel conformément au RGPD [5]. Enfin, vous devez prendre des mesures techniques et organisationnelles appropriées pour garantir que l'utilisation est conforme aux notices d'utilisation [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : analyse des émotions ; système d'IA à haut risque ; employeur ; travailleur ; évaluation d'impact

Temps : recherche 36.8 s · génération 1.3 s (2161 tokens lus, 494 écrits, 494.7 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 32 s (non comptée)

## q25 — Mon logiciel est-il un « système d'IA » au sens de la loi européenne ?

Article attendu : AI Act art. 3, définition 1 — passage [1].

### Réponse du copilote

> Pour déterminer si votre logiciel est un « système d'IA », il doit correspondre à la définition suivante : il s'agit d'un « système automatisé qui est conçu pour fonctionner à différents niveaux d’autonomie et peut faire preuve d’une capacité d’adaptation après son déploiement » [1]. De plus, ce système doit, « pour des objectifs explicites ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer les environnements physiques ou virtuels » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « «système d’IA», un système automatisé qui est conçu pour fonctionner à différents niveaux d’autonomie et peut faire preuve d’une capacité d’adaptation après son déploiement, et qui, pour des objectifs explicites ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer les environnements physiques ou virtuels; »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 3, définition 1 : Définitions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, annexe III, point 8 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [3] AI Act — règlement (UE) 2024/1689, article 6, paragraphe 1 : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
  [4] AI Act — règlement (UE) 2024/1689, article 6, paragraphe 3 : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
  [5] AI Act — règlement (UE) 2024/1689, annexe III, point 1 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « «système d’IA», un système automatisé qui est conçu pour fonctionner à différents niveaux d’autonomie et peut faire preuve d’une capacité d’adaptation après son déploiement, et qui, pour des objectifs explicites ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer les environnements physiques ou virtuels; »

RÉPONSE :
Pour déterminer si votre logiciel est un « système d'IA », il doit correspondre à la définition suivante : il s'agit d'un « système automatisé qui est conçu pour fonctionner à différents niveaux d’autonomie et peut faire preuve d’une capacité d’adaptation après son déploiement » [1]. De plus, ce système doit, « pour des objectifs explicites ou implicites, déduit, à partir des entrées qu’il reçoit, la manière de générer des sorties telles que des prédictions, du contenu, des recommandations ou des décisions qui peuvent influencer les environnements physiques ou virtuels » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : système d'IA ; système d'intelligence artificielle ; système autonome ; système d'IA à haut risque

Temps : recherche 37.6 s · génération 1.3 s (2194 tokens lus, 241 écrits, 235.8 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 14 s (non comptée)

## q26 — Dois-je indiquer qu'une image publiée sur notre site a été créée par une IA ?

Article attendu : AI Act art. 50, paragraphe 4 — passage [1].

### Réponse du copilote

> Oui, vous devez indiquer que l'image a été créée par une IA si elle constitue un « hypertrucage », c'est-à-dire si elle présente une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et peut être perçue à tort comme authentique [4]. En tant que déployeur du système d'IA, vous avez l'obligation d'indiquer que les contenus ont été générés ou manipulés par une IA [1]. Cette obligation ne s'applique pas « lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière » [1]. Si l'image fait partie d'une œuvre manifestement artistique, créative, satirique, fictive ou analogue, l'obligation se limite à la divulgation de l'existence de ces contenus d'une manière appropriée qui n'entrave pas l'affichage ou la jouissance de l'œuvre [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
  [1] « Cette obligation ne s’applique pas lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière. »
  [1] « Lorsque le contenu fait partie d’une œuvre ou d’un programme manifestement artistique, créatif, satirique, fictif ou analogue, les obligations de transparence énoncées au présent paragraphe se limitent à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre. »
  [4] « «hypertrucage», une image ou un contenu audio ou vidéo généré ou manipulé par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques; »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 4 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [4] AI Act — règlement (UE) 2024/1689, article 3, définition 60 : Définitions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [3] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 2 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [5] AI Act — règlement (UE) 2024/1689, annexe XII : Informations relatives à la transparence visées à l'article 53, paragraphe 1, point b) – documentation technique pour les fournisseurs de modèles d'IA à usage général aux fournisseurs en aval qui intègrent le modèle dans leur système d'IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_XII

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
- [1] « Cette obligation ne s’applique pas lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière. »
- [1] « Lorsque le contenu fait partie d’une œuvre ou d’un programme manifestement artistique, créatif, satirique, fictif ou analogue, les obligations de transparence énoncées au présent paragraphe se limitent à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre. »
- [4] « «hypertrucage», une image ou un contenu audio ou vidéo généré ou manipulé par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques; »

RÉPONSE :
Oui, vous devez indiquer que l'image a été créée par une IA si elle constitue un « hypertrucage », c'est-à-dire si elle présente une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et peut être perçue à tort comme authentique [4]. En tant que déployeur du système d'IA, vous avez l'obligation d'indiquer que les contenus ont été générés ou manipulés par une IA [1]. Cette obligation ne s'applique pas « lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière » [1]. Si l'image fait partie d'une œuvre manifestement artistique, créative, satirique, fictive ou analogue, l'obligation se limite à la divulgation de l'existence de ces contenus d'une manière appropriée qui n'entrave pas l'affichage ou la jouissance de l'œuvre [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : contenu généré par une machine ; transparence ; information du public ; obligation de transparence ; contenu synthétique ; étiquetage

Temps : recherche 35.3 s · génération 3.9 s (2589 tokens lus, 498 écrits, 143.7 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 20 s (non comptée)

## q27 — Quelles amendes prévoit le règlement européen sur l'intelligence artificielle ?

Article attendu : AI Act art. 99, paragraphe 4 ou AI Act art. 99, paragraphe 6 — absent des passages donnés au modèle.

### Réponse du copilote

> Le règlement européen sur l'intelligence artificielle prévoit plusieurs catégories d'amendes selon l'acteur concerné et la nature de l'infraction. Pour les opérateurs en général, les États membres déterminent le régime des sanctions, qui peuvent inclure des amendes administratives [1]. En cas de non-respect des pratiques interdites visées à l'article 5, l'amende peut atteindre 35 000 000 EUR ou 7 % du chiffre d'affaires annuel mondial total de l'entreprise, le montant le plus élevé étant retenu [3]. Pour les institutions, organes et organismes de l'Union, le non-respect de ces mêmes interdictions est sanctionné par une amende pouvant aller jusqu'à 1 500 000 EUR [2], tandis que la non-conformité avec d'autres obligations du règlement est punie par une amende pouvant aller jusqu'à 750 000 EUR [2]. Les fournisseurs de modèles d'IA à usage général peuvent se voir infliger par la Commission des amendes n'excédant pas 3 % de leur chiffre d'affaires annuel mondial total ou 15 000 000 EUR, le montant le plus élevé étant retenu [4]. Enfin, la fourniture d'informations inexactes, incomplètes ou trompeuses au Bureau de l'IA fait l'objet d'une amende administrative visée à l'article 99, paragraphe 5 [5].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « les États membres déterminent le régime des sanctions et autres mesures d'exécution, qui peuvent également comprendre des amendes administratives, des avertissements et des mesures non monétaires, applicables à toute violation du présent règlement commise par des opérateurs »
  [3] « Le non-respect de l'interdiction des pratiques en matière d'IA visées à l'article 5 fait l'objet d'amendes administratives pouvant aller jusqu'à 35 000 000 EUR ou, si l'auteur de l'infraction est une entreprise, jusqu'à 7 % de son chiffre d'affaires annuel mondial total réalisé au cours de l'exercice précédent, le montant le plus élevé étant retenu. »
  [2] « Le non-respect de l'interdiction des pratiques en matière d'IA visées à l'article 5 fait l'objet d'une amende administrative pouvant aller jusqu'à 1 500 000 EUR. »
  [2] « La non-conformité du système d'IA avec les exigences ou obligations au titre du présent règlement, autres que celles énoncées à l'article 5, fait l'objet d'une amende administrative pouvant aller jusqu'à 750 000 EUR. »
  [4] « La Commission peut infliger aux fournisseurs de modèles d'IA à usage général des amendes n'excédant pas 3 % de leur chiffre d'affaires annuel mondial total réalisé au cours de l'exercice précédent, ou 15 000 000 EUR, le montant le plus élevé étant retenu »
  [5] « La fourniture d'informations inexactes, incomplètes ou trompeuses au Bureau de l'IA en réponse à une demande fait l'objet d'une amende administrative visée à l'article 99, paragraphe 5. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 1 : Sanctions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [2] AI Act — règlement (UE) 2024/1689, article 100 : Amendes administratives imposées aux institutions, organes et organismes de l’Union (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_100
  [3] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 3 : Sanctions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [4] AI Act — règlement (UE) 2024/1689, article 101 : Amendes applicables aux fournisseurs de modèles d’IA à usage général (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_101
  [5] AI Act — règlement (UE) 2024/1689, article 75 quater, point c : Non-conformité, amendes et astreintes (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_75c

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « les États membres déterminent le régime des sanctions et autres mesures d'exécution, qui peuvent également comprendre des amendes administratives, des avertissements et des mesures non monétaires, applicables à toute violation du présent règlement commise par des opérateurs »
- [3] « Le non-respect de l'interdiction des pratiques en matière d'IA visées à l'article 5 fait l'objet d'amendes administratives pouvant aller jusqu'à 35 000 000 EUR ou, si l'auteur de l'infraction est une entreprise, jusqu'à 7 % de son chiffre d'affaires annuel mondial total réalisé au cours de l'exercice précédent, le montant le plus élevé étant retenu. »
- [2] « Le non-respect de l'interdiction des pratiques en matière d'IA visées à l'article 5 fait l'objet d'une amende administrative pouvant aller jusqu'à 1 500 000 EUR. »
- [2] « La non-conformité du système d'IA avec les exigences ou obligations au titre du présent règlement, autres que celles énoncées à l'article 5, fait l'objet d'une amende administrative pouvant aller jusqu'à 750 000 EUR. »
- [4] « La Commission peut infliger aux fournisseurs de modèles d'IA à usage général des amendes n'excédant pas 3 % de leur chiffre d'affaires annuel mondial total réalisé au cours de l'exercice précédent, ou 15 000 000 EUR, le montant le plus élevé étant retenu »
- [5] « La fourniture d'informations inexactes, incomplètes ou trompeuses au Bureau de l'IA en réponse à une demande fait l'objet d'une amende administrative visée à l'article 99, paragraphe 5. »

RÉPONSE :
Le règlement européen sur l'intelligence artificielle prévoit plusieurs catégories d'amendes selon l'acteur concerné et la nature de l'infraction. Pour les opérateurs en général, les États membres déterminent le régime des sanctions, qui peuvent inclure des amendes administratives [1]. En cas de non-respect des pratiques interdites visées à l'article 5, l'amende peut atteindre 35 000 000 EUR ou 7 % du chiffre d'affaires annuel mondial total de l'entreprise, le montant le plus élevé étant retenu [3]. Pour les institutions, organes et organismes de l'Union, le non-respect de ces mêmes interdictions est sanctionné par une amende pouvant aller jusqu'à 1 500 000 EUR [2], tandis que la non-conformité avec d'autres obligations du règlement est punie par une amende pouvant aller jusqu'à 750 000 EUR [2]. Les fournisseurs de modèles d'IA à usage général peuvent se voir infliger par la Commission des amendes n'excédant pas 3 % de leur chiffre d'affaires annuel mondial total ou 15 000 000 EUR, le montant le plus élevé étant retenu [4]. Enfin, la fourniture d'informations inexactes, incomplètes ou trompeuses au Bureau de l'IA fait l'objet d'une amende administrative visée à l'article 99, paragraphe 5 [5].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : sanctions administratives ; amendes administratives ; violation

Temps : recherche 44.8 s · génération 2.7 s (3087 tokens lus, 747 écrits, 490.3 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 47 s (non comptée)

## h03 — Comment déclarer la création d'une association en préfecture ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 7 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [2] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30
  [3] RGPD — règlement (UE) 2016/679, article 60, paragraphe 9 : Coopération entre l'autorité de contrôle chef de file et les autres autorités de contrôle concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_60
  [4] RGPD — règlement (UE) 2016/679, article 60, paragraphe 1 : Coopération entre l'autorité de contrôle chef de file et les autres autorités de contrôle concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_60
  [5] RGPD — règlement (UE) 2016/679, article 60, paragraphe 10 : Coopération entre l'autorité de contrôle chef de file et les autres autorités de contrôle concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_60

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : déclaration de création ; préfecture ; registre national des associations

Temps : recherche 132.4 s · génération 0.7 s (2574 tokens lus, 25 écrits, 144.2 tokens/s) · reformulation 0.4 s

## h04 — Quel est le montant du SMIC cette année ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 4 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [2] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 1 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [3] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 5 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [4] RGPD — règlement (UE) 2016/679, article 83, paragraphe 4 : Conditions générales pour imposer des amendes administratives
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83
  [5] RGPD — règlement (UE) 2016/679, article 83, paragraphe 1 : Conditions générales pour imposer des amendes administratives
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_83

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Temps : recherche 117.5 s · génération 0.6 s (2156 tokens lus, 25 écrits, 195.0 tokens/s) · reformulation 0.2 s

## h05 — Comment rédiger les statuts d'une association ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 7 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [2] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [3] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 80 : Représentation des personnes concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_80
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 16 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : statuts ; objet social ; siège social ; organe de direction ; organe de contrôle ; dissolution

Temps : recherche 39.3 s · génération 0.5 s (2308 tokens lus, 25 écrits, 203.3 tokens/s) · reformulation 0.2 s

## q28 — Un adhérent nous signale que son adresse et sa date de naissance sont fausses dans notre fichier : devons-nous les corriger, et dans quel délai ?

Article attendu : RGPD art. 16 — passage [1].

### Réponse du copilote

> Oui, vous devez corriger ces données, car l'adhérent a le droit d'obtenir « la rectification des données à caractère personnel la concernant qui sont inexactes » [1]. Vous devez fournir les informations sur les mesures prises « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande » [3]. Si nécessaire, « ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes » [3], mais vous devez alors « informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande » [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit d'obtenir du responsable du traitement, dans les meilleurs délais, la rectification des données à caractère personnel la concernant qui sont inexactes. »
  [3] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
  [3] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
  [3] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 16 : Droit de rectification (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_16
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [4] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [5] RGPD — règlement (UE) 2016/679, article 12, paragraphe 4 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la … ».
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [4] « Le responsable du traitement prend des mesures appropriées pour fournir toute information visée aux articles 13 et 14 ainsi que pour procéder à toute communication au titre des articles 15 à 22 et de l'article 34 en ce qui concerne le traitement à la personne concernée d'une façon concise, transparente, compréhensible et aisément accessible, en des termes clairs et simples, en particulier pour toute information destinée spécifiquement à un enfant. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement, dans les meilleurs délais, la rectification des données à caractère personnel la concernant qui sont inexactes. »
- [3] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
- [3] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
- [3] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »
- [4] « Le responsable du traitement prend des mesures appropriées pour fournir toute information visée aux articles 13 et 14 ainsi que pour procéder à toute communication au titre des articles 15 à 22 et de l'article 34 en ce qui concerne le traitement à la personne concernée d'une façon concise, transparente, compréhensible et aisément accessible, en des termes clairs et simples, en particulier pour toute information destinée spécifiquement à un enfant. »

RÉPONSE :
Oui, vous devez corriger l'adresse et la date de naissance de l'adhérent, car la personne concernée a le droit d'obtenir la rectification des données inexactes « dans les meilleurs délais » [1]. Vous devez fournir les informations sur les mesures prises à la suite de cette demande « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande » [3]. Si la situation le nécessite, ce délai « peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes » [3]. Dans ce cas, vous devez informer la personne concernée de cette prolongation et des motifs du report « dans un délai d'un mois à compter de la réception de la demande » [3]. La communication doit être faite « d'une façon concise, transparente, compréhensible et aisément accessible, en des termes clairs et simples » [4].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement, dans les meilleurs délais, la rectification des données à caractère personnel la concernant qui sont inexactes. »
- [3] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
- [3] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
- [3] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

RÉPONSE :
Oui, vous devez corriger ces données, car l'adhérent a le droit d'obtenir « la rectification des données à caractère personnel la concernant qui sont inexactes » [1]. Vous devez fournir les informations sur les mesures prises « dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande » [3]. Si nécessaire, « ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes » [3], mais vous devez alors « informer la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande » [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit à la rectification ; données inexactes ; données à caractère personnel ; responsable du traitement ; demande de rectification ; délai d'un mois

Temps : recherche 39.8 s · génération 1.4 s (2389 tokens lus, 495 écrits, 470.6 tokens/s) · contrôle de pertinence 1.4 s · reformulation 0.5 s · attente des limites de l'API 28 s (non comptée)

## q29 — Une cliente conteste l'exactitude des informations que nous avons sur elle : pouvons-nous continuer à les utiliser pendant que nous vérifions ?

Article attendu : RGPD art. 18 — passage [1].

### Réponse du copilote

> Non, vous ne pouvez pas continuer à utiliser librement ces données pendant la vérification, car la cliente a le droit d'obtenir la limitation du traitement lorsque « l'exactitude des données à caractère personnel est contestée par la personne concernée, pendant une durée permettant au responsable du traitement de vérifier l'exactitude des données à caractère personnel » [1]. Une fois cette limitation appliquée, les données « ne peuvent, à l'exception de la conservation, être traitées qu'avec le consentement de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice, ou pour la protection des droits d'une autre personne physique ou morale, ou encore pour des motifs importants d'intérêt public de l'Union ou d'un État membre » [1]. De plus, vous devez informer la cliente « avant que la limitation du traitement ne soit levée » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « a) l'exactitude des données à caractère personnel est contestée par la personne concernée, pendant une durée permettant au responsable du traitement de vérifier l'exactitude des données à caractère personnel; »
  [1] « 2. Lorsque le traitement a été limité en vertu du paragraphe 1, ces données à caractère personnel ne peuvent, à l'exception de la conservation, être traitées qu'avec le consentement de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice, ou pour la protection des droits d'une autre personne physique ou morale, ou encore pour des motifs importants d'intérêt public de l'Union ou d'un État membre. »
  [1] « 3. Une personne concernée qui a obtenu la limitation du traitement en vertu du paragraphe 1 est informée par le responsable du traitement avant que la limitation du traitement ne soit levée. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 16 : Droit de rectification
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_16
  [3] RGPD — règlement (UE) 2016/679, article 21 : Droit d'opposition
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_21
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
Attention : La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, vous ne pouvez pas continuer à utiliser librement ces données pendant la vérification, car la cliente a le droit … ». Vérifiez ce point.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « a) l'exactitude des données à caractère personnel est contestée par la personne concernée, pendant une durée permettant au responsable du traitement de vérifier l'exactitude des données à caractère personnel; »
- [1] « 2. Lorsque le traitement a été limité en vertu du paragraphe 1, ces données à caractère personnel ne peuvent, à l'exception de la conservation, être traitées qu'avec le consentement de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice, ou pour la protection des droits d'une autre personne physique ou morale, ou encore pour des motifs importants d'intérêt public de l'Union ou d'un État membre. »
- [1] « 3. Une personne concernée qui a obtenu la limitation du traitement en vertu du paragraphe 1 est informée par le responsable du traitement avant que la limitation du traitement ne soit levée. »

RÉPONSE :
Non, vous ne pouvez pas continuer à utiliser librement ces données pendant la vérification, car la cliente a le droit d'obtenir la limitation du traitement lorsque « l'exactitude des données à caractère personnel est contestée par la personne concernée, pendant une durée permettant au responsable du traitement de vérifier l'exactitude des données à caractère personnel » [1]. Une fois cette limitation appliquée, les données « ne peuvent, à l'exception de la conservation, être traitées qu'avec le consentement de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice, ou pour la protection des droits d'une autre personne physique ou morale, ou encore pour des motifs importants d'intérêt public de l'Union ou d'un État membre » [1]. De plus, vous devez informer la cliente « avant que la limitation du traitement ne soit levée » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit de rectification ; données inexactes ; traitement des données ; vérification de l'exactitude ; suspension du traitement

Temps : recherche 37.1 s · génération 1.0 s (3224 tokens lus, 401 écrits, 709.9 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 23 s (non comptée)

## q30 — Pouvons-nous refuser automatiquement une demande d'inscription à notre service à partir d'un score calculé par un logiciel, sans qu'une personne ne vérifie ?

Article attendu : RGPD art. 22 — passage [1].

### Réponse du copilote

> En principe, vous ne pouvez pas refuser automatiquement une demande d'inscription si cette décision est fondée exclusivement sur un traitement automatisé (comme un score) et produit des effets juridiques ou affecte significativement la personne, car celle-ci a le droit de ne pas faire l'objet d'une telle décision [1].
> Cependant, cette interdiction ne s'applique pas si la décision est « nécessaire à la conclusion ou à l'exécution d'un contrat entre la personne concernée et un responsable du traitement » ou si elle est « fondée sur le consentement explicite de la personne concernée » [1].
> Dans ces cas d'exception, vous devez impérativement mettre en œuvre des mesures appropriées, qui incluent au moins le droit pour la personne concernée « d'obtenir une intervention humaine de la part du responsable du traitement, d'exprimer son point de vue et de contester la décision » [1].
> Le calcul d'un score pour évaluer des aspects personnels relève de la définition du « profilage » [2].
> Par ailleurs, si ce type de traitement est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, vous devez effectuer une analyse d'impact relative à la protection des données avant le traitement [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit de ne pas faire l'objet d'une décision fondée exclusivement sur un traitement automatisé, y compris le profilage, produisant des effets juridiques la concernant ou l'affectant de manière significative de façon similaire. »
  [1] « Le paragraphe 1 ne s'applique pas lorsque la décision: a) est nécessaire à la conclusion ou à l'exécution d'un contrat entre la personne concernée et un responsable du traitement; »
  [1] « Dans les cas visés au paragraphe 2, points a) et c), le responsable du traitement met en œuvre des mesures appropriées pour la sauvegarde des droits et libertés et des intérêts légitimes de la personne concernée, au moins du droit de la personne concernée d'obtenir une intervention humaine de la part du responsable du traitement, d'exprimer son point de vue et de contester la décision. »
  [2] « «profilage», toute forme de traitement automatisé de données à caractère personnel consistant à utiliser ces données à caractère personnel pour évaluer certains aspects personnels relatifs à une personne physique, notamment pour analyser ou prédire des éléments concernant le rendement au travail, la situation économique, la santé, les préférences personnelles, les intérêts, la fiabilité, le comportement, la localisation ou les déplacements de cette personne physique; »
  [4] « Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, et compte tenu de la nature, de la portée, du contexte et des finalités du traitement, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations de traitement envisagées sur la protection des données à caractère personnel. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 22 : Décision individuelle automatisée, y compris le profilage (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_22
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 4 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [4] RGPD — règlement (UE) 2016/679, article 35, paragraphe 1 : Analyse d'impact relative à la protection des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 35, paragraphe 3 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [5] AI Act — règlement (UE) 2024/1689, article 86 : Droit à l’explication des décisions individuelles
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_86
Attention : 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([1]) : ignoré(s).
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « fondée sur le consentement explicite de la personne concernée ».

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit de ne pas faire l'objet d'une décision fondée exclusivement sur un traitement automatisé, y compris le profilage, produisant des effets juridiques la concernant ou l'affectant de manière significative de façon similaire. »
- [1] « Le paragraphe 1 ne s'applique pas lorsque la décision: a) est nécessaire à la conclusion ou à l'exécution d'un contrat entre la personne concernée et un responsable du traitement; »
- [1] « Le paragraphe 1 ne s'applique pas lorsque la décision: c) est fondée sur le consentement explicite de la personne concernée. »
- [1] « Dans les cas visés au paragraphe 2, points a) et c), le responsable du traitement met en œuvre des mesures appropriées pour la sauvegarde des droits et libertés et des intérêts légitimes de la personne concernée, au moins du droit de la personne concernée d'obtenir une intervention humaine de la part du responsable du traitement, d'exprimer son point de vue et de contester la décision. »
- [2] « «profilage», toute forme de traitement automatisé de données à caractère personnel consistant à utiliser ces données à caractère personnel pour évaluer certains aspects personnels relatifs à une personne physique, notamment pour analyser ou prédire des éléments concernant le rendement au travail, la situation économique, la santé, les préférences personnelles, les intérêts, la fiabilité, le comportement, la localisation ou les déplacements de cette personne physique; »
- [4] « Lorsqu'un type de traitement, en particulier par le recours à de nouvelles technologies, et compte tenu de la nature, de la portée, du contexte et des finalités du traitement, est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, le responsable du traitement effectue, avant le traitement, une analyse de l'impact des opérations de traitement envisagées sur la protection des données à caractère personnel. »

RÉPONSE :
En principe, vous ne pouvez pas refuser automatiquement une demande d'inscription si cette décision est fondée exclusivement sur un traitement automatisé (comme un score) et produit des effets juridiques ou affecte significativement la personne, car celle-ci a le droit de ne pas faire l'objet d'une telle décision [1].
Cependant, cette interdiction ne s'applique pas si la décision est « nécessaire à la conclusion ou à l'exécution d'un contrat entre la personne concernée et un responsable du traitement » ou si elle est « fondée sur le consentement explicite de la personne concernée » [1].
Dans ces cas d'exception, vous devez impérativement mettre en œuvre des mesures appropriées, qui incluent au moins le droit pour la personne concernée « d'obtenir une intervention humaine de la part du responsable du traitement, d'exprimer son point de vue et de contester la décision » [1].
Le calcul d'un score pour évaluer des aspects personnels relève de la définition du « profilage » [2].
Par ailleurs, si ce type de traitement est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes physiques, vous devez effectuer une analyse d'impact relative à la protection des données avant le traitement [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : décision fondée exclusivement sur un traitement automatisé ; profilage ; décision automatisée ; droit d'obtenir une intervention humaine ; mesures appropriées ; garanties

Temps : recherche 44.9 s · génération 2.2 s (2348 tokens lus, 700 écrits, 469.5 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 34 s (non comptée)

## q31 — Nous faisons développer une application mobile pour nos membres : quelles précautions de protection des données devons-nous prévoir dès sa conception ?

Article attendu : RGPD art. 25 — passage [1].

### Réponse du copilote

> En tant que responsable du traitement, vous devez intégrer la protection des données dès la conception de l'application mobile, conformément à l'article 25 du RGPD. Cela implique de mettre en œuvre des mesures techniques et organisationnelles appropriées, telles que la pseudonymisation, pour garantir la minimisation des données et protéger les droits des personnes concernées [1]. Vous devez également vous assurer que, par défaut, seules les données strictement nécessaires à chaque finalité spécifique sont traitées, ce qui concerne la quantité de données collectées, leur durée de conservation et leur accessibilité [1]. En particulier, les données ne doivent pas être accessibles à un nombre indéterminé de personnes sans l'intervention de la personne concernée [1]. Par ailleurs, l'article 32 du RGPD impose au responsable du traitement et au sous-traitant de garantir un niveau de sécurité adapté au risque, notamment par la pseudonymisation et le chiffrement des données, ainsi que par des moyens assurant la confidentialité, l'intégrité, la disponibilité et la résilience des systèmes [32].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « le responsable du traitement met en œuvre, tant au moment de la détermination des moyens du traitement qu'au moment du traitement lui-même, des mesures techniques et organisationnelles appropriées, telles que la pseudonymisation, qui sont destinées à mettre en œuvre les principes relatifs à la protection des données, par exemple la minimisation des données, de façon effective et à assortir le traitement des garanties nécessaires afin de répondre aux exigences du présent règlement et de protéger les droits de la personne concernée. »
  [1] « Le responsable du traitement met en œuvre les mesures techniques et organisationnelles appropriées pour garantir que, par défaut, seules les données à caractère personnel qui sont nécessaires au regard de chaque finalité spécifique du traitement sont traitées. »
  [1] « Cela s'applique à la quantité de données à caractère personnel collectées, à l'étendue de leur traitement, à leur durée de conservation et à leur accessibilité. »
  [1] « En particulier, ces mesures garantissent que, par défaut, les données à caractère personnel ne sont pas rendues accessibles à un nombre indéterminé de personnes physiques sans l'intervention de la personne physique concernée. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 25 : Protection des données dès la conception et protection des données par défaut (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_25
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 45, paragraphe 2 : Transferts fondés sur une décision d'adéquation
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45
  [3] RGPD — règlement (UE) 2016/679, article 45, paragraphe 1 : Transferts fondés sur une décision d'adéquation
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45
  [4] RGPD — règlement (UE) 2016/679, article 35, paragraphe 7 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [5] RGPD — règlement (UE) 2016/679, article 32 : Sécurité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_32
Attention : 2 extrait(s) introuvable(s) mot pour mot dans le passage cité ([32], [32]) : ignoré(s).
Attention : Citation vers un passage inexistant : [32] (seuls les passages [1] à [5] ont été fournis).

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « le responsable du traitement met en œuvre, tant au moment de la détermination des moyens du traitement qu'au moment du traitement lui-même, des mesures techniques et organisationnelles appropriées, telles que la pseudonymisation, qui sont destinées à mettre en œuvre les principes relatifs à la protection des données, par exemple la minimisation des données, de façon effective et à assortir le traitement des garanties nécessaires afin de répondre aux exigences du présent règlement et de protéger les droits de la personne concernée. »
- [1] « Le responsable du traitement met en œuvre les mesures techniques et organisationnelles appropriées pour garantir que, par défaut, seules les données à caractère personnel qui sont nécessaires au regard de chaque finalité spécifique du traitement sont traitées. »
- [1] « Cela s'applique à la quantité de données à caractère personnel collectées, à l'étendue de leur traitement, à leur durée de conservation et à leur accessibilité. »
- [1] « En particulier, ces mesures garantissent que, par défaut, les données à caractère personnel ne sont pas rendues accessibles à un nombre indéterminé de personnes physiques sans l'intervention de la personne physique concernée. »
- [32] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque, y compris entre autres, selon les besoins: a) la pseudonymisation et le chiffrement des données à caractère personnel; »
- [32] « b) des moyens permettant de garantir la confidentialité, l'intégrité, la disponibilité et la résilience constantes des systèmes et des services de traitement; »

RÉPONSE :
En tant que responsable du traitement, vous devez intégrer la protection des données dès la conception de l'application mobile, conformément à l'article 25 du RGPD. Cela implique de mettre en œuvre des mesures techniques et organisationnelles appropriées, telles que la pseudonymisation, pour garantir la minimisation des données et protéger les droits des personnes concernées [1]. Vous devez également vous assurer que, par défaut, seules les données strictement nécessaires à chaque finalité spécifique sont traitées, ce qui concerne la quantité de données collectées, leur durée de conservation et leur accessibilité [1]. En particulier, les données ne doivent pas être accessibles à un nombre indéterminé de personnes sans l'intervention de la personne concernée [1]. Par ailleurs, l'article 32 du RGPD impose au responsable du traitement et au sous-traitant de garantir un niveau de sécurité adapté au risque, notamment par la pseudonymisation et le chiffrement des données, ainsi que par des moyens assurant la confidentialité, l'intégrité, la disponibilité et la résilience des systèmes [32].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : protection des données dès la conception ; protection des données par défaut ; minimisation des données ; limitation de la finalité ; sécurité des données ; registre des activités de traitement

Temps : recherche 174.3 s · génération 1.6 s (2791 tokens lus, 593 écrits, 523.4 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.3 s · attente des limites de l'API 28 s (non comptée)

## q32 — Nous organisons un festival avec une autre association et nous gérons ensemble le fichier des participants : qui est responsable de ces données ?

Article attendu : RGPD art. 26 — passage [1].

### Réponse du copilote

> Vous et l'autre association êtes les « responsables conjoints du traitement » car vous déterminez conjointement les finalités et les moyens du traitement du fichier des participants [1]. Cette qualification s'applique car un responsable du traitement est défini comme l'organisme qui détermine les finalités et les moyens du traitement, seul ou conjointement avec d'autres [2]. Vous devez définir de manière transparente vos obligations respectives, notamment concernant l'exercice des droits des participants et la communication des informations, par voie d'accord entre vous, « sauf si, et dans la mesure, où leurs obligations respectives sont définies par le droit de l'Union ou par le droit de l'État membre auquel les responsables du traitement sont soumis » [1]. Cet accord doit refléter vos rôles respectifs et vos relations vis-à-vis des participants, et ses grandes lignes doivent être mises à la disposition de la personne concernée [1]. Enfin, chaque participant peut exercer ses droits à l'égard de et contre chacun des responsables du traitement, indépendamment des termes de votre accord [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Lorsque deux responsables du traitement ou plus déterminent conjointement les finalités et les moyens du traitement, ils sont les responsables conjoints du traitement. »
  [1] « Les responsables conjoints du traitement définissent de manière transparente leurs obligations respectives aux fins d'assurer le respect des exigences du présent règlement, notamment en ce qui concerne l'exercice des droits de la personne concernée, et leurs obligations respectives quant à la communication des informations visées aux articles 13 et 14, par voie d'accord entre eux, sauf si, et dans la mesure, où leurs obligations respectives sont définies par le droit de l'Union ou par le droit de l'État membre auquel les responsables du traitement sont soumis. »
  [1] « L'accord visé au paragraphe 1 reflète dûment les rôles respectifs des responsables conjoints du traitement et leurs relations vis-à-vis des personnes concernées. »
  [1] « Les grandes lignes de l'accord sont mises à la disposition de la personne concernée. »
  [1] « Indépendamment des termes de l'accord visé au paragraphe 1, la personne concernée peut exercer les droits que lui confère le présent règlement à l'égard de et contre chacun des responsables du traitement. »
  [2] « «responsable du traitement», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui, seul ou conjointement avec d'autres, détermine les finalités et les moyens du traitement; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 26 : Responsables conjoints du traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_26
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 7 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30
  [4] RGPD — règlement (UE) 2016/679, article 24 : Responsabilité du responsable du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_24
  [5] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Lorsque deux responsables du traitement ou plus déterminent conjointement les finalités et les moyens du traitement, ils sont les responsables conjoints du traitement. »
- [1] « Les responsables conjoints du traitement définissent de manière transparente leurs obligations respectives aux fins d'assurer le respect des exigences du présent règlement, notamment en ce qui concerne l'exercice des droits de la personne concernée, et leurs obligations respectives quant à la communication des informations visées aux articles 13 et 14, par voie d'accord entre eux, sauf si, et dans la mesure, où leurs obligations respectives sont définies par le droit de l'Union ou par le droit de l'État membre auquel les responsables du traitement sont soumis. »
- [1] « L'accord visé au paragraphe 1 reflète dûment les rôles respectifs des responsables conjoints du traitement et leurs relations vis-à-vis des personnes concernées. »
- [1] « Les grandes lignes de l'accord sont mises à la disposition de la personne concernée. »
- [1] « Indépendamment des termes de l'accord visé au paragraphe 1, la personne concernée peut exercer les droits que lui confère le présent règlement à l'égard de et contre chacun des responsables du traitement. »
- [2] « «responsable du traitement», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui, seul ou conjointement avec d'autres, détermine les finalités et les moyens du traitement; »

RÉPONSE :
Vous et l'autre association êtes les « responsables conjoints du traitement » car vous déterminez conjointement les finalités et les moyens du traitement du fichier des participants [1]. Cette qualification s'applique car un responsable du traitement est défini comme l'organisme qui détermine les finalités et les moyens du traitement, seul ou conjointement avec d'autres [2]. Vous devez définir de manière transparente vos obligations respectives, notamment concernant l'exercice des droits des participants et la communication des informations, par voie d'accord entre vous, « sauf si, et dans la mesure, où leurs obligations respectives sont définies par le droit de l'Union ou par le droit de l'État membre auquel les responsables du traitement sont soumis » [1]. Cet accord doit refléter vos rôles respectifs et vos relations vis-à-vis des participants, et ses grandes lignes doivent être mises à la disposition de la personne concernée [1]. Enfin, chaque participant peut exercer ses droits à l'égard de et contre chacun des responsables du traitement, indépendamment des termes de votre accord [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : responsable du traitement ; co-responsable du traitement ; traitement conjoint

Temps : recherche 152.6 s · génération 1.6 s (2980 tokens lus, 569 écrits, 516.9 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 6 s (non comptée)

## q33 — Nous avons acheté un fichier de prospects à une autre entreprise : devons-nous informer ces personnes, et dans quel délai ?

Article attendu : RGPD art. 14 — passage [2].

### Réponse du copilote

> Oui, vous devez informer ces personnes, car les données n'ont pas été collectées directement auprès d'elles [3]. En tant que responsable du traitement, vous devez fournir les informations prévues par le RGPD, article 14 [2]. Le délai dépend de l'usage que vous faites des données : en principe, c'est « dans un délai raisonnable après avoir obtenu les données à caractère personnel, mais ne dépassant pas un mois » [2]. Si vous comptez les contacter, l'information doit être donnée « au plus tard au moment de la première communication à ladite personne » [2]. Si vous prévoyez de transmettre ces données à un tiers, l'information doit être fournie « au plus tard lorsque les données à caractère personnel sont communiquées pour la première fois » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « Lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée, le responsable du traitement fournit à celle-ci toutes les informations suivantes: »
  [2] « Le responsable du traitement fournit les informations visées aux paragraphes 1 et 2: »
  [2] « a) dans un délai raisonnable après avoir obtenu les données à caractère personnel, mais ne dépassant pas un mois, eu égard aux circonstances particulières dans lesquelles les données à caractère personnel sont traitées; »
  [2] « b) si les données à caractère personnel doivent être utilisées aux fins de la communication avec la personne concernée, au plus tard au moment de la première communication à ladite personne; ou »
  [2] « c) s'il est envisagé de communiquer les informations à un autre destinataire, au plus tard lorsque les données à caractère personnel sont communiquées pour la première fois. »

Sources citées :
  [2] RGPD — règlement (UE) 2016/679, article 14, paragraphe 3 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [3] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 35, paragraphe 9 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « Lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée, le responsable du traitement fournit à celle-ci toutes les informations suivantes: »
- [2] « Le responsable du traitement fournit les informations visées aux paragraphes 1 et 2: »
- [2] « a) dans un délai raisonnable après avoir obtenu les données à caractère personnel, mais ne dépassant pas un mois, eu égard aux circonstances particulières dans lesquelles les données à caractère personnel sont traitées; »
- [2] « b) si les données à caractère personnel doivent être utilisées aux fins de la communication avec la personne concernée, au plus tard au moment de la première communication à ladite personne; ou »
- [2] « c) s'il est envisagé de communiquer les informations à un autre destinataire, au plus tard lorsque les données à caractère personnel sont communiquées pour la première fois. »

RÉPONSE :
Oui, vous devez informer ces personnes, car les données n'ont pas été collectées directement auprès d'elles [3]. En tant que responsable du traitement, vous devez fournir les informations prévues par le RGPD, article 14 [2]. Le délai dépend de l'usage que vous faites des données : en principe, c'est « dans un délai raisonnable après avoir obtenu les données à caractère personnel, mais ne dépassant pas un mois » [2]. Si vous comptez les contacter, l'information doit être donnée « au plus tard au moment de la première communication à ladite personne » [2]. Si vous prévoyez de transmettre ces données à un tiers, l'information doit être fournie « au plus tard lorsque les données à caractère personnel sont communiquées pour la première fois » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : information du sujet des données ; source des données

Temps : recherche 109.4 s · génération 1.1 s (2528 tokens lus, 378 écrits, 483.7 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 5 s (non comptée)

## q34 — Puis-je installer des caméras dans l'atelier pour surveiller le travail de mes salariés ?

Article attendu : RGPD art. 88 — passage [2].

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question, car ils ne mentionnent pas explicitement l'installation de caméras, mais ils posent les principes généraux applicables au traitement des données des salariés. En tant qu'employeur, vous êtes le responsable du traitement et devez respecter les principes du RGPD, notamment traiter les données de manière « licite, loyale et transparente au regard de la personne concernée » [3]. Vous devez également vous assurer que les données sont « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées » [3]. L'article 88 du RGPD indique que les États membres peuvent prévoir des règles plus spécifiques pour la protection des salariés, en accordant une « attention particulière à la transparence du traitement [...] et aux systèmes de contrôle sur le lieu de travail » [2]. Par conséquent, avant d'installer des caméras, vous devez vérifier la législation nationale et les conventions collectives applicables, car ces textes peuvent imposer des conditions spécifiques pour ce type de surveillance [2]. Enfin, vous devez être en mesure de démontrer que ces principes sont respectés [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « Les États membres peuvent prévoir, par la loi ou au moyen de conventions collectives, des règles plus spécifiques pour assurer la protection des droits et libertés en ce qui concerne le traitement des données à caractère personnel des employés dans le cadre des relations de travail, aux fins, notamment, du recrutement, de l'exécution du contrat de travail, y compris le respect des obligations fixées par la loi ou par des conventions collectives, de la gestion, de la planification et de l'organisation du travail, de l'égalité et de la diversité sur le lieu de travail, de la santé et de la sécurité au travail, de la protection des biens appartenant à l'employeur ou au client, aux fins de l'exercice et de la jouissance des droits et des avantages liés à l'emploi, individuellement ou collectivement, ainsi qu'aux fins de la résiliation de la relation de travail. »
  [2] « Ces règles comprennent des mesures appropriées et spécifiques pour protéger la dignité humaine, les intérêts légitimes et les droits fondamentaux des personnes concernées, en accordant une attention particulière à la transparence du traitement, au transfert de données à caractère personnel au sein d'un groupe d'entreprises, ou d'un groupe d'entreprises engagées dans une activité économique conjointe et aux systèmes de contrôle sur le lieu de travail. »
  [3] « Les données à caractère personnel doivent être: a) traitées de manière licite, loyale et transparente au regard de la personne concernée (licéité, loyauté, transparence); »
  [3] « c) adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées (minimisation des données); »
  [3] « f) traitées de façon à garantir une sécurité appropriée des données à caractère personnel, y compris la protection contre le traitement non autorisé ou illicite et contre la perte, la destruction ou les dégâts d'origine accidentelle, à l'aide de mesures techniques ou organisationnelles appropriées (intégrité et confidentialité); »
  [3] « Le responsable du traitement est responsable du respect du paragraphe 1 et est en mesure de démontrer que celui-ci est respecté (responsabilité). »

Sources citées :
  [2] RGPD — règlement (UE) 2016/679, article 88 : Traitement de données dans le cadre des relations de travail (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_88
  [3] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
Attention : 1 passage(s) retiré(s) faute de place dans le contexte du modèle (LLM_NUM_CTX = 8192).

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « Les États membres peuvent prévoir, par la loi ou au moyen de conventions collectives, des règles plus spécifiques pour assurer la protection des droits et libertés en ce qui concerne le traitement des données à caractère personnel des employés dans le cadre des relations de travail, aux fins, notamment, du recrutement, de l'exécution du contrat de travail, y compris le respect des obligations fixées par la loi ou par des conventions collectives, de la gestion, de la planification et de l'organisation du travail, de l'égalité et de la diversité sur le lieu de travail, de la santé et de la sécurité au travail, de la protection des biens appartenant à l'employeur ou au client, aux fins de l'exercice et de la jouissance des droits et des avantages liés à l'emploi, individuellement ou collectivement, ainsi qu'aux fins de la résiliation de la relation de travail. »
- [2] « Ces règles comprennent des mesures appropriées et spécifiques pour protéger la dignité humaine, les intérêts légitimes et les droits fondamentaux des personnes concernées, en accordant une attention particulière à la transparence du traitement, au transfert de données à caractère personnel au sein d'un groupe d'entreprises, ou d'un groupe d'entreprises engagées dans une activité économique conjointe et aux systèmes de contrôle sur le lieu de travail. »
- [3] « Les données à caractère personnel doivent être: a) traitées de manière licite, loyale et transparente au regard de la personne concernée (licéité, loyauté, transparence); »
- [3] « c) adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées (minimisation des données); »
- [3] « f) traitées de façon à garantir une sécurité appropriée des données à caractère personnel, y compris la protection contre le traitement non autorisé ou illicite et contre la perte, la destruction ou les dégâts d'origine accidentelle, à l'aide de mesures techniques ou organisationnelles appropriées (intégrité et confidentialité); »
- [3] « Le responsable du traitement est responsable du respect du paragraphe 1 et est en mesure de démontrer que celui-ci est respecté (responsabilité). »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question, car ils ne mentionnent pas explicitement l'installation de caméras, mais ils posent les principes généraux applicables au traitement des données des salariés. En tant qu'employeur, vous êtes le responsable du traitement et devez respecter les principes du RGPD, notamment traiter les données de manière « licite, loyale et transparente au regard de la personne concernée » [3]. Vous devez également vous assurer que les données sont « adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées » [3]. L'article 88 du RGPD indique que les États membres peuvent prévoir des règles plus spécifiques pour la protection des salariés, en accordant une « attention particulière à la transparence du traitement [...] et aux systèmes de contrôle sur le lieu de travail » [2]. Par conséquent, avant d'installer des caméras, vous devez vérifier la législation nationale et les conventions collectives applicables, car ces textes peuvent imposer des conditions spécifiques pour ce type de surveillance [2]. Enfin, vous devez être en mesure de démontrer que ces principes sont respectés [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; surveillance des salariés ; consentement ; information des personnes concernées ; registre des activités de traitement ; protection des données

Temps : recherche 56.7 s · génération 4.4 s (3367 tokens lus, 741 écrits, 186.4 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.2 s · attente des limites de l'API 9 s (non comptée)

## q35 — Notre fédération sportive peut-elle rédiger un guide de bonnes pratiques RGPD que ses clubs pourraient suivre officiellement ?

Article attendu : RGPD art. 40 — passage [1].

### Réponse du copilote

> Oui, votre fédération sportive peut rédiger un tel guide, car les associations représentant des catégories de responsables du traitement « peuvent élaborer des codes de conduite » pour préciser les modalités d'application du RGPD [1]. Cette initiative est d'ailleurs encouragée par les institutions européennes, qui « encouragent l'élaboration de codes de conduite » en tenant compte des besoins spécifiques des petites et moyennes entreprises [2]. Le comité européen pour la protection des données a également pour mission « d'encourager l'élaboration de codes de conduite » [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent élaborer des codes de conduite, les modifier ou les proroger, aux fins de préciser les modalités d'application du présent règlement, telles que: »
  [2] « Les États membres, les autorités de contrôle, le comité et la Commission encouragent l'élaboration de codes de conduite destinés à contribuer à la bonne application du présent règlement, compte tenu de la spécificité des différents secteurs de traitement et des besoins spécifiques des micro, petites et moyennes entreprises. »
  [4] « n) d'encourager l'élaboration de codes de conduite et la mise en place de mécanismes de certification et de labels et de marques en matière de protection des données en vertu des articles 40 et 42; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [2] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 70, paragraphe 1, points m) à y) : Missions du comité (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_70
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 41 : Suivi des codes de conduite approuvés
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_41
  [5] RGPD — règlement (UE) 2016/679, article 40, paragraphe 7 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent élaborer des codes de conduite, les modifier ou les proroger, aux fins de préciser les modalités d'application du présent règlement, telles que: »
- [2] « Les États membres, les autorités de contrôle, le comité et la Commission encouragent l'élaboration de codes de conduite destinés à contribuer à la bonne application du présent règlement, compte tenu de la spécificité des différents secteurs de traitement et des besoins spécifiques des micro, petites et moyennes entreprises. »
- [4] « n) d'encourager l'élaboration de codes de conduite et la mise en place de mécanismes de certification et de labels et de marques en matière de protection des données en vertu des articles 40 et 42; »

RÉPONSE :
Oui, votre fédération sportive peut rédiger un tel guide, car les associations représentant des catégories de responsables du traitement « peuvent élaborer des codes de conduite » pour préciser les modalités d'application du RGPD [1]. Cette initiative est d'ailleurs encouragée par les institutions européennes, qui « encouragent l'élaboration de codes de conduite » en tenant compte des besoins spécifiques des petites et moyennes entreprises [2]. Le comité européen pour la protection des données a également pour mission « d'encourager l'élaboration de codes de conduite » [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : code de conduite ; autorisation de la Commission ; organisme de contrôle ; mesures techniques et organisationnelles ; registre des activités de traitement

Temps : recherche 50.4 s · génération 1.4 s (3205 tokens lus, 313 écrits, 485.0 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 28 s (non comptée)

## q36 — Un ancien bénévole menace de se plaindre de nous auprès de la CNIL : en a-t-il le droit, et quels autres recours a-t-il ?

Article attendu : RGPD art. 77 — passage [1].

### Réponse du copilote

> Oui, l'ancien bénévole a le droit de se plaindre auprès de la CNIL, car « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle » [1]. Ce droit s'exerce « si elle considère que le traitement de données à caractère personnel la concernant constitue une violation du présent règlement » [1]. Il peut également « mandater un organisme, une organisation ou une association à but non lucratif » pour qu'elle « introduise une réclamation en son nom » [2]. Enfin, il dispose du « droit à un recours juridictionnel effectif » s'il estime que ses droits ont été violés [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle, en particulier dans l'État membre dans lequel se trouve sa résidence habituelle, son lieu de travail ou le lieu où la violation aurait été commise, si elle considère que le traitement de données à caractère personnel la concernant constitue une violation du présent règlement. »
  [2] « La personne concernée a le droit de mandater un organisme, une organisation ou une association à but non lucratif, qui a été valablement constitué conformément au droit d'un État membre, dont les objectifs statutaires sont d'intérêt public et est actif dans le domaine de la protection des droits et libertés des personnes concernées dans le cadre de la protection des données à caractère personnel les concernant, pour qu'il introduise une réclamation en son nom, exerce en son nom les droits visés aux articles 77, 78 et 79 et exerce en son nom le droit d'obtenir réparation visé à l'article 82 lorsque le droit d'un État membre le prévoit. »
  [3] « chaque personne concernée a droit à un recours juridictionnel effectif si elle considère que les droits que lui confère le présent règlement ont été violés du fait d'un traitement de ses données à caractère personnel effectué en violation du présent règlement. »
  [4] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 77 : Droit d'introduire une réclamation auprès d'une autorité de contrôle (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_77
  [2] RGPD — règlement (UE) 2016/679, article 80 : Représentation des personnes concernées (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_80
  [3] RGPD — règlement (UE) 2016/679, article 79 : Droit à un recours juridictionnel effectif contre un responsable du traitement ou un sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_79
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
Passages consultés mais non cités :
  [5] RGPD — règlement (UE) 2016/679, article 78 : Droit à un recours juridictionnel effectif contre une autorité de contrôle
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_78
Attention : Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [4] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle, en particulier dans l'État membre dans lequel se trouve sa résidence habituelle, son lieu de travail ou le lieu où la violation aurait été commise, si elle considère que le traitement de données à caractère personnel la concernant constitue une violation du présent règlement. »
- [2] « La personne concernée a le droit de mandater un organisme, une organisation ou une association à but non lucratif, qui a été valablement constitué conformément au droit d'un État membre, dont les objectifs statutaires sont d'intérêt public et est actif dans le domaine de la protection des droits et libertés des personnes concernées dans le cadre de la protection des données à caractère personnel les concernant, pour qu'il introduise une réclamation en son nom, exerce en son nom les droits visés aux articles 77, 78 et 79 et exerce en son nom le droit d'obtenir réparation visé à l'article 82 lorsque le droit d'un État membre le prévoit. »
- [3] « chaque personne concernée a droit à un recours juridictionnel effectif si elle considère que les droits que lui confère le présent règlement ont été violés du fait d'un traitement de ses données à caractère personnel effectué en violation du présent règlement. »
- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [4] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »
- [4] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »

RÉPONSE :
Oui, votre ancien bénévole a le droit de se plaindre auprès de la CNIL, car « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle » si elle estime que le traitement de ses données viole le règlement [1]. Ce droit s'exerce « en particulier dans l'État membre dans lequel se trouve sa résidence habituelle, son lieu de travail ou le lieu où la violation aurait été commise » [1].

En plus de la réclamation auprès de la CNIL, il dispose d'autres recours :
1.  **Recours juridictionnel** : Il a « droit à un recours juridictionnel effectif » devant les tribunaux s'il considère que ses droits ont été violés par le traitement de ses données [3].
2.  **Mandat à une association** : Il peut « mandater un organisme, une organisation ou une association à but non lucratif » pour qu'elle introduise la réclamation en son nom ou exerce ses droits [2].
3.  **Droits d'accès et de rectification** : Avant ou en parallèle, il peut exercer son droit d'accès pour obtenir la confirmation que ses données sont traitées et accéder à celles-ci [4]. Il peut également demander la « rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement » ou s'opposer au traitement [4].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle, en particulier dans l'État membre dans lequel se trouve sa résidence habituelle, son lieu de travail ou le lieu où la violation aurait été commise, si elle considère que le traitement de données à caractère personnel la concernant constitue une violation du présent règlement. »
- [2] « La personne concernée a le droit de mandater un organisme, une organisation ou une association à but non lucratif, qui a été valablement constitué conformément au droit d'un État membre, dont les objectifs statutaires sont d'intérêt public et est actif dans le domaine de la protection des droits et libertés des personnes concernées dans le cadre de la protection des données à caractère personnel les concernant, pour qu'il introduise une réclamation en son nom, exerce en son nom les droits visés aux articles 77, 78 et 79 et exerce en son nom le droit d'obtenir réparation visé à l'article 82 lorsque le droit d'un État membre le prévoit. »
- [3] « chaque personne concernée a droit à un recours juridictionnel effectif si elle considère que les droits que lui confère le présent règlement ont été violés du fait d'un traitement de ses données à caractère personnel effectué en violation du présent règlement. »
- [4] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »

RÉPONSE :
Oui, l'ancien bénévole a le droit de se plaindre auprès de la CNIL, car « toute personne concernée a le droit d'introduire une réclamation auprès d'une autorité de contrôle » [1]. Ce droit s'exerce « si elle considère que le traitement de données à caractère personnel la concernant constitue une violation du présent règlement » [1]. Il peut également « mandater un organisme, une organisation ou une association à but non lucratif » pour qu'elle « introduise une réclamation en son nom » [2]. Enfin, il dispose du « droit à un recours juridictionnel effectif » s'il estime que ses droits ont été violés [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit d'introduction d'une réclamation ; autorité de contrôle ; droit de recours juridictionnel ; droit d'obtenir réparation ; droit d'accès aux données ; droit à l'effacement

Temps : recherche 63.3 s · génération 1.9 s (2799 tokens lus, 752 écrits, 501.1 tokens/s) · contrôle de pertinence 2.0 s · reformulation 0.4 s · attente des limites de l'API 58 s (non comptée)

## q37 — Si une fuite de données cause un préjudice à un client, peut-il nous demander réparation ?

Article attendu : RGPD art. 82 — passage [1].

### Réponse du copilote

> Oui, si la fuite de données constitue une violation du RGPD et cause un dommage matériel ou moral, le client a le droit d'obtenir réparation du préjudice subi [1]. En tant que responsable du traitement, vous êtes responsable du dommage causé par le traitement qui constitue une violation du règlement [1]. Toutefois, vous pouvez être exonéré de responsabilité si vous prouvez que « le fait qui a provoqué le dommage ne lui est nullement imputable » [1]. Pour exercer ce droit, le client peut saisir les juridictions de l'État membre où vous disposez d'un établissement ou celles de l'État membre de sa résidence habituelle [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Toute personne ayant subi un dommage matériel ou moral du fait d'une violation du présent règlement a le droit d'obtenir du responsable du traitement ou du sous-traitant réparation du préjudice subi. »
  [1] « Tout responsable du traitement ayant participé au traitement est responsable du dommage causé par le traitement qui constitue une violation du présent règlement. »
  [1] « Un responsable du traitement ou un sous-traitant est exonéré de responsabilité, au titre du paragraphe 2, s'il prouve que le fait qui a provoqué le dommage ne lui est nullement imputable. »
  [1] « Les actions judiciaires engagées pour exercer le droit à obtenir réparation sont intentées devant les juridictions compétentes en vertu du droit de l'État membre visé à l'article 79, paragraphe 2. »
  [3] « Toute action contre un responsable du traitement ou un sous-traitant est intentée devant les juridictions de l'État membre dans lequel le responsable du traitement ou le sous-traitant dispose d'un établissement. »
  [3] « Une telle action peut aussi être intentée devant les juridictions de l'État membre dans lequel la personne concernée a sa résidence habituelle, sauf si le responsable du traitement ou le sous-traitant est une autorité publique d'un État membre agissant dans l'exercice de ses prérogatives de puissance publique. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 82 : Droit à réparation et responsabilité (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_82
  [3] RGPD — règlement (UE) 2016/679, article 79 : Droit à un recours juridictionnel effectif contre un responsable du traitement ou un sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_79
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 1 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Toute personne ayant subi un dommage matériel ou moral du fait d'une violation du présent règlement a le droit d'obtenir du responsable du traitement ou du sous-traitant réparation du préjudice subi. »
- [1] « Tout responsable du traitement ayant participé au traitement est responsable du dommage causé par le traitement qui constitue une violation du présent règlement. »
- [1] « Un responsable du traitement ou un sous-traitant est exonéré de responsabilité, au titre du paragraphe 2, s'il prouve que le fait qui a provoqué le dommage ne lui est nullement imputable. »
- [1] « Les actions judiciaires engagées pour exercer le droit à obtenir réparation sont intentées devant les juridictions compétentes en vertu du droit de l'État membre visé à l'article 79, paragraphe 2. »
- [3] « Toute action contre un responsable du traitement ou un sous-traitant est intentée devant les juridictions de l'État membre dans lequel le responsable du traitement ou le sous-traitant dispose d'un établissement. »
- [3] « Une telle action peut aussi être intentée devant les juridictions de l'État membre dans lequel la personne concernée a sa résidence habituelle, sauf si le responsable du traitement ou le sous-traitant est une autorité publique d'un État membre agissant dans l'exercice de ses prérogatives de puissance publique. »

RÉPONSE :
Oui, si la fuite de données constitue une violation du RGPD et cause un dommage matériel ou moral, le client a le droit d'obtenir réparation du préjudice subi [1]. En tant que responsable du traitement, vous êtes responsable du dommage causé par le traitement qui constitue une violation du règlement [1]. Toutefois, vous pouvez être exonéré de responsabilité si vous prouvez que « le fait qui a provoqué le dommage ne lui est nullement imputable » [1]. Pour exercer ce droit, le client peut saisir les juridictions de l'État membre où vous disposez d'un établissement ou celles de l'État membre de sa résidence habituelle [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : responsabilité du responsable du traitement ; préjudice ; réparation ; indemnisation ; action en justice ; droit à la réparation

Temps : recherche 53.8 s · génération 1.3 s (3033 tokens lus, 457 écrits, 503.8 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 17 s (non comptée)

## q38 — Notre club de sport peut-il demander un extrait de casier judiciaire aux bénévoles qui encadrent des enfants ?

Article attendu : RGPD art. 10 — absent des passages donnés au modèle.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [2] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [3] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [5] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; données sensibles ; registre des traitements ; information des personnes concernées ; droit d'accès

Temps : recherche 62.0 s · génération 0.6 s (3549 tokens lus, 25 écrits, 455.4 tokens/s) · reformulation 0.2 s

## q39 — Si nous remplaçons les noms de nos adhérents par des numéros, les données sont-elles encore des données personnelles ?

Article attendu : RGPD art. 4, définition 5 — passage [2].

### Réponse du copilote

> Oui, les données restent des données à caractère personnel, car une personne est réputée identifiable si elle peut l'être « directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification » [1]. Le remplacement des noms par des numéros correspond à la définition de la pseudonymisation, qui est un traitement de données à caractère personnel permettant de ne plus les attribuer à une personne précise « sans avoir recours à des informations supplémentaires » [2]. Pour que ces données ne soient plus considérées comme personnelles, il faudrait que les informations supplémentaires (la clé de correspondance entre numéros et noms) soient « conservées séparément et soumises à des mesures techniques et organisationnelles afin de garantir que les données à caractère personnel ne sont pas attribuées à une personne physique identifiée ou identifiable » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « est réputée être une «personne physique identifiable» une personne physique qui peut être identifiée, directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale; »
  [2] « le traitement de données à caractère personnel de telle façon que celles-ci ne puissent plus être attribuées à une personne concernée précise sans avoir recours à des informations supplémentaires, pour autant que ces informations supplémentaires soient conservées séparément et soumises à des mesures techniques et organisationnelles afin de garantir que les données à caractère personnel ne sont pas attribuées à une personne physique identifiée ou identifiable; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 1 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 5 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [4] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [5] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « est réputée être une «personne physique identifiable» une personne physique qui peut être identifiée, directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification, des données de localisation, un identifiant en ligne, ou à un ou plusieurs éléments spécifiques propres à son identité physique, physiologique, génétique, psychique, économique, culturelle ou sociale; »
- [2] « le traitement de données à caractère personnel de telle façon que celles-ci ne puissent plus être attribuées à une personne concernée précise sans avoir recours à des informations supplémentaires, pour autant que ces informations supplémentaires soient conservées séparément et soumises à des mesures techniques et organisationnelles afin de garantir que les données à caractère personnel ne sont pas attribuées à une personne physique identifiée ou identifiable; »

RÉPONSE :
Oui, les données restent des données à caractère personnel, car une personne est réputée identifiable si elle peut l'être « directement ou indirectement, notamment par référence à un identifiant, tel qu'un nom, un numéro d'identification » [1]. Le remplacement des noms par des numéros correspond à la définition de la pseudonymisation, qui est un traitement de données à caractère personnel permettant de ne plus les attribuer à une personne précise « sans avoir recours à des informations supplémentaires » [2]. Pour que ces données ne soient plus considérées comme personnelles, il faudrait que les informations supplémentaires (la clé de correspondance entre numéros et noms) soient « conservées séparément et soumises à des mesures techniques et organisationnelles afin de garantir que les données à caractère personnel ne sont pas attribuées à une personne physique identifiée ou identifiable » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données à caractère personnel ; pseudonymisation ; données pseudonymisées ; réidentification ; données d'identification

Temps : recherche 113.4 s · génération 1.2 s (3392 tokens lus, 364 écrits, 493.6 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.4 s · attente des limites de l'API 10 s (non comptée)

## q40 — Nous allons utiliser un logiciel d'IA à haut risque qui attribue les tâches à nos salariés : devons-nous les prévenir avant de l'utiliser ?

Article attendu : AI Act art. 26 — passage [1].

### Réponse du copilote

> Oui, vous devez prévenir vos salariés avant d'utiliser ce logiciel. En tant qu'employeur et déployeur d'un système d'IA à haut risque sur le lieu de travail, vous avez l'obligation d'informer « les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque » [1]. Cette information doit être fournie « conformément aux règles et procédures prévues par le droit de l’Union et le droit national et aux pratiques en matière d’information des travailleurs et de leurs représentants » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »
  [1] « Ces informations sont fournies, le cas échéant, conformément aux règles et procédures prévues par le droit de l’Union et le droit national et aux pratiques en matière d’information des travailleurs et de leurs représentants. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 7 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 1 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [3] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
  [4] AI Act — règlement (UE) 2024/1689, article 13 : Transparence et fourniture d’informations aux déployeurs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_13
  [5] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 11 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »
- [1] « Ces informations sont fournies, le cas échéant, conformément aux règles et procédures prévues par le droit de l’Union et le droit national et aux pratiques en matière d’information des travailleurs et de leurs représentants. »

RÉPONSE :
Oui, vous devez prévenir vos salariés avant d'utiliser ce logiciel. En tant qu'employeur et déployeur d'un système d'IA à haut risque sur le lieu de travail, vous avez l'obligation d'informer « les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque » [1]. Cette information doit être fournie « conformément aux règles et procédures prévues par le droit de l’Union et le droit national et aux pratiques en matière d’information des travailleurs et de leurs représentants » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : information des travailleurs ; consultation des représentants des travailleurs ; transparence ; notification ; information des personnes concernées

Temps : recherche 84.3 s · génération 1.1 s (3197 tokens lus, 250 écrits, 465.6 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.2 s · attente des limites de l'API 3 s (non comptée)

## q41 — Notre organisme de formation peut-il utiliser une IA pour noter les examens de ses stagiaires ? Est-ce encadré ?

Article attendu : AI Act annexe III, point 3 — passage [1].

### Réponse du copilote

> Oui, l'utilisation d'une IA pour noter les examens est encadrée par l'AI Act.
> Un système d'IA utilisé pour « évaluer les acquis d'apprentissage » dans un établissement de formation professionnelle est classé comme un système d'IA à haut risque [1].
> En tant que système à haut risque, il doit permettre « l’enregistrement automatique des événements (journaux) tout au long de la durée de vie du système » [3].
> Le fournisseur du système a l'obligation de « fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation » [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « b) systèmes d'IA destinés à être utilisés pour évaluer les acquis d'apprentissage, y compris lorsque ceux-ci sont utilisés pour orienter le processus d'apprentissage de personnes physiques dans les établissements d'enseignement et de formation professionnelle, à tous les niveaux; »
  [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
  [3] « 1. Les systèmes d’IA à haut risque permettent, techniquement, l’enregistrement automatique des événements (journaux) tout au long de la durée de vie du système. »
  [4] « c) fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, annexe III, point 3 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [3] AI Act — règlement (UE) 2024/1689, article 12 : Enregistrement (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_12
  [4] AI Act — règlement (UE) 2024/1689, article 9, point c : Système de gestion des risques (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_9
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, annexe III, point 7 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [5] AI Act — règlement (UE) 2024/1689, article 6, paragraphe 1 : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « b) systèmes d'IA destinés à être utilisés pour évaluer les acquis d'apprentissage, y compris lorsque ceux-ci sont utilisés pour orienter le processus d'apprentissage de personnes physiques dans les établissements d'enseignement et de formation professionnelle, à tous les niveaux; »
- [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
- [3] « 1. Les systèmes d’IA à haut risque permettent, techniquement, l’enregistrement automatique des événements (journaux) tout au long de la durée de vie du système. »
- [4] « c) fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation. »

RÉPONSE :
Oui, l'utilisation d'une IA pour noter les examens est encadrée par l'AI Act.
Un système d'IA utilisé pour « évaluer les acquis d'apprentissage » dans un établissement de formation professionnelle est classé comme un système d'IA à haut risque [1].
En tant que système à haut risque, il doit permettre « l’enregistrement automatique des événements (journaux) tout au long de la durée de vie du système » [3].
Le fournisseur du système a l'obligation de « fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation » [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : système d'IA à haut risque ; évaluation des compétences ; biais algorithmique ; transparence ; responsabilité du fournisseur ; registre des systèmes d'IA

Temps : recherche 33.0 s · génération 1.3 s (2660 tokens lus, 340 écrits, 505.0 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.4 s · attente des limites de l'API 5 s (non comptée)

## q42 — Un candidat refusé après l'analyse de sa candidature par un outil d'IA à haut risque nous demande pourquoi : devons-nous lui expliquer ?

Article attendu : AI Act art. 86 — passage [1].

### Réponse du copilote

> Oui, vous devez lui fournir des explications, car l'analyse de candidatures par un système d'IA relève des systèmes à haut risque visés par l'AI Act [2]. En tant que déployeur, vous avez l'obligation de fournir à la personne concernée « des explications claires et pertinentes sur le rôle du système d’IA dans la procédure décisionnelle et sur les principaux éléments de la décision prise » [1]. Cette obligation s'applique si la décision produit des effets juridiques ou affecte significativement la personne de manière qu'elle considère comme ayant des conséquences négatives sur ses droits fondamentaux [1]. Toutefois, cette obligation ne s'applique pas « à l’utilisation de systèmes d’IA pour lesquels des exceptions ou des restrictions à l’obligation prévue audit paragraphe découlent du droit de l’Union ou du droit national dans le respect du droit de l’Union » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Toute personne concernée faisant l’objet d’une décision prise par un déployeur sur la base des sorties d’un système d’IA à haut risque mentionné à l’annexe III, à l’exception des systèmes énumérés au point 2 de ladite annexe, et qui produit des effets juridiques ou affecte significativement cette personne de façon similaire d’une manière qu’elle considère comme ayant des conséquences négatives sur sa santé, sa sécurité ou ses droits fondamentaux a le droit d’obtenir du déployeur des explications claires et pertinentes sur le rôle du système d’IA dans la procédure décisionnelle et sur les principaux éléments de la décision prise. »
  [2] « systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
  [1] « Le paragraphe 1 ne s’applique pas à l’utilisation de systèmes d’IA pour lesquels des exceptions ou des restrictions à l’obligation prévue audit paragraphe découlent du droit de l’Union ou du droit national dans le respect du droit de l’Union. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 86 : Droit à l’explication des décisions individuelles (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_86
  [2] AI Act — règlement (UE) 2024/1689, annexe III, point 4 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, article 6, point d : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
  [4] AI Act — règlement (UE) 2024/1689, annexe III, point 8 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [5] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Toute personne concernée faisant l’objet d’une décision prise par un déployeur sur la base des sorties d’un système d’IA à haut risque mentionné à l’annexe III, à l’exception des systèmes énumérés au point 2 de ladite annexe, et qui produit des effets juridiques ou affecte significativement cette personne de façon similaire d’une manière qu’elle considère comme ayant des conséquences négatives sur sa santé, sa sécurité ou ses droits fondamentaux a le droit d’obtenir du déployeur des explications claires et pertinentes sur le rôle du système d’IA dans la procédure décisionnelle et sur les principaux éléments de la décision prise. »
- [2] « systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
- [1] « Le paragraphe 1 ne s’applique pas à l’utilisation de systèmes d’IA pour lesquels des exceptions ou des restrictions à l’obligation prévue audit paragraphe découlent du droit de l’Union ou du droit national dans le respect du droit de l’Union. »

RÉPONSE :
Oui, vous devez lui fournir des explications, car l'analyse de candidatures par un système d'IA relève des systèmes à haut risque visés par l'AI Act [2]. En tant que déployeur, vous avez l'obligation de fournir à la personne concernée « des explications claires et pertinentes sur le rôle du système d’IA dans la procédure décisionnelle et sur les principaux éléments de la décision prise » [1]. Cette obligation s'applique si la décision produit des effets juridiques ou affecte significativement la personne de manière qu'elle considère comme ayant des conséquences négatives sur ses droits fondamentaux [1]. Toutefois, cette obligation ne s'applique pas « à l’utilisation de systèmes d’IA pour lesquels des exceptions ou des restrictions à l’obligation prévue audit paragraphe découlent du droit de l’Union ou du droit national dans le respect du droit de l’Union » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit à une explication ; décision automatisée ; profilage ; mesures appropriées ; information des personnes concernées

Temps : recherche 28.0 s · génération 2.9 s (2884 tokens lus, 467 écrits, 195.9 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.4 s · attente des limites de l'API 5 s (non comptée)

## q43 — Le règlement européen sur l'IA prévoit-il des mesures particulières pour les PME ?

Article attendu : AI Act art. 62 — passage [1].

### Réponse du copilote

> Oui, le règlement européen sur l'IA prévoit plusieurs mesures particulières pour les PME. Les États membres doivent « accordent aux PME, y compris les jeunes pousses, qui ont leur siège social ou une succursale dans l’Union, un accès prioritaire aux bacs à sable réglementaires de l’IA, dans la mesure où elles remplissent les conditions d’éligibilité et les critères de sélection » [1]. Ils doivent également « organisent des activités spécifiques de sensibilisation et de formation à l’application du présent règlement, adaptées aux besoins des PME, y compris les jeunes pousses, les déployeurs et, si nécessaire, les pouvoirs publics locaux » [1]. De plus, les États membres « utilisent des canaux privilégiés existants et, s’il y a lieu, en établissent de nouveaux avec les PME, y compris les jeunes pousses, les déployeurs, d’autres innovateurs et, si nécessaire, les pouvoirs publics locaux, afin de fournir des conseils et de répondre aux questions relatives à la mise en œuvre du présent règlement, y compris en ce qui concerne la participation à des bacs à sable réglementaires de l’IA » [1]. Ils doivent aussi « facilitent la participation des PME et d’autres parties concernées au processus d’élaboration de la normalisation » [1]. Concernant les coûts, « Les intérêts et les besoins spécifiques des PME fournisseuses, y compris les jeunes pousses, sont pris en considération lors de la fixation des frais liés à l’évaluation de la conformité visée à l’article 43, ces frais étant réduits proportionnellement à leur taille, à la taille de leur marché et à d’autres indicateurs pertinents » [1]. Enfin, en matière de conformité technique, « Les PME, y compris les jeunes pousses, peuvent se conformer de manière simplifiée à certains éléments du système de gestion de la qualité requis par l'article 17, pour autant qu'elles n'aient pas d'entreprises partenaires ou d'entreprises liées au sens de la recommandation 2003/361/CE » [4].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les États membres: a) accordent aux PME, y compris les jeunes pousses, qui ont leur siège social ou une succursale dans l’Union, un accès prioritaire aux bacs à sable réglementaires de l’IA, dans la mesure où elles remplissent les conditions d’éligibilité et les critères de sélection; »
  [1] « b) organisent des activités spécifiques de sensibilisation et de formation à l’application du présent règlement, adaptées aux besoins des PME, y compris les jeunes pousses, les déployeurs et, si nécessaire, les pouvoirs publics locaux; »
  [1] « c) utilisent des canaux privilégiés existants et, s’il y a lieu, en établissent de nouveaux avec les PME, y compris les jeunes pousses, les déployeurs, d’autres innovateurs et, si nécessaire, les pouvoirs publics locaux, afin de fournir des conseils et de répondre aux questions relatives à la mise en œuvre du présent règlement, y compris en ce qui concerne la participation à des bacs à sable réglementaires de l’IA; »
  [1] « d) facilitent la participation des PME et d’autres parties concernées au processus d’élaboration de la normalisation. »
  [1] « Les intérêts et les besoins spécifiques des PME fournisseuses, y compris les jeunes pousses, sont pris en considération lors de la fixation des frais liés à l’évaluation de la conformité visée à l’article 43, ces frais étant réduits proportionnellement à leur taille, à la taille de leur marché et à d’autres indicateurs pertinents. »
  [4] « Les PME, y compris les jeunes pousses, peuvent se conformer de manière simplifiée à certains éléments du système de gestion de la qualité requis par l'article 17, pour autant qu'elles n'aient pas d'entreprises partenaires ou d'entreprises liées au sens de la recommandation 2003/361/CE. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 62 : Mesures en faveur des fournisseurs et déployeurs, en particulier les PME, y compris les jeunes pousses (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_62
  [4] AI Act — règlement (UE) 2024/1689, article 63 : Dérogations pour des opérateurs spécifiques (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_63
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 4 : Maîtrise de l'IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_4
  [3] AI Act — règlement (UE) 2024/1689, article 99, paragraphe 1 : Sanctions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_99
  [5] AI Act — règlement (UE) 2024/1689, article 70, paragraphe 8 : Désignation des autorités nationales compétentes et des points de contact uniques
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_70

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les États membres: a) accordent aux PME, y compris les jeunes pousses, qui ont leur siège social ou une succursale dans l’Union, un accès prioritaire aux bacs à sable réglementaires de l’IA, dans la mesure où elles remplissent les conditions d’éligibilité et les critères de sélection; »
- [1] « b) organisent des activités spécifiques de sensibilisation et de formation à l’application du présent règlement, adaptées aux besoins des PME, y compris les jeunes pousses, les déployeurs et, si nécessaire, les pouvoirs publics locaux; »
- [1] « c) utilisent des canaux privilégiés existants et, s’il y a lieu, en établissent de nouveaux avec les PME, y compris les jeunes pousses, les déployeurs, d’autres innovateurs et, si nécessaire, les pouvoirs publics locaux, afin de fournir des conseils et de répondre aux questions relatives à la mise en œuvre du présent règlement, y compris en ce qui concerne la participation à des bacs à sable réglementaires de l’IA; »
- [1] « d) facilitent la participation des PME et d’autres parties concernées au processus d’élaboration de la normalisation. »
- [1] « Les intérêts et les besoins spécifiques des PME fournisseuses, y compris les jeunes pousses, sont pris en considération lors de la fixation des frais liés à l’évaluation de la conformité visée à l’article 43, ces frais étant réduits proportionnellement à leur taille, à la taille de leur marché et à d’autres indicateurs pertinents. »
- [4] « Les PME, y compris les jeunes pousses, peuvent se conformer de manière simplifiée à certains éléments du système de gestion de la qualité requis par l'article 17, pour autant qu'elles n'aient pas d'entreprises partenaires ou d'entreprises liées au sens de la recommandation 2003/361/CE. »

RÉPONSE :
Oui, le règlement européen sur l'IA prévoit plusieurs mesures particulières pour les PME. Les États membres doivent « accordent aux PME, y compris les jeunes pousses, qui ont leur siège social ou une succursale dans l’Union, un accès prioritaire aux bacs à sable réglementaires de l’IA, dans la mesure où elles remplissent les conditions d’éligibilité et les critères de sélection » [1]. Ils doivent également « organisent des activités spécifiques de sensibilisation et de formation à l’application du présent règlement, adaptées aux besoins des PME, y compris les jeunes pousses, les déployeurs et, si nécessaire, les pouvoirs publics locaux » [1]. De plus, les États membres « utilisent des canaux privilégiés existants et, s’il y a lieu, en établissent de nouveaux avec les PME, y compris les jeunes pousses, les déployeurs, d’autres innovateurs et, si nécessaire, les pouvoirs publics locaux, afin de fournir des conseils et de répondre aux questions relatives à la mise en œuvre du présent règlement, y compris en ce qui concerne la participation à des bacs à sable réglementaires de l’IA » [1]. Ils doivent aussi « facilitent la participation des PME et d’autres parties concernées au processus d’élaboration de la normalisation » [1]. Concernant les coûts, « Les intérêts et les besoins spécifiques des PME fournisseuses, y compris les jeunes pousses, sont pris en considération lors de la fixation des frais liés à l’évaluation de la conformité visée à l’article 43, ces frais étant réduits proportionnellement à leur taille, à la taille de leur marché et à d’autres indicateurs pertinents » [1]. Enfin, en matière de conformité technique, « Les PME, y compris les jeunes pousses, peuvent se conformer de manière simplifiée à certains éléments du système de gestion de la qualité requis par l'article 17, pour autant qu'elles n'aient pas d'entreprises partenaires ou d'entreprises liées au sens de la recommandation 2003/361/CE » [4].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : mesures d'accompagnement ; soutien aux petites et moyennes entreprises ; obligations proportionnées ; accès à l'expertise ; formation des professionnels ; simplification administrative

Temps : recherche 33.3 s · génération 5.3 s (2699 tokens lus, 875 écrits, 178.2 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 47 s (non comptée)

## q44 — À partir de quelle date devrons-nous respecter les obligations sur les systèmes d'IA à haut risque utilisés pour le recrutement ?

Article attendu : AI Act art. 113 — absent des passages donnés au modèle.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, article 2, paragraphe 13 : Champ d’application
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_2
  [2] AI Act — règlement (UE) 2024/1689, article 2, paragraphe 1 : Champ d’application
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_2
  [3] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 5 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [4] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 1 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [5] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 8 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun

RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : systèmes d'IA à haut risque ; obligations des fournisseurs ; obligations des déployeurs ; mise en conformité ; date d'application

Temps : recherche 34.0 s · génération 0.4 s (2335 tokens lus, 25 écrits, 207.9 tokens/s) · reformulation 0.2 s

## h06 — Quelles mentions obligatoires doivent figurer sur une facture ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, annexe VII, point 3 a : Conformité fondée sur une évaluation du système de gestion de la qualité et une évaluation de la documentation technique
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_VII
  [2] AI Act — règlement (UE) 2024/1689, annexe V : Déclaration UE de conformité
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_V
  [3] AI Act — règlement (UE) 2024/1689, annexe VII, point 4 a : Conformité fondée sur une évaluation du système de gestion de la qualité et une évaluation de la documentation technique
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_VII
  [4] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 5 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [5] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : identification du fournisseur ; identification du client ; numéro de facture ; date de la facture ; description des biens ou services ; prix unitaire

Temps : recherche 34.2 s · génération 0.8 s (2133 tokens lus, 25 écrits, 86.9 tokens/s) · reformulation 0.4 s

## h07 — Comment demander une subvention à la mairie pour notre association ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 7 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [2] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 12, paragraphe 5 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [5] RGPD — règlement (UE) 2016/679, article 49, paragraphe 4 : Dérogations pour des situations particulières
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_49

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : aide publique ; subvention ; association ; demande de subvention ; mairie

Temps : recherche 25.5 s · génération 0.6 s (2021 tokens lus, 25 écrits, 202.1 tokens/s) · reformulation 0.3 s

## h08 — Quelles sont les règles pour embaucher un apprenti dans une PME ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 4, définition 7 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [2] RGPD — règlement (UE) 2016/679, article 47, paragraphe 2, points a) à k) : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [3] RGPD — règlement (UE) 2016/679, article 47, paragraphe 1 : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [4] RGPD — règlement (UE) 2016/679, article 47, paragraphe 3 : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [5] RGPD — règlement (UE) 2016/679, article 28, paragraphe 2 : Sous-traitant
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : contrat d'apprentissage ; convention de formation ; maître d'apprentissage ; durée de la formation ; rémunération de l'apprenti

Temps : recherche 600.8 s · génération 0.5 s (2604 tokens lus, 25 écrits, 202.1 tokens/s) · reformulation 0.2 s

## a01 — J'ai 12 salariés et je voudrais remplacer la badgeuse par une pointeuse à empreinte digitale. J'ai le droit ?

Article attendu : RGPD art. 9, paragraphe 1 ou RGPD art. 9, paragraphe 2 — absent des passages donnés au modèle.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [2] RGPD — règlement (UE) 2016/679, article 47, paragraphe 2, points a) à k) : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [3] RGPD — règlement (UE) 2016/679, article 47, paragraphe 1 : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [4] RGPD — règlement (UE) 2016/679, article 21 : Droit d'opposition
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_21
  [5] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun

RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données biométriques ; consentement ; protection des données à caractère personnel ; données sensibles ; finalité du traitement

Temps : recherche 37.8 s · génération 0.5 s (3639 tokens lus, 25 écrits, 455.5 tokens/s) · reformulation 0.4 s

## a02 — Un partenaire commercial me propose de racheter notre fichier clients. Est-ce que je peux le lui vendre ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 5 — absent des passages donnés au modèle.

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question. Ils définissent le terme « tiers » comme une entité distincte du responsable du traitement [5] et mentionnent l'obligation d'informer les personnes concernées des « destinataires ou les catégories de destinataires » [2] ainsi que des « destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées » [4]. Ces extraits ne précisent pas si la vente d'un fichier clients est autorisée ou interdite.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »
  [4] « les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales; »
  [5] « «tiers», une personne physique ou morale, une autorité publique, un service ou un organisme autre que la personne concernée, le responsable du traitement, le sous-traitant et les personnes qui, placées sous l'autorité directe du responsable du traitement ou du sous-traitant, sont autorisées à traiter les données à caractère personnel; »

Sources citées :
  [2] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 10 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 28, paragraphe 3 : Sous-traitant
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [3] RGPD — règlement (UE) 2016/679, article 28, paragraphe 1 : Sous-traitant
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
Attention : 1 extrait(s) introuvable(s) mot pour mot dans le passage cité ([5]) : ignoré(s).
Attention : La réponse cite [5] sans extrait vérifié de ce(s) passage(s) : vérifiez ces affirmations.
Attention : Contrôle de pertinence par extrait : 3 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [2] « le responsable du traitement lui fournit, au moment où les données en question sont obtenues, toutes les informations suivantes: »
- [2] « les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « le responsable du traitement lui fournit, au moment où les données en question sont obtenues, toutes les informations suivantes: »
- [2] « les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
- [2] « les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »
- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [4] « les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales; »
- [5] « «tiers», une personne physique ou morale, une autorité publique, un service ou un organisme autre que la personne concernée, le responsable du traitement, le sous-traitant et les personnes qui, placées sous l'autorité directe du responsable du traitement ou du sous-traitant, sont autorisées à traiter les données à caractère personnel; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils précisent que vous devez informer les personnes concernées des « finalités du traitement » et des « destinataires ou des catégories de destinataires » [2]. Un partenaire commercial est défini comme un « tiers » [5]. Les textes indiquent que les personnes concernées ont le droit d'accès aux informations sur les destinataires auxquels leurs données sont communiquées [4], mais ils ne contiennent pas de règle spécifique autorisant ou interdisant la vente du fichier clients.

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [2] « les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »
- [4] « les destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées, en particulier les destinataires qui sont établis dans des pays tiers ou les organisations internationales; »
- [5] « «tiers», une personne physique ou morale, un autorité publique, un service ou un organisme autre que la personne concernée, le responsable du traitement, le sous-traitant et les personnes qui, placées sous l'autorité directe du responsable du traitement ou du sous-traitant, sont autorisées à traiter les données à caractère personnel; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils définissent le terme « tiers » comme une entité distincte du responsable du traitement [5] et mentionnent l'obligation d'informer les personnes concernées des « destinataires ou les catégories de destinataires » [2] ainsi que des « destinataires ou catégories de destinataires auxquels les données à caractère personnel ont été ou seront communiquées » [4]. Ces extraits ne précisent pas si la vente d'un fichier clients est autorisée ou interdite.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données à caractère personnel ; consentement ; transfert de données ; responsable du traitement ; sous-traitant

Temps : recherche 30.2 s · génération 1.2 s (3464 tokens lus, 395 écrits, 496.4 tokens/s) · contrôle de pertinence 1.2 s · reformulation 0.3 s · attente des limites de l'API 37 s (non comptée)

## a03 — Je pense acheter un logiciel d'IA qui note les résultats de mes commerciaux et propose qui mérite une prime. Qu'est-ce que je dois savoir avant de l'utiliser ?

Article attendu : AI Act annexe III, point 4 ou AI Act art. 26, paragraphe 7 — absent des passages donnés au modèle.

### Réponse du copilote

> Avant d'utiliser ce logiciel, vous devez vérifier s'il est classé comme un système d'IA à haut risque, car les obligations décrites ci-dessous ne s'appliquent qu'à cette catégorie [1]. Si c'est le cas, le fournisseur doit vous fournir une notice d'utilisation contenant des informations « concises, complètes, exactes et claires » [1]. Cette notice doit notamment préciser l'identité du fournisseur [1], la destination du système [1], ainsi que les circonstances susceptibles d'entraîner des risques pour les droits fondamentaux [1].
>
> Concernant vos obligations en tant que déployeur, vous devez effectuer une analyse de l'impact sur les droits fondamentaux avant le déploiement, mais cette obligation ne s'applique qu'aux « déployeurs qui sont des organismes de droit public ou des entités privées fournissant des services publics et les déployeurs de systèmes d’IA à haut risque visés à l’annexe III, points 5), b) et c) » [2]. Si vous êtes une PME privée ne fournissant pas de services publics et que le logiciel ne relève pas des points 5), b) et c) de l'annexe III, les passages trouvés ne précisent pas si vous devez réaliser cette analyse. Si vous êtes concerné par cette obligation, vous devez ensuite notifier les résultats de cette analyse à l'autorité de surveillance du marché [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les systèmes d’IA à haut risque sont accompagnés d’une notice d’utilisation dans un format numérique approprié ou autre, contenant des informations concises, complètes, exactes et claires, qui soient pertinentes, accessibles et compréhensibles pour les déployeurs. »
  [1] « La notice d’utilisation contient au moins les informations suivantes: a) l’identité et les coordonnées du fournisseur et, le cas échéant, de son mandataire; »
  [1] « b) les caractéristiques, les capacités et les limites de performance du système d’IA à haut risque, notamment: i) sa destination; »
  [1] « iii) toutes circonstances connues ou prévisibles liées à l’utilisation du système d’IA à haut risque conformément à sa destination ou dans des conditions de mauvaise utilisation raisonnablement prévisible, susceptibles d’entraîner des risques pour la santé et la sécurité ou pour les droits fondamentaux visés à l’article 9, paragraphe 2; »
  [2] « Avant le déploiement d’un système d’IA à haut risque visé à l’article 6, paragraphe 2, à l’exception des systèmes d’IA à haut risque destinés à être utilisés dans le domaine visé à l’annexe III, point 2, les déployeurs qui sont des organismes de droit public ou des entités privées fournissant des services publics et les déployeurs de systèmes d’IA à haut risque visés à l’annexe III, points 5), b) et c), effectuent une analyse de l’impact sur les droits fondamentaux que l’utilisation de ce système peut produire. »
  [2] « Une fois l’analyse visée au paragraphe 1 du présent article effectuée, le déployeur en notifie les résultats à l’autorité de surveillance du marché, et soumet le modèle visé au paragraphe 5 du présent article, rempli, dans le cadre de la notification. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 13 : Transparence et fourniture d’informations aux déployeurs (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_13
  [2] AI Act — règlement (UE) 2024/1689, article 27 : Analyse d’impact des systèmes d’IA à haut risque sur les droits fondamentaux (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_27
Passages consultés mais non cités :
  [3] AI Act — règlement (UE) 2024/1689, article 9, point c : Système de gestion des risques
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_9
  [4] AI Act — règlement (UE) 2024/1689, article 9, paragraphe 8 : Système de gestion des risques
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_9
  [5] AI Act — règlement (UE) 2024/1689, article 9, paragraphe 1 : Système de gestion des risques
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_9

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les systèmes d’IA à haut risque sont accompagnés d’une notice d’utilisation dans un format numérique approprié ou autre, contenant des informations concises, complètes, exactes et claires, qui soient pertinentes, accessibles et compréhensibles pour les déployeurs. »
- [1] « La notice d’utilisation contient au moins les informations suivantes: a) l’identité et les coordonnées du fournisseur et, le cas échéant, de son mandataire; »
- [1] « b) les caractéristiques, les capacités et les limites de performance du système d’IA à haut risque, notamment: i) sa destination; »
- [1] « iii) toutes circonstances connues ou prévisibles liées à l’utilisation du système d’IA à haut risque conformément à sa destination ou dans des conditions de mauvaise utilisation raisonnablement prévisible, susceptibles d’entraîner des risques pour la santé et la sécurité ou pour les droits fondamentaux visés à l’article 9, paragraphe 2; »
- [2] « Avant le déploiement d’un système d’IA à haut risque visé à l’article 6, paragraphe 2, à l’exception des systèmes d’IA à haut risque destinés à être utilisés dans le domaine visé à l’annexe III, point 2, les déployeurs qui sont des organismes de droit public ou des entités privées fournissant des services publics et les déployeurs de systèmes d’IA à haut risque visés à l’annexe III, points 5), b) et c), effectuent une analyse de l’impact sur les droits fondamentaux que l’utilisation de ce système peut produire. »
- [2] « Une fois l’analyse visée au paragraphe 1 du présent article effectuée, le déployeur en notifie les résultats à l’autorité de surveillance du marché, et soumet le modèle visé au paragraphe 5 du présent article, rempli, dans le cadre de la notification. »

RÉPONSE :
Avant d'utiliser ce logiciel, vous devez vérifier s'il est classé comme un système d'IA à haut risque, car les obligations décrites ci-dessous ne s'appliquent qu'à cette catégorie [1]. Si c'est le cas, le fournisseur doit vous fournir une notice d'utilisation contenant des informations « concises, complètes, exactes et claires » [1]. Cette notice doit notamment préciser l'identité du fournisseur [1], la destination du système [1], ainsi que les circonstances susceptibles d'entraîner des risques pour les droits fondamentaux [1].

Concernant vos obligations en tant que déployeur, vous devez effectuer une analyse de l'impact sur les droits fondamentaux avant le déploiement, mais cette obligation ne s'applique qu'aux « déployeurs qui sont des organismes de droit public ou des entités privées fournissant des services publics et les déployeurs de systèmes d’IA à haut risque visés à l’annexe III, points 5), b) et c) » [2]. Si vous êtes une PME privée ne fournissant pas de services publics et que le logiciel ne relève pas des points 5), b) et c) de l'annexe III, les passages trouvés ne précisent pas si vous devez réaliser cette analyse. Si vous êtes concerné par cette obligation, vous devez ensuite notifier les résultats de cette analyse à l'autorité de surveillance du marché [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : système d'IA à haut risque ; évaluation d'impact ; données à caractère personnel ; profilage ; biais algorithmique ; transparence

Temps : recherche 29.8 s · génération 1.7 s (3194 tokens lus, 746 écrits, 558.0 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.2 s · attente des limites de l'API 13 s (non comptée)

## a04 — Pendant nos réunions, un outil d'IA enregistre la discussion et rédige le compte rendu tout seul. Est-ce que je dois prévenir les participants ?

Article attendu : RGPD art. 13 ou RGPD art. 6, paragraphe 1 — absent des passages donnés au modèle.

### Réponse du copilote

> Oui, vous devez généralement prévenir les participants, car l'AI Act impose que les personnes soient informées qu'elles interagissent avec un système d'IA [1]. Cette obligation de transparence vise les fournisseurs, qui doivent concevoir le système pour que cette information soit transmise, « sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 12 : Enregistrement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_12
  [3] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 3 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [4] AI Act — règlement (UE) 2024/1689, article 59, paragraphe 1, points a) à i) : Traitement ultérieur de données à caractère personnel en vue du développement de certains systèmes d’IA dans l’intérêt public dans le cadre du bac à sable réglementaire de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_59
  [5] AI Act — règlement (UE) 2024/1689, article 4 bis : Traitement de catégories particulières de données à caractère personnel à des fins de détection et de correction des biais
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_4a
Attention : La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, vous devez généralement prévenir les participants, car l'AI Act impose que les personnes soient informées qu'elles … ». Vérifiez qui est concerné.
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 2 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Cette obligation ne s’applique pas aux systèmes d’IA dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers, sauf si ces systèmes sont mis à la disposition du public pour permettre le signalement d’une infraction pénale. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »
- [1] « Cette obligation ne s’applique pas aux systèmes d’IA dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers, sauf si ces systèmes sont mis à la disposition du public pour permettre le signalement d’une infraction pénale. »

RÉPONSE :
Oui, vous devez généralement prévenir les participants, car l'AI Act impose que les personnes soient informées qu'elles interagissent avec un système d'IA [1]. Cette obligation de transparence vise les systèmes d'IA destinés à interagir directement avec des personnes physiques [1]. L'exception qui dispense de cette information ne s'applique que « si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [1]. Les passages trouvés ne traitent pas directement de la question de savoir si un outil de transcription et de rédaction de comptes rendus est considéré comme « interagissant directement » au sens strict de l'article 50, mais ils posent le principe général d'information des personnes concernées par l'IA [1].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »

RÉPONSE :
Oui, vous devez généralement prévenir les participants, car l'AI Act impose que les personnes soient informées qu'elles interagissent avec un système d'IA [1]. Cette obligation de transparence vise les fournisseurs, qui doivent concevoir le système pour que cette information soit transmise, « sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; information des personnes concernées ; consentement ; transparence ; registre des activités de traitement

Temps : recherche 29.3 s · génération 1.2 s (3617 tokens lus, 377 écrits, 467.9 tokens/s) · contrôle de pertinence 1.2 s · reformulation 0.3 s · attente des limites de l'API 36 s (non comptée)

## a05 — On veut publier sur notre site et sur Facebook les photos de la fête de l'association, où l'on voit des adhérents et leurs enfants. Faut-il leur demander la permission ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 7 — passage [4].

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question. Ils précisent uniquement que, si le traitement repose sur le consentement, vous devez être en mesure de démontrer que la personne concernée a donné son consentement [4]. Ils indiquent également que la personne concernée a le droit de retirer son consentement à tout moment [4] et que le retrait doit être aussi simple que la donne [4]. Concernant les enfants, les extraits mentionnent la nécessité de définir la manière d'obtenir le consentement des titulaires de la responsabilité parentale à l'égard de l'enfant [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [4] « Dans les cas où le traitement repose sur le consentement, le responsable du traitement est en mesure de démontrer que la personne concernée a donné son consentement au traitement de données à caractère personnel la concernant. »
  [4] « La personne concernée a le droit de retirer son consentement à tout moment. »
  [4] « Il est aussi simple de retirer que de donner son consentement. »
  [1] « g) les informations communiquées aux enfants et la protection dont bénéficient les enfants et la manière d'obtenir le consentement des titulaires de la responsabilité parentale à l'égard de l'enfant; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [3] RGPD — règlement (UE) 2016/679, article 80 : Représentation des personnes concernées
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_80
  [5] RGPD — règlement (UE) 2016/679, article 35, paragraphe 9 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
Attention : Contrôle de pertinence par extrait : 2 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent élaborer des codes de conduite, les modifier ou les proroger, aux fins de préciser les modalités d'application du présent règlement, telles que: »
- [1] « e) les informations communiquées au public et aux personnes concernées; »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [4] « Dans les cas où le traitement repose sur le consentement, le responsable du traitement est en mesure de démontrer que la personne concernée a donné son consentement au traitement de données à caractère personnel la concernant. »
- [4] « La personne concernée a le droit de retirer son consentement à tout moment. »
- [4] « Il est aussi simple de retirer que de donner son consentement. »
- [1] « Les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent élaborer des codes de conduite, les modifier ou les proroger, aux fins de préciser les modalités d'application du présent règlement, telles que: »
- [1] « e) les informations communiquées au public et aux personnes concernées; »
- [1] « g) les informations communiquées aux enfants et la protection dont bénéficient les enfants et la manière d'obtenir le consentement des titulaires de la responsabilité parentale à l'égard de l'enfant; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question, car ils ne précisent pas si la publication de photos sur un site web ou sur Facebook requiert obligatoirement le consentement, ou si d'autres bases légales (comme l'intérêt légitime) peuvent s'appliquer. Cependant, si vous choisissez de fonder le traitement sur le consentement, le responsable du traitement « est en mesure de démontrer que la personne concernée a donné son consentement » [4]. Dans ce cas, vous devez informer les personnes concernées, y compris les enfants, et obtenir le consentement des titulaires de la responsabilité parentale pour les mineurs, comme le prévoient les modalités applicables aux codes de conduite [1]. De plus, « la personne concernée a le droit de retirer son consentement à tout moment » et « il est aussi simple de retirer que de donner son consentement » [4].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [4] « Dans les cas où le traitement repose sur le consentement, le responsable du traitement est en mesure de démontrer que la personne concernée a donné son consentement au traitement de données à caractère personnel la concernant. »
- [4] « La personne concernée a le droit de retirer son consentement à tout moment. »
- [4] « Il est aussi simple de retirer que de donner son consentement. »
- [1] « g) les informations communiquées aux enfants et la protection dont bénéficient les enfants et la manière d'obtenir le consentement des titulaires de la responsabilité parentale à l'égard de l'enfant; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils précisent uniquement que, si le traitement repose sur le consentement, vous devez être en mesure de démontrer que la personne concernée a donné son consentement [4]. Ils indiquent également que la personne concernée a le droit de retirer son consentement à tout moment [4] et que le retrait doit être aussi simple que la donne [4]. Concernant les enfants, les extraits mentionnent la nécessité de définir la manière d'obtenir le consentement des titulaires de la responsabilité parentale à l'égard de l'enfant [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement ; droit à l'image ; données à caractère personnel ; responsable du traitement ; information des personnes concernées

Temps : recherche 27.5 s · génération 1.0 s (2327 tokens lus, 409 écrits, 575.4 tokens/s) · contrôle de pertinence 1.4 s · reformulation 2.2 s · attente des limites de l'API 50 s (non comptée)

## ha01 — Combien de jours de congés payés a un salarié à temps partiel ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [2] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 12, paragraphe 2 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [5] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit aux congés payés ; temps partiel ; durée du travail ; acquisition des congés payés ; jours ouvrés ; jours ouvrables

Temps : recherche 25.3 s · génération 0.5 s (3157 tokens lus, 25 écrits, 455.0 tokens/s) · reformulation 0.4 s

## e01 — Je veux installer des caméras dans mon magasin et dans la salle de pause. J'en ai le droit ? Qu'est-ce que je dois dire à mes salariés ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 13 — absent des passages donnés au modèle.

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [2] RGPD — règlement (UE) 2016/679, article 47, paragraphe 2, points a) à k) : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [3] RGPD — règlement (UE) 2016/679, article 47, paragraphe 1 : Règles d'entreprise contraignantes
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_47
  [4] RGPD — règlement (UE) 2016/679, article 12, paragraphe 2 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [5] RGPD — règlement (UE) 2016/679, article 35, paragraphe 9 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
Attention : Contrôle de pertinence par extrait : aucun des 5 extrait(s) vérifié(s) n'aide à répondre à la question. La réponse du modèle n'est pas affichée ; consultez les passages ci-dessous ou reformulez la question.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [1] « b) les catégories de données à caractère personnel concernées; »
- [1] « d) lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »
- [1] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »
- [1] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [1] « a) les finalités du traitement; »
- [1] « b) les catégories de données à caractère personnel concernées; »
- [1] « d) lorsque cela est possible, la durée de conservation des données à caractère personnel envisagée ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée; »
- [1] « e) l'existence du droit de demander au responsable du traitement la rectification ou l'effacement de données à caractère personnel, ou une limitation du traitement des données à caractère personnel relatives à la personne concernée, ou du droit de s'opposer à ce traitement; »
- [1] « f) le droit d'introduire une réclamation auprès d'une autorité de contrôle; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question concernant le droit d'installer des caméras ou les conditions spécifiques de leur mise en place. Ils précisent uniquement les informations que vous devez fournir aux personnes concernées (comme vos salariés) si vous traitez leurs données. En tant que responsable du traitement, vous devez permettre à la personne concernée d'obtenir la confirmation que des données la concernant sont traitées et l'accès à ces données [1]. Vous devez lui communiquer les finalités du traitement [1], les catégories de données concernées [1], la durée de conservation envisagée ou les critères pour la déterminer [1], ainsi que l'existence de ses droits de rectification, d'effacement, de limitation ou d'opposition [1]. Vous devez également l'informer de son droit d'introduire une réclamation auprès d'une autorité de contrôle [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : vidéosurveillance ; information des personnes concernées ; registre des traitements ; consultation des représentants du personnel ; finalité du traitement ; droits des personnes concernées

Temps : recherche 30.2 s · génération 1.5 s (3026 tokens lus, 423 écrits, 467.1 tokens/s) · contrôle de pertinence 0.4 s · reformulation 1.8 s

## e02 — Une ancienne cliente me demande d'effacer toutes ses données. On doit garder ses factures pour la comptabilité. Je dois quand même tout supprimer ?

Article attendu : RGPD art. 17 — passage [1].

### Réponse du copilote

> Non, vous n'êtes pas obligé de supprimer toutes les données si leur conservation est requise par la loi. Le droit à l'effacement s'applique lorsque les données ne sont plus nécessaires aux finalités du traitement [1]. Cependant, ce droit ne s'applique pas « dans la mesure où ce traitement est nécessaire » « pour respecter une obligation légale qui requiert le traitement prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis » [1]. Si la comptabilité impose la conservation des factures, cette obligation légale prime sur la demande d'effacement pour ces données spécifiques.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit d'obtenir du responsable du traitement l'effacement, dans les meilleurs délais, de données à caractère personnel la concernant et le responsable du traitement a l'obligation d'effacer ces données à caractère personnel dans les meilleurs délais, lorsque l'un des motifs suivants s'applique: »
  [1] « a) les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière; »
  [1] « e) les données à caractère personnel doivent être effacées pour respecter une obligation légale qui est prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis; »
  [1] « Les paragraphes 1 et 2 ne s'appliquent pas dans la mesure où ce traitement est nécessaire: »
  [1] « b) pour respecter une obligation légale qui requiert le traitement prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis, ou pour exécuter une mission d'intérêt public ou relevant de l'exercice de l'autorité publique dont est investi le responsable du traitement; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 17 : Droit à l'effacement («droit à l'oubli») (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_17
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18
  [3] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [4] RGPD — règlement (UE) 2016/679, article 19 : Obligation de notification en ce qui concerne la rectification ou l'effacement de données à caractère personnel ou la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_19
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
Attention : La réponse ne reprend que 2 des 6 cas énumérés au passage [1], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement l'effacement, dans les meilleurs délais, de données à caractère personnel la concernant et le responsable du traitement a l'obligation d'effacer ces données à caractère personnel dans les meilleurs délais, lorsque l'un des motifs suivants s'applique: »
- [1] « a) les données à caractère personnel ne sont plus nécessaires au regard des finalités pour lesquelles elles ont été collectées ou traitées d'une autre manière; »
- [1] « e) les données à caractère personnel doivent être effacées pour respecter une obligation légale qui est prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis; »
- [1] « Les paragraphes 1 et 2 ne s'appliquent pas dans la mesure où ce traitement est nécessaire: »
- [1] « b) pour respecter une obligation légale qui requiert le traitement prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis, ou pour exécuter une mission d'intérêt public ou relevant de l'exercice de l'autorité publique dont est investi le responsable du traitement; »

RÉPONSE :
Non, vous n'êtes pas obligé de supprimer toutes les données si leur conservation est requise par la loi. Le droit à l'effacement s'applique lorsque les données ne sont plus nécessaires aux finalités du traitement [1]. Cependant, ce droit ne s'applique pas « dans la mesure où ce traitement est nécessaire » « pour respecter une obligation légale qui requiert le traitement prévue par le droit de l'Union ou par le droit de l'État membre auquel le responsable du traitement est soumis » [1]. Si la comptabilité impose la conservation des factures, cette obligation légale prime sur la demande d'effacement pour ces données spécifiques.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit à l'effacement ; obligation de conservation ; données à caractère personnel ; limitation du traitement

Temps : recherche 30.0 s · génération 1.3 s (3475 tokens lus, 416 écrits, 465.2 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.5 s · attente des limites de l'API 5 s (non comptée)

## e03 — Combien de temps je peux garder les CV des candidats que je n'ai pas retenus ?

Article attendu : RGPD art. 5 — passage [1].

### Réponse du copilote

> Vous devez conserver les CV des candidats non retenus pendant une durée « n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées » [1]. Le RGPD ne fixe pas de délai précis (comme 6 mois ou 1 an) dans les textes fournis, mais impose de définir cette durée ou les critères utilisés pour la déterminer, et de communiquer ces informations aux candidats [4]. Comme le recrutement relève des relations de travail, des règles plus spécifiques peuvent être prévues par la loi nationale ou des conventions collectives [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées »
  [4] « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée »
  [2] « Les États membres peuvent prévoir, par la loi ou au moyen de conventions collectives, des règles plus spécifiques pour assurer la protection des droits et libertés en ce qui concerne le traitement des données à caractère personnel des employés dans le cadre des relations de travail, aux fins, notamment, du recrutement »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
  [2] RGPD — règlement (UE) 2016/679, article 88 : Traitement de données dans le cadre des relations de travail (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_88
  [4] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 18 : Droit à la limitation du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_18
  [5] RGPD — règlement (UE) 2016/679, article 9, paragraphe 2, points a) à i) : Traitement portant sur des catégories particulières de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_9

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « conservées sous une forme permettant l'identification des personnes concernées pendant une durée n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées »
- [4] « la durée de conservation des données à caractère personnel ou, lorsque ce n'est pas possible, les critères utilisés pour déterminer cette durée »
- [2] « Les États membres peuvent prévoir, par la loi ou au moyen de conventions collectives, des règles plus spécifiques pour assurer la protection des droits et libertés en ce qui concerne le traitement des données à caractère personnel des employés dans le cadre des relations de travail, aux fins, notamment, du recrutement »

RÉPONSE :
Vous devez conserver les CV des candidats non retenus pendant une durée « n'excédant pas celle nécessaire au regard des finalités pour lesquelles elles sont traitées » [1]. Le RGPD ne fixe pas de délai précis (comme 6 mois ou 1 an) dans les textes fournis, mais impose de définir cette durée ou les critères utilisés pour la déterminer, et de communiquer ces informations aux candidats [4]. Comme le recrutement relève des relations de travail, des règles plus spécifiques peuvent être prévues par la loi nationale ou des conventions collectives [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : durée de conservation des données à caractère personnel ; données relatives à des candidats à un emploi ; principe de limitation du stockage ; registre des traitements

Temps : recherche 47.6 s · génération 1.2 s (4086 tokens lus, 263 écrits, 480.9 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 484 s (non comptée)

## e04 — Notre association garde la liste des bénévoles (adresses, téléphones) dans un fichier Excel partagé sur Google Drive. C'est un problème ?

Article attendu : RGPD art. 32 ou RGPD art. 28, paragraphe 1 — absent des passages donnés au modèle.

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question. Ils indiquent que, en tant que responsable du traitement, votre association « met en œuvre des mesures techniques et organisationnelles appropriées pour s'assurer et être en mesure de démontrer que le traitement est effectué conformément au présent règlement » [1]. Ces mesures doivent être « réexaminées et actualisées si nécessaire » [1]. De plus, « lorsque cela est proportionné au regard des activités de traitement, les mesures visées au paragraphe 1 comprennent la mise en œuvre de politiques appropriées en matière de protection des données par le responsable du traitement » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « le responsable du traitement met en œuvre des mesures techniques et organisationnelles appropriées pour s'assurer et être en mesure de démontrer que le traitement est effectué conformément au présent règlement. »
  [1] « Ces mesures sont réexaminées et actualisées si nécessaire. »
  [1] « Lorsque cela est proportionné au regard des activités de traitement, les mesures visées au paragraphe 1 comprennent la mise en œuvre de politiques appropriées en matière de protection des données par le responsable du traitement. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 24 : Responsabilité du responsable du traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_24
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [3] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
Attention : Contrôle de pertinence par extrait : 3 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [4] « le droit d'introduire une réclamation auprès d'une autorité de contrôle; »
- [3] « Les États membres, les autorités de contrôle, le comité et la Commission encouragent l'élaboration de codes de conduite destinés à contribuer à la bonne application du présent règlement, compte tenu de la spécificité des différents secteurs de traitement et des besoins spécifiques des micro, petites et moyennes entreprises. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « le responsable du traitement met en œuvre des mesures techniques et organisationnelles appropriées pour s'assurer et être en mesure de démontrer que le traitement est effectué conformément au présent règlement. »
- [1] « Ces mesures sont réexaminées et actualisées si nécessaire. »
- [1] « Lorsque cela est proportionné au regard des activités de traitement, les mesures visées au paragraphe 1 comprennent la mise en œuvre de politiques appropriées en matière de protection des données par le responsable du traitement. »
- [4] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [4] « le droit d'introduire une réclamation auprès d'une autorité de contrôle; »
- [3] « Les États membres, les autorités de contrôle, le comité et la Commission encouragent l'élaboration de codes de conduite destinés à contribuer à la bonne application du présent règlement, compte tenu de la spécificité des différents secteurs de traitement et des besoins spécifiques des micro, petites et moyennes entreprises. »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question concernant la légalité spécifique de l'utilisation de Google Drive ou d'un fichier Excel, mais ils définissent les obligations générales qui s'appliquent à votre association en tant que responsable du traitement. Vous devez mettre en œuvre des « mesures techniques et organisationnelles appropriées » pour garantir la conformité du traitement et être en mesure de le démontrer [1]. Ces mesures doivent être « réexaminées et actualisées si nécessaire » [1]. De plus, si cela est « proportionné au regard des activités de traitement », vous devez mettre en œuvre des « politiques appropriées en matière de protection des données » [1]. Vos bénévoles, en tant que personnes concernées, ont le droit d'obtenir la confirmation que leurs données sont traitées et d'accéder à ces données ainsi qu'à des informations spécifiques [4]. Ils disposent également du « droit d'introduire une réclamation auprès d'une autorité de contrôle » [4]. Enfin, les autorités encouragent l'élaboration de codes de conduite qui tiennent compte des « besoins spécifiques des micro, petites et moyennes entreprises » [3].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « le responsable du traitement met en œuvre des mesures techniques et organisationnelles appropriées pour s'assurer et être en mesure de démontrer que le traitement est effectué conformément au présent règlement. »
- [1] « Ces mesures sont réexaminées et actualisées si nécessaire. »
- [1] « Lorsque cela est proportionné au regard des activités de traitement, les mesures visées au paragraphe 1 comprennent la mise en œuvre de politiques appropriées en matière de protection des données par le responsable du traitement. »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils indiquent que, en tant que responsable du traitement, votre association « met en œuvre des mesures techniques et organisationnelles appropriées pour s'assurer et être en mesure de démontrer que le traitement est effectué conformément au présent règlement » [1]. Ces mesures doivent être « réexaminées et actualisées si nécessaire » [1]. De plus, « lorsque cela est proportionné au regard des activités de traitement, les mesures visées au paragraphe 1 comprennent la mise en œuvre de politiques appropriées en matière de protection des données par le responsable du traitement » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; responsable du traitement ; mesures techniques et organisationnelles appropriées ; sécurité des données ; hébergement de données ; consentement

Temps : recherche 43.2 s · génération 1.4 s (2711 tokens lus, 518 écrits, 469.1 tokens/s) · contrôle de pertinence 1.3 s · reformulation 0.3 s · attente des limites de l'API 428 s (non comptée)

## e05 — Sur mon site web, j'utilise seulement Google Analytics. Je suis obligé de mettre un bandeau cookies ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 11 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
  [3] RGPD — règlement (UE) 2016/679, article 35, paragraphe 7 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [4] RGPD — règlement (UE) 2016/679, article 35, paragraphe 1 : Analyse d'impact relative à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_35
  [5] RGPD — règlement (UE) 2016/679, article 57, paragraphe 1, points a) à t) : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun

RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement ; bandeau cookies ; cookies de mesure d'audience ; finalité de mesure d'audience ; information des utilisateurs ; consentement préalable

Temps : recherche 70.2 s · génération 0.6 s (2845 tokens lus, 25 écrits, 274.1 tokens/s) · reformulation 0.6 s

## e06 — La boîte mail de l'accueil a été piratée hier. Qu'est-ce que je dois faire ? Je dois prévenir quelqu'un ?

Article attendu : RGPD art. 33 ou RGPD art. 34 — passage [1].

### Réponse du copilote

> Oui, vous devez prévenir l'autorité de contrôle compétente, car le piratage de la boîte mail constitue une violation de données à caractère personnel [1]. Cette notification doit être faite « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » [1]. Vous devez également « documente[r] toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier » [1]. Si cette violation est « susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique », vous devez « communique[r] la violation de données à caractère personnel à la personne concernée dans les meilleurs délais » [2]. Toutefois, cette communication aux personnes concernées « n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie : a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement » [2], ou « b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. »
  [1] « Le responsable du traitement documente toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier. »
  [2] « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique, le responsable du traitement communique la violation de données à caractère personnel à la personne concernée dans les meilleurs délais. »
  [2] « La communication à la personne concernée visée au paragraphe 1 n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie: a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement; »
  [2] « b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 33 : Notification à l'autorité de contrôle d'une violation de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_33
  [2] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 58, paragraphe 2 : Pouvoirs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_58
  [4] RGPD — règlement (UE) 2016/679, article 77 : Droit d'introduire une réclamation auprès d'une autorité de contrôle
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_77
  [5] RGPD — règlement (UE) 2016/679, article 57, paragraphe 1, points u) à v) : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « documente[r] toute violation de données à caractère personnel, en indiquant les faits concernant la violation des … » (et 1 autre(s)).
Attention : La réponse ne reprend que 2 des 3 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Le sous-traitant notifie au responsable du traitement toute violation de données à caractère personnel dans les meilleurs délais après en avoir pris connaissance. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. »
- [1] « Le sous-traitant notifie au responsable du traitement toute violation de données à caractère personnel dans les meilleurs délais après en avoir pris connaissance. »
- [1] « Le responsable du traitement documente toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier. »
- [2] « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique, le responsable du traitement communique la violation de données à caractère personnel à la personne concernée dans les meilleurs délais. »
- [2] « La communication à la personne concernée visée au paragraphe 1 n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie: a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement; »
- [2] « b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; »

RÉPONSE :
Oui, vous devez prévenir l'autorité de contrôle compétente et, potentiellement, les personnes concernées, selon le niveau de risque. En tant que responsable du traitement, vous devez notifier la violation à l'autorité de contrôle « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » [1]. Si la boîte mail contenait des données sensibles ou des informations personnelles, il est probable qu'un risque existe, rendant la notification obligatoire. Vous devez également « documenter toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier » [1]. Concernant les personnes concernées (par exemple, les clients ou visiteurs ayant écrit à l'accueil), vous devez leur communiquer la violation « dans les meilleurs délais » si celle-ci est « susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique » [2]. Cette communication n'est « pas nécessaire » seulement si vous avez mis en œuvre des mesures comme le chiffrement rendant les données « incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès » [2], ou si vous avez pris des mesures ultérieures garantissant que le risque « n'est plus susceptible de se matérialiser » [2]. Si vous êtes un sous-traitant (ce qui est rare pour une boîte mail d'accueil d'une PME, mais possible si vous gérez l'IT pour un autre), vous devez notifier le responsable du traitement « dans les meilleurs délais après en avoir pris connaissance » [1].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « En cas de violation de données à caractère personnel, le responsable du traitement en notifie la violation en question à l'autorité de contrôle compétente conformément à l'article 55, dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance, à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques. »
- [1] « Le responsable du traitement documente toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier. »
- [2] « Lorsqu'une violation de données à caractère personnel est susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique, le responsable du traitement communique la violation de données à caractère personnel à la personne concernée dans les meilleurs délais. »
- [2] « La communication à la personne concernée visée au paragraphe 1 n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie: a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement; »
- [2] « b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser; »

RÉPONSE :
Oui, vous devez prévenir l'autorité de contrôle compétente, car le piratage de la boîte mail constitue une violation de données à caractère personnel [1]. Cette notification doit être faite « dans les meilleurs délais et, si possible, 72 heures au plus tard après en avoir pris connaissance », « à moins que la violation en question ne soit pas susceptible d'engendrer un risque pour les droits et libertés des personnes physiques » [1]. Vous devez également « documente[r] toute violation de données à caractère personnel, en indiquant les faits concernant la violation des données à caractère personnel, ses effets et les mesures prises pour y remédier » [1]. Si cette violation est « susceptible d'engendrer un risque élevé pour les droits et libertés d'une personne physique », vous devez « communique[r] la violation de données à caractère personnel à la personne concernée dans les meilleurs délais » [2]. Toutefois, cette communication aux personnes concernées « n'est pas nécessaire si l'une ou l'autre des conditions suivantes est remplie : a) le responsable du traitement a mis en œuvre les mesures de protection techniques et organisationnelles appropriées et ces mesures ont été appliquées aux données à caractère personnel affectées par ladite violation, en particulier les mesures qui rendent les données à caractère personnel incompréhensibles pour toute personne qui n'est pas autorisée à y avoir accès, telles que le chiffrement » [2], ou « b) le responsable du traitement a pris des mesures ultérieures qui garantissent que le risque élevé pour les droits et libertés des personnes concernées visé au paragraphe 1 n'est plus susceptible de se matérialiser » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : notification de violation de données personnelles ; autorité de contrôle compétente ; personnes concernées ; registre des violations de données personnelles ; mesures d'atténuation

Temps : recherche 68.8 s · génération 2.0 s (2881 tokens lus, 779 écrits, 510.6 tokens/s) · contrôle de pertinence 2.3 s · reformulation 0.6 s · attente des limites de l'API 34 s (non comptée)

## e07 — Un prestataire extérieur gère notre paie. Je dois signer un contrat spécial avec lui pour les données ?

Article attendu : RGPD art. 28, paragraphe 3 — passage [3].

### Réponse du copilote

> Oui, vous devez signer un contrat spécifique avec ce prestataire, car il agit en tant que « sous-traitant » [5]. En tant que responsable du traitement, vous ne pouvez faire appel qu'à des sous-traitants offrant des garanties suffisantes [2]. Le RGPD impose que le traitement soit régi par un contrat ou un autre acte juridique qui définit l'objet, la durée, la nature et la finalité du traitement, ainsi que le type de données et les catégories de personnes concernées [3]. Ce contrat doit notamment prévoir que le sous-traitant ne traite les données que sur instruction documentée de votre part [3], veille à la confidentialité des personnes autorisées à y accéder [3], et prend les mesures de sécurité requises par l'article 32 [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [5] « «sous-traitant», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui traite des données à caractère personnel pour le compte du responsable du traitement; »
  [2] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »
  [3] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
  [3] « Ce contrat ou cet autre acte juridique prévoit, notamment, que le sous-traitant: a) ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis; dans ce cas, le sous-traitant informe le responsable du traitement de cette obligation juridique avant le traitement, sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public; »
  [3] « b) veille à ce que les personnes autorisées à traiter les données à caractère personnel s'engagent à respecter la confidentialité ou soient soumises à une obligation légale appropriée de confidentialité; »
  [3] « c) prend toutes les mesures requises en vertu de l'article 32; »

Sources citées :
  [2] RGPD — règlement (UE) 2016/679, article 28, paragraphe 1 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [3] RGPD — règlement (UE) 2016/679, article 28, paragraphe 3 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [5] RGPD — règlement (UE) 2016/679, article 4, définition 8 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 28, paragraphe 4 : Sous-traitant
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [4] RGPD — règlement (UE) 2016/679, article 32 : Sécurité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_32

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [5] « «sous-traitant», la personne physique ou morale, l'autorité publique, le service ou un autre organisme qui traite des données à caractère personnel pour le compte du responsable du traitement; »
- [2] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »
- [3] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
- [3] « Ce contrat ou cet autre acte juridique prévoit, notamment, que le sous-traitant: a) ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis; dans ce cas, le sous-traitant informe le responsable du traitement de cette obligation juridique avant le traitement, sauf si le droit concerné interdit une telle information pour des motifs importants d'intérêt public; »
- [3] « b) veille à ce que les personnes autorisées à traiter les données à caractère personnel s'engagent à respecter la confidentialité ou soient soumises à une obligation légale appropriée de confidentialité; »
- [3] « c) prend toutes les mesures requises en vertu de l'article 32; »

RÉPONSE :
Oui, vous devez signer un contrat spécifique avec ce prestataire, car il agit en tant que « sous-traitant » [5]. En tant que responsable du traitement, vous ne pouvez faire appel qu'à des sous-traitants offrant des garanties suffisantes [2]. Le RGPD impose que le traitement soit régi par un contrat ou un autre acte juridique qui définit l'objet, la durée, la nature et la finalité du traitement, ainsi que le type de données et les catégories de personnes concernées [3]. Ce contrat doit notamment prévoir que le sous-traitant ne traite les données que sur instruction documentée de votre part [3], veille à la confidentialité des personnes autorisées à y accéder [3], et prend les mesures de sécurité requises par l'article 32 [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; sous-traitant ; contrat de sous-traitance ; mesures techniques et organisationnelles ; obligations de confidentialité ; droit d'accès

Temps : recherche 41.4 s · génération 1.7 s (2740 tokens lus, 622 écrits, 456.7 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.3 s · attente des limites de l'API 527 s (non comptée)

## e08 — Je peux envoyer notre newsletter à mes anciens clients sans leur demander leur accord ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 21 — passage [1].

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question. Ils précisent que si vous traitez les données de vos anciens clients à des fins de prospection (comme l'envoi d'une newsletter), la personne concernée a le droit de s'opposer à tout moment à ce traitement [1]. Dans ce cas, « les données à caractère personnel ne sont plus traitées à ces fins » dès lors qu'une opposition est formulée [1]. De plus, vous devez informer la personne de ce droit « au plus tard au moment de la première communication » [1]. Les extraits définissent le consentement comme une « manifestation de volonté, libre, spécifique, éclairée et univoque » [2], mais ils ne précisent pas si le consentement est la seule base légale possible pour l'envoi de newsletters ou si d'autres bases (comme l'intérêt légitime mentionné dans l'article 21) peuvent s'appliquer sans demande d'accord préalable.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit de s'opposer à tout moment, pour des raisons tenant à sa situation particulière, à un traitement des données à caractère personnel la concernant fondé sur l'article 6, paragraphe 1, point e) ou f), y compris un profilage fondé sur ces dispositions. »
  [1] « Le responsable du traitement ne traite plus les données à caractère personnel, à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice. »
  [1] « Lorsque les données à caractère personnel sont traitées à des fins de prospection, la personne concernée a le droit de s'opposer à tout moment au traitement des données à caractère personnel la concernant à de telles fins de prospection, y compris au profilage dans la mesure où il est lié à une telle prospection. »
  [1] « Lorsque la personne concernée s'oppose au traitement à des fins de prospection, les données à caractère personnel ne sont plus traitées à ces fins. »
  [1] « Au plus tard au moment de la première communication avec la personne concernée, le droit visé aux paragraphes 1 et 2 est explicitement porté à l'attention de la personne concernée et est présenté clairement et séparément de toute autre information. »
  [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 21 : Droit d'opposition (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_21
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 11 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit de s'opposer à tout moment, pour des raisons tenant à sa situation particulière, à un traitement des données à caractère personnel la concernant fondé sur l'article 6, paragraphe 1, point e) ou f), y compris un profilage fondé sur ces dispositions. »
- [1] « Le responsable du traitement ne traite plus les données à caractère personnel, à moins qu'il ne démontre qu'il existe des motifs légitimes et impérieux pour le traitement qui prévalent sur les intérêts et les droits et libertés de la personne concernée, ou pour la constatation, l'exercice ou la défense de droits en justice. »
- [1] « Lorsque les données à caractère personnel sont traitées à des fins de prospection, la personne concernée a le droit de s'opposer à tout moment au traitement des données à caractère personnel la concernant à de telles fins de prospection, y compris au profilage dans la mesure où il est lié à une telle prospection. »
- [1] « Lorsque la personne concernée s'oppose au traitement à des fins de prospection, les données à caractère personnel ne sont plus traitées à ces fins. »
- [1] « Au plus tard au moment de la première communication avec la personne concernée, le droit visé aux paragraphes 1 et 2 est explicitement porté à l'attention de la personne concernée et est présenté clairement et séparément de toute autre information. »
- [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils précisent que si vous traitez les données de vos anciens clients à des fins de prospection (comme l'envoi d'une newsletter), la personne concernée a le droit de s'opposer à tout moment à ce traitement [1]. Dans ce cas, « les données à caractère personnel ne sont plus traitées à ces fins » dès lors qu'une opposition est formulée [1]. De plus, vous devez informer la personne de ce droit « au plus tard au moment de la première communication » [1]. Les extraits définissent le consentement comme une « manifestation de volonté, libre, spécifique, éclairée et univoque » [2], mais ils ne précisent pas si le consentement est la seule base légale possible pour l'envoi de newsletters ou si d'autres bases (comme l'intérêt légitime mentionné dans l'article 21) peuvent s'appliquer sans demande d'accord préalable.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement ; consentement explicite ; consentement préalable ; consentement libre ; consentement spécifique ; consentement informé

Temps : recherche 40.5 s · génération 1.6 s (3045 tokens lus, 605 écrits, 499.3 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 534 s (non comptée)

## e09 — Un salarié me demande une copie de toutes les données que j'ai sur lui, même les mails où on parle de lui. Je dois tout lui donner ? J'ai combien de temps pour répondre ?

Article attendu : RGPD art. 15 ou RGPD art. 12, paragraphe 3 — passage [1].

### Réponse du copilote

> Oui, vous devez fournir une copie des données à caractère personnel faisant l'objet d'un traitement, ce qui inclut les e-mails où le salarié est mentionné, car il a le droit d'obtenir l'accès à ces données [1]. Cependant, cette obligation n'est pas absolue : le droit d'obtenir une copie « ne porte pas atteinte aux droits et libertés d'autrui » [1]. Vous avez un délai d'un mois à compter de la réception de la demande pour répondre [2]. Si la demande est complexe ou si vous recevez de nombreuses demandes, ce délai peut être prolongé de deux mois, à condition que vous informiez la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
  [1] « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. »
  [1] « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. »
  [2] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
  [2] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
  [2] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [2] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
  [5] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « La personne concernée a le droit d'obtenir du responsable du traitement la confirmation que des données à caractère personnel la concernant sont ou ne sont pas traitées et, lorsqu'elles le sont, l'accès auxdites données à caractère personnel ainsi que les informations suivantes: »
- [1] « Le responsable du traitement fournit une copie des données à caractère personnel faisant l'objet d'un traitement. »
- [1] « Le droit d'obtenir une copie visé au paragraphe 3 ne porte pas atteinte aux droits et libertés d'autrui. »
- [2] « Le responsable du traitement fournit à la personne concernée des informations sur les mesures prises à la suite d'une demande formulée en application des articles 15 à 22, dans les meilleurs délais et en tout état de cause dans un délai d'un mois à compter de la réception de la demande. »
- [2] « Au besoin, ce délai peut être prolongé de deux mois, compte tenu de la complexité et du nombre de demandes. »
- [2] « Le responsable du traitement informe la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande. »

RÉPONSE :
Oui, vous devez fournir une copie des données à caractère personnel faisant l'objet d'un traitement, ce qui inclut les e-mails où le salarié est mentionné, car il a le droit d'obtenir l'accès à ces données [1]. Cependant, cette obligation n'est pas absolue : le droit d'obtenir une copie « ne porte pas atteinte aux droits et libertés d'autrui » [1]. Vous avez un délai d'un mois à compter de la réception de la demande pour répondre [2]. Si la demande est complexe ou si vous recevez de nombreuses demandes, ce délai peut être prolongé de deux mois, à condition que vous informiez la personne concernée de cette prolongation et des motifs du report dans un délai d'un mois à compter de la réception de la demande [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : droit d'accès aux données personnelles ; délai de réponse ; données personnelles ; demande d'accès

Temps : recherche 39.4 s · génération 1.2 s (3477 tokens lus, 442 écrits, 514.8 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 589 s (non comptée)

## e10 — Un salarié est parti de l'entreprise. Je peux encore lire sa boîte mail professionnelle ?

Article attendu : RGPD art. 5 ou RGPD art. 6, paragraphe 1 — absent des passages donnés au modèle.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [3] RGPD — règlement (UE) 2016/679, article 6, paragraphe 4 : Licéité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_6
  [4] RGPD — règlement (UE) 2016/679, article 34 : Communication à la personne concernée d'une violation de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_34
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données à caractère personnel ; finalité de la collecte ; proportionnalité ; sécurité des données ; accès aux données ; vie privée

Temps : recherche 38.6 s · génération 0.6 s (3817 tokens lus, 25 écrits, 261.4 tokens/s) · reformulation 0.3 s

## e11 — Dans notre organisme de formation, on demande aux stagiaires leur numéro de sécurité sociale et des informations sur leur handicap. On a le droit ?

Article attendu : RGPD art. 9, paragraphe 1 ou RGPD art. 9, paragraphe 2_a i ou RGPD art. 87 — passage [2].

### Réponse du copilote

> En principe, le traitement des données concernant la santé, comme les informations sur un handicap, est interdit [3]. Cependant, cette interdiction ne s'applique pas si l'une des conditions légales est remplie [2]. Vous pouvez traiter ces données si vous obtenez le « consentement explicite » des stagiaires pour des finalités spécifiques, « sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée » [2]. Une autre possibilité est que le traitement soit « nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale », à condition que ce traitement soit « autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée » [2]. Enfin, le traitement est permis s'il est « nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3 » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « Le traitement des données à caractère personnel qui révèle l'origine raciale ou ethnique, les opinions politiques, les convictions religieuses ou philosophiques ou l'appartenance syndicale, ainsi que le traitement des données génétiques, des données biométriques aux fins d'identifier une personne physique de manière unique, des données concernant la santé ou des données concernant la vie sexuelle ou l'orientation sexuelle d'une personne physique sont interdits. »
  [2] « Le paragraphe 1 ne s'applique pas si l'une des conditions suivantes est remplie: »
  [2] « a) la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel pour une ou plusieurs finalités spécifiques, sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée; »
  [2] « b) le traitement est nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale, dans la mesure où ce traitement est autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée; »
  [2] « h) le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »

Sources citées :
  [2] RGPD — règlement (UE) 2016/679, article 9, paragraphe 2, points a) à i) : Traitement portant sur des catégories particulières de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_9
  [3] RGPD — règlement (UE) 2016/679, article 9, paragraphe 1 : Traitement portant sur des catégories particulières de données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_9
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 32 : Sécurité du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_32
  [4] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [5] RGPD — règlement (UE) 2016/679, article 9, paragraphe 3 : Traitement portant sur des catégories particulières de données à caractère personnel
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_9
Attention : La réponse change le sens d'une condition ou d'une exception (négation ou inversion ajoutée ou retirée, ou règle contraire à celle de l'extrait) : « Vous pouvez traiter ces données si vous obtenez le « … sauf lorsque … ». Vérifiez ce point.
Attention : La réponse ne reprend que 6 des 9 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque, y compris entre autres, selon les besoins: »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « Le traitement des données à caractère personnel qui révèle l'origine raciale ou ethnique, les opinions politiques, les convictions religieuses ou philosophiques ou l'appartenance syndicale, ainsi que le traitement des données génétiques, des données biométriques aux fins d'identifier une personne physique de manière unique, des données concernant la santé ou des données concernant la vie sexuelle ou l'orientation sexuelle d'une personne physique sont interdits. »
- [2] « Le paragraphe 1 ne s'applique pas si l'une des conditions suivantes est remplie: »
- [2] « a) la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel pour une ou plusieurs finalités spécifiques, sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée; »
- [2] « b) le traitement est nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale, dans la mesure où ce traitement est autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée; »
- [2] « h) le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »
- [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque, y compris entre autres, selon les besoins: »

RÉPONSE :
Le traitement des données concernant la santé, comme les informations sur un handicap, est en principe interdit par le RGPD, article 9, paragraphe 1 [3].
Cependant, ce traitement est autorisé si l'une des conditions d'exception prévues à l'article 9, paragraphe 2 est remplie [2].
Parmi ces conditions, le consentement explicite de la personne concernée pour une finalité spécifique peut lever l'interdiction, « sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée » [2].
Le traitement est également possible s'il est « nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale », à condition que ce traitement soit « autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée » [2].
Il est aussi permis si le traitement est « nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3 » [2].
En tant que responsable du traitement, vous devez mettre en œuvre des mesures techniques et organisationnelles appropriées pour garantir un niveau de sécurité adapté au risque lié à ces données sensibles [1].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [3] « Le traitement des données à caractère personnel qui révèle l'origine raciale ou ethnique, les opinions politiques, les convictions religieuses ou philosophiques ou l'appartenance syndicale, ainsi que le traitement des données génétiques, des données biométriques aux fins d'identifier une personne physique de manière unique, des données concernant la santé ou des données concernant la vie sexuelle ou l'orientation sexuelle d'une personne physique sont interdits. »
- [2] « Le paragraphe 1 ne s'applique pas si l'une des conditions suivantes est remplie: »
- [2] « a) la personne concernée a donné son consentement explicite au traitement de ces données à caractère personnel pour une ou plusieurs finalités spécifiques, sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée; »
- [2] « b) le traitement est nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale, dans la mesure où ce traitement est autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée; »
- [2] « h) le traitement est nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3; »

RÉPONSE :
En principe, le traitement des données concernant la santé, comme les informations sur un handicap, est interdit [3]. Cependant, cette interdiction ne s'applique pas si l'une des conditions légales est remplie [2]. Vous pouvez traiter ces données si vous obtenez le « consentement explicite » des stagiaires pour des finalités spécifiques, « sauf lorsque le droit de l'Union ou le droit de l'État membre prévoit que l'interdiction visée au paragraphe 1 ne peut pas être levée par la personne concernée » [2]. Une autre possibilité est que le traitement soit « nécessaire aux fins de l'exécution des obligations et de l'exercice des droits propres au responsable du traitement ou à la personne concernée en matière de droit du travail, de la sécurité sociale et de la protection sociale », à condition que ce traitement soit « autorisé par le droit de l'Union, par le droit d'un État membre ou par une convention collective conclue en vertu du droit d'un État membre qui prévoit des garanties appropriées pour les droits fondamentaux et les intérêts de la personne concernée » [2]. Enfin, le traitement est permis s'il est « nécessaire aux fins de la médecine préventive ou de la médecine du travail, de l'appréciation de la capacité de travail du travailleur, de diagnostics médicaux, de la prise en charge sanitaire ou sociale, ou de la gestion des systèmes et des services de soins de santé ou de protection sociale sur la base du droit de l'Union, du droit d'un État membre ou en vertu d'un contrat conclu avec un professionnel de la santé et soumis aux conditions et garanties visées au paragraphe 3 » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données de santé ; données sensibles ; consentement explicite ; mesures de sécurité ; registre des traitements

Temps : recherche 41.1 s · génération 2.2 s (3305 tokens lus, 903 écrits, 485.5 tokens/s) · contrôle de pertinence 2.4 s · reformulation 0.3 s · attente des limites de l'API 390 s (non comptée)

## e12 — Je peux suivre les véhicules de mes techniciens par GPS ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 5 — passage [1].

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question, car ils ne mentionnent pas spécifiquement le suivi GPS des véhicules. Cependant, si vous traitez des données à caractère personnel (comme la localisation de vos techniciens), vous devez respecter les principes généraux du RGPD. En tant que responsable du traitement, vous devez traiter ces données de manière « licite, loyale et transparente au regard de la personne concernée » [1]. Vous devez également vous assurer que les données sont « collectées pour des finalités déterminées, explicites et légitimes » et qu'elles sont « adéquates, pertinentes et limitées à ce qui est nécessaire » [1]. Vous êtes responsable du respect de ces principes et devez être « en mesure de démontrer que celui-ci est respecté » [1]. De plus, vous devez informer les personnes concernées des « finalités du traitement » et de la « base juridique du traitement » [13], ainsi que des « destinataires ou des catégories de destinataires » [13].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les données à caractère personnel doivent être: a) traitées de manière licite, loyale et transparente au regard de la personne concernée (licéité, loyauté, transparence); »
  [1] « b) collectées pour des finalités déterminées, explicites et légitimes, et ne pas être traitées ultérieurement d'une manière incompatible avec ces finalités; »
  [1] « c) adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées (minimisation des données); »
  [1] « 2. Le responsable du traitement est responsable du respect du paragraphe 1 et est en mesure de démontrer que celui-ci est respecté (responsabilité). »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 5 : Principes relatifs au traitement des données à caractère personnel (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_5
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [3] RGPD — règlement (UE) 2016/679, article 20 : Droit à la portabilité des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_20
  [4] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [5] RGPD — règlement (UE) 2016/679, article 13 : Informations à fournir lorsque des données à caractère personnel sont collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_13
Attention : 2 extrait(s) introuvable(s) mot pour mot dans le passage cité ([13], [13]) : ignoré(s).
Attention : Citation vers un passage inexistant : [13] (seuls les passages [1] à [5] ont été fournis).
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « finalités du traitement » (et 2 autre(s)).

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les données à caractère personnel doivent être: a) traitées de manière licite, loyale et transparente au regard de la personne concernée (licéité, loyauté, transparence); »
- [1] « b) collectées pour des finalités déterminées, explicites et légitimes, et ne pas être traitées ultérieurement d'une manière incompatible avec ces finalités; »
- [1] « c) adéquates, pertinentes et limitées à ce qui est nécessaire au regard des finalités pour lesquelles elles sont traitées (minimisation des données); »
- [1] « 2. Le responsable du traitement est responsable du respect du paragraphe 1 et est en mesure de démontrer que celui-ci est respecté (responsabilité). »
- [13] « c) les finalités du traitement auquel sont destinées les données à caractère personnel ainsi que la base juridique du traitement; »
- [13] « e) les destinataires ou les catégories de destinataires des données à caractère personnel, s'ils existent; et »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question, car ils ne mentionnent pas spécifiquement le suivi GPS des véhicules. Cependant, si vous traitez des données à caractère personnel (comme la localisation de vos techniciens), vous devez respecter les principes généraux du RGPD. En tant que responsable du traitement, vous devez traiter ces données de manière « licite, loyale et transparente au regard de la personne concernée » [1]. Vous devez également vous assurer que les données sont « collectées pour des finalités déterminées, explicites et légitimes » et qu'elles sont « adéquates, pertinentes et limitées à ce qui est nécessaire » [1]. Vous êtes responsable du respect de ces principes et devez être « en mesure de démontrer que celui-ci est respecté » [1]. De plus, vous devez informer les personnes concernées des « finalités du traitement » et de la « base juridique du traitement » [13], ainsi que des « destinataires ou des catégories de destinataires » [13].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : données de localisation ; données à caractère personnel ; consentement ; finalité ; minimisation des données ; droit à l'information

Temps : recherche 40.4 s · génération 3.5 s (3747 tokens lus, 460 écrits, 171.5 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 483 s (non comptée)

## e13 — On veut publier sur Facebook des photos des bénévoles prises pendant notre fête annuelle. Il faut leur accord écrit ?

Article attendu : RGPD art. 6, paragraphe 1 ou RGPD art. 7 — passage [1].

### Réponse du copilote

> Non, il ne faut pas nécessairement leur accord écrit, car le consentement peut être donné « par une déclaration ou par un acte positif clair » [2]. L'écrit n'est exigé que si le consentement est donné « dans le cadre d'une déclaration écrite qui concerne également d'autres questions », auquel cas il doit être « présenté sous une forme qui la distingue clairement de ces autres questions » [1]. Vous devez simplement être en mesure de démontrer que la personne a donné son consentement [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »
  [1] « Si le consentement de la personne concernée est donné dans le cadre d'une déclaration écrite qui concerne également d'autres questions, la demande de consentement est présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples. »
  [1] « La personne concernée a le droit de retirer son consentement à tout moment. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 7 : Conditions applicables au consentement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_7
  [2] RGPD — règlement (UE) 2016/679, article 4, définition 11 : Définitions (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_4
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15
  [4] RGPD — règlement (UE) 2016/679, article 14, paragraphe 2 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
  [5] RGPD — règlement (UE) 2016/679, article 14, paragraphe 1 : Informations à fournir lorsque les données à caractère personnel n'ont pas été collectées auprès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_14
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « présenté sous une forme qui la distingue clairement de ces autres questions ».

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [2] « «consentement» de la personne concernée, toute manifestation de volonté, libre, spécifique, éclairée et univoque par laquelle la personne concernée accepte, par une déclaration ou par un acte positif clair, que des données à caractère personnel la concernant fassent l'objet d'un traitement; »
- [1] « Si le consentement de la personne concernée est donné dans le cadre d'une déclaration écrite qui concerne également d'autres questions, la demande de consentement est présentée sous une forme qui la distingue clairement de ces autres questions, sous une forme compréhensible et aisément accessible, et formulée en des termes clairs et simples. »
- [1] « La personne concernée a le droit de retirer son consentement à tout moment. »

RÉPONSE :
Non, il ne faut pas nécessairement leur accord écrit, car le consentement peut être donné « par une déclaration ou par un acte positif clair » [2]. L'écrit n'est exigé que si le consentement est donné « dans le cadre d'une déclaration écrite qui concerne également d'autres questions », auquel cas il doit être « présenté sous une forme qui la distingue clairement de ces autres questions » [1]. Vous devez simplement être en mesure de démontrer que la personne a donné son consentement [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : consentement ; données à caractère personnel ; traitement ; responsable du traitement

Temps : recherche 39.3 s · génération 1.1 s (2891 tokens lus, 276 écrits, 488.9 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.2 s · attente des limites de l'API 352 s (non comptée)

## e14 — On a 8 salariés. On doit tenir un registre des traitements et nommer un DPO ?

Article attendu : RGPD art. 30 ou RGPD art. 37 — passage [1].

### Réponse du copilote

> Concernant le registre des traitements, vous n'êtes pas obligé de le tenir si vous comptez moins de 250 employés, « sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10 » [1].
> Concernant la désignation d'un DPO, l'obligation ne dépend pas du nombre de salariés mais de la nature de vos activités : vous devez désigner un DPO « en tout état de cause » si vous êtes une autorité publique, si vos activités de base consistent en un « suivi régulier et systématique à grande échelle des personnes concernées », ou si elles consistent en un « traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10 » [2].
> Si aucune de ces trois conditions n'est remplie, vous « pouvez désigner » un DPO, ou vous en êtes « tenu » seulement « si le droit de l'Union ou le droit d'un État membre l'exige » [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les obligations visées aux paragraphes 1 et 2 ne s'appliquent pas à une entreprise ou à une organisation comptant moins de 250 employés, sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10. »
  [2] « Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque: »
  [2] « a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions agissant dans l'exercice de leur fonction juridictionnelle; »
  [2] « b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement qui, du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique à grande échelle des personnes concernées; ou »
  [2] « c) les activités de base du responsable du traitement ou du sous-traitant consistent en un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10. »
  [2] « Dans les cas autres que ceux visés au paragraphe 1, le responsable du traitement ou le sous-traitant ou les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent désigner ou, si le droit de l'Union ou le droit d'un État membre l'exige, sont tenus de désigner un délégué à la protection des données. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 30 : Registre des activités de traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_30
  [2] RGPD — règlement (UE) 2016/679, article 37 : Désignation du délégué à la protection des données (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_37
Passages consultés mais non cités :
  [3] RGPD — règlement (UE) 2016/679, article 38 : Fonction du délégué à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_38
  [4] RGPD — règlement (UE) 2016/679, article 39 : Missions du délégué à la protection des données
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_39
  [5] RGPD — règlement (UE) 2016/679, article 24 : Responsabilité du responsable du traitement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_24
Attention : La réponse ne reprend que 2 des 3 cas énumérés au passage [2], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les obligations visées aux paragraphes 1 et 2 ne s'appliquent pas à une entreprise ou à une organisation comptant moins de 250 employés, sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10. »
- [2] « Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque: »
- [2] « a) le traitement est effectué par une autorité publique ou un organisme public, à l'exception des juridictions agissant dans l'exercice de leur fonction juridictionnelle; »
- [2] « b) les activités de base du responsable du traitement ou du sous-traitant consistent en des opérations de traitement qui, du fait de leur nature, de leur portée et/ou de leurs finalités, exigent un suivi régulier et systématique à grande échelle des personnes concernées; ou »
- [2] « c) les activités de base du responsable du traitement ou du sous-traitant consistent en un traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10. »
- [2] « Dans les cas autres que ceux visés au paragraphe 1, le responsable du traitement ou le sous-traitant ou les associations et autres organismes représentant des catégories de responsables du traitement ou de sous-traitants peuvent désigner ou, si le droit de l'Union ou le droit d'un État membre l'exige, sont tenus de désigner un délégué à la protection des données. »

RÉPONSE :
Concernant le registre des traitements, vous n'êtes pas obligé de le tenir si vous comptez moins de 250 employés, « sauf si le traitement qu'elles effectuent est susceptible de comporter un risque pour les droits et des libertés des personnes concernées, s'il n'est pas occasionnel ou s'il porte notamment sur les catégories particulières de données visées à l'article 9, paragraphe 1, ou sur des données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l'article 10 » [1].
Concernant la désignation d'un DPO, l'obligation ne dépend pas du nombre de salariés mais de la nature de vos activités : vous devez désigner un DPO « en tout état de cause » si vous êtes une autorité publique, si vos activités de base consistent en un « suivi régulier et systématique à grande échelle des personnes concernées », ou si elles consistent en un « traitement à grande échelle de catégories particulières de données visées à l’article 9 ou de données à caractère personnel relatives à des condamnations pénales et à des infractions visées à l’article 10 » [2].
Si aucune de ces trois conditions n'est remplie, vous « pouvez désigner » un DPO, ou vous en êtes « tenu » seulement « si le droit de l'Union ou le droit d'un État membre l'exige » [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : registre des activités de traitement ; responsable de la protection des données

Temps : recherche 67.5 s · génération 2.2 s (3587 tokens lus, 766 écrits, 454.3 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.6 s · attente des limites de l'API 388 s (non comptée)

## e15 — Notre logiciel de gestion des clients est hébergé aux États-Unis. C'est autorisé ?

Article attendu : RGPD art. 44 ou RGPD art. 45, paragraphe 1 ou RGPD art. 46 — passage [1].

### Réponse du copilote

> Oui, c'est autorisé, mais sous conditions strictes, car les États-Unis sont un pays tiers [1]. En l'absence de décision d'adéquation, vous ne pouvez transférer des données que si vous avez prévu des « garanties appropriées » et que les personnes concernées disposent de « droits opposables et de voies de droit effectives » [1]. Ces garanties peuvent être fournies, par exemple, par des « clauses types de protection des données adoptées par la Commission » ou par une autorité de contrôle approuvées par la Commission [1]. Si aucune de ces garanties n'est en place, le transfert n'est possible que dans des situations particulières, comme si « la personne concernée a donné son consentement explicite au transfert envisagé, après avoir été informée des risques que ce transfert pouvait comporter pour elle en raison de l'absence de décision d'adéquation et de garanties appropriées » [5]. La liste des pays reconnus par une décision d'adéquation est publiée par la Commission européenne, mais les passages fournis ne précisent pas si les États-Unis en font partie actuellement.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « En l'absence de décision en vertu de l'article 45, paragraphe 3, le responsable du traitement ou le sous-traitant ne peut transférer des données à caractère personnel vers un pays tiers ou à une organisation internationale que s'il a prévu des garanties appropriées et à la condition que les personnes concernées disposent de droits opposables et de voies de droit effectives. »
  [1] « Les garanties appropriées visées au paragraphe 1 peuvent être fournies, sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle, par: »
  [1] « c) des clauses types de protection des données adoptées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; »
  [1] « d) des clauses types de protection des données adoptées par une autorité de contrôle et approuvées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; »
  [5] « En l'absence de décision d'adéquation en vertu de l'article 45, paragraphe 3, ou de garanties appropriées en vertu de l'article 46, y compris des règles d'entreprise contraignantes, un transfert ou un ensemble de transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale ne peut avoir lieu qu'à l'une des conditions suivantes: »
  [5] « a) la personne concernée a donné son consentement explicite au transfert envisagé, après avoir été informée des risques que ce transfert pouvait comporter pour elle en raison de l'absence de décision d'adéquation et de garanties appropriées; »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 46 : Transferts moyennant des garanties appropriées (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_46
  [5] RGPD — règlement (UE) 2016/679, article 49, paragraphe 1 : Dérogations pour des situations particulières (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_49
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 45, paragraphe 2 : Transferts fondés sur une décision d'adéquation
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_45
  [3] RGPD — règlement (UE) 2016/679, article 40, paragraphe 3 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [4] RGPD — règlement (UE) 2016/679, article 40, paragraphe 1 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
Note : La liste des pays bénéficiant d'une décision d'adéquation n'est pas dans les textes utilisés par le copilote : consultez la page de la Commission européenne sur les décisions d'adéquation (en anglais) : https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
Attention : La réponse ne reprend que 1 des 7 cas énumérés au passage [5], sans dire qu'elle n'en cite qu'une partie. Vérifiez la liste complète.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « En l'absence de décision en vertu de l'article 45, paragraphe 3, le responsable du traitement ou le sous-traitant ne peut transférer des données à caractère personnel vers un pays tiers ou à une organisation internationale que s'il a prévu des garanties appropriées et à la condition que les personnes concernées disposent de droits opposables et de voies de droit effectives. »
- [1] « Les garanties appropriées visées au paragraphe 1 peuvent être fournies, sans que cela ne nécessite une autorisation particulière d'une autorité de contrôle, par: »
- [1] « c) des clauses types de protection des données adoptées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; »
- [1] « d) des clauses types de protection des données adoptées par une autorité de contrôle et approuvées par la Commission en conformité avec la procédure d'examen visée à l'article 93, paragraphe 2; »
- [5] « En l'absence de décision d'adéquation en vertu de l'article 45, paragraphe 3, ou de garanties appropriées en vertu de l'article 46, y compris des règles d'entreprise contraignantes, un transfert ou un ensemble de transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale ne peut avoir lieu qu'à l'une des conditions suivantes: »
- [5] « a) la personne concernée a donné son consentement explicite au transfert envisagé, après avoir été informée des risques que ce transfert pouvait comporter pour elle en raison de l'absence de décision d'adéquation et de garanties appropriées; »

RÉPONSE :
Oui, c'est autorisé, mais sous conditions strictes, car les États-Unis sont un pays tiers [1]. En l'absence de décision d'adéquation, vous ne pouvez transférer des données que si vous avez prévu des « garanties appropriées » et que les personnes concernées disposent de « droits opposables et de voies de droit effectives » [1]. Ces garanties peuvent être fournies, par exemple, par des « clauses types de protection des données adoptées par la Commission » ou par une autorité de contrôle approuvées par la Commission [1]. Si aucune de ces garanties n'est en place, le transfert n'est possible que dans des situations particulières, comme si « la personne concernée a donné son consentement explicite au transfert envisagé, après avoir été informée des risques que ce transfert pouvait comporter pour elle en raison de l'absence de décision d'adéquation et de garanties appropriées » [5]. La liste des pays reconnus par une décision d'adéquation est publiée par la Commission européenne, mais les passages fournis ne précisent pas si les États-Unis en font partie actuellement.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : transfert de données vers un pays tiers ; pays tiers ; mesures de sécurité appropriées ; garanties appropriées ; décision d'adéquation ; sous-traitant

Temps : recherche 60.9 s · génération 1.9 s (3338 tokens lus, 622 écrits, 459.8 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 432 s (non comptée)

## e16 — On ne crée pas d'IA, on utilise juste des outils comme ChatGPT. Est-ce que l'AI Act nous concerne quand même ?

Article attendu : AI Act art. 3, définition 4 ou AI Act art. 2, paragraphe 1 ou AI Act art. 4 — passage [4].

### Réponse du copilote

> Oui, l'AI Act vous concerne si vous utilisez des outils comme ChatGPT, car le règlement s'applique aux « déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans l’Union » [4]. Il s'applique également aux déployeurs situés dans un pays tiers « lorsque les sorties produites par le système d’IA sont utilisées dans l’Union » [4]. En tant qu'utilisateur final qui ne crée pas l'IA, vous êtes considéré comme un déployeur, et non comme un fournisseur, sauf si vous faites partie de la même entreprise que le fournisseur [2].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [4] « b) aux déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans l’Union; »
  [4] « c) aux fournisseurs et aux déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans un pays tiers, lorsque les sorties produites par le système d’IA sont utilisées dans l’Union; »
  [2] « La compétence exclusive visée au premier alinéa s’applique aux fournisseurs de ces systèmes. Elle ne s’applique aux déployeurs de ces systèmes que lorsqu’ils sont également le fournisseur ou font partie de la même entreprise que le fournisseur. »

Sources citées :
  [2] AI Act — règlement (UE) 2024/1689, article 75, paragraphe 1 : Surveillance du marché et contrôle des systèmes d'IA et assistance mutuelle (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_75
  [4] AI Act — règlement (UE) 2024/1689, article 2, paragraphe 1 : Champ d’application (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_2
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, article 3, définition 3 : Définitions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
  [3] AI Act — règlement (UE) 2024/1689, article 53 : Obligations incombant aux fournisseurs de modèles d’IA à usage général
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_53
  [5] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points a) à e) : Pratiques interdites en matière d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [4] « b) aux déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans l’Union; »
- [4] « c) aux fournisseurs et aux déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans un pays tiers, lorsque les sorties produites par le système d’IA sont utilisées dans l’Union; »
- [2] « La compétence exclusive visée au premier alinéa s’applique aux fournisseurs de ces systèmes. Elle ne s’applique aux déployeurs de ces systèmes que lorsqu’ils sont également le fournisseur ou font partie de la même entreprise que le fournisseur. »

RÉPONSE :
Oui, l'AI Act vous concerne si vous utilisez des outils comme ChatGPT, car le règlement s'applique aux « déployeurs de systèmes d’IA qui ont leur lieu d’établissement ou sont situés dans l’Union » [4]. Il s'applique également aux déployeurs situés dans un pays tiers « lorsque les sorties produites par le système d’IA sont utilisées dans l’Union » [4]. En tant qu'utilisateur final qui ne crée pas l'IA, vous êtes considéré comme un déployeur, et non comme un fournisseur, sauf si vous faites partie de la même entreprise que le fournisseur [2].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : fournisseur de modèle de fond ; utilisateur ; modèle de fond ; système d'IA

Temps : recherche 70.9 s · génération 1.1 s (3738 tokens lus, 291 écrits, 477.5 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.5 s · attente des limites de l'API 352 s (non comptée)

## e17 — Je voudrais utiliser un logiciel d'IA qui trie automatiquement les CV. C'est interdit ? Sinon, quelles règles je dois respecter ?

Article attendu : AI Act annexe III, point 4 ou AI Act art. 26 — passage [3].

### Réponse du copilote

> Non, l'utilisation d'un logiciel d'IA pour trier automatiquement les CV n'est pas interdite par l'AI Act, car cette pratique ne figure pas dans la liste des pratiques interdites de l'article 5 [1] [2]. En revanche, ce type de système est classé comme « à haut risque » car il est destiné à être utilisé pour le recrutement ou la sélection de personnes physiques, notamment pour analyser et filtrer les candidatures [3]. Vous devez donc respecter les règles applicables aux systèmes d'IA à haut risque, qui imposent notamment que la conception et le développement permettent un contrôle effectif par des personnes physiques pendant la période d'utilisation [5]. En tant que déployeur, vous devez vous assurer que les personnes chargées du contrôle humain ont la possibilité de décider, dans une situation particulière, de ne pas utiliser le système ou d'ignorer, remplacer ou inverser sa sortie [5]. Elles doivent également pouvoir intervenir dans le fonctionnement du système ou l'interrompre au moyen d'un bouton d'arrêt ou d'une procédure similaire [5].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « a) systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
  [4] « Nonobstant le premier alinéa, un système d’IA visé à l’annexe III est toujours considéré comme étant à haut risque lorsqu’il effectue un profilage de personnes physiques. »
  [5] « 1. La conception et le développement des systèmes d’IA à haut risque permettent, notamment au moyen d’interfaces homme-machine appropriées, un contrôle effectif par des personnes physiques pendant leur période d’utilisation. »
  [5] « 4. Aux fins de la mise en œuvre des dispositions des paragraphes 1, 2 et 3, le système d’IA à haut risque est fourni au déployeur de telle manière que les personnes physiques chargées d’effectuer un contrôle humain, dans la mesure où cela est approprié et proportionné, ont la possibilité: »
  [5] « d) de décider, dans une situation particulière, de ne pas utiliser le système d’IA à haut risque ou d’ignorer, remplacer ou inverser la sortie du système d’IA à haut risque; »
  [5] « e) d’intervenir dans le fonctionnement du système d’IA à haut risque ou d’interrompre le système au moyen d’un bouton d’arrêt ou d’une procédure similaire permettant au système de s’arrêter de manière sécurisée. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points f) à h) : Pratiques interdites en matière d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
  [2] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points a) à e) : Pratiques interdites en matière d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
  [3] AI Act — règlement (UE) 2024/1689, annexe III, point 4 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [4] AI Act — règlement (UE) 2024/1689, article 6, point d : Règles relatives à la classification de systèmes d’IA comme systèmes à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_6
  [5] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
Attention : La réponse cite [1], [2] sans extrait vérifié de ce(s) passage(s) : vérifiez ces affirmations.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « a) systèmes d'IA destinés à être utilisés pour le recrutement ou la sélection de personnes physiques, en particulier pour publier des offres d'emploi ciblées, analyser et filtrer les candidatures et évaluer les candidats; »
- [4] « Nonobstant le premier alinéa, un système d’IA visé à l’annexe III est toujours considéré comme étant à haut risque lorsqu’il effectue un profilage de personnes physiques. »
- [5] « 1. La conception et le développement des systèmes d’IA à haut risque permettent, notamment au moyen d’interfaces homme-machine appropriées, un contrôle effectif par des personnes physiques pendant leur période d’utilisation. »
- [5] « 4. Aux fins de la mise en œuvre des dispositions des paragraphes 1, 2 et 3, le système d’IA à haut risque est fourni au déployeur de telle manière que les personnes physiques chargées d’effectuer un contrôle humain, dans la mesure où cela est approprié et proportionné, ont la possibilité: »
- [5] « d) de décider, dans une situation particulière, de ne pas utiliser le système d’IA à haut risque ou d’ignorer, remplacer ou inverser la sortie du système d’IA à haut risque; »
- [5] « e) d’intervenir dans le fonctionnement du système d’IA à haut risque ou d’interrompre le système au moyen d’un bouton d’arrêt ou d’une procédure similaire permettant au système de s’arrêter de manière sécurisée. »

RÉPONSE :
Non, l'utilisation d'un logiciel d'IA pour trier automatiquement les CV n'est pas interdite par l'AI Act, car cette pratique ne figure pas dans la liste des pratiques interdites de l'article 5 [1] [2]. En revanche, ce type de système est classé comme « à haut risque » car il est destiné à être utilisé pour le recrutement ou la sélection de personnes physiques, notamment pour analyser et filtrer les candidatures [3]. Vous devez donc respecter les règles applicables aux systèmes d'IA à haut risque, qui imposent notamment que la conception et le développement permettent un contrôle effectif par des personnes physiques pendant la période d'utilisation [5]. En tant que déployeur, vous devez vous assurer que les personnes chargées du contrôle humain ont la possibilité de décider, dans une situation particulière, de ne pas utiliser le système ou d'ignorer, remplacer ou inverser sa sortie [5]. Elles doivent également pouvoir intervenir dans le fonctionnement du système ou l'interrompre au moyen d'un bouton d'arrêt ou d'une procédure similaire [5].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : système d'IA à haut risque ; employeur ; candidat à un emploi ; évaluation des risques ; documentation technique ; surveillance humaine

Temps : recherche 44.7 s · génération 1.9 s (3784 tokens lus, 576 écrits, 484.9 tokens/s) · contrôle de pertinence 0.2 s · reformulation 0.3 s · attente des limites de l'API 565 s (non comptée)

## e18 — On a mis un chatbot sur notre site. On doit dire aux visiteurs qu'ils parlent avec une machine ?

Article attendu : AI Act art. 50, paragraphe 1 — passage [1].

### Réponse du copilote

> Oui, vous devez informer les visiteurs qu'ils interagissent avec un système d'IA, sauf si cela ressort clairement du point de vue d'une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d'utilisation [1]. Cette obligation de transparence est imposée aux fournisseurs de systèmes d'IA destinés à interagir directement avec des personnes physiques [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 3 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [3] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
  [4] AI Act — règlement (UE) 2024/1689, article 13 : Transparence et fourniture d’informations aux déployeurs
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_13
  [5] AI Act — règlement (UE) 2024/1689, article 79, paragraphe 6 : Procédure applicable au niveau national aux systèmes d’IA présentant un risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_79
Attention : La réponse s'appuie sur un extrait qui vise un fournisseur, un importateur ou un distributeur, sans nommer cet acteur : « Oui, vous devez informer les visiteurs qu'ils interagissent avec un système d'IA, sauf si cela ressort clairement du … ». Vérifiez qui est concerné.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »

RÉPONSE :
Oui, vous devez informer les visiteurs qu'ils interagissent avec un système d'IA, sauf si cela ressort clairement du point de vue d'une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d'utilisation [1]. Cette obligation de transparence est imposée aux fournisseurs de systèmes d'IA destinés à interagir directement avec des personnes physiques [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : obligation d'information ; interaction homme-machine ; transparence ; notification de l'interaction avec un système d'IA

Temps : recherche 40.0 s · génération 0.8 s (3487 tokens lus, 191 écrits, 482.9 tokens/s) · contrôle de pertinence 0.1 s · reformulation 0.3 s · attente des limites de l'API 284 s (non comptée)

## e19 — Notre organisme de formation veut utiliser une IA pour corriger les examens et noter les stagiaires. C'est risqué ?

Article attendu : AI Act annexe III, point 3 — passage [1].

### Réponse du copilote

> Oui, l'utilisation d'une IA pour corriger les examens et noter les stagiaires est considérée comme un système d'IA à haut risque, car elle entre dans la catégorie des systèmes destinés à « évaluer les acquis d'apprentissage » dans le domaine de l'éducation et de la formation professionnelle [1]. Cette classification signifie que le système est soumis à des exigences strictes, notamment la mise en place d'un « contrôle effectif par des personnes physiques » pendant toute la période d'utilisation [4]. Ce contrôle humain a pour but de « prévenir ou à réduire au minimum les risques pour la santé, la sécurité ou les droits fondamentaux » qui pourraient survenir lors de l'utilisation du système [4]. En tant que déployeur, vous devez également vous assurer que le fournisseur vous fournit les informations requises et, éventuellement, une formation, en tenant compte de vos compétences et du contexte d'utilisation pour réduire les risques liés à l'usage de l'outil [3].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « b) systèmes d'IA destinés à être utilisés pour évaluer les acquis d'apprentissage, y compris lorsque ceux-ci sont utilisés pour orienter le processus d'apprentissage de personnes physiques dans les établissements d'enseignement et de formation professionnelle, à tous les niveaux; »
  [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
  [4] « 1. La conception et le développement des systèmes d’IA à haut risque permettent, notamment au moyen d’interfaces homme-machine appropriées, un contrôle effectif par des personnes physiques pendant leur période d’utilisation. »
  [4] « 2. Le contrôle humain vise à prévenir ou à réduire au minimum les risques pour la santé, la sécurité ou les droits fondamentaux qui peuvent apparaître lorsqu’un système d’IA à haut risque est utilisé conformément à sa destination ou dans des conditions de mauvaise utilisation raisonnablement prévisible, en particulier lorsque de tels risques persistent malgré l’application d’autres exigences énoncées dans la présente section. »
  [3] « c) fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation. »
  [3] « En vue de l’élimination ou de la réduction des risques liés à l’utilisation du système d’IA à haut risque, il est dûment tenu compte des connaissances techniques, de l’expérience, de l’éducation et de la formation pouvant être attendues du déployeur, ainsi que du contexte prévisible dans lequel le système est destiné à être utilisé. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, annexe III, point 3 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2 (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [3] AI Act — règlement (UE) 2024/1689, article 9, point c : Système de gestion des risques (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_9
  [4] AI Act — règlement (UE) 2024/1689, article 14 : Contrôle humain (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_14
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, annexe III, point 7 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
  [5] AI Act — règlement (UE) 2024/1689, article 12 : Enregistrement
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_12

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « b) systèmes d'IA destinés à être utilisés pour évaluer les acquis d'apprentissage, y compris lorsque ceux-ci sont utilisés pour orienter le processus d'apprentissage de personnes physiques dans les établissements d'enseignement et de formation professionnelle, à tous les niveaux; »
- [1] « Les systèmes d'IA à haut risque au sens de l'article 6, paragraphe 2, sont les systèmes d'IA répertoriés dans l'un des domaines suivants: »
- [4] « 1. La conception et le développement des systèmes d’IA à haut risque permettent, notamment au moyen d’interfaces homme-machine appropriées, un contrôle effectif par des personnes physiques pendant leur période d’utilisation. »
- [4] « 2. Le contrôle humain vise à prévenir ou à réduire au minimum les risques pour la santé, la sécurité ou les droits fondamentaux qui peuvent apparaître lorsqu’un système d’IA à haut risque est utilisé conformément à sa destination ou dans des conditions de mauvaise utilisation raisonnablement prévisible, en particulier lorsque de tels risques persistent malgré l’application d’autres exigences énoncées dans la présente section. »
- [3] « c) fournir aux déployeurs les informations requises conformément à l’article 13 et, éventuellement, une formation. »
- [3] « En vue de l’élimination ou de la réduction des risques liés à l’utilisation du système d’IA à haut risque, il est dûment tenu compte des connaissances techniques, de l’expérience, de l’éducation et de la formation pouvant être attendues du déployeur, ainsi que du contexte prévisible dans lequel le système est destiné à être utilisé. »

RÉPONSE :
Oui, l'utilisation d'une IA pour corriger les examens et noter les stagiaires est considérée comme un système d'IA à haut risque, car elle entre dans la catégorie des systèmes destinés à « évaluer les acquis d'apprentissage » dans le domaine de l'éducation et de la formation professionnelle [1]. Cette classification signifie que le système est soumis à des exigences strictes, notamment la mise en place d'un « contrôle effectif par des personnes physiques » pendant toute la période d'utilisation [4]. Ce contrôle humain a pour but de « prévenir ou à réduire au minimum les risques pour la santé, la sécurité ou les droits fondamentaux » qui pourraient survenir lors de l'utilisation du système [4]. En tant que déployeur, vous devez également vous assurer que le fournisseur vous fournit les informations requises et, éventuellement, une formation, en tenant compte de vos compétences et du contexte d'utilisation pour réduire les risques liés à l'usage de l'outil [3].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : système d'IA à haut risque ; évaluation des risques ; transparence ; responsabilité ; biais algorithmique ; supervision humaine

Temps : recherche 41.1 s · génération 1.7 s (3231 tokens lus, 581 écrits, 465.6 tokens/s) · contrôle de pertinence 0.4 s · reformulation 0.3 s · attente des limites de l'API 495 s (non comptée)

## e20 — On m'a dit que je dois former mes salariés à l'IA. C'est vraiment obligatoire ?

Article attendu : AI Act art. 4 — passage [1].

### Réponse du copilote

> Oui, si vous êtes un déployeur de systèmes d'IA, vous avez l'obligation de prendre des mesures pour favoriser le développement de la « maîtrise de l'IA » par votre personnel [1]. Cette « maîtrise de l'IA » correspond aux compétences, connaissances et compréhension permettant de déployer les systèmes en toute connaissance de cause et de prendre conscience des risques [4]. Cependant, cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise de l'IA par un individu [1]. De plus, si vous utilisez des systèmes d'IA à haut risque, vous devez confier le contrôle humain à des personnes qui disposent des compétences, de la formation et de l'autorité nécessaires [5].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquels les systèmes d'IA sont destinés à être utilisés. »
  [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
  [4] « «maîtrise de l’IA», les compétences, les connaissances et la compréhension qui permettent aux fournisseurs, aux déployeurs et aux personnes concernées, compte tenu de leurs droits et obligations respectifs dans le contexte du présent règlement, de procéder à un déploiement des systèmes d'IA en toute connaissance de cause, ainsi que de prendre conscience des possibilités et des risques que comporte l'IA, ainsi que des préjudices potentiels qu’elle peut causer; »
  [5] « Les déployeurs confient le contrôle humain à des personnes physiques qui disposent des compétences, de la formation et de l’autorité nécessaires ainsi que du soutien nécessaire. »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 4 : Maîtrise de l'IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_4
  [4] AI Act — règlement (UE) 2024/1689, article 3, définition 56 : Définitions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
  [5] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 2 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 7 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
  [3] AI Act — règlement (UE) 2024/1689, article 26, paragraphe 1 : Obligations incombant aux déployeurs de systèmes d’IA à haut risque
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_26
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [2] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquels les systèmes d'IA sont destinés à être utilisés. »
- [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
- [4] « «maîtrise de l’IA», les compétences, les connaissances et la compréhension qui permettent aux fournisseurs, aux déployeurs et aux personnes concernées, compte tenu de leurs droits et obligations respectifs dans le contexte du présent règlement, de procéder à un déploiement des systèmes d'IA en toute connaissance de cause, ainsi que de prendre conscience des possibilités et des risques que comporte l'IA, ainsi que des préjudices potentiels qu’elle peut causer; »
- [2] « Avant de mettre en service ou d’utiliser un système d’IA à haut risque sur le lieu de travail, les déployeurs qui sont des employeurs informent les représentants des travailleurs et les travailleurs concernés qu’ils seront soumis à l’utilisation du système d’IA à haut risque. »
- [5] « Les déployeurs confient le contrôle humain à des personnes physiques qui disposent des compétences, de la formation et de l’autorité nécessaires ainsi que du soutien nécessaire. »

RÉPONSE :
Oui, si vous êtes un déployeur de systèmes d'IA, vous avez une obligation de prendre des mesures pour favoriser le développement de la « maîtrise de l'IA » par votre personnel [1]. Cette maîtrise est définie comme l'ensemble des compétences, connaissances et compréhension permettant de déployer l'IA en toute connaissance de cause et de prendre conscience des risques [4]. Cependant, cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise par un individu [1]. Si vous utilisez des systèmes d'IA à haut risque sur le lieu de travail, vous devez également informer les travailleurs concernés de cette utilisation [2] et vous assurer que les personnes chargées du contrôle humain disposent des compétences et de la formation nécessaires [5].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « Les fournisseurs et les déployeurs de systèmes d'IA prennent des mesures pour favoriser le développement de la maîtrise de l'IA par leur personnel et les autres personnes s'occupant du fonctionnement et de l'utilisation des systèmes d'IA pour leur compte, en prenant en considération leurs connaissances techniques, leur expérience, leur éducation et leur formation, ainsi que le contexte dans lequel les systèmes d'IA sont destinés à être utilisés, et en tenant compte des personnes ou des groupes de personnes à l'égard desquels les systèmes d'IA sont destinés à être utilisés. »
- [1] « Cette obligation ne contraint pas les fournisseurs ou les déployeurs à garantir un niveau spécifique de maîtrise de l'IA par un individu. »
- [4] « «maîtrise de l’IA», les compétences, les connaissances et la compréhension qui permettent aux fournisseurs, aux déployeurs et aux personnes concernées, compte tenu de leurs droits et obligations respectifs dans le contexte du présent règlement, de procéder à un déploiement des systèmes d'IA en toute connaissance de cause, ainsi que de prendre conscience des possibilités et des risques que comporte l'IA, ainsi que des préjudices potentiels qu’elle peut causer; »
- [5] « Les déployeurs confient le contrôle humain à des personnes physiques qui disposent des compétences, de la formation et de l’autorité nécessaires ainsi que du soutien nécessaire. »

RÉPONSE :
Oui, si vous êtes un déployeur de systèmes d'IA, vous avez l'obligation de prendre des mesures pour favoriser le développement de la « maîtrise de l'IA » par votre personnel [1]. Cette « maîtrise de l'IA » correspond aux compétences, connaissances et compréhension permettant de déployer les systèmes en toute connaissance de cause et de prendre conscience des risques [4]. Cependant, cette obligation ne vous contraint pas à garantir un niveau spécifique de maîtrise de l'IA par un individu [1]. De plus, si vous utilisez des systèmes d'IA à haut risque, vous devez confier le contrôle humain à des personnes qui disposent des compétences, de la formation et de l'autorité nécessaires [5].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : formation du personnel ; compétences en matière d'IA ; sensibilisation ; formation des utilisateurs

Temps : recherche 41.6 s · génération 1.4 s (1979 tokens lus, 538 écrits, 467.3 tokens/s) · contrôle de pertinence 1.5 s · reformulation 0.4 s · attente des limites de l'API 328 s (non comptée)

## e21 — On crée nos visuels pour les réseaux sociaux avec une IA. Il faut écrire qu'ils sont générés par IA ?

Article attendu : AI Act art. 50, paragraphe 4 — passage [1].

### Réponse du copilote

> Oui, vous devez indiquer que les contenus ont été générés ou manipulés par une IA, mais uniquement si vos visuels constituent un « hypertrucage » [1]. Un hypertrucage est défini comme une image générée ou manipulée par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques [4]. Si vos visuels font partie d’une œuvre manifestement artistique, créative, satirique, fictive ou analogue, l’obligation se limite à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
  [1] « Lorsque le contenu fait partie d’une œuvre ou d’un programme manifestement artistique, créatif, satirique, fictif ou analogue, les obligations de transparence énoncées au présent paragraphe se limitent à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre. »
  [4] « «hypertrucage», une image ou un contenu audio ou vidéo généré ou manipulé par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques; »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 4 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [4] AI Act — règlement (UE) 2024/1689, article 3, définition 60 : Définitions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [3] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 2 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [5] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1 bis : Pratiques interdites en matière d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 4 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Cette obligation ne s’applique pas lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
- [1] « Cette obligation ne s’applique pas lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière. »
- [1] « Lorsque le contenu fait partie d’une œuvre ou d’un programme manifestement artistique, créatif, satirique, fictif ou analogue, les obligations de transparence énoncées au présent paragraphe se limitent à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre. »
- [4] « «hypertrucage», une image ou un contenu audio ou vidéo généré ou manipulé par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques; »

RÉPONSE :
Oui, vous devez indiquer que vos visuels sont générés par une IA, mais cette obligation ne s'applique que si ces visuels constituent un « hypertrucage » [1]. Un hypertrucage est défini comme une image générée ou manipulée par l'IA qui présente une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et qui peut être perçue à tort comme authentique ou véridique [4]. Si vos visuels ne correspondent pas à cette définition (par exemple s'ils sont purement abstraits ou ne ressemblent pas à la réalité), l'obligation d'indication spécifique de l'AI Act ne s'applique pas. Si le contenu fait partie d'une œuvre manifestement artistique, créative, satirique, fictive ou analogue, l'obligation se limite à la divulgation de l'existence de ces contenus d'une manière appropriée qui n'entrave pas l'affichage ou la jouissance de l'œuvre [1]. Cette obligation ne s'applique pas lorsque l'utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d'enquêtes ou de poursuites en la matière [1].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [1] « Les déployeurs d’un système d’IA qui génère ou manipule des images ou des contenus audio ou vidéo constituant un hypertrucage indiquent que les contenus ont été générés ou manipulés par une IA. »
- [1] « Lorsque le contenu fait partie d’une œuvre ou d’un programme manifestement artistique, créatif, satirique, fictif ou analogue, les obligations de transparence énoncées au présent paragraphe se limitent à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre. »
- [4] « «hypertrucage», une image ou un contenu audio ou vidéo généré ou manipulé par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques; »

RÉPONSE :
Oui, vous devez indiquer que les contenus ont été générés ou manipulés par une IA, mais uniquement si vos visuels constituent un « hypertrucage » [1]. Un hypertrucage est défini comme une image générée ou manipulée par l’IA, présentant une ressemblance avec des personnes, des objets, des lieux, des entités ou événements existants et pouvant être perçu à tort par une personne comme authentiques ou véridiques [4]. Si vos visuels font partie d’une œuvre manifestement artistique, créative, satirique, fictive ou analogue, l’obligation se limite à la divulgation de l’existence de tels contenus générés ou manipulés d’une manière appropriée qui n’entrave pas l’affichage ou la jouissance de l’œuvre [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : contenus synthétiques ; contenus artificiels ; obligation de transparence ; étiquetage des contenus générés par IA ; notification des utilisateurs ; contenus générés artificiellement

Temps : recherche 40.1 s · génération 1.7 s (2468 tokens lus, 539 écrits, 421.1 tokens/s) · contrôle de pertinence 1.4 s · reformulation 0.4 s · attente des limites de l'API 408 s (non comptée)

## e22 — Un fournisseur nous propose un outil qui analyse les émotions des salariés pendant les visioconférences. On a le droit de l'utiliser ?

Article attendu : AI Act art. 5, paragraphe 1_f h — passage [3].

### Réponse du copilote

> Non, vous n'avez pas le droit d'utiliser cet outil, car l'AI Act interdit « l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail » [3]. Cette interdiction comporte une exception « sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité » [3]. L'outil décrit correspond à la définition d'un « système de reconnaissance des émotions », c'est-à-dire un système permettant « la reconnaissance ou la déduction des émotions ou des intentions de personnes physiques sur la base de leurs données biométriques » [5]. Si vous utilisiez un système autorisé, en tant que déployeur, vous devriez « informer les personnes physiques qui y sont exposées du fonctionnement du système » et « traiter les données à caractère personnel conformément au règlement (UE) 2016/679 » [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [3] « f) la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité; »
  [1] « Les déployeurs d’un système de reconnaissance des émotions ou d’un système de catégorisation biométrique informent les personnes physiques qui y sont exposées du fonctionnement du système et traitent les données à caractère personnel conformément au règlement (UE) 2016/679, au règlement (UE) 2018/1725 et à la directive (UE) 2016/680, selon le cas. »
  [5] « 39) «système de reconnaissance des émotions», un système d’IA permettant la reconnaissance ou la déduction des émotions ou des intentions de personnes physiques sur la base de leurs données biométriques; »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 3 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [3] AI Act — règlement (UE) 2024/1689, article 5, paragraphe 1, points f) à h) : Pratiques interdites en matière d’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_5
  [5] AI Act — règlement (UE) 2024/1689, article 3, définition 39 : Définitions (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_3
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 50, paragraphe 1 : Obligations de transparence pour les fournisseurs et les déployeurs de certains systèmes d’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_50
  [4] AI Act — règlement (UE) 2024/1689, annexe III, point 1 : Systèmes d'IA à haut risque visés à l'article 6, paragraphe 2
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#anx_III
Attention : La réponse affirme une absence ou une impossibilité qu'aucun extrait ne dit : « Non, vous n'avez pas le droit d'utiliser cet outil, car l'AI Act interdit « l’utilisation de systèmes d’IA pour inférer … ». Vérifiez ce point.
Attention : La réponse met entre « » un texte introuvable dans les extraits vérifiés : « informer les personnes physiques qui y sont exposées du fonctionnement du système » (et 1 autre(s)).
Attention : Contrôle de pertinence par extrait : 2 extrait(s) sur 5 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Cette obligation ne s’applique pas aux systèmes d’IA utilisés pour la catégorisation biométrique et la reconnaissance des émotions dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales ou d’enquêtes en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers et conformément au droit de l’Union. »
- [4] « c) systèmes d’IA destinés à être utilisés pour la reconnaissance des émotions. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [3] « f) la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité; »
- [1] « Les déployeurs d’un système de reconnaissance des émotions ou d’un système de catégorisation biométrique informent les personnes physiques qui y sont exposées du fonctionnement du système et traitent les données à caractère personnel conformément au règlement (UE) 2016/679, au règlement (UE) 2018/1725 et à la directive (UE) 2016/680, selon le cas. »
- [1] « Cette obligation ne s’applique pas aux systèmes d’IA utilisés pour la catégorisation biométrique et la reconnaissance des émotions dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales ou d’enquêtes en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers et conformément au droit de l’Union. »
- [4] « c) systèmes d’IA destinés à être utilisés pour la reconnaissance des émotions. »
- [5] « 39) «système de reconnaissance des émotions», un système d’IA permettant la reconnaissance ou la déduction des émotions ou des intentions de personnes physiques sur la base de leurs données biométriques; »

RÉPONSE :
Non, vous n'avez pas le droit d'utiliser cet outil, car l'AI Act interdit « l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail » [3]. Cette interdiction comporte une exception « sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité » [3]. Si votre outil ne répond pas à ces conditions médicales ou de sécurité, son utilisation est prohibée. À titre d'information, si un système de reconnaissance des émotions était autorisé (ce qui n'est pas le cas ici pour le lieu de travail), le déployeur devrait « informer les personnes physiques qui y sont exposées du fonctionnement du système » et traiter les données conformément au RGPD [1].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [3] « f) la mise sur le marché, la mise en service à cette fin spécifique ou l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail et dans les établissements d’enseignement, sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité; »
- [1] « Les déployeurs d’un système de reconnaissance des émotions ou d’un système de catégorisation biométrique informent les personnes physiques qui y sont exposées du fonctionnement du système et traitent les données à caractère personnel conformément au règlement (UE) 2016/679, au règlement (UE) 2018/1725 et à la directive (UE) 2016/680, selon le cas. »
- [5] « 39) «système de reconnaissance des émotions», un système d’IA permettant la reconnaissance ou la déduction des émotions ou des intentions de personnes physiques sur la base de leurs données biométriques; »

RÉPONSE :
Non, vous n'avez pas le droit d'utiliser cet outil, car l'AI Act interdit « l’utilisation de systèmes d’IA pour inférer les émotions d’une personne physique sur le lieu de travail » [3]. Cette interdiction comporte une exception « sauf lorsque l’utilisation du système d’IA est destinée à être mise en place ou mise sur le marché pour des raisons médicales ou de sécurité » [3]. L'outil décrit correspond à la définition d'un « système de reconnaissance des émotions », c'est-à-dire un système permettant « la reconnaissance ou la déduction des émotions ou des intentions de personnes physiques sur la base de leurs données biométriques » [5]. Si vous utilisiez un système autorisé, en tant que déployeur, vous devriez « informer les personnes physiques qui y sont exposées du fonctionnement du système » et « traiter les données à caractère personnel conformément au règlement (UE) 2016/679 » [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : analyse des émotions ; biométrie ; système de catégorisation biométrique ; données biométriques ; consentement ; finalité

Temps : recherche 39.6 s · génération 1.4 s (2524 tokens lus, 534 écrits, 473.6 tokens/s) · contrôle de pertinence 1.6 s · reformulation 0.4 s · attente des limites de l'API 253 s (non comptée)

## e23 — Si l'outil d'IA qu'on a acheté se trompe et écarte injustement un candidat, qui est responsable : moi ou le fournisseur ?

Article attendu : RGPD art. 82 ou AI Act art. 26 — absent des passages donnés au modèle.

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question. Ils précisent uniquement dans quels cas un utilisateur (déployeur) devient juridiquement le « fournisseur » du système d'IA, ce qui change la répartition des obligations réglementaires, mais ils ne définissent pas la responsabilité civile pour un préjudice causé par une erreur de l'outil (comme l'écartement injuste d'un candidat).
>
> Selon les textes, vous n'êtes considéré comme fournisseur que si vous commercialisez l'outil sous votre nom [4], si vous apportez une modification substantielle [4], ou si vous modifiez sa destination pour en faire un système à haut risque [4]. Dans ces cas précis, le fournisseur initial n'est plus considéré comme le fournisseur de ce système spécifique [5]. En dehors de ces situations, les extraits fournis ne permettent pas de déterminer qui est responsable du préjudice subi par le candidat.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [4] « Tout distributeur, importateur, déployeur ou autre tiers est considéré comme un fournisseur d’un système d’IA à haut risque aux fins du présent règlement et est soumis aux obligations incombant au fournisseur au titre de l’article 16 dans toutes les circonstances suivantes: »
  [4] « a) il commercialise sous son propre nom ou sa propre marque un système d’IA à haut risque déjà mis sur le marché ou mis en service, sans préjudice des dispositions contractuelles prévoyant une autre répartition des obligations; »
  [4] « b) il apporte une modification substantielle à un système d’IA à haut risque qui a déjà été mis sur le marché ou a déjà été mis en service de telle manière qu’il reste un système d’IA à haut risque en application de l’article 6; »
  [4] « c) il modifie la destination d’un système d’IA, y compris un système d’IA à usage général, qui n’a pas été classé à haut risque et a déjà été mis sur le marché ou mis en service de telle manière que le système d’IA concerné devient un système d’IA à haut risque conformément l’article 6. »
  [5] « Lorsque les circonstances visées au paragraphe 1 se produisent, le fournisseur qui a initialement mis sur le marché ou mis en service le système d'IA n'est plus considéré comme un fournisseur de ce système d'IA spécifique aux fins du présent règlement. »

Sources citées :
  [4] AI Act — règlement (UE) 2024/1689, article 25, paragraphe 1 : Responsabilités tout au long de la chaîne de valeur de l’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_25
  [5] AI Act — règlement (UE) 2024/1689, article 25, paragraphe 2 : Responsabilités tout au long de la chaîne de valeur de l’IA (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_25
Passages consultés mais non cités :
  [1] AI Act — règlement (UE) 2024/1689, article 60, paragraphe 9 : Essais de systèmes d’IA à haut risque en conditions réelles en dehors des bacs à sable réglementaires de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_60
  [2] AI Act — règlement (UE) 2024/1689, article 60, paragraphe 1 : Essais de systèmes d’IA à haut risque en conditions réelles en dehors des bacs à sable réglementaires de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_60
  [3] AI Act — règlement (UE) 2024/1689, article 25, paragraphe 4 : Responsabilités tout au long de la chaîne de valeur de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_25
Attention : Contrôle de pertinence par extrait : 1 extrait(s) sur 6 jugé(s) hors sujet et retiré(s) ; la réponse a été réécrite avec les autres.

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

Extraits jugés hors sujet par le contrôle de pertinence par extrait (retirés de la réponse) :

- [1] « Le fournisseur ou le fournisseur potentiel sont responsables, en vertu du droit de l’Union et du droit national applicable en matière de responsabilité, de tout préjudice causé durant les essais en conditions réelles. »

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Le fournisseur ou le fournisseur potentiel sont responsables, en vertu du droit de l’Union et du droit national applicable en matière de responsabilité, de tout préjudice causé durant les essais en conditions réelles. »
- [4] « Tout distributeur, importateur, déployeur ou autre tiers est considéré comme un fournisseur d’un système d’IA à haut risque aux fins du présent règlement et est soumis aux obligations incombant au fournisseur au titre de l’article 16 dans toutes les circonstances suivantes: »
- [4] « a) il commercialise sous son propre nom ou sa propre marque un système d’IA à haut risque déjà mis sur le marché ou mis en service, sans préjudice des dispositions contractuelles prévoyant une autre répartition des obligations; »
- [4] « b) il apporte une modification substantielle à un système d’IA à haut risque qui a déjà été mis sur le marché ou a déjà été mis en service de telle manière qu’il reste un système d’IA à haut risque en application de l’article 6; »
- [4] « c) il modifie la destination d’un système d’IA, y compris un système d’IA à usage général, qui n’a pas été classé à haut risque et a déjà été mis sur le marché ou mis en service de telle manière que le système d’IA concerné devient un système d’IA à haut risque conformément l’article 6. »
- [5] « Lorsque les circonstances visées au paragraphe 1 se produisent, le fournisseur qui a initialement mis sur le marché ou mis en service le système d'IA n'est plus considéré comme un fournisseur de ce système d'IA spécifique aux fins du présent règlement. »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question concernant la responsabilité pour un écart injuste d'un candidat lors d'une utilisation normale, mais ils précisent qui est considéré comme responsable selon les circonstances.
En principe, le fournisseur est responsable « de tout préjudice causé durant les essais en conditions réelles » [1].
Cependant, vous (en tant que déployeur ou autre tiers) êtes considéré comme le fournisseur du système d'IA à haut risque, et donc soumis aux obligations du fournisseur, si vous « commercialise[z] sous [votre] propre nom ou [votre] propre marque un système d’IA à haut risque déjà mis sur le marché ou mis en service » [4].
Vous êtes également considéré comme fournisseur si vous « apportez une modification substantielle à un système d’IA à haut risque qui a déjà été mis sur le marché ou a déjà été mis en service de telle manière qu’il reste un système d’IA à haut risque » [4].
Vous l'êtes aussi si vous « modifie[z] la destination d’un système d’IA, y compris un système d’IA à usage général, qui n’a pas été classé à haut risque et a déjà été mis sur le marché ou mis en service de telle manière que le système d’IA concerné devient un système d’IA à haut risque » [4].
Dans ces cas précis, « le fournisseur qui a initialement mis sur le marché ou mis en service le système d'IA n'est plus considéré comme un fournisseur de ce système d'IA spécifique aux fins du présent règlement » [5].

[Réponse réécrite à la demande du code, avec les seuls extraits jugés utiles]
EXTRAITS :
- [4] « Tout distributeur, importateur, déployeur ou autre tiers est considéré comme un fournisseur d’un système d’IA à haut risque aux fins du présent règlement et est soumis aux obligations incombant au fournisseur au titre de l’article 16 dans toutes les circonstances suivantes: »
- [4] « a) il commercialise sous son propre nom ou sa propre marque un système d’IA à haut risque déjà mis sur le marché ou mis en service, sans préjudice des dispositions contractuelles prévoyant une autre répartition des obligations; »
- [4] « b) il apporte une modification substantielle à un système d’IA à haut risque qui a déjà été mis sur le marché ou a déjà été mis en service de telle manière qu’il reste un système d’IA à haut risque en application de l’article 6; »
- [4] « c) il modifie la destination d’un système d’IA, y compris un système d’IA à usage général, qui n’a pas été classé à haut risque et a déjà été mis sur le marché ou mis en service de telle manière que le système d’IA concerné devient un système d’IA à haut risque conformément l’article 6. »
- [5] « Lorsque les circonstances visées au paragraphe 1 se produisent, le fournisseur qui a initialement mis sur le marché ou mis en service le système d'IA n'est plus considéré comme un fournisseur de ce système d'IA spécifique aux fins du présent règlement. »

RÉPONSE :
Les passages trouvés ne traitent pas directement de votre question. Ils précisent uniquement dans quels cas un utilisateur (déployeur) devient juridiquement le « fournisseur » du système d'IA, ce qui change la répartition des obligations réglementaires, mais ils ne définissent pas la responsabilité civile pour un préjudice causé par une erreur de l'outil (comme l'écartement injuste d'un candidat).

Selon les textes, vous n'êtes considéré comme fournisseur que si vous commercialisez l'outil sous votre nom [4], si vous apportez une modification substantielle [4], ou si vous modifiez sa destination pour en faire un système à haut risque [4]. Dans ces cas précis, le fournisseur initial n'est plus considéré comme le fournisseur de ce système spécifique [5]. En dehors de ces situations, les extraits fournis ne permettent pas de déterminer qui est responsable du préjudice subi par le candidat.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : fournisseur du modèle de fond ; fournisseur du système d'IA ; responsable de l'IA ; opérateur de l'IA ; tiers ; personne physique ou morale

Temps : recherche 72.7 s · génération 4.8 s (2387 tokens lus, 722 écrits, 170.9 tokens/s) · contrôle de pertinence 1.9 s · reformulation 0.5 s · attente des limites de l'API 649 s (non comptée)

## e24 — À partir de quand les règles de l'AI Act s'appliquent vraiment ? Qu'est-ce qui est déjà en vigueur ?

Article attendu : AI Act art. 113 — passage [1].

### Réponse du copilote

> L'AI Act entre en vigueur le vingtième jour suivant sa publication au Journal officiel de l’Union européenne [1]. Son application générale est prévue à partir du 2 août 2026 [1]. Cependant, certaines parties sont déjà en vigueur ou le seront avant cette date : les chapitres I et II s'appliquent à partir du 2 février 2025, « à l'exception de l'article 5, paragraphe 1, premier alinéa, points b bis) et b ter), et de l'article 5, paragraphes 1 bis et 1 ter, qui s'appliquent à partir du 2 décembre 2026 » [1]. De plus, le chapitre III, section 4, le chapitre V, le chapitre VII, le chapitre XII et l’article 78 s’appliquent à partir du 2 août 2025, « à l’exception de l’article 101 » [1]. Enfin, les chapitres III, sections 1, 2 et 3 (concernant les systèmes à haut risque) s'appliquent à partir du 2 décembre 2027 pour ceux classés en vertu de l'article 6, paragraphe 2, et de l'annexe III [1].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l’Union européenne. »
  [1] « Il est applicable à partir du 2 août 2026. »
  [1] « a) les chapitres I et II s'appliquent à partir du 2 février 2025, à l'exception de l'article 5, paragraphe 1, premier alinéa, points b bis) et b ter), et de l'article 5, paragraphes 1 bis et 1 ter, qui s'appliquent à partir du 2 décembre 2026; »
  [1] « b) le chapitre III, section 4, le chapitre V, le chapitre VII, le chapitre XII et l’article 78 s’appliquent à partir du 2 août 2025, à l’exception de l’article 101; »
  [1] « c) le chapitre III, sections 1, 2 et 3, à l'exception de l'article 6, paragraphe 5, s'applique à partir: »
  [1] « i) du 2 décembre 2027 en ce qui concerne les systèmes d'IA classés comme étant à haut risque en vertu de l'article 6, paragraphe 2, et de l'annexe III; et »

Sources citées :
  [1] AI Act — règlement (UE) 2024/1689, article 113 : Entrée en vigueur et application (version du 2026-07-27)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_113
Passages consultés mais non cités :
  [2] AI Act — règlement (UE) 2024/1689, article 2, paragraphe 13 : Champ d’application
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_2
  [3] AI Act — règlement (UE) 2024/1689, article 111 : Systèmes d’IA déjà mis sur le marché ou mis en service et modèles d’IA à usage général déjà mis sur le marché
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_111
  [4] AI Act — règlement (UE) 2024/1689, article 2, paragraphe 1 : Champ d’application
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_2
  [5] AI Act — règlement (UE) 2024/1689, article 57, paragraphe 1 : Bacs à sable réglementaires de l’IA
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_57

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l’Union européenne. »
- [1] « Il est applicable à partir du 2 août 2026. »
- [1] « a) les chapitres I et II s'appliquent à partir du 2 février 2025, à l'exception de l'article 5, paragraphe 1, premier alinéa, points b bis) et b ter), et de l'article 5, paragraphes 1 bis et 1 ter, qui s'appliquent à partir du 2 décembre 2026; »
- [1] « b) le chapitre III, section 4, le chapitre V, le chapitre VII, le chapitre XII et l’article 78 s’appliquent à partir du 2 août 2025, à l’exception de l’article 101; »
- [1] « c) le chapitre III, sections 1, 2 et 3, à l'exception de l'article 6, paragraphe 5, s'applique à partir: »
- [1] « i) du 2 décembre 2027 en ce qui concerne les systèmes d'IA classés comme étant à haut risque en vertu de l'article 6, paragraphe 2, et de l'annexe III; et »

RÉPONSE :
L'AI Act entre en vigueur le vingtième jour suivant sa publication au Journal officiel de l’Union européenne [1]. Son application générale est prévue à partir du 2 août 2026 [1]. Cependant, certaines parties sont déjà en vigueur ou le seront avant cette date : les chapitres I et II s'appliquent à partir du 2 février 2025, « à l'exception de l'article 5, paragraphe 1, premier alinéa, points b bis) et b ter), et de l'article 5, paragraphes 1 bis et 1 ter, qui s'appliquent à partir du 2 décembre 2026 » [1]. De plus, le chapitre III, section 4, le chapitre V, le chapitre VII, le chapitre XII et l’article 78 s’appliquent à partir du 2 août 2025, « à l’exception de l’article 101 » [1]. Enfin, les chapitres III, sections 1, 2 et 3 (concernant les systèmes à haut risque) s'appliquent à partir du 2 décembre 2027 pour ceux classés en vertu de l'article 6, paragraphe 2, et de l'annexe III [1].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : date d'entrée en vigueur ; date d'application ; dispositions transitoires ; obligations applicables

Temps : recherche 62.4 s · génération 1.6 s (2830 tokens lus, 611 écrits, 494.4 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.3 s · attente des limites de l'API 213 s (non comptée)

## e25 — Mes salariés copient des données clients dans ChatGPT pour aller plus vite. C'est un problème ? Comment je peux encadrer ça ?

Article attendu : RGPD art. 32 ou RGPD art. 29 — passage [1].

### Réponse du copilote

> Oui, c'est un problème si vous n'avez pas mis en place de cadre juridique et technique, car vous êtes responsable du traitement et devez garantir un niveau de sécurité adapté au risque [1]. Vous devez prendre des mesures pour garantir que vos salariés ne traitent pas les données à caractère personnel « excepté sur instruction du responsable du traitement » [1]. Pour encadrer cela, si vous utilisez ChatGPT comme outil de traitement pour votre compte, vous devez conclure un contrat avec le fournisseur (sous-traitant) qui définit l'objet, la durée, la nature et la finalité du traitement, ainsi que le type de données concernées [4]. Ce contrat doit prévoir que le sous-traitant ne traite les données « que sur instruction documentée du responsable du traitement » et prend « toutes les mesures requises en vertu de l'article 32 » [4]. Enfin, vous devez vous assurer que le sous-traitant présente « des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées » [5].

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Extraits vérifiés (recopiés mot pour mot des textes) :
  [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque »
  [1] « le responsable du traitement et le sous-traitant prennent des mesures afin de garantir que toute personne physique agissant sous l'autorité du responsable du traitement ou sous celle du sous-traitant, qui a accès à des données à caractère personnel, ne les traite pas, excepté sur instruction du responsable du traitement, à moins d'y être obligée par le droit de l'Union ou le droit d'un État membre. »
  [4] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
  [4] « ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis »
  [4] « prend toutes les mesures requises en vertu de l'article 32 »
  [5] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »

Sources citées :
  [1] RGPD — règlement (UE) 2016/679, article 32 : Sécurité du traitement (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_32
  [4] RGPD — règlement (UE) 2016/679, article 28, paragraphe 3 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
  [5] RGPD — règlement (UE) 2016/679, article 28, paragraphe 1 : Sous-traitant (version du 2016-05-04)
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_28
Passages consultés mais non cités :
  [2] RGPD — règlement (UE) 2016/679, article 88 : Traitement de données dans le cadre des relations de travail
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_88
  [3] RGPD — règlement (UE) 2016/679, article 15 : Droit d'accès de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_15

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS :
- [1] « le responsable du traitement et le sous-traitant mettent en œuvre les mesures techniques et organisationnelles appropriées afin de garantir un niveau de sécurité adapté au risque »
- [1] « le responsable du traitement et le sous-traitant prennent des mesures afin de garantir que toute personne physique agissant sous l'autorité du responsable du traitement ou sous celle du sous-traitant, qui a accès à des données à caractère personnel, ne les traite pas, excepté sur instruction du responsable du traitement, à moins d'y être obligée par le droit de l'Union ou le droit d'un État membre. »
- [4] « Le traitement par un sous-traitant est régi par un contrat ou un autre acte juridique au titre du droit de l'Union ou du droit d'un État membre, qui lie le sous-traitant à l'égard du responsable du traitement, définit l'objet et la durée du traitement, la nature et la finalité du traitement, le type de données à caractère personnel et les catégories de personnes concernées, et les obligations et les droits du responsable du traitement. »
- [4] « ne traite les données à caractère personnel que sur instruction documentée du responsable du traitement, y compris en ce qui concerne les transferts de données à caractère personnel vers un pays tiers ou à une organisation internationale, à moins qu'il ne soit tenu d'y procéder en vertu du droit de l'Union ou du droit de l'État membre auquel le sous-traitant est soumis »
- [4] « prend toutes les mesures requises en vertu de l'article 32 »
- [5] « Lorsqu'un traitement doit être effectué pour le compte d'un responsable du traitement, celui-ci fait uniquement appel à des sous-traitants qui présentent des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées de manière à ce que le traitement réponde aux exigences du présent règlement et garantisse la protection des droits de la personne concernée. »

RÉPONSE :
Oui, c'est un problème si vous n'avez pas mis en place de cadre juridique et technique, car vous êtes responsable du traitement et devez garantir un niveau de sécurité adapté au risque [1]. Vous devez prendre des mesures pour garantir que vos salariés ne traitent pas les données à caractère personnel « excepté sur instruction du responsable du traitement » [1]. Pour encadrer cela, si vous utilisez ChatGPT comme outil de traitement pour votre compte, vous devez conclure un contrat avec le fournisseur (sous-traitant) qui définit l'objet, la durée, la nature et la finalité du traitement, ainsi que le type de données concernées [4]. Ce contrat doit prévoir que le sous-traitant ne traite les données « que sur instruction documentée du responsable du traitement » et prend « toutes les mesures requises en vertu de l'article 32 » [4]. Enfin, vous devez vous assurer que le sous-traitant présente « des garanties suffisantes quant à la mise en œuvre de mesures techniques et organisationnelles appropriées » [5].
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : traitement de données à caractère personnel ; responsable du traitement ; sous-traitant ; mesures techniques et organisationnelles appropriées ; transfert de données vers des tiers ; sécurité des données

Temps : recherche 60.2 s · génération 2.2 s (3359 tokens lus, 647 écrits, 480.5 tokens/s) · contrôle de pertinence 0.3 s · reformulation 0.4 s · attente des limites de l'API 289 s (non comptée)

## he01 — Comment je déclare la TVA chaque trimestre ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 97 : Rapports de la Commission
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_97
  [2] RGPD — règlement (UE) 2016/679, article 51 : Autorité de contrôle
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_51
  [3] RGPD — règlement (UE) 2016/679, article 27 : Représentants des responsables du traitement ou des sous-traitants qui ne sont pas établis dans l'Union
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_27
  [4] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [5] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : déclaration de TVA ; période d'imposition ; assujetti

Temps : recherche 58.3 s · génération 0.5 s (2617 tokens lus, 25 écrits, 452.4 tokens/s) · reformulation 1.0 s · attente des limites de l'API 34 s (non comptée)

## he02 — Si un salarié en CDI démissionne, combien de temps dure son préavis ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 12, paragraphe 3 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [2] RGPD — règlement (UE) 2016/679, article 12, paragraphe 1 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [3] RGPD — règlement (UE) 2016/679, article 12, paragraphe 4 : Transparence des informations et des communications et modalités de l'exercice des droits de la personne concernée
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_12
  [4] RGPD — règlement (UE) 2016/679, article 66 : Procédure d'urgence
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_66
  [5] RGPD — règlement (UE) 2016/679, article 64, paragraphe 7 : Avis du comité
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_64

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Reformulation de la question (termes ajoutés avant la recherche) : préavis de démission ; contrat à durée indéterminée ; période de préavis

Temps : recherche 64.3 s · génération 0.5 s (2247 tokens lus, 25 écrits, 198.3 tokens/s) · reformulation 0.6 s

## he03 — Tu as des idées pour organiser une fête de fin d'année pour les bénévoles avec un petit budget ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

### Extraits, sources, contrôles et avertissement (ajoutés par le code)

```text
Sources citées :
  aucune
Passages consultés mais non cités :
  [1] RGPD — règlement (UE) 2016/679, article 40, paragraphe 2 : Codes de conduite
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_40
  [2] RGPD — règlement (UE) 2016/679, article 66 : Procédure d'urgence
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_66
  [3] RGPD — règlement (UE) 2016/679, article 57, paragraphe 3 : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
  [4] RGPD — règlement (UE) 2016/679, article 57, paragraphe 1, points a) à t) : Missions
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_57
  [5] AI Act — règlement (UE) 2024/1689, article 95 : Codes de conduite pour l’application volontaire de certaines exigences
      https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02024R1689-20260727#art_95

Information, pas un conseil juridique : vérifiez les textes officiels cités et, en cas de doute, demandez l'avis d'un professionnel ou de la CNIL.
```

<details><summary>Texte brut écrit par le modèle (extraits compris)</summary>

```text
EXTRAITS : aucun
RÉPONSE : Les textes trouvés ne permettent pas de répondre à cette question.
```

</details>

Temps : recherche 66.8 s · génération 0.5 s (3549 tokens lus, 25 écrits, 527.3 tokens/s) · reformulation 0.2 s
