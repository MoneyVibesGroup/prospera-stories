# STORY-1235 : SYCEBNL, le registre des donateurs — signé et exportable

Status: ready-for-dev — fiche écrite le 2026-12-15 **avant le code**.

**Épic :** EPIC-285 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 9 (plan §5.3, n° 13). **Rempart :** R3.
**Dépôt :** `bilan-service` seul, module neuf `ebnl` (D-L9-4). **Dépend de :** STORY-1231 (type `EBNL` au read-model des
dossiers) ; lit les états de STORY-1232 (poste `RC`) pour le rapprochement. **Débloque :** STORY-1236 (obligations
fiscales des EBNL), FE-180 (onglet « Registre des donateurs »), STORY-1237 (liasse, qui pourra joindre le registre).

**Sources** : `referentiels/acte-sycebnl-articles.json`, **art. 17** (contenu du registre, signature du représentant
légal, tenue électronique admise) et **art. 18** (l'auditeur constate le registre et sa tenue conforme) ; cadrage
`cadrage-ong-sycebnl-2026-11-23.md` (« registre signé, exportable pour l'auditeur ») ; plan du lot 9 §5.2, §5.5 (D-L9-4) ;
maquette validée **FE-188** (15/12, vue `app`, onglet « Registre des donateurs » de l'association ; D-188-3) ;
`etats-sycebnl-associations.json` (poste `RC` « Revenus liés à la générosité », compte `704`).

## Pourquoi

L'Acte SYCEBNL (art. 17) impose à toute entité à but non lucratif un registre de **tous** les dons, donations et legs :
date, identité complète du donateur, montant et mode de libération, chaque écriture **signée par le représentant
légal**. L'auditeur en constate l'existence et la tenue (art. 18). Aujourd'hui, Prospera n'a rien : le cabinet tient ce
registre dans un tableur, sans signature ni lien avec les comptes. Cette story donne au dossier EBNL un registre
numéroté sans trou, des écritures signées et scellées, un export PDF et Excel pour l'auditeur, et le rapprochement des
dons en numéraire avec le poste `RC` des états de 1232.

## Décisions retenues par défaut (contestables)

- **D-1235-1 — Un module `ebnl` dans `bilan-service`, une collection `ebnl_registre_donateurs`.** Routes sous
  `/api/v1/dossiers/:dossierId/ebnl/registre-donateurs`, gardées comme le bilan (jeton, rôle `TENANT_ADMIN` ou
  `TENANT_USER`, accès au bilan, portée du dossier). Un dossier qui n'est pas `EBNL` au read-model (ou inconnu) est
  refusé sur toutes les routes : `409 REGISTRE_DONATEURS_HORS_EBNL`. Les deux familles (`ASSOCIATION`, `PROJET`) ont
  un registre : l'art. 17 vise « chaque entité ». La collection entre aux plans C13 d'effacement et d'export.
- **D-1235-2 — Une écriture par don ; numérotation continue, sans trou.** Le numéro (1, 2, …) est donné à la création
  et ne se réutilise jamais : index unique `(tenantId, dossierId, numero)`, une course perdue se rejoue, puis
  `409 REGISTRE_CONCURRENT`. Aucune route n'efface une écriture (« coté, paraphé et numéroté de façon continue »).
  Champs : `dateOperation` (`AAAA-MM-JJ`), donateur (`PERSONNE_PHYSIQUE` : nom, prénoms, domicile, adresse
  électronique ; `PERSONNE_MORALE` : dénomination, numéro d'immatriculation, NIF, adresse du siège, adresse
  électronique), `montant` (entier > 0, **en unités mineures × 100**, comme les états), `modeLiberation` (`ESPECES`,
  `CHEQUE`, `VIREMENT`, `NATURE`), `descriptionNature` (le bien reçu, pour `NATURE` seulement ; le montant est alors sa
  valeur). À la création, seuls la date, le type, le nom (ou la dénomination), le montant et le mode sont exigés :
  le cabinet complète ensuite (`PATCH`). Une incohérence (nom absent pour une personne physique, `descriptionNature`
  hors `NATURE`) → `422 ECRITURE_DONATEUR_INVALIDE` en nommant la raison.
- **D-1235-3 — Signer = un acte du représentant légal, sous un droit, scellé dans une chaîne d'empreintes.**
  `POST …/:numero/signature` exige le droit d'organisation **`registre-donateurs:signer`** dans `perms[]` du jeton
  (sinon `403 DROIT_INSUFFISANT`) : le cabinet prépare, le représentant légal signe depuis son compte (D-188-3). Le corps
  nomme le signataire (`nom`, `qualite`, ex. « Présidente ») ; l'utilisateur du jeton et l'instant sont gardés. Signer
  exige une écriture **complète** au sens de l'art. 17 (`422 ECRITURE_INCOMPLETE`, `details.manquants`), non signée
  (`409 ECRITURE_SIGNEE`). La signature reçoit un `rang` (1, 2, … dans l'ordre des signatures, index unique) et une
  **empreinte** sha256 du contenu canonique de l'écriture, du signataire, de l'instant, du rang **et de l'empreinte de la
  signature précédente** : une écriture modifiée en base, ou une signature retirée, rompt la chaîne, et la lecture le dit
  (`chaine.integre`, `chaine.rompueAuRang`). Une écriture signée ne se modifie plus (`409 ECRITURE_SIGNEE`).
  **Q-PO-1235-1** (défaut : ce droit et cette chaîne ; pas de signature électronique qualifiée, pas de lien de signature
  envoyé par courriel). **→ B** : le droit dans auth-service (ci-dessous).
- **D-1235-4 — Tous les champs de l'art. 17 sont exigés pour signer**, adresse électronique comprise. **Q-PO-1235-2**
  (défaut : exigés ; un donateur sans adresse électronique bloque la signature de son écriture, ce qui se verra et se
  décidera avec le premier cabinet).
- **D-1235-5 — Le rapprochement avec les états (`GET …/rapprochement?jeuEtatsId=`) est informatif.** Il lit la liasse du
  jeu d'états (calculée pour un brouillon, figée sinon), son poste `RC` en N, et la somme des dons **en numéraire**
  (`ESPECES`, `CHEQUE`, `VIREMENT`) datés dans l'exercice du jeu ; statut `CONCORDANT` ou `ECART` (avec l'écart), et le
  nombre d'écritures encore à signer. Un don en nature n'entre pas au compte de résultat (classe 9, STORY-1264, lot 10) :
  il est totalisé à part, jamais comparé à `RC`. Un jeu qui n'est pas sous `sycebnl` → `409 RAPPROCHEMENT_HORS_SYCEBNL`.
  **Q-PO-1235-3** (défaut : informatif, jamais bloquant : le compte `704` porte aussi des quêtes et deniers du culte
  sans donateur nommé, et un don affecté à un investissement va en `16x`, pas en `RC`).
- **D-1235-6 — Lecture et export par période.** `GET …?debut=&fin=` (bornes facultatives, incluses) rend les écritures
  par numéro, les totaux (numéraire, nature, écritures, signées, à signer) et l'état de la chaîne. `GET …/export?format=pdf|xlsx`
  (mêmes bornes) rend le registre avec, en tête, l'entité, la période, les totaux et l'empreinte de la dernière
  signature ; le document est marqué **brouillon** tant qu'une écriture de la période reste à signer. Route d'export
  déclarée comme telle (`@SorteDeRoute('export')`, liste blanche du module).

## Critères d'acceptation

1. **Hors EBNL** : un dossier `ENTREPRISE` (ou inconnu du read-model) reçoit `409 REGISTRE_DONATEURS_HORS_EBNL` sur
   chaque route, et rien n'est écrit.
2. **Créer, compléter** : trois écritures créées reçoivent les numéros 1, 2, 3 ; une écriture non signée se complète ;
   les manquants de l'art. 17 sont listés sur chaque écriture ; les incohérences de D-1235-2 → `422` nommé.
3. **Numérotation** : dix créations simultanées sur un vrai MongoDB donnent dix numéros distincts et continus, ou un
   `409 REGISTRE_CONCURRENT` pour celles qui perdent trois fois ; jamais deux fois le même numéro.
4. **Signer** : sans le droit → `403 DROIT_INSUFFISANT` ; incomplète → `422 ECRITURE_INCOMPLETE` et ses manquants ;
   signée → rang, empreinte, empreinte précédente, signataire, utilisateur, instant ; re-signer ou modifier →
   `409 ECRITURE_SIGNEE`. Deux signatures simultanées ne prennent jamais le même rang (vrai MongoDB).
5. **Chaîne** : la lecture rend `integre: true` ; une écriture signée altérée en base, ou une signature retirée, rend
   `integre: false` et le rang de la rupture.
6. **Rapprochement** : le cas de la maquette FE-188 (six dons dont un en nature, 18 600 000 F en numéraire, `RC` =
   18 600 000 F) rend `CONCORDANT` et 450 000 F en nature à part ; un `RC` différent rend `ECART` et sa valeur ; un jeu
   SYSCOHADA → `409 RAPPROCHEMENT_HORS_SYCEBNL`.
7. **Export** : PDF et XLSX lisibles, une ligne par écriture (numéro, date, donateur et identité, montant, mode,
   signataire et date de signature), totaux et empreinte en tête ; brouillon tant qu'une écriture reste à signer.
8. **Non-régression** : la suite unitaire complète, les e2e et l'étape « vrai MongoDB » de la CI restent vertes ;
   `openapi.json` régénéré ; plans C13 et liste blanche des exports à jour.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`bilan-service`, **six routes neuves** sous `/api/v1/dossiers/{dossierId}/ebnl/registre-donateurs` : `GET` (registre),
`POST` (écriture), `PATCH /{numero}`, `POST /{numero}/signature`, `GET /rapprochement`, `GET /export`. Refus neufs :
`409 REGISTRE_DONATEURS_HORS_EBNL`, `422 ECRITURE_DONATEUR_INVALIDE`, `404 ECRITURE_DONATEUR_INTROUVABLE`,
`422 ECRITURE_INCOMPLETE`, `409 ECRITURE_SIGNEE`, `409 REGISTRE_CONCURRENT`, `409 RAPPROCHEMENT_HORS_SYCEBNL` ;
`403 DROIT_INSUFFISANT` (droit `registre-donateurs:signer`). Une collection neuve (`ebnl_registre_donateurs`, plans C13).
Aucun topic, aucun paquet, aucun DTO existant ne change.
**→ B (auth-service)** : le droit d'organisation `registre-donateurs:signer`, porté dans `perms[]`, que l'administrateur
de l'organisation donne au compte du représentant légal d'un dossier EBNL (et sa recopie dans `permission.enum.ts` des
voisins qui la tiennent). Sans lui, personne ne signe : le registre se prépare et s'exporte en brouillon.
**→ A (FE-180, porté par C)** : l'onglet « Registre des donateurs » lit ces routes.

## Preuves attendues

Specs pures (manquants de l'art. 17, empreinte et chaîne, totaux, rapprochement, modèle d'export), spec du service
(dépôt simulé : hors EBNL, numérotation, signature, droits, refus), spec du contrôleur (droit), spec `*.mongo-spec.ts`
sur un vrai MongoDB (index, courses de numérotation et de signature, isolement du dossier et de l'organisation,
chaîne rompue en base) ; invariants (plans C13, liste blanche des exports, câblage, OpenAPI) ; suite unitaire complète,
e2e, `nest build`, lint, `tsc`. Sans pile Docker hors l'étape Mongo : aucune dépendance ni Dockerfile ne change.
