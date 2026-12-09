# STORY-1206 : les écritures récurrentes du dossier

Status: done — livré le 2026-12-09 (prospera-comptabilite-service #60, `dev` `ec80295`) ; fiche et contrat
annoncés avant le code (prospera-stories #1379) — lot 8 de D, n° 23

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 23. « Fini quand » : modèle d'écriture (loyer,
abonnement, échéance d'emprunt), périodicité, date de fin ; proposée au brouillard à chaque période, jamais validée
seule ; jamais deux propositions pour une même période, même après une reprise du planificateur ; refus si la période
est close (1147 de B). §6 : « B : 1147 → D : 1206 — une période close refuse l'écriture récurrente ». **D-L8-11** : rien
n'est validé sans le geste d'un humain du cabinet.
**Épic :** EPIC-281 (CH-P3) · **Points :** 5 · **Dépend de :** 1203 ✅ (comptabilité #55), 1205 ✅ (#59, `dev` `6eb2eb3`).
**Maquette :** FE-172 (validée le 30/11, bloc FE-166 → 172), partie « récurrentes » : points 1 à 5 et 7, AC-2 ; écarts
2, 3, 4 et 5 ; questions Q1 à Q3 retenues avec leurs choix par défaut. Journal de A, « → D (30/11, bloc FE-166 →
FE-172) », point (6) : planificateur idempotent par modèle + période ; point (7) : mois clos, refus nommé puis report au
1er du mois ouvert d'un geste explicite, jamais de redatation silencieuse.
**Contrat de B :** 1147 (journal de B, « ⚠ Contrats », 01/12) : 422 `PERIODE_CLOSE` (`details { periode, date,
closJusquAu, premierJourOuvert }`) ; une proposition qui passe par `BrouillardService.saisir` le reçoit d'elle-même ; le
report d'un geste passe par `dateDOrigine` à la saisie (422 `REPORT_SANS_OBJET` hors report). Origine `RECURRENTE` de
la saisie : 1151 (D-1151-13), réservée aux modules de D.
**Dépôt :** `prospera-comptabilite-service` (B titulaire ; dossier de D `src/automatisation`, D-L8-1 ; worktree
`_wt-d-compta`, branche `MNV-1206` depuis `origin/dev` `6eb2eb3`). Aucun droit neuf : pas de PR auth.

**Rituel (09/12)** : aucune PR ouverte sur la comptabilité ; aucune demande neuve à D chez A, B, C sur ce dépôt ; aucune
migration en vol. Le brouillard (`src/ecritures`) reste à B : la saisie est appelée par son service, jamais changée.

## Ce qui existait déjà

- B : `BrouillardService.saisir(utilisateur, dossierId, exerciceId, demande)` — portée par dossier-service et pièce
  justificative par document-service, **avec le jeton du membre** ; exercice ouvert, journal, date dans l'exercice, mois
  ouvert (`PERIODE_CLOSE`), équilibre, comptes au plan du dossier, tiers des collectifs ; une transaction : numéro
  provisoire, écriture `BROUILLARD`, ligne de piste `ECRITURE_SAISIE` (avec `origine`). `origine: 'RECURRENTE'` admise
  (1151) ; filtre `GET …/ecritures?origine=RECURRENTE` (1143).
- D : les règles d'affectation (1203, portée du dossier lue sur son exercice ouvert, D-1203-7), les actions en masse
  (1205). Aucune écriture récurrente sur `origin/dev` (`6eb2eb3`) ; aucun planificateur dans le service.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le modèle** : un modèle d'écriture du dossier — lignes fixes (loyer, abonnement) ou échéance d'emprunt
  calculée (capital et intérêts séparés, contre la banque) —, sa périodicité (mois, trimestre, année), son jour, son
  premier mois et sa date de fin facultative ; comptes contrôlés au plan du dossier et pièce justificative (le contrat,
  le bail, le tableau d'amortissement) vérifiée chez document-service à l'enregistrement.
- **AC-2 — Proposé au brouillard à chaque période** : chaque occurrence échue (date passée, dans l'exercice, entre début
  et fin, hors suspension) arrive au brouillard par la saisie de B, origine `RECURRENTE` ; **jamais validée** ; le
  bilan du passage dit ce qui est proposé, refusé, déjà fait, restant.
- **AC-3 — Jamais deux propositions pour une même période** : une seule par modèle et par mois, même si deux passages
  se croisent, même après un passage interrompu et repris (le brouillard déjà créé est retrouvé, pas recréé) ; un
  brouillard abandonné par l'humain n'est jamais reproposé.
- **AC-4 — Période close** : refusée et nommée (`PERIODE_CLOSE` de B, avec `premierJourOuvert`), jamais redatée en
  silence ; reportée au premier jour ouvert **d'un geste** de l'humain, date d'origine gardée.
- **AC-5 — Suspendre, reprendre, arrêter, modifier** : suspendu, rien ne vient ; repris, les mois de la suspension ne
  sont pas rattrapés (FE-172 Q3) ; arrêté, plus rien, définitivement ; modifié, vaut pour les propositions à venir.
- **AC-6 — Une phrase par modèle** : la lecture dit la prochaine proposition et la dernière (son mois, son état au
  brouillard : en attente de validation, validée, supprimée, ou refusée et pourquoi).
- **AC-7 — Cloisonnement** : un autre cabinet, un dossier hors portée : 404 ; le modèle d'un autre dossier :
  `MODELE_INTROUVABLE`, jamais proposé ni touché.

## Décisions retenues par défaut (contestables)

- **D-1206-1 — Où** : `src/automatisation/ecritures-recurrentes.ts` (pur : occurrences, échéancier d'emprunt, lignes et
  libellé d'une occurrence, suspensions, prochaine), `ecriture-recurrente.schema.ts` (deux collections),
  `ecritures-recurrentes.service.ts` (modèles et lectures), `planificateur-des-recurrentes.service.ts` (propositions),
  `ecritures-recurrentes.controller.ts`, `ecritures-recurrentes.dto.ts`, `refus-des-recurrentes.ts`.
  `AutomatisationModule` y ajoute ses deux collections et la source des pièces (patron de l'import, D-1173-8).
- **D-1206-2 — Le modèle vit au dossier, la proposition à l'exercice** : un loyer traverse les exercices. Modèles sous
  `/api/v1/dossiers/{dossierId}/ecritures-recurrentes` (FE-172), comptes contrôlés au plan du dossier lu sur son
  exercice ouvert (D-1203-7) ; le passage du planificateur sous `/api/v1/dossiers/{d}/exercices/{e}/…` (la saisie de B
  est à l'exercice).
- **D-1206-3 — Deux natures** : `FIXE` (2 à 500 lignes `{ compte, debit, credit, libelle?, tiersId? }` équilibrées,
  `verifierPiece` de B) ; `EMPRUNT` (`capital`, `tauxAnnuel` en points de base — 1200 = 12 % —, `duree` en mois,
  `mensualite` facultative — celle du tableau de la banque —, sinon calculée ; comptes `capital`, `interets`, `banque`) :
  mensualité constante, intérêt du mois = solde × taux / 12 arrondi au franc (demi vers le haut), dernière échéance = le
  solde restant ; 25 000 000 à 12 % sur 48 mois rend 658 346, dernière 658 339, intérêts 6 600 601 (chiffres de
  FE-152 / FE-172). Une mensualité qui ne rembourse pas (≤ premier intérêt, ou solde rendu avant la fin) : 422
  `EMPRUNT_INCOHERENT`. Lire l'échéancier d'un emprunt contracté du dossier (STORY-1084) : nommé pour plus tard.
- **D-1206-4 — Les dates** : `periodicite` `MENSUELLE | TRIMESTRIELLE | ANNUELLE` ; `jour` 1 → 31, ramené au dernier
  jour d'un mois plus court ; `debut` `AAAA-MM` (le premier mois), `fin` `AAAA-MM` facultative (≥ début, sinon 422
  `FIN_AVANT_DEBUT`) ; un emprunt est mensuel, sa fin = début + durée − 1.
- **D-1206-5 — La clé** : une proposition par (organisation, dossier, modèle, **mois** `AAAA-MM` de l'occurrence), index
  unique ; elle est **réservée avant la saisie** (`EN_COURS`, bail de 5 min), puis `PROPOSEE` (écriture citée) ou
  `REFUSEE` (refus de B nommé). Deux passages qui se croisent : un seul réserve, l'autre la compte « déjà faite ».
- **D-1206-6 — Le planificateur est un passage demandé par un membre** : `POST …/exercices/{e}/ecritures-recurrentes/
  propositions` (le front l'appelle à l'ouverture de l'Atelier et du Brouillard, FE-172 « planificateur relancé »), avec
  le jeton du membre : la saisie de B lit le dossier et la pièce avec ce jeton. Toute occurrence échue est proposée,
  au plus 100 par passage (`restantes` dit le reste). Un passage de nuit sans membre demanderait une identité de service
  admise par dossier-service et document-service : nommé pour plus tard.
- **D-1206-7 — La reprise** : une réservation `EN_COURS` dont le bail a expiré (passage coupé) est reprise par un seul
  passage (condition sur le bail) ; **avant de ressaisir**, il cherche le brouillard déjà créé (origine `RECURRENTE`,
  même dossier, exercice, journal, date, libellé et pièce, saisi après la réservation) : trouvé, la proposition le cite
  sans rien saisir ; sinon, il saisit. Une panne pendant la saisie (5xx, erreur imprévue) lâche le bail et arrête le
  passage en le disant (`interrompu`).
- **D-1206-8 — Période close** : la saisie de B refuse `PERIODE_CLOSE` ; la proposition est `REFUSEE` avec ce refus et
  n'est **pas rejouée** par le planificateur. Le geste explicite `POST …/exercices/{e}/ecritures-recurrentes/{modeleId}/
  propositions/{periode}` `{ reporter?: boolean }` : `reporter: true` saisit au `premierJourOuvert` du refus avec
  `dateDOrigine` = la date d'origine (1147) ; sans `reporter`, un nouvel essai à la date d'origine (mois rouvert, compte
  ajouté…). Déjà `PROPOSEE` : 200, rendue telle quelle (`sansEffet`) ; `EN_COURS` : 409 `PROPOSITION_EN_COURS` ;
  `reporter` sans refus `PERIODE_CLOSE` : 422 `REPORT_SANS_OBJET` ; une occurrence jamais passée : 404
  `PROPOSITION_INTROUVABLE`.
- **D-1206-9 — Jamais validée seule** : seul `BrouillardService.saisir` est appelé (`BROUILLARD`, `origine: RECURRENTE`,
  saisie par le membre du passage, piste `ECRITURE_SAISIE` de B) ; la validation reste un geste humain (unitaire ou en
  masse, 1205). Un brouillard abandonné garde sa proposition : le mois n'est pas reproposé.
- **D-1206-10 — Le libellé de l'écriture** : `<libellé du modèle> — MM/AAAA` ; emprunt : `<libellé> — échéance k/n —
  MM/AAAA` (200 caractères au plus ; le libellé du modèle en a 150 au plus).
- **D-1206-11 — Suspendre, reprendre, arrêter, modifier** : `POST …/{modeleId}/suspension | reprise | arret`
  (idempotents ; un modèle arrêté refuse tout geste : 409 `MODELE_ARRETE`) ; une suspension est un intervalle de dates,
  aucune occurrence datée dedans n'est proposée, même après la reprise (FE-172 Q3) ; `PATCH …/{modeleId}` change le
  modèle pour les occurrences pas encore passées (mêmes contrôles qu'à la création), jamais une proposition faite.
  Chaque geste s'inscrit dans l'historique du modèle (geste, par, le) ; la piste de B trace les écritures.
- **D-1206-12 — Bornes, droits, manifeste** : 100 modèles non arrêtés par dossier (422 `MODELES_TROP_NOMBREUX`) ;
  gestes et passage sous `comptabilite:ecriture:saisir`, lectures sous `comptabilite:dossier:consulter` (aucun droit
  neuf) ; manifeste **0.24.0** (deux lectures) ; deux collections au plan d'effacement ; aucun fait, aucune migration.

## Contrat (annoncé avant le code)

- **Modèles** (sous `/api/v1/dossiers/{dossierId}/ecritures-recurrentes`) :
  - `GET` (`comptabilite:dossier:consulter`) → 200 `ModeleRecurrent[]` ; `GET /{modeleId}` → 200 `ModeleRecurrent` avec
    `propositions[]` (les 120 dernières).
  - `POST` (`comptabilite:ecriture:saisir`) `{ libelle, journal, pieceId, nature: FIXE | EMPRUNT, lignes? (FIXE),
    emprunt?: { capital, tauxAnnuel, duree, mensualite?, comptes: { capital, interets, banque } } (EMPRUNT),
    periodicite, jour, debut, fin? }` → 201 ; `PATCH /{modeleId}` (mêmes champs, tous facultatifs sauf `nature`
    inchangeable) → 200 ; `POST /{modeleId}/suspension | reprise | arret` → 200.
  - `ModeleRecurrent` : `{ id, libelle, journal, pieceId, nature, lignes?, emprunt?: { …, mensualite, derniere,
    interets }, periodicite, jour, debut, fin, etat: ACTIF | SUSPENDU | ARRETE, suspensions[{ du, au? }], prochaine?:
    { periode, date }, derniere?: Proposition, creePar, creeLe, modifieLe, historique[{ geste, par, le }] }`.
- **Propositions** (sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures-recurrentes`) :
  - `POST /propositions` (`comptabilite:ecriture:saisir`) → 200 `{ proposees, refusees, dejaFaites, reprises,
    restantes, complete, interrompu?: { code, message }, propositions: Proposition[] }` (celles de ce passage).
  - `POST /{modeleId}/propositions/{periode}` `{ reporter?: boolean }` → 200 `Proposition` (+ `sansEffet`).
  - `Proposition` : `{ modeleId, periode, date, statut: EN_COURS | PROPOSEE | REFUSEE, ecritureId?, numeroProvisoire?,
    dateEcriture?, dateDOrigine?, etatDeLEcriture?: BROUILLARD | VALIDEE | SUPPRIMEE, refus?: { code, message,
    details? }, proposeeLe?, par }`.
- Refus : 400 (corps, identifiant, `periode` hors `AAAA-MM`), 403 `DROIT_INSUFFISANT` et refus communs, 404
  `DOSSIER_INTROUVABLE`, `EXERCICE_INTROUVABLE`, `MODELE_INTROUVABLE`, `PROPOSITION_INTROUVABLE` ; 409 `MODELE_ARRETE`,
  `PROPOSITION_EN_COURS` ; 422 `FIN_AVANT_DEBUT`, `EMPRUNT_INCOHERENT`, `MODELES_TROP_NOMBREUX`, `REPORT_SANS_OBJET`,
  et ceux de B à l'enregistrement (`PIECE_DESEQUILIBREE`…, `COMPTE_INCONNU`, `COMPTE_SANS_RACINE`, `COMPTE_DESACTIVE`,
  `COMPTE_MASQUE`, `PIECE_JUSTIFICATIVE_INCONNUE`, 503 `DOCUMENTS_INDISPONIBLES`) ; par proposition, les refus de la
  saisie de B (`PERIODE_CLOSE`, `JOURNAL_INCONNU`, `TIERS_REQUIS`, `DATE_HORS_EXERCICE`…).
- Manifeste `comptabilite` **0.24.0** : deux lectures (`GET …/ecritures-recurrentes`, `GET …/ecritures-recurrentes/
  {modeleId}`) ; aucun droit, aucun fait. Recopie au catalogue → B après la fusion.

## Fichiers communs (D-L8-1)

`prospera-comptabilite-service` : `src/module.manifest.ts` et `src/module.manifest.spec.ts` (0.24.0, deux lectures),
`src/instance/effacement/plan-d-effacement.ts` (deux collections effacées avec l'organisation), `openapi.json` (cliché
régénéré, additif). Ni `app.module.ts` (`AutomatisationModule` y est déjà), ni migration, dépendance ou Dockerfile ;
rien dans `src/ecritures`.

## Demandes

- **→ B** (après la fusion) : recopie du manifeste `comptabilite` 0.24.0 au catalogue (deux lectures ; droits inchangés).
- **→ A** (FE-172, information) : les routes, le passage à appeler à l'ouverture de l'Atelier, la proposition `REFUSEE`
  `PERIODE_CLOSE` et son report d'un geste (`reporter: true`).

## Nommé pour plus tard

Le passage de nuit sans membre (identité de service admise par dossier-service et document-service, D-1206-6) ;
l'échéancier lu sur l'emprunt contracté du dossier (STORY-1084, FE-172 écart 4) ; « Faire revenir cette écriture » côté
serveur depuis une écriture validée (le front pré-remplit le modèle, FE-172 écart 6) ; la lecture de l'assistant
(STORY-1207).

## Livré (2026-12-09)

- **prospera-comptabilite-service #60** (`dev` `ec80295`) : dossier de D `src/automatisation` — `ecritures-recurrentes.ts`
  (pur : occurrences, échéancier de l'emprunt, plan du passage), `refus-des-recurrentes.ts`, `ecriture-recurrente.schema.ts`
  (modèles et propositions, index unique modèle + mois), `EcrituresRecurrentesService`, `PlanificateurDesRecurrentesService`,
  DTO, deux contrôleurs ; `AutomatisationModule`. Socle `test/socle/ecritures-recurrentes.socle-spec.ts`. Communs
  (annoncés #1379) : manifeste **0.24.0** et sa spec, plan d'effacement (deux collections), `openapi.json` (additif).
  Recopie du manifeste dans prospera-stories : #1381 (fusionnée juste avant le code).
- **Contrat** : conforme à l'annonce.

## Preuves

- **Node 25** (poste, `bc96366` puis `5101a7c` = `bc96366` + deux specs) : `npm run lint` 0 ; `npm run typecheck` 0
  (rejoué sur `5101a7c`) ; `npm run build` 0 ; `npm test -- --ci` : 131/137 suites, 2 157/2 163 tests ; les 6 suites
  rouges sont de l'environnement, établi contre `origin/dev` `6eb2eb3` : `auth/gardes`, `acces/etat-publie`,
  `flux/flux-de-ventes` chargent le client Kafka natif, sans binaire sous Node 25 (`gardes` rouge aussi sur
  `origin/dev` ; vertes sous Node 24) ; `journaux/series-des-journaux` « la copie EST la source » compare au checkout
  local de prospera-plateforme (`f7957f0`, au-delà de `series-v1`) — la copie est celle de l'étiquette `series-v1`
  (sha256 `ef5105b7…`, comme au CI) ; `fichier-des-ecritures/fichier` (XLSX) et `import-ecritures.controller` :
  délais de 5 s dépassés sous la charge du poste (XLSX rouge aussi sur `origin/dev`, 11/11 vert avec
  `--testTimeout=60000` ; le contrôleur vert rejoué seul). Specs de 1206 : pur + planificateur 50/50 sur `5101a7c`.
- **Mutations** (88, `src/automatisation` : pur, planificateur, service) : 84 rouges sur assertion au premier passage ;
  4 survivants tués par des tests ajoutés (`5101a7c`) : P18 (mensualité arrondie au franc supérieur), L13 (passage
  interrompu sur sa seule occurrence dit complet), L19 (premier jour ouvert sous un autre refus que `PERIODE_CLOSE`),
  L24 (mois malformé lu en base) ; aucun équivalent.
- **Node 24** (Docker, image de vérification de B, MongoDB 8 en jeu de répliques, Kafka KRaft, Karapace ; `bc96366`) :
  unitaires 136/137 suites (2 184 tests, 2 ignorés), seul rouge le délai de 5 s du XLSX (ci-dessus).
- **Docker** (verrou pris 19:11, rendu 19:13, zéro conteneur ; `2e749c1`) : `docker compose -p grp-d --profile comptabilite
  up -d --build --wait` sain (comptabilité, MongoDB, Kafka, Karapace) ; `/health` 200 ; les six routes des écritures
  récurrentes en 401 sans jeton ; socle `ecritures-recurrentes` (Node 24, image de vérification de B) **18/18** ;
  `npm run schemas:compatibilite` 0 ; secrets dans les journaux : 0. Premier passage (`5101a7c`, 17:00) : socle rouge
  11/30 — le compte « sans racine » du test, `999999`, a la racine `99` au plan SN : le modèle était créé (201) et
  proposé à chaque passage, d'où dix échecs en cascade ; corrigé en `801100` (`2e749c1`, test seul).

## Pièges

- **Une passe de mutations tuée par son `timeout`** laisse le mutant en cours appliqué dans le worktree : comparer au
  commit et restaurer (`git checkout -- <fichier>`) avant tout commit ; rejouer la suite à partir du mutant coupé.
- **Un `docker run -i` tué par `timeout`** ne tue pas son conteneur : le script a retiré la pile (MongoDB) pendant que le
  conteneur jouait encore le socle, d'où un socle faux rouge et un conteneur qui retenait le verrou. Nommer chaque
  conteneur et le `docker rm -f` après son timeout.
- **Une jonction `node_modules` dans un worktree temporaire** : `git worktree remove --force` la suit et efface le
  `node_modules` cible. Retirer la jonction (`rmdir`) avant ; `npm ci` pour réparer.
- **Un « compte sans racine » de socle doit être absent du plan publié du dossier** : `999999` a la racine `99` au plan
  SN ; le modèle refusé attendu était créé (201) et proposé à chaque passage, faisant tomber dix autres tests en
  cascade. Prendre `801100` (comme 6eb2eb3 pour 1205).

## Suivante

STORY-1207 (la lecture d'une pièce par le modèle de langage quand l'OCR échoue, `document-service`).
