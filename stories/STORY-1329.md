# STORY-1329 : le terrain apprend les commerciaux et l'état des tiers, et propose le plan chaque soir

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code**.

**Épic :** EPIC-233 (le terrain). **Exigences :** FR-173 (le serveur propose chaque soir, pour le lendemain ouvré, le plan de chaque agent ; le
superviseur le valide ou le retouche), FR-100 (l'agent lit **son** plan : il faut donc relier un commercial à son compte). **Dépôt :**
`prospera-terrain-service`, module `terrain`. **Dépend de :** STORY-1309 (PR terrain #8, branche `MNV-1309`, **non fusionnée**, sur #7, #6, #5). **Suite de
1306** : ce que 1306 a laissé « hors story, poste 1 » (Q-PO-1306-5 et les consommateurs de la liste « Reste au poste 1 »). **Backend seul, sans Docker,
sans rien changer dans `paiement`** (consigne de l'utilisateur du 24/12) : `paiement.creance.changed@1` est **lu**, jamais modifié. La conquête EPIC-238
(1330 → 1335) s'empile sur la branche de cette story.

**Sources :** PRD distributeur FR-173, FR-100 ; fiche 1306 (D-1306-3 motif déduit de l'état du Tiers, D-1306-7 jour ouvré, D-1306-9 idempotence,
D-1306-15 déclencheur du soir ; « Reste au poste 1 ») ; fiche 1309 ; fiche 1060 (calendrier de l'organisation) ; spine distributeur AD-6 (un fait lu n'est
jamais recalculé), AD-12 (paramètres versionnés), AD-15, AD-23 ; consommateurs de référence : `ConsommateurDeFaits` du socle (STORY-1053), la lecture
`lireFaitDeCreance` et le balayage de `prospera-recouvrement-service` (STORY-1300).

## Pourquoi

Le plan de journée sait être proposé, mais trois choses manquent pour qu'il soit **vrai** en production :
(1) `terrain_commerciaux.userId` n'est alimenté par personne : « Mon plan » de l'agent ne trouve pas son agent (FR-100), et la zone de l'agent ne suit pas
les affectations de `reseau` ; (2) `terrain_etat_des_tiers` n'est alimenté par personne : aucun Tiers n'est jamais en « relance d'impayé » ; (3) personne ne
lance la proposition du soir (FR-173). Cette story branche les deux faits et la tâche du soir sur ce que 1306 a posé.

## Décisions retenues par défaut (contestables)

- **D-1329-1 — Le commercial : `reseau.commercial.changed@1`, un fait = l'état absolu, le plus récent gagne.** Le fait de `reseau` (enveloppe
  `eventId`, `schemaVersion`, `occurredAt`, `organisationId` ; charge `commercialId`, `prenom`, `nom`, `email`, `telephone`, `statutEmploi`, `etat`
  `EN_POSTE|PARTI`, `partiLe`, `etatDuCompte`, `userId`, `cleOrigine`, `rang`, `affectations[{ affectationId, noeudId, role, du, au }]`) **ne porte pas de
  révision** : l'ordre est `occurredAt`. Un fait n'est appliqué que s'il est **strictement plus récent** que celui tenu (`faitLe`), en **une mise à jour
  conditionnelle** ; un fait égal ou plus ancien est ignoré (rejeu, désordre) ; deux livraisons concurrentes ne peuvent pas faire gagner la plus ancienne.
  Lecture tolérante (un champ inconnu est ignoré) mais **fermée sur le nécessaire** : organisation, `commercialId`, `occurredAt`, états connus,
  affectations lisibles ; un fait illisible est écarté avec son motif, jamais appliqué à moitié.
- **D-1329-2 — Ce que la projection écrit dans `terrain_commerciaux`** : clé `(organisationId, commercialId)` (le `commercialId` de `reseau`) ; `prenom`,
  `nom`, `statutEmploi`, `telephone`, **`userId`** (`null` si le compte n'est pas lié ou n'est plus lié : état absolu), `etat`, `affectations`, `faitLe`,
  `noeudId` (D-1329-3). Un commercial inconnu est **créé** ; `role` = `COMMERCIAL` (salarié) ou `FREELANCE` (indépendant) ; `commune` vide (`reseau` ne la
  porte pas : l'écran la lira du point de vente). Les agents du jeu de démonstration (leur `commercialId` est un identifiant du jeu) ne sont jamais touchés.
- **D-1329-3 — La zone de l'agent = l'affectation `MEMBRE` en vigueur** (`du` ≤ jour, `au` nul ou ≥ jour) ; plusieurs : la plus récente (`du` le plus
  grand), à égalité le plus petit `noeudId` (déterministe) ; une affectation `RESPONSABLE` est un rôle de superviseur, **jamais** une zone d'agent. Sans
  affectation en vigueur : le **dernier nœud connu** reste (un agent parti reste visible de son superviseur) mais l'agent n'est **plus proposable**.
  Comme une affectation commence ou finit sans qu'aucun fait ne la touche, la zone est **recalculée au jour du plan** par la tâche du soir (D-1329-8)
  sur les `affectations` conservées. Fonction pure `zoneDeLAgent(affectations, jour)`.
- **D-1329-4 — Seul un agent en poste, avec une zone en vigueur, reçoit un plan du soir** : `etat = EN_POSTE` (ou jamais renseigné : agent du jeu) **et**
  zone en vigueur au jour du plan (ou agent du jeu, qui n'a pas d'affectations). Un agent `PARTI` ou sans zone : aucun plan, **pas de plan vide**. La
  proposition **à la main** du superviseur (`POST /plans/proposer`) ne change pas (1306).
- **D-1329-5 — L'état du Tiers : `paiement.creance.changed@1`, lue, jamais recalculée.** On **copie** la lecture pure de `recouvrement` (`lireFaitDeCreance`,
  même forme, mêmes refus : version, organisation, périmètre `SOCIETE`, révision, échéance lisible, `creanceId = source:sourceId`). Seule la source
  `FACTURE` désigne un point de vente (le `tiersId` d'une facture de `ventes` **est** le `pointDeVenteId`) ; une autre source est écartée avec le motif
  `SOURCE_NON_SERVIE`. **Une créance par `creanceId`** dans `terrain_creances_lues` (collection neuve, au plan d'effacement) : la révision la plus haute
  gagne, mise à jour conditionnelle ; un fait rejoué ou plus ancien ne change rien.
- **D-1329-6 — Ce qui s'en déduit pour le Tiers : l'échéance la plus ancienne due.** `plusAncienneEcheanceLe` du Tiers = la plus petite `echeanceLe` parmi ses
  créances **dues** (`OUVERTE` et `restantCertainMineur > 0`, la règle de `recouvrement`) ; **nul** si aucune. Le plan juge ensuite « échue depuis plus de
  `seuilRelanceJours` » (D-1306-3) : une échéance future ne déclenche rien. La pose de l'échéance est une **écriture partielle** : elle ne touche que
  `plusAncienneEcheanceLe` et sa propre révision `echeanceRevision`, jamais `segment`, `reclamationOuverte`, `lancementEnCours` (que d'autres faits
  poseront ; la ligne neuve naît `ACTIF_FIDELE`, sans réclamation ni lancement, révision 0). `poserEtatDuTiers` (pose complète de 1306) **n'est donc plus
  l'écrivain de l'échéance** : il reste réservé à ces trois dimensions, et la story qui les consommera le restreindra à elles.
- **D-1329-7 — La révision de l'échéance d'un Tiers est la somme des révisions de ses créances (amendé à la livraison).** Chaque fait appliqué fait monter exactement la révision de l'échéance ; l'ordre d'arrivée n'y change rien. **Une créance qui change de Tiers n'est pas recalculée sur les deux Tiers : elle est ÉCARTÉE (motif `TIERS_CHANGE`)**, le Tiers étant l'identité de la facture.
  d'une créance : la somme croît **strictement** à chaque fait appliqué et ne bouge pas à un rejeu ; deux faits du même Tiers traités en même temps
  calculent chacun une somme, la plus haute gagne (mise à jour conditionnelle `echeanceRevision < somme`), et le dernier fait appliqué calcule après sa propre
  écriture : l'état final est celui de toutes les créances. Une créance qui **change de Tiers** met à jour les deux Tiers. Rejouer tout le topic reconstruit
  le même état.
- **D-1329-8 — La tâche du soir, dans le processus** (même motif que le balayage de `recouvrement` 1300, sans bibliothèque de planification neuve) :
  un minuteur (`PLAN_DU_SOIR_INTERVALLE_MS`, 5 min ; `0` le coupe), un passage à la fois dans le processus, une panne journalisée qui n'arrête pas le
  minuteur. Un passage examine **chaque organisation qui a des agents** et dont le module `terrain` est `ACTIVE` et **non expiré** (lecture seule à
  l'échéance : on ne propose plus, `estExpire`). Pour chacune, avec ses paramètres **courants** :
  1. `soir.active` faux : rien ; 2. l'**heure de Lomé** (UTC+0) n'a pas atteint `soir.heure` : rien (sauf le rattrapage ci-dessous) ;
  3. **jour du plan** = `dateDuJourOuvre(calendrier, aujourd'hui, 1)` : le prochain jour **ouvré** strictement après aujourd'hui ; jamais un dimanche ni un
  férié (D-1306-7) ; le soir d'un vendredi propose le samedi, celui d'un samedi le lundi ;
  4. **rattrapage** : après un arrêt du service, le plan **d'aujourd'hui** (s'il est ouvré, sans trace de passage, **avant** `plan.heureLimiteSuperviseur`) est
  proposé au premier passage ; passé l'heure limite, un plan du jour n'est plus proposé (il serait figé, D-1306-8) ;
  5. zones recalculées au jour du plan (D-1329-3), puis une proposition par agent proposable (D-1329-4), par la **même méthode** que la route (`proposerPour`)
  : règles, ordre, horaires de 1306 inchangés.
- **D-1329-9 — Idempotence : une proposition par agent et par jour, rejouable.** Le plan a un identifiant **déterministe** (hash organisation, agent, jour) et
  un index unique : un second passage, une seconde instance, ou un plan déjà proposé à la main renvoient l'existant (`dejaPropose`) et ne créent rien. La
  tâche écrit **une trace par organisation et par jour de plan** (`terrain_propositions_du_soir`, unique `(organisationId, jour)` : agents, créés, déjà là,
  version des paramètres, fin du passage) **à la fin seulement** : un passage interrompu se reprend au suivant ; une fois la trace écrite, les passages
  suivants du même soir ne refont rien (un agent arrivé après relève de la route du superviseur). Un plan **retouché ou validé** par le superviseur n'est
  jamais écrasé (il existe : il est renvoyé tel quel).
- **D-1329-10 — L'auteur est système, nommé.** `generePar`/`creePar` = `SYSTEME` (la constante de 1060) ; `origine: GENERE` ; la trace du passage porte la
  même mention ; la piste d'audit chaînée reçoit **une ligne par organisation et par jour** (nombre créés, jour du plan), pas une par agent. Rien n'est
  attribué à un utilisateur.
- **D-1329-11 — Les réglages de l'organisation : clé `soir` des paramètres versionnés** (patron de `tournee`, facultative à la proposition, complétée par
  les défauts pour une version d'avant 1329) : `{ active: true, heure: '19:00' }`. Validation fermée : `active` booléen, `heure` `HH:MM` valide.
  **Défaut 19:00** : après l'heure limite du superviseur (18:00) du jour courant, avant la nuit. Q-PO-1329-1.
- **D-1329-12 — Seules des lectures de faits.** `terrain` ne publie aucun fait neuf pour cette story ; `paiement` et `reseau` ne sont pas touchés. Les
  groupes `terrain-service.commerciaux` et `terrain-service.creances`, **depuis le début** (un groupe neuf rattrape les faits déjà publiés), topic créé
  avant l'abonnement, `metadataMaxAge` 10 s, inscrits à la santé : la mécanique de `ConsommateurDeFaits`. Un message illisible est écarté avec son motif ;
  une panne de base lève et Kafka rejoue.
- **D-1329-13 — Manifeste `terrain` amendé à la source** : `consomme` gagne `paiement.creance.changed@1` ; `reseau.commercial.changed@1` n'est plus une
  « proposition » (`reseau` le publie). Copie à l'octet dans le service, empreinte et commit mis à jour dans le même commit.
- **D-1329-14 — Hors story, nommé.** Le fait `pdv.point-de-vente.changed@1` (zone et position des points de vente : `terrain_points_de_vente` reste alimentée
  par le jeu) ; le segment, la réclamation ouverte et le lancement en cours du Tiers (faits d'autres modules) ; une notification « plan prêt » au
  superviseur ; l'écran ; la modification de `paiement` ou de `reseau`.

## Contrats (annoncés avant le code)

- **Faits lus** : `reseau.commercial.changed@1` (topic `reseau.commercial.changed`) et `paiement.creance.changed@1` (topic `paiement.creance.changed`), clé
  de partition libre, enveloppe `schemaVersion: 1`. **Aucun fait publié.**
- **Groupes** : `terrain-service.commerciaux` (`KAFKA_COMMERCIAUX_GROUP_ID`), `terrain-service.creances` (`KAFKA_CREANCES_GROUP_ID`).
- **Données** : `terrain_commerciaux` (champs neufs : `userId` déjà prévu, `etat`, `affectations`, `faitLe`) ; `terrain_etat_des_tiers` (champ neuf
  `echeanceRevision` ; la révision minimale du schéma passe à 0) ; collections neuves `terrain_creances_lues` (unique `(organisationId, creanceId)`, index
  `(organisationId, tiersId)`) et `terrain_propositions_du_soir` (unique `(organisationId, jour)`), **toutes deux au plan d'effacement C13**.
- **Paramètres** (`PUT /parametres`) : clé `soir` `{ active, heure }`.
- **Configuration** : `PLAN_DU_SOIR_INTERVALLE_MS` (défaut 300 000 ; `0` coupe), `KAFKA_COMMERCIAUX_GROUP_ID`, `KAFKA_CREANCES_GROUP_ID`.
- **Routes** : aucune neuve. `POST /plans/proposer` (1306) inchangée.
- **Manifeste** `terrain` : `consomme` + `paiement.creance.changed@1`.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1329-1** — L'heure du soir : 19:00 (heure de Lomé), réglage de l'organisation, après l'heure limite du superviseur (18:00). Défaut : cela.
- **Q-PO-1329-2** — Un agent a **une** zone : l'affectation `MEMBRE` en vigueur, la plus récente si plusieurs ; le rôle `RESPONSABLE` n'en donne pas.
  Défaut : cela.
- **Q-PO-1329-3** — Un agent parti ou sans zone en vigueur ne reçoit pas de plan du soir (pas de plan vide). Défaut : cela.
- **Q-PO-1329-4** — Seules les créances de **facture** orientent la relance d'impayé d'un point de vente ; une créance d'une autre source est écartée.
  Défaut : cela.
- **Q-PO-1329-5** — Rattrapage : au premier passage après un arrêt, le plan du jour est proposé s'il est ouvré et avant 18:00 ; sinon rien (un plan du
  jour figé ne se propose plus). Défaut : cela.

## Critères d'acceptation

- **AC-1 (le commercial, l'état absolu)** : un fait neuf crée l'agent avec son `userId` et sa zone ; un fait plus récent le remplace ; un fait égal ou plus
  ancien est ignoré ; un compte délié rend `userId` nul ; l'agent reconnu par son compte lit **son** plan.
- **AC-2 (la zone)** : l'affectation `MEMBRE` en vigueur donne la zone ; la plus récente gagne ; `RESPONSABLE` n'en donne pas ; une affectation qui commence
  demain ne compte pas aujourd'hui ; sans affectation en vigueur le dernier nœud reste.
- **AC-3 (la créance)** : un fait de facture est projeté ; un fait de révision plus basse ou égale est ignoré ; une source inconnue, un périmètre autre que la
  société, une échéance illisible sont écartés avec leur motif.
- **AC-4 (l'état du Tiers)** : la plus ancienne échéance **due** du Tiers ; payée ou clôturée, elle sort ; sans créance due : nul ; deux créances : la plus Une créance dont le Tiers change est écartée (`TIERS_CHANGE`), pas recalculée sur les deux Tiers.
  ancienne ; la ligne du Tiers ne perd ni son segment, ni sa réclamation, ni son lancement ; un fait rejoué ou désordonné ne régresse pas ; une créance qui
  change de Tiers met les deux à jour.
- **AC-5 (le motif)** : une créance échue depuis 8 jours (seuil 7), lue de Kafka, fait passer le Tiers en `RELANCE_IMPAYE` dans le plan du soir ; depuis
  7 jours : non.
- **AC-6 (la tâche du soir)** : à l'heure, le plan du **prochain jour ouvré** est proposé pour chaque agent proposable ; avant l'heure, rien ; le soir
  d'un samedi : le lundi ; la veille d'un férié : le jour ouvré suivant ; jamais un jour non ouvré.
- **AC-7 (idempotence)** : deux passages, ou deux instances, un seul plan par agent et par jour ; un plan déjà retouché ou validé est renvoyé tel quel ;
  un passage interrompu se reprend ; la trace n'est écrite qu'à la fin.
- **AC-8 (agents exclus)** : un agent parti, sans zone en vigueur, n'a pas de plan du soir ; un module `terrain` suspendu, révoqué ou expiré : rien.
- **AC-9 (l'auteur)** : le plan du soir porte l'auteur `SYSTEME` et l'origine `GENERE` ; la piste d'audit a une ligne par organisation et par jour.
- **AC-10 (réglage)** : la clé `soir` est validée (fermée, complète, `HH:MM`) ; une version d'avant 1329 se lit complétée ; `active: false` coupe la tâche.
- **AC-11 (preuves)** : `tsc`, lint, build, unitaires, e2e sans pile, intégration sur `mongod` local (index uniques, courses de la projection, un seul plan
  par agent et par jour sous deux passages simultanés), **mutations rouges** sur chaque règle neuve ; invariants Kafka avec une doublure locale du binding.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures, projections et tâche sur dépôts en mémoire), e2e (câblage), intégration sur un vrai MongoDB 7 en jeu de répliques
lancé localement, mutations. **À prouver sur le poste 1** : `docker compose up` (câblage Nest des deux consommateurs et de la tâche), vrai broker Kafka avec
les deux topics (création avant abonnement, rattrapage depuis le début), la tâche sur plusieurs instances, un aller-retour réel avec `reseau` et `paiement`.

## Livraison (poste 2)

- **PR de code** : `MoneyVibesGroup/prospera-terrain-service` #9, branche `MNV-1329` (base `MNV-1309`, tête e052d61), non fusionnée. Ordre : #5 → #6 → #7 → #8 → #9. Manifeste `terrain` recopié (stories #1850, commit `cf2d194`).
- **Prouvé sans pile** : eslint, `tsc`, build propres ; unitaires 674/674 (doublure locale du binding Kafka) ; e2e 53/53 ; `test:int` sur MongoDB 7 local en jeu de répliques 9 suites / 66 tests ; mutations : 79 unitaires tués (1 équivalent), 11 sur le dépôt Mongo tués ; garde de câblage Nest verte.
- **Écarts** : (1) `EtatDesModulesModule` importé dans `TerrainModule` (trouvé par la garde de câblage) ; (2) créance changeant de Tiers = ÉCARTÉE `TIERS_CHANGE` (D-1329-7, AC-4 amendés) ; (3) `EtatDuTiersLu.revision` accepte 0 et porte `echeanceRevision` ; (4) `parametres.soir` optionnel à la proposition, complété par défaut pour les versions anciennes.
- **Reste au poste 1** : `docker compose up` ; vrai broker Kafka avec `reseau.commercial.changed` et `paiement.creance.changed` (création avant abonnement, rattrapage) ; tâche du soir sur plusieurs instances ; aller-retour réel avec `reseau` et `paiement` ; `openapi.json` à régénérer si besoin. Le consommateur `pdv.point-de-vente.changed@1` et les faits segment, réclamation et lancement restent hors story.

