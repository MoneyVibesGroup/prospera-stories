# STORY-1156 : Les relevés de mobile money — le profil déclaré par le cabinet (moitié sans opérateur, D-L8-12)

Status: done — **livrée le 2026-12-01** : balance-service **#185** (`dev` `95ce641`) ; fiche et contrat annoncés avant
le code (stories **#1200**). Lot 8 de B, n° 10,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 10 et §2.4 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-273 · **Points :** 5 · **Dépôt :** `balance-service` (`modules/tresorerie`, profils de relevés,
`modules/rapprochement`). **Dépend de :** STORY-1155 (portefeuilles, comptes `5520<rang>`, journaux `MM<rang>`,
comptabilité #34), 1144 (encaissement affecté, canal et frais), 1153 et 1154 (trésorerie jamais créditrice, arrêté).
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1156, AC-1 → AC-4) ; plan du lot 8 §2.4 et
**D-L8-12** (la story se coupe en deux, sans format supposé) ; `coordination/recherche-cnss-mobile-money-2026-11-27.md`
§2 (aucun relevé réel ni format public trouvé) ; `frontend-stories/FE-162.md` (attendu 4, AC-3, routes « à confirmer »
`POST …/tresorerie/releves` et `GET …/portefeuilles/{id}/suspens`, « Écarts » 2, 3 et 9) ; fiche STORY-1155 (D-1155-11 :
frais `6317`, commissions `7072` ; « Ce qui dépend des relevés réels ») ; code relu sur `origin/dev` de balance
**`53146ea`**.

---

## Pourquoi

Le comptable importe le relevé que l'opérateur lui donne, tel quel, et le rapprochement se fait. Aucun relevé réel de
Mixx by Yas ni de Moov Money n'a été trouvé en ligne (27/11) : la story livre au lot 8 **tout ce qui ne dépend d'aucun
opérateur** (D-L8-12). Le cabinet déclare lui-même, à l'import, quelle colonne est la date, la référence, le sens, le
montant, les frais, le solde, et comment s'écrivent une date et un montant ; ce profil est retenu par portefeuille et
resservi au relevé suivant. Les deux profils tout faits attendent deux relevés réels anonymisés par opérateur.

## Ce qui existait (relu avant d'écrire)

- **Profils d'import de cible `RELEVE`** (088, 089, 409) : profil du cabinet (`orgId`), nom unique, format de fichier,
  séparateur, encodage, devise (RELEVE seulement, `DEVISE_HORS_CIBLE` sinon), ligne d'en-tête, ligne de début, mapping
  de colonnes (`date`, `libelle`, conventions A `debit`/`credit`, B `montant` signé, C `montant` + `sens` +
  `valeursCredit`/`valeursDebit`, `reference`, `soldeApres`), signature des en-têtes (détection à `/analyser`).
- **Import d'un relevé** (089, 402, 407, 409) : `POST /api/v1/dossiers/{d}/tresorerie/{compteId}/releves` (aperçu par
  défaut, `dryRun=false` persiste) ; `profilImportId` **exigé** ; date lue ISO ou `JJ/MM/AAAA` seulement, sans heure ;
  montant deviné par `parseMontant` (le dernier séparateur est décimal : « 1.500 » est lu 1,5 — un montant en francs
  CFA écrit avec un point de milliers est faux) ; empreinte anti-doublon avec rang ; contrôle de continuité des soldes,
  non bloquant ; totaux ; lots retirables ; **PDF refusé** (`RELEVE_PDF_NON_SUPPORTE`).
- **Comptes de trésorerie** par dossier, de type `BANQUE`, `MOBILE_MONEY`, `CAISSE`, `MICROFINANCE`, avec compte
  comptable facultatif : un portefeuille de 1155 y est un compte `MOBILE_MONEY` de compte comptable `5520<rang>`.
- **Rapprochement** (090) relevé ↔ cahiers : règles `EXACTE` (montant, sens, tolérance de dates ; seule appliquée,
  unique des deux côtés), `FLOUE`, `GROUPEE` (proposées) ; **la référence n'y entre pas** ; les lignes non appariées
  des deux côtés sont listées par `GET …/rapprochement/ecarts` (`EN_ATTENTE`), `ECARTE` seulement par une décision
  humaine motivée (`JUSTIFIE`).
- **Rien** : ni colonne de frais ou de commissions, ni format de date ou de montant déclaré, ni profil retenu par
  compte, ni solde d'ouverture ou de clôture du relevé, ni appariement par référence.

## Contrat annoncé avant le code (2026-12-01)

Tout est **ajouté** à l'OpenAPI vivant de `balance-service` (A génère ses types). **Aucune route neuve, aucun droit,
aucun fait, aucune migration, aucune collection** ; manifeste `balance` inchangé (pas de recopie au catalogue).

| Route | Ce qui change |
|---|---|
| `POST /api/v1/dossiers/{d}/imports/profils`, `PATCH …/profils/{id}` | `formatDate?` (`JJ/MM/AAAA` \| `MM/JJ/AAAA` \| `AAAA-MM-JJ`), `separateurDecimal?` (`VIRGULE` \| `POINT` \| `AUCUN`) ; `mappingColonnes.frais?`, `mappingColonnes.commissions?` ; cible `RELEVE` seulement (400 `FORMAT_HORS_CIBLE` pour les deux formats sur une balance, champs étrangers refusés comme avant) ; la vue du profil les rend |
| `POST /api/v1/dossiers/{d}/tresorerie/{compteId}/releves` | `profilImportId` **facultatif** (absent : le profil retenu du compte ; aucun : 400 `PROFIL_RELEVE_A_DECLARER`) ; `soldeOuverture?`, `soldeCloture?` (unités mineures, entiers signés) ; réponse : `profilImportId` (celui lu), `controleSolde` (objet ou `null`), `nature` sur chaque ligne de l'aperçu |
| `GET …/tresorerie/{compteId}/releves` | `nature` sur chaque ligne : `OPERATION` \| `FRAIS` \| `COMMISSION` |
| `GET …/tresorerie/{compteId}/releves/imports` | `controleSolde?` sur chaque lot |
| `GET|POST|PATCH …/tresorerie/comptes[/{id}]` | vue du compte : `profilReleveId` (`string` ou `null`) |
| `POST …/rapprochement/lancer`, `GET …/rapprochement/appariements` | `regle` gagne **`REFERENCE`** |

`controleSolde` : `{ ouverture, entrees, sorties, clotureAttendue, cloture, ecart, conforme, ouvertureDeclaree,
clotureDeclaree }` (unités mineures de la devise du compte).

## Ce qui doit être vrai à la fin

- AC-1 tient : **aucun nom de colonne, aucun vocabulaire d'opérateur, aucun format n'est supposé** ; rien n'est tiré
  des API d'agrégateurs (PayGate Global, CinetPay, FedaPay).
- Le cabinet déclare le profil du relevé (colonnes, format de date, format de montant, frais, commissions) ; un relevé
  importé avec un profil le **retient pour ce compte** ; le suivant s'importe sans le renommer.
- Frais et commissions du relevé deviennent des **lignes distinctes** ; le solde de clôture est contrôlé contre le
  solde d'ouverture plus les mouvements (AC-3).
- Le rapprochement apparie **par référence d'abord** ; une opération présente d'un seul côté reste listée en suspens,
  jamais écartée sans décision humaine (AC-4).
- Preuves : tests par chemin de fichier, suite complète Node 25 puis Node 24 (étage `verification`), e2e (contrat
  OpenAPI observé), lint, build, mutation sur la logique neuve. Pas de pile Docker : aucun module Nest, aucune
  dépendance, aucun Dockerfile ne change (D-1156-10).

## Décisions retenues par défaut (contestables)

- **D-1156-1 — Aucun format supposé (AC-1, D-L8-12).** Aucun profil n'est livré tout fait ; l'heuristique de
  proposition des colonnes ne gagne **aucun** mot-clé (`frais` et `commissions` se déclarent, jamais proposés : un
  en-tête « Montant frais » serait sinon pris pour le montant de l'opération). Les noms des opérateurs n'apparaissent
  nulle part dans le code de cette story.
- **D-1156-2 — Le profil déclaré est le profil d'import de cible `RELEVE`**, enrichi, et non un objet neuf : la
  détection par signature, le nom unique, la désactivation et l'aperçu servent tels quels. Deux champs de profil,
  `formatDate` et `separateurDecimal`, et deux colonnes, `frais` et `commissions`. **Absents, la lecture d'avant est
  gardée à l'identique** (date ISO ou `JJ/MM/AAAA`, montant deviné) : aucun profil existant ne change de sens.
- **D-1156-3 — Format de date déclaré** : `JJ/MM/AAAA`, `MM/JJ/AAAA` ou `AAAA-MM-JJ`, séparateurs `/`, `-` ou `.` ;
  une **heure** qui suit la date (`HH:MM` ou `HH:MM:SS`, séparée par un espace ou un `T`) est admise et **ignorée** (le
  service raisonne au jour UTC) ; l'année à deux chiffres reste refusée. Une date qui ne suit pas le format déclaré
  est rejetée avec son motif (`DATE_ILLISIBLE`), jamais relue dans un autre ordre.
- **D-1156-4 — Format de montant déclaré** : `VIRGULE` (la virgule est décimale ; points, espaces et espaces insécables
  séparent les milliers), `POINT` (l'inverse), `AUCUN` (montant entier : point, virgule et espaces ne sont que des
  séparateurs de milliers — l'écriture courante des francs CFA). Un signe `-` en tête ou en fin, ou des parenthèses,
  disent un montant négatif. Une cellule qui ne s'y lit pas est **illisible** (ligne rejetée), jamais lue à zéro.
- **D-1156-5 — Le profil est retenu par compte de trésorerie** (« par dossier et par portefeuille ») : un import
  **persisté** pose `profilReleveId` sur le compte (après le commit, comme l'horodatage d'usage du profil) ; un aperçu
  ne retient rien. `profilImportId` devient facultatif à l'import : absent, le profil retenu sert ; aucun profil
  retenu ⇒ 400 `PROFIL_RELEVE_A_DECLARER`. Un profil retenu puis désactivé est refusé comme avant (`PROFIL_INACTIF`).
  Le profil reste celui du **cabinet** (un format est celui de l'opérateur, pas du client) ; c'est le choix qui est
  gardé par compte, donc par dossier.
- **D-1156-6 — Frais et commissions en lignes distinctes** (AC-3) : une ligne du fichier dont la cellule `frais` n'est
  ni vide ni nulle donne, juste après elle, une ligne `FRAIS` au **débit** (libellé `Frais : <libellé>`, même date,
  même référence) ; `commissions` donne une ligne `COMMISSION` au **crédit** (`Commission : <libellé>`). Le montant
  est pris en valeur absolue : le sens vient de la nature, pas du signe que l'opérateur écrit. La colonne déclarée
  porte les frais **à la charge du portefeuille** (ceux qui en sortent) ; des frais payés par l'autre partie ne se
  déclarent pas. Une cellule de frais illisible rejette la ligne entière (`FRAIS_ILLISIBLE`, `COMMISSION_ILLISIBLE`) :
  importer l'opération sans ses frais fausserait le solde. Le solde lu reste sur la ligne de l'opération ; la
  continuité des soldes compte les frais et commissions de la même ligne du fichier. Les lignes `FRAIS` et
  `COMMISSION` vont au rapprochement comme les autres : sans ligne de cahier, elles restent en suspens, à passer en
  `6317` et `7072` (D-1155-11) par la comptabilité.
- **D-1156-7 — Le solde de clôture contrôlé** (AC-3) : `soldeOuverture` et `soldeCloture` se déclarent à l'import (lus
  sur l'en-tête du relevé). À défaut, l'ouverture est déduite de la première ligne qui porte un solde (son solde moins
  son mouvement net), la clôture est le dernier solde lu. Le contrôle porte sur **toutes les lignes lisibles du
  fichier** (une ligne rejetée y manque, et c'est l'écart qui le montre) : `ouverture + entrées − sorties =
  clôture`, à 1 XOF près. Sans ouverture ni clôture établies, `controleSolde` vaut `null`. **Non bloquant**, comme la
  continuité (089) : un écart produit un avertissement et reste écrit sur le lot ; c'est la justification des comptes
  (1160) qui pourra l'exiger avant la clôture.
- **D-1156-8 — Par référence d'abord** (AC-4) : règle **`REFERENCE`**, jouée avant `EXACTE` : la référence de la ligne
  de relevé égale la pièce (`pieceRef`) de la ligne de cahier, comparées sans casse ni espaces ; même montant, sens
  cohérent, canal compatible, dates dans la fenêtre floue (`FENETRE_FLOUE_JOURS`). Unique des deux côtés ⇒
  **appliquée** (confiance haute) ; plusieurs ⇒ toutes proposées, aucune choisie. Une même référence avec un autre
  montant n'apparie rien (le montant reste une égalité). La règle vaut pour **tous les canaux** : une référence
  identique est la preuve la plus forte, en banque comme en mobile money.
- **D-1156-9 — Le suspens est l'écart existant** : `GET …/rapprochement/ecarts?compteId=` liste ce qui n'est que d'un
  côté, `EN_ATTENTE`, jamais écarté sans décision humaine motivée. Aucune route `…/portefeuilles/{id}/suspens` n'est
  créée (FE-162, « à confirmer ») : côté balance, le portefeuille est le compte de trésorerie `MOBILE_MONEY`.
- **D-1156-10 — Sans Docker** : la story ne touche ni module Nest, ni dépendance, ni Dockerfile, ni collection ; les
  preuves sont les suites du service sous Node 25 et Node 24 (image `verification` construite depuis l'archive de la
  branche), sous verrou pour la construction seulement.

## Réponse aux « Écarts » de FE-162

2. **Aucun relevé réel** : la moitié sans opérateur est livrée (profil déclaré et retenu, frais séparés, solde
   contrôlé, rapprochement par référence) ; les profils tout faits attendent les relevés (ci-dessous).
3. **Les frais** : lignes distinctes, comptes de la table (`6317`, `7072`, D-1155-11) ; la grille de Mixx et la TAF de
   10 % sur les commissions ne se calculent pas : à lire sur un relevé réel.
9. **La banque en face d'une remise** : la règle `REFERENCE` vaut aussi pour la banque (D-1156-8) ; rien de plus ici.
Routes « à confirmer » : `POST …/tresorerie/releves` est la route existante `POST …/tresorerie/{compteId}/releves`
(dépôt et profil) ; `GET …/portefeuilles/{id}/suspens` est `GET …/rapprochement/ecarts?compteId=` (D-1156-9).

## Ce qui attend les relevés réels de Mixx by Yas et de Moov Money (geste de l'utilisateur, plan §7 point 4)

- **Les deux profils livrés tout faits** (AC-2), un par opérateur et par format, reconnus à l'import : une story à
  part, placée quand deux relevés réels anonymisés par opérateur arrivent.
- **Le PDF** (« si l'opérateur n'en donne pas d'autre ») : toujours refusé (`RELEVE_PDF_NON_SUPPORTE`).
- La grille des frais (retrait Mixx non publié), la TAF de 10 % sur les commissions, le sens et le libellé des
  commissions perçues : à lire sur un relevé.
- Le rattachement automatique d'un relevé au portefeuille par son numéro marchand (le compte de trésorerie
  `MOBILE_MONEY` et le portefeuille de la comptabilité ne sont liés que par le compte comptable `5520<rang>` déclaré).

## Hors périmètre

- L'écran (A, FE-162) et son relais par le BFF (à placer par la session de groupe).
- L'équation « relevé + suspens du journal = journal » contre le **journal `MM` de la comptabilité** (FE-162, attendu
  4) : le rapprochement de balance confronte le relevé aux cahiers ; confronter le journal de la comptabilité est un
  autre chantier, nommé pour plus tard.
- Passer en un geste les écritures de ce qui manque (« Passer les 2 écritures ») : comptabilité, nommé pour plus tard.

## Livraison (2026-12-01)

- **balance-service #185** (`dev` **`95ce641`**, `headRefOid` `9ed59d5`, arbres identiques) : `MNV-1156`, conforme à
  l'annonce (stories #1200). Aucune route, aucun droit, aucun fait, aucune migration, aucune collection ; manifeste
  `balance` inchangé (pas de recopie au catalogue). Fichier commun (D-L8-1) : le contrat OpenAPI seulement.
- Fichiers : `balance/imports` (types, règles du mapping de relevé, cible, DTO, schéma, service, exception
  `FORMAT_HORS_CIBLE`), `tresorerie` (lecteur, règles, service, DTO, schémas, `retenirProfilReleve`, exception
  `PROFIL_RELEVE_A_DECLARER`), `rapprochement` (règle `REFERENCE`, vivier) ; quatre spécifications neuves
  (`formats-releve.regles`, `frais-et-solde.regles`, `reference.regles`, `dto/tresorerie-response`) et des cas
  ajoutés aux spécifications du parseur, du service des relevés, du service des profils, du service de
  rapprochement et à l'e2e `tresorerie-releves`.

### Preuves

- **Node 24** (image `verification` construite depuis l'archive de la branche `9ed59d5`) : **307/307 suites, 6 137 tests**
  (21 ignorés).
- **Node 25** (poste) : 6 096 tests verts ; 2 rouges du poste seulement (chemins Windows de
  `devise-paquet.exhaustivite`, client Kafka natif absent pour `app-cablage`) et 12 suites que le client Kafka natif
  empêche de lancer — vertes sous Node 24. **e2e 38/38 suites, 2 342 tests** (contrat OpenAPI observé, dont le
  scénario neuf de `tresorerie-releves` : profil déclaré, `PROFIL_RELEVE_A_DECLARER`, profil retenu, lignes `FRAIS` et
  `COMMISSION`, `controleSolde` sur la réponse et le lot).
- Après rebase local sur `dev` `878d7d5` (deux commits CORRECTIFS-1, sans recouvrement) : trésorerie, rapprochement,
  imports 26 suites / 710 tests, e2e ciblés 5 suites / 415 tests ; arbres identiques après `gh pr merge --rebase`.
- **Mutation : 50/50 tués** (lecteur de montant et de date, parseur, éclatement, continuité, contrôle du solde,
  service, règle `REFERENCE` et vivier, profils, projections) ; aucun survivant, aucun mutant invalide.
- Lint (eslint, prettier) 0, `tsc` 0, `nest build` 0.
- **Verrou Docker** 23:30 → 23:36 (construction et suite Node 24 seulement), rendu ; aucun conteneur `grp-b` ; C et D
  prévenus. Aucune pile : aucun module Nest, aucune dépendance, aucun Dockerfile ne change (D-1156-10).

### Écarts à l'annonce

- **D-1156-7, précisé** : sans aucun solde **déclaré**, le contrôle est entièrement déduit des soldes lus ; son écart
  n'est alors que la somme des ruptures que la continuité signale déjà ligne à ligne. Il reste rendu
  (`controleSolde`), sans second avertissement. Un solde déclaré (ouverture ou clôture) rend l'avertissement.
- `lues` compte les lignes **après éclatement** (une opération avec frais et commission compte trois lignes), comme
  `nouvelles` et les totaux.
