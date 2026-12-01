# STORY-1166 : Les alertes de l'archiviste arrivent au cabinet — cloche et e-mail sur les cinq faits `ged.*`

Status: done — **livrée le 2026-12-01** : prospera-notification-service **#94** (`63ebc71`, `ee1a931` sur `dev`) ; voir
« Livraison ». Écrite le 2026-12-01 par la sous-session du groupe C juste avant de la coder (lot 8, n° 2 de C,
`PLAN-LOT-8-2026-11-27.md` §3.1) ; contrat annoncé avant le code (#1102, « ⚠ Contrats » du journal de C). **Dépôt rendu à
D** à `ee1a931`.

**Epic :** EPIC-267 · **Points :** 3 · **FR :** PRD des services du cabinet §4.2 (« alerte au retard »), FR-11, FR-19
(« le dépassement d'un quota alerte, il ne bloque pas ») · **Architecture :** AD-2 (aucun secret sur le bus ; ici
aucun), AD-3 (idempotence de l'`Envoi`), AD-12 amendé par STORY-651 (un message système à un membre part sur l'e-mail par
son seul identifiant), AD-19 (`notification` ne cible pas : la GED nomme les destinataires qu'elle connaît).
**Service :** `prospera-notification-service`, **prêté par D** pour 1165 et 1166 (plan §1.3) ; départ `origin/dev`
`45fb9e9` (fin de STORY-1165). **Rendu à D à la fusion de cette story.**
**Après :** STORY-1123 (la GED publie les cinq faits, document-service #37 `7e65881`), STORY-1125 (quota de l'offre ;
`ged.quota.depasse` inchangé), STORY-1165 (le patron : consommateur, porte interne, modèles système).
**Demandes servies :**
- **B → D (26/11, STORY-1123)** : « la cloche et l'e-mail des alertes de l'archiviste » (journal de B, « Demandes »),
  placée au lot 8 de C dans le dépôt prêté par D.
- **A → D (29/11, FE-143)** : « les rappels par e-mail d'un original sorti et rendu en retard ne partent pas » — couvert :
  c'est `ged.original.retour-en-retard`, l'un des cinq.
- **A → D (30/11, AP-50 → AP-53)** : « `ged.quota.depasse` n'est pas consommé » — couvert pour le cabinet (ses associés) ;
  « Money Vibes en est prévenu » (AP-51) ne l'est pas : voir D-1166-11.

## Histoire

En tant qu'**archiviste ou associé d'un cabinet**, je veux être prévenu dans l'application **et** par e-mail quand un
original sorti n'est pas rentré, quand des pièces d'un fonds arrivent à échéance de conservation, quand le quota
d'archivage est dépassé, quand un contrôle d'intégrité trouve un écart, et à chaque étape d'une destruction, afin de ne
plus avoir à aller voir chaque liste pour découvrir ce qui m'attend.

## Ce que le code porte déjà

- **Les faits** (document-service, `src/modules/ged/cabinet/faits-du-cabinet.ts`, `origin/dev` `e6ce40a` ; schémas
  `contrat/schemas/<topic>.json`, sujets `<topic>-value` en BACKWARD) : cinq topics sans suffixe de version, clé
  `organisationId`, JSON par l'outbox (en-têtes `eventId` et `schemaVersion`), enveloppe dans la charge (`eventId`
  déterministe — 32 hexadécimaux, empreinte de `topic | identité` —, `schemaVersion: 1`, `occurredAt`, `organisationId`,
  `emisLe`) et **`destinataires`** (0 à 20 identifiants d'utilisateur, sans doublon ; vide : à `notification` de choisir) :

  | Topic | Charge utile ici | `destinataires` de la GED |
  |---|---|---|
  | `ged.original.retour-en-retard` | `fondsNumero`, `cote?`, `pieceId?`, `retourPrevuLe`, `joursDeRetard`, `palier` (1, 7, 30) | qui a sorti, le responsable du dossier |
  | `ged.conservation.echeance-proche` | `fondsNumero`, `pieces`, `dontEchues`, `premiereEcheance`, `horizonJours`, `jusquau` | le responsable du dossier |
  | `ged.quota.depasse` | `volumeOctets`, `quotaOctets` | toujours vide |
  | `ged.integrite.ecart` | `origine`, `fonds`, `enEcart`, `journalOk`, `termineeLe` | qui l'a demandée ; vide pour une campagne périodique |
  | `ged.destruction.changed` | `destruction` (`DES-…`), `fondsNumero`, `etat` (six), `pieces`, `par`, `procesVerbal?`, `detruites?` | les personnes de la destruction sauf `par` ; vide pour `PROPOSEE` |

  ⛔ Aucun ne porte un contenu de pièce, un motif, un emprunteur ni une raison sociale (D-1123-5).
- **Notification** : le patron de STORY-1165 (consommateur supervisé sur `ConsommateurReadModel`, porte interne
  `EnvoisService.demanderUnMessageInterne` bornée à `CLES_ADRESSEES_A_UN_MEMBRE`, appartenances `org_membres`, adresse
  projetée de l'IdP, cloche `in-app`, `Envoi` unique par `(organisation, cleIdempotence, règle, destinataire, canal,
  tentative)`). La liste fermée `EVENEMENTS_DECLENCHEURS` sert les **règles écrites par chaque organisation** (AD-19).

## Critères d'acceptation

1. **Retour en retard** — **étant donné** `ged.original.retour-en-retard` **quand** notification le lit **alors** chaque
   destinataire du fait encore membre actif du cabinet reçoit une cloche et un e-mail : le fonds, la boîte (sa cote, ou
   « non cotée » ; « une pièce de la boîte » si une seule pièce est sortie), la date de retour prévue (`JJ/MM/AAAA`) et les
   jours de retard. Chaque palier (1, 7, 30) est un fait à lui : il repart, c'est le rappel.
2. **Échéance de conservation** — `ged.conservation.echeance-proche` ⇒ cloche et e-mail au responsable du dossier : le
   fonds, le nombre de pièces, dont échues, la première échéance et l'horizon.
3. **Quota** — `ged.quota.depasse` (sans destinataire) ⇒ cloche et e-mail à chaque **associé actif** (`TENANT_ADMIN`) :
   le volume et le quota lisibles (« 20,4 Go »), et que le dépôt n'est pas bloqué.
4. **Intégrité** — `ged.integrite.ecart` ⇒ à qui a demandé la campagne ; campagne périodique (vide) ⇒ aux associés ;
   le nombre de fonds en écart sur les fonds contrôlés et la date ; un **journal rompu** a son propre message.
5. **Destruction** — `ged.destruction.changed` ⇒ un message par état (`PROPOSEE` « à viser », `VISEE`, `REFUSEE`,
   `ACCORDEE` par le client, `ABANDONNEE`, `EXECUTEE` avec le procès-verbal et le nombre de pièces détruites), aux
   destinataires du fait ; `PROPOSEE` (vide) ⇒ aux associés actifs **sauf celui qui propose**.
6. **Destinataires** — un destinataire du fait qui n'est plus membre actif ne reçoit rien ; s'il n'en reste aucun, les
   associés actifs (sauf `par`) reçoivent le message ; aucun associé : rien ne part, journalisé `ALERTE_SANS_DESTINATAIRE`.
7. **Rejeu** — le même fait relu (même `eventId`) ne fait rien partir de plus : un envoi par destinataire et par canal.
8. **Hors contrat et périmé** — un fait hors du contrat (`schemaVersion` inconnue, champ manquant, mal formé ou
   incohérent) ou lu plus de 72 h après son `occurredAt` est ignoré et journalisé, l'offset avance ; une erreur technique
   remonte et le fait est rejoué ; le refus d'un canal pour un destinataire n'arrête pas les autres.
9. **Modèles** — aucun ne porte de lien, de montant ni d'identifiant interne ; la route d'un utilisateur et la route
   directe de service refusent de les faire partir.
10. **Pile `grp-c`** — les cinq faits publiés à la forme exacte de la GED ⇒ e-mails lus dans mailhog et cloches en base,
    aux bons destinataires seulement ; un rejeu ne fait rien partir de plus.

## Contrat annoncé avant le code (2026-12-01)

**Aucun contrat existant ne change.** Les cinq topics sont lus tels que la GED les publie (v1, `schemaVersion` 1) ;
aucune route, aucun topic produit, aucun schéma de `contracts/` ne bouge.

- **Consommateur neuf** : groupe **`notification-alertes-archives`** (variable facultative
  `KAFKA_ALERTES_ARCHIVES_GROUP_ID`), un membre abonné aux cinq topics, supervisé (`/health`).
- **Onze modèles système neufs** (socle, `in-app` et `email`, `fr` et `en`, aucune organisation ne les modifie), tous dans
  `CLES_ADRESSEES_A_UN_MEMBRE` (porte interne seule ; route d'un utilisateur : `422 CHEMIN_D_ENTREE_INADAPTE`) :

  | Clé | Variables |
  |---|---|
  | `archives-original-en-retard` | `fondsNumero`, `sortie`, `retourPrevuLe`, `joursDeRetard` |
  | `archives-echeance-conservation` | `fondsNumero`, `pieces`, `dontEchues`, `premiereEcheance`, `jusquau` |
  | `archives-quota-depasse` | `volume`, `quota` |
  | `archives-integrite-ecart` | `date`, `fondsControles`, `enEcart` |
  | `archives-integrite-journal-rompu` | `date`, `fondsControles`, `enEcart` |
  | `archives-destruction-proposee`, `-visee`, `-refusee`, `-accordee`, `-abandonnee` | `destruction`, `fondsNumero`, `pieces` |
  | `archives-destruction-executee` | `destruction`, `fondsNumero`, `detruites`, `procesVerbal` |

- **Ce que voit le cabinet** : des `Envoi` de module appelant `notification-service` (porte interne), clé d'idempotence
  `archives:<eventId>`, dans la cloche (`GET /api/v1/cloche`) et au journal des envois comme les autres.

## Décisions (contestables)

- **D-1166-1 — Un consommateur dédié, pas la liste `EVENEMENTS_DECLENCHEURS`** que la demande de B nommait : une règle de
  déclenchement est écrite par chaque organisation (AD-19) ; tant qu'un cabinet ne l'a pas écrite, rien ne part. Le patron
  de 1165 (porte interne, modèles système) prévient sans réglage, avec les destinataires de la GED. Module neuf
  `alertes-archives`, un groupe, un membre abonné aux cinq topics (un ordre par cabinet, comme `identity.org.*`). Il ne
  retient rien : l'idempotence est celle de l'`Envoi`.
- **D-1166-2 — Le socle passe le topic à `lire`** (troisième paramètre facultatif de
  `ConsommateurReadModel.lire`) : la lecture d'un fait dépend de son topic, et un fait hors contrat doit être écarté au
  socle (offset qui avance) et non au milieu d'une projection. Ajout seul : les sept consommateurs existants l'ignorent.
- **D-1166-3 — Les destinataires** : ceux du fait, **membres actifs** du cabinet, dans l'ordre du fait ; s'il n'en reste
  aucun (liste vide, ou personnes parties), les **associés actifs** (`TENANT_ADMIN`, triés) — la recommandation de B
  (« l'administrateur du cabinet », « les associés qui visent ») et le choix de 1165 (D-1165-2). Pour une destruction,
  **`par` n'est jamais prévenu** (il vient d'agir), ni dans la liste ni dans le repli.
- **D-1166-4 — Cloche ET e-mail à chaque destinataire** (D-1165-3) ; aucun SMS.
- **D-1166-5 — Onze modèles** : un par fait, deux pour l'intégrité (écart / journal rompu : la gravité n'est pas la même),
  six pour la destruction (un par état : chacun dit qui attend quoi). Le moteur n'a pas de conditionnelle (AD-8).
- **D-1166-6 — Les variables arrivent mises en forme** : dates `JJ/MM/AAAA` (une date `AAAA-MM-JJ` sans fuseau ; un
  instant, `termineeLe`, pris en UTC = heure de Lomé) ; volume et quota en unités binaires, virgule décimale (« 20 Go »,
  « 20,4 Go », « 512 Ko ») comme le quota de la GED (`20 × 1024³`) ; `sortie` composée en français (« la boîte A/1/2 »,
  « une pièce de la boîte A/1/2 », « une boîte non cotée »…) — la langue des envois est `fr` (D-1165-11), les textes `en`
  existent pour le catalogue. Les numéros (`ARC-…`, `DES-…`, `PVD-…`) sont dits tels quels ; aucun identifiant interne
  (ni `dossierId`, ni `boiteId`, ni `pieceId`, ni `campagneId`).
- **D-1166-7 — Idempotence** : la clé `archives:<eventId>` (l'`eventId` déterministe de la GED, unique par topic et par
  identité) ; l'index de l'`Envoi` porte le destinataire et le canal. Un palier de retard suivant a un autre `eventId` :
  il repart (le rappel voulu par D-1123-2).
- **D-1166-8 — Lecture stricte** : `schemaVersion` 1 seulement ; `organisationId` en identifiant Mongo ; `eventId` (en-tête,
  sinon corps) en jeton `[A-Za-z0-9._-]` de 150 signes au plus (la clé d'idempotence l'exige) ; `destinataires` tableau de
  chaînes (1 → 64), 20 au plus ; puis les champs du topic, **avec leur cohérence** : `joursDeRetard ≥ palier`,
  `dontEchues ≤ pieces`, `premiereEcheance ≤ jusquau`, volume **au-dessus** du quota, `enEcart ≤ fonds` et un écart ou un
  journal rompu, `EXECUTEE` avec `procesVerbal` et `detruites` (la GED les pose toujours). Hors contrat : ignoré,
  journalisé, l'offset avance.
- **D-1166-9 — Péremption à 72 h, horloge du système** (D-1165-8, écart de 1165) : le groupe naît en `fromBeginning` ; un
  rejeu complet ferait repartir des retards rentrés et des destructions closes. Le passage de la GED est quotidien.
- **D-1166-10 — Aucun lien** (D-1165-10) : notification ne connaît pas l'adresse du front ; le texte nomme l'écran des
  archives (« les sorties en retard », « les pièces échues », « la campagne de contrôle », « la destruction DES-… »).
- **D-1166-11 — « Money Vibes en est prévenu » (AP-51) n'est pas tenu ici** : le quota dépassé prévient les associés du
  cabinet ; la console lit déjà l'état du quota (`GET /api/v1/admin/archivage`, `depasse`). Un message à l'équipe de
  Money Vibes demanderait des destinataires de plateforme que ce service n'a pas : **nommé** (→ D, titulaire).
- **D-1166-12 — Refus et erreurs** (D-1165-12) : un refus métier d'un envoi est journalisé et n'arrête ni l'autre canal
  ni les autres destinataires ; une erreur technique remonte, le fait est rejoué (les envois faits ne repartent pas).
- **D-1166-13 — Preuve de bout en bout** : pile `grp-c` (notification de la branche, Kafka, MongoDB en jeu de répliques,
  Redis, mailhog) ; les faits sont publiés par le pilote **à la forme exacte** des constructeurs de la GED
  (`faits-du-cabinet.ts`, en-têtes `eventId` et `schemaVersion`, clé `organisationId`) ; la GED n'est pas sur la pile, sa
  production est prouvée par 1123 (pile `grp-b`, faits `SENT`, valides contre leurs schémas). Les membres entrent par des
  faits `identity.*` (patron de 1072 et 1165).

## Persistance et fichiers

Aucune collection neuve, aucune migration. Fichiers (notification, prêté par D) : le module neuf
`src/modules/alertes-archives/`, le contrat lu `src/kafka/evenements-entrants/ged-events.ts`, le domaine pur
`src/domain/alertes-archives/`, le socle des consommateurs (`consommateur-read-model.bootstrap.ts`, D-1166-2), les modèles
(`modeles-systeme.ts`, `catalogue-socle.ts`), la porte interne (`appelants-de-service.ts`), la configuration
(`configuration.ts`, `env.validation.ts`, `.env.example`), `app.module.ts`, les gardes d'inventaire, et la pile de preuve
`scripts/recette/1166/`.

## Livraison (2026-12-01)

prospera-notification-service **#94**, fusionnée en « Rebase and merge » : `63ebc71` (le consommateur, le domaine, les
modèles, les gardes) et `ee1a931` (la pile de preuve et son pilote) sur `dev` ; arbre identique au head poussé `964f10b`
(`git diff` vide). Départ `45fb9e9` ; `origin/dev` n'a pas bougé pendant la story.

| AC | Preuve |
|---|---|
| AC-1 | domaine (`alertes-archives.spec.ts` : fonds, cote, date lisible, jours ; une pièce seule, une boîte non cotée, cote rognée ; paliers 1, 7, 30) ; service (cloche puis e-mail à chaque destinataire actif, variables exactes) ; pile : un e-mail à Kossi seul (un ancien membre nommé ne reçoit rien), objet et corps exacts, 3,9 s après la publication ; sa cloche ; le palier 30 de la même sortie repart (le rappel) |
| AC-2 | domaine (comptes, dates, bornes cohérentes) ; pile : un e-mail à Awa (responsable nommé), « d'ici le …, dont 2 déjà échue(s). La première échéance est le … » |
| AC-3 | domaine (`tailleLisible`, « plus de 20 Go » quand les deux tailles se disent pareil) ; pile : « Quota d'archivage dépassé : 20,4 Go pour 20 Go » à Awa et Yao, pas à l'archiviste ; « le dépôt … n'est pas bloqué » |
| AC-4 | domaine (écart / journal rompu, date UTC) ; pile : campagne périodique au journal rompu ⇒ « Contrôle d'intégrité : journal rompu » aux deux associés, « 1 fonds sont en écart sur 12 » |
| AC-5 | domaine (six états, six modèles, `EXECUTEE` exige procès-verbal et `detruites`) ; pile : `PROPOSEE` par Awa ⇒ « à viser » à Yao seul ; `EXECUTEE` par Kossi ⇒ Awa et Yao, pas Kossi ; la cloche de Yao porte les deux |
| AC-6 | domaine (`destinatairesDeLAlerteArchives` : ordre du fait, partis écartés, repli trié aux associés, `par` jamais, aucun associé ⇒ personne) ; service (`SANS_DESTINATAIRE`) |
| AC-7 | service (même clé rejouée) ; pile : le même fait republié ⇒ toujours un e-mail, deux envois, une cloche |
| AC-8 | domaine (57 formes écartées, motif nommé ; péremption à la milliseconde) ; consommateur (JSON illisible, corps vide, `schemaVersion` 2, le fait d'un topic lu sous un autre : ignorés ; erreur du service propagée) ; service (refus métier compté, les autres partent ; panne technique propagée) ; pile : un fait v2, un fait périmé et un quota sous le seuil ne font rien partir, le témoin publié après eux arrive, le journal nomme `schemaVersion non lue (2)`, `volume qui ne dépasse pas le quota`, `ALERTE_PERIMEE` |
| AC-9 | `alertes-archives.spec.ts` du socle (les 44 textes rendus sans lien, montant, accolade ni identifiant interne ; rendu mot pour mot) ; `porteur-de-secret-contrat.spec.ts` (les onze ferment l'inventaire, adressées à un membre, hors de tout périmètre d'appelant) |
| AC-10 | pile `grp-c`, **pilote 36/36** (`scripts/recette/1166/pilote-1166.mjs`) : onze e-mails en tout, chacun au bon destinataire ; `/health` 200 ; le groupe `notification-alertes-archives` lit les cinq topics |

**Chiffres.** Node 25 (sans Docker) : 109 suites ciblées, 2 501 tests (les 5 suites qui chargent le client Kafka natif
se jouent sous Node 24). **Node 24** (image `verification` de la branche) : unitaires **296/296 suites, 4 666 tests**
(1 ignoré, déjà là) ; e2e **16/20 suites, 229/297** — **identique à `origin/dev` `45fb9e9`** (image `verification` de la
base, même commande : mêmes quatre suites rouges `rail-notification`, `envois`, `appel-de-service`, `health`, 68 tests ;
ticket `TICKET-BACKEND-notification-e2e-rouges.md`, à D). **Mutations 32/32 tuées** sur la logique neuve (domaine et
service : palier, cote rognée, boîte et pièce, bornes des comptes et des dates, quota égal, « plus de », seuils de
`tailleLisible`, écart et journal rompu, campagne sans écart, procès-verbal, `par` oublié ou prévenu, priorité de
l'en-tête, longueur de l'`eventId`, 21 destinataires, péremption à 72 h pile, repli à tous les membres, repli non trié,
partis gardés, doublons, `termineeLe`, statut `ACTIVE`, péremption ignorée, erreur technique avalée, refus relancé,
garde « sans destinataire », variables sans copie) ; 8 formes rendaient un import inutile (`noUnusedLocals`) et ne
compilaient pas : rejouées en variantes qui gardent le symbole (`&& false`, `|| true`), toutes tuées. Lint des fichiers
touchés, `tsc` verts. **Pile `grp-c`** saine (notification, Kafka, MongoDB en jeu de répliques, Redis, mailhog ; images
depuis `git archive` de la branche) ; au démarrage, quelques « Unknown topic or partition » du binding pendant que les
topics naissent (relances du client, sans suite). Verrou pris de 01:38 à 01:55, rendu ; pile descendue avec ses volumes.

### Écarts au contrat, décidés au code

- **D-1166-14 — La garde « aucun secret sur le bus » ne nomme plus `numero` seul** : elle trouvait `fondsNumero: string`
  (le numéro d'un fonds, `ARC-…`) dans le contrat lu. Même leçon que `code` (retiré par STORY-588) : un mot ambigu
  apprend à désactiver la garde. Les numéros de canal restent pris par `telephone`, `phone`, `msisdn`, `whatsapp` et
  `numeroMobile` (nommé) ; contre-preuves ajoutées (`fondsNumero` passe, `numeroDeTelephone` et `numeroMobile` rougissent).
- Aucun autre écart : le module appelant est `notification-service` (la porte interne), comme 1165 l'a établi.

## Nommé, non fait

- Un message à l'équipe de Money Vibes au dépassement d'un quota (D-1166-11).
- Le manifeste `notification` (`manifestes/notification.manifest.ts`, à D) ne liste pas dans `consomme` les topics lus
  depuis 1165 et 1166 (`fiscal.obligation.alerte-echeance`, les cinq `ged.*`) : → D, information.
- Un lien vers l'écran des archives, le jour où notification connaîtra l'adresse du front (D-1166-10).
