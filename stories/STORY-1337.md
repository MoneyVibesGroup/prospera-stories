# STORY-1337 : les traités de réassurance par millésime et la cession de chaque dossier

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code** ; code rendu le 2026-12-24 : assurance PR **#28** (`MNV-1337`, tête `5ea3538`, base `dev`), non fusionnée, à intégrer par le poste 1.

**Complexité :** forte (traités versionnés sans écrasement, deux sources — saisie et LC —, un calcul de cession rejoué à chaque mouvement de provision et rangé en mouvement, un contexte de dossier lu d'un fait de `sinistres`, un seuil de sinistre majeur qui range un avis « à aviser »)

**Épic :** EPIC-215 (les contrats lus, la provision et les états techniques) — **Dépôt :** `prospera-assurance-service` (module `assurance`, dossier `traites/`, fonctions neuves ; la comptabilité CIMA éteinte n'est jamais importée, AD-3).
**Lot :** poste 2, lot 7 groupe 1 suite, n° 1 de 4 (1337 → 1340), PR de code vers `dev`. **Dépend de :** 993 (copie de lecture, objet `traite`), 994 (mouvements de provision), 1016.
**Débloque :** 1338 (la coassurance lit `cessions` et s'applique à la part retenue), 1339 (le PSAP reconstruit la part cédée à une date d'arrêté **des mouvements de cession**, sans recalcul), 1340 (l'export des cessions lit les mouvements de cession).
**Ancrage :** FR-190 (la réassurance, par traité et par millésime), FR-57a (seuil de sinistre majeur), AD-11 (ajout seul, francs entiers), AD-12 (paramètres et traités datés, jamais écrasés), AD-3, AD-16 (aucune donnée personnelle dans un fait), annexe C C-8, annexe D `majeur.seuil`, C2 (rôles), C13 (`cession-par-millesime`).
**Hors 1337 :** la clé de coassurance et la charge nette après coassurance (1338) ; l'état PSAP et son export (1339) ; l'export comptable (1340) ; l'**envoi** de l'avis au réassureur et son accusé (demande à B, notification) ; le triangle, le boni/mali, la note de synthèse, les données CRCA ; tout écran ; la cession **des règlements** (elle attend `paiement`).

---

## Pourquoi

Une provision de 30 millions sur un sinistre incendie de 2026 n'est pas à la charge entière de la compagnie : un traité de quote-part en cède une part, un excédent de sinistre prend ce qui dépasse la rétention. Le `DT` doit pouvoir saisir ses traités (millésime par millésime, sans que la correction de l'un efface l'autre), et chaque dossier doit savoir quelle part il cède au traité qui était en vigueur **le jour où le sinistre est survenu** — pas le jour où on le règle. Un dossier sans traité se lit « sans traité », jamais « cédé à zéro ». Quand la provision atteint le seuil de sinistre majeur, le réassureur doit être avisé : Prospera range l'avis « à aviser » ; l'envoi physique est celui de `notification`.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **Un traité a** un millésime, un type (`QUOTE_PART` : taux de cession ; `EXCEDENT_DE_SINISTRE` : rétention et portée), une branche, un réassureur, un contact ; il est saisi par `DT` ou `DG` seulement (`DROIT_INSUFFISANT_TRAITE` pour tout autre rôle, `GEST` et `CPT` compris) | test de service, rôles |
| AC-2 | ⛔ **Un montant incohérent est refusé** (`TRAITE_MONTANT_INCOHERENT`) : taux hors ]0 ; 100] ou à plus de deux décimales, rétention supérieure à la portée (règle de l'annexe C, C-8), montant non entier ; un champ du mauvais type pour le type de traité est refusé (`TRAITE_INVALIDE`) | tests purs |
| AC-3 | ⛔ **Un traité se versionne sans écraser** : resaisir `(millésime, type, branche)` ajoute la version n+1, la version n reste lisible telle quelle ; la clé et le numéro de version sont tenus par un index unique (deux saisies simultanées : une seule passe, l'autre rejoue) | tests purs et de service, mutation |
| AC-4 | ⛔ **Lecture** : `GET …/traites` rend les versions courantes (`DT`, `DG`, `GEST`, `CPT`), avec l'origine (`SAISIE`, `LC`, `DEMO`) ; `GET …/traites/{cle}` rend toutes les versions ; un autre rôle reçoit `DROIT_INSUFFISANT_TRAITE` | test e2e |
| AC-5 | ⛔ **Le jeu de démonstration est marqué** : `POST …/traites/demo` (`DT`, `DG`) pose les structures de la démo (millésimes 2025 et 2026 ; excédent automobile, quotes-parts incendie et transport, excédent de responsabilité, quote-part accident, excédent risques divers) avec `origine: 'DEMO'`, `demo: true` à la lecture ; idempotent (le rejouer n'ajoute aucune version) | test de service |
| AC-6 | ⛔ **Les traités du LC sont reçus s'il les tient** : la cession lit aussi la copie de lecture (objet `traite`, C-8) ; un traité du LC illisible ou incohérent est ignoré, jamais cédé de travers ; pour une même clé, le LC fait foi et une saisie est refusée (`TRAITE_TENU_PAR_LE_LC`) | tests purs et de service |
| AC-7 | ⛔ **La cession de chaque dossier suit le traité du millésime de sa date de survenance** : un sinistre survenu en 2025 est cédé selon le traité 2025, un sinistre de 2026 selon le traité 2026, **quelle que soit la date du mouvement** ; la branche du traité est celle du dossier | tests purs (C13 `cession-par-millesime`), mutation |
| AC-8 | ⛔ **Le calcul** : quote-part = brut × taux (arrondi au franc, une demi-unité monte) ; excédent de sinistre = ce qui dépasse la rétention après la quote-part, plafonné à la portée ; cédé = somme ; retenu = brut − cédé ; tout en francs entiers, sans flottant (BigInt) ; brut = cédé + retenu au franc près | tests purs, propriété |
| AC-9 | ⛔ **« Sans traité » n'est jamais « cédé à zéro »** : sans traité applicable (ou sans branche connue) la cession est `SANS_TRAITE` et son montant cédé est **absent** (`null`), pas `0` ; tant que `sinistres` n'a pas fait connaître la date de survenance, elle est `CONTEXTE_ATTENDU` (aussi `null`) | tests purs, de service et e2e |
| AC-10 | ⛔ **Un point unique** : la cession est recalculée à **chaque mouvement de provision effectif** (proposition effective **et** décision acceptée du `RESP`) par `CessionsService.calculer`, appelée d'un seul endroit de `ProvisionsService`, et **rangée en mouvement dans la même transaction que le mouvement de provision** : ajout seul, numéro par dossier, `traite` utilisé (clé, version, origine, réassureur) ; une proposition qui n'est pas effective (rejetée, en attente) ne recalcule rien | tests de service, mutation |
| AC-11 | ⛔ **Le contexte du dossier vient du fait de `sinistres`** `sinistres.dossier.changed` (branche, date de survenance, version d'état) : une projection par dossier qui n'avance qu'à une version d'état plus récente ; à l'arrivée d'un contexte, une cession `CONTEXTE_ATTENDU` est **recalculée** (nouvelle ligne, déclencheur `CONTEXTE_RECU`) | tests de service |
| AC-12 | ⛔ **Le seuil de sinistre majeur est repéré** (`majeur.seuil`, 20 000 000 FCFA, paramètre versionné et daté, jugé à la date du mouvement) : à l'atteinte, un **avis au réassureur** est rangé `A_AVISER` pour chaque traité de la cession, **une seule fois par dossier et par traité** (index unique), avec la provision brute, la part du réassureur et le contact du traité ; **son envoi est une demande à B** (notification), aucun fait n'est publié ; une provision qui repasse sous le seuil n'efface rien | tests de service, mutation |
| AC-13 | **Lecture de la cession** : `GET …/dossiers/{reference}/cession` rend la cession en vigueur et son historique (`DT`, `DG`, `CPT`, `GEST`, `RESP`, `AUD`) ; la liste des avis `GET …/avis` (`DT`, `DG`, `RESP`) ; un dossier sans provision : `PROVISION_INCONNUE` | test e2e |
| AC-14 | **Aucun montant ni contact dans un fait** : aucun fait neuf n'est publié (l'avis est lu, pas poussé) ; les faits `assurance.provision.changed@1` ne changent pas | revue + test |
| AC-15 | **Rien d'importé de la comptabilité CIMA éteinte** (AD-3) ; collections préfixées `assurance_` ; le gate `ASSURANCE_NOT_ENTITLED` garde chaque route ; rôles lus de `user.roles` | lint, e2e |

## Décisions retenues par défaut (contestables)

- **D-1337-1 — Le millésime d'un sinistre est l'année UTC de sa date de survenance.** Le traité couvre les sinistres survenus pendant son millésime (base « survenance »). Lomé est à l'heure UTC. `ECHU` (LC) ne retire rien : un traité échu couvre encore les sinistres de son millésime (en « run-off ») ; le statut est informatif.
- **D-1337-2 — La clé d'un traité est `(millésime, type, branche)`**, la branche normalisée (majuscules, sans accent, sans ponctuation). Un seul traité de chaque type par millésime et par branche ; resaisir la clé crée la version suivante.
- **D-1337-3 — Le LC fait foi pour une clé qu'il tient.** Le propriétaire de l'objet est le LC quand il le tient (annexe C, C-8 : « le LC s'il le tient, sinon Prospera ») ; une saisie sur la même clé est refusée plutôt que laissée dormir. Le jeu de démonstration, lui, s'efface devant le LC et devant la saisie : il ne se pose pas sur une clé déjà tenue.
- **D-1337-4 — La quote-part se prend d'abord ; l'excédent de sinistre protège ce qui reste.** C'est l'usage des programmes en cascade du marché CIMA : le XL s'applique au net de quote-part. La rétention et la portée se lisent donc sur la part retenue après la quote-part.
- **D-1337-5 — Le taux est en pour cent à deux décimales** (le LC le donne en %), stocké en centièmes de pour cent entiers pour le calcul (jamais de flottant sur un franc).
- **D-1337-6 — La cession est un mouvement propre**, numéroté par dossier (`sequence`), qui porte `mouvementSequence` (le mouvement de provision qui l'a déclenchée, `null` pour un recalcul de contexte). C'est ce que 1339 reconstruira à une date d'arrêté, sans refaire le calcul avec les paramètres du jour (AD-11).
- **D-1337-7 — Le contexte du dossier est une projection du fait `sinistres.dossier.changed`**, pas une demande à `sinistres` (AD-2) : branche et date de survenance. Si la branche manque, la cession est `SANS_TRAITE` (raison `BRANCHE_INCONNUE`), jamais deviné.
- **D-1337-8 — Le seuil majeur se juge sur la provision brute, à la date du mouvement.** C'est l'enjeu du dossier (FR-57a) ; le paramètre est daté (`reassurance-2026.1.json`, empreinte figée) et se lit à la date de l'acte. Les autres déclenchements de FR-57a (comité, rapports) ne sont pas de cette story.
- **D-1337-9 — Un avis par dossier et par traité, pas un par franchissement.** Le premier franchissement le range ; un retour sous le seuil puis un nouveau franchissement n'en crée pas un second (l'avis envoyé ne s'annule pas).
- **D-1337-10 — Le contact d'un traité est un texte libre de 200 caractères au plus**, lu seulement par les rôles qui lisent le traité ; il ne part dans aucun fait (AD-16).
- **D-1337-11 — Les lecteurs d'une cession sont ceux de la provision** (`GEST`, `RESP`, `DG`, `DT`, `CPT`, `AUD`) ; les lecteurs d'un traité sont ceux de C2 (`DT`, `DG`, `GEST`, `CPT`). `ADMIN` ne lit rien.

## Questions au PO (défaut appliqué)

- **Q-PO-1337-1 — Le XL s'applique-t-il au net de quote-part, ou au brut ?** Défaut appliqué : au net (D-1337-4). Une compagnie qui programme son XL sur le brut le dira à la mise en service ; le calcul est isolé dans une seule fonction.
- **Q-PO-1337-2 — Une nouvelle version de traité recalcule-t-elle les dossiers déjà cédés ?** Défaut appliqué : non, à la saisie ; la cession suit le traité **au prochain mouvement de provision** du dossier (chaque ligne garde sa version). Un recalcul d'office d'un portefeuille est une opération de mise en service, pas de cette story.
- **Q-PO-1337-3 — Plusieurs traités d'un même type sur une branche et un millésime ?** Défaut appliqué : un seul (D-1337-2) ; deux tranches d'excédent se saisiront comme deux branches ou une extension ultérieure.
- **Q-PO-1337-4 — Qui lit les avis « à aviser » ?** Défaut appliqué : `DT`, `DG`, `RESP` (le `RESP` possède le seuil, annexe D).

## Contrat

**Routes** (`@FonctionDuCircuit`, gate `ASSURANCE_NOT_ENTITLED`, rôles lus dans `user.roles`, aucune `@Roles(TENANT_*)`), préfixe `/api/v1/assurance/reassurance` :
`POST traites` (`DT`, `DG`) `{ millesime, type, branche, tauxCession? | retention?, portee?, reassureur, contact?, statut? }` → 201 le traité (version rangée) ; `GET traites` (`?millesime`, `?branche`) ; `GET traites/{cle}` (toutes les versions) ; `POST traites/demo` ; `GET dossiers/{reference}/cession` ; `GET avis` (`?etat`).
**Refus :** `DROIT_INSUFFISANT_TRAITE` 403, `TRAITE_INVALIDE` 400, `TRAITE_MONTANT_INCOHERENT` 400, `TRAITE_TENU_PAR_LE_LC` 409, `TRAITE_INCONNU` 404, `ECRITURE_CONCURRENTE_TRAITE` 409, `PROVISION_INCONNUE` 404 (existant).
**Collections** (préfixe `assurance_`) : `assurance_reassurance_traites` (ajout seul, unique `(organisationId, cle, version)`), `assurance_reassurance_cessions` (ajout seul, unique `(organisationId, reference, sequence)`), `assurance_reassurance_avis` (unique `(organisationId, reference, traiteCle)`), `assurance_dossiers_contexte` (une ligne par `(organisationId, reference)`, n'avance qu'à une `versionEtat` plus récente).
**Mouvement de cession** (ce que 1338, 1339 et 1340 liront) : `{ organisationId, dossierId, reference, sequence, mouvementSequence | null, declencheur ('MOUVEMENT_DE_PROVISION' | 'CONTEXTE_RECU'), brut, devise, statut ('CEDEE' | 'SANS_TRAITE' | 'CONTEXTE_ATTENDU'), raison?, millesime?, brancheCle?, survenuLe?, lignes[{ cle, version, origine, type, reassureur, cede }], cedee (nombre | absent), retenue (nombre | absent), majeur, seuilMajeur, versionParametres, parId, calculeeLe }` — `brut = cedee + retenue` au franc près quand `statut = CEDEE`. 1338 applique la clé de coassurance à `retenue` (part compagnie / part coassureurs) et à `brut` ; 1339 lit, à une date d'arrêté, la dernière cession dont `calculeeLe` ≤ l'arrêté.
**Faits :** aucun neuf. **Consommé :** `sinistres.dossier.changed@1` (groupe `assurance.sinistres-dossier`, depuis le début). **Paramètre :** `reassurance-2026.1.json` (`majeur.seuil` = 20 000 000 FCFA), version publiée jamais modifiée. **Demande → B :** l'envoi de l'avis au réassureur (lire `GET …/avis?etat=A_AVISER`, poser `ENVOYE` par une demande ultérieure).

## Reste (hors 1337)

- 1338 : la clé de coassurance ; 1339 : l'état PSAP ; 1340 : l'export comptable.
- L'envoi physique et l'accusé de l'avis au réassureur (B, notification) ; le recalcul d'office d'un portefeuille à une nouvelle version de traité ; la cession des règlements (`paiement`).

---

## Livraison (poste 2)

**Prouvé (sans Docker) :** `tsc --noEmit` et `npm run build` verts ; ESLint sur les fichiers touchés (hors `␍` des fichiers CRLF) ; quatre suites neuves dans `traites/` (82 tests : pur, services, rôles, démonstration, LC, contexte tardif, avis unique, écriture concurrente) ; e2e neuf `assurance-traites` 12/12 et `assurance-provisions` 7/7 (le module Kafka natif, sans prébuild win32, doublé par un stub hors dépôt) ; `app.module.injection`, `app-cablage` et `app.module.invariant` verts avec ce stub (câblage Nest du nouveau contrôleur, des services et du consommateur) ; suite complète 2419 verts. Invariants du service mis à jour : 8 consommateurs, 13 contrôleurs gardés, portée (`assurance/reassurance`), devise lue des paramètres (jamais en dur). **Dix mutations rougies** : millésime pris au mouvement, « sans traité » cédé à zéro, excédent lu sur le brut, avis en double, décision sans cession, seuil strict, `GEST` saisit, contexte sans recalcul, version écrasée, LC sans priorité. Les 4 suites restantes rouges (`provisions.service.spec` empreintes des schémas, `referentiel-assets`, `bundled-artifact-source`) sont les empreintes de fichiers CRLF de ce poste, déjà rouges avant.

**Décisions** : D-1337-1 → 11 (fiche) ; en plus, `TRAITE_INCHANGE` (une saisie identique à la version en vigueur est refusée) et `TRAITE_TENU_PAR_LE_LC` ; un traité du LC sans devise lisible est ignoré. Q-PO-1337-1 → 4 : défauts appliqués. **Copie de schéma** : `sinistres.dossier.changed` copié à l'octet dans `contrat/consommes` (plateforme dev `66f0651`, empreinte `9016e53d…`), aucun schéma publié neuf.

**Reste au poste 1** : `docker compose up` ; e2e sur vrai MongoDB (la transaction mouvement + cession + avis, les index uniques `une_cession_par_numero`, `un_avis_par_dossier_et_traite`, `une_version_par_traite`, `un_contexte_par_dossier`) ; consommateur Kafka réel du groupe `assurance.sinistres-dossier` ; rebase de la pile 1338 → 1340 sur #28. **Demande à B** : l'envoi de l'avis au réassureur (`GET /api/v1/assurance/reassurance/avis?etat=A_AVISER`).
