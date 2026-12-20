# STORY-1308 : la commande et l'encaissement d'espèces en visite, la remise de caisse et son écart

Status: code (poste 2) — fiche écrite le 2026-12-20 **avant le code** ; code livré, PR terrain #7 non fusionnée.

**Épic :** EPIC-233 (le terrain). **Exigences :** FR-104 (encaisser en visite : le lien de la visite, la déclaration, le déclarant ne confirme pas),
FR-105 (remise d'espèces et écart de caisse réels), la part « commande depuis la visite » de FR-103 que 1307 a laissée (le lien, la vérification à la
clôture) ; de FR-106 (carte de l'équipe) **ce qui est backend** (D-1308-11) ; le reste de FR-106 est de l'écran (Google Maps) ou d'autres stories (nommé
ci-dessous). **Dépôt :** `prospera-terrain-service`, module `terrain`. **Dépend de :** STORY-1307 (PR terrain #6, branche `MNV-1307`, **non fusionnée** :
cette story s'empile dessus ; elle-même sur `MNV-1306`, PR #5). **Troisième de la chaîne terrain 1306 → 1309** (poste 2) : 1309 la vue du superviseur.
**Pas d'écran.**

**Sources :** PRD distributeur FR-103 à FR-106 ; épic EPIC-233 (« Fini quand » : « un encaissement dont la clé existe renvoie l'existant ; le déclarant
d'un encaissement ne le confirme pas ; un rapprochement de remise valide les encaissements chez `paiement` sans changer l'écart ; écart de caisse réel
entre déclaré et remis ») ; spine AD-13 (l'appareil propose, le serveur juge), AD-4 (idempotence), AD-15, AD-23 (portée, droits) ; contrats existants :
`ventes` (`POST/GET /commande/commandes`, canal `TERRAIN` + `visiteId`, STORY-1062 ; `CREDIT_BLOQUE` et plafond jugés à la saisie), `paiement`
(`POST /creances/{id}/encaissements` déclaration idempotente par `cleDeclaration` ; `…/validation` avec une `remise` rapprochée, séparation des pouvoirs AD-11).

## Ce qui existe déjà, et que cette story n'écrit donc pas

- **La commande depuis la visite** existe chez `commande` : `POST /api/v1/commande/commandes`, canal `TERRAIN`, `visiteId`, identifiant né sur le
  téléphone (un renvoi ne crée pas de seconde commande), `TRANSMISE`, **`CREDIT_BLOQUE` et plafond jugés par le serveur** (STORY-1062, juge du crédit).
- **La déclaration d'espèces** existe chez `paiement` : `POST /api/v1/creances/{id}/encaissements` (`moyen: ESPECES`, `cleDeclaration` fournie par le téléphone,
  `DECLARE`, le même renvoi rend le même encaissement), et sa **validation par une remise rapprochée** (`…/validation` avec `remise`, séparation des pouvoirs).
- Aucune de ces deux routes ne connaît la **visite** côté `paiement`, et `commande` ne publie pas la commande `TRANSMISE`. Ce qui manque est **terrain** :
  le **lien** (quelle commande, quel encaissement, dans quelle visite), la **remise** de caisse et l'**écart**.

## Pourquoi

La règle de l'épic : chaque service reçoit ses éléments par sa propre route ; `terrain` ne reçoit que visites, remises et positions. Mais `terrain` doit
pouvoir dire « cette visite a produit cette commande, ces espèces » (pour exiger l'objet lié à la clôture, FR-102, et pour que l'écart de caisse se calcule
**sur les encaissements déclarés de la tournée**, jamais sur 55 % du chiffre d'affaires). Cette story pose ce lien **vérifié auprès du propriétaire**
(le serveur est seul juge), la remise d'espèces de l'agent, son écart « réel » et son rapprochement.

## Décisions retenues par défaut (contestables)

- **D-1308-1 — Aucune touche à `ventes` ni à `paiement`.** `terrain` n'ajoute que des **liens** et la **remise**. Pas de copie de la commande ni de
  l'encaissement : un lien garde le strict nécessaire pour calculer (montants, moyen, état au rattachement) et se **relit** chez le propriétaire quand il le
  faut. Le lien est vérifié **par lecture chez le propriétaire** avec le jeton de l'agent (patron de `GET /moi/droits`, STORY-1053 : `fetch`, délai, panne =
  on ferme). Adresses : `VENTES_SERVICE_URL`, `PAIEMENT_SERVICE_URL`, `SERVICES_DELAI_MS` (2 s). Adresse absente ou panne : `503 SERVICE_INDISPONIBLE`
  (jamais un lien posé sur la parole de l'appareil).
- **D-1308-2 — Rattacher une commande.** `POST /api/v1/terrain/visites/{visiteId}/commandes` `{ commandeId }`, droit `terrain:visite:realiser`, l'agent
  propriétaire de la visite seul (`403 HORS_PORTEE`). La visite doit être `EN_COURS` (le téléphone envoie « Y aller », puis commande, puis clôture, dans cet
  ordre : AD-13). Le serveur lit la commande chez `commande` et exige : elle existe (`409 COMMANDE_INCONNUE`, **réessayable** : la file de l'appareil la
  renvoie après la commande), canal `TERRAIN`, **`visiteId` = cette visite** (`409 COMMANDE_D_UNE_AUTRE_VISITE`), **même point de vente** que la visite
  (`409 COMMANDE_D_UN_AUTRE_POINT_DE_VENTE`). Le plafond et `CREDIT_BLOQUE` sont jugés **par `commande`** à la saisie (FR-103) : `terrain` ne les rejuge pas.
  Rejeu : `200`, le lien existant (`dejaRattachee: true`), rien d'écrit ; une même commande ne se rattache qu'à **une** visite (`409
  COMMANDE_DEJA_RATTACHEE`, `details.visiteId`).
- **D-1308-3 — Rattacher un encaissement.** `POST …/visites/{visiteId}/encaissements` `{ creanceId, encaissementId }`. Le serveur lit l'historique de la
  créance chez `paiement` et exige : l'encaissement y figure (`409 ENCAISSEMENT_INCONNU`, réessayable), il est **déclaré par l'agent appelant**
  (`declarePar` = son compte : un autre agent ne rattache pas les espèces d'un collègue, `409 ENCAISSEMENT_D_UN_AUTRE_AGENT`), la visite est `EN_COURS`.
  Le lien garde : `encaissementId`, `creanceId`, `moyen`, `montantMineur`, `devise`, `recuLe`, `etat` (`DECLARE` | `CONFIRME`), l'agent, le jour de la
  visite. **Un encaissement dont la clé existe renvoie l'existant** (`200`, `dejaRattache: true`, clé `(organisation, encaissementId)`) ; un autre rattachement à
  **une autre visite** : `409 ENCAISSEMENT_DEJA_RATTACHE`. Le montant supérieur au reste dû, l'imputation (créance échue la plus ancienne), la **créance
  inexistante** (avance avant facture, crédit du tiers FR-172) sont du ressort de `paiement` (EPIC-231) : **hors de cette story**, nommé en « reste ».
  Moyens : tous les déclarés se rattachent ; **seules les `ESPECES` comptent dans la remise** (FR-105).
- **D-1308-4 — « Exiger les objets liés » à la clôture (FR-102).** Posée dans `VisitesDeTerrain.cloturer`, **avant `transiterVisite`** : le résultat
  `COMMANDE` exige ≥ 1 commande rattachée (`400 COMMANDE_LIEE_REQUISE`), `ENCAISSEMENT` ≥ 1 encaissement rattaché (`400 ENCAISSEMENT_LIE_REQUIS`). Les deux
  codes de résultat sont les deux **résultats du système** ; leurs libellés et les autres résultats restent de la donnée. Le résultat `PROMESSE` n'exige
  rien ici (la promesse est à `recouvrement`, 1303). Rien n'est écrit sur un refus ; le second envoi d'une clôture déjà faite ne revérifie rien (D-1307-5).
  **Le résultat « commande » n'est pas proposé si `commande` n'est pas installé** (FR-103) : c'est la liste des résultats proposés à l'écran ; hors de cette
  story (l'état d'installation d'un autre module n'est pas lu ici), nommé en « reste ».
- **D-1308-5 — La remise d'espèces.** `POST /api/v1/terrain/remises`, droit `terrain:remise:declarer` (déjà au manifeste), l'agent seul pour lui-même :
  `{ remiseId (uuid né sur le téléphone), jour (AAAA-MM-JJ, le jour de la tournée), montantRemisMineur (entier > 0), devise, dateRemise, destinataire (1–160),
  bordereauReference? (1–120), bordereauDocumentId? (la pièce jointe est dans `document`), commentaire? }`. **Idempotence par `remiseId`** : même contenu =
  `200`, la remise existante ; autre contenu sous le même `remiseId` = `409 CLE_REUTILISEE_AVEC_AUTRE_CHARGE`. Plusieurs remises le même jour sont permises
  (versements partiels) : le remis du jour est leur somme. Un jour **futur** : `400 JOUR_INVALIDE`. L'agent n'envoie **jamais** l'écart ni les espèces attendues :
  ils sont calculés par le serveur.
- **D-1308-6 — L'écart est calculé, jamais saisi, jamais gelé.** Pour (agent, jour, devise) : `especesDeclareesMineur` = somme des encaissements
  `ESPECES` rattachés aux visites de cet agent ce jour-là (`DECLARE` et `CONFIRME` comptent : **la validation ne change pas l'écart**) ; `montantRemisMineur` =
  somme des remises ; `ecartMineur = remis − déclarées`. Sans remise saisie : `ecartMineur: null`, `statut: REMISE_NON_SAISIE` (**jamais 0**) ; rien à remettre
  et rien remis : `RIEN_A_REMETTRE` ; sinon `ECART_NUL`, `MANQUANT` (négatif, sévérité critique au consommateur de l'alerte), `EXCEDENT`. Route de lecture :
  `GET /terrain/caisse?jour=&commercialId=` (l'agent lit la sienne, le superviseur celles de sa portée, `terrain:equipe:consulter` ou `terrain:remise:valider`) :
  par devise, les espèces attendues, les remises, l'écart, et les lignes d'encaissement. L'alerte `ECART_DE_CAISSE` et « non remis après 1 jour (5 jours : au
  comptable) » (FR-105) sont des **consommateurs du fait de remise** et de la tâche du soir, avec `notification` : hors de cette story, nommé en « reste ».
- **D-1308-7 — Le rapprochement valide chez `paiement`, sans changer l'écart.** `POST /terrain/remises/{remiseId}/rapprochement`, droit
  `terrain:remise:valider`, **dans la portée de lecture** de l'appelant (« une remise est visible du comptable et du superviseur de la zone »). Le serveur
  valide chez `paiement`, **avec le jeton du rapprocheur** (`POST /creances/{id}/encaissements/{id}/validation`, `remise: { reference, montantRemisMineur,
  devise, rapprocheeLe }`), les encaissements `ESPECES` encore `DECLARE` de l'agent ce jour-là, **du plus ancien au plus récent tant que leur cumul est couvert
  par le remis** : ce qui n'est pas couvert reste déclaré (le manquant reste visible). **Le déclarant ne confirme pas** : si le rapprocheur est le déclarant,
  `paiement` refuse (`SEPARATION_POUVOIRS_VIOLEE`) et la remise reste `DECLAREE` (`409 SEPARATION_DES_POUVOIRS`) ; le serveur de `terrain` refuse d'avance qu'un
  agent rapproche sa propre remise (même compte). Une validation déjà faite (`ENCAISSEMENT_DEJA_VALIDE`) compte comme faite (rejeu). La remise passe
  `RAPPROCHEE` (mise à jour conditionnelle à `DECLAREE`, auteur, heure, liste des encaissements validés) ; rejeu : `200`, `dejaRapprochee: true`. Si `paiement`
  ne répond pas : `503 SERVICE_INDISPONIBLE`, la remise reste `DECLAREE` (le rejeu reprend là où il en était).
- **D-1308-8 — Droits et portée, par le serveur.** Aucun droit neuf (tous au manifeste : `terrain:visite:realiser`, `terrain:remise:declarer`,
  `terrain:remise:valider`, `terrain:equipe:consulter`). L'agent est reconnu comme en 1306/1307 (`userId` ou `commercialId`). Le superviseur voit les remises et
  la caisse des agents de sa **portée de lecture** (`reseau.portee.changed@1`), rien d'autre (`403 HORS_PORTEE`, liste vide hors portée : pas de repli « tout le
  réseau »). L'auteur de chaque acte est gardé (`declarePar`, `rapprochePar`).
- **D-1308-9 — Le fait `terrain.remise.declaree@1`** (déjà au manifeste) : **état complet** de la remise, publié (outbox `terrain_evenements_sortants`, **même
  transaction** que l'écriture) à la déclaration **et** au rapprochement : `remiseId`, `commercialId`, `jour`, `montantRemisMineur`, `devise`, `destinataire`,
  `statut`, `especesDeclareesMineur` et `ecartMineur`/`ecartStatut` **au moment du fait** (la source reste le calcul), `rapprocheeLe`, `rapprochePar`,
  `encaissementIdsValides`, `versionDuFait`, plus l'enveloppe. Ni bordereau ni coordonnées. Relais Kafka : poste 1 (comme 1307, D-1307-9).
- **D-1308-10 — Données.** `terrain_liens_de_visite` (neuve, type `COMMANDE` | `ENCAISSEMENT`, index unique `(organisationId, type, objetId)` : c'est
  l'arbitre de « une clé = un lien », courses comprises) et `terrain_remises` (neuve, index unique `(organisationId, remiseId)`) : toutes deux **au plan
  d'effacement C13** ; paramètres : aucun neuf.
- **D-1308-11 — FR-106, ce qui est backend.** La carte de l'équipe est Google Maps (écran, Dev B) ; son **lecteur de données** est ici : `GET /terrain/equipe/carte`
  (`terrain:equipe:consulter`, portée de lecture, **liste vide quand le périmètre est vide**) rend, par agent visible, la **dernière position reçue** (`terrain_positions`,
  jamais plus ancienne que la conservation), son heure, sa fraîcheur (`TEMPS_REEL` < 5 min, `RECENTE`, `ANCIENNE` au-delà de 30 min : jamais « en tournée » sur une
  position ancienne ; seuils en paramètres de `visite` : `positionAncienneMinutes` 30, `tempsReelMinutes` 5), la visite en cours, et la progression du jour (faites / total).
  Le relevé continu des positions (une route `POST /terrain/positions`, seulement pendant une tournée ouverte) est la source ; **le statut `PAUSE` / `BUREAU`, les tiers
  « prioritaires », « Top CA / couverture / score » et le coaching** dépendent de `credit`, `recouvrement`, de la performance (FR-125) : **hors de cette story**.
  *(Défaut : lecture des positions de démarrage et de clôture de 1307 + relevé continu `TOURNEE` ; voir « reste » si le temps manque.)*

## Contrats (annoncés avant le code)

`prospera-terrain-service`, `/api/v1/terrain/…` (garde `TERRAIN_NOT_ENTITLED`) :

- `POST /visites/{visiteId}/commandes` `{ commandeId }` → `201` (`200` `dejaRattachee`) `{ lien, dejaRattachee }` ; refus `403 HORS_PORTEE | DROIT_INSUFFISANT`,
  `404 VISITE_INTROUVABLE`, `409 VISITE_NON_EN_COURS | COMMANDE_INCONNUE | COMMANDE_D_UNE_AUTRE_VISITE | COMMANDE_D_UN_AUTRE_POINT_DE_VENTE |
  COMMANDE_DEJA_RATTACHEE`, `503 SERVICE_INDISPONIBLE`.
- `POST /visites/{visiteId}/encaissements` `{ creanceId, encaissementId }` → idem ; `409 ENCAISSEMENT_INCONNU | ENCAISSEMENT_D_UN_AUTRE_AGENT |
  ENCAISSEMENT_DEJA_RATTACHE`.
- `POST /visites/{visiteId}/cloturer` (1307) : **nouveaux refus** `400 COMMANDE_LIEE_REQUISE | ENCAISSEMENT_LIE_REQUIS`.
- `POST /remises` (D-1308-5) → `201` (`200` rejeu) `{ remise, caisse }` ; `400 DEMANDE_INVALIDE | JOUR_INVALIDE`, `409 CLE_REUTILISEE_AVEC_AUTRE_CHARGE`.
- `GET /caisse?jour=&commercialId=` → `{ jour, commercialId, lignes: [{ devise, especesDeclareesMineur, montantRemisMineur, ecartMineur, statut }], encaissements, remises }`.
- `GET /remises?jour=&commercialId=` → les remises visibles, avec leur écart du jour.
- `POST /remises/{remiseId}/rapprochement` `{ reference? }` → `201` (`200` `dejaRapprochee`) ; `403 HORS_PORTEE`, `404 REMISE_INTROUVABLE`, `409
  SEPARATION_DES_POUVOIRS | REMISE_NE_COUVRE_PAS`, `503 SERVICE_INDISPONIBLE`.
- `GET /equipe/carte?date=` (D-1308-11).
- Fait publié (outbox, relais au poste 1) : `terrain.remise.declaree@1`, clé `(organisationId, remiseId)` (D-1308-9).
- Appels sortants (lecture, jeton de l'appelant) : `GET {ventes}/api/v1/commande/commandes/{id}`, `GET {paiement}/api/v1/creances/{id}/encaissements`, `POST
  {paiement}/api/v1/creances/{id}/encaissements/{id}/validation`. **Droits à confirmer au poste 1** : l'agent doit pouvoir lire l'historique de sa créance
  (`paiement:demande:emettre`) et le rapprocheur valider (`paiement:encaissement:valider`) ; sinon passer à un jeton de service.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1308-1** — Le lien commande/encaissement est vérifié **chez le propriétaire** à l'envoi (lecture avec le jeton de l'agent), pas par un fait que `commande`
  ou `paiement` publierait (ils n'ont pas de fait « transmise » ni d'encaissement lié à une visite) ; aucune touche à ces deux services. Défaut : cela.
- **Q-PO-1308-2** — Plusieurs remises le même jour sont permises ; l'écart du jour est celui de leur somme. Défaut : cela.
- **Q-PO-1308-3** — Le rapprochement ne valide que ce que le remis **couvre** (du plus ancien au plus récent) ; le manquant reste déclaré, visible. Défaut : cela.
- **Q-PO-1308-4** — Un agent ne rapproche pas sa propre remise ; `paiement` refuse de toute façon son propre déclarant. Défaut : cela.
- **Q-PO-1308-5** — L'alerte `ECART_DE_CAISSE`, « non remis » (J+1, J+5 comptable) et le reçu au Tiers (FR-104) sont des consommateurs / tâches de `notification`, hors story. Défaut : cela.
- **Q-PO-1308-6** — La carte de l'équipe : ici les données (D-1308-11) ; l'écran Google Maps, `PAUSE`/`BUREAU`, prioritaires, tops : plus tard. Défaut : cela.

## Critères d'acceptation

- **AC-1 (rattacher une commande)** : vérifiée chez `commande` ; visite `EN_COURS` de l'agent seule ; autre visite, autre point de vente, inconnue, déjà prise : refusées ;
  rejeu = l'existant ; panne ou adresse absente : `503`, rien écrit.
- **AC-2 (rattacher un encaissement)** : vérifié chez `paiement` ; déclaré par l'agent ; une clé = un lien (rejeu = l'existant, course comprise) ; autre agent, autre visite : refusés.
- **AC-3 (clôture)** : `COMMANDE` sans commande liée : `COMMANDE_LIEE_REQUISE` ; `ENCAISSEMENT` sans encaissement lié : `ENCAISSEMENT_LIE_REQUIS` ; rien d'écrit ni de publié au refus ; avec lien, la clôture passe ;
  le renvoi d'une clôture faite ne revérifie rien.
- **AC-4 (remise)** : déclarée par l'agent seul, idempotente par `remiseId` (autre contenu : refusé) ; ni écart ni attendu envoyés par l'appareil (refusés) ; jour futur refusé ; fait publié dans la même transaction.
- **AC-5 (écart réel)** : sans remise : `REMISE_NON_SAISIE`, écart `null` (pas 0) ; attendu = somme des `ESPECES` rattachées de la tournée (autres moyens ignorés) ; remis − attendu ; manquant/excédent/nul ; plusieurs remises : somme.
- **AC-6 (rapprochement)** : valide chez `paiement` avec le jeton du rapprocheur ce que le remis couvre ; **l'écart est le même avant et après** ; le déclarant est refusé ; rejeu `dejaRapprochee` ; panne : la remise reste `DECLAREE`.
- **AC-7 (portée)** : le superviseur ne voit que sa portée ; hors portée : `403` ou liste vide ; périmètre vide : liste vide.
- **AC-8 (carte)** : dernière position par agent visible, fraîcheur, jamais « en tournée » sur position ancienne ; position purgée non lisible.
- **AC-9 (effacement)** : les deux collections neuves au plan C13 (l'invariant du plan reste vert).
- **AC-10 (preuves)** : `tsc`, lint, build, unitaires, e2e sans pile, intégration sur `mongod` local (index uniques, courses, transaction remise + outbox), **mutations rouges** sur chaque règle neuve.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures, services sur dépôt en mémoire et lecteurs doublés), e2e des routes (vraie chaîne de gardes, lecteurs doublés), intégration sur un
vrai MongoDB 7 en jeu de répliques lancé localement, mutations. **À prouver sur le poste 1** : `docker compose up` (câblage Nest, adresses des services), un **aller-retour réel**
avec `ventes` (commande du canal `TERRAIN`) et `paiement` (déclaration puis validation par remise), droits de lecture des agents, relais Kafka de l'outbox (`terrain.remise.declaree@1`).

## Livraison (poste 2)

PR `prospera-terrain-service` **#7** (`MNV-1308`, base `MNV-1307` = #6, elle-même sur #5 ; non fusionnée), tête f5db90b. Aucune touche à `ventes` ni `paiement`.

**Amendement de D-1308-11** : les seuils de fraîcheur (30 min, 5 min) sont des **constantes** de `caisse/regles.ts`, pas des paramètres ; le relevé continu `POST /terrain/positions`
n'est **pas** codé : la carte lit les positions de DÉMARRAGE et de CLÔTURE. Les questions Q-PO-1308-x ont reçu leur défaut.

**Prouvé** : tsc, build, eslint `--max-warnings 0`, prettier ; unitaires 503/503 ; e2e 48/48 ; intégration 46/46 sur MongoDB 7.0 local en jeu de répliques (sans Docker) ;
mutations 35/38 sur les règles (24 et 26 équivalentes : double défense par l'empreinte et `acces.propre` ; 33 : motif mal formé, cas réel couvert) et 4/4 sur le dépôt Mongo.

**Reste au poste 1** : `docker compose up` ; relais Kafka de l'outbox (`terrain.remise.declaree@1`) ; aller-retour réel avec `ventes` (commande `TERRAIN`) et `paiement`
(droit `paiement:demande:emettre` pour l'agent qui lit l'historique de créance, `paiement:encaissement:valider` pour le rapprocheur, sinon jeton de service) ;
variables `VENTES_SERVICE_URL`, `PAIEMENT_SERVICE_URL`, `SERVICES_DELAI_MS`. **Non fait (nommé)** : alerte `ECART_DE_CAISSE`, relances « non remis » J+1/J+5, reçu au tiers,
avance avant facture (FR-172), résultat « commande » masqué sans `commande`, relevé continu des positions, `PAUSE`/`BUREAU`, prioritaires, tops, écran Google Maps.

**Pour STORY-1309** (base `MNV-1308`) : visites = `terrain_visites` + `chargeDeLaVisite` ; liens commande/encaissement = `DepotDeCaisse.liensDeLaVisite` / `liensDeLaTournee`
(`terrain_liens_de_visite`) ; remises = `RemisesDeCaisse.caisse` / `lister` (`terrain_remises`) ; écart = `ecartsDeLaTournee` (calculé, jamais stocké) ; positions =
`DepotDeCaisse.dernieresPositions` ; portée = `PlansDeJournee.accesDe`.
