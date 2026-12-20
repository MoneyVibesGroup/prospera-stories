# STORY-1301 : l'échelle d'escalade paramétrable et la file du jour, triée par ce qu'elle rapporte

Status: code (poste 2) — fiche écrite le 2026-12-19 **avant le code** ; PR de code non fusionnée, à intégrer par le poste 1 (après #3).

**Épic :** EPIC-235 (`epics-distributeur-2026-11-13.md`). **Dépôt :** `prospera-recouvrement-service` (module `recouvrement`, sous-dossiers
`echelle/` et `file-du-jour/`). **Dépend de :** STORY-1300 (le dossier, son journal, le port `ReglagesDeRecouvrement`, le balayage) ; **empilée sur
`MNV-1300`** (PR recouvrement #3, non fusionnée). **Débloque :** 1302 (la relance part vraiment : exécute les paliers `RELANCE`), 1303 (promesses :
une promesse non tenue remonte d'un palier), 1304 (blocage du crédit : exécute le palier `BLOCAGE_CREDIT`), 1305 (paiement et visite depuis le dossier).
**Hors 1301 :** tout envoi, tout blocage, toute planification de visite, toute promesse (voir D-1301-6) ; les écrans (D).

**Sources :** PRD distributeur FR-114, FR-120, FR-117 (la règle de probabilité seule), FR-13 (table unique des seuils de retard), FR-118/119 (pour
ce qu'ils attendent de l'échelle) ; spine distributeur AD-12 (paramètres versionnés), AD-16, AD-21, AD-23, AD-27 ; manifeste `recouvrement` (C6, C7) ;
motif `terrain_parametres` de `prospera-terrain-service` (STORY-1060) ; STORY-1300 (D-1300-3, -5, -6).

**Numérotation des FR.** La liste de l'utilisateur dit « FR-115 » pour cette story. Dans le PRD, **FR-115 est « Une relance part vraiment »**
(STORY-1302). L'échelle d'escalade paramétrable est **FR-114** et la file du jour priorisée **FR-120**. 1301 réalise **FR-114 en entier** (sauf
l'exécution des paliers, qui appartient aux stories qui livrent le canal) et **FR-120**, avec, de **FR-117, la règle de probabilité** que la file
exige pour trier (pas la provision, pas la prévision à 30 jours en tableau, pas le DSO : voir D-1301-8).

## Pourquoi

Aujourd'hui le seuil d'ouverture du dossier est un défaut du code (J+1). Un DAF ne peut pas dire « chez nous, la visite c'est à J+10 » ; un
responsable du recouvrement ouvre ses dossiers par ancienneté, pas par ce qu'ils rapportent. Cette story pose **l'échelle**, une liste de paliers
que l'organisation règle (versionnée, tracée, jamais écrite dans le code), et **la file du jour** : ses dossiers, triés par valeur espérée
(`reste dû × probabilité`), bornés par une capacité, chacun avec l'action que l'échelle recommande. Elle pose aussi **le point d'accroche** des
stories suivantes : quand un dossier atteint un palier, le fait est consigné au journal, une seule fois, et un exécuteur peut s'y brancher.

## Décisions retenues par défaut (contestables)

- **D-1301-1 — L'échelle est UNE liste de paliers, en donnée, par organisation ; elle fait foi pour tout le module.** Un palier :
  `{ code, libelle, delaiJours, canal, mode, action, gabarit, gardeFous }`. `delaiJours` : négatif avant l'échéance (J−3), positif après (J+30).
  `mode` : `AUTO` | `A_VALIDER`. `action` : `RAPPEL_PREVENTIF`, `RELANCE`, `VISITE`, `ALERTE_DIRECTION`, `BLOCAGE_CREDIT` (le catalogue des actions est
  une table de données, `ACTIONS_DE_PALIER`, qui dit aussi quelle story les exécute). `canal` : `WHATSAPP_SINON_SMS`, `SMS`, `SMS_PUIS_APPEL`, `EMAIL`,
  `VISITE`, `ALERTE_DIRECTION`, `INTERNE` (chaque action n'accepte que ses canaux). `gabarit` : le code du gabarit de message (résolu par `notification`,
  1302) ou `null`. `gardeFous` : des codes d'un catalogue fermé (`GARDE_FOUS_CONNUS`). Aucun délai n'est écrit dans le code : l'échelle par défaut
  est une **donnée** (`ECHELLE_PAR_DEFAUT`), celle du PRD (FR-114, fusion des deux échelles de la démo) :

  | Code | Délai | Canal | Mode | Action | Garde-fous |
  |---|---|---|---|---|---|
  | `RAPPEL_PREVENTIF` | J−3 | WhatsApp sinon SMS | AUTO | rappel préventif | un seul par Créance, jamais si payée |
  | `RELANCE_DOUCE` | J+1 | WhatsApp sinon SMS | AUTO | relance | ton neutre |
  | `RELANCE_FERME` | J+7 | SMS puis appel | AUTO | relance | 2 appels par jour au plus, promesse avec montant et date |
  | `VISITE` | J+15 | visite | À VALIDER | visite | l'agent ne négocie jamais un abandon |
  | `DIRECTION` | J+30 | alerte direction | À VALIDER | alerte direction | mise en demeure jamais sans validation humaine |
  | `BLOCAGE_CREDIT` | J+61 | interne | AUTO | blocage du crédit | règle auditée, déblocage jamais automatique |

  **Le blocage est « à plus de 60 jours »** (FR-114, FR-13, décision du PO du 2026-11-12) : un palier au délai **61**, c'est-à-dire un retard
  **supérieur** à 60 ; l'autre condition du blocage (« encours au-dessus du plafond ») est évaluée par 1304 avec `pdv.plafond.changed@1` : l'échelle
  ne porte que le seuil de retard (Q-PO-1301-1).
- **D-1301-2 — La validation de l'échelle est une fonction pure, et elle refuse ce que le PRD interdit.** (a) **Deux paliers ne peuvent pas avoir le
  même délai et le même canal** (FR-114) ; (b) les codes sont uniques (`[A-Z][A-Z0-9_]{1,39}`) ; (c) `delaiJours` entier de −90 à 365 ; (d) 1 à 20 paliers,
  **dont au moins un à délai ≥ 1** (sans lui, aucun dossier ne s'ouvre) ; (e) `VISITE`, `ALERTE_DIRECTION` et `BLOCAGE_CREDIT` ne peuvent pas être
  avant l'échéance (délai ≥ 1) ; (f) un seul palier `BLOCAGE_CREDIT` au plus ; (g) **garde-fous obligatoires par action** : `BLOCAGE_CREDIT` porte
  toujours `DEBLOCAGE_JAMAIS_AUTOMATIQUE` (FR-119 : on ne peut pas l'éteindre par réglage), `ALERTE_DIRECTION` porte `MISE_EN_DEMEURE_JAMAIS_SANS_VALIDATION`,
  `VISITE` porte `AGENT_NE_NEGOCIE_JAMAIS_UN_ABANDON` ; (h) **aucune action de l'échelle ne débloque** : le catalogue des actions n'en connaît pas
  (jamais de déblocage automatique). L'échelle stockée est **triée** par délai puis canal ; le refus est `422`-équivalent `ECHELLE_INVALIDE` avec la
  liste des erreurs (une par ligne, une phrase). Les valeurs sont **complètes** : une version porte tous les paliers, aucune n'hérite de la précédente.
- **D-1301-3 — Le réglage est versionné, immuable, tracé (AD-12), sur le motif de `terrain_parametres`.** Collection `recouvrement_echelles` (une
  ligne par version : `organisationId`, `version`, `valeurs`, `effetLe`, `auteur`, `motif` ; index unique `organisationId + version`). La première
  version (les valeurs par défaut, auteur `SYSTEME`, motif `VALEURS_PAR_DEFAUT_DU_PRD`) s'écrit à la première lecture, pour qu'un dossier pointe toujours
  une version persistée. **Changer** exige `versionAttendue` (la version lue), ajoute la suivante ; deux changements concurrents : l'index n'en laisse
  passer qu'un (`409 ECHELLE_VERSION_PERIMEE`, `details.versionCourante`) ; chaque changement écrit la piste d'audit chaînée du module (acteur, rôle,
  avant, après, motif de 3 à 500 caractères). `valeurs` = `{ paliers, file }` ; `file` = `{ capaciteParJour (1 à 200, défaut 12), seuilAProvisionner
  (défaut 35), seuilContentieux (défaut 40) }`, deux entiers de 0 à 100, le premier ≤ le second (les deux seuils « paramétrables » de FR-117). Le
  stockage est derrière un port (`DepotDeLEchelle`) avec une copie en mémoire et un contrat joué sur les deux (aucun MongoDB ici).
- **D-1301-4 — Le seuil d'ouverture du dossier est LU de l'échelle (D-1300-3 tenue).** `ReglagesParEchelle` implémente le port `ReglagesDeRecouvrement`
  de 1300 : le seuil d'ouverture est **le plus petit délai ≥ 1** de l'échelle de l'organisation (J+1 par défaut). Les paliers à délai ≤ 0 (le rappel
  préventif) ne passent **pas** par le dossier : avant l'échéance, il n'y a pas de dossier (un dossier est « un impayé ») ; le rappel préventif est une
  relance de Créance que 1302 enverra, sans dossier (Q-PO-1301-2). Changer l'échelle ne rouvre ni ne ferme aucun dossier : elle s'applique au prochain
  fait ou balayage.
- **D-1301-5 — Un dossier qui atteint un palier le CONSIGNE, une seule fois : le point d'accroche.** Le balayage (le minuteur d'une heure de
  1300 et `POST /dossiers/balayage`) passe aussi sur les **dossiers ouverts** : pour chacun, le retard est celui de la plus ancienne Créance due
  (`jour de référence − plusAncienneEcheanceLe`) ; le **palier atteint** est le plus haut palier à délai ≥ 1 dont le délai est ≤ au retard. S'il n'est
  pas encore au journal, un événement **`PALIER_ATTEINT`** est écrit (auteur `SYSTEME`, clé `PALIER:<code>`, sans effet sur le statut, non annulable)
  avec la charge `{ palier, libelle, delaiJours, action, canal, mode, gabarit, echelleVersion, retardJours, sautes: [codes des paliers moins hauts
  non consignés], execution: { etat, parStory } }`. **Seul le plus haut palier atteint est écrit** (un dossier ouvert à J+40 n'écrit pas quatre
  lignes ni ne « relance doucement » à J+40) ; ce qu'il a sauté est dans `sautes`. `execution.etat` : `A_EXECUTER` (mode AUTO), `A_VALIDER` (mode À
  VALIDER : un humain décide) ; `parStory` : la story qui livre l'exécution (`STORY-1302` pour `RELANCE`, `STORY-1304` pour `BLOCAGE_CREDIT` et
  `ALERTE_DIRECTION`, `STORY-1305` pour `VISITE`), lue de `ACTIONS_DE_PALIER`. **Rien n'est exécuté par 1301.** Rejouer le balayage n'écrit rien de
  plus (clé du journal) ; un palier plus haut atteint plus tard écrit son propre événement. Un dossier clos n'est pas examiné.
- **D-1301-6 — Ce que 1301 n'exécute PAS, nommé et accroché.** Un port **`ExecuteurDePalier`** (`actions`, `executer(palierAtteint)`) et le jeton
  `EXECUTEURS_DE_PALIER` (liste, **vide** en 1301) : quand l'événement `PALIER_ATTEINT` est **nouvellement écrit** pour un palier de mode `AUTO` dont
  l'action a un exécuteur enregistré, il est appelé (une panne est journalisée, n'arrête pas le balayage, et ne ré-écrit rien). **1302** y inscrit
  l'exécuteur de `RELANCE`/`RAPPEL_PREVENTIF` (par `notification`), **1304** celui de `BLOCAGE_CREDIT` (et de l'alerte à la direction, avec l'outbox),
  **1305** celui de `VISITE` (par `terrain`). Un palier `A_VALIDER` n'appelle jamais d'exécuteur : il attend une décision humaine. Aussi **non
  exécuté ici**, et nommé : la **remontée d'un palier** quand une promesse est rompue (FR-118 : 1303), la **suspension** de la relance par un
  paiement partiel (1305 / 1302), la **règle de prévention** « réduire le plafond » (suggestion au DAF, FR-140), la **mise en demeure proposée** à
  J+30. **Reprise d'une panne d'exécuteur : à 1302** (l'exécuteur est rappelé seulement à l'écriture de l'événement ; s'il échoue, 1302 relit les
  `PALIER_ATTEINT` sans trace d'exécution : le champ `execution` est fait pour cela).
- **D-1301-7 — La règle de probabilité (FR-117), pure, avec sa provenance.** `probabiliteDeRecouvrement({ retardJours, provisionPourcent, scoreDuTiers,
  paiementPartiel })` : base **95** (retard ≤ 0), **82** (1 à 30), **65** (31 à 60), **45** (61 à 90), **30** (> 90) ; moins `0,4 × provision %` ;
  plus `0,25 × (score − 60)` ; plus **10** si un paiement partiel a eu lieu ; **bornée de 5 à 98**, arrondie à l'entier. Elle porte sa provenance :
  `{ regle: 'recouvrement.probabilite', version: '1' }` (FR-16 : « règle de recouvrement, version, date de calcul », la date est celle de la réponse).
  **Les trois ajustements dont les données ne sont pas là** sont **nommés, jamais inventés** : la **provision** n'existe pas (saisie par le comptable
  ou le DAF, FR-129 : une autre story) → « provision non saisie », ajustement 0 ; le **score du tiers** vient de `pdv` (non publié) → 0, la fiche le dit ;
  le **paiement partiel** n'est connu que par l'événement `PAIEMENT_ENREGISTRE` du journal (que **1305** enregistrera) → lu du journal s'il existe
  (non annulé), sinon `false`. La réponse porte `ajustementsNonServis: ['PROVISION', 'SCORE_DU_TIERS', 'PAIEMENT_PARTIEL']` pour ceux qui n'ont pas de
  donnée. `valeur_esperee = round(reste_du × probabilité ÷ 100)`, `perte_attendue = reste_du − valeur_esperee` ; la prévision en quatre groupes (`QUASI_CERTAIN`
  ≥ 80, `PROBABLE` 55–79, `INCERTAIN` 35–54 ou plus bas que `seuilAProvisionner`, `A_PROVISIONNER` en dessous du seuil réglé) est servie par ligne.
- **D-1301-8 — Ce que 1301 ne fait pas de FR-117** : la **provision** et son pourcentage (FR-129), la **prévision d'encaissement à 30 jours en tableau**,
  le **DSO**, l'**objectif d'encaissement du mois**, la proposition de **contentieux** comme acte (le dossier est seulement *recommandé* en
  contentieux ou échéancier dans la file : l'acte `CONTENTIEUX_DECIDE` est une autre story). Nommés dans la réponse.
- **D-1301-9 — La file du jour : `GET /api/v1/recouvrement/file-du-jour`, celle de l'appelant, sur sa portée.** Les **dossiers ouverts** de la portée
  de **lecture** de l'appelant (l'organisation du jeton, jamais un paramètre) dont le statut est **à traiter** (`OUVERT`, `EN_RELANCE` ; une
  promesse en cours, une visite planifiée, le contentieux n'y sont pas : un acte les attend, une promesse non tenue **remet** le dossier à
  `EN_RELANCE` par son événement, 1303) et qui ne sont pas **reportés** à une date future, **triés par valeur espérée décroissante** (jamais par
  ancienneté) ; à égalité : plus gros reste dû, puis plus grand retard, puis identifiant (ordre total, stable). **Capacité** : les N premiers (N =
  `capaciteParJour`, 12 par défaut) forment `file` ; les suivants forment `reportes` avec le motif **`CAPACITE`** (« reporté à demain »). « Par
  responsable » : le dossier n'a pas de responsable affecté (aucune story ne le crée) ; **le responsable est l'appelant** et sa portée, la capacité
  s'applique à chaque appelant (Q-PO-1301-3). La lecture est bornée à 1 000 dossiers (les plus gros restes dus) ; `lectureTronquee: true` si plus.
  Chaque ligne : `{ dossierId, sujet, statut, devise, montantEnJeuMineur, joursDeRetard, probabilite { pourcent, regle, version, ajustementsNonServis },
  valeurEspereeMineur, perteAttendueMineur, groupe, palierAtteint, actionRecommandee, actions }`.
- **D-1301-10 — L'action recommandée lit l'échelle, seule source du « quoi faire à quel retard » ; elle ne la contredit que dans deux cas.**
  Le **palier atteint** (D-1301-5) devient l'action recommandée `{ source: 'ECHELLE', palier, action, canal, mode }` avec sa provenance
  `{ echelleVersion }`. Les deux exceptions de FR-120, dans cet ordre : **probabilité < `seuilContentieux`** → `{ source: 'EXCEPTION', action:
  'CONTENTIEUX_OU_ECHEANCIER', raison: 'PROBABILITE_BASSE' }` ; **paiement partiel obtenu** → `RELANCER_LE_SOLDE` (`PAIEMENT_PARTIEL`). Sinon, l'échelle.
  Les quatre boutons de la ligne (`ENVOYER_MAINTENANT`, `ENREGISTRER_UNE_PROMESSE`, `MODIFIER_LE_MESSAGE`, `REPORTER`) sont servis avec `disponible`
  : **seul `REPORTER` agit en 1301** ; les trois autres sont `disponible: false`, `parStory: 1302 | 1303 | 1302` (FR-120 : « chaque bouton agit »
  est vrai quand ces stories sont là ; 1301 ne simule rien).
- **D-1301-11 — « Reporter » : un événement du journal, avec date et motif.** `POST /dossiers/{id}/reports` `{ jusquAu: 'AAAA-MM-JJ', motif }` (droit
  `dossier:traiter`, portée d'écriture) écrit `REPORTE` (sans effet sur le statut, **annulable**, auteur du jeton, clé d'idempotence par en-tête
  `Idempotency-Key`). `jusquAu` : strictement après aujourd'hui, au plus 60 jours ; motif de 3 caractères au moins. Le dossier sort de la file jusqu'à
  `jusquAu` : il y **revient le jour `jusquAu`** (le dernier `REPORTE` non annulé fait foi) ; annuler le report (`annulations`, 1300)
  le remet dans la file. Le report est servi dans `reportesParLeResponsable` avec sa date.
- **D-1301-12 — Droits, portée, organisation.** `GET /echelle`, `GET /echelle/versions/{n}`, `GET /file-du-jour` : l'un de `dossier:traiter`,
  `relance:envoyer`, `promesse:enregistrer` (+ `regle:definir` pour l'échelle). `PUT /echelle` : **`recouvrement:regle:definir`** (déjà au manifeste,
  C7) ; FR-114 réserve la définition à un administrateur ou un DAF : **demande à B** d'attribuer `regle:definir` à `DIST_ADMIN` et au DAF (1300 avait
  écrit « DIST_ADMIN et DG » : Q-PO-1301-4). La portée de lecture/écriture est celle de 1300 (échec fermé, 404 hors portée) ; l'organisation vient du
  jeton ; l'auteur d'un changement d'échelle, d'un report est celui du jeton, celui d'un palier est `SYSTEME`.
- **D-1301-13 — Rien de neuf n'est publié ni consommé.** `recouvrement.alerte-direction.emise@1` (manifeste C5) attend l'outbox de 1304. Aucun droit
  neuf, le manifeste `recouvrement` n'est **pas** amendé. Collection neuve : `recouvrement_echelles`. Aucune configuration neuve.

## ⚠ Contrats (annoncés avant le code)

**`prospera-recouvrement-service`** (préfixe `/api/v1/recouvrement`, garde `RECOUVREMENT_NOT_ENTITLED`) :

- `GET /echelle` → `{ version, valeurs: { paliers: [{ code, libelle, delaiJours, canal, mode, action, gabarit, gardeFous }], file: { capaciteParJour,
  seuilAProvisionner, seuilContentieux } }, effetLe, auteur, motif }` ; `GET /echelle/versions/{n}` (`404 ECHELLE_VERSION_INCONNUE`) ; `PUT /echelle`
  `{ versionAttendue, valeurs, motif }` → la version neuve (`400 ECHELLE_INVALIDE` + `details.erreurs`, `409 ECHELLE_VERSION_PERIMEE`). Droit du `PUT` :
  `recouvrement:regle:definir`.
- `GET /file-du-jour` → `{ jour, capaciteParJour, echelleVersion, regle: { code, version }, file: [ligne], reportes: [{ …ligne, motif: 'CAPACITE' }],
  reportesParLeResponsable: [{ dossierId, jusquAu, motif }], lectureTronquee, nonServi: [...] }`.
- `POST /dossiers/{id}/reports` `{ jusquAu, motif }` → `201 { rang, type, jusquAu }`.
- `POST /dossiers/balayage` → `{ examinees, ouvertes, rattachees, paliersConsignes }` (ajout du dernier champ).
- **Fait journal neuf** `PALIER_ATTEINT` et `REPORTE` (au registre des types, 1300 D-1300-5). **Aucun fait Kafka**, aucun droit neuf, aucune config.
  Collection neuve : `recouvrement_echelles`.
- **→ B** : `recouvrement:regle:definir` à `DIST_ADMIN` et au DAF (FR-114) ; rien d'autre (le droit existe au manifeste).
- **→ 1302** : s'inscrit dans `EXECUTEURS_DE_PALIER` pour `RELANCE` et `RAPPEL_PREVENTIF` ; lit `PALIER_ATTEINT.charge`.
  **→ 1303** : une promesse rompue = un événement à effet `EN_RELANCE` + la remontée du palier (fonction `palierSuivant` à écrire). **→ 1304** :
  s'inscrit pour `BLOCAGE_CREDIT` / `ALERTE_DIRECTION` (outbox). **→ 1305** : enregistre `PAIEMENT_ENREGISTRE` (alimente la probabilité).
- **→ D (écrans)** : « La file du jour » lit `GET /file-du-jour` ; « Échelle » lit/écrit `GET|PUT /echelle`.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1301-1** — le blocage « à plus de 60 jours » est le palier au délai 61 ; « ou encours au-dessus du plafond » est évalué par 1304, hors
  échelle. Défaut : cela.
- **Q-PO-1301-2** — le rappel préventif (J−3) est dans l'échelle mais n'ouvre pas de dossier (pas d'impayé) ; il est envoyé par 1302 sur la Créance.
  Défaut : cela.
- **Q-PO-1301-3** — « par responsable » de la file : le responsable est l'appelant (aucun dossier n'est affecté à un responsable), la capacité de 12
  s'applique à sa file. Une affectation des dossiers aux responsables serait une story à part. Défaut : cela.
- **Q-PO-1301-4** — qui définit l'échelle : `regle:definir` à `DIST_ADMIN` et au DAF (FR-114), pas au DG seul (1300 écrivait DG). Défaut : FR-114.
- **Q-PO-1301-5** — probabilité : provision, score du tiers et paiement partiel valent 0 / faux tant que leurs données ne sont pas là, et la file
  le dit (`ajustementsNonServis`). Défaut : cela.
- **Q-PO-1301-6** — la file ne contient que les dossiers `OUVERT` et `EN_RELANCE` ; promesse en cours, visite planifiée et contentieux en sont
  absents. Défaut : cela.
- **Q-PO-1301-7** — un seul `PALIER_ATTEINT` (le plus haut) par passage, avec les paliers sautés listés, plutôt qu'un par palier. Défaut : cela.

## Critères d'acceptation

- **AC-1 (validation)** : l'échelle par défaut est valide ; deux paliers de même délai et même canal, un code en double, un délai hors bornes, aucun
  palier à délai ≥ 1, une visite/alerte/blocage avant l'échéance, deux blocages, un garde-fou obligatoire retiré, un garde-fou inconnu, un canal
  étranger à l'action : refusés, une phrase par erreur ; l'échelle stockée est triée ; aucune action ne débloque.
- **AC-2 (version)** : la première lecture écrit la version 1 (`SYSTEME`) ; `PUT` ajoute la suivante, exige la version lue (`ECHELLE_VERSION_PERIMEE`),
  écrit la piste (avant, après, motif) ; une version ne change jamais ; deux changements concurrents : un seul passe ; une organisation ne voit pas celle
  d'une autre.
- **AC-3 (seuil)** : le seuil d'ouverture du dossier est le plus petit délai ≥ 1 de l'échelle ; changer l'échelle à J+3 ouvre le dossier à J+3
  (balayage et fait) ; le rappel préventif n'ouvre rien.
- **AC-4 (palier atteint)** : le balayage écrit `PALIER_ATTEINT` pour le plus haut palier atteint, une fois (rejeu : rien) ; un palier plus haut plus tard
  écrit le sien ; les sautés sont listés ; mode AUTO → `A_EXECUTER`, À VALIDER → `A_VALIDER` ; l'événement ne change pas le statut ; un dossier clos
  n'est pas examiné ; l'exécuteur enregistré est appelé une seule fois pour un palier AUTO nouvellement écrit, jamais pour À VALIDER, une panne
  n'arrête pas le balayage.
- **AC-5 (probabilité)** : les cinq bases, les bornes 5 et 98, la provision, le score, le paiement partiel, l'arrondi, la provenance ; la valeur
  espérée et la perte attendue ; les quatre groupes de prévision.
- **AC-6 (la file)** : triée par valeur espérée décroissante (un petit retard à gros montant passe devant un vieux petit reste), ex æquo stable ;
  bornée par la capacité (les suivants en `reportes`, motif `CAPACITE`) ; sans promesse en cours, visite, contentieux, clos ; un report futur sort le
  dossier, le jour dit le remet, l'annulation du report le remet ; la portée est appliquée (échec fermé) ; l'organisation est celle du jeton.
- **AC-7 (action recommandée)** : le palier atteint par défaut ; probabilité < seuil → contentieux ou échéancier ; paiement partiel → solde ; seul
  `REPORTER` est disponible, les trois autres disent leur story.
- **AC-8 (droits)** : chaque route déclare un droit ; sans lui `403 DROIT_INSUFFISANT` ; le `PUT` exige `regle:definir`.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, tests unitaires (validation, règle de probabilité, palier atteint, file, service, contrôleurs par appel direct et par HTTP avec
dépôts en mémoire), **contrat des deux dépôts** étendu et joué sur les copies en mémoire, **mutations rouges** sur les règles neuves. **À prouver sur le
poste 1** : `docker compose up` (câblage Nest du module élargi), `test:int` sur vrai MongoDB (index unique des versions d'échelle, lecture des dossiers
ouverts et des événements par lot), droit `recouvrement:regle:definir` à `DIST_ADMIN` et au DAF dans le catalogue d'auth.

## Livraison (poste 2)

PR de code : **prospera-recouvrement-service #4** (`MNV-1301`, tête `d0bdf2b`, **base `MNV-1300`**), non fusionnée, « à rebaser sur `dev` après la
fusion de #3 ». PR de docs : #1648 (fiche et contrat).

- **Écarts à la fiche** : le report refuse une date illisible (`400 REPORT_INVALIDE`) en plus de la borne de 60 jours ; le minuteur consigne
  les paliers dans le même passage que l'ouverture des dossiers (un dossier ouvert à J+1 écrit son palier tout de suite) ; l'adaptateur
  MongoDB de l'échelle écrit la version et sa ligne d'audit dans une même transaction (jeu de répliques exigé, comme `terrain_parametres`) ;
  un dossier sans plus ancienne échéance due n'écrit aucun palier.
- **Fichiers communs touchés** : `recouvrement.module.ts` (échelle, escalade, file, exécuteurs vides), `dossiers.service.ts` (`tenterUneAction`,
  `reporter`), `regles.ts` (types `PALIER_ATTEINT`, `REPORTE`), `depot-des-dossiers` (port, copie en mémoire, adaptateur MongoDB : trois lectures
  neuves), `balayage-des-dossiers.service.ts`, `dossiers.controller.ts` (report, balayage). Manifeste `recouvrement` **inchangé**.
- **Prouvé sans Docker** : `eslint --max-warnings 0`, `tsc --noEmit`, `nest build` verts. Jest : 47 suites vertes sur 49, **514 tests verts**
  (80 neufs) ; les 2 suites rouges (`app.module.invariant`, `app-cablage.invariant`) chargent le binding Kafka natif, rouges aussi sur `dev`
  (le e2e `socle` aussi). Neufs : validation de l'échelle, version et piste, palier atteint et exécuteur, règle de probabilité, file, report,
  **contrat du dépôt des dossiers étendu** (dossiers ouverts par curseur, portée, événements par lot) et **contrat du dépôt de l'échelle**
  (neuf), joués sur les copies en mémoire ; HTTP avec les vraies gardes. **Mutations : 40 sur 40 tuées** (délais et bornes de l'échelle,
  doublon délai + canal, palier atteint et sauté, seuil d'ouverture, garde-fous, version périmée, motif, les cinq bases de probabilité et ses
  poids, bornes 5 et 98, arrondi, groupes de prévision, ordre de la file et ses égalités, capacité, report à la date, seuil du contentieux,
  paiement partiel, exécuteur d'un palier À VALIDER, borne du report) ; trois ont d'abord survécu (exécuteur appelé en À VALIDER, motif de
  3 caractères, repli J+1) : tests renforcés, puis tuées.
- **Reste au poste 1** : `docker compose up` (câblage Nest élargi) ; `npm run test:int` sur vrai MongoDB (`test/integration/echelle.int-spec.ts`
  neuf, `dossiers.int-spec.ts` rejoue le contrat étendu : **non joués**) ; les 2 suites Kafka ; `recouvrement:regle:definir` à `DIST_ADMIN` et au
  DAF dans le catalogue d'auth (→ B) ; fusion **dans l'ordre** : #3 puis #4.
- **Pour 1302 → 1305** : base `MNV-1301`. **1302** : inscrire un `ExecuteurDePalier` (`actions: ['RELANCE', 'RAPPEL_PREVENTIF']`) dans
  `EXECUTEURS_DE_PALIER` (`recouvrement.module.ts`, aujourd'hui `useValue: []`) ; il reçoit `{ organisationId, dossierId, palier, echelleVersion,
  retardJours, cle }`, doit être idempotent par `cle`, écrire `RELANCE_ENVOYEE` par `DossiersService.enregistrerUneAction`, et prévoir sa
  **reprise** (rappelé seulement à l'écriture du `PALIER_ATTEINT` ; relire ceux dont `execution.etat = A_EXECUTER` sans trace). Le rappel
  préventif (J−3) n'ouvre pas de dossier : l'envoyer depuis la Créance. **1303** : une promesse rompue écrit un événement à effet `EN_RELANCE`
  et remonte d'un palier (fonction `palierSuivant` à écrire dans `echelle.ts`). **1304** : exécuteur de `BLOCAGE_CREDIT` (palier au délai 61) et
  `ALERTE_DIRECTION`, avec l'outbox ; l'autre condition du blocage (plafond) est la sienne. **1305** : enregistrer le type `PAIEMENT_ENREGISTRE`
  au registre (`regles.ts`) : la file s'en sert alors pour le +10 et « relancer le solde » (`nonServi` cesse de le citer).

