# STORY-1213 : le rangement des documents du dossier de financement dans document-service

Status: done — livré le 2026-12-01 (prospera-ocr-service #48, `dev` `95a9466`) ; fiche et contrat annoncés avant le code (prospera-stories #1161, `main` `6dbc542`), amendés après la relecture de C (#1164, `main` `aa5549a`) — lot 8 de D, n° 5 bis

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 5 bis (second amendement du 01/12, `main` `ddaa2f0`,
#1146). « Fini quand » : rangement interne, de service à service, rattaché au dossier client et hors du module `ged` :
PDF, JPEG, PNG, DOCX, XLSX, 20 Mio au plus, reçu en flux, rien à moitié rangé si l'envoi est coupé ; rend une référence
stable, les octets à l'identique et l'empreinte SHA-256 ; retrait possible ; aperçu en PDF des DOCX et XLSX ; URL signée
de courte durée ; jeton de service seulement, borné à l'organisation (lecture croisée) ; C branche ensuite un
adaptateur `document-service` derrière son port `EntrepotDeFichiers` sans changer le contrat de bilan (reprise des
octets déjà rangés comprise) ; le rendu DOCX/PDF d'un contenu structuré (STORY-1109) est nommé pour plus tard.
**Épic :** EPIC-266 · **Points :** 8 · **Demande de :** C (journal de C, « → D (2026-12-01, STORY-1104, D-1104-14 et
15) » ; fiches `STORY-1104.md` D-1104-9, 14, 15, 16 et `STORY-1106.md`, cible `GARANTIE`).
**Dépôt :** `document-service` (`prospera-ocr-service`, titulaire D), worktree `_wt-d-document`, branche
`story/1213-rangement-de-service`, `origin/dev` au départ **`613cda0`**. `bilan-service` : lecture seule (le port).

**Rituel (01/12)** : aucune demande neuve à D chez A, B, C dans ce dépôt, sinon celle-ci ; l'info de C (STORY-1106,
bilan #200, `dev` `90491ad`) : la cible `GARANTIE` s'ajoute à `PROFORMA` — d'où un rangement neutre de la cible.

## Ce qui existait déjà

- **Côté bilan (C)** : le contrat D-1104-9 (routes, objet `document`, refus, historique) est servi par bilan, derrière le
  port `EntrepotDeFichiers` : `ranger(octets: Buffer): Promise<string>` (une référence), `lire(ref): Promise<Buffer |
  null>` (les octets à l'identique), `retirer(ref): Promise<void>` (défait un rangement dont la référence n'a pas pu
  être écrite). L'adaptateur provisoire `EntrepotDeFichiersMongo` range dans `fichiers_financement` (morceaux de 1 Mio,
  `tenantId`, `dossierId` du contexte) ; la référence du document garde `stockage { fournisseur: 'bilan', ref }`.
  L'aperçu DOCX et XLSX rend `422 APERCU_INDISPONIBLE` (`details.raison: CONVERSION_NON_SERVIE`, D-1104-15).
- **Côté document-service** : aucune route de service entrante (la GED appelle le fiscal au jeton de service, patron de
  STORY-589, mais n'en reçoit aucun) ; le seul manifeste du dépôt est celui du module `ged` ; la garde de conservation
  (`piece-conservation.spec.ts`) interdit tout `removeObject` hors de l'adaptateur S3 de `ged`.

## Ce qui doit être vrai à la fin

- **AC-1 (ranger)** : bilan range un fichier de 20 Mio au plus (PDF, JPEG, PNG, DOCX, XLSX, type réel lu dans les
  octets) dans un dossier client de son organisation, en flux, et reçoit `{ ref, empreinteSha256, taille, mime, … }`.
  20 Mio + 1 octet : `413 FICHIER_TROP_VOLUMINEUX`, rien d'écrit. Un autre format : `415`. Un envoi coupé en plein
  flux : rien d'écrit, ni objet ni référence.
- **AC-2 (lire)** : les octets rendus sont ceux qui ont été rangés (même SHA-256, relu avant d'être servi).
- **AC-3 (retirer)** : un fichier retiré n'est plus lisible (`410 FICHIER_RETIRE`) ; ses octets et son aperçu sont
  effacés, sa trace reste (D-1213-9).
- **AC-4 (aperçu)** : PDF, JPEG, PNG : une URL signée de courte durée sur l'original ; DOCX et XLSX : une URL signée
  sur un PDF converti (le fichier d'origine reste celui du téléchargement).
- **AC-5 (portée)** : seul un jeton de service connu passe (un jeton du cabinet ou d'un client : `401`) ; une
  référence d'une autre organisation, d'un autre dossier ou d'un autre appelant est introuvable (`404`, corps
  identique à l'inconnue).
- **AC-6 (neutre de la cible et de l'origine)** : toute cible et toute origine (`DEPOSE`, `GENERE`, `MODIFIE`) que bilan passe (`PROFORMA`, `GARANTIE`, les sept de D-1104-9, et les
  suivantes) est acceptée telle quelle, sans être interprétée.
- **AC-7 (reprise)** : C peut reprendre les octets déjà rangés dans bilan sans doublon ni perte (clé d'idempotence,
  empreinte comparée), et brancher son adaptateur sans changer le contrat de bilan.

## Décisions retenues par défaut (contestables)

- **D-1213-1 — Hors de `ged`, dans le socle du service ; aucun manifeste.** Module `src/modules/rangement`, qui
  n'importe rien de `ged` ni `ged` de lui. Le socle de `document-service` n'a pas de manifeste (le seul du dépôt est
  celui de `ged`, recopie du catalogue) : y inscrire ces routes les rattacherait au module `ged`, ce que la demande
  exclut, et un manifeste de socle n'existe dans aucun format du catalogue. Le contrat se publie donc dans **l'OpenAPI
  du service** (Swagger, `@ApiTags('service-rangement')`, gardé par un test de contrat `test/openapi-rangement.e2e-spec.ts`),
  dans cette fiche et dans « ⚠ Contrats » du journal de D. Aucune recopie au catalogue.
- **D-1213-2 — Le jeton de service, patron de STORY-589 (celui du fiscal, D-335-15).** `JETONS_DE_SERVICE=<appelant>:<jeton>`
  (32 caractères au moins), lu une fois au démarrage ; seule l'empreinte survit ; liste FERMÉE des appelants :
  `bilan-service` (un appelant s'ajoute par revue de code). Routes `@Public()` (la chaîne des jetons d'utilisateur
  s'efface) gardées par `JetonDeServiceGuard` : sans en-tête, autre forme, jeton inconnu, **jeton d'un membre du
  cabinet ou d'un client (audience `espace-client`)** : un seul refus, `401 JETON_DE_SERVICE_REQUIS`. Aucune route
  n'est `@OuvertAuClient`. Variable absente : les routes refusent tout, le service démarre. `@SkipThrottle()` : le
  plafond par IP (100/min) frapperait tout bilan derrière une seule adresse ; un appel sans jeton connu est refusé
  avant toute lecture du corps.
- **D-1213-3 — La portée : organisation, dossier client, appelant.** Chemin `/api/v1/service/organisations/{organisationId}/dossiers/{dossierId}/fichiers…`.
  Le dossier doit exister dans le read-model `dossiers_dossier` **de cette organisation** (sinon `404
  DOSSIER_INTROUVABLE`) ; une référence se cherche sous (organisation, dossier, appelant) : d'une autre organisation,
  d'un autre dossier, d'un autre appelant ou mal formée, `404 FICHIER_INTROUVABLE`, corps identique.
- **D-1213-4 — La cible et l'origine sont des étiquettes neutres.** `?cible=` et `?origine=`
  (`^[A-Z][A-Z0-9_]{0,39}$`) et `?cibleId=` (`^[A-Za-z0-9_-]{1,64}$`), facultatives (ex. le plan de trésorerie mensuel
  que bilan génère depuis STORY-1110 : `origine=GENERE`, `cible=PIECE_EXIGENCE`, `cibleId=PLAN_TRESORERIE_MENSUEL`), rangées et rendues telles quelles, jamais interprétées : la liste fermée des
  cibles et des origines reste celle de bilan (D-1104-9, D-1104-16). Le port `ranger(octets)` ne les passe pas : l'adaptateur de C les
  passe s'il les connaît, sinon rien ne manque.
- **D-1213-5 — Reçu en flux, rangé d'un seul geste.** Corps = les octets bruts (`Content-Type: application/octet-stream`,
  sinon `415 CORPS_OCTETS_ATTENDU`), lus en flux et comptés : un `Content-Length` au-delà de 20 Mio est refusé avant
  toute lecture, un flux qui dépasse est coupé au premier octet de trop (`413`, `Connection: close`). Les octets reçus
  (20 Mio au plus) sont tenus en mémoire jusqu'à la fin du flux, puis l'objet est écrit, puis la référence. Flux coupé
  (`aborted`, corps plus court que `Content-Length`) : `400 ENVOI_INTERROMPU`, **rien n'est écrit**. La référence ne
  s'écrit pas : l'objet est retiré. Un objet sans référence n'est jamais servi (toute lecture passe par la référence).
- **D-1213-6 — Le type réel, lu dans les octets.** `%PDF-`, JPEG (`FF D8 FF`), PNG (signature de 8 octets) ; DOCX et
  XLSX : une archive ZIP dont le répertoire central nomme `[Content_Types].xml` et `word/document.xml` (DOCX) ou
  `xl/workbook.xml` (XLSX). Une archive qui porte des macros (`vbaProject.bin`) ou toute autre forme : `415
  FORMAT_NON_PRIS_EN_CHARGE` (`details.formatsAcceptes`). Le type déclaré par l'appelant n'est pas cru.
- **D-1213-7 — La référence.** 24 hexadécimaux (un `ObjectId`), stable, jamais réemployée ; même forme que celle de
  l'entrepôt provisoire de bilan. Clé d'idempotence facultative (`Idempotency-Key`, `^[A-Za-z0-9._:-]{1,128}$`, unique
  par organisation et appelant) : la même clé avec les mêmes octets rend la **même** référence (`200`) ; avec d'autres
  octets, `409 CLE_DEJA_EMPLOYEE`. Sert aux reprises après coupure et à la reprise des octets de bilan (D-1213-12).
- **D-1213-8 — Lire, c'est relire l'empreinte.** `GET …/contenu` relit l'objet, recalcule le SHA-256 et ne sert que
  des octets identiques (en-têtes `Content-Type` réel, `Content-Length`, `X-Empreinte-Sha256`) ; un écart : `500
  EMPREINTE_DIVERGENTE`, journalisé, jamais servi.
- **D-1213-9 — Le retrait : physique pour les octets, logique pour la trace.** `DELETE …/fichiers/{ref}` efface l'objet
  et son aperçu du bucket du rangement (`rangement-fichiers`, à part du dépôt des pièces), et la référence passe
  `RETIRE` (`retireLe`, empreinte et taille gardées) dans sa collection à part (`fichiers_ranges`) ; idempotent (`204`
  à nouveau). La garde de conservation des pièces reçoit **une seconde exception nommée** (l'adaptateur du rangement,
  sur son seul bucket, appelé par le seul retrait) ; aucune suppression Mongo. Raison : le seul usage de bilan est de
  défaire un rangement dont la référence n'a pas pu être écrite (D-1104-14) ; garder ces octets serait garder des
  fichiers que personne ne référence.
- **D-1213-10 — L'aperçu des DOCX et XLSX : LibreOffice sans interface, dans l'image du service.** Pesé : (a)
  LibreOffice dans l'image (`libreoffice-writer-nogui`, `libreoffice-calc-nogui`, polices Liberation et DejaVu, sans
  paquets recommandés) : environ **+350 Mo** sur une image de 1,05 Go, aucune pièce de plus à superviser ; risque : un
  analyseur de documents non sûrs dans le conteneur du service ; (b) Gotenberg en conteneur voisin : meilleure
  isolation, mais environ 1,5 Go d'image de plus, un service neuf dans le compose commun et sa supervision ; (c) rien :
  l'AC-5 de 1104 reste ouvert. **Retenu (a)**, avec ses bornes : un processus `soffice --headless --convert-to pdf` par
  conversion, profil jetable, **environnement vidé** (aucune variable du service, donc aucun secret), délai de 60 s,
  une conversion à la fois, PDF de sortie borné à 50 Mio ; la conversion se fait à la première demande d'aperçu et
  se garde (`<ref>.apercu.pdf`). `RANGEMENT_CONVERSION=aucune` (ou `soffice` absent) : `422 APERCU_INDISPONIBLE`,
  `details.raison: CONVERSION_NON_SERVIE` — le code que bilan rend déjà ; échec ou délai : `raison: CONVERSION_ECHOUEE`.
  L'isolation (Gotenberg ou bac à sable) est nommée pour la mise en service.
- **D-1213-11 — L'URL signée.** `GET …/apercu` → `{ mode: 'PDF' | 'IMAGE', url, expireLe, pages: null }` (la forme de
  D-1104-15) ; `url` = une URL S3 présignée (endpoint public `MINIO_PUBLIC_*`, comme les pièces), `inline`, type du
  contenu fixé, durée `RANGEMENT_URL_DUREE_SECONDES` (300 s par défaut, 900 au plus).
- **D-1213-12 — La reprise des octets de bilan (mode d'emploi pour C).** Pour chaque fichier de `fichiers_financement`
  référencé par un document : lire les octets (entrepôt Mongo), `POST` au rangement avec `Idempotency-Key:
  bilan-fichier:<fichierId>` (et `cible`, `cibleId` du document), vérifier que `empreinteSha256` rendue = SHA-256 des
  octets lus, puis écrire `stockage { fournisseur: 'document-service', ref }` ; rejouable sans doublon. Pendant la
  bascule, l'adaptateur lit par fournisseur (`bilan` : Mongo, `document-service` : HTTP) ; les morceaux de bilan ne se
  retirent qu'après la reprise vérifiée. Choix de C dans son dépôt ; rien ne change dans le contrat de bilan.

- **D-1213-13 — L'aperçu `TABLEAU` reste à bilan.** Depuis STORY-1110 (bilan #201, `dev` `88bad83`), bilan sert
  l'aperçu d'un tableur **généré** en `mode: 'TABLEAU'` (`tableau: { feuille, lignes }`), relu des octets. Ce mode
  reste **porté par bilan** : il relit les octets que `lire` rend à l'identique (D-1213-8), et c'est bilan qui sait
  quel classeur il a généré et quelle feuille montrer. `document-service` ne sert que `PDF` et `IMAGE` ; un tableur
  **déposé** passe par la conversion (D-1213-10). Raison : un aperçu métier (des lignes lues) n'est pas un rangement
  neutre ; le servir ici obligerait le rangement à connaître les classeurs de bilan.

- **Relecture de C (01/12, sur `88bad83` de bilan) : d'accord, quatre remarques, intégrées ci-dessous (D-1213-14 → 17).**
  C étend son port en `ranger(octets, { cible, cibleId, origine, nom })` ; `organisationId` = la claim `org` du
  membre ; clé de reprise `bilan-fichier:<fichierId>` ; le mode `TABLEAU` reste chez bilan (D-1213-13).
- **D-1213-14 — Les octets de l'aperçu, par une route de service : `GET …/fichiers/{ref}/apercu/contenu`.** Elle rend
  le PDF à afficher : le PDF converti pour un DOCX ou un XLSX, l'original pour un PDF, un JPEG ou un PNG (`Content-Type`
  de ce qui est servi, `Content-Length`, `X-Empreinte-Sha256` des octets servis, `Content-Disposition: inline`) ;
  mêmes refus que `…/apercu` (`404`, `410`, `422`, `503`). Raison : bilan sert l'aperçu sous la session de son membre
  (D-1104-15 : aucune URL non authentifiée), et l'endpoint `MINIO_PUBLIC_*` n'est pas joignable depuis le conteneur de
  bilan. L'URL signée de `…/apercu` reste pour les autres appelants.
- **D-1213-15 — Deux conversions en même temps.** Une conversion à la fois. Une demande du **même** fichier pendant
  qu'il se convertit attend la même conversion (aucune seconde conversion). Une demande d'**un autre** fichier attend
  son tour **60 s au plus** (puis sa conversion, 60 s au plus : 120 s au pire) ; au-delà, ou si quatre demandes
  attendent déjà, `503 CONVERSION_OCCUPEE` avec `Retry-After: 30`. Bilan règle son délai d'attente à 125 s au moins et
  traduit le `503`. Un aperçu déjà converti se sert sans attendre (il est gardé).
- **D-1213-16 — Le dossier n'est vérifié qu'au rangement.** Le read-model `dossiers_dossier` garde un dossier archivé
  (seul son `statut` change) : ranger dans un dossier archivé est accepté (bilan en décide). **Lire, l'aperçu et le
  retrait ne consultent pas le read-model** : ils se servent de la référence seule, sous (organisation, dossier,
  appelant) ; un dossier archivé, ou même absent du read-model, ne les empêche pas (la reprise passe). Un dossier tout
  juste créé et pas encore projeté (quelques secondes) : `404 DOSSIER_INTROUVABLE` au rangement ; l'appelant rejoue
  avec la même `Idempotency-Key` après une courte attente (aucun doublon possible).
- **D-1213-17 — Une clé rejouée sur une référence retirée : `409`.** `Idempotency-Key` déjà employée par une
  référence `RETIRE` : `409 CLE_DEJA_EMPLOYEE` avec `details: { ref, statut: 'RETIRE' }`, même avec les mêmes octets
  (une référence retirée ne se rend plus ; ses octets sont effacés). Même clé et mêmes octets sur une référence
  `RANGE` : `200` et la même référence ; autres octets ou autre dossier : `409 CLE_DEJA_EMPLOYEE`.

## Contrat annoncé avant le code

`document-service`, préfixe `/api/v1/service/organisations/{organisationId}/dossiers/{dossierId}/fichiers`, en-tête
`Authorization: Bearer <jeton de service>`.

| Route | Effet | Réponses |
|---|---|---|
| `POST …/fichiers` (corps : octets bruts ; `?cible=&cibleId=&origine=` ; en-têtes facultatifs `X-Nom-Fichier` (UTF-8 encodé en pourcentage, 200 caractères), `Idempotency-Key`) | range | `201` (`200` : même clé, mêmes octets) `FichierRange` ; `400 FICHIER_VIDE`, `PARAMETRE_INVALIDE`, `ENVOI_INTERROMPU` ; `404 DOSSIER_INTROUVABLE` ; `409 CLE_DEJA_EMPLOYEE` ; `413 FICHIER_TROP_VOLUMINEUX` (`details.maxOctets` 20 971 520) ; `415 FORMAT_NON_PRIS_EN_CHARGE`, `CORPS_OCTETS_ATTENDU` |
| `GET …/fichiers/{ref}` | la référence | `200 FichierRange` (retirée comprise) ; `404 FICHIER_INTROUVABLE` |
| `GET …/fichiers/{ref}/contenu` | les octets à l'identique | `200` (`Content-Type` réel, `Content-Length`, `X-Empreinte-Sha256`, `Content-Disposition: attachment`) ; `404` ; `410 FICHIER_RETIRE` ; `500 EMPREINTE_DIVERGENTE` |
| `GET …/fichiers/{ref}/apercu` | de quoi afficher | `200 { mode, url, expireLe, pages: null }` ; `404` ; `410` ; `422 APERCU_INDISPONIBLE` (`details.raison` `CONVERSION_NON_SERVIE` ou `CONVERSION_ECHOUEE`) ; `503 CONVERSION_OCCUPEE` (`Retry-After: 30`, D-1213-15) |
| `GET …/fichiers/{ref}/apercu/contenu` | les octets à afficher (D-1213-14) | `200` (PDF converti, ou l'original d'un PDF ou d'une image ; `X-Empreinte-Sha256` de ce qui est servi) ; `404` ; `410` ; `422` ; `503 CONVERSION_OCCUPEE` (`Retry-After: 30`) |
| `DELETE …/fichiers/{ref}` | retire | `204` (idempotent) ; `404` |

`FichierRange` = `{ ref, organisationId, dossierId, appelant, cible, cibleId, origine, nom, mime, taille, empreinteSha256,
rangeLe, statut: 'RANGE' | 'RETIRE', retireLe }` (`cible`, `cibleId`, `origine`, `nom`, `retireLe` : `null` s'ils manquent).
Partout : `401 JETON_DE_SERVICE_REQUIS` (même corps pour tout jeton qui n'est pas un jeton de service connu).
**Côté bilan (C)** : `DOCUMENT_SERVICE_URL`, un jeton de 32 caractères au moins, reconnu par `document-service` dans
`JETONS_DE_SERVICE=bilan-service:<jeton>` ; `ranger` → `POST`, `lire` → `GET …/contenu` (`404`, `410` → `null`),
`retirer` → `DELETE`. Fichiers communs (D-L8-1) : `app.module.ts` (module neuf), **`Dockerfile`** (LibreOffice dans
l'étage `runtime`), la garde `piece-conservation.spec.ts` (seconde exception nommée), le recensement de la portée
(`test/dossier-portee-collaborateur.e2e-spec.ts`), collection neuve `fichiers_ranges`, bucket neuf
`rangement-fichiers`, variables neuves `JETONS_DE_SERVICE`, `RANGEMENT_BUCKET`, `RANGEMENT_CONVERSION`,
`RANGEMENT_URL_DUREE_SECONDES`. Aucune dépendance npm, aucun manifeste, aucun fait.

## Livré

prospera-ocr-service **#48**, `dev` **`95a9466`** : module `src/modules/rangement` (hors de `ged`), six
opérations sous `/api/v1/service/organisations/{o}/dossiers/{d}/fichiers` (contrat ci-dessus, D-1213-14 compris),
collection `fichiers_ranges`, bucket `rangement-fichiers`, LibreOffice dans l'étage `runtime` du `Dockerfile`, seconde
exception nommée de la garde de conservation, recensement de la portée. Conforme à l'annonce amendée ; un écart : le
poids de LibreOffice est de **+575 Mo** (image de 1,05 à 1,63 Go), non +350 (D-1213-10 reste retenue : aucune pièce de
plus à superviser ; Gotenberg reste nommé pour la mise en service).

**Mode d'emploi pour C (adaptateur derrière `EntrepotDeFichiers`)** : `DOCUMENT_SERVICE_URL` (ex.
`http://document-service:3006`) et un jeton de 32 caractères au moins, le même que `JETONS_DE_SERVICE=bilan-service:<jeton>`
de `document-service` ; `ranger(octets, { cible, cibleId, origine, nom })` → `POST …/fichiers?cible=&cibleId=&origine=`,
`Content-Type: application/octet-stream`, `X-Nom-Fichier: encodeURIComponent(nom)`, `Idempotency-Key` conseillée
(réessai sans doublon), la référence = `ref` ; `lire(ref)` → `GET …/{ref}/contenu` (`404`, `410` → `null` ; comparer
`X-Empreinte-Sha256` si voulu) ; `retirer(ref)` → `DELETE …/{ref}` ; l'aperçu d'un DOCX ou d'un XLSX déposé → `GET
…/{ref}/apercu/contenu` (délai ≥ 125 s ; `503` + `Retry-After` ; `422` + `details.raison`). Reprise : D-1213-12.

## Preuves

Node 24 (étage `verification`, archive `5e157fc`) : unitaires 132/132 suites (1 673 tests), e2e 20/20 (287), `tsc` du build. Node 25 : unitaires du rangement 75, e2e du rangement 22/22 (dont 401 pour le jeton d'un membre et d'un client, 20 Mio passent, 20 Mio + 1 refusés annoncés ou par morceaux, envoi coupé en plein flux sur une vraie socket, lecture croisée, OpenAPI), recensement de la portée ; lint des fichiers touchés. **Mutations 45/45** rouges (quatre qui cassaient la compilation, `noUnusedLocals`, réécrites ; la seule survivante, les bornes du répertoire ZIP, tuée par un test de plus, `95a9466`). Pile `grp-d` (auth `3e80e3b`, document `5e157fc`, image runtime avec LibreOffice) : auth et document healthy (§1.5) ; preuve HTTP **42/42** sur MongoDB et MinIO réels — vrais jetons (associée, client d'audience `espace-client`) refusés `401` comme l'absence de jeton, lecture croisée (autre organisation, autre dossier : 404 au corps identique, retrait refusé, fichier intact), 20 Mio tout juste relus à l'identique, 20 Mio + 1 annoncés (413, connexion fermée) et par morceaux (413), envoi coupé à 3 Mio sur 8 (aucune référence), macros et JSON refusés (415), URL signée qui rend l'original et refusée si la signature change, **DOCX et XLSX convertis par LibreOffice en vrais PDF** (trois aperçus simultanés, dont deux du même DOCX : une seule conversion, 17 s), aperçu gardé, téléchargement d'origine intact, idempotence (201, 200, 409 ; deux envois simultanés de la même clé : une seule référence, index unique réel), retrait (204, 410, objet converti effacé, trace `RETIRE`), clé rejouée sur une référence retirée (409), dossier archivé puis absent du read-model (lire servi, ranger 404) ; **objets dans le bucket : 8 pour 8 attendus** (rien à moitié rangé) ; **0 secret sur 17** dans les journaux des deux conteneurs, aucun nom ni contenu journalisé. Image : 1,63 Go (1,05 avant : **+575 Mo**, plus que les 350 estimés en D-1213-10). Verrou Docker : 12:20 → 12:23 (Node 24) et 12:23 → 12:39 (pile), rendus par `trap`, B et C prévenus ; aucun conteneur `grp-d`.

## Nommé pour plus tard

- **STORY-1109** : le rendu DOCX et PDF d'un contenu structuré (documents générés du dossier de financement).
- L'isolation de la conversion (Gotenberg ou bac à sable) avant la mise en service ; l'antivirus du rangement ; un
  balayage des objets sans référence (une écriture de référence échouée dont le retrait a lui aussi échoué).

## Suivante

STORY-1177.
