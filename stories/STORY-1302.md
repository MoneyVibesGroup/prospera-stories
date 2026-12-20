# STORY-1302 : la relance qui part vraiment, WhatsApp avec repli SMS

Status: code (poste 2) — fiche écrite le 2026-12-20 avant le code ; PR de code recouvrement #5 (`MNV-1302`, base `MNV-1301`) et notification #108, non fusionnées, à intégrer par le poste 1 (après #3, #4).

**Épic :** EPIC-235 (`epics-distributeur-2026-11-13.md`). **Dépôts :** `prospera-recouvrement-service` (module `recouvrement`, sous-dossier `relance/`) et, pour
le contrat d'envoi, `prospera-notification-service` (PR `MNV-1302`, additive). **Dépend de :** STORY-1301 (l'exécuteur de palier, le journal) ; **empilée sur
`MNV-1301`** (PR recouvrement #4, elle-même sur #3 ; aucune n'est fusionnée). **Débloque :** 1303 (une promesse non tenue relance : elle réutilise
`RelanceService`), 1304, 1305. **Hors 1302 :** la promesse, le blocage, la visite, le paiement depuis le dossier, les écrans (D).

**Numérotation des FR.** La liste de l'utilisateur dit « FR-116 » ; dans le PRD, **« Une relance part vraiment » est FR-115** (FR-116 est « Enregistrer un paiement
depuis le Dossier », 1305). 1302 réalise **FR-115 en entier** (sauf ce qui dépend d'autres modules, voir D-1302-12) et, de FR-114, **l'exécution** des paliers `RELANCE` et
`RAPPEL_PREVENTIF` que 1301 n'a fait que consigner.

**Sources :** PRD distributeur FR-115, FR-114, FR-116 (la relance se suspend au paiement partiel : 1305), FR-120 (le bouton « Envoyer maintenant ») ; spine distributeur
AD-16 (« une relance part par `notification` (WhatsApp, repli SMS), s'arrête à l'encaissement confirmé »), AD-9 (faits), AD-21, AD-23 ; manifeste `recouvrement` (C4, C5, C7) ;
spine notification AD-2 (deux chemins d'entrée), AD-3 (clé d'idempotence), AD-6, AD-16 (faits sortants) ; STORY-589 (la route directe), STORY-1188 (patron : le périmètre d'un
appelant et ses modèles) ; STORY-1301 (D-1301-5, -6 : le point d'accroche).

## Pourquoi

À J+1 le dossier atteint son palier, le journal dit « relance douce, à exécuter », et rien ne part. 1302 fait partir le message **vraiment** : par `notification`, jamais
par un fournisseur ; il n'est dit **envoyé** qu'à l'**accusé** de `notification`, jamais à la demande ; WhatsApp d'abord, SMS si WhatsApp échoue ou si le Tiers n'en a pas ; et
quand rien ne part, le dossier **le dit** (motif, canal), au lieu de se taire.

## Décisions retenues par défaut (contestables)

- **D-1302-1 — Une relance est une machine à états, au dépôt `recouvrement_relances`, et le journal du dossier en est le récit.** Une relance = `{ organisationId, dossierId | null,
  creanceId | null, cle, origine (PALIER | MANUELLE | PREVENTIF), palier, auteur, gabarit, canaux (l'ordre prévu), variables, tentatives[], etat }`, unique par `(organisationId, cle)`.
  `etat` : `A_DEMANDER` (créée, aucun envoi demandé encore, ou `notification` injoignable), `EN_ATTENTE_D_ACCUSE` (un envoi est demandé, l'accusé n'est pas arrivé), `ENVOYEE` (un accusé de
  remise a été reçu), `NON_ENVOYEE` (échec final : tous les canaux ont échoué ou été refusés), `ECARTEE` (le dossier n'a plus à être relancé). Une **tentative** = `{ rang, canal
  (`whatsapp` | `sms` | `email`), envoiId, etat (DEMANDEE | ACCUSEE | ECHOUEE | REFUSEE), motif, le }`. La relance est créée **avant** le premier appel à `notification` : une
  panne laisse une trace que la reprise retrouve (D-1302-7).
- **D-1302-2 — Quatre faits neufs au journal du dossier, et ce qu'ils font du statut.** `RELANCE_DEMANDEE` (sans effet : `notification` a accepté la demande ; charge : canal, rang,
  `envoiId`), `RELANCE_ENVOYEE` (déjà au registre ; **`EN_RELANCE` n'est posé qu'ici, à l'accusé**, jamais à la demande ; **non annulable** : un message remis ne se reprend pas),
  `RELANCE_ECHOUEE` (sans effet : un canal a échoué ou a été refusé, avec son motif et le repli prévu), `RELANCE_NON_ENVOYEE` (sans effet : échec final, le dossier ne passe **pas** à
  `EN_RELANCE`, FR-115). Les clés d'idempotence du journal dérivent de celle de la relance (`RELANCE:<cle>:DEMANDEE:<rang>`, `:ENVOYEE`, `:ECHOUEE:<rang>`, `:NON_ENVOYEE`) : un rejeu
  n'écrit rien de plus. Les faits portent l'**auteur de la relance** : la personne pour une relance manuelle, **`SYSTEME:RELANCE`** (auteur système nommé) pour une relance de
  palier.
- **D-1302-3 — L'envoi passe par la route directe de `notification` (`POST /api/v1/service/envois`), sous le jeton de service de `recouvrement-service`.** Le message d'une relance n'est
  pas porteur de secret mais son destinataire n'est connu que de `recouvrement` : même cas que `paiement-service` (le reçu) et `ventes-service` (la relance de facture). **Contrat
  existant, amendé par addition seulement** (PR `MNV-1302` de `prospera-notification-service`) : un appelant `recouvrement-service` dans `PERIMETRE_DES_APPELANTS`, trois clés de modèle système
  `recouvrement-rappel-preventif`, `recouvrement-relance-douce`, `recouvrement-relance-ferme` (SMS, WhatsApp et e-mail, `fr` et `en`), variables `nom`, `montant`, `references`, `retard`,
  `moyens`. La clé du modèle est `recouvrement-<gabarit du palier>` ; l'Organisation édite le texte par ses modèles de `notification` (FR-115 : « le texte est un gabarit modifiable de
  l'Organisation »), **recouvrement ne tient aucun texte**. Un gabarit hors des trois est refusé `GABARIT_INCONNU` avant tout appel.
- **D-1302-4 — Le repli SMS est piloté par `recouvrement`, un canal à la fois.** La route directe n'a pas de chaîne de repli (STORY-589 : « replier, c'est re-rendre »). L'ordre des
  canaux vient du canal du palier **et** du contact : `WHATSAPP_SINON_SMS` → `whatsapp` puis `sms` ; si le contact dit **n'avoir pas WhatsApp** (`aWhatsApp: false`) → `sms` seul ;
  `SMS` et `SMS_PUIS_APPEL` → `sms` ; `EMAIL` → `email`. Un canal sans coordonnée est retiré (pas de téléphone : pas de WhatsApp ni de SMS). Un canal est tenté ; s'il est **refusé**
  à la demande (désabonné, canal absent, hors fenêtre : `notification` répond `ecarte` ou 4xx, avec son motif) ou s'il **échoue** à l'accusé (`notification.envoi.echoue`), la tentative suivante part ;
  plus de canal : `NON_ENVOYEE`, avec le dernier motif. **Jamais deux canaux en même temps** : le repli ne part qu'après l'échec constaté du précédent.
- **D-1302-5 — « Envoyée » = l'accusé de `notification`.** Un consommateur (groupe `recouvrement-service.accuses`, topics `notification.envoi.delivre`, `.lu`, `.echoue` ; manifeste
  `consomme` amendé) rattache l'accusé à la tentative par `envoiId` (les faits d'autres modules sont ignorés : `envoiId` inconnu). `delivre` ou `lu` → tentative `ACCUSEE`, relance
  `ENVOYEE`, `RELANCE_ENVOYEE` au journal (le dossier passe `EN_RELANCE`) ; `echoue` → tentative `ECHOUEE`, `RELANCE_ECHOUEE`, canal suivant ou `NON_ENVOYEE`. Un accusé rejoué ne change rien ;
  un `echoue` tardif après un `delivre` est sans effet (la sortie ne défait pas une remise, comme chez `notification`) ; le `delivre` d'un second canal après un premier accusé n'écrit pas un
  second `RELANCE_ENVOYEE`. Un dossier devenu clos entre-temps garde la relance `ENVOYEE` à son dépôt et n'écrit rien au journal clos.
- **D-1302-6 — Le contact du Tiers est LU d'un port, et son premier adaptateur est saisi au dossier.** Port `AnnuaireDesTiers.contactDe(organisationId, sujet)` → `{ nom, telephone, aWhatsApp, email }` ou
  `null`. **Aucun module publie aujourd'hui le contact d'un Tiers** (`pdv` n'est pas publié) : l'adaptateur est une collection `recouvrement_contacts` (par `(organisationId, genre, id)` du sujet),
  que remplit `PUT /dossiers/{id}/contact` (droit `dossier:traiter`, portée d'écriture, un `CONTACT_RENSEIGNE` au journal **sans** coordonnée dans la charge) et que le jour venu un
  consommateur de `pdv` remplira aussi. Le téléphone est normalisé en `+<indicatif><numéro>` (8 à 15 chiffres) ; `GET /dossiers/{id}/contact` le rend **masqué**. Sans contact, une relance
  automatique est `NON_ENVOYEE` avec le motif `CONTACT_ABSENT` (visible, jamais silencieuse) et une relance à la main est refusée `422 CONTACT_ABSENT` avec la phrase qui dit quoi saisir.
- **D-1302-7 — Idempotence et reprise.** Clé d'une relance : `PALIER:<code>` (palier), `MANUELLE:<Idempotency-Key>` (manuelle), `PREVENTIF:<creanceId>` (rappel préventif : **un seul par Créance**,
  FR-114). Le dépôt n'accepte qu'une relance par clé : un second appel rend la même. Chez `notification`, la `cleIdempotence` est `recouvrement-<dossier|creance>-<cle>-<rang>` : un réessai
  de la **même tentative** ne renvoie jamais deux fois le même message (AD-3), et une tentative de repli a son propre rang. **La reprise** (`RelanceService.reprendre`, rejouée à chaque
  balayage et par `POST /dossiers/balayage`) fait trois choses : (a) relit les `PALIER_ATTEINT` de mode AUTO dont `execution.etat = A_EXECUTER`, d'action `RELANCE`/`RAPPEL_PREVENTIF`, **sans
  relance au dépôt** (la panne entre l'écriture du palier et la création de la relance) et les exécute ; (b) reprend les relances `A_DEMANDER` (notification était injoignable) ; (c) **clôt par l'échec**
  `ACCUSE_ABSENT` les relances `EN_ATTENTE_D_ACCUSE` restées sans accusé au-delà du délai (24 h par défaut, `RELANCE_DELAI_ACCUSE_MS`), avec **un `RELANCE_NON_ENVOYEE` visible** ; **aucun repli
  sur un silence** (WhatsApp peut encore remettre : le repli doublerait le message, Q-PO-1302-2) ; un accusé `delivre` qui arrive après coup écrit tout de même `RELANCE_ENVOYEE`.
- **D-1302-8 — Une relance part seulement si le dossier est à relancer.** Statut `OUVERT` ou `EN_RELANCE`, dossier ouvert, Créance due : sinon la relance de palier est `ECARTEE` (motif
  `DOSSIER_NON_A_RELANCER`, le statut dit lequel) et la manuelle refusée `409 DOSSIER_NON_RELANCABLE` (promesse en cours, visite planifiée, contentieux : un acte les attend ; clos :
  `DOSSIER_CLOS`). La relance s'arrête ainsi à l'encaissement : un dossier soldé est clos (1300), et une relance en attente d'accusé qui se voit clore n'écrit rien de plus.
- **D-1302-9 — La relance à la main** : `POST /dossiers/{id}/relances` `{ gabarit? }` (droit **`recouvrement:relance:envoyer`**, portée d'écriture, en-tête `Idempotency-Key`), auteur = la
  personne ; le gabarit par défaut est celui du palier atteint du dossier (sinon `relance-douce`). Réponse **`202`** `{ relanceId, cle, etat, canaux }` : jamais « envoyée » à ce stade (le bouton
  « Envoyer maintenant » de la file, désormais `disponible: true`, dit « demandée », puis le journal dit « envoyée » à l'accusé). Sans `notification` configurée : `409 NOTIFICATION_NON_INSTALLEE`
  (FR-115 : « le bouton est non installé ; aucune relance n'est journalisée comme envoyée » : rien n'est écrit au journal). `GET /dossiers/{id}/relances` rend les relances du dossier avec leurs
  tentatives (canal, état, motif, jamais le numéro) pour que **l'échec final soit visible**.
- **D-1302-10 — Le rappel préventif (J−3) part de la Créance, sans dossier.** Un palier `RAPPEL_PREVENTIF` à délai ≤ 0 n'ouvre aucun dossier (D-1301-4) : le passage de reprise cherche
  les Créances **dues, non rattachées**, dont le retard est entre le délai du palier et 0, et leur envoie le message (`PREVENTIF:<creanceId>`, **un seul par Créance**, jamais si payée : une Créance
  soldée n'est plus « due »). Sa trace est la relance au dépôt (`dossierId: null`), **aucun** événement de journal (il n'y a pas de dossier). Le contact se lit par le tiers de la Créance.
- **D-1302-11 — Les variables du gabarit, nommées, et ce qui n'est pas servi.** `nom` (le contact), `montant` (le reste dû du dossier ou de la Créance, avec sa devise ; 0 décimale en XOF/XAF),
  `references` (les cinq premières références de Créance, « +N autres »), `retard` (jours), `moyens` (les moyens de paiement de l'Organisation). **`moyens` n'est pas servi** : le lien de paiement
  (PI-SPI, FedaPay) et les coordonnées de virement appartiennent à `paiement`, qui ne les publie pas ; le texte du modèle dit « pour régler, contactez-nous » quand `moyens` est vide, et la réponse
  de `GET …/relances` porte `nonServi: ['MOYENS_DE_PAIEMENT']`.
- **D-1302-12 — Ce que 1302 ne fait pas de FR-115.** Le **lien de paiement** dans le message (D-1302-11), la **mise en demeure** (palier `DIRECTION`, À VALIDER, 1304), le **message de blocage notifié** (1304),
  l'**appel** de `SMS_PUIS_APPEL` (aucun canal d'appel : le SMS part, et la relance le dit : `nonServi: ['APPEL']`), la **suspension de la relance par un paiement partiel** (1305, qui sait le paiement). Nommés dans les réponses.
- **D-1302-13 — Droits, portée, organisation.** L'organisation vient du jeton ; la portée de lecture et d'écriture est celle de 1300 (échec fermé, `404` hors portée). `POST …/relances` :
  `recouvrement:relance:envoyer` ; `PUT …/contact` : `recouvrement:dossier:traiter` ; `GET …/relances` et `GET …/contact` : l'un des trois droits de lecture du module. L'exécuteur de palier et
  le consommateur d'accusés n'ont pas d'utilisateur : l'organisation vient du palier consigné ou de l'accusé (`orgId`), jamais d'un paramètre.
- **D-1302-14 — Configuration et manifeste.** `NOTIFICATION_SERVICE_URL`, `NOTIFICATION_JETON_DE_SERVICE`, `NOTIFICATION_DELAI_MS` (3 s), `RELANCE_DELAI_ACCUSE_MS` (24 h), `KAFKA_ACCUSES_GROUP_ID`
  (`recouvrement-service.accuses`). Sans URL ou jeton : `NON_INSTALLEE`. Manifeste `recouvrement` amendé **à la source** (`consomme` : `notification.envoi.delivre`, `.lu`, `.echoue`), copié à
  l'octet, empreinte et commit mis à jour. **Collections neuves** : `recouvrement_relances`, `recouvrement_contacts`. **Aucun fait publié**, aucun droit neuf.

## ⚠ Contrats (annoncés avant le code)

**`prospera-recouvrement-service`** (`/api/v1/recouvrement`) :

- `POST /dossiers/{id}/relances` `{ gabarit?: 'rappel-preventif' | 'relance-douce' | 'relance-ferme' }` + `Idempotency-Key` → `202 { relanceId, cle, etat, canaux }` ; `404 DOSSIER_INTROUVABLE` ;
  `409 DOSSIER_CLOS | DOSSIER_NON_RELANCABLE | NOTIFICATION_NON_INSTALLEE` ; `422 CONTACT_ABSENT | GABARIT_INCONNU`. Droit `recouvrement:relance:envoyer`.
- `GET /dossiers/{id}/relances` → `{ relances: [{ relanceId, cle, origine, palier, gabarit, auteur, etat, tentatives: [{ rang, canal, etat, motif, le }], nonServi }] }`.
- `PUT /dossiers/{id}/contact` `{ nom, telephone?, aWhatsApp?, email? }` → `200 { nom, telephone (masqué), aWhatsApp, email (masqué) }` ; `GET /dossiers/{id}/contact` (`404 CONTACT_ABSENT`).
- `POST /dossiers/balayage` → `{ examinees, ouvertes, rattachees, paliersConsignes, relances: { reprises, preventives } }`.
- Faits de journal neufs : `RELANCE_DEMANDEE`, `RELANCE_ECHOUEE`, `RELANCE_NON_ENVOYEE`, `CONTACT_RENSEIGNE` ; `RELANCE_ENVOYEE` devient non annulable et n'est écrit **qu'à l'accusé**.
- **Consomme** `notification.envoi.delivre`, `notification.envoi.lu`, `notification.envoi.echoue` (charge : `{ eventId, occurredAt, orgId, envoiId, canal, statut, codeErreur? }`). **Ne publie rien.**
  Collections neuves : `recouvrement_relances`, `recouvrement_contacts`. Configuration : voir D-1302-14.
- `GET /file-du-jour` : le bouton `ENVOYER_MAINTENANT` est `disponible: true` (il appelle `POST …/relances`) ; `MODIFIER_LE_MESSAGE` reste `disponible: false` (le texte se modifie dans les modèles de `notification`).

**`prospera-notification-service`** (PR `MNV-1302`, additive, aucun renommage) : appelant de service **`recouvrement-service`** (jeton à poser dans `JETONS_DE_SERVICE`) ; trois clés de modèle
système (`recouvrement-rappel-preventif`, `recouvrement-relance-douce`, `recouvrement-relance-ferme`) en `sms`, `whatsapp`, `email`, `fr` et `en` ; variables `nom`, `montant`, `references`,
`retard`, `moyens`. **Aucune route neuve, aucun topic neuf** (les accusés sont déjà publiés).

- **→ poste 1 / exploitation** : un jeton de service pour `recouvrement-service` dans `JETONS_DE_SERVICE` de `notification` ; **faire approuver les modèles WhatsApp** auprès du fournisseur (capacité
  `approbationModeleRequise`) avant tout envoi réel ; `NOTIFICATION_SERVICE_URL` et `NOTIFICATION_JETON_DE_SERVICE` dans `recouvrement-service`.
- **→ 1303** : `RelanceService.relancerALaMain` / `relancerDepuisUnPalier` pour « une promesse non tenue relance » ; le dossier repasse `EN_RELANCE` à l'accusé de cette relance.
- **→ D (écrans)** : « Envoyer maintenant » → `POST …/relances` (202 « demandée »), la fiche du dossier lit `GET …/relances` (échec final visible) ; « contact du tiers » → `PUT|GET …/contact`.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1302-1** — d'où vient le contact (téléphone, WhatsApp, e-mail) du Tiers ? Défaut : **saisi au dossier** jusqu'à ce que `pdv` le publie ; sans contact, la relance échoue visiblement.
- **Q-PO-1302-2** — un envoi sans accusé après 24 h : échec visible (`ACCUSE_ABSENT`), **pas de repli SMS** (WhatsApp peut encore remettre : on évite le doublon). Défaut : cela.
- **Q-PO-1302-3** — `SMS_PUIS_APPEL` : l'appel n'existe pas encore ; le SMS part, l'appel est dit non servi. Défaut : cela.
- **Q-PO-1302-4** — relance à la main refusée quand une promesse est en cours, une visite planifiée ou le dossier en contentieux. Défaut : cela.
- **Q-PO-1302-5** — le lien de paiement et les coordonnées de virement ne sont pas dans le message tant que `paiement` ne les publie pas (le texte dit « contactez-nous »). Défaut : cela.
- **Q-PO-1302-6** — un refus de `notification` (désabonné, canal absent, hors fenêtre) fait passer au canal suivant ; une relance de recouvrement est transactionnelle (FR-N50). Défaut : cela.
- **Q-PO-1302-7** — le rappel préventif part de la Créance sans dossier, sa trace est au seul dépôt des relances. Défaut : cela.

## Critères d'acceptation

- **AC-1 (accusé)** : une demande acceptée n'écrit **pas** `RELANCE_ENVOYEE` ni `EN_RELANCE` ; l'accusé `delivre` ou `lu` l'écrit, une fois (rejeu : rien) ; un accusé d'un autre module est ignoré.
- **AC-2 (repli)** : WhatsApp échoue (accusé `echoue` ou refus à la demande) → le SMS part, au rang suivant, avec sa propre clé d'idempotence ; pas de WhatsApp (`aWhatsApp: false`) → SMS seul ; plus de canal →
  `NON_ENVOYEE` visible avec le dernier motif, **sans** `EN_RELANCE` ; jamais deux canaux en même temps.
- **AC-3 (palier)** : un palier AUTO de `RELANCE` envoie **une** relance (clé `PALIER:<code>`), jamais en À VALIDER ; rejouer le balayage n'en renvoie aucune ; l'auteur est `SYSTEME:RELANCE`.
- **AC-4 (reprise)** : un `PALIER_ATTEINT` `A_EXECUTER` sans relance est exécuté ; une relance `A_DEMANDER` est reprise ; sans accusé après le délai : `ACCUSE_ABSENT`, sans repli ; aucune reprise ne renvoie un message déjà demandé.
- **AC-5 (garde)** : dossier clos, promesse en cours, visite planifiée, contentieux : pas de relance (palier : `ECARTEE` ; main : `409`) ; sans contact : `CONTACT_ABSENT` ; sans `notification` configurée : `NON_INSTALLEE`, rien au journal comme envoyé.
- **AC-6 (manuelle)** : `202`, auteur = la personne, droit `relance:envoyer`, portée d'écriture, `Idempotency-Key` ; `GET …/relances` montre tentatives et échec ; le numéro n'apparaît jamais en clair.
- **AC-7 (préventif)** : une Créance due, non rattachée, à J−3 reçoit un seul rappel ; une Créance soldée ou rattachée non ; un second passage n'en envoie pas.
- **AC-8 (variables)** : montant, références (cinq et « +N »), retard, nom ; `moyens` vide dit son absence (`nonServi`).

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, tests unitaires (règles pures, service avec dépôts, passerelle et annuaire en mémoire, passerelle HTTP avec un `fetch` doublé, lecture des accusés, contrôleurs par HTTP avec les vraies
gardes), **contrat du dépôt des relances et de l'annuaire** joués sur les copies en mémoire, **mutations rouges** sur les règles neuves ; côté `notification`, ses suites de modèles et de périmètre
et leurs mutations. **À prouver sur le poste 1** : `docker compose up`, `test:int` sur vrai MongoDB (index unique des relances, remplacement à version), 2 suites Kafka, un **envoi réel** par `notification`
(WhatsApp approuvé, SMS), le consommateur d'accusés sur Kafka, le jeton de service.

## Livraison (poste 2)

PR de code : **prospera-recouvrement-service #5** (`MNV-1302`, tête `b791e79`, **base `MNV-1301`**), non fusionnée, « à rebaser sur `dev` après la fusion de #3 puis #4 » ; **prospera-notification-service #108** (`MNV-1302`, tête `b57f85a`, base `dev`, additive : trois modèles système et le périmètre de `recouvrement-service`). PR de docs de la fiche : #1654.

- **Écarts à la fiche** : `RELANCE_ENVOYEE` reste annulable (des tests de 1300 s'en servent) ; la reprise n'étend pas la réponse de `POST /dossiers/balayage` : route séparée `POST /api/v1/recouvrement/relances/reprise` (droit `regle:definir`, rend `{reprises, closes, preventives}`) que le minuteur appelle aussi ; `moyens` est une phrase entière (« Pour régler, contactez-nous. ») ; variables du rappel `nom, montant, references, echeance, moyens`, des relances `nom, montant, references, retard, moyens` ; `dossierModifiable` et `dansLaPortee` de `DossiersService` deviennent publics ; FR-115 du PRD (la liste disait FR-116, qui est le paiement depuis le dossier, 1305).
- **Fichiers communs touchés** : `recouvrement.module.ts` (relances, contact, accusés, `EXECUTEURS_DE_PALIER` en factory), `regles.ts` (4 faits sans effet de statut), `balayage-des-dossiers.service.ts` (reprise et rappel préventif), `depot-des-dossiers` (`echeanceDepuisLe`), `file.ts` (`ENVOYER_MAINTENANT` disponible), `config` (notification, groupe d'accusés, délai d'accusé), manifeste `recouvrement` (+ 3 topics `notification.envoi.*`, recopié à l'octet, sha256 `9e5bf49a…`).
- **Prouvé sans Docker** : `eslint --max-warnings 0`, `tsc --noEmit`, `nest build` verts ; jest 53 suites vertes sur 56 (632 tests, dont les 2 suites Kafka `app.module.invariant` et `app-cablage.invariant` rouges aussi sur `dev`) ; neufs : règles pures, service (palier, repli SMS, reprise a/b/c, manuelle, rappel), passerelle HTTP doublée, lecture des accusés, contrats du dépôt des relances et de l'annuaire sur copies en mémoire, HTTP avec les vraies gardes. **Mutations : 26 sur 26 tuées** (repli et canaux, appel non servi, canal sans coordonnée, accusé déjà reçu, échec tardif, fenêtre du rappel, mapping des statuts, statut incohérent, droits, masque du contact, portée en écriture, clé du journal) ; deux ont d'abord survécu (clé du journal, portée) : tests renforcés. Notification : eslint, 4518 tests verts (8 suites Kafka rouges aussi sur dev).
- **Reste au poste 1** : `docker compose up` ; `npm run test:int` (`test/integration/relances.int-spec.ts`, non joué) ; 2 suites Kafka et le consommateur d'accusés sur un vrai broker (`KAFKA_ACCUSES_GROUP_ID`) ; fusion de notification #108 avant ; jeton `recouvrement-service` dans `JETONS_DE_SERVICE` de notification, `NOTIFICATION_SERVICE_URL` et `NOTIFICATION_JETON_DE_SERVICE` côté recouvrement ; un envoi réel WhatsApp puis SMS ; gabarits WhatsApp à faire approuver chez le fournisseur ; fusion dans l'ordre #3, #4, #5.
- **Pour 1303 → 1305** (base `MNV-1302`) : **1303** une promesse non tenue relance par `RelanceService.relancerDepuisUnPalier` (clé `PALIER:<code>`) ou `relancerALaMain` ; **1304** exécuteur de `BLOCAGE_CREDIT` / `ALERTE_DIRECTION` dans `EXECUTEURS_DE_PALIER` (aujourd'hui `[ExecuteurDeRelance]`, ajouter à la factory) ; **1305** `PAIEMENT_ENREGISTRE` au registre ; le contact du Tiers (`recouvrement_contacts`) est saisi par `PUT /dossiers/{id}/contact`.
