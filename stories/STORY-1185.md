# STORY-1185 : l'offre « facturation » de la PME cliente s'installe par le moteur

Status: done — livré le 2026-12-02 (prospera-ventes-service #18, `dev` `62e77ef` ; prospera-auth-service #61, `dev` `61a3437`) ; fiche et contrat annoncés avant le code (prospera-stories #1235, `main` `48d0968`) — lot 8 de D, n° 15

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 15. « Fini quand » : une PME cliente d'un cabinet
installe la facturation seule, sans le reste du distributeur : manifeste, garde, droits, vérifications C13 ; la facture
garde ses mentions légales et sa numérotation sans perte.
**Épic :** EPIC-280 (CH-P5, « la PME cliente facture ses propres clients ») · **Points :** 5 · **Dépend de :** — ;
**→ B** pour la recopie du manifeste `facturation` 1.3.0 au catalogue (plan §6).
**Maquette :** FE-176 (validée le 30/11, bloc FE-173 → 178) : le bandeau « Facturation de l'entreprise » du cabinet
(« Pas installée » avec « Dernier numéro de facture déjà utilisé », « Installée le … », « Bientôt »), réservé à
l'associé ; « Mes ventes » au téléphone du dirigeant. Écarts de FE-176 servis ici : 2 (installer seule), 3 (le droit du
dirigeant), 4 (la reprise du dernier numéro), 5 en partie (le client saisi à la volée). Restent à 1186 : l'écart 1 (le
devis converti en facture) et l'écart 6 (SMS) ; à 1188 : l'écart 7 (Créance et paiement) ; à 1189 : le dossier des faits.
**Dépôts :** `prospera-ventes-service` (D titulaire ; worktree `_wt-d-ventes`, branche `MNV-1185` depuis `origin/dev`
`dcb5d3b`) ; `auth-service` prêté par B (`_wt-d-auth`, `origin/dev` `f47e33d`) pour les droits des rôles.

**Rituel (02/12)** : aucune demande neuve à D chez A, B, C sur ces dépôts ; la demande de A « → D (30/11, bloc FE-173 →
FE-178) », point (6) (installer chez la PME par le cabinet, sans accord préalable du client) est servie ici ; la demande
de B « → D (01/12, STORY-1143) » (`dossierId` et lignes sur les faits) reste à 1189. Aucune PR ouverte sur ventes ni auth.

## Ce qui existait déjà

- **Le moteur** (`platform-catalog-service`, B) : l'offre de l'organisation (`PUT /offres/{organisationId}`) ajoute les
  dépendances dures de chaque module demandé ; `POST /installations` joue un plan `INSCRIRE → VERIFIER → OUVRIR` ; à
  `VERIFIER`, il appelle chaque vérification du manifeste sous l'identité `MOTEUR` (`INSTALLATION_SERVICES`) et n'ouvre
  que sur `VERT` ; à `OUVRIR`, il publie `entitlement.changed` que `ventes` projette (garde des modules).
- **Le manifeste `facturation` 1.2.0** : trois dépendances dures (`catalogue`, `pdv`, `paiement`), donc `pdv` puis
  `reseau` : choisir « facturation » installait tout le distributeur ; trois vérifications déclarées, **aucune servie**.
- **`ventes`** : la garde des modules (`<MODULE>_NOT_ENTITLED`, par module) ; la table d'accès (`/moi/droits`) ; la portée
  réseau (`reseau.portee.changed@1`, échec fermé) ; la facture **d'une commande validée** seulement (numéro `FAC-`, TVA
  par taux, mentions figées de 1065 et 1073, série sans perte de 1052, reprise de la suite de 1061).
- **Le client du cabinet** (1174) : `CLIENT_DIRIGEANT`, `CLIENT_MEMBRE`, **sans droit**, jeton d'audience
  `espace-client` avec `dossiersClient` ; patron de garde de `dossier-service` et `document-service` (`@OuvertAuClient`,
  `403 ESPACE_CLIENT_HORS_PORTEE`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Installée seule par le moteur** : le manifeste `facturation` 1.3.0 n'a plus de dépendance dure ; l'offre
  d'un cabinet qui ne demande que `facturation` ne contient que `facturation` ; `POST /installations` joue ses trois
  vérifications chez `ventes` (`VERT`) et l'ouvre. Prouvé sur la pile `grp-d`, catalogue réel.
- **AC-2 — Le reste est fermé par la garde** : dans l'organisation où seule `facturation` est installée, toute route de
  `commande`, `approvisionnement`, `entrepot` rend **403 `<MODULE>_NOT_ENTITLED`**, sans donnée ; un jeton du client
  (`espace-client`) sur une route qui ne lui est pas ouverte rend **403 `ESPACE_CLIENT_HORS_PORTEE`**.
- **AC-3 — Ouverte par PME, par l'associé** : `PUT /facturation/pme/{dossierId}` (droit
  `facturation:numerotation:administrer`, l'associé) ouvre la facturation d'une PME cliente, reprend son dernier numéro
  (une fois, avant toute facture) et fixe son délai de règlement et son régime fiscal.
- **AC-4 — La facture de la PME** : le dirigeant (`CLIENT_DIRIGEANT`, droit `facturation:facture:emettre`) émet une
  facture à lignes libres pour son entreprise seule ; elle porte l'identité légale de **sa** PME (le dossier client), le
  client, les lignes, la TVA par taux du barème du pays, l'échéance ; ses mentions sont **figées** ; une mention
  manquante refuse l'émission **sans consommer de numéro**.
- **AC-5 — Numérotation sans perte** : une série par PME, `FAC-AAAA-NNNNNN` à la suite du numéro repris ; 50 émissions
  concurrentes donnent 50 numéros consécutifs, sans trou ni doublon ; le rejeu d'une clé d'idempotence rend la même
  facture ; un numéro n'est jamais réémis.
- **AC-6 — Lecture croisée** : une PME ne voit ni ne facture pour une autre (404) ; un cabinet ne voit que les PME de
  son organisation (404) ; le salarié (`CLIENT_MEMBRE`) n'émet rien (403 `DROIT_INSUFFISANT`).
- **AC-7 — Vérifications C13 servies** : `numerotation-continue`, `creances-concordantes`, `referentiel-fiscal-publie`
  sous l'identité `MOTEUR` seule, au contrat `verification-installation@1` (copie à l'octet du catalogue), un critère
  chiffré chacune ; un autre code rend 404 `VERIFICATION_INCONNUE`.

## Décisions retenues par défaut (contestables)

- **D-1185-1 — La PME est un dossier client du cabinet, pas une organisation** (Q-D-49). Le dirigeant est membre de
  l'organisation du cabinet (1174 : `CLIENT_DIRIGEANT`, `dossiersClient`) ; ses ventes vivent dans cette organisation,
  cloisonnées par `dossierId`. Le moteur installe donc `facturation` **dans l'organisation du cabinet** (l'offre ouverte
  au cabinet : le « Bientôt » du bandeau sinon) ; l'associé l'**ouvre** ensuite pour chaque PME (le bouton « Installer
  chez … » du bandeau). C'est aussi ce qui rend 1189 simple : la facture de la PME est déjà dans l'organisation et le
  dossier que la comptabilité de B tient. Une PME organisation à part demanderait une naissance par le moteur, un
  second compte du dirigeant et un lien entre organisations au catalogue : hors des 5 points, et contraire à 1174.
- **D-1185-2 — Le manifeste se desserre** : `facturation` 1.3.0, `depends: []` ; `catalogue`, `pdv`, `paiement` en
  `enrichiPar` avec leur phrase C4 (Q-D-50). Mineure : aucun format stocké ne change, le compteur non plus (C12) ; le
  distributeur garde `catalogue` et `pdv` par `commande` (qui en dépend) et nomme ses modules dans son offre. Une copie
  à part (`facturation-pme`) aurait dédoublé droits, séries et routes.
- **D-1185-3 — 403, pas 404, pour ce qui est hors de l'offre** : la garde des modules (inchangée) rend
  `403 <MODULE>_NOT_ENTITLED` — la route existe, l'organisation ne l'a pas (l'écran en tire « Bientôt »). **404** est
  réservé à l'objet d'un autre (`FACTURATION_PME_INCONNUE`, `FACTURE_INCONNUE`) : rien ne dit qu'il existe.
- **D-1185-4 — Les droits** (`auth-service`, prêté) : `CLIENT_DIRIGEANT` reçoit `facturation:facture:emettre` et
  `facturation:facture:consulter` (sous son audience à part : ventes seul les lit, borné à son dossier) ;
  `CLIENT_MEMBRE` rien ; `CAB_ASSOCIE` reçoit `facturation:numerotation:administrer` (ouvrir pour une PME, reprendre son
  numéro), `facturation:parametres:modifier` (la liste des mentions et les pénalités, ajouté au code : sans lui la
  première facture manque `PENALITES_DE_RETARD`) et `facturation:facture:consulter` ; `CAB_COLLABORATEUR` `facturation:facture:consulter`. Aucun droit neuf :
  ils sont déclarés par le manifeste depuis 1059 ; rien à recopier au catalogue pour eux. `facturation:proforma:gerer`
  viendra au dirigeant avec 1186.
- **D-1185-5 — La facture de la PME est à lignes libres** (FR-42, C4 « sans catalogue ») : `designation`, `quantite`
  (entier ≥ 1), `prixUnitaireHtMineur`, `tauxTvaPourDixMille` ; 1 à 100 lignes ; client en fiche simple (`nom`,
  `adresse?`, `nif?`, `assujettiTva?`, `telephone?`) ; XOF ; TVA par taux sur le total HT du taux, un seul arrondi
  (la règle de 1059 et 1066) ; échéance = émission + délai de la PME (30 jours par défaut). Ni commande, ni Créance
  (sans `paiement` : 1188), ni fait (1189), ni PDF (l'envoi vient avec 1186) — nommés.
- **D-1185-6 — Une série par PME** : `factures@<dossierId>` dans `facturation_series` (le dépôt sans perte de 1052,
  ancre comprise) ; la facture et son numéro dans une transaction `majority` ; un refus (mention, taux) annule tout,
  aucun numéro consommé. Reprise : le dernier numéro au format `FAC-AAAA-NNNNNN` (une autre forme passe par la reprise
  de 1061, nommée), posée une fois ; après la première facture, `409 SERIE_DEJA_ENTAMEE`.
- **D-1185-7 — L'émetteur est la PME** : sa fiche légale vient de son dossier client (`dossier.created` /
  `dossier.updated`, `estLeCabinet: false`), projetée par `facturation` (le plus récent l'emporte ; forme `AUTRE` non
  imprimée, comme 1073). La liste des mentions exigées, les pénalités, l'escompte et la durée de conservation sont les
  paramètres du cabinet (la liste de travail est validée par l'expert-comptable du client, décision du PO du 12/11) ;
  le régime fiscal est posé à l'ouverture de la PME. Les coordonnées de paiement ne sont pas jugées (aucun compte
  d'encaissement sans `paiement` ; 1188).
- **D-1185-8 — Le barème de TVA** : une copie versionnée par pays dans `facturation` (`TG` : 18 %, CGI du Togo) ; un taux
  hors barème `422 TAUX_DE_TVA_HORS_BAREME` ; une PME d'un pays sans barème ne s'ouvre pas (`422
  PAYS_SANS_BAREME_DE_TVA`). Nommé : lire le paquet fiscal publié du pays au lieu de la copie, et les exonérations.
- **D-1185-9 — Les vérifications mesurent ce que `ventes` sait** : `numerotation-continue` (pour les séries `factures`,
  `avoirs` et chaque `factures@<dossier>` : doublons et rangs manquants non déclarés parmi les 100 derniers documents
  jusqu'à la tête du compteur ; un trou déclaré après restauration est nommé, pas compté) ; `creances-concordantes`
  (factures dont la Créance devait s'ouvrir et ne l'est pas : refusée, ou à ouvrir depuis plus de 15 minutes ; une
  facture de PME n'en a pas et n'est pas comptée) ; `referentiel-fiscal-publie` (le pays du dossier propre de
  l'organisation et celui de chaque PME ouverte ont un barème ; un dossier propre pas encore projeté est 🔴). Critères
  du manifeste réécrits à l'identique ; la comparaison des montants avec `paiement` est nommée.
- **D-1185-10 — Le client est borné par son jeton** : `ventes` accepte l'audience `espace-client` ; un client n'atteint
  que les routes `@OuvertAuClient()` et n'y touche que les dossiers de `dossiersClient`, dans l'organisation du jeton.
  Le cabinet (associé, collaborateur) voit toutes les PME de son organisation : `ventes` ne tient pas le portefeuille
  du collaborateur (nommé). La portée réseau ne s'applique pas à la PME (aucun nœud ; `reseau` n'est pas installé).

- **D-1185-11 (au code, constaté par la recette) — la fiche légale de la PME se lit à la source, à l'émission** : les
  faits `dossier.*` d'un dossier CLIENT ne portent ni NIF, ni RCCM, ni capital, ni coordonnées (liste blanche de
  `dossier-service`, D-1073-2 : le bus n'est pas le lieu des identifiants d'un client). La facture de la PME lit donc
  `GET /api/v1/dossiers/{id}` **avec le jeton de l'émetteur** (le dirigeant lit son dossier depuis 1174), avant de
  tirer un numéro, et fige la fiche dans ses mentions ; la projection garde l'identité, le pays et la version. Source
  injoignable : `503 FICHE_DU_DOSSIER_INDISPONIBLE`, aucun numéro consommé ; dossier inconnu de la source : `404`.
  Variable neuve `DOSSIER_SERVICE_URL` (et `DOSSIER_DELAI_MS`, 3 s). Écarté : élargir la liste blanche des faits
  (contrat de B, et le choix de confidentialité de 1073).
- **D-1185-12 — le référentiel de l'installation** : le catalogue n'ouvre `facturation` qu'avec un référentiel de sa
  famille, `zone-franche-togo` seule (seed du catalogue, « écart de famille » déjà nommé, à trancher par le PO) ; la
  preuve en passe un. **→ B** (non bloquante) : la famille de `facturation` devrait admettre le droit commun
  (`syscohada-revise`) — une PME de Lomé n'est pas en zone franche ; `ventes` ne lit aucun référentiel (son barème
  est le sien, D-1185-8).

## Contrat (annoncé avant le code)

Sous `/api/v1`, garde du module `facturation` ; refus de la garde inchangés (`FACTURATION_NOT_ENTITLED`,
`ABONNEMENT_EXPIRE`, `DROIT_INSUFFISANT`, `DROITS_INDISPONIBLES`, `ESPACE_CLIENT_HORS_PORTEE`).

- **`PUT /facturation/pme/{dossierId}`** — cabinet seul, `facturation:numerotation:administrer`. Corps
  `{ dernierNumero?: string | null, delaiDeReglementJours?: 0..365 (30), regimeFiscal?: string | null }`. 200 la vue
  (rejouable : le même corps rend la même vue). Refus : `404 DOSSIER_CLIENT_INCONNU` (dossier client non projeté, ou
  d'une autre organisation) ; `422 NUMERO_HORS_FORMAT` ; `422 PAYS_SANS_BAREME_DE_TVA` ; `409 SERIE_DEJA_ENTAMEE`
  (changer le numéro repris après la première facture).
- **`GET /facturation/pme/{dossierId}`** — `facturation:facture:consulter`, **ouverte au client** (son dossier). Vue :
  `{ dossierId, etat: OUVERTE | NON_OUVERTE, ouverteLe, ouvertePar, delaiDeReglementJours, regimeFiscal, repriseDe,
  prochainNumero, emises }` (pour `NON_OUVERTE` : `prochainNumero` d'une série neuve, le reste `null` ou 0).
- **`POST /facturation/pme/{dossierId}/factures`** — `facturation:facture:emettre`, en-tête `Idempotency-Key`
  (8 à 128), **ouverte au client**. Corps `{ client: { nom, adresse?, nif?, assujettiTva?, telephone? }, lignes: [{
  designation, quantite, prixUnitaireHtMineur, tauxTvaPourDixMille }] }`. 201 la facture `{ factureId, dossierId,
  numero, emiseLe, echeanceLe, devise, client, lignes (avec montantHtMineur), tva [{ tauxTvaPourDixMille, baseHtMineur,
  montantMineur }], montantHtMineur, montantTvaMineur, montantTtcMineur, mentions, emisePar, rejeu }`. Refus : `400`
  (corps, `CLE_D_IDEMPOTENCE_MANQUANTE`) ; `409 FACTURATION_PME_NON_OUVERTE` ; `409 MENTION_OBLIGATOIRE_MANQUANTE`
  (`details.manquantes`, aucun numéro consommé) ; `409 CLE_REUTILISEE_AVEC_AUTRE_CHARGE` ; `422 TAUX_DE_TVA_HORS_BAREME`.
- **`GET /facturation/pme/{dossierId}/factures`** (les plus récentes d'abord, 100 au plus) et
  **`GET /facturation/pme/{dossierId}/factures/{factureId}`** — `facturation:facture:consulter`, ouvertes au client ;
  *(au code : `400 FACTURE_PME_INVALIDE` et `400 OUVERTURE_INVALIDE` nomment le corps refusé, `details.champs` ;
  `503 FICHE_DU_DOSSIER_INDISPONIBLE`, D-1185-11)*
  `404 FACTURE_INCONNUE`.
- Un dossier hors de `dossiersClient` (client) ou d'une autre organisation : **`404 FACTURATION_PME_INCONNUE`**.
- **`POST /instance/facturation/{organisationId}/verifications/{code}`** — identité `MOTEUR` seule, limitée à
  l'organisation du chemin (`403 IDENTITE_DE_SERVICE_REQUISE`, `ORGANISATION_HORS_JETON`) ; 200
  `verification-installation@1` ; `404 VERIFICATION_INCONNUE`.
- Aucun fait neuf, aucun fait changé. Consommation : `dossier.created` / `dossier.updated` déjà lus (1073), les dossiers
  clients ne sont plus écartés. Collections neuves : `facturation_pme`, `facturation_factures_pme`,
  `facturation_dossiers_clients`.

## Fichiers communs (D-L8-1)

`ventes` (D titulaire) : le manifeste `facturation` 1.3.0 (source ici, copie à l'octet et son empreinte dans
`sources-des-manifestes.ts`), la stratégie JWT et la configuration (audience `espace-client`), les invariants d'accès
et de cloisonnement (`acces.invariant.spec.ts`, `pile-du-moteur.invariant.spec.ts`), la copie du schéma
`verification-installation.schema.json` (empreinte dans `ORIGINE.json`). Aucune migration (index Mongoose), aucune
dépendance, aucun Dockerfile. `auth-service` (prêté) : `table-d-acces-cabinet.ts`, `tenant-system-roles.ts` et leurs
gardes ; dit dans la ligne de passation.

## Demandes

- **→ B (catalogue)** : recopier le manifeste `facturation` 1.3.0 (`prospera-stories` `manifestes/facturation.manifest.ts`)
  à sa fusion ; sans elle, l'offre « facturation » du catalogue tire encore `catalogue`, `pdv`, `reseau`, `paiement`.
  Information : l'adresse `facturation=http://<ventes>` dans `INSTALLATION_SERVICES` des piles qui installent.
- **→ A** (information) : les types de FE-176 (bandeau et « Mes ventes ») se génèrent de l'OpenAPI vivant de `ventes`.

## Nommé pour plus tard

- La comparaison des montants de `creances-concordantes` avec `paiement` (TTC − avoirs = reste dû + encaissements).
- Le barème lu du paquet fiscal publié du pays, et les exonérations (taux 0 avec leur mention légale).
- Le PDF et l'envoi de la facture de la PME (1186) ; la Créance et le lien de paiement (1188) ; le `dossierId` et les
  lignes sur les faits (1189) ; une reprise de suite d'un autre format que `FAC-AAAA-NNNNNN` (patron de 1061).
- Le portefeuille du collaborateur (il voit toutes les PME du cabinet) ; le plan d'effacement C13 de `facturation`.

## Livré (2026-12-02)

- **prospera-ventes-service #18** (`dev` `62e77ef`) : manifeste `facturation` 1.3.0 (copie de `48d0968`) ;
  `src/modules/facturation/pme/` (barème, facture à lignes libres, ouverture, émission dans la transaction du numéro,
  série `factures@<dossier>`, fiche légale lue à la source, projection des dossiers clients) ;
  `src/modules/facturation/instance/` (les trois vérifications C13, contrôleur `MOTEUR`) ;
  `src/common/espace-client/` et `JwtAuthGuard` (le client du cabinet borné) ; `refus.nonTraitable` (422) ; copie
  `verification-installation.schema.json` ; recette `scripts/recette/1185/`.
- **prospera-auth-service #61** (`dev` `61a3437`, rebasée après #62 de C) : `CLIENT_DIRIGEANT` ←
  `facturation:facture:emettre`, `facturation:facture:consulter` ; `CAB_ASSOCIE` ← `facturation:numerotation:administrer`,
  `facturation:parametres:modifier`, `facturation:facture:consulter` ; `CAB_COLLABORATEUR` ← `facturation:facture:consulter`.
- **Catalogue** (B) : recopie du manifeste 1.3.0, platform-catalog-service #120 (`dev` `5d51cf6`).

## Preuves

- **Node 25** : unitaires ventes 70 → 71 suites vertes hors client Kafka natif (`app-cablage`, `app.module` : Node 24) ;
  auth : rbac, droits, rôles 24/24 suites, 435 tests (après rebase sur `1a22a7d`).
- **Node 24** (étage `verification`, archive `git`) : unitaires 71/71 suites (789 tests) ; e2e 2/2 suites (32 tests ; l'offre seule : `commande`, `approvisionnement`, `entrepot` en 403 `<MODULE>_NOT_ENTITLED`, le jeton du client hors portée en 403 `ESPACE_CLIENT_HORS_PORTEE`, un jeton de client sans dossiers lisibles en 401) ; intégration
  (MongoDB réel en jeu de répliques, ancre des séries) 19/19 suites (212 tests ; le banc de la PME rejoué vert après ses deux correctifs, 6/6) — dont `facturation-pme-http` : ouverture et
  reprise, refus nommés, mention manquante et taux hors barème sans numéro, fiche indisponible (503) sans numéro,
  **50 émissions concurrentes ⇒ `FAC-2026-000143 → 000192`** et 5 pour une autre PME en même temps (sa série),
  lecture croisée (PME, cabinet, salarié, associé qui n'émet pas), vérifications sous `MOTEUR` (VERT, puis ROUGE sur
  une pièce supprimée ou un pays sans barème).
- **Mutations** : ventes **37/38** tuées (1 équivalente : les comptes imprimés du cabinet, alors qu'aucun compte n'est
  connu de la PME) ; auth **3/3**.
- **Pile `grp-d`** (prospera-recette + `ventes`, images des branches ; catalogue `5d51cf6`) : **passe 5 verte, 6/6, `BILAN-1185` 31/31** — cabinet neuf (inscription, adresse, KYC) ; `facturation` installée **seule** par le moteur (offre `["facturation"]`, plan `TERMINE`, les trois vérifications `VERT` rendues par `ventes`, aucun autre module) ; `facturation` 1.3.0 en service chez `ventes` ; `commande`, `approvisionnement`, `entrepot` en 403 `<MODULE>_NOT_ENTITLED` ; deux dossiers clients projetés ; mentions réglées et facturation de Kossi ouverte à `FAC-2026-000142` ; Komlan invité, activé avec son second facteur (jeton `espace-client`, son seul dossier) : `FAC-2026-000143` (70 000 HT, 12 600 TVA, 82 600 TTC ; NIF, RCCM, régime de Kossi), rejeu identique, **20 émissions concurrentes `000144 → 000163`**, bandeau « 21 émises, prochaine `000164` » ; lecture croisée (la Boulangerie en 404, quatre routes non ouvertes en 403 `ESPACE_CLIENT_HORS_PORTEE`, l'associée en 403 `DROIT_INSUFFISANT`) ; **0 secret sur 18** dans les journaux de `ventes`, du catalogue et d'auth. Passes 1 → 4 rouges, chacune corrigée : référentiel de famille exigé à `OUVRIR` (D-1185-12), Kafka `unhealthy` (attente ajoutée), fiche légale absente des faits d'un dossier client (D-1185-11), amorçage construit depuis un checkout en travail (archive `origin/dev` de paiement).
- **Verrou Docker** : sessions 07:18 → 07:42 (Node 24), 07:55 → 08:12 (Node 24, images), 08:26 → 08:42, 08:42 → 08:56, 08:57 → 09:22 (**38 min : dépassement dû au démarrage à froid de la pile, B et C prévenus**), 09:47 → 10:10, 10:26 → 10:37 ; rendu à chaque fois par `trap EXIT` ; aucun conteneur `grp-d`.

## Pièges

- **Un paramètre par défaut avale `undefined`** (déjà vu à 1180) : `jetonClient(undefined)` signait les dossiers par
  défaut ; le cas « sans dossiers » se signe `null`.
- **Le cache des droits est par membre** (déjà vu à 1065) : un même `sub` avec deux jeux de droits dans un banc rend le
  premier ; un membre par jeu de droits.
- **Le catalogue exige un référentiel de famille** à `OUVRIR` (D-1185-12) : le plan reste `EN_ATTENTE` sans lui, ses
  vérifications déjà `VERT`.
- **Les faits d'un dossier client ne portent pas la fiche légale** (D-1185-11) : seule la pile l'a montré (le banc
  d'intégration semait une projection trop riche) ; le banc sème désormais ce que les faits portent.
- **Kafka `unhealthy` au lever d'un service** sur un poste chargé : la pile attend Kafka sain (boucles de 10 s, relance
  une fois) avant la recette. **Démarrage à froid** de la pile de recette : 15 min pour les cinq services de base.
- **Prettier réécrit les copies JSON « à l'octet »** (piège connu) : ne jamais le lancer sur `src/socle/instance/contrat/`.
- **Éditer un script bash pendant qu'il tourne** le corrompt : arrêter, éditer, relancer.
