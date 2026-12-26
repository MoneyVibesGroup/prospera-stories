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
5. **Faire le dossier de conformité** de Money Vibes, avec ses vraies pièces.
6. **Vérifier que le catalogue connaît** les modules `paiement` et `notification`.
7. **Installer** `paiement` et `notification` pour Money Vibes : c'est ce qui lui en donne le droit d'usage.

Les gestes 5 à 7 restent à la main : leurs routes sont ci-dessous. L'amorçage dépose des pièces factices : il ne doit
jamais servir ici.

## Les routes des gestes 5 à 7

Relues dans le code le 26/12/2026 : kyc-service `70b1658`, platform-catalog-service `63c5af7`. Adresses des services
eux-mêmes ; `{org}` est l'identifiant affiché au geste 1.

Chaque appel porte l'en-tête `Authorization: Bearer <jeton>`. Le jeton est `accessToken`, rendu par
`POST /api/v1/auth/login` d'auth-service, corps `{"email": "…", "password": "…"}`. Si le compte a la double
authentification, cette route rend un défi au lieu du jeton : le finir par `POST /api/v1/auth/login/second-facteur`.
Un administrateur de la plateforme a tous les droits du tableau, sauf le dépôt des pièces.

### Geste 5 : le dossier de conformité (kyc-service)

| | Méthode et chemin | Corps attendu | Droit | Réponse attendue |
| --- | --- | --- | --- | --- |
| a | `POST /api/v1/kyc/documents`, une fois par pièce | formulaire `multipart/form-data` : `type` = `RCCM`, puis `CFE` ; `file` = la pièce (PDF, JPEG ou PNG, 10 Mo au plus) | administrateur de l'organisation (`TENANT_ADMIN`), adresse vérifiée : la personne du geste 1 | 201 ; après la seconde pièce, le dossier passe `UNDER_REVIEW` |
| b | `GET /api/v1/admin/kyc/{org}` | aucun | `org:read` | 200, avec `status`, `documents[].id` et `etag` |
| c | `GET /api/v1/admin/kyc/{org}/documents/{id}/consultation` | aucun | `kyc:approve` ou `kyc:reject` | 200, un lien pour lire la pièce ; chaque appel laisse une trace |
| d | `POST /api/v1/admin/kyc/{org}/approve` | aucun ; en-tête `If-Match` = l'`etag` lu en b | `kyc:approve` | 200, `APPROVED` |

- L'organisation est lue dans le jeton de la personne qui dépose : elle doit s'être reconnectée (geste 3).
- La personne qui approuve doit être une autre que celle qui a déposé : le second administrateur du geste 4. ⚠️ Le
  service ne le vérifie pas, c'est à vous d'y veiller.

| Refus | Cause |
| --- | --- |
| 403 `EMAIL_NOT_VERIFIED` | l'adresse de la personne n'est pas vérifiée |
| 409 au dépôt | un envoi de la même pièce est en cours : recommencer |
| 422 au dépôt | fichier trop lourd, ou d'un autre format |
| 428 `PRECONDITION_REQUISE` | l'en-tête `If-Match` manque |
| 409 `KYC_DECISION_CONFLIT` | le dossier a changé depuis la lecture, ou n'est plus à revoir : refaire b |

### Geste 6 : le catalogue (platform-catalog-service)

| Méthode et chemin | Corps attendu | Droit | Réponse attendue |
| --- | --- | --- | --- |
| `GET /api/v1/catalog/admin/modules` | aucun | `catalog:manage` | 200, la liste ; `paiement` et `notification` y sont `ACTIVE`, avec au moins une version qui a un `manifeste` |

Il n'y a rien à déclarer : le service écrit lui-même ces modules à son démarrage (`paiement` 1.7.0 et `notification`
1.4.0 dans le code relu). S'il en manque un, lire la ligne « Manifestes — créés… » de son journal et prévenir l'équipe
technique. Ne pas le créer à la main : sans manifeste, un module ne s'installe pas (`MODULE_INCONNU`).

### Geste 7 : l'installation (platform-catalog-service)

| | Méthode et chemin | Corps attendu | Droit | Réponse attendue |
| --- | --- | --- | --- | --- |
| a | `PUT /api/v1/offres/{org}` | `{"modules": ["paiement", "notification"]}` ; cette liste remplace celle d'avant | `entitlement:grant` | 200, l'offre et sa `revision` |
| b | `POST /api/v1/installations` | `{"organisationId": "{org}", "modules": ["paiement", "notification"]}` | `entitlement:grant` | 201, le plan et son `_id` ; 200 si la même demande est rejouée |
| c | `GET /api/v1/installations/{plan}` | aucun | `org:read` | 200 ; attendre `statut` = `TERMINE` |
| d | `GET /api/v1/catalog/entitlements/{org}/paiement`, puis `…/notification` | aucun | `org:read` | 200, `status` = `ACTIVE` |

- `EN_ATTENTE` en c : une étape a échoué, le plan dit laquelle. Corriger, puis
  `POST /api/v1/installations/{plan}/reprendre` (aucun corps, droit `entitlement:grant`, 202).
- Une vérification a besoin de l'adresse du service du module, dans `INSTALLATION_SERVICES` du catalogue. Si `paiement`
  ou `notification` n'y est pas, l'autre route est, module par module, `PUT /api/v1/catalog/entitlements/{org}/{module}`,
  corps `{"versionCode": "<version lue au geste 6>", "status": "ACTIVE"}`, droit `entitlement:grant` : 201, ou 200 si le
  droit existait. Quand l'adresse y est, cette route refuse par 409 `INSTALLATION_PAR_LE_MOTEUR` : suivre a à d.

| Refus | Cause |
| --- | --- |
| 422 `MODULE_NON_SOUSCRIT` | l'offre (a) n'est pas enregistrée |
| 422 `MODULE_INCONNU` | module absent du catalogue, ou sans manifeste : revoir le geste 6 |
| 409 `INSTALLATION_EN_COURS` | un plan installe déjà ce module : le reprendre |
| 409 `MODULE_DEJA_INSTALLE` | il est déjà installé : passer à d |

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

**Pas encore essayé** : la commande dans l'image livrée, et l'enchaînement complet (gestes 1 à 7) sur une vraie pile.
