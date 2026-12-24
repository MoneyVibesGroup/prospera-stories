# STORY-1330 : la conquête : les zones non couvertes, le recensement et le carnet de prospects

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code**.

**Épic :** EPIC-238 (la conquête, les territoires, les objectifs et les quotas). **Exigences :** FR-76 (zones non couvertes et recensement), FR-77 (carnet de
prospects). **Dépôt :** `prospera-terrain-service`, module `conquete-objectifs` (le squelette de STORY-1042 existe : garde, `/module`, `/piste`). **Dépend de :**
STORY-1329 (PR terrain #9, branche `MNV-1329`, **non fusionnée**, sur #8, #7, #6, #5). **Backend seul, sans Docker, sans rien changer dans `paiement`** (consigne
de l'utilisateur du 24/12). **Découpe d'EPIC-238 sur le poste 2 :** 1330 = FR-76/77 (ici) ; 1331 = entonnoir, goulot, garde-fous (FR-78/79) ; 1332 = ouverture à
la première commande livrée, survie, valeur nette (FR-80→82) ; 1333 = passation « Transférer » (FR-83) ; 1334 = objectifs et projection (FR-84/85) ; 1335 = mix,
marge, distribution numérique (FR-86). Le modèle posé ici leur laisse la place : étapes de l'entonnoir, rattachement à une zone, auteur, dates, révision.

**Sources :** PRD distributeur FR-76, FR-77 (et FR-78/79 pour ne pas leur fermer la porte), annexe A.5 (manifeste M13), annexe B.2 ; fiche 1307 (D-1307-6 : positions
90 jours, A-2) ; fiche 1302 (D-1302-6 : numéro normalisé, masqué à l'affichage) ; fiche 1329 (patron des faits lus) ; spine distributeur AD-6, AD-12, AD-15, AD-21.

## Pourquoi

La démo gardait deux listes locales (recensés, prospects), un `window.prompt` pour recenser et un score saisi à la main. Rien n'était serveur. Cette story pose, **côté serveur
et sans écran**, ce qu'un chargé de prospection fait : voir les zones où personne ne passe, y recenser des commerces sans en créer deux fois, et tenir un carnet dont
chaque étape franchie porte son auteur, sa date et sa note.

## Décisions retenues par défaut (contestables)

- **D-1330-1 — Le module lit des faits, jamais le code ni les collections d'un voisin.** Le module n'importe rien de `terrain` (garde `modules-isoles`) ; ce qu'il
  lui faut, il le projette dans **ses** collections (`conquete-objectifs_*`) par un consommateur unique, groupe `terrain-service.conquete`
  (`KAFKA_CONQUETE_GROUP_ID`), trois topics, **depuis le début**, topic créé avant l'abonnement (mécanique de `ConsommateurDeFaits`) :
  `reseau.noeud.created` (zones : `noeudId`, `code`, `nom`, `nature`, `statut`, `parentId`) ; `pdv.point-de-vente.changed` (**contenu attendu, celui de 1327/1329 :**
  `{schemaVersion:1, organisationId, pointDeVenteId, noeudId|null, revision}` ; la plus haute révision gagne) ; `reseau.commercial.changed` (affectations et état, le plus
  récent gagne, comme D-1329-1). Seules les zones (`nature = ZONE`) sont retenues. Un fait illisible est écarté avec son motif ; une panne de base lève et Kafka rejoue.
  **Hors story :** `reseau.noeud.closed` / `.moved` ne sont pas au manifeste : une zone fermée ou déplacée n'est pas suivie (le statut lu est celui de la création).
- **D-1330-2 — Les zones sont celles de `reseau`, le module n'en crée jamais.** Aucune route ne crée ni ne supprime une zone ; une route qui vise un `noeudId` inconnu
  refuse `422 ZONE_INCONNUE` (fermé). Il ne tient, par zone, que **sa** décision : `conquete-objectifs_zones_statuts`.
- **D-1330-3 — Une zone « non couverte » (définition).** Une zone ouverte est **couverte** quand elle a **au moins un commercial `EN_POSTE` dont une affectation `MEMBRE`
  est en vigueur** (`du` ≤ jour ≤ `au`, jour civil de Lomé) **sur ce nœud même** ; sinon elle est **non couverte**. Elle est **blanche** quand, de plus, aucun point de vente
  connu ni aucun prospect recensé ne s'y rattache. La couverture se **calcule à la lecture** (une affectation commence ou finit sans qu'aucun fait ne la touche). Une
  affectation sur un nœud parent ne couvre pas ses sous-zones (v1). Les visites réalisées ne comptent pas encore : `terrain.visite.changed@1` n'est publié que quand le relais
  de l'outbox existera (poste 1) ; la couverture par visites récentes s'y ajoutera alors, en mineure. Q-PO-1330-1.
- **D-1330-4 — Le statut d'une zone est une décision humaine, avec motif.** `A_RECENSER` (défaut, aucune décision) → `RECENSEMENT` → `CONQUETE` ; `ABANDONNEE` depuis
  n'importe lequel ; `ABANDONNEE → RECENSEMENT` (reprise). Tout autre passage : `409 TRANSITION_INTERDITE`. Motif de 5 à 300 caractères obligatoire, auteur et date gardés,
  `commercesEstimes` facultatif (entier ≥ 0, base du « recensés / estimés » de FR-78). Mise à jour **conditionnelle** sur le statut de départ, clé d'idempotence. Droit
  `conquete-objectifs:zone-blanche:recenser`, **portée d'écriture** sur la zone.
- **D-1330-5 — Le recensement crée un prospect `RECENSE`, au plus une fois.** `POST /recensements` (en-tête `Idempotency-Key` obligatoire, 8 à 100 caractères) : nom,
  type de commerce, téléphone (facultatif), adresse, zone, position (latitude, longitude, `source` `POINTE|TELEPHONE`). Identifiant du prospect **déterministe** (hash
  organisation, clé) + index unique : un rejeu renvoie le même prospect (`200`, `dejaFait`), jamais un second. Refusé dans une zone `ABANDONNEE` (`422 ZONE_ABANDONNEE`).
  La création manuelle (`POST /prospects`, droit `prospect:gerer`, sans position exigée) suit les mêmes règles, `origine: MANUEL` ; `STUDIO_SOCIAL` est réservé à FR-92.
  Un prospect porte : `etape`, `etapeDepuis`, `zone`, `propriétaire` (celui qui l'a créé), `origine`, `proformaId` (nul : la proforma de FR-54 est créée par `commande`, hors
  story), `prochaineAction {libelle, le}`, `score` (**toujours « non défini »** : le score est une règle de `dashboard` déposée dans `pdv`, FR-77), `revision`.
- **D-1330-6 — Le dédoublonnage (décision de la fiche).** Au recensement ou à la création, le serveur compare au **carnet** (prospects non retirés de l'organisation) :
  (a) **même téléphone normalisé** : refus **dur** `409 DOUBLON_TELEPHONE` (clé primaire du dédoublonnage, PRD `pdv` FR-V06), sans dérogation ; (b) **nom proche et lieu
  proche** : `409 DOUBLON_PROBABLE` avec les candidats (`prospectId`, nom, étape, motifs) ; le client rejoue avec `confirmerDoublon: true` et il est créé, la dérogation
  consignée dans l'historique. **Nom proche** : après normalisation (minuscules, sans accents, sans ponctuation, sans mots creux « chez », « boutique », « ets »…), noms
  égaux, ou l'un contient l'autre (≥ 4 lettres), ou distance d'édition ≤ 1 + longueur/6. **Lieu proche** : même zone et (position à moins de `proximiteMetres` — **30 m** par
  défaut — d'une position encore conservée, **ou** même adresse normalisée non vide). Les prospects `PERDU` comptent (un commerce perdu ne se recense pas deux fois sans le
  savoir). **Limite nommée :** `pdv` n'est pas lu ici (son fait ne porte ni nom, ni téléphone, ni position) ; le dédoublonnage contre les points de vente existants reste celui de
  `pdv` à la réception du fait de prospect. Q-PO-1330-2, Q-PO-1330-3.
- **D-1330-7 — Positions : même règle que 1307, 90 jours.** Les coordonnées vont dans `conquete-objectifs_positions` (`expireLe` = réception + `conservationPositionsJours`,
  **90** par défaut, index TTL), **jamais dans le dossier du prospect**, qui ne garde que la zone et l'adresse en clair. Le contrôle de proximité ne voit donc que les
  positions encore conservées. Aucune route ne lit une position. Le fait publié à `pdv` porte la position (c'est `pdv` qui possède le lieu du commerce, avec sa propre règle).
  Avis juridique **A-2** toujours en attente : le délai est un paramètre, pas une constante. Q-PO-1330-4.
- **D-1330-8 — Le téléphone d'un prospect : normalisé, jamais rendu en clair.** Même règle que 1302 : `+<indicatif><numéro>` (8 à 15 chiffres) ; un numéro local de 8 chiffres
  prend l'`indicatifParDefaut` (`+228`) ; sinon `422 TELEPHONE_INVALIDE`. Toutes les lectures rendent `telephoneMasque` (`+228 ••• ••56`) ; aucune route ne rend le numéro en
  clair ; il n'est ni dans les journaux ni dans la piste d'audit. Il sort **en clair seulement dans le fait publié** à `pdv` (même organisation, topic gardé). Q-PO-1330-5.
- **D-1330-9 — Les étapes et leur auteur.** `RECENSE → QUALIFIE → PREMIER_CONTACT → OFFRE_ENVOYEE → PREMIERE_COMMANDE`, ou `PERDU`. Une action avance d'**une** étape à la fois :
  `POST /prospects/{id}/etapes` `{ action: QUALIFIER | CONTACTER | ENVOYER_OFFRE, note?, prochaineAction? }` ; `PREMIERE_COMMANDE` n'est **jamais** posée à la main (elle vient de
  la livraison de la première commande, FR-80, STORY-1332 : `422 ETAPE_NON_ATTEIGNABLE`). `POST …/perdu` `{ motif }` (5 à 300 caractères, obligatoire) depuis toute étape **avant**
  `PREMIERE_COMMANDE` ; pas de réouverture ici. `POST …/retrait` `{ motif }` : retrait **logique** avec motif (corbeille de la démo), le téléphone et la position sont **effacés**,
  le dossier garde son historique ; un prospect retiré n'est plus dans le carnet ni dans le dédoublonnage. Chaque acte écrit **auteur** (`userId` du jeton, et son nom si le compte est un
  commercial connu), **date**, **note** dans l'historique ; transition **conditionnelle** sur l'étape de départ ; idempotente par `Idempotency-Key` (même clé = même résultat, `200`, sans
  second effet ; une autre clé qui vise une étape déjà quittée : `409 ETAPE_DEJA_QUITTEE`). `POST …/prochaine-action` `{ libelle, le }` (jour `AAAA-MM-JJ` ou `null`).
- **D-1330-10 — Bloqué.** Un prospect est `bloque` quand il est dans la même étape depuis plus de `bloqueApresJours` (**21**, paramètre) : calculé à la lecture sur `etapeDepuis`
  (jamais stocké). Le décompte de goulot est 1331.
- **D-1330-11 — Qui voit, qui touche.** Lecture : un prospect est visible de son **propriétaire** et de qui a une **portée de lecture** qui couvre sa zone ; écriture : portée d'**écriture**
  de la zone (le propriétaire n'écrit pas hors de sa portée). Échec fermé : sans portée projetée, une lecture rend **zéro** enregistrement, une écriture `403 HORS_PORTEE`. Droits :
  lecture et écriture du carnet `prospect:gerer` ; recenser et statuts de zone `zone-blanche:recenser` ; lire les zones : l'un des deux ou `objectif:consulter` ; paramètres : lire, un droit du
  module ; écrire, `objectif:definir`. **Aucune branche de code par rôle ni par verticale** : seuls les droits et la portée décident.
- **D-1330-12 — Paramètres versionnés (AD-12).** `conquete-objectifs_parametres`, une version par ligne, la plus haute est la courante : `proximiteMetres` (30, 1 à 1000),
  `conservationPositionsJours` (90, 1 à 365), `bloqueApresJours` (21, 1 à 365), `indicatifParDefaut` (`+228`). `GET/PUT /parametres` ; validation fermée ; un prospect lit la version
  courante à l'acte.
- **D-1330-13 — Le fait publié `conquete-objectifs.prospect.changed@1`** (déclaré au manifeste) : **état complet** du prospect à chaque changement (`prospectId`, `revision`,
  `etape`, `noeudId`, `nom`, `typeDeCommerce`, `adresse`, `telephone` en clair ou `null` si retiré, `position` ou `null`, `origine`, `proprietaireUserId`, `perdu`, `retire`, enveloppe
  `eventId`, `schemaVersion`, `occurredAt`, `organisationId`), clé de partition `organisationId:prospectId`, écrit dans l'outbox **du module** (`conquete-objectifs_evenements_sortants`,
  même transaction que le changement). **Le relais Kafka n'est pas dans cette story** (comme D-1307-9 : celui de `terrain_evenements_sortants`, patron `ventes` STORY-1056, est au
  poste 1 ; il doit lire aussi cette collection). `pdv` le consommera pour créer le point de vente `PROSPECT` (FR-76) : sa story, hors d'ici.
- **D-1330-14 — Manifeste amendé à la source.** `consomme` gagne `reseau.commercial.changed@1` (plus une « proposition »). Recopie à l'octet dans le service, empreinte et commit
  mis à jour dans le même commit. Aucun droit neuf (les cinq existent), aucun fait publié neuf.
- **D-1330-15 — Hors story, nommé.** Proforma à `OFFRE_ENVOYEE` (FR-54, `commande`) ; prochaine action portée dans la tournée (`visites`, FR-77) ; score de santé ; carte Google Maps et
  écrans (Dev B) ; coût de desserte, distance au dépôt, potentiel, concurrent installé et conversion d'une zone (FR-76, ils ne s'alimentent que de FR-80 et des objectifs : 1332/1334) ;
  entonnoir, goulot, garde-fous (1331) ; routes C13 du module (export, effacement certifié des contacts, import) : **les collections du module rejoindront le plan d'effacement quand
  ses routes C13 seront servies** (nommé ici pour que personne ne les oublie).

## Contrats (annoncés avant le code)

- **Faits lus** : `reseau.noeud.created@1`, `pdv.point-de-vente.changed@1` (contenu attendu : `{schemaVersion, organisationId, pointDeVenteId, noeudId|null, revision}`),
  `reseau.commercial.changed@1`. **Fait publié (écrit en outbox, relais au poste 1)** : `conquete-objectifs.prospect.changed@1` (D-1330-13).
- **Groupe** : `terrain-service.conquete` (`KAFKA_CONQUETE_GROUP_ID`).
- **Données** (toutes préfixées `conquete-objectifs_`) : `zones_lues`, `points_de_vente_lus`, `commerciaux_lus`, `zones_statuts`, `prospects`, `evenements` (historique, unique
  `(organisationId, objetId, cle)`), `positions` (TTL sur `expireLe`), `parametres`, `evenements_sortants`.
- **Routes** (`/api/v1/conquete-objectifs/…`) : `GET zones`, `POST zones/{noeudId}/statut`, `POST recensements`, `GET|POST prospects`, `GET prospects/{id}`, `GET prospects/{id}/historique`,
  `POST prospects/{id}/etapes`, `…/perdu`, `…/retrait`, `…/prochaine-action`, `GET|PUT parametres`. Refus : `ZONE_INCONNUE`, `ZONE_ABANDONNEE`, `TRANSITION_INTERDITE`, `DOUBLON_TELEPHONE`,
  `DOUBLON_PROBABLE`, `ETAPE_NON_ATTEIGNABLE`, `ETAPE_DEJA_QUITTEE`, `TELEPHONE_INVALIDE`, `HORS_PORTEE`, `DROIT_INSUFFISANT`, `MOTIF_REQUIS`, `CLE_D_IDEMPOTENCE_REQUISE`.
- **Manifeste** : `consomme` + `reseau.commercial.changed@1` (déjà cité en proposition). **Configuration** : `KAFKA_CONQUETE_GROUP_ID`.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1330-1** — Une zone est « couverte » quand un commercial en poste y est affecté (`MEMBRE`, en vigueur) ; les visites récentes s'y ajouteront. Défaut : cela.
- **Q-PO-1330-2** — Un même téléphone est un refus sans dérogation ; « même nom, à moins de 30 m ou à la même adresse » est signalé et se confirme. Défaut : cela.
- **Q-PO-1330-3** — Le téléphone est facultatif au recensement (beaucoup de boutiques n'en donnent pas) ; le contrôle de proximité remplace alors la clé primaire. Défaut : cela.
- **Q-PO-1330-4** — La position d'un recensement s'efface à 90 jours comme celle d'un agent (A-2, avis juridique en attente) ; le dédoublonnage par proximité ne couvre que ces 90 jours. Défaut : cela.
- **Q-PO-1330-5** — Le numéro d'un prospect n'est jamais rendu en clair par ce service ; il part en clair au seul module `pdv`, qui crée le point de vente. Défaut : cela.
- **Q-PO-1330-6** — Un prospect perdu ne se rouvre pas dans cette story ; un prospect retiré perd son numéro et sa position. Défaut : cela.

## Critères d'acceptation

- **AC-1 (zones)** : les zones de `reseau` se projettent (la plus récente gagne, nature `ZONE` seule) ; une zone sans commercial `EN_POSTE` `MEMBRE` en vigueur est non couverte ; une affectation qui
  commence demain ou qui a fini hier ne couvre pas ; blanche = sans point de vente ni prospect ; hors portée de lecture : absente ; sans portée : liste vide.
- **AC-2 (statut de zone)** : transitions de D-1330-4 seulement, motif requis, conditionnel, idempotent, hors portée d'écriture refusé, zone inconnue refusée, aucune zone créée.
- **AC-3 (recensement)** : crée un prospect `RECENSE` (jamais deux sous la même clé, même sous deux requêtes simultanées) ; zone abandonnée refusée ; position dans `positions` avec `expireLe` ;
  aucune coordonnée dans le dossier ; numéro normalisé, jamais rendu en clair.
- **AC-4 (doublon)** : même téléphone : refus dur ; nom proche + lieu proche : signalé, confirmable, dérogation consignée ; noms éloignés : pas de doublon ; un prospect retiré n'en est plus un.
- **AC-5 (étapes)** : une étape à la fois ; `PREMIERE_COMMANDE` impossible à la main ; perdu avec motif ; retrait avec motif et effacement ; chaque acte porte auteur, date, note ; un rejeu de la même clé ne
  refait rien ; deux actions simultanées : une seule passe.
- **AC-6 (bloqué, visibilité)** : plus de 21 jours dans l'étape ⇒ `bloque` ; le propriétaire voit les siens ; la portée donne les zones ; hors de l'une et de l'autre : rien ; échec fermé prouvé.
- **AC-7 (fait publié)** : chaque changement écrit un état complet et monotone dans l'outbox, dans la même transaction ; retiré ⇒ sans téléphone ni position.
- **AC-8 (paramètres)** : versionnés, validation fermée, courante lue à l'acte, `objectif:definir` pour écrire.
- **AC-9 (preuves)** : `tsc`, lint, build, unitaires, e2e sans pile, intégration sur `mongod` local (index uniques, TTL, courses), **mutations rouges** sur chaque règle neuve, garde de câblage Nest,
  invariants Kafka avec doublure locale du binding.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures, projection, services sur dépôt en mémoire), e2e (câblage et droits), intégration sur MongoDB 7 en jeu de répliques local, mutations. **À prouver sur le poste 1** :
`docker compose up` (câblage Nest du consommateur), vrai broker Kafka avec les trois topics, le relais de l'outbox du module, un aller-retour réel avec `reseau` et `pdv`.

## Livraison (poste 2)

- **PR de code** : `MoneyVibesGroup/prospera-terrain-service` #10, branche `MNV-1330` (base `MNV-1329`), non fusionnée. Ordre : #5 → #6 → #7 → #8 → #9 → #10. Manifeste `conquete-objectifs` amendé à la source (`8d9004b`) puis recopié à l'octet.
- **Prouvé sans pile** : eslint, `tsc`, build propres ; unitaires 872/872 (60 suites, garde de câblage Nest et invariants de modules compris, doublure locale du binding Kafka) ; e2e 64/64 ; `test:int` 89/89 (10 suites) sur MongoDB 7.0.14 en jeu de répliques local (arrêté ensuite) ; mutations (≈ 150) sur les règles neuves, survivants comblés par des tests (portée lecture ≠ écriture, rayon de l'organisation, dérogation de doublon, clé rejouée pour une autre zone, fait d'un prospect retiré, limites du téléphone et des noms) ; restent vivants des équivalents ou des chemins de course (`DEJA_FAIT`, `ETAT_DIFFERENT`) et le rayon passé au dépôt (filtre réel couvert par l'intégration).
- **Écarts à la fiche** : (1) pas de 422 dans ce dépôt : `ZONE_INCONNUE` est 404 ; `TELEPHONE_INVALIDE`, `DEMANDE_INVALIDE`, `MOTIF_REQUIS`, `CLE_D_IDEMPOTENCE_REQUISE`, `ETAPE_NON_ATTEIGNABLE`, `PARAMETRES_INVALIDES` sont 400 ; (2) code ajouté `PARAMETRES_VERSION_PERIMEE` (409) ; (3) `ZONE_ABANDONNEE` est 409 ; (4) la position est obligatoire au recensement (400 sinon) ; (5) le dédoublonnage ne compare pas aux points de vente `pdv` (le fait ne porte ni nom, ni téléphone, ni position) ; `reseau.noeud.closed/moved` ne sont pas lus.
- **Reste au poste 1** : `docker compose up` ; vrai broker Kafka avec `reseau.noeud.created`, `pdv.point-de-vente.changed` (contenu attendu `{schemaVersion:1, organisationId, pointDeVenteId, noeudId|null, revision}`, à confirmer par pdv/reseau) et `reseau.commercial.changed` ; relais de l'outbox `conquete-objectifs_evenements_sortants` ; `openapi.json` ; plan d'effacement C13 des collections du module quand ses routes C13 seront servies.
- **Pour STORY-1331** (base `MNV-1330`) : l'entonnoir lit `conquete-objectifs_prospects` (`etape`, `etapeDepuis`, `noeudId`, `proprietaire`, `revision`) ; `PREMIERE_COMMANDE` ne se pose jamais à la main (1332) ; `TRANSITIONS_A_LA_MAIN`, `estBloque` et `CarnetDeProspects.agir` sont réutilisables ; paramètres versionnés `bloqueApresJours` (21) et `proximiteMetres` (30) ; la harness de test `test/utils/monter-conquete.ts` fournit un acteur `LECTEUR` (lit z1 et z2, n'écrit que z1).
