# STORY-1148 : Les contrôles avant de clore un mois

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#25** (`dev` `8f37b1d`), platform-catalog-service
**#98** (`dev` `cd84af9`) ; fiche et contrat annoncés avant la fusion du code (stories **#1126**) ; voir « Livraison ». Lot 8 de B, n° 3,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 3 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-272 · **Points :** 8 · **Dépôts :** `prospera-comptabilite-service` (tout sauf `import-ecritures` et
`automatisation`, à D) ; `platform-catalog-service` (recopie du manifeste `comptabilite` 0.8.0) ; `prospera-stories`
(source du manifeste). **Aucun droit neuf, aucun fait neuf.**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1148, AC-1 → AC-5 ; renvois de 1144 AC-4, 1146 AC-4,
1153 AC-4, 1154 AC-3 et AC-5, 1161 AC-2) ; `frontend-stories/FE-160.md` (« Écarts » 1, 3, 4, 5, 6 ; questions 2 et 4) ;
fiche STORY-1147 (point d'accroche `exigerLesBloquants`, D-1147-15) ; paquet fiscal du Togo 2026 (`balance-service`,
`tva.tauxStandard`) ; code relu sur `origin/dev` de la comptabilité **`43a70b9`** et de la balance (rapprochement, STORY-090).

---

## Pourquoi

STORY-1147 clôt un mois et le verrouille, mais ne contrôle que le brouillard. Le comptable doit savoir **avant** de clore
ce qui bloque (à corriger) et ce qui doit être expliqué (un motif, à la piste) ; l'associé ne clôt qu'un mois propre.

## Ce qui existait (relu avant d'écrire)

- `PeriodesService.clore` lit le grand livre dans sa transaction et appelle `exigerLesBloquants` (brouillard seul,
  `BROUILLARDS_A_VALIDER`) : c'est le point d'accroche annoncé par 1147.
- Le grand livre (966) rend, par compte, l'ouverture, les à-nouveaux et les mouvements d'une période ; les lignes de
  collectif portent leur tiers (968) ; le plan de journaux arrêté dit la nature de chaque journal (`VENTES`…).
- **Aucun état de rapprochement d'un compte du journal** : `balance-service` rapproche les relevés des **cahiers**
  (STORY-090) ; FE-049 n'expose aucun état. **Aucun registre des immobilisations** (STORY-1146, n° 6 du lot).
- Le taux de TVA n'est pas connu de la comptabilité ; il est dans le paquet fiscal (`balance-service`,
  `paquet-fiscal-togo-2026.json`, `tva.tauxStandard` = 0,18, art. 195 CGI).

## Contrat annoncé avant la fusion du code (2026-12-01)

Manifeste `comptabilite` **0.8.0** (ajout seul) : la route de lecture `GET …/periodes/{periode}/controles` dans
`routesLectureSeule`. Aucun droit neuf, aucun fait neuf.

| Route | Droit | Réponse |
|---|---|---|
| `GET /dossiers/{d}/exercices/{e}/periodes/{AAAA-MM}/controles` | `comptabilite:dossier:consulter` | 200 `ControlesDuMoisDto` (rien d'écrit) |
| `POST /dossiers/{d}/exercices/{e}/periodes/{AAAA-MM}/controles/{code}/levee` `{ motif }` | `comptabilite:ecriture:valider` | 201 `ControlesDuMoisDto` |
| `PUT /dossiers/{d}/controles-de-cloture/reglages` `{ toleranceTvaPointsDeBase }` | `comptabilite:periode:cloturer` | 200 `ReglagesDesControlesDto` |

`ControlesDuMoisDto` : `dossierId`, `exerciceId`, `periode`, `du`, `au`, `statutDeLaPeriode` (`OUVERTE` | `CLOTUREE`),
`referentiel`, `version` (de la déclaration), `peutEtreClos`, `bloquants[]`, `aExpliquer[]`, `leves[]` (codes),
`controles[] { code, gravite (BLOQUANT | A_EXPLIQUER), libelle, statut (PASSE | BLOQUE | A_EXPLIQUER | LEVE |
NON_EVALUE), message (la phrase, null si le contrôle passe), comptes[] (préfixes regardés), constats[] { compte,
tiersId?, date?, montant (débit − crédit, négatif : créditeur) }, ecritures[] { ecritureId, numero, journal,
dateEcriture, statut } (la liste cliquable), tva? { chiffreDAffaires, tva, tauxConstatePointsDeBase | null,
tauxPointsDeBase, tolerancePointsDeBase, toleranceDuDossier }, empreinte | null, levee { motif, leveePar, leveeLe,
valable } | null }`.

`ReglagesDesControlesDto` : `dossierId`, `version`, `toleranceTvaPointsDeBase`, `modifiePar`, `modifieLe`.

**Codes de la déclaration `controles-de-cloture@1` 1.0.0** (SN ; SMT = SN ; CIMA et SFD-BCEAO : le brouillard seul) :

| Code | Gravité | Règle | Comptes |
|---|---|---|---|
| `BROUILLARD_DU_MOIS` | BLOQUANT | brouillard daté jusqu'au dernier jour (commun) | — |
| `CAISSE_CREDITRICE` | BLOQUANT | jamais créditeur en fin de journée | 57, 55 |
| `VIREMENTS_INTERNES_NON_SOLDES` | BLOQUANT | soldé au dernier jour | 585 |
| `COMPTE_D_ATTENTE_NON_SOLDE` | À EXPLIQUER | soldé au dernier jour | 471 |
| `DETTES_SOCIALES_NON_PAYEES` | À EXPLIQUER | payé à l'échéance | 421, 422 (mois) ; 431, 447 (mois suivant) |
| `CLIENT_CREDITEUR` | À EXPLIQUER | solde du tiers débiteur ou nul | 411 |
| `FOURNISSEUR_DEBITEUR` | À EXPLIQUER | solde du tiers créditeur ou nul | 401 |
| `BANQUE_NON_RAPPROCHEE` | À EXPLIQUER | état de rapprochement du mois, sans écart | 52 |
| `IMMOBILISATIONS_ECART_REGISTRE` | À EXPLIQUER | registre = grand livre (non évalué avant 1146) | 2 |
| `TVA_INCOHERENTE` | À EXPLIQUER | TVA facturée / CA taxable du journal des ventes, au taux ± tolérance | 443 / 70 ; 1 800 pb ; 50 pb |

**Refus** : la clôture d'un mois (`POST …/cloture`) rend, après `BROUILLARDS_A_VALIDER` (inchangé), **409
`CONTROLES_BLOQUANTS`** puis **409 `POINTS_A_EXPLIQUER`** (`details { periode, codes }`, codes séparés par des virgules).
La levée : 404 `CONTROLE_INCONNU`, 409 `CONTROLE_BLOQUANT` (un bloquant se corrige), 409 `RIEN_A_EXPLIQUER`
(`details.statut`), 409 `PERIODE_DEJA_CLOSE`, 409 `EXERCICE_CLOS`, 400 (motif). Les réglages : 400 hors de 0 à 10 000.

**Piste** : `CONTROLE_LEVE` (périodes, code, motif, empreinte, version) ; l'entrée `PERIODE_CLOTUREE` reçoit
`pointsLeves` et `controles` (la version). **Collections** (en ajout seul) : `levees_de_controle`,
`reglages_des_controles` (au plan d'effacement C13). **Pour 1161** (programme de travail) : `ControlesService` est
exporté par `PeriodesModule` (`evaluer`, sans jeton).

## Ce qui doit être vrai à la fin

| AC | Critère | Où |
|---|---|---|
| AC-1 | Bloquants : brouillard du mois ; caisse ou monnaie électronique créditrice à une date du mois ; 585 non soldé au dernier jour | D-1148-4, 11 |
| AC-2 | À expliquer, levée motivée écrite à la piste : 471 ; 421, 422, 431, 447 après la date de paiement ; client créditeur ; fournisseur débiteur ; banque sans état ou avec écart ; écart registre / grand livre | D-1148-3, 5, 7, 8, 9, 12, 13 |
| AC-3 | TVA facturée rapportée au CA taxable du journal des ventes, au taux du paquet fiscal, tolérance paramétrée par dossier | D-1148-6, 10 |
| AC-4 | Code, gravité, comptes, écritures concernées ; codes et gravités en donnée versionnée | D-1148-1, 14 |
| AC-5 | `GET …/periodes/{periode}/controles` sans rien écrire ; servi au programme de travail (1161) | D-1148-2 |

## Décisions retenues par défaut (contestables)

- **D-1148-1 — Une donnée versionnée, par référentiel** : `src/periodes/controles/controles-de-cloture.json`
  (`controles-de-cloture@1`, version 1.0.0), vérifiée au chargement (une déclaration hors contrat empêche le démarrage),
  comme `comptes-d-ecart@1`. Le service ne connaît que les règles (évaluateurs) ; codes, gravités, libellés, comptes,
  délais, taux et tolérance par défaut sont dans la donnée. SMT renvoie à SN ; CIMA et SFD-BCEAO n'ont que le brouillard
  (plans d'une autre nature, à faire valider par un expert).
- **D-1148-2 — Une seule évaluation, pure** (`controles.ts`), nourrie par une lecture (grand livre du mois, une
  agrégation à facettes, brouillards, levées, réglages) : la route la joue hors transaction et n'écrit rien ; la clôture
  la joue **dans sa transaction** (D-1147-15), au même instant que ce qu'elle écrit.
- **D-1148-3 — Les droits** (FE-160, écart 5 et question 2) : lever, `comptabilite:ecriture:valider` (le collaborateur
  prépare et lève, l'associé clôt) ; régler la tolérance, `comptabilite:periode:cloturer` (associé) ; lire,
  `comptabilite:dossier:consulter`. Aucun droit neuf, rien à demander à D.
- **D-1148-4 — La clôture exige aussi les points expliqués** (FE-160 : « Clore » grisé tant qu'il reste un point) : 409
  `CONTROLES_BLOQUANTS`, puis 409 `POINTS_A_EXPLIQUER` ; un contrôle `NON_EVALUE` ne bloque pas. Le refus du brouillard
  garde son code de 1147 (`BROUILLARDS_A_VALIDER`), d'abord. La piste de la clôture dit les points levés qu'elle accepte.
- **D-1148-5 — Une levée couvre le constat tel qu'il est** : elle porte l'empreinte SHA-256 du constat (code, comptes,
  tiers, dates, montants ; CA et TVA). Un constat qui change (un montant, un compte de plus) la rend caduque (`valable:
  false`, le point revient). La plus récente du code pour le mois fait foi ; un point levé se relève. Elle survit à une
  réouverture si le constat est le même. Un bloquant ne se lève pas. Un mois clos ne se lève plus
  (`PERIODE_DEJA_CLOSE`).
- **D-1148-6 — La tolérance de la TVA** est un réglage du **dossier** (tous ses exercices), en points de base, en
  versions ajoutées (la plus récente vaut) ; par défaut 50 (le demi-point de FE-160). Le **taux** (1 800 pb) est dans la
  déclaration, relevé du paquet fiscal du Togo 2026 (`tva.tauxStandard`) : la comptabilité ne connaît pas le pays du
  dossier. **Nommé pour plus tard** : le taux par pays quand la comptabilité le saura (FE-160, écart 6 : D tient le
  paquet fiscal).
- **D-1148-7 — La banque** (FE-160, écart 3) : aucun état de rapprochement n'existe pour un compte du journal ; le port
  `SourceDesRapprochements` est posé, sa source par défaut n'en rend aucun. Chaque compte 52 mouvementé dans le mois ou
  non soldé est donc **à expliquer** chaque mois (lecture littérale de l'AC-2), avec un motif (« rapproché sur le relevé
  papier »). Le jour où un rapprochement du journal existe, il se branche sur le port.
- **D-1148-8 — Les dettes sociales** : « après la date de paiement » se lit comme un délai en mois (donnée) — 421 et
  422 se paient dans le mois (soldés au dernier jour) ; 431 et 447 le mois suivant (ce qui était dû au premier jour du
  mois, à-nouveaux compris, est débité dans le mois).
- **D-1148-9 — L'écart registre / grand livre** (1146 AC-4) est déclaré mais `NON_EVALUE` tant que le registre
  n'existe pas ; il ne bloque pas. STORY-1146 le branchera.
- **D-1148-10 — Le chiffre d'affaires taxable** : le 70 net (crédit − débit) des pièces du mois aux journaux de nature
  `VENTES` qui portent une TVA (443) ; la TVA facturée, le 443 net de ces journaux. Comparaison exacte en entiers :
  |TVA × 10 000 − taux × CA| > tolérance × |CA| ; un avoir se juge en valeur absolue ; une TVA sans CA est à expliquer.
- **D-1148-11 — La caisse** (57 et 55, filet de 1153) : le solde de fin de journée ; le premier jour créditeur, compte par
  compte, avec les écritures de ce jour ; un solde créditeur hérité du mois d'avant est signalé dès le premier jour
  (1153 AC-4).
- **D-1148-12 — 471** est le compte d'attente de l'épic ; le plan 2.4 le nomme « Débiteurs et créditeurs divers » : la
  donnée le dit, modifiable par une version de plus.
- **D-1148-13 — Client et fournisseur** : par tiers, tous ses comptes de la racine additionnés ; une ligne sans tiers,
  par compte.
- **D-1148-14 — Les écritures citées** : les 20 dernières par compte, jour ou tiers ; 50 au plus par contrôle, sans
  doublon, triées par date ; un brouillard est cité par son numéro provisoire.

## Réponse aux « Écarts » de FE-160

- **1 (backend 1148)** : servi (cette story). **3 (rapprochement)** : D-1148-7. **4 (caisse jugée jour après jour)** :
  servi, D-1148-11. **5 (qui lève)** : D-1148-3. **6 (tolérance)** : D-1148-6 ; 0,5 point est la valeur par défaut,
  réglable par dossier. Route de levée : celle que supposait la maquette (`POST …/controles/{code}/levee { motif }`).
- Le motif « choisi dans une courte liste ou écrit » (question 4) : le serveur prend le texte ; la liste est à l'écran.

## Hors périmètre

Le registre des immobilisations (1146) ; un rapprochement bancaire du journal ; le taux de TVA par pays ; l'écran
(FE-160, à A) ; le relais du BFF (la comptabilité n'y est pas relayée).

## Livraison (2026-12-01)

- **prospera-comptabilite-service #25** : `6296d07` (la story), `90a0d2a` (le socle), `8f37b1d` (deux cas pour deux
  mutants survivants) sur `dev` ; `headRefOid` `85b0d25`, arbres identiques ; aucune PR de D en vol, `origin/dev`
  inchangé depuis `43a70b9`. `src/periodes/controles/` (donnée, règles, évaluation pure, service, contrôleur, schémas,
  vue) ; `exigerLesBloquants` de 1147 appelle l'évaluation dans la transaction ; plan d'effacement ; manifeste 0.8.0.
- **platform-catalog-service #98** (`dev` `cd84af9`) : `comptabilite` 0.8.0 recopié depuis `prospera-stories@1ad981d`,
  seul manifeste changé (`manifestes:garde` verte, 48 ; suites `manifeste` 79/79).

### Preuves

- **Node 25, sur le poste** : 79 suites, 75 vertes, 1 163 tests ; les 4 rouges sont celles du poste (`gardes`,
  `etat-publie` : client Kafka natif ; `series-des-journaux` ; la copie du manifeste, vérifiée à l'octet contre la
  source du worktree). Lint 0 sur les fichiers touchés ; `tsc` 0.
- **Node 24, image `verification`** depuis l'archive du commit : **79/79 suites, 1 182 tests verts** (3 sautés).
- **`docker compose -p grp-b --profile comptabilite up`** : service sain, `/api/v1/health` `ok`.
- **Socle sur une pile neuve** (Mongo 8 rs0, vrai Kafka) : **6 suites, 99 tests verts** — `controles` (neuve : janvier,
  la banque à expliquer, les refus de la levée, la levée du collaborateur à la piste avec l'empreinte, la clôture qui
  porte `pointsLeves`, `PERIODE_DEJA_CLOSE` ; février, chaque contrôle en défaut avec ses constats et ses écritures,
  l'ordre `BROUILLARDS_A_VALIDER` → `CONTROLES_BLOQUANTS` → `POINTS_A_EXPLIQUER`, la tolérance réglée par l'associé,
  la levée caduque quand le 471 bouge, la clôture), `periodes` et `cloture` (les points levés avant de clore ;
  janvier refusé `POINTS_A_EXPLIQUER` puis clos), `factures`, `ecritures`, `instance`. La première passe est sortie en 1,
  toutes suites vertes (« Cannot log after tests are done » du relais à l'arrêt de `factures`) ; repasse
  `factures` + `controles` : exit 0.
- **Mutation** : **18/18** mutants rouges sur une assertion (`controles.ts` : sens, solde hérité, premier jour
  créditeur, délais 0 et 1, sens des tiers, banque mouvementée, écart, borne et valeur absolue de la TVA, TVA sans CA,
  solde, validité de la levée, gravité, `peutEtreClos`, ordre des refus, levée d'un point qui passe, limite des
  écritures citées). Deux avaient d'abord survécu : deux cas ajoutés (`8f37b1d`).
- **Verrou Docker** 05:09 → 05:15 et 05:16 → 05:17, rendu par la trappe du script ; C et D prévenus.

### Écarts à l'annonce

- Aucun sur le contrat.
- Nommé pour plus tard : un rapprochement bancaire du journal (à brancher sur `SourceDesRapprochements`) ; le registre
  des immobilisations (1146 branche `IMMOBILISATIONS_ECART_REGISTRE`) ; le taux de TVA par pays du dossier ; un contrôle
  pour CIMA et SFD-BCEAO (validation d'un expert).
