# STORY-1147 : Le mois se clôt et se verrouille

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#24** (`dev` `43a70b9`), platform-catalog-service
**#94** (`dev` `e9aeafa`) ; fiche et contrat annoncés avant le code (stories **#1104**) ; voir « Livraison ». Lot 8 de B, n° 2,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 2 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-272 · **Points :** 5 · **Dépôts :** `prospera-comptabilite-service` (tout sauf `import-ecritures` et
`automatisation`, à D) ; `platform-catalog-service` (recopie du manifeste `comptabilite` 0.7.0) ;
`prospera-stories` (source du manifeste). **Droit neuf :** `comptabilite:periode:cloturer`, attribué par
`auth-service`, **prêté à D** (plan §1.3) : demandé à D, B n'y écrit pas.
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1147, AC-1 → AC-5) ; `frontend-stories/FE-160.md`
(« Écarts » 1, 2, 7 ; « Questions » 2 et 5 ; règle du bloc FE-166 → FE-172 sur les mois clos, décision de A du 30/11 :
refus nommé, puis report au 1er du mois ouvert **d'un geste explicite**, jamais de redatation silencieuse) ; fiche
STORY-1142 (plan 2.4) ; STORY-970 (clôture de l'exercice, sceau de la chaîne de piste, D-970-1 → 12) ; code relu sur
`origin/dev` de la comptabilité **`56bc40d`**.

---

## Pourquoi

STORY-970 clôt l'**exercice**. Rien ne clôt un **mois** : une écriture peut encore être datée d'un mois dont la TVA est
déclarée. Le livre en fait la première règle (chap. 9 : clôture mensuelle à J+10, période verrouillée). STORY-1148 (les
contrôles), 1149 → 1152, 1157, 1158 et 1164 lisent la période close ; D la lit aussi (1206 : une période close refuse
l'écriture récurrente ; 1173, 1205).

## Ce qui existait (relu avant d'écrire)

- La clôture de l'exercice (970) pose un **sceau** sur la tête de la chaîne de piste de l'exercice
  (`chaines_de_piste.scellee`) ; `PisteAuditService.consigner` le relit **dans la transaction de chaque acte** et refuse
  (`EXERCICE_CLOS`) : un acte concurrent se heurte sur la tête, est rejoué, et tombe sur le sceau. Tout acte qui écrit
  dans un exercice (saisie, correction, abandon, validation, contre-passation, lettrage, écart de règlement, publication,
  inscription d'une facture, liaison) consigne dans cette chaîne.
- Aucune notion de période, aucun droit `periode`, aucun fait de période. La balance (967) sait déjà refuser une
  publication tant qu'un brouillard est daté dans la période (Q2) et calculer l'**empreinte du contenu** d'une balance
  (le sceau du hub sans sa version, D-967-6).
- L'inscription d'une facture (1097) passe par `BrouillardService.saisir` : ce qui refuse la saisie la refuse.

## Contrat annoncé avant le code (2026-12-01)

Manifeste `comptabilite` **0.7.0** (ajouts seulement) : le droit `comptabilite:periode:cloturer`, la route de lecture
`GET …/periodes`, les faits publiés `comptabilite.periode.cloturee` et `comptabilite.periode.rouverte` (v1).

| Route (sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}`) | Droit | Réponse |
|---|---|---|
| `GET /periodes` | `comptabilite:dossier:consulter` | 200 `PeriodesDeLExerciceDto` |
| `POST /periodes/{periode}/cloture` (`periode` = `AAAA-MM`) | `comptabilite:periode:cloturer` | 201 (clos), 200 (déjà clos : rien d'écrit) |
| `POST /periodes/{periode}/reouverture` `{ motif }` | `comptabilite:periode:cloturer` | 201 |

`PeriodesDeLExerciceDto` : `dossierId`, `exerciceId`, `exercice { debut, fin }`, `closJusquAu` (dernier jour clos, ou
`null`), `premierJourOuvert` (`null` si tout l'exercice est clos), `prochaineACloturer` (`AAAA-MM` ou `null`), `closes`,
`total`, `periodes[] { periode, du, au, statut (OUVERTE | CLOTUREE), rouverte, clotures, derniereCloture { id, numero,
cloturePar, clotureLe, empreinte, comptes } | null, derniereReouverture { id, motif, rouvertePar, rouverteLe } | null }`.
Les deux gestes rendent la même vue, après l'acte.

**Le refus qui fait la règle, stable** : **422 `PERIODE_CLOSE`**, `details { periode, date, closJusquAu,
premierJourOuvert }`, message « Le mois de mars 2026 est clos : … ». Rendu par la saisie, la correction, la validation,
la contre-passation, l'écart de règlement d'un lettrage et l'inscription d'une facture (par la saisie).

**Le report d'un geste explicite** (règle de A du 30/11) : la saisie et la correction acceptent `dateDOrigine`
(facultatif) ; l'écriture la garde (`dateDOrigine` dans sa vue et dans sa piste). L'inscription d'une facture accepte,
par pièce, `reporter: true` : l'écriture est datée du `premierJourOuvert`, la date de la facture devient sa
`dateDOrigine`. Jamais sans le geste. 422 `REPORT_SANS_OBJET` si la date d'origine n'est ni dans un mois clos ni avant
l'exercice, ou n'est pas antérieure à la date de l'écriture.

**Les autres refus** : 400 `PERIODE_MALFORMEE` ; 404 `PERIODE_INCONNUE` (mois hors de l'exercice) ; 409
`PERIODE_PRECEDENTE_OUVERTE` (`details.aCloturer`), `PERIODE_NON_ECHUE` (le dernier jour du mois n'est pas passé),
`BROUILLARDS_A_VALIDER` (existant), `PERIODE_NON_CLOSE` (rouvrir un mois ouvert), `EXERCICE_CLOS` (exercice scellé :
on le rouvre d'abord), `PERIODES_NON_CLOSES` (clore l'exercice avant ses mois, AC-4) ; 422 `BALANCE_DESEQUILIBREE`.

**Faits** (outbox, dans la transaction du geste ; clé : l'organisation ; schémas `contrat/schemas/…v1.json`) :
- `comptabilite.periode.cloturee` v1 : `eventId`, `schemaVersion`, `organisationId`, `dossierId`, `exerciceId`,
  `exercice { debut, fin }`, `referentiel`, `periode`, `du`, `au`, `numero` (1, 2… : une période rouverte puis reclose en
  ajoute une), `clotureId`, `balance { au, empreinte, comptes, devise | null }`, `clotureLe`, `cloturePar`. L'empreinte est
  celle qu'aurait une balance publiée `au` dernier jour du mois (D-967-6 : SHA-256, sans version, bornes de l'exercice).
- `comptabilite.periode.rouverte` v1 : `eventId`, `schemaVersion`, `organisationId`, `dossierId`, `exerciceId`,
  `periode` (celle demandée), `periodesRouvertes[]`, `reouvertureId`, `closJusquAu` (après : `null` ou un jour),
  `rouverteLe`, `rouvertePar`. Le motif reste à la piste.

**Pour D (1173, 1205, 1206), en processus** : `PeriodesService.etat(portee)` (sans jeton) et
`PisteAuditService.exigerPeriodeOuverte(portee, date)` ; une proposition qui passe par `BrouillardService.saisir` reçoit
`PERIODE_CLOSE` d'elle-même.

## Ce qui doit être vrai à la fin

| AC | Critère | Où |
|---|---|---|
| AC-1 | Chaque exercice tenu au journal a ses périodes mensuelles, `OUVERTE` puis `CLOTUREE` ; clore exige `comptabilite:periode:cloturer` et passe les bloquants (brouillard du mois ici ; ceux de 1148 ensuite) | D-1147-2, 3, 15 |
| AC-2 | Valider ou proposer une écriture datée dans une période close ⇒ 422 `PERIODE_CLOSE` (période nommée) ; un report se fait d'un geste, date d'origine en référence | D-1147-7, 9 |
| AC-3 | Les mois se closent dans l'ordre ; rouvrir exige un motif, rouvre les mois suivants, s'écrit à la piste | D-1147-3, 6 |
| AC-4 | La clôture de l'exercice exige ses périodes closes | D-1147-10 |
| AC-5 | La clôture d'un mois publie `comptabilite.periode.cloturee@1` avec l'empreinte de la balance au dernier jour | D-1147-4, 5 |

## Décisions retenues par défaut (contestables)

- **D-1147-1 — L'état « clos jusqu'au » vit sur la tête de la chaîne de piste**, comme le sceau de 970 (D-970-1) :
  `periodesCloses { jusquAu, periode }`. Les mois se closent dans l'ordre : les mois clos sont toujours un préfixe de
  l'exercice, un seul jour le dit. `consigner` le relit dans la transaction de chaque acte qui date une écriture
  (`datesDEffet`) : c'est ce contrôle qui fait foi ; une clôture et un acte concurrents se heurtent sur la tête, le perdant
  est rejoué et voit l'autre. Un contrôle tôt (hors transaction) refuse avant tout appel réseau.
- **D-1147-2 — Une période est un mois civil** qui touche l'exercice (`AAAA-MM`), bornes ramenées à l'exercice : douze
  pour un exercice civil, plus ou moins pour un premier exercice. « Douze » d'AC-4 se lit « toutes ».
- **D-1147-3 — Clore** : exercice tenu au journal (plan arrêté), non scellé ; mois de l'exercice ; mois précédent clos ;
  mois échu (son dernier jour est passé à l'horloge du service, `PERIODE_NON_ECHUE` sinon) ; puis, dans UNE
  transaction : grand livre lu du début de l'exercice au dernier jour du mois, aucun brouillard daté jusque-là
  (`BROUILLARDS_A_VALIDER`), balance équilibrée, la clôture écrite (`clotures_de_periode`, en ajout seul), l'entrée
  `PERIODE_CLOTUREE` qui avance la tête, et le fait. Un mois déjà clos : 200, rien d'écrit. La clôture d'un mois n'exige
  pas l'exercice OUVERT chez dossier-service (une clôture administrative faite avant ne doit pas bloquer la comptable).
- **D-1147-4 — Le fait de clôture part dans la transaction** (outbox) ; un rejeu n'en émet pas.
- **D-1147-5 — L'empreinte** est `empreinteDuContenu` (967) de la balance du début de l'exercice au dernier jour du mois :
  la même que celle d'une publication `au` ce jour ; une balance sans ligne a l'empreinte de la liste vide, `comptes: 0`.
- **D-1147-6 — Rouvrir** : même droit que clore (FE-160, question 2 : « même droit », aucun droit nommé dans les épics) ;
  motif de 1 à 500 caractères, pas fait d'espaces ; le mois doit être clos ; il rouvre avec tous les mois clos après lui
  (`PERIODE_ROUVERTE`, `reouvertures_de_periode`, fait `rouverte`). Un exercice scellé refuse (`EXERCICE_CLOS`) : on
  rouvre l'exercice (970), puis le mois. La réouverture de l'exercice laisse ses mois clos.
- **D-1147-7 — Ce que `PERIODE_CLOSE` garde** : la saisie et la correction (la date demandée ; la date ancienne d'un
  brouillard n'est pas contrôlée, pour qu'un report reste possible), la validation (la date du brouillard), la
  contre-passation (sa propre date : contre-passer dans le mois ouvert une écriture d'un mois clos est le bon geste),
  l'écart de règlement d'un lettrage (sa date), l'inscription d'une facture (par la saisie). Ne sont pas gardés : abandon
  d'un brouillard, lettrage sans écart, délettrage, liaisons de pièces (aucun ne change un solde).
- **D-1147-8 — Les à-nouveaux de la clôture de l'exercice** (et leur contre-passation à la réouverture) passent même si
  le premier mois de l'exercice suivant est clos : ils sont l'ouverture des comptes, pas une datation ; exiger de rouvrir
  janvier pour clore l'année précédente renverserait l'ordre de travail (clôture mensuelle à J+10, clôture annuelle des
  mois plus tard). L'empreinte du fait de janvier, déjà émise, ne les comprend pas : nommé pour 1164.
- **D-1147-9 — Le report, d'un geste explicite** (A, 30/11) : `dateDOrigine` sur la saisie et la correction ;
  `reporter: true` par pièce sur l'inscription d'une facture. Jamais de redatation automatique : sans le geste, le
  refus nommé.
- **D-1147-10 — AC-4** : la clôture de l'exercice relit la tête dans sa transaction ; `jusquAu` doit atteindre la fin de
  l'exercice, sinon 409 `PERIODES_NON_CLOSES` (`details.premiere`, `ouvertes`).
- **D-1147-11 — La lecture** `GET …/periodes` exige l'exercice tenu au journal (comme les routes du journal).
- **D-1147-12 — Le droit** : `comptabilite:periode:cloturer`, au `CAB_ASSOCIE` seul (comme `exercice:cloturer`), demandé à
  D. Sans lui, la garde rend 403 `DROIT_INSUFFISANT` : la story n'attend pas D.
- **D-1147-13 — La chaîne n'est pas revérifiée à chaque mois** (970 la vérifie à l'exercice) : une lecture de toute la
  piste chaque mois coûterait sans rien garder de plus ; la clôture de l'exercice reste le point de vérification.
- **D-1147-14 — Le fait de réouverture** n'est pas dans les AC : publié pour que le fiscal et le reporting sachent qu'une
  empreinte reçue ne vaut plus.
- **D-1147-15 — Les bloquants de 1148** se branchent dans la transaction de la clôture
  (`PeriodesService.exigerLesBloquants`) : 1147 n'y met que le brouillard.

## Demandes

- **→ D** : attribuer `comptabilite:periode:cloturer` au rôle `CAB_ASSOCIE` par `auth-service` (prêté à D) ;
  information sur `PERIODE_CLOSE`, `GET …/periodes` et les deux faits pour 1173, 1205, 1206.
- **→ A** : information à la livraison (FE-160 débloquée côté clôture et réouverture ; les contrôles attendent 1148).

## Hors périmètre

Les contrôles détaillés (1148) ; les régularisations (1149) ; l'écran (FE-160, à A) ; un consommateur des faits (fiscal,
1164) ; le report d'une écriture vers l'exercice suivant.

## Livraison (2026-12-01)

- **prospera-comptabilite-service #24** : `f8bd4d7` (la story) et `43a70b9` (deux cas de test ajoutés pour les mutants
  survivants) sur `dev` ; `headRefOid` `7ca599e`, arbres identiques ; aucune PR de D en vol, `origin/dev` inchangé depuis
  `56bc40d`. Module `src/periodes/` (`periodes.ts` pur, service, contrôleur, schémas, faits), tête de chaîne
  (`periodesCloses`), `consigner(…, effet)`, `Ecriture.dateDOrigine`, `reporter` des factures, AC-4 dans la clôture.
- **platform-catalog-service #94** (`dev` `e9aeafa`) : `comptabilite` 0.7.0 et `ged` 1.12.0 recopiés depuis
  `prospera-stories@2b1668a` (`manifestes:garde` verte, 48). La recopie de `ged` 1.12.0 sert la demande de D du 01/12
  (FE-143). **`declarations` reste en 1.0.0** : sa source 1.1.0 (566 de C) déclare `fiscalite:declaration:*`, que la
  publication du catalogue refuse (`MANIFESTE_INVALIDE`, « droit hors du module », C7 ; c'est D-979-47). La divergence
  est déclarée dans `divergences.json`, avec une demande « → C ».
- **Le droit** : servi par D le 01/12 (auth-service **#54**, `dev` `3d382dd`). Il est attribué à `CAB_ASSOCIE` seul, hors
  du jeton (`droitsHorsJeton`, libellé « Clôturer et rouvrir un mois »). La garde de la comptabilité lit déjà
  `droits ∪ droitsHorsJeton` par `GET /moi/droits` (STORY-961).

### Preuves

- **Node 25, sur le poste** : 77 suites, dont 73 vertes, 1 116 tests. Les 4 suites rouges sont celles du poste :
  `gardes` et `etat-publie` (client Kafka natif), `series-des-journaux` et la copie du manifeste (checkouts voisins
  anciens ; la copie a été vérifiée à l'octet contre `origin/main` de prospera-stories). Lint 0 sur les fichiers
  touchés ; `nest build` 0.
- **Node 24, image `verification`** depuis l'archive du commit : **77/77 suites, 1 132 tests verts** (3 sautés).
- **`docker compose -p grp-b --profile comptabilite up`** : le service démarre `healthy` avec le module neuf, et
  `/api/v1/health` répond `ok` (Mongo rs0 primaire, Kafka up).
- **Le socle sur une pile neuve** (Mongo 8 rs0, vrai Kafka) : périodes, clôture, écritures, validation, factures,
  lettrage, soit **6 suites et 132 tests verts**.
  - `periodes` (neuve) : la lecture, le refus du collaborateur, 400, 404, l'ordre ; janvier clos, avec la même empreinte
    qu'une balance publiée au 31/01 ; la piste, la tête de chaîne et le fait (validé contre le schéma) ; le rejeu en 200 ;
    le refus `BROUILLARDS_A_VALIDER`, puis `PERIODE_NON_ECHUE` ; `PERIODE_CLOSE` (saisie et contre-passation) et le
    report (`dateDOrigine`) ; `REPORT_SANS_OBJET` ; un brouillard hérité daté de mars, refusé par le contrôle fait dans
    la transaction ; la réouverture en cascade (motif à la piste, absent du fait) ; la clôture n° 2. Concurrence :
    mars clos pendant cinq saisies de mars, avec clôture 201 et 5 saisies refusées `PERIODE_CLOSE`. L'invariant est
    vérifié : jamais un mois clos avec un brouillard dedans.
  - `cloture` (970) amendée pour AC-4 : `PERIODES_NON_CLOSES` (12, puis 1 ouvert) ; décembre refusé tant qu'un
    brouillard y reste ; le cycle complet clôture, réouverture, puis reclôture, où décembre se rouvre pour la facture
    oubliée.
  - `factures` : une facture de janvier clos est refusée `PERIODE_CLOSE` par pièce ; avec `reporter: true`, elle est
    inscrite au 01/02 avec la date d'origine 01-20.
- **Mutation** : **14/14 mutants rouges** sur une assertion (les cas `periodes.ts`, le contrôle de `consigner`, le retrait
  de `periodesCloses`, la saisie, la validation, la vue). Deux ont d'abord survécu (le premier jour ouvert égal à la fin
  de l'exercice, et une date d'origine le jour même) : deux cas ont été ajoutés (`43a70b9`).
- **Catalogue** : `manifestes:garde` verte ; suites `manifeste` 74/74 ; unitaires complets : 111 suites, 1 853 tests verts sur 1 854 (3 suites rouges du poste : client Kafka natif, `app-cablage` ; aucune ne touche aux manifestes).
- **Verrou Docker** pris de 02:11 à 02:21, puis rendu par la trappe du script (`down -v`, conteneurs retirés). C et D
  ont été prévenus.

### Écarts à l'annonce

- Aucun sur le contrat. Le contrôle tôt de AC-4 se fait **après** les préalables de l'exercice suivant et de la piste,
  pour que les refus nommés de 970 gardent leur ordre. Le contrôle qui fait foi reste dans la transaction.
- Nommé pour plus tard :
  - le signal « mois clos » dans la lecture d'un lot de factures (aujourd'hui le refus arrive à l'inscription) ;
  - les bloquants de 1148, à placer dans `exigerLesBloquants` ;
  - le consommateur des faits (1164, fiscal).
