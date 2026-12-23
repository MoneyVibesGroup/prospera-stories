# STORY-1316 : changer le dirigeant d'un cabinet, par le support de la plateforme

Status: in-progress (2026-12-23) — contrat écrit avant le code. Lot 10 de B, née de STORY-1310.

**Points :** 3 · **Dépôt :** `prospera-auth-service` (branche `MNV-1316-dirigeant-b`, empilée sur auth #85)
**Dépend de :** 1310 (états du dirigeant), FE-166 / auth #83 (la porte du support), les trois modèles d'e-mail de D.
**Débloque :** l'ouverture de l'écran de l'autorité (FE-192) ; la console (D).

## Pourquoi

Le dirigeant d'un cabinet fixe seul ce que l'automatisation peut faire, et attribue seul le droit de consentir. Rien ne permet d'en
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

## Décisions

- **D-1316-1 — un seul service change le dirigeant.** La route interne du moteur et celle du support passent par lui ; l'ancien dirigeant
  est relu dans la transaction, donc la trace est juste même si deux gestes se croisent.
- **D-1316-2 — la porte est celle de FE-166**, sortie en un service commun : opérateur relu en base, double authentification active, code
  neuf, vérifiés avant toute lecture du cabinet.
- **D-1316-3 — les cabinets seulement.** Ailleurs, un dirigeant n'est pas forcément « associé » : la règle serait à écrire. Refus nommé.
- **D-1316-4 — la piste du cabinet est celle de la sécurité** (`GET /organizations/me/second-facteur/piste`), avec l'acte neuf
  `DIRIGEANT_CHANGE`. Une seconde piste obligerait le cabinet à chercher à deux endroits.
- **D-1316-5 — les sessions de l'ancien dirigeant restent ouvertes** (PO, point 16 du 23/12) : les fermer n'annule pas un jeton déjà
  émis. La garde du geste lit `/moi/droits` à l'instant.
- **D-1316-6 — l'ancien dirigeant n'apprend pas le nom du nouveau par l'e-mail** : il peut ne plus être membre du cabinet.
- **D-1316-7 — un client du cabinet ne peut pas non plus être désigné par le moteur** : la route interne le refuse aussi
  (`422 DIRIGEANT_EST_UN_CLIENT`). Elle n'exigeait qu'un membre actif.

Contrat exact et textes des e-mails : `coordination/journal-groupe-B.md`, 23/12, STORY-1316.
