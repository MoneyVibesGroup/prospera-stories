# STORY-1232 : SYCEBNL, états des associations — bilan, compte de résultat, TFT, notes, contrôles

Status: done — fiche écrite le 2026-12-15 **avant le code** (docs #1442) ; livrée le 2026-12-15 : bilan-service #221, `dev` `70c1893`.

**Épic :** EPIC-284 (`epics-sycebnl-2026-12-09.md`). **Points :** 8. **Lot :** 9 (plan §5.3, n° 10).
**Dépôt :** `bilan-service` seul. **Dépend de :** STORY-1230 (`sycebnl@1.0`, bilan-service #218) et STORY-1231 (type
`EBNL`, `familleEbnl` publiée sur `dossier.*`, tag de balance `SYCEBNL` ; dossier-service #74, balance-service #204).
**Débloque :** STORY-1233 (SMT des EBNL), STORY-1234 (projets de développement), STORY-1237 (liasse SYCEBNL), FE-180.

**Sources** (`prospera-stories/referentiels/`) : `etats-sycebnl-associations.json` (JO OHADA, numéro spécial du
22 février 2023 : bilan p. 346, compte de résultat p. 347, **tableau des flux de trésorerie p. 348**, fiche des notes
p. 349, **notes 1 à 35 p. 350-394**, contrôles imprimés p. 342-348) ; `sycebnl-amorce.json` (six cas chiffrés du guide
d'application, jeux d'essai) ; cadrage `cadrage-ong-sycebnl-2026-11-23.md` ; plan du lot 9 §5.2, §5.5.

## Pourquoi

`sycebnl@1.0` (1230) porte le plan, les postes du bilan et du compte de résultat et la table de passage. Il ne porte ni
le tableau des flux de trésorerie, ni les notes ; et `bilan-service` refuse encore tout dossier `EBNL` (D-1231-9 : ses
copies de la règle D7 et du tag ignorent `EBNL` et `SYCEBNL`). Un cabinet qui tient une association ne peut donc
produire aucune liasse. Cette story lui donne les quatre états des associations (art. 4 ; JO p. 341 : « Bilan, Compte
de résultat, Tableau des flux de trésorerie, Notes annexes ») et la batterie de contrôles, sur le moteur existant.

## Décisions retenues par défaut (contestables)

- **D-1232-1 — Un paquet d'états à part, posé sur `sycebnl@1.0` qui ne change pas d'un octet.** Le TFT et les notes
  vivent dans un artefact neuf `etats-sycebnl-associations-1.0.json` (bloc `_meta`, manifeste disjoint
  `EtatsSycebnlRegistry`, sha256 vérifié au chargement), comme les paquets d'états DIMF et CIMA (« un paquet d'états se
  révise à son rythme »). Pas de `sycebnl@1.1` : son octet changerait le paquet recopié dans `balance-service`, au
  catalogue (demande « b », sha `f254e037…`) et au miroir de `dossier-service` (« ni plus, ni moins » : un `meta` neuf
  rougirait chez B), et exigerait un nouvel octroi. Un artefact `_meta` n'est lu par aucun de ces voisins.
- **D-1232-2 — Le moteur compose le paquet servi.** Pour un dossier `EBNL` de famille `ASSOCIATION` résolu en
  `sycebnl@1.0`, `resolveReferentielForOrg` (et son chemin épinglé) rend le paquet comptable **plus** les postes du TFT,
  ses lignes de formule, les renvois de notes des postes du JO (colonne « Note » p. 346-347) et les 45 notes. Tous les
  producteurs (bilan, compte de résultat, TFT, notes, contrôles, liasse complète, jeu d'états) le reçoivent sans
  changer. Le `meta` reste celui de `sycebnl@1.0` : l'empreinte capturée par un jeu ne change pas ; la version du paquet
  d'états sera figée avec la liasse par STORY-1237.
- **D-1232-3 — La famille choisit les états (pont).** `bilan-service` reçoit ses copies : `EBNL` → `SYCEBNL` (D7) et le
  tag de balance `SYCEBNL` → `SYCEBNL`. Le read-model des dossiers projette `familleEbnl` (D-1231-5 : additive,
  facultative, lue nommément ; une valeur hors `ASSOCIATION` / `PROJET` ou mal typée vaut `null`, sans écarter le
  message). Le pont est `(sycebnl@1.0, ASSOCIATION)` → `etats-sycebnl-associations@1.0`. **Sans pont, refus nommé**
  `409 ETATS_EBNL_NON_SERVIS` (message : la famille et la story qui la sert) : famille `PROJET` (STORY-1234 posera son
  pont), famille inconnue d'un dossier `EBNL` (read-model en retard : jamais deviner « association »), ou version de
  `sycebnl` sans pont. **Q-PO-1232-2** (défaut : refus nommé, jamais les états des associations pour un projet).
  Sans dossier dans le contexte, ou pour « Mon cabinet » : le paquet comptable seul, comme depuis 1230.
- **D-1232-4 — Le TFT du JO (p. 348), méthode directe, reconstitué des balances N et N-1.** Lignes et codes du JO :
  `ZA` ; opérationnels `FA` → `FH`, `ZB` ; investissement `FI` → `FL`, `ZC` ; fonds propres `FM` → `FO`, `ZD` ; fonds
  étrangers `FP`, `FQ`, `ZE` ; « financement (D+E) », imprimé **sans code**, reçoit `ZDE` (posé par Prospera) ; `ZF`
  variation ; `ZG` clôture ; ligne « Contrôle : Trésorerie actif N − Trésorerie passif N » (`CTRL`). Ancres reconnues
  par le moteur : ouverture `ZA`, variation `ZF`, clôture `ZG`. Les flux se lisent sur les postes (Δ = N − N-1 ; actif
  net, sauf « brut » nommé) :

  | Ligne | Opérandes | Statut |
  |---|---|---|
  | `ZA` | `BX`(N-1) − `DX`(N-1) | calculé |
  | `FA` cotisations | `RA` − Δ`BD` + Δ`DG` | estimé |
  | `FB` subventions d'exploitation | `RF` | estimé |
  | `FC` générosité | `RC` | estimé |
  | `FD` manifestations | — (le JO range `706` en `RG` : sorti en `FE`) | à compléter |
  | `FE` autres revenus | `RD` + `RE` + `RG` − Δ`BE` | estimé |
  | `FF` fournisseurs | −(`TA` … `TG`) − Δ`BB` − Δ`BC` + Δ`DH` | estimé |
  | `FG` personnel | −`TJ` | estimé |
  | `FH` autres décaissements | −`TH` − `TI` − `TK` − `TL` + Δ`DI` + Δ`DC` + Δ`CJ` − Δ`BY` + Δ`DY` + (Δ brut − Δ net) des immobilisations | estimé |
  | `FI` acquisitions incorporelles et corporelles | −Δ brut (`AB`, `AC`, `AE` → `AG`, `AI` → `AN`) + Δ`CE` + Δ`DF` − `TN` | estimé |
  | `FJ` acquisitions financières | −Δ brut (`AX`, `AY`) | estimé |
  | `FK` cessions incorporelles et corporelles | `TM` − Δ`BA` | estimé |
  | `FL` cessions financières | — | à compléter |
  | `FM` dotations et autres fonds propres | Δ`CA` + Δ`CB` + Δ`CC` + Δ`CD` + `RB` + Δ`CW` + Δ`CX` + `RH` | estimé |
  | `FN` subventions d'investissement | Δ`CI` | estimé |
  | `FO` décaissement des dotations | — | à compléter |
  | `FP` emprunts et dettes financières | Δ`DA` + Δ`DB` | estimé |
  | `FQ` remboursements | — | à compléter |
  | `ZB`, `ZC`, `ZD`, `ZE`, `ZDE`, `ZF`, `ZG` | sommes du JO (TFT-3, TFT-5, TFT-1) | hérité |

  Chaque poste du compte de résultat et chaque poste de bilan hors trésorerie, hors `CF`, `CG`, `CH`, entre **une
  fois** : la variation reconstituée égale celle du bilan dès que le résultat N-1 est passé en réserves ou en report.
  Les reprises (`RH`) vont avec les fonds (`FM`) : la reprise de fonds affectés est le mécanisme central des
  associations (APP04, APP05). Les quatre lignes « à compléter » se saisissent comme les compléments du TFT
  (STORY-436) ; un montant saisi en `FD` sans le retirer de `FE` se voit à l'écart du contrôle de trésorerie.
  **Q-PO-1232-1** (défaut : cette table ; le contrôle de trésorerie reste informatif, comme au SYSCOHADA).
- **D-1232-5 — Les notes : les 45 du JO (1 → 35, sous-notes comprises), libellés réaccentués.** Renvois des postes tels
  qu'imprimés (`AA`, `AD`, `AH` → 5 ; `DI` → 20 et 21 ; `RH`, `TL` → 5D et 30 ; `TJ` → 29 ; …). `5B` porte le renvoi
  « 5 », `29A` le renvoi « 29 ». Modes : **ventilation** par compte pour les notes adossées à la balance (6 → 13, 16,
  17A, 17B, 18A, 19 → 32, sauf 29B) ; **trame** (colonnes du JO, données hors balance) pour 1 → 4, 5A → 5H, 14, 15, 18B,
  29B, 33, 34, 35. Les notes citées par aucun poste (1 → 4, 18B, 33, 34, 35) sont `autonome`. Hors 1232 : la note 1
  chiffrée (contributions en nature, STORY-1264), la note 35 alimentée (budget, STORY-1262), la note 33 calculée.
- **D-1232-6 — Les contrôles du JO sur la batterie existante, sans code neuf.** `BZ` = `DZ` → `EQUILIBRE_BILAN` ;
  `CH` = `XE` → `COHERENCE_RESULTAT` ; `ZG` = `BX` − `DX` (TFT-2) → `VARIATION_TRESORERIE` (informatif) ; `ZA` =
  `BX`(N-1) − `DX`(N-1) (TFT-4), sous-totaux du TFT (TFT-1, TFT-3, TFT-5) et du compte de résultat (CR-1 → CR-5,
  `XA` = `RA` → `RH` selon D-1230-8) → formules du paquet et `CASCADE_SOUS_TOTAUX` ; notes → `ARTICULATION_NOTES`,
  `INTEGRITE_NOTES` ; comptes hors table → `COMPTES_NON_AFFECTES`. Les égalités internes aux notes (N5-1, N33, N35)
  portent sur des trames hors balance : hors 1232.
- **D-1232-7 — Gardes au générateur** (`build-etats-sycebnl.mjs`, refus en erreur, en nommant) : toute opérande vise un
  poste de `sycebnl@1.0` ou une ligne du TFT déclarée **avant** elle ; les ancres ouverture, variation et clôture sont
  reconnues une fois chacune ; sommés sur toutes les lignes de flux, les coefficients font entrer chaque poste de détail
  du compte de résultat une fois avec son signe (produit +, charge −), chaque poste de bilan hors trésorerie et hors
  `CF`, `CG`, `CH` une fois en net (actif −, passif +), et le brut d'aucun (D-1232-4) ; aucun renvoi de note orphelin, toute
  note citée ou `autonome`, une seule sous-note par renvoi, une note à trame déclare ses colonnes. Le générateur ne
  touche aucun autre asset.
- **D-1232-8 — Points d'extension, sans les faire.** Le pont est une table `référentiel@version|famille` → paquet
  d'états : STORY-1234 y ajoute `PROJET` (ses états propres), STORY-1233 le système (`SMT`, aujourd'hui refusé en amont
  par `balance-service`, Q-PO-1231-1), STORY-1263 les états par bailleur. STORY-1237 fige la version du paquet d'états
  avec la liasse.

## Critères d'acceptation

1. **Artefact** : le générateur écrit `etats-sycebnl-associations-1.0.json` et laisse **tous** les autres assets
   identiques à l'octet (dont `sycebnl-1.0.json`, `f254e037…`) ; son sha256 est au manifeste ; son `_meta` déclare le
   code, la version `1.0`, le référentiel `sycebnl@1.0`, la famille `ASSOCIATION`, le statut `amorce` et sa mise en
   garde (document scanné, TFT reconstitué des balances, `FD` et `706`).
2. **TFT** : les lignes et opérandes de D-1232-4, dans l'ordre du JO ; chaque garde de D-1232-7 fait lever le
   générateur quand on la viole (opérande vers un poste inconnu ou une ligne postérieure, poste compté deux fois ou
   oublié, ancre manquante).
3. **Notes** : 45 notes, modes et renvois de D-1232-5 ; une note orpheline ou un renvoi sans note fait lever le
   générateur.
4. **Les cas de l'amorce** (balance N = soldes des écritures ; N-1 vide sauf mention), liasse complète sous le paquet
   composé :

   | Cas | TFT attendu | Contrôles |
   |---|---|---|
   | APP01 dotations | `FI` −63 M, `FM` 72 M (Δ`CA` 33 + Δ`CB` 34 + `RB` 5), `ZD` 72 M, `ZF` 9 M, `ZA` 0, `ZG` 9 M = `BX` | tous `OK`, `valide` |
   | APP02 droit d'entrée | `FA` 5 M, `FM` 37,5 M, `FP` 7,5 M, `ZF` = `ZG` 50 M | tous `OK`, `valide` |
   | APP04 fonds affectés, clôture N | `FM` 45 M (Δ`CW` 30 + `RH` 15), `ZF` = `ZG` 45 M | tous `OK`, `valide` |
   | APP04, exercice N+1 (N-1 = clôture N, résultat N en report à nouveau) | `ZA` 45 M, `FM` 0 (Δ`CW` −30 + `RH` 30), `ZF` 0, `ZG` 45 M | tous `OK`, `valide` |
   | APP05 legs | `FI` −422 M, `FH` 12,5 M, `FM` 409,5 M, `ZF` 0 | tous `OK`, `valide` |
   | APP20 contributions en nature | toutes les lignes à 0 ; classe 9 nommée parmi les comptes non mappés | équilibre `OK` |

   Les notes ventilées reprennent les comptes de la balance sous leur poste (ex. APP05 : note 5B ← `AJ`, `AL`, `AM`).
5. **Choix par famille** : un dossier `EBNL` / `ASSOCIATION` habilité à `sycebnl@1.0` obtient le paquet composé (TFT,
   notes) ; `PROJET` → `409 ETATS_EBNL_NON_SERVIS` ; `EBNL` sans famille au read-model → le même refus ; une balance au
   tag `SYCEBNL` est acceptée pour sa liasse (même famille) ; un dossier `ENTREPRISE`, `MICROFINANCE` ou `ASSURANCE`
   obtient exactement le paquet d'avant (aucun appel au paquet d'états).
6. **Read-model** : `familleEbnl` projetée depuis `dossier.created` / `dossier.updated` ; absente → `null` (état
   absolu : efface une valeur antérieure) ; hors vocabulaire ou mal typée → `null`, message projeté quand même.
7. **Non-régression** : la suite unitaire complète et les e2e de `bilan-service` restent vertes ; aucun autre asset ne
   change.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`bilan-service` : un code de refus neuf, `409 ETATS_EBNL_NON_SERVIS` (inventaire `jeu-etats.codes.ts`, `openapi.json`
s'il le liste). Les états d'un dossier `EBNL` / `ASSOCIATION` portent désormais un TFT et des notes (mêmes DTO). Lu
en plus sur `dossier.created` / `dossier.updated` : `familleEbnl` (publiée par 1231 ; aucun changement de producteur).
Aucune route, aucun topic, aucun paquet de référentiel neuf au catalogue (l'artefact d'états n'est pas un référentiel).
**→ A (FE-180, via C)** : le TFT et les notes SYCEBNL arrivent par les routes existantes de la liasse.

## Preuves attendues

Spec `etats-sycebnl-associations.spec.ts` (octets, `_meta`, TFT, notes, six cas sur la liasse complète, contrôles) ;
spec des gardes (`node` fils sur des sources de test) ; specs du moteur (choix par famille, refus, non-régression des
autres familles), du read-model (`familleEbnl`) et de `famille-referentiel` ; `meta-complete` (manifestes découverts) ;
suite unitaire complète, e2e, `nest build`, lint, `tsc` ; mutations sur les opérandes et les gardes. Sans pile Docker :
aucun module, dépendance ni Dockerfile ne change.

## Livraison (2026-12-15)

**bilan-service #221, `dev` `70c1893`** (sans CI GitHub, sur preuves locales, Node 24 : commentaire « Preuves locales » de la PR).

- Paquet d'états `etats-sycebnl-associations@1.0` (sha256 `54cf7038…16c766`), manifeste disjoint `EtatsSycebnlRegistry`,
  chargeur à empreinte `EtatsSycebnlLoader`, composition `composerPaquetEtats` au moteur. `sycebnl@1.0` est inchangé à
  l'octet (`f254e037…`), et tous les autres assets aussi.
- Source `scripts/referentiels/sources/etats-sycebnl-associations.json`, générateur `build-etats-sycebnl.mjs`, gardes
  `gardes-etats-sycebnl.mjs` (squelette et ancres, opérandes résolues, flux exhaustifs, notes et renvois).
- Read-model : `familleEbnl` (`ASSOCIATION` | `PROJET`, sinon `null`, message projeté quand même). `EBNL` et le tag
  `SYCEBNL` mènent à la famille `SYCEBNL`. Le refus `409 ETATS_EBNL_NON_SERVIS` est inscrit dans `CodeRefusJeuEtats` et
  dans `openapi.json`.
- Les deux Q-PO sont appliquées par défaut : Q-PO-1232-1 (table du TFT direct, contrôle de trésorerie informatif) et
  Q-PO-1232-2 (`PROJET` refusé jusqu'à 1234).

**Écart à l'AC-4.** Sans aucune balance N-1, le moteur ne chiffre aucun flux : la colonne vaut `null`, jamais un 0 de
complaisance (invariant existant). Une spec le prouve. Les cas de création de l'amorce sont donc joués avec une balance
N-1 d'ouverture **à zéro** (un compte de banque, rien dessus). La balance de test garde les comptes mouvementés soldés à 0,
comme le fait un import.

**Constat hors périmètre, ouvert (→ C, au journal).** `BilanProductionService` n'émet que les postes présents dans la
balance N. Un poste porté en N-1 et absent de la balance N perd donc son comparatif et sa variation au TFT. Cela vaut
pour tous les référentiels, et rien n'est corrigé ici.

**Preuves** : spec `etats-sycebnl-associations.spec.ts` (AC-1 → AC-5, 18 tests), spec des gardes (`node` fils, source
réelle et 12 mutations, chacune refusée en nommant), spec du read-model (`familleEbnl`), puis la suite unitaire
complète, les e2e, `nest build`, lint et `tsc`, plus l'étape « vrai MongoDB » de la CI (4/4, sous verrou) ; le détail est
dans le commentaire « Preuves locales » de la PR. La suite complète a tourné sur un poste saturé : 5 fichiers unitaires
et 14 e2e sont tombés sur des délais de 5 s, et chacun passe quand on le rejoue seul. Le seul vrai défaut était
`syscohada-2.5.spec`, qui ne connaissait pas le nouvel asset ; il est corrigé dans la PR.

**Points d'extension** : SMT (1233) = une entrée de pont `sycebnl@1.0|…` ; projets (1234) = un paquet
`etats-sycebnl-projets` et le pont `sycebnl@1.0|PROJET` ; liasse figée (1237) : rien de posé.
