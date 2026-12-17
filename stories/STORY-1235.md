# STORY-1235 : SYCEBNL, le registre des donateurs — signé et exportable

Status: done — fiche écrite le 2026-12-15 **avant le code** (docs #1459) ; livrée le 2026-12-16 : bilan-service #222, `dev` `5e28873`.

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
- **D-1235-3 — Signer = un acte du cabinet, sur mandat du représentant légal, sous un droit, scellé dans une chaîne
  d'empreintes** (*corrigée le 16/12, choix de Fable, point 7 : « le représentant légal signe depuis son compte » est
  abandonné en 1.0*). `POST …/:numero/signature` exige le droit d'organisation **`registre-donateurs:signer`** dans
  `perms[]` du jeton (sinon `403 DROIT_INSUFFISANT`), livré par B (auth #76 : `CAB_ASSOCIE` seul, attribuable par
  `TENANT_ADMIN`) : **le cabinet signe pour le compte du représentant légal, sur un mandat** qui est une pièce à part (pas
  une clause de la lettre de mission ; le révoquer ou le renouveler n'impose pas d'avenant). Le corps nomme le
  représentant (`nom`, `qualite`, ex. « Présidente »), le `mode` (`SUR_MANDAT`, seul ouvert en 1.0 ; `DIRECTE`, prévu
  pour l'espace client, est refusé) et le `mandat` { `date`, `piece` } ; `signePar` reste l'utilisateur du cabinet et
  l'instant est gardé ; l'export et la lecture écrivent « signé par le cabinet pour le compte de <nom>, <qualité>, sur
  mandat du <date> ». Signer
  exige une écriture **complète** au sens de l'art. 17 (`422 ECRITURE_INCOMPLETE`, `details.manquants`), non signée
  (`409 ECRITURE_SIGNEE`). La signature reçoit un `rang` (1, 2, … dans l'ordre des signatures, index unique) et une
  **empreinte** sha256 du contenu canonique de l'écriture, du signataire, de l'instant, du rang **et de l'empreinte de la
  signature précédente** : une écriture modifiée en base, ou une signature retirée, rompt la chaîne, et la lecture le dit
  (`chaine.integre`, `chaine.rompueAuRang`). Une écriture signée ne se modifie plus (`409 ECRITURE_SIGNEE`).
  **Q-PO-1235-1** (défaut : ce droit et cette chaîne ; pas de signature électronique qualifiée, pas de lien de signature
  envoyé par courriel) — **confirmée à titre provisoire** par l'arbitrage du 16/12, à une condition : ni l'export ni
  l'interface n'écrivent « coté et paraphé » ni « opposable » (vérifié dans le module `ebnl` et l'export) ; la valeur
  opposable du registre (cotation et paraphe, art. 17) reste à l'utilisateur. **→ B** : le droit dans auth-service (ci-dessous).
- **D-1235-4 — Tous les champs de l'art. 17 sont exigés pour signer, sauf l'adresse électronique déclarée absente.**
  **Q-PO-1235-2 — changée par l'arbitrage du PO (Fable, 16/12)** : l'entité peut déclarer que le donateur n'a pas
  d'adresse électronique (`donateur.adresseElectroniqueAbsente: true`, personne physique ou morale) ; elle n'est alors
  plus exigée pour signer. Une adresse et cette déclaration ensemble → `422 ECRITURE_DONATEUR_INVALIDE`. Le drapeau
  entre dans l'empreinte canonique (le changer après les premières signatures romprait les chaînes) ; l'export écrit
  « néant (déclaré par l'entité) ». *Défaut d'origine (exigée dans tous les cas) abandonné.*
  **Suite de maquette pour C** : la case « Le donateur n'a pas d'adresse électronique » du prototype (vue `app`, fiche
  d'un don) n'est pas dessinée maintenant (A tient le prototype pour son paquet 2) ; à faire avec FE-180.
  **Dessinée avec FE-189** (fiche de l'écriture sous le registre, cinq états) : maquette validée par Claude (groupe C) par délégation de l'utilisateur, le 16/12/2026 ; elle
  vaut pour l'onglet « Registre des donateurs » de FE-180.
- **D-1235-5 — Le rapprochement avec les états (`GET …/rapprochement?jeuEtatsId=`) est informatif.** Il lit la liasse du
  jeu d'états (calculée pour un brouillon, figée sinon), son poste `RC` en N, et la somme des dons **en numéraire**
  (`ESPECES`, `CHEQUE`, `VIREMENT`) datés dans l'exercice du jeu ; statut `CONCORDANT` ou `ECART` (avec l'écart), et le
  nombre d'écritures encore à signer. Un don en nature n'entre pas au compte de résultat (classe 9, STORY-1264, lot 10) :
  il est totalisé à part, jamais comparé à `RC`. Un jeu qui n'est pas sous `sycebnl` → `409 RAPPROCHEMENT_HORS_SYCEBNL`.
  **Q-PO-1235-3** (défaut : informatif, jamais bloquant : le compte `704` porte aussi des quêtes et deniers du culte
  sans donateur nommé, et un don affecté à un investissement va en `16x`, pas en `RC`) — **confirmée** (arbitrage du
  16/12).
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

## Livraison (2026-12-16)

**bilan-service #222, `dev` `5e28873`** (sans CI GitHub, sur preuves locales, Node 24 : commentaire « Preuves locales » de la PR).

- Module `ebnl` (`src/modules/ebnl/`), `EbnlModule` importé par `AppModule` ; `BilanModule` exporte `JeuEtatsService`
  (lu pour le rapprochement). Collection `ebnl_registre_donateurs` : index uniques `registre_donateurs_par_numero` et
  `registre_donateurs_par_rang_de_signature` (partiel aux écritures signées). Plans C13 (effacement, export) et liste
  blanche des exports à jour ; l'export C13 de bilan sert un objet de plus, `ebnl-registre-donateurs` (neuf objets) ;
  le contrôleur est le 43ᵉ de l'invariant de portée (37ᵉ niché) ; `openapi.json` régénéré.
- Règles pures `registre-donateurs.regles.ts` (manquants de l'art. 17, cohérence, empreinte, chaîne, totaux, période,
  rapprochement) ; modèle d'export `registre-donateurs.export.ts`, rendu par `genererPdf` / `genererExcel` de la liasse
  (deux sections : le registre, puis le détail de l'art. 17 de chaque écriture, une ligne par champ).
- Q-PO-1235-1 (provisoire) et 1235-3 confirmées ; Q-PO-1235-2 changée et livrée (adresse électronique déclarable
  absente).

**Écart au contrat annoncé** : un refus de plus, `409 RAPPROCHEMENT_SANS_PERIODE`, quand les bornes de l'exercice du
jeu d'états sont inconnues (jamais deviner l'exercice). Dit au journal de C (« ⚠ Contrats »). Le `PATCH` redonne
toujours `donateur.type` quand il touche au donateur. Le nom du fichier exporté ne porte que le statut et la période.

**Preuves** : specs `registre-donateurs.regles.spec.ts`, `.service.spec.ts`, `.controller.spec.ts` ; spec
`test/mongo/registre-donateurs.mongo-spec.ts` sur un vrai MongoDB (index, dix créations et trois signatures
simultanées, chaîne rompue en base, isolement) ; invariants (plans C13, liste blanche, câblage, OpenAPI) ; suite unitaire 411/424 puis les 13 suites tombées rejouées seules, vertes (deux vraies corrigées : liste de l'export C13 et compteur de l'invariant de portée) ; e2e 48/54 puis les 6 rejouées seules, vertes (liste C13 et compteurs de la portée par collaborateur corrigés) ; vrai MongoDB 5/5 (registre) et 4/4 (repères) sous le verrou ; lint, `tsc`, `nest build` à 0 ; SHA testé 604d51c.

## Suite du 16/12 (choix de Fable, provisoires, à confirmer par l'expert)

**bilan-service #229, `dev` `e465088`** (sans CI GitHub, sur preuves locales : commentaire « Preuves locales » de la PR).

1. **Avertissement de l'art. 6 (point 5)** : le bloc `systemeEbnl` de la liasse porte `avertissements[]` (`{ code, message }`).
   Le code `CUMUL_DEUX_EXERCICES_AU_DELA_DU_SEUIL` sort quand les ressources de N et de N-1 cumulées dépassent 30 000 000
   alors que la règle n'impose pas le Système normal (verdict `ELIGIBLE_SMT`). Sans balance N-1, le total N seul suffit.
   L'avertissement est **non bloquant** : le verdict et le système appliqué ne changent pas, et l'expert tranche. La lecture
   de l'art. 6 reste celle de D-1233-4 et D-L9-3. Le tableau est vide le plus souvent.
2. **Pied de l'export du registre (point 6)**, mot pour mot, en PDF et en XLSX (`DocumentExport.pied`, après la dernière
   section) : « Registre des donateurs tenu sous forme électronique (Acte uniforme SYCEBNL, art. 17). Écritures signées
   dans Prospera par le cabinet, sur mandat du représentant légal ; intégrité contrôlable par la chaîne d'empreintes.
   Document établi pour l'auditeur : il ne remplace pas les formalités de l'art. 17 auprès de la juridiction compétente,
   qui restent à la charge de l'entité. » La mention « brouillon » reste tant qu'une écriture de la période est à signer.
3. **Signature `SUR_MANDAT` (point 7)**, voir D-1235-3 corrigée :
   - corps de `POST …/:numero/signature` : `nom`, `qualite`, `mode`, `mandat` { `date` `AAAA-MM-JJ`, `piece` } ;
   - refus `422` : `SIGNATURE_SUR_MANDAT_REQUISE` (`details.manquants` : `mode`, `mandat.date`, `mandat.piece`),
     `MODE_DE_SIGNATURE_NON_OUVERT` (`DIRECTE`), `MANDAT_POSTERIEUR_A_LA_SIGNATURE` (mandat daté après le jour de la
     signature) ; un `mode` hors liste ou une date mal formée reste un `400` de validation ;
   - `mode` et `mandat` entrent dans le contenu canonique de l'empreinte. Une signature posée avant le 16/12, sans eux,
     garde son empreinte : ses clés restent absentes du contenu canonique ;
   - la lecture ajoute à `signature` : `mode`, `mandat` (`null` avant le 16/12) et `mention`. L'export écrit la mention
     et une ligne « Mandat » (pièce, date). Il n'écrit jamais « signé par le représentant légal ».
   - **Écart pour plus tard** : aucune collection de mandats en 1.0. La référence et la date sont reprises du corps à
     chaque signature, sans contrôle de révocation ni d'échéance. Une collection de mandats (pièce classée, révocation,
     renouvellement) reste à faire, avec l'espace client (`DIRECTE`). La validation juridique du mandat (juriste OHADA)
     et son modèle restent à l'utilisateur.

**Preuves** : lint, `tsc` et build à 0 ; unitaires 15 720 verts (430/431 suites ; le rouge de charge `homogeneisation.regles` rejoué seul, 73/73) ; e2e 4 104/4 104 ; vrai MongoDB 15/15 sous le verrou (le registre relit `mode` et `mandat`) ; `openapi.json` régénéré ; SHA testé `822408d`. Specs : `registre-donateurs.{regles,service,controller}.spec.ts`, `rendu-pdf.spec.ts`, `rendu-excel.spec.ts`, `regle-taille-sycebnl.spec.ts`.
