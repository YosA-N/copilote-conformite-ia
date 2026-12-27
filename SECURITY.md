# Sécurité

Ce projet est un outil personnel, prévu pour **un seul utilisateur, sur son propre ordinateur**. Il n'est pas fait pour être mis en ligne.

## Signaler un problème

Ouvrez une [issue](https://github.com/YosA-N/copilote-conformite-ia/issues) qui dit seulement qu'il y a un problème de sécurité, **sans le détail** : une issue est publique. L'auteur vous répondra pour la suite. Ne copiez jamais une clé ni une donnée personnelle dans une issue.

## Ce que le projet protège

- **La clé de l'API** reste dans `.env`, que Git ignore. Aucun script ne l'affiche. Chaque commit et chaque Pull Request sont contrôlés par `scripts/scan_secrets.py`.
- **Vos questions** restent sur votre ordinateur en mode local. En mode distant, elles partent chez Groq ; le code refuse d'envoyer un e-mail, un téléphone, un IBAN ou un numéro de sécurité sociale qu'il reconnaît. C'est un filet, pas une garantie : n'écrivez aucune donnée personnelle.
- **Les réponses** ne montrent que des extraits retrouvés mot pour mot dans la loi, même si la question essaie de tromper le modèle.

La dernière revue de sécurité, avec ses résultats et ses limites, est dans [`docs/securite.md`](docs/securite.md).
