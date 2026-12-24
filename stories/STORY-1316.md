# STORY-1316 : changer le dirigeant d'un cabinet, par le support de la plateforme

Status: in-progress (2026-12-23) — contrat écrit avant le code. Lot 10 de B, née de STORY-1310.

**Points :** 3 · **Dépôt :** `prospera-auth-service` (branche `MNV-1316-dirigeant-b`, empilée sur auth #85)
**Dépend de :** 1310 (états du dirigeant), FE-166 / auth #83 (la porte du support), les trois modèles d'e-mail de D.
**Débloque :** l'ouverture de l'écran de l'autorité (FE-192) ; la console (D).

## Pourquoi

Le dirigeant d'un cabinet fixe seul jusqu'où chaque associé peut déléguer à l'automatisation, et attribue seul le droit de consentir. Rien ne permet d'en
changer : la route interne (`PUT /interne/organisations/{id}/dirigeant`, STORY-1199) n'a encore aucun appelant, et la console n'a pas de
geste. Quand le fondateur part, le cabinet est bloqué, et l'écran lui dit « demandez au support ». Il faut que le support puisse répondre.

## Ce qui doit être vrai à la fin

1. **AC-1** — Un opérateur `PLATFORM_ADMIN`, et lui seul, change le dirigeant d'un cabinet, avec le code de sa propre double
   authentification, un motif et les preuves vues, toujours écrits.
2. **AC-2** — Le nouveau dirigeant est membre actif du cabinet, et associé ou administrateur. Jamais un client du cabinet, jamais un
   compte de la plateforme, jamais l'opérateur lui-même. Chaque refus a son nom.
3. **AC-3** — Le changement, la version `dv` des droits, la piste du cabinet et le journal d'administration tiennent dans une seule
   transaction.
4. **AC-4** — L'ancien dirigeant, le nouveau et les autres opérateurs actifs reçoivent un e-mail ; la réponse dit si l'un d'eux n'est pas parti.
5. **AC-5** — Désigner la personne déjà enregistrée ne change rien : ni écriture, ni trace, ni e-mail.
6. **AC-6** — L'écran lit l'état actuel et les personnes qui peuvent être désignées, par la règle même qui refuse les autres.
7. **AC-7** — La procédure du support dit quelles preuves demander.
8. **AC-8** (demande de D pour STORY-1281) — Le dirigeant du cabinet, et lui seul, peut savoir si une personne est un associé du cabinet au
   moment où il fixe son autorité. La réponse ne donne ni nom ni coordonnées, et ne dit jamais qu'un compte existe ailleurs.
9. **AC-9** (demande de D pour STORY-1281) — ia sait, sans jeton d'utilisateur, si des personnes sont encore associées d'un cabinet et qui en est
   le dirigeant, avec un secret qui n'ouvre rien d'autre. Mêmes états, même règle qu'à l'AC-8 ; ni nom ni coordonnées.

## Décisions

- **D-1316-1 — un seul service change le dirigeant.** La route interne du moteur et celle du support passent par lui ; l'ancien dirigeant
  est relu dans la transaction, donc la trace est juste même si deux gestes se croisent.
- **D-1316-2 — la porte est celle de FE-166**, sortie en un service commun : opérateur relu en base, double authentification active, code
  neuf, vérifiés avant toute lecture du cabinet.
- **D-1316-3 — les cabinets seulement** (confirmé par le PO, point 20 du 23/12). Ailleurs, un dirigeant n'est pas forcément « associé » :
  la règle serait à écrire. Le refus nommé dit que ce geste ne vaut que pour un cabinet, et ne promet aucun autre chemin : la route interne
  du moteur n'a pas d'appelant.
- **D-1316-4 — la piste du cabinet est celle de la sécurité** (`GET /organizations/me/second-facteur/piste`), avec l'acte neuf
  `DIRIGEANT_CHANGE`. Une seconde piste obligerait le cabinet à chercher à deux endroits.
- **D-1316-5 — les sessions de l'ancien dirigeant restent ouvertes** (PO, point 16 du 23/12) : les fermer n'annule pas un jeton déjà
  émis. La garde du geste lit `/moi/droits` à l'instant.
- **D-1316-6 — l'ancien dirigeant n'apprend pas le nom du nouveau par l'e-mail** : il peut ne plus être membre du cabinet.
- **D-1316-7 — un client du cabinet ne peut pas non plus être désigné par le moteur** : la route interne le refuse aussi
  (`422 DIRIGEANT_EST_UN_CLIENT`). Elle n'exigeait qu'un membre actif.

- **D-1316-8 — les preuves et les délais** sont dans la procédure du support (PO, point 19) : `coordination/procedure-support-second-facteur-2026-12-23.md`.
- **D-1316-9 — « est-ce un associé ? » se demande à auth, au moment du geste** (`GET /organizations/me/associes/{userId}`). Le droit de
  l'appelant est relu en base par la règle de `GET /moi/droits`, jamais dans son jeton : l'ancien dirigeant est refusé tout de suite. Le
  refus reprend un code qui existe déjà, `DROIT_DU_DIRIGEANT`. Une personne inconnue, d'une autre organisation, invitée, suspendue ou
  supprimée reçoit une seule et même réponse, `HORS_DU_CABINET`. Un compte client du cabinet n'est jamais un associé.
- **D-1316-10 — une lecture pour ia, avec son propre secret** (`POST /interne/associes/etats`, `ASSOCIES_JETON_IA`). ia n'entre pas dans
  `IDENTITES_DE_SERVICE` : cette liste donne des jetons de service, valables ailleurs. Les états et le dirigeant sortent des mêmes documents
  lus une fois. `cabinet` dit si l'organisation en est un : un cabinet que tous ses associés ont quitté ne se confond pas avec une
  organisation d'un autre type. Une organisation inconnue reçoit 404 `ORGANISATION_INCONNUE`, comme pour un jeton de service.
- **D-1316-11 — « membre actif » demande un compte actif, partout** : un compte invité ou suspendu ne l'est pas, même si son appartenance
  l'est. `GET /moi/droits` et l'état du dirigeant (STORY-1310) ne regardaient que la suppression du compte ; ils suivent maintenant la même
  règle. Sinon une personne aurait été « hors du cabinet » et dirigeant à la fois.

## Critères de la story qui met le premier distributeur en service

Cette story n'a pas encore de fiche : le programme ne porte que la « recette du distributeur » (groupe C, S13). Qui l'écrit y recopie ces
trois critères. Sans eux, un distributeur dont le dirigeant part n'a **aucune** issue.

1. La règle « qui peut être désigné dirigeant chez un distributeur » est écrite et tranchée par le PO, puis codée dans `refusPourLeSupport` ;
   la route du support s'ouvre alors aux distributeurs (**groupe B**, `prospera-auth-service`).
2. La partie A du moteur (`platform-catalog-service`, **groupe B**) appelle `PUT /interne/organisations/{id}/dirigeant` quand l'état voulu
   appliqué porte un dirigeant enregistré : l'appel que STORY-1199 a nommé pour plus tard (D-1199-12).
3. Un test de bout en bout le prouve pour un distributeur : contrat signé, dirigeant enregistré, `GET /moi/droits` rend `ENREGISTRE`. La
   procédure du support ne cite ce chemin qu'après.

Contrat exact et textes des e-mails : `coordination/journal-groupe-B.md`, 23/12, STORY-1316.
