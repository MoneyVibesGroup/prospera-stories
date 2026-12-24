# STORY-1199 : Le registre des consentements (FR-27)

Status: done — livrée le 2026-12-09 (plateforme #55 (dev 02fa2a0, contrats-agent-v1.10), agent #14 (dev fdd23f3, agent-0.12.0), centrale #15 (dev 47b5ebd), paiement #138 (dev 6954331), auth #71 (dev 7d4d3c1)) ; fiche écrite juste avant de coder (lot 8, n° 33 de B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2,
ligne 33 ; identifiant réservé par le plan).

> **Amendée le 2026-12-24 par STORY-1345 :** la signature d'un abonnement n'écrit plus aucune ligne de consentement. Le point 6
> des critères et D-1199-10 ne valent plus que pour le DG et les clauses.

**Épic :** EPIC-157 (consentements et indicateurs de niveau 0) · FR-27 · FR-35 · AD-13 (les consentements vivent sur
l'instance ; Money Vibes n'en a qu'une copie signée), AD-4 (le registre dans l'état de confiance), AD-22 (le DG enregistré,
transmis par l'état voulu), AD-37 (la commande revérifiée par l'agent), AD-36 (l'exécuteur applique, le contact parle), AD-17
(`abonnement.contrat.signe` de `paiement-service`), AD-35 (la centrale garde la copie pour le fichier de rétablissement)
**Dépôts :** `prospera-plateforme` (part « moteur » : `contrats/agent/`, `contrats/etat-voulu.schema.json` ; étiquette neuve
`contrats-agent-v1.10`, ajouts seuls), `agent-instance` (0.12.0, dossier `src/consentements/`), `centrale-service`,
`prospera-paiement-service` (le fait `paiement.abonnement.contrat.signe@1`), `auth-service` (rendu par D le 09/12, `dev`
`2a026ab` : la route interne qui pose le DG), `platform-catalog-service` (recopie du manifeste `paiement` 1.7.0)
**Points :** 8 · **Dépend de :** STORY-1134 (n° 16 du lot 7 de B : l'état de confiance, l'horloge scellée ; livrée),
STORY-1198 (la commande revérifiée par l'agent, D-1198-2 et 3 ; livrée), STORY-938 (le droit `instance:consentement:donner`
et la garde `CONSENTEMENT_RESERVE_AU_DG` d'`auth-service` ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 33) et §1.3 ; `epics-moteur-installation-2026-11-11.md` (EPIC-157) ; PRD moteur FR-27,
FR-35 ; spine du moteur AD-13, AD-4, AD-22, AD-17. Code relu sur `origin/dev` : agent `c6f8fff` (`src/executeur/main.ts`,
`confiance.ts`, `magasin.ts`, `depot.ts`, `appliquer.ts`, `relais.ts`, `kafka.ts`, `src/support/support.ts`, `jeton.ts`,
`src/contact/contact.ts`), plateforme `de06d16` (`contrats/etat-voulu.schema.json`, `contrats/agent/*`), centrale `883ae42`
(`src/http.ts`, `emetteur.ts`, `registre.ts`), paiement `9781827` (`application/abonnements/*`, `traces-d-abonnement.ts`),
auth `2a026ab` (`common/rbac/droit-de-consentir.ts`, `modules/naissance/*`, `organization.schema.ts`).

---

## Pourquoi

Aucune donnée d'un client ne sort vers l'apprentissage de Money Vibes sans un consentement en vigueur (FR-27, EPIC-158 en
aval). Le registre dit, finalité par finalité, ce que le dirigeant a consenti ; il vit sur l'instance, ne recule jamais, et
Money Vibes n'en garde qu'une copie signée.

## Ce qui existait déjà (relu avant la fiche)

- **auth-service** : le droit `instance:consentement:donner` existe et **voyage dans le jeton** ; la garde
  `CONSENTEMENT_RESERVE_AU_DG` refuse à tout autre que le DG d'attribuer ce droit (STORY-938, `exigerLeDGPourConsentir`) ;
  le champ `dirigeantId` de l'organisation existe (« posé par le moteur ») mais **rien ne le pose** : le fondateur en tient
  lieu.
- **plateforme** : l'état voulu porte déjà `dgEnregistre.utilisateurId` (facultatif, jamais émis) ; la matrice de confiance a
  l'opération `EXPORT_APPRENTISSAGE`. Aucun registre, aucun vocabulaire de finalités, aucune clause.
- **agent** : la commande revérifiée (1198 : `jeton.ts`, `verificateurDepuis`) ; le magasin n'est jamais réécrit par une
  restauration (1197) ; aucune file d'export (EPIC-158).
- **paiement** : l'engagement d'un abonnement publie `paiement.abonnement.engage` ; aucune clause de consentement.
- **centrale** : rien des consentements ; l'état voulu n'émet pas `dgEnregistre`.

## Contrat annoncé avant le code (2026-12-09, « ⚠ Contrats » du journal de B)

- **prospera-plateforme**, étiquette **`contrats-agent-v1.10`**, ajouts seuls :
  - `contrats/agent/consentements.json` (neuf) : le **vocabulaire fermé et versionné des finalités** (version `1`), les
    niveaux permis par finalité, le droit, les commandes, les refus, les événements du journal, la file d'export, les cas
    que l'agent rejoue.
  - `contrats/agent/commande-consentement.schema.json` (neuf, `commande-consentement@1`) : `{ id, type, jeton, finalite?,
    niveau?, designe?, referenceEcrit?, deposeeLe }`, `type` ∈ `CONSENTEMENT_DONNER`, `CONSENTEMENT_RETIRER`,
    `DESIGNATION_AJOUTER`, `DESIGNATION_RETIRER`.
  - `contrats/agent/registre-consentements.schema.json` (neuf, `registre-consentements@1`) : la copie complète du registre
    (rang, empreinte chaînée, organisations, lignes, désignations), signée ES256 par l'identité de l'instance
    (`prospera-registre-consentements+jws`).
  - `contrats/etat-voulu.schema.json` : `contratClient` facultatif (`organisationId`, `reference`, `signeLe`, `clauses[]` :
    `finalite`, `niveauMax`, `reference`) à côté de `dgEnregistre`.
  - `contrats/agent/contact-requete.schema.json` : `registreConsentements` facultatif (le JWS de la copie) ;
    `contrats/agent/contact.openapi.json` 1.8.0 : routes d'opérateur `PUT …/instances/{instanceId}/contrat-client` et
    `GET …/instances/{instanceId}/consentements` ; `contrats/agent/agent-executeur.openapi.json` 1.8.0 : `GET /consentements`.
- **agent-instance 0.12.0** : copie `v1.10` ; `src/consentements/` ; journal `CONSENTEMENT_*`, `DESIGNATION_*`,
  `FILE_EXPORT_VIDEE`. **centrale-service** : copie `v1.10` ; la copie gardée ; le contrat client à l'état voulu.
- **prospera-paiement-service** : fait neuf **`paiement.abonnement.contrat.signe@1`** (schéma
  `contrat/schemas/paiement.abonnement.contrat.signe.json`), publié dans la transaction de l'engagement quand le corps porte
  `consentements` (`signataireUtilisateurId`, `referenceContrat`, `clauses[]`) ; manifeste `paiement` **1.6.0 → 1.7.0**
  (C5, un ajout ; lu par l'agent de la plateforme) ; recopie au catalogue dans cette story. **Fichiers communs** : le
  manifeste (docs) et le schéma neuf.
- **auth-service** : route interne **`PUT /api/v1/interne/organisations/{organisationId}/dirigeant`** (`{ utilisateurId }`,
  jeton du moteur seul, idempotente) ; aucun droit neuf, aucun module neuf (module `naissance`).
- **A** : rien à générer maintenant (l'écran « consentement du DG et registre » de la coque lira `GET /consentements` ; la
  console lira la copie par `GET …/consentements`). **C** : rien. **D** : rien.

## Ce qui doit être vrai à la fin

1. **Seul le DG enregistré** (l'identité que l'état voulu transmet, `dgEnregistre`) ou la personne qu'il **désigne par écrit**
   (désignation rangée au registre avec la référence de l'écrit) modifie le registre ; tout autre jeton, même porteur du droit,
   est refusé **`CONSENTEMENT_RESERVE_AU_DG`** ; le jeton est revérifié par l'agent (RS256, `exp`, droit
   `instance:consentement:donner`) ; sans clé de vérification, rien ne change (inerte).
2. **Aucun consentement sans contrat signé portant la clause** : un don dont la finalité n'est pas une clause du contrat client
   (ou dont le niveau dépasse celui de la clause) est refusé `CLAUSE_ABSENTE` ; une finalité hors vocabulaire,
   `FINALITE_INCONNUE`.
3. Le registre est dans l'**état de confiance** : sa tête (rang, empreinte chaînée) entre dans l'empreinte du contact ; une
   restauration ne le fait pas reculer ; un retrait tient.
4. **Une copie signée est jointe au contact à chaque changement**, retrait compris, jusqu'à ce qu'un contact abouti l'ait
   portée ; la centrale la vérifie (identité mTLS de l'instance) et la garde, sans jamais reculer.
5. **Un retrait vide la file d'export de la finalité avant d'être écrit** (`FILE_EXPORT_VIDEE` précède `CONSENTEMENT_RETIRE`
   au journal) ; si la file ne se vide pas, le retrait attend et se rejoue.
6. **Plateforme** : l'agent de la plateforme écrit au registre, à la signature, une ligne de niveau 3 par clause du fait
   `paiement.abonnement.contrat.signe@1` ; elles se retirent comme les autres.
7. `auth-service` pose le DG enregistré d'une organisation sur l'ordre du moteur.
8. Chaque don, retrait, désignation et refus va au journal chaîné ; le client le lit (`GET /consentements`).

## Décisions retenues par défaut (contestables)

- **D-1199-1 — Où** : agent `src/consentements/registre.ts` (pur : vocabulaire, jugement d'une commande, application,
  empreinte chaînée) et `consentements.ts` (le tour de l'exécuteur, la file d'export, la copie) ; le contact signe et joint la
  copie ; centrale `src/consentements.ts` ; paiement : l'engagement ; auth : module `naissance`.
- **D-1199-2 — Le vocabulaire v1** : `correction-des-erreurs` (niveaux 1 et 2 : l'échantillon des erreurs de l'IA, FR-28 ;
  l'accès encadré, FR-29), `apprentissage-commun` (niveau 3, FR-30, AD-19), `agregats-de-mesure` (niveau 3, AD-48). Fermé :
  une finalité neuve est une version neuve du contrat. Question au PO (journal), choix appliqué en attendant.
- **D-1199-3 — La commande** : comme 1198 (D-1198-2), le corps est celui que la partie A déposera (AD-37) ; d'ici là elle entre
  par l'échange (`<echange>/commandes/consentement-<id>.json`) ; jouée une fois (`DEJA_TRAITEE`) ; jeton revérifié par le
  vérificateur de 1198 avec le droit `instance:consentement:donner`.
- **D-1199-4 — Qui** : l'organisation est celle du jeton (`org`) ; le DG de cette organisation est `dgEnregistre` de l'état
  voulu (sur site, l'organisation de `contratClient`) ou le signataire du contrat d'abonnement (plateforme) ; une
  désignation (`DESIGNATION_AJOUTER`, DG seul, `referenceEcrit` obligatoire) fait du désigné un auteur possible jusqu'à son
  retrait. Sans DG connu pour l'organisation : `DG_NON_ENREGISTRE`. Le jeton n'entre jamais au journal (seulement `sub`).
- **D-1199-5 — La clause** : sur site, les clauses du contrat client viennent de l'état voulu signé (`contratClient`, posé par
  Money Vibes à la signature) ; sur la plateforme, du fait `contrat.signe`. Une ligne porte la référence de la clause et du
  contrat. Redonner au même niveau : `DEJA_EN_VIGUEUR` (aucun changement) ; à un autre niveau : la ligne change (rang + 1).
- **D-1199-6 — La file d'export** : `<echange>/exports/<finalite>/` (le contact l'enverra, EPIC-158) ; un retrait efface tous
  ses fichiers, vérifie qu'elle est vide, journalise `FILE_EXPORT_VIDEE` (nombre retiré), puis écrit le retrait ; sinon
  `RETRAIT_EN_ATTENTE` (`FILE_NON_VIDEE`), la commande reste déposée et se rejoue au tour suivant.
- **D-1199-7 — L'état de confiance** : le registre est au magasin (`registreConsentements`), jamais réécrit par une
  restauration ; sa tête `{ rang, empreinte }` entre dans `resumeDeConfiance` ; empreinte = sha256(précédente ‖ JCS du
  registre sans empreinte).
- **D-1199-8 — La copie signée** : l'exécuteur écrit la copie complète (`<echange>/registre/copie.json`) à chaque changement ; le
  **contact la signe** (ES256, clé d'identité de l'instance, `prospera-registre-consentements+jws`) et la joint
  (`registreConsentements`) à chaque contact jusqu'à ce qu'un contact abouti l'ait portée (`envoyee.json`). Sans identité
  (simulation HTTP), rien n'est joint : une copie non signée ne part jamais.
- **D-1199-9 — La centrale** : vérifie la signature par la clé du certificat client du contact (mTLS), la forme, l'instance ;
  garde toute copie (jamais effacée) ; la plus haute fait foi ; un rang plus bas, ou le même rang d'une autre empreinte, est
  gardé à part et journalisé `REGISTRE_EN_RECUL` / `REGISTRE_DIVERGENT` ; jamais un refus du contact (l'état voulu part). Route
  d'opérateur de simulation `PUT …/contrat-client` (le DG enregistré et les clauses, émis à l'état voulu seulement s'ils sont
  posés : les vecteurs d'avant restent à l'octet) et `GET …/consentements`.
- **D-1199-10 — La plateforme** : l'agent de la plateforme (relais configuré) consomme aussi
  `paiement.abonnement.contrat.signe` (dédoublonné par `eventId`, jamais relayé à la centrale) et écrit une ligne de niveau 3
  par clause connue du vocabulaire (une clause hors vocabulaire est journalisée `CLAUSE_HORS_VOCABULAIRE`, jamais écrite) ;
  le signataire devient le DG enregistré de l'organisation abonnée.
- **D-1199-11 — paiement** : `consentements` facultatif à l'engagement (`signataireUtilisateurId`, `referenceContrat`,
  `clauses[]` de `{ finalite, reference }`), gardé au contrat ; le fait part dans la même transaction que l'engagement, keyé
  sur Money Vibes comme lui ; sans `consentements`, rien ne change (aucun fait).
- **D-1199-12 — auth** : `PUT /api/v1/interne/organisations/{organisationId}/dirigeant`, jeton du moteur seul (garde de la
  naissance) ; l'utilisateur doit être membre actif de l'organisation (`422 DIRIGEANT_HORS_ORGANISATION`) ; organisation
  inconnue `404 ORGANISATION_INCONNUE` ; idempotente (`200`, `change: false`). L'appelant (la partie A, sur l'état voulu
  appliqué) est nommé pour plus tard. La garde des comptes Money Vibes (demande de 1198) n'est pas touchée.
- **D-1199-13 — La preuve** : tests des six dépôts, mutation sur la logique neuve, et **une copie réelle** : le vrai contact
  signe par sa vraie identité, le vrai serveur mTLS de la centrale la vérifie et la garde. Pas de pile Docker : aucun module
  Nest, aucune dépendance, aucun Dockerfile ne change.

## Nommé pour plus tard

- La route `POST /api/instance/v1/commandes` (partie A) et son fait ; l'appel de la route `dirigeant` d'auth par la partie A.
  Placé le 23/12 : critère de la story du premier distributeur en service, groupe B (`stories/STORY-1316.md`).
- La garde de lecture du compte de service IA (`CONSENTEMENT_ABSENT`, EPIC-158) et l'envoi de la file d'export.
- Une clause retirée par un avenant du contrat : le retrait automatique de la ligne.
- Les écrans : coque (consentement du DG et registre), console (lecture du registre).

## Livraison (2026-12-09)

- **plateforme #55** (`dev` **`02fa2a0`**, `headRefOid` `f6758e2`, étiquette **`contrats-agent-v1.10`** posée sur le SHA
  fusionné) : `consentements.json` (vocabulaire v1, refus, journal, file d'export, copie, plateforme, 12 cas),
  `commande-consentement@1`, `registre-consentements@1`, contact 1.8.0 (`registreConsentements`, `PUT …/contrat-client`,
  `GET …/consentements`), exécuteur 1.8.0 (`GET /consentements`), `contratClient` facultatif à l'état voulu.
- **agent #14** (`dev` **`fdd23f3`**, `headRefOid` `235c782`, **`agent-0.12.0`**) : copie `v1.10` ; `src/consentements/`
  (`registre.ts` pur, `consentements.ts`) ; la copie signée par le contact (identité mTLS) ; tête dans l'état de confiance ;
  le relais de la plateforme lit `paiement.abonnement.contrat.signe`.
- **centrale #15** (`dev` **`47b5ebd`**, `headRefOid` `28550d6`) : copie `v1.10` ; `src/consentements.ts` (copies vérifiées
  par la clé du certificat du contact, gardées) ; `PUT …/contrat-client`, `GET …/consentements` ; l'émetteur ne pose
  `dgEnregistre` et `contratClient` que s'ils existent (vecteurs croisés à l'octet).
- **paiement #138** (`dev` **`6954331`**, `headRefOid` `ab90b7d`) : `consentements` facultatif à l'engagement ;
  `paiement.abonnement.contrat.signe@1` (schéma fermé neuf) dans la transaction de l'engagement, keyé sur Money Vibes.
- **auth #71** (`dev` **`7d4d3c1`**, `headRefOid` `3a19c10`) : `PUT /api/v1/interne/organisations/{organisationId}/dirigeant`
  (jeton du moteur ; 404, 422, idempotente) ; cliché `openapi.json`.
- **Docs** : manifeste `paiement` 1.6.0 → 1.7.0 (cette PR), recopié au catalogue.

### Preuves

- Node 25 : plateforme **906/906** ; agent **294/294** ; centrale **200/200** ; paiement 5 312 tests passés (paquets
  130/130) ; auth 1 697 passés, e2e `dirigeant` 4/4 ; `typecheck`, lint et `nest build` verts.
- Les seuls échecs de paiement et d'auth viennent du binaire natif du client Confluent, absent sous Node 25 (aucun
  fichier Kafka touché) ; l'invariant du câblage du module racine des deux dépôts, rejoué avec un double du client : vert.
- **Mutations une à une** : agent 20/20 ; centrale 16/17 (la survivante est équivalente : le filtre `GARDEE` du plus haut
  rang) ; paiement 14/14 ; auth 7/7. Les survivantes du premier tour ont été tuées par des cas de plus, ou par une garde simplifiée (contact).
- **Copie réelle, sans Docker** (D-1199-13) : l'agent signe la copie par la clé d'une identité émise par une AC jetable
  et la porte en mTLS ; la centrale (vrai serveur HTTPS, instance enrôlée par la vraie AC de test) la vérifie par le
  certificat du contact et la garde ; rejeu, recul, divergence, mauvaise clé, mauvais `typ`, autre instance, empreinte
  et forme fausses ; sans mTLS `REGISTRE_INVERIFIABLE`, le contact passe.
- Fusion sur preuves locales (commentaire sur chaque PR). **Verrou Docker : jamais pris.**

### Écarts à la fiche

- D-1199-13 : `NaissanceModule` d'auth importe `MembershipsModule` (un module existant, aucun module neuf) ; prouvé par
  l'invariant de câblage, sans pile. Karapace (`test:schemas` de paiement) non rejoué : schéma fermé, ajout pur ; sa liste
  gagne aussi `paiement.abonnement.prolonge.json` (oubli de 1211).
- Le contact ne lit plus aucune copie sans identité (une seule garde : une copie non signée ne quitte jamais l'instance).

### Nommé pour plus tard (ajouts)

- La passe Confluent sous Node 24 (étage `verification`) de paiement et d'auth, à la prochaine pile `grp-b`.
- L'écart préexistant de `auth.e2e-spec.ts` (STORY-342 : l'associé porte aussi `paiement:demande:emettre` et
  `paiement:compte:administrer`), sans lien avec 1199.
