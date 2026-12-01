# STORY-1154 : L'arrêté de caisse, avec billetage et procès-verbal

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#31** (`dev` `f1df6dd`) et **#32**
(socle `ecritures` stabilisé, `dev` `54674ca`) ; catalogue **#110** (`dev` `090aea6`) ; fiche et contrat
annoncés avant le code (stories **#1176**). Lot 8 de B, n° 8,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 8 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-273 · **Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (hors `import-ecritures` et
`automatisation`, à D). **Dépend de :** STORY-1153 (comptabilité #30, `dev` `14707af`).
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1154, AC-1 → AC-5) ; `frontend-stories/FE-162.md`
(attendu 2, AC-2, routes « à confirmer », « Écarts » 4, 6, 7, 8, questions 1 → 5) ; fiches STORY-1153 (D-1153-10 : la
route de solde renvoyée ici), 1148 (`controles-de-cloture@1`, `COMPTE_D_ATTENTE_NON_SOLDE`, `VIREMENTS_INTERNES_NON_SOLDES`,
réglages par dossier), 1147 (`PERIODE_CLOSE` dans `consigner`), 1143 → 1146 (écritures proposées au brouillard) ;
STORY-1213 de D (`document-service`, rangement de service) ; code relu sur `origin/dev` de la comptabilité **`14707af`**.

---

## Pourquoi

Le caissier arrête sa caisse chaque jour devant un contrôleur : ce que disent les écritures, ce qu'il compte, l'écart.
L'écart est constaté par un procès-verbal signé de deux personnes et figé ; il ne disparaît jamais dans une autre ligne.

## Ce qui existait (relu avant d'écrire)

- 1153 : `SoldesDeTresorerie` lit dans une transaction le solde de fin de journée d'un compte de trésorerie (écritures
  validées de l'exercice, à-nouveaux compris) ; `aNouveauxPasses`. **Aucune route de solde** (D-1153-10).
- 1148 : `COMPTE_D_ATTENTE_NON_SOLDE` (471, à expliquer) et `VIREMENTS_INTERNES_NON_SOLDES` (585, **bloquant**) sont
  déjà déclarés pour SN et SMT : **AC-5 est déjà vrai** (le 585 non soldé bloque la clôture du mois) ; les réglages par
  dossier se versionnent en ajout seul (`reglages_des_controles`).
- 1143 → 1146 : une écriture proposée s'écrit au brouillard dans la transaction de l'acte, numéro provisoire, entrée de
  piste ; `consigner` refuse un mois clos (`PERIODE_CLOSE`).
- `document-service` (D, STORY-1213) : `POST /service/organisations/{o}/dossiers/{d}/fichiers` range un PDF reçu en
  flux, avec un **jeton de service** ; la liste des appelants est **fermée** (`bilan-service` seul).
- **Rien** : ni arrêté, ni billetage, ni procès-verbal, ni plafond, ni table des coupures. Aucune bibliothèque PDF dans
  la comptabilité.

## Contrat annoncé avant le code (2026-12-01)

Routes neuves (préfixe `/api/v1/dossiers/{d}`) — OpenAPI vivant, A génère ses types :

| Route | Droit | Ce qu'elle fait |
|---|---|---|
| `GET …/exercices/{e}/tresorerie/comptes/{compte}/solde?date=` | `dossier:consulter` | solde de fin de journée (D-1153-10, FE-162) |
| `GET …/caisse/coupures` | `dossier:consulter` | la table des coupures versionnée |
| `GET …/parametres/caisse` · `PUT` | `dossier:consulter` · `periode:cloturer` | plafonds du dossier |
| `POST …/exercices/{e}/caisses/{compte}/arretes` | `ecriture:saisir` | compter (201), recompter avant le figeage (200) |
| `GET …/exercices/{e}/arretes` · `GET …/arretes/{id}` | `dossier:consulter` | lire |
| `POST …/exercices/{e}/arretes/{id}/signatures` `{ role }` | `ecriture:saisir` | `CAISSIER` puis `CONTROLEUR` |
| `GET …/exercices/{e}/arretes/{id}/proces-verbal` | `dossier:consulter` | le PDF figé (`X-Empreinte-Sha256`) |
| `POST …/exercices/{e}/arretes/{id}/decision` `{ compte, motif }` | `ecriture:valider` | apurer l'écart |
| `POST …/exercices/{e}/arretes/{id}/rangement` | `ecriture:saisir` | réessayer le rangement à la GED |

- Corps d'arrêté : `{ date, total?, billetage?: [{ valeur, nombre }] }` (au moins l'un des deux ; les deux : la somme
  doit faire le total).
- Vue : `{ id, compte, date, devise, statut (A_SIGNER | FIGE), soldeTheorique, soldeCompte, ecart, nature (JUSTE |
  MANQUANT | EXCEDENT), phrase, billetage, coupures (version), signatures [{ role, utilisateurId, signeLe }],
  procesVerbal { sha256, taille } | null, ecritureDEcart { ecritureId, numeroProvisoire } | null, decision | null,
  rangement { statut (A_RANGER | RANGE), ref?, raison? } | null, aNouveauxPasses }`.
- Refus neufs : 422 `PV_MEME_SIGNATAIRE`, `COMPTE_HORS_CAISSE`, `COMPTE_HORS_TRESORERIE`, `BILLETAGE_INCOHERENT`,
  `COUPURE_INCONNUE`, `COMPTAGE_ABSENT`, `CONTREPARTIE_INTERDITE`, `ARRETE_SANS_ECART` ; 409 `ARRETE_FIGE`,
  `SIGNATURE_DEJA_DONNEE`, `SIGNATURE_DU_CAISSIER_D_ABORD`, `PROCES_VERBAL_NON_FIGE`, `ECART_DEJA_DECIDE`,
  `SOLDE_THEORIQUE_CHANGE`, `ARRETE_NON_DECLARE` ; 404 `ARRETE_INTROUVABLE`.
- `controles-de-cloture@1` passe en **1.1.0** (SN, SMT) : trois contrôles neufs, **à expliquer** :
  `ECART_DE_CAISSE_NON_DECIDE`, `PLAFOND_D_ENCAISSE_DEPASSE`, `DEPENSE_EN_ESPECES_AU_DELA_DU_PLAFOND` (FE-160 les lit
  comme les autres).
- Données neuves : `arretes-de-caisse@1` (comptes de caisse, compte d'attente par référentiel ; table des coupures en
  francs CFA, version 1.0.0). Collections `arretes_de_caisse`, `parametres_de_caisse` (ajout seul).
- **Aucun droit neuf, aucun fait publié ni consommé.** Manifeste **0.12.0** (routes de lecture), recopié au catalogue.
- **Fichiers communs (D-L8-1)** : `app.module.ts` (module `caisse`), manifeste, `docker-compose.yml` (une variable
  facultative) ; aucune migration, `package.json` inchangé.

## Ce qui doit être vrai à la fin

1. AC-1 : un arrêté d'un compte 57 à une date porte le solde théorique du grand livre (fin de journée, écritures
   validées), le comptage (total, ou billetage par coupure de la table versionnée), le solde compté et l'écart, dit en
   une phrase.
2. AC-2 : deux signatures, caissier puis contrôleur, de deux utilisateurs distincts (`PV_MEME_SIGNATAIRE`) ; à la
   seconde, le procès-verbal est figé (PDF, SHA-256 gardé, octets servis à l'identique) et rangé à la GED du dossier
   quand `document-service` l'accepte (sinon `A_RANGER`, réessayable).
3. AC-3 : un écart non nul propose au figeage une écriture au compte d'attente (471 ↔ 57, brouillard du journal de
   caisse, pièce = le procès-verbal) ; la décision motivée (manquant ou excédent) propose l'apurement vers le compte
   choisi ; `ECART_DE_CAISSE_NON_DECIDE` le signale à la clôture du mois tant qu'il n'est pas décidé.
4. AC-4 : plafonds par dossier, sans valeur par défaut ; un dépassement est un contrôle à expliquer, jamais un refus ;
   sans plafond : `NON_EVALUE`.
5. AC-5 : déjà vrai par 1148 (585 bloquant) ; prouvé par le socle (remise en banque en deux écritures).
6. Preuves : unitaires, socle `grp-b` (`caisse` neuf, `controles`, `periodes`, `ecritures`), Node 24, mutation.

## Décisions retenues par défaut (contestables)

- **D-1154-1 — Le solde théorique est celui de 1153** : écritures validées de l'exercice, fin de journée, devise de
  l'exercice ; les brouillards n'y entrent pas, leur nombre est dit (`brouillards`). Recalculé à chaque signature : s'il
  a changé depuis la signature du caissier, la seconde est refusée (409 `SOLDE_THEORIQUE_CHANGE`) ; un recomptage
  efface les signatures (FE-162, question 2 : le total est pré-rempli par l'écran avec ce solde).
- **D-1154-2 — Un arrêté par compte et par jour** ; recompter le remplace tant qu'il n'est pas figé ; figé, il ne
  change plus (409 `ARRETE_FIGE`).
- **D-1154-3 — Billetage facultatif** (FE-162, question 1) : un total seul suffit ; un billetage donne le total.
- **D-1154-4 — La table des coupures est une donnée versionnée** (`arretes-de-caisse@1`, `coupures` 1.0.0) : billets de
  10 000, 5 000, 2 000, 1 000, 500 ; pièces de 500, 250, 200, 100, 50, 25, 10, 5, 1 (FE-162). **À confirmer sur le site
  de la BCEAO** (FE-162, écart 4) : question au PO, la table se corrige dans la donnée.
- **D-1154-5 — Une seule route de signature, un rôle par corps, le droit de saisie** (FE-162, maquette et écart 6) :
  aucun droit neuf (le droit de signer se demandera à D si le PO le veut). Le caissier signe d'abord.
- **D-1154-6 — Le procès-verbal est un PDF écrit par le service, sans bibliothèque** (aucune dépendance neuve,
  `package.json` inchangé) : une page A4, Helvetica, octets déterministes (mêmes données ⇒ même SHA-256) ; gardé dans
  l'arrêté, inaltérable, servi à l'identique.
- **D-1154-7 — Rangement à la GED par la route de service de 1213**, jeton de service facultatif
  (`DOCUMENT_SERVICE_JETON_DE_SERVICE`) ; tenté après le figeage, hors transaction ; un échec laisse `A_RANGER` (le
  procès-verbal reste figé ici), réessayable, idempotent (`Idempotency-Key` = l'arrêté). La liste fermée des appelants
  de `document-service` n'a que `bilan-service` : **→ D** (ajouter `prospera-comptabilite-service`).
- **D-1154-8 — L'écriture d'écart** : manquant ⇒ 471 au débit, caisse au crédit ; excédent ⇒ l'inverse ; journal de
  nature `CAISSE` du plan arrêté (à défaut `OPERATIONS_DIVERSES`) ; au brouillard, dans la transaction du figeage
  (FE-162, question 4 : un clic pour la valider) ; pièce justificative = le procès-verbal (`pieceId` `ARRETE-<arrêté>`,
  `type` `ARRETE_DE_CAISSE`, `documentId` = l'arrêté, comme la pièce `CLOTURE-<id>` des à-nouveaux de 970 ; son SHA-256
  est dans le libellé et l'entrée de piste).
- **D-1154-9 — La décision** (FE-162, écart 8) : un compte de contrepartie et un motif écrit ; manquant ⇒ classe 4 ou
  6 (ex. le caissier, une charge), excédent ⇒ classe 4 ou 7 ; ni caisse, ni compte d'attente
  (`CONTREPARTIE_INTERDITE`) ; elle propose l'apurement au brouillard (contrepartie ↔ 471).
- **D-1154-10 — Signalé à la clôture** : `ECART_DE_CAISSE_NON_DECIDE` (à expliquer) cite chaque arrêté figé du mois
  avec un écart non décidé ; `COMPTE_D_ATTENTE_NON_SOLDE` reste (le 471 non soldé).
- **D-1154-11 — Plafonds** : encaisse = la somme des comptes 57 en fin de journée ; dépense en espèces = ce qu'une
  écriture validée du mois retire des comptes 57 sans toucher un compte 58 (une remise en banque n'est pas une
  dépense). Réglés par l'associé (`periode:cloturer`, FE-162 question 5), versionnés en ajout seul ; `null` = aucun.
- **D-1154-12 — Comptes** : un arrêté vise un compte de caisse (préfixes de la donnée : `57`) ; la route de solde vise
  un compte de trésorerie (classe 5). CIMA et SFD-BCEAO : aucun arrêté déclaré (409 `ARRETE_NON_DECLARE`).
- **D-1154-13 — Aucun fait publié** (`comptabilite.arrete-caisse.signe@1` de FE-162 n'est lu par personne) ; nommé.

## Réponse aux « Écarts » de FE-162

1. Backend : 1154 livre l'arrêté ; 1155 suit. 4. Table des coupures : donnée versionnée, à confirmer (D-1154-4).
6. Droits : aucun droit neuf (D-1154-5). 7. Signature à deux : deux gestes de deux membres connectés ; PDF figé et
rangement GED (D-1154-6, 7). 8. Compte d'attente : écriture d'écart et apurement proposés (D-1154-8, 9).
Route de solde (D-1153-10) : servie. Les autres écarts (2, 3, 5, 9 → 11) ne relèvent pas de 1154.

## Hors périmètre

- La signature depuis l'appareil du contrôleur (FE-162, écart 7) ; l'écran (A) ; le guichet de la microfinance.
- La dépense en espèces comme anomalie du journal (STORY-1157).

## Livraison (2026-12-01)

- **prospera-comptabilite-service #31** (`dev` **`f1df6dd`**, `headRefOid` `6596b95`, arbres identiques) ;
  **#32** (socle `ecritures` stabilisé, `dev` `54674ca`, commit à part) ; **platform-catalog-service #110**
  (`dev` `090aea6`, manifeste `comptabilite` 0.12.0) ; source du manifeste : stories #1185. Annonce et fiche
  avant le code : stories **#1176** (`main` `53ee5cd`). Conforme à l'annonce, aux écarts près ci-dessous.
- Fichiers : `src/caisse/` (données `arretes-de-caisse.json`, règles pures, procès-verbal PDF, adaptateur de rangement,
  service, contrôleur, vues), `SoldesDeTresorerie` (solde de fin de journée, brouillards), `controles-de-cloture.json`
  1.1.0 et trois évaluateurs, plan d'effacement C13 (deux collections), `refus.ts`, configuration (jeton de service),
  `docker-compose.yml`, `app.module.ts`, manifeste 0.12.0.

### Preuves

- Node 25 : suites de `src/caisse` et `src/periodes`, `tsc` 0, lint des fichiers touchés 0.
- Node 24 (image `verification`, archive de la branche) : **96/96 suites, 1 471 tests (3 ignorés)**.
- `compose up` sain (pile `grp-b` construite depuis l'archive, santé 200).
- Socle `grp-b` : `caisse` **17/17** (solde, comptage, recomptage, signatures, procès-verbal téléchargé à l'identique,
  écart, `SOLDE_THEORIQUE_CHANGE`, décision, plafonds, 585), `controles` 15/15, `periodes` 15/15, `cloture`
  29/30 : la course D-970-10 rougit sous la charge du poste, comme sur `origin/dev` (la clôture passe, des lettrages reçoivent 503 `DOSSIER_SERVICE_INDISPONIBLE` à la borne de 800 ms de la suite : voir les pièges) ; le cas isolé est vert sur 1154.
- Mutation : **30/30** mutants tués (règles 13, procès-verbal 3, contrôles 7, signatures 4, rangement 3) ; quatre
  survivants de la première passe (deux ancres invalides, deux bornes) tués par deux tests ajoutés.
- Stabilisation du socle `ecritures` (#32) : **5 passes sur 5 vertes** (19/19) sur l'image de la branche, plus 19/19
  sur l'image de 1154. Mesure des 20 saisies concurrentes (borne levée à 60 s) : attente de document-service de 524 à
  631 ms au plus (médiane 263 à 364 ms) pour une doublure qui répond sans délai ; boucle d'événements prise jusqu'à
  237 ms. La borne de 800 ms n'avait donc que 170 ms de marge sur un poste sans autre pile.
- Verrou Docker : 15:17 → 18:33 (poste en veille de 15:20 à 18:28, passe reprise au réveil), 18:33 → 18:44, 18:55 → 19:06 (après D), 19:12 → 19:23, 19:24 → 19:28, 19:29 → 19:44 ; rendu, aucun conteneur `grp-b`.

### Écarts à l'annonce

- **D-1154-8** : la pièce justificative de l'écriture d'écart est `ARRETE-<arrêté>` (comme `CLOTURE-<id>` de 970), pas
  le SHA-256 ; l'empreinte est dans le libellé et la piste.
- **Défaut trouvé par le socle et corrigé** : relu de la base par `lean()`, le procès-verbal est un `Binary` de MongoDB ;
  `Buffer.from` en rendait zéro octet (téléchargement et rangement vides). `octetsDuProcesVerbal` lit les octets et
  revérifie l'empreinte avant de servir ou de ranger.
- Le rangement à la GED reste `A_RANGER` (`STATUT_401` ou `JETON_DE_SERVICE_ABSENT`) tant que D n'a pas ouvert la route
  de service à la comptabilité (« → D »).
