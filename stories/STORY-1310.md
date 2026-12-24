# STORY-1310 : les droits des agents sous mandat, et la borne du jeton

Status: in-progress (2026-12-23) — code prêt, auth #85 en file Docker de B. Lot 10 de B (la « story née des arbitrages » D-ak-2, avec la demande
de D pour STORY-1281, complétée le 23/12 pour STORY-1282).

**Points :** 3 · **Dépôt :** `prospera-auth-service` (PR auth #85, branche `MNV-1281-droits-b`, empilée sur `MNV-fe166`, auth #83)
**Dépend de :** 949 et 960 (`GET /moi/droits`), 938 et 1199 (le dirigeant de l'organisation). **Débloque :** 1281 (ia #41), 1282.
**Sources :** demande de D du 22/12 (STORY-1281, D-1281-17) ; `arbitrages-po-groupe-B-2026-12-17.md` point 14 (D-ak-2) ;
demande de A du 22/12 (FE-163 : la session du front n'expose aucun droit).

## Ce qui doit être vrai à la fin

1. **AC-1** — L'associé porte dix droits `automatisations:*` dans `perms[]` : les sept de 1281 (`mandat:consulter`,
   `mandat:delivrer`, `mandat:revoquer`, `interrupteur:basculer`, `execution:demander`, `execution:annuler`,
   `portee:portefeuille`) et trois pour 1282 (`regle:ecrire`, `regle:activer`, `arbitrage:decider`). Le collaborateur en a deux :
   `mandat:consulter` et `arbitrage:decider` (FE-192, D-192-6).
2. **AC-2** — `automatisations:autorite:fixer` est dans `perms[]` du dirigeant du cabinet, et de lui seul.
3. **AC-3** — Aucun rôle, personnalisé ou surchargé, ne peut porter ni retirer ce droit : refus nommé `DROIT_DU_DIRIGEANT`.
4. **AC-4** — Quand le dirigeant change, la version `dv` avance dans la même transaction ; le jeton suivant est juste.
5. **AC-5** — Le pire jeton possible tient dans 3 584 octets, mesuré sur un jeton réellement signé ; jamais de jeton tronqué. Un test,
   puis le démarrage, échouent avant qu'une connexion réelle ne casse.
6. **AC-6** — `GET /moi/droits` et le jeton disent la même chose, droit du dirigeant compris.
7. **AC-7** — Chaque lien d'un e-mail de compte ouvre la bonne application, à une page qui répond ; une base mal formée empêche
   le démarrage (défaut D-d168-3, ajouté le 23/12).

## Décisions

- **D-1310-1 — le droit du dirigeant tient à la personne, pas au rôle.** Il est au membre que `dirigeantDe` désigne (le
  dirigeant enregistré, sinon le fondateur du compte), tant qu'il est associé ou administrateur d'un cabinet. La règle s'applique
  dans `ResolutionDesDroitsService`, que lisent le jeton et `/moi/droits`. Elle réutilise `dirigeantDe` : pas de seconde définition.
- **D-1310-2 — fermé au moindre doute, et l'écran sait pourquoi** (PO, point 14 du 23/12). Sans dirigeant connu, ou si le
  dirigeant n'est plus membre, personne n'a ce droit, **pas même un associé unique**. `GET /moi/droits` rend `dirigeant { etat, nom? }`,
  calculé par la règle qui donne le droit. États et phrases d'écran ci-dessous.
- **D-1310-3 — l'ancien dirigeant perd le geste tout de suite** (changée par le PO, point 16 du 23/12). Son jeton porte encore le
  droit jusqu'à 15 minutes, et fermer ses sessions n'y changerait rien. La garde de « fixer l'autorité », dans `prospera-ia-service`,
  ne lit donc pas `perms[]` : elle lit `GET /moi/droits` au moment du geste, avec le jeton de l'appelant, **sans cache**, et refuse si
  le droit n'y est pas ou si auth ne répond pas (→ D, ia #41). Les autres droits gardent le délai de 15 minutes.
- **D-1310-4 — hors du catalogue des rôles.** Le droit n'apparaît pas parmi les droits à cocher d'un rôle, ni dans les droits d'un
  membre rendus par `GET /users` (ce sont ceux de son rôle).
- **D-1310-5 — la borne passe de 54 à 62 droits** ; `MAX_JETON_OCTETS` reste 3 584. Mesure ci-dessous.
- **D-1310-6 — D-ak-2 tranché : lire `/moi/droits`**, pas regrouper par famille. Un droit de famille changerait ce que chaque
  service lit dans `perms[]`, et le détail devrait quand même être lu par `/moi/droits`, qui existe déjà.

## Qui fixe l'autorité : les cinq états de `dirigeant`

Pour un cabinet, `GET /moi/droits` ajoute `dirigeant: { etat, nom? }`. L'écran n'a besoin d'une phrase que pour qui n'a pas le droit
`automatisations:autorite:fixer`.

| `etat` | Ce qu'il veut dire | `nom` | Phrase d'écran |
|---|---|---|---|
| `ENREGISTRE` | un dirigeant est enregistré, et il peut fixer l'autorité | oui | « Seul le dirigeant du cabinet, {nom}, fixe jusqu'où chaque associé peut déléguer à l'automatisation. Demandez-lui. » |
| `FONDATEUR` | aucun dirigeant enregistré : la personne qui a ouvert le compte en tient lieu | oui | « Seul {nom}, qui a ouvert le compte du cabinet, fixe jusqu'où chaque associé peut déléguer à l'automatisation. Demandez-lui. » |
| `INCONNU` | ni dirigeant enregistré, ni fondateur connu : personne ne peut | non | « Aucun dirigeant n'est enregistré pour ce cabinet. Demandez au support de Prospera de l'enregistrer. » |
| `HORS_DU_CABINET` | le dirigeant (ou le fondateur qui en tient lieu) n'est plus membre actif : parti, suspendu ou compte supprimé ; personne ne peut | non | « Le dirigeant du cabinet n'a plus accès à Prospera. Un administrateur du cabinet peut lui rendre son accès. S'il est parti, demandez au support de Prospera d'enregistrer le nouveau. » |
| `SANS_LE_ROLE` | il est membre actif, mais n'est plus ni associé ni administrateur ; personne ne peut | oui | « {nom}, dirigeant du cabinet, n'est plus associé. Un administrateur du cabinet peut lui rendre ce rôle. Si le dirigeant a changé, demandez au support de Prospera d'enregistrer le nouveau. » |

- **Champ absent** : organisation qui n'est pas un cabinet, compte `CLIENT_*`, ou version d'auth plus ancienne. L'écran dit alors
  « Seul le dirigeant du cabinet fixe jusqu'où chaque associé peut déléguer à l'automatisation. »
- **D-1310-10 — le nom ne sort que pour un membre du cabinet.** Un compte `CLIENT_*` ne reçoit rien du tout, ni nom ni état ; une autre
  organisation que celle du jeton est refusée avant toute lecture. Le nom d'une personne partie n'est pas rendu : il n'aide pas à agir.
- **Dépendance : la phrase « demandez au support » n'est vraie que si le support a un geste.** Aujourd'hui aucun écran ne change le
  dirigeant d'un cabinet, et la route interne (`naissance.controller.ts:109`) n'a encore aucun appelant (STORY-1199, « Nommé pour plus
  tard »). La route du support est STORY-1316, empilée sur #85 : elle passe **avant** l'ouverture de l'écran de l'autorité.

## Confirmer une adresse par un clic, plus en ouvrant un lien (demande de A, 23/12)

Des messageries ouvrent les liens toutes seules pour les vérifier. Un `GET` qui change l'identifiant de connexion et ferme les sessions,
ou qui vérifie une adresse à la place de son propriétaire, est donc un défaut.

- **D-1310-11 — deux `POST`, jeton dans le corps** : `/auth/confirm-email-change` et `/auth/verify-email`. Mêmes effets, mêmes refus,
  même limite de débit que les `GET`, qui sont marqués `deprecated` dans #85.
- **D-1310-12 — les `GET` et les anciens liens partent dans une petite PR suivante**, prête, à fusionner dès que A donne le SHA de ses
  pages. Le lien du changement d'adresse suit le compte : application `/confirmer-adresse`, client d'un cabinet
  `/espace/confirmer-adresse`, opérateur sans organisation `/confirmer-adresse` de la console. Un opérateur peut bien changer son
  adresse : `POST /users/me/email` ne demande ni rôle ni organisation.

## Mesure (23/12, jeton RS256 signé, clé de 2 048 bits)

Claims comptés au plus large : deux rôles, `dv`, `roleMetier` d'un rôle personnalisé, 13 audiences (les 12 de la recette et
`prospera-ia-service`).

| Jeton | Droits | Octets | Marge |
|---|---|---|---|
| Associé dirigeant d'un cabinet | 21 | 2 052 | 1 532 |
| Tous les droits de tenant du jeton | 39 | 2 811 | 773 |
| Pire cas : ces 39 et les 22 de la plateforme | 61 | 3 439 | 145 |
| À la borne, un droit de 37 caractères de plus | 62 | 3 492 | 92 |

Sans `arbitrage:decider`, le pire cas était à 60 droits et 3 391 octets.

La mesure d'avant comptait quatre audiences et ni `dv` ni `roleMetier` : elle était trop basse d'environ 300 octets. **Une
audience de plus coûte environ 29 octets** : un service neuf entame la même marge qu'un droit.

**Au prochain droit, rien n'entre plus dans le jeton** (D-1310-9). La dernière place reste libre exprès :

1. Le droit neuf va dans `droits-hors-jeton.ts`, et le service qui le garde lit `GET /moi/droits` (`droits` ∪
   `droitsHorsJeton`), comme `financement` et `ged`.
2. Pour rouvrir de la place, on sort d'abord les treize droits que lit `prospera-ia-service` (`automatisations:*` et `ia:*`) :
   environ 570 octets.

Trois gardes parlent avant qu'une connexion ne casse :

- le test de la borne rougit au 62e droit, une place avant la limite ;
- un autre rougit si, au pire cas, un droit et une audience de plus ne tiennent plus ensemble ;
- **au démarrage, auth signe le jeton du membre le plus chargé avec la vraie clé et les vraies audiences** (`AUTH_AUDIENCE` est un
  réglage, aucun test ne le voit). S'il dépasse 3 584 octets, le service refuse de démarrer et nomme la cause.

**Quand les 25 audiences de la plateforme seront ouvertes**, le membre le plus chargé, dirigeant d'un cabinet, reste à environ
3 130 octets : il se connecte. Seul le pire cas dépasserait (environ 3 760 octets, dès la dix-neuvième audience) : un compte à la
fois opérateur de la plateforme et dirigeant d'un cabinet, avec tous les droits. Le démarrage l'écrit au journal en erreur, sans
bloquer les autres ; l'étape 2 le règle.

## Les liens des e-mails de compte (AC-7)

Tous les liens partaient de `APP_PUBLIC_URL`, l'API. Celui de l'invitation d'un membre était mort partout, pas seulement en
développement : `/auth/accept-invitation` n'existe qu'en `POST`. Un seul fichier compose maintenant les liens
(`src/modules/mail/liens-de-compte.ts`), et un test interdit d'en composer ailleurs.

| Message | Ouvre | La page existe |
|---|---|---|
| Vérification de l'adresse | application, `/verify-email` | oui, sur `dev` |
| Invitation d'un membre (création, renvoi, mot de passe oublié, passage au réel) | application, `/accept-invitation` | oui, sur `dev` |
| Invitation d'un client du cabinet | application, `/espace/invitation` | sur `fe-168`, à fusionner (A) |
| Invitation d'un opérateur | console, `/accept-invitation` | **non**, demande → D |
| Changement d'adresse | API, `GET /auth/confirm-email-change` | l'API répond, en JSON ; page demandée à A |
| Mot de passe oublié | `PASSWORD_RESET_URL_*` | oui, `/reinitialiser-mot-de-passe` dans les deux fronts |

- **D-1310-8 — les bases des fronts découlent de ce que le démarrage exige déjà.** `FRONT_PUBLIC_URL` et `CONSOLE_PUBLIC_URL`
  absentes prennent l'origine du lien de réinitialisation de la même audience : aucun déploiement ne peut envoyer un lien vers
  `localhost` par oubli, et aucun ne casse à la mise à jour. `APP_PUBLIC_URL` est exigée en `staging` et `production`.
- `.env.example` ne donnait pas les `PASSWORD_RESET_URL_*`, pourtant exigées : le copier empêchait le service de démarrer. Corrigé.

## Points à relire

- **D-1310-7 — `automatisations:regle:activer` change de famille.** Il existait déjà, hors du jeton, pour `DIST_DG` (annexe B).
  L'ia le lit dans `perms[]` : il entre au jeton. Le DG du distributeur le garde ; `/moi/droits` le lui rend dans `droits` au lieu
  de `droitsHorsJeton`. Un service qui lit l'union des deux ne voit rien changer.
- **`automatisations:arbitrage:decider` n'est vérifié par aucune garde** à ce jour, ni dans ia #41 ni dans `MNV-1282`. La portée
  (un collaborateur, ses propres dossiers) devra être tenue par l'ia.

- **`TOUS`, dans `table-d-acces-cabinet.ts`, veut dire l'associé et le collaborateur**, et personne d'autre : ni l'archiviste, ni un
  client du cabinet, ni un rôle de distributeur. Un test compare la liste exacte des rôles porteurs de chaque droit.
  Un membre sans rôle attribué prend le rôle par défaut du cabinet : un administrateur est associé, un autre membre collaborateur.
  Le cabinet peut aussi donner ces droits à un rôle qu'il compose.

## Livré, en attente de la passe Docker

PR auth **#85** (brouillon, `MNV-1281-droits-b` `d88979f`, base `MNV-fe166` `202573a`). Elle remplace #84.

**Preuves sans Docker** (Node 24.24.0) : prettier, ESLint, tsc et build à 0 ; jest 1 867 réussis, un échec, et quatre suites rouges
sur 115 (le binaire Kafka bloqué sur ce poste), rejouées à 25/25 avec un module factice ; e2e 300/300 ; mutations 55/55 tuées. Détail en
commentaire de #85.

**Reste à la passe Docker**, jamais exécuté :

- l'étage `verification` : les quatre suites qui chargent le binaire Kafka, bloqué sur ce poste, n'ont tourné qu'avec un module factice ;
- `docker compose up` sain, avec la mesure du jeton au démarrage ;
- sur un vrai MongoDB : la transaction de `PUT /interne/organisations/{id}/dirigeant` et la lecture de `GET /moi/droits` ;
- un vrai jeton de dirigeant contre ia #41 ;
- une invitation ouverte depuis la boîte de Mailhog, jusqu'à la page de l'application.
