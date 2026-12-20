# STORY-1292 : le comité sinistres : quorum, votes, procès-verbal ; le visa du directeur technique

Status: code (poste 2) — fiche écrite le 2026-12-20 **avant le code** ; code rendu le 2026-12-20 : sinistres PR **#36**
(`MNV-1292`, tête `0f4d7d6`, base `MNV-1291`), non fusionnée, à intégrer par le poste 1 après #34 et #35.

**Complexité :** forte (une composition à sièges, une séance et ses échéances, des votes jugés par la séparation des tâches, une majorité avec voix prépondérante, un procès-verbal scellé, le visa qui lève la validation, ce que 1293 et 1296 liront)

**Épic :** EPIC-209 (décider et offrir) — **Dépôt :** `prospera-sinistres-service` (module `sinistres`, dossier neuf `comite/`, `dossiers/`, `delegation/`, `partie/`) ; lectures au manifeste `sinistres` ; aucun fait neuf.
**Lot :** lot 6 du poste 2, n° 3 (1290 → 1299), PR empilée sur 1291. **Dépend de :** 1290 (fiche figée, `delegation.instance = COMITE`), 1291 (registre `validation.decisions`, suppléance, limites, `ceuxQuiOntDecide`), 1003 (matrice, séparation), 988 (machine : transitions 10a, 11).
**Débloque :** 1293 (l'offre part d'une validation acquise : au-delà du seuil, elle l'est par le visa), 1296 (l'ordre refuse aussi les membres qui ont voté).
**Ancrage :** FR-79 (comité : composition, quorum, votes, majorité, voix prépondérante, délai, alerte, délibération écrite, procès-verbal, visa du `DT`), FR-80 (le refus renvoie le dossier), FR-29 / FR-81 (l'instructeur ne vote pas ; celui qui décide ne paie pas), FR-78 (niveau COMITE de la matrice) ; défauts H-064 (4 membres, quorum 3), H-065 (majorité simple des présents) ; codes de refus du PRD `QUORUM_NON_ATTEINT`, `COMITE_INCOMPLET`, `VISA_DT_INTERDIT`, `VALIDATION_ACQUISE`, `SEPARATION_DES_TACHES`, `MOTIF_ECRIT`, `AUCUN_SIGNAL_BLOQUANT` ; spine AD-4 (une seule écriture du statut), AD-7, AD-12, AD-17.
**Hors 1292 :** l'offre (1293) ; l'ordre (1296) ; les écrans (séance, vote, procès-verbal) ; l'envoi des convocations et des alertes (demande « → B ») ; la signature manuscrite ou électronique qualifiée du procès-verbal (le serveur scelle et date : Q-PO-1292-3) ; l'archive GED du procès-verbal (EPIC-214) ; l'écran de mise en service qui exige la composition (le serveur refuse la convocation sans composition complète) ; la présentation des dossiers par fiche à l'écran (la fiche est lue par `GET …/decision`).

---

## Pourquoi

Au-delà de 1 000 000 FCFA cumulés, aucun rôle ne valide seul : la matrice (1003) nomme l'instance `COMITE` et la machine refuse tout signataire (`DROIT_INSUFFISANT`, instance nommée), mais rien ne permet encore de **décider**. Cette story fait du comité une instance qui se convoque, siège avec un quorum, vote nominativement sous la séparation des tâches, tranche à la majorité, laisse un procès-verbal que personne ne retouche, et dont l'accord ne devient une validation qu'après le **visa du directeur technique** (ou du `DG` si le `DT` a voté).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **La composition est complète ou refusée** : 4 sièges (paramètre), dont le siège `RESP` et le siège `DT`, chacun un titulaire **et** un suppléant, titulaire et suppléant distincts, jamais la même personne à deux sièges ; sinon `COMITE_INCOMPLET` ; ajout seul (version, auteur, date), seul le `DG` la publie ; la dernière fait foi | tests purs ; test de service ; mutation (suppléant facultatif) |
| AC-2 | ⛔ **Sans composition complète, aucune séance** : la convocation est refusée `COMITE_INCOMPLET` | test de service |
| AC-3 | ⛔ **Le comité se convoque pour des dossiers qui l'exigent** : le `RESP` convoque une séance sur une liste de dossiers `EN_VALIDATION` dont la fiche en vigueur porte l'instance `COMITE` ; un autre dossier : `COMITE_NON_REQUIS` ; un dossier à signal de fraude bloquant non écarté : `AUCUN_SIGNAL_BLOQUANT` ; un dossier déjà inscrit à une séance ouverte : `DOSSIER_DEJA_INSCRIT` | tests de service ; mutation (signal ignoré) |
| AC-4 | ⛔ **Quorum de 3 sièges représentés** (paramètre) : avec 2 présents sur 4, l'ouverture est refusée `QUORUM_NON_ATTEINT` et aucune décision ne s'enregistre ; un suppléant ne siège qu'en l'absence de son titulaire ; une personne qui n'est pas membre : `MEMBRE_INCONNU` | tests purs ; test de service ; mutation (quorum 2) |
| AC-5 | ⛔ **Chaque membre présent vote nominativement** (`POUR`, `CONTRE`, `ABSTENTION`), une seule fois (`VOTE_DEJA_DONNE`), sous son nom ; un membre absent ne vote pas (`MEMBRE_ABSENT`) ; **celui qui a instruit, évalué ou contrôlé le dossier est exclu du vote de ce dossier** (`SEPARATION_DES_TACHES`, cumul nommé) et ne compte pas dans la base de la majorité | tests de service ; mutation (exclusion ignorée) |
| AC-6 | ⛔ **La décision est prise à la majorité des présents** (H-065) : base = présents moins exclus ; `ACCORD` si les `POUR` sont plus de la moitié de la base, ou à égalité `POUR` = `CONTRE` quand la **voix du président** est `POUR` ; sinon `REFUS` ; la décision n'est rendue que quand tous les votants éligibles ont voté (`VOTES_INCOMPLETS`) | tests purs (tableau de cas) ; mutation (voix prépondérante ignorée, majorité absolue sur les votants) |
| AC-7 | ⛔ **Le président est le `RESP`, à défaut le `DG`** ; seul lui ouvre la séance, rend la décision et clôture | test de service |
| AC-8 | ⛔ **Le refus du comité exige un motif et renvoie le dossier selon FR-80** : `MOTIF_ECRIT` sans motif ; avec motif, le dossier est renvoyé en instruction (transition 11, par la route unique) avec le motif au gestionnaire dans sa file ; l'accord est rangé sans changer le statut | tests de service ; mutation (refus sans renvoi) |
| AC-9 | ⛔ **Le visa du `DT` fait la validation** : après un accord, la validation (10a) est signée par le `DT` (ou le `DG`) ; **sans accord, aucun signataire ne valide** (`DROIT_INSUFFISANT`, instance `COMITE`) ; sans validation, pas d'offre (`VALIDATION_ACQUISE`) ; le montant validé ne dépasse pas le montant décidé ; un accord d'une fiche d'avant (le dossier a été renvoyé puis réenvoyé) ne vaut plus (`DECISION_DU_COMITE_ABSENTE`) | tests de service ; mutation (accord d'une ancienne fiche accepté) |
| AC-10 | ⛔ **Un `DT` qui a voté ne donne pas le visa** : le siège `DT` a voté (titulaire ou suppléant) ⇒ le `DG` le donne ; le `DT` qui tente : `VISA_DT_INTERDIT` | test de service ; mutation |
| AC-11 | ⛔ **Les voix entrent dans le registre des décisions** : la validation par visa range, dans `validation.decisions`, la décision avec les voix nominatives, le quorum, la séance et le visa ; chaque votant devient **partie `VALIDER`** : `ceuxQuiOntDecide` le rend, et il n'émettra pas le règlement (cumul 2) | tests purs ; test de service |
| AC-12 | ⛔ **Délai, alerte, repli** : la séance se tient dans 5 jours ouvrés après sa convocation (paramètre) ; l'alerte est levée au 3e jour ouvré ; **à l'échéance, la délibération devient écrite** (état lu à l'instant, jamais stocké) : les membres votent sans ouverture, le quorum se compte sur les sièges qui ont voté | tests purs (calendrier) ; test de service (horloge avancée) ; mutation (alerte au 5e jour) |
| AC-13 | ⛔ **Le procès-verbal est scellé à la clôture** : date, président, membres convoqués et présents (avec le suppléant éventuel), quorum, dossiers examinés, vote de chacun, décision, motifs ; empreinte SHA-256 ; **il ne se modifie pas** (la séance close refuse tout vote, toute décision : `SEANCE_CLOSE`) ; une séance ne se clôt qu'avec toutes ses décisions rendues (`DECISIONS_EN_ATTENTE`) ; l'empreinte est rangée au dossier de chaque sinistre examiné | tests purs (empreinte stable) ; test de service ; mutation (PV modifiable) |
| AC-14 | **Lectures** : composition, séances, procès-verbal ; `AUD`, `DG`, `DT`, `RESP` (et les membres pour la séance qui les concerne) ; déclarées en lecture seule ; les écritures du comité ne sont jamais en lecture seule | invariant de route |
| AC-15 | **Aucun fait neuf** : seul `sinistres.dossier.changed@1` part (sans voix ni motif) ; la table des transitions reste `2026.2` ; chaque écriture au dossier est tracée dans la piste chaînée (acteur, rôle, motif) | test de service |

## Décisions retenues par défaut (contestables)

- **D-1292-1 — Le comité est une instance : il n'a pas de rôle.** Aucun jeton ne porte `COMITE` ; une personne y siège **par la composition** (siège, titulaire ou suppléant), pas par un droit. Les routes de séance sont gardées par la composition (membre) et par le rôle du président (`RESP`, `DG`), jamais par `COMITE` (STORY-988 D-988-5). La table des transitions n'est pas modifiée (reste `2026.2`).
- **D-1292-2 — Le comité décide, le visa valide.** L'accord du comité ne change pas le statut et ne vaut pas validation ; il est rangé dans `validation.comite[]`. La validation (10a) du niveau `COMITE` est signée par le `DT` (par le `DG` si le siège `DT` a voté) **et n'est possible qu'avec un accord du comité sur la fiche en vigueur**. Pas de route de visa à côté : le visa est la transition 10a (route unique, AD-4) ; le refus de visa est un renvoi motivé 11, 12 ou 13 déjà existant (motif obligatoire), après quoi l'accord est périmé (nouvelle fiche à chaque envoi). La décision rangée porte `comite` (séance, voix, quorum) et le visa (qui, rôle).
- **D-1292-3 — La majorité (H-065).** Base = présents moins exclus du vote de ce dossier. `ACCORD` si `POUR > base / 2` (plus de la moitié de la base : les abstentions pèsent contre) ; à `POUR = CONTRE` la voix du président tranche (`POUR` ⇒ accord) ; tout autre cas `REFUS` (jamais d'accord sans majorité). Le résultat garde la raison (`MAJORITE`, `VOIX_PREPONDERANTE`, `PAS_DE_MAJORITE`).
- **D-1292-4 — Exclus et récusés.** L'exclusion se juge par la règle de séparation (`cumulViole(…, 'VALIDER')`) : qui a instruit, évalué ou contrôlé ne vote pas, c'est la même règle que pour celui qui valide. Il reste **présent** (compte au quorum) mais hors base. Le président exclu ne tranche pas l'égalité : un président exclu laisse l'égalité en `REFUS`.
- **D-1292-5 — Quorum en sièges, suppléance de siège.** Le quorum se compte en sièges représentés (un titulaire ou, en son absence, son suppléant) ; la personne présente se rattache à son siège. Un titulaire et son suppléant présents ensemble : seul le titulaire siège.
- **D-1292-6 — Le délai court depuis la convocation** (jours ouvrés du calendrier de la compagnie, `ajouterJoursOuvres`) : alerte au 3e, échéance au 5e. Passé l'échéance, la séance est **écrite** (état dérivé de l'horloge, jamais stocké : aucune tâche planifiée). L'envoi de l'alerte est demandé à B (journal), pas codé ici.
- **D-1292-7 — La composition est un paramètre de l'organisation, pas un fichier daté** : c'est la liste des personnes (FR-79 : « à la mise en service »). Les **règles** (4 sièges, quorum 3, délai 5 jours, alerte 3, sièges obligatoires, ordre de présidence, majorité) sont un paramètre daté `comite-2026.1.json` avec empreinte testée ; une séance copie la version appliquée.
- **D-1292-8 — Un procès-verbal par séance, composé à la clôture, jamais avant.** Contenu figé, empreinte SHA-256 du JSON canonique ; **rangé** : l'empreinte et le numéro de séance sont ajoutés au dossier de chaque sinistre examiné (commande tracée) ; la clôture est rejouable (elle ne range que ce qui manque). La signature est la clôture du président, nommée et datée par le serveur (Q-PO-1292-3).
- **D-1292-9 — Le président peut être suppléé** : une suppléance 1291 du `RESP` donne au suppléant le rôle `RESP` à la décision de validation seulement (D-1291-1) ; elle ne préside pas le comité. Le `DG` préside en l'absence du `RESP` (défaut du PRD).
- **D-1292-10 — Les votants entrent dans `ceuxQuiOntDecide`** (tranché ici, annoncé en D-1291-7) : tous ceux qui ont émis une voix, y compris l'abstention, car ils ont siégé sur la décision. La personne qui donne le visa y entre aussi (acte 10a).
- **D-1292-11 — Un refus de comité n'a pas de visa** : le renvoi (transition 11) est fait par le président avec le motif de la décision ; le dossier est renvoyé selon FR-80 ; sa file montre le motif au gestionnaire (1290).
- **D-1292-12 — La portée.** La convocation et la lecture d'un dossier appliquent la portée de l'agent (comme les routes voisines) ; le vote des membres n'en applique pas (l'instance siège sur tout le réseau). À confirmer à la séance d'immersion.

## Questions au PO (défaut appliqué)

- **Q-PO-1292-1 — Le comité compte-t-il les abstentions dans la base de la majorité ?** Défaut appliqué : oui (base = présents moins exclus), D-1292-3 ; H-065 « majorité simple des présents ».
- **Q-PO-1292-2 — Délai du comité : depuis la convocation ou depuis l'envoi en validation ?** Défaut appliqué : depuis la convocation (D-1292-6).
- **Q-PO-1292-3 — Que vaut la signature du procès-verbal ?** Défaut appliqué : le serveur scelle (empreinte) et date, au nom du président qui clôture ; une signature qualifiée viendrait avec la GED.
- **Q-PO-1292-4 — Un dossier au-dessus du seuil mais décidé par le `DG` à titre commercial passe-t-il par le comité ?** Défaut appliqué : non (le règlement commercial relève du `DG` seul, D39).
- **Q-PO-1292-5 — Le visa du `DT` peut-il être refusé sans renvoi ?** Défaut appliqué : non ; un refus de visa est un renvoi motivé (11, 12 ou 13).

## Contrat

**Écritures neuves** (toutes `POST /api/v1/sinistres/comite/…`, jamais en lecture seule) :
- `…/composition` (`DG`) : `{ sieges: [{ siege, fonction: 'RESP'|'DT'|'MEMBRE', titulaire: {id, nom?}, suppleant: {id, nom?} }] }` → version publiée. Refus `COMITE_INCOMPLET` (400).
- `…/seances` (`RESP`) : `{ dossierIds: [], tenueLe? }` → séance `CONVOQUEE` (numéro, président, échéance, alerte). Refus `COMITE_INCOMPLET`, `COMITE_NON_REQUIS`, `AUCUN_SIGNAL_BLOQUANT`, `DOSSIER_DEJA_INSCRIT`.
- `…/seances/{id}/ouverture` (président) : `{ presents: [{ siege, personneId }] }` → séance `OUVERTE`. Refus `QUORUM_NON_ATTEINT` (409), `MEMBRE_INCONNU`.
- `…/seances/{id}/votes` (membre) : `{ dossierId, vote, motif? }`. Refus `VOTE_DEJA_DONNE`, `MEMBRE_ABSENT`, `SEPARATION_DES_TACHES`, `SEANCE_CLOSE`.
- `…/seances/{id}/decision` (président) : `{ dossierId, motif?, versionLue, cleIdempotence }` → `ACCORD` rangé ou `REFUS` (renvoi, transition 11). Refus `VOTES_INCOMPLETS`, `QUORUM_NON_ATTEINT`, `MOTIF_ECRIT`, `DECISION_DEJA_RENDUE`.
- `…/seances/{id}/cloture` (président) → procès-verbal scellé. Refus `DECISIONS_EN_ATTENTE`.
**Transition 10a** (existante) : au niveau `COMITE`, signée par le `DT` / `DG` avec un accord du comité sur la fiche en vigueur. Refus neufs : `DECISION_DU_COMITE_ABSENTE` (409), `VISA_DT_INTERDIT` (403) ; `DROIT_INSUFFISANT` (instance nommée) quand aucun accord n'existe.
**Lectures neuves** (déclarées en lecture seule) : `GET /api/v1/sinistres/comite/composition` ; `GET /api/v1/sinistres/comite/seances` ; `GET /api/v1/sinistres/comite/seances/{id}` (avec délai, mode effectif, votes) ; `GET /api/v1/sinistres/comite/seances/{id}/proces-verbal`.
**Données** : `Dossier.validation.comite[]` (Mixed, ajout seul : séance, rang de fiche, résultat, voix, quorum, montant décidé, motif, date, procès-verbal) ; `validation.decisions[].comite` (voix, visa) ; collections `sinistres_comite_compositions` et `sinistres_comite_seances` (index `organisationId, …`).
**Faits :** aucun neuf. **Table :** inchangée (`2026.2`).

## Reste (hors 1292)

- 1293 l'offre (part de la validation acquise) ; 1296 l'ordre refuse `ceuxQuiOntDecide` (votants et visa compris) ; écrans du comité ; convocations et alerte du 3e jour (→ B) ; archive GED du procès-verbal ; signature qualifiée ; mise en service qui exige la composition.

---

## Livraison (poste 2)

**2026-12-20** — `prospera-sinistres-service` **#36** (`MNV-1292`, tête `0f4d7d6`, base `MNV-1291`, non fusionnée, empilée sur #35 et #34) :

- `comite/` : `comite-2026.1.json` (règles datées, empreinte `b3d8f788…` testée), `comite.ts` (pur : composition, quorum en sièges, majorité et voix prépondérante, délai et mode écrit, procès-verbal scellé, visa, accord en vigueur), `registre-du-comite.ts` (mémoire et Mongo : `sinistres_comite_compositions`, `sinistres_comite_seances`, verrou optimiste par `version`), `comite.service.ts`, `comite.controller.ts` (6 écritures, 4 lectures) ; `dossiers.service.ts` : `situationPourLeComite`, `rangerLaDecisionDuComite` (accord : commande tracée ; refus : transition 11 par la route unique), `rangerLeProcesVerbal`, le visa dans `preparerLaValidation` (10a au niveau `COMITE`) ; `ceuxQuiOntDecide`, `actesDe`, `partiesDu` lisent les votants ; manifeste `sinistres` : quatre GET en lecture seule (copie à l'octet, origine `5ce965a9`, empreinte `835dac82…`).
- **Prouvé sans Docker** : 34 purs + 13 de service (dépôt mémoire) + 4 d'invariant de route ; suite complète 77 suites vertes, 1361 tests (2 suites rouges attendues : `app.module.invariant`, `app-cablage.invariant`, binding Kafka natif absent) ; `tsc --noEmit`, `eslint` des fichiers touchés, `npm run build` : 0. **17 mutations, toutes rouges** : quorum à 2, majorité `>=`, voix prépondérante ignorée, exclusion de l'instructeur ignorée, complétude de la composition ignorée, signal bloquant ignoré, refus sans renvoi, accord d'une ancienne fiche accepté, DT qui vise toujours, alerte au 5e jour, procès-verbal toujours intact, séance close votable, votants hors `ceuxQuiOntDecide`, montant décidé ignoré, repli écrit jamais déclenché, clôture sans décisions rendues, votes incomplets ignorés.
- **Écarts au PRD, nommés** : le comité n'est pas un rôle (D-1292-1) ; le `DG` ne donne le visa que si le `DT` a voté (le visa est strict) ; la signature du procès-verbal est le sceau du serveur au nom du président (Q-PO-1292-3) ; la convocation, l'alerte du 3e jour et la bascule écrite ne sont pas envoyées (→ B) ; l'écran de mise en service qui exige la composition n'existe pas (la convocation refuse `COMITE_INCOMPLET`) ; la portée réseau n'est pas appliquée aux votes (D-1292-12) ; l'archive GED du procès-verbal reste à EPIC-214.
- **Pour les suivantes** : 1293 part d'une validation acquise (au niveau du comité, par le visa) ; 1296 refuse `ceuxQuiOntDecide` (votants et visa compris) à l'émission de l'ordre.

**Reste à prouver sur le poste 1**
- `docker compose up` du service (nouveaux modèles Mongo `SinistresComiteComposition` et `SinistresComiteSeance`, `ComiteController`, `ComiteService`) ; suites de câblage (`app.module.invariant`, `app-cablage.invariant`) et Kafka ; banc MongoDB réel (séance rangée en Mixed, `remplacerLaSeance` par `version`, index uniques `numero` et `seanceId`) ; e2e HTTP sans stub (les nouvelles routes n'ont pas d'e2e ici) ; rebase sur `origin/dev` après #34 et #35.
- Le manifeste `sinistres` vise déjà le SHA fusionné `5ce965a9` : rien à recopier si #34 et #35 ne le retouchent pas.
