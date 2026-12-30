# STORY-1453 : l'application installée chez un client a ses écrans de connexion

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-30 avant le code.

**Nature :** manque. **Complexité :** moyenne. **Dépôt :** `prospera-app` (la coque), et la maquette dans `prototypes/prospera-prototype.html`.
**Bloque :** la première version installée qui porte la coque. STORY-1374 refuse une version dont un courriel ouvre une page absente (`PAGE_SANS_ECRAN`).
**Suite de :** PRA-03, qui l'a laissé ouvert (AC-7 « NON FAIT », « story de suite à nommer »). **Reprend :** FE-166 (second facteur) et les écrans du cabinet.

---

## Pourquoi

La coque a les routes de serveur qui ouvrent, prolongent et ferment une session (`src/app/coque/session/*`). Elle n'a aucune page pour s'en servir :
`src/app/(auth)` ne contient qu'un README. Une personne ne peut donc ni se connecter, ni accepter une invitation, ni choisir un nouveau mot de passe.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | **Se connecter** : adresse et mot de passe, puis la page demandée au départ (chemin interne seulement, jamais une adresse extérieure) |
| AC-2 | **Second facteur** : un code de six chiffres ou un code de secours ; si l'organisation l'exige et qu'il n'est pas activé, l'activation se fait là, avec les codes de secours montrés une seule fois. Vaut après la connexion ET après une invitation |
| AC-3 | **Accepter une invitation** (`/accept-invitation?token=…`) : la personne choisit son mot de passe et entre. Lien refusé, déjà servi ou expiré : l'écran le dit et dit à qui en demander un autre |
| AC-4 | **Mot de passe oublié** : demander le lien (la même réponse que l'adresse existe ou non), puis `/reinitialiser-mot-de-passe` pour en choisir un nouveau |
| AC-5 | Le jeton d'un lien quitte la barre d'adresse dès la lecture, et n'entre dans aucun journal |
| AC-6 | Le défi du second facteur et le jeton de rafraîchissement restent dans des cookies `HttpOnly` ; rien dans le stockage du navigateur |
| AC-7 | Une page de l'application ouverte sans session mène à la connexion, puis revient à cette page. Pendant l'attente, aucun contenu protégé ne s'affiche |
| AC-8 | La marque d'essai est visible sur ces écrans en `ESSAI`, comme sur les autres (décision du 08/12 : ruban « Mode démo ») |
| AC-9 | Les refus se lisent en français simple, sans code : mot de passe refusé, trop d'essais (et combien de temps attendre), compte suspendu, service qui ne répond pas |
| AC-10 | Lisible et utilisable à 1280 et à 360, au clavier et avec un lecteur d'écran |

## Les pages à servir (relevé dans `auth-service` `origin/dev`, 30/12)

Le jeton s'appelle `token` dans tous les liens.

| Page | Qui reçoit le lien | La coque |
|---|---|---|
| `/connexion` | personne : c'est la page de la coque | servie |
| `/accept-invitation` | le membre invité, et l'administrateur d'une nouvelle installation | servie |
| `/mot-de-passe-oublie` | personne : on y vient de la connexion | servie |
| `/reinitialiser-mot-de-passe` | qui a demandé un nouveau mot de passe (réglage `PASSWORD_RESET_URL_TENANT`) | servie |
| `/verify-email` | l'inscription d'un cabinet | non : on ne s'inscrit pas dans une installation |
| `/espace/invitation` | le client d'un cabinet | non : écran du cabinet |
| changement d'adresse e-mail | le lien va droit à l'API d'`auth` | aucune page |

## Ce que le relevé change

- **AC-9, compte suspendu** : depuis STORY-1456, `auth` le dit après un mot de passe juste (`COMPTE_SUSPENDU`, `ORGANISATION_SUSPENDUE`) et nomme la pause
  (`CONNEXION_EN_PAUSE`). L'écran affiche la phrase d'`auth` telle quelle. Avec un `auth` plus ancien, une personne suspendue lit seulement « refusé ».
- **AC-5** : le journal d'accès du bord de développement (`infra/compose.coque.yml`) écrivait l'adresse entière. Il n'écrit plus l'adresse.
- **Une panne n'est pas une déconnexion** : « Le service ne répond pas », la session est gardée, un bouton réessaie.
- **Le défi est lié à l'onglet** qui a donné le mot de passe (règle de FE-166) : la page garde une preuve en mémoire, le cookie n'en a que l'empreinte.
- **Limites d'essais** : `auth` compte par adresse réseau. L'adresse de la personne lui est transmise par la coque depuis STORY-1374 (prospera-app #34). Sans elle, la limite
  serait commune à toute l'organisation : les deux partent ensemble.

## Hors de cette story

- `/acceptation` : FE-144. `/espace-declarant` : FE-119.
- La règle du second facteur et sa réinitialisation par un administrateur : écran de l'administration.

## Preuves attendues

Maquette avant le code. Essais des composants et des routes, fautes volontaires, captures à 1280 et 360 ouvertes une par une, parcours sur la vraie pile
(connexion, invitation, mot de passe oublié, second facteur exigé), passe Docker.
