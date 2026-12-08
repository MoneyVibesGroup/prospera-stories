# STORY-1090 : Les factures d'honoraires et leur encaissement

Status: done (2026-12-02, groupe C, lot 8, n° 16 du plan ; prospera-cabinet-service #2, `dev` `3730fcd`) — fiche écrite juste avant le code, d'après l'épic
(`epics-services-cabinet-2026-11-18.md`, EPIC-268, lot M1), le PRD (FR-14, FR-15, SM-1, D-SC-8 ; revue : numérotation
et flux de l'argent), les demandes de A lues avant d'écrire (« → C (29/11, FE-144) » points 1 et 3, « → B (29/11, FE-144) »
écarts 1 et 2, `frontend-stories/FE-144.md`) et le contrat de `prospera-paiement-service` lu sur `origin/dev` `8d63568`.

**Service :** `prospera-cabinet-service`, module `honoraires` (`src/modules/honoraires/`), sous la garde et le manifeste
du module `missions` (M39) · **Points :** 8 · **Epic :** EPIC-268
**Dépend de :** STORY-1089 (fait : cabinet-service #1, `dev` `2ddbaa0`).
**Débloque :** D : STORY-1181 → 1183 (1182 : la facture au temps passé, dans la série de 1090) ; FE-144 (écran) ;
B : la créance au créancier « cabinet » (source `HONORAIRE`) dans `paiement-service`.

---

## Pourquoi

« Je facture le forfait et l'abonnement sans tableur, et je vois qui a payé. » Depuis la mission signée, le cabinet
prépare la facture (forfait à la signature ou au jalon, réel du volume), l'associé l'émet : numéro sans trou, PDF figé.
Chaque échéance d'abonnement produit sa facture. Une facture émise ne bouge plus : on fait un avoir. L'argent va au
cabinet, jamais à Money Vibes : la facture devient une créance du cabinet chez `paiement-service`, payable par un lien
sur **son** compte d'encaissement, ou saisie à la main.

## Ce qui est attendu (épic, AC-1 → AC-5)

| AC | Critère |
|---|---|
| AC-1 | Facture : lignes, TVA par ligne arrondie au franc, totaux = sommes, mentions de FR-14, PDF figé ; numéro `HON-AAAA-NNNNNN` attribué **à l'émission**, série par cabinet et par année, sans trou, même sous concurrence (10 émissions simultanées : 10 numéros consécutifs) ; un brouillon n'a pas de numéro. |
| AC-2 | Une facture émise ne se modifie ni ne se supprime ; l'avoir (total ou partiel) a sa série `AVO-AAAA-NNNNNN` et cite sa facture ; un avoir supérieur au reste dû laisse un crédit imputé sur la facture suivante. |
| AC-3 | Forfait facturé à la signature ou au jalon ; abonnement : une facture par échéance (brouillon à valider ou émission directe, réglage du cabinet). |
| AC-4 | Chaque facture émise devient une créance dans `paiement-service` (bénéficiaire : l'organisation du cabinet ; `moduleAppelant: missions`) ; lien de paiement **seulement** sur le compte d'encaissement propre du cabinet (aucun compte de Money Vibes choisissable : test) ; sinon saisie manuelle ; paiement partiel ⇒ `PARTIELLEMENT_PAYEE`. |
| AC-5 | Vue par client et totale : facturé, encaissé, reste dû, en retard, crédit. |

## Décisions du groupe C avant le code (2026-12-02) — D-1090-1 → 18

- **D-1090-1 — Un dossier `honoraires`, pas un module neuf** : les factures vivent dans `src/modules/honoraires/`, sous la
  garde du module `missions` (`@ExigeModule('missions')`, refus `MISSIONS_NOT_ENTITLED`) et dans son manifeste, qui passe
  en **0.2.0**. Collections préfixées `honoraires_`. Aucun code de module neuf (`MODULES_HEBERGES` inchangé) : le socle
  gagne `DOSSIERS_SOUS_GARDE` (`honoraires` → `missions`), et l'invariant des dossiers de `src/modules/` en tient compte
  (D peut y inscrire ses dossiers de la même façon).
- **D-1090-2 — Trois droits de plus** (C7, FE-144 question 1) : `missions:facture:preparer` (brouillons, échéances),
  pour l'associé, le collaborateur, `TENANT_ADMIN` et `TENANT_USER` ; `missions:facture:emettre` (émettre, à l'unité ou en
  lot, avoir) et `missions:paiement:saisir` (paiement reçu, lien de paiement), pour l'associé et `TENANT_ADMIN` seulement.
  Les lectures (factures, PDF, synthèse) restent sous `missions:mission:consulter`. **→ D** (auth) : ajoutés à la demande
  « droits `missions:*` » de 1089 (message du 02/12).
- **D-1090-3 — La facture et son brouillon** : `{ dossierId, missionId (une mission SIGNEE, TERMINEE ou RESILIEE : 409
  MISSION_NON_SIGNEE sinon), origine FORFAIT | JALON | REEL | ECHEANCE | TEMPS | LIBRE, jalon?, periode? { du, au },
  lignes[], client { nom, adresse?, nif? }, echeanceLe }`. `POST …/factures` sans lignes prend **toutes les lignes au
  forfait** de la mission (la facture « à la signature ») ; avec des lignes, chacune reprend une ligne de la mission
  (`ligneMission`, quantité réelle pour le volume, prix surchargeable pour un jalon) ou est libre (`libelle`, `prixUnitaireHt`,
  `tauxTva`). Quantité entière ≥ 1, prix entier ≥ 0, 1 → 50 lignes. Un brouillon se modifie (`PUT`) et se supprime
  (`DELETE`). Échéance par défaut : date d'émission + `delaiPaiementJours` (recalculée à l'émission si non fixée).
  L'adresse du client est saisie sur le brouillon (la projection du dossier ne la porte pas) ; absente, la mention dit
  « — ». Le nom vient du dossier, le NIF de la mission.
- **D-1090-4 — Les calculs** (FE-144 point 1, règles publiées dans `domaine/facture.ts`) : HT de ligne = quantité × prix
  unitaire ; TVA **par ligne**, `(HT × taux + 50) div 100` (D-1089-7) ; totaux = sommes des lignes ; détail par taux = sommes
  des lignes du même taux (aucun nouvel arrondi). Crédit imputé = min(crédit du client, TTC) ; **net à payer = TTC − crédit
  imputé**.
- **D-1090-5 — La numérotation** (AC-1, H-SC-2) : un compteur par organisation, série (`HON`, `AVO`) et année
  (`honoraires_series`), incrémenté **dans la transaction de l'émission** ; une transaction abandonnée ne consomme aucun
  numéro ; un conflit d'écriture rejoue la transaction (`withTransaction`). L'année est celle de la date d'émission (UTC,
  l'heure de Lomé). Un brouillon n'a pas de numéro. **Émission en lot** (`POST /factures/emissions`, FE-144 point 1) : toutes
  ou aucune, dans une seule transaction, numéros consécutifs dans l'ordre de création des brouillons.
- **D-1090-6 — L'immuabilité** : une facture émise refuse `PUT` et `DELETE` (409 `FACTURE_EMISE_IMMUABLE`) ; elle ne change
  plus que par ses avoirs et ses encaissements.
- **D-1090-7 — L'avoir** (AC-2, FE-144 question 5) : « toute la facture » (`{ total: true }` : le HT et la TVA restants,
  taux par taux) ou « une partie » par un seul montant HT (`{ montantHt }`), réparti sur les taux de la facture au prorata
  de leur HT restant (plus forts restes), TVA par part au franc. Au-delà du TTC restant : 422
  `AVOIR_SUPERIEUR_A_LA_FACTURE`. Série `AVO-AAAA-NNNNNN`, il cite la facture (numéro et identifiant), PDF figé. Il réduit
  d'abord le reste dû ; l'excédent devient un **crédit du client** (par dossier), gardé par ce service et **imputé
  automatiquement sur la facture suivante émise pour ce dossier** (D-1090-4). Le crédit n'est jamais remboursé par Prospera.
- **D-1090-8 — Les états d'une facture émise** : `EMISE` (rien reçu), `PARTIELLEMENT_PAYEE` (un encaissement, reste dû > 0),
  `PAYEE` (reste dû 0 avec un encaissement ou un crédit), `ANNULEE` (reste dû 0 par avoirs seuls). Reste dû = net − part
  imputée des avoirs − encaissé. **En retard** : reste dû > 0 et échéance passée (dérivé, jamais stocké).
- **D-1090-9 — Le paiement saisi** (FE-144 questions 1, 4 ; point 1 « imputation d'un seul montant ») : `POST
  /dossiers/{d}/paiements { montant, moyen ESPECES | CHEQUE | VIREMENT, recuLe, reference?, factureId? }` ; **un seul
  montant**, réparti par le service sur les factures ouvertes du dossier, **la plus ancienne échéance d'abord** (puis le
  numéro), ou sur la seule facture désignée. Montant > reste dû : 422 `PAIEMENT_SUPERIEUR_AU_RESTE_DU` (aucun crédit créé à
  la saisie).
- **D-1090-10 — La créance chez paiement, par des faits** (AC-4, SM-1 ; → **B**, message du 02/12) : dans la transaction
  du geste, l'outbox publie `missions.facture.emise@1` (paiement ouvre la créance `(HONORAIRE, factureId)` du net à payer,
  créancier = `organisationId` du fait, tiers = dossier), `missions.avoir.emis@1` (réduit la créance de
  `reductionCreanceMineur` ; le crédit reste chez C) et `missions.encaissement.saisi@1` (un fait par facture imputée ;
  clé de rejeu `encaissementId` préfixé `missions:`). Clé de partition : `dossierId`. Montants entiers en XOF (unité mineure
  = le franc). Le service ne connaît aucun bénéficiaire autre que l'organisation du fait : rien ne sait le dire. Schémas
  dans `contrat/schemas/`.
- **D-1090-11 — Les paiements par lien reviennent par `paiement.encaissement.affecte@1`** : consommateur supervisé (groupe
  `cabinet-service.encaissements`), qui ne garde que `source = 'HONORAIRE'` et ignore les `encaissementId` `missions:` (les
  siens) ; rejeu inoffensif (clé `encaissementId`) ; un montant au-delà du reste dû va au crédit du client. **→ B** :
  `HONORAIRE` à ajouter à l'énumération `source` du schéma.
- **D-1090-12 — Le compte d'encaissement et le lien de paiement** (AC-4) : les réglages de facturation gagnent
  `compteEncaissementId` et `abonnementEmission` (`BROUILLON` par défaut, FE-144 question 2, ou `DIRECTE`), écrits par
  `PUT /reglages-facturation/encaissement` (droit `catalogue:gerer`), lus avec les autres réglages ; les comptes proposés
  se lisent par `GET /reglages-facturation/comptes` (lecture seule, au manifeste). Port
  `PaiementDuCabinet` : `comptes(jeton)` lit les comptes **de l'organisation du jeton** chez paiement (`GET
  /api/v1/comptes-encaissement`, jeton du membre relayé) ; `lien(jeton, …)` demande le lien (`POST
  /api/v1/creances/sources/HONORAIRE/{factureId}/lien`, forme demandée à B). Un compte hors de cette liste — un compte de
  Money Vibes, ou d'un autre cabinet — est refusé : 422 `COMPTE_NON_AUTORISE` (aux réglages et à la demande du lien).
  Sans `PAIEMENT_SERVICE_URL` (adaptateur par défaut) : les comptes sont « indisponibles » (503
  `COMPTES_D_ENCAISSEMENT_INDISPONIBLES` au réglage), le lien répond 409 `COMPTE_ENCAISSEMENT_ABSENT` sans compte réglé,
  503 `LIEN_DE_PAIEMENT_INDISPONIBLE` sinon ; la saisie manuelle reste toujours possible.
- **D-1090-13 — Les échéances d'abonnement** (AC-3, FE-144 point 1 « période d'une échéance ») : pour une mission
  `SIGNEE` en vigueur, période *k* d'une périodicité *p* (1, 3 ou 12 mois) = `[dateEffet + k·p mois, dateEffet + (k+1)·p mois
  − 1 jour]`, tant que son début est dans la durée de la mission ; elle est due quand son début est passé. **Une facture par
  échéance et par périodicité**, qui regroupe les lignes d'abonnement de cette périodicité ; clé unique
  `(chaineId, periodicite, début)` : un avenant ne refacture pas une période. `abonnementEmission = BROUILLON` : brouillon à
  valider ; `DIRECTE` : émise par le service. Préparées par `POST /factures/echeances` (droit `preparer`, portefeuille du
  membre) et par une veille (`HONORAIRES_VEILLE_MINUTES`, 60 par défaut, 0 l'arrête).
- **D-1090-14 — Les PDF figés** (FE-144 écart 2, part « facture ») : rendus par ce service (pdfkit, patron de la lettre),
  mentions de FR-14 (cabinet : nom, adresse, NIF, RCCM ; client : nom, adresse, NIF ; numéro, dates d'émission et
  d'échéance, détail HT / TVA / TTC par taux, mission de rattachement, crédit imputé, net à payer) ; brouillon : aperçu
  « sans numéro » (`X-Facture-Etat: APERCU`) ; émise : octets et SHA-256 figés à l'émission (`X-Empreinte-Sha256`),
  jamais réécrits. Avoir : PDF figé, qui cite sa facture. L'émission exige l'identité complète du cabinet (422
  `IDENTITE_DU_CABINET_INCOMPLETE`, D-1089-8).
- **D-1090-15 — La vue facturation** (AC-5) : `GET /facturation/synthese` (portefeuille du membre) rend, par client et au
  total : facturé (TTC émis), avoirs, encaissé, reste dû, en retard, crédit ; identité vérifiée par les tests : **facturé −
  avoirs − encaissé = reste dû − crédit** (FE-144 AC-6). `GET /factures` liste les factures du portefeuille (filtres
  `etat`, `enRetard`, `dossierId`).
- **D-1090-16 — Le contrat de facture pour D** (1182, « jamais une seconde numérotation ») : `FacturesService` exporté par
  `HonorairesModule` ; `preparerBrouillon({ dossier, missionId, origine: 'TEMPS', lignes, par })` crée un brouillon dans
  la même série. Mode d'emploi au `README.md` du dépôt.
- **D-1090-17 — Le catalogue** : une prestation déjà reprise sur une facture émise ne se supprime pas (409
  `PRESTATION_DEJA_FACTUREE`, FE-144) ; la retirer reste possible.
- **D-1090-18 — Les preuves** : unitaires sous Node 24 (calculs, avoir, répartition, états, échéances, numéros) ; e2e sur
  vrai MongoDB en jeu de répliques (routes, refus nommés, **10 émissions simultanées : 10 numéros consécutifs**, lot
  atomique, avoir et crédit, paiement partiel, compte non autorisé, faits de l'outbox validés contre leurs schémas) ;
  scénario de bout en bout `grp-c` (faits lus sur Kafka, encaissement par lien rejoué depuis Kafka) ; mutations sur la
  logique neuve.

## Routes (sous `/api/v1/cabinet`)

| Route | Droit |
|---|---|
| `GET /dossiers/{d}/factures` · `GET …/factures/{f}` · `GET …/factures/{f}/pdf` · `GET /dossiers/{d}/avoirs/{a}/pdf` | consulter |
| `POST /dossiers/{d}/factures` · `PUT …/factures/{f}` · `DELETE …/factures/{f}` · `POST /factures/echeances` | facture:preparer |
| `POST …/factures/{f}/emission` · `POST /factures/emissions` · `POST …/factures/{f}/avoirs` | facture:emettre |
| `POST /dossiers/{d}/paiements` · `POST …/factures/{f}/lien-de-paiement` | paiement:saisir |
| `GET /factures` · `GET /facturation/synthese` | consulter |
| `GET /reglages-facturation` (+ `compteEncaissementId`, `abonnementEmission`) · `PUT /reglages-facturation/encaissement` · `GET /reglages-facturation/comptes` | consulter ; catalogue:gerer |

## Livraison (2026-12-02) — groupe C, lot 8, n° 16 du plan

**Code :** `prospera-cabinet-service` **#2** (`dev` `3730fcd`), fusionnée en rebase. Annonce « ⚠ Contrats » avant le code :
docs #1249 (`main` `1c3e24d`), amendée avant le code par #1250 (`main` `dd43ec0` : la lecture des comptes au manifeste).
Manifeste `missions` **0.2.0** copié à l'octet (`src/vendor/manifestes/`, `ORIGINE.json` : `dd43ec0`, sha256 LF
`e379f93fbd1cba7149728bb676d80351ad5fd3a57d72e06e82b7bcffbf9d6279`).

**Ce qui est livré** (conforme à l'annonce et à son amendement) : le dossier `honoraires` (D-1090-1 → 18) — brouillons depuis
la mission signée (forfait, jalon, réel, libre, échéance ; contrat de D pour 1182), émission à l'unité et en lot (numéros
`HON-` dans la transaction), PDF figés de la facture et de l'avoir, avoirs `AVO-` et crédit du client, paiement saisi
réparti, paiements par lien (consommateur de `paiement.encaissement.affecte`), compte d'encaissement du cabinet et lien
de paiement (port `PaiementDuCabinet`, adaptateur HTTP qui relaie le jeton du membre), échéances d'abonnement (route et
veille), liste et synthèse du portefeuille ; trois faits (`missions.facture.emise@1`, `missions.avoir.emis@1`,
`missions.encaissement.saisi@1`) et leurs schémas ; socle : `RegistreDesDossiers.portefeuille` et `lire`,
`DOSSIERS_SOUS_GARDE` ; README (contrat de facture pour D) ; `.env.example`.

**Décisions prises au code (D-1090-19 → 23)** :
- **D-1090-19** — Le compteur d'une série et le solde de crédit d'un dossier sont créés **avant** la transaction (upsert
  hors transaction) : deux créations concurrentes dans des transactions donneraient une clé en double, que `withTransaction`
  ne rejoue pas ; le `$inc` dans la transaction, lui, se rejoue sur conflit d'écriture (dix émissions simultanées : dix
  numéros consécutifs).
- **D-1090-20** — Un paiement par lien au-delà du reste dû : l'excédent va au crédit du client ; « encaissé » compte tout ce
  qui est reçu, ce qui garde l'identité **facturé − avoirs − encaissé = reste dû − crédit**.
- **D-1090-21** — Le contrat de lien servi par B (stories #1252, D-1090B-1 → 11) : `COMPTE_ENCAISSEMENT_ABSENT` (409) et
  `MONTANT_SUPERIEUR_AU_RESTE_DU` (rendu en 422 `PAIEMENT_SUPERIEUR_AU_RESTE_DU`) sont lus ; un 403 de paiement (module ou
  droit absent chez le cabinet) est rendu en 503 `LIEN_DE_PAIEMENT_INDISPONIBLE` ; la saisie manuelle reste possible.
- **D-1090-22** — La période d'échéance n'a qu'une borne, la boucle sur la durée (la garde « début ≥ fin » était redondante
  et laissait survivre une mutation ; retirée, un test de la durée ajouté).
- **D-1090-23** — Le texte des PDF se vérifie en hexadécimal WinAnsi, sur des morceaux hors des paires de crénage de
  Helvetica (« FA », « AV », « TV » sont coupés par pdfkit).

**Preuves** :
- **Node 24** (image `verification`, pile `grp-c`) : unitaires **26 suites, 336 tests** ; **e2e sur vrai MongoDB en jeu de répliques
  18/18 (deux suites, dont 9 pour 1090)** (dont, pour 1090 : brouillon et refus nommés, émission, immuabilité, **10 émissions simultanées : 10 numéros
  consécutifs**, lot tout ou rien, avoir partiel puis total et crédit imputé sur la facture suivante, paiement partiel et
  réparti, paiement par lien rejoué sans effet, compte de Money Vibes refusé 422 `COMPTE_NON_AUTORISE`, échéances
  mensuelles et trimestrielles puis émission directe en 2027 (`HON-2027-000001`), synthèse et retard, faits validés
  contre leurs schémas) ; lint, tsc, build verts.
- **§1.5** : `docker compose -p grp-c up` du service (image de production), **healthy** ; consommateur neuf supervisé.
- **Scénario de bout en bout 19/19** (`scripts/recette/1090/gate-1090.mjs`, vrai Kafka ; auth, notification et paiement
  simulés par le banc) : droits lus chez « auth », émission, PDF figé, compte de Money Vibes refusé, lien demandé à
  « paiement » **avec le jeton du membre**, paiement partiel saisi, **paiement par lien publié sur Kafka** (rejoué deux fois,
  autre source ignorée) ⇒ PAYEE, avoir et crédit, synthèse, **trois faits lus sur Kafka, conformes, clé = dossierId**.
- **Mutations 26/26** (`scripts/recette/1090/mutations-1090.mjs` : calculs, avoir, répartition, états, retard, numéros,
  mois, échéances, lecteur du fait de paiement, adaptateur HTTP, lignes du brouillon, vue).
- Verrou : 09:37 → 09:47 et 10:16 → 10:19 (deux passes ; la première a trouvé deux défauts de test e2e et une fin de ligne CRLF, corrigés), rendu ; aucun conteneur `grp-c` restant.

**Servi par les autres groupes pendant la story** :
- **D** — auth-service **#62** (`dev` `1a22a7d`) : les sept droits `missions:*` au catalogue de tenant (hors du jeton) ;
  `CAB_ASSOCIE` et `TENANT_ADMIN` les sept, `CAB_COLLABORATEUR` et `TENANT_USER` consulter, mission:preparer,
  facture:preparer ; codes identiques à ceux du manifeste 0.2.0 (libellés du manifeste envoyés à D à la fusion).
  notification-service **#102** (`dev` `e451619`) : `cabinet-service` appelant de `POST /api/v1/service/envois`
  (`JETONS_DE_SERVICE=cabinet-service:<jeton>`), modèles `missions-lien-acceptation` et `missions-code-acceptation` (fr,
  en). L'envoi réel du code SMS de 1089 est une **configuration** (`NOTIFICATION_SERVICE_URL`,
  `NOTIFICATION_JETON_DE_SERVICE` ; `.env.example`), sans code. Aucune facture n'est envoyée par e-mail (hors périmètre) :
  aucun modèle demandé.
- **B** — annonce de la créance `HONORAIRE` (stories #1252, D-1090B-1 → 11 ; code `MNV-1090-honoraire`, fusion après ses
  preuves) : les trois faits consommés, la route de lien, les droits `paiement:demande:emettre` (lien) et
  `paiement:compte:administrer` (comptes) que B demande à D d'attribuer aux rôles du cabinet. Contrat confronté : aucun
  écart (préfixe `missions:` déjà dans l'identifiant, ObjectId et non UUID : précisés à B).

**Ouvert** : → B fusion de la créance `HONORAIRE`, recopie à l'octet des trois schémas et du manifeste 0.2.0 ; → D les deux
droits de paiement aux rôles du cabinet (demande de B) ; branchement réel de `PAIEMENT_SERVICE_URL` sur la pile de recette
quand B aura fusionné.

## Suite (2026-12-08) — les lignes d'un brouillon au temps ne se modifient pas (demande de D, STORY-1182 ; FE-174)

**Demande** (journal de D, « → C (08/12, STORY-1182) », annonce stories #1339, `main` `ac38c12`) : `FacturesService.modifier`
acceptait de nouvelles lignes sur un brouillon d'origine `TEMPS` ; le lot de temps de D aurait gardé l'ancien calcul.
Code : branche `MNV-1090-temps` de `prospera-cabinet-service`, dossier `src/modules/honoraires` seulement.

**Décisions (D-1090-24 → 26)** :
- **D-1090-24** — Une **suite de STORY-1090**, sans nouvel identifiant (comme « 1104 bis », D-L8C-2, et `MNV-1089-canal`) :
  une seule règle de plus sur une route que 1090 a posée, aucune route neuve, aucun droit, aucun fait, aucun schéma.
  La marque haute du tracker ne bouge pas.
- **D-1090-25** — `PUT /dossiers/{d}/factures/{f}` sur un brouillon d'origine `TEMPS` **avec** `lignes` (même vide) :
  **409 `LIGNES_AU_TEMPS_NON_MODIFIABLES`** (« Les lignes d'une facture au temps passé ne se changent pas à la main :
  supprimez le brouillon et refacturez le temps. »), `details: { origine: 'TEMPS' }`. Sans `lignes`, l'échéance et
  l'adresse du client restent modifiables : elles ne changent pas le montant du lot de D. Les autres origines ne changent
  pas.
- **D-1090-26** — La **suppression** du brouillon `TEMPS` reste libre (`DELETE`, 204) : c'est elle qui libère les temps
  (D-1182-8) ; l'émission ne change pas.

**Contrat** : un refus nommé de plus sur une route existante (résumé OpenAPI de la route mis à jour). Le manifeste
`missions` ne change pas : il ne liste pas les codes de refus de cette route, et D le porte à 0.4.0 dans 1182, sans
croisement.

**Livraison de la suite (2026-12-08)** — `prospera-cabinet-service` **#7** (`dev` `137bbbd`), fusionnée en rebase ;
annonce : docs #1342 (`main` `3aea9f9`). Conforme à l'annonce. Fichiers : `factures.service.ts` (garde et refus nommé),
`factures.controller.ts` (résumé OpenAPI), `honoraires.spec.ts`, `test/honoraires.e2e-spec.ts`,
`scripts/recette/1090/mutations-1090.mjs` ; aucun fichier commun.
**Preuves** : Node 24 (image `verification`) unitaires **29 suites, 375 tests** (dont 4 neufs : refus 409 avec et sans
lignes vides, rien d'écrit ; échéance et adresse modifiables, lignes du temps gardées ; autre origine libre ; suppression
libre) ; **e2e honoraires sur vrai MongoDB en jeu de répliques 11/11** (le neuf : brouillon `TEMPS` préparé par
`preparerBrouillon`, `PUT` avec lignes 409, `PUT` adresse 200 au même total, `DELETE` 204, relu 404) ; **mutations 31/31**
(5 neuves) ; lint des fichiers touchés, tsc, build verts. §1.5 sans objet (aucun module Nest, dépendance ni Dockerfile
changé) ; Docker pour Mongo et Node 24 seulement, verrou 12:48 → 12:52, rendu ; aucun conteneur `grp-c` restant.

## Hors périmètre

Relances automatiques, envoi de la facture par e-mail, rapprochement bancaire (FE-144 écart 8) ; facture au temps passé
(D, 1182) ; rangement des PDF dans document-service ; facturation certifiée de l'OTR (à confirmer, revue du PRD) ;
branchement réel du lien de paiement tant que B n'a pas servi la route (suite de 1090, sans nouvel id).
