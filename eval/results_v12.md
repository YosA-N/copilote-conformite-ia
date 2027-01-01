# Vitesse de la recherche en mode distant (01/01/2027)

Ordinateur de l'auteur, sur secteur (i7-10750H, 6 fils, torch 2.15.0 sur processeur). Aucune requête à Groq.

## 1. Le problème

Une question en ligne demandait environ 30 s, dont 26 à 29 s de recherche (médianes des trois passes de l'examen 3). Deux causes :

- **le reranker** : il lit 20 textes par paquets de 8. Dans un paquet, les textes courts sont complétés jusqu'à la longueur du plus long (**padding**), et ce remplissage prend du temps sans changer les scores ;
- **l'adresse `localhost`** : Windows essaie d'abord `::1`, où Ollama n'écoute pas. Lire le numéro de version d'Ollama prend 2,05 s avec `localhost` et 0,001 s avec `127.0.0.1` (médianes de 5 essais).

## 2. Ce qui change

- `rerank.py` : les textes sont triés par longueur avant d'être mis en paquets, puis chaque score est rendu à son texte.
- `config.py` : `localhost` est remplacé par `127.0.0.1` dans `OLLAMA_BASE_URL`. Une autre adresse n'est pas touchée.

## 3. Résultat

Six recherches complètes, avant et après, en alternant l'ordre (reformulations enregistrées le 26/12/2026) :

| Question | Avant | Après | Mêmes 5 passages, même ordre |
|---|---|---|---|
| q04 | 28,3 s | 17,3 s | oui |
| q16 | 29,3 s | 21,7 s | oui |
| h05 | 22,9 s | 15,0 s | oui |
| q41 | 28,9 s | 18,7 s | oui |
| e02 | 28,7 s | 22,0 s | oui |
| e16 | 27,1 s | 20,0 s | oui |
| **Médiane** | **28,5 s** | **19,3 s (32 % de moins)** | 6 sur 6 |

Sur les 73 questions connues avec article attendu, les scores calculés par longueur redonnent les passages du 26/12/2026 pour 71 questions. Les deux autres ne viennent pas du tri : pour q34, le 5e passage avait été retiré faute de place dans le prompt ; pour e18, l'ancien index approximatif avait proposé un texte hors des 20 plus proches (corrigé depuis, `results_v10.md`). Sur 340 passages, l'écart de score est de 0,000007 au plus.

La première question après le lancement demande environ 8 s de plus : le modèle du reranker est chargé à ce moment.

## 4. Essayé et non retenu

- **Paquets plus petits**, une fois les textes triés (4 questions) : médianes de 17,2 s par 8, 17,1 s par 4, 16,5 s par 2 et 18,0 s par 1. Le gain (4 %) est sous le seuil fixé avant la mesure (10 %).
- **Calculs en INT8** : encore plus rapide (12,8 s au lieu de 17,5 s, médianes de 6 questions), mais la recherche perd a05 et e10 et ne gagne que a03.
- **Carte graphique** : non essayée. Il faudrait une autre version de PyTorch, de plusieurs Go.

## 5. Limites

Six questions chronométrées seulement, sur un seul ordinateur. Les réponses n'ont pas été générées de nouveau : les passages sont les mêmes, et rien d'autre ne change.
