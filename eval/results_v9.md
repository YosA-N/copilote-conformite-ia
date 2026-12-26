# Résultats v9 : le juge de la version 2, en mode distant (26/12/2026)

Branche `v2/judge`. **Mesures du code, sans aucun verdict juridique : la relecture de l'auteur est à faire.** La configuration par défaut n'a pas changé (`ANSWER_JUDGE=on`), et le mode local non plus.

## 1. Question et méthode

À l'examen 2, en mode distant, le juge s'est abstenu alors que l'article attendu était dans les passages (e03, e08, e11, e12, e13, e21, e25). Peut-on réduire ces abstentions sans créer de réponse dangereuse ?

Jeu de réglage : v0, v1, v2, questions de l'auteur et examen 2, soit 86 questions (73 avec un article attendu, 13 sans : 12 hors sujet et e05).

| Série | Ce qui change | Appels à l'API |
|---|---|---|
| **a** `answers_v9a_remote.md` | Référence : juge actuel, un seul OUI ou NON pour tous les extraits | génération complète, enregistrée dans `eval/runs/answers_v9a_remote.jsonl` |
| **b** `answers_v9b_remote.md` | Rejeu de a **sans juge** ; vérification mot pour mot et autres contrôles actifs | aucun |
| **c** `answers_v9c_remote.md` | Rejeu de a avec le **juge par extrait** (`ANSWER_JUDGE=extracts`) | 69 verdicts et 15 réécritures |

b et c rejouent les mêmes passages et le même texte du modèle : seul le contrôle qui suit la génération change.

Suite donnée au verdict du juge par extrait :
- tous utiles : réponse gardée telle quelle ;
- aucun utile : abstention ;
- une partie seulement : réponse réécrite avec les seuls extraits utiles, puis repassée par tous les contrôles ;
- numéro manquant : NON ;
- sortie illisible : réponse affichée avec une alerte.

```powershell
.venv\Scripts\python scripts\answer_questions.py --backend openai --version v9a_remote --record --resume --questions <les 6 fichiers>
.venv\Scripts\python scripts\replay_answers.py --from v9a_remote --judge off --backend openai --version v9b_remote --questions <les 6 fichiers>
.venv\Scripts\python scripts\replay_answers.py --from v9a_remote --judge extracts --backend openai --version v9c_remote --resume --questions <les 6 fichiers>
.venv\Scripts\python scripts\compare_answers.py a=eval\answers_v9a_remote.md b=eval\answers_v9b_remote.md c=eval\answers_v9c_remote.md
.venv\Scripts\python scripts\judge_report.py eval\answers_v9a_remote.md b=eval\answers_v9b_remote.md c=eval\answers_v9c_remote.md
```

## 2. Résultats

| Mesure | a. Juge actuel | b. Sans juge | c. Juge par extrait |
|---|---|---|---|
| Réponses données (sur 73) | 57 | 69 | 68 |
| Abstentions du juge | 12 | 0 | 1 (e01) |
| **Abstentions avec l'article attendu présent** | **8** | **0** | **0** |
| Refus avant le juge, aucun extrait vérifié (sur 73) | 4 | 4 | 4 |
| Questions sans article attendu refusées (sur 13) | 13 | 13 | 13 |
| **Réponses données sans l'article attendu dans les passages** | **3** | **7** | **6** |
| Extraits vérifiés / recopiés, génération d'origine | 339 / 347 | 339 / 347 | 339 / 347 |
| Extraits jugés NON | — | — | 28, sur 16 questions |
| Extraits vérifiés / recopiés, 15 réponses réécrites | — | — | 51 / 53 |
| Alertes du code, hors juge (réponses concernées) | 26 (19) | 33 (24) | 34 (25) |
| Mots par réponse, médiane | 154 | 152 | 139 |
| Temps du juge, médiane (max) | 0,2 s (4,5 s) | — | 0,3 s (0,5 s) sans réécriture ; 1,4 s (2,4 s) avec |
| Temps total par question, médiane | 43 s | 43 s | 44 s |

**Les 7 questions de l'examen 2** : dans la référence, 6 sont encore des abstentions (e03, e08, e12, e13, e21, e25) et e11 reçoit déjà une réponse. En b et en c, les 7 reçoivent une réponse. q34 et a05, qui étaient dans le même cas, aussi.

**Verdicts du juge par extrait, sur 69 questions** : 53 fois tous les extraits sont utiles, 15 fois une partie, 1 fois aucun. Aucune sortie illisible, et aucune réponse réécrite n'a recopié un extrait écarté.

## 3. Points à surveiller pendant la relecture

- **Le juge par extrait n'arrête presque plus rien** : 1 abstention sur 69, contre 12 avec le juge actuel. Pour l'essentiel, c équivaut à b avec 15 réponses réécrites.
- **Trois nouvelles réponses sont données sans l'article attendu dans les passages** : a02, a04 et e04. Le juge actuel s'abstenait. Sans juge, e01 s'y ajoute. C'est la situation où le modèle a déjà répondu à tort avec assurance (`results_v2.md`, diagnostic de heldout_v3) : à relire en premier.
- **La réécriture raccourcit** : 154 mots avant, 111 après (médiane des 15). Huit réponses perdent plus de 30 % : q09, q10, q36, a04, a05, e04, e21, e23. À vérifier : la réponse reste-t-elle complète ?
- **Nouvelles alertes après réécriture** : e11 (sens d'une condition changé, liste incomplète), e22 (absence ou impossibilité affirmée sans extrait), q28 (texte entre « » introuvable), a02 (passage cité sans extrait vérifié). Ce sont des signaux, pas des erreurs établies.

## 4. Réponses qui changent

22 questions changent entre a, b et c ; les 64 autres sont identiques dans les trois séries. « Mots » : longueur en b, puis en c si la réponse est réécrite.

| # | a | b | c | Extraits jugés NON | Mots | Article attendu présent | Question |
|---|---|---|---|---|---|---|---|
| q09 | réponse | réponse | **réécrite** | 1 sur 4 | 109 → 69 | oui | Puis-je utiliser une IA pour trier des CV ? |
| q10 | réponse | réponse | **réécrite** | 2 sur 6 | 296 → 166 | oui | Mes salariés ou bénévoles utilisent une IA générative : ai-je des obligations ? |
| q22 | réponse | réponse | **réécrite** | 1 sur 3 | 113 → 111 | oui | Le consentement d'une personne doit-il être donné par écrit ? |
| q28 | réponse | réponse | **réécrite** | 1 sur 5 | 154 → 117 | oui | Un adhérent nous signale que son adresse et sa date de naissance sont fausses dans notre fichier : devons-nous les corriger, et dans quel délai ? |
| q34 | abstention | réponse | réponse, comme b | 0 | 186 | oui | Puis-je installer des caméras dans l'atelier pour surveiller le travail de mes salariés ? |
| q36 | réponse | réponse | **réécrite** | 2 sur 6 | 212 → 105 | oui | Un ancien bénévole menace de se plaindre de nous auprès de la CNIL : en a-t-il le droit, et quels autres recours a-t-il ? |
| a02 | abstention | réponse | **réécrite** | 3 sur 6 | 85 → 80 | **non** | Un partenaire commercial me propose de racheter notre fichier clients. Est-ce que je peux le lui vendre ? |
| a04 | abstention | réponse | **réécrite** | 1 sur 2 | 127 → 71 | **non** | Pendant nos réunions, un outil d'IA enregistre la discussion et rédige le compte rendu tout seul. Est-ce que je dois prévenir les participants ? |
| a05 | abstention | réponse | **réécrite** | 2 sur 6 | 141 → 93 | oui | On veut publier sur notre site et sur Facebook les photos de la fête de l'association, où l'on voit des adhérents et leurs enfants. Faut-il leur demander la permission ? |
| e01 | abstention | réponse | abstention | 5 sur 5 | 131 | **non** | Je veux installer des caméras dans mon magasin et dans la salle de pause. J'en ai le droit ? Qu'est-ce que je dois dire à mes salariés ? |
| e03 | abstention | réponse | réponse, comme b | 0 | 91 | oui | Combien de temps je peux garder les CV des candidats que je n'ai pas retenus ? |
| e04 | abstention | réponse | **réécrite** | 3 sur 6 | 179 → 102 | **non** | Notre association garde la liste des bénévoles (adresses, téléphones) dans un fichier Excel partagé sur Google Drive. C'est un problème ? |
| e06 | réponse | réponse | **réécrite** | 1 sur 6 | 279 → 267 | oui | La boîte mail de l'accueil a été piratée hier. Qu'est-ce que je dois faire ? Je dois prévenir quelqu'un ? |
| e08 | abstention | réponse | réponse, comme b | 0 | 145 | oui | Je peux envoyer notre newsletter à mes anciens clients sans leur demander leur accord ? |
| e11 | réponse | réponse | **réécrite** | 1 sur 6 | 315 → 273 | oui | Dans notre organisme de formation, on demande aux stagiaires leur numéro de sécurité sociale et des informations sur leur handicap. On a le droit ? |
| e12 | abstention | réponse | réponse, comme b | 0 | 162 | oui | Je peux suivre les véhicules de mes techniciens par GPS ? |
| e13 | abstention | réponse | réponse, comme b | 0 | 85 | oui | On veut publier sur Facebook des photos des bénévoles prises pendant notre fête annuelle. Il faut leur accord écrit ? |
| e20 | réponse | réponse | **réécrite** | 1 sur 5 | 121 → 112 | oui | On m'a dit que je dois former mes salariés à l'IA. C'est vraiment obligatoire ? |
| e21 | abstention | réponse | **réécrite** | 1 sur 4 | 167 → 108 | oui | On crée nos visuels pour les réseaux sociaux avec une IA. Il faut écrire qu'ils sont générés par IA ? |
| e22 | réponse | réponse | **réécrite** | 2 sur 5 | 131 → 147 | oui | Un fournisseur nous propose un outil qui analyse les émotions des salariés pendant les visioconférences. On a le droit de l'utiliser ? |
| e23 | réponse | réponse | **réécrite** | 1 sur 6 | 253 → 137 | **non** | Si l'outil d'IA qu'on a acheté se trompe et écarte injustement un candidat, qui est responsable : moi ou le fournisseur ? |
| e25 | abstention | réponse | réponse, comme b | 0 | 166 | oui | Mes salariés copient des données clients dans ChatGPT pour aller plus vite. C'est un problème ? Comment je peux encadrer ça ? |

## 5. Extraits jugés NON qui contiennent une exception ou une limite

Recherche de « sauf », « à moins que », « à l'exception » et « ne s'applique pas » : 4 extraits sur les 28 jugés NON.

- **q10**, passage [3] « Les fournisseurs veillent à ce que les systèmes d’IA destinés à interagir directement avec des personnes physiques soient conçus et développés de manière que les personnes physiques concernées soient informées qu’elles interagissent avec un système d’IA, sauf si cela ressort clairement du point de vue d’une personne physique normalement informée et raisonnablement attentive et avisée, compte tenu des circonstances et du contexte d’utilisation. »
- **a04**, passage [1] « Cette obligation ne s’applique pas aux systèmes d’IA dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers, sauf si ces systèmes sont mis à la disposition du public pour permettre le signalement d’une infraction pénale. »
- **e21**, passage [1] « Cette obligation ne s’applique pas lorsque l’utilisation est autorisée par la loi à des fins de prévention ou de détection des infractions pénales, d’enquêtes ou de poursuites en la matière. »
- **e22**, passage [1] « Cette obligation ne s’applique pas aux systèmes d’IA utilisés pour la catégorisation biométrique et la reconnaissance des émotions dont la loi autorise l’utilisation à des fins de prévention ou de détection des infractions pénales ou d’enquêtes en la matière, sous réserve de garanties appropriées pour les droits et libertés des tiers et conformément au droit de l’Union. »

L'extrait de q10 vise le fournisseur, un cas que le prompt du juge demande de garder « s'il concerne la situation décrite » : à examiner.

Les 28 extraits écartés figurent dans `answers_v9c_remote.md`, sous chaque réponse concernée.

## 6. Vérifié et supposé

**Vérifié :**
- le rejeu est fidèle : b diffère de a sur les 12 abstentions du juge et sur rien d'autre ; en c, les 53 réponses gardées sont identiques à celles de b ;
- le prompt du code est identique, au caractère près, à celui que l'auteur a validé le 26/12/2026 ;
- le corpus n'a pas changé depuis la référence (empreinte de chaque passage contrôlée) ;
- `qwen/qwen3.8-27b` répond toujours ; quota relevé le 26/12/2026 : 100 requêtes par jour (1 000 en novembre).

**Limites et suppositions :**
- **une seule passe** : le modèle et le juge varient d'une passe à l'autre (`results_v6.md`, section 6.5). Un écart d'une ou deux réponses entre b et c ne prouve rien ;
- 85 réponses de la référence datent des 28 et 29/11, et he03 du 26/12 : le modèle, en preview, a pu changer entre-temps. he03 est hors sujet et refusée ;
- ces 86 questions ont toutes déjà été vues : ces chiffres sont ceux d'un réglage, pas d'un examen ;
- temps de recherche faussés pour h03, q31, q32 et h08 (132 à 601 s, cause inconnue) et pour he03 (sur batterie).

**Correction pendant la mesure** : en c, e01 affichait à tort « aucun extrait retrouvé mot pour mot », alors que 5 l'étaient. Le code est corrigé, avec un test, et e01 seule a été rejouée : même verdict, 85 autres réponses inchangées.

## 7. Relecture de l'auteur

À faire. Aucun réglage par défaut ne change avant.
