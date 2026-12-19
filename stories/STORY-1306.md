# STORY-1306 : le plan de journée et la tournée ordonnée — le serveur propose, le superviseur retouche, l'agent lit son plan

Status: code (poste 2) — fiche écrite le 2026-12-19 **avant le code** (docs #1639) ; code rendu le 2026-12-19 :
prospera-terrain-service #5 (`MNV-1306`, tête `d0bba4d`, base `dev`), non fusionnée, à intégrer par le poste 1.

**Épic :** EPIC-233 (le terrain). **Exigences :** FR-173 (générer le plan de journée), FR-100 (plan de journée et tournée
ordonnée). **Dépôt :** `prospera-terrain-service` (module `terrain`, partagé avec la microfinance : le vocabulaire est une
donnée, un seul binaire). **Dépend de :** STORY-1058 (jeu « Grossiste du Golfe », routes C13), STORY-1060 (paramètres versionnés
et calendrier), STORY-1053 (droits, portée). **Première de la chaîne terrain 1306 → 1309** (poste 2) : 1307 la visite (« Y
aller », clôture à 200 m ou avec motif, une seule visite comptée), 1308 commande et encaissement d'espèces, remise de caisse et
écart, 1309 la vue du superviseur. Elles s'empilent sur la branche `MNV-1306`. **Pas d'écran** (EPIC-234 et `prospera-app`
consommeront ces routes).

**Sources :** PRD distributeur FR-100, FR-173, modèle « Plan de journée / Visite / Tournée / Position » (lignes 1985-2000),
« Règles du noyau » (ordre, motif déduit de l'état du Tiers, une seule visite `EN_COURS` par agent, le serveur est seul juge),
FR-121 (visite planifiée depuis un Dossier de recouvrement : « relance d'impayé », rang 0) ; spine distributeur AD-1, AD-12
(paramètres versionnés, figés à l'acte), AD-13 (l'appareil propose, le serveur juge), AD-15 (vocabulaire en donnée), AD-23
(portée, droits, données privées appliqués par le serveur) ; fiches 1058 (forme du jeu) et 1060 (paramètres, calendrier).

## Pourquoi

Aujourd'hui `terrain` ne sait que **recevoir** un plan de journée par l'import du jeu : aucune route ne le sert, rien ne le
construit. Cette story fait trois choses : (1) le **serveur propose** le plan du lendemain ouvré de chaque agent, par des
règles (fréquence de passage, motif déduit de l'état du Tiers, priorité du motif, proximité) ; (2) le **superviseur** le valide,
déplace, ajoute, reporte ou annule (dans son périmètre) ; (3) l'**agent** lit **son** plan (et seulement le sien), ajoute une
visite non planifiée (signalée), reporte ou annule avec motif. L'ordre, le motif, les horaires et la durée estimée sont calculés
**sur le serveur** (l'appareil les recalculera hors connexion avec les mêmes formules, plus tard).

## Le modèle (posé pour 1307 → 1309)

- **Plan de journée** (`terrain_plans_de_journee`, collection existante du jeu, étendue) : un agent, un jour (`date`
  `AAAA-MM-JJ`, Lomé), `etat` (`PROPOSE` | `VALIDE`), `origine` (`GENERE` | `JEU` | `SUPERVISEUR`), `parametresVersion` (figée,
  AD-12), `revision` (version lue exigée pour retoucher), `prochainRang`, auteur et date de chaque acte (`genereLe/Par`,
  `valideLe/Par`, `modifieLe/Par`).
- **Visite planifiée = un arrêt** (`terrain_visites`, collection neuve ; **c'est l'objet que 1307 fera vivre** : `EN_COURS`,
  `REALISEE`, clôture, position) : `visiteId`, `planId`, `commercialId`, `noeudId` (zone de l'agent, pour la portée), `date`,
  `rang`, `pointDeVenteId`, `motif` (code de la donnée), `origine` de l'arrêt (`PLAN_GENERE` | `SUPERVISEUR` | `AGENT` |
  `DOSSIER_RECOUVREMENT` | `JEU`) et `origineRef` (l'identifiant du Dossier, **sans que 1306 code ce lien** : FR-121 posera
  des lignes `DOSSIER_RECOUVREMENT` que le générateur place en tête), `heurePrevue`, `dureePrevueMin`, `statut` (`PLANIFIEE`,
  `EN_COURS`, `REALISEE`, `REPORTEE`, `ANNULEE`), `motifDuStatut`, `nonPlanifiee` + `signaleLe` (visite ajoutée par l'agent),
  `cleIdempotence`, `creePar/creeLe`, `modifiePar/modifieLe`. 1306 ne pose que `PLANIFIEE`, `REPORTEE`, `ANNULEE` ; `EN_COURS`
  et `REALISEE` sont à 1307 (la contrainte « une seule `EN_COURS` par agent » = un index unique partiel, à poser par 1307).
- **État du Tiers** (`terrain_etat_des_tiers`, projection neuve) : par point de vente, `segment` (`ACTIF_FIDELE`, `A_RISQUE`,
  `PROSPECTION`, `PREMIER_CONTACT`), `plusAncienneEcheanceLe` (la créance échue la plus ancienne, nul si aucune),
  `reclamationOuverte`, `lancementEnCours`, `revision`. **Lue** par le générateur ; **alimentée** par les faits
  (`paiement.creance.changed@1`, etc.) dans une story de câblage Kafka (hors poste 2) : ici, une fonction `poserEtatDuTiers`
  (état absolu, la révision la plus haute gagne) et les tests. Sans état connu, un Tiers est `ACTIF_FIDELE`, sans motif
  prioritaire : « réassort ».
- **Portefeuille d'un agent** : les points de vente **de la zone de l'agent** (même `noeudId`). L'agent est reconnu par
  `terrain_commerciaux.userId` (champ neuf, projection de `reseau.commercial.changed@1` : alimenté par les faits ; absent du
  jeu).

## Décisions retenues par défaut (contestables)

- **D-1306-1 — Les arrêts sont des lignes, pas un tableau dans le plan.** Une ligne par visite permet l'index unique partiel
  de 1307, la lecture d'une visite par son identifiant (`GET /visites/{id}` du manifeste) et les liens des commandes et des
  encaissements de 1308. L'import du jeu écrit aussi ces lignes (origine `JEU`, motif `VENTE` → `REASSORT`, `PROSPECTION` →
  `PROSPECTION`) et `terrain_visites` entre au plan d'effacement C13 : **une seule lecture** pour les plans du jeu et ceux du
  serveur. Le tableau `visites` du plan du jeu reste écrit (compatibilité des exports), il n'est plus lu.
- **D-1306-2 — Les motifs sont une donnée** (C6, AD-15) : `plan.motifs = [{ code, libelle, rang, dureeMin, conseil }]` ; par
  défaut les six du distributeur, rangs du PRD : `RELANCE_IMPAYE` 0, `RECLAMATION` 1, `REASSORT` 2, `LANCEMENT_PRODUIT` 3,
  `FIDELISATION` 4, `PROSPECTION` 5 ; durées 20 à 45 min ; `conseil` = gabarit par motif (le conseil d'une visite est une règle
  par motif **avec sa provenance** `{ texte, provenance: "REGLE_PAR_MOTIF:<code>@v<version des paramètres>" }`, FR-16 ; les
  phrases tirées au hasard de la démo ne sont pas reprises, les gabarits initiaux sont écrits ici, à relire). La microfinance
  remplace la liste (rangs de l'annexe D) par ses paramètres, sans code.
- **D-1306-3 — Le motif se déduit de l'état du Tiers** (règle du noyau, paramétrable : `plan.regleDeMotif` nomme le code de
  motif de chaque cas) : créance échue depuis plus de `seuilRelanceJours` (7) → `RELANCE_IMPAYE` ; `PROSPECTION` ou
  `PREMIER_CONTACT` → `PROSPECTION` ; `A_RISQUE` → `RECLAMATION` si une réclamation est ouverte, sinon `FIDELISATION` ;
  `ACTIF_FIDELE` → `LANCEMENT_PRODUIT` si un lancement est en cours, sinon `REASSORT`. Chaque code nommé doit exister dans
  `motifs` (validé). Fonction pure `motifDuTiers`.
- **D-1306-4 — Ce qui entre dans le plan, dans cet ordre** (FR-173) : (1) les arrêts déjà posés pour cet agent et ce jour par un
  Dossier de recouvrement (`DOSSIER_RECOUVREMENT`, planifiés, sans plan encore) ; (2) les Tiers dont le motif est prioritaire
  (`plan.motifsPrioritaires`, par défaut `RELANCE_IMPAYE`, `RECLAMATION`) — sauf s'ils ont été **visités** dans les
  `repriseMinJours` derniers jours (3) ; (3) les Tiers **en retard** sur leur fréquence de passage (`frequencesJours` : actif
  et fidèle 14, à risque 7, prospection et premier contact 7 ; jamais visité = en retard ; le plus en retard d'abord). On
  coupe à `visitesParJourMax` (14). Un Tiers déjà au plan du jour n'est pas repris deux fois ; un Tiers visité hier n'est pas
  reproposé avant sa fréquence (sauf motif prioritaire, qui passe en tête mais respecte `repriseMinJours`).
- **D-1306-5 — L'ordre de la tournée** : rang du motif, puis proximité (plus proche voisin **à l'intérieur d'un groupe de même
  motif**, en partant du dernier arrêt du groupe précédent ; le premier arrêt du premier groupe est le Tiers de plus petit
  identifiant : déterministe) ; à égalité d'ordre, les arrêts de Dossier d'abord. Les horaires : premier arrêt à
  `premierArret` (08:00), un arrêt toutes les `intervalleMin` (65) minutes, durée prévue par motif ; les valeurs du PRD sont
  prises telles quelles (14 arrêts × 65 min dépassent la journée : constat à valider, Q-PO-1306-3).
- **D-1306-6 — La durée estimée** de la tournée = distance à vol d'oiseau (haversine) ÷ `vitesseKmH` (22) + `arretMin` (12) ×
  arrêts ; la route rend aussi le trajet « ordre priorité » comparé au « plus proche voisin » avec le gain en km (la
  comparaison du PRD ; le routage routier réel et le géocodage sont hors périmètre, bouton « bientôt »).
- **D-1306-7 — Le jour du plan** : un plan se propose pour un **jour ouvré du calendrier de l'organisation** (STORY-1060) ;
  un autre jour : `422 JOUR_NON_OUVRE` (`JOUR_NON_TRAVAILLE` ou `JOUR_FERIE` dans `details`). Le « lendemain ouvré » du soir
  est `dateDuJourOuvre(calendrier, aujourd'hui, 1)`. Une date passée : `422 DATE_PASSEE` (rien ne se propose pour hier).
- **D-1306-8 — Le superviseur retouche jusqu'à `heureLimiteSuperviseur` (18:00, heure de Lomé) du jour du plan ; sans action de
  sa part, le plan proposé s'applique** (l'agent le lit tel quel, `etat: PROPOSE`). Après l'heure, ou un jour passé :
  `409 PLAN_FIGE`. (Lecture retenue de « jusqu'à 18:00 » : le soir proposé, validé jusqu'au soir du jour même ; Q-PO-1306-2.)
  Valider un plan est idempotent (déjà `VALIDE` : renvoie l'existant).
- **D-1306-9 — Idempotence et concurrence.** Générer est idempotent : un plan existe déjà pour (agent, date) ⇒ il est
  renvoyé (`dejaPropose: true`), jamais un second (identifiant déterministe + index unique `(organisationId, planId)` : la
  course perdue relit le gagnant). Retoucher (déplacer, reporter, annuler, valider) exige la **`revision` lue** du plan ;
  périmée : `409 PLAN_REVISION_PERIMEE` (`details.revisionCourante`), comme les paramètres. Ajouter une visite porte une
  **`cleIdempotence`** (index unique `(organisationId, cleIdempotence)`) : rejouée, elle renvoie l'arrêt déjà créé ; le rang est
  pris par un compteur atomique du plan (pas de course sur le rang).
- **D-1306-10 — Droits et portée, jugés par le serveur** (AD-23, socle 1053 réutilisé, aucun droit neuf) : l'**agent**
  (`terrain:visite:realiser`) ne lit que **son** plan (reconnu par `userId`) et n'ajoute, ne reporte et n'annule que sur le
  sien ; le **superviseur** (`terrain:tournee:planifier` pour proposer, valider, déplacer, ajouter ; `terrain:equipe:consulter`
  pour lire) ne voit et ne touche que les agents dont la **zone** est dans sa portée réseau (`PorteesDesMembres`, lecture pour
  lire, écriture pour toucher ; échec fermé). Un plan ou une visite hors portée : `403 HORS_PORTEE` (un appel direct sur le plan
  d'un autre agent est **refusé**, FR-100). Un membre qui n'est ni agent reconnu ni superviseur en portée ne reçoit rien.
- **D-1306-11 — Reporter ou annuler : motif obligatoire** (`422 MOTIF_OBLIGATOIRE`, 5 à 300 caractères) ; une visite
  `PLANIFIEE` seulement (`409 STATUT_NON_MODIFIABLE` sinon : les `EN_COURS` et `REALISEE` sont à 1307). Une visite
  **ajoutée par l'agent** exige un motif de visite (`motif`) et un **pourquoi** (`motifDuStatut`) ; elle est marquée
  `nonPlanifiee` et signalée (`signaleLe`) : le superviseur la voit dans le plan (la notification est une suite, Q-PO-1306-4).
- **D-1306-12 — Les paramètres** (STORY-1060) : `terrain_parametres` porte une clé `plan` de plus (toutes les valeurs ci-dessus,
  avec leurs défauts) ; une version écrite avant 1306 (sans `plan`) est **complétée par les défauts à la lecture** ; un `PUT` qui
  omet `plan` garde les défauts (compatible). Le plan garde `parametresVersion`. Validation fermée : `PARAMETRES_INVALIDES`
  nomme chaque défaut (rang en double, code inconnu, fréquence ≤ 0, heure mal formée…).
- **D-1306-13 — Vue semaine et historique** : `GET /terrain/plans/semaine?date=` rend les plans du lundi au samedi de la semaine
  (avec décompte par statut) ; `GET /terrain/visites/historique` les **40 dernières visites faites** (`REALISEE`, plus récentes
  d'abord, 40 au plus, `limite` ≤ 40), toutes deux sous la même portée. Les `REALISEE` n'existent qu'avec 1307 : la route est
  prouvée sur des lignes posées par le test.
- **D-1306-14 — Aucun fait publié.** `terrain.visite.changed@1` (état complet d'une visite) naît avec 1307, la première
  transition qui compte pour `credit` et l'IA ; 1306 n'écrit que des plans et des arrêts planifiés, tracés par auteur et date
  sur la ligne, et par la piste d'audit chaînée (`terrain_audit`) pour les actes du superviseur (valider, déplacer, reporter,
  annuler).
- **D-1306-15 — Le déclencheur du soir n'est pas dans cette story.** Le service sait proposer (méthode et route
  `POST /terrain/plans/proposer`, idempotente) ; la tâche planifiée qui l'appelle chaque soir pour toutes les organisations est
  un câblage d'exploitation du moteur (poste 1, Q-PO-1306-5). Défaut : la route, appelée par le superviseur ou par la tâche.

## Contrats (annoncés avant le code)

`prospera-terrain-service`, routes `/api/v1/terrain/…` (module `terrain`, garde `TERRAIN_NOT_ENTITLED` comme les autres) :

- `GET /plans?date=AAAA-MM-JJ[&commercialId=]` → `{ plans: [PlanDto] }` ; `GET /plans/{planId}` → `PlanDto` ;
  `GET /plans/semaine?date=` → `{ du, au, plans: [PlanResume] }` ; `GET /visites/historique?[commercialId=]&limite=` →
  `{ visites: [VisiteDto] }` ; `GET /visites/{visiteId}`.
- `POST /plans/proposer` `{ date, commercialId? }` (`terrain:tournee:planifier`) → `{ plans: [{ …PlanDto, dejaPropose }] }` ;
  `POST /plans/{planId}/valider` `{ revision }` ; `POST /plans/{planId}/visites` `{ cleIdempotence, pointDeVenteId, motif,
  motifDuStatut?, heurePrevue? }` → `201`/`200` ; `PATCH /plans/{planId}/visites/{visiteId}` `{ revision, rang?, heurePrevue?,
  statut?: REPORTEE | ANNULEE, motifDuStatut? }`.
- `PlanDto = { planId, commercialId, agent: { prenom, nom }, date, etat, origine, revision, parametresVersion, limiteSuperviseur,
  modifiable, visites: [VisiteDto], trajet: { kmOrdrePriorite, kmPlusProcheVoisin, gainKm, dureeEstimeeMin }, creePar, … }` ;
  `VisiteDto = { visiteId, rang, pointDeVente: { id, nom, commune, position }, motif, motifLibelle, conseil: { texte,
  provenance }, heurePrevue, dureePrevueMin, statut, motifDuStatut?, origine, origineRef?, nonPlanifiee }`.
- Refus : `403 HORS_PORTEE | DROIT_INSUFFISANT`, `404 PLAN_INTROUVABLE | VISITE_INTROUVABLE | POINT_DE_VENTE_INCONNU |
  AGENT_INCONNU`, `409 PLAN_REVISION_PERIMEE | PLAN_FIGE | STATUT_NON_MODIFIABLE | VISITE_DEJA_AU_PLAN`, `422 JOUR_NON_OUVRE |
  DATE_PASSEE | MOTIF_INVALIDE | MOTIF_OBLIGATOIRE`.
- Données : collections `terrain_visites`, `terrain_etat_des_tiers` (neuves, au plan d'effacement C13), champs ajoutés au plan
  et au commercial (`userId`) ; paramètres : clé `plan`. Manifeste `terrain` : **inchangé** (aucun droit, aucun fait ; la
  consommation de `paiement.creance.changed@1` sera déclarée par la story de câblage qui l'écrit).
- → **D / 1307** : empiler sur `MNV-1306`, `EN_COURS`/`REALISEE` + index unique partiel + `terrain.visite.changed@1`.
  → **poste 1** : consommateurs `reseau.commercial.changed@1` (→ `userId`), `paiement.creance.changed@1` et état du Tiers
  (→ `terrain_etat_des_tiers`), tâche du soir.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1306-1** — Le portefeuille d'un agent = les points de vente de sa zone (D-1306-1, noeud commun). Défaut : cela ; une
  affectation Tiers → agent dédiée (portefeuille nominatif) est une story de `reseau` / `pdv`.
- **Q-PO-1306-2** — « Le superviseur retouche jusqu'à 18:00 » : du jour même du plan (D-1306-8). Défaut : cela.
- **Q-PO-1306-3** — Les valeurs du PRD (14 visites, 65 minutes entre deux arrêts) donnent un dernier arrêt vers 21 h 25.
  Défaut : appliquées telles quelles, paramétrables ; à confirmer avec un distributeur.
- **Q-PO-1306-4** — La visite ajoutée par l'agent « est signalée au superviseur » : ici un marquage lisible dans le plan ;
  la notification (cloche, WhatsApp) est une suite. Défaut : cela.
- **Q-PO-1306-5** — Qui déclenche la proposition du soir pour toutes les organisations ? Défaut : une tâche du moteur appelle
  la route (poste 1) ; en attendant le superviseur la lance.
- **Q-PO-1306-6** — Les conseils par motif (D-1306-2) : gabarits écrits ici faute des phrases de la démo ; à relire par le
  métier. Défaut : cela.

## Critères d'acceptation

- **AC-1 (motif)** : un test avec un Tiers de chaque état rend le motif de la règle du noyau ; une créance échue depuis 8 jours
  (seuil 7) → `RELANCE_IMPAYE`, depuis 7 jours → non ; chaque code nommé par la règle existe dans les motifs.
- **AC-2 (ordre)** : une visite de chaque motif sort dans l'ordre des rangs ; à motif égal, plus proche voisin ; les arrêts
  d'un Dossier passent avant tous les autres ; déterministe (deux appels, même plan).
- **AC-3 (sélection)** : 14 visites au plus ; un Tiers visité hier n'est pas reproposé avant sa fréquence ; un Tiers en retard
  l'est ; un motif prioritaire entre sans attendre sa fréquence mais pas dans `repriseMinJours` ; un Tiers n'entre qu'une fois.
- **AC-4 (horaires et trajet)** : premier arrêt 08:00, un toutes les 65 min, durée par motif ; durée estimée = distance ÷ 22 +
  12 × arrêts ; gain en km du plus proche voisin ≥ 0 sur l'ordre de priorité.
- **AC-5 (proposer)** : le jour doit être ouvré (calendrier de l'organisation), non passé ; idempotent (deux appels, un plan, deux
  courses, un plan) ; le plan garde `parametresVersion`, auteur et date ; un agent sans Tiers en zone reçoit un plan vide.
- **AC-6 (portée et droits)** : l'agent ne lit que son plan, `403 HORS_PORTEE` sur celui d'un autre ; le superviseur ne voit et ne
  touche que sa portée ; sans portée, rien (échec fermé) ; sans le droit : `403 DROIT_INSUFFISANT`, rien n'est changé.
- **AC-7 (retoucher)** : valider, déplacer (rang, heure), ajouter, reporter, annuler ; révision périmée refusée, rien écrit ;
  plan figé après 18:00 refusé ; reporter ou annuler sans motif refusé ; une visite non `PLANIFIEE` n'est pas touchée.
- **AC-8 (agent)** : l'ajout par l'agent porte sa clé d'idempotence (rejouée, un seul arrêt), est marqué `nonPlanifiee`, signalé ;
  deux ajouts simultanés prennent deux rangs.
- **AC-9 (lectures)** : vue semaine lundi → samedi ; historique ≤ 40, plus récentes d'abord ; `GET /visites/{id}` sous portée.
- **AC-10 (paramètres et jeu)** : une version 1060 sans `plan` se lit complétée ; un `PUT` sans `plan` passe ; une règle
  incohérente est refusée ; l'import du jeu écrit les arrêts, l'effacement C13 les efface (invariant du plan d'effacement).
- **AC-11 (preuves)** : `tsc`, lint des fichiers touchés, build, unitaires, e2e sans pile ; mutations rouges sur chaque règle neuve.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures, service sur un dépôt en mémoire), e2e des routes (vraie chaîne de gardes, service
doublé), mutations. **À prouver sur le poste 1** : `docker compose up` (câblage Nest du module), tests d'intégration sur vrai
MongoDB (index uniques, courses de l'ajout et de la génération, import du jeu et effacement), Kafka (consommateurs, hors story).

## Livraison (poste 2)

PR de code : **prospera-terrain-service #5** (`MNV-1306`, tête `d0bba4d`, base `dev`), non fusionnée. 1307 s'empile sur `MNV-1306`.

- **Écarts à la fiche** : les refus de validation répondent **400** (la fabrique de refus n'a pas de 422) : `JOUR_NON_OUVRE`, `DATE_PASSEE`,
  `DATE_INVALIDE`, `MOTIF_INVALIDE`, `MOTIF_OBLIGATOIRE`, `DEMANDE_INVALIDE` ; `POST /plans/{id}/visites` répond `201` (créé) ou `200` (clé rejouée)
  avec `{ visite, dejaCree }` ; `POST /plans/proposer` et `…/valider` répondent `201` ; `POST proposer` rend `{ plans: [PlanVu + dejaPropose] }`.
  **Q-PO-1306-3 corrigée** : 14 arrêts à 65 minutes finissent à **22:05** (pas 21:25) ; un plan dont le dernier arrêt passerait minuit est refusé
  à la validation des paramètres. Un agent est reconnu par `terrain_commerciaux.userId` **ou** par son `commercialId` (celui du jeu est le compte,
  `identifiant-du-jeu.ts`). Un `PUT` des paramètres qui ne parle que du calendrier **garde le plan courant** (jamais remis aux défauts).
  Un plan du jeu importé avant 1306 n'a pas d'arrêts en lignes : l'import se rejoue (essai) pour les produire.
- **Fichiers communs touchés** : `terrain.module.ts`, `jeu/schemas.ts` (champs du plan, `userId`), `parametres/` (clé `plan`), `instance/part-terrain.ts`
  (arrêts du jeu, plan d'effacement : `terrain_visites`, `terrain_etat_des_tiers`), attentes de `part-terrain.spec`, `parametres.spec`,
  `instance-c13.int-spec`, `parametres.int-spec`.
- **Prouvé sans pile (Node 24)** : `tsc` (src et test), lint, build ; unitaires **410** (règles 31, service sur dépôt en mémoire 30) ; e2e **35**
  (plans 6) et invariants de câblage (`app-cablage`, `app.module`, `acces`) rejoués avec une doublure locale du binding Kafka natif (hors dépôt) ;
  **mutations 28/28 rouges** (seuil de relance, reprise, fréquence, doublon, plafond, rangs, ordre des retards, intervalle, départ du groupe,
  gain, durée, semaine, Dossier en tête, règle de motif, minuit, figement 18:00, révision, portée de l'agent, déplacement par l'agent, motifs
  obligatoires, statut, jour ouvré, validation idempotente, signalement, clés d'idempotence). Un mutant survivant (tri des urgents au plafond) a donné
  un test de plus.
- **Reste au poste 1** : `docker compose up` ; `npm run test:int` sur vrai MongoDB (`test/integration/plans.int-spec.ts`, neuf et non exécuté ici ;
  `instance-c13` et `parametres` mis à jour) ; e2e et invariants avec le vrai binding Kafka ; consommateurs Kafka (`reseau.commercial.changed@1` →
  `userId`, `paiement.creance.changed@1` → `terrain_etat_des_tiers`, avec amendement du manifeste `consomme`) ; tâche du soir (Q-PO-1306-5).
- **Pour 1307** : base `MNV-1306` ; `terrain_visites` porte déjà `EN_COURS`/`REALISEE` dans son énumération ; à poser : index unique partiel « une
  seule `EN_COURS` par agent », `demarreeA`/clôture/position, `terrain.visite.changed@1`. `retoucherPlan` (révision) et `prendreUnRang` sont
  réutilisables ; `DepotDesPlans` est le port (doublure : `test/utils/depot-en-memoire.ts`).
