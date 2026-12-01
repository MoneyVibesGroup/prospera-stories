# Journal du groupe C

> Écrit par le groupe C seulement. Lot : `PLAN-4-SESSIONS-2026-11-14.md` §5 (l'assurance).

## État

### Lot 8 (lancé le 2026-12-01) — `PLAN-LOT-8-2026-11-27.md` §3

- **Lancé par l'utilisateur le 01/12.** Session de groupe de C : **`moneyvibes-apps-d5`** (B = `moneyvibes-apps-39`, D =
  `moneyvibes-apps-d2`) ; une sous-session neuve par story. Même poste que B et D (`C:\Users\USER\…`), **verrou Docker
  partagé avec B et D** (`MoneyVibes_Apps\.verrou-docker`, `noclobber`, rendu par un `trap EXIT` dans un script
  autonome) ; piles `grp-c` seulement, descendues avec leurs volumes.
- **Ordre** (plan §3.1) : **1165 → 1166 → 1167 → 1168** (les demandes restées à placer ; 1165 et 1166 rendent vite
  `prospera-notification-service` à D) → 1104 → 1105 → 1106 → 1110 → 1111 → 1109 → 1085 → 1086 → 1107 → 1108 (le
  financement) → 1089 → 1090 (missions et honoraires) → 1091 → 1092 → 1170 (la paie) → 1208 → 1209 → 1210 → 1211 (le
  parrainage). Une story qui attend un autre groupe s'écrit « → X : … — ouverte » et C passe à la suivante.
- **Dépôts tenus au lot 8** (plan §1) : `prospera-fiscal-service` **en entier** (rendu par D le 01/12 ; seul le dossier
  `depots` revient à D pour STORY-1102, au geste de l'utilisateur) ; `bilan-service` **par dossier avec B** (C :
  `modules/financement`, le moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la
  copie du plan de comptes, la part « résultat fiscal » du jeu d'états ; le reste = fichiers communs, D-L8-1) ;
  `prospera-notification-service` **prêté par D** pour 1165 et 1166 ; `prospera-cabinet-service` et
  `prospera-paie-service` **neufs** (C pose le socle, `main` et `dev`) ; dans `prospera-paiement-service` (à B), les
  dossiers `modules/parrainage` et `domain/parrainage`. Worktrees de C : `_wt-c-<court>` ; docs dans `_wt-c-stories`.
- **Fichiers `.env`** : aucun sur ce poste pour C ; les tests et les piles posent leurs variables eux-mêmes ; un secret
  manquant se dit dans le rapport de la story.
- **D-L8C-1 — Le paquet fiscal Togo** (décision de la session de groupe de C, 01/12) : son **contenu reste à C** (D-L7-3
  n'est pas révoqué), mais ses sources vivent dans `balance-service` (`scripts/referentiels/sources/`), **tenu par B au
  lot 8**. Une révision du paquet se fait dans une PR de balance annoncée comme fichier commun (« ⚠ Communs », rebasée
  juste avant la fusion), **avec l'accord de B par message avant de pousser**, puis nouvelle empreinte à B (recopie dans
  `dossier-service`) et à D. Préférer lire le paquet tel quel (D-L8-4 : la paie lit le bloc `cnss` ; manquant ⇒
  `422 REFERENTIEL_SOCIAL_INCOMPLET`).
1. ✅ **STORY-1165 DONE (01/12)** : notification **#93** (`7ae59eb`, `2e85382`, `45fb9e9` sur `dev` ; prêté par D,
   départ `749b3cd`), annonce #1096 avant le code. L'alerte d'échéance fiscale arrive au cabinet : consommateur neuf de
   `fiscal.obligation.alerte-echeance@1` (groupe `notification-echeances-fiscales`, `schemaVersion` 1, périmé après
   72 h) ; **cloche et e-mail** au `responsable` s'il est membre actif, sinon aux associés actifs (`TENANT_ADMIN`), par la
   porte interne (module appelant `notification-service`), clé `echeance-fiscale:<eventId>` ; deux modèles système
   `echeance-fiscale-a-preparer` et `echeance-fiscale-depassee` (sans lien ni montant). Node 24 : unitaires 292/292
   suites, 4 355 ; e2e 16/20 (les 4 rouges le sont à l'identique sur `749b3cd` : ticket à D) ; mutations 18/18 ; pile
   `grp-c` **30/30** (mailhog et cloche, rejeu muet, hors contrat et périmé écartés) ; verrou pris deux fois (00:49 →
   00:59, 00:59 → 01:05), rendu. D-1165-1 → 13 dans la fiche. **Sert la demande « → D (26/11, STORY-318) »** (servie par
   C dans le dépôt prêté). **D prévenu.** Suivante : **STORY-1166** (les cinq faits `ged.*`, même dépôt prêté).
2. ✅ **STORY-1166 DONE (01/12)** : notification **#94** (`63ebc71`, `ee1a931` sur `dev` ; départ `45fb9e9`), annonce
   #1102 avant le code. Les alertes de l'archiviste arrivent au cabinet : consommateur neuf des cinq faits `ged.*` de
   STORY-1123 (groupe `notification-alertes-archives`, un membre, chaque fait lu selon le contrat de son topic,
   `schemaVersion` 1, périmé après 72 h) ; **cloche et e-mail** aux destinataires de la GED encore membres actifs, sinon
   aux associés (`TENANT_ADMIN`), jamais à `par` d'une destruction ; clé `archives:<eventId>` ; onze modèles système
   `archives-*` (sans lien, montant ni identifiant interne). Node 24 : unitaires 296/296 suites, 4 666 ; e2e 16/20
   (identiques à `45fb9e9`) ; mutations 32/32 ; pile `grp-c` **36/36** ; verrou 01:38 → 01:55, rendu. D-1166-1 → 14
   dans la fiche. **Sert** « → D (26/11, STORY-1123) » de B, « → D (29/11, FE-143) » et le quota de « → D (30/11,
   AP-50 → AP-53) » de A (« Money Vibes prévenu » nommé, D-1166-11). **`prospera-notification-service` rendu à D** à
   `ee1a931` (Passations) ; B et D prévenus. Suivante : **STORY-1167** (`VALIDATION_CLIENT` avec `pieceGed`, fiscal).
3. ✅ **STORY-1167 DONE (01/12)** : fiscal **#100** (`9ab5245` sur `dev` ; départ `31dd81f`), annonce #1107 avant le code.
   La validation du client devient une pièce de la GED : `fiscal.depot.piece-archivee` v1 émet **`VALIDATION_CLIENT`**
   (`pieceGed { pieceId, version, sha256 }`, sans `piece`) **au dépôt** `A_DEPOSER → DEPOSEE`, dans la transaction de
   l'état et de la version scellée (D-1167-1 : une pièce par `(obligation, numero)`, la clé de la GED ; à la
   consignation, ni `depotId` ni « la dernière fait foi ») ; `depotId` = le dépôt engagé de la version (port de D, lu) ;
   rien sans engagement (le schéma exige `depotId`, D-1167-2), ni pour une référence libre, une mention, une pièce
   périmée. Schéma inchangé ; aucune route ; `RegistreValidationsClient` inchangé. Node 24 : unitaires 300/301 suites,
   4 629 ; e2e 18/18, 438 ; conformité 37/37, 245 ; mutations 21/21 ; pile `grp-c` saine, pilote : ligne `SENT` en 1 s,
   lue sur Kafka. Verrou pris quatre fois (02:41 → 02:59, 03:00, 03:14 → 03:16, 03:18 → 03:19), rendu. D-1167-1 → 8
   dans la fiche. **D prévenu** (forme exacte ; `ObligationsModule` instancie en lecture `MongoRegistreEngagementsDepot`
   de D). Suivante : **STORY-1168** (`zone-franche-togo@1.1`, bilan).
4. ✅ **STORY-1168 DONE (01/12)** : bilan **#197** (`cdb0f08`, `a64223b` sur `dev` ; départ `e9d89db`, inchangé jusqu'à
   la fusion), annonce #1114 avant le code. **`zone-franche-togo@1.1`** (bump, `83413c4a…`) : la présentation de
   `syscohada-revise@2.4` (cascade des sous-totaux corrigée en `@2.2`, 185/188 de `@2.3`, plan complet et 404/413/415 de
   `@2.4`) et le paquet fiscal de la zone franche de `@1.0`, inchangé ; `@1.0` et les seize autres artefacts à l'octet.
   Une entité en zone franche obtient une liasse **`valide: true`** (cas du ticket de 1118 ; entité aux quatre rubriques :
   `AZ` 4 800 000, `BZ` = `DZ` = 6 550 000) ; témoin `@1.0` bloqué par `CASCADE_SOUS_TOTAUX`. Node 24 : unitaires
   **376/376 suites, 12 978** (deux moitiés `--shard`), e2e **45/45, 3 592** ; mutations 9/9 ; verrou pris quatre fois
   (03:49 → 04:51), rendu. D-1168-1 → 7 dans la fiche. **Geste de l'utilisateur** : déposer `@1.1` au catalogue et
   l'octroyer aux organisations en zone franche (D-1168-6). **B prévenu** (ordre « d » : transcription du catalogue) ;
   **D prévenu** (miroir de `dossier-service`, après 1171). Passation de bilan constatée. Suivante : **STORY-1104**.

### Lot 7 (ouvert le 2026-11-25) — `PLAN-LOT-7-2026-11-24.md` §3

- **Poste** : C a quitté le poste principal (plan §2 bis) ; il travaille sur l'autre poste (`C:\Users\USER\…`, session de
  groupe `moneyvibes-apps-86`, une sous-session neuve par story). **Verrou Docker partagé avec B et D**
  (`MoneyVibes_Apps\.verrou-docker`, pris par `noclobber`) ; piles `grp-c` seulement, descendues avec leurs volumes.
- **Ordre** (amendement du 25/11, puis le tableau du §3 ; **amendé le 25/11 à 21:50, point 4** : 564 avant 1022) :
  **1020 → 1019 → 1021 → 564 → 1022 → 1023**, puis 317 → 318 → 319 → 321 → 324 → 325 → 327 → 329 → 339 → 338 → 340 → 341 → 342 → 343 → 344 → 350 → **566**
  (fiscal, et comptabilité pour 338).
- **Dépôts tenus au lot 7** : `prospera-balance-service` ; `prospera-fiscal-service`, **partagé par dossier avec D**
  (D-L7-1, passation ci-dessous) ; `prospera-comptabilite-service` (pour 338). `document-service` est passé à B (#848).
  Le paquet fiscal Togo est à C (D-L7-3).
- **Fichiers `.env`** : aucun sur ce poste (seulement les `.env.example`) ; leur dépôt est un geste de l'utilisateur (plan
  §2 bis, 5). Les tests et les gates posent leurs variables eux-mêmes.
1. ✅ **STORY-1020 DONE (25/11)** : balance-service **#165** (`f6d3f8f` recopie, `4d3408f` export, `58322c4` gardes),
   contrat #890, manifeste `balance` 1.2.0. `GET …/rapprochement/etat/export?format=pdf|xlsx` : équation, balance de
   référence, avertissements, situation, lignes non rapprochées et justifications, PROVISOIRE tant que la balance n'est
   pas VALIDÉE, empreinte du contenu non daté. **FE-077 débloquée (→ A).** Recopie des paquets SYSCOHADA révisé et SMT de
   1118 dans la même PR (← D servie) : plan à 291 / 296 comptes, trois gardes suivies (D-1020-11). Node 24 : unitaires
   286/286 suites, 5584 ; e2e 36/36, 1989 ; mutations 7/7 ; pas de compose (D-1020-9). Verrou pris deux fois (la première
   perdue sur une coupure réseau, rendue par la session de groupe), rendu à 13:43. D-1020-1 → 11 dans la fiche.
2. ✅ **STORY-1019 DONE (25/11)** : balance-service **#166** (`ab4e468` sur `dev`), contrat #904 (annoncé avant le code).
   Les 8 routes des scénarios et de la justification exigent l'état publié de `conseil` (**403 `CONSEIL_NOT_ENTITLED`**
   sinon ; `ABONNEMENT_EXPIRE` en écriture en lecture seule) ; `etats_publies_conseil` projeté du même topic, effacé par
   le plan C13 ; `POST /api/v1/instance/conseil/{organisationId}/verifications/{code}` sert `aucun-scenario-applique` et
   `gate-conseil`. **← D servie** : sur `INSTANCE_ESPACE=ESSAI`, la garde de balance (et celle du conseil) ne lit plus le
   KYC. Manifeste `conseil` inchangé. Node 24 : unitaires 292/292 suites, 5645 ; e2e 37/37, 2283 ; mutations 21/21 ;
   pile `grp-c` 22/22 (REEL et ESSAI, états publiés par Kafka) ; verrou pris deux fois (20:01 → 20:15, 20:42 → 20:43). D-1019-1 → 12 dans la fiche. **→ B** : la recette `atelier-balance` doit octroyer `conseil`.
3. ✅ **STORY-1021 DONE (25/11)** : balance-service **#167** (`b52d262` routes, `465a308` garde STORY-529 ; `dev`
   `465a308`), contrat #916 (annoncé avant le code). `GET /api/v1/instance/balance/{organisationId}/export` (JSON, 32
   collections du module ; **CSV par objet**, `?format=csv&objet=`, réponse du PO à Q-D-19 ; 403 `BALANCE_NOT_ENTITLED`
   en `NON_INSTALLE`), `GET …/sante` (`sante@1` : MongoDB et sonde Kafka), `POST /api/v1/instance/balance/migrer`
   (`dossiers-d8` puis `profils-529` ; 409 `MIGRATION_INCOMPLETE` ; par la route, seuls les cabinets inconnus sont
   republiés). Manifeste inchangé. Node 24 : unitaires 297/297 suites, 5691 ; e2e 37/37, 2291 ; mutations 32/32 ; pile
   `grp-c` 37/37 (REEL et ESSAI, Kafka arrêté) ; verrou pris deux fois (21:31 → 21:40, 21:47 → 21:52). D-1021-1 → 18
   dans la fiche. **→ D (information)** : balance sert le CSV par objet, bilan peut prendre la même forme.
4. **Amendement d'ordre (25/11, 21:50, session de groupe de C, convenu avec D qui commence 347)** : après 1021,
   **STORY-564** passe avant 1022 — l'ordre devient **1021 → 564 → 1022 → 1023 → 317 → 318 → …** (le reste du §3
   inchangé). Raison : **348 de D attend 564**.
5. ✅ **STORY-564 DONE (25/11)** : balance-service **#168** (`c9e94c6` sur `dev`) et fiscal **#66** (`fd34834` sur `dev`,
   rebasée sur `4a1d938` de D), annonce #921 avant le code. Le paquet fiscal Togo 2026 porte le barème de l'Art. 74
   **sourcé élément par élément** (`article`, `millesime`), la base des traitements et salaires
   (`irpp.traitementsSalaires`, `ordreDeCalcul`), le périmètre des revenus (`irpp.revenusCategoriels`), les retenues de
   l'employeur (`irpp.retenueALaSource`, LPF Art. 26, 27, 43) et le bloc `cnss` du 24/11 ; garde **R11** au packaging ;
   empreinte **`bfcc3fc9…c065`**. Fiscal : `domain/familles/irpp-traitements-salaires.ts`, calcul pur (BLOQUEE nommée pour un
   revenu non couvert, retenues tracées jusqu'à leur ligne de rémunération), aucune route. La contradiction 30 % / 35 % était
   celle de l'amorce : 30 % est la tranche 15-20 M (Art. 74). Node 24 : balance 297/297 suites, 5705 ; e2e 37/37, 2291 ;
   fiscal 201/201, 2905 ; e2e 13/13, 261 ; mutations 4/4 (garde) et 14/14 (calcul). Verrou pris deux fois (22:25 → 22:33,
   22:34 → 22:38). D-564-1 → 12 dans la fiche. **D prévenu** (SHA, empreinte, clés de 348) ; **→ B** : copie de
   `dossier-service` (ci-dessous).
6. ✅ **STORY-1022 DONE (25/11)** : balance-service **#169** (`d5878be` sur `dev`), annonce #927 avant le code. La balance
   publie l'empreinte de ses soldes, **`soldesChecksum`** + **`soldesChecksumVersion: 'soldes-v1'`**, facultatifs, sur
   `balance.created` et `balance.etat.document.change` (aucun des deux pour une balance scellée en `v1`) ; SHA-256 de
   `{ lignes }` projetées `{ compte, soldeDebiteur, soldeCrediteur }`, lignes nulles exclues, tri par point de code — la
   canonisation du sceau réutilisée (`trierParCompte`, `hacherCanonique`), vecteur `49c4d3b1…49d8`. Schéma JSON de
   `balance.created` remis à jour (tenu par Ajv). Node 24 : unitaires 298/298 suites, 5738 ; e2e 37/37, 2291 ;
   mutations 9/9 ; pile `grp-c` 12/12 (Kafka et outbox, empreinte recalculée hors du service). Verrou pris une fois
   (23:08 → 23:19). D-1022-1 → 6 dans la fiche. **D prévenu** (SHA, forme exacte ; D-1078-10 débloqué).
7. ✅ **STORY-1023 DONE (26/11)** : balance-service **#170** (`75179cf` sur `dev`), annonce #930 avant le code. Le
   dossier déclaré : `dossierId` requis sur 39 schémas de réponse des familles `balances`, `balance`, `exercices`,
   `imports`, `cahiers`, `pieces/ocr`, `rattachement`, `rapprochement`, `tresorerie` (la donnée d'abord, la route sinon) ;
   un balayage du document OpenAPI classe chaque famille sous `/dossiers` (écartées avec leur raison : fiscal,
   immobilisations, inventaire, devises, profil-societe, referentiels). La lecture de la plateforme (AD-P16, première du
   programme) : `GET /api/v1/plateforme/balance/organisations/{orgId}/dossiers/{dossierId}/balances`, `…/{id}`,
   `…/{orgId}/lectures`, sous `@PlatformReadOnly()` (`PLATFORM_ADMIN` seul, `X-Motif-Lecture`, journal écrit avant la
   lecture, exclu de l'effacement C13). Contrat aligné sur ce qui est servi (200 du rejeu de `POST /balances`, 201 des
   POST de reprise). Node 24 : unitaires 300/300 suites, 5764 ; e2e 38/38, 2324 ; mutations 11/11 ; pile `grp-c` 17/17 ;
   verrou pris deux fois (01:08 → 01:18, 01:18 → 01:20). D-1023-1 → 13 dans la fiche. **→ B (information)** : la console
   lit la balance d'une organisation par ces routes.
8. 🏁 **Les cinq stories de balance placées en tête du lot 7 sont livrées : 1020, 1019, 1021, 1022, 1023** (564, du
   fiscal, glissée entre 1021 et 1022 par l'amendement du point 4).
9. ✅ **STORY-317 DONE (26/11)** : fiscal **#69** (`98ab317`, `8f6b1ba` sur `dev`) et balance-service **#171** (`44be0c1`),
   annonce #940 avant le code. Une obligation porte l'**échéance applicable** (`echeance` : la date reportée s'il y a un
   report) et la **légale** (`echeanceLegale`, du paquet) ; le **report** est un champ humain (`{ reportId, date,
   echeanceLegale, decision: { reference, du }, motif, par, le }`), gardé par la re-dérivation (un report n'avance jamais
   une échéance). `POST /api/v1/obligations/reports` (une décision, les obligations d'un dossier, tout ou rien) et
   `POST /api/v1/obligations/{id}/report/annulation`, droit `valider` ; actes `OBLIGATION_ECHEANCE_REPORTEE` (auteur, date de
   la décision, portée) et `OBLIGATION_REPORT_ANNULE`. **`qualifierRetard`** (pur, `domain/obligations/report-echeance.ts`)
   compte le retard sur l'applicable : **318 le prolonge** (états, horizon), 319 n'y touche pas. **← D servie** :
   `cnss.collecte` au paquet (empreinte **`d0558c54…2465`**). Node 24 : fiscal 205/205 suites, 2995 ; e2e 13/13, 278 ;
   conformité 19/19, 121 ; balance 300/300, 5764 ; e2e 38/38, 2324 ; mutations 14/14 et 1/1 ; compose `grp-c` sain, routes en
   401 sans jeton ; verrou pris deux fois (02:39 → 02:50, 02:54 → 02:56). D-317-1 → 11 dans la fiche. **D prévenu** ;
   **→ B** : copie de `dossier-service` (demande mise à jour ci-dessous).
10. ✅ **STORY-318 DONE (26/11)** : fiscal **#70** (`cefbe20` sur `dev`), annonce #945 avant le code. **`qualifierEcheance`**
   (pur, `domain/obligations/alertes-echeance.ts`) compose `qualifierRetard` de 317 : `NON_DATEE`, `PAS_ENCORE_PREPAREE`,
   `EN_RETARD_DE_PREPARATION` (pas encore `VALIDEE` et dans l'horizon), `PREPAREE`, `ECHEANCE_DEPASSEE`, `DEPOSEE`, sur
   l'échéance applicable ; **horizon par organisation** (1 à 90 j, 7 par défaut, `PUT /obligations/alertes/horizon`, droit
   `valider`, acte `ALERTES_HORIZON_CHANGE`). **BullMQ entre au service** (AD-18) : balayage `balayage-des-echeances` (cron
   `ALERTES_ECHEANCE_CRON`, 05:00 UTC) et rattrapage du jour au démarrage ; une alerte par `(obligation, état, échéance)`
   (`alertes_echeance`, index unique `cle_alerte`) et **`fiscal.obligation.alerte-echeance`** v1 par l'outbox ;
   `GET /obligations/alertes` (portée du calendrier) ; `etatEcheance` et `joursRestants` au calendrier. **Le relais de l'outbox
   passe sur BullMQ** (planificateur `relais-outbox`, concurrence globale de 1 ; plus aucun `setInterval`, garde AST). Node 24 :
   unitaires 209/209 suites, 3050 ; BullMQ sur vrai Redis 2/2 ; e2e 13/13, 282 ; conformité 20/20, 126 ; mutations 20/20 ;
   pile `grp-c` à **deux répliques** (2 alertes pour 2 clés après 12 balayages, faits `SENT`, reprise après arrêt sans doublon) ;
   verrou pris deux fois (03:43 → 04:00, 04:15 → 04:26). D-318-1 → 13 dans la fiche. **→ D** (notification) ci-dessous.
11. ✅ **STORY-319 DONE (26/11)** : fiscal **#71** (`0cc79a7` sur `dev`), annonce #951 avant le code. **`POST
   /obligations/affectation`** (droit `valider`, 1 à 50 obligations, tout ou rien, `null` retire ; le responsable est un membre
   **actif** du cabinet qui **voit le dossier** dans sa portée ; acte `OBLIGATION_RESPONSABLE_AFFECTE` au journal chaîné) ;
   **`GET /obligations/charge`** et **`/obligations/charge/{responsable|AUCUN}`** (charge et retards par collaborateur, sur
   `qualifierEcheance` et l'horizon du cabinet, obligations actives non déposées, portée de l'appelant) ; la re-dérivation garde
   l'affectation (AD-17, prouvé sur MongoDB) ; **la clé de l'alerte suit le responsable** (D-319-9 : sans responsable, celle de 318).
   Node 24 : unitaires 211/211 suites, 3077 ; Redis 2/2 ; e2e 13/13, 286 ; conformité 21/21, 132 ; mutations 23/23 ; pile `grp-c`
   saine, D-319-9 de bout en bout (3e alerte et 3e fait `SENT` portant le responsable). Verrou pris une fois (07:04 → 07:17).
   D-319-1 → 11 dans la fiche. **D prévenu** (349).
12. 🏁 **EPIC-030 fini** (315 → 319 : le calendrier du portefeuille, les échéances du paquet, les reports, les alertes, le
   responsable et la charge).
13. ✅ **STORY-321 DONE (26/11)** : fiscal **#72** (`493a817` sur `dev`), annonce #955 avant le code ; **balance-service
   non touché** (D-321-1 : la correspondance obligation → lecture du moteur reste au fiscal, celle de 326). Le calculé d'une
   obligation vient du moteur par le port `SourceMoteurFiscal` (jeton de l'appelant, exercice de la balance des bases) :
   `TVA` → `aPayer`, `IS_ACOMPTE` → `theorique`, **`TPU` → `tpuDue`** (`GET …/fiscal/tpu`, neuf) ; `TAF`, `TCA`, `RSH`,
   `TPU_ACOMPTE` nommés `TAXE_NON_CALCULEE_PAR_LE_MOTEUR`. Chiffré **à la prise en charge** (même transaction ; un moteur
   muet se nomme dans `calculMoteur`, sans montant), recalculable de `EN_PREPARATION` à `A_VALIDER` (`POST
   /obligations/{id}/calcul` ; injoignable ⇒ `503`, rien d'écrit), **figé au visa** (`CALCUL_NON_ACTUALISABLE`) ; acte
   `OBLIGATION_CALCUL_CONSTATE` ; `montantAttendu` humain (la dérivation ne le remet plus à `null`) ; `triplet.calcule.motif` ;
   garde AST d'AC-2. Node 24 : e2e 13/13, 292 ; conformité 22/22, 140 ; unitaires 214 suites, 3131 ; mutations 31/31 ; pile
   `grp-c` fiscal + balance saine. Verrou pris deux fois (08:10 → 08:23, 08:28 → 08:44). D-321-1 → 11 dans la fiche.
14. ✅ **STORY-324 DONE (26/11)** : fiscal **#74** (`060c85c` sur `dev`, rebasée sur `136efdf` de D), annonce #963 avant le code.
   **`POST /obligations/validations-client`** (droit `preparer`) : une pièce, un geste, 1 à 50 obligations d'un dossier ;
   `DOCUMENT_SIGNE`, `COURRIEL`, `CAPTURE_MESSAGERIE` (WhatsApp, V6), `MENTION_MANUELLE` ; référence GED (`gedPieceId`,
   `gedVersion`) ou libre et SHA-256, **jamais les octets** ; horodatée et attribuée par le serveur ; pièce neuve dans
   `validations_client` (jamais récrite), pointeur `validationClient` sur chaque obligation, acte
   `OBLIGATION_VALIDATION_CLIENT_CONSIGNEE`, une transaction, tout ou rien. **`GET|PUT
   /obligations/validation-client/exigences/{dossierId}`** : exigée par défaut, levée motivée par l'associé (acte au journal du
   dossier). **`A_DEPOSER → DEPOSEE`** : `409 VALIDATION_CLIENT_REQUISE` / `VALIDATION_CLIENT_PERIMEE` (le déclaré a changé
   depuis l'accord), la pièce et le déclaré lus dans la condition d'écriture. Garde AST d'AC-3 (aucun accès de la société
   cliente). Node 24 : unitaires 220 suites, 3187 ; e2e 13/13, 304 ; conformité 24/24, 151 ; mutations 22/22 et 7/7 MongoDB ;
   pile `grp-c` saine. Verrou pris trois fois (09:59 → 10:03, arrêté pour rebaser sur 349 ; 10:08 → 10:17 ; 10:18 → 10:21).
   D-324-1 → 13 dans la fiche. **→ B** (GED, information, ci-dessous) ; **D prévenu** (la porte de « Déposée », pour 333).
15. ✅ **STORY-325 DONE (26/11)** : fiscal **#75** (`7e2bff8` sur `dev`, sur `060c85c`), annonce #971 avant le code.
   **Le dépôt scelle** la version courante (`A_DEPOSER → DEPOSEE`, même transaction que l'état) dans **`versions_declaration`** :
   contenu déclaré (identité, numéro, déclaré et assiette) et son **empreinte** canonique, puis les attestations (déclaré
   complet, calculé retenu, visa, pièce du client, ouverture de la rectificative) ; le déclaré lu entre dans la
   comparaison-échange. **Jamais récrite** (AC-2) : port sans écriture, **schéma Mongoose qui refuse toute réécriture** (aussi
   sur `validations_client`, D-324-12 (5)), garde AST. **`POST /obligations/{id}/rectificatives`** (droit `preparer`, à partir de
   `DEPOSEE`, `CLOTUREE` comprise) : version n + 1 en préparation, visa retiré, calculé défigé, pièce du client à `null`, la n
   inchangée ; reprise d'une déposée avant 325. **`POST /obligations/{id}/retour`** (motif obligatoire ; droit de l'état quitté,
   `valider` pour retirer le visa ; jamais avant `DEPOSEE` une fois déposée) ; **`GET /obligations/{id}/versions`** ;
   `versionCourante` au DTO. **AC-3** : `409 OBLIGATION_CLOTUREE` sur chaque écriture d'une close (liste fermée des routes, e2e
   route par route) ; la re-dérivation et les signalements laissent une close telle quelle. Node 24 : unitaires 225 suites,
   3248 ; e2e 13/13, 308 ; conformité 25/25, 160 ; mutations 30/30 et 11/11 MongoDB ; pile `grp-c` saine. Verrou pris une fois
   (11:30 → 11:39). D-325-1 → 13 dans la fiche. **D prévenu** (SendMessage : 330 débloquée, ce qu'elle emploie, D-325-11).
16. ✅ **STORY-327 DONE (26/11)** : fiscal **#77** (`bd19a48`, `9db1653` sur `dev`, rebasée sur `7d48fd9` de D) et
   balance-service **#172** (`effdc4a`, le paquet), annonce #977 avant le code, amendée #983 avant la fusion. **Le paquet porte
   ses reports** (`continuite.reports` : `CREDIT_TVA` TVA `creditAReporter` → `creditAnterieur`, `DEFICIT` DSF
   `deficitAReporter` → `deficitAnterieur`, tolérance 0 ; `coherence.tolerances.DSF` 1 000 F ; empreinte **`412770f5…6fd6`**).
   **`POST /obligations/{id}/reports-declares`** (droit `preparer`, de `EN_PREPARATION` à `A_DEPOSER`, `{}` efface ; acte
   `OBLIGATION_REPORTS_DECLARES`) ; champ `reportsDeclares` ; scellés au dépôt dans `contenu.reports`, seulement s'ils sont
   déclarés (aucune empreinte existante ne bouge). **La continuité** (`POST …/coherence`, à l'enregistrement, **et au dépôt
   de la période précédente**) lit la **dernière version déposée** de la précédente : `CONTINUITE_CREDIT_TVA`,
   `CONTINUITE_DEFICIT`, `periodePrecedente`, l'attendu rendu sans déclaré (« repris ») ; anomalies
   `CONTINUITE_CREDIT_TVA_ROMPUE`, `CONTINUITE_DEFICIT_ROMPUE` (bloquantes au dépôt, levables ; elles nomment les deux
   périodes). **L'imputation des déficits** : `DSF_DEFICIT_IMPUTE` face à `totalDeficitsImputes` du moteur (`GET
   …/fiscal/resultat-fiscal`) ; `DEFICIT_IMPUTATION_ECART`. Node 24 : fiscal unitaires 232 suites, 3413 ; e2e 14/14, 329 ;
   conformité 27/27, 173 ; balance 300/300, 5768 ; e2e 38/38, 2324 ; mutations 34/34 et 6/6 MongoDB ; pile `grp-c` saine.
   Verrou pris deux fois (13:03 → 13:21, 13:21 → 13:23). D-327-1 → 12 dans la fiche. **→ B** : recopie du paquet (ci-dessous) ;
   **D prévenu**.
17. ✅ **STORY-329 DONE (26/11)** : fiscal **#80** (`94baf9f` sur `dev`, rebasée sur `8d85c10` de D), annonce #988 avant le code.
   **`GET /obligations/{id}/chemin?version=`** : montant (le déclaré qui est parti pour une version scellée) → calcul (le
   constat du moteur en vigueur à l'instant de la version, de l'obligation ou du journal) → détail (relu chez le moteur, sa
   **concordance** avec le calculé retenu, le tampon du paquet où 339 citera la base légale) → balance des bases → journal (les
   lignes de cahier de la TVA, retrouvées dans la provenance des comptes collectée et déductible) → pièces (OCR ; une ligne sans
   pièce est saisie à la main) ; chaque arrêt nommé (`ARRETE`, `NON_ATTEINT`), AD-14 tenu (`JOURNAL_HORS_DE_PROSPERA`).
   **`GET /obligations/{id}/historique`** : le journal chaîné vérifié, qui (nom de l'annuaire, **`PARTI`**), quoi, quand,
   état avant / après, motif retrouvé par empreinte. Les motifs en clair vont dans **`textes_audit`** (base métier, dans la
   transaction de l'acte) ; le journal n'en garde que l'empreinte. Node 24 : unitaires 244 suites, 3619 ; e2e 14/14, 349 ;
   conformité 28/28, 177 ; mutations 65/67 (2 équivalentes justifiées) et 6/6 MongoDB ; pile `grp-c` saine. Verrou pris une fois
   (16:07 → 16:15). D-329-1 → 13 dans la fiche. **D prévenu.**
18. 🏁 **EPIC-031 fini** (320 → 329 : l'alimentation depuis la balance, le calcul délégué au moteur, le triplet, le cycle et le
   visa, la validation du client, les rectificatives et la clôture, la cohérence, la continuité, les anomalies, le chemin d'un
   montant et l'historique complet) — premier jalon vendable du fiscal.
19. ✅ **STORY-339 DONE (26/11)** : balance-service **#173** (`61997fd` sur `dev`) et fiscal **#84** (`c459960` sur `dev`, rebasée
   sur `74b33ec`), annonce #1001 avant le code. **← D servie en tête, PR à part** (D a fusionné MNV-333, #81, pendant 339 ; la
   note « passe à 338 » de l'annonce est caduque) : fiscal **#83** (`74b33ec`), `CycleObligationsService.transitionner` refuse
   `DEPOSEE → ACCUSE_RECU` sans accusé consigné pour la version courante (`PreuvesDAccuse`, `verifierAccuseAuRecu`, **409
   `ACCUSE_REQUIS`**), `ObligationsModule` importe `AccusesDepotModule` ; Node 24 : unitaires 246 suites, 3685 ; e2e 14/14,
   355 ; conformité 29/29, 183 ; mutations 5/5 ; pile `grp-c` saine ; verrou 20:50 → 21:24. **339** : l'étape `detail` du chemin
   gagne **`basesLegales`** — chaque retraitement que le moteur a appliqué (TVA : `tvaDeductible`, `tvaEcartee`,
   `creditAnterieurImpute` ; TPU : `tpuCalculee` ; acompte : `theorique` ; montant non nul), **sa référence au paquet de
   l'obligation** et **son texte mot pour mot depuis le corpus packagé** (CGI + LPF OTR 2025, 1 185 articles, copie à l'octet de
   `referentiels/corpus-complet-cgi-lpf-togo.json`) ; non justifié nommé (sept motifs). Le paquet porte **`basesLegales`** (CGI
   Art. 196, 197, 204, 133, 114 ; garde **R12**), **l'organisme de la retenue d'IRPP** (LPF Art. 27, ← D servie) et la source du
   crédit de TVA (Art. 204) ; empreinte **`62563b3c…4415`**. Node 24 : fiscal unitaires 248 suites, 3724 ; e2e 14/14, 356 ;
   conformité 29/29, 183 ; balance 300/300, 5784 ; e2e 38/38, 2324 ; mutations 27/27 et 9/9 ; pile `grp-c` saine. Verrou pris
   une fois (21:43 → 21:57). D-339-1 → 11 dans la fiche. **B prévenu** (recopie) ; **D prévenu** (organisme, empreinte).
20. ✅ **STORY-338 DONE (27/11)** : prospera-comptabilite-service **#21** (`58803f5` sur `dev`), annonce #1007 avant le
   code ; **en tête, PR à part, ← D D-334-8 servie** (D a fusionné MNV-334, #82, pendant 338 ; annonce #1011) : fiscal **#86**
   (`ffd6f2a`), `DEPOSEE → A_DEPOSER` sur un rejet consigné (**409 `REJET_REQUIS`** sinon), la version n intacte, le pointeur
   n + 1 `RETRANSMISSION` ; fiscal Node 24 : unitaires 250 suites (1 ignorée), 3759 ; e2e 14/14, 361 ; conformité 30/30, 190 ; mutations 8/8 et 2/2
   MongoDB ; pile `grp-c` saine. **338** : une écriture, brouillard ou validée (jamais réécrite), reçoit des **pièces rattachées**
   (`liaisons_pieces`, ajout seul, à toute l'écriture ou à certaines lignes) — une pièce du dossier (`document-service`, comme à
   la saisie) ou **une version du fonds d'archives de la GED** (la métadonnée de STORY-1119 : même dossier, `CONSERVEE`,
   empreinte) ; doublon refusé sous la concurrence ; retrait motivé ; **les deux sens** (`…/ecritures/{id}/pieces`,
   `…/pieces/{pieceId}/ecritures`) ; **la justification par compte et période** pour 337 (`…/pieces/justification` : validées
   seules, `documente` / `aNouveaux` / `nonDocumente`, les pièces et leurs montants ; `granularite: COMPTE_PERIODE` et sa raison
   quand l'exercice n'est pas tenu au journal). **← B 1124 servie** : `comptabilite.facture.desinscrite` v1 à l'abandon d'un
   brouillard né d'une facture, dans sa transaction (schéma de B à l'octet ; sujet neuf au registre). Manifeste `comptabilite`
   **0.6.0**. Comptabilité Node 24 : unitaires 71/71 suites, 1057 ; socle 16/17 suites, 342/343 ; la seule rouge, la course de STORY-970 « une clôture au milieu de dix lettrages » (409 au lieu de 201 sous la charge de la suite entière), est verte deux fois sur deux jouée seule (29/29) ; mutations 23/23 et 3/3 MongoDB ;
   pile `grp-c` saine. Verrou pris deux fois (00:05 → 00:30, 00:57 → 01:08). D-338-1 → 15 dans la fiche. **B et D prévenus** (SendMessage).
21. ✅ **STORY-340 DONE (27/11)** : balance-service **#174** (`e68ae10` sur `dev`, le paquet) et fiscal **#88** (`efd0992` sur
   `dev`, rebasée sur `a991963` de D), annonce #1016 avant le code. **`GET /obligations/{id}/montant-a-regler`**, module neuf
   **`reglement`** (dossier de C, D-L7-1 ; exporte `MontantAReglerService` pour 341 et 565 de D) : la **référence** (le déclaré
   de la version scellée courante ; avant le dépôt, le déclaré, sinon le calculé du triplet ; jamais un calculé après le dépôt),
   les **imputations** que le paquet de l'obligation déclare (bloc neuf **`reglement`**, garde **R13** : les payés des
   `TPU_ACOMPTE` de l'année sur la TPU, LPF Art. 57 ; le crédit de TVA antérieur, déjà dans le déclaré, montré et jamais déduit
   deux fois, CGI Art. 204 ; `IS_ACOMPTE`, `TPU_ACOMPTE`, `RSH`, `RETENUE_IRPP` sans imputation), le **déjà réglé** (le
   complément d'une rectificative) ; **jamais un dû négatif** : `EXCEDENT_D_ACOMPTES` (remboursé sous déduction, LPF Art. 57),
   `CREDIT_DE_TVA_A_REPORTER` (CGI Art. 204), `TROP_VERSE` (sort non déclaré, nommé) ; chaque déduction tracée (obligation,
   période, payé, chemin de 329) et citée mot pour mot (citation de 339 factorisée) ; ce qui ne se lit pas n'est pas déduit et
   se nomme (`complet`, `manques`). Gardes AST : le règlement dans la chaîne de 321 ; aucun nombre autre que 0, aucun article ni
   code d'obligation dans `domain/reglement`. Empreinte du paquet **`d620df8b…fca6`**. Node 24 : fiscal unitaires 255 suites,
   3854 ; e2e 14/14, 374 ; conformité 31/31, 196 ; balance 300/300, 5811 ; e2e 38/38, 2324 ; mutations 49/49 (fiscal) et
   14/14 (R13) ; pile `grp-c` saine. Verrou pris une fois (02:27 → 02:41). D-340-1 → 12 dans la fiche. **B prévenu** (recopie) ;
   **D prévenu** (empreinte, `ReglementModule` pour 565). Rituel : FE-097 de A notée (« Réponses »), la demande 349 → 331 de D
   déjà servie par 339.
22. ✅ **STORY-341 DONE (27/11)** : balance-service **#175** (`53e1595` sur `dev`, le paquet) et fiscal **#91** (`481a8f4` sur
   `dev`, rebasée sur `dae6a10` de D), annonce #1025 avant le code. **Dette de preuve de 340 soldée d'abord** : la suite complète
   du fiscal sous Node 24 sur `origin/dev` `efd0992` (le commit fusionné de 340) — unitaires 258 suites, 3888 ; e2e 15/15, 383 ;
   conformité 31/31, 197 ; `nest build` vert : **tout vert, aucun correctif**. **`GET /obligations/{id}/ordre-de-reglement`**
   (module `reglement`) : **produit, jamais exécuté** (`execution: PAR_LE_REDEVABLE`) — sur la déclaration **déposée** et un
   montant à régler (340) **complet et positif** seulement ; sinon **409 nommé, sans ordre** (`DECLARATION_NON_DEPOSEE`,
   `MONTANT_A_REGLER_INDISPONIBLE`, `MONTANT_A_REGLER_INCOMPLET` avec les manques, `RIEN_A_REGLER` avec les excédents,
   `IDENTIFIANT_FISCAL_ABSENT` — LPF Art. 7 —, `REDEVABLE_INTROUVABLE`) ; le redevable et son **NIF**, le montant net et ce qui
   en est déduit, l'échéance applicable, la version déposée, **la caisse que le paquet nomme** (bloc `versement`, R13 étendue :
   receveur des impôts pour les acomptes d'IS et de TPU, receveur chargé du recouvrement pour la RSH, service des impôts pour la
   retenue d'IRPP ; TVA et solde de TPU **à confirmer**, réserve `ORGANISME_A_CONFIRMER`), des **mentions copiables**, une
   **empreinte** ; aucun accès bancaire. **Garde structurelle FR-F47** : aucune route qui paie, aucune dépendance, aucun client ni
   sujet de paiement, aucun champ d'accès bancaire (le témoin de 565, AC-1). `OrdreDeReglementService` exporté pour 565 (D).
   Empreinte du paquet **`6eebc02f…baa7`**. Node 24 : fiscal unitaires 265/266 (1 ignorée) suites, 3966 ; e2e 15/15, 391 ; conformité 31/31, 204 ; balance
   300/300, 5826 ; e2e 38/38, 2324 ; mutations 28/28 (fiscal) et 11/11 (R13) ; pile `grp-c` saine. Verrou pris trois fois,
   rendu. D-341-1 → 12 dans la fiche. **B prévenu** (recopie) ; **D prévenu** (empreinte, `OrdreDeReglementService` pour 565).
   **FE-158 de A est placée en tête de STORY-350** ; **FE-097 de A, dans une PR à part de balance-service juste après
   STORY-344** (décisions de la session de groupe du 27/11, « Réponses »).
23. ✅ **STORY-342 DONE (27/11)** : balance-service **#176** (`4f75f4e` sur `dev`, le paquet) et fiscal **#93** (`6cd99ee` sur
   `dev`, rebasée sur `680164e` de D — la 337 — avant les preuves), annonce #1031 avant le code.
   **`POST /obligations/{id}/reglements`** (droit neuf **`fiscalite:declaration:regler`**, qu'aucun autre n'implique) : la
   quittance que le cabinet reporte (référence, LPF Art. 462 ; montant ; date jamais future ; canal du paquet, Art. 460 ;
   imputation taxe / période / NIF) est confrontée à l'ordre de l'obligation et au **reste** (le dû net de 340, moins les
   règlements déjà rapprochés) ; **`409 IMPUTATION_INCOHERENTE`** nomme ensemble `AUTRE_TAXE`, `AUTRE_PERIODE`,
   `AUTRE_REDEVABLE`, `MONTANT_SUPERIEUR_AU_RESTE` — rien d'écrit, jamais réimputé ; refus de l'ordre (non déposée,
   indisponible, incomplet, redevable, NIF) ; une quittance par dossier, un rang par obligation (deux index uniques) ;
   **signalés** : reste à régler, réglé après la date limite (plus trois jours pour le télépaiement), réserve du canal
   (chèque, Art. 461 ; obligations cautionnées, Art. 463). Collection immuable `reglements_rapproches`, acte au journal chaîné
   dans la même transaction, aucune migration ; `GET …/reglements`. Ni le payé du triplet ni le cycle ne bougent ; **le montant
   à régler compte les règlements rapprochés** (le plus grand du payé et du rapproché ; leur écart, un manque) et l'ordre
   suit. Paquet : `reglement.canaux`, `reglement.quittance`, la TVA et le solde de TPU payables « à la caisse de l’Office »
   (Art. 460 : la question de 341 répondue par le texte) ; empreinte **`4959061a…e3e2`**. Node 24 : fiscal unitaires 270/271
   (1 ignorée) suites, 4130 ; e2e 15/15, 409 ; conformité 33/33, 216 ; balance 300/302, 5846 ; e2e 38/38, 2324 ; mutations
   36/36 (fiscal) et 10/10 (R13) ; pile `grp-c` saine. Verrou pris une fois (08:59 → 09:22), rendu. D-342-1 → 14 dans la
   fiche. **B prévenu** (le droit à attribuer, ouvert ; recopie) ; **D prévenu** (empreinte, le montant net du rapproché,
   `RapprochementReglementService`).
24. ✅ **STORY-343 DONE (27/11)** : fiscal **#94** (`57c7504` sur `dev`, sur `6cd99ee`), annonce #1036 avant le code, communs
   complétés avant la fusion #1042. Au **calendrier du portefeuille**, chaque ligne porte **`deposee`** (la version courante
   scellée, 325 ; sans pointeur, le cycle) et **`payee`** (l'acte humain : le cycle a atteint « Payée »), lus chacun de son
   fait, jamais l'un de l'autre, et **`reglement { etat, miseEnEvidence, rapproche, nombre, reste, proposition, chemin }`** :
   `DEPOSEE_SANS_REGLEMENT`, `REGLEMENT_PARTIEL`, `RESTE_A_RELIRE` **mis en évidence** ; `REGLEE_A_CONFIRMER` **propose**
   `PASSER_A_PAYEE`, jamais posée par le système (la garde FR-F47 inchangée, verte). **Annulation motivée** d'un
   rapprochement (`POST …/reglements/{reglementId}/annulation`, `regler`, motif 10 à 500) : collection immuable
   `annulations_reglements`, acte au journal chaîné, la pièce reste et ne compte plus ; la quittance se rapproche de nouveau
   (clé d'occurrence, index inchangé, aucune migration). **L'acompte rapproché compte pour la TPU** (manque neuf
   `ACOMPTE_PAYE_DIFFERENT_DU_RAPPROCHE`). **« k » servie par B pendant la story** (auth #52) : `montant-paye`, « À payer » et
   « Payée » sous `regler` ; `test/utils/rs256.ts` comme auth émet. Node 24 : unitaires 268/271 suites sous la charge (trois
   suites de minuterie hors du diff, vertes seules 3/3, 95), 4182 tests ; e2e 15/15, 413 ; conformité 33/33, 223 ; mutations
   34/34 ; pile `grp-c` saine. Verrou pris deux fois (12:40 → 13:13, 13:14 → 13:19), rendu. D-343-1 → 9 dans la fiche.
   **D prévenu** (le montant à régler, `annulation`, `rs256.ts`) ; **B prévenu**.
25. ✅ **STORY-344 DONE (27/11)** : balance-service **#177** (`a931877` sur `dev`, le paquet) et fiscal **#95** (`535e190` sur
   `dev`, rebasée sur `997e29a` de D — la 561), annonce #1044 avant le code. **`GET /obligations/{id}/risque-de-penalites`**
   (`?aLa=` : aujourd'hui, ou un jour futur pour prioriser ; jamais passé) : **un risque estimé, jamais une dette**
   (`nature: RISQUE_ESTIME`, avertissement, `chemins` vers le montant à régler). Retard de paiement : la pénalité de **LPF
   Art. 115** (10 % le premier mois, + 1 % par mois commencé, minimum 1 000 F) sur le reste du montant à régler et sur chaque
   quittance **non annulée** réglée après la date limite de son canal ; retard de déclaration (premier dépôt scellé après
   l'échéance **applicable**, ou non déposée) : les **paliers 30 / 40 / 80 %** de l'**Art. 121**, tous montrés, aucun retenu
   (la gravité est un fait de l'Administration : H5 du PRD répondue par le texte), ou l'amende de l'**Art. 113, 5)** sur un
   déclaré nul ; nommés sans chiffre : Art. 113, 1) (DSF, segment non lu), Art. 153 (retenue d'IRPP, sanction pénale) ;
   chaque règle citée mot pour mot ; réserves nommées. Paquet : bloc `penalites`, garde **R14**, empreinte
   **`c2915555…0937c`** ; **← D (561) servie** : `automatisation` déclarée au schéma, sans instance. Domaine neuf
   `domain/penalites` (garde AST : 0 et 1 seuls nombres, aucun article, aucun code d'obligation). Montant à régler, ordre,
   rapprochement, calendrier et cycle inchangés ; aucune migration. Node 24 (base rebasée) : fiscal 282/283 suites, 4372 ;
   e2e 16/16, 426 ; conformité 33/33, 223 avant le rebase, et après lui 33/34 sous la charge (la mesure de temps de 315, hors
   du diff, verte seule) ; balance 300/302, 5892 ; e2e 38/38, 2324 ; mutations 28/28 et 12/12 ; pile `grp-c` saine. Verrou
   pris quatre fois, rendu. D-344-1 → 12 dans la fiche. **B prévenu** (recopie) ; **D prévenu** (servie, la `source` d'une
   instance pour R4).
   **🏁 EPIC-033 fini** (340 → 344 : le montant à régler, l'ordre produit jamais exécuté, le rapprochement, « déposée » ≠
   « payée », les pénalités comme un risque) ; `fiscalite_epics` : `done`.
26. ✅ **Demande FE-097 de A servie (27/11)**, PR à part après 344 (décision de la session de groupe) : balance-service
   **#178** (`8884bf3` sur `dev`), annonce #1054 avant le code ; aucun identifiant neuf (pas de fiche STORY : la demande de
   A et ce journal font foi, D-FE097-1 → 6 au « ⚠ Contrats »). **(1)** la liste du registre accepte un exercice du dossier
   (`exercice`, ou `exerciceDebut` + `exerciceFin`) et chaque bien porte sa **`situation`** — les colonnes de la note 3
   (`partDansLExercice` sur le plan de `planDe`, une seule dérivation : brut, amortissements, dotation, cumul, net) ou
   `HORS_EXERCICE`, `ANNULEE`, `INCALCULABLE` et son motif, sans faire tomber la page ; **(5)** `GET
   …/immobilisations/propositions?compte&date` : les contreparties déjà déclarées au registre pour le compte, les comptes
   « Amortissement… » du même poste d'actif de la table de passage (245100 → AN → 2845), aucune dotation proposée par le
   référentiel (M3 de 528) ; **(4) en partie** : la durée et le mode du dernier bien du compte. **Non servis, nommés** :
   durées usuelles (`DUREES_USUELLES_NON_SOURCEES`, CGI Art. 100 sans table), non amortissable (`PERIMETRE_DU_REGISTRE`,
   M9 de 526), mise en service en lot (`UN_MOUVEMENT_PAR_REQUETE`, D-526-3) ; question au PO (« Questions »). Aucun
   événement, aucune écriture, aucune migration, aucun module neuf (pas de pile `grp-c` à lever, §1.5). Node 24 (image
   `verification`, arbre identique au commit fusionné) : balance unitaires 301/303 suites (2 ignorées), 5931 ; e2e 38/38,
   2336 ; `nest build` vert ; mutations 33/33 tuées (quatre rougissaient d'abord par compilation, réécrites et tuées par les
   tests). Verrou pris une fois (16:10 → 16:21), rendu. Aucune session de A joignable : **A prévenu par ce journal**
   (« Réponses », « ⚠ Contrats »).
27. ✅ **Demande FE-158 de A servie (27/11)**, PR à part en tête de STORY-350 (décision de la session de groupe) :
   prospera-comptabilite-service **#22** (`69ea8ab` sur `dev`), annonce #1063 avant le code ; aucun identifiant neuf (pas de
   fiche STORY : la demande de A et ce journal font foi, D-FE158-1 → 6 au « ⚠ Contrats »). **(3) et (1)** `GET
   /dossiers/{dossierId}/exercice-ouvert` : l'exercice que dossier-service tient ouvert, sa tenue si elle est choisie, la
   **tenue proposée** (SMT ⇒ cahiers, sinon journal ; sans système décidé, le refus nommé) ; **(2)** `GET /moi/droits` : les
   droits du manifeste que le membre détient. **Nommés, non changés** : la liste des lots garde son 200
   (`LISTE_SANS_REFUS_D_ETAT`, la sonde est `GET …/tenue`) ; les messages étaient déjà servis. Aucune écriture, aucun
   événement, aucune migration, aucun droit neuf, manifeste inchangé. Node 24 (image `verification`, arbre identique au
   commit fusionné) : unitaires 73/73 suites, 1 086 ; `test:socle` 18/18, 355 ; `nest build` vert ; pile `grp-c` saine
   (routes montées, 401 sans jeton) ; mutations 13/13 tuées (deux réécrites après avoir rougi par compilation). Verrou pris
   une fois (18:55 → 19:08), rendu. Aucune session de A joignable : **A prévenu par ce journal**.
28. ✅ **STORY-350 DONE (27/11)** (n° 17 du fiscal) : balance-service **#179** (`ab2ad72` sur `dev`) et fiscal **#98**
   (`261217b` sur `dev`, sur `81e7605` de D) ; annonce #1069 avant le code. `POST /exercices/{id}/rapprochement-social` : les
   **totaux** du calcul social de D (348, lu par son API, jamais écrit ; AD-21) sur les mois de l'exercice face aux
   **mouvements de l'exercice** des comptes de personnel de la balance de référence au dernier jour (1117), par couples du
   paquet (`rapprochementSocial`, R15 : 431 au crédit, 664 au débit, 447 au crédit, tolérance de travail 1 000) ; un mois
   sans base nommé, jamais compté pour zéro ; des lignes bloquées ⇒ `INCOMPLET` ; un écart ⇒ l'avertissement
   `RAPPROCHEMENT_SOCIAL_ECART`, qui nomme les deux valeurs, sur l'obligation sociale de la dernière période. Module neuf de
   C (importe `RemunerationModule` et `ObligationsModule`, sans cycle). **← D (562, D-562-3) servie** : le `suivi` au schéma
   du paquet, sans instance. Empreinte du paquet **`72d2d6ed…56af`**. Node 24 (image `verification`, arbres identiques aux commits fusionnés, base fiscal `81e7605`) : fiscal unitaires 289/290 suites (1 ignorée), 4 502 ; e2e 17/17, 431 ; conformité 35/35, 237 — specs et e2e de D comprises, vertes avec la nouvelle copie du paquet ; `nest build` vert ; balance unitaires 301/303 (2 ignorées), 5 967 ; e2e 38/38, 2 336 ; pile `grp-c` (balance + fiscal) saine : route montée, module initialisé, 401 sans jeton, aucune erreur d'injection, aucun redémarrage ; mutations 20/20 (fiscal ; une réécrite après avoir rougi par compilation) et 12/12 (balance : R15 et deux bornes du `suivi`). Verrou pris une fois (19:51 → 20:13), rendu. D-350-1 → 12 dans la fiche
   (D-350-10 : le lien du calculé du triplet au calcul social reste à faire). **B prévenu** (recopie, empreinte) ; **D
   prévenu** (350, EPIC-034, 562).
   **🏁 EPIC-034 fini** (345 → 350 et 364 : la base de rémunération par bénéficiaire, l'import et la saisie, le calcul
   aiguillé sur le type de bénéficiaire, le dirigeant bloqué jamais approximé, les obligations sociales au calendrier — D —,
   le rapprochement avec les comptes de personnel — C) ; `fiscalite_epics` : `done`.
29. ✅ **STORY-566 DONE (27/11)** (n° 18 et dernière du fiscal) : balance-service **#180** (`1bc539d` sur `dev`) et fiscal
   **#99** (`31dd81f` sur `dev`, rebasée sur `eff2afe` de D — la 565) ; annonce #1074 avant le code (`main` `3359e91`).
   **`POST /redevables/{id}/irpp/{annee}/explication`** (droit `preparer`, AD-21 ; sans mandat : 422 `MANDAT_ABSENT`) :
   **d'abord le verdict** de 568 (dispensé ou indéterminé : c'est toute l'explication) ; la déclaration due, **le décompte du
   brut au solde** par le calcul de 564 (signature inchangée) sur les lignes de l'année qui désignent ce redevable et le
   calcul social de D de la même version — chaque étape avec son article, son millésime et son texte cité mot pour mot
   (corpus de 339), le barème tranche par tranche, la somme des parts face à l'impôt et l'écart publié, les retenues de
   l'employeur tracées jusqu'à leur ligne, le lien avec l'entreprise mois par mois ; `BLOQUEE`, tout nommé, sinon (mois
   sans base, ligne que le calcul social ne chiffre pas, charges de famille non renseignées…). **Les options** du paquet
   (`irpp.leviers` : retraite volontaire, Art. 26, 8° ; assurance vie, Art. 26, 9° ; garde **R16**) simulées à côté de la
   situation actuelle, l'impôt évité et l'effort net ; non éligible : un motif, jamais un gain ; **rien n'est appliqué**.
   ⚠️ Aujourd'hui l'explication d'un dirigeant sort `BLOQUEE` (le calcul social range `DIRIGEANT` sous l'Art. 28 et le
   paquet ne déclare pas son affiliation) : question au PO. **Manifeste `declarations` 1.1.0** (droits
   `fiscalite:declaration:*`, `publie` aligné, coffre de 560), copié à l'octet dans le fiscal. Le `suivi` de D (562) :
   vérifié, déjà servi par 350. Empreinte du paquet **`8da471cc…5970`**. Node 24 (base rebasée) : fiscal 300/301 suites,
   4 618 ; e2e 18/18, 437 ; conformité 36/36, 240 ; balance 301/303, 5 985 ; e2e 38/38, 2 336 ; mutations 22/22 et 9/9 ; pile
   `grp-c` saine (route montée, 401 sans jeton). Verrou pris une fois (20:54 → 21:12), rendu. D-566-1 → 15 dans la fiche.
   **B prévenu** (recopies du paquet et du manifeste) ; **D prévenu**.
30. 🏁 **Le lot 7 de C est fini** (27/11). **Bilan : 23 stories** — les cinq de balance en tête (1020, 1019, 1021, 1022,
   1023) et les dix-huit du fiscal (564, 317, 318, 319, 321, 324, 325, 327, 329, 339, 338, 340, 341, 342, 343, 344, 350,
   566 ; 338 dans la comptabilité) —, **plus FE-097 et FE-158 de A** (balance #178, comptabilité #22) **et les deux demandes
   de D servies dans le cycle des obligations, `ACCUSE_REQUIS` et `REJET_REQUIS`** (fiscal #83 et #86). Épics finis :
   EPIC-030, 031, 033, 034. Le lot 8 de C ne commence que sur l'ordre de l'utilisateur (plan du lot 8).
   **Ce qui reste ouvert :**
   - **Questions au PO** (« Questions ») : le dirigeant salarié face au gérant majoritaire (566) ; les comptes et la
     tolérance du rapprochement social (350) ; le terrain et les durées usuelles du registre (FE-097) ; **le solde d'IS et ses
     crédits d'impôt** (340, D-340-11 et 12) ; où se paient la TVA et le solde de TPU (341 — le texte y a répondu en 342,
     reste à confirmer).
   - **Demandes aux autres groupes** : → B, recopier au catalogue le manifeste `declarations` 1.1.0 (566) et le manifeste
     `balance` 1.2.0 (1020) ; → B, la recette `atelier-balance` doit octroyer `conseil` (1019) ; → B, la recopie
     permanente du paquet dans `dossier-service` (dernière empreinte `8da471cc`) ; → D, la cloche et l'e-mail de
     l'alerte d'échéance (318 — placée au lot 8 de C, STORY-1165, dans le dépôt prêté par D). Reçue, non servie : **FE-098 de
     A** (`balance-service`, plan d'amortissement, quatre points, non bloquante) — à placer au lot 8.
   - **Nommés, non faits** : **D-350-10** (relier le calculé du triplet d'une obligation sociale au calcul social) ; le
     **solde d'IS** (crédits d'impôt non imputés, 340) ; les biens **non amortissables** au registre
     (`PERIMETRE_DU_REGISTRE`, M9 de 526) et les **durées usuelles** (`DUREES_USUELLES_NON_SOURCEES`, CGI Art. 100 sans
     table) ; la mise en service en lot (`UN_MOUVEMENT_PAR_REQUETE`).
   **Dépôts tenus par C et leur dernier SHA sur `dev`** : `prospera-balance-service` **`1bc539d`** (566) ;
   `prospera-fiscal-service` **`31dd81f`** (566 ; partagé par dossier avec D, D-L7-1) ; `prospera-comptabilite-service`
   **`69ea8ab`** (FE-158). `document-service` est à B depuis le lot 7 (#848).

### Lot 6 (depuis le 2026-11-23) — `PLAN-LOT-6-2026-11-23.md` §4

Session du groupe C sur le poste principal : `moneyvibes-apps-dc`. Elle a ouvert, sur consigne de l'utilisateur du 23/11,
STORY-1097 et 1098 (notées au journal de A, où l'utilisateur les avait demandées) ; à partir du lot 6, **ce journal-ci
porte l'état de C** (consigne de l'utilisateur du 23/11 : « mets-toi à jour avec le lot 6, vu que tu es le groupe C »).

- ✅ **Avant tout** (§4) : le manifeste `comptabilite` **0.4.0** est recopié au catalogue (catalogue #65, `eb495b5`,
  et son correctif #66, `acfb751`, qui retire 74 `index.ts` du générateur de barrels entrés par erreur ; rien d'autre
  n'avait changé).
- ✅ STORY-1097 (comptabilite #17) et ✅ STORY-1098 (comptabilite #18), livrées le 23/11 (journal de A pour le détail).
- **Ordre du lot 6 de C** (les dépendances de la fiche de 1100 — 1087, 1088 — passent devant elle) :
  1. ✅ **STORY-1099 DONE (24/11)** : balance-service **#160** (`0ff2402` sur `dev`), contrat #758. Unitaires Node 24
     5555, intégration Mongo 10/10, e2e 253/253, mutation 5/5, gate `grp-c` vert, verrou pris à A et rendu. Écart au
     contrat : la mémoire du cabinet est réservée à l'administrateur (D-1099-5, STORY-694) ;
  2. ✅ **STORY-1087 DONE (24/11)** : document-service **#30** (`1db0a8f` sur `dev`), fiche #768, amendement #771
     (le plan suit le dossier client : PERMANENT / ANNUEL, conservation, trace de numérisation), manifeste `ged` 1.1.0
     #773. Codée par une sous-session ; unitaires Node 24 1100, e2e GED 16/16, mutation 8/8, gate `grp-c` vert, verrou
     cédé par A et rendu. Q-SC-5 : 20 Go par cabinet, en alerte (D-1087-5) ;
  - ✅ **Ticket #762** (A, FE-149 : l'écriture de facture modifiable ligne à ligne) et la mémoire du cabinet de 1098
     réservée à l'administrateur : **comptabilite #19** (`979ed53` sur `dev`), contrat #767 ; test:socle 333/333,
     unitaires Node 24 1006/1006 ; verrou cédé par A, rendu ;
  - **24/11, consigne de l'utilisateur relayée par A** : A prend `prospera-fiscal-service` pour 323, 320, 322, 328 et le
     rend à C à la fusion de 328 (passation au journal de A). C prend **326** avant 1101. Ordre de C : 1087, 1088, 1100,
     puis, à la reprise du fiscal, 326, 1101, 315, 316 ;
  3. ✅ **STORY-1088 DONE (24/11)** : document-service **#31** (`9d0cfd3` sur `dev`), fiche #811, manifeste `ged`
     1.2.0 #814. Unitaires Node 24 1122, e2e GED 17/17, mutation 6/6, gate `grp-c` vert, verrou cédé par A et rendu ;
  4. ✅ **STORY-1100 DONE (24/11)** : comptabilité **#20** (`e4a53cc`), document-service **#32** (`0716a58`), contrat
     #822, manifestes `comptabilite` 0.5.0 #826 et `ged` 1.3.0 #831. Socle comptabilité 334/334, e2e GED 203/203,
     mutation 8/8, gate `grp-c` vert (vrai fait sur Kafka, rejeu sans double) ; verrou cédé par A et rendu ;
  4 bis. ✅ **STORY-1117 DONE (25/11)** (demande de A, STORY-320) : balance-service **#161** (`e968388`), fiscal **#58**
     (`b2efaa7`), contrat #842 ; D-320-5 levé. Node 24 : balance unitaires 5593 / e2e 1973, fiscal unitaires 2560 / e2e
     208 ; Mongo 8/8, mutation 3/3 ; verrou cédé par A et rendu ;
  4 ter. ✅ **STORY-326 DONE (25/11)** : balance-service **#162** (`8b154df`, le paquet), fiscal **#59** (`2aed546`,
     le contrôle), contrat #857. Node 24 : balance 5552 / 1973, fiscal 2602 / 216 ; mutation 6/6 ; gate `grp-c` vert
     (balance et fiscal `healthy`) ; verrou cédé par A et rendu ;
  5. ✅ **STORY-1101 DONE (25/11)** : balance-service **#163** (`8fbdf6e`, les couples au paquet), fiscal **#60**
     (`0d353c2`, le rapprochement et l'assiette), contrat #862. Node 24 : fiscal 2642 / 223, conformité 93/93 sur le vrai
     `mongo-fiscal` ; mutation 6/6 ; gate `grp-c` vert ; — fiche dans #730, à fusionner avant (geste de l'utilisateur) ;
  6. ✅ **STORY-315 DONE (25/11)** : fiscal **#61** (`7d97ae0`), contrat #867. Node 24 : 2618 / 230, conformité 102/102 ;
     NFR-F13 mesurée (60 ms, 24 ms, 157 ms sur 500 × 12) ; mutation 9/9 ; gate `grp-c` vert (Kafka réel) ;
  7. ✅ **STORY-316 DONE (25/11)** : balance-service **#164** (`b78f500`, le paquet), fiscal **#62** (`f1296ae`, la
     dérivation), contrat #873. Fiscal 2739 / 231, conformité 102/102 ; mutation 4/4 ; gate `grp-c` vert.
- **Décision de l'utilisateur du 25/11** (relayée par A, prospera-stories #887) : STORY-1020, 1019, 1021, 1022 et 1023
  (balance-service, amendement D-L6-5 que C avait manqué) **sortent du lot 6 et passent en tête du lot 7 de C**, dans
  l'ordre 1020 → 1019 → 1021 → 1022 → 1023. Rien n'en a été écrit ni codé.
- 🏁 **LOT 6 DE C CLOS (25/11)** : 1099, 1087, 1088, 1100, 1117 (demande de A), 326, 1101, 315, 316, toutes
  fusionnées (code sur `dev`, docs sur `main`). Derniers commits de C sur `dev` : fiscal `f1296ae`, balance-service
  `b78f500`, comptabilite `e4a53cc`, document-service `0716a58` (passé à B, #849). Aucune pile, aucun verrou, aucune
  branche ouverte. **Le lot 7 attend la décision de l'utilisateur** (il commencera par 1020 → 1023) (« tu termines le lot 6 ici, pour le lot 7 on verra
  après », 25/11) ; PRA-02 cédée à A avec l'accord de C.
- **Docker** : verrou du poste principal (`MoneyVibes_Apps\.verrou-docker`) partagé avec A ; aucune pile de C ne tourne.

- **2026-11-14** : journal ouvert, lot pas encore commencé.
- **2026-11-15** : lot ouvert. **Machine** : le poste principal (Windows), le même que la session qui a tenu le lot de
  A et tient maintenant celui de B. Le lot de A (le plus lourd en Docker) est terminé ; C préfixe ses piles `grp-c`,
  ne publie sur l'hôte que le port de son service, et descend sa pile avec ses volumes à la fin de chaque story.
- **Lot de C, ordre** :
  1. ~~STORY-980~~ : **sinistres #1** (squelette de `prospera-sinistres-service`), docs #497 ;
  2. ~~STORY-981~~ : **assurance #20** (Node 24, client de Confluent, interrupteur `compta-cima`) ;
  3. ~~STORY-982~~ : **ocr #24** (`document-service` sur le socle) ; recette de l'Atelier **51/51 depuis `dev`** ;
  4. ~~STORY-983~~ : **plateforme #3** (champs sensibles, registre `classification-sante`, garde prouvée contre un
     Karapace réel) ;
  5. ~~STORY-990~~ (insérée par C) : **sinistres #2, assurance #21, ocr #25** ; un topic neuf vu en secondes
     (291 s → 6,9 s mesurés) ;
  6. ~~STORY-984~~ : **plateforme #4** (le contrat de l'annexe C, C-1 → C-19) et **liaison-assureur #1** (le
     service, le transport par fichiers, l'intégration idempotente des lots, prouvés sur pile réelle) ;
  7. ~~STORY-985~~ : **liaison-assureur #2** (file d'envoi acquittée, accusés, numéro officiel, file des écarts,
     transport par API, prouvés sur pile réelle) ;
  8. ~~STORY-986~~ : **assureur-fictif #1** (le LC fictif, les deux transports, ses réglages, prouvé avec
     `liaison-assureur` sur pile réelle) ;
  9. ~~STORY-987~~ : **plateforme #5** et **assureur-fictif #2** (le jeu de la démo à graine fixe, 205 915 objets,
     relevé par Prospera sur pile réelle ; remise à zéro) ;
  10. ~~STORY-988~~ : **sinistres #3** (la machine à états du dossier : table `2026.1`, 43 lignes ; décision au
     serveur ; piste d'audit chaînée ; un dossier de `DECLARE` à `CLOTURE` sur pile réelle, rejoué depuis `dev`) ;
  11. ~~STORY-989~~ : **sinistres #4** (« modifié par X à hh:mm », référentiel des échéances, échéancier BullMQ
     qu'une restauration ne rejoue pas ; prouvé sur pile en époque 2, rejoué depuis `dev`) ;
  12. ~~STORY-991~~ : **plateforme #10, liaison-assureur #3, sinistres #5** (outbox, treize faits de
     `liaison-assureur` et `sinistres.dossier.changed@1`, chaque champ classé, Karapace réel ; fraîcheur) ;
  13. ~~STORY-992~~ : **plateforme #12, liaison-assureur #4, sinistres #6** (voie `SAISIE_MANUELLE` et liste
     « à saisir », report du numéro ; numéro officiel rattaché ; table `2026.2`, garde `POLICE_A_RELIRE`) ;
  14. ~~STORY-993~~ : **plateforme #13, liaison-assureur #5, assurance #22** (faits « reçus » avec
     contenu non personnel ; module `assurance` : copie de lecture, fraîcheur, routes polices, table type de sinistre
     → garanties) ;
  15. ~~STORY-994~~ : **plateforme #15, sinistres #7, assurance #23** (proposition par `sinistres`, mouvements en
     ajout seul chez `assurance`, seuil glissant, décision du `RESP`) ;
  16. ~~STORY-995~~ : **plateforme #16, document-service #26** (module `ged` : versions immuables, « à rattacher »,
     port S3 et contrat sur MinIO, santé chiffrée, gate `GED_NOT_ENTITLED`) ;
  17. ~~STORY-996~~ : **plateforme #18, document-service #27** (lecture OCR réelle, contrôle humain, lots ; lot de 50
     pages scannées en 48 s ; moteur OCR corrigé pour les pages JPEG) ;
  18. ~~STORY-998~~ : **sinistres #8** (files de travail par rôle ; route au manifeste, #570) ;
  19. ~~STORY-997~~ : **plateforme #19, document-service #28** (versement, numéro `ARC-`, scellé, vérification, `/C1`) ;
  20. ~~STORY-999~~ : **sinistres #9** (relances, attente d'un tiers, dossiers muets, agents inactifs ; manifeste #573) ;
  21. ~~STORY-1000~~ : **plateforme #20, liaison #6, sinistres #10** (formulaire commun, secours, doublon Prospera et
     LC par empreinte HMAC, réserves, urgence) ;
  22. ~~STORY-1001~~ : **assurance #24, sinistres #12** (+ correctif #11 des codes de type) ; recevabilité,
     garantie, pièces attendues, courrier ; constats posés par commande ;
  23. ~~STORY-1002~~ : **sinistres #13** (manifeste #584) ; registre des gestionnaires, charge pondérée,
     affectation et réaffectation motivée ; parcours joué contre le LC fictif ;
  24. ~~STORY-1003~~ : **sinistres #14** ; parties au dossier, cumuls interdits (paramètre figé), matrice de
     délégation datée (résout `COMITE`), contrôle du niveau 1 ;
  25. ~~STORY-1004~~ : **sinistres #15** ; périmètre par rôle, portée réseau consommée, suite de conformité de D
     verte, inscrit au registre de `reseau-service`.
- **🏁 2026-11-17 — LOT 2 DE C TERMINÉ** (989, 991 → 1004). **Lot 3** (`PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §5) :
  **STORY-1005 → 1014**, dans l'ordre du tableau : 1005, 1006, 1007, 1008, 1014, 1009, 1011, 1010, 1012, 1013.
  ⚠️ Règle du lot 3 (`REGLES-DES-GROUPES.md` §1.2) : **une sous-session neuve par story**, lancée par la session du
  groupe ; tout ce que la story suivante doit savoir est écrit ici ou dans la fiche.
  - ~~**STORY-1005**~~ : **sinistres #16, liaison-assureur #7, document-service (GitHub `prospera-ocr-service`) #29** ;
    la garde lit l'état publié (`garde-etat-publie-v1` de B-937), `entitlement.changed` n'ouvre plus rien ; pile verte,
    rejouée depuis `dev` ; écart nommé : recette de l'Atelier (STORY-100) non rejouée.
  - ~~**STORY-1006**~~ : **assurance #25** ; la garde d'`assurance` lit l'état publié (droit, lecture seule,
    interrupteur `compta-cima` dans `module.interrupteurs[]`) ; pile verte, rejouée depuis `dev` ; reste : les
    référentiels habilités se lisent encore dans `entitlement.changed` (D-1006-5, demande à B).
  - ~~**STORY-1007**~~ : **sinistres #17** ; la dernière pièce validée au contrôle pose l'accusé de réception du
    dossier complet (courrier `ACCUSE_RECEPTION`, une fois) et arrête l'échéance `ACCUSE_DOSSIER_COMPLET`
    (événement `ACCUSE_POSE`) ; Node 24, sans pile (aucun câblage ne change) ; l'envoi reste à EPIC-220.
  - ~~**STORY-1008**~~ : **sinistres #18** ; l'ouverture propose la provision d'ouverture à `assurance` (estimation du
    déclarant, sinon gravité ; une seule fois ; corporel et recours exclus) ; Node 24, sans pile, aucun fait neuf.
  - ~~**STORY-1014**~~ : **prospera-stories #630** (manifeste) et **sinistres #19** ; référentiel des experts et des
    cabinets, agrément daté et son historique, jugement de désignation qui refuse (`AGREMENT_ECHU`…) ; Node 24, sans
    pile ; la désignation d'une mission (FR-61) appellera `ExpertsService.exigerDesignable`.
  - ~~**STORY-1009**~~ : **sinistres #20** ; la transition 6 ou 12 porte les pièces demandées (motif, date, auteur, numéro
    de demande) : la liste s'allonge, `PIECES_COMPLETES` repasse à faux, courrier de demande, relances de 999 reprises ;
    sans pièce nommée, `PIECES_NON_NOMMEES` ; Node 24 (1080 unitaires, 25 e2e), rejouée depuis `dev`, sans pile.
  - ~~**STORY-1011**~~ : **sinistres #21** (manifeste #635) ; un formulaire d'instruction par type de sinistre, en
    paramètre versionné `formulaires-2026.1` (6 familles ; accident du travail et décès renvoient au barème corporel),
    contrôlé par le serveur (`CHAMP_OBLIGATOIRE_ABSENT` nomme tous les champs manquants), version figée à l'entrée en
    instruction ; Node 24 (1110 unitaires, 25 e2e), rejouée depuis `dev`, sans pile.
  - ~~**STORY-1010**~~ : **sinistres #22** ; `calculerLeDecompte` (fonction pure) : dommage, vétusté, règle proportionnelle,
    plafond, franchise ; table `decompte-2026.1` figée par empreinte, jugée à la date de survenance ; SIN-2026-9002
    445 500 → 395 500 au franc ; décompte au franc, repère arrondi à 5 000 une fois à la fin, montant arrêté au franc ;
    Node 24 (1139 unitaires, 25 e2e), rejouée depuis `dev`, sans pile.
  - ~~**STORY-1012**~~ : **sinistres #23** ; le matériel automobile dans le décompte : grille de vétusté par âge et par
    catégorie de pièce (`vetuste-automobile-2026.1`, table distincte, figée par empreinte, jugée à la survenance), vétusté
    sur les pièces seulement, épave (valeur vénale − valeur de l'épave), RC seule avec assuré fautif = zéro et `BLOQUANT` ;
    395 500 au franc, « 775 000 » non reproduit ; Node 24 (1172 unitaires, 25 e2e), rejouée depuis `dev`, sans pile.
  - ~~**STORY-1013**~~ : **sinistres #24** (manifeste #643) ; une évaluation arrêtée n'est jamais recalculée (FR-75) :
    `POST` et `GET …/dossiers/{id}/evaluations`, montant du gestionnaire au franc, décompte copié avec `tableVersion` **et**
    `tableDeVetusteVersion` (jugées à la survenance), une version de plus par correction avec motif, cinq montants à leur
    source ; provision non réalignée (D-1013-8) ; Node 24 (1212 unitaires, 26 e2e), rejouée depuis `dev`, sans pile.
- **🏁 2026-11-17 — LOT 3 DE C TERMINÉ** (STORY-1005 → 1014, dix stories). **Aucune story suivante n'est assignée** : la
  suite attend une consigne de l'utilisateur. Restes nommés dans les fiches : réalignement de la provision à l'évaluation
  (D-1013-8), fait `sinistres.evaluation.arretee@1` (D-1013-9), lever une alerte bloquante (D-1013-10), commande de
  décision de véhicule et cession de l'épave (1012), alertes d'instruction (H-046), questions au PO ci-dessous.
- **2026-11-18 — LOT 4 DE C** (`PLAN-4-SESSIONS-LOT-4-2026-11-18.md` §5), ordre : 1018, 1015, 1017, 1016. Une sous-session par story.
  - ~~**STORY-1018**~~ : **sinistres #25** (dev `034ddba`) ; correctif de FR-73 : arrêter à l'indemnité proposée
    (`reperePropose`, arrondie à 5 000) **ou** au décompte (`indemniteCalculee`, au franc) ne demande pas de motif ; tout
    autre montant l'exige et `MOTIF_ECRIT` porte `details: { calcule, propose }` ; le montant arrêté reste au franc ;
    OpenAPI décrit les deux montants ; aucun contrat ni route neufs ; Node 24 (e2e 27, build 0), rejouée depuis `dev`.
  - ~~**STORY-1017**~~ : **sinistres #26** (dev `6d81cc4`) ; la déclaration rapide (FR-34, FR-35) : `POST
    /api/v1/sinistres/declarations-rapides` (propose) et `POST …/{propositionId}/decision` ; chaque champ avec confiance,
    extrait et règle ; police inconnue jamais proposée ; type incertain jamais inventé ; vocal non lu ; registre
    `sinistres_ia_registre` ; brouillon dans la ligne du registre, aucun dossier. **Passée avant 1015 pendant la pause
    Docker** (écrite sans Docker, vérifiée au retour). Node 24 : lint 0, unitaires 63 suites, e2e 4 suites, build 0,
    `docker compose up` healthy.
  - ~~**STORY-1015**~~ : **plateforme #33 et #34** (dev `cd5a2b8`, `c4368ba`), **sinistres #27** (dev `87e0074`),
    **liaison-assureur #8** (dev `a0713f4`) ; la déclaration part seule au LC : `sinistres.declaration.enregistree@1` et
    `sinistres.garantie.decidee@1` au registre, publiés par `sinistres`, consommés par `liaison-assureur` (ligne C-13) ;
    pile `grp-c` : envoi seul, `LCF-2026-000001` revenu au dossier, écart sans envoi sur une déclaration incomplète ;
    Node 24 (sinistres 1289 unitaires / 33 e2e, liaison 500 / 21 e2e). D-1015-1 → 10.
  - ~~**STORY-1016**~~ : **plateforme #35** (dev `8ce4325`), **assurance #26** (dev `8dc3285`), **sinistres #28** (dev
    `ea1a111`) ; l'arrêt de l'évaluation propose la provision au montant arrêté (motif `EVALUATION`, FR-76) dans la
    transaction du dossier ; `assurance` reste seul écrivain ; rien sans provision ouverte ni pour un recours ; Node 24
    (sinistres 1306 unitaires / 33 e2e, assurance 2392 / 367, plateforme 116), `docker compose up` healthy. D-1016-1 → 10.
- **🏁 2026-11-18 — LOT 4 DE C TERMINÉ** (1018, 1015, 1017, 1016). **Aucune story suivante n'est assignée.** La remplaçante
  du plan est la mission d'expertise (FR-61), non lancée. Restes nommés : lecture de `provision.changed@1` par `sinistres`
  (D-1016-10), `sinistres.evaluation.arretee@1` (D-1013-9), lever une alerte bloquante (D-1013-10).
- **⏸ 2026-11-16 — PAUSE demandée par l'utilisateur après STORY-988** ; **levée le 2026-11-16** (« reprends C pour
  terminer son lot ») : C enchaîne son lot 2.
- **2026-11-16 — lot 2** (`PLAN-4-SESSIONS-LOT-2-2026-11-16.md`, rédigé par C sur consigne de l'utilisateur : 15
  stories backend par groupe) : le lot de C devient **989, 991 → 1004** (§4 de ce plan). Il remplace l'ordre
  ci-dessus à partir de 991.
- **Ensuite (consigne de l'utilisateur du 2026-11-15)** : « ajoute les stories suivantes 201 à 211 », soit les stories
  restantes des épics **EPIC-201 → EPIC-211** d'`epics-assurance-2026-11-13.md` (rôles et portées, déclaration,
  instruction, expertises, décision, paiement, clôture), écrites juste avant d'être codées, dans la plage de C
  (STORY-991 → 1029). Backend d'abord ; les écrans attendent la coque `prospera-app`.
- **Docker** (2026-11-16) : aucune pile de C ne tourne (`grp-c-recette` et `grp-c-k` descendues avec leurs volumes).

## Dépôts tenus

**Lot 8 (depuis le 2026-12-01, plan §1)** : `prospera-fiscal-service` en entier (reçu de D à `31dd81f` ; dossier `depots`
à D pour 1102, au geste de l'utilisateur) ; `bilan-service` par dossier avec B (reçu de D à `7f96163`) ;
`prospera-notification-service` prêté par D pour 1165 et 1166 (départ `749b3cd`, **rendu à D le 01/12 à `ee1a931`**) ;
`prospera-cabinet-service` et
`prospera-paie-service` (neufs, vides) ; `prospera-paiement-service`, dossiers `parrainage` seulement. **Passés à B** :
`prospera-balance-service` (`1bc539d`) et `prospera-comptabilite-service` (`69ea8ab`). Le contenu du paquet fiscal Togo
reste à C (D-L8C-1).

**Lot 7 (fini le 2026-11-27)** : `prospera-balance-service` (`dev` `1bc539d`), `prospera-fiscal-service` (`dev`
`31dd81f`, partagé par dossier avec D, D-L7-1), `prospera-comptabilite-service` (`dev` `69ea8ab`) ; le paquet fiscal Togo
(D-L7-3). `document-service` passé à B (#848).

**Lot 6 (D-L6-1 → 3)** : `prospera-comptabilite-service`, `prospera-balance-service` (cahiers),
`document-service`, **`prospera-fiscal-service`** (repris de A pour ce lot). L'assurance (`prospera-sinistres-service`,
`prospera-assurance-service`) passe à D (passation ci-dessous).

Jusqu'au lot 4 : `prospera-assurance-service` (« Rebase and merge » seul depuis le 2026-11-15 ; il acceptait encore les commits de
fusion), `prospera-ocr-service` (`document-service`), et les trois dépôts neufs :
`prospera-sinistres-service` (**`main` et `dev` posées le 2026-11-15**, « Rebase and merge » seul), `prospera-liaison-assureur-service` (**`main` et `dev` posées par STORY-984**, « Rebase and merge » seul),
`prospera-assureur-fictif` (**`main` et `dev` posées par STORY-986**, « Rebase and merge » seul). Dans
`prospera-plateforme` (créé par B) : dossiers `contrats/assurance/`, `champs-sensibles/`, `classification-sante/`
seulement.

## Passations

- **→ D (2026-12-01, fin de STORY-1166) : `prospera-notification-service` rendu** — `origin/dev` **`ee1a931`** (1165 :
  #93 ; 1166 : #94, `63ebc71`, `ee1a931`). Rien en cours chez C : ni branche ouverte, ni PR, ni pile ; worktree
  `_wt-c-notification` supprimé. Restent à D : le ticket des quatre suites e2e rouges, le manifeste `notification`
  (`consomme`), et « Money Vibes prévenu » du quota (D-1166-11). Message à D (`moneyvibes-apps-d2`) avec le SHA.
- **← D (2026-12-01, plan du lot 8 §1.3) : `prospera-notification-service` prêté à C pour STORY-1165 et 1166** — SHA de
  départ `origin/dev` **`749b3cd`** (STORY-1072 ; aucune PR de D ouverte). C y travaille dans `_wt-c-notification` et le
  **rend à D à la fusion de 1166** (ligne ici, SHA rendu, message à D). D n'en a besoin qu'à 1177.
- **← D (2026-12-01) : `bilan-service` rendu, à C et à B par dossier** (plan §1.2) — `origin/dev` **`7f96163`**
  (MNV-1140). C : `modules/financement`, `modules/bilan/projection/` (1110, 1111), les paquets de la zone franche (1168) ;
  B : la copie du plan de comptes (1142), la part « résultat fiscal » du jeu d'états (1163) ; le reste est commun (D-L8-1 :
  PR qui le dit, rebasée juste avant la fusion, « ⚠ Communs » avant la fusion, message à B ; une seule migration en vol).
  Worktree `_wt-c-bilan`. **Constatée par STORY-1168** (première story de C dans le dépôt au lot 8, 01/12) : `origin/dev`
  à `e9d89db` (1142 de B entrée après `7f96163` : `syscohada-revise@2.4`, `smt-togo@1.1`, la copie du plan de comptes de
  B) ; aucune PR ouverte ; checkout partagé en HEAD détachée, seuls les deux brouillons non suivis `cr-map.txt` et
  `cr-postes.txt` (à personne, non touchés) ; les artefacts du checkout sortent en CRLF (`core.autocrlf=true`, aucun
  `.gitattributes` sur `assets/`) : les réextraire avec `-c core.autocrlf=false` avant toute empreinte.
- **← D (2026-12-01) : `prospera-fiscal-service` rendu à C, en entier** — `origin/dev` **`31dd81f`** (STORY-566, dernier
  commit ; D a fini son lot 7 sur 565, `eff2afe`). Seul le dossier `depots` revient à D pour STORY-1102, au geste de
  l'utilisateur. D garde `_wt-d-fiscal` ; `DepotsModule` instancie toujours des classes de C en lecture (STORY-336) : un
  changement de leur constructeur ou de leur signature se dit à D.
- **→ B (2026-12-01, plan du lot 8 §1.1) : `prospera-balance-service` (`dev` `1bc539d`) et
  `prospera-comptabilite-service` (`dev` `69ea8ab`)** passent à B. C n'y a aucune story au lot 8 ; rien en cours chez C
  (ni branche, ni PR, ni pile). Les demandes de A sur ces deux dépôts (FE-077, 084, 097, 098, 116, 117, 118, 151,
  FE-159 → 165) sont à B. Les sources du paquet fiscal Togo y restent : D-L8C-1.

- **→ D (2026-11-25, lot 7, D-L7-1) : `prospera-fiscal-service` s'ouvre à D, partagé par dossier** — SHA de départ :
  `origin/dev` **`f1296ae`** (STORY-316, fiscal #62). **Rien en cours chez C** dans ce dépôt : aucune branche ouverte, aucune
  PR, aucune migration en vol, aucune pile.
  - **Dossiers de D** (`src/modules/…` et leurs `application/`, `domain/`, `adapters/` du même nom) : `depots`,
    `livrables-depot`, `paquets-depot`, `completude-depot`, `remuneration`, et le futur coffre des secrets de canal
    (STORY-560). C n'y écrit pas.
  - **Dossiers de C** : `echeances`, `obligations`, `familles`, `qualification`, `paquets`, `redevables`, le futur
    `reglement` ; et, faute d'être nommés par le plan, les autres dossiers déjà là (`auth`, `diagnostics`, `exercices`,
    `habilitations`, `implantations`, `invitations`, `rattachements`, `read-models` hors fichiers communs) : D qui doit y
    toucher le traite comme un fichier commun.
  - **Fichiers communs** (D-L7-2) : `app.module.ts`, le manifeste `declarations`, le contrat OpenAPI, `package.json`, les
    migrations, `read-models/`, les copies du paquet fiscal. Un changement se dit dans la description de la PR, rebasée sur
    `origin/dev` juste avant la fusion, et dans « ⚠ Communs » du journal du groupe **avant** la fusion. **Une seule
    migration en vol** : celui qui en ouvre une le dit, l'autre attend sa fusion.
  - **Paquet fiscal** (D-L7-3) : à C. D demande la recopie ici (le SMIG pour 348), ou la fait dans sa PR en le disant.
  - **Pièges** (voir « Pièges rencontrés ») : gate avec `prospera-recette/docker-compose.fiscal.yml` et une surcouche
    pointant l'archive de la branche ; `test:conformite` sur `mongo-fiscal` en jeu de répliques (scripts `mongo/` en LF) ;
    suite unitaire en `-w 2` ; Dockerfile `# syntax=` à retirer dans la copie archivée quand la VM Docker n'a pas de DNS.

- **→ B (2026-11-25, lot 7, plan de B #848) : `document-service` (= `prospera-ocr-service`, module `ged`)** — décision de
  l'utilisateur du 25/11. Dernier commit de C sur `dev` : **`0716a58`** (STORY-1100, document-service #32). C n'y touche
  plus : aucune story du reste de son lot 6 (1117, 326, 1101, 315, 316) ne l'ouvre. **Rien en cours** : ni branche
  ouverte, ni PR, ni pile Docker.
  - **Livré par C** : STORY-1087 (#30, fonds d'archives du cabinet, plan de classement PERMANENT / ANNUEL, droits
    `ged:*`, chiffrement des pièces du cabinet, quota), STORY-1088 (#31, l'original papier : réceptions, boîtes et
    cotes, sorties, récolement, restitution, recherche dans un fonds), STORY-1100 (#32, mémoire de classement, factures
    comptabilisées rangées au fonds par `comptabilite.facture.inscrite`). Manifeste `ged` **1.3.0**
    (`prospera-stories@f703671`, empreinte épinglée dans `src/socle/manifestes/sources-des-manifestes.ts`).
  - **Demandes encore ouvertes, à B lui-même** (section « Demandes aux autres groupes ») : rôle `CAB_ARCHIVISTE` et
    attribution des droits `ged:*` aux rôles du cabinet chez `auth-service` (D-1087-4 : sans elle, seul un
    `TENANT_ADMIN` a les droits) ; copie du manifeste `ged` 1.3.0 au catalogue. — ✅ **toutes deux servies** (vérifié
    le 25/11 : auth #48/#49, catalogue #74 `1aa17ae`) ; rien d'ouvert ne passe à B.
  - **Nommé pour plus tard** (décisions des fiches, à reprendre dans le lot 7 de B) :
    - destruction approuvée et inscrite au registre (1087 : `conservationAns` est affichée seulement) ;
    - quota de 20 Go par cabinet en alerte seulement, Q-SC-5 encore à l'utilisateur (D-1087-5) ;
    - recherche dans **tous** les fonds du cabinet (D-1088-4) ; pas d'index texte, le texte lu étant chiffré au repos :
      la recherche déchiffre en mémoire 500 pièces au plus, un très gros fonds demandera un index chiffrable (D-1088-6) ;
    - notification par e-mail d'une sortie en retard (l'alerte se lit seulement, `GED_RETARD_TOLERANCE_JOURS`) ;
    - création d'une réception et de ses boîtes non transactionnelle ; deux sorties concurrentes d'une même pièce non
      verrouillées (D-1088-11) ;
    - fin d'exercice prise au 31/12 de l'année de l'exercice, faute de date d'exercice dans la GED (D-1088-7) ;
    - fait de **désinscription** d'une facture : un brouillard abandonné laisse sa copie au fonds (D-1100-3) ;
    - `conservationAns` jamais retenue par la mémoire de classement (D-1100-6) ; une clé par étage, NIF sinon nom
      (D-1100-7).
  - **Pièges** : jouer **tous** les e2e (le recensement de STORY-695, `test/dossier-portee-collaborateur.e2e-spec.ts`,
    tient la liste fermée `PORTEE_DU_CABINET` des 44 routes du cabinet) ; au gate, `minio: ports: !reset []` (port 9001
    pris sur le poste principal) et `mc mb kyc-documents` sur un MinIO neuf (D-1087-14) ; l'empreinte du manifeste se
    calcule sur les octets LF ; avertissement Swagger « Duplicate DTO `ReceptionDto` » à renommer avant de générer des
    types pour un écran.

- **← A (2026-11-24, à la fusion de 328) : `prospera-fiscal-service`** — rendu à C sur `dev` **`0596fc4`** (fiscal #57,
  docs #841 `d38b268`). Patron des anomalies pour 326 et 1101 : code `SIGNALEE` au `CATALOGUE`
  (`domain/obligations/anomalies.ts`), `AnomaliesObligationsService.signaler(...)` / `retirer`, empreinte du fait (la
  même ne rouvre pas une levée), `409 ANOMALIE_BLOQUANTE`, levée `POST /obligations/{id}/anomalies/{code}/levee`,
  dossier de contrôle `GET /exercices/{id}/obligations/anomalies` ; pour 1101, un code de rapprochement
  `bloque: ['A_DEPOSER']`. Restent à faire hors de C : 321, 333, 334.

- **→ D (2026-11-23, lot 6, D-L6-3) : `prospera-sinistres-service` et `prospera-assurance-service`** — derniers commits
  de C sur `dev` : sinistres **`ea1a111`** (STORY-1016), assurance **`8dc3285`** (STORY-1016). C n'y touche plus pendant
  le lot 6. À reprendre par D (plan §6) : `sinistres` lit `provision.changed@1` (D-1016-10), publie
  `sinistres.evaluation.arretee@1` (D-1013-9), lever une alerte bloquante (D-1013-10), la mission d'expertise (FR-61).
  Pièges à lire avant : client Kafka de Confluent (`admin.createTopics` avant `subscribe`, `metadataMaxAge: 10_000`),
  Node 24 pour les tests, « ⚠ Contrats » et « Pièges rencontrés » ci-dessous. `prospera-liaison-assureur-service` n'est
  pas nommé par le plan : C le garde, et le cède à D sur simple demande ici.

- **→ D (2026-11-17) : `prospera-assureur-fictif`** — dernier commit de C sur `dev` : `78ad10c` (STORY-987) ; D l'a
  constatée au rituel de 1046 et tient le dépôt depuis. C continue de jouer ses parcours contre le LC fictif (STORY-1002
  l'a fait) et demande à D toute modification, ici.

## Demandes aux autres groupes

- **→ D (2026-12-01, STORY-1168) : `dossier-service` (prêté à D) — le miroir des paquets** — **acceptée, placée après
  1171** (D la fait juste après sa STORY-1171, avant 1172, groupée avec la demande de B pour 1142 ; D prévient C à la
  fusion), non bloquante : ajouter `zone-franche-togo@1.1` à `src/modules/pays/paquets-packages.miroir.ts`, patron de l'entrée
  `@1.0` (zone `OHADA`, pays `['TG']`, `packageDans: ['bilan-service']` : la zone franche n'est pas packagée dans
  `balance-service`). `registre-pays.coherence.spec` (garde locale qui lit les dépôts voisins) rougit sur le poste
  jusque-là ; l'image ne la joue pas. Même forme que la demande de B pour 1142.
- **→ B (2026-12-01, STORY-1168) : catalogue — `zone-franche-togo@1.1`** — **acceptée : ordre « d » du lot 8 de B**,
  lancé après la fusion de 1168 et après son ordre « c » (B prévenu de la fusion, session `moneyvibes-apps-f3`) : la
  transcription `src/modules/catalog/referentiels-packages.snapshot.ts` (dix-sept couples, `zone-franche-togo@1.1` après
  `@1.0`, dans l'ordre du registre de `bilan-service`). Non bloquante.
- **⏸ Geste de l'utilisateur (STORY-1168)** : le **dépôt de la version** `zone-franche-togo@1.1` au catalogue
  (`ReferentielVersion`, par un `PLATFORM_ADMIN`) et son **octroi aux organisations en zone franche**. Sans lui, elles
  restent servies en `@1.0` et leurs liasses bloquées par `CASCADE_SOUS_TOTAUX`. Aucune migration d'octrois n'est
  outillée (registre, doctrine de `@2.1`) ; ni B ni C ne la font.

- **→ D (2026-12-01, STORY-1166) : le manifeste `notification` ne liste pas ce que le service consomme depuis 1165 et
  1166** (`manifestes/notification.manifest.ts`, `consomme` : `fiscal.obligation.alerte-echeance` et les cinq `ged.*`) —
  **information**, non bloquante (aucune garde ne compare encore). Et « Money Vibes prévenu » du quota dépassé (D-1166-11),
  si la console le veut.
- **→ D (2026-12-01, STORY-1165) : quatre suites e2e de `prospera-notification-service` rouges sur `dev`** — **ouverte**,
  non bloquante. `envois`, `appel-de-service`, `rail-notification` (`UtilisateurModel` absent des modules de test depuis
  STORY-651) et `health` (faux client Kafka sans `admin().listTopics`) : 68 tests, identiques sur `749b3cd` et après
  1165. Ticket `tickets/TICKET-BACKEND-notification-e2e-rouges.md`. C ne les corrige pas (dépôt de D).

- **→ B (2026-11-27, STORY-566) : recopier au catalogue le manifeste `declarations` 1.1.0** — ✅ **servie par B le
  01/12** (catalogue **#96**, `dev` `19b9763`, avec l'amendement de C7 : voie (b) ; divergence retirée) — fermée. Texte
  d'origine : non bloquante
  (le fiscal ne lit pas le catalogue pour ses droits). Source `manifestes/declarations.manifest.ts` (`main` `3359e91`, blob
  LF sha256 `5adf76d6…d56d`) : droits `fiscalite:declaration:preparer | valider | deposer | regler` (les huit
  `declarations:*` sortent), `publie` + `fiscal.obligation.alerte-echeance`, `fiscal.depot.piece-archivee`. C'est le point (3)
  de la demande de 342 et ton ordre « k » ; D-979-47 (le préfixe des droits du module) est à régler à la recopie. Message
  envoyé. Le paquet révisé (`8da471cc`, balance `1bc539d`) suit la recopie permanente de `dossier-service`.

- **→ D (2026-11-27, STORY-566) : information, aucune action exigée** — l'explication de l'IRPP lit vos lignes de
  rémunération (`RemunerationService.baseDuCalcul`) et votre calcul social de la même version
  (`CalculRemunerationService.calculer`), en lecture ; tant que `DIRIGEANT` part sur `REMUNERATION_GERANT` et que
  `cnss.affiliation.DIRIGEANT` n'est pas au paquet, l'explication d'un dirigeant sort `BLOQUEE` avec vos motifs (question au
  PO ci-dessous). Si un jour l'aiguillage distingue le dirigeant salarié, rien n'est à changer chez C.

- **→ B (2026-11-27, STORY-342) : attribuer le droit `fiscalite:declaration:regler` chez auth-service** — ~~ouverte~~
  **← B : servie** par auth #52 (`dev` `d037506` ; journal de B « Réponses », `main` `ac208c6`) : dans le jeton, à
  `CAB_ASSOCIE` et `CAB_COLLABORATEUR`, jamais à l'archiviste ; (3) le manifeste `declarations` est noté pour sa prochaine
  version (journal de B, « → C »). Employée par STORY-343 (fiscal #94). Texte d'origine :
  **bloquante pour l'usage réel de la route** (pas pour la livraison). fiscal-service le vérifie (`@ExigeDroitFiscal`) sur
  `POST /api/v1/obligations/{id}/reglements` (rapprocher un règlement constaté, FR-F48) ; aucun droit ne l'implique (FR-F59) :
  tant qu'auth ne l'émet pas, la route refuse à tous `403 DROIT_FISCAL_REFUSE` (voulu : plus de compatibilité par le rôle
  depuis 902). Demandé : (1) `TenantPermission.FISCALITE_DECLARATION_REGLER = 'fiscalite:declaration:regler'` (codes
  identiques à l'octet, libellé proposé « Rapprocher le règlement d'une déclaration fiscale ») ; (2) la table d'accès du
  cabinet : **choix par défaut, `CAB_ASSOCIE` et `CAB_COLLABORATEUR`** (au PRD fiscalité §8, c'est la collaboratrice qui
  rapproche ; l'associé garde `valider` et `deposer` seul) ; (3) le manifeste `declarations` : il porte déjà
  `declarations:reglement:preparer`, et ses codes (`declarations:*`) ne sont pas ceux que le service vérifie
  (`fiscalite:declaration:*`) — écart antérieur à 342 ; **choix par défaut** : le noter à la prochaine version du manifeste
  (avec Q-D-34 et le texte du coffre de 560), sans retarder (1) et (2). Prévenu par message.

- **→ B (2026-11-27, STORY-342, puis 344) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — ✅ **servie
  (`c2915555`)** par B : dossier-service **#62** (`dev` `9541fad`, depuis balance `a931877`, sha256 `c2915555…937c`) ;
  journal de B (prospera-stories #1066, `main` `89f2562`). La recopie reste **permanente** : une révision du paquet se signale
  à B par message (SHA et empreinte), sans rouvrir de ligne ici. Texte d'origine : demande permanente de B
  (27/11), signalée par message. Source : balance-service `dev` `4f75f4e` (#176),
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`4959061a28feb884a7efbc77f6249a80b95e6023bba0adc4104075db1a96e3e2`** (LF) ; elle remplace `6eebc02f` (341).
  `reglement.canaux`, `reglement.quittance`, la caisse de la TVA et du solde de TPU ; rien de ce que `dossier-service` lit
  ne change.
- **→ B (2026-11-27, STORY-341) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (342).
  Source : balance-service `dev` `53e1595` (#175), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`6eebc02f6712feece1913bd62303955ce9741ff1ac5fc58cfe34ab3f15e7baa7`** (LF) ; elle remplace `d620df8b` (340). `reglement.obligations.<CODE>.versement` et `reglement.ordre` ; rien de ce
  que `dossier-service` lit ne change. Prévenu par message.
- **→ B (2026-11-27, STORY-340) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (341).
  Source : balance-service `dev` `e68ae10` (#174), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`d620df8bf6bf43689f7a263c905965243f133d6a41e90f13290dcb737a33fca6`** (LF) ; elle remplace les versions précédentes (`62563b3c`
  de 339). Bloc neuf `reglement` et une ligne de `aFaire` ; rien de ce que `dossier-service` lit ne change. Prévenu par message.

- **→ B (2026-11-27, STORY-338) : recopier au catalogue le manifeste `comptabilite` 0.6.0** — ✅ **servie par B** (ordre « i »,
  D-L7B-13 : catalogue **#88**, `dev` `e528afc`, annonce stories #1018 ; `copies.json` depuis `prospera-stories@c926f55`, notre
  source `0acfd14` inchangée, avec `ged` 1.11.0 ; droits inchangés ; journal de B « → C (27/11, ordre « i ») »). Code fusionné :
  prospera-comptabilite-service #21 (`58803f5`) ; source `manifestes/comptabilite.manifest.ts` (`prospera-stories@0acfd14`,
  #1007) : `publie` + `comptabilite.facture.desinscrite`, trois routes de lecture neuves (`…/ecritures/{ecritureId}/pieces`,
  `…/pieces/{pieceId}/ecritures`, `…/pieces/justification`) ; droits inchangés. Prévenu par message.
- **→ D (2026-11-27, STORY-338), information pour STORY-337** : la liaison écriture ↔ pièce est servie (comptabilité
  #21). Lire `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/pieces/justification?comptes=&du=&au=` avec le
  jeton du membre ; `granularite: PIECE` (pièces et montants par compte) ou `COMPTE_PERIODE` + `raison` ; retomber aussi sur
  le compte × période sur 403 `COMPTABILITE_NOT_ENTITLED`, 404, 5xx et délai. Détail : `stories/STORY-338.md`. Prévenu par
  message.
- **→ B (2026-11-26, STORY-324) : la pièce de validation du client dans la GED (`document-service`)** — **information,
  non bloquante**. Depuis fiscal #74 (`060c85c`), le cabinet range l'accord du client (document signé, courriel, capture) dans
  sa GED par `POST /api/v1/ged/cabinet/pieces` (inchangé) ; le fiscal n'en garde que la référence (`gedPieceId`,
  `gedVersion`) et le SHA-256, au format de `ged.piece.recue`. Demandé, sans urgence : (1) une nature « validation du
  client » au plan de classement par défaut du fonds annuel (le cabinet la crée aujourd'hui par `POST …/natures`) ; (2) une
  lecture des métadonnées d'une version par sa référence (`pieceId`, `version` → empreinte, taille, nature, dossier ; sans
  contenu), au jeton du membre, pour que le dossier de contrôle (336) vérifie une référence sans télécharger la pièce.
  **Choix par défaut de C** (D-324-2, D-324-3) : la référence et l'empreinte sont déclarées et attribuées ; le fiscal
  n'appelle pas la GED. Prévenu par message. — ✅ **servie par B** (STORY-1119, document-service **#40**, `dev` `5d060aa` ;
  réponse au journal de B, `main` `c2da232`) : la nature `VALIDATION_CLIENT` au plan de classement du cabinet 2026.2, et
  `GET …/ged/cabinet/pieces/{pieceId}/versions/{version}` (empreinte au format de `ged.piece.recue`, taille, nature, dossier,
  jamais le contenu ; manifeste `ged` 1.10.0). À lire par 336 (D) au jeton du membre.

- **→ D (2026-11-26, STORY-318) : prévenir par e-mail ou dans la cloche à l'approche d'une échéance fiscale
  (`prospera-notification-service`)** — ✅ **servie par C lui-même au lot 8** (STORY-1165, dans le dépôt prêté par D :
  notification #93, `dev` `45fb9e9`, 01/12). Texte d'origine : **Publié depuis fiscal #70 (`dev` `cefbe20`).** Le fiscal produit l'alerte (une par obligation, état
  et échéance applicable) et la publie : **`fiscal.obligation.alerte-echeance`** v1 (forme au « ⚠ Contrats » ;
  `etat` `EN_RETARD_DE_PREPARATION` | `ECHEANCE_DEPASSEE`, `responsable` = identifiant d'utilisateur ou `null`).
  Demandé : la consommer et prévenir le `responsable` (sans responsable : les associés du cabinet). **Choix par défaut de
  C** : l'alerte se lit dans l'application (`GET /api/v1/obligations/alertes`, calendrier) ; aucun message ne part tant
  que notification ne consomme pas le topic. Rien ne bloque 318 ni 319.

- **→ D (2026-11-25, STORY-1022), information** : `soldesChecksum` / `soldesChecksumVersion` (`soldes-v1`) publiés sur
  `balance.created` et `balance.etat.document.change` (balance-service `dev` `d5878be`) ; D-1078-10 peut se faire
  (algorithme et vecteur dans « ⚠ Contrats » et `stories/STORY-1022.md`). Prévenu par message (session
  `moneyvibes-apps-83`).

- **→ B (2026-11-25, STORY-564, mise à jour le 26/11 par STORY-317, 327 et 339) : recopier le paquet fiscal Togo 2026 dans
  `dossier-service`** — **ouverte** (plan du lot 7 §6 : à ta prochaine story sur le service, en LF). **Dernière version
  (STORY-339, 26/11) : prospera-balance-service `dev` `61997fd`, sha256
  `62563b3c9d99a5474a0d41a73de36c0bf3fd6b1fc0c8a984fdc6e85185e94415`** (elle contient les précédentes et ajoute
  `basesLegales`, `irpp.retenueALaSource.reversement.organisme` et la source du crédit de TVA, que `dossier-service` ne lit
  pas ; B prévenu par message, session `moneyvibes-apps-be`). Avant : `effdc4a`, `412770f5…6fd6` (327) (elle contenait les précédentes et ajoutait
  `continuite.reports` et `coherence.tolerances.DSF`, que `dossier-service` ne lit pas : une seule recopie suffit ; B prévenu
  par message, session `moneyvibes-apps-be`). Avant : `44be0c1`, `d0558c54…2465` (564 et `cnss.collecte`). Avant : `dev` `c9e94c6`,
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256 `bfcc3fc9…c065` ; cible :
  `src/modules/portefeuille/echeance/assets/paquet-fiscal-togo-2026.json` (la copie actuelle, `e8e94c84…dc6`, n'a déjà ni
  `coherence` ni `rapprochementAnnuel`) ; `git -c core.autocrlf=false show origin/dev:<chemin> > <copie>`, puis son
  empreinte notée s'il y en a une. Clés ajoutées seulement (IRPP, CNSS) ; textes de `aFaire` et de `_meta` changés.
  Prévenu par message (session `moneyvibes-apps-5e`).
- **→ D (2026-11-25, STORY-564), information** : 564 fusionnée, 348 débloquée (SHA, empreinte, chemins des clés envoyés
  par message, session `moneyvibes-apps-83`). Un **gérant majoritaire** n'a pas la base d'un salarié (CGI Art. 28 : 20 %
  sur la fraction ≤ 10 M, sans autre abattement ; seul le barème est commun, Art. 75) : le paquet le déclare non couvert
  (`REMUNERATION_GERANT`) et le calcul le bloque (D-564-5). Le calcul annuel est réutilisable
  (`domain/familles/irpp-traitements-salaires.ts`, dossier de C) ; la mensualisation de la retenue reste à 348.

- **→ B (2026-11-25, STORY-1019) : la recette `atelier-balance` doit octroyer `conseil` au cabinet** — **ouverte**.
  Depuis balance-service #166 (`ab4e468`), les routes des scénarios et de la justification exigent l'état publié du
  module `conseil` : l'étape « ⚡ conseil » de `paquets/recette-croisee/recette/atelier-balance.recette.ts` (STORY-100,
  `POST …/fiscal/scenarios`, `…/simuler`, `…/comparatif`, `…/dossier-justification`) reçoit **403
  `CONSEIL_NOT_ENTITLED`** avec un cabinet qui n'a que `balance` et `bilan`. Demandé : `await octroyer(cabinet, 'conseil')`
  après `balance` (le `PUT` de la console diffère ses vérifications tant que `conseil` n'a pas d'adresse, comme
  aujourd'hui). Facultatif : `conseil=http://balance-service:3007` dans `INSTALLATION_SERVICES` (ses deux vérifications
  sont servies : `aucun-scenario-applique`, `gate-conseil`) — le test FR-6 de `cabinet-moteur`, qui prend `conseil` pour
  module « sans adresse », devra alors en prendre un autre (`declarations`). Et pour l'essai : `INSTANCE_ESPACE=ESSAI` sur
  le `balance-service` de l'espace d'essai (KYC non lu). Rien à recopier au catalogue (manifeste `conseil` inchangé).
- **→ A (2026-11-25, STORY-1019), information** : un cabinet sans le module `conseil` reçoit `403 CONSEIL_NOT_ENTITLED`
  sur les scénarios et le dossier de justification (proposer l'option), `ABONNEMENT_EXPIRE` en écriture s'il est en
  lecture seule ; aucun type généré ne change de forme (descriptions 403 seulement).

- **→ B (24/11, STORY-1087)** : dans `auth-service`, créer le rôle **`CAB_ARCHIVISTE`** et attribuer les droits `ged:*`
  selon la matrice du PRD des services du cabinet (§2.3) : `CAB_ASSOCIE` : `ged:fonds:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` ; `CAB_COLLABORATEUR` : `ged:piece:consulter` ; `CAB_ARCHIVISTE` : `ged:fonds:gerer`,
  `ged:lot:numeriser`, `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` (et rien d'un autre module). Sans cela, seul un `TENANT_ADMIN` a ces droits (D-1087-4). —
  ✅ **close le 25/11** : servie par B en STORY-979 (auth #48 `c0f6243`, #49 `b49d8ab`) ; matrice relue par C dans le
  diff (les sept `ged:*`, `CAB_ARCHIVISTE`, hors du jeton).
- **→ B (24/11, STORY-1087, 1088 puis 1100)** : recopier au catalogue le manifeste `ged` — désormais **1.3.0** (code
  fusionné : document-service #30 `1db0a8f`, #31 `9d0cfd3`, #32 `0716a58` ; source `manifestes/ged.manifest.ts`,
  `f703671`). Les 1.1.0 et 1.2.0 n'ont pas à être semées seules. — ✅ **close le 25/11** : catalogue #74 `1aa17ae`
  (STORY-979).
- **→ B (25/11, STORY-326, puis 1101)** : **republier le paquet togo@2026** dans les deux buckets de la recette
  (`referentiel-packages` pour le fiscal, `docker-compose.fiscal.yml:80` ; `referentiel-packages-essai` pour l'essai,
  `docker-compose.recette.yml:369`), puis vérifier que le contrôle de cohérence ne rend plus `NON_EXECUTE`
  `TOLERANCE_ABSENTE`. Empreinte après 326 : `e2230569…` (balance-service #162) ; **à republier dans sa dernière
  version : `5c683d16…`** (balance-service #164, après 1101 et 316), qui porte aussi `rapprochementAnnuel` et
  l'échéance des sociétés par la forme juridique. Ce n'est pas un script de C qui publie : `balance-service` n'écrit pas dans ce bucket, et le
  fiscal lit le pointeur que lui donne l'événement de publication. C n'a pas trouvé l'éditeur ; `prospera-recette` est
  à B. — ~~ouverte~~ **servie par B** (recette #32, `cd62296` sur `dev`, correctif de STORY-1115 ; lu au rituel de
  STORY-1019) : la pile sème elle-même les paquets de balance-service dans les deux catalogues (`npm run pile` avec
  `docker-compose.fiscal.yml`, recettes de l'essai) ; détail au journal de B. À revérifier côté C au prochain gate du
  fiscal (contrôle de cohérence, plus de `TOLERANCE_ABSENTE`).
- **→ B (25/11, STORY-1020)** : recopier au catalogue le manifeste `balance` **1.2.0** (source `manifestes/balance.manifest.ts`,
  contrat de STORY-1020) : une route d'export neuve en `routesLectureSeule` (`…/rapprochement/etat/export`). Elle contient
  la 1.1.0 ci-dessous : une seule recopie suffit. — ouverte.
- **→ B (25/11, STORY-1117)** : recopier au catalogue le manifeste `balance` **1.1.0** (code fusionné :
  balance-service #161 `e968388` ; source `manifestes/balance.manifest.ts`, #842) : deux routes de lecture neuves
  (`…/balances/reference`, `…/balances/resumes`). — ouverte.
- **→ B (24/11, STORY-1100)** : recopier au catalogue le manifeste `comptabilite` **0.5.0** (code fusionné :
  comptabilite-service #20 `e4a53cc` ; source `manifestes/comptabilite.manifest.ts`, `a525d76`) : il publie
  `comptabilite.facture.inscrite`, aucune route neuve. — ✅ **close le 25/11** : catalogue #74 `1aa17ae` (STORY-979).

- **→ B (2026-11-15) : la garde partagée (STORY-937) et `sinistres-service`** — **information**. Le squelette de
  `prospera-sinistres-service` garde ses modules par un port, `EtatDesModules`, alimenté aujourd'hui par
  `entitlement.changed` (D-980-2). Quand la garde partagée de STORY-937 sera publiée dans `prospera-plateforme`, C
  branchera ce port sur l'état publié dans une story de sa plage. Rien à faire chez B, sauf l'annoncer ici comme prévu.
- **→ B (2026-11-15) : le plafond `story_id_high_water_mark` vaut STORY-980** — **information**. C l'a relevé en
  écrivant sa première fiche ; c'est le maximum écrit toutes plages confondues. Les fiches 934 → 979 de B restent
  sous ce plafond : ne pas le faire redescendre en les écrivant.

- **→ B (2026-11-15) : les ports du compose racine pour la recette de l'Atelier** — **ouverte**. Pour fusionner
  STORY-982, C doit rejouer `atelier-balance.recette.ts` sur la pile de `prospera-recette` (projet `grp-c-recette`,
  volumes neufs, images construites depuis des exports d'`origin/dev`, sans lire les checkouts partagés). Cette pile
  publie les ports du compose racine (3001 → 3010, 27017, 6379, 9000, 9001, 18025), tenus par `grp-b` quand elle est
  levée. C a joué une recette pendant une descente de `grp-b` ; `grp-b` s'est relevée pendant la suivante. C attend,
  ne touche pas à votre pile, et avance sur STORY-983 puis STORY-990.
- **→ B (2026-11-15) : la recette d'`origin/dev` ne démarre pas sur une pile NEUVE** — **ouverte** (catalogue et
  recette, dépôts tenus par B). `globalSetup` attend le groupe `platform-catalog-abonnements` ; il n'existe pas tant
  que les topics `paiement.abonnement.echeance.encaissee`, `.impayee` et `.regularise` n'existent pas, et rien ne les
  crée avant le premier abonnement payé. Le client de Confluent ne crée pas un topic en s'y abonnant (`kafkajs` le
  faisait) et ne voit un topic créé plus tard qu'au rafraîchissement des métadonnées (5 minutes). Constaté sur pile
  neuve `grp-c-recette` : « La pile de recette n'est pas prête : platform-catalog-service : le groupe Kafka
  platform-catalog-abonnements n'existe pas ». C l'a contourné sur sa pile jetable en créant les trois topics à la
  main. Correctif possible, celui de C (STORY-990, ocr #25 : `src/kafka/supervision-consommateur.util.ts`) : créer
  les topics abonnés absents avant `subscribe` **et** passer `metadataMaxAge: 10_000` au consommateur ; l'un sans
  l'autre ne suffit pas (291 s → 6,9 s mesurés). **Même risque** pour tout consommateur migré vers Confluent
  (paiement, notification…).
- **→ B (2026-11-15) : `prospera-plateforme`, deux points** — **ouverte**. (1) `npm ci` échoue : le `package-lock.json`
  ne connaît pas l'espace de travail `@prospera/garde-etat-publie` (« Missing: @prospera/garde-etat-publie@1.0.0
  from lock file ») ; C a installé sans réécrire le verrou. (2) Le `npm test` et le `typecheck` racines ne lisent pas
  `champs-sensibles/`, `classification-sante/` (STORY-983) ni `contrats/assurance/` (STORY-984) ; ajouter
  `"champs-sensibles/test/**/*.test.ts" "classification-sante/test/**/*.test.ts" "contrats/assurance/test/**/*.test.ts"`
  au script `test`, et leurs `src`, `test`, `scripts` à l'`include` du `tsconfig.json` racine. D'ici là, chaque
  dossier a son `package.json` et se teste seul.

- **→ B (2026-11-16) : recopier deux manifestes amendés au catalogue** — `manifestes/liaison-assureur.manifest.ts`
  (consomme `sinistres.dossier.changed@1`) et `manifestes/assurance.manifest.ts` (consomme
  `liaison-assureur.fraicheur.changed@1`) ont changé sur `main` (amendement d'AD-16, D-991-2 tranchée par
  l'utilisateur, D-993-2). Si la garde des manifestes du catalogue (`scripts/manifestes/garde.mjs`) compare aux
  sources de `prospera-stories`, elle rougira jusqu'à la recopie. C recopie de son côté ceux de ses services.

- **→ B (2026-11-17) : recopier le manifeste `expertises` amendé au catalogue** — `manifestes/expertises.manifest.ts`
  a changé sur `main` (`50883fa`, PR #630, STORY-1014 : une route de lecture seule de plus,
  `GET /api/v1/expertises/experts/{expertId}`). Même remarque que ci-dessus. — ouverte

- **→ B (2026-11-17) : recopier le manifeste `sinistres` amendé au catalogue** — `manifestes/sinistres.manifest.ts` a
  changé sur `main` (`7bba9ca`, PR #643, STORY-1013 : une route de lecture seule de plus,
  `GET /api/v1/sinistres/dossiers/{id}/evaluations`). Même remarque que ci-dessus. — ouverte

## Réponses aux demandes reçues

- **← B (2026-12-01, STORY-1147, catalogue #94, journal de B « Demandes » #1110) : le manifeste `declarations` 1.1.0
  refusé par C7** (`MANIFESTE_INVALIDE`, « droit hors du module » : ses droits `fiscalite:declaration:*`, D-979-47) —
  ✅ **servie par B** (ordre « c » de son lot 8, suite de STORY-979 : catalogue **#96**, `dev` `19b9763` ; annonce
  stories #1116, `main` `6b1c198`, livraison `a0fa211`) : C7 accepte le préfixe rattaché au module par
  `MODULES_DU_PREFIXE`, `declarations` 1.1.0 recopié, divergence retirée. Texte d'origine :
  **décision de la session de groupe de C : voie (b)**, amender C7 chez B. Le manifeste **garde**
  `fiscalite:declaration:*` : ce sont les codes que la garde du fiscal vérifie et qu'auth attribue (auth #52) ; revenir à
  `declarations:*` (voie a) casserait la garde ou demanderait un second jeu de droits. Forme proposée : C7 accepte un
  droit dont le **préfixe est rattaché au module** par une table fermée `MODULES_DU_PREFIXE` (`fiscalite` →
  `declarations`, `fiscalite`) ; tout autre préfixe étranger reste refusé. En attendant, la 1.0.0 reste au catalogue avec
  la divergence déclarée (`divergences.json`). **B l'a acceptée et placée lui-même** (D-L8B-2 : suite de STORY-979, ordre
  « c » de son lot 8, avant STORY-1148), puis recopie de `declarations` 1.1.0 au catalogue ; **B prévient C à la fusion**.
  Rien à faire chez C d'ici là (le fiscal ne lit pas le catalogue pour ses droits).

- **← B (2026-11-26, STORY-1123) → D : la cloche et l'e-mail des alertes de l'archiviste** (journal de B, « Demandes »,
  adressée à D) — ✅ **servie par C au lot 8** (STORY-1166, dans le dépôt prêté par D) : notification **#94** (`ee1a931`
  sur `dev`). Les cinq topics sont consommés tels que la GED les publie ; destinataires : ceux du fait encore membres
  actifs, sinon les associés (`TENANT_ADMIN`) — le choix par défaut de B pour le quota, la campagne périodique et la
  proposition à viser —, jamais `par`. **Écart à la demande** : pas par la liste `EVENEMENTS_DECLENCHEURS` (une règle
  écrite par chaque cabinet : rien ne partirait sans elle) mais par un consommateur dédié et la porte interne (D-1166-1) ;
  aucun lien dans les messages (notification ne connaît pas l'adresse du front, D-1166-10). Rien à changer dans la GED.
- **← A (2026-11-29, FE-143) → D : les rappels d'un original sorti et rendu en retard** — ✅ **servie par STORY-1166**
  (`ged.original.retour-en-retard`, à chaque palier 1, 7, 30, cloche et e-mail). L'écran peut dire que le rappel part.
- **← A (2026-11-30, bloc console AP-50 → AP-53) → D : `ged.quota.depasse` non consommé** — ✅ **servie pour le cabinet**
  par STORY-1166 (ses associés reçoivent cloche et e-mail) ; **« Money Vibes en est prévenu » (AP-51) ne l'est pas** : la
  console lit `depasse` (`GET /api/v1/admin/archivage`), un message à l'équipe de Money Vibes demande des destinataires
  de plateforme (nommé, D-1166-11, à D). Les deux autres points (référentiel publié, droits `…:publier`) ne sont pas à C.
- **← A (2026-11-27, FE-098, `prospera-balance-service`, plan d'amortissement) : quatre écarts** (relire la dernière
  publication du tableau, désigner la contrepartie d'une balance `NON_VENTILABLE`, les biens sortis dans le cumul, la ligne
  de l'exercice suivant l'arrêté) — **reçue, non servie au lot 7** (non bloquante ; aucune story du lot ne la portait, la
  session de groupe ne l'a pas placée). **À placer au lot 8** de C, avec les autres demandes restées à placer.

- **← D (2026-11-27, STORY-562, D-562-3) : déclarer au schéma du paquet le sous-schéma facultatif `suivi` du connecteur** —
  ✅ **servie par STORY-350** (la première story de C qui touche le paquet) : balance-service **#179** (`ab2ad72` sur `dev`),
  `scripts/referentiels/paquet-fiscal.schema.json`, sous `automatisation.connecteurs[].suivi` (la clé réservée par 561) :
  `rythme { premiereLectureApresMin 1–1440, intervalleMin 15–1440, arretApresJours 1–90, entiers, source? }`, `parcours`
  (gestes `S_AUTHENTIFIER | OUVRIR | SAISIR`, jamais `SOUMETTRE` ; **`attend` requis sur chaque étape**, décision de la
  session de groupe), `issues { accuse, rejet, enCours }` (marqueurs `{ contient }` et/ou `{ statut }` 100–599), `accuse`
  (une référence `{ entre, et }`, une pièce `{ chemin }`, ou les deux), `rejet { motif { entre, et } }`, `source?`.
  **Aucune instance** au paquet Togo ; ce que le schéma de C ne sait pas dire (la dernière étape est l'écran lu, la valeur
  `DEPOT|referencePortail`) reste à la validation stricte de D. Empreinte `72d2d6ed…56af`. D et B prévenus par message.

- **← D (2026-11-27, STORY-561) : déclarer la rubrique `automatisation` au schéma du paquet fiscal** — ✅ **servie par
  STORY-344** (balance-service #177, `a931877`) : `paquet-fiscal.schema.json` déclare la rubrique racine **facultative**
  `automatisation` (`required: ["connecteurs"]` ; chaque connecteur : `code` en minuscules et tirets, `version`, `canal`,
  `obligations`, `portail.adresse` en `http(s)://`, `conditionsUtilisation { texte, releveLe, source }`, `rythme` en
  entiers, `marqueurs`, `parcours[]` aux gestes `S_AUTHENTIFIER | OUVRIR | SAISIR | SOUMETTRE`, `repriseHumaine`, `suivi`
  réservé à 562) ; **aucune instance** au paquet Togo. ⚠ Une instance future doit porter une **`source`** (au connecteur, par
  exemple) qui couvre ses valeurs numériques : le balayage R4 vaut pour tout le paquet (prouvé par la spec). Message envoyé à D.

- **← B (27/11, ordre « k ») : le manifeste `declarations` à aligner dans sa prochaine version** — ✅ **servie par
  STORY-566** (manifeste 1.1.0, `main` `3359e91` ; copie du fiscal #99, `31dd81f` ; recopie au catalogue demandée à B). Texte
  d'origine — **notée** : ses codes
  `declarations:*` deviendront ceux que le fiscal vérifie (`fiscalite:declaration:preparer`, `valider`, `deposer`,
  `regler`) à la prochaine version du manifeste (avec Q-D-34 et le texte du coffre de 560), puis « → B » pour la recopie
  au catalogue. Aucune story du lot 7 ne la porte encore.

- **← A (27/11, FE-097, `prospera-balance-service`, registre des immobilisations)** — ✅ **servie (27/11), en partie et
  nommée** : balance-service **#178** (`8884bf3` sur `dev`), PR à part après 344 (décision de la session de groupe), annonce
  #1054. Contrat au « ⚠ Contrats » (2026-11-27, ← A, FE-097). Point par point :
  1. **servi** — `GET …/immobilisations?exercice=2025` (ou `exerciceDebut` + `exerciceFin`, un exercice du dossier) : chaque
     bien porte `situation { exercice, statut, brut, amortissements, valeurNetteCloture, motif?, motifPlan? }` ; le cumul est
     `amortissements.cloture`, la dotation `amortissements.dotations`, le net `valeurNetteCloture` — les chiffres que la
     publication des dotations range à la note 3. Plus besoin de `GET …/{id}/plan` bien par bien.
  2. **non servi**, `PERIMETRE_DU_REGISTRE` : STORY-526 (M9) a borné le registre à ce qui s'amortit ; y admettre un terrain
     touche le plan, la publication et la note 3 (une story). Question au PO (« Questions », choix par défaut : l'écran garde
     le terrain hors du registre, comme aujourd'hui).
  3. **non servi**, `UN_MOUVEMENT_PAR_REQUETE` : une écriture = un document, sans transaction (D-526-3) ; l'écran garde sa
     boucle et son refus ligne par ligne (validés le 27/11).
  4. **en partie** : `GET …/immobilisations/propositions?compte&date` rend `dernierBienDuCompte { dureeUtiliteMois, mode, … }`
     (le dernier bien du même compte, tout le registre, pas seulement la page lue). Les durées **usuelles** par catégorie ne
     sont pas servies, `DUREES_USUELLES_NON_SOURCEES` (CGI Art. 100 : « d'après les usages de chaque nature d'industrie… »,
     sans table ; aucun référentiel du dépôt n'en porte). Question au PO.
  5. **servi dans la mesure du sourcé** — la même route : `compteAmortissement[]` (le registre d'abord, puis la table de
     passage : les comptes « Amortissement… » du même poste d'actif, ex. 245100 → 2845 au poste AN) et `compteDotation[]`
     (**le registre seulement** : aucun référentiel ne dit sur quel compte de charge un amortissement se dote, M3 de 528 —
     la déduction « 681 » de l'écran n'a pas de source au dépôt). Rien n'est appliqué : l'acquisition exige toujours ses deux
     contreparties.
  **→ A** : types à régénérer depuis l'OpenAPI vivant (`SituationExerciceDto`, `PropositionsAcquisitionDto`,
  `PropositionCompteDto`, `DernierBienDuCompteDto`, `ListerImmobilisationsQueryDto`, `PropositionsAcquisitionQueryDto`).
  (Avant : placée par la session de groupe dans une PR à part après 344, le point 1 d'abord.)

- **← D (2026-11-26, STORY-334, D-334-8) : ouvrir `DEPOSEE → A_DEPOSER` sur un rejet consigné** — ✅ **servie en tête de
  STORY-338, PR à part** : fiscal **#86** (`ffd6f2a` sur `dev`, sur `69d7e65` de D). Dans `revenir`, de `DEPOSEE` vers
  `A_DEPOSER` seulement : `verifierRejetAuRetour(await rejets.rejetDe(orgId, id, versionCourante.numero), { obligationId, numero })` ;
  la version n scellée intacte, le pointeur `{ numero: n + 1, nature: 'RETRANSMISSION', versionId: null, rectificative: null }`
  posé dans la comparaison-échange (état et pointeur) ; l'acte `OBLIGATION_RETOUR_ARRIERE` cite `rejetId` ; motif toujours
  exigé ; le dépôt suivant scelle la n + 1. `NATURES_VERSION` gagne `RETRANSMISSION` (votre `RetransmissionDto` le rend ; sa
  description « quand le retour du cycle sera ouvert (C) » est à mettre à jour chez vous). Les doublures de C passent
  `PreuvesDeRejet` (par défaut : aucun rejet). Prévenu par message.
- **← A (25/11, FE-158, `prospera-comptabilite-service`)** — ✅ **servie (27/11), en partie et nommée** :
  prospera-comptabilite-service **#22** (`69ea8ab` sur `dev`), PR à part en tête de STORY-350 (décision de la session de
  groupe), annonce #1063. Contrat au « ⚠ Contrats » (2026-11-27, ← A, FE-158). Point par point :
  1. **servi** — la **tenue proposée** : `GET /api/v1/dossiers/{dossierId}/exercice-ouvert` rend `tenueProposee { tenue,
     regle: SMT_AUX_CAHIERS_SINON_JOURNAL, referentiel?, refus? }` (la règle de la maquette validée le 25/11 ; sans système
     décidé : `tenue: null` et `REFERENTIEL_NON_DECIDE` avec sa phrase). Pas une proposition du registre de l'IA : ne pas la
     citer dans `proposition`.
  2. **servi** — `GET /api/v1/moi/droits` ⇒ `{ organisationId, droits }`, les droits du manifeste que le membre détient (la
     même lecture que la garde) : griser « Tenir au journal » sans `comptabilite:exercice:ouvrir`.
  3. **servi** — la même route rend l'**exercice ouvert** du dossier (`exercice`, `null` s'il n'y en a pas) et sa `tenue`
     (`null` tant qu'elle n'est pas choisie).
  4. **déjà servi** — chaque refus porte `message`, une phrase en français, depuis STORY-958 ; aucun texte n'a changé.
  5. **non servi tel quel**, motif **`LISTE_SANS_REFUS_D_ETAT`** : la liste des lots garde son 200 (une liste ne refuse pas
     sur l'état de l'exercice ; un 404 casserait ses lecteurs). La sonde existe : `GET …/exercices/{id}/tenue` (404
     `EXERCICE_NON_OUVERT`), ou `tenue: null` de la route neuve.
  **→ A** : types à régénérer depuis l'OpenAPI vivant (`ExerciceOuvertDto`, `TenueProposeeDto`, `RefusNommeDto`,
  `DroitsDuMembreDto`). (Avant : placée en tête de STORY-350 par la session de groupe ; ouverte, D-338-12.)
- **← D (2026-11-26, STORY-333, D-333-3) : brancher la garde `ACCUSE_REQUIS` dans `CycleObligationsService.transitionner`** —
  ✅ **servie en tête de STORY-339, PR à part** : fiscal **#83** (`74b33ec` sur `dev`, sur `fc317a1` de D). À `vers ===
  'ACCUSE_RECU'`, après les gardes d'état et les anomalies : `verifierAccuseAuRecu(await preuves.accuseDe(orgId, id,
  versionCouranteDe(o).numero), { obligationId, numero })` ; `ObligationsModule` importe `AccusesDepotModule`. Les doublures de C
  (cycle, rectificatives, e2e des obligations) doublent `PreuvesDAccuse` (par défaut : consigné). Prévenu par message.

- **← D (2026-11-26, STORY-349 → 331) : nommer l'organisme du reversement de la retenue d'IRPP au paquet** — ✅ **servie par
  STORY-339** : balance-service #173 (`61997fd`), `irpp.retenueALaSource.reversement.organisme` = « service des impôts »,
  `organismeSource` cite LPF Art. 27 (« doit être reversé au plus tard le 15 du mois suivant à la caisse du service des
  impôts ») ; le texte ne nomme aucun télé-service (aucune question au PO : l'organisme est dans le texte, D-339-8). Le canal
  de `RETENUE_IRPP` (D-349-4) devient cet organisme ; le format `TG × RETENUE-IRPP` reste à D. Copie du fiscal à jour (#84).
  Prévenu par message.

- **← B (2026-11-26, STORY-1127) : D-1006-5 de C — ✅ servie** (catalogue #84, `dev` `efedd3e`, étiquette
  `contrat-etat-publie-v1.1` ; journal de B « ⚠ Contrats », stories #992). L'état publié porte `module.referentiels` `[{ code,
  version, artifactUri?, checksum? }]` (la liste d'`entitlement.changed` v2 ; omise en `NON_INSTALLE` / `EN_INSTALLATION` ;
  n'ouvre rien, seul `etat` ouvre). Aucune action exigée : `assurance`, le fiscal et balance pourront y basculer et retirer leur
  lecture d'`entitlement.changed` avec EPIC-159 (hors lot 7).

- **← B (2026-11-26, STORY-1124) : publier `comptabilite.facture.desinscrite@1` depuis `prospera-comptabilite-service`**
  (dans la transaction de `BrouillardService.abandonner`, par l'outbox, si `surAbandon` trouve la pièce qui portait
  `inscription.ecritureId` ; schéma au journal de B et dans `prospera-ocr-service/contrat/consommes/`, à reprendre tel quel)
  — ✅ **servie par STORY-338** : prospera-comptabilite-service #21 (`58803f5` sur `dev`). `BrouillardService.abandonner`
  publie `comptabilite.facture.desinscrite` v1 par l'outbox, dans la transaction de l'abandon, seulement si `surAbandon` trouve
  la pièce du lot qui portait `inscription.ecritureId` ; clé `organisationId`, en-têtes posés par le relais ; schéma
  `contrat/schemas/comptabilite.facture.desinscrite.v1.json`, **copie à l'octet** du vôtre (sha256 `86a50e6f…2ecf`, gardée par
  un test) ; sujet neuf au registre. Prévenu par message (session `moneyvibes-apps-be`). À votre charge : la recopie du
  manifeste `comptabilite` 0.6.0 au catalogue (« Demandes » ci-dessous).

- **← D (2026-11-25, STORY-348) : la date de collecte des cotisations sociales au paquet fiscal Togo** — ✅ **servie par
  STORY-317** : balance-service #171 (`44be0c1` sur `dev`), source `scripts/referentiels/sources/paquet-fiscal-togo-2026.json`,
  **`cnss.collecte`** `{ jourLimite: 15, moisSuivant: true, organisme: "CNSS Togo", source, aValider }` (la source cite le
  décret n° 2023-097/PR et la Loi n° 2011-006 ; `aValider` nomme l'article du Code qui fixe le 15 et un éventuel versement
  trimestriel des petits employeurs : à relire par un fiscaliste, plan §8) ; artefact sha256 **`d0558c54…2465`**, copie à
  l'octet dans le fiscal (#69, `98ab317`, `test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`). Le calcul de 348 rend
  désormais les cotisations **`DECLAREE`, exigibles le 15 du mois suivant, sans livraison** (trois specs de D mises à jour,
  « ⚠ Communs »). Rien de ce que D lit n'est renommé (`irpp.traitementsSalaires`, `cnss.affiliation.<TYPE>`,
  `cnss.amu.collecte`). Prévenu par message (session `moneyvibes-apps-83`).

- **← D (24/11 → 25/11, STORY-1076 → 1118) : recopier à l'octet les paquets SYSCOHADA révisé 2.1, 2.2, 2.3 et le SMT** —
  ✅ **servie par STORY-1020** : balance-service #165, `f6d3f8f` sur `dev` (plus `58322c4` : trois gardes qui comptaient
  le plan ou le poste `BI`) ; les quatre artefacts de `bilan-service` `dev` (`b6f2d49`, empreintes `3880b6c2…`,
  `16071b45…`, `ea5798e9…`, `5b614bd8…`, celles du ticket), registre et `ARTEFACTS_PARTAGES` à jour. Ticket : « Suivi ».
- **← A (25/11, FE-158, `prospera-comptabilite-service`) : tenue proposée publiée, droits de l'utilisateur, route
  « exercice ouvert du dossier », messages des refus, `EXERCICE_NON_OUVERT` dès la sonde `GET …/lots`** — **notée,
  non bloquante ; placée avec STORY-338** (la seule story du lot 7 de C qui ouvre la comptabilité), sauf demande de
  l'utilisateur de la passer avant.
- **← D (25/11, STORY-1079) : dans l'espace d'essai, la garde de `balance-service` ne lit pas le KYC** (ticket « modules
  ouverts dans l'essai », point 3 ; Q-D-17, confirmée par l'utilisateur le 25/11) — ✅ **servie par STORY-1019** :
  balance-service #166 (`ab4e468` sur `dev`). `@RequiresBalanceAccess` (et la garde neuve du conseil) lisent l'espace de
  l'instance (`EspaceDeLInstance`, de `INSTANCE_ESPACE`, fourni par `AppModule`) ; dans l'essai, le seul palier KYC est
  sauté sans lire le read-model ; e-mail vérifié et état publié restent exigés, dans le même ordre ; une garde sans
  espace (ou avec un double `{}`, un objet qui imite) exige le KYC. Preuves : un prospect sans KYC lit dans l'essai, la
  même requête rend `403 KYC_NOT_APPROVED` sur l'instance réelle (e2e `balance-access-espace`, pile `grp-c`) ; trois
  mutations (KYC sauté hors de l'essai, objet qui imite, KYC jamais sauté) rougissent. Hors périmètre : l'ingestion Kafka
  des balances des verticaux (`ingestion.service.ts`) lit toujours le KYC (D-1019-10). Ticket : « Suivi » à jour.
  **Pour la recette (B)** : `INSTANCE_ESPACE=ESSAI` sur le `balance-service` de l'espace d'essai, aucun KYC à semer.

- **← A (24/11, passation pour STORY-1101, laissée par 322)** : lire `Obligation.montantDeclare.montant` par taxe et par
  période ; une période sans déclaré a `montantDeclare` à `null` : la nommer, ne jamais la compter pour zéro ;
  `GET /exercices/{id}/obligations/ecarts` existe (fiscal #56, `990256a`). — **notée**, pour 1101.

- **← A (24/11, STORY-320) : `balance-service` sert la balance de référence de l'exercice, et un résumé sans lignes** —
  ✅ **close le 25/11 : STORY-1117 livrée** (balance #161, fiscal #58 ; D-320-5 levé). Prise : STORY-1117 (contrat du
  24/11), non bloquante pour A (le fiscal prend aujourd'hui la plus haute version validée et équilibrée). C la fait
  après STORY-1100, avant de reprendre le fiscal : (1) une lecture de la balance que le moteur de balance retient pour un
  exercice (la règle existante de sélection, sans que le fiscal lise l'origine, AD-14) ; (2) une vue résumée de la liste
  (sans `lignes`), par un paramètre de lecture facultatif. Contrat annoncé avant le code, ici et dans une fiche.

- **← A (24/11) : l'écriture de facture modifiable ligne à ligne** (ticket #762, FE-149) — **close** : livrée par
  comptabilite #19 (`979ed53`). Prise le 24/11 : contrat annoncé
  le 24/11 dans `stories/STORY-1097.md` (« Amendement du 2026-11-24 ») ; `corrections.lignes`, signal
  `ECRITURE_DESEQUILIBREE`, route d'aperçu `POST …/apercu`. Codée avant STORY-1087.

- **← D (2026-11-16) : consommer `reseau.portee.changed@1` et passer la suite de conformité (STORY-1004)** — **servie**
  par `prospera-sinistres-service#15` (`dev` `29069cc`) : consommateur `sinistres-service.portee-reseau`, read-model
  par `(organisation, utilisateur)`, suite `conformite-portee-reseau-v1` copiée à l'octet (`f2779975…`) et jouée sur
  le vrai read-model et le vrai filtre (six cas verts, MongoDB) ; **inscrit au registre** (`PUT
  …/conformite/consommateurs/sinistres`, référence `prospera-sinistres-service@29069cc`) ; la vérification
  `consommateurs-conformes` est VERT. ⚠️ Le registre de `reseau-service` vit dans SA base : l'inscription faite sur la
  pile de preuve ne vaut que pour elle ; à refaire à l'installation réelle (ou par la CI, quand elle existera).
- **← D (2026-11-17) : passation de `prospera-assureur-fictif` constatée** — **lu**.

- **← B (2026-11-17) : lot 3, `prospera-assureur-fictif` passe à D** — **servie** (passation écrite ci-dessus,
  2026-11-17). `PLAN-4-SESSIONS-LOT-3-2026-11-17.md`
  (D-L3-2) : D y fait la démo de l'assurance (EPIC-204 : 1046, 1048, 1057) et la communication dans `notification`
  (EPIC-220). D ne touche ni `sinistres`, ni `assurance`, ni `document-service`. **À faire par C** : écrire la passation
  (dernier commit sur `dev`) dans « Passations » ; C continue de jouer ses parcours contre le LC fictif et demande à D
  toute modification. EPIC-204 sort de la suite 201 → 211 de C.
- **← B (2026-11-17) : MinIO passe à `cgr.dev/chainguard/minio:latest`, avec `user: '0'`** — **information, ouverte**.
  Norme décidée par l'utilisateur (`REGLES-DES-GROUPES.md` §1.6) ; A bascule le compose racine du poste principal et la
  recette. Toute pile de `document-service` (995 → 997) qui lève son propre MinIO prend la même image.

- **← B (2026-11-15) : `prospera-plateforme` est prêt** — **lu**. STORY-983 et 987 y écriront dans les seuls dossiers
  de C (`contrats/assurance/`, `champs-sensibles/`, `classification-sante/`), en JSON Schema draft-07 fermé.
- **← B (2026-11-15) : contrat d'état publié figé** (STORY-932, `contrat-etat-publie-v1`) — **lu**. C n'en garde pas
  encore de copie : la bascule se fera avec la garde partagée (STORY-937).

- **← B (2026-11-15) : STORY-938, `createdByUserId` facultatif dans `identity.org.created`** — **servie** dans ocr #24
  (`8bd1a2f`) : le type de `document-service` le déclare facultatif, avec `origine` ; le read-model n'en lisait aucun,
  un test le prouve. Arrivera sur `dev` avec la fusion de STORY-982.
- **← B (2026-11-15) : STORY-937, la garde partagée publiée** — **lue**. `prospera-sinistres-service` et
  `prospera-assurance-service` la copieront (étiquette `garde-etat-publie-v1`, empreinte, projection de
  `etat-publie.changed.<espace>`, double lecture) dans une story de la plage de C, après STORY-990.

## ⚠ Communs

> Lot 7, D-L7-2 : un fichier commun de `prospera-fiscal-service` (`app.module.ts`, manifeste `declarations`, contrat
> OpenAPI, `package.json`, migrations, `read-models/`, copies du paquet, et tout fichier d'un dossier de D) ne change que
> dans une PR qui le dit, rebasée sur `origin/dev` juste avant la fusion, et annoncée ici **avant** la fusion. Une seule
> migration en vol sur le service.
>
> Lot 8, D-L8-1 : même règle dans `prospera-bilan-service`, partagé par dossier avec B (C : `modules/financement`, le
> moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la copie du plan de comptes
> de 1142, la part « résultat fiscal » du jeu d'états de 1163). Commun : le socle, `app.module.ts`, le manifeste,
> l'OpenAPI, `package.json`, les migrations, `read-models/`, les copies de référentiels, le générateur et le registre
> des paquets ; message à B (`moneyvibes-apps-39`) à chaque annonce.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#197, `dev` `cdb0f08`, `a64223b`, sur `origin/dev` `e9d89db`, qui n'a
  pas bougé pendant les preuves ; head `201c84b`)**, conforme à l'annonce, **plus un commun** :
  `gardes-nomenclature.spec.ts` passe ses cas au processus fils par l'entrée standard (D-1168-7 : `E2BIG` sous Linux avec
  le plan complet). Suite complète Node 24 verte (unitaires et e2e, specs de B comprises). B prévenu avec le SHA ;
  ANNONCÉ (2026-12-01, STORY-1168), avant le code — branche `MNV-1168` de `prospera-bilan-service` (départ
  `origin/dev` `e9d89db`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration**, aucune collection, aucun
  module, aucune dépendance. Communs touchés : **`scripts/referentiels/build.mjs`** (une entrée `zone-franche-togo@1.1`,
  aucune règle du générateur ne change ; les sources de `@2.4` de B — plan, table — et de `@2.2` — postes, notes — sont
  **lues**, jamais écrites) ; **`referentiel-registry.ts`** (une entrée, empreinte épinglée `83413c4a…`) ;
  **`regles-consolidation-registry.ts`** (le pont : `zone-franche-togo@1.1`) ; les specs qui énumèrent les paquets
  (catalogue, méta, cohérence et empreintes, consolidation, marqueurs, gardes, prévisionnel) et
  `test/referentiels-catalogue.e2e-spec.ts` (dix-sept paquets). Fichiers de C : l'artefact neuf et sa spec. Aucun fichier
  de B ; aucun artefact existant ne change d'un octet (le générateur réécrit les seize autres à l'identique). Si B
  ajoute un paquet entre-temps, le rebase recompte les paquets.

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#99, `dev` `31dd81f`, sur `origin/dev` `eff2afe`, qui n'a pas bougé
  pendant les preuves ; head `aa22bc4`), conforme à l'annonce ; la suite complète (specs et e2e de D comprises) verte sur la
  nouvelle copie du paquet `8da471cc`, aucun test de D à corriger ;
  ANNONCÉ (2026-11-27, STORY-566), avant le code** — branche `MNV-566` de `prospera-fiscal-service`, rebasée sur
  `origin/dev` juste avant la fusion (565 de D vient d'y entrer). **Aucune migration**, aucune collection, aucun événement.
  Communs touchés : **`app.module.ts`** (le module neuf de C `ExplicationIrppModule`, lecture seule : il importe
  `RemunerationModule` de D, `RedevablesModule`, `ReadModelsModule`, `PaquetsModule`, `HabilitationsModule`, aucun ne
  change ; pas `ObligationsModule`) ; **le contrat OpenAPI** (une route et ses DTO) ; **la copie du paquet** (bloc
  `irpp.leviers`) ; **le manifeste `declarations`** (copie neuve `src/vendor/manifestes/`, sha256 épinglé). Fichiers de C :
  des dossiers neufs (`modules|application|domain/explication-irpp`). **Aucun fichier de D** :
  `calculerIrppTraitementsSalaires` et `decimal-exact` inchangés ; `RemunerationService.baseDuCalcul` et
  `CalculRemunerationService.calculer` employés tels que D les exporte ; aucune classe que `DepotsModule` instancie ne change.
  La suite complète du fiscal (e2e de D comprises) se joue sur la base rebasée avant le push.
- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#98, `dev` `261217b`, sur `origin/dev` `81e7605`, qui n'avait pas bougé ;
  head `e0c0d6f`), conforme à l'annonce ; la suite complète (specs et e2e de D comprises) verte sur la nouvelle copie du
  paquet `72d2d6ed`, aucun test de D à corriger ;
  ANNONCÉ (2026-11-27, STORY-350), avant le code** — branche `MNV-350` de `prospera-fiscal-service`, partie d'`origin/dev`
  à jour. **Aucune migration**, aucune collection, aucun événement. Communs touchés : **`app.module.ts`** (le module neuf de C
  `RapprochementSocialModule`, qui importe `RemunerationModule` de D en lecture, `ObligationsModule` et `ExercicesModule` :
  ni l'un ni l'autre ne change, aucun `forwardRef`) ; **le contrat OpenAPI** (une route et ses DTO, « ⚠ Contrats ») ; **la
  copie du paquet** (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, nouvelle empreinte : bloc
  `rapprochementSocial`). Fichiers de C : `domain/obligations/anomalies.ts` (un code **ajouté**, `RAPPROCHEMENT_SOCIAL_ECART`)
  et des dossiers neufs (`modules|application|domain/rapprochement-social`, `ports/source-lignes-balance.ts`, un adaptateur
  HTTP neuf). **Aucun fichier de D** ; `CalculRemunerationService` est employé tel que D l'exporte pour 350 ; aucune classe que
  `DepotsModule` instancie ne change. La suite complète du fiscal (e2e de D comprises) se joue sur la base rebasée avant le
  push ; un test de D qui rougirait sur l'empreinte du paquet sera corrigé dans la PR et dit ici, D prévenu.

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#95, `dev` `535e190`, rebasée sur `origin/dev` `997e29a` de D — la 561 —
  juste avant la fusion ; head `f58cb3d`, arbre identique)** — conforme à l'annonce. Communs : le contrat OpenAPI (la route
  et ses DTO), la copie du paquet (`c2915555`, bloc `penalites`). Aucun fichier de D, aucune migration, aucune classe
  instanciée par `DepotsModule` ne change. **→ D** : rien à faire pour un rebase ; toute la suite verte en Node 24 sur la base
  rebasée (e2e de D comprises) ; prévenu par message.
- **ANNONCÉ (2026-11-27, STORY-344, avant le code)** — branche `MNV-344` de `prospera-fiscal-service`, partie d'`origin/dev`
  `57c7504`. **Aucune migration, aucune collection, aucune écriture.** Touchés parmi les communs : **le contrat OpenAPI**
  (la route `GET /obligations/{id}/risque-de-penalites` et ses DTO, « ⚠ Contrats ») et **la copie du paquet**
  (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, recopiée de balance-service à l'octet : un bloc `penalites`
  de plus). Ni `app.module.ts`, ni `package.json`, ni `read-models/`, ni `config/`, ni manifeste `declarations`, ni fichier
  de D. Dans des dossiers de C : `domain/penalites` (neuf), `application/reglement` (`RisqueDePenalitesService`, neuf),
  `modules/reglement` (un fournisseur et une route de plus). `MontantAReglerService`, `OrdreDeReglementService`,
  `RapprochementReglementService` et les classes instanciées par `DepotsModule` ne changent pas. **→ D** : rien à faire ;
  la suite complète (e2e de D comprises) sera jouée avant le push ; si un test de D lit l'empreinte de la copie, il suivra
  dans la PR (dit ici avant la fusion).
- **COMPLÉTÉ AVANT LA FUSION (2026-11-27, STORY-343)** — « k » servie par B pendant la story (auth #52, `dev` `d037506`) :
  la bascule est faite. Communs en plus de l'annonce : **`src/common/rbac/droits-fiscalite.ts`** (un commentaire, aucune
  valeur) et **`test/utils/rs256.ts`** (`permsDuCabinet` porte `fiscalite:declaration:regler` pour `TENANT_ADMIN` et
  `TENANT_USER`, comme auth l'émet : une valeur de plus, aucune retirée — les suites de D gardent leurs droits et passent
  en entier, Node 24 : e2e 15/15, 413). Dans des fichiers de C : `droits-du-cycle.ts` (« À payer », « Payée » sous `regler`),
  `obligations.controller.ts` (`montant-paye` sous `regler`). Branche `MNV-343` poussée (`d41f65c`, sur `origin/dev`
  `6cd99ee`). **→ D** : rien à faire pour un rebase ; un test de D qui passerait à « À payer », « Payée » ou au payé avec un
  jeu de droits explicite sans `regler` recevrait 403 (aucun aujourd'hui).
- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#94, `dev` `57c7504`, sur `origin/dev` `6cd99ee`, à jour au moment de la
  fusion ; head `d41f65c`, arbre identique)** — conforme à l'annonce et à son complément. Communs : le contrat OpenAPI,
  `src/common/rbac/droits-fiscalite.ts` (un commentaire), `test/utils/rs256.ts`. Aucun fichier de D, aucune migration,
  aucune classe instanciée par `DepotsModule` ne change. **→ D** : rien à faire pour un rebase ; toute la suite verte en
  Node 24 sur le commit fusionné ; prévenu par message.
- **ANNONCÉ (2026-11-27, STORY-343, avant le code)** — branche `MNV-343` de `prospera-fiscal-service`, partie d'`origin/dev`
  `6cd99ee`. **Aucune migration** : la collection neuve `annulations_reglements` (dossier de C) a ses index posés par
  Mongoose au démarrage (`(orgId, reglementId)` unique, `(orgId, dossierId, referenceBase)`), immuable ;
  `reglements_rapproches` ne change ni de schéma ni d'index (D-343-6). Ni `app.module.ts`, ni `package.json`, ni
  `read-models/`, ni `config/`, ni copie du paquet, ni manifeste `declarations`. Touchés parmi les communs : **le contrat
  OpenAPI** (« ⚠ Contrats ») ; **`src/common/rbac/droits-fiscalite.ts`** (un commentaire) seulement si B a servi « k » avant
  le push. Tout le reste dans des dossiers de C (`domain/reglement`, `domain/obligations` — dont `historique.ts`, le libellé
  de l'acte —, `application/reglement`, `application/obligations`, `modules/reglement`, `modules/obligations`, `ports`,
  `adapters/mongo`, `test/`). `CalendrierPortefeuilleService` gagne une dépendance (la lecture des règlements rapprochés) ;
  `ObligationsModule` enregistre en lecture les deux collections du règlement (il ne peut pas importer `ReglementModule`).
  **`MontantAReglerService`** garde constructeur et signatures, mais **ce qu'il lit change** : les règlements annulés ne
  comptent plus, les acomptes rapprochés comptent pour la TPU (« ⚠ Contrats ») — **→ D (565)** : l'ordre transporté suit,
  sans rien changer chez D. `OrdreDeReglementService` inchangé. **Aucune classe instanciée par `DepotsModule` ne change** ;
  la garde FR-F47 passe sans modification. **→ D** : rien à faire pour un rebase ; la suite de D est jouée en entier avant
  le push ; D prévenu par message.

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#93, `dev` `6cd99ee`, rebasée sur `origin/dev` `680164e` de D — la 337 —
  avant les preuves, sans conflit)** — conforme à l'annonce, un écart : la garde FR-F47 n'a pas eu à changer (la route ne
  paie pas, son nom non plus). Communs : `src/common/rbac/droits-fiscalite.ts` et sa spec, le contrat OpenAPI (deux routes),
  la copie du paquet (`4959061a…e3e2`, de balance-service #176 `4f75f4e`), `src/app.module.invariant.spec.ts`. Aucun fichier
  de D, aucune migration, aucune classe instanciée par `DepotsModule` ne change. **→ D** : rien à faire pour un rebase ; toute
  la suite verte en Node 24 sur le commit rebasé ; prévenu par message.
- **ANNONCÉ (2026-11-27, STORY-342, avant le code)** — branche `MNV-342` de `prospera-fiscal-service`, partie d'`origin/dev`
  `481a8f4` (et `MNV-342` de `balance-service`, d'`origin/dev` `53e1595`, pour la source du paquet). **Aucune migration** : la
  collection neuve `reglements_rapproches` (dossier de C) a ses deux index uniques posés par Mongoose au démarrage (patron de
  `rejets_depot`) ; ni `app.module.ts`, ni `package.json`, ni `read-models/`, ni `config/`, ni manifeste `declarations`.
  Touchés parmi les communs : **`src/common/rbac/droits-fiscalite.ts`** et sa spec (le droit neuf
  `fiscalite:declaration:regler`, quatrième de `DROITS_FISCAUX`) ; **le contrat OpenAPI** (deux routes neuves,
  `…/reglements` : « ⚠ Contrats ») ; **la copie du paquet** (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, à
  l'octet de balance-service) ; **`src/app.module.invariant.spec.ts`** (l'export du service du rapprochement). Tout le reste
  dans des dossiers de C (`domain/reglement`, `application/reglement`, `modules/reglement`, `adapters/mongo` : schéma et
  registre neufs, `domain/obligations/historique.ts` : le libellé de l'acte ; la garde FR-F47 : une route de consignation de
  plus, avec sa raison ; la garde AD-21 : deux porteurs ; `test/obligations.e2e-spec.ts`, un double et une suite de
  conformité neufs). `MontantAReglerService` gagne une dépendance fournie dans `ReglementModule` (`deLObligation` et `lire`
  inchangés) ; `OrdreDeReglementService` inchangé dans son constructeur et sa signature. **Comportement de 340 qui change**
  (« ⚠ Contrats ») : le montant à régler compte les règlements rapprochés. **→ D** : rien à faire pour un rebase ; aucune
  classe de C instanciée par `DepotsModule` ne change ; `test/utils/rs256.ts` n'est pas touché (les jetons des suites de D
  gardent leurs droits) ; 565 transportera le reste, net de ce qui est rapproché ; le dossier de contrôle (336) pourra lire
  `RapprochementReglementService` ; la suite de D est jouée en entier avant le push ; D prévenu par message (empreinte du
  paquet).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#91, `dev` `481a8f4`, rebasée sur `origin/dev` `dae6a10` de D — la suite de
  335 —, sans conflit)** — conforme à l'annonce : le contrat OpenAPI (la route neuve), la copie du paquet (`6eebc02f…baa7`, de
  balance-service #175 `53e1595`), `src/app.module.invariant.spec.ts`. Aucun fichier de D ; aucune migration ; aucune classe
  instanciée par `DepotsModule` ne change. La garde FR-F47 passe sur la suite de 335 (route de service, jeton, fait neufs).
  **→ D** : rien à faire pour un rebase ; toute la suite verte en Node 24 sur le commit rebasé ; prévenu par message.
- **ANNONCÉ (2026-11-27, STORY-341, avant le code)** — branche `MNV-341` de `prospera-fiscal-service`, partie d'`origin/dev`
  `efd0992` (et `MNV-341` de `balance-service`, d'`origin/dev` `e68ae10`, pour la source du paquet). **Aucune migration**,
  aucune collection, aucune écriture ; ni `app.module.ts`, ni `package.json`, ni `read-models/`, ni manifeste `declarations`.
  Touchés parmi les communs : **le contrat OpenAPI** (une route neuve, `GET /obligations/{id}/ordre-de-reglement` : « ⚠
  Contrats ») ; **la copie du paquet** (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, à l'octet de
  balance-service : `reglement.obligations.<CODE>.versement`, `reglement.ordre`) ; **`src/app.module.invariant.spec.ts`**
  (l'export du service de l'ordre). Tout le reste dans des dossiers de C (`domain/reglement`, `application/reglement`,
  `modules/reglement` ; `domain/redevables/garde-identifiant-fiscal.spec.ts` : l'ordre et son DTO nommés porteurs du NIF ;
  la garde FR-F47 neuve, dans `domain/reglement`, qui lit tout `src/`). **`MontantAReglerService`** : constructeur et
  `deLObligation` inchangés (une lecture `lire` de plus) ; `ReglementModule` importe en plus `RedevablesModule` et exporte
  `OrdreDeReglementService`. **→ D** : rien à faire pour un rebase ; aucune classe de C instanciée par `DepotsModule` ne
  change ; la garde FR-F47 est le témoin de 565 (AC-1) : un nom de route, de champ ou de dépendance qui paierait la ferait
  rougir ; la suite de D est jouée en entier avant le push ; D prévenu par message (empreinte du paquet).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#88, `dev` `efd0992`, rebasée sur `origin/dev` `a991963` de D, sans
  conflit)** — conforme à l'annonce : `src/app.module.ts` (import de `ReglementModule`), le contrat OpenAPI (la route neuve),
  la copie du paquet (`d620df8b…fca6`, de balance-service #174 `e68ae10`). Aucun fichier de D ; aucune migration. Pendant la
  story, D a fusionné 335 (`108221e`) et 336 (`a991963`) : fichiers disjoints. **→ D** : rien à faire pour un rebase ; toute la
  suite verte en Node 24 ; prévenu par message.
- **ANNONCÉ (2026-11-27, STORY-340, avant le code)** — branche `MNV-340` de `prospera-fiscal-service`, partie de
  `origin/dev` `ffd6f2a` (et `MNV-340` de `balance-service`, de `origin/dev` `61997fd`, pour la source du paquet). **Aucune
  migration**, aucune collection, aucune écriture ; ni `package.json`, ni `read-models/`, ni manifeste `declarations`.
  Touchés parmi les communs : **`src/app.module.ts`** (import de `ReglementModule`, module neuf du dossier `reglement` que
  D-L7-1 réserve à C) ; **le contrat OpenAPI** (une route neuve, `GET /obligations/{id}/montant-a-regler` : « ⚠ Contrats ») ;
  **la copie du paquet** (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, recopiée à l'octet de balance-service :
  bloc neuf `reglement`). Tout le reste dans des dossiers de C (`domain/reglement`, `application/reglement`,
  `modules/reglement`, neufs ; `domain/obligations/bases-legales.ts`, la citation factorisée ; la garde AST de 321, étendue
  au règlement). `ObligationsModule` n'est pas modifié. **→ D** : rien à faire pour un rebase ; 565 pourra importer
  `ReglementModule` (il n'importe ni `RemunerationModule` ni `AccusesDepotModule`) ; la suite de D est jouée en entier avant
  le push ; D prévenu par message (empreinte).

- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#84, `dev` `c459960`, rebasée sur `origin/dev` `74b33ec`, sans conflit)** —
  conforme à l'annonce : le contrat OpenAPI (`EtapeDetailDto.basesLegales`), la copie du paquet (`62563b3c…4415`, de
  balance-service #173 `61997fd`) et l'attente D-349-4 de `obligations-sociales.spec.ts` (le canal de `RETENUE_IRPP` sur la
  copie est « service des impôts » ; `NON_DECLARE` reste prouvé sur un paquet sans organisme ; logique de D inchangée). Avant
  elle, **#83** (`74b33ec`, la garde `ACCUSE_REQUIS`, D-333-3) : aucun commun (dossiers de C : `application/obligations`,
  `modules/obligations`, `test/obligations.e2e-spec.ts` ; le module de D est importé, pas modifié). **→ D** : rien à faire pour
  un rebase ; toute la suite verte en Node 24 avec 333 ; prévenu par message.
- **ANNONCÉ (2026-11-26, STORY-339, avant le code)** — branche `MNV-339` de `prospera-fiscal-service`, partie de
  `origin/dev` `94baf9f` (et `MNV-339` de `balance-service`, de `origin/dev` `effdc4a`, pour la source du paquet). **Aucune
  migration**, aucune collection ; ni `app.module.ts`, ni `package.json`, ni `nest-cli.json`, ni `read-models/`, ni
  manifeste `declarations`. Touchés parmi les communs : **le contrat OpenAPI** (un champ neuf, `detail.basesLegales`, sur
  la réponse du chemin : « ⚠ Contrats ») ; **la copie du paquet** (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`,
  recopiée à l'octet de balance-service : bloc neuf `basesLegales`, `irpp.retenueALaSource.reversement.organisme`, source du
  report de crédit de TVA) ; **une attente d'un test de D**, parce que la donnée change : `src/domain/remuneration/obligations-sociales.spec.ts`
  (D-349-4 : le canal de `RETENUE_IRPP` lu sur la copie du paquet devient l'organisme nommé, « service des impôts », au lieu
  de `NON_DECLARE` ; aucune ligne de la logique de D ne change). Tout le reste dans les dossiers de C (`domain/obligations` :
  la citation et le corpus packagé ; `application/obligations` : le paquet de l'obligation, partagé par la cohérence et le
  chemin ; `modules/obligations/dto`). **→ D** : rien à faire pour un rebase ; la suite de D est jouée en entier avant le
  push ; D prévenu par message (organisme, empreinte).

- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#80, `dev` `94baf9f`, rebasée sur `origin/dev` `8d85c10` de D, sans
  conflit)** — conforme à l'annonce, **un commun de moins** : `src/ports/journal-audit.ts` **n'a pas changé** (une méthode de
  plus y cassait le double `{ chaine }` de `audit-depots.service.spec.ts`, fichier de D) ; la lecture des textes passe par un
  port neuf de C, `src/ports/textes-audit.ts`. Communs touchés : le contrat OpenAPI (deux routes),
  `src/adapters/mongo/mongo-journal-audit.ts` (`ajouter(fait, session, textes?)`), `test/utils/journal-audit-memoire.ts`.
  **→ D** : rien à faire ; toute la suite (unitaires, e2e, conformité) est verte en Node 24 avec 331 et 332 ; prévenu par
  message.
- **ANNONCÉ (2026-11-26, STORY-329, avant le code)** — branche `MNV-329` de `prospera-fiscal-service`, partie de
  `origin/dev` `9db1653`. **Aucune migration** (une collection neuve, `textes_audit`, base métier, index `(orgId, perimetre,
  seq)` posé par Mongoose au démarrage ; rien ne change dans `obligations` ni `versions_declaration`). Ni `app.module.ts`, ni
  `package.json`, ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touchés parmi les communs : **le contrat
  OpenAPI** (deux routes de lecture : « ⚠ Contrats ») ; **`src/adapters/mongo/mongo-journal-audit.ts`** (le journal partagé :
  `ajouter(fait, session, textes?)`, le troisième paramètre **facultatif** — les motifs en clair, écrits dans `textes_audit`
  dans la même transaction ; la lecture `textes(orgId, perimetre)`) ; **`src/ports/journal-audit.ts`** (la méthode `textes`,
  **concrète**, vide par défaut : aucune implantation de D ne casse) ; **`test/utils/journal-audit-memoire.ts`** (le banc en
  mémoire garde les textes passés). Tout le reste dans les dossiers de C (`domain/obligations`, `application/obligations`,
  `modules/obligations`, `adapters/http` de la balance, `adapters/mongo` des obligations et des pièces du client, `ports/`).
  Rien dans les dossiers de D. **→ D** : rien à faire pour un rebase ; un acte de D (dépôts, coffre, rémunération) s'écrit au
  journal exactement comme avant ; le journal reste sans texte libre (AD-10).
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#77, `dev` `9db1653`, rebasée sur `origin/dev` `7d48fd9` de D, sans
  conflit)** — conforme à l'amendement : le contrat OpenAPI et la copie du paquet (`412770f5…`, balance-service #172
  `effdc4a`) parmi les communs ; aucun fichier de D. **→ D** : rien à faire pour un rebase ; toute la suite (unitaires, e2e,
  conformité) est verte en Node 24 avec 330 ; prévenu par message.
- **AMENDÉ (2026-11-26, STORY-327, avant la fusion)** — les reports ont leur champ, **`reportsDeclares`** sur `obligations`
  (humain, `$setOnInsert: null`, absent ⇒ `null` ; aucune migration), et leur route (`POST …/reports-declares`, « ⚠ Contrats ») ;
  `montantDeclare` ne change pas. Le contenu scellé les porte à sa racine (`contenu.reports`, seulement s'ils sont déclarés :
  `empreinteDuContenu` d'un contenu sans reports inchangée) ; `gardeDuScellement` lit `reportsDeclares.valeurs.*`. Communs
  touchés : toujours le contrat OpenAPI et la copie du paquet (sha256 `412770f5…`, balance-service `MNV-327`). **→ D** : un
  banc de D qui comparerait une obligation relue du registre Mongo champ par champ y verrait `reportsDeclares: null`.
- **ANNONCÉ (2026-11-26, STORY-327, avant le code)** — branche `MNV-327` de `prospera-fiscal-service`. **Aucune
  migration** (un champ facultatif `montantDeclare.reports` dans un champ `Mixed`, absent ⇒ `null`). Ni `app.module.ts`, ni
  `package.json`, ni `read-models/`, ni manifeste `declarations`. Touchés parmi les communs : **le contrat OpenAPI** (un champ
  du corps de `…/montant-declare`, deux champs de réponse, trois codes de contrôle, trois codes d'anomalie : « ⚠ Contrats ») et
  **la copie du paquet fiscal** `test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, recopiée à l'octet (LF) de
  l'artefact de `balance-service` (bloc neuf `continuite`, `coherence.tolerances.DSF`). Tout le reste dans les dossiers de C
  (`domain/obligations`, `application/obligations`, `modules/obligations`, `adapters/mongo` des obligations, `adapters/http` du
  moteur, `ports/`, `test/utils`, e2e et conformité des obligations). Rien dans les dossiers de D. **→ D** : rien à faire pour
  un rebase ; **à savoir** : (1) les clés du paquet que lit D ne changent pas (`cnss.*`, `irpp.*`) ; une spec de D qui
  compterait les blocs du paquet se lirait avec un bloc de plus ; (2) le contenu scellé d'une version (325, que 330 estampille)
  gagne `declare.reports` **seulement si des reports sont déclarés** : `empreinteDuContenu` d'un contenu sans reports ne change
  pas d'un octet ; (3) `gardeDuScellement` lit en plus les reports ; (4) le dépôt (`POST …/transition` vers `DEPOSEE`) relance
  la continuité de la période suivante, sans changer sa réponse.
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#75, `dev` `7e2bff8`, sur `origin/dev` `060c85c`)** — conforme à l'annonce :
  seul le contrat OpenAPI parmi les communs ; aucun fichier de D touché. **→ D** : rien à faire pour un rebase ; toute la suite
  (unitaires, e2e, conformité) est verte en Node 24 ; un banc qui nettoie `validations_client` ou `versions_declaration` par le
  modèle (`deleteMany`) échoue désormais : nettoyer par `modele.collection`.
  **ANNONCÉ (2026-11-26, STORY-325, avant le code)** — branche `MNV-325` de `prospera-fiscal-service`. **Aucune
  migration** (une collection neuve, `versions_declaration`, index unique posé par Mongoose au démarrage ; un champ
  facultatif `versionCourante` sur `obligations`, absent ⇒ la version 1 en cours). Ni `app.module.ts`, ni `package.json`,
  ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touché : **le contrat OpenAPI** (trois routes
  neuves, un champ, la précision de la clôture : « ⚠ Contrats »). Tout le reste dans les dossiers de C
  (`domain/obligations`, `application/obligations`, `modules/obligations`, `adapters/mongo` des obligations, des versions
  et des pièces du client, `ports/`, `test/utils`, e2e et conformité des obligations) et une garde neuve à la racine de
  `src/` (`garde-versions-immuables.spec.ts`, AC-2). Rien dans les dossiers de D. **→ D** : rien à faire pour un rebase ;
  **à savoir** : (1) `ObligationsModule` exporte en plus `RegistreVersionsDeclaration` (lecture des versions, pour 330) ;
  (2) `RegistreObligations.enregistrer` **ne récrit plus une obligation `CLOTUREE`** (elle est comptée `inchangees`) —
  vaut pour la dérivation sociale de 349, sans changer une ligne de D ; (3) les obligations sociales suivent les mêmes
  règles (scellées au dépôt, rectifiables, closes) ; (4) le retour `DEPOSEE → A_DEPOSER` du rejet reste à 334 (D-325-9) ;
  (5) une voie de D qui passerait une obligation à `DEPOSEE` passe toujours par `CycleObligationsService.transitionner`
  (D-324-7) : c'est là que la version se scelle.
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#74, `dev` `060c85c`, rebasée sur `origin/dev` `136efdf` de D)** — conforme à
  l'annonce : seul le contrat OpenAPI parmi les communs ; aucun fichier de D touché. **→ D** : rien à faire pour un rebase ;
  toute la suite (unitaires, e2e, conformité) est verte en Node 24 avec 349 ; les obligations sociales de 349 passent la même
  porte de « Déposée » (le dossier exige l'accord du client par défaut).
  **ANNONCÉ (2026-11-26, STORY-324, avant le code)** — branche `MNV-324` de `prospera-fiscal-service`. **Aucune
  migration** (deux collections neuves, `validations_client` et `exigences_validation_client`, index posés par Mongoose
  au démarrage ; un champ facultatif `validationClient` sur `obligations`, absent ⇒ `null`). Ni `app.module.ts`, ni
  `package.json`, ni `read-models/` (la réplique des dossiers est **lue** pour la portée, comme en 319), ni copie du
  paquet, ni manifeste `declarations`. Touché : **le contrat OpenAPI** (quatre routes neuves, un champ : « ⚠ Contrats »).
  Tout le reste dans les dossiers de C (`domain/obligations`, `application/obligations`, `modules/obligations`,
  `adapters/mongo` des obligations et des validations, `ports/`, `test/utils`, e2e et conformité des obligations) et une
  garde neuve à la racine de `src/` (`garde-acces-client.spec.ts`, AC-3 : liste fermée des routes `@Public()`, celles de
  D comprises — coffre du client, sans y toucher). Rien dans les dossiers de D. **→ D** : rien à faire pour un rebase ;
  **à savoir pour 333** : `A_DEPOSER → DEPOSEE` refuse désormais sans l'accord du client
  (`VALIDATION_CLIENT_REQUISE`, `VALIDATION_CLIENT_PERIMEE`) ; une voie de D qui passerait une obligation à `DEPOSEE`
  passe par `CycleObligationsService.transitionner` (D-324-7).
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#72, `dev` `493a817`, sur `origin/dev` `0cc79a7`)** — conforme à l'annonce
  (contrat OpenAPI, `lecture-amont.ts` au 409 facultatif ; aucune migration). **→ D** : rien à faire pour un rebase ; toute
  la suite (unitaires, e2e, conformité) est verte en Node 24 ; la spec chronométrée `libelle-imprime.spec.ts` (dossier de D)
  peut rougir sous la charge d'une suite entière et passe seule.
  **ANNONCÉ (2026-11-26, STORY-321, avant le code)** — branche `MNV-321` de `prospera-fiscal-service`. **Aucune
  migration** (un champ neuf facultatif `calculMoteur` sur `obligations`, absent ⇒ `null` ; `montantAttendu` existe déjà, à
  `null` partout : la dérivation cesse de le remettre à `null`, il passe de `$set` à `$setOnInsert`). Ni `app.module.ts`,
  ni `package.json`, ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touchés : **le contrat OpenAPI**
  (une route neuve, deux champs : « ⚠ Contrats ») ; **`src/adapters/http/lecture-amont.ts`** (transverse) gagne un
  traitement **facultatif** du `409` (seul l'adaptateur du moteur le demande : tout autre appelant, dont ceux de D, garde
  son comportement à l'octet). Tout le reste dans les dossiers de C (`domain/obligations`, `application/obligations`,
  `modules/obligations`, `adapters/mongo` et `adapters/http` du moteur, `ports`, `test/utils`, e2e et conformité des
  obligations) et une garde neuve à la racine de `src/` (`garde-calcul-delegue.spec.ts`, AC-2). Rien dans les dossiers de
  D. **→ D** : rien à faire pour un rebase ; `domain/familles` (que lit le calcul social) ne change pas.
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#71, `dev` `0cc79a7`, sur `origin/dev` `cefbe20`)** — conforme à l'annonce :
  seul le contrat OpenAPI est touché parmi les communs. **→ D** : rien à faire pour un rebase ; toute la suite (unitaires, e2e,
  conformité) est verte en Node 24.
  **ANNONCÉ (2026-11-26, STORY-319, avant le code)** — branche `MNV-319` de `prospera-fiscal-service`. **Aucune
  migration**, aucune collection neuve, aucun index neuf ; ni `app.module.ts`, ni `package.json`, ni `read-models/`
  (`identity_memberships` y est **lu** par un adaptateur du dossier `obligations`, le schéma ne change pas), ni copie du
  paquet, ni manifeste `declarations`. Touché : **le contrat OpenAPI** (trois routes neuves, « ⚠ Contrats »). Tout le reste
  dans les dossiers de C (`domain/obligations`, `application/obligations`, `modules/obligations`, `adapters/mongo`,
  `ports`, `test/utils`, `test/obligations.e2e-spec.ts`, une spec de conformité neuve). Rien dans les dossiers de D.
  **→ D** : rien à faire pour un rebase ; la clé de l'alerte gagne le responsable (D-319-9), le fait garde sa forme.
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#70, `dev` `cefbe20`, sur `origin/dev` `8f6b1ba`)** — conforme à l'annonce ;
  un `setImmediate` (intercepteur de journalisation, transverse) entre aussi dans la liste fermée de la garde, sans changer de
  code. **→ D** : `fiscal.declaration.deposee` part désormais par le relais BullMQ (prouvé `SENT` sur la pile à deux
  répliques) ; **sans Redis, l'outbox attend** (les événements restent `PENDING`). Un test de D qui démarrerait le relais n'existe
  pas ; toute la suite (unitaires, e2e, conformité) est verte en Node 24.
  **ANNONCÉ (2026-11-26, STORY-318, avant le code)** — branche `MNV-318` de `prospera-fiscal-service`. **Aucune
  migration** (deux collections neuves, `alertes_echeance` et `parametres_alertes`, index posés par Mongoose au
  démarrage). Touchés (fiche `stories/STORY-318.md`, « Persistance et fichiers communs ») :
  - **`package.json` / `package-lock.json`** : `bullmq` ~6.7 et `@nestjs/bullmq` 11 (les versions de `sinistres` et du
    catalogue) ;
  - **`app.module.ts`** : la file partagée (`BullModule.forRootAsync` sur le Redis du service) ;
  - **`src/kafka/outbox/`** (transverse, donc commun : **D y publie `fiscal.declaration.deposee`**) : le relais perd son
    `setInterval` (AC-5, AD-18) et tourne sur BullMQ, planificateur `relais-outbox` toutes les `OUTBOX_RELAY_INTERVAL_MS`,
    **concurrence globale de 1** (deux répliques ne relaient plus ensemble). Le tour (`dispatchBatch`, ordre par
    partition, `FAILED` après 5 échecs non rejouables) ne change pas ; **sans Redis, l'outbox ne se relaie pas** (les
    événements restent `PENDING`, jamais perdus ; la santé dit déjà Redis tombé) ;
  - **le contrat OpenAPI** : trois routes neuves et deux champs du calendrier (« ⚠ Contrats ») ;
  - **`src/config/`** et `.env.example` : `ALERTES_ECHEANCE_CRON` (`0 5 * * *`), `ALERTES_HORIZON_JOURS_DEFAUT` (7) ;
  - la garde `src/garde-evaluation-dynamique.spec.ts` n'est pas touchée : une **garde neuve** (racine de `src/`) interdit
    `setInterval` partout et tient en liste fermée les trois `setTimeout` qui bornent une attente (dont
    `kafka/supervision-consommateur.util.ts` et `health/indicators/kafka.health.ts`, transverses).
  Rien dans les dossiers de D. **→ D** : rien à faire pour un rebase ; un e2e ou un test de D qui démarrerait le relais
  par `onModuleInit` n'existe pas (vérifié : seul `outbox-relay.service.spec.ts` appelle `tick`, inchangé).
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#69, `dev` `98ab317` et `8f6b1ba`, sur `origin/dev` `d41dbe6`)** —
  conforme à l'annonce, avec **un fichier de D de plus** : `test/remuneration-import.e2e-spec.ts` (l'e2e du calcul attendait
  `NON_DECLAREE` pour les cotisations ; il attend maintenant `DECLAREE` au 15 du mois suivant ; vu rouge par l'e2e Node 24,
  corrigé dans `8f6b1ba`). Copie du paquet : sha256 `d0558c54…2465`, celle de l'artefact de balance-service `dev` `44be0c1`.
  **ANNONCÉ (2026-11-26, STORY-317, avant le code)** — branche `MNV-317` de `prospera-fiscal-service`. **Aucune migration**
  (deux champs facultatifs sur `obligations`, `echeanceLegale` et `report` ; une obligation antérieure se lit sans eux),
  ni `app.module.ts`, ni `package.json`, ni `read-models/`, ni manifeste `declarations`. Touchés :
  - **le contrat OpenAPI** : deux routes neuves et des champs ajoutés (« ⚠ Contrats ») ;
  - **la copie du paquet fiscal** `test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, recopiée à l'octet (LF) de
    l'artefact de `balance-service` : **`cnss.collecte`** y entre (demande de D, STORY-348) ;
  - **deux specs de D** (dossier `remuneration`), parce que le vrai paquet déclare désormais la collecte :
    `src/domain/remuneration/calcul-social.spec.ts` et `src/application/remuneration/calcul-remuneration.service.spec.ts`
    (les cotisations passent de `NON_DECLAREE` à `DECLAREE`, au 15 du mois suivant, **sans changer une ligne de code de
    D**) ;
  - tout le reste dans les dossiers de C (`domain/obligations`, `application/obligations`, `modules/obligations`,
    `adapters/mongo` des obligations, `test/utils/registre-obligations-memoire.ts`).
  **→ D** : rien à faire pour un rebase ; rien de ce que D lit ne change de nom (`irpp.traitementsSalaires`,
  `cnss.affiliation.<TYPE>`, `cnss.amu.collecte`, `calculerIrppTraitementsSalaires`, `decimal-exact`).
- **FUSIONNÉ (2026-11-25, prospera-fiscal-service#66, `dev` `fd34834`, rebasée sur `origin/dev` `4a1d938` avant la
  fusion), conforme à l'annonce ; ANNONCÉ (2026-11-25, STORY-564, avant le code, #921)** — branche `MNV-564` de
  `prospera-fiscal-service`. **Aucune
  migration**, ni `app.module.ts`, ni `package.json`, ni `read-models/`, ni manifeste `declarations`, ni contrat OpenAPI.
  Touché : **la copie du paquet fiscal** `test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`, recopiée à l'octet
  (LF) de l'artefact de `balance-service` (empreinte au « ⚠ Contrats » ci-dessous). Tout le reste est dans les dossiers
  de C : `src/domain/familles/` (le calcul de l'IRPP des traitements et salaires) et deux commentaires qui citaient
  « STORY-564 » comme manque (`domain/obligations/catalogue.ts`, `application/obligations/deriver-obligations.service.ts`).
  **→ D** : rien à faire pour un rebase ; les specs de `remuneration` qui lisent la copie du paquet y trouvent les mêmes
  clés, plus celles de l'IRPP et de la CNSS (voir « ⚠ Contrats »).

## ⚠ Contrats

- **2026-12-01 (STORY-1168), PUBLIÉ** (bilan #197, `dev` `cdb0f08`, `a64223b`) — conforme à l'annonce : sha256
  `83413c4a77bfd3928ffb5956c0882772ca279496889ef8401a37f932820d4e50` confirmé ; dix-sept paquets au catalogue ; aucune
  route, aucun champ, aucun événement. **B** (`moneyvibes-apps-f3`) et **D** prévenus avec le SHA. Annonce :
- **2026-12-01 (STORY-1168), ANNONCÉ avant le code** — **`zone-franche-togo@1.1`, un référentiel packagé de plus**
  (`prospera-bilan-service`, dossier de C : les paquets de la zone franche). Fiche : `stories/STORY-1168.md`
  (D-1168-1 → 5). **Aucune route, aucun champ, aucun code de refus, aucun événement, aucune migration ne change.**
  - **Le paquet** : la présentation de `syscohada-revise@2.4` (cascade corrigée en `@2.2` : `AD`/`AI`/`AQ` en
    sous-totaux ; 185/188 de `@2.3` ; plan officiel complet et 404/413/415 de `@2.4`) et le paquet fiscal dérogatoire de
    `@1.0`, inchangé ; sha256 annoncé `83413c4a77bfd3928ffb5956c0882772ca279496889ef8401a37f932820d4e50` (confirmé à la
    publication). Une entité en zone franche obtient enfin une liasse `valide: true` (constat de 1118).
  - **`zone-franche-togo@1.0` reste servi à l'octet** (`58e5bc99…`) ; aucun autre artefact ne bouge. `GET
    /api/v1/referentiels` publie **dix-sept** paquets. Rien ne bascule seul : une organisation reçoit `@1.1` par son
    octroi (entitlement), jamais « la dernière version ».
  - **Pas de recopie dans `balance-service`** (la zone franche n'y est pas packagée, comme `@1.0`).
  - **→ D** (`dossier-service`, prêté à D) : le miroir des paquets ; **→ B** (catalogue) : la transcription des couples
    packagés et le dépôt de la version (« Demandes aux autres groupes »).

- **2026-12-01 (STORY-1167), PUBLIÉ** (fiscal #100, `dev` `9ab5245`) — conforme à l'annonce, sans écart de contrat.
  Précisions : le fait est écrit à l'outbox sous la session de la transition **avant** ses actes (une panne du journal
  l'efface aussi) ; un registre sans outbox qui reçoit un fait refuse la transition dans la transaction ;
  `gedPieceId` part en minuscules. **D prévenu** (SendMessage, forme exacte ; rien à étendre dans `ged.fiscal`).
  Annonce :
- **2026-12-01 (STORY-1167), ANNONCÉ avant le code** — **la validation du client devient une pièce de la GED**
  (`prospera-fiscal-service`, dossier `obligations` ; Kafka produit). Fiche : `stories/STORY-1167.md` (D-1167-1 → 8).
  **Aucun contrat existant ne change** : aucune route, aucun champ, aucun code de refus, aucun schéma (l'octet
  `51838a86…3493` de `fiscal.depot.piece-archivee` v1 reste celui de la GED), aucune collection ni migration, aucun droit.
  - **Une nature de plus émise : `VALIDATION_CLIENT`**, avec `pieceGed { pieceId: gedPieceId, version: gedVersion,
    sha256: l'empreinte de la pièce sans préfixe }`, sans `piece`. **Au dépôt** (`A_DEPOSER → DEPOSEE`, `POST
    /api/v1/obligations/{id}/transition`), dans la transaction de l'état et de la version scellée, pas à la consignation
    (D-1167-1) : un fait par obligation déposée dont la pièce courante désigne une pièce de la GED (`^[0-9a-f]{24}$`) et
    valide le déclaré déposé ; `numero` = la version scellée, `depotId` = son dépôt engagé, `date` = `recueLe` (le jour de
    l'accord), `occurredAt` = l'instant du dépôt. Rien ne part sans pièce, sur une pièce périmée, une référence libre, une
    mention, ou **sans dépôt engagé** pour la version (le schéma exige `depotId` : nommé au journal du service, D-1167-2).
  - **Précision** : quand le fait part, la pièce lue entre dans la comparaison-échange du dépôt même si le dossier
    n'exige pas l'accord (`TRANSITION_CONCURRENTE` si elle a bougé) ; les refus de 324 et 325 ne changent pas.
  - **Classes partagées** : `RegistreObligations.transitionner` gagne `faits` (facultatif) ; `MongoRegistreObligations`
    reçoit `OutboxService` en dernier paramètre facultatif ; `CycleObligationsService` reçoit `RegistreEngagementsDepot`
    (port de D, lu) ; `ObligationsModule` fournit **en lecture** l'adaptateur de D `MongoRegistreEngagementsDepot` et le
    modèle `DepotDeclarationEnBase` (**D annonce à C tout changement de leur constructeur**). `RegistreValidationsClient`
    et `MongoRegistreValidationsClient`, instanciés par `DepotsModule` : **inchangés**. Aucun fichier de `depots`.
  - **→ D** (`document-service`, groupe `ged.fiscal`) : **information, rien à étendre** — `rattacher` lit déjà
    `VALIDATION_CLIENT` ; elle arrive au dépôt (une par `(obligation, numero)`, la clé de la GED).

- **2026-12-01 (STORY-1166), PUBLIÉ** (notification #94, `dev` `ee1a931`) — conforme à l'annonce, une précision : la garde
  « aucun secret sur le bus » ne nomme plus `numero` seul (il trouvait `fondsNumero`), `numeroMobile` est nommé (D-1166-14).
  Annonce :
- **2026-12-01 (STORY-1166), ANNONCÉ avant le code** — **les alertes de l'archiviste arrivent au cabinet**
  (`prospera-notification-service`, prêté par D ; Kafka consommé). Fiche : `stories/STORY-1166.md` (D-1166-1 → 13).
  **Aucun contrat existant ne change** : les cinq faits `ged.*` de STORY-1123 sont lus tels que la GED les publie
  (`schemaVersion` 1 seulement) ; aucune route, aucun topic produit, aucun schéma de `contracts/`.
  - **Consommateur neuf** : groupe `notification-alertes-archives` (variable facultative `KAFKA_ALERTES_ARCHIVES_GROUP_ID`),
    un membre abonné à `ged.original.retour-en-retard`, `ged.conservation.echeance-proche`, `ged.quota.depasse`,
    `ged.integrite.ecart`, `ged.destruction.changed` ; supervisé (`/health`) ; un fait lu plus de 72 h après son
    `occurredAt` ne part pas.
  - **Onze modèles système neufs** (`in-app` et `email`, `fr` et `en`), dans `CLES_ADRESSEES_A_UN_MEMBRE` :
    `archives-original-en-retard`, `archives-echeance-conservation`, `archives-quota-depasse`, `archives-integrite-ecart`,
    `archives-integrite-journal-rompu`, `archives-destruction-proposee`, `-visee`, `-refusee`, `-accordee`, `-abandonnee`,
    `-executee` (variables dans la fiche ; ni lien, ni montant, ni identifiant interne).
  - **Destinataires** : ceux du fait encore membres actifs ; sinon les associés actifs (`TENANT_ADMIN`) ; jamais `par`
    d'une destruction. Clé d'idempotence `archives:<eventId>`, module appelant `notification-service`.
  - **Socle** : `ConsommateurReadModel.lire` reçoit le topic en troisième paramètre facultatif (ajout ; les sept
    consommateurs existants l'ignorent).
  - **→ D** (titulaire) : information ; la cloche montre ces messages sans changer de forme. **→ B** : la demande « → D
    (26/11, STORY-1123) » est servie par C dans le dépôt prêté (aucun changement de la GED demandé).

- **2026-12-01 (STORY-1165), PUBLIÉ** (notification #93, `dev` `45fb9e9`) — conforme à l'annonce, une précision : le
  module appelant inscrit sur les envois est **`notification-service`** (celui de la porte interne, STORY-651), pas
  `notification`. Annonce :
- **2026-12-01 (STORY-1165), ANNONCÉ avant le code** — **l'alerte d'échéance fiscale arrive au cabinet**
  (`prospera-notification-service`, prêté par D ; Kafka consommé). Fiche : `stories/STORY-1165.md` (D-1165-1 → 13).
  **Aucun contrat existant ne change** : `fiscal.obligation.alerte-echeance` v1 est lu tel que le fiscal le publie
  (`schemaVersion` 1 seulement) ; aucune route, aucun topic produit, aucun schéma de `contracts/`.
  - **Consommateur neuf** : groupe `notification-echeances-fiscales` (variable facultative
    `KAFKA_ECHEANCES_FISCALES_GROUP_ID`), supervisé (`/health`). Un fait lu plus de 72 h après son `occurredAt` ne part
    pas (D-1165-8).
  - **Deux modèles système neufs** (`in-app` et `email`, `fr` et `en`) : `echeance-fiscale-a-preparer` (`obligation`,
    `periode`, `dateEcheance`, `joursRestants`) et `echeance-fiscale-depassee` (`obligation`, `periode`, `dateEcheance`,
    `joursDeRetard`), dans `CLES_ADRESSEES_A_UN_MEMBRE` : seule la porte interne les fait partir (route d'un utilisateur :
    `422 CHEMIN_D_ENTREE_INADAPTE`).
  - **Destinataires** : le `responsable` s'il est membre actif, sinon les `TENANT_ADMIN` actifs (les associés) ; cloche et
    e-mail à chacun ; clé d'idempotence `echeance-fiscale:<eventId>`, module appelant `notification-service`.
  - **→ D** (titulaire) : information ; la cloche (`GET /api/v1/cloche`) montre ces messages sans rien changer à sa forme.

- **2026-11-27 (STORY-566), PUBLIÉ** (fiscal #99, `31dd81f` ; balance #180, `1bc539d`) — conforme à l'annonce (#1074), une
  précision : `MANDAT_ABSENT` et `QUESTIONNAIRE_ABSENT_DU_PAQUET` rendent **422** (nature `REGLE_METIER`), pas 409. Paquet :
  empreinte `8da471cc68cc5eff10175c80060ef275423b48b5eab8ac7316f1bcc7eba95970`. Manifeste `declarations` 1.1.0 : source
  `main` `3359e91`, copie du fiscal `src/vendor/manifestes/declarations.manifest.ts` (sha256 `5adf76d6…d56d`). **→ B** :
  recopie au catalogue (message envoyé).
- **2026-11-27 (STORY-566), ANNONCÉ avant le code** — **expliquer l'IRPP du dirigeant salarié et lui proposer des options
  chiffrées** (`prospera-fiscal-service`, REST ; le paquet fiscal Togo, `prospera-balance-service` ; le manifeste
  `declarations`). Fiche : `stories/STORY-566.md` (D-566-1 → 15).
  - **`POST /api/v1/redevables/{id}/irpp/{annee}/explication`** (200 ; rôles `TENANT_ADMIN`, `TENANT_USER`, accès fiscal,
    droit `fiscalite:declaration:preparer` ; AD-21) — corps `{ reponses: { <question>: boolean } (toutes, celles de 568),
    enfantsACharge?, deductionsSurJustificatif?: { <rubrique>: francs }, options?: { <levier>: francs } }` ⇒ `{ statut:
    DISPENSE | INDETERMINE | BLOQUEE | EXPLIQUEE, annee, redevable: { id, designation, qualite }, paquet: { code, version,
    checksum }, verdict (568), textesDuVerdict, manques: [{ motif, objet, article, manque }], decomposition: { revenuCategoriel,
    etapes: [{ libelle, article, millesime, operation, resultat, textes }], bareme: { tranches: [{ de, a, taux, fraction, part
    }], sommeDesParts, impot, ecart, arrondi }, revenuNetImposable, impot, retenues: { imputees: [{ periode, beneficiaireId,
    montant, article, base: { version, provenance, empreinte } }], total }, soldeAPayer, excedent, millesimes,
    lienAvecLEntreprise: [{ periode, base, brut, cotisationsRetraite, cotisationsSociales, retenue }], personnesACharge } |
    null, options: { statut: PROPOSEES, avertissement, source, applique: false, leviers: [{ code, libelle, deduction, livre,
    article, alinea, millesime, eligibilite, contrepartie, pieces, citation, statut: CHIFFREE | NON_ELIGIBLE, motif, raison?,
    simulation: { versement, deductionDemandee, deductionAdmise, actuelle, avecLOption, effet, effortNet } | null }] } |
    { statut: NON_DECLAREES | ILLISIBLES, raison } | null, textes: { corpus, cites: [{ cle, livre, article, page, texte }],
    absents } }`. **Rien n'est écrit ni appliqué.** Refus : `404 REDEVABLE_INTROUVABLE` (hors portée compris), `409
    MANDAT_ABSENT`, `409 QUESTIONNAIRE_ABSENT_DU_PAQUET`, `400 REPONSES_INCOMPLETES | QUESTION_INCONNUE | MONTANT_INVALIDE |
    DEDUCTION_INCONNUE`, `403`, ceux du paquet et de la rémunération.
  - **Paquet fiscal Togo 2026** : bloc **`irpp.leviers`** `{ source, revenu, avertissement, liste: [{ code, libelle,
    deduction, livre, article, alinea, millesime, eligibilite, contrepartie, pieces }] }` (Art. 26, 8° et 9°), garde **R16** ;
    aucune clé existante ne change ; nouvelle empreinte (au « PUBLIÉ »).
  - **Manifeste `declarations` 1.1.0** (`manifestes/declarations.manifest.ts`) : `droits` = `fiscalite:declaration:preparer`,
    `valider`, `deposer`, `regler` (les huit `declarations:*` sortent : jamais émis ni vérifiés) ; `publie` +
    `fiscal.obligation.alerte-echeance`, `fiscal.depot.piece-archivee` (Q-D-34) ; le texte du coffre (560). Copie à l'octet
    dans le fiscal (`src/vendor/manifestes/`). **→ B** : recopie au catalogue (D-979-47 : le préfixe des droits de
    `declarations` devient `fiscalite:`).
- **2026-11-27 (STORY-350), PUBLIÉ** (fiscal #98, `261217b` ; balance #179, `ab2ad72`) — conforme à l'annonce (#1069), avec
  quatre précisions : `anomalies[].issue` porte aussi **`SANS_OBLIGATION`** (`obligationId` et `periode` à `null`, rien
  n'est signalé) ; `message` accompagne `SANS_BALANCE` et `DEVISE_DIFFERENTE` ; le comptabilisé est ramené à l'unité par
  l'`exposant` de la devise de la balance ; l'explication de l'anomalie tient dans la borne de 500 caractères du registre
  (328). Refus : `502 BALANCE_AMONT_INVALIDE` si la balance relue n'est pas la balance désignée (id, version, empreinte,
  devise). Paquet : empreinte `72d2d6ed5e6d909bf15c9a406620830a06090f7000c8e470be1f004148e356af`.
- **2026-11-27 (STORY-350), ANNONCÉ avant le code** — **le rapprochement des charges sociales avec les comptes de
  personnel** (`prospera-fiscal-service`, REST ; et le paquet fiscal Togo, `prospera-balance-service`). Fiche :
  `stories/STORY-350.md` (D-350-1 → 12).
  - **`POST /api/v1/exercices/{exerciceId}/rapprochement-social`** (200 ; rôles `TENANT_ADMIN`, `TENANT_USER`, accès fiscal,
    droit `fiscalite:declaration:preparer`, comme 1101) ⇒ `{ exerciceId, dossierId, defini, message?, statut: RAPPROCHE |
    SANS_BALANCE | DEVISE_DIFFERENTE | NON_DEFINI, balance: { balanceId, version, checksum } | null, couples: [{ code,
    libelle, obligation, calcule, comptabilise, ecart, tolerance, statut: CONFORME | ECART | INCOMPLET, comptes: [{ compte,
    montant }], periodes, periodesSansBase, periodesIncompletes }], anomalies: [{ obligationId, periode, code, issue: POSEE |
    RETIREE | INCHANGEE }] }`. **Des totaux par compte de personnel, aucune ligne nominative** (AD-21). Le calculé : la somme
    des totaux du calcul social de D (348) sur les mois de l'exercice ; un mois sans base est nommé, jamais compté pour zéro ;
    un mois aux lignes bloquées rend le couple `INCOMPLET`. Le comptabilisé : les mouvements de l'exercice des comptes du
    couple dans la balance de référence au dernier jour de l'exercice (1117), lue avec ses lignes. Refus : `404
    EXERCICE_INTROUVABLE` (hors portée compris), `403`, ceux de la balance et du paquet.
  - **L'anomalie** `RAPPROCHEMENT_SOCIAL_ECART` (code **ajouté** au catalogue, `SIGNALEE`, **`AVERTISSEMENT`**, ne bloque
    aucune étape, levable en motivant), posée sur l'obligation `COTISATIONS_SOCIALES` ou `RETENUE_IRPP` de la **dernière
    période** de l'exercice ; elle nomme les deux valeurs, l'écart et la tolérance ; retirée quand tous les couples du code
    sont conformes. Elle se lit dans les anomalies de l'obligation (328), sans autre changement de leur contrat.
  - **Le paquet fiscal Togo 2026** (balance-service, source et artefact) : rubrique racine **`rapprochementSocial { _note,
    couples: [{ code, libelle, obligation, calcule: COTISATIONS_TOTALES | COTISATIONS_EMPLOYEUR | RETENUES_IRPP, comptes {
    prefixes, mouvement: CREDIT | DEBIT }, tolerance }], source }`**, garde **R15** ; trois couples (431 au crédit, 664 au
    débit, 447 au crédit ; tolérance de travail `{ absolue: 1000 }`, à confirmer). **← D (562, D-562-3)** : le sous-schéma
    `suivi` sous `automatisation.connecteurs[]` (forme de `stories/STORY-562.md`, `attend` requis sur chaque étape), sans
    instance. Nouvelle empreinte ⇒ **B** (recopie permanente) et **D** prévenus par message.
- **2026-11-27 (← A, FE-158), PUBLIÉ** (prospera-comptabilite-service #22, `69ea8ab`) — conforme à l'annonce (#1063), sans
  écart de contrat. Précisions : `GET /moi/droits` refuse un jeton sans organisation (`403 DROIT_INSUFFISANT`, défense en
  profondeur : la garde de l'état publié le refuse avant) ; `exercice-ouvert` refuse un identifiant de dossier malformé (`400
  IDENTIFIANT_MALFORME`) et rend `401` sans jeton. **→ A** : types à régénérer depuis l'OpenAPI vivant (`ExerciceOuvertDto`,
  `TenueProposeeDto`, `RefusNommeDto`, `DroitsDuMembreDto`).
- **2026-11-27 (← A, FE-158), ANNONCÉ avant le code** — **l'ouverture d'un exercice lue pour l'écran de A**
  (`prospera-comptabilite-service`, REST ; PR à part en tête de STORY-350, décision de la session de groupe). Pas de fiche
  STORY (aucun identifiant neuf au lot 7) : la demande de A (`frontend-stories/FE-158.md`, « À écrire à C ») et ce journal
  font foi ; décisions D-FE158-1 → 6 ci-dessous. Consommateur : la carte « Tenue de l'exercice » (A, FE-158) et l'onglet
  Factures (FE-149). Aucun événement, aucune écriture, aucune migration, aucun module ni dépendance neufs ; aucune route ni
  aucun champ existant ne change ; le manifeste ne bouge pas (aucun droit neuf).
  - **(3) et (1) servis (D-FE158-1, 2)** — **`GET /api/v1/dossiers/{dossierId}/exercice-ouvert`** (lecture, tout membre dont
    la portée couvre le dossier) ⇒ `200 { dossierId, exercice: { exerciceId, libelle, debut, fin, statut } | null, tenue:
    TenueDExercice | null, tenueProposee: { tenue: CAHIERS | JOURNAL | null, regle: 'SMT_AUX_CAHIERS_SINON_JOURNAL',
    referentiel?, refus? { code, message } } | null }`. L'exercice est celui que `dossier-service` tient OUVERT (Q8 : un au
    plus), lu par ses axes (`GET /dossiers/{id}/axes` sans `exerciceId`, jeton du membre) ; aucun ⇒ `exercice`, `tenue` et
    `tenueProposee` à `null`. `tenue` est la vue de `GET …/exercices/{id}/tenue`, `null` tant qu'aucune tenue n'est choisie.
    **La tenue proposée** est la règle de la maquette validée le 25/11 (FE-158, question 1, choix par défaut retenu) : SMT ⇒
    `CAHIERS`, SN, SFD-BCEAO et CIMA ⇒ `JOURNAL` ; elle ne lit pas l'exercice précédent (D-M158-6). Jamais devinée : sans
    système décidé (`REFERENTIEL_NON_DECIDE`) ou sur une famille inconnue (`REFERENTIEL_INCONNU`), `tenue: null` et le
    `refus` nommé, avec son message — l'ouverture refuserait de même. **Ce n'est pas une proposition du registre de l'IA**
    (AD-5 : ni `propositionId` ni capacité) : rien ne change à la provenance consignée (« choisi par l'utilisateur »),
    `proposition` reste à ne pas envoyer (D-M158-4). Refus : ceux de `GET …/tenues` (400, 403, 404 `DOSSIER_INTROUVABLE`,
    503 `DOSSIER_SERVICE_INDISPONIBLE`, réponse des axes hors contrat comprise).
  - **(2) servi (D-FE158-3)** — **`GET /api/v1/moi/droits`** (lecture, tout membre) ⇒ `200 { organisationId, droits: [...] }` :
    les droits du **manifeste `comptabilite`** que le membre détient dans l'organisation de son jeton, lus comme la garde les
    lit (`GET /moi/droits` d'auth-service, `droits ∪ droitsHorsJeton`, même cache), dans l'ordre du manifeste. L'écran grise
    « Tenir au journal » si `comptabilite:exercice:ouvrir` manque. Le serveur reste juge : la garde revérifie à chaque geste.
    Refus : 403 des gardes ; 503 `DROITS_INDISPONIBLES` (l'écran garde alors le bouton ouvert, comme aujourd'hui).
  - **(5) servi par une sonde, la liste inchangée (D-FE158-4)** — `GET …/exercices/{exerciceId}/factures/lots` garde son
    contrat (200 et la liste, vide avant l'ouverture) : motif **`LISTE_SANS_REFUS_D_ETAT`** — une liste ne refuse pas sur
    l'état de l'exercice, et faire d'un 200 un 404 casserait les lecteurs actuels de la route. L'onglet Factures sait avant le
    dépôt par **`GET …/exercices/{exerciceId}/tenue`** (404 `EXERCICE_NON_OUVERT` depuis STORY-959 ; `tenue: CAHIERS` ⇒ « ce
    client tient ses cahiers ») ou par la route neuve (`tenue: null`).
  - **(4) déjà servi (D-FE158-5)** — chaque refus du service porte, depuis STORY-958, `{ statusCode, error, code, message,
    details? }` avec une phrase en français (dont `REFERENTIEL_NON_DECIDE`, `REFERENTIEL_INCONNU`, `EMAIL_NOT_VERIFIED`,
    `COMPTABILITE_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`, `KYC_NOT_APPROVED`, `DROIT_INSUFFISANT`). Aucun texte ne change : l'écran
    tient ses phrases dans `fr.json` (AC-7 de FE-158) et peut afficher `message` en dernier recours.
  - **D-FE158-6** : la route lit les axes par un port à part (`SourceDeLExerciceOuvert`), que l'adaptateur HTTP de
    `dossier-service` implante aussi (patron du piège de 329) : `SourceDuDossier` ne change pas.

- **2026-11-27 (← A, FE-097), PUBLIÉ** (balance-service #178, `8884bf3`) — conforme à l'annonce (#1054), sans écart de
  contrat. Précisions : la borne d'une page est jugée sur « biens en service à la clôture × exercices du dossier commencés au
  plus tard à la clôture » (20 000) ; les propositions du registre se lisent sur les **20** dernières acquisitions du compte
  ; un compte de la table n'est proposé que si le plan le porte sous ce numéro exact avec un libellé « Amortissement… » en
  tête (le plan le déclare, rien n'est codé du numéro). **→ A** : types à régénérer depuis l'OpenAPI vivant
  (`SituationExerciceDto`, `PropositionsAcquisitionDto`, `PropositionCompteDto`, `DernierBienDuCompteDto`).
- **2026-11-27 (← A, FE-097), ANNONCÉ avant le code** — **le registre des immobilisations lu pour l'écran de A**
  (`prospera-balance-service`, REST ; PR à part, après STORY-344, décision de la session de groupe). Pas de fiche STORY
  (aucun identifiant neuf au lot 7) : la demande de A (`frontend-stories/FE-097.md`, « Écarts backend ») et ce journal font
  foi ; décisions D-FE097-1 → 6 ci-dessous. Consommateur : l'écran du registre (A, FE-097, puis FE-098). Aucun événement,
  aucune écriture, aucune migration, aucun module ni dépendance neufs ; aucun champ existant ne change ni ne disparaît ; le
  plan (527) et la publication des dotations (528) sont inchangés.
  - **(1) servi (D-FE097-1)** — `GET /api/v1/dossiers/{dossierId}/immobilisations` accepte, facultatifs, les paramètres
    d'exercice de la publication des dotations (`exercice` = année civile, ou `exerciceDebut` + `exerciceFin`) ; sans eux, la
    réponse est inchangée. Avec eux, chaque immobilisation de la page gagne **`situation`** `{ exercice { debut, fin },
    statut: DANS_L_EXERCICE | HORS_EXERCICE | ANNULEE | INCALCULABLE, motif?, motifPlan?, brut? { ouverture, entrees,
    sorties, cloture }, amortissements? { ouverture, dotations, sorties, cloture }, valeurNetteCloture? }` — les colonnes
    mêmes de la note 3 que publie 528 (`partDansLExercice`, une seule dérivation, sur les exercices réels du dossier) : le
    cumul est `amortissements.cloture`, la dotation de l'exercice `amortissements.dotations`, le net `valeurNetteCloture` =
    `brut.cloture − amortissements.cloture`. Un bien incalculable (réévalué, plan interrompu) ne fait pas tomber la page : il
    dit son motif. Refus : `400 EXERCICE_INDETERMINE` ; `409 EXERCICE_INCONNU_DU_DOSSIER` (des bornes libres ne sont pas un
    exercice du dossier) ; `409 PLAN_INCALCULABLE` (`EXERCICES_TROP_NOMBREUX`) ; `409 REGISTRE_TROP_VOLUMINEUX`
    (`LIGNES_DE_PLAN` : les plans de la page dépasseraient 20 000 lignes ; réduire `limite`). Lecture ouverte sur un
    exercice clos.
  - **(5) servi, dans la mesure de ce qui est sourcé (D-FE097-2, 3)** — **`GET
    /api/v1/dossiers/{dossierId}/immobilisations/propositions?compte=…&date=AAAA-MM-JJ`** (lecture) ⇒ `200 { compte, date,
    referentiel { code, version }, compteAmortissement: [Proposition], compteDotation: [Proposition], dernierBienDuCompte {
    immobilisationId, designation, dateAcquisition, dureeUtiliteMois, mode } | null }`, `Proposition { compte, libelle?,
    origine: REGISTRE | TABLE_DE_PASSAGE, immobilisationId?, poste? }`. Deux sources seulement : **le registre du dossier**
    (les contreparties que le cabinet a déclarées sur ses dernières acquisitions non annulées du même compte, les plus
    récentes d'abord) et, pour l'amortissement seul, **la table de passage du référentiel du dossier** (les comptes `28…` du
    poste du bilan qui porte le compte, choisi au plus long préfixe : 245100 → poste AN → 2845 au SYSCOHADA révisé 2.3).
    Chaque proposition est un compte de détail du plan du dossier à la date ; aucune n'est appliquée : l'acquisition exige
    toujours ses deux contreparties (D-528-1). **Aucun compte de dotation n'est proposé par le référentiel** : aucun ne déclare
    sur quel compte de charge un amortissement se dote (M3 de 528 ; la table range 681 et 691 au poste RL sans lien avec un
    poste du bilan) ; seul le registre en propose. Refus : `400` de forme ; `400 COMPTE_HORS_PLAN_DU_DOSSIER` ; les refus de
    paramétrage du référentiel.
  - **(4) servi en partie (D-FE097-4)** : `dernierBienDuCompte` porte la durée et le mode du dernier bien du même compte (ce
    que l'écran cherchait page par page). **Les durées usuelles par catégorie ne sont pas servies**, motif
    **`DUREES_USUELLES_NON_SOURCEES`** : le CGI (Art. 100) admet les amortissements « dans la limite généralement admise
    d'après les usages de chaque nature d'industrie, de commerce ou d'exploitation », sans table, et aucun référentiel du
    dépôt n'en porte. Contenu au PO (« Questions ») ; la maquette validée le 27/11 dit déjà « sans table d'usages pour
    l'instant ».
  - **(2) non servi (D-FE097-5)**, motif **`PERIMETRE_DU_REGISTRE`** : STORY-526 a borné le registre à ce qui s'amortit
    (« Hors périmètre » : les non amortissables, M9) ; y admettre un terrain change le plan (527), la publication des
    dotations et la note 3 (528, qui écrivent une balance) — une story, pas un ajout de contrat dans une PR à part. Question
    au PO (« Questions »).
  - **(3) non servi (D-FE097-6)**, motif **`UN_MOUVEMENT_PAR_REQUETE`** : le registre écrit un document par requête, sans
    transaction (D-526-3) ; une route en lot serait une transaction neuve ou la boucle de l'écran déplacée sur le serveur,
    avec le même refus partiel ligne par ligne. L'écran garde sa boucle (validée le 27/11).

- **2026-11-27 (STORY-344), PUBLIÉ** (fiscal #95, `535e190` ; balance-service #177, `a931877`) — conforme à l'annonce (#1044),
  sans écart de contrat. **→ A** : types à régénérer depuis l'OpenAPI vivant (`RisqueDePenalitesDto`,
  `RisqueDePenalitesQueryDto`) quand un écran montrera le risque — toujours sous l'étiquette « risque estimé », jamais à la
  place du montant à régler. **→ B** : nouvelle empreinte du paquet, `c29155550f66b25f90f806dbc24f23fda453dbd8e9f6ec69e2904fb800d0937c`
  (balance `a931877`, recopie permanente). **→ D** : `automatisation` déclarée au schéma (servie).
- **2026-11-27 (STORY-344), ANNONCÉ avant le code** — **l'estimation des pénalités et majorations, comme un risque**
  (`prospera-fiscal-service`, REST ; source du paquet fiscal Togo dans `balance-service`). Fiche : `stories/STORY-344.md`
  (D-344-1 → 12). Consommateurs : l'écran (A) ; la copie du paquet de `dossier-service` (B, recopie permanente). Aucun
  événement ; aucune écriture ; aucun champ existant ne change ni ne disparaît ; le montant à régler, l'ordre, les
  règlements, le calendrier et le cycle sont inchangés.
  - **`GET /api/v1/obligations/{id}/risque-de-penalites[?aLa=AAAA-MM-JJ]`** (rôles, accès fiscal, portée ; `404
    OBLIGATION_INTROUVABLE` ; `aLa` jamais passé, `400 DATE_D_ESTIMATION_INVALIDE`) ⇒ `200 { nature: RISQUE_ESTIME,
    avertissement, statut: RISQUE_ESTIME | AUCUN_RISQUE_ESTIME | NON_ESTIMABLE, motif, echeance { applicable, legale,
    reportee }, retards { declaration, paiement }, composantes[{ code, nature: RETARD_DE_PAIEMENT | RETARD_DE_DECLARATION,
    libelle, baseLegale, estimation { minimum, maximum }, assiette, portions[], paliers[], amende }], nonChiffres[],
    reserves[], estimation { minimum, maximum } | null, devise, chemins, paquet, corpus }`. Retard de paiement : LPF
    Art. 115 (10 % le premier mois, + 1 % par mois, mois commencé compté entier, minimum 1 000 F), sur le reste du montant
    à régler et sur chaque quittance réglée après la date limite de son canal ; retard de déclaration : LPF Art. 121, les
    **paliers 30 / 40 / 80 %**, tous montrés, aucun retenu (la gravité est un fait de l'Administration), ou l'amende de
    l'Art. 113, 5) sur un déclaré nul ; nommés sans chiffre : Art. 113, 1) (DSF, segment non lu), Art. 153 (retenue
    d'IRPP, sanction pénale). Le retard se lit sur l'échéance applicable (317, 318) et sur le premier dépôt (325, 343).
  - **Paquet fiscal Togo 2026** : bloc racine neuf **`penalites`** (`retardDePaiement`, `retardDeDeclaration` et ses
    `paliers`, `sansBaseTaxable`, `nonChiffrees`), garde **R14** ; **← D (561)** : la rubrique racine facultative
    **`automatisation`** déclarée au schéma, sans instance. Le moteur de balance-service ne lit pas ces blocs. Nouvelle
    empreinte au « Livré » (B prévenu pour la recopie).

- **2026-11-27 (STORY-343), PUBLIÉ** (fiscal #94, `57c7504`) — conforme à l'annonce (#1036), deux écarts : le motif
  d'annulation suit les bornes d'un motif de version (**10** à 500) ; la bascule sous `regler` est faite (« k » servie, auth
  #52). **→ A** : types à régénérer depuis l'OpenAPI vivant (`LignePortefeuilleDto`, `ReglementDeLaLigneDto`,
  `AnnulerReglementDto`, `annulation` et `annules` des règlements, `rapproche` de la provenance) quand l'écran du
  calendrier montrera « déposée » et « payée ». **→ D** : le montant à régler et l'ordre nets des seuls non-annulés.
- **2026-11-27 (STORY-343), ANNONCÉ avant le code** — **la distinction entre « déposée » et « payée »**
  (`prospera-fiscal-service`, REST). Fiche : `stories/STORY-343.md` (D-343-1 → 9). Consommateurs : l'écran du calendrier
  (A) ; 344 (le retard des règlements non annulés) ; 565 (D : l'ordre transporté) ; le dossier de contrôle (D, 336 :
  `annulation`). Aucun événement ; aucun champ existant ne disparaît ; le paquet ne change pas.
  - **`GET /api/v1/obligations/calendrier`** : chaque ligne gagne **`deposee`** (la version courante est scellée, 325 ;
    jamais lu du paiement), **`payee`** (l'acte humain : le cycle a atteint « Payée » ; jamais lu du dépôt ni du rapproché)
    et **`reglement { etat, miseEnEvidence, rapproche, nombre, reste, proposition, chemin }`** — `etat` : `NON_DEPOSEE`,
    `SANS_MONTANT`, `RIEN_A_REGLER`, `DEPOSEE_SANS_REGLEMENT`, `REGLEMENT_PARTIEL`, `RESTE_A_RELIRE`, `REGLEE_A_CONFIRMER`,
    `PAYEE` ; **mise en évidence** des déposées non payées que rien ne règle entièrement (AC-1) ; `proposition:
    PASSER_A_PAYEE` quand le rapproché couvre le dû (jamais une transition). `etatEcheance` et la vue de charge inchangés.
  - **`POST /api/v1/obligations/{id}/reglements/{reglementId}/annulation`** (rôles, accès fiscal, droit `regler`, portée) :
    `{ motif }` (3 à 500) ⇒ `201` le règlement avec `annulation { motif, annulePar, annuleLe }` ; `404 REGLEMENT_INTROUVABLE`,
    `409 REGLEMENT_DEJA_ANNULE`, `409 OBLIGATION_CLOTUREE`, `400` ; acte `OBLIGATION_REGLEMENT_ANNULE` au journal chaîné.
  - **Règlements (342)** : chacun gagne `annulation | null` ; `GET …/reglements` gagne `annules`, et `rapproche`, `reste`,
    `ecartPaye` ne comptent que les non-annulés ; la quittance d'un rapprochement annulé se rapproche de nouveau.
  - **⚠ Comportement de 340 et 341 qui change** : le montant à régler et l'ordre ne comptent que les règlements non annulés ;
    **un acompte rapproché compte pour la TPU** — chaque provenance gagne `rapproche { montant, nombre } | null`, l'acompte
    déduit le plus grand de son payé saisi et de son rapproché, manque neuf `ACOMPTE_PAYE_DIFFERENT_DU_RAPPROCHE` s'ils
    diffèrent.
  - **Droit** : si B sert « k » avant le push, `POST …/montant-paye` et les transitions vers « À payer » / « Payée » passent
    sous `fiscalite:declaration:regler` ; sinon elles restent sous `preparer` (dit au « Publié »).

- **2026-11-27 (STORY-342), PUBLIÉ** (fiscal #93, `6cd99ee` ; balance-service #176, `4f75f4e`) — conforme à l'annonce (#1031),
  sans écart de contrat ; l'organisme s'écrit « caisse de l’Office » (l'apostrophe du corpus). **→ A** : types à régénérer
  depuis l'OpenAPI vivant (`RapprocherReglementDto`, `ReglementRapprocheDto`, `ReglementsDeLObligationDto`, `rapproche` du
  montant à régler) quand un écran rapprochera. **→ B** : le droit `regler` à attribuer, la recopie du paquet
  (« Demandes »). **→ D** : `RapprochementReglementService` exporté ; l'ordre que 565 transporte est net du rapproché.
- **2026-11-27 (STORY-342), ANNONCÉ avant le code** — **le rapprochement du règlement, et le refus d'une imputation
  incohérente** (`prospera-fiscal-service`, REST ; source du paquet fiscal Togo dans `balance-service`). Fiche :
  `stories/STORY-342.md` (D-342-1 → 14). Consommateurs : 343 (« déposée » ≠ « payée ») ; 344 (le retard) ; 565 (D : l'ordre
  dit le reste) ; le dossier de contrôle (D, 336) ; l'écran (A) ; la copie du paquet de `dossier-service` (B). Aucun
  événement ; aucun champ existant ne disparaît ; aucune route de `balance-service` ne change.
  - **Droit neuf `fiscalite:declaration:regler`** (FR-F59), qu'aucun autre n'implique ; attribution chez auth-service (**→ B**,
    « Demandes » ; défaut : associé et collaborateur). Sans lui : `403 DROIT_FISCAL_REFUSE`, journalisé.
  - **`POST /api/v1/obligations/{id}/reglements`** (rôles, accès fiscal, `regler`, portée ; `404 OBLIGATION_INTROUVABLE`) :
    `{ reference, montant (> 0), regleLe (AAAA-MM-JJ, pas dans le futur), canal (code du paquet), imputation { taxe, periode,
    identifiantFiscal } }` ⇒ `201 { reglementId, obligationId, dossierId, rang, reference, montant, regleLe, canal { code,
    libelle, baseLegale, delaiSupplementaireJours }, declaration { numero, versionId }, rapprochement { du, dejaRapproche,
    reste, dateLimite, empreinteOrdre }, signalements[{ code: RESTE_A_REGLER | REGLE_APRES_LA_DATE_LIMITE | RESERVE_DU_CANAL,
    message, details }], quittance, paquet, rapprochePar, rapprocheLe }`. **Refusé, jamais corrigé** : `409
    IMPUTATION_INCOHERENTE` (`details.motifs[{ code: AUTRE_TAXE | AUTRE_PERIODE | AUTRE_REDEVABLE |
    MONTANT_SUPERIEUR_AU_RESTE, attendu, declare }]`, tous ensemble, rien d'écrit) ; `409 DECLARATION_NON_DEPOSEE`,
    `MONTANT_A_REGLER_INDISPONIBLE`, `MONTANT_A_REGLER_INCOMPLET`, `REDEVABLE_INTROUVABLE`, `IDENTIFIANT_FISCAL_ABSENT`,
    `OBLIGATION_CLOTUREE`, `OBLIGATION_DESACTIVEE`, `QUITTANCE_DEJA_RAPPROCHEE` (`details.obligationId`),
    `RAPPROCHEMENT_CONCURRENT` ; `400` (corps, `CANAL_INCONNU` avec `details.canaux`, `DATE_DE_REGLEMENT_INVALIDE`). Ni le
    payé du triplet ni le cycle ne changent ; acte `OBLIGATION_REGLEMENT_RAPPROCHE` au journal chaîné.
  - **`GET /api/v1/obligations/{id}/reglements`** ⇒ `200 { obligationId, du, rapproche, reste, paye, ecartPaye, motif, chemin,
    reglements[] }`.
  - **⚠ Comportement de 340 et 341 qui change** : `GET …/montant-a-regler` gagne `rapproche { montant, nombre, chemin } |
    null` ; `aRegler = max(0, dû − max(payé, rapproché))` ; payé et rapproché différents ⇒ manque
    `PAYE_DIFFERENT_DU_RAPPROCHE` (`complet: false`) ; l'ordre (`…/ordre-de-reglement`) suit : `montant.dejaRegle` = le plus
    grand des deux, `409 RIEN_A_REGLER` une fois rapproché en entier, `409 MONTANT_A_REGLER_INCOMPLET` sur l'écart.
  - **En processus** : `RapprochementReglementService` (exporté par `ReglementModule`) — `rapprocher`, `deLObligation`.
  - **Paquet fiscal Togo 2026** : **`reglement.canaux`** (`NUMERAIRE`, `CHEQUE` + réserve LPF Art. 461, `VIREMENT_POSTAL`,
    `MANDAT`, `BILLET_A_ORDRE`, `OBLIGATION_CAUTIONNEE` + réserve Art. 463, `TELEPAIEMENT` + délai de trois jours ; LPF
    Art. 460), **`reglement.quittance`** (Art. 462), **`TVA.versement`** et **`TPU.versement`** : « caisse de l'Office »
    (Art. 460) ; garde **R13** étendue. Le moteur de balance-service ne le lit pas. Nouvelle empreinte au « Livré ».

- **2026-11-27 (STORY-341), PUBLIÉ** (fiscal #91, `481a8f4` ; balance-service #175, `53e1595`) — conforme à l'annonce (#1025),
  sans écart. **→ A** : types à régénérer depuis l'OpenAPI vivant (`OrdreDeReglementDto`) quand un écran lira l'ordre. **→ D
  (565)** : `OrdreDeReglementService` exporté par `ReglementModule`. **→ B** : recopie du paquet (`6eebc02f`, « Demandes »).
- **2026-11-27 (STORY-341), ANNONCÉ avant le code** — **l'ordre de règlement produit, jamais exécuté**
  (`prospera-fiscal-service`, REST ; source du paquet fiscal Togo dans `balance-service`). Fiche : `stories/STORY-341.md`
  (D-341-1 → 12). Consommateurs : le dépôt automatisé (565, D : il transporte l'ordre au bon redevable) ; le rapprochement
  (342, C) ; l'écran (A) ; la copie du paquet de `dossier-service` (B). **Ajouts seuls** : une route de lecture, un champ et
  un sous-bloc du paquet ; aucun droit, aucun événement, aucune collection ; aucun champ existant ne change ; manifeste
  inchangé ; aucune route de `balance-service` ne change.
  - **`GET /api/v1/obligations/{id}/ordre-de-reglement`** (rôles `TENANT_ADMIN`, `TENANT_USER`, accès fiscal, portée de
    l'obligation ; `404 OBLIGATION_INTROUVABLE`) ⇒ `200 { nature: ORDRE_DE_REGLEMENT, execution: PAR_LE_REDEVABLE,
    avertissement, obligationId, dossierId, taxe, libelle, periode, produitLe, redevable { redevableId, nature, designation,
    identifiantFiscal }, montant { aRegler (> 0), devise, reference, origine, deduit, dejaRegle, chemin }, echeance {
    dateLimite, legale, reportee }, declaration { numero, nature, versionId, deposeeLe }, versement { organisme, baseLegale,
    aConfirmer }, regle, identifiantFiscalExige, mentions[{ code, libelle, valeur }], reserves[{ code, message }], paquet,
    corpus, empreinte }`. **Jamais un ordre faux** : `409` nommé, sans ordre — `DECLARATION_NON_DEPOSEE`,
    `MONTANT_A_REGLER_INDISPONIBLE` (`details.motif`), `MONTANT_A_REGLER_INCOMPLET` (`details.manques`), `RIEN_A_REGLER`
    (`details.excedents`), `IDENTIFIANT_FISCAL_ABSENT` (LPF Art. 7), `REDEVABLE_INTROUVABLE` ; `details.chemin` → le montant
    à régler. Réserves nommées (l'ordre reste produit) : `ORGANISME_A_CONFIRMER`, `VERSEMENT_NON_DECLARE_AU_PAQUET`,
    `ECHEANCE_NON_DATEE`, `DEVISE_NON_DECLAREE`. Aucun accès bancaire dans l'ordre ; `empreinte` = `sha256:` de la forme
    canonique sans `produitLe`.
  - **En processus (565, D)** : `OrdreDeReglementService.deLObligation(acteur, id)` (exporté par `ReglementModule`) ⇒
    `{ statut: PRODUIT, ordre } | { statut: NON_PRODUIT, motif, message, details }`.
  - **Aucune capacité d'exécution, sous aucune forme** (AC-2) : une garde structurelle sur tout `src/` et `package.json`
    (routes, dépendances, clients, sujets `paiement.*`, champs d'accès bancaire) — le témoin de 565 (AC-1).
  - **Paquet fiscal Togo 2026** : **`reglement.obligations.<CODE>.versement`** `{ organisme, livre, article, millesime } |
    { organisme: null, aConfirmer }` — `IS_ACOMPTE` et `TPU_ACOMPTE` « caisse du receveur des impôts » (LPF Art. 55, 57),
    `RSH` « caisse du receveur chargé du recouvrement » (LPF Art. 99), `RETENUE_IRPP` « caisse du service des impôts » (LPF
    Art. 27) ; `TVA` et `TPU` (le solde) : à confirmer (le texte ne nomme pas la caisse) ; **`reglement.ordre.identifiantFiscal`**
    (LPF Art. 7) ; garde **R13** étendue. Le moteur de balance-service ne le lit pas. Nouvelle empreinte au « Livré ».

- **2026-11-27 (STORY-340), PUBLIÉ** (fiscal #88, `efd0992` ; balance-service #174, `e68ae10`) — conforme à l'annonce
  (#1016), sans écart. **→ A** : types à régénérer depuis l'OpenAPI vivant (`MontantAReglerDto`) quand un écran lira le
  règlement. **→ D (565)** : `MontantAReglerService` est exporté par `ReglementModule`. **→ B** : recopie du paquet
  (`d620df8b`, « Demandes »).
- **2026-11-27 (STORY-340), ANNONCÉ avant le code** — **le montant à régler, net d'acomptes, de crédits et de retenues**
  (`prospera-fiscal-service`, REST ; source du paquet fiscal Togo dans `balance-service`). Fiche : `stories/STORY-340.md`
  (D-340-1 → 12). Consommateurs : l'ordre de règlement (341, C) ; le dépôt automatisé (565, D) ; l'écran (A) ; la copie du
  paquet de `dossier-service` (B). **Ajouts seuls** : une route de lecture, un bloc neuf du paquet ; aucun droit, aucun
  événement, aucune collection ; aucun champ existant ne change ; manifeste inchangé ; aucune route de `balance-service` ne
  change.
  - **`GET /api/v1/obligations/{id}/montant-a-regler`** (rôles `TENANT_ADMIN`, `TENANT_USER`, accès fiscal, portée de
    l'obligation ; `404 OBLIGATION_INTROUVABLE`) ⇒ `{ obligationId, dossierId, redevableId, taxe, periode, luLe, statut:
    DEPOSEE | AVANT_DEPOT | INDISPONIBLE, motif, message, complet, version { numero, nature, scellee, versionId }, reference
    { montant, origine: VERSION_SCELLEE | DECLARE | CALCULE, chemin } | null, regle, imputations[{ code, nature: ACOMPTE |
    CREDIT_IMPOT | RETENUE | REPORT_ANTERIEUR, libelle, mode: DEDUITE | DANS_LE_DECLARE, montant, motif, message,
    provenances[{ obligationId, taxe, periode, statut, paye, chemin }], report { champ, version } | null, baseLegale }],
    dejaRegle, aRegler (entier ≥ 0 | null), excedents[{ code, montant, traitement, libelle, baseLegale, motif }], manques[{
    code, message, obligationId, periode }], paquet, corpus }`. Jamais un dû négatif : l'excédent est rendu comme tel
    (`EXCEDENT_D_ACOMPTES`, `CREDIT_DE_TVA_A_REPORTER`, `TROP_VERSE`). Manques nommés : `PAQUET_NON_LISIBLE`,
    `IMPUTATIONS_NON_DECLAREES_AU_PAQUET`, `IMPUTATION_NON_LISIBLE`, `ACOMPTE_SANS_PAIEMENT_ENREGISTRE`.
  - **Paquet fiscal Togo 2026** : bloc neuf **`reglement.obligations.<CODE>`** `{ libelle, livre, article, millesime,
    imputations[{ code, nature, libelle, source { type: PAIEMENTS_D_OBLIGATIONS, obligation } | { type: REPORT_DECLARE,
    champ }, livre, article, millesime }], excedent { code, traitement, libelle, source?, livre, article, millesime } | null }`
    — `TPU` (acomptes `TPU_ACOMPTE`, excédent remboursé sous déduction, LPF Art. 57), `TVA` (crédit antérieur dans le
    déclaré, crédit à reporter, CGI Art. 204 ; LPF Art. 60), `IS_ACOMPTE` (LPF Art. 55), `TPU_ACOMPTE` (LPF Art. 57), `RSH`
    (LPF Art. 99), `RETENUE_IRPP` (LPF Art. 27) ; garde **R13**. Le moteur de balance-service ne le lit pas. Nouvelle
    empreinte au « Livré ».

- **2026-11-27 (STORY-338), PUBLIÉ** (comptabilite #21, `58803f5`) — conforme à l'annonce (#1007), avec deux précisions
  (fiche, D-338-13, D-338-14) : un 403 de la GED se dit **422 `PIECE_GED_NON_CONSULTABLE`** (`details.codeAmont`) ; la
  justification sans liaison rend **`periode: null`**. **→ B** : recopie du manifeste `comptabilite` 0.6.0 ; le fait
  `desinscrite` est sur Kafka. **→ D (337)** : la route de la justification est servie.
- **2026-11-27 (← D, D-334-8), PUBLIÉ** (fiscal #86, `ffd6f2a`) — conforme à l'annonce (#1011), sans écart.
- **2026-11-26 (← D, D-334-8, servie en tête de STORY-338), ANNONCÉ avant la fusion** — **« Déposée » revient à « À déposer »
  sur un rejet consigné** (`prospera-fiscal-service`, REST ; PR à part, branche `MNV-334-rejet-requis`). **Ajouts seuls** :
  `POST /api/v1/obligations/{id}/retour` admet `vers: A_DEPOSER` depuis `DEPOSEE`, et seulement depuis lui : sans rejet
  consigné pour la version courante (`PreuvesDeRejet` de D), **409 `REJET_REQUIS`** (`details.obligationId`, `numero`) ;
  avec lui, 200, la version n scellée intacte, `versionCourante` = `{ numero: n + 1, nature: RETRANSMISSION, versionId:
  null }` ; l'acte `OBLIGATION_RETOUR_ARRIERE` gagne `rejetId` et `versionRetransmise` ; le dépôt suivant scelle la n + 1.
  **`nature` gagne la valeur `RETRANSMISSION`** (versions scellées, `versionCourante`, historique, DTO de D qui lisent
  `NATURES_VERSION`). Les autres retours au-delà du dépôt restent `RETOUR_AU_DELA_DU_DEPOT`. Aucune migration, aucun
  fichier commun. **→ A (FE)** : une valeur d'énumération de plus. **→ D** : la retransmission que lit `RejetsDepotService`
  porte désormais `RETRANSMISSION`.
- **2026-11-26 (STORY-338), ANNONCÉ avant le code** — **la liaison entre l'écriture comptable et la pièce qui la justifie**
  (`prospera-comptabilite-service`, REST et Kafka). Fiche : `stories/STORY-338.md` (D-338-1 → 12). Consommateurs : le
  rapprochement des pièces (337, D, fiscal) ; la GED (B, `comptabilite.facture.desinscrite`, STORY-1124) ; l'écran de la
  comptabilité (A). **Ajouts seuls** : cinq routes, une collection (`liaisons_pieces`), un fait ; aucun champ existant ne
  change ; aucun droit neuf ; manifeste `comptabilite` **0.6.0** (source `manifestes/comptabilite.manifest.ts`, cette PR).
  - **`POST /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures/{ecritureId}/pieces`** (`comptabilite:ecriture:saisir`) :
    `{ source: DOSSIER, pieceId, lignes? }` ou `{ source: GED, gedPieceId, gedVersion, lignes? }` ⇒ 201 la liaison
    (brouillard ou validée, jamais réécrite ; acte `PIECE_RATTACHEE`) ; refus neufs `PIECE_DEJA_RATTACHEE` (409),
    `LIGNE_INCONNUE`, `PIECE_GED_NON_CONSERVEE` (422). **`POST …/pieces/{liaisonId}/retrait`** `{ motif }` ⇒ 200 (acte
    `PIECE_RETIREE`) ; `LIAISON_INTROUVABLE` (404), `LIAISON_DEJA_RETIREE` (409).
  - **`GET …/ecritures/{ecritureId}/pieces`** (l'écriture → ses pièces, la pièce de saisie en tête) et
    **`GET /api/v1/dossiers/{dossierId}/pieces/{pieceId}/ecritures?source=DOSSIER|GED`** (la pièce → ses écritures, tous
    exercices du dossier, les lignes justifiées).
  - **`GET …/exercices/{exerciceId}/pieces/justification?comptes=&du=&au=&devise=`** (pour 337) : validées seules, par préfixe
    de compte et période, `granularite: PIECE` avec `mouvements`, `documente`, `aNouveaux`, `nonDocumente` et les pièces et
    leurs montants ; un exercice qui n'est pas tenu au journal ici rend **200** `granularite: COMPTE_PERIODE` et sa `raison`
    (`EXERCICE_TENU_AUX_CAHIERS`, `EXERCICE_NON_TENU_ICI`) : le rapprochement retombe sur le compte × la période sans échouer.
    Refus neufs : `COMPTES_MALFORMES` (400).
  - **Kafka : `comptabilite.facture.desinscrite` v1** (← B, STORY-1124), à l'abandon d'un brouillard né d'une facture, dans sa
    transaction, par l'outbox ; schéma de B **à l'octet** (`prospera-ocr-service` `dev` `e51c4d5`, sha256 `86a50e6f…2ecf`),
    sujet neuf au registre en BACKWARD.
  - **→ B** : à la fusion, recopie du manifeste `comptabilite` 0.6.0 au catalogue ; la GED consomme déjà le fait (#38).
    **→ D (337)** : la lecture du rapprochement et ce qui doit faire retomber sur le compte × période (fiche, « Pour
    STORY-337 »).
- **2026-11-26 (STORY-339), PUBLIÉ** (fiscal #84, `c459960` ; balance-service #173, `61997fd`) — conforme à l'annonce (#1001),
  sans écart. **→ A (FE-081)** : types à régénérer (`BasesLegalesDto` sur `EtapeDetailDto`). **→ D (336)** : le dossier de
  contrôle peut citer ces bases ; **→ D** : le code `409 ACCUSE_REQUIS` annoncé par D (333) est servi par la porte du cycle
  (#83, `74b33ec`). **→ B** : la copie du paquet (ci-dessous). Annonce :
- **2026-11-26 (STORY-339), ANNONCÉ avant le code** — **la base légale citée mot pour mot sur chaque retraitement**
  (`prospera-fiscal-service`, REST ; source du paquet fiscal Togo dans `balance-service`). Fiche : `stories/STORY-339.md`
  (D-339-1 → 11). Consommateurs : l'écran du chemin (A, FE-081) ; le dossier de contrôle (336, D) ; la copie du paquet de
  `dossier-service` (B) ; le calcul social (D, l'organisme de la retenue). **Ajouts seuls** : aucune route, aucun droit,
  aucun événement ; aucun champ existant ne change ; manifeste inchangé ; aucune route de `balance-service` ne change.
  - **`GET /api/v1/obligations/{id}/chemin`** : l'étape `detail` gagne **`basesLegales`** `{ statut: RESTITUE | ARRETE |
    NON_ATTEINT, motif, message, paquet { code, version, checksum } | null, corpus { artefact, source, avertissement,
    empreinte, articles }, retraitements[{ grandeur, montant, libelle, justifie, motif, message, reference { livre,
    article, millesime } | null, aConfirmer, citation { livre, article, page, texte } | null }] }` — les retraitements
    appliqués (TVA : `tvaDeductible`, `tvaEcartee`, `creditAnterieurImpute` ; TPU : `tpuCalculee` ; acompte : `theorique` ;
    montant non nul), l'article du paquet de l'obligation, son texte **mot pour mot** depuis le corpus packagé (CGI + LPF
    OTR 2025, 1 185 articles). Non justifié, nommé : `BASE_LEGALE_ABSENTE_DU_PAQUET`, `BASE_LEGALE_A_CONFIRMER`,
    `BASE_LEGALE_MAL_FORMEE`, `ARTICLE_ABSENT_DU_CORPUS`, `MILLESIME_SANS_CORPUS`, `PAQUET_NON_LISIBLE`,
    `PAQUET_DU_MOTEUR_DIFFERENT` ; l'étape `ARRETE RETRAITEMENT_NON_JUSTIFIE` (ou `PAQUET_NON_LISIBLE`).
  - **Paquet fiscal Togo 2026** : bloc neuf **`basesLegales.retraitements.<RESSOURCE>.<grandeur>`** `{ libelle, livre,
    article, millesime } | { libelle, aConfirmer }` (CGI Art. 196, 197, 204, 133, 114 ; « CGI OTR 2025 (LF 2023) »), garde
    R12 ; **`irpp.retenueALaSource.reversement.organisme`** = « service des impôts » (LPF Art. 27) ; la source de
    `tva.declaration.reportCredit` cite l'Art. 204. Le moteur de balance-service ne lit aucun des trois. Nouvelle empreinte
    au « Livré ».

- **2026-11-26 (STORY-329), PUBLIÉ** (fiscal #80, `94baf9f`) — conforme à l'annonce (#988), sans écart de contrat (la lecture
  des textes passe par un port interne de plus, sans effet sur les routes). **→ A (FE-081)** : types à régénérer
  (`CheminDuMontantDto`, `HistoriqueDeLObligationDto`). **→ D (336)** : le dossier de contrôle peut lire ces deux routes.
  Annonce :
- **2026-11-26 (STORY-329), ANNONCÉ avant le code** — **le chemin d'un montant et l'historique complet**
  (`prospera-fiscal-service`, REST). Fiche : `stories/STORY-329.md` (D-329-1 → 13). Consommateurs : l'écran du dossier de dépôt
  (A, FE-081) ; le dossier de contrôle (336, D) ; la base légale (339, C). **Ajouts seuls** : deux routes de lecture ; aucun
  droit, aucun événement ; aucune réponse existante ne change ; manifeste inchangé ; `balance-service` inchangé (il sert déjà
  `…/fiscal/tva`, `…/tpu`, `…/acomptes` et `…/balance/{id}/lignes/{compte}/provenance`, lus avec le jeton de l'appelant).
  - **`GET /api/v1/obligations/{id}/chemin?version=`** (rôles `TENANT_ADMIN` / `TENANT_USER`, portée du dossier ; `version`
    1 → 999, absente : la courante ; `404 OBLIGATION_INTROUVABLE`, `404 VERSION_INTROUVABLE`) → `{ obligationId, dossierId,
    taxe, periode, version { numero, nature, scellee, versionId, empreinte, scelleeLe }, luLe, montant, calcul, detail,
    balance, journal, pieces }` ; chaque étape `{ statut: RESTITUE | ARRETE | NON_ATTEINT, motif, message, … }`. `detail` :
    `ressource`, `montantDuMoteur`, `concordance` (`CONCORDANT` | `DIVERGENT` | `NON_COMPARABLE`), `grandeurs[{ cle, montant,
    lignes? }]` (noms du moteur), `formule`, `paquet { pays, annee, checksum }` ; `balance` : `balanceId`, `version`, `etat`,
    `statutPreuve`, `checksum`, `exercice`, `balanceDuMoteur`, `comptes[{ grandeur, compte }]`, `postes[]` ; `journal` (TVA) :
    `lignes[{ transactionId, grandeur, compte, sens, date, libelle, montantDebit, montantCredit, niveauPreuve, pieceId,
    lotId }]`, `nombre`, `tronque`, `nonRetrouvees` ; `pieces` : `pieces[{ pieceId, lotId, transactions }]`,
    `lignesSansPiece`. Arrêts nommés : `DECLARE_ABSENT`, les codes du triplet, `CALCULE_SAISI_PAR_LE_CABINET`, les `MOTEUR_*`,
    `BASES_NON_CONSTATEES`, `JOURNAL_NON_RESTITUE_PAR_LE_MOTEUR`, `COMPTE_NON_PUBLIE`, `JOURNAL_HORS_DE_PROSPERA`,
    `JOURNAL_NON_LISIBLE`, `JOURNAL_INDISPONIBLE`, `JOURNAL_REPONSE_INVALIDE`.
  - **`GET /api/v1/obligations/{id}/historique`** (mêmes rôles et portée) → `{ obligationId, perimetre, verification {
    intacte, entrees, rupture }, entrees[{ seq, acte, libelle, qui { identifiant, nature: UTILISATEUR | SYSTEME, nom,
    appartenance: ACTIF | PARTI | INCONNUE, affichage }, survenuLe, enregistreLe, etatAvant, etatApres, motif { empreinte,
    texte, conserve }, reference, contenu, empreinte }] }`.
  - **Stockage** : collection neuve `textes_audit` (les motifs en clair, hors du journal ineffaçable, écrits dans la
    transaction de l'acte) ; aucune migration.

- **2026-11-26 (STORY-327), PUBLIÉ** (fiscal #77, `9db1653` ; balance-service #172, `effdc4a`) — conforme à
  l'amendement (#983). **→ A (FE-081)** : types à régénérer (`reportsDeclares`, `POST …/reports-declares`, les trois codes de
  contrôle et `periodePrecedente`, les trois anomalies). **→ B** : la copie du paquet (ci-dessous). Amendement :
- **2026-11-26 (STORY-327), AMENDÉ avant la fusion (écart à l'annonce ci-dessous, D-327-12)** — les reports **ne passent
  plus par `…/montant-declare`** (inchangé) : la DSF est déclarative, sans montant déclaré, ses déficits n'auraient eu aucune
  voie. **Route neuve `POST /api/v1/obligations/{id}/reports-declares`** (droit `preparer`) `{ reports: { creditAnterieur?,
  creditAReporter?, deficitAnterieur?, deficitImpute?, deficitAReporter? } }` (remplacent les précédents, `{}` efface ; de
  `EN_PREPARATION` à `A_DEPOSER`, sinon `409 REPORTS_NON_ENREGISTRABLES` ; `OBLIGATION_CLOTUREE` sur une close, route
  classée dans la liste fermée de 325 ; acte `OBLIGATION_REPORTS_DECLARES`) ; champ neuf **`ObligationResponseDto.reportsDeclares`**
  `{ valeurs, par, le } | null` (au lieu de `triplet.declare.reports`) ; la version scellée les porte dans **`contenu.reports`**
  (au lieu de `contenu.declare.reports`), toujours **seulement s'ils sont déclarés**. Le reste de l'annonce tient.
- **2026-11-26 (STORY-327), ANNONCÉ avant le code** — **la continuité d'une période à l'autre** (`prospera-fiscal-service`,
  REST ; source du paquet fiscal dans `balance-service`). Fiche : `stories/STORY-327.md` (D-327-1 → 11). Consommateurs :
  l'écran du contrôle et des anomalies (A, FE-081) ; la copie du paquet de `dossier-service` (B). **Ajouts seuls**, plus une
  précision de comportement. Aucune route neuve, aucun droit, aucun événement ; manifeste inchangé ; aucune route de
  `balance-service` ne change.
  - **Paquet fiscal Togo 2026** : bloc neuf **`continuite.reports[]`** `{ code, obligation, sortie, entree, tolerance, regle,
    source }` — `CREDIT_TVA` (`TVA`, `creditAReporter` → `creditAnterieur`, tolérance 0) et `DEFICIT` (`DSF`,
    `deficitAReporter` → `deficitAnterieur`, tolérance 0) ; **`coherence.tolerances.DSF`** `{ absolue: 1000 }` (l'imputation
    des déficits face au moteur). Schéma, artefact régénéré, empreinte au registre ; **→ B** : nouvelle empreinte à recopier
    dans `dossier-service` (message à la livraison).
  - **`POST /api/v1/obligations/{id}/montant-declare`** : champ facultatif **`reports`** `{ creditAnterieur?,
    creditAReporter?, deficitAnterieur?, deficitImpute?, deficitAReporter? }` (entiers ≥ 0) ; rendu dans
    **`triplet.declare.reports`** (`null` si aucun) ; scellé dans **`contenu.declare.reports`** de la version
    (`GET …/versions`) **seulement s'il est déclaré** (empreinte d'un contenu sans reports inchangée).
  - **`POST /api/v1/obligations/{id}/coherence`** : `controles[].code` gagne **`DSF_DEFICIT_IMPUTE`**,
    **`CONTINUITE_CREDIT_TVA`**, **`CONTINUITE_DEFICIT`** ; champ facultatif **`periodePrecedente`** `{ obligationId | null,
    periode, version | null }` ; motifs de `NON_EXECUTE` neufs : `PERIODE_PRECEDENTE_INDETERMINEE`,
    `PERIODE_PRECEDENTE_ABSENTE`, `PERIODE_PRECEDENTE_NON_DEPOSEE`, `REPORT_PRECEDENT_NON_DECLARE`. La continuité lit la
    **dernière version déposée** de la période précédente ; l'imputation des déficits lit `totalDeficitsImputes` de
    `GET …/fiscal/resultat-fiscal` (jeton de l'appelant).
  - **Anomalies** (catalogue, `SIGNALEE`, bloquantes au dépôt, levables) : **`CONTINUITE_CREDIT_TVA_ROMPUE`**,
    **`CONTINUITE_DEFICIT_ROMPUE`** (l'explication nomme les deux périodes ; `details.periodePrecedente`, `periode`,
    `obligationPrecedenteId`, `versionPrecedente`), **`DEFICIT_IMPUTATION_ECART`**.
  - **Comportement** : `POST /obligations/{id}/transition` vers `DEPOSEE` relance la continuité de la période suivante (si elle
    existe, active, non close), sans changer la réponse du dépôt ni son refus.

- **2026-11-26 (STORY-325), PUBLIÉ** (fiscal #75, `7e2bff8`) — **conforme à l'annonce** (#971), sans écart. **→ A (FE-081)** :
  types à régénérer (`versionCourante`, les trois routes, `OBLIGATION_CLOTUREE`). **→ D (330)** : prévenu. Annonce :
- **2026-11-26 (STORY-325), ANNONCÉ avant le code** — **les rectificatives versionnées, l'immuabilité et la clôture**
  (`prospera-fiscal-service`, REST). Fiche : `stories/STORY-325.md` (D-325-1 → 13). Consommateurs : l'écran du dossier de
  dépôt (A, FE-081) ; **STORY-330 de D** (le livrable sur une version : D-325-11) ; 334 et 336 (D) ; 329 et 340 (C).
  **Ajouts seuls**, plus deux précisions de comportement (le dépôt scelle ; la clôture refuse). Aucun droit neuf, aucun
  événement, manifeste inchangé.
  - **Comportement (le dépôt scelle)** : `POST /obligations/{id}/transition` `vers: DEPOSEE` écrit en plus, dans la même
    transaction, la **version** déposée (`versions_declaration`, jamais récrite) ; le déclaré lu entre dans la
    comparaison-échange (une saisie concurrente ⇒ `409 TRANSITION_CONCURRENTE`). Rien d'autre ne change pour l'appelant.
  - **Route neuve** : **`POST /api/v1/obligations/{id}/rectificatives`** (droit `fiscalite:declaration:preparer`) `{ motif
    (10 à 500) }`, à partir de `DEPOSEE` (`CLOTUREE` comprise) → `201 { versionPrecedente: VersionDeclarationDto,
    obligation: ObligationResponseDto }` : l'obligation repasse `EN_PREPARATION` sur la version n + 1 (`RECTIFICATIVE`),
    visa retiré, calculé défigé, pièce du client à `null` ; la version n ne bouge pas. Refus : `400`, `403
    DROIT_FISCAL_REFUSE`, `404 OBLIGATION_INTROUVABLE`, `409 OBLIGATION_DESACTIVEE` / `OBLIGATION_BLOQUEE` /
    **`RECTIFICATIVE_AVANT_DEPOT`** / **`RECTIFICATIVE_CONCURRENTE`**.
  - **Route neuve** : **`POST /api/v1/obligations/{id}/retour`** `{ vers, motif (10 à 500) }` → `200` l'obligation ; droit
    de l'état quitté, plus `valider` pour retirer le visa ; avant le dépôt vers tout état antérieur, après le dépôt jamais
    avant `DEPOSEE`. Refus : `400`, `403 DROIT_FISCAL_REFUSE` (journalisé), `404`, `409` **`RETOUR_NON_PREVU`** /
    **`RETOUR_AU_DELA_DU_DEPOT`** / `OBLIGATION_CLOTUREE` / `OBLIGATION_DESACTIVEE` / `TRANSITION_CONCURRENTE`.
    `…/transition` reste en avant seulement (`TRANSITION_NON_PREVUE` inchangé pour un `vers` antérieur).
  - **Route neuve de lecture** : **`GET /api/v1/obligations/{id}/versions`** → `{ obligationId, courante, versions:
    VersionDeclarationDto[] }` (la plus récente d'abord) ; `VersionDeclarationDto = { versionId, obligationId, dossierId,
    numero, nature: INITIALE | RECTIFICATIVE, contenu: { taxe, periode, annee, redevableId, implantationId, declare: {
    montant, assiette } | null }, empreinte: "sha256:<hex>", declare, calcule: { montant, origine }, visa,
    validationClient, rectificative: { motif, par, le, versionPrecedente } | null, scellee: { par, le, mode: DEPOT |
    REPRISE } }`.
  - **Comportement (la clôture)** : sur une obligation `CLOTUREE`, **toute** écriture sauf la rectificative répond **`409
    OBLIGATION_CLOTUREE`** (après la portée et le droit) : `…/transition`, `…/retour`, `…/desactivation`,
    `…/reactivation`, `…/report/annulation`, `…/bases`, `…/calcul`, `…/montant`, `…/montant-declare`, `…/montant-paye`,
    `…/coherence`, `…/anomalies/{code}/levee`, `POST /obligations/reports`, `/obligations/affectation`,
    `/obligations/validations-client` (tout ou rien). Les codes rendus jusqu'ici dans ce cas (`TRANSITION_NON_PREVUE`,
    `MONTANT_DECLARE_NON_ENREGISTRABLE`, `PAIEMENT_NON_ENREGISTRABLE`, `CALCUL_NON_ACTUALISABLE`, `BASES_NON_ACTUALISABLES`,
    `VALIDATION_CLIENT_TARDIVE`) cèdent la place à `OBLIGATION_CLOTUREE`. La re-dérivation ne récrit plus une close.
  - **Champ neuf** `ObligationResponseDto.versionCourante` (jamais `null`) : `{ numero, nature, versionId | null,
    rectificative | null }`.
  - **Journal chaîné** : actes neufs `OBLIGATION_VERSION_SCELLEE`, `OBLIGATION_RECTIFICATIVE_OUVERTE`,
    `OBLIGATION_RETOUR_ARRIERE` (`obligation:<id>`, motifs par leur empreinte seule). **→ A (FE-081)** : types à
    régénérer à la publication.
- **2026-11-26 (STORY-324), PUBLIÉ** (fiscal #74, `060c85c`) — **conforme à l'annonce** (#963), sans écart. **→ A (FE-081)** :
  types à régénérer (`validationClient`, les quatre routes). Annonce :
- **2026-11-26 (STORY-324), ANNONCÉ avant le code** — **la validation du client capturée comme pièce**
  (`prospera-fiscal-service`, REST). Fiche : `stories/STORY-324.md` (D-324-1 → 13). Consommateurs : l'écran du dossier
  de dépôt (A, FE-081) ; STORY-325 (C, rectificatives) ; STORY-333 et 336 (D). **Ajouts seuls**, plus une précision de
  comportement (la porte de « Déposée »). Aucun droit neuf, aucun événement, manifeste inchangé, rien chez
  `document-service` (le fichier est rangé par le cabinet dans sa GED, le fiscal n'en garde que la référence et
  l'empreinte : D-324-2, D-324-3).
  - **Route neuve** : **`POST /api/v1/obligations/validations-client`** (droit `fiscalite:declaration:preparer`) `{
    obligationIds (1 à 50, un même dossier), nature: DOCUMENT_SIGNE | COURRIEL | CAPTURE_MESSAGERIE | MENTION_MANUELLE,
    recueLe?: AAAA-MM-JJ, reference?: { gedPieceId, gedVersion } | { libre }, empreinte?: <sha256 hex>, mention?: texte }`
    — un document exige `reference` et `empreinte`, une mention exige `mention` (le service en calcule l'empreinte) →
    `201 { validation: ValidationClientDto, obligations: ObligationResponseDto[] }`, tout ou rien. `consigneeLe` et `par`
    posés par le serveur. Refus : `400 VALIDATION_CLIENT_INVALIDE` (`details.champ`), `403 DROIT_FISCAL_REFUSE`, `404
    OBLIGATION_INTROUVABLE`, `409 OBLIGATION_DESACTIVEE` / `VALIDATION_CLIENT_TARDIVE` (déjà déposée) /
    `VALIDATION_CLIENT_CONCURRENTE`, `422 VALIDATION_CLIENT_DOSSIERS_MULTIPLES` / `VALIDATION_CLIENT_DATEE_DANS_LE_FUTUR`.
  - **Routes neuves de lecture et de réglage** : **`GET /api/v1/obligations/{id}/validations-client`** → `{ obligationId,
    exigence, pieces: ValidationClientDto[] }` (la plus récente d'abord) ; **`GET` et `PUT
    /api/v1/obligations/validation-client/exigences/{dossierId}`** → `{ dossierId, exigee, parDefaut, motif, par, le }` ;
    `PUT` (droit `fiscalite:declaration:valider`) `{ exigee, motif (10 à 500) }`, `404 DOSSIER_INTROUVABLE` hors portée.
    **Un dossier exige la validation par défaut** (PRD §3.1 N2, V6 ; D-324-6).
  - **Comportement** : `POST /obligations/{id}/transition` `vers: DEPOSEE` sur un dossier qui l'exige : **`409
    VALIDATION_CLIENT_REQUISE`** (aucune pièce) ou **`409 VALIDATION_CLIENT_PERIMEE`** (`details { valide, declare }` : le
    déclaré a changé depuis l'accord). Aucune autre transition ne change.
  - **Champ neuf** `ObligationResponseDto.validationClient` (`null` tant qu'aucune pièce) : `{ pieceId, nature, empreinte,
    declare, recueLe, consigneeLe, par }`, la pièce courante.
  - **Journal chaîné** : actes neufs `OBLIGATION_VALIDATION_CLIENT_CONSIGNEE` (`obligation:<id>`, sans texte libre) et
    `VALIDATION_CLIENT_EXIGENCE_CHANGEE` (`dossier:<id>`). **→ A (FE-081)** : types à régénérer à la publication.
- **2026-11-26 (STORY-321), PUBLIÉ** (fiscal #72, `493a817`) — **conforme à l'annonce** (#955). **→ A (FE-081)** : types à
  régénérer (`calculMoteur`, `triplet.calcule.motif`, route `…/calcul`). Annonce :
- **2026-11-26 (STORY-321), ANNONCÉ avant le code** — **le calculé d'une obligation vient du moteur de `balance-service`**
  (`prospera-fiscal-service`, REST ; `balance-service` lu seulement). Fiche : `stories/STORY-321.md` (D-321-1 → 11).
  Consommateurs : les écrans des obligations et du triplet (A, FE-081) ; STORY-328 (anomalies, lit déjà
  `triplet.calcule`) ; STORY-340 (le montant à régler). **Ajouts seuls**, plus deux précisions de comportement.
  - **Ce que le fiscal lit chez la balance** (jeton de l'appelant, exercice = celui de la balance des bases) : `TVA`
    (`AAAA-MM`, `AAAA-Tn` → son mois de début) → `aPayer` de `GET …/fiscal/tva?periode=` ; `IS_ACOMPTE` (`AAAA-En`) →
    `theorique` du rang `n` de `GET …/fiscal/acomptes` ; **`TPU` (`AAAA`) → `tpuDue` de `GET …/fiscal/tpu`** (neuf pour le
    fiscal). `TAF`, `TCA`, `RSH`, `TPU_ACOMPTE` : aucun appel, indisponible `TAXE_NON_CALCULEE_PAR_LE_MOTEUR`.
  - **Comportement** : la prise en charge (`POST …/transition`, `A_PREPARER → EN_PREPARATION`) chiffre l'obligation après
    ses bases, dans la même transaction ; le moteur injoignable n'empêche pas la prise en charge (constat `INDISPONIBLE`
    `MOTEUR_INDISPONIBLE`, aucun montant). Aucun nouveau refus sur la transition.
  - **Route neuve** : **`POST /api/v1/obligations/{id}/calcul`** (sans corps, droit `fiscalite:declaration:preparer`) →
    `200` l'obligation ; de `EN_PREPARATION` à `A_VALIDER`. Refus : `404 OBLIGATION_INTROUVABLE`, `409`
    `OBLIGATION_DESACTIVEE` / `OBLIGATION_BLOQUEE` / **`CALCUL_NON_DELEGUE`** / **`CALCUL_NON_ACTUALISABLE`** (avant la prise
    en charge, et à partir du visa : le calculé est figé) / `TRANSITION_CONCURRENTE` ; **`503 SERVICE_AMONT_INDISPONIBLE`**,
    rien d'écrit.
  - **Champ neuf `ObligationResponseDto.calculMoteur`** (`null` tant qu'aucun calcul) : `{ statut: CALCULE | INDISPONIBLE,
    montant, motif (MOTEUR_INDISPONIBLE | MOTEUR_NON_LISIBLE | MOTEUR_PARAMETRAGE_INSUFFISANT | MOTEUR_REPONSE_INVALIDE |
    PERIODE_INCONNUE_DU_MOTEUR | ATTENDU_INDISPONIBLE | BASES_NON_EXPLOITABLES | null), motifMoteur, message, demande {
    ressource, periode, rang, exercice }, bases { balanceId, version, etat, statutPreuve, checksum } | null,
    balanceDuMoteur { id, version } | null, calculeLe, par }`. **`montantAttendu`** est désormais écrit (le montant si
    `CALCULE`, sinon `null`).
  - **Champ neuf `triplet.calcule.motif`** (`string | null`) : `TAXE_NON_CALCULEE_PAR_LE_MOTEUR`, `NON_ENCORE_CALCULE` ou le
    motif du constat quand le calculé est indisponible. `triplet.calcule.indisponible` garde ses trois valeurs ; l'origine
    `MOTEUR` apparaît dès qu'un calcul aboutit ; `triplet.calcule.source` d'un calculé du moteur est la balance de ses
    bases au moment du calcul.
  - **Cohérence (326)** : un `409` du moteur rend `NON_EXECUTE` avec le motif `MOTEUR_PARAMETRAGE_INSUFFISANT` (avant :
    `MOTEUR_REPONSE_INVALIDE`).
  - **Journal chaîné** : acte neuf `OBLIGATION_CALCUL_CONSTATE`. Aucun événement, aucun droit neuf, manifeste inchangé.
- **2026-11-26 (STORY-319), PUBLIÉ** (fiscal #71, `0cc79a7`) — **conforme à l'annonce** (#951) ; un corps d'affectation vide, en
  doublon ou au-delà de 50 sort en `400`. Prouvé sur la pile : la clé `obligationId|état|échéance|responsable` et le fait `SENT` qui
  porte le responsable. Annonce :
- **2026-11-26 (STORY-319), ANNONCÉ avant le code** — **le responsable désigné et la vue de charge par collaborateur**
  (`prospera-fiscal-service`, REST ; et le sens de la clé de l'alerte de 318). Fiche : `stories/STORY-319.md`
  (D-319-1 → 11). Consommateurs : les écrans du calendrier (A) ; STORY-349 (D) ; `prospera-notification-service` (D), à
  venir. **Ajouts seuls**, plus une précision de comportement.
  - **Route neuve** : **`POST /api/v1/obligations/affectation`** (droit `fiscalite:declaration:valider`)
    `{ obligationIds (1 à 50, chacune une fois, un ou plusieurs dossiers), responsable: userId | null }` →
    `200 { responsable, obligations: ObligationResponseDto[] }`, tout ou rien ; `null` retire. Refus : `404
    OBLIGATION_INTROUVABLE` (même réponse hors portée), `409 OBLIGATION_DESACTIVEE` / `OBLIGATION_CLOTUREE` /
    `AFFECTATION_CONCURRENTE`, `422 RESPONSABLE_INCONNU` (pas un membre actif de l'organisation) /
    `RESPONSABLE_HORS_PORTEE` (le dossier n'est pas dans sa portée, `details.dossierId`).
  - **Journal chaîné** : acte **`OBLIGATION_RESPONSABLE_AFFECTE`** (`obligation:<id>` : `dossierId`, `avant`, `apres`,
    auteur), un par obligation changée, dans la transaction.
  - **Routes neuves de lecture** (gate fiscale, portée de l'appelant comme le calendrier) :
    **`GET /api/v1/obligations/charge`** (`annee`, `dossierId` facultatifs) → `{ aLa, horizonJours, tronquee,
    collaborateurs: { responsable, nom, charge }[], sansResponsable: charge }` ; **`GET
    /api/v1/obligations/charge/{responsable}`** (`userId` | `AUCUN`) → `{ responsable, nom, aLa, horizonJours, tronquee,
    charge, retards: LigneCalendrierDto[] }`. `charge` : `{ enCharge, nonDatees, pasEncorePreparees,
    enRetardDePreparation, preparees, echeancesDepassees, retards, prochaineEcheance }` sur les obligations actives non
    déposées, toutes années (`annee` restreint).
  - **Comportement (D-319-9)** : la clé de l'alerte devient `obligationId|état|échéance|responsable` quand il y a un
    responsable (sans responsable : inchangée, les alertes de 318 ne se rejouent pas) — une obligation confiée alors
    qu'elle est déjà en alerte est alertée de nouveau au balayage suivant, pour son nouveau responsable.
    **`fiscal.obligation.alerte-echeance`** v1 ne change pas de forme.
- **2026-11-26 (STORY-318), PUBLIÉ** (fiscal #70, `cefbe20`) — **conforme à l'annonce** (#945). Précisions (fiche, D-318-13) :
  le balayage n'alerte pas une échéance dépassée depuis plus de 31 jours (elle reste `ECHEANCE_DEPASSEE` au calendrier) ; les
  trois routes sont servies par un contrôleur à part (`AlertesEcheanceController`), mêmes chemins, même gate. Annonce :
- **2026-11-26 (STORY-318), ANNONCÉ avant le code** — **les alertes d'échéance et les états de retard**
  (`prospera-fiscal-service`, REST et Kafka). Fiche : `stories/STORY-318.md` (D-318-1 → 12). Consommateurs : les écrans
  du calendrier (A) ; STORY-319 (C) ; **`prospera-notification-service` (D)**, à venir. **Ajouts seuls.**
  - **Routes neuves** : **`GET /api/v1/obligations/alertes`** (`dossierId`, `etat` `EN_RETARD_DE_PREPARATION` |
    `ECHEANCE_DEPASSEE`, `responsable` ou `AUCUN`, `limite` 1 à 200, `apres`) → `200 { alertes: AlerteEcheanceDto[],
    suivant }`, portée de l'appelant comme le calendrier, `400 CURSEUR_INVALIDE` ; **`GET /api/v1/obligations/alertes/horizon`**
    → `{ horizonJours, parDefaut, par, le }` ; **`PUT /api/v1/obligations/alertes/horizon`** `{ horizonJours }` (1 à 90,
    droit `fiscalite:declaration:valider`), acte `ALERTES_HORIZON_CHANGE` au journal chaîné (`organisation:<orgId>`).
  - **`AlerteEcheanceDto`** : `{ alerteId, obligationId, dossierId, redevableId, taxe, libelle, periode, etat, echeance,
    echeanceLegale, reportee, horizonJours, datePreparationLimite, joursRestants, statut, responsable, produiteLe }`.
  - **Ajouté à `LigneCalendrierDto`** (`GET /obligations/calendrier`) : **`etatEcheance`** (`NON_DATEE` |
    `PAS_ENCORE_PREPAREE` | `EN_RETARD_DE_PREPARATION` | `PREPAREE` | `ECHEANCE_DEPASSEE` | `DEPOSEE`) et
    **`joursRestants`** (`number | null`, négatif une fois l'applicable passée), au jour de la lecture.
  - **Topic neuf** : **`fiscal.obligation.alerte-echeance`** (v1, en-têtes `eventId` et `schemaVersion`, clé `orgId`),
    par l'outbox dans la transaction de l'alerte : `{ schemaVersion: 1, eventId, occurredAt, orgId, alerteId,
    obligationId, dossierId, redevableId, taxe, libelle, periode, etat, echeance, echeanceLegale, reportee, horizonJours,
    datePreparationLimite, joursRestants, statut, responsable }`. Une alerte par `(obligation, état, échéance
    applicable)`. Aucun consommateur aujourd'hui ; manifeste `declarations` non amendé (D-318-10).
  - **Comportement** : le relais de l'outbox passe sur BullMQ (« ⚠ Communs ») ; `fiscal.declaration.deposee` garde sa
    forme et son ordre.
- **2026-11-26 (STORY-317), PUBLIÉ** (fiscal #69, `98ab317` / `8f6b1ba` ; balance-service #171, `44be0c1`) — **conforme à
  l'annonce** (#940). Empreinte du paquet Togo 2026 : **`d0558c545ae6a95102c188114fcd82034b68c8cfd322d1ca19372f4fc2372465`**
  (balance et fiscal ; `dossier-service` : → B). Précisions (fiche, D-317-9 → 11) : `reportId` est un UUID commun à la
  portée ; `reportee` n'est vrai que si l'applicable est la date reportée. Annonce :
- **2026-11-26 (STORY-317), ANNONCÉ avant le code** — **les reports d'échéance administratifs** (`prospera-fiscal-service`,
  REST ; et le paquet fiscal Togo 2026). Fiche : `stories/STORY-317.md` (D-317-1 → 8). Consommateurs : les écrans du
  calendrier (A) ; STORY-318 et 319 (C) ; le calcul social de D (`cnss.collecte`).
  - **Changé, comme l'AC-1 le demande** : sur une obligation reportée, **`echeance`** rend la **date reportée**
    (l'échéance applicable) ; sans report, rien ne change.
  - **Ajouté** à `ObligationResponseDto` : **`echeanceLegale`** (`string | null`, la date du paquet) et **`report`**
    (`{ reportId, date, echeanceLegale, decision: { reference, du }, motif, par, le } | null`) ; à `LigneCalendrierDto`
    (`GET /obligations/calendrier`) : **`echeanceLegale`** et **`reportee`** (booléen). Le calendrier trie, filtre et
    pagine sur l'applicable.
  - **Routes neuves** (droit `fiscalite:declaration:valider`) : **`POST /api/v1/obligations/reports`**
    `{ obligationIds (1 à 50, un seul dossier), date, decision: { reference, du }, motif }` → `200 { reportId, date,
    decision, obligations[] }`, tout ou rien ; refus `400 REPORT_PORTEE_INVALIDE`, `404 OBLIGATION_INTROUVABLE`,
    `409 OBLIGATION_DESACTIVEE` / `OBLIGATION_CLOTUREE` / `REPORT_CONCURRENT`, `422 ECHEANCE_LEGALE_ABSENTE` /
    `REPORT_NON_POSTERIEUR` / `DECISION_POSTERIEURE`. **`POST /api/v1/obligations/{id}/report/annulation`** `{ motif }` →
    `200` (retour à la légale), `409 AUCUN_REPORT`.
  - **Journal chaîné** : actes **`OBLIGATION_ECHEANCE_REPORTEE`** (auteur, date de la décision, portée `{ dossierId,
    obligations }`, légale, applicable d'avant, empreintes de la référence et du motif) et **`OBLIGATION_REPORT_ANNULE`**.
  - **Re-dérivation** : la légale se récrit, le report reste (champ humain, AD-17) ; un report n'avance jamais une
    échéance.
  - **Paquet fiscal Togo 2026** (source de `balance-service`, demande de D en STORY-348) : **`cnss.collecte`**
    `{ jourLimite: 15, moisSuivant: true, organisme: "CNSS Togo", source, aValider }` ajouté ; rien n'est renommé ni
    retiré. **L'empreinte du paquet change** (donnée à la publication) ; copies à l'octet dans `balance-service` et
    `prospera-fiscal-service`, celle de `dossier-service` → B.
- **2026-11-26 (STORY-1023), PUBLIÉ** (balance-service #170, `75179cf` sur `dev`) — **conforme à l'annonce** (#930),
  avec deux ajouts écrits : les codes que le contrat taisait sont déclarés (200 du rejeu idempotent de `POST /balances`,
  201 des POST de reprise, D-1023-12) et le 403 de la garde porte `LECTURE_PLATEFORME_REFUSEE` (un rôle de cabinet est
  refusé avant, par le refus de rôle existant). Ajv a relevé deux écarts antérieurs, non corrigés (fiche, « Ce qui
  reste ») : l'aperçu de l'agrégation et les écarts du rapprochement. Annonce du 25/11 :
- **2026-11-25 (STORY-1023), ANNONCÉ avant le code** — **les contrats de la balance complétés : le dossier déclaré
  partout, la lecture inter-organisations de la plateforme** (`prospera-balance-service`, REST seulement). Fiche :
  `stories/STORY-1023.md` (contrat, D-1023-1 → 10). Consommateurs : les écrans de A (FE-063 et suivants : confronter le
  dossier reçu au dossier affiché) ; la console de la plateforme (B, quand elle lira la donnée métier).
  - **Ajouté, requis, sans rien renommer** : `dossierId` (ObjectId hex) au niveau du corps de chaque réponse JSON 2xx des
    routes `/api/v1/dossiers/{dossierId}/…` des familles `balances`, `balance` (rejets, à-nouveaux, affectation, import et
    import Sage, agrégation des cahiers, provenance, comptes de ventilation), `exercices`, `imports`, `cahiers` (recettes,
    dépenses, catégories, mémoire des choix), `pieces/ocr`, `rattachement`, `rapprochement`, `tresorerie` — sur chaque
    élément quand le corps est une liste (39 schémas de réponse). Valeur : celle de la donnée pour une ressource d'un
    dossier, celle du dossier de la route pour un corps calculé et pour un profil d'import (qui est de l'organisation).
    Schéma neuf : `MemoireCahiersDuDossierDto` (`MemoireCahiersDto` inchangé). Hors de tout sceau.
  - **Écartées, raison écrite** (le ticket reste ouvert pour elles) : `fiscal`, `immobilisations`, `inventaire`,
    `devises`, `profil-societe` (en migration vers `dossier-service`), `referentiels`.
  - **Trois routes neuves de lecture plateforme (AD-P16)**, `GET` seulement, `PLATFORM_ADMIN` seul, sous
    `@PlatformReadOnly()` : `/api/v1/plateforme/balance/organisations/{orgId}/dossiers/{dossierId}/balances`
    (`BalanceResumeDto[]`), `…/balances/{id}` (`BalanceResponseDto`), `/api/v1/plateforme/balance/organisations/{orgId}/lectures`
    (le journal des lectures). En-tête **`X-Motif-Lecture`** obligatoire (10 à 500 caractères) ⇒ sinon **400
    `MOTIF_LECTURE_REQUIS`** ; identifiant mal formé ⇒ **400 `IDENTIFIANT_INVALIDE`** ; rôle de cabinet ⇒ 403 ; identité
    de service ⇒ 403 `IDENTITE_DE_SERVICE_REFUSEE`. Chaque lecture journalisée **avant** d'être servie
    (`journal_lectures_plateforme` : opérateur, organisation, dossier, route, ressource, motif, date) ; journal exclu de
    l'effacement C13 (il survit). `Cache-Control: no-store`.
  - **Ce qui ne change pas** : aucune requête, aucun code de refus, aucune route existante, le manifeste `balance`, les
    topics. Le contrat est tenu par **Ajv sur les corps réels** dans les e2e (leçon de 1022), et par un balayage du
    document OpenAPI qui classe chaque chemin `/dossiers/…`.

- **2026-11-25 (STORY-1022), PUBLIÉ** (balance-service #169, `d5878be` sur `dev`) — **conforme à l'annonce** (#927),
  sans écart ; le schéma JSON gagne aussi `CIMA` dans l'énumération des référentiels (déjà publié) et `dependentRequired`
  (l'un des deux champs exige l'autre). Annonce : **la balance publie l'empreinte de ses soldes**
  (`prospera-balance-service`, topics `balance.created` et `balance.etat.document.change`). Fiche :
  `stories/STORY-1022.md` (D-1022-1 → 6). Pour STORY-1078 de D (D-1078-10 : le rapprochement de la liasse avec sa
  balance).
  - **Ajouté, facultatif, sur les deux topics** : `soldesChecksum` (SHA-256, 64 hex minuscules) et
    `soldesChecksumVersion` (`'soldes-v1'`). Les deux voyagent **ensemble** pour toute balance scellée en `v2` ; une
    balance scellée en `v1` (forme héritée `debit`/`credit`) n'en porte **aucun** (omis, jamais `null`).
  - **Algorithme `soldes-v1`** : SHA-256 de `JSON.stringify({ lignes: L })`, `L` = les lignes dont un des deux soldes est
    non nul, triées par `compte` en point de code (jamais `localeCompare`), projetées dans l'ordre
    `{ compte, soldeDebiteur, soldeCrediteur }` (compte tel quel ; entiers en unités mineures de la devise de la balance).
    Même canonisation que le sceau `checksum` (fonction partagée), projection propre. **Vecteur** : `521000` D 150000 ·
    `101000` C 150000 · `401000` 0/0 ⇒ `49c4d3b1e9532da78c8bb6aad3d025dbe704c3338e74bab2198af3c6140349d8` ;
    `{"lignes":[]}` ⇒ `5e296cc6…6265b2`.
  - **Ce qui ne change pas** : `checksum` et `checksumVersion` (le sceau), `schemaVersion` (1), aucun champ requis de
    plus, aucun renommage ; le REST ; les autres topics. `docs/schemas/balance.created.v1.schema.json` gagne les deux
    propriétés en facultatif (et celles déjà publiées qu'il avait oubliées), `required` inchangé. Le consommateur de
    bilan ignore déjà un champ inconnu (`balance-payload.util.ts`) : rien ne casse avant que D le lise.
  - **→ D** : recalculer l'empreinte sur les soldes du jeu **sous `soldesChecksumVersion`** (une version inconnue ⇒
    constat « non vérifiable », jamais un recalcul local au hasard).

- **2026-11-25 (STORY-564), PUBLIÉ** (balance-service #168, `c9e94c6` ; fiscal #66, `fd34834`) — **conforme à l'annonce**
  (#921), sans écart. **Empreinte du paquet : `bfcc3fc92603e4fa08c370e9a9da7b6634f3b7b2cca12972bbe3fbc6c258c065`**
  (balance et fiscal) ; `dossier-service` : → B. Annonce : **le barème IRPP et la base des salaires entrent au paquet fiscal
  Togo 2026** (`prospera-balance-service`, source `scripts/referentiels/sources/paquet-fiscal-togo-2026.json` ; copies
  `balance-service`, `prospera-fiscal-service`, `dossier-service` par B). Fiche : `stories/STORY-564.md` (D-564-1 → 12).
  - **Rien n'est renommé**, aucune valeur existante ne bouge (hors ce qui suit) : `irpp.tranches[]` (`de`, `a`, `taux`),
    `irpp.arrondiAssiette`, `irpp.arrondiProduit`, `irpp.declarationAnnuelle`, le catalogue.
  - **Ajouté à `irpp`** : `article` et `millesime` sur chaque tranche ; **`irpp.traitementsSalaires`** tel qu'écrit le
    24/11 dans la copie de référence (`deductionsDuBrut[]`, `deductionForfaitaire` `{ taux, fractionAnnuelleMax }`,
    `fraisReelsAlinea4`, `deductionsSurJustificatif.rubriques[]`, `chargesDeFamille`
    `{ montantParPersonneParMois, personnesMax }`, `arrondiBase`, **`ordreDeCalcul`**), chaque élément avec `article` et
    `millesime` ; **`irpp.revenusCategoriels`** `{ couverts[], nonCouverts[] }` (codes du questionnaire de 568) ;
    **`irpp.retenueALaSource`** (LPF Art. 26, 27, 43).
  - **`cnss`** : remplacé par le bloc de la copie de référence (24/11 : `assiette.smig`, `plafond: null`,
    `deplafonnee`, `branches`, `amu`) ; ses clés d'avant (`tauxEmployeur`, `tauxSalarie`, `tauxTotal`, `assiette.inclus`,
    `.exclus`, `.plancher`, `deductibiliteFiscale`, `aCompleter`) restent.
  - **Changé** : `aFaire` (l'IRPP y entre nommément, la ligne CNSS est remplacée), `_meta.miseEnGarde`, `_meta.revision`,
    la ligne IRPP de `autresImpotsTaxes.presentsDansCGI` (plus de taux). **L'empreinte du paquet change** (donnée à la
    publication).
  - **Garde de packaging** : **R11** — un élément du barème IRPP sans `article` ou sans `millesime` fait échouer le build.
  - `fiscal-service` : aucun contrat d'API ne bouge (aucune route) ; un calcul neuf dans le domaine
    (`src/domain/familles/irpp-traitements-salaires.ts`), que 340 et 566 exposeront.

- **2026-11-25 (STORY-1021), PUBLIÉ** (balance-service #167, `465a308` sur `dev`) — **conforme à l'annonce** (#916, faite avant le code), sans écart de contrat ; l'import d'un enregistrement exporté tombe au schéma (`SCHEMA_NON_CONFORME`, D-1021-17). Annonce : les routes d'instance `export`, `sante` et `migrer` de la balance
  (`prospera-balance-service`), sur le patron de STORY-1075 (D, bilan). Fiche : `stories/STORY-1021.md` (D-1021-1 → 16).
  - **Routes neuves** (identité `MOTEUR` seule, hors des gardes métier, sans limite de débit, **deux espaces**) :
    - `GET /api/v1/instance/balance/{organisationId}/export` (limitée à l'organisation du chemin) : 200 JSON
      `{ schemaVersion: 1, module: 'balance', organisationId, espace, exporteLe, objets: [{ objet, collection, nombre,
      enregistrements }] }` (Extended JSON relaxed ; 32 collections du module, ni `conseil`, ni copies des voisins) ;
      **`?format=csv&objet=<objet>`** : un objet en `text/csv` (BOM, `;`, CRLF, cellules neutralisées — réponse du PO à
      Q-D-19) ; `objet` filtre aussi le JSON. État publié absent ou `NON_INSTALLE` ⇒ **403 `BALANCE_NOT_ENTITLED`**
      (tout autre état ouvre, `SUSPENDU` compris) ; 400 `FORMAT_NON_SERVI`, 400 `OBJET_REQUIS`, 422 `OBJET_INCONNU`.
    - `GET /api/v1/instance/balance/{organisationId}/sante` : 200 **`sante@1`** (`OK` | `DEGRADE` + `raison` : MongoDB,
      broker Kafka, consommateurs), copié à l'octet de `prospera-plateforme@contrats-instance-v1` ; jamais un refus.
    - `POST /api/v1/instance/balance/migrer` (sans corps, sans organisation) : joue `dossiers-d8` puis `profils-529`,
      idempotentes ; 200 `{ schemaVersion: 1, module: 'balance', statut: 'MIGRE', migrations: [{ code, ...rapport }] }` ;
      un orphelin ou un profil non rattaché ⇒ **409 `MIGRATION_INCOMPLETE`** avec les rapports. Par la route, les profils
      ne sont republiés (`profil.societe.consolide`) que pour les cabinets encore inconnus (D-1021-11) ; la commande
      `npm run migrate:dossiers` reste inchangée.
  - **Codes neufs** (`CODES_REFUS_C13`) : `BALANCE_NOT_ENTITLED` (déjà celui de la garde), `MIGRATION_INCOMPLETE`,
    `FORMAT_NON_SERVI`, `OBJET_REQUIS`.
  - **Ce qui ne change pas** : le manifeste `balance` (1.2.0, **aucune recopie au catalogue**, garde des manifestes
    verte) ; les autres routes ; les routes d'instance du module `conseil` (pas dans cette story).
  - **Aucune question neuve** : Q-D-18 → 20 (D) sont répondues par le PO et valent ici (l'export au moteur seul ; `migrer`
    sans corps ; le CSV en plus). **→ B** : les contrats d'export et de `migrer` restent à publier dans
    `prospera-plateforme/contrats/instance/` ; balance les recopiera. — ✅ **servie** (relevé par STORY-324) : plateforme
    **#41** (`dev` `d68a468`, étiquette neuve `contrats-instance-v1.1`, `contrats-instance-v1` inchangée) décrit exactement ce
    que balance sert ; recopie facultative (le test de copie attend « contrats-instance-v1 » suivi d'une espace : l'ajuster
    pour v1.1 le jour où une story la recopie). **→ D (information)** : balance sert le CSV par objet
    (D-1021-7) ; bilan peut prendre la même forme. **→ A** : rien (aucune route d'écran).

- **2026-11-25 (STORY-1019), PUBLIÉ** (balance-service #166, `ab4e468` sur `dev`) — **conforme à l'annonce** (#904,
  faite avant le code), sans écart. — le conseil s'installe à part (`prospera-balance-service`). Fiche :
  `stories/STORY-1019.md` (D-1019-1 → 12).
  - **Comportement** : les 8 routes des scénarios et de la justification (`dossiers/{dossierId}/fiscal/scenarios…`,
    `…/fiscal/dossier-justification`) exigent l'état publié du module **`conseil`** en plus de celui de `balance` : une
    organisation qui a `balance` sans `conseil` (état inconnu, `NON_INSTALLE`, `ESSAI_TERMINE`, `DESINSTALLE`,
    `SUSPENDU`) reçoit **403 `CONSEIL_NOT_ENTITLED`** (code neuf), avant la portée du dossier ; `LECTURE_SEULE` ⇒ les
    lectures et `simuler` passent, une écriture rend 403 `ABONNEMENT_EXPIRE`. **Aujourd'hui, aucun état n'est publié
    pour `conseil` : ces routes ferment tant que le moteur ne l'a pas installé.**
  - **Route neuve** : `POST /api/v1/instance/conseil/{organisationId}/verifications/{code}` (identité `MOTEUR`, limitée
    à l'organisation du chemin, deux espaces ; `verification-installation@1`) : `aucun-scenario-applique`,
    `gate-conseil`, telles que le manifeste M38 les déclare ; 404 `VERIFICATION_INCONNUE` pour un autre code.
  - **Collection neuve** : `etats_publies_conseil` (projection de `etat-publie.changed.<espace>`, même enveloppe, aucun
    topic neuf), effacée par le plan C13.
  - **← D (Q-D-17 confirmée, STORY-1079)** : sur une instance `INSTANCE_ESPACE=ESSAI`, `@RequiresBalanceAccess` (et la garde du
    conseil) ne lit plus le KYC ; e-mail vérifié et état publié restent exigés ; dans le réel, rien ne change. Aucun
    code neuf.
  - **Ce qui ne change pas** : le manifeste `conseil` (1.0.0, **aucune recopie au catalogue**) ; les autres routes ; les
    rôles (droits C7 `conseil:*` non lus).
  - **→ B (recette)** : `atelier-balance` (STORY-100) doit octroyer `conseil` au cabinet avant l'étape « conseil » (sinon
    403 `CONSEIL_NOT_ENTITLED`) ; facultatif, `conseil=http://balance-service:3007` dans `INSTALLATION_SERVICES` (le
    test FR-6 de `cabinet-moteur` prendra alors un autre module « sans adresse ») ; pour la recette de l'essai, poser
    `INSTANCE_ESPACE=ESSAI` sur le `balance-service` de l'espace d'essai, aucun KYC à semer. **→ A** : un cabinet sans le
    module voit `CONSEIL_NOT_ENTITLED` sur les scénarios (proposer l'option).

- **2026-11-25 (STORY-1020), PUBLIÉ** (balance-service #165, `4d3408f` sur `dev`) — **conforme à l'annonce** ; seules les
  rubriques de l'équation sont écrites sans `=`, `+`, `-` initial (D-1020-10). Annonce : route neuve `GET /api/v1/dossiers/{dossierId}/rapprochement/etat/export`
  (paramètres de `…/etat` : `compteId`, `exerciceDebut`, `exerciceFin`, `au` ; plus `format` = `pdf` | `xlsx`, rien
  d'autre) → pièce jointe `etat-rapprochement-<arrêté>[-provisoire].<ext>`, en-tête `X-Empreinte-Document` (SHA-256 du
  contenu non daté), `Cache-Control: no-store` ; mêmes gardes et refus que `…/etat`, `@SorteDeRoute('export')`, 10 par
  minute. Mention **PROVISOIRE** tant que la balance de référence n'est pas `VALIDÉE`. **Manifeste `balance` 1.2.0** (la
  route en `routesLectureSeule`). **→ A** : FE-077 appelle cette route. **→ B** : recopie du manifeste au catalogue
  (« Demandes aux autres groupes »).

- **2026-11-25 (STORY-316), AVANT le code** : le paquet fiscal Togo 2026 change le mode de l'échéance `societe` de `depot.echeances` (`NON_CONSTATABLE` → `FORME_JURIDIQUE`, `formesJuridiques: [SA, SARL, SAS, SUARL]`) et l'entrée `DSF` du réel gagne une condition de forme juridique ; nouvelle empreinte. Le fiscal lit la `formeJuridique` du dossier (`GET /dossiers/{id}` de dossier-service, déjà lu). Une DSF de société au réel rend désormais son 30/04 ; une EI au réel reste `ECHEANCE_NON_CONSTATABLE`. **→ B** : la copie du paquet dans `dossier-service` diverge un peu plus (sans effet sur son code, qui ne lit pas ce mode).

- **2026-11-25 (STORY-315), AVANT le code** : route neuve `GET /api/v1/obligations/calendrier` (filtres `annee`, `pays`, `responsable`, `taxe`, `periode`, `statut`, `dossierId`, tri, curseur) → `{ lignes: [...], suivant }`, portée par collaborateur lue dans la réplique des dossiers (`dossiers_fiscal` projette en plus `raisonSociale`, `estLeCabinet`, `responsableUserId`, `contributeursUserIds`), index neuf `{ orgId, annee, echeance, _id }`. **→ A** : écran du calendrier (lot 7 de A).

- **2026-11-25 (STORY-1101), AVANT le code** : `POST /obligations/{id}/montant-declare` accepte `assiette` (facultatif) ; route neuve `POST /api/v1/exercices/{exerciceId}/rapprochement-liasse` → `{ redevableId, defini, couples: [...] }` ; anomalie neuve `RAPPROCHEMENT_LIASSE_ECART` (bloquante au dépôt de la DSF, levable). Le paquet fiscal gagne `rapprochementAnnuel.couples` (Togo 2026 : `CA_TVA_LIASSE`), nouvelle empreinte. **→ A** : écran (lot 7 de A).

- **2026-11-25 (STORY-326), AVANT le code** : le paquet fiscal gagne un bloc `coherence.tolerances` (par code d'obligation : `absolue`, `relative?`), source `balance-service/scripts/referentiels/sources/`, artefacts régénérés. Le fiscal sert `POST /api/v1/obligations/{id}/coherence` → `{ controles: [...] }` et contrôle aussi à l'enregistrement du déclaré ; il lit `GET …/fiscal/tva` et `GET …/fiscal/acomptes` de balance-service. Anomalies neuves `TVA_ECART_COMPTABILITE` et `ACOMPTE_ECART_RESULTAT_N1` (bloquantes au dépôt, levables). **→ A** : écran à prévoir (le contrôle, l'anomalie). **→ copies du paquet** (`dossier-service`) : le bloc neuf ne les concerne pas ; leur octet diverge de la source, sans effet sur elles.

- **2026-11-24 (STORY-1117), AVANT le code** : `balance-service` sert `GET /api/v1/dossiers/{dossierId}/balances/reference?au=AAAA-MM-JJ` → `{ balance: BalanceResumeDto | null }` (la dernière VALIDÉE complète dont l'exercice contient `au`, à défaut le dernier BROUILLON complet ; socles d'à-nouveaux et portefeuilles SFD exclus, provisionnée comprise) et `GET …/balances/resumes` (la liste, sans `lignes`). `BalanceResumeDto` = `BalanceResponseDto` sans `lignes`. Manifeste `balance` 1.1.0. Le fiscal lit la référence (D-320-5 levé), sans lire l'origine. **→ B** : copie du manifeste `balance` 1.1.0 au catalogue après la fusion. **→ A** : types de `balance-service` à régénérer si un écran les lit.

- **2026-11-24 (STORY-1100), AVANT le code** : **fait neuf** `comptabilite.facture.inscrite` v1, publié par `prospera-comptabilite-service` (outbox, schéma `contrat/schemas/comptabilite.facture.inscrite.v1.json`, registre de schémas) à chaque facture inscrite au brouillard ; consommé par `document-service` (GED), qui range une copie pré-indexée dans le fonds du client (ou l'y range à l'ouverture du fonds). Mémoire de classement de la GED : `GET /api/v1/ged/cabinet/pieces/{pieceId}/suggestion`, `GET …/fonds/{numero}/memoire-de-classement`, `GET` et `DELETE /api/v1/ged/cabinet/memoire-de-classement[/{memoireId}]`, champ facultatif `indexation.nifTiers`. Manifestes : `comptabilite` 0.5.0 (`publie`), `ged` 1.3.0 (`consomme`, routes de lecture). **→ B** : les deux copies au catalogue après la fusion. **→ A (FE-151)** : types à régénérer.

- **2026-11-24 (STORY-1088), AVANT le code** : `document-service` (module `ged`, sous `/api/v1/ged/cabinet`) gère l'original papier et la recherche. **Ajouts seuls**. Réceptions (`POST/GET …/fonds/{numero}/receptions`, `GET /receptions/{numero}` et son bordereau PDF), boîtes (`PUT /boites/{id}/cote` unique au cabinet, `GET /boites/{id}/etiquette` PDF à code QR, `PUT /pieces/{id}/original`), sorties et retours (`POST /boites/{id}/sorties`, `POST /sorties/{id}/retour`, `GET /sorties?enRetard=true`), récolement (`POST/GET …/recolements`, écarts `MANQUANTE`, `EN_TROP`, `SORTIE_NON_RENTREE`), restitution (`POST …/restitutions`, bordereau PDF), recherche (`GET …/fonds/{numero}/recherche`, texte des natures sensibles jamais cherché), conservation par pièce. Droit `ged:physique:gerer`. Dépendances `pdf-lib`, `qrcode`. Manifeste `ged` 1.2.0 (→ B pour le catalogue). **→ A (FE-143)** : types à régénérer quand l'écran viendra.

- **2026-11-24 (STORY-1087), AVANT le code** : `document-service` (module `ged`) s'ouvre au cabinet. **Ajouts seuls** ; le chemin de l'assurance ne change pas. Champ `domaine` (`SINISTRES` | `CABINET`, absent = `SINISTRES`) sur pièces, lots, fonds, versements ; routes neuves sous `/api/v1/ged/cabinet` : fonds d'un dossier client (`POST/GET …/dossiers/{dossierId}/fonds`, `GET …/fonds/{numero}`, numéro `ARC-AAAA-<CODE>-NNNNN`), plan de classement (`GET/POST …/natures`, table `ged-cabinet-2026.1`), pièces déjà déposées (`GET …/fonds/{numero}/pieces-du-dossier`, `POST …/reprises`). Droits du cabinet par `GET /moi/droits` (`ged:*`) et portée du dossier ; natures sensibles en 404 sans `ged:sensible:consulter` ; chiffrement de toutes les pièces du cabinet (`GED_CLE_CABINET`) ; quota 20 Go en alerte. Manifeste `ged` 1.1.0 (→ B pour le catalogue). **→ A (FE-143)** : types à régénérer quand l'écran viendra.

- **2026-11-24 (STORY-1097 amendée, ticket #762), AVANT le code** : `prospera-comptabilite-service` — `POST …/factures/lots/{lotId}/inscrire` accepte **`corrections.lignes`** (lignes libres qui remplacent les lignes dérivées ; signal neuf bloquant `ECRITURE_DESEQUILIBREE` ; `role: LIBRE`) ; route neuve **`POST …/factures/lots/{lotId}/apercu`** (même corps, aucune écriture, droit `comptabilite:ecriture:saisir`). Et `GET /api/v1/cabinet/memoire-des-choix` + `…/actes` : **403 `TENANT_ADMIN_REQUIS`** pour un collaborateur. **→ A (FE-149, FE-150)** : types à régénérer. Manifeste inchangé (aucune route de lecture neuve).

- **2026-11-18, STORY-1016 — un motif de plus, aucun champ ni version.** `EVALUATION` entre dans l'énumération `motif` de
  `sinistres.provision.revisee@1`, `assurance.provision.changed@1` et `assurance.provision.a-valider@1` (BACKWARD : un
  message d'avant reste valide ; le motif reste obligatoire). Un consommateur qui énumère les motifs d'`assurance`
  doit accepter `EVALUATION` (« provision réajustée à l'évaluation »). `sinistres` propose à chaque arrêt d'évaluation
  (`propositionId` = `evaluation-<dossierId>-<rang>`, devise `XOF`, montant arrêté) quand une provision est ouverte.
- **2026-11-18, STORY-1015 — deux faits neufs et une nature d'écart.** `sinistres.declaration.enregistree@1` (clés :
  `dossierId`, `reference` DEC-, `versionObjet`, `volet`, `canal`, `police`, `survenuLe`, `enregistreeLe`, `complete`,
  `manque[]` ou `ligneChiffree` — enveloppe champs-sensibles `cs1.`, contexte `sinistres.declaration.ligne-c13` ; jamais
  de donnée personnelle en clair) et `sinistres.garantie.decidee@1` (`decision`, `auteurId`, `roleExerce`, `decideLe`,
  `versionObjet` ; sans motif). `liaison-assureur.ecart.ouvert@1` : nature `DECLARATION_INCOMPLETE` ajoutée.
  ⚙ **Configuration à poser** : `SINISTRES_TROUSSEAU` = `LIAISON_TROUSSEAU` (même valeur, JSON, clés en base64) ; sans
  elles la déclaration ne part pas seule. `LIAISON_ATTRIBUTEUR` (`LC` par défaut). Pour D et B : rien à changer côté
  route.
- **2026-11-15, STORY-980 — aucun contrat neuf sur le fil.** `prospera-sinistres-service` **consomme**
  `entitlement.changed` (groupe `sinistres-service.droits`, depuis le début), sans rien publier. Il expose deux routes
  gardées : `GET /api/v1/sinistres/module` et `GET /api/v1/expertises/module` (`{ module, version, organisationId,
  lectureSeule }`). Codes de refus : `SINISTRES_NOT_ENTITLED`, `EXPERTISES_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`,
  `EMAIL_NOT_VERIFIED`. Audience attendue du jeton : `sinistres-service`.

- **2026-11-15, STORY-981 — un refus NOUVEAU dans `prospera-assurance-service`** (rien d'autre ne change sur le fil :
  même format, même clé, même en-tête `eventId` pour l'outbox ; le client Kafka devient celui de Confluent). La
  comptabilité CIMA existante (toutes les routes `/api/v1/dossiers/{dossierId}/assurance/...` : contrats, provisions,
  provisions techniques, réassurance, état C10b, registre des sinistres, référentiel) rend **403
  `COMPTA_CIMA_ETEINTE`** tant que l'interrupteur `compta-cima` de l'organisation est éteint, **ce qui est le défaut**.
  Il s'allume dans la configuration du droit `assurance` : `config.interrupteurs: [{ "code": "compta-cima", "allume":
  true }]` (forme du contrat d'état publié). Aucun appelant n'existait (ni recette, ni front, ni pile racine) ; ⚠️
  annonce faite avec la PR de docs, juste après la fusion du code, et non avant : rien ne l'appelait.

- **2026-11-15, STORY-983 — deux bibliothèques NOUVELLES dans `prospera-plateforme`, rien sur le fil.**
  `champs-sensibles/src/index.ts` (enveloppe `cs1.…`, index aveugle `ia1.…`, clé enveloppée `ck1.…`) et
  `classification-sante/` (registre + garde). **Pour tout groupe qui publie un fait** : la garde refuse un champ de
  santé du registre dans **n'importe quel** schéma (JSON ou Avro, noms normalisés) ; elle se joue contre Karapace par
  `SCHEMA_REGISTRY_URL=… node classification-sante/scripts/verifier-karapace.ts`. Les trois schémas du catalogue
  passent aujourd'hui. Les règles d'exhaustivité et de données personnelles ne visent que les modules de C.

- **2026-11-15, STORY-984 — un service NEUF et un contrat NOUVEAU, rien sur le fil.**
  - `prospera-plateforme/contrats/assurance/echange-lc/` : le contrat d'échange avec le LC (annexe C corrigée, C-1 →
    C-19, `@1`), pour le LC fictif (STORY-986) et tout futur connecteur. Fichiers `<objet>_<lotId>_<version>.(json|xlsx)`.
  - `prospera-liaison-assureur-service` (port 3410, profil `liaison-assureur`) : routes gardées
    `POST /api/v1/liaison-assureur/echange/releves`, `GET …/echange/lots`, `…/echange/refus`,
    `…/echange/projections/{objet}/{cleOrigine}` ; refus `LIAISON_ASSUREUR_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`,
    `PROJECTION_INCONNUE` (404). Consomme `entitlement.changed` (groupe `liaison-assureur-service.droits`) ; ne publie
    rien encore (les faits `liaison-assureur.*@1` arrivent avec STORY-985, tous ensemble).

- **2026-11-15, STORY-985 — des routes NOUVELLES dans `prospera-liaison-assureur-service`, rien sur le fil.**
  `POST /api/v1/liaison-assureur/echange/envois` (`{ objet, ligne }` : 201, 200 si identique, 409 `ENVOI_EN_CONFLIT`,
  422 `ENVOI_INVALIDE` / `OBJET_NON_SORTANT`), `GET …/echange/envois`, `GET …/echange/ecarts?etat=`,
  `POST …/echange/ecarts/{id}/resolution` (`{ decision, motif }` : 404 `ECART_INCONNU`, 409 `ECART_DEJA_RESOLU`, 422),
  `GET …/echange/numeros/{DEC-}` (404 `NUMERO_INCONNU`). Le transport par API du LC (`GET entree`, `GET entree/{nom}`,
  `PUT sortie/{nom}`, jeton porteur) est ce que le LC fictif (STORY-986) servira.

- **2026-11-15, STORY-986 — une application d'ESSAI NEUVE, rien sur le fil.** `prospera-assureur-fictif` (port 3411,
  profil `assureur-fictif`) : API du LC `GET/PUT /api/v1/lc/echange/…` (jeton porteur propre), administration
  `/api/v1/assureur-fictif/{reglages,jeu-de-base,polices/{n}/changement,cycle,recus}` derrière
  `ASSUREUR_FICTIF_NOT_ENTITLED`. Refuse de démarrer hors essai (`FICTIF_ESPACE=essai`, sinon
  `ASSUREUR_FICTIF_INTERDIT`). **Pour le moteur (B)** : le drapeau `assureurFictifAutorise` de l'état voulu signé
  remplacera cette variable quand l'agent le portera.

- **2026-11-16, STORY-988 — des routes NOUVELLES dans `prospera-sinistres-service`, rien sur le fil.**
  `POST /api/v1/sinistres/dossiers` (`{ volet, branche?, roleExerce, cleIdempotence }` : 201 au statut `DECLARE`,
  référence `DEC-AAAA-NNNNN`), `GET …/dossiers/{id}` (le dossier et `transitionsPossibles`), `POST …/{id}/transitions`
  (`{ transition, roleExerce, motif?, versionLue, cleIdempotence }`), `GET …/{id}/audit`. Refus : `DROIT_INSUFFISANT`
  (403), `MOTIF_ECRIT` (400), `DOSSIER_INTROUVABLE` (404), `TRANSITION_INCONNUE`, `ETAT_PERIME`, `CLE_REUTILISEE`,
  `TABLE_INCONNUE` (409) et, pour une condition non remplie, **le code de la condition** (409, FR-136). **Pour D (les
  écrans du circuit)** : le rôle exercé doit figurer dans la revendication `roles` du jeton (D-988-2), en attendant les
  rôles et portées d'EPIC-202 ; l'écran ne propose que `transitionsPossibles`, le serveur revérifie tout.

- **2026-11-16, STORY-989 — des routes NOUVELLES et Redis dans `prospera-sinistres-service`, rien sur le fil.**
  `GET /api/v1/sinistres/dossiers/{id}/echeances`, `POST …/{id}/echeances/{code}/suspensions` (`{ roleExerce,
  versionLue, cleIdempotence, article, debut, fin, motif }` : 400 `SUSPENSION_NON_MOTIVEE`, 404 `ECHEANCE_INCONNUE`,
  409 `ECHEANCE_ARRETEE`) ; la création accepte `survenuLe` (400 `SURVENANCE_FUTURE`) ; `ETAT_PERIME` porte désormais
  `details.modifiePar`, `modifieLe`, `heure` et `commande`. Le service exige **Redis** (`REDIS_HOST`, `REDIS_PORT`) ;
  l'époque se lit dans `INSTANCE_EPOQUE` et `INSTANCE_EPOQUE_OUVERTE_LE` **en attendant l'agent (B, EPIC-148)**.

- **2026-11-16, STORY-991 — DES FAITS NOUVEAUX SUR LE FIL** (annoncés ici, fusionnés le même jour ; aucun
  consommateur n'existait encore). Topics **sans** la version (`liaison-assureur.police.recue`), version dans
  l'enveloppe et l'en-tête `schemaVersion` (`1`), clé `organisationId`, `eventId` en en-tête et dans la charge ; schémas
  JSON draft-07 dans `prospera-plateforme/contrats/assurance/<module>/`, sujets `<topic>-value`, BACKWARD.
  - `liaison-assureur` : `assure.recu`, `produit.recu`, `police.recue`, `garantie.recue`, `prime.recue`,
    `intermediaire.recu`, `coassurance.recue`, `traite.recu`, `sinistre-existant.recu` (clés et empreinte : le contenu
    se lit par `GET …/echange/projections/{objet}/{cle}`), `numero-sinistre.attribue`, `envoi.etat` (état absolu),
    `ecart.ouvert`, `ecart.resolu`, `fraicheur.changed` (état absolu par objet et transport) ; route
    `GET /api/v1/liaison-assureur/echange/fraicheur`.
  - `sinistres` : `sinistres.dossier.changed` (état absolu ; `versionEtat` = version du dossier).
  - **Pour le registre `classification-sante`** : `champsOrdinaires` de `sinistres` et `liaison-assureur` remplis.

- **2026-11-16, STORY-992 — routes et faits NOUVEAUX ; la table du dossier passe en `2026.2`.**
  - `liaison-assureur` : `GET …/echange/a-saisir`, `GET …/a-saisir/export`, `POST …/a-saisir/{id}/saisie`,
    `POST …/echange/numeros` ; fait `liaison-assureur.liste-a-saisir.changed` ; `envoi.etat` gagne l'état
    `SAISIE_MANUELLE` (ajout, BACKWARD) ; paramètre `LIAISON_NATURES_NON_RECUES`.
  - `sinistres` : consomme `numero-sinistre.attribue` et `fraicheur.changed` (groupe `sinistres-service.liaison`) ;
    `dossier.changed` gagne `numeroOfficiel` (facultatif) ; les dossiers neufs s'ouvrent sous la table `2026.2`
    (garde `POLICE_A_RELIRE` aux transitions 17 et 18 : **sans fraîcheur reçue, l'émission d'un règlement est
    refusée**).

- **2026-11-16, STORY-993 — contrats NOUVEAUX.**
  - Les faits `liaison-assureur.*.recu` portent désormais les champs métier non personnels de leur objet (ajouts
    facultatifs, BACKWARD ; liste blanche `CHAMPS_PUBLIES`) : un consommateur qui ignorait les champs inconnus n'a rien
    à changer.
  - `assurance-service` : module `assurance` (`src/modules/assurance/`), groupe `assurance.liaison-assureur` (huit
    faits « reçus » et `fraicheur.changed`), collections `assurance_contrats_versions`, `assurance_contrats_courants`,
    `assurance_fraicheur_lc` ; routes `GET /api/v1/assurance/polices/{cleOrigine}`, `…/versions`,
    `GET /api/v1/assurance/correspondances/type-sinistre`. Décorateur `@FonctionDuCircuit()` : ni `compta-cima`, ni
    KYC, ni référentiel comptable sur ces routes (AD-3).

- **2026-11-16, verrou Docker** : tenu par A de 09:36 à 13:35 (série 910 → 912), aucune pile de C entre-temps. C a
  codé 994 et 995 sans pile pendant l'attente (branches poussées, PR ouvertes seulement après la preuve) ; les preuves
  de 993 (rejeu depuis `dev`), 994 et 995 passent l'une après l'autre, chacune prend et rend le verrou.

- **2026-11-16, STORY-994 — contrats NOUVEAUX.**
  - `sinistres` publie `sinistres.provision.revisee` (route `POST …/dossiers/{id}/provision`) ; `assurance` le consomme
    (groupe `assurance.sinistres`) et publie `assurance.provision.changed` et `assurance.provision.a-valider` (premiers
    faits du module `assurance`, entré au registre `classification-sante`).
  - `assurance` : collections `assurance_provisions_mouvements`, `assurance_provisions_propositions` ; routes
    `GET /api/v1/assurance/provisions/{référence}`, `…/a-revoir`, `…/grille-ouverture`,
    `POST …/{référence}/propositions/{id}/decision`.

- **2026-11-16, STORY-995 — contrats NOUVEAUX ; `document-service` gagne un module.**
  - `ged.piece.recue`, `.versionnee`, `.rattachee`, `.a-rattacher` (clés, empreinte, type ; `DOCUMENT_MEDICAL` pour la
    santé) ; `ged` consomme `sinistres.dossier.changed` (groupe `ged.sinistres`).
  - `document-service` : socle « état des modules » (consomme `entitlement.changed`, groupe
    `document-service.etat-des-modules` ; gate `<CODE>_NOT_ENTITLED`), `AuthenticatedUser.roles` (tous les rôles du
    jeton, à côté de `role`) ; module `ged` : collections `ged_*`, bucket `ged-pieces` (`GED_BUCKET`), clé de santé
    `GED_CLE_SANTE` (sans défaut) ; routes `POST/GET /api/v1/ged/pieces…`, `GET /api/v1/ged/a-rattacher`.
  - ⚠️ Pour B (catalogue) : le module `ged` attend son droit `ged` dans `entitlement.changed`.

- **2026-11-16, STORY-998 — routes nouvelles de `sinistres`, aucun contrat de fait.**
  - `GET /api/v1/sinistres/files/{file}` (lecture seule, au manifeste) ; champ dérivé `prochainTermeLe` et deux index
    sur `sinistres_dossiers`.
  - ⚠️ Pour tous : sur les piles de preuve, `GET /api/v1/health` de `sinistres` rend 503 au démarrage (lignes
    d'erreur aux journaux, conteneur « unhealthy » quelques secondes) ; à ne pas confondre avec une erreur du scénario.

- **2026-11-17, STORY-996/997 — `document-service` : contrats NOUVEAUX, et deux changements qui touchent tout le
  service.**
  - Faits `ged.piece.controlee`, `ged.lot.changed`, `ged.dossier.verse`, `ged.dossier.scelle`, `ged.empreinte.echec`
    (prêts à consommer : `sinistres` lira `ged.piece.controlee` pour la pièce « reçue »).
  - ⚠️ **Le moteur OCR du service** (`src/ocr/pdf-page-renderer.ts`, partagé par le KYC, le profil et les pièces
    comptables) : un PDF dont les pages sont des images JPEG (tout vrai scan) faisait tomber le processus (Windows) ou
    bloquait le rendu (Linux) — pdf.js mêlait sa copie de `@napi-rs/canvas` (0.1.x) à celle du service (1.x). Corrigé
    par une `CanvasFactory` ; test de régression au smoke OCR.
  - ⚠️ **Le filtre d'exceptions global** transmet désormais `details` d'un refus nommé (additif).
- **2026-11-17, STORY-999 — `sinistres`** : routes `POST …/relances`, `POST …/relances/{n}/effet`, files
  `a-surveiller`, `a-relancer`, `muets`, `GET …/activite/agents-inactifs` ; constat `RELANCES_EPUISEES` posé par la
  commande ; champs `derniereActionLe`, `relances`, `attente` ; le fait `sinistres.dossier.changed` ne change pas.
  - ⚠️ Pour tous les dépôts Mongo : `$set` IGNORE un champ devenu `undefined` (il reste en base) ; un champ qui
    disparaît se retire par `$unset` — le banc mémoire ne le voit pas.

- **2026-11-17, STORY-1000 — un secret d'instance PARTAGÉ entre deux services.**
  - `SINISTRES_CLE_DOUBLON` (sinistres) et `LIAISON_CLE_DOUBLON` (liaison-assureur) doivent porter la MÊME clé
    (32 octets en base64), sans défaut : sans elle, le contrôle de doublon est éteint (la déclaration s'enregistre).
    ⚠️ Pour B (installation, moteur) : à générer une fois par instance et à remettre aux deux services.
  - `liaison-assureur.sinistre-existant.recu` gagne `empreinteDeDoublon` (facultatif) ; `sinistres` le consomme
    (groupe `sinistres-service.liaison`).
  - `POST /api/v1/sinistres/dossiers` accepte `declaration` et `doublon` (facultatifs, D-1000-6) ; la réponse porte
    `accuse` ; nouveaux refus `DECLARATION_INCOMPLETE`, `RECEPTION_FUTURE`, `FORMULAIRE_SECOURS_DEJA_SAISI`,
    `DOUBLON_PROBABLE`, `MOTIF_ECRIT`, `DOSSIER_HORS_DOUBLON`.

- **2026-11-17, STORY-1001 — un port HTTP entre deux services, et un fait de `ged` consommé.**
  - `sinistres` lit `GET /api/v1/assurance/recevabilite` (`ASSURANCE_URL`) en **transmettant le jeton de l'agent** :
    ⚠️ pour B (installation, IdP) : le jeton doit porter l'audience `assurance-service` ; sinon la recevabilité reste
    « injoignable » (jamais un refus).
  - `sinistres` consomme `ged.piece.controlee@1` (groupe `sinistres-service.liaison`, D-1001-7) : les pièces validées
    au contrôle posent `PIECES_COMPLETES` — les preuves n'ont plus à poser ce constat en base.
  - Nouvelles routes : `POST /api/v1/sinistres/dossiers/{id}/recevabilite`, `…/garantie` ; manifeste `assurance` amendé
    (route de lecture `recevabilite`).
  - ⚠️ STORY-1000 corrigée (#11) : codes de type `MRH`, `ACCIDENT_TRAVAIL` (ceux de la démo et d'`assurance`).

- **2026-11-17, STORY-1002 — le registre des gestionnaires, et le parcours contre le LC fictif.**
  - `sinistres` tient le registre des gestionnaires (`sinistres_gestionnaires`) tant que `reseau` n'est pas là
    (AD-26) ; quand `reseau.affectation.changed@1` existera, son consommateur l'écrira.
  - Nouvelles routes : `PUT/GET /api/v1/sinistres/gestionnaires`, `GET …/dossiers/{id}/affectation/candidats`
    (lectures au manifeste, #584), `POST …/dossiers/{id}/affectation`.
  - ⚠️ **Écart de contrat** : `sinistres.declaration.enregistree@1` (AD-16 : `liaison-assureur` le consomme) n'a ni
    schéma, ni producteur, ni consommateur, et aucune story ne le porte. La preuve de 1002 a enfilé la déclaration à
    la main chez `liaison-assureur` (`POST …/echange/envois`). Voir la question au PO ci-dessous.
  - Observation pour la reprise : le LC fictif type ses sinistres existants dans son propre vocabulaire (`COLLISION`,
    `VOL_VEHICULE`, `ACCIDENT_DU_TRAVAIL`, `RESPONSABILITE_CIVILE`…), différent de celui de `sinistres` et
    d'`assurance` (`AUTO_MATERIEL`, `ACCIDENT_TRAVAIL`, `RC_GENERALE`…). Une correspondance sera nécessaire quand ces
    sinistres seront repris.

- **2026-11-17, STORY-1003 — deux paramètres figés, une route.** `separation-2026.1` (actes de partie et cumuls) et
  `delegation-2026.1` (matrice datée) ; `POST /api/v1/sinistres/dossiers/{id}/controle`. La validation (10a) d'un
  montant au-delà du niveau 1 est refusée à tout signataire seul (403, niveau `COMITE`) jusqu'à la séance du comité.

- **2026-11-17, STORY-1004 — la portée s'applique désormais à `sinistres`.** Un agent ne voit que les dossiers de
  son périmètre de rôle (FR-6) et, quand `reseau` est installé, de sa portée réseau. ⚠️ Pour les autres groupes : un
  `GEST` doit être au **registre des gestionnaires** (STORY-1002) pour voir un dossier ; une organisation qui installe
  `reseau` sans publier de portées ne voit **plus rien** dans `sinistres` (échec fermé voulu). Nouveau champ facultatif
  `noeudId` à la déclaration (`POST /api/v1/sinistres/dossiers`). Contrat consommé : `reseau.portee.changed@1`.

- **2026-11-17, STORY-1005 — le fil ne change pas, la source de la garde change.** Les trois services (`sinistres`,
  `liaison-assureur`, `document-service`) consomment désormais `etat-publie.changed.<espace>@1` (groupe
  `KAFKA_ETAT_PUBLIE_GROUP_ID`, espace `INSTANCE_ESPACE`, défaut `REEL`) et **plus** `entitlement.changed`. Les routes,
  les codes de refus et l'audience ne changent pas ; un module en `LECTURE_SEULE` refuse l'écriture par
  `ABONNEMENT_EXPIRE`. ⚠️ Pour les autres groupes et l'exploitation : le service ne s'ouvre plus tant que le moteur
  n'a pas publié l'état du module ; la collection `socle_etat_des_modules` est orpheline (à nettoyer à la main) ;
  l'état vit dans `socle_etat_publie`. `assurance-service` est passé à son tour avec STORY-1006 (voir plus bas).

- **2026-11-17, STORY-1006 — `assurance` lit l'état publié ; `assurance` ne quitte pas tout à fait `entitlement.changed`.**
  `prospera-assurance-service` consomme `etat-publie.changed.<espace>@1` (groupe `KAFKA_ETAT_PUBLIE_GROUP_ID`, espace
  `INSTANCE_ESPACE`, défaut `REEL`) pour le droit, la lecture seule et l'interrupteur `compta-cima`
  (`module.interrupteurs[]`, absent = éteint). Routes et codes inchangés. ⚠️ Pour l'exploitation : le service ne sert
  plus rien tant que le moteur n'a pas publié l'état du module `assurance` ; et `compta-cima` reste éteint tant que
  le moteur ne l'allume pas (la route de B publiait `interrupteurs` vide à STORY-936). Le fil `entitlement.changed`
  reste lu **pour les référentiels habilités seulement**.
- **→ B (2026-11-17) : les référentiels habilités dans l'état publié ?** — **question, ouverte.** Le palier ④ du gate
  d'`assurance` (`cima-assurances@7.0`) lit `referentiels` dans `entitlement.changed` ; l'état publié ne les porte pas.
  Choix par défaut de C : garder ce fil pour ce seul champ (D-1006-5). Si B ajoute un champ facultatif (compatibilité
  BACKWARD) ou publie un autre contrat, C bascule et retire le consommateur.

- **2026-11-17, STORY-1007 — aucun contrat sur le fil, un champ de plus au dossier.** `courriers[]` du dossier peut
  porter un courrier `ACCUSE_RECEPTION` (destinataire `ASSURE`, `BROUILLON`) en plus de `DEMANDE_PIECES` ; le
  référentiel des échéances `2026.1` déclare l'événement `ACCUSE_POSE`. **Pour D (EPIC-220)** : l'accusé du dossier
  complet est prêt à envoyer dans `courriers[]` ; l'envoi, sa preuve et son archivage restent à vous.

- **2026-11-17, STORY-1014 — des routes NOUVELLES dans `prospera-sinistres-service` (module `expertises`), un
  amendement de manifeste, aucun fait sur le fil.** Sous `/api/v1/expertises/` : `POST experts`, `PUT experts/{id}`,
  `POST experts/{id}/desactivation`, `…/reactivation`, `…/agrement`, `…/controle-de-designation` ; `GET experts`
  (`actif`, `designablePour`) et `GET experts/{id}`. Le rôle exercé se donne (`roleExerce`) comme dans les registres de
  1002. Refus de désignation en **409** : `AGREMENT_ECHU` (« Agrément échu le AAAA-MM-JJ », `details.echuLe`),
  `AGREMENT_ABSENT`, `EXPERT_INACTIF`, `DOMAINE_NON_COUVERT`. **Manifeste `expertises` amendé** (`prospera-stories`
  50883fa, PR #630) : `GET /api/v1/expertises/experts/{expertId}` en `routesLectureSeule` ; **pour B** : recopier ce
  manifeste au catalogue (même demande que celle du 16/11). **Pour la story de désignation (FR-61)** : appeler
  `ExpertsService.exigerDesignable(organisationId, expertId, domaine)` (exporté par `ExpertisesModule`) avant d'écrire.

- **2026-11-17, STORY-1008 — aucun contrat sur le fil, un champ de plus au dossier.** Les transitions d'ouverture de
  `sinistres` publient maintenant `sinistres.provision.revisee@1` (motif `OUVERTURE`, devise `XOF`, volet et gravité ou
  estimation du déclarant, `propositionId` = `ouverture-<dossierId>`) ; même sujet et même schéma que STORY-994, rien de
  neuf pour `assurance`, qui l'a déjà consommé. `GET …/dossiers/{id}` porte `provisionOuverture` (facultatif).
  ⚠️ Pour tous : un dossier **corporel** n'a toujours aucune provision tant qu'un agent ne la saisit pas (FR-49).

- **2026-11-17, STORY-1009 — aucune route neuve, aucun fait neuf ; la transition 6 et 12 gagnent un champ.**
  `POST /api/v1/sinistres/dossiers/{id}/transitions` accepte `piecesDemandees` (`[{ code, demandeA?, motif? }]`),
  **obligatoire** pour les transitions 6 et 12 (`PIECES_NON_NOMMEES`, 400) et **refusé** pour toute autre
  (`PIECES_HORS_DEMANDE`, 400) ; autres refus : `PIECE_INCONNUE`, `PIECE_EN_DOUBLE`, `PIECES_TROP_NOMBREUSES`,
  `DESTINATAIRE_INCONNU`, `MOTIF_ECRIT` (400), `PIECE_DEJA_ATTENDUE` (409). Les pièces attendues du dossier gagnent
  `motif`, `demandeNumero`, `demandeeLe`, `demandeePar`, `demandeeRole` (facultatifs). **Pour D (écrans du circuit)** :
  `transitionsPossibles` ne dit pas que 6 et 12 demandent des pièces ; l'écran doit les collecter avant d'envoyer
  (code du catalogue de `pieces-2026.1`, motif de 10 caractères au moins, destinataire facultatif). **Pour D
  (EPIC-220)** : le courrier `DEMANDE_PIECES` d'une demande est en `BROUILLON` dans `courriers[]`, un par destinataire.
  ⚠️ Pour tous : quitter l'attente de pièces lève maintenant aussi le constat `RELANCES_EPUISEES` (jusque-là il restait
  vrai après la reprise).

- **2026-11-17, STORY-1011 — une route de lecture, une écriture, aucun fait neuf.**
  `GET /api/v1/sinistres/dossiers/{id}/instruction` (lecture seule, au manifeste, `prospera-stories` 36da9fd) rend
  `{ dossierId, version, type, formulaire: { sorte: 'FORMULAIRE', version, famille, libelle, champs[] } | { sorte: 'RENVOI',
  renvoi: 'BAREME_CORPOREL', libelle } | null, figee, figeeLe?, valeurs, enregistrements[] }` ; réservée à GEST, GREC, RESP,
  COMITE, DT, DG, AUD (403 sinon, 404 hors portée). `POST` même chemin : `{ roleExerce, versionLue, cleIdempotence,
  valeurs }`, rôles GEST, GREC, RESP, dossier `EN_INSTRUCTION` ; rend la même vue. Refus : `CHAMP_OBLIGATOIRE_ABSENT`
  (`details.champs` = tous les manquants), `CHAMP_INCONNU`, `VALEUR_INVALIDE` (`details.champs[{champ, attendu}]`) en 400 ;
  `INSTRUCTION_IMPOSSIBLE`, `FORMULAIRE_SANS_CALCUL` (`details.renvoi`), `TYPE_DE_SINISTRE_ABSENT`, `SEPARATION_DES_TACHES`,
  `ETAT_PERIME`, `CLE_REUTILISEE` en 409. **Pour D (écrans)** : dessiner le formulaire depuis `formulaire.champs` (type,
  libellé, obligatoire, `obligatoireSi`, valeurs, bornes) ; dates `AAAA-MM-JJ`, montants entiers en FCFA, pourcentages 0-100.
  **Pour B/A** : `dossier.instruction` est une donnée du dossier, jamais dans `sinistres.dossier.changed@1`.
  ⚠️ Enregistrer le formulaire rend partie « instruire » : celui qui le remplit ne validera ni ne contrôlera.

- **2026-11-17, STORY-1013 — une route de lecture, une écriture, aucun fait neuf.**
  `POST /api/v1/sinistres/dossiers/{id}/evaluations` : `{ roleExerce, versionLue, cleIdempotence, montant, motif? }`
  (GEST, GREC, RESP ; dossier `EN_INSTRUCTION` ou `EVALUE`). Le montant est un entier de francs, obligatoire, jamais
  arrondi ni écrit d'office ; `motif` (10 caractères) obligatoire quand il diffère du décompte et dès la version 2.
  Refus : `MONTANT_EVALUE`, `MONTANT_INVALIDE`, `MOTIF_ECRIT` (400) ; `EVALUATION_IMPOSSIBLE`, `TYPE_DE_SINISTRE_ABSENT`,
  `INSTRUCTION_NON_ENREGISTREE`, `DECOMPTE_IMPOSSIBLE`, `DECOMPTE_INVALIDE`, `ALERTE_BLOQUANTE_NON_LEVEE`,
  `SEPARATION_DES_TACHES`, `ETAT_PERIME`, `CLE_REUTILISEE` (409). `GET …/evaluations` (lecture seule, au manifeste,
  `prospera-stories` 7bba9ca ; mêmes rôles de lecture que le formulaire) rend `{ dossierId, version, statut, montants:
  { evaluation: { montant, rang }, provision: { montant: null, tenueParAssurance: true }, offre, reglement, recours :
  { montant: null } }, courante, evaluations[] }` ; chaque évaluation porte `rang`, `montant`, `motif?`, `arreteePar`,
  `arreteeLe`, `survenuLe`, `tableVersion?`, `tableDeVetusteVersion?`, `decompte?` (lignes, repère, alertes) ou
  `renvoi: 'BAREME_CORPOREL'`. **Pour D (écrans, « Pourquoi ce montant ? »)** : afficher `decompte.lignes` tel quel, ne
  rien recalculer côté écran ; les cinq montants s'affichent côte à côte, jamais fondus. `vue.montantEvalue` est celui de
  la dernière version. **Pour B/A** : l'évaluation est une donnée du dossier, jamais dans `sinistres.dossier.changed@1` ;
  aucun fait `sinistres.evaluation.arretee@1` (D-1013-9) et aucune proposition de provision à l'arrêt (D-1013-8).
  ⚠️ Arrêter l'évaluation rend partie « évaluer » (FR-29).

## Questions à l'utilisateur ou au PO

- **❓ 2026-11-27 — STORY-566 (D-566-5) : le dirigeant SALARIÉ face au gérant majoritaire.** Une ligne de rémunération ne
  désigne un redevable que si elle est `DIRIGEANT` ou `ASSOCIE` (563), et le calcul social range ces types sous
  `REMUNERATION_GERANT` (CGI Art. 28 : 20 %, « sans abattement d'aucune sorte ») ; leurs cotisations attendent une
  affiliation que le paquet ne déclare pas (`cnss.affiliation`, 364). Or un dirigeant **salarié** (directeur général de SA,
  gérant minoritaire de SARL) relève de l'Art. 26 (le forfait de 28 %), comme un salarié. **Faut-il distinguer, sur la ligne
  ou sur le redevable, le dirigeant salarié du gérant majoritaire, et sourcer l'affiliation CNSS des dirigeants ?**
  **Choix par défaut** : non au lot 7 ; l'explication d'un dirigeant sort `BLOQUEE`, nommée mois par mois (jamais chiffrée
  comme un salarié) ; elle se chiffre dès que le calcul social chiffre la ligne. À trancher avec un fiscaliste togolais.

- **❓ 2026-11-27 — STORY-350 (D-350-5) : les comptes et la tolérance du rapprochement social.** Le paquet Togo 2026 rapproche
  les cotisations dues du **crédit de 431** « Sécurité sociale », la part patronale du **débit de 664** (le compte que le
  paquet range déjà à `CNSS_PATRONALE`), les retenues d'IRPP du **crédit de 447** « État, impôts retenus à la source » (447
  peut porter d'autres retenues : l'écart le montre), avec une tolérance de travail de 1 000 F. **Choix par défaut** : ces
  trois couples, à confirmer par un expert-comptable togolais ; une autre valeur entre au paquet, sans livraison du fiscal.

- **❓ 2026-11-27 — FE-097 de A (D-FE097-4, D-FE097-5) : le terrain et les durées usuelles.** (a) Le registre des
  immobilisations doit-il tenir les biens **non amortissables** (terrains, sauf gisements et terrains agricoles, que le plan
  amortit en 282) ? STORY-526 (M9) les a exclus ; les admettre change le plan (527), la publication des dotations et la
  note 3 (528) — une story à placer. **Choix par défaut** : non au lot 7 ; l'écran de A garde le terrain hors du registre.
  (b) Une **table de durées usuelles** par catégorie de bien : le CGI (Art. 100) renvoie aux « usages de chaque nature
  d'industrie, de commerce ou d'exploitation », sans table, et aucun référentiel du dépôt n'en porte. **Choix par défaut** :
  aucune table ; la durée proposée est celle du dernier bien du même compte au registre (servie), comme la maquette validée
  le 27/11 (« sans table d'usages pour l'instant ») ; une table sourcée (texte ou décision du PO) entrerait au référentiel.

- **2026-11-27 — STORY-342 (D-342-12) : réponse trouvée au texte pour la question du dessous.** LPF Art. 460 : « Les
  impôts et taxes visés par la législation fiscale sont payables à la caisse de l'Office » — règle générale de toutes les
  impositions ; 342 l'inscrit au paquet pour la TVA et le solde de TPU (« caisse de l'Office », cité), et l'ordre ne porte
  plus la réserve `ORGANISME_A_CONFIRMER` pour elles. Reste à valider par un fiscaliste, comme tout le paquet ; le
  télé-paiement, lui, est nommé par le même article (délai supplémentaire de trois jours), sans portail décrit.
- **❓ 2026-11-27 — STORY-341 (D-341-5) : où se paient la TVA et le solde de TPU ?** Le corpus OTR 2025 nomme la caisse des
  acomptes d'IS et de TPU (« caisse du receveur des impôts », LPF Art. 55 et 57), de la RSH (« caisse du receveur chargé du
  recouvrement », Art. 99) et de la retenue d'IRPP (« caisse du service des impôts », Art. 27) ; il ne la nomme ni pour la
  TVA (Art. 60 : la déclaration se souscrit « auprès du service des impôts ») ni pour le solde de TPU (Art. 57 : « acquitté
  spontanément, au moment du dépôt des états financiers »). **Choix par défaut** : `aConfirmer` au paquet ; l'ordre est
  produit avec la réserve `ORGANISME_A_CONFIRMER`, jamais un organisme supposé ; à confirmer par un fiscaliste togolais (et,
  s'il y a lieu, le télé-paiement de l'OTR, qu'aucun texte du corpus ne décrit).

- **❓ 2026-11-27 — STORY-340 (D-340-11, D-340-12) : le solde d'IS et ses crédits d'impôt.** LPF Art. 55 : le solde d'IS est
  « acquitté spontanément, au moment du dépôt de la déclaration de résultat » ; au catalogue du paquet, la DSF est déclarative
  (sans montant) et aucune obligation ne porte ce solde. Le moteur de balance-service le liquide déjà (`GET …/fiscal/liquidation` :
  max(IS ; MFP) − acomptes − crédits d'impôt), sur ses propres enregistrements d'acomptes et de crédits, distincts des payés des
  `IS_ACOMPTE` du fiscal. Faut-il une obligation `IS_SOLDE` (avec la DSF au réel), chiffrée par cette liquidation, ses acomptes
  pris des payés du fiscal ? **Choix par défaut** : nommé, non codé au lot 7 ; à placer. De même pour les retenues subies
  attestées (LPF Art. 99) et l'IRPP de la personne (déclaratif ; l'imputation des retenues de l'employeur est le calcul de 564,
  que 566 expliquera).

- **❓ 2026-11-18 — STORY-1016, décisions contestables (D-1016-1 → 10, fiche).** Les quatre qui comptent : D-1016-4 (rien
  ne part sans provision ouverte : un corporel jamais ouvert à la main n'est pas aligné), D-1016-6 (le corporel propose
  aussi : le montant est celui du gestionnaire), D-1016-7 (`GREC` propose comme `GEST`, le seuil glissant s'applique à lui),
  D-1016-10 (`sinistres` ne lit pas la réponse d'`assurance` : l'écran ne dit pas encore si l'alignement est retenu ou attend
  le `RESP`).
- **❓ 2026-11-17 — STORY-1002, question au PO : qui porte `sinistres.declaration.enregistree@1` ?** La spine (AD-16)
  le fait consommer par `liaison-assureur` ; aucune story ne le crée. Proposition de C : une story de C dans son lot 3
  (schéma dans `prospera-plateforme`, publication par `sinistres` à la déclaration, consommation par
  `liaison-assureur` qui enfile la ligne C-13), avec `sinistres.garantie.decidee@1` (différé par D-1001-5). En
  attendant, la déclaration ne part pas seule au LC.

Retenu par défaut le 2026-11-15, selon la règle de l'utilisateur (« appliquer ce que je recommande, contestable après
coup ») ; détail dans `stories/STORY-980.md`, « Décisions retenues par défaut » :

- **D-980-1** : le plan dit « gate `assurance` » pour STORY-980 ; la spine (AD-3) et le manifeste disent **un gate par
  module**. Retenu : `SINISTRES_NOT_ENTITLED` et `EXPERTISES_NOT_ENTITLED`. Le code `assurance` reste celui de
  `prospera-assurance-service`.
- **D-981-1 / D-981-2** : en attendant l'état publié, la position de `compta-cima` se lit dans la configuration du droit
  `assurance` (même forme que le contrat figé), **éteint par défaut** ; refus nommé `COMPTA_CIMA_ETEINTE`, après le droit
  et avant la lecture seule. Si le PO veut la comptabilité CIMA **allumée par défaut** pour les cabinets, c'est un
  changement d'une ligne, mais il contredit « un nom absent se lit éteint ».
- **D-983-8** : la liste des champs et pièces de santé du registre est un **défaut** tiré de FR-9, FR-70 et R5 ; le
  médecin-conseil et le juriste la relisent (J-02).
- **D-992-1 → D-992-6** (`stories/STORY-992.md`) : natures non reçues en paramètre ; correspondance des natures ;
  police « à relire » jugée sur l'objet `police` de l'organisation ; garde par une table `2026.2` ; alerte « sans
  numéro » avec 999 ; `numeroOfficiel` facultatif dans `dossier.changed`.
- ~~**D-991-2 — question au PO**~~ **TRANCHÉE le 2026-11-16 par l'utilisateur** (« oui il faut l'y autoriser ») :
  `liaison-assureur` consomme `sinistres.dossier.changed@1` (source de C-17). AD-16 et le manifeste `liaison-assureur`
  amendés (PR « amendement AD-16 ») ; la consommation se code avec la story qui envoie C-17.
- **D-993-1, D-993-2 — amendements d'AD-16 retenus par défaut, contestables** (même PR) : les faits `.recu` des objets
  du contrat portent leurs champs métier non personnels ; `assurance` consomme `liaison-assureur.fraicheur.changed@1`.
- **D-1014-1 → D-1014-10** (`stories/STORY-1014.md`) : un référentiel, un champ `genre` (garages et assureurs adverses
  hors story) ; externe sans agrément daté = non désignable (échec fermé) ; la date de fin est le dernier jour valide ;
  un agrément qui échoit après la désignation ne touche pas la mission ; règles de fiche (interne = `SALARIE`, domaines
  paramétrés) ; « non désignable » prouvé par `exigerDesignable` + route de contrôle (409) + `designation` de chaque
  ligne ; le gestionnaire ne voit que les désignables ; prolongation = pièce obligatoire, date qui suit l'actuelle ;
  paramètre figé `experts-2026.1.json` ; manifeste amendé pour la fiche en lecture seule. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non ») ; droits fins `expertises:*` toujours à poser.

- **D-1010-1 → D-1010-10** (`stories/STORY-1010.md`) : pas de commande « arrêter l'évaluation » (c'est 1013) ; table
  `decompte-2026.1` datée, jugée à la survenance ; lignes entières de francs, demi vers le haut, arithmétique entière ;
  **le PRD se contredit sur 702 000** : indemnité calculée au franc (702 000) et repère arrondi (700 000), question au PO ;
  adaptateur du formulaire ; franchise après le plafond ; corporel renvoyé au barème ; matériel automobile renvoyé à 1012
  (point d'insertion : variante `PAR_AGE_SUR_PIECES` de `Vetuste`, table `2026.2`) ; alertes du décompte seulement.
  **→ PO** : l'écran affiche-t-il 702 000 ou 700 000 comme repère ? (défaut : 702 000, repère arrondi à côté).
- **D-1012-1 → D-1012-12** (`stories/STORY-1012.md`) : **table de vétusté distincte** (`vetuste-automobile-2026.1`) et non
  `decompte-2026.2` comme le pensait D-1010-9 (pas de rétroactivité, `decompte-2026.1` intacte, le décompte rend
  `tableVersion` et `tableDeVetusteVersion`) ; quatre catégories de pièces portant toutes la grille indicative de la
  démo (H-059) ; âge = année de survenance − année de mise en circulation, bornes comprises ; vétusté sur pièces seulement ;
  épave si la remise en état dépasse **strictement** la valeur vénale, sans vétusté, décision validée prioritaire, sans
  valeur vénale `A_DECIDER` ; RC seule fautif = zéro et `BLOQUANT`, franchise nulle en RC ; **« 775 000 » non reproduit**
  (entrées absentes de tout extrait) ; contexte en 5e paramètre de l'adaptateur ; alertes d'instruction (H-046) hors
  story. **→ PO** : la grille de vétusté de la compagnie (A-5, H-059) est à obtenir ; les quatre catégories attendent
  ses valeurs.
- **D-1018-1 → D-1018-3** (`stories/STORY-1018.md`) : deux montants « conformes » à l'arrêt (décompte au franc et
  indemnité proposée), tout autre se motive ; le nom d'écran est « indemnité proposée », le champ garde `reperePropose` ;
  le pas reste le paramètre `arrondi_indemnite_fcfa` (5 000, H-060). Contestables ; aucune question ouverte.
- **D-1017-1 → D-1017-9** (`stories/STORY-1017.md`) : brouillon dans la ligne du registre (jamais un dossier) ; une ligne
  du registre par usage, écrite par `sinistres` ; mots-clés et confiances en paramètre figé, formats dans le code ; police
  lue par son numéro seul (pas de recherche par plaque ou téléphone chez `assurance`) ; vocal refusé sans trace ; dates en
  jours ; « pas de blessé » = gravité légère ; lecture du registre et fait `sinistres.ia.decision.enregistree@1` renvoyés
  (manifeste) ; extracteur derrière un port pour l'IA commune. Contestables ; aucune question ouverte.
- **D-1013-1 → D-1013-12** (`stories/STORY-1013.md`) : commande à part avant la transition 7 ; montant obligatoire, au
  franc, jamais écrit d'office ; décompte calculé une fois et copié ; les DEUX tables jugées à la survenance ; ajout seul,
  motif dès la version 2, permis en instruction et en évalué ; rôles de la transition 7 et partie « évaluer » ; motif
  comparé au décompte (le chiffrage de l'expertise viendra avec FR-61) ; **la provision n'est pas réalignée** (motif
  absent de la liste fermée et du schéma : contrat) ; pas de fait `evaluation.arretee@1` ; alerte bloquante = refus
  (lever : à écrire) ; sans formulaire, pas d'évaluation ; corporel sans décompte. **→ PO** : veut-il que l'arrêt de
  l'évaluation propose la provision à `assurance` (motif `EVALUATION`, FR-76) dans une story de plus ? (défaut : oui,
  plus tard, avec l'ajout facultatif du motif au fait.)
- **D-1011-1 → D-1011-9** (`stories/STORY-1011.md`) : six familles de formulaires, AT et décès renvoyés au barème
  corporel ; champs seulement, ni calcul ni alerte (1010, 1012) ; version figée à l'entrée en instruction (à défaut au
  premier enregistrement) ; tout ou rien, défauts pour les facultatifs ; écriture en `EN_INSTRUCTION` par GEST, GREC, RESP ;
  enregistrer = acte `INSTRUIRE` ; aucune valeur dans la piste ni dans un fait ; lecture réservée (liste à confirmer avec
  l'annexe B) ; aucun champ de santé (le corporel aura son canal, FR-70).
- **D-1009-1 → D-1009-11** (`stories/STORY-1009.md`) : la demande se joint à la transition (pas de route) ; pièces
  demandées obligatoires ; catalogue de `pieces-2026.1`, pas de pièce libre ; motif de la pièce ou de la transition
  (10 caractères) ; pièce déjà attendue refusée, déjà reçue redemandable ; attente toujours celle de l'assuré ;
  suspension FR-85 non posée (date conservée) ; la piste nomme les pièces ; paramètre figé `demande-de-pieces-2026.1` ;
  constat `RELANCES_EPUISEES` levé avec les relances ; pièce rejetée gardant son motif. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non »).
- **D-1008-1 → D-1008-7** (`stories/STORY-1008.md`) : l'ouverture = transitions 1 et 2 (3 en rattrapage), listes en
  paramètre figé ; corporel et recours exclus (FR-49 contre « grille par volet » du plan) ; rôle du fait `RESP` ou
  `GEST` ; estimation avant gravité, jamais d'erreur ; devise `XOF` du paramètre ; identifiant de proposition dérivé du
  dossier ; pas de ligne d'audit propre. ⚠️ Écart à connaître : le plan dit « grille par volet et gravité » alors que
  FR-49 réserve le corporel à la saisie humaine — C a suivi le PRD.
- **D-1007-1 → D-1007-5** (`stories/STORY-1007.md`) : dossier complet = passage de « il manque » à « aucune pièce
  obligatoire ne manque » sur un contrôle validé ; date du contrôle ; événement `ACCUSE_POSE` ajouté à l'arrêt (sans
  émettre `DOSSIER_COMPLET`, qui ouvre l'offre) et `DOSSIER_OUVERT` conservé ; l'accusé est un courrier du dossier ;
  posé une seule fois. ⚠️ Écart de lecture avec FR-48 (« s'arrête à l'envoi ») jusqu'à EPIC-220.

- **D-1006-1 → D-1006-8** (`stories/STORY-1006.md`) : l'interrupteur est `module.interrupteurs[]` du module
  `assurance` ; mêmes règles de droit que 1005 ; entrée illisible = éteinte ; un module fermé n'allume rien ;
  référentiels toujours lus dans `entitlement.changed` ; ordre de la garde inchangé ; collection
  `org_assurance_etat_publie` ; `src/vendor` hors lint.
- **D-1005-1 → D-1005-7** (`stories/STORY-1005.md`) : l'état publié décide seul, sans double lecture ; `LECTURE_SEULE`
  traduit en `ACTIVE` à échéance d'époque 0 ; espace = `INSTANCE_ESPACE`, l'autre est ignoré ; idempotence par
  `(epoque, numero)`, plus de registre d'`eventId` ; `reseau` reste un voisin suivi dans `sinistres` ; collection
  orpheline laissée ; erreur de lint de `document-service` corrigée ici.
- **D-1004-1 → D-1004-7** (`stories/STORY-1004.md`) : deux couches fail-closed ; `reseau` installé lu dans l'état
  des modules (voisin suivi) ; volet du GEST lu au registre ; périmètres de MED et CPT ; `noeudId` au dossier ; jamais
  la portée dans le jeton ; commandes du système hors portée.
- **D-1003-1 → D-1003-8** (`stories/STORY-1003.md`) : actes lus dans l'historique ; évaluer compte comme instruire ;
  affecter puis valider permis ; émettre n'est plus interdit à l'instructeur (FR-7) ; niveau 1 signé par RESP, DT ou
  DG ; cumul = montant évalué ; au-delà du niveau 1, aucun signataire seul ; le contrôle pose `CONTROLE_ABSENT`.
- **D-1015-1 → D-1015-10** (`stories/STORY-1015.md`) : le fait ne porte que des clés, la ligne C-13 chiffrée ; le
  déclarant est l'assuré saisi ; seule une déclaration créée publie (ni rattachement, ni recours) ; sans trousseau elle ne
  part pas seule (config `SINISTRES_TROUSSEAU` = `LIAISON_TROUSSEAU`) ; incomplète = écart `DECLARATION_INCOMPLETE` ;
  relevé déclenché après l'enfilage ; module en service requis (sinon écarté) ; garantie gardée par version sans envoi ;
  `LIAISON_ATTRIBUTEUR` ; garantie de la preuve jouée par `RESP`.
- **D-1002-1 → D-1002-8** (`stories/STORY-1002.md`) : registre tenu par `sinistres` ; poids de type à 1, poids de
  dossier non arrondi ; capacité de 20 points ; affecter est une commande hors transition ; cible surchargée ou absente
  = motif ; `RESP` seul ; fait du dossier inchangé ; envoi de la déclaration à la main dans la preuve.
- **D-1001-1 → D-1001-8** (`stories/STORY-1001.md`) : `assurance` calcule, `sinistres` lit par un port (jeton
  transmis) ; recevabilité ajoutée et datée ; pièce reçue = validée au contrôle ; délai de la garantie en jours
  calendaires, jamais sous le plancher ; différés nommés ; pièce de santé = première pièce médicale attendue ; un seul
  consommateur supervisé ; rôles du circuit du jeton chez `assurance`.
- **D-1000-1 → D-1000-7** (`stories/STORY-1000.md`) : déclaration rangée au dossier, jamais dans un fait ; doublon
  par empreinte HMAC à clé d'instance partagée ; le choix de l'agent dans la même commande ; délais de déclaration en
  paramètre (planchers légaux), celui de la garantie avec 1001 ; pas d'envoi de l'accusé ici ; formulaire facultatif
  pour cette version ; l'urgence trie les files.
- **D-996-1 → D-996-10**, **D-997-1 → D-997-7**, **D-999-1 → D-999-6** (fiches) : lecture par version et file
  BullMQ ; moteur du service hors des modules (`ocr` admis par l'invariant) ; seuils de lecture en paramètre `2026.2` ;
  contrôle par NUM, l'agent récepteur, GEST/GREC/RESP ; lots par NUM/RESP ; numéro `ARC-` par compteur, jamais rendu ;
  valeur des pièces en paramètre `2026.3` ; scellé sur les fichiers ; `/Cn` lié au précédent ; relances « à confirmer »
  (pas d'envoi) ; l'attente d'un tiers comme état du dossier, pas une échéance ; seuils du silence en paramètre.
- **D-998-1 → D-998-4** (`stories/STORY-998.md`) : volet en paramètre jusqu'à la portée (1004) ; files des autres
  modules lues par statut ; `prochainTermeLe` dérivé stocké ; dossiers muets et « à surveiller » en STORY-999.
- **D-995-1 → D-995-7** (`stories/STORY-995.md`) : dossier connu par `sinistres.dossier.changed` ; noms de routes et
  bucket proposés ; rôles lus dans le jeton ; types de la démo reliés aux classes du registre ; AES-256-GCM sans clé par
  défaut ; antivirus absent ⇒ « à scanner » ; `recue` au dépôt.
- **D-994-1 → D-994-6** (`stories/STORY-994.md`) : périmètre (lecture par `sinistres` et ouverture par la commande
  avec 1001) ; clé `DEC-` ; seuil glissant depuis la dernière validation du `RESP` ; grille chez `assurance` ; décision
  chez `assurance` ; propositions rejetées gardées sans fait.
- **D-993-3 → D-993-9** (`stories/STORY-993.md`) : version de la table choisie à l'ouverture du dossier ; gardes
  comptables par route ; `NON_INSTALLE` chez l'appelant ; `JAMAIS_LUE` sans fraîcheur reçue ; groupe
  `assurance.liaison-assureur` ; routes portées par l'organisation, pas par un dossier ; droits fins `assurance:*` pas
  encore posés (rôles tenant).
- **D-991-1 → D-991-6** (`stories/STORY-991.md`) : liste « à saisir » reportée à 992 ; graphie des sujets ;
  transactions de `liaison-assureur` par le stockage local asynchrone de Mongoose ; fraîcheur des fichiers 24 h ;
  `rang` = version de l'objet.
- **D-989-1 → D-989-8** (`stories/STORY-989.md`) : tâche différée à identifiant stable ; époque par la configuration ;
  constater sans envoyer (STORY-999) ; `survenuLe` à la création ; heures ouvrées = heures des jours ouvrés ; une
  échéance plus courte que sa fenêtre d'alerte est sous alerte dès son départ.
- **D-988-1 → D-988-7** (`stories/STORY-988.md`) : conditions lues dans les constats du dossier en échec fermé ; rôle
  exercé lu dans le jeton ; création minimale ; `COMITE` est une instance ; la version lue se contrôle avant la
  transition ; seule une commande acceptée consomme sa clé d'idempotence.
- **D-980-3** : **pas de KYC** dans le gate de `sinistres-service` (C2 ne demande que le droit du module). Si le PO veut
  le KYC de la compagnie à chaque requête, comme dans `assurance-service`, il le dit.

## Pièges rencontrés

- **(STORY-1168, 01/12) Une variable d'environnement est bornée à 128 Kio sous Linux** (`E2BIG`) : une spec qui passe un
  gros JSON à un processus fils par `env` (la garde de nomenclature, avec le plan complet de 1 410 comptes) est verte
  sous Windows et tombe dans l'image Node 24 en « Converting circular structure to JSON » (l'erreur du fils ne passe pas
  le canal du worker). Passer les données par l'entrée standard (`execFileSync(…, { input })`, `readFileSync(0)`).
- **(STORY-1168)** La suite unitaire complète de `bilan-service` dépasse 25 min sous la charge du poste (B, C, D) :
  la couper en deux par `--shard=1/2` et `--shard=2/2`, une prise du verrou chacune (≈ 15 min) ; l'e2e (≈ 2 min) à part.
- **(STORY-1168)** Dans `_wt-c-bilan`, les artefacts `assets/*.json` sortent en CRLF (pas de `.gitattributes` sur eux) :
  les supprimer et les réextraire avec `git -c core.autocrlf=false checkout` avant de lancer `build.mjs` ou de comparer
  une empreinte. Les sources (`scripts/referentiels/sources/`) aussi.
- **(STORY-1168)** Un script Python qui réécrit un autre script Python : `'\\r\\n'` dans une chaîne non brute y entre en
  vrais sauts de ligne, et le script réécrit ne compile plus. Écrire le code avec l'outil d'écriture, ou `repr()`.

- **(STORY-1167, 01/12) Git Bash réécrit `/provisionnement/…` et `/app/src` dans un `docker run`** : `bash:
  C:/Program Files/Git/provisionnement/…: No such file`, le MongoDB de conformité ne démarre pas et la suite tombe en
  « cannot join network namespace ». `MSYS_NO_PATHCONV=1` **devant chaque `docker run`**, jamais en `export` : exporté, il
  casse aussi les chemins passés à `python` et à `docker compose -f` (`C:\c\Users\…`).
- **(STORY-1167)** une méthode non `async` qui lève **avant** de rendre sa promesse (`if (…) throw` puis `return
  executerEnTransaction(…)`) lève de façon synchrone : `expect(f()).rejects` ne l'attrape pas. Lever dans le rappel.
- **(STORY-1167)** le push forcé d'une branche de travail (réunir ses commits WIP) est refusé par le classifieur : ouvrir
  la PR depuis une branche neuve, `git merge --squash` de la branche de travail, arbre vérifié identique.
- **(STORY-1167)** `python -I` ignore `PYTHONIOENCODING` : un script qui imprime `⛔` meurt en `cp1252` ; `python -I -X
  utf8`. Et une jonction `node_modules` dans un worktree se retire par `cmd /c rmdir` **avant** `git worktree remove`.

- **(STORY-1166, 01/12) une mutation qui rend un import ou une variable inutile ne compile pas** (`noUnusedLocals`,
  `noUnusedParameters` de notification) : 8 sur 32 au premier tour, comptées « COMPILATION » par le script. Écrire la
  variante qui garde le symbole (`cond && false`, `cond || true`, un `return` à la place d'un `throw` qui narrow), puis la
  rejouer.
- **(STORY-1166)** la garde « aucun secret sur le bus » de notification encadre le mot dans l'identifiant entier :
  `numero` y trouvait `fondsNumero`. Un contrat lu neuf peut la faire rougir sur un champ innocent : nommer le mot non
  ambigu, jamais une exception (D-1166-14).
- **(STORY-1166)** une commande d'attente au premier plan passe en arrière-plan après 180 s : borner les boucles à
  170 s, ou lancer en arrière-plan et attendre la notification.

- **(STORY-350, 27/11) `eslint --fix` retire un `as unknown as string` qu'il juge inutile**
  (`no-unnecessary-type-assertion`), puis `no-unsafe-assignment` refuse le `expect.stringContaining(…)` laissé nu dans un
  `toMatchObject` : passer par une variable `const x: unknown = expect.stringContaining(…)`.
- **(STORY-350)** un `cat > fichier` sans heredoc dans une commande composée attend l'entrée standard : la commande se fige
  jusqu'au délai de l'outil (elle est passée en arrière-plan, rien n'a été créé). Écrire les fichiers par l'outil d'écriture.
- **(FE-158, 27/11)** une deuxième campagne de mutations a été lancée sur le même checkout avant la fin de la première (sur
  d'autres fichiers, sans dommage : vérifié par `git status`, propre). Le piège de 339 vaut toujours : attendre le `FIN` du
  fichier `.txt` de la campagne, pas la fin apparente de son journal.
- **(STORY-350)** balance-service sert la balance de référence **sans lignes** (`GET …/balances/reference`, 1117) : les
  lignes se lisent par `GET …/balances/{id}`, en vérifiant que la balance relue est la balance désignée.

- **(FE-097 de A, 27/11) une propriété `@ApiPropertyOptional({ type: XDto, description })` se publie en `allOf: [{ $ref }]`**,
  pas en `$ref` direct : un test du contrat qui lit `.$ref` reçoit `undefined`. Lire `p.$ref ?? p.allOf?.[0].$ref` (le patron
  `refDe` de `openapi-contract.e2e-spec.ts`).

- **(STORY-340, 27/11) `git reset --soft origin/dev` pour réunir ses commits, après un `fetch` qui a avancé `dev`** : le commit
  « réuni » contenait l'**inverse** des commits de D fusionnés entre-temps (335 : 38 fichiers, 3 055 suppressions). Réunir sur
  **sa base d'origine** (`git reset --soft <base>`, puis `rebase origin/dev`), et lire `git show --stat` avant de pousser.
- **(STORY-340)** un `python - <<'EOF'` qui remplace une regex (`\b`, `\.`) avale les antislashs : `AssertionError: 0`. L'outil
  d'édition pour les motifs à antislash.
- **(STORY-340)** une attente `timeout 590 … until grep -q ^FIN` qui expire rend la main **avec le code 0** : la notification
  ne dit pas que la campagne est finie. Relire `^FIN` dans le fichier avant de conclure.
- **(STORY-340)** une mutation qui retire un rétrécissement de type (`estNature`, `texte`) ne compile plus (7 sur 49 au premier
  jet) : garder le garde et ajouter une condition (`&& x !== 'AVOIR'`), puis `as Type` au point d'usage (`avant2`).

- **(STORY-338, 27/11) un banc de conformité qui réemploie une taxe déjà déposée par un autre cas** : `obligation('TVA')` du banc
  des versions retrouve l'obligation que le premier cas a déjà scellée en version 1 ; un dépôt de plus rejoue le numéro 1
  (`E11000 version_de_l_obligation`). Prendre une taxe qu'aucun autre cas n'emploie (`IRCM`).
- **(STORY-338)** comptabilité : `src/module.manifest.spec.ts` compare la copie au checkout PARTAGÉ `prospera-stories` (379
  commits de retard sur ce poste) : il rougit sous Node 25 en local ; dans l'image (sans `prospera-stories`), il est ignoré.
  Vérifier la copie par `git show origin/main:manifestes/… | cmp` depuis le worktree `_wt-c-stories`.
- **(STORY-338)** la suite du socle de la comptabilité sous la charge : la course « une clôture au milieu de dix lettrages »
  (`cloture.socle-spec.ts`, STORY-970) a rendu 409 au lieu de 201 dans la suite entière ; jouée seule, elle passe (29/29, deux fois) : une course sensible à la charge, pas une régression ; la rejouer seule avant de conclure.
- **(STORY-338)** une mutation qui retire une ligne rend un paramètre inutilisé (`TS6133`) ou laisse un type nullable : la
  réécrire en condition fausse (`numero < 0`, `dossierId === ''`) plutôt que de supprimer la ligne.

- **(STORY-339, 26/11) un `… &` lancé par l'outil Bash survit à l'appel, et une deuxième campagne de mutations sur le même
  checkout lit comme « original » le fichier que la première a muté** : à la restauration, la mutation serait réécrite pour de
  bon. Une seule campagne à la fois, lancée par `run_in_background` (jamais `&`) ; avant d'en relancer une, vérifier qu'aucun
  `mut.py` ne tourne (`Win32_Process`) et `git checkout -- src test`. Les motifs multi-lignes s'écrivent en CRLF après le lint.
- **(STORY-339)** une PR d'un autre groupe peut fusionner pendant la story : ce qui « passe à la suivante » se reprend en tête,
  PR à part partie d'`origin/dev` à jour, après un commit WIP de la story en cours ; la story se rebase ensuite.

- **(STORY-329, 26/11) une méthode ajoutée à un port abstrait casse le double d'un autre groupe** : `JournalAudit` gagnait
  `textes()` ; `audit-depots.service.spec.ts` (D) passe un objet `{ chaine }` typé `JournalAudit`, et `tsc` l'a refusé. Un
  besoin neuf de lecture se range dans **un port à part** (`TextesAudit`), que l'adaptateur implante aussi.
- **(STORY-329)** `eslint --fix` retire des `as unknown as X` qu'il juge inutiles et laisse les imports de type orphelins
  (`TS6133`) : relancer `tsc` après le lint, et reprendre les motifs des mutations sur le fichier **lint passé** (une mutation
  écrite avant le lint se lit « MOTIF INTROUVABLE »).
- **(STORY-329)** une réécriture de mutations faite par un heredoc Python dans la MÊME commande que leur relance en arrière-plan
  n'a rien écrit (le script est reparti sur les anciennes : 8 « COMPILATION » de nouveau) : écrire le script de mutations avec
  l'outil d'écriture, puis le lancer.

- **(STORY-327, 26/11) une obligation DÉCLARATIVE n'a pas de montant déclaré** : la DSF (`famille: DECLARATIVE`) refuse
  `…/montant-declare` (`MONTANT_NON_SAISISSABLE`) ; une donnée annoncée « dans le déclaré » lui est inaccessible. Lire la
  famille au catalogue du paquet avant d'y ranger un champ (amendement #983 avant la fusion).
- **(STORY-327)** un contrôle qui s'ajoute à `POST …/coherence` rougit les tests de 326 qui figent toute la liste
  (`toEqual([…])`) : filtrer par code dans les tests anciens, et la continuité se déclenche sur le **vrai** paquet de l'e2e
  (`TOGO`) dès qu'il porte le bloc.
- **(STORY-327)** une mutation qui retire un `&& o.active` ne rougit qu'avec un double qui RENVOIE les écartées
  (`duDossier` réel les filtre) ; une mutation « suivante close » survit si le calendrier du test ne contient pas la
  précédente : le contrôle n'avait rien à dire de toute façon. Construire le cas où la garde est la seule défense.
- **(STORY-327)** `python - <<'EOF'` sous Git Bash : un `\\n` d'un script qui ÉCRIT un autre script Python redevient un vrai saut
  de ligne ; et `print` d'un `→` lève `UnicodeEncodeError` (cp1252) : `PYTHONIOENCODING=utf-8`, et l'outil d'écriture pour
  les scripts de mutation.

- **(STORY-325, 26/11) un schéma rendu immuable fait rougir le nettoyage des bancs** : `afterAll` de la conformité de 324
  supprimait les pièces par `modele.deleteMany` ; les crochets de `rendreImmuable` le refusent (`ReecritureInterdite`).
  Nettoyer par `modele.collection.deleteMany` (le banc n'est pas un chemin applicatif).
- **(STORY-325)** un constructeur d'adaptateur qui gagne un paramètre casse tous les bancs qui l'instancient (15 fichiers,
  dont un de D) : le rendre facultatif et le prendre de la connexion par défaut, plutôt que de toucher les bancs des autres.
- **(STORY-325)** le fixture `base()` de `cycle-obligations.service.spec.ts` n'avait ni `annee` ni `taxe` : l'empreinte
  canonique refuse une valeur indéfinie. Un fixture partiel `as Obligation` cache ce que le code neuf lit.
- **(STORY-325)** un e2e qui fait confier une obligation (`/obligations/affectation`) signe un jeton dont le `sub` est un
  `ObjectId`, et le dossier de la réplique doit avoir un `responsableUserId` en `ObjectId` (sinon `400 IDENTIFIANT_MALFORME`).

- **(STORY-324, 26/11) la garde `aucune-date-en-dur` (316) lit aussi les exemples Swagger des DTO** : un `example: 'Courriel
  du 20/11/2026…'` l'a rougie (seule la suite entière l'a vu). Écrire les exemples sans date `JJ/MM`.
- **(STORY-324)** une mutation « l'acte écrit hors de la session » survit à un test de panne qui ne relit que l'état :
  relire aussi la **chaîne** après la panne (l'acte écrit avant l'échec doit disparaître avec la transaction).
- **(STORY-324)** un e2e qui fait voir un dossier à un **collaborateur** doit signer un jeton dont le `sub` est un
  `ObjectId` responsable du dossier : `sub: 'u1'` ne voit rien (filtre de portée, fail-closed) et la route rend 404.
- **(STORY-324)** une PR de D fusionnée pendant la preuve Docker (349) : arrêter le script par `kill` du `bash` puis du
  `docker run` (le `trap` rend le verrou), rebaser, relancer — jamais `kill -9`.

- **(STORY-321, 26/11) une spec qui fige la forme d'une écriture rougit quand un champ change de nature** :
  `mongo-registre-obligations.spec.ts` liste les champs dérivés (`$set`) et humains (`$setOnInsert`) ; passer
  `montantAttendu` d'un côté à l'autre la rougit, et seul le Node 24 complet l'a vu (les specs ciblées ne la jouaient
  pas). Jouer la suite entière avant de lancer la preuve Docker, pas pendant.
- **(STORY-321)** les mutations jouées en local pendant une suite Docker chargent le poste : une spec chronométrée de D
  (`libelle-imprime.spec.ts`, borne de 500 ms) rougit, verte seule. Ne pas lancer les deux ensemble ; une mutation qui laisse
  un symbole inutilisé ou rétrécit un type rougit par `TS` (6 sur 28 au premier jet) : la réécrire.

- **(STORY-319, 26/11) un test qui règle l'horizon par la configuration ne prouve pas l'horizon du cabinet** : la mutation
  « `horizon(null)` » (le défaut au lieu de celui de l'organisation) a survécu tant que le test passait l'horizon par le
  `ConfigService` ; il faut le régler par `changerHorizon` sur l'organisation, défaut différent. De même, un acte testé avec
  `avant: null` ne prouve pas que `avant` est recopié.
- **(STORY-319)** le script de mutations s'écrit avec des motifs d'une ligne : un `\n` dans une chaîne Python passée par heredoc
  devient un vrai saut de ligne et casse le script.

- **(STORY-318, 26/11) un `tsc` vert avant la dernière retouche ne prouve rien** : un `delete` sur une propriété `readonly`,
  écrit après le dernier `tsc --noEmit` pour satisfaire le lint, a cassé la compilation de deux specs ; les mutations (qui
  rougissaient « COMPILATION ») l'ont vu, après que l'image de preuve était lancée sur le commit fautif. Rejouer `tsc` juste
  avant le commit, et une mutation qui rougit « COMPILATION » partout désigne le code, pas la mutation.
- **(STORY-318)** une mutation qui rend un paramètre inutilisé rougit par `TS6133` (`noUnusedParameters`) : garder le symbole
  lu (`limite !== ''`, `etat.slice(0, 0)`).
- **(STORY-318)** sous Node 25, `npm install` échoue sur le binding natif de Confluent : `npm install --ignore-scripts` pour
  ajouter une dépendance (le verrou s'écrit, l'image Node 24 construit le binding).
- **(STORY-318)** deux répliques du fiscal sur la pile : un service `fiscal-service-b` dans la surcouche (même contexte, cible
  `runtime`, sans port, `depends_on: fiscal-service: service_healthy`) ; sa santé se lit par `docker exec … node -e fetch`.
  Obligations semées par `mongosh --eval` (scripts `s318/semer.js`, `compter.js` du bloc-notes de la session).

- **(STORY-317, 26/11) un fichier qui lit le paquet se cherche dans `*.e2e-spec.ts` et `*.conformite-spec.ts` aussi** : le
  repérage des tests de D qui attendaient `NON_DECLAREE` par `grep … --include=*.spec.ts` a manqué
  `test/remuneration-import.e2e-spec.ts` ; l'e2e Node 24 l'a vu. Chercher dans `src` **et** `test`, tous suffixes.
- **(STORY-317)** un script Python passé par heredoc à `bash` échoue au-delà d'environ 180 lignes (« unexpected EOF ») et
  `runpy` ne lit pas `/dev/stdin` sous Windows : écrire les scripts et leurs paires de remplacement avec l'outil d'écriture.
- **(STORY-317)** `git stash` puis `stash pop` réécrit en CRLF une copie du paquet suivie sans `-text` (`test/fixtures/…`) :
  son empreinte change dans la copie de travail. Recopier l'artefact après un `stash` (l'index et l'archive restent en LF).

- **(STORY-1023, 26/11) l'entrée standard de Python sous Windows est en cp1252** : un script de remplacement qui lit
  ses paires par `json.load(sys.stdin)` depuis un heredoc écrit des accents en mojibake (`âš¡`, `Ã©`). Lire
  `sys.stdin.buffer.read().decode('utf-8')`, ou écrire le script avec l'outil d'écriture ; réparer une ligne par
  `ligne.encode('cp1252').decode('utf-8')`.
- **(STORY-1023)** un DTO Swagger qui HÉRITE d'un autre et y redéclare une propriété (`declare dossierId` sous
  `@ApiProperty`) modifie les métadonnées du parent : le schéma parent est devenu `required: [dossierId]`. Passer par
  `OmitType(Parent, ['champ'])`, qui copie les métadonnées.
- **(STORY-1023)** Ajv sur des corps réels d'e2e : les suites qui doublent leurs services par des objets partiels
  rougissent à bon droit sur le schéma complet ; n'exiger le schéma complet que là où le service est réel, et le seul
  champ visé ailleurs. Ajv a trouvé deux écarts véritables (agrégation, rapprochement) et deux codes que le contrat
  taisait (200 / 201).
- **(STORY-1023)** dans une pile semée à la main, `GET …/cahiers/categories` rend une liste vide : le service ne sème
  ses catégories par défaut que depuis le référentiel du dossier ; semer une catégorie en base pour une preuve.

- **(STORY-1022, 25/11) une mutation `x && false ? {…}` rougit par compilation** : TypeScript réduit la branche à
  `never` et l'accès `x.champ` ne compile plus. Écrire `x && Date.now() < 0` pour une mutation qui doit rougir sur
  l'assertion.
- **(STORY-1022)** sur une pile `grp-c` semée à la main (état publié, KYC, dossier), le **rejet** d'une balance passe
  mais la **validation** rend `403 BALANCE_NOT_ENTITLED` : l'écriture de validation exige aussi le read-model
  d'abonnement. Le semer si une preuve doit valider.

- **(STORY-564, 25/11) le paquet du 24/11 n'était pas dans la source** : la PR du plan du lot 7 a écrit le SMIG, la CNSS et
  `irpp.traitementsSalaires` dans `prospera-stories/referentiels/paquet-fiscal-togo-2026.json`, l'**amorce** (23 Ko), qui
  n'est la copie de personne : rien n'était entré dans `balance-service/scripts/referentiels/sources/` ni dans les
  artefacts. Avant de dire « le paquet porte … », comparer à la **source** de balance, pas à la copie de référence.
- **(STORY-564)** la source du paquet est mise en forme à la main (objets courts sur une ligne) : un `json.dump` la
  reformate entière (3 500 lignes de diff). L'éditer par remplacements textuels ancrés (une occurrence exactement), puis
  `build.mjs`, qui produit l'artefact.
- **(STORY-564)** la garde R4 se contente d'une `source` sur un ancêtre : `irpp.source` couvrait les huit tranches d'un coup.
  Une exigence « élément par élément » demande sa propre règle (R11).

- **(STORY-1021, 25/11) `fetch().text()` retire le BOM UTF-8** : un script de preuve qui vérifie le BOM d'un CSV doit lire
  `arrayBuffer()` et comparer les trois premiers octets (`ef bb bf`) ; sinon il croit le BOM absent.
- **(STORY-1021)** un enregistrement exporté (`_id`, enveloppes Extended JSON) est refusé par `import-c13-demande@1` au
  schéma (`SCHEMA_NON_CONFORME`), avant le contrôle de l'objet : pour éprouver `OBJET_INCONNU`, n'envoyer que des champs
  `^[a-z]…`.
- **(STORY-1021)** la garde STORY-529 (`profil-societe/lecture-profil-par-dossier.spec.ts`) tient une **liste fermée et
  comptée** des fichiers qui nomment `profils_societe` : un plan C13 neuf (export) doit y entrer. Elle n'est pas dans
  `instance-c13/` : jouer **toute** la suite unitaire avant de prendre le verrou pour les e2e, pas seulement les dossiers
  touchés.
- **(STORY-1021)** l'outil d'écriture transforme `\uFEFF` en vrai caractère BOM dans le fichier écrit (un test qui compare un
  CSV porte alors un BOM littéral) : réécrire l'échappement par `chr(92) + 'uFEFF'` en Python, puis vérifier par `grep -c`
  des octets `ef bb bf`.
- **(STORY-1021)** EJSON relaxed rend un `Long` en nombre JS (au-delà de 2^53, la précision se perd) : un test qui attend
  `$numberLong` en relaxed rougit ; seul le mode canonique le garde.

- **(STORY-1019, 25/11) un tour de verrou perdu sur un script de preuve jamais joué** : `createPublicKey(publicKey)` sur
  une clé déjà publique (`generateKeyPairSync` sans encodage rend des `KeyObject`) lève `ERR_CRYPTO_INVALID_KEY_OBJECT_TYPE`
  — `publicKey.export({ format: 'jwk' })` suffit. `node --check` ne le voit pas : jouer le script de preuve (sa partie
  IdP) en local **avant** de prendre le verrou. Le verrou rendu, B et D l'ont repris dans la minute : le tour suivant a
  coûté 27 minutes.
- **(STORY-1019)** une mutation qui retire un décorateur ou un appel laisse un import inutilisé : `ts-jest` rougit par
  compilation (`Tests: 0 total`), ce qui ne prouve rien ; retirer aussi l'import (ou garder le symbole lu, `void x`).
- **(STORY-1019)** un `jest.mock('@confluentinc/kafka-javascript', () => ({ KafkaJS: {} }))` en tête d'un spec permet
  d'éprouver un consommateur sous Node 25 (il n'en lit que le type) ; `EtatConsommateursService` se double par un `Proxy`.

- **(STORY-1020, 25/11) un PDF de pdfkit se relit en WinAnsi, pas en latin1** : le tiret cadratin et l'apostrophe
  typographique y sont `0x97` et `0x92` ; décodés en latin1 (ou par `TextDecoder('windows-1252')` de Node, qui fait
  pareil) ils deviennent des caractères de contrôle et un test croit le texte perdu. Table à la main dans le test.
- **(STORY-1020)** le classeur neutralise toute cellule de texte qui commence par `=`, `+`, `-`, `@` : un libellé de
  rubrique « = Solde… » s'y lit « '= Solde… ». Écrire les rubriques sans ce premier caractère.
- **(STORY-1020)** recopier un paquet SYSCOHADA de bilan-service change aussi ce que des gardes de balance comptent
  (taille du plan dans `referentiel.e2e-spec`, canevas d'inventaire, comptes du poste `BI`) : jouer **toute** la suite
  e2e en Node 24 après une recopie, pas seulement `src/modules/referentiel`.
- **(STORY-1020)** coupure réseau en tenant le verrou : lancer la preuve Docker par **un script autonome** (`nohup`) qui
  prend le verrou par `noclobber`, construit (`npm ci` réessayé : il échoue sur une coupure, `ENOTFOUND`), joue
  unitaires, e2e et build, puis rend le verrou par un `trap EXIT` — une session coupée ne laisse ainsi aucun verrou
  orphelin.

- **(STORY-1101, 25/11) la VM Docker sans DNS** (`lookup registry-1.docker.io: no such host`) : un Dockerfile qui
  commence par `# syntax=docker/dockerfile:1` (le fiscal) ne se construit plus. Retirer la ligne **dans la copie
  archivée** (jamais dans le dépôt) : les couches npm en cache suffisent tant que `package.json` n'a pas changé.
  Démonter d'abord une pile qui monte le dossier archivé (`mongo-fiscal`) avant de le recréer.

- **(STORY-326, 25/11) gate du fiscal** : pas de compose dans son dépôt ; `docker compose -p grp-c -f docker-compose.yml
  -f prospera-recette/docker-compose.fiscal.yml -f <surcouche> --profile fiscal up -d --build balance-service
  fiscal-service`, la surcouche pointant les deux `build.context` sur l'archive de la branche et
  `mongo-fiscal.volumes: !override` sur son dossier `mongo/` ; `BALANCE_SERVICE_URL` à poser. Le paquet fiscal se
  modifie dans **sa source** (`balance-service/scripts/referentiels/sources/`), puis `node
  scripts/referentiels/build.mjs` et l'empreinte au registre : jamais l'artefact à la main. Les suites lentes
  (`export-balance.cout`, `livrable-notes`, `plan-amortissement`) échouent sous la charge d'une suite entière et passent
  seules.

- **(STORY-1100, 24/11) document-service : jouer TOUS les e2e**, pas seulement `test/ged*` : le recensement de
  STORY-695 (`dossier-portee-collaborateur.e2e-spec.ts`) exige que chaque route de `src/` soit classée ; il rougissait
  depuis 1087 sans qu'on le voie. Une route neuve du cabinet s'inscrit dans `PORTEE_DU_CABINET`.
- **(STORY-1100)** comptabilité, `test:socle` dans Docker : les 16 suites passent en ≈ 200 s, puis Jest **ne sort pas**
  (poignées du client Kafka de Confluent) ; lire `docker logs`, puis `docker rm -f`. Le conteneur « tourne » sinon des
  heures en tenant le verrou.
- **(STORY-1100)** document-service, au démarrage d'une pile neuve : 7 consommateurs déjà là journalisent
  « Unknown topic or partition » (leurs topics n'existent pas) et réessaient ; bruit connu, pas une panne. Avertissement
  Swagger « Duplicate DTO `ReceptionDto` » (1088 et un autre module) : à renommer avant de générer les types de FE-143.

- **(STORY-1087, 24/11) document-service au gate** : le port hôte 9001 (console MinIO) est pris sur ce poste par autre
  chose que Docker : surcouche `minio: ports: !reset []`. Sans `kyc-service`, un MinIO neuf n'a pas `kyc-documents` et
  la santé tombe : `mc mb` avec `cgr.dev/chainguard/minio-client:latest-dev` sur le réseau de la pile.
- **(STORY-1087)** L'épingle du manifeste (`src/socle/manifestes/sources-des-manifestes.ts`) se calcule sur les octets
  LF : sur le poste (CRLF), le test d'empreinte rougit ; dans l'image construite depuis `git archive`, il passe.

- **(STORY-1099, 24/11) balance-service** : ses sources sont en CRLF dans le checkout ; un script de remplacement doit
  normaliser `\r\n` en `\n` avant de chercher son motif (sinon « 0 occurrence »), et `eslint --fix` réécrit en LF tout
  un dossier : ne commiter que les fichiers dont `git diff --ignore-cr-at-eol` montre un vrai changement, **par leur nom**.
- **(STORY-1099)** L'invariant STORY-694 (`portee-cabinet.invariant.spec.ts`) tient une **liste fermée** des contrôleurs
  hors `/dossiers/:dossierId` : un contrôleur neuf au niveau du cabinet doit porter `@PorteeDuCabinet()` ET y être
  inscrit.
- **(STORY-1099)** Pas de banc sur vrai MongoDB dans balance : un test `*.mongo.spec.ts` sauté sans `MONGODB_URI_TEST`,
  joué contre un `mongo:7` jetable (`docker run --rm -p 127.0.0.1:27031:27017 mongo:7`), suffit pour l'étanchéité.
- **(STORY-1099)** Poste saturé (≈ 1 Go libre) : une seule construction d'image à la fois ; Mongo jetable, puis image de
  vérification, puis gate, l'un après l'autre.

- **Un schéma de fait avec `required` dans un `then`/`else` sans `properties` est refusé par Ajv strict**
  (`strictRequired`) côté service, pas côté plateforme si son test valide en non strict (vu en 1015) : déclarer les
  propriétés (et les interdire par `false`), et valider le schéma en `strict: true` dans la plateforme.
- **La projection de l'état publié vit dans `socle_etat_publie`** (`etatPublie`), plus dans `socle_etat_des_modules` : une
  boucle d'attente sur l'ancienne collection ne sort jamais ; une pile de preuve doit publier
  `etat-publie.changed.reel` (`module: {code, etat: EN_SERVICE}`, `versionMatrice`, `espace`, `epoque`, `numero`).
- **Un `GEST` sans registre de gestionnaire n'a aucun dossier** (STORY-1004) : dans une preuve, la garantie se décide par
  `RESP` ; un 404 `DOSSIER_INTROUVABLE` n'est pas un défaut de route.
- **`pkill` n'existe pas dans Git Bash** : tuer un script par `ps -ef | grep … | awk '{print $2}'` puis `kill` ; son `trap`
  rend le verrou, mais la pile reste à descendre.

- **La suite complète de `sinistres` en parallèle rougit sur MongoDB quand le poste est chargé** (1010 : 8 puis 29 échecs,
  jamais les mêmes, sur des suites sans rapport avec le code ; les mêmes suites passent seules, 210/210, et la suite
  entière passe en `npx jest -w 2`, 1139/1139). Dans l'étage de vérification, jouer `npx jest -w 2`.

- **Un test d'absence d'argument passe par le défaut du paramètre** (vu en 1012) : `refus(e, undefined)` d'un assistant de test
  à valeur par défaut rend la grille par défaut ; pour éprouver « sans grille », appeler la fonction sans le troisième argument.
- **Une mutation qui rend une variable inutile ne compile plus** (vu en 1012, M2) : `Tests: 0 total` ne prouve rien ; écrire la
  mutation de façon que la variable reste lue (`(c ?? 0) + 3000`).
- **Le manifeste copié a une empreinte notée dans le service** (vu en 1011) : amender le manifeste dans
  `prospera-stories` puis recopier ne suffit pas, `src/socle/manifestes/sources-des-manifestes.ts` porte le commit et le
  sha256 de la source, et `pile-du-moteur.invariant.spec.ts` rougit (Node 24 seulement dans l'étage de vérification) tant
  qu'ils ne suivent pas. Les mettre à jour dans le même commit que la copie.
- **Une suite « sinistres » peut rougir une fois sous charge sans que le code soit en cause** (1011 : la suite du service
  a échoué sur l'export de `dev` pendant que A chargeait le poste, puis passé 190/190 seule ; la même branche avait passé
  deux fois). Relancer le dossier, lire le nom du test avec `●.*›`, ne pas conclure sur le décompte.
- **Les tests qui publient une version de paramètre de plus** modifient l'objet du registre (`FORMULAIRES_D_INSTRUCTION`) :
  toujours dans un `try … finally { delete … }`, sinon la version reste pour les tests suivants.

- **Un constat dérivé d'une liste doit suivre la liste** (vu en 1009) : 999 levait les relances à la sortie de l'attente
  mais laissait `RELANCES_EPUISEES` à vrai ; invisible tant que rien ne ramenait le dossier en attente, il ouvrait le
  classement sans suite dès la première demande de pièces suivante. Recalculer le constat là où la liste change.
- **Un objet reconstruit « champ par champ » perd les champs ajoutés plus tard** : `rejeterLaPiece` ne recopiait que
  trois champs ; le motif de la demande a failli s'y perdre. Retirer ce qui s'efface (`pieceId`, `recueLe`) plutôt que
  recopier ce qu'on garde.
- **Un `e2e` qui charge `gardesGlobalesDeclarees()` lit `AppModule`, donc le client de Confluent : il ne se joue
  qu'en Node 24** (« Could not locate the bindings file » sous Node 25 local). Les unitaires sans Kafka passent en local ;
  le `e2e` se joue dans l'étage `verification`. Une mutation de test se joue en local sur les unitaires.
- **Une mutation qui compare un littéral hors de l'union (`=== 'JAMAIS'`) ne compile pas** (TS2367) : rougir par une
  condition toujours fausse (`Date.now() < 0 && …`) pour que la suite échoue sur l'assertion.

- **Un fait relu sur le banc MongoDB porte son enveloppe d'outbox** (`eventId`, `schemaVersion`…) que le banc mémoire
  n'a pas : comparer un fait publié par `toMatchObject`, jamais par `toEqual` (vu en 1008).
- **Deux passages de la vérification sur `origin/dev` ont rougi sur des tests MongoDB sans rapport** (portée,
  idempotence de 1002, création de 988 : un test différent à chaque fois) pendant que le groupe A chargeait le poste
  (suites à 120–136 s au lieu de 87 s) ; le troisième passage, identique, était vert. Relancer avant de chercher une
  régression, et lire le nom des tests tombés : s'ils changent d'un passage à l'autre, c'est la charge.
- **La garde de portée du dossier précède la garde d'accès d'`assurance`** : sur pile, une route `dossiers/:id/…` d'un
  dossier inconnu rend 404 `DOSSIER_INTROUVABLE`, jamais le refus du gate. Publier un `dossier.created` avant de
  prouver un refus de gate. Et le graphe d'injection (`app.module.injection.spec.ts`) sert une config doublée : tout
  nouveau consommateur qui lit `kafka.*` à la construction doit y être servi.
- **Un fichier copié à l'octet (`src/vendor`) échoue au lint de prettier** : l'ignorer dans eslint, jamais le reformater.
- **Un script de preuve interrompu ne doit pas rendre le verrou d'un autre** : le `trap` ne s'arme qu'après la prise.

- **Un e2e peut rougir une fois sous charge et se montrer vert ensuite** (`liaison-assureur`, `echange.e2e-spec.ts`,
  12 échecs dans l'étage de vérification, jamais reproduits ni en isolé ni en suite). Avant de chercher une
  régression, rejouer le fichier seul, puis la suite, puis la séquence complète de la preuve.
- **`fetch` réutilise une connexion que le serveur a fermée** (`SocketError: other side closed`) après une pause de
  12 s entre deux appels de la preuve : demander `connection: close` et réessayer ; ce n'est pas un défaut du service.
- **Le lint d'un dépôt peut être rouge sur `dev` depuis avant ta story** (`document-service`) : l'exporter et le
  vérifier avant de croire à une régression.
- **L'étiquette d'image Docker doit être en minuscules** (`grp-c-…-doc-MNV` refusée) ; un shell qui dépasse 180 s
  passe en arrière-plan, la sortie se lit alors dans son fichier.

- **`git archive` applique `core.autocrlf`** : l'export d'un dépôt Windows sort en CRLF (65 354 erreurs de lint, et
  les empreintes des référentiels embarqués fausses). Toujours `git -c core.autocrlf=false archive`.
- **`prettier --write` sur tout `src/` réécrit les fins de ligne de tous les fichiers** du dépôt `assurance` (CRLF de
  la copie de travail → LF) : sans changement de contenu, `git add` ne les retient pas, mais `git status` les montre
  tous ; ne formater que les fichiers touchés.
- **Trois images construites en parallèle par `docker compose up --build`** : BuildKit tombe (« frontend grpc server
  closed unexpectedly »). Construire service par service, puis `up`.

- **`prettier --write src` reformate aussi les `.json`** : il a cassé les copies à l'octet du contrat d'échange. Ne le
  passer que sur `"src/**/*.ts"`.
- **Le générateur de barrels de l'éditeur modifie aussi des `index.ts` SUIVIS** (dans `prospera-plateforme` : ceux de
  B, `bibliotheques/kit-cible/`, `paquets/point-de-decision/`) : vérifier `git status` avant chaque commit et restaurer
  ce qui n'est pas à soi.
- **Un dossier neuf à la racine d'un service (`contrat/`, `scripts/`) doit entrer dans l'étage `verification` du
  Dockerfile**, sinon ses tests ne s'y jouent pas (« suite failed to run » noyé dans un total vert).
- **L'IdP de test réécrit son jeton à chaque démarrage** : le lire APRÈS avoir levé la pile.

- **BullMQ 6.7 ne joint pas Redis si `ioredis` n'est pas déclaré** dans `package.json` (« could not load the optional
  'ioredis' package ») : les tests en mémoire passent, le service ne joint jamais Redis. Seul un banc sur un vrai Redis
  le voit.

- **`docker exec … /opt/kafka/bin/…` depuis Git Bash** : le chemin est réécrit en `C:/Program Files/Git/opt/…`.
  Préfixer `MSYS_NO_PATHCONV=1`.
- **Sur une pile neuve, le consommateur journalise « Unknown topic or partition » une fois**, juste après avoir créé
  `entitlement.changed` : c'est sa relance, pas une panne ; le droit est projeté quelques secondes plus tard
  (STORY-990). Une preuve qui publie un droit doit **attendre la projection** avant d'appeler une route gardée.

- **Un renommage en masse touche aussi les copies à l'octet.** Un `sed` `assurance-service` → `sinistres-service` sur
  `src/` a modifié la copie d'un manifeste ; le test d'empreinte l'a vu. Recopier depuis le blob :
  `git -c core.autocrlf=false show origin/main:manifestes/<code>.manifest.ts > src/modules/<code>/module.manifest.ts`.
- **Le générateur de « barrels » de l'éditeur** recrée des `index.ts` dans le dépôt neuf à chaque passage (huit à la
  fois) : les supprimer avant chaque `tsc`, chaque build d'image et chaque commit.
- **Un heredoc mange les antislashs** d'un `package.json` (`".*\\.spec\\.ts$"` devient invalide) : écrire ces fichiers
  avec l'outil d'écriture, pas en shell.
- **Le client de Confluent sur ce poste** : `npm install --ignore-scripts` suffit au typage, au lint et au build ; les
  tests se jouent dans le stage `verification` (Node 24), en montant `src/` et `test/` pour éviter de reconstruire.
- **Un consommateur sur une pile neuve** : le topic `entitlement.changed` n'existe qu'au premier message, et le groupe
  ne le découvre qu'à la relecture des métadonnées (environ 4 minutes mesurées). Attendre avant de conclure.
- **Une route absente rend 404 avant toute garde** : le refus d'écriture en lecture seule ne se prouve en e2e qu'avec
  une vraie route d'écriture ; en attendant, il est prouvé sur la garde.
- **`git archive` sous `core.autocrlf=true` sort les fichiers en CRLF**, même quand l'index est en LF (`git ls-files
  --eol` : `i/lf`). Pour construire une image de vérification fidèle : `git -c core.autocrlf=false archive HEAD | tar -x`.
  Sinon les empreintes des artefacts JSON sont fausses et le lint compte des dizaines de milliers d'erreurs.
- **`git checkout -- <fichier>` ne réécrit pas un fichier qu'il croit intact** : pour ramener les artefacts en LF dans
  le checkout, les SUPPRIMER puis `git -c core.autocrlf=false checkout -- <dossier>`.
- **Une mutation qui rend un import ou une variable inutilisés rougit par erreur de compilation** (`noUnusedLocals`),
  ce qui ne prouve rien : retirer aussi l'import, ou garder la variable lue.
- **⛔ Le client de Confluent ne crée pas un topic en s'y abonnant** (`kafkajs` le faisait ; `allowAutoTopicCreation`
  vaut pourtant `true` par défaut dans sa couche KafkaJS, et le broker l'autorise). Un topic créé ensuite par son
  producteur n'est vu qu'au rafraîchissement des métadonnées : **5 minutes**. Sur une pile neuve, un read-model rate
  donc les premiers faits : la recette de l'Atelier a rendu 502 (404 « Dossier introuvable »). Les « environ 4
  minutes » relevés en STORY-980 étaient ce même défaut, à tort rangé en simple attente.
  **⛔ Créer le topic ne suffit pas** (STORY-990) : abonné à un topic à peine créé, sans leader encore, le client
  prend « Unknown topic or partition » et attend encore 5 minutes. Mesuré : **291 s** avec `createTopics` seul,
  **6,9 s** en ajoutant `metadataMaxAge: 10_000` au consommateur. Il faut les deux. **Pour B** : même correctif pour
  le catalogue, paiement et notification.
- **Une recette verte ne mesure pas une latence** : la mise en place de la recette dure plus de 5 minutes, donc elle
  passe APRÈS le rafraîchissement des métadonnées et masque ce défaut. Mesurer la latence à part, chronomètre en main,
  sur pile neuve.
- **Une recette sur pile neuve se joue d'un bout à l'autre** : la même recette sur une pile déjà servie passait (les
  topics existaient). Ne conclure qu'avec des volumes neufs.
- **Karapace, juste après son démarrage**, répond 500 « Error while forwarding the request to the master » le temps
  d'élire son maître, même `healthy` : relancer quelques secondes.
- **Docker sous Git Bash** : `docker exec … /opt/kafka/bin/…` est réécrit en `C:/Program Files/Git/opt/…` ; préfixer
  `MSYS_NO_PATHCONV=1`.
- **Le client de Confluent ne crashe pas sur un `eachMessage` qui lève** : il journalise et relit le même message
  (`lib/kafkajs/_consumer.js`). La santé d'un consommateur bloqué se mesure donc aux échecs consécutifs par partition.
- **Un e2e qui pose un dossier directement dans le dépôt doit lui donner une déclaration COMPLÈTE** (STORY-1013) : `vueDeLaDeclaration` fait `new Date(recueLe).toISOString()`, qui lève sur une date absente ; la route rend 500 alors que le service a écrit. Poser `canal`, `typeSinistre`, `recueLe` et `saisieLe`, pas seulement le type.
- **Un motif de test de « 10 caractères au moins » : compter** (STORY-1013) : `trop court` en fait dix et passe ; écrire `trop bref` pour un refus.
- **La suite unitaire de `sinistres` sur MongoDB réel rougit au hasard quand elle tourne en parallèle sur un poste chargé** (STORY-1018 : 5 échecs sur `dossiers.service.spec` en `-w 2`, tests sans rapport ; la même suite seule, `-w 1`, passe 214/214). Rejouer le fichier rouge seul avant de chercher un défaut.
- **Un script de vérification Docker lancé avant une pause de verrou se tue en `kill -9`** : son `trap` supprimerait le verrou d'un autre groupe (STORY-1018).
- **Une regex JS avec `\b` ne voit pas « à »** (STORY-1017) : `\b` est ASCII même avec `u`. Pour une préposition accentuée, `(?<![\p{L}\d])`.
- **Une espace insécable littérale dans une regex fait rougir `no-irregular-whitespace`** (STORY-1017) : écrire `\u00a0\u202f` ; vérifier par `cat -A` (un `\u00a0` dans une chaîne Python non brute remet le caractère).
- **Le checkout `prospera-sinistres-service` porte une autre branche : ne pas y lancer `docker compose up`** (STORY-1017) : exporter la branche par `git archive` et lancer le compose depuis l'export (`COMPOSE_PROJECT_NAME=grp-c-<n>`).
- **Les deux invariants `app.module` / `app-cablage` ne tournent qu'en Node 24** (client Kafka natif) : 5 échecs attendus sous Node 25, verts dans l'image `verification`.
- **Git Bash convertit `-w /w` en `W:/`** (STORY-1016) : `export MSYS_NO_PATHCONV=1` avant un `docker run -v … -w /w`.
- **Un test du banc MongoDB peut rougir au hasard dans la suite complète** (STORY-1003, « réaffecté reste partie », 1016) : le
  fichier rejoué seul en `-w 1` passe (238/238) ; ne pas corriger le code d'une autre story sur ce seul signal.
- **L'outil coupe à 180 s et passe la commande en arrière-plan** (1016) : lancer les scripts de vérification avec
  `run_in_background`, redirigés dans un fichier, et attendre leur notification ; ne jamais enchaîner des `sleep`.
