# STORY-1222 : Chaque date de validation, de gel, de dépôt, de réouverture ou de revue dit « par Prénom Nom »

Status: done — **livrée le 2026-12-06**. Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1221 ; **1222 libre** sur `origin/main`). Nom de travail : AUTEUR-PARTOUT. Règles de l'utilisateur : « Auteur de la modification… c'est important de le savoir », « corriger, pas contourner », « il faut prouver ».

## Ce qui change à l'écran
Toute date d'acte du cabinet est suivie de « par Prénom Nom ». Le nom est résolu côté cabinet depuis les membres (modèle de STORY-1214) : jamais un identifiant ; « par un ancien membre du cabinet » si le membre est absent d'une liste COMPLÈTE ; rien du tout (jamais un « par » vide ni faux) si l'auteur est inconnu ou la liste tronquée. Les revues de pièces KYC par la plateforme disent « par l'équipe Prospera » (l'identité de l'opérateur n'est jamais exposée).

## Inventaire (dates d'acte, écran, source de l'auteur)
| Date | Écran | Auteur servi par |
|---|---|---|
| Balance validée (+ source retenue, reprise, validation) | Atelier › Balance, Bilan › Balance source, Reprise | **balance-service** : `valideParUserId` (NOUVEAU, #194) |
| Liasse figée / validée / rouverte | Bilan › Validation, Export | bilan-service (déjà : `par`) |
| Dépôt, accusé, historique, rejet | Bilan › Dépôt | bilan-service (déjà) |
| Pièces KYC de l'organisation : envoi, revue | Paramètres › Cabinet | **kyc-service** : `uploadedBy`, `reviewedByPlatform` (NOUVEAUX, #31) |
| Demande de financement : création, remise, versions, archivage | Financement | bilan-service (déjà) |
| Obligation : écartée, motif de levée, prise en charge | Fiscal › Obligations | fiscal-service (déjà) |
Non modifiées : dates sans auteur humain (calcul, échéance, import automatique).

## Backend (fusionné AVANT le front)
- balance-service **#194** (`e1b39ed`, 2026-12-04T12:12:17Z) : `valideParUserId` écrit à la validation ; **repli** pour les anciennes balances : mutation dont l'`horodatage` égale `horodatageValidation` exactement, sinon rien (test dédié : jamais de faux auteur). Tests unitaires + e2e, mutations rouges jouées.
- kyc-service **#31** (`1d9e6d3`, 2026-12-04T12:04:24Z) : `uploadedBy` et `reviewedByPlatform` dans la réponse des pièces ; e2e « qui a envoyé, qui a statué ».
- fiscal-service **#104** (`e10d72d`, 2026-12-06T21:10:07Z) : **CI GitHub** (Node 24, lint, build, unit, e2e), modelée sur balance-service, verte. Elle a révélé 31 problèmes de lint préexistants, corrigés (10 fichiers). Aucune clé ni secret créé.

## Front : frontend-expert-comptable **#83** (rebase, `858d387` sur `dev`, mergedAt 2026-12-06T21:50:24Z)
Helper partagé `src/features/dossiers/lib/auteur.ts` + hook `useNomsMembres`. CI GitHub de la PR : verte (lint/typecheck/test/build, e2e playwright).
**Défaut trouvé et corrigé** : l'écartement d'une obligation affichait le `userId` brut (« Écartée le … par 6b15… ») ; il dit maintenant le nom, et un test interdit l'identifiant.

## Preuves
- Unitaires (vitest, 1886 verts sur les dossiers touchés) avec mutations rouges sur le helper et chaque écran.
- Gates réels : `parcours-cabinet-dossier`, `depot`, `obligations`, `financement` étendus à « par Awa Gate » ; NOUVEAUX `auteur-kyc` (envoi « par Awa Gate », revue « par l'équipe Prospera », aucun identifiant) et `etats-affecter`.
- **« Affecter » de l'écran États** (`router.push` vers la table de passage) : fixture SYNTHÉTIQUE (compte 25 du plan, sans ligne à la table de passage, laissé non affecté) ; mutation rouge jouée sur la vraie pile (le bouton ouvre `/bilan` : « Expected /bilan/table-de-passage ») ; restaurée : vert.
- **Bouton de la carte « Étape suivante »** de l'écran Obligations (la liasse passe à « À déposer » par l'écran) : la PREMIÈRE adresse du dépôt doit porter `?dossier=` (la garde de l'app le rétablirait plus tard et masquerait l'oubli) ; mutation rouge (`router.push(LIEN_DEPOT)` sans dossier) jouée sur la vraie pile : rouge ; restaurée : vert.
- **Passe unique de 18 gates sur pile neuve depuis `dev` fusionné : 18/18 verts** (analyse 43 s, auteur-kyc 80, depot 213, etats-affecter 36, export 101, factures 182, financement 125, lecture-statuts 377, memoire 224, obligations 180, octroi-moteur 81, parametres-url 179, parcours-cabinet-dossier 132, plan-comptable 109, profil-rattrapage 148, profil-societe 234, rejet 173, tenue 142). Aucune correction entre deux gates.
- Maquette : `prototypes/prospera-prototype.html` complété (« par Awa Diallo » sur balance validée, liasse figée, export, dépôt, pièces KYC « par l'équipe Prospera »). Artifact NON republié (à l'utilisateur).

## Non prouvé, et pourquoi
- Export PDF/Excel de la balance : l'auteur n'y figure pas (le fichier n'est pas un écran du cabinet) ; non touché.
- Identité de l'opérateur de la plateforme sur une revue KYC : volontairement jamais exposée (décision de produit), d'où « l'équipe Prospera ».
- Types `src/types/api/*.ts` : complétés à la main (2 champs) ; `gen:api` régénéré sur la pile confirme les mêmes champs (`valideParUserId`, `uploadedBy`, `reviewedByPlatform`) mais produit 57 000 lignes de dérive préexistante, non embarquée.
- Ancre `#compte-…` de « Affecter » : l'URL pousse bien la table de passage du dossier, mais aucune cible `id="compte-…"` n'existe dans la table de passage et l'ancre est retirée à l'arrivée : le compte n'est pas mis en évidence (lacune du produit préexistante, à ouvrir).
