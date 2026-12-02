# STORY-1089 : Le catalogue du cabinet et la lettre de mission

Status: in-progress (2026-12-02, groupe C, lot 8, n° 15 du plan) — fiche écrite juste avant le code, d'après l'épic
(`epics-services-cabinet-2026-11-18.md`, EPIC-268, lot M1), le PRD (FR-12, FR-13, FR-18), et les demandes de A lues
avant d'écrire : « → C (29/11, FE-144) » et « → C (30/11, AP-50 → AP-53) » point 2 (journal du groupe A).

**Service :** `prospera-cabinet-service` (**neuf** : ce story en pose le socle et le premier commit), module `missions`
(M39) · **Points :** 8 · **Epic :** EPIC-268
**Dépend de :** le dépôt créé vide par l'utilisateur (fait).
**Débloque :** STORY-1090 (factures d'honoraires) ; D : STORY-1181 → 1184 (D-L8-2 : D entre dans le dépôt après la
fusion de 1089 ; 1181 → 1183 attendent aussi 1090) ; FE-144 (écran), AP-52 (console, côté lecture).

---

## Pourquoi

« Je compose la mission d'un client depuis mon catalogue, et j'obtiens une lettre que le client signe. » Le cabinet tient
ses prestations (forfait, abonnement, au volume), compose pour un dossier client une mission (prestations, prix, date
d'effet, durée, périmètre, responsable), produit la lettre depuis son modèle (copie du modèle de base publié par Money
Vibes), l'envoie, et la fait signer par scan ou par un lien d'acceptation sans compte. La mission signée s'ajoute aux
preuves du mandat du dossier.

## Ce qui est attendu (épic, AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | Socle du service au patron des services récents (santé bornée, supervision Kafka, état publié, garde `MISSIONS_NOT_ENTITLED`, droits `missions:*`). |
| AC-2 | Catalogue du cabinet : forfait, abonnement (mensuel, trimestriel, annuel), au volume ; prix HT entier ; TVA paramètre (18 % par défaut). |
| AC-3 | Mission par dossier client : prestations, prix, date d'effet, durée, périmètre, responsable ; états `BROUILLON` → `ENVOYEE` → `SIGNEE` → `TERMINEE` / `RESILIEE`. |
| AC-4 | Lettre PDF depuis le modèle du cabinet (copie de la version de base lue) ; signature par dépôt du scan **ou** par le lien d'acceptation : signataire déclaré, code à six chiffres par SMS, usage unique, expiration 7 jours, annulable ; page sans compte ni autre donnée ; une lettre signée est immuable, un avenant crée une version. |
| AC-5 | Mission signée ⇒ une preuve de mandat **de plus** au journal du dossier client ; `MANDAT_ATTESTE` reste valable. |
| AC-6 | Tests du lien : expiré, déjà utilisé, code faux (trois essais puis blocage), annulé ⇒ refus nommés ; l'acceptation enregistre signataire, horodatage, empreinte, canal. |

## Décisions du groupe C avant le code (2026-12-02) — D-1089-1 → 20

- **D-1089-1 — Le socle** suit le patron des services récents de C, lu par recherche et réécrit (pas de copie en vrac) :
  `prospera-sinistres-service` (STORY-980, 991, 1005 : état publié, outbox transactionnelle et verrou du relais, client
  de Confluent) et `bilan-service` (STORY-908 : santé Kafka **bornée** à 5 s ; STORY-1083 : droits hors du jeton ;
  STORY-357, 683 : portée du dossier). NestJS 11, MongoDB en jeu de répliques (transactions de l'outbox), Kafka par
  `@confluentinc/kafka-javascript`, Node 24 (Dockerfile à étages `verification` et `runtime`), OpenAPI sur `/api/docs`,
  `/api/v1/health` public. **Port 3421** (libre : 3420 est la comptabilité ; 3417 et 3418 sont réservés par les spines
  de l'IA).
- **D-1089-2 — Les modules hébergés** : `missions` seul (`src/modules/missions/`). La liste `MODULES_HEBERGES` du socle
  est la seule source de la garde et de la projection ; D y ajoute ses codes en 1181 → 1184 s'il en crée (sinon ses
  dossiers vivent sous la garde de `missions`) — décision de D.
- **D-1089-3 — La garde du module** (globale, sur les contrôleurs `@ExigeModule('missions')`) : e-mail vérifié (403
  `EMAIL_NOT_VERIFIED`) ; état publié du module, décidé par la garde partagée `garde-etat-publie-v1` (copie épinglée,
  `ORIGINE.json`) → inconnu ou fermé : 403 `MISSIONS_NOT_ENTITLED`, écriture en lecture seule : 403
  `ABONNEMENT_EXPIRE` ; puis **le droit de la route** (`@DroitMissions`), lu par `GET /moi/droits` d'auth
  (`droits ∪ droitsHorsJeton`, sans cache) → absent : 403 `DROIT_INSUFFISANT` ; auth muette : 503
  `DROITS_INDISPONIBLES` ; route sans droit déclaré : 500 (fermé). **Pas de KYC** : le moteur n'installe un module qu'à
  une organisation qui l'a passé (même règle que sinistres, D-980-3).
- **D-1089-4 — La portée du dossier** : projection locale `socle_dossiers` de `dossier.created` et `dossier.updated`
  (v1, groupe `cabinet-service.dossiers`, depuis le début). `TENANT_ADMIN` voit toute son organisation, `TENANT_USER`
  les dossiers dont il est responsable ou contributeur ; « Mon cabinet » n'a pas de mission ; sinon **404
  `DOSSIER_INTROUVABLE`** (anti-énumération) ; dossier archivé : lectures seules, écriture 409 `DOSSIER_ARCHIVE`.
- **D-1089-5 — Les droits** (C7) : `missions:catalogue:gerer` (catalogue, réglages, modèle de lettre),
  `missions:mission:consulter` (toute lecture), `missions:mission:preparer` (composer, modifier un brouillon, avenant,
  supprimer un brouillon), `missions:mission:envoyer` (envoyer, lien, dépôt de la signature, fin). L'associé a les
  quatre, le collaborateur consulter et préparer (FE-144, question 1). **→ D** (auth prêté) : les servir. STORY-1090
  ajoutera ceux des factures.
- **D-1089-6 — Les routes** sous `/api/v1/cabinet` (la base supposée par FE-144) ; les routes d'une mission sont
  **sous le dossier** (`/cabinet/dossiers/{dossierId}/missions/{missionId}/…`) — FE-144 supposait `/missions/{id}` :
  la portée exige le dossier dans le chemin.
- **D-1089-7 — Une prestation du catalogue** : `{ libelle (3 → 120), libelleFacture? (≤ 120), mode FORFAIT |
  ABONNEMENT | VOLUME, periodicite MENSUELLE | TRIMESTRIELLE | ANNUELLE (exigée pour un abonnement, interdite sinon),
  unite (exigée au volume : « page », « boîte », « bulletin »…), prixHt (entier ≥ 0, FCFA), tauxTva? (entier 0 → 100 ;
  absent : le taux par défaut des réglages, lu à chaque calcul), statut ACTIVE | RETIREE }`. TTC = HT + TVA, **TVA =
  (HT × taux + 50) div 100** (au franc, demi supérieur — règle publiée, FE-144 point 1). Retirer / rétablir ; supprimer
  seulement une prestation jamais reprise dans une mission envoyée (409 `PRESTATION_DEJA_UTILISEE`, FE-144 :
  `PRESTATION_DEJA_FACTUREE` viendra avec 1090). Libellé unique parmi les prestations actives (409 `PRESTATION_EN_DOUBLE`).
- **D-1089-8 — Les réglages de facturation** (`GET|PUT /cabinet/reglages-facturation`) : `tauxTvaParDefaut` (18),
  `delaiPaiementJours` (30), et **l'identité du cabinet pour la lettre** (`nom`, `adresse`, `nif`, `rccm`), que ce
  service ne lit nulle part ailleurs aujourd'hui ; `nom` vaut par défaut la raison sociale du dossier « Mon cabinet ».
  L'envoi exige une identité complète (422 `IDENTITE_DU_CABINET_INCOMPLETE`, qui nomme ce qui manque). Le compte
  d'encaissement et l'abonnement en brouillon viennent avec 1090.
- **D-1089-9 — Le modèle de base et le modèle du cabinet** (FR-18, AP-52) : le modèle de base est la version **2026.1
  du 20/11/2026** (dix clauses, vingt informations, exactement celles du générateur d'AP-52
  `prototypes/exemples/generer-modele-lettre-ap52.py`), livrée comme une **donnée datée et sourcée, marquée « à relire »**
  (« Aucun modèle de l'Ordre n'a été trouvé : à faire relire par votre cabinet avant usage », Q-SC-2), lue par un port
  `SourceDuModeleDeBase` que le référentiel de la console alimentera (AP-52 écart 1, porteur B). Le modèle du cabinet est
  une **copie** de la version de base lue à la première lecture, adaptable (`PUT /cabinet/modele-lettre`, droit
  `gerer`) : clauses éditables sauf le pied (422 `LETTRE_PIED_VERROUILLE`), information inconnue refusée (422
  `LETTRE_VARIABLE_INCONNUE`), information obligatoire retirée refusée (422 `LETTRE_VARIABLE_MANQUANTE` ; obligatoires :
  `cabinet.nom`, `client.nom`, `signataire.nom`, `mission.perimetre`, `prestations`, `mission.duree`, `honoraires`),
  clause obligatoire vide ou retirée refusée (422 `LETTRE_CLAUSE_OBLIGATOIRE`). La liste des informations connues se lit
  (`GET /cabinet/modele-lettre/informations`, AP-52 écart 5). Ce que le cabinet voit quand la base change : hors 1089
  (AP-52 écart 7).
- **D-1089-10 — La mission** : `{ dossierId, version (1, 2…), precedenteId?, remplaceeParId?, etat, lignes[], dateEffet,
  dureeMois (1 → 120, 12 par défaut), perimetre (3 → 2 000), responsable { nom, userId? }, signataire { nom, fonction,
  email?, telephone? }, client { nif? } }`. Une ligne copie la prestation à la composition (libellé, mode, périodicité,
  unité, prix HT — surchargeable —, taux de TVA, quantité ≥ 1) : la lettre ne bouge pas si le catalogue bouge. Une seule
  mission **vivante** (BROUILLON, ENVOYEE, SIGNEE non remplacée) par dossier (409 `MISSION_EN_COURS`) ; un avenant
  (`POST …/avenants`, depuis une SIGNEE) crée la version n+1 en brouillon. Transitions : `BROUILLON` → `ENVOYEE`
  (`…/envoi`) → `SIGNEE` (scan ou lien) → `TERMINEE` | `RESILIEE` (`…/fin`) ; `ENVOYEE` → `RESILIEE` ; brouillon
  supprimable ; toute autre : 409 `TRANSITION_INTERDITE`, un brouillon seul se modifie (409 `MISSION_NON_MODIFIABLE`).
- **D-1089-11 — La lettre en PDF** (réponse à FE-144 écart 2 pour la lettre ; la facture vient avec 1090) : rendue par
  le service (pdfkit, patron de bilan 1109), depuis le modèle du cabinet et les règles du composeur de FE-144 (NIF du
  client omis s'il manque, « — avenant n° N » à partir de la version 2, honoraires résumés par cadence, mention de
  signature). Brouillon : aperçu rendu à la volée (`X-Lettre-Etat: APERCU`). **Figée à l'envoi** (octets et SHA-256,
  `X-Empreinte-Sha256`), avec la version du modèle de base et du modèle du cabinet ; **figée signée à la signature**
  (« signée le … », empreinte de la lettre envoyée au pied). Une lettre figée ne se réécrit jamais. Octets dans MongoDB
  (`missions_fichiers`), rangement dans document-service plus tard.
- **D-1089-12 — Le lien d'acceptation** : jeton de 32 octets (base64url), **seule son empreinte est gardée** ; 7 jours
  (`MISSIONS_LIEN_JOURS`) ; un seul lien actif par mission (en refaire un annule le précédent) ; annulable
  (`…/lien/annulation`). Le code : six chiffres, tiré à la demande de la page (`POST /cabinet/acceptation/{jeton}/code`),
  envoyé par SMS au numéro du signataire, valable 15 minutes, gardé en empreinte ; **trois codes faux par lien, puis
  blocage** (423 `LIEN_BLOQUE`). Refus : 404 `LIEN_INCONNU`, 410 `LIEN_EXPIRE`, 410 `LIEN_ANNULE`, 409
  `LIEN_DEJA_UTILISE`, 422 `CODE_FAUX` (essais restants), 422 `CODE_EXPIRE`, 422 `CODE_NON_DEMANDE`. La page publique
  ne rend que l'état du lien, le nom du signataire, son numéro masqué, l'échéance et la lettre figée (`…/lettre`) :
  aucune autre donnée du cabinet. L'acceptation enregistre signataire déclaré, horodatage, empreinte de la lettre,
  canal du code (`SMS`), numéro masqué. Lien exigé : un téléphone du signataire (422 `TELEPHONE_DU_SIGNATAIRE_ABSENT`).
- **D-1089-13 — L'envoi du lien et du code** : port `EnvoiAuSignataire`, adaptateur HTTP vers la route directe de
  notification (`POST /api/v1/service/envois`, jeton de service, clés `missions-lien-acceptation` par e-mail et
  `missions-code-acceptation` par SMS). **→ D** (notification) : déclarer `cabinet-service` appelant de service et les
  deux modèles. Sans `NOTIFICATION_SERVICE_URL` : le lien est rendu **une fois** au cabinet dans la réponse de l'envoi
  (à transmettre lui-même, par WhatsApp par exemple : sans le code, il ne sert à rien) et la demande du code répond 503
  `ENVOI_DU_CODE_INDISPONIBLE` ; le scan reste possible.
- **D-1089-14 — Le scan signé** (`POST …/signature`, octets) : PDF, JPEG ou PNG reconnus à leurs premiers octets (415
  `FORMAT_NON_ACCEPTE`), 10 Mo au plus (413 `FICHIER_TROP_VOLUMINEUX`), SHA-256 gardé ; ENVOYEE → SIGNEE ; le lien actif
  est annulé ; le scan se relit (`…/scan`).
- **D-1089-15 — Le fait `missions.mission.signee@1`** (outbox, dans la transaction de la signature) : `{ eventId,
  schemaVersion 1, occurredAt, organisationId, dossierId, missionId, version, mode SCAN | LIEN, signeeLe,
  empreinteLettre, signataire { nom, fonction } }`, clé de partition `dossierId`. Réponse à FE-144 point 2 ; **→ D**
  (dossier-service, prêté à D) : le consommer pour ajouter une preuve de mandat de plus au journal du dossier
  (`MANDAT_ATTESTE` inchangé). Schéma : `contrat/schemas/missions.mission.signee.json`.
- **D-1089-16 — La piste d'audit** (NFR-5) : chaque mission garde son `historique[]` (`le`, `par`, `geste`, `de`, `vers`) ;
  le catalogue et les réglages gardent `modifieLe` et `modifiePar`.
- **D-1089-17 — Le manifeste** `missions` **0.1.0** (`manifestes/missions.manifest.ts`), copié à l'octet dans
  `src/vendor/manifestes/missions.manifest.ts` avec `ORIGINE.json` (empreinte sur les octets LF), et le test qui les
  compare. **→ B** : le recopier au catalogue.
- **D-1089-18 — Le premier commit** : le dépôt est vide et sans branche par défaut. Un commit initial minimal (README,
  `.gitignore`, `.gitattributes`) est poussé sur `main`, `dev` en est tiré, puis le socle et la story arrivent par PR vers
  `dev`. **Aucun réglage GitHub n'est touché** : branche par défaut, protections, « Rebase and merge » seul, secrets →
  geste de l'utilisateur.
- **D-1089-19 — Les règles de calcul publiées** (FE-144 point 1) : 1089 publie la TVA par ligne (D-1089-7) et le résumé
  des honoraires de la lettre (TTC additionnés par cadence : « une fois », « par mois », « par trimestre », « par an »,
  et « au réel » pour le volume) ; l'imputation des paiements et des avoirs, la période d'une échéance d'abonnement et
  l'émission en lot viennent avec 1090.
- **D-1089-20 — Les preuves** : unitaires sous Node 24 (domaine pur : TVA, transitions, lien, code, modèle, rendu) ;
  e2e en mémoire (garde, portée, routes, page publique, refus nommés) ; intégration sur un vrai MongoDB en jeu de
  répliques et un vrai Kafka (pile `grp-c`), avec un scénario de bout en bout dans l'image du service (JWKS, auth et
  notification simulés par le script : le code SMS est lu chez le faux notification, le fait est lu sur Kafka).

## Routes (sous `/api/v1/cabinet`)

| Route | Droit |
|---|---|
| `GET /catalogue` · `POST /catalogue` · `PUT /catalogue/{id}` · `POST /catalogue/{id}/retrait` · `POST /catalogue/{id}/retablissement` · `DELETE /catalogue/{id}` | consulter (GET) ; gerer |
| `GET|PUT /reglages-facturation` | consulter ; gerer |
| `GET /modele-lettre` · `PUT /modele-lettre` · `GET /modele-lettre/informations` | consulter ; gerer |
| `GET /dossiers/{d}/missions` · `GET /dossiers/{d}/missions/{m}` · `GET …/{m}/lettre` · `GET …/{m}/scan` | consulter |
| `POST /dossiers/{d}/missions` · `PUT …/{m}` · `DELETE …/{m}` · `POST …/{m}/avenants` | preparer |
| `POST …/{m}/envoi` · `POST …/{m}/lien` · `POST …/{m}/lien/annulation` · `POST …/{m}/signature` · `POST …/{m}/fin` | envoyer |
| `GET /acceptation/{jeton}` · `GET /acceptation/{jeton}/lettre` · `POST /acceptation/{jeton}/code` · `POST /acceptation/{jeton}/acceptation` | **publique**, limitée en débit |

## Hors périmètre

Factures, avoirs, encaissements, créance chez paiement (STORY-1090) ; routes d'instance C13 (export, import, effacement,
santé : déclarées « à créer » au manifeste) ; rangement des lettres dans document-service ; alerte au cabinet quand la base
du modèle change (AP-52 écart 7) ; signature électronique qualifiée.
