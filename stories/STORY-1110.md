# STORY-1110 : La trésorerie mensuelle de la première année du projet

Status: done — **livrée le 2026-12-01** (groupe C, lot 8, n° 8) : `prospera-bilan-service` #201 (`dev` `88bad83`) ; contrat
annoncé avant le code (#1159), décisions D-1110-10 → 21 ci-dessous. AVANT : ready-for-dev — **créée le 2026-11-21** à la demande de l'utilisateur, après
validation de la maquette de FE-140 (PR #741). Non slottée : à placer au prochain plan.

**Service :** `prospera-bilan-service`, module `financement` et moteur du prévisionnel (`src/modules/bilan/projection/`) · **Points :** 5
**Dépend de :** STORY-1104 (la date d'acquisition), STORY-1084 (les échéanciers et le scénario retenu, livrées).
**Débloque :** STORY-1085 (pièce « Plan de trésorerie mensuel »), STORY-1086 (annexe du dossier), STORY-1109 (section 6), FE-157.
**Écran :** FE-157 (étape 4 « Les chiffres », bloc « Trésorerie mois par mois »).
**Suite :** STORY-1111.

---

## Pourquoi

Le prévisionnel de Prospera est **annuel**. Une banque qui prête à une **jeune société** veut voir, pour la **première année**, mois
par mois, si l'argent suffit : quand le camion est payé, quand les échéances du prêt commencent, si un mois passe sous zéro.
**Décision de l'utilisateur (21/11) :** le plan de trésorerie mensuel est **exigé pour une jeune société** (première année) et
**facultatif** pour une société établie, qui peut le joindre si la banque le demande.

## Ce qui est attendu

1. **12 mois**, à partir du mois de la date d'acquisition, tirés de la projection retenue.
2. **Les lignes** : encaissements (ventes encaissées, apport du client, prêt reçu), décaissements (achats de marchandises, charges
   d'exploitation, impôt et besoin en fonds de roulement, investissements, échéances du prêt demandé, échéances de la dette
   existante), solde du mois, solde cumulé, trésorerie d'ouverture.
3. **Une égalité assertée** avec le plan annuel : le solde cumulé de décembre est la trésorerie au 31/12 du plan de financement.
4. **Un fichier Excel** du plan mensuel, document du dossier.

## Décisions retenues par défaut (contestables)

- **D-1110-1 — La lecture** : `GET /api/v1/dossiers/{dossierId}/financements/{financementId}/tresorerie-mensuelle` (consulter), sur la
  **projection retenue** (`scenarioRetenu`, STORY-1084). Réponse :
  `{ ouverture: { date, montant }, mois: [ { mois: 'AAAA-MM', encaissements: {...}, decaissements: {...}, soldeMois, soldeCumule } ],
  moisNegatifs[], controle: { decembre: { mensuel, annuel, egal } }, statut, motif }`. Même convention que 1084 : `statut` `CALCULE` ou
  `INCALCULABLE`, jamais 0 inventé ; motifs fermés `SCENARIO_NON_RETENU`, `SCENARIO_INTROUVABLE`, `DATE_ACQUISITION_ABSENTE`,
  `EXERCICE_DE_BASE_SANS_MILLESIME`.
- **D-1110-2 — Les douze mois** commencent au mois de la `dateAcquisition` (STORY-1104) et se terminent onze mois plus tard, **à cheval
  sur deux exercices** : référence, acquisition au 01/04/2026 ⇒ avril 2026 → mars 2027. Les flux d'un mois se lisent dans l'exercice
  qui le contient (2026 pour avril → décembre, 2027 pour janvier → mars) ; la projection couvre déjà trois exercices.
- **D-1110-3 — La ventilation des flux annuels** (règle par défaut, contestable) :
  - les flux de **l'activité actuelle** se répartissent à parts égales sur les 12 mois de l'exercice civil ;
  - les flux **liés au projet** (chiffre d'affaires, marge et charges du camion, investissement, apport, déblocage du prêt)
    commencent au mois d'acquisition : l'investissement et l'apport tombent **ce mois-là** (« le camion en avril »), le prêt est
    reçu ce mois-là, le reste se répartit à parts égales sur les mois qui suivent dans l'exercice ;
  - les **échéances** du prêt demandé et de la dette existante sont **celles des échéanciers de STORY-1084**, mois par mois, jamais
    lissées : référence, **0** le mois du déblocage, puis **−658 346** chaque mois (la première échéance tombe un mois après la date
    de début, D-1084-5), et **−39 988** par mois pour la dette existante (prêt d'équipement Orabank, 1 239 289 à 10 % sur 36 mois) ;
  - arrondi au franc ; **l'écart d'arrondi se reporte sur le dernier mois de chaque exercice** (décembre, puis mars pour la fin du
    premier exercice mensuel), de sorte que les sommes mensuelles égalent les montants annuels.
- **D-1110-4 — L'ouverture** : la trésorerie à la date d'acquisition = la trésorerie au 1er janvier de l'exercice + les flux nets de
  l'activité actuelle des mois qui précèdent l'acquisition dans l'exercice (janvier → mars). **Référence : 765 910 au 01/04/2026**
  (trésorerie d'ouverture 850 000 au 01/01/2026, moins 84 090 de flux nets de janvier à mars).
- **D-1110-5 — L'égalité assertée** (`controle.decembre`) : le solde cumulé de décembre est égal, **au franc**, à la trésorerie au 31
  décembre du plan de financement annuel (STORY-1084, D-1084-11). **Référence : décembre 2026 = 2 772 076** (plan annuel :
  850 000 + variation 1 922 076). Le test l'asserte en dur ; au service, un écart ne se sert pas : 422
  `ECART_AVEC_LE_PLAN_ANNUEL` (le défaut du moteur est une panne, pas un choix de l'utilisateur) et une alerte est journalisée.
  La même égalité est vérifiée pour les deux exercices touchés ; mars 2027 clôt le plan mensuel sans égalité annuelle à tenir.
- **D-1110-6 — Valeurs de référence de la maquette** (jeu « Avec le camion », dette existante comprise) :

  | Mois | Apr. 2026 | Mai | Juin | … | Déc. 2026 | Janv. 2027 | Févr. | Mars |
  |---|---:|---:|---:|---|---:|---:|---:|---:|
  | Solde du mois | 808 103 | 149 757 | 149 757 | … | 149 764 | 173 115 | 173 115 | 173 115 |
  | Solde cumulé | 1 574 013 | 1 723 770 | 1 873 527 | … | **2 772 076** | 2 945 191 | 3 118 306 | 3 291 421 |

  avril 2026 : ventes encaissées 4 003 999, apport 6 250 000, prêt reçu 25 000 000, achats −2 248 046, charges d'exploitation
  −622 768, impôt et besoin en fonds de roulement −160 094, investissement du camion −31 375 000, échéance du prêt 0, échéance
  de la dette existante −39 988. Les **invariants** (ouverture 765 910, décembre 2 772 076, somme des soldes d'avril à décembre
  = 2 006 166) sont la référence ; les autres cellules sont recalculées par le moteur et la maquette est corrigée si une cellule
  diffère de plus d'un franc.
- **D-1110-7 — Les mois sous zéro** : `moisNegatifs[]` liste les mois dont le solde cumulé est négatif (référence : aucun). La
  synthèse du dossier (STORY-1086) et les points de vigilance les citent.
- **D-1110-8 — Le fichier Excel** : `POST /tresorerie-mensuelle/export` (préparer) produit le plan en `.xlsx` comme **document du
  dossier** (contrat de STORY-1104, `origine = GENERE`, `cible = PIECE_EXIGENCE`), avec un **aperçu** dans l'application avant
  téléchargement ; il reprend les mêmes cellules que la réponse (jamais recalculées).
- **D-1110-9 — Pas de nouveau droit** (consulter, préparer), même portée que 1083 ; le manifeste M49 passe en 0.3.0 (`GET
  /tresorerie-mensuelle` en lecture seule). Un dossier `BROUILLON` seulement pour l'export. Piste d'audit : aucun type neuf.

## Critères d'acceptation

- **AC-1** : l'ouverture 765 910 au 01/04/2026, le solde cumulé de décembre 2 772 076 et l'égalité avec le plan annuel sont écrits
  en dur dans le test ; la somme des douze soldes égale la variation des 12 mois.
- **AC-2** : les échéances du prêt sont celles de l'échéancier de 1084 (0 puis −658 346, jamais lissées) ; le décaissement du camion
  tombe en avril.
- **AC-3** : sans projection retenue, ou sans date d'acquisition, la réponse est `INCALCULABLE` avec son motif, jamais 0.
- **AC-4** : un moteur volontairement faussé d'un franc répond 422 `ECART_AVEC_LE_PLAN_ANNUEL` (mutation sur le contrôle) ; l'écart
  d'arrondi se reporte sur décembre.
- **AC-5 (voir)** : l'Excel exporté a un aperçu dans l'application avant téléchargement.
- **AC-6** : droits et portée comme 1083 ; contrat publié, typé dans l'OpenAPI, annoncé dans « ⚠ Contrats » avant le code.

## Mise à jour du 2026-12-01 (groupe C, lot 8) — ce que le code fait, décidé avant le code

État hérité : 1104, 1105 et 1106 livrées (bilan `dev` `90491ad`, manifeste 0.5.0). La projection annuelle avec les
emprunts du dossier (1084, `…/indicateurs`) et son plan de financement existent ; **STORY-1111 n'est pas faite** : le jeu
« Avec le camion » n'existe pas encore, et rien dans un jeu d'hypothèses ne sépare l'activité actuelle du projet.

- **D-1110-10 — La source des montants annuels** : la projection du scénario retenu **avec les emprunts du dossier
  injectés** (la même lecture que `…/indicateurs`, D-1084-8), et son plan de financement (D-1084-11). Par exercice :
  ventes encaissées = `produits` ; achats = `coutDesVentes` ; charges d'exploitation = `chargesExploitation` + la part
  des charges financières qui ne vient pas des échéanciers (le coût du découvert) ; impôt et besoin en fonds de roulement
  = `impot.du` (0 sans impôt calculable) + `variationBfr` ; investissements = −`fluxInvestissement` ; apports = les
  apports du jeu (D-1084-9) ; les prêts et leurs échéances viennent des **échéanciers** (D-1110-11). Les dotations ne
  décaissent rien. Ces lignes somment, sur l'exercice, **exactement** la variation de trésorerie du plan annuel.
- **D-1110-11 — Prêts reçus et échéances, à leur date** : chaque emprunt est reçu le mois de sa `dateDebut` (le prêt
  demandé tiré du projet commence à la date d'acquisition, D-1104-8) ; chaque échéance (capital + intérêts) tombe le
  mois de sa date, jamais lissée. Nature `DEMANDE` ⇒ ligne « échéances du prêt demandé », `EXISTANT` ⇒ « échéances de
  la dette existante ».
- **D-1110-12 — La part du projet** : l'**investissement** du projet (son coût, D-1104-5) et l'**apport** du projet
  (D-1104-5) tombent le mois d'acquisition, **bornés** par ce que la projection porte pour l'exercice (le reste est
  l'activité actuelle, lissée) ; si la projection porte moins que le projet, un avertissement le dit
  (`INVESTISSEMENT_DU_PROJET_HORS_PROJECTION`, `APPORT_DU_PROJET_HORS_PROJECTION`), jamais un chiffre inventé. La part
  d'**exploitation** du projet (chiffre d'affaires, achats, charges, et l'impôt et le BFR qu'il entraîne) : le moteur la
  sait répartir (du mois d'acquisition à décembre, puis sur douze mois), mais **aucune donnée ne la porte avant
  STORY-1111** (le jeu « Avec le camion » portera les hypothèses du projet) ; d'ici là, toute l'exploitation est
  l'activité actuelle, lissée sur l'exercice, et la réponse le dit : `ventilationExploitation: 'EXERCICE_ENTIER'`
  (1111 servira `'PROJET_DES_L_ACQUISITION'`). L'égalité de décembre tient dans les deux cas.
- **D-1110-13 — L'arrondi** : chaque part mensuelle est le quotient entier (tronqué vers zéro) ; **l'écart d'arrondi va
  au mois de décembre de chaque exercice**. Le second exercice est calculé en entier (janvier → décembre) pour vérifier
  sa propre égalité ; les douze mois servis s'arrêtent avant (mars dans la référence), sans report en mars (écart avec
  le « puis mars » de D-1110-3 : ainsi les mois servis de l'exercice suivant restent égaux entre eux).
- **D-1110-14 — L'horizon** : l'exercice d'acquisition doit être l'un des trois exercices projetés et les douze mois ne
  pas en sortir ; sinon `INCALCULABLE`, motif **`ACQUISITION_HORS_HORIZON`** (neuf). Motifs fermés :
  `SCENARIO_NON_RETENU`, `DATE_ACQUISITION_ABSENTE`, `SCENARIO_INTROUVABLE`, `EXERCICE_DE_BASE_SANS_MILLESIME`,
  `VENTILATION_FINANCEMENT_INDETERMINEE` (repris de 1084), `ACQUISITION_HORS_HORIZON`.
- **D-1110-15 — La forme servie** (D-1110-1 précisée) : `{ statut, motif, scenario, dateAcquisition,
  ventilationExploitation, ouverture: { date, montant }, mois: [ { mois, tresorerieOuverture, encaissements: { ventes,
  apports, pretsRecus, total }, decaissements: { achats, chargesExploitation, impotEtBfr, investissements,
  echeancesPretDemande, echeancesDetteExistante, total }, soldeMois, soldeCumule } ], moisNegatifs[], controle: {
  decembre: { mois, mensuel, annuel, egal }, exercices: [ { exercice, mensuel, annuel, egal } ] }, avertissements[] }`.
  Encaissements positifs, décaissements **négatifs** (comme la maquette) ; un `INCALCULABLE` sert `mois: []`, `ouverture`
  et `controle` à `null`.
- **D-1110-16 — Le contrôle** (D-1110-5) : pour chaque exercice touché, le solde cumulé de décembre doit égaler au franc
  la trésorerie de clôture du plan de financement ; sinon `422 ECART_AVEC_LE_PLAN_ANNUEL` (`details.exercices`) et une
  **erreur journalisée** (logger du service). Le moteur est un fournisseur injecté : un moteur faussé d'un franc se
  substitue dans le test (AC-4).
- **D-1110-17 — L'export** : `POST …/tresorerie-mensuelle/export` (préparer, brouillon seul ⇒ sinon `409` comme les
  écritures de 1083) ; plan `INCALCULABLE` ⇒ `422` avec le motif pour code ; un écart ⇒ `422 ECART_AVEC_LE_PLAN_ANNUEL`.
  Il produit un `.xlsx` (exceljs, déjà au service) des **mêmes cellules** que la réponse, rangé comme document du dossier
  (contrat de 1104) : `origine: GENERE`, `cible: PIECE_EXIGENCE`, `cibleId: PLAN_TRESORERIE_MENSUEL`, nom
  `plan-de-tresorerie-mensuel.xlsx` ; un second export remplace le premier (`REMPLACE`, historique). Réponse `201` : le
  document (forme de `POST …/documents`). Piste d'audit : `FINANCEMENT_MODIFIE`, geste du document (aucun type neuf).
- **D-1110-18 — L'aperçu** (AC-5) : `GET …/documents/{id}/apercu` d'un tableur **généré par le service** sert
  `mode: 'TABLEAU'` et `tableau: { feuille, lignes }`, **relu des octets du fichier** (ce qui se voit est ce qui se
  télécharge). Un tableur **déposé** reste `422 APERCU_INDISPONIBLE` : lire un fichier reçu est l'affaire de la
  conversion de D (STORY-1213).
- **D-1110-19 — Droits, portée, manifeste** : aucun droit neuf (consulter pour lire, préparer pour exporter), même
  portée que 1083 (contrôleur niché neuf `FinancementTresorerieController`, gardes de compte mises à jour). Manifeste
  M49 **0.6.0** : `GET …/tresorerie-mensuelle` en lecture seule. Aucune migration, aucune dépendance neuve.
- **D-1110-20 — `moisNegatifs`** : les mois (`AAAA-MM`) des douze dont le solde cumulé est strictement négatif.
- **D-1110-21 — La référence du test** (D-1110-6) : les invariants sont écrits en dur (ouverture 765 910 au 01/04/2026,
  décembre 2 772 076 = 850 000 + 1 922 076, somme d'avril à décembre 2 006 166) sur un jeu annuel cohérent : projet
  24 000 000 de ventes, 10 800 000 d'achats, 3 000 000 de charges ; camion 31 250 000 + entretien 125 000 par mois
  (31 375 000 en avril) ; apport 6 250 000 ; prêt 25 000 000 (0 puis −658 346) ; dette existante −39 988. **Les cellules de
  la maquette ne sont pas cohérentes avec ses invariants** (l'activité de janvier à mars y perd 28 030 par mois, celle
  d'avril 325 230) : elles sont recalculées par le moteur et la maquette se corrige (cellules publiées à la livraison).
  Le second exercice prend la trésorerie de clôture 2027 de STORY-1111 (5 049 374).

## Livraison (2026-12-01) — groupe C, lot 8, n° 8

- **Code** : `prospera-bilan-service` **#201** (`dev` **88bad83**, head `9214287`, départ `90491ad` inchangé jusqu'à la fusion,
  arbre identique), dossier de C `src/modules/financement` (`tresorerie/`, `financement-tresorerie.controller.ts`,
  `dto/tresorerie-response.dto.ts`, l'aperçu `TABLEAU` et `inscrireGenere` de `documents/`, `ApercuDocumentDto`, les codes de
  `financement.refus.ts`) et les communs annoncés : les deux gardes de compte (35 contrôleurs, 30 nichés ; e2e de portée 30,
  hors consolidation 18), la copie à l'octet du manifeste 0.6.0 (`86b6d8e8…`) et son `ORIGINE.json` (`2a78fdc`). Le moteur du
  prévisionnel (`modules/bilan/projection/`) n'est que lu. Aucune migration, aucune dépendance.
- **Ce qui est livré** : `GET …/tresorerie-mensuelle` (D-1110-15) ; `POST …/tresorerie-mensuelle/export` (document `GENERE`,
  historique) ; l'aperçu `TABLEAU` d'un tableur généré ; `422 ECART_AVEC_LE_PLAN_ANNUEL` et l'erreur journalisée ; le motif
  `ACQUISITION_HORS_HORIZON` ; les avertissements `INVESTISSEMENT_DU_PROJET_HORS_PROJECTION`, `APPORT_DU_PROJET_HORS_PROJECTION`.
- **Les cellules de la référence recalculées** (D-1110-21 ; la maquette se corrige) : ouverture **765 910** au 01/04/2026 ; solde
  du mois avril **808 104** (maquette 808 103), mai → novembre **149 758** (149 757), décembre **149 756**, janvier → mars 2027
  **189 776** (173 115 : la maquette ne tenait pas la trésorerie 2027 de 1111) ; cumulés 1 574 014, 1 723 772, 1 873 530, …,
  décembre **2 772 076**, puis 2 961 852, 3 151 628, 3 341 404 ; somme d'avril à décembre **2 006 166** ; décembre 2027 =
  5 049 374. Avril, ligne à ligne : ventes 4 003 999, apport 6 250 000, prêt 25 000 000, achats −2 110 940 (maquette
  −2 248 046), charges −622 768, impôt et BFR −297 199 (−160 094), investissements −31 375 000, échéance du prêt 0, dette
  existante −39 988.
- **Preuves** :
  - unitaires (Node 25, par chemin) : `tresorerie-mensuelle.spec.ts` 22 (AC-1 en dur : 765 910, 2 772 076 = 850 000 +
    1 922 076, 2 006 166, 5 049 374 ; AC-2 ; arrondi sur décembre, mars sans report ; janvier, décembre ; horizon ; mois sous
    zéro), `entree-du-dossier.spec.ts` 6 (D-1110-10 → 12), `tresorerie-mensuelle.service.spec.ts` 15 sur le **vrai moteur
    annuel** (chaque décembre égal au plan de `…/indicateurs` ; AC-3 ; AC-4 : moteur faussé d'un franc ⇒ 422 et une erreur
    journalisée, en 2026 comme sur le seul 2027 ; export et tableau relu), `documents-financement.service.spec.ts` +5 ;
  - e2e `test/financement-tresorerie.e2e-spec.ts` **10/10** (vraies gardes, vrais services ; le dossier construit par l'API :
    pro forma, prêt proposé d'office, dette existante, scénario retenu ; AC-1 → AC-6, l'OpenAPI) ;
  - Node 24 (image `verification` depuis l'archive LF de `9214287`) : unitaires **389 suites (13 209 réussis, 9 sautés)**, e2e
    **49 suites (3 800/3 800)** ;
  - mutations : **26/26 tuées** (moteur 12, mise en forme 8, service 3, classeur 1, documents 2), dont AC-4 (contrôle
    toujours vrai, écart ignoré, décembre seul vérifié) ;
  - `docker compose -p grp-c up` de bilan depuis l'image de HEAD (§1.5 : module Nest changé) : sain (healthy, /health mongodb et
    kafka up) ; `GET …/tresorerie-mensuelle` et `POST …/export` 401 sans jeton ; les deux routes dans l'OpenAPI ; verrou pris
    une fois (11:33 → 11:50), rendu ;
  - lint des fichiers touchés, `tsc` vert.
- **Ouvert** : recopie de `financement` 0.6.0 au catalogue → **B** (SHA de bilan envoyé à la fusion) ; la part d'exploitation du
  projet (`PROJET_DES_L_ACQUISITION`) → **STORY-1111** (le jeu « Avec le camion ») ; à **A** (FE-157) : D-1110-15, l'aperçu
  `TABLEAU` (D-1110-18), les cellules corrigées de la maquette ; à **D** (1213) : le mode `TABLEAU` (informé).

## Correction du 2026-12-29 — les arrondis au franc (groupe C)

- **D-1110-22 — Un franc d'arrondi ne refuse plus le plan.** La projection calcule en centimes, puis chaque montant est
  arrondi au franc à part : la somme des lignes pouvait manquer la clôture d'un franc, et le plan répondait 422
  `ECART_AVEC_LE_PLAN_ANNUEL`. L'écart, de 5 F au plus par exercice (onze montants, un demi-franc chacun), va maintenant sur
  « Impôt et BFR », une ligne calculée. Un écart plus grand n'est pas un arrondi : il est toujours refusé.
- Le plan de financement annuel s'enchaîne : chaque exercice s'ouvre sur la clôture d'avant, au franc. Il pouvait se
  contredire d'un franc d'un exercice à l'autre. Dans bilan #269, avec les corrections de STORY-1111.

## Hors périmètre

- Un plan de trésorerie sur plus de 12 mois ou à la semaine.
- Le saisonnier : les flux sont lissés ; une saisonnalité par activité viendra avec le référentiel sectoriel.
- Le scénario prudent mensuel : le plan mensuel porte la projection retenue seule (le prudent reste annuel, STORY-1111).
