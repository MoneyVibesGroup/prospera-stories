# STORY-1089 : Le catalogue du cabinet et la lettre de mission

Status: done (2026-12-02, groupe C, lot 8, n° 15 du plan ; prospera-cabinet-service #1, `dev` `2ddbaa0`) — fiche écrite juste avant le code, d'après l'épic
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

## Livraison (2026-12-02) — groupe C, lot 8, n° 15 du plan

**Code :** `prospera-cabinet-service` **#1** (`dev` `2ddbaa0`). Premier commit du dépôt : `f51400b` (README, `.gitignore`,
`.gitattributes`) poussé sur `main`, `dev` tiré de `main` au même commit (D-1089-18), puis le socle et la story par PR vers
`dev`, fusionnée en rebase. Annonce « ⚠ Contrats » avant le code : docs #1240 (`main` `2af14fa`).

**Ce qui est livré** (conforme à l'annonce ; manifeste `missions` 0.1.0 inchangé, sha256 LF
`f96979a443b82637322270ef5c44def4f88fb22d90f7e7092650768b7097cb59`) :
- le socle (D-1089-1 → 5) : chaîne de gardes globale (débit, RS256/JWKS, e-mail, garde des modules, portée du dossier),
  état publié projeté de `etat-publie.changed.<espace>` (garde partagée `garde-etat-publie-v1`, copie épinglée), droits
  hors du jeton par `GET /moi/droits` (fermé : 503 `DROITS_INDISPONIBLES`), projection `dossier.created`/`dossier.updated`
  (la version décide ; l'affectation absente efface l'accès), outbox transactionnelle et relais à bail, consommateurs
  supervisés (topics créés s'ils manquent, recul exponentiel), santé Kafka bornée à 5 s, OpenAPI `/api/docs`, Dockerfile
  Node 24 (`verification`, `runtime`, sonde de santé), port 3421 ;
- le module `missions` : catalogue (D-1089-7), réglages de facturation (D-1089-8), modèle de lettre du cabinet copié de la
  base 2026.1 et informations connues (D-1089-9), missions sous le dossier et avenants (D-1089-10), lettre PDF figée à
  l'envoi puis signée (D-1089-11), lien d'acceptation et code SMS (D-1089-12, 13), scan signé (D-1089-14), fait
  `missions.mission.signee@1` dans la transaction de la signature (D-1089-15, schéma `contrat/schemas/`), historique
  (D-1089-16), manifeste copié à l'octet avec `ORIGINE.json` (D-1089-17) ;
- le mode d'emploi du socle pour D : `README.md` (ajouter un module, gardes, portée, outbox, fichiers communs).

**Décisions prises au code (D-1089-21 → 26)** :
- **D-1089-21** — Une ligne au volume se lit « (prévision : 400 pages) » : la quantité prévue sans accord de genre
  (« pages prévues » / « bulletin prévu »), le reste suit le composeur de FE-144.
- **D-1089-22** — Le résumé des honoraires dit « et au réel pour les prestations au volume » (FE-144 nommait l'archivage
  et les bulletins : le catalogue peut porter d'autres volumes).
- **D-1089-23** — La lettre figée garde sa source (clauses et valeurs) : la lettre signée se rend depuis elle, à l'identique
  de la lettre envoyée sauf la mention de signature et l'empreinte au pied. Un changement du catalogue, des réglages ou du
  modèle après l'envoi ne touche jamais une lettre envoyée.
- **D-1089-24** — Cinq codes SMS au plus par lien (429 `CODES_EPUISES`) ; un envoi du code impossible retire le code tiré
  (503 `ENVOI_DU_CODE_INDISPONIBLE`, rien n'est décompté) ; deux demandes simultanées : 409 `CODE_DEJA_DEMANDE`.
- **D-1089-25** — Une mission en préparation par dossier est garantie par un index unique partiel (`enPreparation`) ; une
  mission signée en vigueur bloque aussi une composition neuve (409 `MISSION_EN_COURS`) ; une mission signée dont un
  avenant est en préparation ne se termine pas (409 `AVENANT_EN_COURS`).
- **D-1089-26** — Les fichiers figés se relisent par `octetsDe` : en `lean()`, le pilote rend un `Binary` BSON, et
  `Buffer.from(Binary)` rend un tampon vide (défaut trouvé par le banc, corrigé et testé).

**Preuves** :
- **Node 24** (image `verification`, pile `grp-c`) : unitaires **24 suites, 310 tests** (dont les specs sur vrai MongoDB :
  projection de l'état publié, aucune sautée) ; **e2e sur vrai MongoDB en jeu de répliques 9/9** (garde, portée, catalogue,
  réglages, modèle, mission, envoi, page publique : code faux, blocage au troisième, expiré, annulé, déjà utilisé, envoi
  du code indisponible ; scan : format, taille ; avenant ; fin ; fait de l'outbox validé contre son schéma) ; lint, tsc,
  build verts.
- **§1.5** : `docker compose -p grp-c up` du service (image de production), **healthy en 10 s** ; santé rendue en 169 ms.
- **Scénario de bout en bout 20/20** (`scripts/recette/1089/gate-1089.mjs`, vrai Kafka, auth et notification simulés par le
  banc) : 403 `MISSIONS_NOT_ENTITLED` avant l'état publié, état publié et dossiers projetés depuis Kafka, droits lus chez
  « auth », lien par e-mail et code par SMS par la route directe de « notification », acceptation, **fait
  `missions.mission.signee@1` lu sur Kafka, conforme au schéma, clé = dossierId, en-têtes `eventId` et `schemaVersion`**,
  collaborateur retiré par `dossier.updated` ⇒ 404.
- **Mutations 27/27** (`scripts/recette/1089/mutations-1089.mjs` : TVA, lien, code, états, modèle, composition, cohérence du
  catalogue, format du scan, garde, droits, portée, projection, santé). Une mutation équivalente écartée et justifiée dans
  le script (`marquerEnRelance` : une tentative ne se rejoue qu'après un échec, l'état est déjà « arrêté »).
- Verrou : 07:49 → 07:55, 08:12 → 08:14, 08:23 → 08:26 (trois passes ; les deux premières ont trouvé deux défauts, corrigés :
  les octets relus en `lean()` sont un `Binary` BSON, et la JWKS du banc), rendu ; aucun conteneur `grp-c` restant.

**Ouvert** (journal de C, « Demandes aux autres groupes ») : → D droits `missions:*` — **création au catalogue des codes de droits ET attribution aux rôles dans auth-service** (patron de STORY-1158, auth #59 ; signalé par B le 02/12) : `missions:catalogue:gerer` et `missions:mission:envoyer` à l'associé et à TENANT_ADMIN, `missions:mission:consulter` et `missions:mission:preparer` aussi au collaborateur et à TENANT_USER, aucun au client ; id de D : en attente de sa réponse ; → D notification (appelant
`cabinet-service`, modèles `missions-lien-acceptation` et `missions-code-acceptation`) ; → D dossier-service (consommer
`missions.mission.signee@1` : preuve de mandat de plus, AC-5) ; → B recopie du manifeste `missions` 0.1.0 au catalogue.
Gestes de l'utilisateur : aucun réglage GitHub n'a été touché ; la branche par défaut est `main` (posée par GitHub au
premier push), « Rebase and merge » seul est déjà le réglage du dépôt (comme bilan), la protection de branche n'est pas
offerte par le plan (comme les autres dépôts privés).

## Correctif du canal (2026-12-07) — signalé par D (MNV-1188)

prospera-cabinet-service #3, `dev` `e459ba2`. La route directe de notification (`POST /api/v1/service/envois`) valide
`canal` par `@IsIn(NOMS_CANAUX)` (`email`, `sms`, `whatsapp`, `push`, `in-app`) ; l'adaptateur envoyait `EMAIL` et `SMS`
: le lien et le code d'acceptation auraient reçu un 400 de la vraie notification (le banc ne vérifiait pas le canal).
- **D-1089-27 (suite de D-1089-13) — Traduction à la frontière seulement** : `CANAL_NOTIFICATION` (`EMAIL → email`,
  `SMS → sms`) dans `EnvoiAuSignataireNotification`, avec une copie de `NOMS_CANAUX` (notification `dev` `6a3be8b`). Le
  domaine garde `EMAIL` et `SMS` : port `MessageAuSignataire`, Mongo, réponse de l'API (`signature.acceptation.canal`) ;
  aucun contrat publié, aucun fait, aucun manifeste ne change.
- Preuves (Node 25) : unitaires 27 suites, 337 tests (5 sautés : specs sur vrai MongoDB) ; `envoi-au-signataire.spec.ts`
  vérifie le canal exact (`email`, `sms`) et la conformité du corps à `DemanderEnvoiDirectDto` (champs permis sous
  `forbidNonWhitelisted`, obligatoires, canal dans `NOMS_CANAUX`, variables `{ nom, valeur }`) ; mutations ciblées 5/5
  (`mutations-1089.mjs envoi`, compilables, tuées par assertion) ; tsc, lint, build. Le faux notification du banc 1089
  refuse désormais un canal hors liste. Pas de pile Docker (§1.5 : ni module, ni dépendance, ni Dockerfile).

## Suite (2026-12-08) — la mission d'un prospect, rattachée au dossier ouvert (demande de D, STORY-1184 ; FE-175 écart 1)

**Demande** (journal de D, « → C (2026-12-08, STORY-1184) », stories `main` `029cb7a`, #1369) : une proposition naît
d'un prospect, sans dossier (le dossier brouillon dès la proposition est écarté, FE-175 écart 1) ; le dossier s'ouvre au
« gagné », puis la mission signée s'y rattache. Code : branche `MNV-1089-prospect` de `prospera-cabinet-service`, dossier
`src/modules/missions` (et une ligne de `honoraires`, la veille des échéances). Aucune route neuve : D expose
`/cabinet/prospects/{id}/proposition…` et appelle le service.

**Décisions (D-1089-28 → 34)** :
- **D-1089-28** — Une **suite de STORY-1089**, sans nouvel identifiant (comme D-1090-24) ; la marque haute ne bouge pas.
- **D-1089-29 — La portée prospect** : `ProspectEnPortee = { organisationId, prospectId, raisonSociale }` et
  `PorteeMission = DossierEnPortee | ProspectEnPortee` (exportés par `missions/portee.ts`). `MissionsService` accepte une
  `PorteeMission` pour `lister`, `lire`, `lettre`, `scan`, `creer`, `modifier`, `supprimer`, `envoyer`, `nouveauLien`,
  `annulerLien`, `deposerScan` et `trouver` ; `avenant`, `fixerBudget` et `finir` restent au dossier. La mission d'un
  prospect porte `prospectId`, sans `dossierId` ; la portée prospect la retrouve par `prospectId`, même après le
  rattachement. Le nom du client sur la lettre est la `raisonSociale` de la portée, comme pour un dossier.
- **D-1089-30 — Une seule mission vivante par prospect** (en préparation, ou signée et non remplacée) : 409
  `MISSION_EN_COURS`, le code du dossier. Index uniques partiels : `{ dossierId, enPreparation }` filtré sur
  `enPreparation: true, dossierId: { $exists: true }`, et `{ prospectId, enPreparation }` filtré de même sur `prospectId`.
  L'ancien index `dossierId_1` (filtré sur `enPreparation` seul : deux brouillons de prospects, sans dossier, s'y
  heurteraient) est supprimé au démarrage par une migration idempotente (`MigrationIndexDesMissions`).
- **D-1089-31 — La signature d'une mission de prospect** (scan ou lien) la passe à `SIGNEE` comme une autre (lettre
  signée figée, lien annulé, historique), **sans publier** `missions.mission.signee@1` : aucun dossier à qui le dire.
- **D-1089-32 — `rattacherAuDossier(organisationId, missionId, dossierId, par)`** : une mission `SIGNEE` de prospect reçoit
  `dossierId` et `rattacheeLe`, l'historique `RATTACHEE_AU_DOSSIER`, et le fait `missions.mission.signee@1` part dans la
  même transaction, **charge inchangée** (même fabrique que la signature ; `signeeLe` et `survenuLe` d'origine). Même
  dossier : rien de plus (ni écriture, ni fait), la vue est rendue. Refus : 404 `MISSION_INTROUVABLE` (inconnue dans
  l'organisation) ; 409 `MISSION_DEJA_RATTACHEE` (`details.dossierId` : l'autre dossier) ; 409 `TRANSITION_INTERDITE`
  (`details: { etat, geste: 'RATTACHER' }`) si elle n'est pas signée ; 409 `MISSION_EN_COURS` si le dossier a déjà une
  mission vivante. Le dossier n'est pas lu dans la projection (il vient d'être créé par D chez `dossier-service`, la
  projection peut être en retard). Ensuite c'est une mission du dossier comme une autre.
- **D-1089-33 — `vueMission`** sert aussi une mission de prospect : `dossierId` n'y figure que si elle est rattachée ;
  `prospectId` et `rattacheeLe` s'y ajoutent quand ils existent. Une mission de dossier garde exactement sa forme.
- **D-1089-34 — Les lectures par dossier ignorent une mission de prospect non rattachée** (filtre `dossierId`, déjà vrai) ;
  `MissionsService.lister(dossier)` garde son comportement ; la veille des échéances d'abonnement (`FacturesService.veille`)
  ne compte que les missions qui ont un dossier.

**Contrat** : aucun fait, aucune route, aucun droit, aucun schéma publié ne change ; manifeste `missions` inchangé (0.5.0 ;
D le porte à 0.6.0 avec `missions:prospect:consulter|gerer`). Schéma Mongo : `dossierId` facultatif (exigé sans
`prospectId`), `prospectId` et `rattacheeLe` ajoutés ; aucune donnée existante à migrer, seul l'index change.

**Livraison de la suite (2026-12-09)** — `prospera-cabinet-service` **#10** (`dev` `a66b7a9`), fusionnée en rebase sur
`3d840cb` (STORY-1266), arbre identique à la branche rebasée en local. Fichiers : `missions/portee.ts` (neuf),
`missions.service.ts`, `schemas/schemas.ts`, `schemas/migration-index.ts` (neuf), `missions.module.ts`, une ligne de
`honoraires/factures/factures.service.ts` (veille), README « La mission d'un prospect ».
- Preuves (Node 24, Docker, MongoDB réel en jeu de répliques) : e2e `missions` **13/13** sur le HEAD final (trois neufs :
  prospect, rattachement, migration) ; unitaires 33 suites / 414 sur `dbc132b`, plus `schemas.spec.ts` 2/2 (Node 25) ;
  e2e de toutes les suites sur `dbc132b` : `honoraires`, `rentabilite`, `facture-temps`, `missions` verts, `temps` instable
  sous charge (vert seul, 9/9, sur `b75403e`, et 9/9 sur `origin/dev`) ; le code de `src` n'a plus changé depuis `b75403e`.
  Poste très chargé le 09/12 : les passes complètes suivantes ont dépassé leurs délais (relevé, pas d'échec de logique).
- Mutations `scripts/recette/1089/mutations-1089-prospect.mjs` : **23/23 tuées** (15 sur l'e2e Mongo réel, 8 unitaires).
  Une mutation équivalente remplacée (`m.dossierId ?? …` sous la garde `if (m.dossierId)`) ; un cas ajouté (mission
  résiliée : 409 `TRANSITION_INTERDITE`). Non mutés, justifiés dans le script : le filtre de course
  `dossierId: { $exists: false }` du rattachement, et `dossierId: { $exists: true }` de la veille (défense).
- Manifeste `missions` inchangé (0.5.0) ; aucun fait, aucune route, aucun droit neufs. `MissionsService.lister` :
  comportement inchangé pour un dossier, accepte aussi une portée prospect.
- → D : SHA et forme envoyés (09/12). Verrou rendu ; aucun conteneur `grp-c` restant.

## Suite (2026-12-09) — l'état du dernier lien d'acceptation dans la vue de la mission (demande de D, STORY-1184 partie 2)

**Demande** (journal de D, « → C (2026-12-09, STORY-1184 partie 2) », non bloquante) : la vue de la mission, de prospect
comme de dossier, dit l'état du dernier lien d'acceptation. D gardait sa copie du lien rendu à l'envoi (D-1184-17), où un
lien bloqué par trois codes faux se lisait encore actif. Code : branche `MNV-1089-vue-lien` de `prospera-cabinet-service`,
dossier `src/modules/missions` seul.

**Décision D-1089-35** — `vueMission(m, lien)` porte **`lien: { statut: 'ACTIF' | 'UTILISE' | 'ANNULE' | 'BLOQUE',
expireLe } | null`** sur toutes les vues que `MissionsService` rend : `lire`, `lister`, les retours des gestes et
`rattacherAuDossier`. `null` : la mission n'a jamais eu de lien (brouillon, envoi sans lien, scan). Le **dernier** lien est
le plus récemment créé (`createdAt`), puis, à égalité, le plus grand identifiant (`derniersLiens`, pur, dans
`domaine/lien.ts`). Une seule lecture de `missions_liens` par liste (`missionId: { $in }`, organisation de la portée),
projetée sur `missionId`, `statut`, `expireLe` et `createdAt` : le jeton n'est jamais gardé, son empreinte n'est pas lue.
`statut` est l'état gardé : un lien échu reste `ACTIF`, et l'échéance se lit dans `expireLe` (D la compare à son
horloge, comme la page d'acceptation). Chaque avenant a ses propres liens : la vue d'une version ne montre que les siens.
Sans nouvel identifiant (comme D-1089-28).

**Contrat** : le manifeste `missions` (0.7.0, tenu par D) décrit les routes, les droits et les faits, pas la forme de la
vue : il ne change pas, et aucune version n'est à prendre. Le champ est additif sur les réponses
`GET …/dossiers/{dossierId}/missions[/{missionId}]` et les retours des gestes ; aucun fait, aucune route, aucun droit,
aucun schéma Mongo ne change.

**Livraison de la suite (2026-12-09)** — `prospera-cabinet-service` **#14** (`dev` `d8776e8`), fusionnée en rebase,
arbre identique à la branche rebasée en local. Fichiers : `domaine/lien.ts` (`derniersLiens`, `LienDeLaVue`),
`missions/missions.service.ts` (`vue`, `derniersLiens`, `vueMission(m, lien)`), `domaine/lien.spec.ts`,
`test/missions.e2e-spec.ts`, README « La mission d'un prospect ».
- Preuves (Node 24, Docker, MongoDB réel en jeu de répliques, `--runInBand`) : unitaires 40 suites / 496, e2e missions 13/13, prospects-propositions 7/7, prospects 13/13, honoraires 11, temps 9, rentabilite 8, facture-temps 6, modele-de-base-console 4. L'e2e `missions` suit le lien
  d'un avenant (`null` au brouillon, `ACTIF` à l'envoi, `BLOQUE` après trois codes faux, `ACTIF` au nouveau lien, encore
  `ACTIF` une fois échu, `ANNULE`), à l'unité et en liste, sans jeton dans la réponse ; et celui d'un prospect (`ACTIF`,
  `ANNULE`, `UTILISE` à l'acceptation, `null` pour le scan), conservé au rattachement.
- Mutations : 8/8 tuées sur l'e2e (service) et 11/13 pures, deux équivalentes nommées (`>=` sous la garde `ta !== tb` ; `>=` entre identifiants uniques). Non mutés, justifiés : le filtre `organisationId` de la lecture des liens (défense : les
  `missionId` sont déjà ceux de la portée) et `createdAt` de la projection (sans lui, l'identifiant départage dans le même
  ordre).
- → D : SHA et forme envoyés (09/12). Verrou rendu ; aucun conteneur `grp-c` restant.

## Hors périmètre

Factures, avoirs, encaissements, créance chez paiement (STORY-1090) ; routes d'instance C13 (export, import, effacement,
santé : déclarées « à créer » au manifeste) ; rangement des lettres dans document-service ; alerte au cabinet quand la base
du modèle change (AP-52 écart 7) ; signature électronique qualifiée.
