# STORY-1288 : Les corrections des lectures : la donnée d'apprentissage

Status: code — écrit le 2026-12-25 (relais de A pour D) : `prospera-ocr-service` PR #63, brouillon empilé sur #60 ; lot en file, passe MongoDB et Kafka réels à faire. Fiche écrite avant le code le 2026-12-17 (demande de l’utilisateur du 17/12) ; lot 10 ; Q-D-63 → 66 tranchées par Fable (PO délégué) le 17/12

**Demande :** l'utilisateur, 17/12 : chaque correction d'un comptable sur ce que l'OCR a lu devient une donnée
d'entraînement, enregistrée dès le départ. C'est le but même du socle « documents et lots »
(`coordination/socle-documents-et-lots-2026-12-17.md`, « Les corrections, données d'entraînement ») et de l'analyse de
la maquette (`coordination/analyse-ia-maquette-2026-12-17.md` §3.1, « Le trou le plus important »).
**Épic :** EPIC-281 (CH-P3, automatisation de la saisie) ; liens EPIC-256 (boucle locale) et EPIC-257 (export
consenti) · **Points :** 8 · **Groupe :** D (titulaire de `document-service`, dépôt `prospera-ocr-service`).
**Dépôt :** `prospera-ocr-service`, worktree `_wt-d-document`, branche `MNV-1288` depuis `origin/dev`.
**Dépend de :** STORY-1287 (moteur et version sur chaque résultat ; lignes, mots, zones et pages). À faire **avec
l'étape 3** du socle, pas après. **Débloque :** STORY-1274 et STORY-1275 (B, lot 10) pour la source `document` ; la
mesure de bascule de Q-D-59 (Tesseract ou PaddleOCR) sur des corrections réelles.
**Contrat :** proposé par C, retenu par D le 17/12 ; complété par les trois demandes de A du 17/12 (« Consommateurs »).

## Le trou

- À l'inscription d'une facture, `prospera-comptabilite-service` trace `ACCEPTEE` ou `MODIFIEE` et applique les
  `corrections`, mais ne garde pas le couple champ par champ (valeur lue, valeur retenue, zone) :
  `src/factures/lot-de-factures.schema.ts` ne porte que le `pieceId` (SHA-256 de la pièce chez `document-service`).
- Même chose dans `balance-service` (A) : `pieces/ocr/{lotId}/appliquer` et `profil-societe/ocr/{extractionId}/appliquer`
  recopient les champs retenus sans dire à `document-service` ce qui a été changé.
- `document-service` publie aujourd'hui `document.piece.extrait` (`FACTURE`, `CAPTURE_TRANSACTION`) et
  `document.profil.extrait` (`STATUTS`, `CARTE_CFE`) : `champs[] { champ, valeur, confiance, zone?, brut }`,
  `ocrProvider` en chaîne libre, **sans page, sans version du moteur et sans identifiant de lecture**.

## Le contrat

### 1. La lecture figée (`document-service`)

- Chaque résultat d'extraction (pièce, profil, KYC) reçoit un **`lectureId`** (UUID v4) et se fige dans
  `lectures_champs` (module neuf `src/modules/corrections`) : organisation, `lectureId`, `pieceId` (SHA-256),
  `typeDocument`, `dossierId?`, **moteur** (`tesseract` | `paddle` | `couche-texte`), **version du moteur** (rendue par
  1287), **version de l'extracteur** (version du service qui porte les règles de lecture), `repli?` (1287, AC-3), statut
  de la lecture (`PRETE` | `ECHEC`) et, pour chaque champ lu : `champ`, `valeurLue` (normalisée par l'extracteur),
  `brut` (256 caractères au plus), `confiance` (0..1), `zone { x, y, w, h }`, `page`.
- `lectureId` s'ajoute, en champ facultatif et compatible, à `document.piece.extrait`, `document.profil.extrait` (un
  par pièce) et aux réponses des extractions ; `page` s'ajoute à chaque champ. Une relecture (OCR relancé) donne un
  **nouveau** `lectureId` : une correction se rapporte toujours à la lecture qu'on a montrée.
- **Les noms de `champ`** (demande 1 de A) sont ceux de la lecture de `document-service`. Leur liste par type de
  document est publiée dans le contrat (`contrat/champs-lus.json`, version 1). A et C font la correspondance chez eux.

| Type de document | Lecture | Champs (`champ`) |
|---|---|---|
| `FACTURE` | `piece-extraction` | `date`, `montantHT`, `montantTVA`, `montantTTC`, `fournisseur`, `numeroFacture`, `nifEmetteur` |
| `CAPTURE_TRANSACTION` (reçu, ticket, capture de paiement) | `piece-extraction` | `date`, `montant`, `tiers`, `reference`, `sens` |
| `STATUTS` | `profil-extraction` | `raisonSociale`, `sigle`, `formeJuridique`, `capitalSocial`, `objetSocial`, `dateCreation`, `dirigeant` |
| `CARTE_CFE` (profil société) | `profil-extraction` | `nif`, `rccm`, `raisonSociale`, `adresse`, `codeNaema`, `dateCreation` |
| `RCCM` (KYC) | `extraction` | `registrationNumber`, `denomination`, `legalForm`, `documentDate` |
| `CFE` (KYC) | `extraction` | `registrationNumber`, `taxId`, `denomination`, `documentDate` |

  Chaque champ porte dans ce fichier son normaliseur (`date`, `montant`, `texte`, `identifiant`) et sa **nature**
  (Q-D-64, tranché par Fable (PO délégué), 17/12) :
  - `personnel` : `dirigeant`, `adresse` — toujours personnels ;
  - `selon-tiers` : `fournisseur`, `tiers`, `raisonSociale`, `sigle`, `denomination`, `rccm`, `registrationNumber`,
    `nif`, `taxId`, `nifEmetteur` — personnels **sauf personne morale avérée** (forme juridique connue, hors entreprise
    individuelle : la dénomination et le RCCM d'une entreprise individuelle sont personnels). **Dans le doute, le champ
    est personnel** ;
  - `non-personnel` : montants, dates, numéros de facture, référence, sens, capital, objet social, code NAEMA.

  **Pas de relevé** : aucun relevé n'est lu par
  `document-service` aujourd'hui (voir A, point 3). Un type neuf (facture normalisée et relevé en fichier de l'étape 1,
  champs de l'étape 3 : échéance, lignes) ajoute sa liste dans le même fichier, version montée.

### 2. La validation (le service qui valide → `document-service`)

- Le service qui valide n'envoie que **`lectureId`** et la liste **`{ champ, valeurRetenue }`** (chaîne non vide), plus
  `valideePar` (identifiant de l'utilisateur, rien d'autre) et `valideeLe`. **La valeur lue ne transite jamais par les
  écrans** : elle est relue dans `lectures_champs`. Rien n'est falsifiable.
- Facultatif : `formeJuridiqueTiers` (code de la liste fermée des formes OHADA : `SA`, `SARL`, `SAS`, `SNC`, `SCS`,
  `GIE`, …, `EI` compris), quand le service qui valide connaît le tiers de la pièce (fiche du tiers, profil du
  dossier). Pour une lecture `STATUTS`, la valeur retenue de `formeJuridique` en tient lieu. `document-service` en tire
  `personneMoraleAveree` (forme connue et différente de `EI`) ; absente ⇒ personne physique présumée.
- L'envoi se fait **côté serveur, après la validation métier**, jamais sur un clic du front. **Un échec de
  l'enregistrement ne fait jamais tomber la validation du comptable** (demande 2 de A).
- **Seule voie : l'événement** (D-1288-26). `document.lecture.validee@1`, schéma publié par `document-service`
  (`contrat/consommes`), écrit par l'outbox du service qui valide dans la même transaction que sa validation, rejoué
  jusqu'au succès. Clé Kafka : `lectureId`.
- **Pas de voie HTTP** (D-1288-26) : la route `PUT /api/v1/lectures/{lectureId}/validation`, prévue d'abord, est retirée.
- `document-service` **calcule lui-même**, champ par champ, après la normalisation propre au champ :
  - `ACCEPTEE` : valeur retenue = valeur lue ;
  - `MODIFIEE` : valeur retenue ≠ valeur lue ;
  - `AJOUTEE` : champ de la liste du type, non lu (une lecture `ECHEC` sans champ, saisie à la main, donne une étiquette complète,
    tout en `AJOUTEE`) ;
  - `NON_RETENU` : champ lu mais absent de l'envoi (le comptable ne l'a pas repris : rien ne dit que la lecture était
    fausse ; compté à part, hors taux de modification, et **jamais une étiquette négative** : Q-D-65, tranché par
    Fable (PO délégué), 17/12).
  - L'**écart** : distance d'édition en caractères entre valeurs normalisées et longueur de la valeur lue ; pour un
    montant, la différence en valeur. Motif codé (FR-58) : `LECTURE_FAUSSE` (MODIFIEE), `NON_LU` (AJOUTEE).

### 3. La sortie (lecture des corrections)

- **Fait `document.lecture.corrigee@1`** après chaque enregistrement (outbox) : `lectureId`, `typeDocument`, moteur et
  versions, et par champ `{ champ, statut, ecart }`, **sans aucune valeur**.
- **Boucle locale (STORY-1274)** : `GET /api/v1/lectures/corrections?depuis=<curseur>&limite=<≤ 500>`, jeton de
  service (agent de l'instance, `prospera-ia-service`), curseur stable, valeurs comprises (elles restent dans le
  cabinet). Chaque ligne est une paire prédiction / réalité (AD-13) sous une clé stable (`lectureId`, `champ`) ; une
  ligne `NON_RETENU` porte `etiquette: false` (jamais une étiquette négative). Réponse : `{ corrections: [...],
  effacements: [{ lectureId, effaceeLe }], suivant: "<curseur>" | null }` (D-1288-12).
- **Boucle locale sans consentement** (Q-D-66, tranché par Fable (PO délégué), 17/12), à trois conditions : une
  mention dans le contrat du cabinet et dans la notice d'information ; des données bornées à l'organisation (AC-8) ;
  l'effacement avec la pièce (AC-7). Ces mentions sont à écrire avant la mise en service.
- **Mesure de la qualité par moteur** : `GET /api/v1/lectures/qualite?du&au&typeDocument&moteur` (administrateur du
  cabinet) ; par moteur et version, et par type de pièce : lectures validées, champs lus, taux `MODIFIEE` /
  (`ACCEPTEE` + `MODIFIEE`), taux `AJOUTEE`, distance moyenne rapportée à la longueur (taux d'erreur par caractère
  approché), détail par champ. Une case de moins de 5 lectures dit « échantillon trop petit » au lieu du taux.

### 4. L'export consenti (STORY-1275, B) — le format, pas le dépôt

Les corrections restent dans le cabinet. Pour l'export, 1275 dépose un `lot-export@1` (`contrats-agent-v1.13`,
`lot-export.schema.json`, source `document`) depuis la route de la boucle locale, colonnes :
- `IDENTIFIANT` (pseudonyme salé par export) : `lectureId`, `pieceId`, `valideePar` ;
- `QUASI_IDENTIFIANT` (groupes de moins de k = 5 retirés) : `typeDocument`, `champ`, `moteur`, `versionMoteur`,
  `versionExtracteur`, mois de validation (jamais la date exacte) ;
- `VALEUR` : `statut`, `motif`, `ecart`, `longueurLue`, `confiance`, `page`, zone rapportée à la page (0..1) ;
  `valeurLue` et `valeurRetenue` (256 caractères au plus) **seulement pour un champ `non-personnel`**, ou pour un champ
  `selon-tiers` d'une personne morale avérée.
- **Ni image, ni texte complet de pièce, ni `brut`** ; un champ `personnel` (`dirigeant`, `adresse`) ne sort jamais
  qu'en statut et écart ; un champ `selon-tiers` d'une personne physique ou d'un tiers inconnu non plus (Q-D-64,
  tranché par Fable (PO délégué), 17/12).
- **Drapeau d'instance `EXPORT_VALEURS_TIERS`, coupé par défaut** : tant qu'il est coupé, aucun champ `selon-tiers` ne
  sort en valeur, même d'une personne morale avérée. Il ne s'ouvre qu'après l'avis d'un juriste (voir « À valider par
  un juriste »).
- **Retrait du consentement** : il arrête les exports à venir (la route ne rend plus rien pour la finalité retirée). Le
  sort des lots déjà déposés se traite dans 1275 (B).

### 5. Le lien avec `ia.proposition.decidee@1`

Le compte changé (imputation, 1279) et le lettrage refusé (1280) y sont déjà (`MODIFIEE` exige `valeurRetenue`, contrat
`contrats-ia-v2`). Cette story ne les recopie pas : elle couvre **ce que l'OCR a lu**, en amont de la proposition. La
boucle locale relie les deux par le `pieceId` (la ligne du brouillard issue d'une pièce porte son `pieceId`).

## Consommateurs (qui envoie la validation)

- **C — `dossier-service`** (jumelle : **STORY-1289**) : à la création du dossier (assistant « nouveau dossier », `ocr-profil`,
  `lecture-statuts`) et le panneau `dossier-lecture-statuts` : un envoi par pièce lue (`STATUTS`, `CARTE_CFE`) après
  l'enregistrement du dossier, champs repris seulement.
- **A — `balance-service` (l'Atelier)**, points d'accroche (demande 3 de A, vérifiés sur `origin/dev` `427e4b0`) :
  - `POST /api/v1/dossiers/:dossierId/pieces/ocr/:lotId/appliquer` (module `cahiers/pieces-ocr`, cahiers et dépenses de
    la balance) : **un envoi par pièce appliquée**, donc par `lectureId`. Les pièces écartées ne sont pas des
    corrections : rien n'est envoyé.
  - `POST /api/v1/dossiers/:dossierId/profil-societe/ocr/:extractionId/appliquer` et la route historique
    `POST /api/v1/profil-societe/ocr/:extractionId/appliquer` : l'`extractionId` de A réunit deux pièces (Statuts et
    CFE, chacune son `lectureId`) ; **seuls les champs retenus sont envoyés**, à chaque lecture dont le type porte le
    champ (D-1288-9).
  - **Balance de référence « OCR »** : aucune lecture de `document-service` derrière. Le PDF est refusé à l'import
    (`imports/fichier-tabulaire.ts` : « Le format PDF n'est pas encore pris en charge (OCR à venir) ») ; `source: 'ocr'`
    est l'étiquette du contrat canonique posée par le chemin des cahiers. Hors champ.
  - **Relevés de `rapprochement.service`** : lus depuis `tresorerie/releves`, import d'un fichier tabulaire selon un
    profil (`releve-parser.service.ts`), sans `document-service`. Hors champ jusqu'à un relevé lu par
    `document-service` (étape 1 du socle), qui ajoutera son type au fichier des champs.
- **D (plus tard)** : les lignes du brouillard issues des pièces, et l'inscription d'un lot de factures
  (`prospera-comptabilite-service`, `factures/lot-de-factures`, qui applique déjà les `corrections`) : un envoi par
  facture inscrite.
- KYC (`RCCM`, `CFE`) : la liste est publiée, aucun consommateur aujourd'hui.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — La lecture figée** : toute extraction (pièce, profil, KYC) crée sa lecture sous un `lectureId` publié dans
  son fait et sa réponse ; moteur, version du moteur, version de l'extracteur, et pour chaque champ la valeur lue, la
  zone, la page et la confiance. Le fichier `contrat/champs-lus.json` est vérifié par un test contre chaque parseur
  (aucun parseur ne lit un champ absent de la liste).
- **AC-2 — Statuts calculés par le serveur** : `ACCEPTEE`, `MODIFIEE`, `AJOUTEE`, `NON_RETENU` et l'écart sont calculés
  par `document-service` depuis la lecture figée ; un envoi qui porte une valeur lue, un statut ou un écart est refusé
  (`ENVOI_INVALIDE`, schéma fermé).
- **AC-3 — Idempotence** : sur `lectureId`. Même contenu (empreinte du corps canonique, champs triés) : aucune nouvelle
  écriture, événement acquitté. Contenu différent : rangé au journal des rejets (`LECTURE_DEJA_VALIDEE`), sans rien
  écraser.
- **AC-4 — Refus** : un `lectureId` inconnu ou d'un autre cabinet donne le **même** rejet (`LECTURE_INCONNUE`, aucune
  fuite) ; un `champ` hors de la liste du type : `CHAMP_INCONNU`, rien n'est écrit. Un refus d'événement
  est définitif (journal des rejets, métrique), jamais rejoué ; une panne passagère (base) est rejouée. Test de lecture
  croisée entre deux organisations.
- **AC-5 — Jamais bloquant** : le service qui valide n'attend pas `document-service` ; démontré par un test où
  `document-service` est arrêté : la validation passe, l'événement part plus tard.
- **AC-6 — Aucune donnée personnelle superflue** : on garde l'identifiant de l'utilisateur (ni nom, ni courriel), ni
  image, ni découpe d'image, ni texte complet de la pièce ; `brut` borné à 256 caractères ; le fait
  `document.lecture.corrigee@1` ne porte aucune valeur.
- **AC-7 — Conservation et effacement** (Q-D-63 et Q-D-64, tranchés par Fable (PO délégué), 17/12) :
  - les valeurs des champs `non-personnel` et `selon-tiers` (montants, dates, numéros, NIF, tiers, fournisseur) sont
    gardées **autant que la pièce** et effacées avec elle : aucune purge à échéance pour elles ;
  - la purge à échéance ne vise que les champs `personnel` (`dirigeant`, `adresse`) : `valeurLue`, `brut` et
    `valeurRetenue` effacés après une durée qui est un **paramètre d'instance** (`CORRECTIONS_PERSONNEL_DUREE_MOIS`,
    12 par défaut) ; statut, écart, moteur, type et champ restent pour la mesure ; tâche de purge quotidienne testée ;
  - la suppression d'une pièce efface ses lectures et corrections, et l'annonce à la boucle locale (D-1288-12) : après
    la destruction exécutée, la page suivante rend chaque `lectureId` effacé, et plus aucune de ses corrections, même
    en relisant depuis le début ;
  - **droit à l'effacement par tiers** : `POST /api/v1/lectures/effacements-tiers` (administrateur du cabinet ;
    `{ nif }` ou `{ nom }` normalisé) efface les valeurs des champs `personnel` et `selon-tiers` de toutes les lectures
    du cabinet où ce tiers est lu ou retenu ; statut et écart restent ; l'effacement est tracé (qui, quand, combien),
    sans recopier la valeur cherchée. Charge raisonnable : un index sur la valeur normalisée des champs `selon-tiers`
    et une route (D-1288-10).
- **AC-8 — Lecture pour la boucle locale** : la route `corrections` rend, au curseur, toutes les corrections du
  cabinet du jeton, sans trou ni doublon sur un rejeu ; bornée à l'organisation.
- **AC-9 — Mesure de la qualité par moteur** : la route `qualite` rend, par moteur et version et par type de pièce,
  le taux de champs modifiés, le taux de champs ajoutés et l'écart moyen, pour comparer Tesseract et PaddleOCR ; une
  case de moins de 5 lectures ne rend pas de taux. Valeurs attendues écrites dans les tests.

## Décisions retenues par défaut (contestables)

- **D-1288-1 — `lectureId` neuf par résultat** plutôt que l'identifiant d'extraction existant : une extraction profil
  de A réunit deux pièces, et une relecture doit se distinguer de la première.
- **D-1288-2 — L'événement d'abord** (demande 2 de A). La route HTTP prévue à côté est retirée (D-1288-26).
- **D-1288-3 — `NON_RETENU`** pour un champ lu que le comptable n'a pas repris : gardé, hors taux de modification.
- **D-1288-4 — La comparaison passe par le normaliseur du champ** (le même que l'extracteur) ; la valeur retenue
  brute est gardée à côté de sa forme normalisée.
- **D-1288-5 — Un envoi refusé est refusé en entier** (pas d'enregistrement partiel).
- **D-1288-6 — Le fait `document.lecture.corrigee@1` ne porte pas de valeurs** ; les valeurs se lisent par la route de
  la boucle locale, jeton de service, dans le cabinet.
- **D-1288-7 — Le dépôt du lot d'export est fait par 1275 (B)**, pas par `document-service` : ce service n'a pas accès
  à la file `<echange>/exports/` ; il fournit le format et la route.
- **D-1288-8 — Seuil d'affichage de la mesure : 5 lectures** par case (même k que l'export).
- **D-1288-9 — Profil de A** : un champ retenu est envoyé à chaque lecture de l'extraction dont le type porte ce champ
  (`raisonSociale`, `dateCreation` sur Statuts et CFE) ; chaque lecture reçoit son statut.
- **D-1288-10 — L'effacement par tiers est dans cette story** (remarque de Fable du 17/12) : la charge reste
  raisonnable (un index, une route, un test) ; aucune story de suite.
- **D-1288-11 — La personne morale avérée** se lit sur `formeJuridiqueTiers` envoyé par le service qui valide (ou sur
  `formeJuridique` retenue des Statuts) ; sans forme connue, le tiers est présumé personne physique.
- **D-1288-12 — L'effacement d'une pièce s'annonce par la même route** (24/12, demande de B, STORY-1274). `ged.destruction.changed@1`
  ne suffit pas : il porte le nombre de pièces, pas leurs identifiants, et `prospera-ia-service` ne connaît que `lectureId`.
  - À l'exécution de la destruction, dans la transaction qui marque les pièces, chaque lecture d'une pièce détruite devient une
    ligne `{ organisationId, lectureId, effaceeLe }`, sans pièce, sans champ et sans valeur ; elle prend un rang neuf au curseur.
  - Un seul curseur pour les corrections et les effacements : un effacement ne passe jamais avant une correction de la même
    lecture. Une correction enregistrée après l'effacement est refusée.
  - **Garantie 1, le rang suit l'ordre des validations en base** (demande de A, 24/12, ia #49), pas l'ordre des créations : un
    effacement encore en cours d'écriture ne doit jamais apparaître derrière un curseur déjà rendu. Le rang vient d'un compteur par
    organisation, augmenté **dans la même transaction** que la correction ou l'effacement : deux écritures du même cabinet se
    suivent, la seconde rejoue avec un rang plus grand. Ni date, ni `ObjectId`, ni compteur pris hors transaction. Lecture en
    `majority`.
  - **Garantie 2, une correction d'une lecture effacée n'est plus jamais servie** après son effacement, même en relisant depuis le
    début : ia ne garde pas trace des lectures effacées, il la reprendrait. Les corrections partent dans la transaction de
    l'effacement, et l'enregistrement d'une correction relit l'effacement après avoir pris son rang.
  - Tests, sur une vraie base : deux transactions croisées (la première ouverte valide en dernier) et une lecture entre les deux,
    rien n'est sauté ; une correction et un effacement simultanés de la même lecture, aucune correction servie ensuite.
  - `prospera-ia-service` supprime toutes ses lignes `(organisationId, lectureId, *)`, puis seulement garde le curseur : un rejeu ne
    change rien. Il applique `effacements` **après** `corrections` d'une même page.
  - **Ne pas remplir `IA_CORRECTIONS_URL`, `IA_JETONS_URL` et `IA_JETON_SERVICE`** avant que les deux côtés soient en place.
  - L'effacement par tiers (D-1288-10) n'est pas annoncé : il n'efface que des valeurs, et ia n'en garde aucune.

## Décisions d'écriture (25/12, relais de A)

- **D-1288-13 — Lecture en échec** (révisée le 26/12) : les champs rendus y sont figés comme les autres. Une lecture sous le
  seuil publie ses champs, et `balance-service` les propose au comptable : statuts du dossier, création d'un dossier, import
  de cahier par photos. Les taire aurait compté `AJOUTEE` une valeur acceptée ou corrigée, et caché à la mesure les plus
  mauvaises lectures. Seule une lecture sans aucun champ donne tout en `AJOUTEE`. (Première écriture, fausse : « le comptable
  n'a rien vu ».)
- **D-1288-14 — Pièce au fichier introuvable** : pas d'empreinte, donc pas de lecture ni de `lectureId`. Aucune destruction ne
  saurait la retrouver.
- **D-1288-15 — Le fait `document.lecture.corrigee@1` tait la différence d'un montant** : sur un montant lu « 0 », elle est le
  montant. La route `corrections` la garde.
- **D-1288-16 — Moteur `inconnu`, version `inconnue`** quand rien n'est rendu : ia attend des chaînes non vides. Une lecture KYC
  n'a ni zone ni page.
- **D-1288-17 — L'empreinte d'un envoi part avec la première valeur effacée** : elle permettrait de retrouver la valeur par
  essais. Un rejeu est alors acquitté sans rien réécrire.
- **D-1288-18 — Une lecture purgée, ou dont un tiers est effacé, reste fermée** : une valeur reçue ensuite pour ces champs donne
  son statut, jamais sa valeur.
- **D-1288-19 — La durée de garde se compte depuis la date de lecture**, validée ou non.
- **D-1288-20 — L'effacement par tiers cherche le nom ou le numéro entier**, normalisé, dirigeant compris, jamais l'adresse.
  La trace est posée avant la première valeur effacée et close à la fin : un effacement interrompu se voit.
- **D-1288-21 — Une lecture sans dossier connu part avec la pièce** : dans le doute, la donnée s'efface.
- **D-1288-22 — Les formes admises** ajoutent `SCI`, `SCOOP` et `SARLU` aux exemples du §2 ; une forme hors liste fait refuser
  l'envoi entier.
- **D-1288-23 — La forme normalisée d'une valeur retenue n'est pas gardée** (écart avec D-1288-4) : elle se recalcule, et une
  copie de moins est à effacer.
- **D-1288-24 — Pas de métrique des rejets** (écart avec AC-4) : le service n'expose aucune métrique. Le journal
  `lectures_rejets` et une ligne d'avertissement sans valeur en tiennent lieu.
- **D-1288-25 — La zone reste en pixels** : la taille de la page n'est pas figée. 1275 omet la zone, ou demande la taille.
- **D-1288-26 — Une validation n'entre que par `document.lecture.validee`** (B et D, 25/12). Balance, dossier et comptabilité
  ont une outbox : la route `PUT …/validation` et les identités `BALANCE`, `DOSSIER` et `COMPTABILITE` sont retirées, dans un
  commit à part (`53993df`), facile à annuler. Les codes `ENVOI_INVALIDE`, `LECTURE_INCONNUE`, `LECTURE_DEJA_VALIDEE` et
  `CHAMP_INCONNU` ne sont plus que ceux du journal `lectures_rejets`.
- **D-1288-27 — Le jeton de service, tel qu'auth l'émet** (B, 25/12) : RS256, `sub` exactement `service:` suivi de l'identité en
  minuscules (`service:ia`), `identite`, `organisationId`, ni rôle ni permission. Toute autre combinaison : 401
  `JETON_DE_SERVICE_INVALIDE`. La route `corrections` s'ouvre à `IA` seule.
- **D-1288-28 — Limite connue : la lecture d'une pièce comptable ne se relance pas.** Redéposer la même pièce rend la lecture
  existante ; seul un dépôt dans un autre lot en crée une neuve. Si une pièce perd sa lecture avec son double (point 5), ses
  champs restent affichés, mais sa correction n'est plus enregistrée. La relance est renvoyée à **STORY-1371** (effacement).
  D'ici là, aucun écran ne propose de relancer la lecture.

### Points tranchés le 25/12

1. **Oui** : auth crée une identité `IA` neuve (B). Tant qu'elle n'est pas livrée, ia n'obtient pas de jeton.
2. **Non** : ni `BALANCE`, ni `DOSSIER`, ni `COMPTABILITE` (D-1288-26).
3. **STORY-1371**, exigée avant le premier client réel ; elle ne bloque pas la fusion de 1288 (Fable). Après une purge ou un effacement par tiers, les mêmes valeurs restent dans
   `piece_extractions`, `profil_extractions`, `document_extractions`, dans l'outbox et dans le fichier de la pièce. Cette story
   n'efface que les lectures : d'ici STORY-1371, aucun écran ne dit « effacé » sans cette réserve.
4. **Une lecture KYC n'est effacée par aucune destruction** : la GED ne détruit pas ces pièces. STORY-1371 la traite en premier.
5. Deux pièces aux octets identiques dans un même dossier partagent leur empreinte : détruire l'une efface les lectures des
   deux. **Accepté** par Fable, à condition que la pièce restante puisse se relire sur demande et que l'écran le dise. Cette
   condition n'est pas remplie aujourd'hui (D-1288-28) : STORY-1371.

### Preuves au 25/12

- Joué avec l'outil léger (ni types, ni base) : tests unitaires du module, des gardes, des extractions et de la destruction, e2e
  à jetons RS256, 52 cassures volontaires toutes attrapées.
- En file : `tsc`, eslint, suite complète, e2e, build. **À jouer à la passe Docker** : `test/mongo/corrections.mongo.spec.ts`
  (les deux garanties de D-1288-12) et `test/mongo/corrections-kafka.mongo.spec.ts` (livraison répétée, rejet qui ne bloque
  pas, panne puis relecture, rejeu après destruction). Une seule commande, `npx jest --ci --runInBand --config
  test/jest-mongo.json`, avec `MONGODB_URI_TEST` et `PILE_KAFKA`.
- Reste chez les autres : l'envoi de `document.lecture.validee` par balance, dossier (1289) et comptabilité.

## Questions au PO — tranchées par Fable (PO délégué), 17/12

- **Q-D-63 — Durée de conservation** — **modifié**, tranché par Fable (PO délégué), 17/12. Défaut d'origine : 24 mois
  pour toutes les valeurs. **Choix** : les valeurs des champs non personnels (montants, dates, numéros, NIF de société)
  sont gardées autant que la pièce et effacées avec elle, plus de purge à 24 mois pour elles ; la purge ne vise que
  les champs `personnel`, sa durée est un paramètre d'instance (AC-7).
- **Q-D-64 — Valeur lue d'un champ à donnée personnelle** — **modifié**, tranché par Fable (PO délégué), 17/12.
  Défaut d'origine : `dirigeant`, `adresse`, `tiers`, `fournisseur` tous personnels, 12 mois, jamais exportés.
  **Choix** : `dirigeant` et `adresse` restent `personnel` (12 mois sur l'instance, jamais exportés) ; `tiers` et
  `fournisseur` sortent de la liste fixe, gardés sur l'instance comme les autres valeurs ; à l'export, leur valeur ne
  sort que si le tiers est une personne morale avérée (forme juridique connue, hors entreprise individuelle), sinon
  seuls le statut et l'écart sortent ; cette sortie reste coupée par un drapeau (`EXPORT_VALEURS_TIERS`) jusqu'à l'avis
  d'un juriste. **Remarque intégrée** : la marque dépend de la nature du tiers, pas seulement du nom du champ (la
  dénomination et le RCCM d'une entreprise individuelle sont personnels) ; dans le doute, le champ est personnel
  (nature `selon-tiers`, §1).
- **Q-D-65 — `NON_RETENU`** — **confirmé**, tranché par Fable (PO délégué), 17/12 : compté à part, et ne sert jamais
  d'étiquette négative (`etiquette: false`, §3).
- **Q-D-66 — Boucle locale sans consentement** — **confirmé**, tranché par Fable (PO délégué), 17/12, à trois
  conditions : une mention dans le contrat et dans la notice d'information ; des données bornées à l'organisation ;
  l'effacement avec la pièce (§3, AC-7, AC-8). Seul l'export (1275) exige le consentement du registre ; son retrait
  arrête les exports à venir, le sort des lots déjà déposés se traite dans 1275 (B).

## À valider par un juriste avant d'activer l'export

- Les formalités auprès de l'IPDCP (Instance de protection des données à caractère personnel, Togo) pour ce
  traitement et pour l'export.
- La qualification de « personne morale » retenue (forme juridique connue, hors entreprise individuelle) et la liste
  des natures `selon-tiers`.
- Jusque-là, `EXPORT_VALEURS_TIERS` reste coupé.

## Preuves attendues

- Tests unitaires : calcul des statuts et de l'écart par normaliseur (dates, montants, texte, identifiants), nature
  `selon-tiers` (personne morale avérée, `EI`, forme absente), drapeau `EXPORT_VALEURS_TIERS`, effacement par tiers,
  idempotence (même corps, corps différent), refus (inconnu, autre cabinet, champ hors liste), purge, mesure (valeurs
  attendues écrites) ; mutations sur la logique neuve ; `tsc`, lint des fichiers touchés.
- Test du fichier des champs contre les parseurs ; compatibilité des faits `document.piece.extrait` et
  `document.profil.extrait` (champs ajoutés facultatifs).
- Sous le verrou : e2e MongoDB et Kafka réels (Node 24) : extraction → `lectureId` → validation par événement et par
  route → rejeu → lecture croisée entre deux organisations → mesure.
