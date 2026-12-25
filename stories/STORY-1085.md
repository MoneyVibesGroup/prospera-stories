# STORY-1085 : Ce que la banque exige, et ce qu'il manque

Status: done — **livrée le 2026-12-01** (groupe C, lot 8, n° 11) : `prospera-bilan-service` #205 (`dev` `174d6bb`) ;
contrat annoncé avant le code (#1196) — **fiche écrite le 2026-12-01** juste avant le code ; « ⚠ Contrats » du journal de C. La story n'avait pas de fiche : sa source est son bloc de
`epics-services-cabinet-2026-11-18.md` (AC-1 → AC-5, amendement du 21/11 AC-6 → AC-14).

**Service :** `prospera-bilan-service`, module `financement` (dossier de C) ; lit les pièces du dossier client dans
`document-service` · **Points :** 8 · **Épic :** EPIC-266 (FR-2, FR-17)
**Dépend de :** STORY-1104 (contrat des documents, pro forma), STORY-1105 (banques, relation, profil), STORY-1109 (documents
générés), STORY-1110 (plan mensuel), STORY-1111 (crédibilité, « à justifier ») ; référentiel : **D-L8-3** (version 1 publiée par C).
**Débloque :** STORY-1086 (le dossier assemblé, un par banque), FE-153 (l'écran des pièces), AP-50 (la console lira puis
remplacera la version 1).
**Écran :** FE-153 (étape 3 « Les pièces » de FE-140). **Suite :** STORY-1086.

---

## Pourquoi

Le cabinet ne sait pas, avant d'aller à la banque, ce qu'elle va exiger ni ce qui manque au dossier. Les pièces varient
selon le profil de l'entreprise (établie ou jeune) et selon la relation avec chaque banque (déjà client ou nouveau client).
Une bonne part des pièces est **déjà dans Prospera** (statuts, carte fiscale, états validés, emprunts, projection, documents
générés) : il ne faut pas les redemander.

## Ce qui est attendu

1. Pour chaque banque du dossier, la liste des exigences du référentiel (version gardée par la banque), avec un statut et,
   pour une pièce fournie, de quoi la voir ; pour une pièce manquante, l'action proposée.
2. `PRET` refusé tant qu'une exigence bloquante manque ou a expiré, avec la liste par banque.
3. Le message prêt à envoyer au client (WhatsApp ou e-mail), banque par banque, les pièces communes une seule fois ; la
   demande enregistrée.
4. La **version 1 « banque générique UEMOA »** du référentiel des exigences bancaires, publiée comme donnée datée de bilan,
   lue par un port que AP-50 alimentera (D-L8-3).

## Critères d'acceptation (épic, AC-1 → AC-14)

Repris tels quels de `epics-services-cabinet-2026-11-18.md` (bloc STORY-1085, amendement du 21/11). Le jeu d'essai d'AC-10
est le tableau `attendu` de `#finPiecesData` du prototype du cabinet : sept cas, écrits en dur dans le test.

| Cas | Total | Fournies | Manquantes | Expirées | Sans objet | Bloquantes | À fournir par banque (BOA / Orabank / Ecobank) |
|---|--:|--:|--:|--:|--:|--:|---|
| établie, relations mixtes, incomplet | 27 | 10 | 13 | 1 | 3 | 11 | 13 / 10 / 13 |
| établie, relations mixtes, complet | 27 | 24 | 0 | 0 | 3 | 0 | 0 / 0 / 0 |
| jeune, relations mixtes, incomplet | 23 | 7 | 14 | 1 | 1 | 13 | 14 / 11 / 14 |
| établie, nouveau partout, incomplet | 27 | 10 | 13 | 1 | 3 | 11 | 13 / 14 / 13 |
| établie, déjà client partout, incomplet | 27 | 6 | 9 | 1 | 11 | 8 | 9 / 10 / 9 |
| établie, pro forma expiré, complet | 27 | 23 | 0 | 1 | 3 | 1 | 1 / 1 / 1 |
| établie, crédit de trésorerie, incomplet | 27 | 9 | 13 | 1 | 4 | 11 | 13 / 10 / 13 |

## Décisions retenues par défaut (contestables) — groupe C, 2026-12-01, avant le code

- **D-1085-1 — La version 1 du référentiel (D-L8-3).** Famille `exigences-bancaires-uemoa`, version **`1.0`**, date d'effet
  **2026-12-01**, publiée par C dans bilan (`src/modules/financement/exigences/referentiel-v1.ts`, une donnée, pas du code
  de calcul), marquée **`[ASSUMPTION]` « à relire par une banque avant la première vente »** (`aRelire: true`, la mention
  est rendue avec chaque lecture). Contenu : les **32 exigences** du prototype du cabinet (FE-140, maquette validée le 21/11),
  en cinq groupes (`ENTREPRISE`, `COMPTES`, `DIRIGEANTS`, `PROJET`, `RELATION`), quatre banques : `UEMOA_GENERIQUE`
  (les 32, repli de toute banque inconnue du référentiel), `BOA-TG` (31 : sans attestation CNSS), `ORABANK-TG` (32),
  `ECOBANK-TG` (31 : sans déclaration de patrimoine) ; les décotes des garanties et les seuils de la console (AP-50 §4, §5)
  y sont publiés comme données, **non lus par cette story** (1106 et 1111 gardent leurs constantes jusqu'à la story qui
  les fera lire). Libellés génériques : « exercice N-1 » se rend avec l'année (exercice de référence du dossier, N-2 =
  référence − 1, N-3 = référence − 2 ; AP-50 écart 4).
- **D-1085-2 — Le port.** `SourceDesExigencesBancaires` : `enVigueur(jour)` (la version dont la date d'effet est la plus
  récente au plus tard ce jour) et `lire(version)` (`null` si inconnue). Adaptateur livré : `ExigencesPublieesParBilan`
  (les versions écrites dans bilan, la 1.0 seule). AP-50 fournira l'adaptateur qui lit la console (catalogue, B) sans
  toucher au calcul.
- **D-1085-3 — La version gardée par chaque banque (AC-5, D-1105-9).** Une banque **ajoutée** sans `versionReferentiel`
  prend la version en vigueur à son ajout ; elle ne change plus ensuite (D-1105-9 tient). Une banque ajoutée **avant 1085**
  (`versionReferentiel: null`) se lit avec la **1.0** (la seule publiée ; rien n'est réécrit, aucune migration). Une
  version inconnue de la source ⇒ `422 REFERENTIEL_INTROUVABLE` (`details.banqueId`, `details.version`) à la lecture des
  exigences ; un code de banque absent du référentiel ⇒ la banque générique.
- **D-1085-4 — Une exigence du référentiel** : `code` (`[A-Z][A-Z0-9_]+`), `groupe`, `libelle`, `bloquante`, `profils`
  (`TOUS`, `ETABLIE`, `JEUNE`), `regles` par relation (`NOUVEAU_CLIENT`, `CLIENT_MOUVEMENTE` → `REQUISE`,
  `DEJA_A_LA_BANQUE`, `FOURNIE_PAR_LA_BANQUE`, `SANS_OBJET`), `condition` (`TOUJOURS`, `SI_MATERIEL`,
  `SI_CA_A_JUSTIFIER`, `SI_DISPONIBLE`), `validiteMois` (3 : extrait RCCM, attestation de régularité fiscale, attestation
  CNSS, justificatif de domicile ; `null` sinon), `sansObjetSaisissable`. **Réponse à A (30/11, point 1)** : `SI_MATERIEL`
  (pro forma) et `SI_CA_A_JUSTIFIER` (contrats) sont confirmées ; `SI_JEUNE_SOCIETE` devient **`SI_DISPONIBLE`** (les
  états des exercices clos d'une jeune société, le plan d'affaires d'une société établie : fournis si Prospera les a,
  sans objet sinon — le profil, lui, est déjà porté par `profils`).
- **D-1085-5 — Le calcul, par exigence et par banque** (pur, `exigences/exigences.ts`) : (1) profil différent ⇒ absente ;
  (2) règle de la relation autre que `REQUISE` ⇒ `DEJA_A_LA_BANQUE`, `FOURNIE_PAR_LA_BANQUE` ou `SANS_OBJET` (motif de la
  relation) ; (3) condition non remplie ⇒ `SANS_OBJET` (motif de la règle : crédit de trésorerie, aucune hypothèse « à
  justifier », pièce que Prospera n'a pas) ; (4) reconnaissance ⇒ `FOURNIE` (source, `voir`), `EXPIREE` (date du document
  + validité < jour, ou pro forma dont la validité est passée) ou `MANQUANTE` (action) ; (5) un **sans objet saisi** par le
  cabinet l'emporte sur `MANQUANTE` et `EXPIREE`, jamais sur `FOURNIE`. **Vue « toutes les banques »** : une exigence
  qu'aucune banque ne requiert est `SANS_OBJET` ; sinon le pire statut des banques qui la requièrent (`MANQUANTE` >
  `EXPIREE` > `FOURNIE`). Compteurs : `fournies`, `manquantes`, `expirees`, `sansObjet` (dont « déjà à la banque » et
  « fournie par la banque »), `bloquantes` (manquantes ou expirées bloquantes) ; par banque, `aFournir` (manquantes et
  expirées) et `bloquantes`.
- **D-1085-6 — La reconnaissance** (table de bilan, par code ; un code neuf de la console se reconnaît par dépôt) :
  - **pièces du dossier client** (`document-service`, `GET /api/v1/dossiers/{id}/pieces`, jeton du membre relayé) : type
    `STATUTS` ⇒ « Statuts à jour », `CARTE_CFE` ⇒ « Carte d'immatriculation fiscale (NIF) » — **par référence** (AC-2 :
    aucun nouveau dépôt, `voir` = la pièce de document-service) ; document-service injoignable ⇒ ces deux pièces restent
    reconnaissables par un dépôt, la réponse le dit (`piecesDuDossier: 'INDISPONIBLES'`), rien n'est supposé fourni ;
  - **dépôt** sur la cible `PIECE_EXIGENCE` (contrat de 1104, `cibleId` = le code ; `CODE:banqueId` pour la lettre de
    demande et l'engagement de domiciliation, une par banque) : toutes les autres pièces à déposer, dont les **versions
    signées** de la décision des associés, des lettres et de l'engagement (D-1109-6 : la pièce signée est le dépôt) ;
  - **exercices validés** (jeux d'états `VALIDE` ou `DEPOSE`, AC-3) : états N-1, N-2, N-3 ; absent ⇒ `MANQUANTE`,
    `IMPORTER_EXERCICE` ; un dépôt ne remplace pas un exercice validé ;
  - **emprunts** (1084) : le tableau des dettes est toujours fourni (repris des emprunts, `voir` = `EMPRUNTS`) ;
  - **scénario retenu** (1111) : le prévisionnel ; absent ⇒ `OUVRIR_EDITEUR` ;
  - **plan mensuel exporté** (1110, document `PIECE_EXIGENCE` / `PLAN_TRESORERIE_MENSUEL`) ; absent ⇒ `GENERER` ;
  - **documents générés validés** (1109) : note de présentation, plan d'affaires ; généré non validé ⇒ `OUVRIR_EDITEUR`,
    pas généré ⇒ `GENERER` ;
  - **pro forma** (1104) : tous rangés avec leur pièce et valides ⇒ `FOURNIE` ; un expiré ⇒ `EXPIREE` ; aucun, ou sans
    pièce ⇒ `MANQUANTE`, `DEPOSER` ;
  - actions des pièces générées par 1109 et pas encore signées : `GENERER` tant que le document n'existe pas, `DEPOSER`
    ensuite (la version signée). Les pièces que 1109 ne génère pas (patrimoine, CV, formulaires de la banque, bilan
    d'ouverture) : `DEPOSER` (D-1109-1 : leur bouton « Générer » reste inerte).
- **D-1085-7 — La date d'un document et sa validité (AC-8).** Le dépôt sur `PIECE_EXIGENCE` accepte un champ de
  formulaire facultatif **`dateDocument`** (`AAAA-MM-JJ`, pas après aujourd'hui ; sinon `400`) : la date portée par la
  pièce (l'attestation CNSS du 18/10/2025). Absent : la date du dépôt *(remplacé le 2026-12-23 par **D-1085-19** : une pièce à durée de validité exige sa date)*. Expiration = date + `validiteMois` mois (fin de mois
  bornée) ; `EXPIREE` si elle est passée ; `validiteJusquau` est publié. La date se range sur le document ; la réponse du
  dépôt ne change pas (elle se lit dans la source de l'exigence) *(depuis D-1085-23, elle la rend)*.
- **D-1085-8 — Le sans objet saisi (AC-7, AC-14).** `PUT …/exigences/{code}/sans-objet` `{ motif }` (10 à 300 caractères,
  sinon `422 MOTIF_REQUIS`) pose le motif pour **toutes les banques** du dossier ; `DELETE` le retire (204). Seule une
  exigence `sansObjetSaisissable` l'accepte (v1 : les exigences non bloquantes et la déclaration de patrimoine de la
  caution, qui n'existe pas sans caution) ; sinon `422 SANS_OBJET_INTERDIT`. Un code absent des versions du dossier :
  `404 EXIGENCE_INTROUVABLE`. Brouillon seul (`409 DOSSIER_FINANCEMENT_NON_MODIFIABLE`). *(Auteur et date servis : D-1085-23.)*
- **D-1085-9 — La demande au client (AC-11).** `GET …/demandes-pieces/message?canal=WHATSAPP|EMAIL` rend le texte prêt :
  *(texte regroupé et demande d'une seule banque : D-1085-21, D-1085-24)* les pièces manquantes ou expirées dont l'action est `DEPOSER` (ce que le client doit remettre ; ce que le cabinet génère
  ou importe n'y est pas), d'abord celles que **toutes** les banques attendent (une seule fois), puis banque par banque ;
  l'e-mail porte un objet. `POST …/demandes-pieces` `{ canal }` l'enregistre (canal, date, auteur, pièces, texte ; 201) ;
  rien à demander ⇒ `422 AUCUNE_PIECE_A_DEMANDER`. Les demandes se relisent dans `GET …/exigences` (`demandes`, la plus
  récente d'abord, 50 gardées). **Aucun envoi par le serveur dans cette story**, ni WhatsApp ni e-mail : `notification-service`
  (à D) n'a pas d'envoi pour un service ; l'écran ouvre le lien WhatsApp ou le client de messagerie (`envoi:
  'PAR_LE_CABINET'`). → D (ouverte, après le lot 8) : l'e-mail de la demande par un fait de bilan.
- **D-1085-10 — `PRET` (AC-4, AC-7).** `BROUILLON` → `PRET` refuse `409 EXIGENCES_BANCAIRES_INCOMPLETES` (après
  `PROJET_INCOMPLET` et `AUCUNE_BANQUE`) ; `details.banques[]` = `{ banqueId, libelle, exigences: [{ code, libelle,
  statut }] }`, les seules bloquantes manquantes ou expirées. La garde s'inscrit auprès du service du dossier par un
  registre (aucune dépendance circulaire) ; un montage sans le module des exigences n'a pas la garde (tests de 1083 → 1109
  inchangés).
- **D-1085-11 — La lettre de demande (remplace D-1109-24).** Ses pièces jointes sont les exigences **de sa banque** qui
  sont à fournir (`FOURNIE`, `MANQUANTE` ou `EXPIREE` pour elle), hors la lettre elle-même, dans l'ordre du référentiel.
  Sans le module des exigences (montage de test), l'ancienne liste reste.
- **D-1085-12 — Le stockage.** Le dossier de financement porte `exigences` (`sansObjet[]`, `demandes[]`) sous un
  compteur `revisionExigences` (deux saisies en même temps : `409 CONFLIT_CONCURRENT`). Aucune collection neuve, **aucune
  migration** (absent ⇒ vide).
- **D-1085-13 — Le contrat.** Routes (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes,
  portée et droits que 1083) : `GET /exigences?banqueId=` et `GET /demandes-pieces/message?canal=` (consulter, lecture
  seule) ; `PUT` et `DELETE /exigences/{code}/sans-objet`, `POST /demandes-pieces` (préparer, brouillon). Changements :
  `POST …/documents` sert la cible `PIECE_EXIGENCE` (et `dateDocument`) ; `cibleId` accepte un code (`CODE` ou
  `CODE:<id>`) en plus d'un identifiant ; une banque ajoutée garde la version en vigueur ; le refus de `PRET`. Refus neufs :
  404 `EXIGENCE_INTROUVABLE`, `BANQUE_INTROUVABLE` (`?banqueId=` d'une autre demande) ; 409
  `EXIGENCES_BANCAIRES_INCOMPLETES` ; 422 `MOTIF_REQUIS` (code déjà connu depuis 1105, repris), `SANS_OBJET_INTERDIT`,
  `REFERENTIEL_INTROUVABLE`, `AUCUNE_PIECE_A_DEMANDER`. Piste : `FINANCEMENT_MODIFIE`, `projet: 'EXIGENCES'`, gestes `SANS_OBJET`,
  `SANS_OBJET_RETIRE`, `DEMANDE_PIECES`. Manifeste M49 **0.9.0** : deux lectures dans `routesLectureSeule`, **aucun droit
  neuf, aucun fait**.

## Le référentiel, version 1.0 (`[ASSUMPTION]`, à relire par une banque)

| Code | Groupe | Bloq. | Profil | Nouveau client | Déjà client | Condition | Validité | Banques |
|---|---|:-:|---|---|---|---|:-:|---|
| `STATUTS` | entreprise | oui | tous | requise | déjà à la banque | — | — | toutes |
| `EXTRAIT_RCCM` | entreprise | oui | tous | requise | déjà à la banque | — | 3 mois | toutes |
| `CARTE_NIF` | entreprise | oui | tous | requise | déjà à la banque | — | — | toutes |
| `DECISION_ASSOCIES` | entreprise | oui | tous | requise | requise | — | — | toutes |
| `ATTESTATION_REGULARITE_FISCALE` | entreprise | oui | tous | requise | requise | — | 3 mois | toutes |
| `ATTESTATION_CNSS` | entreprise | non | tous | requise | requise | — | 3 mois | Orabank, Ecobank, générique |
| `ETATS_FINANCIERS_N1`, `_N2`, `_N3` | comptes | oui | établie | requise | requise | — | — | toutes |
| `ACCUSE_DSF_N2` | comptes | oui | établie | requise | requise | — | — | toutes |
| `ACCUSE_DSF_N1` | comptes | non | établie | requise | requise | — | — | toutes |
| `RAPPORT_CAC` | comptes | non | établie | requise | requise | — | — | toutes |
| `ETATS_FINANCIERS_CLOS` | comptes | non | jeune | requise | requise | si disponible | — | toutes |
| `BILAN_OUVERTURE` | comptes | oui | jeune | requise | requise | — | — | toutes |
| `RELEVES_BANCAIRES` | comptes | oui | tous | requise | fournie par la banque | — | — | toutes |
| `TABLEAU_DETTES` | comptes | oui | tous | requise | requise | — | — | toutes |
| `PIECE_IDENTITE_GERANT` | dirigeants | oui | tous | requise | déjà à la banque | — | — | toutes |
| `JUSTIFICATIF_DOMICILE_GERANT` | dirigeants | oui | tous | requise | déjà à la banque | — | 3 mois | toutes |
| `DECLARATION_PATRIMOINE_CAUTION` | dirigeants | oui | tous | requise | requise | — | — | BOA, Orabank, générique |
| `CV_PROMOTEUR` | dirigeants | oui | jeune | requise | requise | — | — | toutes |
| `LETTRE_DEMANDE` | projet | oui | tous | requise | requise | — | — | toutes |
| `LETTRE_AFFIRMATION` | projet | oui | tous | requise | requise | — | — | toutes |
| `CONTRATS_CLIENTS` | projet | oui | tous | requise | requise | si CA à justifier | — | toutes |
| `PROFORMA_MATERIEL` | projet | oui | tous | requise | requise | si matériel | — | toutes |
| `NOTE_PRESENTATION` | projet | oui | établie | requise | requise | — | — | toutes |
| `PREVISIONNEL` | projet | oui | tous | requise | requise | — | — | toutes |
| `PLAN_TRESORERIE_MENSUEL_ETABLIE` | projet | non | établie | requise | requise | — | — | toutes |
| `PLAN_TRESORERIE_MENSUEL_JEUNE` | projet | oui | jeune | requise | requise | — | — | toutes |
| `PLAN_AFFAIRES_ETABLIE` | projet | non | établie | requise | requise | si disponible | — | toutes |
| `PLAN_AFFAIRES_JEUNE` | projet | oui | jeune | requise | requise | — | — | toutes |
| `DOSSIER_OUVERTURE_COMPTE` | relation | oui | tous | requise | sans objet | — | — | toutes |
| `ENGAGEMENT_DOMICILIATION` | relation | non | tous | requise | sans objet | — | — | toutes |

27 exigences pour une société établie, 23 pour une jeune société. Décotes (hypothèque 30 %, gage 40 %, fonds de commerce
50 %, dépôt à terme, fonds de garantie et assurance 0 %, autre 30 %, caution : formule du patrimoine) et seuils (couverture
1,20, endettement 1, autonomie 33 %, 3 exercices, apport 20 à 30 % / 30 à 40 %, couverture des garanties 100 % / 150 %,
taux indicatif 12 %, assurance 0,30 %, marge brute 25 %) : ceux d'AP-50.

## Livraison (2026-12-01) — groupe C, lot 8, n° 11

- **Code** : `prospera-bilan-service` #205, fusionnée en rebase (`dev` `174d6bb`, départ `487d70c`). Dossier de C
  `modules/financement` : `exigences/` (référentiel et sa version 1.0, reconnaissance, calcul pur, ports, service),
  `FinancementExigencesController`, DTO ; `documents-financement.service` (cible `PIECE_EXIGENCE`, `dateDocument`),
  `financement.service` (garde de `PRET`, version gardée à l'ajout d'une banque), lettre de demande (`redaction/`).
  Fichiers communs annoncés (D-L8-1) : copie du manifeste 0.9.0 et `ORIGINE.json`, comptes de contrôleurs gardés.
- **D-1085-14 — Avant toute date d'effet** (horloge en retard sur la date d'effet), la source rend la **première** version,
  jamais une version programmée ; la 1.0 prend effet le 2026-12-01.
- **D-1085-15 — Les comptes de contrôleurs** : quatre nombres d'un seul fait (le contrôleur neuf) : 33 gardés et 21 hors
  consolidation (`test/bilan-dossier-portee-collaborateur.e2e-spec.ts`), 38 et 33 nichés
  (`dossier-scope.invariant.spec.ts`) ; l'annonce en citait deux.
- **D-1085-16 — Le formulaire d'ouverture de compte** se dépose (D-1109-1 : rien ne le génère) : il figure donc dans le
  message au client.
- **D-1085-17 — L'étiquette chez document-service** : D n'admet pas « : » dans `cibleId` (`[A-Za-z0-9_-]{1,64}`) ; une pièce
  « par banque » (`CODE:<banqueId>` dans bilan) s'y range sous `CODE-<banqueId>`. Relevé par la pile grp-c réelle (le
  dépôt de la lettre signée échouait), corrigé et rejoué ; la cible publiée par bilan ne change pas.
- **Preuves** :
  - unitaires neufs : `exigences.spec.ts` (les sept cas d'AC-10 écrits en dur, 35 tests) et `ports.spec.ts` (6) ;
  - e2e neuf `test/financement-exigences.e2e-spec.ts` : 15 tests (référentiel et version gardée, statuts, dépôts et validité, cibles refusées, lettre par banque, vue d’une banque, sans objet, droits, message et demande, PRET refusé puis accepté, lettre de demande, OpenAPI) ;
  - Node 24 (image `verification` de la branche) : e2e 52 suites (3 951) sur `aeb380b`, puis 5 suites rejouées sur `a8fc958` (824) ; unitaires 1/2 200 suites (7 943 réussis, 6 sautés), 2/2 200 suites (5 485 réussis, 3 sautés) ; invariant de portée 7/7 ;
  - mutations : 53/53 tuées (51 de la passe, dont une survivante tuée par un test ajouté, plus l’étiquette de D-1085-17) ;
  - **pile grp-c avec bilan et VRAI document-service (95a9466)** : 26/26 contrôles OK (statuts lus chez D avec le jeton du membre, dépôts rangés chez D, CNSS expirée puis remplacée, octets relus à l’identique, lettre signée par banque, PRET refusé par banque ; 0 jeton dans les journaux) ; une première passe a relevé le « : » refusé par D (D-1085-17).
- **Verrou** : 22:15 → 22:27 (Node 24, passe 1), 22:30 → 22:41 (passe 2 et pile), 23:03 → 23:06 (pile), 23:11 → 23:19 (passe finale) ; B et D sont passés entre les passes ; rendu par `trap`, aucun conteneur `grp-c`.

## Correctif du 2026-12-23 (trouvé en codant FE-153) — les pièces, banque par banque

Codé dans `prospera-bilan-service`, branche `c-financement-fe153`, empilée sur `c-financement-fe152` (contrat annoncé dans
« ⚠ Contrats » du journal de C). Aucun critère de l'épic ne change ; D-1085-7, D-1085-8, D-1085-9 sont amendées.

- **D-1085-18 — La cible d'un dépôt est servie** : `depot { cible, cibleId } | null`, par exigence et par banque. Avant, l'écran
  devait savoir seul quelles pièces se déposent et sous quel identifiant (`CODE`, `CODE:<banqueId>`,
  `PLAN_TRESORERIE_MENSUEL`, un pro forma). `null` : la pièce ne se dépose pas (exercice, dettes, prévisionnel, document
  rédigé), il n'y a rien à fournir, ou la cible diffère d'une banque à l'autre (au niveau de l'exigence). Elle ne dépend ni du statut
  ni de l'état du dossier.
- **D-1085-19 — Une pièce à durée de validité exige sa date** (remplace « Absent : la date du dépôt » de D-1085-7, une décision
  par défaut). Une attestation vieille d'un an, déposée sans date, passait `FOURNIE` pour trois mois. Le dépôt sans
  `dateDocument` ⇒ `422 DATE_DOCUMENT_REQUISE` (`details.code`, `details.validiteMois`), dès qu'une version des banques du dossier donne
  une validité à cette pièce ; rien n'est rangé.
  - Les pièces **déjà déposées sans date** ne sont ni supprimées ni datées d'office : `dateAVerifier: true`, jamais `FOURNIE`.
    AC-7 fixe les statuts : aucun statut neuf, elles sont `MANQUANTE`, action `DEPOSER`, avec leur source et leur aperçu. Bloquantes,
    elles empêchent `PRET` (`details` porte `dateAVerifier`). Le client ne les reçoit pas dans la demande : la pièce est là, c'est au
    cabinet d'en lire la date.
  - **Un dossier déjà `PRET` ou remis** ne se modifie plus : le contenu de son dossier pour la banque garde ces pièces comme il les
    avait jugées, sinon la mise à jour du service rendrait caducs des visas sans geste possible. Figer une **nouvelle** version est
    refusé tant que la date manque : le dossier revient d'abord en brouillon.
- **D-1085-20 — Plusieurs fichiers pour les relevés bancaires et les contrats clients** (D-1104-33) : déposer les mois manquants effaçait
  les relevés déjà là. `plusieursFichiers: true` ; `fichiers[]` liste les fichiers en vigueur de chaque exigence, le plus récent d'abord.
  Pour une pièce à validité, le fichier en défaut (sans date, puis expiré) décide du statut. Le dossier pour la banque
  écrit une ligne par fichier.
- **D-1085-21 — Le message au client écrit chaque pièce une seule fois**, sous l'ensemble des banques qui l'attendent (« Pour BOA Togo et
  Ecobank Togo : »). Avant, une pièce attendue par deux banques sur trois était écrite deux fois. AC-11 tient : les pièces communes une
  fois, le reste par banques. La réponse gagne `pieces`, la liste plate.
- **D-1085-22 — Un document généré se nomme par son titre**, jamais par son code (`NOTE_PRESENTATION`), dans `source.nom` et dans les pièces
  jointes du dossier pour la banque. L'empreinte des versions figées ne change pas.
- **D-1085-23 — Qui et quand** : `motif` porte `par` et `le` pour un sans objet du cabinet ; `source.date`, qui mélangeait deux dates,
  devient `dateDocument` et `dateDepot` ; le document rendu porte `dateDocument`.
- **D-1085-24 — Une seule banque** : `banqueId` facultatif sur la lecture du message et sur la demande enregistrée
  (`404 BANQUE_INTROUVABLE`) ; la demande garde la banque visée.
- **D-1085-25 — La version du cabinet fournit la pièce** (D-156-8, point du PO arbitré le 24/12/2026) : la note de présentation ou le plan
  d'affaires est `FOURNIE` dès que la version courante est celle que le cabinet a déposée, textes de l'écran ni complétés ni validés :
  c'est ce fichier qui part à la banque. `source` porte alors `dateDepot` et `par`. Un nouveau rendu confirmé rend la règle d'avant.
  Les lettres à signer ne changent pas.
- **AC-15** : un extrait RCCM déposé sans date est refusé ; un extrait déjà là sans date n'est jamais `FOURNIE` et bloque `PRET`.
- **AC-16** : trois relevés déposés l'un après l'autre restent tous les trois ; en remplacer ou en retirer un ne touche pas les deux autres.
- **AC-17** : sur trois banques, aucune pièce n'est écrite deux fois dans le message ; la demande d'une banque ne porte que ses pièces.

## Hors périmètre

- L'écran (FE-153), la console (AP-50) et son adaptateur ; la lecture des décotes et des seuils par 1106 et 1111.
- L'envoi de l'e-mail de la demande (→ D) ; le lien de dépôt envoyé au client ; les alertes avant expiration.
- La génération du formulaire de patrimoine, du CV, des formulaires de la banque et du bilan d'ouverture (D-1109-1).
- Le décompte des mois de relevés déposés (un dépôt couvre l'exigence).
