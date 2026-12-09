# STORY-1194 : Le correctif s'applique seul à 72 heures (FR-19)

Status: done — **livrée le 2026-12-09** : centrale-service **#10** (`5477d5f`), agent-instance **#9** (`6139280`, `agent-0.7.0`) ;
voir « Livraison ». Fiche écrite le 2026-12-09 par une sous-session du groupe B juste avant de coder (lot 8, n° 28 de B ;
`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 28 ; identifiant réservé par le plan).

**Épic :** EPIC-152 (correctifs de sécurité et fin de maintenance) · FR-19 · AD-31 (le chemin rapide hors vagues), AD-32
(retour arrière au niveau de correctif courant), AD-11, AD-22 (l'état voulu propose), AD-1 et D-1134-3 (le gel) · addendum
§A-1 (« client prévenu : l'e-mail est parti et le ticket d'appel est ouvert »)
**Dépôts :** `centrale-service` (l'horloge, le report, l'imposition), `agent-instance` (0.7.0 : copie de
`contrats-agent-v1.5`, les correctifs reçus, le retour qui ne retire jamais un correctif, le gel par fichier) · **lus,
inchangés** : `prospera-plateforme` (étiquette `contrats-agent-v1.5`, `f7957f0`), `prospera-notification-service` (D)
**Points :** 8 · **Dépend de :** STORY-1193 (le correctif, `prevenuLe`, `correctifs` pour un agent ≥ 0.7.0 ; livrée),
STORY-1135 (le plan enregistré : essai, promotion, retour ; livrée), STORY-1134 (la matrice de confiance :
`CORRECTIF_PAR_FICHIER` ouvert en gel ; livrée)
**Suite :** STORY-1195 (version figée : critiques seulement ; alerte au DG à 90 jours)
**Sources :** plan du lot 8 §2.2 (n° 28) ; `epics-moteur-installation-2026-11-11.md` (EPIC-152) ; PRD du moteur FR-19 ;
spine du moteur AD-31, AD-32 ; addendum §A-1 ; fiches 1193 (« Nommé pour plus tard ») et 1135 (D-1135-7 → 10). Code relu
sur `origin/dev` : centrale `a7c01ef` (`src/correctifs.ts`, `registre.ts`, `http.ts`, `notification.ts`, `main.ts`), agent
`73b9e5a` (`src/executeur/{promotion,versions,depot,confiance}.ts`, `src/contact/contact.ts`), notification-service
`087ac2a` (le modèle `correctif-securite` n'y est pas encore : `403 APPELANT_HORS_PERIMETRE`).

---

## Pourquoi

STORY-1193 annonce le correctif et prévient le DSI, mais rien ne l'applique : le DSI peut l'ignorer indéfiniment. FR-19 :
le correctif passe par l'essai et la promotion **dans les 72 heures** qui suivent le moment où le client est prévenu ; le
DSI peut le **reporter une fois, de 7 jours au plus**, jamais le refuser ; passé ce délai, il **s'applique seul**, avec
retour arrière automatique, hors vagues, et aucun retour arrière ne le retire ensuite. En gel, il ne passe que par fichier.

## Ce qui existait déjà (relu avant la fiche)

| Déjà là | Où |
|---|---|
| L'annonce par instance, le ticket d'appel, `prevenuLe` daté quand l'e-mail du DSI est parti, `livreeLe`, la vue par avis, le tour (annoncer, envoyer) dans le tour de supervision | centrale `correctifs.ts`, `registre.ts` (1193) |
| La cible d'une instance (`versionCible`, `fenetreDSI`) dans son contrat, portée par l'état voulu suivant ; `PUT …/version-cible` (opérateur) ; le rapport `miseAJour` du dernier contact gardé | centrale `http.ts`, `emetteur.ts` (1135) |
| Le plan enregistré : essai, attente de la fenêtre du DSI, migrer, basculer, santé ; retour automatique sur échec (`REVENIR_ESSAI`, `REVENIR_REEL`) ; un correctif échappe à « pas deux promotions en 7 jours » | agent `promotion.ts` (1135) |
| `CORRECTIF_PAR_FICHIER` ouvert en `GEL` et `RECUL_LOCAL` (matrice), **jamais lu** : en gel, rien n'avance | `etats-de-confiance.json` (1134) ; agent `confiance.ts` |
| L'agent 0.6.0 juge par les copies **fermées** de `contrats-agent-v1.4.1` : il refuse un manifeste `CORRECTIF` (champ `nature` inconnu) | agent `vendor/` |

**Trois trous trouvés en relisant** : (1) le retour arrière d'une version relance `depuis` **à son niveau exact** : un
correctif reçu entre-temps serait retiré ; (2) la promotion d'un correctif écrit `versionPrecedente` = la version non
corrigée et rouvre la fenêtre de 7 jours : un retour d'un pas le retirerait, et la version suivante attendrait 7 jours ;
(3) un plan qui attend sa fenêtre (`ATTENDRE_DATE`) reste bloqué en `DATE_NON_CHOISIE` si la cible change.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

Interne au moteur (B). Aucun fait Kafka, aucun manifeste de module, aucun droit, rien au catalogue, **aucun contrat de
`prospera-plateforme` ne change** (l'agent recopie `contrats-agent-v1.5`, déjà publiée).

1. **`centrale-service`** :
   - **L'horloge** : `echeanceLe` = `prevenuLe` + 72 h (ou la date du report). Vue `GET /api/centrale/v1/correctifs` :
     chaque annonce gagne `echeanceLe`, `report` (`{ jusquau, demandeLe }` | `null`), `imposeLe`, `appliqueLe`,
     `revenuLe` et `horloge` (`NON_PARTIE` | `EN_COURS` | `IMPOSEE` | `APPLIQUEE` | `REVENUE` | `SANS_OBJET` |
     `AGENT_SANS_CORRECTIFS`, avec `raison` pour `NON_PARTIE`).
   - **Le report** (route d'opérateur de simulation, comme 1135 → 1193) : `POST
     /api/centrale/v1/correctifs/annonces/{id}/report` `{ jusquau }` → `200` (l'annonce) ; `404 ANNONCE_INCONNUE`,
     `409 HORLOGE_NON_PARTIE | REPORT_DEJA_FAIT | ECHEANCE_PASSEE | CORRECTIF_APPLIQUE`, `422 REPORT_INVALIDE`
     (pas après l'échéance) `| REPORT_TROP_LONG` (au-delà de l'échéance + 7 jours), `400 CORPS_INVALIDE`.
   - **L'imposition** : au tour (supervision ou `POST …/correctifs/tours`), une annonce échue et non appliquée fait
     poser **la cible** de l'instance au correctif et **la fenêtre** `[échéance, échéance + 30 jours[` ; l'état voulu
     suivant les porte. Rejouée à chaque tour tant que le correctif n'est pas en service.
   - **Les envois** : un `403 APPELANT_HORS_PERIMETRE` de notification-service (le modèle pas encore servi) n'est plus
     un refus final : statut `HORS_PERIMETRE`, rejoué à chaque tour (D-1194-11).
2. **`agent-instance` 0.7.0** (`versionAgent: agent-0.7.0`) : copie de `contrats-agent-v1.5` ; le contact dépose
   `correctifs` dans le dépôt comme les manifestes ; `/promotion` et `miseAJour` gardent leur forme (énumérations
   fermées inchangées).
3. **A** : rien à générer (routes d'opérateur de simulation ; la console et la coque viendront sur des routes
   authentifiées). **C**, **D** : rien de neuf (la demande `correctif-securite` de 1193 reste ouverte chez D).

## Ce qui doit être vrai à la fin

| AC | Énoncé | Preuve |
|---|---|---|
| AC-1 | **72 heures depuis que le client est prévenu** : rien n'est imposé avant `prevenuLe` + 72 h ; au premier tour après, la cible et la fenêtre de l'instance sont le correctif ; l'état voulu les porte ; rejouée si l'opérateur repose une autre cible | unitaires centrale ; mutation |
| AC-2 | **Un seul report, de 7 jours au plus**, demandé avant l'échéance ; un second, un report trop long, en retard ou sans horloge partie : refusés, nommés ; journalisé | unitaires centrale ; mutation |
| AC-3 | **Essai, promotion, retour arrière automatique** : le plan de l'agent joue le correctif imposé (essai puis réel dans la fenêtre) ; une santé du réel en échec revient seule à la version d'avant ; la centrale le lit (`APPLIQUEE`, `REVENUE`) | unitaires agent et centrale |
| AC-4 | **Hors vagues** : chaque instance suit sa propre horloge ; un correctif passe dans les 7 jours d'une autre promotion | unitaires |
| AC-5 | **Un retour arrière ne retire jamais un correctif** : le retour relance la version d'avant au niveau de correctif courant ; la promotion d'un correctif ne déplace pas `versionPrecedente` ; une cible plus basse reste proposée, jamais appliquée | unitaires agent ; mutation |
| AC-6 | **En gel, par fichier seulement** : un correctif déposé passe en `GEL` (essai, promotion, retour), sans fenêtre ; une version ordinaire reste fermée | unitaires agent ; mutation |
| AC-7 | **L'horloge sans le modèle de D** : `HORS_PERIMETRE` rejoué, l'horloge ne part pas ; elle part au premier envoi accepté | unitaires centrale |

## Décisions retenues par défaut (contestables)

- **D-1194-1 — L'horloge vit dans l'annonce** (centrale, AD-31) : échéance = `prevenuLe` + 72 h, ou la date du report ;
  colonnes neuves de `annonces_de_correctif` (`report_jusquau`, `reporte_le`, `impose_le`, `applique_le`, `revenu_le`),
  ajoutées par `ALTER TABLE` au démarrage comme en 1132 (aucune donnée réécrite).
- **D-1194-2 — Le report** : une fois, demandé avant l'échéance, vers une date postérieure à l'échéance et au plus
  7 jours après elle ; journalisé (`correctif-reporte`). Le DSI le demandera depuis la coque (commande, AD-37, puis la
  centrale) ; ici, la route d'opérateur de simulation.
- **D-1194-3 — « S'applique seul » = la centrale impose la cible** (AD-22 : l'état voulu propose, l'agent applique) : à
  l'échéance, la cible devient le correctif et la fenêtre `[échéance, échéance + 30 jours[` ; l'agent joue son plan de
  1135 (essai, puis réel dans la fenêtre, retour automatique). Le DSI peut l'appliquer avant (sa cible et sa fenêtre, par
  `PUT …/version-cible`). Tant que le correctif n'est pas en service, chaque tour la repose (il ne peut pas refuser) ;
  une cible d'une autre version est remplacée (journal `cibleRemplacee`). Trente jours : le seuil du gel ; au-delà,
  l'instance muette est gelée et le correctif passe par fichier.
- **D-1194-4 — Pas d'imposition qu'on ne peut pas jouer** : ni à un agent < 0.7.0 ou jamais vu (il refuse le manifeste
  `CORRECTIF` et resterait bloqué ; `AGENT_SANS_CORRECTIFS` : Money Vibes met l'agent à jour, AD-3), ni à une instance
  passée à une autre version (`SANS_OBJET`).
- **D-1194-5 — Appliqué, revenu** : lus dans le rapport du contact ; `appliqueLe` quand le réel sert la version à ce
  niveau ou plus haut ; `revenuLe` quand le plan de ce correctif finit `REVENUE`, `ECHOUEE` ou `ARRETEE` (journal
  `correctif-revenu`, avec `alerte` ; le ticket d'appel est déjà ouvert) ; un correctif revenu n'est plus imposé (l'agent
  le tient en échec : il faut un niveau de plus).
- **D-1194-6 — Hors vagues** : l'imposition est par instance, à sa seule échéance ; aucune vague n'est lue (les vagues
  d'EPIC-156 ne sont pas encore à la centrale : elles devront ignorer `nature: CORRECTIF`). Côté agent, un correctif
  échappe déjà à « pas deux promotions en 7 jours » (D-1135-8).
- **D-1194-7 — Un retour arrière ne retire jamais un correctif** (AD-11, AD-32) : `REVENIR_REEL` relance la version
  d'avant **au niveau de correctif courant** (le plus haut niveau reçu de cette version, au moins celui d'avant, hors
  versions en échec et hors le plan lui-même) ; la promotion d'un correctif ne déplace ni `versionPrecedente` ni la
  fenêtre de retour ; une cible plus basse reste `RETOUR_PROPOSE`, jamais appliquée seule. Le retour d'un correctif en
  échec dans son propre essai ou réel reste le retour automatique d'AD-31.
- **D-1194-8 — En gel, par fichier seulement** : quand `METTRE_A_JOUR` est fermé et `CORRECTIF_PAR_FICHIER` ouvert
  (`GEL`, `RECUL_LOCAL`), l'agent promeut le plus haut correctif reçu (`nature: CORRECTIF`) de la version du réel, sans
  cible ni fenêtre : en gel rien n'arrive par le réseau (un contact qui aboutit lève le gel, D-1134-4), le fichier déposé
  par le DSI est l'artefact et l'accord (FR-22). Essai, promotion, retour automatique comme ailleurs ; aucune autre mise à
  jour ; un plan de correctif déjà en cours avance aussi sous `CORRECTIF_PAR_FICHIER`.
- **D-1194-9 — Une cible qui change pendant l'attente de la date** abandonne le plan (le réel n'a pas bougé) : l'essai
  revient à la version du réel, statut `REVENUE` avec l'échec `CIBLE_CHANGEE` (code libre du contrat), et la version
  n'est **pas** tenue en échec. Sans cela, la cible imposée resterait derrière une montée de version en attente.
- **D-1194-10 — L'agent 0.7.0** : copie à `contrats-agent-v1.5` ; le contact dépose `correctifs` (fichiers
  `correctif-<empreinte>.jws`) ; l'exécuteur les vérifie comme tout manifeste et garde `nature` et l'avis ;
  `/promotion` et `miseAJour` gardent leurs énumérations fermées (le bandeau « correctif annoncé » de la coque se lira dans
  l'état publié : plus tard).
- **D-1194-11 — Le départ de l'horloge sans le modèle de D** (demande de 1193, prise par D le 09/12, non livrée :
  notification-service `087ac2a`) : l'horloge ne part **que** de `prevenuLe` (§A-1, AD-31), jamais d'un repli (livraison
  à l'agent, ticket) : le DSI doit avoir été prévenu pour pouvoir reporter. Un `403 APPELANT_HORS_PERIMETRE` dit « modèle
  pas encore servi » : l'envoi passe `HORS_PERIMETRE` et il est **rejoué à chaque tour** (au lieu du refus final de
  1193) ; l'horloge part seule au premier tour qui suit la fusion de D. Vue : `NON_PARTIE`, raison `DSI_NON_PREVENU`.
  **Risque nommé** : d'ici là, aucun correctif ne s'applique seul (Money Vibes appelle sur le ticket).
- **D-1194-12 — Versions** : `agent-0.7.0` ; la centrale reste à `contrats-agent-v1.5` ; aucune dépendance, aucun
  Dockerfile, aucun module Nest ne change : preuves sans Docker.

## Nommé pour plus tard

- **1195** : la version figée (`VERSION_FIGEE` : critiques seulement) et l'alerte au DG 90 jours avant la fin de
  maintenance.
- Le report demandé **depuis la coque** (commande d'AD-37, droit `instance:mise-a-jour:*`) et l'appliquer-plus-tôt du DSI ;
  le bandeau « correctif annoncé » (état publié) ; la console (« publier un correctif », annonces, horloges) sur des
  routes authentifiées (**A**).
- Le **retour arrière choisi par le DSI** (1135, « Nommé pour plus tard ») : il suivra D-1194-7 (niveau de correctif
  courant).
- Les **vagues** (EPIC-156) qui ignorent `nature: CORRECTIF`.

## Livraison (2026-12-09)

Contrat annoncé avant le code (prospera-stories **#1387**, `main` `d36bfe6`), livré conforme à l'annonce.

| PR | Poussé → sur `dev` | Ce qu'elle porte |
|---|---|---|
| centrale-service **#10** | `0cf4b71` → **`5477d5f`** | `src/correctifs.ts` (échéance, report, `suivre` : appliqué, revenu, imposition ; vue de l'horloge ; `HORS_PERIMETRE`) ; `registre.ts` (cinq colonnes de l'annonce, `version_agent` du rapport, `ALTER TABLE` au démarrage) ; `http.ts` (route du report ; le rapport garde la version de l'agent) ; `test/horloge-correctifs.test.ts` ; README |
| agent-instance **#9** | `a44a279` → **`6139280`** | copie `contrats-agent-v1.5` (`f7957f0`) ; `agent-0.7.0` ; le contact dépose `correctifs` ; `versions.ts` (nature, avis) ; `promotion.ts` (niveau de correctif courant, correctif sans déplacer la version d'avant, gel par fichier, abandon `CIBLE_CHANGEE`) ; `test/correctifs.test.ts` ; README |

Chaque PR : à jour sur `origin/dev` avant la fusion, `mergedAt` non nul, `headRefOid` = SHA poussé, arbres identiques entre la
branche et `dev` après le rejeu. Ni l'un ni l'autre dépôt n'a de workflow CI : fusion sur preuves locales, commentées sur
chaque PR (« Preuves locales (sans CI GitHub) »).

### Preuves

- **Centrale** (Node 25.2.1) : `typecheck` vert ; `npm test` **150/150** (139 avant) ; mutations **26/26** (24 au premier
  tour ; survivants — un plan du correctif encore en cours tenu pour revenu, la fin de la fenêtre du DSI tenue pour ouverte —
  tués par deux cas ajoutés).
- **Agent** (Node 25.2.1) : `typecheck` vert ; `npm test` **177/177** (164 avant) ; mutations **22/22** (20 au premier tour ;
  survivants — l'ordre des correctifs déposés en gel, l'essai d'un plan abandonné remis au correctif — tués par deux
  assertions ajoutées).
- **Sans Docker** : ni module Nest, ni dépendance, ni Dockerfile ne changent. Verrou Docker non pris.

### Écarts à la fiche

- Aucun écart de contrat. Le tour des correctifs (`POST …/correctifs/tours`) rend aussi `horloges` (ce que le tour a noté :
  `APPLIQUE`, `REVENU`, `IMPOSE`), ajout à la route d'opérateur.
- Un plan revenu est noté (`revenuLe`, journal d'alerte) mais **n'arrête pas** l'imposition : la reposer ne change rien
  (l'agent tient la version en échec), et un abandon (`CIBLE_CHANGEE`, que le rapport ne distingue pas d'un échec) ne
  bloque ainsi jamais le correctif.
- **D n'a pas encore livré** `correctif-securite` (notification-service `dev` `087ac2a` au 09/12, 13:45) : sur une vraie pile,
  l'envoi au DSI reste `HORS_PERIMETRE`, rejoué à chaque tour, et l'horloge ne part pas (D-1194-11).
