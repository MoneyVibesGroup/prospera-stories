# STORY-1157 : Les anomalies du journal, par règles

Status: done — **livrée le 2026-12-02** : comptabilité **#42** (`dev` `e14ab0c`), catalogue **#121** (`dev` `859aa73`),
source du manifeste stories **#1241** (`main` `4f896d5`) ; fiche et contrat annoncés avant le code (stories **#1237**). Lot 8 de B, n° 16,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 16 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-118 · **Points :** 8 · **Dépôt :** `prospera-comptabilite-service` (dossier neuf `src/anomalies`, servi
par le module des périodes ; `app.module.ts` inchangé) ; `platform-catalog-service` (recopie du manifeste
`comptabilite`). **Dépend de :** 1147 (le mois et sa clôture). **Lit :** 1148 (le patron des contrôles et de leur levée),
1154 (le plafond de dépense en espèces), 1155 (les portefeuilles et leur `ouvertLe`), 1094 (les comptes du dossier et leur
`creeLe`), 1173 de D (les écritures importées et leur pièce), 338 (les pièces rattachées), 964 et 1149 (les
contre-passations). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1157, AC-1 → AC-5) ;
`frontend-stories/FE-163.md` (attendu 2 et 3, « Routes », « Écarts » 1, 2, 6, 8, 11 ; questions 2 et 4) ; le générateur de
la maquette `prototypes/exemples/generer-compta-fe163.py` (codes et gravités proposés) ; le livre (`Livre_Comptable_COMPLET.pdf`,
hors dépôt) : tableau 9.2 (justifier chaque famille de comptes : client créditeur), tableau 9.3 (comptes d'attente :
reclassement sous huit jours), tableau 9.5 (vingt-cinq anomalies fréquentes), tableau 14.3 (cartographie des fraudes) ;
code relu sur `origin/dev` de la comptabilité **`dc8c6e9`**.

---

## Pourquoi

Le réviseur cherche chaque mois, à la main, ce qui ressemble à une erreur ou à une fraude : la facture saisie deux
fois, le fournisseur payé deux fois, le compte d'attente qui gonfle, l'écriture sans pièce. Les contrôles de clôture
(1148) regardent des soldes ; rien ne regarde les écritures elles-mêmes ni ne dit laquelle est en cause. Le PO a confié le
moteur appris à `assistant-service` (Q3bis) : cette story pose les règles déterministes, que l'écran et l'assistant lisent
au même catalogue.

## Ce qui existait (relu avant d'écrire)

- **Les contrôles de clôture** (1148, `src/periodes/controles`) : déclaration versionnée par référentiel
  (`controles-de-cloture@1` 1.1.0, SMT renvoie à SN), évaluateurs purs, lecture sans écrire, levée motivée liée à
  l'empreinte du constat (`levees_de_controle`, piste `CONTROLE_LEVE`), évaluation dans la transaction de la clôture du
  mois (1147). `CLIENT_CREDITEUR`, `FOURNISSEUR_DEBITEUR` et `DEPENSE_EN_ESPECES_AU_DELA_DU_PLAFOND` y sont des points
  **du mois** (par compte et tiers, sans dire l'écriture en cause).
- **Les écritures** : `origine` (`SAISIE`, `FLUX`, `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`, `REGULARISATION`,
  `DEPRECIATION`, `PROVISION`, `IMPOT`) ; la pièce de saisie est **obligatoire** (962) ; la ligne de tiers porte la
  référence de la facture (969, 1097) ; `contrePasse` lie une contre-passation à l'original (964), unique **par
  exercice** (1149 contre-passe une régularisation dans l'exercice suivant).
- **L'import de D** (1173) : la pièce de l'import justifie chaque écriture dont la colonne pièce est vide (D-1173-8) ;
  `imports_d_ecritures.ecrituresCreees[].pieceDuFichier` le garde.
- **Les pièces rattachées** (338, `liaisons_pieces`), **les paramètres de caisse** (1154, `plafondDepenseEnEspeces`),
  **les portefeuilles** (1155, `ouvertLe`), **les comptes du dossier** (1094, `creeLe`).
- **Les refus de 1153** (`TRESORERIE_CREDITRICE`) : la caisse créditrice n'existe pas, elle est refusée avant ; elle n'est
  pas une anomalie (FE-163, attendu 3).
- **Rien** : ni catalogue d'anomalies, ni route, ni levée (FE-163, « Routes »).

## Contrat annoncé avant le code (2026-12-02)

Routes neuves (**comptabilité**), sous `/api/v1/dossiers/{dossierId}` :

- `GET …/anomalies/regles` (AC-5) → `200 { contrat: "anomalies-du-journal@1", version, referentiels: { SN: [règle], SMT:
  [règle] } }` ; règle : `{ code, gravite: EN_PREMIER | A_VERIFIER, libelle, detail, compteRevelateur | null, comptes,
  seuils: { jours? }, source, aValiderParExpert }`. Droit : `comptabilite:dossier:consulter`. Lue aussi par
  `assistant-service` (même liste).
- `GET …/exercices/{e}/periodes/{periode}/anomalies?gravite=EN_PREMIER|A_VERIFIER&etat=OUVERTE|LEVEE` (AC-1, AC-3 « à la
  demande ») → `200 { dossierId, exerciceId, periode, du, au, statutDeLaPeriode: OUVERTE | CLOTUREE, contrat, version,
  referentiel, dateDeReference, regles: [{ code, gravite, statut: EVALUEE | NON_EVALUEE, raison?, trouvees }],
  anomalies: [{ id, code, gravite, compteRevelateur, compte?, tiersId?, montant?, phrase, ecritures: [{ ecritureId,
  numero, journal, dateEcriture, montant? }], nombreDEcritures, empreinte, etat: OUVERTE | LEVEE, levee?: { motif, par,
  le, rangDansLaPiste } }], compteurs: { ouvertes, levees, enPremier, aVerifier } }`. Rien n'est écrit. Droit :
  `comptabilite:dossier:consulter`.
- `POST …/exercices/{e}/periodes/{periode}/anomalies/{anomalieId}/levee` `{ motif }` (AC-2) → `201` la liste du mois.
  Piste `ANOMALIE_LEVEE` (motif, code, empreinte, version) et `levees_d_anomalie`, dans une transaction. Droit :
  `comptabilite:ecriture:valider`.
- `POST …/exercices/{e}/periodes/{periode}/anomalies/{anomalieId}/remise` `{ motif? }` (FE-163 : « remettre à
  regarder ») → `201` la liste du mois. Piste `ANOMALIE_REMISE`. Même droit.
- Refus neufs : 404 `ANOMALIE_INCONNUE` (`details.anomalieId` : pas d'anomalie de cet identifiant dans ce mois) ; 409
  `ANOMALIE_DEJA_LEVEE`, `ANOMALIE_NON_LEVEE` (remise d'une anomalie ouverte) ; 400 motif absent, vide ou trop long (500).
  Repris : 400 `PERIODE_MALFORMEE`, 404 `PERIODE_INCONNUE`, 409 `EXERCICE_CLOS` (piste scellée), ceux de la portée.
- **Clôture du mois (1147)** : la clôture évalue les règles dans sa transaction ; l'entrée `PERIODE_CLOTUREE` de la piste
  porte deux données de plus, `anomalies` (la version du catalogue) et `anomaliesOuvertes` (leur nombre). **Rien ne
  bloque** : une anomalie n'empêche pas de clore.
- Donnée **`anomalies-du-journal@1`** 1.0.0 (SN ; SMT renvoie à SN ; CIMA et SFD : aucune règle) ; collection
  **`levees_d_anomalie`** (ajout seul). Aucun droit neuf, aucun fait. Manifeste **0.20.0** : deux routes de lecture de
  plus en lecture seule. **A** : FE-163 (attendu 2), types à générer. **D** : rien ne change pour l'import ; ses
  écritures importées sans pièce propre sont signalées (D-1157-10).

## Ce qui doit être vrai à la fin

- AC-1 : les dix règles du premier lot sont au catalogue versionné, chacune avec son code, sa gravité, son compte
  révélateur et sa source ; chacune trouve ce qu'elle doit trouver et rien d'autre.
- AC-2 : chaque anomalie liste ses écritures ; elle se lève par un motif écrit à la piste avec son auteur, et revient si
  le fait change ; elle se remet à regarder.
- AC-3 : les règles tournent à la clôture du mois (dans sa transaction, compte scellé à la piste) et à la demande (la
  lecture) ; rien n'est écrit au journal.
- AC-4 : un cas positif et un cas négatif par règle ; une mutation sur chaque seuil (sept jours, huit jours, plafond)
  rougit sur l'assertion.
- AC-5 : `GET …/anomalies/regles` publie le catalogue.

## Décisions retenues par défaut (contestables)

- **D-1157-1 — le découpage** (épic) : les règles ici, sans modèle ; un score appris viendra d'`assistant-service`, qui lit
  le même catalogue.
- **D-1157-2 — le catalogue est une donnée** (`src/anomalies/anomalies-du-journal.json`, `anomalies-du-journal@1`
  1.0.0), déclarée par référentiel comme les contrôles (SMT renvoie à SN ; CIMA et SFD-BCEAO n'ont aucune règle : plans
  d'une autre nature). Les codes sont ceux que la maquette proposait (FE-163) ; les gravités, `EN_PREMIER` (la facture
  en double, l'écriture sans pièce, les espèces au-delà du plafond, le paiement par un compte neuf, la compensation, la
  double contre-passation) et `A_VERIFIER` (le reste), sont celles de la question 4 de FE-163 ; toutes portent
  `aValiderParExpert: true`. Une déclaration hors contrat empêche le service de démarrer.
- **D-1157-3 — calculées à la lecture** (patron de 328 et de 1148) : rien n'est gardé d'une analyse, sauf les levées.
  « À la demande » est la lecture ; « à la clôture » : la clôture du mois les évalue dans sa transaction et en scelle la
  version et le nombre d'ouvertes à son entrée de piste. Une anomalie ne bloque jamais la clôture (l'AC ne le demande
  pas ; les contrôles de 1148 bloquent déjà ce qui doit l'être).
- **D-1157-4 — le journal lu** : les écritures **validées** de l'exercice jusqu'au dernier jour du mois (à-nouveaux
  compris pour les soldes). Le brouillard n'est pas lu : il n'est pas encore le journal (FE-149 signale le doublon à la
  saisie ; 1148 bloque le brouillard du mois).
- **D-1157-5 — le mois d'une anomalie** : une règle de solde (fournisseur débiteur, client créditeur, compte d'attente)
  juge l'état au dernier jour du mois ; une règle d'écritures rattache l'anomalie au mois de **la plus récente** de ses
  écritures (une paire n'apparaît qu'une fois dans l'année).
- **D-1157-6 — la facture en double** : deux écritures distinctes qui créditent un compte fournisseur (401) pour le même
  tiers et la même référence (sans casse ni espace, la règle du lettrage, 969). Une écriture contre-passée et sa
  contre-passation ne comptent pas (l'erreur est déjà corrigée).
- **D-1157-7 — le même montant en sept jours** : deux écritures distinctes qui mouvementent un compte fournisseur pour
  le même tiers, dans le même sens et pour le même montant, à sept jours au plus (seuil du catalogue), sans même
  référence (la facture en double les prend). Deux paiements (débit) : le double paiement du tableau 9.5 ; deux factures
  (crédit) : la maquette. Une anomalie par paire.
- **D-1157-8 — fournisseur débiteur, client créditeur** : le solde par compte et par tiers au dernier jour du mois ; les
  écritures citées sont celles du tiers. Les contrôles de 1148 gardent leur point du mois (par compte) :
  l'anomalie dit le tiers et ses écritures, la levée de l'un ne lève pas l'autre.
- **D-1157-9 — le compte d'attente ancien** : premier entré, premier sorti par compte 471 ; reste ouvert ce qu'aucun
  mouvement de sens contraire n'a soldé ; ancien de plus de huit jours (tableau 9.3 : reclassement sous huit jours) à la
  **date de référence**, le dernier jour du mois ou aujourd'hui s'il est plus tôt.
- **D-1157-10 — l'écriture sans pièce** : la saisie refuse une écriture sans pièce (962) ; la règle vise donc
  l'écriture **importée dont la colonne pièce était vide**, justifiée par la seule pièce de l'import (D-1173-8), et à
  laquelle aucune pièce n'a été rattachée depuis (338, liaison non retirée). Lecture seule de `imports_d_ecritures`
  (dossier de D) et de `liaisons_pieces`. Les pièces internes (à-nouveaux, arrêté de caisse) ne sont pas visées.
- **D-1157-11 — les espèces au-delà du plafond** : la définition du contrôle de 1154 (ce qu'une écriture retire des
  comptes 57 sans toucher un compte 58), au plafond de dépense en espèces du dossier ; sans plafond : la règle est
  `NON_EVALUEE` (`PLAFOND_NON_FIXE`), comme dans la maquette.
- **D-1157-12 — le paiement par un compte neuf** : une écriture qui débite un compte fournisseur et crédite un compte de
  trésorerie (52, 55) ouvert le même mois (le portefeuille, `ouvertLe` de 1155 ; sinon le compte du dossier, `creeLe`
  de 1094). Un compte du plan publié n'a pas de date d'ouverture : il n'est pas jugé. Le compte du **bénéficiaire**
  (chez le fournisseur) n'est connu nulle part : nommé pour plus tard.
- **D-1157-13 — la compensation sans convention** : aucun registre de conventions n'existe ; toute écriture (hors
  à-nouveaux) qui mouvemente un compte client (411) et un compte fournisseur (401) est signalée ; la convention se dit
  par le motif de la levée (« Convention de compensation signée, classée aux archives »).
- **D-1157-14 — la double contre-passation** : deux contre-passations liées au même original, sur tout le dossier
  (l'index unique ne tient que par exercice) ; ou une écriture saisie qui est le **miroir exact** (mêmes comptes, tiers
  et montants, sens inversés) d'une écriture déjà contre-passée.
- **D-1157-15 — l'identité et la levée** : `id` = le code et seize chiffres hexadécimaux du SHA-256 de la clé (le tiers,
  l'écriture ou la paire) ; l'empreinte couvre les écritures et le montant. Une levée vaut pour l'empreinte vue : si le
  fait change, l'anomalie revient (patron de 328). La remise à regarder est le geste inverse, motif facultatif ; le
  dernier geste fait foi. Les deux s'écrivent à la piste, avec leur auteur.
- **D-1157-16 — un mois clos se lève encore** : lever n'écrit rien au journal ; seule la piste scellée (exercice clos)
  refuse (`EXERCICE_CLOS`).
- **D-1157-17 — les droits** : lire, `comptabilite:dossier:consulter` ; lever et remettre, `comptabilite:ecriture:valider`
  (celui des points à expliquer de 1148). Aucun droit neuf (FE-163, écart 6).
- **D-1157-18 — au plus 50 écritures citées** par anomalie (`nombreDEcritures` dit le vrai nombre), comme les contrôles.

## Réponse aux « Écarts » de FE-163 (part de 1157)

1. Backend : porté par B au lot 8 (1157 ici). 2. Les faits lus existent : plafond (1154), portefeuilles (1155), compte
d'attente (471, D-1157-9) ; une seule source. 6. Aucun droit neuf : lever et remettre avec `comptabilite:ecriture:valider`
(D-1157-17). 8. Les dépenses de caisse ont leur pièce de saisie (962) : elles ne sont pas « sans pièce » au vrai produit ;
la règle vise l'import (D-1157-10). 11. Le score appris et les autres anomalies du livre restent nommés pour plus tard.
Question 2 (un clic quand la raison est dans la liste) : le motif est un texte, la liste est à l'écran. Question 4 : les
gravités proposées sont reprises (D-1157-2).

## Livraison (2026-12-02)

- **comptabilité #42** : `dev` **`e14ab0c`** (avec `22e3827`, `0cf1b69`), `headRefOid` `ed25cf1`, arbres identiques.
  **catalogue #121** : `dev` `859aa73` (`comptabilite` 0.20.0 seul ; `missions`, source sans copie, non recopié).
  **stories #1241** : source du manifeste 0.20.0 (`main` `4f896d5`).
- Dossier `src/anomalies` : le catalogue (`anomalies-du-journal.json`, `catalogue.ts`), les évaluateurs purs
  (`anomalies.ts`), les gestes (`anomalies.schema.ts`, au plan d'effacement), le service, le contrôleur, les corps, la
  vue ; servi par `PeriodesModule` (`app.module.ts` inchangé). `PeriodesService.clore` évalue les anomalies dans sa
  transaction. Refus `ANOMALIE_INCONNUE`, `ANOMALIE_DEJA_LEVEE`, `ANOMALIE_NON_LEVEE` dans `refus.ts`.

### Preuves

- Node 24 (image `verification`, depuis `origin/MNV-1157` `bc433f8`) : **116/116 suites, 1 791 tests** (3 ignorés).
- `docker compose up` sain ; socle sur pile `grp-b` neuve : **`anomalies` 7/7** (neuve : le catalogue et le 404 hors
  portée ; les cinq anomalies d'avril sans rien écrire — doublon SG-5521, deux paiements de 50 000 en quatre jours,
  35 000 au 471 depuis vingt jours, client créditeur de 20 000, compensation ; le plafond non fixé ; le filtre ; la
  levée à la piste avec son auteur et ses refus 400, 403, 404, 409 ; la remise ; la levée qui tombe quand le solde du
  client change ; la contre-passation qui efface le doublon ; la clôture de janvier qui scelle `anomaliesOuvertes: 3`
  et la levée d'un mois clos), **`periodes` 15/15**, **`controles` 15/15**, **`instance` 12/12** (plan d'effacement).
- Mutation : **45/45** sur la logique neuve (évaluateurs, seuils de sept et huit jours, plafond, premier entré premier
  sorti du compte d'attente, gestes, catalogue), un à la fois ; quatre survivants au premier tour (empreinte sans
  l'écriture, paiement sans débit du fournisseur, compte neuf débité, une seule contre-passation), tués par quatre cas
  de plus.
- Unitaires Node 25 : `anomalies.spec` 30, `catalogue.spec` 16 ; lint des fichiers touchés, `tsc` 0. Catalogue :
  `manifeste` 103/103 ; garde contre `origin/main` : rouge sur `missions` seul (hors story).
- **Verrou Docker** 06:54 → 07:09, rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- `SANS_PIECE` et `ESPECES_AU_DELA_DU_PLAFOND` sont un point **par mois**, qui cite toutes les écritures en cause (la
  maquette FE-163 les regroupe ainsi) ; les autres règles, un point par tiers, par écriture ou par paire.

## Nommé pour plus tard

Le score appris (`assistant-service`, Q3bis) ; les quinze autres anomalies du tableau 9.5 ; un registre des conventions
de compensation ; le compte bancaire du bénéficiaire d'un paiement (registre des tiers) ; l'observation du dossier de
révision née d'une anomalie (1162) ; l'écran (FE-163, A).
