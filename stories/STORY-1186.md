# STORY-1186 : le devis et la proforma, acceptés en ligne, puis convertis en facture

Status: done — livré le 2026-12-02 (prospera-ventes-service #19, `dev` `bfec2c2` ; prospera-notification-service #103,
`dev` `9aa4b43` ; prospera-auth-service #65, `dev` `ac39c83`) ; fiche et contrat annoncés avant le code
(prospera-stories #1261, `main` `234af75`) — lot 8 de D, n° 16

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 16. « Fini quand » : devis numéroté, lien public
d'acceptation (patron du lien de 1089 : usage unique, expiration, signataire déclaré) ; acceptation tracée (qui, quand,
empreinte) ; conversion en facture sans ressaisie.
**Épic :** EPIC-280 (CH-P5, « la PME cliente facture ses propres clients ») · **Points :** 8 · **Dépend de :** 1185
(fusionnée : ventes #18, `dev` `62e77ef`).
**Maquette :** FE-176 (validée le 30/11, bloc FE-173 → 178) : « Mes ventes » au téléphone du dirigeant (« Faire un
devis », « Faire une proforma », « À faire », « Devis et proformas », « Factures ») ; la page du client de la PME, sans
compte (identité de la PME, le devis, « J'accepte ce devis » avec son nom, « Ce devis ne me convient pas ») ; les trois
chiffres du bandeau du cabinet. Écarts servis ici : 1 (le devis accepté converti en facture), 6 (le SMS du lien et du
code, par `notification`). Choix par défaut de FE-176 retenus (validés le 30/11) : code SMS pour accepter (Q2) ;
« Transformer en facture » émet tout de suite (Q3) ; devis valable 15 jours, lien 7 jours (Q4) ; le cabinet ne voit
que trois chiffres (Q5).
**Dépôts :** `prospera-ventes-service` (D titulaire ; worktree `_wt-d-ventes`, branche `MNV-1186` depuis `origin/dev`
`62e77ef`) ; `prospera-notification-service` (D titulaire depuis le 01/12 ; worktree `_wt-d-notif`) pour l'appelant
`ventes-service` et deux modèles SMS ; `auth-service` prêté par B (`_wt-d-auth`) pour le droit du dirigeant.

**Rituel (02/12)** : demande de A « → D (30/11, bloc FE-173 → FE-178) », point (4) (devis et proforma de la PME :
acceptation par code SMS sans compte, patron du lien de 1089, transformation en facture sans trou de numérotation)
servie ici ; les avoirs de la PME en série `AV-` (même point) restent nommés (FE-176 écart 10 : l'avoir se fait avec le
cabinet). Aucune autre demande neuve à D chez A, B, C sur ces dépôts. La demande 3 de C (dossier-service,
`missions.mission.signee@1`) est servie en parallèle par une autre sous-session de D.

## Ce qui existait déjà

- **1185** : la facturation de la PME ouverte par l'associé (`facturation_pme`), la facture du dirigeant à lignes libres
  (`POST /facturation/pme/{dossierId}/factures`), série `factures@<dossierId>` sans perte, TVA par taux au barème du pays,
  fiche légale lue chez `dossier-service` avec le jeton de l'émetteur (D-1185-11), mentions figées, le jeton du client
  (`espace-client`) borné à ses dossiers (`@OuvertAuClient`, `dossierBorne`).
- **1065** : le lien public d'une facture (jeton 128 bits, empreinte SHA-256 seule gardée, route publique
  `@RoutePubliqueDuModule`, débit limité par adresse) — il donne un PDF, jamais une acceptation.
- **1089 de C** (`prospera-cabinet-service`, `missions/domaine/lien.ts`) : le patron du lien d'acceptation — usage
  unique, expiration, code à six chiffres par SMS valable 15 minutes et gardé en empreinte salée par le lien, trois codes
  faux puis blocage, cinq codes au plus, signataire déclaré, téléphone masqué ; envoi par la route directe de
  `notification` (`POST /api/v1/service/envois`, jeton de service).
- **Le manifeste `facturation`** déclare `facturation:proforma:gerer` (« créer, envoyer, relancer, convertir ») depuis
  1059 ; aucun rôle du cabinet ni du client ne le porte ; aucune route de devis ni de proforma n'existe.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le brouillon n'a pas de numéro** : le dirigeant (`facturation:proforma:gerer`) compose un devis ou une
  proforma (client : nom, téléphone, adresse, NIF facultatifs ; lignes libres de 1185 ; validité 15 jours par défaut),
  le modifie, le supprime, sans consommer de numéro.
- **AC-2 — Numéroté à l'envoi, sans perte** : l'envoi tire le numéro de la série de la PME (`DEV-AAAA-NNNNNN` ou
  `PRO-AAAA-NNNNNN`, séries `devis@<dossierId>` et `proformas@<dossierId>`), fige le devis (émetteur lu à la source,
  client, lignes, TVA par taux, totaux, validité) et son **empreinte SHA-256**, crée le lien (7 jours, jamais au-delà de
  la validité) et l'envoie par SMS au téléphone déclaré. Un refus (fiche indisponible, PME non ouverte, taux hors barème,
  téléphone manquant) ne consomme aucun numéro ; un numéro annulé n'est jamais repris ; envois concurrents : numéros
  consécutifs, sans trou ni doublon.
- **AC-3 — Le lien du patron de 1089** : sans compte ; jeton 128 bits dont seule l'empreinte est gardée ; usage unique
  (fermé par l'acceptation, le refus, l'expiration, l'annulation du devis, le remplacement par un nouveau lien, ou trois
  codes faux) ; code à six chiffres par SMS, 15 minutes, cinq codes au plus par lien ; débit limité par adresse ; chaque
  refus est un code nommé (l'écran en fait une phrase).
- **AC-4 — L'acceptation est tracée** : nom déclaré (prérempli du client, modifiable), date et heure, canal `CODE_SMS`,
  téléphone masqué, empreinte du devis et **empreinte de l'acceptation** (recalculables : un test les recalcule) ;
  lisibles sur la fiche du devis ; un devis accepté ne l'est qu'une fois (deux acceptations concurrentes : une seule
  passe). Le refus du client est tracé de même (motif facultatif).
- **AC-5 — Conversion sans ressaisie** : « Transformer en facture » (`facturation:facture:emettre`, `Idempotency-Key`)
  émet la facture de 1185 depuis le devis accepté : mêmes client, lignes, prix, TVA, totaux ; numéro `FAC-` suivant de la
  série de la PME (suite reprise comprise) ; mentions figées ; la facture porte le devis d'origine. **Un devis ne se
  facture qu'une fois** (deux conversions concurrentes avec deux clés : une facture, un seul numéro consommé) ; un devis
  non accepté est refusé sans numéro.
- **AC-6 — Lecture croisée** : une PME ne voit, n'envoie ni ne convertit les devis d'une autre (404) ; un cabinet ne
  voit les devis que de son organisation ; le salarié (`CLIENT_MEMBRE`) n'agit pas (403) ; un jeton de lien ne donne que
  son devis. Le cabinet ne lit que trois chiffres (devis en attente, acceptés à transformer, factures émises).
- **AC-7 — La numérotation continue reste vraie** : la vérification C13 `numerotation-continue` contrôle aussi les
  séries de devis et de proformas de chaque PME ouverte.

## Décisions retenues par défaut (contestables)

- **D-1186-1 — Un seul objet, deux types** : `DEVIS` et `PROFORMA` partagent le cycle (brouillon → envoyé → accepté ou
  refusé → facturé ; annulé), le lien et la conversion ; ils diffèrent par la série et le titre. Statuts stockés :
  `BROUILLON`, `ENVOYE`, `ACCEPTE`, `REFUSE`, `ANNULE`, `FACTURE` ; `EXPIRE` est **lu** (envoyé dont la validité est
  passée), aucun travail planifié ne l'écrit.
- **D-1186-2 — Une série par PME et par type** : `devis@<dossierId>` (`DEV-`) et `proformas@<dossierId>` (`PRO-`), au
  format de la facture (`AAAA-NNNNNN`), dans `facturation_series` (le dépôt sans perte de 1052, ancre comprise) ; pas
  de reprise d'un dernier numéro (une PME n'apporte pas de suite de devis ; nommé si un pilote le demande).
- **D-1186-3 — L'envoi fige** : dans la transaction du numéro, le devis passe `ENVOYE` avec son numéro, l'émetteur (la
  fiche légale lue chez `dossier-service` avec le jeton du dirigeant, comme D-1185-11 : nom, sigle, NIF, RCCM, adresse,
  téléphone), ses montants, `valableJusquAu` (envoi + validité) et l'empreinte du devis ; le lien naît dans la même
  écriture. Le SMS part **après** l'acquittement ; son issue (`ENVOYE`, `NON_CONFIGURE`, `ECHEC`) est rendue, et
  l'adresse du lien est rendue au dirigeant **une fois** (il peut la transmettre lui-même) ; un nouveau lien remplace
  l'ancien (`POST …/liens`).
- **D-1186-4 — Le lien** (patron de 1089, mesures de 1065) : jeton de 16 octets (base64url, 22 caractères), empreinte
  SHA-256 seule gardée ; 7 jours, borné par la validité du devis ; code six chiffres, 15 minutes, empreinte salée par le
  lien, comparaison à temps constant ; trois codes faux ⇒ `LIEN_BLOQUE` ; cinq codes au plus ⇒ `CODES_EPUISES` ; un
  lien remplacé rend `410 LIEN_REMPLACE` (son empreinte reste connue pour le dire), jamais le devis.
- **D-1186-5 — Le refus du client ne demande pas de code** (Q-D-51) : le lien lui-même est le secret porté au téléphone
  déclaré ; refuser n'engage rien et le dirigeant peut refaire un devis. L'acceptation, elle, exige le code.
- **D-1186-6 — Les empreintes** : empreinte du devis = SHA-256 du JSON canonique `[type, numero, dossierId, émetteur
  (raisonSociale, nif, rccm, adresse), client (nom, adresse, nif, téléphone), lignes, tva, HT, TVA, TTC, devise,
  envoyeLe, valableJusquAu]` ; empreinte de l'acceptation = SHA-256 de `[empreinte du devis, nom déclaré, acceptéLe
  (ISO), canal, lienId, téléphone masqué]`. Aucune adresse IP n'est gardée (donnée personnelle sans usage ici).
- **D-1186-7 — La conversion réutilise l'émission de 1185** : même lecture de la fiche, même jugement des mentions,
  même série `factures@<dossierId>`, dans une seule transaction qui fait aussi passer le devis `ACCEPTE → FACTURE` sous
  condition (aucun numéro consommé si la condition échoue) ; un index unique sur `devisId` dans les factures de la PME en
  est le filet. La facture garde `devisId` et `devisNumero`. Un devis accepté reste convertible après sa validité
  (l'acceptation a eu lieu dans la validité).
- **D-1186-8 — Les droits** : `facturation:proforma:gerer` (composer, envoyer, renvoyer, annuler, lire les devis) au
  seul `CLIENT_DIRIGEANT` (`auth-service`, prêté ; hors jeton, comme 1185) ; la conversion exige
  `facturation:facture:emettre` (déjà au dirigeant). Le cabinet ne lit pas le détail des devis (FE-176 Q5) : la vue de
  la PME (`GET /facturation/pme/{dossierId}`) gagne `devisEnAttente` et `devisATransformer`.
- **D-1186-9 — Le SMS passe par `notification`** (route directe, appelant `ventes-service`, jeton de service) : modèles
  système `facturation-devis-lien` (SMS : `emetteur`, `document`, `numero`, `lien`, `expireLe`) et
  `facturation-devis-code` (SMS : `code`, `minutes`), fr et en, **porteurs de secret** (jamais par le bus, jamais au
  journal des variables).
  Quand le SMS de l'organisation n'est pas réglé (aucune configuration : `NOTIFICATION_SERVICE_URL`,
  `NOTIFICATION_JETON_DE_SERVICE` ; ou `notification` répond `422 CANAL_NON_CONFIGURE`, `PASSERELLE_NON_CONFIGUREE`,
  `PASSERELLE_DESACTIVEE` ou `DOMAINE_NON_VERIFIE`), le devis s'envoie quand même : numéro consommé, devis figé, `sms:
  NON_CONFIGURE`, lien rendu au dirigeant, qui le transmet lui-même. La réponse l'avertit (`acceptationEnLigne:
  false`, `avertissement: { code: SMS_NON_PRET, canal: sms, motif? }`). Le client peut lire et refuser le devis, pas
  l'accepter en ligne tant que le SMS n'est pas réglé ; le même lien permet d'accepter dès qu'il l'est. Sa demande de
  code rend `422 CODE_NON_REMIS` (contacter l'entreprise, ne pas réessayer) ; `503 ENVOI_DU_CODE_INDISPONIBLE` reste
  réservé à une panne. Dans les deux cas aucun code n'est gardé ni décompté. Un état que `notification` ne permet pas
  de vérifier ne vaut pas « non réglé ».
  *Amendée le 24/12 : arbitrage PO, décision gardée avec un avertissement.*
- **D-1186-10 — Les routes publiques sont une exemption nommée** : l'invariant d'accès admet, pour `facturation`, la
  liste exacte des routes publiques (le lien de facture de 1065 et les quatre routes du lien de devis), au lieu de « GET
  seulement ».
- **D-1186-11 — Aucun fait neuf** : `facturation.proforma.changed@1` (déclaré) et le `dossierId` des faits restent à
  1189 ; la facture convertie, comme celle de 1185, n'ouvre pas de Créance (1188).

- **D-1186-12 (au code) — les mentions de la future facture se jugent à l’envoi** : un devis envoyé ne se corrige plus ;
  si la facture qui en naîtrait manquait d’une mention (par exemple le NIF d’un client dont on ne sait s’il est
  assujetti, règle de 1185), l’envoi est refusé `409 MENTION_OBLIGATOIRE_MANQUANTE` (`details.manquantes`, fiches de la
  PME), sans numéro. La conversion rejuge tout de même (les paramètres du cabinet ont pu changer entre-temps).

## Contrat (annoncé avant le code)

Sous `/api/v1/facturation/pme/{dossierId}`, garde du module `facturation`, ouvertes au client (jeton `espace-client`,
son dossier) ; refus de la garde inchangés. `devis` désigne le devis comme la proforma.

- **`POST /devis`** — `facturation:proforma:gerer`. Corps `{ type: DEVIS | PROFORMA, client: { nom, telephone?, adresse?,
  nif?, assujettiTva? }, lignes: [{ designation, quantite, prixUnitaireHtMineur, tauxTvaPourDixMille }] (1..100),
  validiteJours?: 1..90 (15) }`. 201 la vue `{ devisId, dossierId, type, statut: BROUILLON, numero: null, client, lignes,
  tva, montantHtMineur, montantTvaMineur, montantTtcMineur, devise, validiteJours, envoyeLe, valableJusquAu, emetteur,
  empreinteDuDevis, lien, acceptation, refus, factureId, factureNumero, revision }`.
- **`PUT /devis/{devisId}`** (même corps ; brouillon seul) — 200 ; **`DELETE /devis/{devisId}`** (brouillon seul) — 204.
- **`GET /devis`** (les plus récents d'abord, 100 au plus) et **`GET /devis/{devisId}`** — `facturation:proforma:gerer`.
- **`POST /devis/{devisId}/envoi`** — `facturation:proforma:gerer`. 200 `{ devis, lien: { lienId, adresse, expireLe },
  sms: ENVOYE | NON_CONFIGURE | ECHEC, acceptationEnLigne: boolean, avertissement?: { code: SMS_NON_PRET, canal: sms,
  motif?: CANAL_NON_CONFIGURE | PASSERELLE_NON_CONFIGUREE | PASSERELLE_DESACTIVEE | DOMAINE_NON_VERIFIE } }`.
  `avertissement` n'est présent que si `acceptationEnLigne` est `false`.
- **`POST /devis/{devisId}/liens`** — `facturation:proforma:gerer` ; devis `ENVOYE` et encore valable ; l'ancien lien
  est remplacé. Même réponse.
- **`POST /devis/{devisId}/annulation`** — `facturation:proforma:gerer` ; devis `ENVOYE` ou `ACCEPTE` ; le lien se
  ferme, le numéro reste. 200 la vue.
- **`POST /devis/{devisId}/facture`** — `facturation:facture:emettre`, en-tête `Idempotency-Key` (8 à 128). 201 la
  facture de 1185 (`+ devisId`, `devisNumero`, `rejeu`).
- Refus : `400 DEVIS_INVALIDE` (`details.champs`), `CLE_D_IDEMPOTENCE_MANQUANTE` ; `404 FACTURATION_PME_INCONNUE`,
  `DEVIS_INCONNU` ; `409 FACTURATION_PME_NON_OUVERTE`, `DEVIS_DEJA_ENVOYE` (modifier, supprimer ou envoyer un devis qui
  n'est plus un brouillon), `DEVIS_NON_ENVOYABLE` (nouveau lien ou annulation hors des statuts admis), `DEVIS_NON_ACCEPTE`,
  `DEVIS_DEJA_FACTURE` (`details.factureId`), `MENTION_OBLIGATOIRE_MANQUANTE`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE` ;
  `422 TELEPHONE_DU_CLIENT_MANQUANT`, `TAUX_DE_TVA_HORS_BAREME`, `PAYS_SANS_BAREME_DE_TVA` ; `503
  FICHE_DU_DOSSIER_INDISPONIBLE` (aucun numéro consommé).
- **Routes publiques** `/api/v1/facturation/devis-publics/{jeton}` (sans compte ; 20 requêtes par minute et par
  adresse ; `Cache-Control: no-store`) : `GET` (le devis figé : type, numéro, émetteur, client, lignes, TVA, totaux,
  validité, signataire déclaré et téléphone masqué, état du lien, `acceptationEnLigne: boolean` : `false` quand le SMS
  de l'entreprise n'est pas réglé, sans le motif, état relu une fois par minute au plus) ; `POST /code` (202
  `{ telephoneMasque, expireLe, essaisRestants }`) ; `POST /acceptation` `{ code, nom }` (200 `{ statut: ACCEPTE, acceptation: { nomDeclare,
  accepteLe, canal: CODE_SMS, telephoneMasque, empreinteDuDevis, empreinteDeLAcceptation } }`) ; `POST /refus`
  `{ motif? }` (200). Refus : `404 LIEN_INCONNU` (inconnu ou mal formé : la même réponse) ; `410 LIEN_EXPIRE`,
  `LIEN_REMPLACE`, `LIEN_DEJA_UTILISE`, `LIEN_BLOQUE`, `DEVIS_ANNULE`, `DEVIS_PLUS_VALABLE` ; `422 CODE_FAUX`
  (`details.essaisRestants`), `CODE_EXPIRE`, `CODE_NON_DEMANDE`, `CODE_NON_REMIS`,
  `ACCEPTATION_INVALIDE` ; `409 CODES_EPUISES` ; `503 ENVOI_DU_CODE_INDISPONIBLE`.
- **Vue de la PME** (`GET /facturation/pme/{dossierId}`, 1185) : `+ devisEnAttente`, `devisATransformer` (champs
  ajoutés, rien ne change ni ne disparaît).
- **Facture de la PME** (1185) : `+ devisId`, `devisNumero` (`null` pour une facture émise directement).
- **`notification`** : appelant de service `ventes-service` (`JETONS_DE_SERVICE=ventes-service:<jeton ≥ 32>`), périmètre
  limité aux deux modèles `facturation-devis-lien` et `facturation-devis-code`.
- Aucun fait neuf ni changé. Collection neuve `facturation_devis_pme` ; index neuf (unique, partiel) `devisId` sur
  `facturation_factures_pme`.

## Fichiers communs (D-L8-1)

`ventes` (D titulaire) : `src/config/configuration.ts` (adresse publique des liens de devis, adresse et jeton de
`notification`), `.env.example`, l'invariant `src/acces.invariant.spec.ts` et `src/socle/acces/route-publique.decorator.ts`
(la liste des routes publiques admises). Aucun manifeste changé (le droit et le fait sont déclarés depuis 1059), aucune
migration (index Mongoose), aucune dépendance, aucun Dockerfile. `notification` (D titulaire) :
`appelants-de-service.ts`, `porteur-de-secret.ts`, le catalogue des modèles système (manifeste inchangé : il ne liste
ni modèles ni appelants). `auth-service` (prêté) : `table-d-acces-cabinet.ts` ou `tenant-system-roles.ts` et leurs gardes ;
dit dans la ligne de passation.

## Demandes

- **→ A** (information) : les types de « Mes ventes » et de la page publique du devis se génèrent de l'OpenAPI vivant de
  `ventes` ; la page publique appelle `/facturation/devis-publics/{jeton}` (l'adresse du lien est
  `FACTURATION_DEVIS_LIENS_BASE_URL` + jeton : à pointer vers la page de A au déploiement).

## Nommé pour plus tard

- Le PDF du devis et celui de la facture de la PME, et l'envoi de la facture (« Envoyer à … ») : avec le lien de
  paiement (1188).
- Le fait `facturation.proforma.changed@1` et `facturation.realite.constatee@1` (`PROFORMA_ACCEPTEE`, `REFUSEE`) : 1189.
- La relance d'un devis sans réponse (le droit la promet) ; la reprise d'une suite de devis ; les avoirs de la PME
  (série `AV-` de la PME, avec le cabinet).
- Le catalogue d'articles et le carnet de clients de la PME (FE-176 écart 5 : lignes libres et client saisi à la volée).

## Livré (2026-12-02)

- **prospera-ventes-service #19** (`dev` `bfec2c2`, arbre éprouvé = arbre fusionné, `8014d7e`) :
  `src/modules/facturation/pme/devis/` (fonctions pures `devis.ts`, schéma `facturation_devis_pme`, service
  `DevisDesPme`, contrôleur du dirigeant, contrôleur public `devis-publics`, port `EnvoiAuClientDeLaPme` et son
  adaptateur vers `notification`) ; `FacturationsDesPme.convertir` (chemin commun avec l'émission de 1185) ; vue de la
  PME (`devisEnAttente`, `devisATransformer`) ; facture (`devisId`, `devisNumero`, index unique partiel) ; vérification
  `numerotation-continue` étendue aux séries de devis et de proformas ; communs : configuration et validation
  d'environnement, invariant des routes publiques (liste exacte). Aucun manifeste, aucune migration, aucun fait.
- **prospera-notification-service #103** (`dev` `9aa4b43`) : appelant de service `ventes-service`, périmètre limité à
  `facturation-devis-lien` et `facturation-devis-code` (SMS, fr et en, porteurs de secret) ; la garde « un lien ne part
  qu'en e-mail » admet `facturation-devis-lien` en SMS (exception nommée). Manifeste inchangé.
- **prospera-auth-service #65** (`dev` `ac39c83`, prêté par B) : `CLIENT_DIRIGEANT` ← `facturation:proforma:gerer` (hors
  jeton) ; aucun autre rôle.

## Preuves

- **Node 24** (archive git de l'arbre de la PR, MongoDB 7 en jeu de répliques sur un réseau `grp-d-1186`) : unitaires
  **72/72 suites (826 tests)** ; e2e **2/2 (32)** ; intégration **20/20 suites (219 tests)**, dont `devis-pme-http`
  **7/7** — parcours complet (brouillon sans numéro et modifié, envoi `DEV-2026-000001` figé, SMS du lien capturé,
  jeton jamais gardé, empreinte du devis recalculée dans le test, page publique sans identifiant interne ni téléphone en
  clair, `CODE_NON_DEMANDE`, `CODE_FAUX`, acceptation tracée et son empreinte recalculée, lien fermé, bandeau du cabinet,
  conversion `FAC-2026-000143` ligne à ligne, rejeu, `DEVIS_DEJA_FACTURE`, piste) ; proforma `PRO-`, brouillon supprimé
  sans numéro, refus sans code tracé, devis refusé non facturable ; lien bloqué au troisième code faux, lien remplacé
  (`410 LIEN_REMPLACE`), cinq codes au plus, code expiré à 15 min, lien expiré à 7 jours, devis `EXPIRE` à sa validité ;
  annulation (lien fermé, numéro gardé, suivant `DEV-…000002`) ; refus sans numéro (téléphone, fiche indisponible, PME
  non ouverte, mention manquante, taux hors barème), SMS non configuré (devis envoyé, code `503`, aucun code gardé) ;
  **concurrence** : 20 envois ⇒ `DEV-2026-000001 → 000020`, 5 envois d'un même brouillon ⇒ un numéro (`000021`), 2
  acceptations du même code ⇒ une, **10 conversions d'un même devis ⇒ une facture, un numéro** ; vérification C13
  `numerotation-continue` VERT puis ROUGE sur un devis supprimé (série `devis@<dossier>` nommée) ; lecture croisée (PME
  voisine, autre cabinet, salarié, associé). `npm run build`.
- **Mutations** : service **12/12** (intégration), fonctions pures **8/8** — toutes rouges sur leur assertion (deux
  réécrites pour compiler). Notification 2/2, auth 1/1 (sous-agent, Node 25).
- **§1.5** : `docker compose -p grp-d --profile facturation up --build` de `ventes` : **healthy**, `/health` 200, route
  publique `404 LIEN_INCONNU` sans jeton, route du dirigeant `401`, aucune `UnknownDependenciesException`, puis `down -v`.
- **Node 25** : `tsc`, lint des fichiers touchés ; notification 1 913 tests (modèles, envoi, config, common), auth 313.
- **Non joué (nommé)** : la recette de bout en bout sur la pile `grp-d` (notification réelle et faux agrégateur SMS de
  `prospera-recette`) — le contrat de la route directe est celui de 1089, chaque côté est éprouvé ; à jouer avec la
  recette de 1188 (relances par SMS, même chemin).
- **Verrou Docker** : 12:41 → 12:48 (intégration sous Node 25 impossible : `AppModule` charge le client Kafka natif),
  12:48 → 12:51, 12:51 → 12:52, 12:54 → 12:55, 13:00 → 13:05 (mutations), 13:15 → 13:21 (complet), 13:25 → 13:27
  (compose) ; rendu à chaque fois par `trap EXIT` ; 90 s au moins avant toute reprise (consigne du 02/12) ; aucun
  conteneur `grp-d`.

## Pièges

- **Les bancs d'intégration de `ventes` chargent `AppModule`** (`gardesGlobalesDeclarees`) : le client Kafka natif ne se
  charge pas sous Node 25 ; l'intégration se joue sous Node 24 (Docker), Mongo sur un réseau à part. `jest` reste
  ouvert après un `beforeAll` en échec : toujours `--forceExit` dans un script sous le verrou.
- **Défense en profondeur et mutations** : plusieurs gardes (pré-contrôle, filtre de la transaction, index unique)
  rendent une mutation isolée équivalente ; on mute le point qui n'a pas de double, et l'on ajoute le test qui manque
  (cinq envois concurrents d'un même brouillon).
- **La mention du client** : un client dont on ne sait s'il est assujetti exige un NIF (règle de 1185) ; sans le
  juger à l'envoi, un devis accepté ne pouvait plus devenir facture (D-1186-12).
- **`@Get()` porte le chemin `/`** : l'aide `routesDe` de l'invariant d'accès écrivait `…/{jeton}//` ; normalisée.
