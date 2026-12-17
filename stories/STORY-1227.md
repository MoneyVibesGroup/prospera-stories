# STORY-1227 : La table de passage de la liasse selon le texte — `syscohada-revise@2.5` (2394, 2395, 2398 en AL ; 687 hors du plan)

Status: done — **livrée le 2026-12-08** : bilan-service **#215** (`e6a01d5` sur `dev`) ; voir « Livraison ». Fiche écrite le
2026-12-08 par une sous-session du groupe C (unité U2 du relevé des demandes), **avant le code** ; annoncée dans
« ⚠ Communs » et « ⚠ Contrats » du journal de C (docs #1318).

**Service :** `bilan-service` (générateur et sources des paquets, registre, pont de consolidation : fichiers communs,
D-L8-1 ; rien dans `balance-service`, qui recopie l'asset, ni dans le catalogue, qui octroie : B).
**Demande :** B, journal de B, « → C (01/12, STORY-1142) : la table de passage de la liasse » ; fiche STORY-1142,
D-1142-5 et D-1142-8.
**Source :** le texte officiel déposé le 27/11, `ACTE UNIFORME SYSCOHADA REVISE.pdf` (sha256 `a42d966c…`, le numéro de
page imprimé est celui du PDF), lu par `pdftotext -layout -enc Latin1` et `-raw` (xpdf-tools 4.00) :
liste des comptes p. 223 à 276 ; fonctionnement du compte 23 p. 331 ; **titre IX, chapitre 7, « Tableau de
correspondance Postes/Comptes du système Normal », p. 1049 (bilan) et p. 1050 (compte de résultat).**

## Pourquoi

STORY-1142 a relevé deux écarts entre la table de passage et le texte, sans les corriger (la liasse d'un dossier `@2.4`
ne devait pas bouger) : 2393 « Ouvrages d'infrastructure en cours » rangé en `AL`, alors que son libellé l'apparente à
233 (`AK`) ; 2394 et 2395 rangés en `AK` par le résidu « 23 » ; et 687, absent du texte, gardé au plan `@2.4` (hors
texte) parce que la table le range en `RN`.

## Ce que dit le texte (relu le 2026-12-08)

- **p. 1049, tableau de correspondance, bilan** : `AK` Bâtiments = **231, 232, 233, 237, 2391** (amortissements 2831,
  2832, 2833, 2837 ; dépréciations 2931, 2932, 2933, 2937, 2939 p) ; `AL` Aménagements, agencements et installations =
  **234, 235, 238, 2392, 2393** (2834, 2835, 2838, 2934, 2935, 2938, 2939 p).
- **p. 233 (liste) et p. 331 (fonctionnement du compte 23)** : 239 « Bâtiments, aménagements, agencements et
  installations en cours » = 2391 bâtiments, 2392 installations, 2393 ouvrages d'infrastructure, **2394 aménagements,
  agencements et installations techniques, 2395 aménagements de bureaux, 2398 autres installations et agencements** en
  cours. Le tableau de correspondance ne cite pas 2394, 2395, 2398.
- **p. 265** : la classe 68 ne porte que 681 (6812, 6813). **p. 1050** : `RN` « Dotations aux provisions et aux
  dépréciations financières » = **697** seul ; `RL` = 681, 691. 687 n'est nulle part dans le texte.

## Décisions retenues par défaut (contestables)

- **D-1227-1 — 2393 reste en `AL`.** Le relevé proposait de le passer en `AK` avec 233, « le texte faisant foi ». Or le
  texte le range lui-même en `AL` : le tableau de correspondance (p. 1049) l'écrit en toutes lettres. Ce tableau est la
  règle de la liasse ; la liste (p. 233) ne donne que le libellé. La table actuelle est donc conforme, et rien ne change
  pour 2393. Le doute de D-1142-8 venait de la liste seule.
- **D-1227-2 — 2394, 2395, 2398 passent en `AL`** (aujourd'hui en `AK`, par le résidu « 23 ») : le texte range en `AL`
  leurs actifs, 234, 235 et 238 (p. 1049), et chaque en-cours qu'il cite va au poste de son actif : 2391 avec 231 et 232
  en `AK`, 2392 avec 234 en `AL`. C'est une lecture du texte, et non une citation : le tableau ne cite pas ces trois
  comptes. 2398 n'était pas dans la demande ; il suit la même règle (238 est en `AL`). 2391 est désormais cité en `AK`,
  comme au texte, sans que la sortie change.
- **D-1227-3 — 2939 reste en `AK`.** Le texte écrit « 2939 p » dans `AK` et dans `AL` : la dépréciation des en-cours se
  partage selon l'actif déprécié, et le numéro ne porte pas ce partage (aucune subdivision de 2939 au texte). La table
  le garde en `AK`, où il était.
- **D-1227-4 — 687 sort de `RN` et du plan `@2.5`.** `RN` = 697 seul (p. 1050), et 68 ne porte que 681 (p. 265). Sans
  poste, 687 ne peut pas rester au plan : `@2.5` reprend les 1 409 comptes du texte, sans le compte hors texte, comme
  D-1142-5 l'a fait pour 2821, 2825, 4981 → 4983. Dans un dossier `@2.5`, un solde sur 687 sort parmi les comptes non
  mappés de la liasse (il se passe sur 697). La source du plan reste une copie à l'octet de `balance-service` : le
  générateur retire le compte, et sa garde refuse de retirer un compte qui n'est pas dans la source ou qui porte une page
  du texte.
- **Confirmées le 17/12 face à D-1142-8** (nouvel arbitrage de Fable sur 687, décision de C, titulaire de bilan) :
  D-1227-1 (2393 en `AL`, tableau de correspondance p. 1049) et D-1227-4 (687 hors du plan, p. 265 ; `RN` = 697 seul)
  restent en vigueur. Le texte prime : la demande de B (2393 en `AK`, 687 en `RN`) est close, et la
  `syscohada-revise@2.7` annulée (journal de C, « Réponses aux demandes reçues »).
- **D-1227-5 — Un bump, pour les nouveaux octrois seulement** (le schéma de D-1142-9) : `@2.5` est packagé à côté de
  `@2.4` ; `@2.1` → `@2.4`, `smt-togo@1.0`/`@1.1` et `zone-franche-togo@1.0`/`@1.1` restent identiques à l'octet. Un
  dossier `@2.4` garde sa liasse. Postes, notes et paquet fiscal : ceux de `@2.4`. Pas de migration d'octrois.
- **D-1227-6 — Le SMT et la zone franche ne bougent pas ici.** `smt-togo@1.1` et `zone-franche-togo@1.1` partagent le
  plan et la table de `@2.4` ; leur bump est une suite possible, à demander, pas une part de cette story.

- **D-1227-7 — Les conditions de B** (accord du 2026-12-08 par message, fichiers communs). B a vérifié la p. 265 : retirer
  687 est juste. Ni balance ni la comptabilité ne l'écrivent en dur, mais `plans-publies.json` et la table `@2.4` de la
  comptabilité le citent : B s'en charge dans sa recopie. Les cinq conditions :
  1. `@2.4` et tous les autres paquets restent identiques à l'octet. Un test compare leurs sha256 avant et après.
  2. `@2.5` ne sert qu'aux nouveaux octrois : aucun dossier existant ne bascule tout seul. **Suite nommée pour plus
     tard : la montée d'un dossier `@2.4` → `@2.5`.** Elle refusera un dossier qui porte un solde sur 687, 2394, 2395
     ou 2398 tant que ce solde n'est pas reclassé.
  3. Le retrait gardé (`build.mjs`) refuse en erreur tout compte qui n'est pas hors texte, et tout compte hors texte
     resté au plan sans être retiré. Rien ne disparaît en silence : le générateur liste ce qu'il retire.
  4. Après la fusion, C envoie à B (`moneyvibes-apps-62`) le SHA de `dev`, l'empreinte sha256 de l'asset `@2.5` et le
     chemin exact de la table `@2.5`. B recopie dans balance (registre, tête du pont `SN`), au catalogue et dans le plan
     publié `SN` de la comptabilité.
  5. La PR est rebasée sur `origin/dev` juste avant la fusion et annoncée dans « ⚠ Communs ». Une seule migration en vol
     dans bilan (cette story n'en a aucune).

## Critères d'acceptation

1. **Étant donné** le générateur **quand** il tourne **alors** il écrit `syscohada-revise-2.5.json` et laisse tous les
   autres assets identiques à l'octet (`git status` propre hors `@2.5`).
2. **Étant donné** `@2.5` **alors** son plan compte 1 409 comptes, chacun avec sa page, sans 687 ; sa table range 2391 en
   `AK`, 2392 → 2395 et 2398 en `AL`, 2939 en `AK`, et `RN` = 697 seul ; tout le reste est identique à `@2.4`.
3. **Étant donné** une même balance (soldes sur 2393, 2394, 2395, 2398 et 687) **quand** la liasse est produite sous
   `@2.4` puis sous `@2.5` **alors** `@2.4` donne la liasse d'avant (2394, 2395, 2398 en `AK` ; 687 en `RN`) et `@2.5`
   range 2394, 2395, 2398 en `AL`, 2393 en `AL` sous les deux, et 687 parmi les comptes non mappés.
4. **Étant donné** une liste de retrait qui cite un compte absent de la source ou un compte du texte (avec sa page), ou
   un plan qui garde un compte hors texte non retiré, **quand** le générateur tourne **alors** il lève ; sinon il liste
   les comptes retirés.
5. Registre (empreinte de `@2.5`), pont de consolidation et gardes d'énumération à jour ; `@2.4` toujours servi.

## Contrat (annoncé avant le code)

Un paquet neuf, `syscohada-revise@2.5`, produit par `bilan-service` (même forme que `@2.4`). Aucune route, aucun DTO,
aucun topic, aucun manifeste ne change. **→ B** après la fusion : recopie à l'octet dans `balance-service` (asset,
registre, tête du pont `SN`), packs du catalogue, plan publié `SN` de la comptabilité (sans 687). **→ D** :
`dossier-service` (miroir des paquets) si `@2.5` doit y figurer.

## Preuves attendues

Spec `syscohada-2.5.spec.ts` (plan, table, empreinte, liasse sous `@2.4` et `@2.5`), suites du référentiel et du
moteur, `build.mjs` rejoué (autres assets à l'octet), `nest build`, lint des fichiers touchés, mutations sur le retrait
du plan et sur la table. Sans pile Docker : aucun module, dépendance ni Dockerfile ne change (§1.5).

## Livraison (2026-12-08)

bilan-service **#215**, fusionnée en rebase sur `dev` (`e6a01d5`), après rebase sur `origin/dev` (`6e367f1`, CORRECTIFS-7 :
aucun fichier commun touché). Fichiers : `scripts/referentiels/build.mjs` (définition de `@2.5`, `lirePlan`),
`scripts/referentiels/gardes-plan-texte.mjs` (neuf, `retirerHorsTexte`),
`scripts/referentiels/sources/table-de-passage-syscohada-2.5.json` (neuve),
`src/modules/bilan/referentiel/assets/syscohada-revise-2.5.json` (neuf), `referentiel-registry.ts`,
`regles-consolidation-registry.ts`, `syscohada-2.5.spec.ts` (neuf) et six gardes d'énumération.

**Empreinte de `syscohada-revise@2.5`** : `316b386f62bc382dc408bc35b0e360539e7f868492a753985e58fba5d0a36a57` (plan 1 409, postes 169, table 126 lignes).

### Preuves (Node 25 sur le poste, sans Docker : aucun module, dépendance ni Dockerfile ne change, §1.5)

- `build.mjs` rejoué : seul `syscohada-revise-2.5.json` apparaît ; les 27 autres assets gardent leur sha256 (comparés
  dans `syscohada-2.5.spec.ts`, condition 1 de B). Le générateur imprime « retirés du plan (hors texte) : 687 ».
- `syscohada-2.5.spec.ts` **17/17** : octets ; plan (1 409, chacun avec sa page, sans 687, le reste égal à `@2.4`) ;
  table (AK, AL, RN exacts ; rien d'autre ne bouge ; seuls 2394, 2395, 2398 et 687 changent de poste) ; **liasse** sur
  une même balance : `@2.4` donne AK = 2 800 000, AL = 550 000, RN = 100 000, aucun compte non mappé ; `@2.5` donne
  AK = 1 100 000, AL = 2 250 000, RN = 30 000, et `687000` non mappé au compte de résultat ; garde du retrait (absent,
  compte du texte, hors texte restant, liste vide, doublon).
- Référentiel, états et table de passage : 80 suites vertes (2 865 tests), plus `referentiel-catalogue.spec` (30/30) et l'e2e
  `referentiels-catalogue` (13/13) avec une doublure du client Kafka (binding natif absent sous Node 25, config jest
  hors dépôt). Suite complète avec la doublure : 15 438 verts ; seul rouge, `dossier-scope.invariant` (connu de `dev`).
- `nest build` 0 ; lint des fichiers touchés 0 (`--max-warnings 0`). CI de la PR verte.
- **Mutations 12/12 tuées** : garde (absent accepté, compte du texte retirable, hors texte restant, doublon, liste
  vide) ; générateur (retrait ignoré, `@2.5` sur la table de `@2.4`) ; table (2394 ou 2398 hors de AL, 687 gardé en
  RN, 2393 en AK) ; registre (empreinte fausse).
- Verrou Docker : jamais pris.

### Suites (→ B, → D)

- **→ B** (message envoyé avec SHA, empreinte et chemin) : recopie à l'octet de l'asset `@2.5` dans `balance-service`
  (registre, tête du pont `SN`), packs du catalogue, plan publié `SN` de la comptabilité (sans 687 ; sa table `@2.4`
  le cite). Chemin de la table : `bilan-service/scripts/referentiels/sources/table-de-passage-syscohada-2.5.json`.
- **→ D** : ajouter `syscohada-revise@2.5` au miroir `src/modules/pays/paquets-packages.miroir.ts` de `dossier-service`
  (patron de 1142) ; `registre-pays.coherence.spec` rougit sur le poste jusque-là.
- **Plus tard** (D-1227-7, condition 2) : la montée d'un dossier `@2.4` → `@2.5`, qui refusera un solde non reclassé sur
  687, 2394, 2395 ou 2398. Et, si on le veut, le même bump pour `smt-togo` et `zone-franche-togo` (D-1227-6).
