# STORY-1230 : Le paquet `sycebnl@1.0`, famille « associations et ordres professionnels » — plan, postes, table de passage, contrôles

Status: done — 🏁 **2026-12-09** : bilan-service #218 (`dev` `f0b21da`) et balance-service #203 (`dev` `bd52413`) ; fiche écrite le 2026-12-09 **avant le code** (docs #1374, `main` `24f8308`).

**Épic :** EPIC-283 (`epics-sycebnl-2026-12-09.md`). **Points :** 8. **Rempart :** R2. **Lot :** 9 (plan §5.3, n° 5).
**Dépôts :** `bilan-service` (générateur, sources, asset, registre, famille du référentiel) ; `balance-service` (recopie à
l'octet de l'asset et entrée du registre, sans tag : le tag `SYCEBNL` est à STORY-1231).
**Débloque :** STORY-1231 (type d'entité `EBNL`, tag de balance), STORY-1232 (états des associations), qui consomment ce
paquet sans le refaire.

**Sources** (`prospera-stories/referentiels/`, extraites du Journal officiel OHADA, numéro spécial du 22 février 2023,
lu en image le 2026-11-23) :
- `plan-comptable-sycebnl.json` : 1 130 comptes, 9 classes, contrôlés par classe (85, 279, 49, 222, 75, 261, 96, 46, 17) ;
- `etats-sycebnl-associations.json` : postes du bilan (actif 30, passif 29) et du compte de résultat (27), p. 346-347 ;
  **tableau de correspondance postes/comptes** du bilan (p. 395) et du compte de résultat (p. 396) ; contrôles imprimés ;
- `sycebnl-amorce.json` : six cas chiffrés et équilibrés du guide d'application (avril 2023), les jeux d'essai ici ;
- cadrage `cadrage-ong-sycebnl-2026-11-23.md` (Q1 → Q4), plan du lot 9 §5.2, §5.5.

## Pourquoi

Les entités à but non lucratif sont exclues du SYSCOHADA (AUDCIF, art. 5) et tiennent leurs comptes selon l'Acte
uniforme SYCEBNL depuis le 1er janvier 2024 (art. 28). Prospera n'a aucun paquet pour elles : un cabinet qui tient une
association, une église ou une fondation la passe aujourd'hui sur le plan des entreprises, avec des postes faux
(« Capital » au lieu des dotations, aucun fonds affecté, aucune reprise de fonds). Le paquet est la pièce sur laquelle
le type d'entité (1231) et les états (1232) se posent.

## Décisions retenues par défaut (contestables)

- **D-1230-1 — Un code `sycebnl`, version `1.0`, une famille de référentiel `SYCEBNL`.** Le paquet porte la famille
  « associations et ordres professionnels », Système normal (art. 4). Les projets de développement (1234) et le SMT
  (1233) ont d'autres états et d'autres tables : leur fiche dira s'ils prennent un code à part ou un bump ; ils
  reprennent la même source de plan. `bilan-service` ajoute la famille `SYCEBNL` à `famille-referentiel.ts` (code →
  famille). Le type d'entité `EBNL` et le tag de balance `SYCEBNL` → famille sont à 1231.
- **D-1230-2 — Le plan : les 1 130 comptes de la source, tels quels** (numéro, libellé, classe), classe 9 comprise. Pas
  de page par compte : le JO est scanné, la liste vient du site plan-comptable-ohada.com recontrôlée par classe. D'où le
  statut **`amorce`** et une mise en garde (« transcrit d'un document scanné, à valider par un expert »).
- **D-1230-3 — Les postes : bilan actif, bilan passif, compte de résultat du JO (p. 346-347), libellés réaccentués.**
  Le TFT (pas de tableau de correspondance au JO) et les 45 notes sont à STORY-1232.
- **D-1230-4 — La table de passage : celle du JO, au préfixe le plus long.** Chaque « sauf » du texte est porté par le
  poste qui reçoit le compte exclu : `40` en `DH`, `409` en `BC` ; `41` en `BD`, `419` en `DG` ; `24` en `AL`, `245` et
  `2495` en `AM` ; `478` en `BY`, `479` en `DY` ; `4998` en `DF`, `499` et `599` en `DI`. Les comptes de tiers `42`, `43`,
  `44`, `45`, `47` et la trésorerie `52`, `53` vont au débit en `BE` / `BW`, au crédit en `DI` / `DW` (choix au solde du
  moteur, comme `BJ` / `DM` du SYSCOHADA).
- **D-1230-5 — Un compte « pour partie » (`p` au JO) va à un seul poste, le premier que le texte cite** : `2919` en `AE`,
  `2939` en `AJ`, `2949` en `AL` (le numéro ne porte pas le partage ; même règle que D-1227-3). Le cabinet peut le
  déplacer par une surcharge (STORY-058).
- **D-1230-6 — Quatre lectures, pour des comptes du plan que le tableau ne cite pas** (une lecture du texte, pas une
  citation) : `35` « Produits et services en cours » en `BB` « Stocks et encours » (seule racine de la classe 3 absente) ;
  `2951` (dépréciation des avances sur immobilisations incorporelles) en `AG`, avec son actif `251` ; `2817`
  (amortissement des indemnités de transfert, `2181`) en `AF`, avec `218` ; `7054`, `7055` (ventes de produits
  intermédiaires et résiduels) en `RE`, avec `7053`.
- **D-1230-7 — Hors table, nommés.** `46` (`462`, `463`, `464`, `4692` → `4694` : bailleurs et fonds d'administration)
  et `702` (quote-part de fonds d'administration transférés) sont des comptes des **projets de développement**, absents
  du tableau des associations (p. 395-396) : STORY-1234. `58` (`585`, `588`, virements internes) se solde à la clôture.
  La **classe 9** (contributions volontaires en nature) n'entre ni au bilan ni au résultat (note 1 : STORY-1264). Un
  solde sur ces comptes sort parmi les comptes non mappés, nommé, jamais perdu. **Q-PO-1230-1** (défaut : nommés non
  mappés ; le cabinet peut les ranger par une surcharge).
- **D-1230-8 — `XA` = `RA` → `RH`.** Le JO imprime « Somme RA à RG » : il oublie `RH` (reprises, compte 79), qui est un
  produit du compte de résultat. Recopiée telle quelle, la formule ferait `XE` ≠ résultat dès qu'une reprise existe (cas
  APP04 et APP05 : la reprise de fonds affectés ou de dons d'immobilisations est le mécanisme central des associations).
  Le libellé ne cite plus « Somme RA à RG » ; la mise en garde du paquet le dit. **Q-PO-1230-2** (défaut : `RH` inclus).
- **D-1230-9 — Totaux et rôles.** Les totaux du bilan (`AA`, `AD`, `AH`, `AO`, `AZ`, `BT`, `BX`, `BZ`, `CK`, `CY`, `CZ`,
  `DD`, `DE`, `DV`, `DX`, `DZ`) sont des formules **déduites** (le JO n'imprime que leurs libellés) ; ceux du compte de
  résultat (`XA` → `XE`) sont imprimés (sauf D-1230-8). `BZ` porte `TOTAL_ACTIF`, `DZ` `TOTAL_PASSIF`, `CH` (131, 139)
  `RESULTAT_BILAN`. Trésorerie marquée : `BU`, `BV`, `BW` (actif), `DW` (passif), pour le TFT de 1232. Racines de
  gestion : `6`, `7`, `8` (la classe 8 est HAO : `TM`, `TN`).
- **D-1230-10 — Rien d'autre dans le paquet** : ni notes (1232), ni paquet fiscal (1236), ni seuils et masses
  d'analyse, ni alerte « capitaux propres » (une association n'a pas de capital), ni contrôles d'intégrité. Les
  **contrôles** du paquet sont : (a) les gardes du générateur, par classe ; (b) les formules des totaux ; (c) les rôles
  qui font jouer au moteur existant l'équilibre `BZ` = `DZ` et la cohérence `CH` = `XE`.
- **D-1230-11 — Les gardes par classe, au packaging** (module neuf `gardes-sycebnl.mjs`, refus en erreur, en nommant) :
  1. chaque compte feuille des classes 1 à 8 se rattache à un poste de détail **ou** figure dans la liste « hors table »
     avec son motif ; un compte « hors table » doit être au plan et ne se rattacher à rien ;
  2. classes 1 à 5 au bilan seulement, classes 6 à 8 au compte de résultat seulement, classe 9 jamais ;
  3. un même préfixe n'est jamais porté par deux postes de même sens (actif / passif / résultat) : il compterait deux
     fois ; seule la paire actif + passif est admise (choix au solde) ;
  4. les règles de la garde SYSCOHADA de STORY-1118 (amortissements et dépréciations à l'actif, au poste de leur actif ;
     `499` et `599` au passif), rejouées sur le plan moins les comptes « hors table ».
- **D-1230-12 — `balance-service` : recopie à l'octet** de l'asset (`git show` depuis `dev` de `bilan-service`, §1.7),
  entrée au registre avec l'empreinte, liste des artefacts partagés. **Ni tag ni pont** (1231). **Sans
  `longueurCompteDetail`** : non sourcée pour les EBNL, et le suffixe de bailleur (1263) allonge les numéros.
- **D-1230-13 — Demande « a » à B** : la copie du plan SYCEBNL dans `prospera-comptabilite-service` (plan publié), depuis
  l'asset `sycebnl@1.0` (empreinte et SHA de `dev` donnés à la fusion). Inscrite au journal de C, faite par B.

## Critères d'acceptation

1. **Étant donné** le générateur **quand** il tourne **alors** il écrit `sycebnl-1.0.json` et laisse tous les autres
   assets identiques à l'octet (sha256 comparés avant et après).
2. **Étant donné** `sycebnl@1.0` **alors** son `_meta` déclare `code: sycebnl`, zone `OHADA`, les 17 États, devise
   `null`, statut `amorce` avec mise en garde ; son plan compte 1 130 comptes, par classe 85, 279, 49, 222, 75, 261, 96,
   46, 17 ; ses postes : 30 à l'actif, 29 au passif, 27 au compte de résultat.
3. **Étant donné** la table **alors** elle porte les lignes du JO (exemples : `CA` = 101, `CC` = 103, `CW` = 16,
   `CX` = 17, `DH` = 40, `BC` = 409, `RC` = 704, `RH` = 79, `TM` = 82, 84, 86, 88), les lectures de D-1230-6, les
   partages de D-1230-5 ; et chaque compte feuille des classes 1 à 8 se rattache, sauf la liste « hors table » de
   D-1230-7, exactement.
4. **Gardes** : une table qui oublie un compte feuille, qui range un compte de classe 6 au bilan, qui met un préfixe dans
   deux postes d'actif, ou dont la liste « hors table » cite un compte rattaché ou absent du plan, **fait lever** le
   générateur en nommant le compte.
5. **Les six cas de l'amorce** (balance = soldes des écritures du cas) produisent, sous `sycebnl@1.0`, avec les
   producteurs d'états existants :

   | Cas | Écritures | Attendu |
   |---|---|---|
   | APP01 dotations à la constitution | toutes | `AL` 53 M, `AM` 10 M, `BW` 9 M ; `CA` 33 M, `CB` 34 M, `CD` 0, `CH` 5 M ; `RB` 5 M ; `BZ` = `DZ` = 72 M |
   | APP02 droit d'entrée, dépôt, cotisation | toutes | `BW` 50 M ; `CC` 37,5 M, `DA` 7,5 M, `CH` 5 M ; `RA` 5 M ; `BZ` = `DZ` = 50 M |
   | APP04 fonds affectés non consommés | clôture N (2 premières) | `BW` 45 M ; `CW` 30 M, `CH` 15 M ; `RH` 15 M, `XA` 15 M, `XE` 15 M |
   | APP05 legs d'immobilisations | toutes | `AJ` net 390 M, `AL` net 29,375 M, `AM` net 9 M ; `CW` 390,875 M, `DC` 12,5 M, `DF` 25 M ; `RH` = `TL` = 18,625 M, `XE` 0 ; `BZ` = `DZ` = 428,375 M |
   | APP08 projet de développement | jusqu'à la clôture N (4 premières) | sous la famille « associations » : `702` et `462` **non mappés et nommés** ; l'écart d'équilibre vaut exactement leurs soldes (30 M) |
   | APP20 contributions en nature | toutes | classe 9 seule : `901`, `904`, `910`, `914` non mappés ; aucun poste, `BZ` = `DZ` = 0, équilibre tenu |

   Dans les cas 1 à 5 sauf APP08 : aucun compte non mappé, équilibre `BZ` = `DZ` et `XE` = résultat net direct.
   Sous la formule imprimée de `XA` (« RA à RG »), APP04 rendrait `XE` ≠ résultat : la spec le montre (D-1230-8).
6. **Registres** : `bilan-service` sert `sycebnl@1.0` (empreinte au registre, catalogue des référentiels, famille
   `SYCEBNL`) ; `balance-service` le charge à l'octet (même empreinte). Aucun autre paquet ne change.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

Un paquet neuf, `sycebnl@1.0`, produit par `bilan-service`, de la forme de `ReferentielPackage` (aucun champ neuf) ;
servi par `GET /api/v1/referentiels` (une entrée de plus). `FamilleReferentiel` gagne `SYCEBNL`. Aucune route, aucun
DTO, aucun topic. Recopie à l'octet dans `balance-service` (registre seul). **→ B** : demande « a » (D-1230-13).
**→ D** : le miroir des paquets de `dossier-service` (`paquets-packages.miroir.ts`) s'il doit lister `sycebnl@1.0` (1231,
passation limitée à C, le fera si besoin).

## Preuves attendues

Spec `sycebnl-1.0.spec.ts` (octets, méta, plan par classe, postes, table, six cas), spec des gardes (`node` fils sur des
tables de test), suites du référentiel de `bilan-service`, suites du référentiel de `balance-service`, `build.mjs`
rejoué (autres assets à l'octet), `nest build`, lint des fichiers touchés, mutations sur la table et les gardes. Sans
pile Docker : aucun module, dépendance ni Dockerfile ne change (§1.5).

## Livraison (2026-12-09)

**Code :** bilan-service #218 (`dev` `f0b21da`) et balance-service #203 (`dev` `bd52413`), fusionnées en Rebase and merge, **sans CI GitHub** (décision de l'utilisateur du 09/12 : facturation GitHub Actions) ; preuves locales commentées dans chaque PR. Empreinte de `sycebnl-1.0.json` : `f254e03778abe492aa155bb13559a2314b1b55aee956d3f95b9ab51e2e6107ac` (sha256 du fichier).

### Preuves (SHA testés : bilan `9a9fb70`, balance `c054d6b`, tous deux fondés sur `origin/dev`)

- `bilan-service` : référentiel + table de passage + états, 83 suites / 2 930 tests verts (3 suites en délai dépassé sous charge, vertes rejouées seules) ; `sycebnl-1.0.spec` 16/16, `gardes-sycebnl` 3/3 ; e2e catalogue 13/13 ; `nest build` 0 ; lint 0 ; `build.mjs` rejoué (seul `sycebnl-1.0` est neuf, les autres assets à l'octet).
- `balance-service` : référentiel 705 tests ; le seul rouge compare au clone racine de `bilan-service` périmé, préexistant (même échec avec 2.5) ; `cmp` des 16 assets entre les deux dépôts : égaux ; `tsc` 0 ; lint 0.
- Mutations : 8/8 tuées par les tests métier, 3 de plus par l'empreinte.
- Non joué : job « vrai MongoDB » (aucun accès base touché) ; aucune pile Docker (§1.5).
- Défauts appliqués : Q-PO-1230-1 (`46`, `702`, `58`, classe 9 hors table, nommés) ; Q-PO-1230-2 (`XA` = `RA` → `RH`).
