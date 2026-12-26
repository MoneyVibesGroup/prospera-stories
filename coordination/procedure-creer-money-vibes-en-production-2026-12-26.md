# Procédure : créer l'organisation Money Vibes en production

Pour l'exploitant. À faire une fois, avant d'ouvrir le parrainage et les fournisseurs de paiement (AP-60).
En développement et en recette, `npm run amorcer` (paiement-service) fait tout ; il refuse la production.

## Avant de commencer

- Les services tournent et répondent. auth-service contient la commande `creer-la-plateforme` (AP-60).
- Une personne est déjà administrateur de la plateforme, avec un compte actif. Le tout premier vient des variables
  `PLATFORM_ADMIN_EMAIL` et `PLATFORM_ADMIN_PASSWORD` d'auth-service, lues au premier démarrage.
- Cette personne n'appartient à aucun cabinet.

## Les gestes, dans l'ordre

1. **Créer l'organisation**, dans le conteneur d'auth-service :

   ```bash
   node dist/seeds/creer-la-plateforme.js --nom "<nom>" --pays TG --administrateur <adresse>
   ```

   La personne nommée devient administrateur de l'organisation. La commande ne donne aucun rôle de plateforme et
   n'écrit aucun mot de passe. Elle affiche l'identifiant de l'organisation. On peut la relancer : elle n'écrit que
   ce qui manque.
2. **Écrire l'identifiant** dans `ORGANISATION_PLATEFORME` (paiement-service) et `ORGANISATION_PLATEFORME_ID`
   (notification-service), puis relancer ces deux services. Avec le `docker-compose.yml` racine, la seule variable
   `ORGANISATION_PLATEFORME` sert les deux.
   ⚠️ Sans cette variable, ce fichier met un identifiant de développement : les pages répondraient 404.
3. **Se reconnecter à la console.** Une session ouverte avant ne connaît pas l'organisation.
4. **Inviter un second administrateur** : console, « Rôles & accès », « Inviter une personne ». Personne ne peut
   changer son propre rôle : avec un seul administrateur, un accès perdu ne se répare pas depuis la console.
5. **Faire le dossier de conformité** de Money Vibes, avec ses vraies pièces. Il est approuvé par une autre personne que
   celle qui l'a déposé.
6. **Déclarer les modules** `paiement` et `notification` au catalogue, avec leur version, s'ils n'y sont pas.
7. **Donner à Money Vibes le droit d'usage** de `paiement` et de `notification`.

Les gestes 5 à 7 restent à la main. L'amorçage dépose des pièces factices : il ne doit jamais servir ici. Ses routes
sont celles de la production, listées dans `docs/AMORCAGE-MONEY-VIBES.md` de paiement-service.

## Contrôle final

Avec le compte de l'administrateur, reconnecté :

- la page du parrainage s'ouvre et ne répond plus 404 ;
- la page des fournisseurs de paiement s'ouvre et ne répond plus 404 ;
- « Rôles & accès » ne montre plus le bandeau sur l'organisation, et l'administrateur y est rattaché.

| Ce qu'on voit | Cause probable |
| --- | --- |
| 404 partout | identifiant absent ou faux dans la variable, service pas relancé, ou session ouverte avant le geste 1 |
| 403 | conformité pas approuvée, ou droit d'usage pas donné |

## Si la commande refuse

Un refus n'écrit rien.

| Refus | Quoi faire |
| --- | --- |
| `PAS_ADMINISTRATEUR_DE_LA_PLATEFORME` | vérifier l'adresse ; le compte doit être actif et `PLATFORM_ADMIN` |
| `MEMBRE_D_UNE_AUTRE_ORGANISATION` | nommer un autre administrateur : un compte n'a qu'une organisation |
| `PLATEFORME_DIFFERENTE` | elle existe sous un autre nom ou pays ; la commande les affiche : relancer avec ceux-là |
| `PLUSIEURS_ORGANISATIONS` | prévenir l'équipe technique : une seule doit rester |
| `APPARTENANCE_SUSPENDUE` | un autre administrateur lève la suspension dans la console, puis relancer |

Une personne déjà membre de Money Vibes garde son rôle dans l'organisation : la commande ne la fait pas monter.

**Pas encore essayé** : la commande dans l'image livrée, et l'enchaînement complet sur une vraie pile.
