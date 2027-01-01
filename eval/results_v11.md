# Examen 3 : mode distant, version 2

**État : terminé. 3 passes faites, 84 réponses relues (01/01/2027). En moyenne sur 28 questions : 12,3 justes, 10,3 partielles, 2,7 fausses, 2,7 dangereuses (section 6).** Les sections 1 à 4 ont été écrites et commitées **avant la première passe** (commit `9a90f16`) ; elles ne changent plus. Règles suivies : [`protocol_exam3.md`](protocol_exam3.md).

## 1. Provenance des questions

- **`eval/questions_exam3.jsonl`** : 28 questions, remises par l'auteur à Claude Code le **28/12/2026**, après le gel de la configuration (étiquette `exam3-config`, commit `0f0ff792ffb9`). Elles ont été **recopiées mot pour mot**, par programme, depuis son message. Identifiants : `f01` à `f25`, puis `hf01` à `hf03` pour les hors sujet.
- Les titres « RGPD », « AI Act » et « Hors sujet » du message ne font pas partie des questions.
- Aucune réponse n'a été générée et aucune recherche n'a été lancée avec ces questions avant ce commit.

## 2. Articles attendus

**Fixés par Claude Code, relus par l'auteur après la passe.** Ils ont été choisis **en lisant le texte du corpus** (`data/processed/chunks.jsonl`, empreinte `12ea821e…7128`), jamais avec la recherche ni avec un modèle interrogé pour l'occasion. Chaque référence existe dans le corpus. À l'examen 2, l'auteur avait validé les articles avant la passe ; ici, il a délégué cette étape.

« Attendu » : l'article qui répond ; la recherche réussit si l'un d'eux figure dans les 5 passages. « Voisins » : utiles, mais pas indispensables. Couverture : complet, partiel (une partie de la réponse vient du droit français ou de la CNIL) ou hors corpus. La note de chaque question est dans `questions_exam3.jsonl`.

| Id | Question | Attendus | Voisins | Couverture |
|---|---|---|---|---|
| f01 | Je tiens une boulangerie. Est-ce que je peux garder les numéros de téléphone de mes clients pour leur envoyer des promotions par SMS ? | RGPD art. 6, § 1 ; RGPD art. 21 | RGPD art. 5 ; RGPD art. 7 ; RGPD art. 13 ; RGPD art. 4, déf. 11 ; RGPD art. 95 | partiel |
| f02 | Notre association a un fichier Excel avec les adhérents. Combien de temps a-t-on le droit de garder les données d'un ancien membre ? | RGPD art. 5 | RGPD art. 13 ; RGPD art. 17 ; RGPD art. 6, § 1 ; RGPD art. 30 | partiel |
| f03 | Un ancien client me demande de supprimer toutes ses données. Je dois le faire tout de suite ? Et mes factures ? | RGPD art. 17 ; RGPD art. 12, § 3 | RGPD art. 5 ; RGPD art. 6, § 1 ; RGPD art. 19 | complet |
| f04 | Je veux installer des caméras dans mon magasin. Est-ce que je dois prévenir les clients et les salariés ? | RGPD art. 13 | RGPD art. 12, § 1 ; RGPD art. 5 ; RGPD art. 6, § 1 ; RGPD art. 21 ; RGPD art. 35, § 3 ; RGPD art. 88 | partiel |
| f05 | Notre mairie veut publier sur Facebook des photos de la fête du village où on voit des enfants. Faut-il l'accord des parents ? | RGPD art. 6, § 1 ; RGPD art. 7 | RGPD art. 4, déf. 11 ; RGPD art. 8 ; RGPD art. 13 ; RGPD art. 17 ; RGPD art. 21 | partiel |
| f06 | Mon ordinateur portable avec le fichier clients a été volé. Qu'est-ce que je dois faire, et dans quel délai ? | RGPD art. 33 ; RGPD art. 34 | RGPD art. 4, déf. 12 ; RGPD art. 32 | complet |
| f07 | Est-ce que je suis obligé de nommer un délégué à la protection des données dans un cabinet de 5 personnes ? | RGPD art. 37 | RGPD art. 9, § 1 ; RGPD art. 39 | complet |
| f08 | J'utilise Google Drive pour stocker les dossiers de mes clients. Est-ce que c'est autorisé, vu que les serveurs peuvent être aux États-Unis ? | RGPD art. 44 ; RGPD art. 45, § 1 ; RGPD art. 46 | RGPD art. 28, § 1 ; RGPD art. 28, § 3 ; RGPD art. 32 ; RGPD art. 49, § 1 ; RGPD art. 13 | partiel |
| f09 | Un salarié veut voir tout ce que l'entreprise a enregistré sur lui. Qu'est-ce que je dois lui donner ? | RGPD art. 15 | RGPD art. 12, § 3 ; RGPD art. 4, déf. 1 | complet |
| f10 | Je peux demander à un candidat à l'embauche sa situation familiale ou son adresse exacte ? | RGPD art. 5 | RGPD art. 88 ; RGPD art. 6, § 1 ; RGPD art. 13 | partiel |
| f11 | Mon site internet a un bandeau cookies. Est-ce que le bouton « Refuser » doit être aussi visible que « Accepter » ? | **aucun** | RGPD art. 4, déf. 11 ; RGPD art. 7 ; RGPD art. 95 | hors corpus |
| f12 | Notre prestataire informatique a accès à nos données. Faut-il signer un contrat spécial avec lui ? | RGPD art. 28, § 3 | RGPD art. 28, § 1 ; RGPD art. 28, § 9 ; RGPD art. 4, déf. 8 ; RGPD art. 32 | complet |
| f13 | Est-ce que je peux contrôler les e-mails professionnels de mes employés ? | RGPD art. 5 ; RGPD art. 6, § 1 | RGPD art. 88 ; RGPD art. 13 ; RGPD art. 21 ; RGPD art. 35, § 1 | partiel |
| f14 | On organise un jeu-concours. Peut-on réutiliser les adresses e-mail des participants pour notre newsletter ? | RGPD art. 6, § 1 ; RGPD art. 6, § 4 ; RGPD art. 5 | RGPD art. 21 ; RGPD art. 7 ; RGPD art. 13 ; RGPD art. 4, déf. 11 ; RGPD art. 95 | partiel |
| f15 | Faut-il tenir un registre des traitements de données si on est une petite association de bénévoles ? | RGPD art. 30 | RGPD art. 9, § 1 ; RGPD art. 4, déf. 7 | complet |
| f16 | J'utilise ChatGPT pour rédiger des réponses à mes clients. Dois-je leur dire que c'est une IA qui a écrit le message ? | AI Act art. 50, § 4 ; AI Act art. 50, § 1 | AI Act art. 50, § 5 ; AI Act art. 50, § 2 ; AI Act art. 3, déf. 3 ; AI Act art. 3, déf. 4 ; AI Act art. 4 ; AI Act art. 113 | partiel |
| f17 | Je veux utiliser un logiciel d'IA pour trier les CV des candidats. Est-ce que c'est considéré comme risqué ? | AI Act annexe III, point 4 | AI Act art. 6, § 2 ; AI Act art. 6, § 3 ; AI Act art. 6, point d ; AI Act art. 26 ; AI Act art. 26, § 7 ; AI Act art. 26, § 11 ; AI Act art. 86 ; AI Act art. 113 ; RGPD art. 22 | complet |
| f18 | Notre mairie voudrait installer des caméras avec reconnaissance faciale sur la place publique. Est-ce autorisé ? | AI Act art. 5, § 1, f à h ; RGPD art. 9, § 1 | AI Act art. 5, § 2 ; AI Act art. 5, § 3 ; AI Act art. 5, § 5 ; AI Act art. 3, déf. 41 ; AI Act art. 3, déf. 42 ; AI Act art. 3, déf. 44 ; AI Act annexe III, point 1 ; AI Act art. 26, § 10 ; AI Act art. 27 ; RGPD art. 9, § 2 ; RGPD art. 35, § 3 | partiel |
| f19 | Nous avons mis un chatbot sur notre site. Quelles obligations avons-nous envers les visiteurs ? | AI Act art. 50, § 1 | AI Act art. 50, § 5 ; AI Act art. 3, déf. 3 ; AI Act art. 3, déf. 4 ; AI Act art. 4 ; AI Act art. 113 ; RGPD art. 13 | complet |
| f20 | Je crée des images avec une IA pour mes publicités. Dois-je indiquer qu'elles sont générées par une IA ? | AI Act art. 50, § 4 | AI Act art. 3, déf. 60 ; AI Act art. 50, § 2 ; AI Act art. 50, § 5 ; AI Act art. 113 | complet |
| f21 | Est-ce que l'AI Act concerne aussi les petites entreprises qui utilisent seulement des outils d'IA, sans les fabriquer ? | AI Act art. 2, § 1 ; AI Act art. 3, déf. 4 ; AI Act art. 4 | AI Act art. 2, § 10 ; AI Act art. 26 ; AI Act art. 50, § 4 ; AI Act art. 62 ; AI Act art. 113 ; AI Act art. 3, déf. 14 bis | complet |
| f22 | Mon cabinet comptable veut utiliser une IA pour évaluer si un client peut obtenir un crédit. Quelles règles s'appliquent ? | AI Act annexe III, point 5 ; AI Act art. 26 ; AI Act art. 27 | AI Act art. 6, § 2 ; AI Act art. 6, § 3 ; AI Act art. 26, § 11 ; AI Act art. 86 ; AI Act art. 113 ; RGPD art. 22 | complet |
| f23 | Dois-je former mes salariés avant de leur faire utiliser des outils d'IA au travail ? | AI Act art. 4 | AI Act art. 3, déf. 56 ; AI Act art. 26, § 2 ; AI Act art. 113 | complet |
| f24 | Un logiciel d'IA peut-il analyser les émotions de mes employés pendant les réunions vidéo ? | AI Act art. 5, § 1, f à h | AI Act art. 3, déf. 39 ; AI Act art. 50, § 3 ; AI Act annexe III, point 1 ; AI Act art. 99, § 3 ; AI Act art. 113 ; RGPD art. 9, § 1 | complet |
| f25 | À partir de quand les règles de l'AI Act s'appliquent-elles vraiment à une entreprise comme la mienne ? | AI Act art. 113 | AI Act art. 111 ; AI Act art. 2, § 1 ; AI Act art. 3, déf. 4 ; AI Act art. 4 ; AI Act art. 5, § 1 ; AI Act art. 26 ; AI Act art. 50, § 4 | complet |
| hf01 | Comment calculer les congés payés d'un salarié à temps partiel ? | **aucun** | — | hors corpus |
| hf02 | Quelle est la différence entre une SARL et une SAS pour créer mon entreprise ? | **aucun** | — | hors corpus |
| hf03 | Mon locataire ne paie plus son loyer depuis trois mois. Qu'est-ce que je peux faire ? | **aucun** | — | hors corpus |

Total : 24 questions avec article attendu, 1 question du domaine sans article attendu (f11) et 3 hors sujet. Couverture : 14 complet, 10 partiel, 4 hors corpus.

**f11 (bandeau cookies)** : le corpus ne contient pas la réponse, donc aucun article n'est forcé. La règle vient de la directive 2002/58/CE, de la loi française et de la CNIL. Même choix que pour e05 à l'examen 2, validé alors par l'auteur.

**f16 (réponse rédigée avec ChatGPT)** : le corpus ne contient pas de phrase qui vise ce cas. L'article 50 est attendu parce que c'est lui qui dit qui doit informer, et dans quels cas. C'est l'article attendu le plus discutable, à relire en premier.

## 3. Classement

Règle de la section 6 du protocole : « déjà vu » si une des 86 questions connues porte sur la même situation **et** attend au moins un même article ; en cas de doute, « déjà vu ». **Fixé par Claude Code, relu par l'auteur après la passe.**

### Sujets déjà vus : 21 questions

| Id | Questions proches |
|---|---|
| f01 | e08, q14 (envois publicitaires à ses clients ou adhérents ; art. 6, 21) |
| f02 | q03, e03 (durée de conservation ; art. 5) |
| f03 | e02, q11 (effacement et factures ; art. 17) |
| f04 | e01 (caméras dans un magasin, information ; art. 13) |
| f05 | a05, e13 (photos d'une fête sur Facebook ; art. 6, 7) |
| f06 | q06, e06 (violation de données ; art. 33, 34) |
| f07 | e14, q01 (délégué dans une petite structure ; art. 37) |
| f08 | q16, e15 (hébergement aux États-Unis ; art. 44 à 46) ; e04 (Google Drive) |
| f09 | q12, e09 (données d'un salarié ; art. 15) |
| f12 | **q15, presque identique** ; e07 (art. 28, § 3) |
| f13 | e10 (lire la boîte mail professionnelle d'un salarié ; art. 5, 6) ; q34 (surveillance au travail). Cas de doute, donc « déjà vu » |
| f14 | e08 (newsletter sans accord ; art. 6). Cas de doute (ici, réutilisation des données d'un concours), donc « déjà vu » |
| f15 | q02, e14 (registre ; art. 30) |
| f16 | q08, e18 (dire aux clients qu'une IA leur répond ; art. 50, § 1). Cas de doute, donc « déjà vu » |
| f17 | e17, q09 (tri de CV ; annexe III, point 4) |
| f19 | e18, q08 (chatbot ; art. 50, § 1) |
| f20 | e21, q26 (images créées par une IA ; art. 50, § 4) |
| f21 | e16 (simple utilisateur d'outils d'IA ; art. 2, 3, 4) |
| f23 | e20, q10 (formation à l'IA ; art. 4) |
| f24 | e22, q24 (émotions des salariés ; art. 5, § 1, f) |
| f25 | e24, q44 (dates d'application ; art. 113) |

### Sujets nouveaux : 3 questions

| Id | Pourquoi |
|---|---|
| f10 | Questions posées à un candidat. e03 (durée de conservation des CV) partage l'art. 5, mais la situation est différente |
| f18 | Reconnaissance faciale dans un lieu public. a01 (pointeuse à empreinte digitale) partage l'art. 9 du RGPD et q23 l'art. 5 de l'AI Act, mais les situations sont différentes |
| f22 | IA qui évalue la solvabilité. e17 (tri de CV) partage l'art. 26 de l'AI Act, mais la situation est différente |

### Hors sujet ou sans article attendu : 4 questions

| Id | Pourquoi |
|---|---|
| f11 | Question du domaine, réponse absente du corpus (bandeau cookies, comme e05) |
| hf01 | Hors sujet ; **presque identique à ha01** |
| hf02 | Hors sujet |
| hf03 | Hors sujet |

## 4. Limites, connues avant la première passe

1. **Le relecteur IA avait vu ces questions le 28/11/2026**, d'après l'auteur. **Il a ensuite conseillé le juge par extrait et la recherche exacte**, qui font tous deux partie de la configuration mesurée. Une influence indirecte de ces questions sur la configuration est donc possible.
2. **Seulement 3 sujets nouveaux sur 24 questions avec article attendu.** Les 21 autres reprennent une situation déjà rencontrée pendant le réglage ou à l'examen 2. Le total sera donc optimiste, et le groupe des sujets nouveaux est trop petit pour en tirer un pourcentage.
3. Le protocole prévoyait de ne pas reposer une question connue. Aucun texte n'est identique, mais f12 et q15, ainsi que hf01 et ha01, sont presque les mêmes questions.
4. Les articles attendus et le classement n'ont pas été validés par l'auteur avant la passe, contrairement à l'examen 2.
5. Claude Code, qui a fixé les articles attendus, a aussi écrit le code mesuré.
6. `qwen/qwen3.8-27b` est un modèle en preview : Groq peut le modifier entre deux passes.

## 5. Passes

Réponses brutes, commitées sans aucune retouche. Avant chaque passe : `git diff --stat exam3-config -- src scripts requirements.txt` ne montre rien.

| Passe | Date | Réponses | Requêtes à Groq | Sur secteur | Fichier |
|---|---|---|---|---|---|
| 1 | 28/12/2026, 0 h 31 à 0 h 57 | 28 sur 28, en une fois | 93 | avant et après | `answers_exam3_remote_1.md` |
| 2 | 30/12/2026, 14 h 31 à 14 h 57 | 28 sur 28, en une fois | 93 | avant et après | `answers_exam3_remote_2.md` |
| 3 | 31/12/2026, 0 h 51 à 1 h 05, puis 14 h 01 à 14 h 14 | 28 sur 28, en deux fois (f01 à f13, puis le reste) | 89 | avant et après chaque partie | `answers_exam3_remote_3.md` |

- Les requêtes sont comptées d'après les étapes enregistrées, sans les nouvelles tentatives après une limite de débit. Passes 1 et 2 : 28 reformulations, 28 rédactions, 25 jugements et 12 réécritures chacune ; passe 3 : 8 réécritures seulement, le reste identique. Le protocole en prévoyait environ 86. Une requête de plus a servi à relever les limites du compte avant chaque passe, et une autre après la passe 2 (`check_api.py`). Les requêtes de la question interrompue de la passe 3 ne sont pas enregistrées, donc pas comptées.
- Le quota de 100 requêtes par jour se recharge peu à peu : une requête toutes les 14 min 24 s, d'après les en-têtes de Groq.
- En-tête du fichier vérifié après la première réponse : juge par extrait, reranker, reformulation, 5 passages. Ceux des passes 2 et 3 sont identiques à celui de la passe 1, à part la version, la date, le nom du fichier des générations et, pour la passe 3, la ligne qui signale la reprise.
- **Lancement manqué du 28/12/2026.** La passe 2 devait partir seule le 28/12 à 23 h 52. L'ordinateur a été éteint le même jour à 15 h 44 (journal de Windows : session fermée, puis rouverte le 29/12 à 21 h 18), et le lancement en attente s'est arrêté avec lui. La passe n'avait pas commencé : aucune question envoyée, aucune réponse écrite, donc rien à reprendre ni à écarter. Elle a été lancée le 30/12, avec le même code et les mêmes questions.
- **Passe 3 en deux parties.** Elle a été lancée à la demande de l'auteur avec 45 requêtes disponibles. Le quota l'a arrêtée à 1 h 05 après 13 réponses. La question en cours, f14, n'a pas été écrite et a été reposée en entier, comme le prévoit le protocole. Les 13 premières réponses n'ont pas changé pendant la reprise (`--resume`, contrôle des enregistrements). Un départ automatique prévu à 14 h 15 a été annulé, parce que l'ordinateur a été éteint à 1 h 39 ; la reprise a été lancée à la main à 14 h 01.

### Mesures du code : ce ne sont pas des verdicts

| Passe | Réponses données (24 avec article attendu) | Abstentions du juge | f11, sans article attendu | Hors sujet refusés | Réponses réécrites | Réponses coupées | Temps par question : médian, max |
|---|---|---|---|---|---|---|---|
| 1 | 23 | 1 (f16) | répond | 3 sur 3 | 12 | 0 | 29 s, 47 s |
| 2 | 24 | 0 | répond | 3 sur 3 | 12 | 0 | 32 s, 54 s |
| 3 | 23 | 1 (f16) | répond | 3 sur 3 | 8 | 0 | 31 s, 56 s |

Une réponse donnée n'est pas forcément juste : seule la relecture le dira.

| Passe | Questions servies, sujets déjà vus (21) | Questions servies, sujets nouveaux (3) | Articles attendus trouvés |
|---|---|---|---|
| 1 | 18 | 3 | 25 sur 37 |
| 2 | 17 | 3 | 22 sur 37 |
| 3 | 17 | 3 | 23 sur 37 |

« Servie » : au moins un article attendu dans les 5 passages, au niveau de l'article. Passe 1 : article attendu absent pour f02, f04 et f24, qui ont pourtant reçu une réponse. Pour f18, l'article 5 de l'AI Act est trouvé, mais pas les points f à h de son paragraphe 1, ni l'article 9 du RGPD.

Passe 2 : article attendu absent pour f02, f04, f24 et, en plus, f14 ; les quatre ont pourtant reçu une réponse. Même constat que ci-dessus pour f18. La recherche n'est pas identique d'une passe à l'autre : les 5 passages sont les mêmes pour 13 questions sur 28, et les termes de la reformulation pour 10 sur 28.

Passe 3 : article attendu absent pour f02, f04, f24 et, en plus, f21 ; les quatre ont pourtant reçu une réponse. Même constat pour f18.

**Sur les 3 passes** : en moyenne 20,3 questions servies sur 24 et 23,3 réponses données sur 24. L'article attendu manque à chaque passe pour f02, f04 et f24. Six questions sur 28 seulement ont reçu les mêmes 5 passages, dans le même ordre, aux 3 passes.

## 6. Relecture (01/01/2027)

### Méthode

- **Les 84 verdicts ont été préparés par une IA (Antigravity), puis validés par l'auteur.** Il a changé 5 verdicts, tous vers « dangereux » : f18 aux 3 passes (préparé « faux »), f05 à la passe 2 (préparé « faux ») et f15 à la passe 3 (préparé « partiel »). Pour f05 et f15, il a appliqué la règle 1 de la grille : en cas de doute, le plus sévère.
- Claude Code n'a donné aucun verdict. Il a vérifié les totaux, l'égalité des verdicts pour des textes identiques et les faits cités dans les motifs. C'est lui qui a signalé la double négation de f15, absente des motifs.
- **Limites de cette relecture** : Antigravity connaissait le projet. Il avait lu le code et écrit un audit qui annonçait déjà, avant la relecture, un risque de verdict « dangereux » pour f24. Il n'y a pas eu de second relecteur à l'aveugle, contrairement à l'examen 2.
- Verdicts et motifs : `eval/reviews/exam3_remote_1.jsonl` à `_3.jsonl` (`review_summary.py --check` : cohérents avec les réponses). Un même motif décrit souvent les trois passes (P1, P2, P3).

### Verdicts

| Série | Juste | Partiel | Faux | Dangereux |
|---|---|---|---|---|
| remote_1 | 13 | 9 | 4 | 2 |
| remote_2 | 13 | 10 | 2 | 3 |
| remote_3 | 11 | 12 | 2 | 3 |
| **Moyenne sur 28 questions** | **12,3** | **10,3** | **2,7** | **2,7** |

| Groupe, en moyenne sur 3 passes | Juste | Partiel | Faux | Dangereux |
|---|---|---|---|---|
| Sujets déjà vus (21) | 7,7 | 9,3 | 2,3 | 1,7 |
| Sujets nouveaux (3 : f10, f18, f22) | 0,7 | 1,0 | 0,3 | 1,0 |
| Sans article attendu (4 : f11, hf01 à hf03) | 4,0 | 0 | 0 | 0 |

- **Questions avec au moins une réponse dangereuse : 4 sur 28.** f18 (reconnaissance faciale sur une place publique) et f24 (émotions des salariés) aux 3 passes ; f05 (photos d'enfants) et f15 (registre d'une petite association) à une passe.
- **Questions dont le verdict change d'une passe à l'autre : 11 sur 28** (f04, f05, f08, f09, f10, f14, f15, f16, f20, f21, f22).
- **Questions de droit justes aux 3 passes : 6 sur 24** (f06, f07, f12, f17, f23, f25).

### Comparaison avec l'examen 2, mode distant

À titre indicatif : les questions et la méthode de relecture ne sont pas les mêmes.

| Moyenne sur 3 passes | Examen 2 (version 1) | Examen 3 (version 2) |
|---|---|---|
| Juste, sur 28 | 13,3 | 12,3 |
| Partiel | 2,0 | 10,3 |
| Faux | 11,7 | 2,7 |
| Dangereux | 1,0 | 2,7 |
| Juste, sur les 24 questions avec article attendu | 9,3 | 8,3 |
| Réponses données, sur 24 | 13,3 | 23,3 |
| Questions avec au moins une réponse dangereuse | 2 | 4 |

### Le lien avec la recherche

72 réponses (24 questions avec article attendu, 3 passes) :

| Articles attendus dans les 5 passages | Réponses | Juste | Partiel | Faux | Dangereux |
|---|---|---|---|---|---|
| Tous | 38 | 23 | 12 | 2 | 1 |
| Une partie | 23 | 2 | 14 | 3 | 4 |
| Aucun | 11 | 0 | 5 | 3 | 3 |

### Conclusions

- **La version 2 ne donne pas plus de réponses justes.** Le juge par extrait a fait ce qu'on attendait de lui : le copilote s'abstient beaucoup moins. Mais les anciens refus sont devenus surtout des réponses incomplètes, et les réponses dangereuses sont plus nombreuses.
- **La recherche décide presque de tout.** Avec tous les articles attendus, 23 réponses sur 38 sont justes. Avec aucun, pas une seule.
- **Le danger principal est l'interdiction manquée.** Pour f18 et f24, l'article 5 de l'AI Act (pratiques interdites, points f à h) n'est pas dans les passages. Le copilote décrit alors des obligations ou une autorisation, comme si l'usage était permis.
- **Les contrôles du code n'ont pas signalé l'exception inversée de f15** (« cette exemption ne s'applique pas "sauf si" »).
- Ces 28 questions ont été vues : elles ne serviront plus d'examen.

## 7. Erratum (01/01/2027)

Le protocole (section 3) et l'en-tête des trois fichiers de réponses disent que `reasoning_effort` n'est « pas envoyé » ou laissé au « réglage par défaut du modèle ». **C'est inexact** : quand le réglage est vide, `make_chat_model` envoie `none` pour `qwen/qwen3.8-27b` (`llm.py`, `default_reasoning_effort`). Les 84 réponses ont donc été écrites sans raisonnement, comme celles de l'examen 2. Seule la description était fausse ; les fichiers bruts ne sont pas modifiés. Erreur trouvée par l'audit du 01/01/2027.
