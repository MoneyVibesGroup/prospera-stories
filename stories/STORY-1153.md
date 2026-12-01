# STORY-1153 : Un compte de caisse ou de monnaie électronique ne devient jamais créditeur

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#30** (`dev` `14707af`) ; fiche et
contrat annoncés avant le code (stories **#1168**, `main` `bc17998`) ; voir « Livraison ». Lot 8 de B, n° 7,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 7 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-273 · **Points :** 3 · **Dépôt :** `prospera-comptabilite-service` (hors `import-ecritures` et
`automatisation`, à D). **Aucune route neuve, aucun droit neuf, aucun fait neuf, manifeste inchangé.**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1153, AC-1 → AC-4 ; renvoi de 1148 AC-1, « filet
de STORY-1153 ») ; `frontend-stories/FE-162.md` (attendu 5, AC-4, « Écarts » 1 et 5, routes « à confirmer ») ; fiches
STORY-1147 (PERIODE_CLOSE dans `consigner`), STORY-1148 (D-1148-1 : `controles-de-cloture@1`, règle
`JAMAIS_CREDITEUR`), STORY-964 (validation, contre-passation, tête de la piste) ; code relu sur `origin/dev` de la
comptabilité **`429136f`**.

---

## Pourquoi

Une caisse ne contient jamais moins que rien. Aujourd'hui une caisse créditrice n'est vue qu'après coup : à la clôture
du mois (`CAISSE_CREDITRICE`, 1148) ou sur la liasse (1078). Le comptable doit être arrêté **au moment de valider** la
sortie qui dépasse ce que la caisse contenait ce jour-là.

## Ce qui existait (relu avant d'écrire)

- `ValidationService.valider` : dans UNE transaction, relit le brouillard, exige qu'il soit complet (1143), les tiers des
  collectifs (968), des comptes et un journal actifs (1094), numérote, passe à `VALIDEE`, consigne `ECRITURE_VALIDEE` ;
  `consigner` refuse un mois clos (`PERIODE_CLOSE`, 1147) et **avance la tête de la chaîne de l'exercice** : deux actes
  concurrents du même exercice se heurtent, l'un est rejoué par `withTransaction` (964, D-964-5).
- `ValidationService.contrePasser` : l'inverse, **née validée**, dans la même forme de transaction.
- 1148 : `controles-de-cloture@1` déclare `CAISSE_CREDITRICE` (BLOQUANT, règle `JAMAIS_CREDITEUR`, comptes `57`, `55`)
  pour SN et SMT ; CIMA et SFD-BCEAO n'en déclarent aucun. L'évaluateur suit le solde **de fin de journée**, compte par
  compte (code exact), et signale dès le premier jour un solde créditeur hérité (AC-4 de 1153 y est déjà).
- Index `mouvement_du_compte_par_organisation` (`organisationId`, `lignes.compte`) : la lecture des mouvements d'un compte
  est indexée. Montants : entiers en unité mineure ; sommes exactes en `Decimal128` (`entierExact`).
- **Rien** ne refuse aujourd'hui une sortie de caisse ; aucune route de solde de trésorerie à une date.

## Contrat annoncé avant le code (2026-12-01)

Aucune route neuve. Un refus neuf sur deux routes existantes (OpenAPI : descriptions des réponses 422 ; A génère ses
types) :

| Route | Refus neuf |
|---|---|
| `POST /dossiers/{d}/exercices/{e}/ecritures/{id}/validation` | 422 `TRESORERIE_CREDITRICE` |
| `POST /dossiers/{d}/exercices/{e}/ecritures/{id}/contre-passation` | 422 `TRESORERIE_CREDITRICE` |

Corps : `{ statusCode: 422, error, code: 'TRESORERIE_CREDITRICE', message, details: { compte, date, solde, manque,
aNouveauxPasses } }` — `compte` (code exact), `date` (`AAAA-MM-JJ`, le premier jour où le compte serait créditeur),
`solde` (entier, négatif : le solde qu'il aurait en fin de journée), `manque` (entier positif, `−solde`),
`aNouveauxPasses` (booléen : l'exercice a-t-il des à-nouveaux validés ?). Le message est une phrase (« Le compte 571000
passerait à −60 000 le 2026-11-28 : il manque une entrée de 60 000… ») ; l'écran n'affiche pas le code (FE-162, 6).

## Ce qui doit être vrai à la fin

1. AC-1 : valider une écriture qui rend un compte 57x ou 55x créditeur à sa date ⇒ 422 `TRESORERIE_CREDITRICE`
   (compte, date, solde qu'il aurait) ; rien de numéroté, rien d'écrit à la piste.
2. AC-2 : le contrôle porte sur la date de l'écriture et sur toutes les dates postérieures où le compte a bougé ; sortie
   le 3, entrée le 5 ⇒ refus ; une sortie antidatée qui vide la caisse avant une sortie déjà passée ⇒ refus, à la date
   de la sortie déjà passée.
3. AC-3 : un compte de banque (52x) peut devenir créditeur : aucun refus.
4. AC-4 : les écritures déjà validées ne sont pas rejugées (rejeu : rien) ; un solde créditeur hérité reste signalé par
   1148 (inchangé) ; une entrée dans une caisse héritée créditrice passe.
5. La contre-passation obéit à la même règle.
6. Preuves : unitaires (règle pure et service), socle `grp-b` (`controles`, `periodes`, `ecritures`, `cloture`,
   `flux-paiement`), Node 24, mutation sur la logique neuve, lint, `tsc`.

## Décisions retenues par défaut (contestables)

- **D-1153-1 — Une seule source pour les comptes visés : `controles-de-cloture@1`.** Le refus lit les préfixes de la
  règle `JAMAIS_CREDITEUR` du référentiel de l'exercice (SN, SMT : `57`, `55`). Un référentiel qui ne la déclare pas
  (CIMA, SFD-BCEAO) ne refuse rien, comme le filet de 1148 ne contrôle rien. Ajouter `552` ou un autre préfixe se fait
  dans la donnée, pour le refus et le filet ensemble (FE-162, écart 5 : une seule source).
- **D-1153-2 — Le solde est celui du grand livre de l'exercice**, comme 1148 : les écritures **validées** de
  l'exercice, à-nouveaux compris, de la devise de l'écriture, compte par compte (code exact), en **fin de journée**
  (l'ordre des pièces d'un même jour ne compte pas). Les brouillards ne comptent pas (AC-1 : « les écritures
  validées »).
- **D-1153-3 — Seule une écriture qui diminue un compte visé est jugée**, et seulement sur les comptes qu'elle diminue
  (net crédit). Le solde est suivi de la veille de sa date, puis à sa date et à chaque date postérieure où le compte a
  bougé ; le premier jour sous zéro est refusé. Une entrée n'est jamais refusée, même dans une caisse héritée créditrice
  (elle ne peut que l'améliorer).
- **D-1153-4 — Une sortie qui aggrave une caisse déjà créditrice est refusée** (la sortie dépasse ce que la caisse
  contenait), même si le solde créditeur vient d'une écriture d'avant 1153 : seul ce qui est déjà validé n'est pas
  rejugé (AC-4).
- **D-1153-5 — La contre-passation est jugée aussi** : elle naît validée ; contre-passer une entrée de caisse déjà
  dépensée rendrait la caisse créditrice. L'issue est de contre-passer d'abord la sortie, ou de dater la
  contre-passation plus tard.
- **D-1153-6 — Ne sont pas jugés** : les à-nouveaux nés d'une clôture (ils reportent un solde existant ; un créditeur
  reporté est signalé par 1148) ; une écriture déjà validée (le rejeu de la validation n'écrit rien) ; les comptes 52
  (AC-3 : le découvert se présente au passif, ce que la balance et le bilan font déjà).
- **D-1153-7 — La concurrence se règle par la tête de la piste** : la lecture des soldes se fait dans la transaction de
  la validation ; deux validations concurrentes du même exercice avancent la même tête, l'une est rejouée et relit les
  soldes après l'autre. Aucun verrou neuf, aucune collection neuve.
- **D-1153-8 — Place du contrôle** : dans la transaction, après les préalables existants (complète, tiers, comptes et
  journal actifs), avant le numéro définitif ; `PERIODE_CLOSE` reste jugé par `consigner` (piège de 1147 : un contrôle
  neuf ne change pas l'ordre des refus d'une suite plus ancienne). Contre-passation : après « déjà contre-passée » et
  « lettrée ».
- **D-1153-9 — Les à-nouveaux pas encore passés sont dits** : tant que l'exercice n'a aucun à-nouveau validé (exercice
  N-1 pas clos), une caisse part de zéro ; le refus le dit (`aNouveauxPasses: false` et une phrase : passer d'abord les
  à-nouveaux). Le refus n'est pas levé pour autant : la règle ne se devine pas.
- **D-1153-10 — Aucune route de solde** : `GET …/tresorerie/comptes/{compte}/solde?date=` (FE-162, « contrat à
  confirmer ») n'est pas dans les AC de 1153 ; le solde théorique d'une caisse à une date est l'objet de l'arrêté
  (STORY-1154, AC-1), qui le servira. Nommé, pas fait.
- **D-1153-11 — Manifeste inchangé** : ni route, ni droit, ni fait ; le seul contrat touché est le refus neuf, décrit à
  l'OpenAPI (annoncé ici et dans « ⚠ Contrats »).
- **D-1153-12 — Le socle de 1148 garde sa caisse créditrice** : la pièce F2 (sortie du 02-05) est d'abord refusée à la
  validation (preuve de 1153), puis posée validée directement en base, comme une écriture validée avant 1153 ; le filet
  la signale toujours (AC-4).

## Réponse aux « Écarts » de FE-162

1. Backend : la part 1153 est livrée par cette story (refus à la validation et à la contre-passation) ; 1154, 1155
   suivent (n° 8 et 9 du lot de B).
5. Une seule source : la déclaration `controles-de-cloture@1` sert le refus (1153) et le filet (1148, FE-160) ; la
   lecture de la caisse d'un mois en direct reste celle du grand livre.
- Route `…/tresorerie/comptes/{compte}/solde?date=` : D-1153-10 (avec 1154).
- Les autres écarts (2, 3, 4, 6 → 11) ne relèvent pas de 1153.

## Hors périmètre

- Le refus à la saisie d'un brouillard (seule la validation fait foi) ; l'écran (A, FE-162).
- Les écritures validées par un import (module `import-ecritures`, D) : s'il en naît validées, elles appellent le même
  contrôle (« → D », information).
- Le guichet de la microfinance (EPIC-192).

## Livraison (2026-12-01)

- **prospera-comptabilite-service #30** (`dev` **`14707af`**, avec le commit d'avant ; `headRefOid` `f2a66bc`, arbres
  identiques). Annonce et fiche avant le code : stories **#1168** (`main` `bc17998`). Conforme à l'annonce.
- Fichiers : `src/ecritures/tresorerie-creditrice.ts` (règle pure : comptes visés, sorties, premier jour créditeur,
  refus), `src/ecritures/soldes-de-tresorerie.service.ts` (lecture dans la transaction, à-nouveaux passés),
  `ValidationService` (`valider`, `contrePasser`), `refus.ts`, OpenAPI (descriptions des 422).

### Preuves

- Node 25 : les trois suites touchées, 51 tests ; `tsc` 0, lint des fichiers touchés 0.
- Node 24 (image `verification`, archive de `f2a66bc`) : **91/91 suites, 1 415 tests** (3 ignorés).
- `compose up` sain (pile `grp-b` construite depuis l'archive, santé 200).
- Socle sur pile `grp-b` neuve : `controles` **15/15** (dont six cas 1153 : F2 refusée, sortie le 3 / entrée le 5,
  sortie antidatée, 52 libre, 552 refusé, contre-passation), `periodes` 15/15, `cloture` 30/30 (repasse seule), `flux-paiement` 8/8, `ecritures` 18/19 (course de temps du poste, rouge aussi sur `origin/dev` : voir « Écarts »).
- Mutation : **21/21** mutants tués (règle 11, service 7, validation 3) ; `compte-filtre` tué par le refus attendu
  (« attendu : un refus »), relu au journal du mutant.
- Verrou Docker : 12:42 → 13:08, puis six fenêtres courtes de 13:23 à 14:02 (socle restant et enquête sur `ecritures`).

### Écarts à l'annonce

- Aucun. La première passe du socle `controles` est tombée sur un délai (MongoDB injoignable au démarrage, poste chargé
  par la mutation en parallèle) : rejouée seule, 15/15. `cloture` : la course D-970-10 (dix lettrages) a rougi une fois
  (409, piège connu), 30/30 seule.
- **`ecritures` 18/19** : « 20 saisies concurrentes » reçoit un ou plusieurs 503 `DOCUMENTS_INDISPONIBLES` (doublure de
  document-service bornée à 800 ms dans le processus de jest). Ce n'est pas 1153 : la saisie ne passe par aucun code
  touché, et l'image neuve de `origin/dev` (`429136f`, sans 1153) rougit de même (1 passe sur 2), comme une image de
  1153 dont la validation n'appelle pas le contrôle (2 sur 2). Une course de temps du poste chargé ; nommée aux pièges.

