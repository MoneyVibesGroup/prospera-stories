---
name: 'fiscal-service'
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: 'hexagonal (ports & adaptateurs) sur un noyau métier pur, en relying-party de l''IdP'
scope: 'micro-service fiscal-service (Module 3) — dossier fiscal, catalogue d''obligations dérivé, calendrier, cycle de vie déclaratif, dépôt assisté, preuve, règlement'
status: final
created: '2026-08-03'
updated: '2026-11-25'
binds:
  - 'PRD Fiscalité v0.4 — FR-F01→F80, NFR-F01→F16 (v0.4 : FR-F27/F30 amendés, FR-F79/F80 créés — arbitrage PO du 2026-08-15)'
sources:
  - 'prospera-stories/prds/prd-fiscalite-2026-07-31/prd.md'
  - 'prospera-stories/prds/prd-fiscalite-2026-07-31/addendum.md'
  - 'prospera-stories/architecture-prospera-ecosystem-2026-07-04.md'
  - 'prospera-stories/architecture-catalog-service-2026-07-07.md'
  - 'prospera-stories/architecture-bilan-service-2026-07-07.md'
  - 'prospera-stories/referentiels/paquet-fiscal-togo-2026.json'
companions:
  - 'prospera-stories/architecture-fiscal-service-2026-08-03.md'
---

# Architecture Spine — fiscal-service

*Amendée le 2026-11-13 : assistant-service passe à :3417 ; :3011 reste à prospera-microfinance-service (déjà codé)*

## Design Paradigm

**Hexagonal (ports & adaptateurs)** autour d'un noyau métier pur, lui-même **relying-party** de l'IdP.

Le noyau ne connaît que des obligations, des déclarations et des familles de calcul. Tout le reste entre
et sort par des ports : la balance, le paquet fiscal, la liasse, les documents, les canaux
administratifs, le bus. Deux conséquences directes — le noyau se teste sans infrastructure, et un
nouveau canal ou un nouveau vertical est un adaptateur, jamais une modification du noyau.

| Couche | Répertoire | Contenu |
| --- | --- | --- |
| Domaine | `src/domain/` | Obligation, Déclaration, familles de calcul, pipeline de modificateurs, règles d'échéance. Aucune dépendance framework |
| Application | `src/application/` | Cas d'usage, transactions, orchestration des ports |
| Ports | `src/ports/` | Interfaces sortantes : balance, paquet, liasse, documents, canal, événements |
| Adaptateurs | `src/adapters/` | Mongo, Kafka, HTTP vers balance/bilan/document, canaux de dépôt |
| Entrée | `src/modules/` | Contrôleurs NestJS, DTO, guards, consumers |

## Inherited Invariants

Hérités de l'écosystème et des services livrés. **Lecture seule** — non re-décidés ici ; un choix local
qui les contredirait est un conflit à remonter, pas une dérogation.

| Hérité | Source | Ce qu'il contraint ici |
| --- | --- | --- |
| Relying-party / JWKS | `architecture-prospera-ecosystem` | Validation locale du JWT RS256, jamais d'appel réseau à `auth-service` sur le chemin chaud |
| Read-models par événements | `architecture-prospera-ecosystem` | Identité, rôles, statut KYC et entitlement sont répliqués localement, jamais interrogés à chaud |
| `orgId` du jeton signé | `architecture-prospera-ecosystem` | L'isolation ne vient jamais du corps de requête ni d'un paramètre |
| Database-per-service | `architecture-prospera-ecosystem` | `fiscal-service` ne lit aucune base d'un autre service |
| Carte de propriété | `architecture-prospera-ecosystem` | Aucune donnée possédée ailleurs n'est dupliquée en source de vérité |
| Patron de gate `@RequiresBilanAccess` | `architecture-bilan-service` | Gate local : `emailVerified` + KYC `APPROVED` + entitlement `ACTIVE` |
| `ReferentielVersion` (code, version, artifactUri, checksum) | `architecture-catalog-service` | Le paquet fiscal s'y rattache au lieu d'inventer un registre |
| Unités mineures entières | contrat canonique STORY-101 | Aucun flottant sur un montant opposable |
| Outbox transactionnelle | STORY-099 | Publication d'événement dans la transaction qui produit le fait |

## Invariants & Rules

```mermaid
graph TD
  FS["fiscal-service"]
  BS["balance-service<br/>balance + moteur de calcul"]
  BI["bilan-service<br/>liasse / DSF"]
  CS["catalog-service<br/>ReferentielVersion + Entitlement"]
  DS["document-service<br/>stockage + OCR"]
  AS["auth-service (IdP)"]
  KS["kyc-service"]
  BUS["Kafka"]

  FS -->|"lit soldes + résultats de calcul"| BS
  FS -->|"lit le contenu de liasse"| BI
  FS -->|"charge le paquet fiscal"| CS
  FS -->|"archive livrables et accusés"| DS
  FS -->|"JWKS uniquement"| AS
  BUS -->|"identity.* · kyc.status.changed · entitlement.changed"| FS
  KS --> BUS
  CS --> BUS
  AS --> BUS
  FS -->|"fiscal.* via outbox"| BUS
```

Aucune flèche ne repart de `fiscal-service` vers un service qui le précède : le sens des dépendances est
strictement descendant, et les retours passent par le bus.

### AD-1 — Le noyau ne calcule aucun impôt

- **Binds:** FR-F22→F26, tout le domaine
- **Prevents:** deux moteurs fiscaux divergents dans le programme, chacun avec ses arrondis
- **Rule:** `fiscal-service` consomme les résultats du moteur de `balance-service` (EPIC-023/024). Il
  n'implémente aucune règle d'imposition. Ce qu'il possède, c'est l'obligation, son cycle et sa preuve.

### AD-2 — Familles de calcul par registre de stratégies typées, jamais par interpréteur

- **Binds:** FR-F11→F15
- **Prevents:** un paquet de données qui devient du code exécutable non testé, échappant à la revue
- **Rule:** chaque famille est une classe implémentant une interface unique, enregistrée au démarrage.
  Le paquet fiscal ne porte que des **paramètres** validés par schéma au chargement. Aucune évaluation
  dynamique d'expression, à aucun endroit du service.

### AD-3 — Les modificateurs sont un pipeline ordonné et déclaré

- **Binds:** FR-F12, FR-F13
- **Prevents:** deux implémentations appliquant plancher, taux et minimum dans un ordre différent, donc
  deux montants différents pour la même taxe
- **Rule:** l'ordre d'application est fixe et déclaré :
  `assiette → PLANCHER/PLAFOND_ASSIETTE → ARRONDI_ASSIETTE → AIGUILLAGE → famille → MAXIMUM_DE → MINIMUM_PERCEPTION`.
  L'expressivité vient de la composition, pas d'un langage. Un modificateur hors de cette liste n'existe
  pas.
- **Amendement du 2026-11-14 (STORY-901, D-901-2)** : `ARRONDI_ASSIETTE` entre dans la liste, après le
  plancher et le plafond (des montants ronds) et avant l'aiguillage. **Raison** : le CGI arrondit
  l'ASSIETTE avant de la taxer — Art. 113 (IS : « toute fraction du bénéfice imposable inférieure à
  mille francs est négligée ») et Art. 74 (IRPP : revenu « arrondi au millier de francs inférieur ») —,
  ce que l'arrondi du seul montant final (STORY-310) ne pouvait pas rendre : un bénéfice de 1 234 567
  doit donner 333 180, pas 333 333. La règle est une donnée du paquet (`{ mode, pas }`, `pas` en unités
  de la devise) ; le second calcul de `MAXIMUM_DE` peut déclarer le sien (`arrondiAssiette`).

### AD-4 — Une famille sans stratégie enregistrée refuse ; elle n'approxime jamais

- **Binds:** FR-F09, FR-F14, NFR-F01
- **Prevents:** un montant plausible mais faux, déposé et opposable
- **Rule:** une taxe dont la famille n'a pas de stratégie enregistrée produit une obligation à **montant
  saisi**, portant un refus nommé de calcul. Aucun repli, aucune valeur par défaut, aucun zéro.

### AD-5 — Le paquet fiscal est une `ReferentielVersion` de `catalog-service`

- **Binds:** FR-F67→F70, NFR-F04
- **Prevents:** un second registre de versionnement, avec sa propre notion d'empreinte et de publication
- **Rule:** le paquet est publié comme `ReferentielVersion`, le triplet type d'entité × pays × année
  encodé dans le `code` (`fiscal-tg-entreprise@2026.1`). Chargement par `artifactUri` avec vérification
  du `checksum` sha256 ; une empreinte non conforme est une erreur d'intégrité, pas un avertissement.

### AD-6 — Un seul artefact de paquet, des consommateurs déclarés

- **Binds:** FR-F68
- **Prevents:** deux copies du même paquet divergeant en silence — déjà survenu (finding F-078-1)
- **Rule:** `balance-service` et `fiscal-service` chargent le **même** artefact. Aucun service n'embarque
  de copie du paquet dans un autre artefact. La liste des consommateurs est déclarée dans l'artefact, et
  **le chargement refuse un paquet dont cette liste ne nomme pas le service qui le charge.**

### AD-7 — L'implantation fiscale est l'entité comptable

- **Binds:** FR-F01→F05, contrat canonique
- **Prevents:** une dimension de clé supplémentaire sur la balance, et l'ambiguïté « quelle balance
  alimente quelle déclaration »
- **Rule:** l'entité qui tient des livres et qui dépose **est** l'implantation. La clé du contrat
  canonique doit donc porter une dimension d'entité — `(orgId, entité, exercice, source, version)` — et
  **une seule**. Le client ou le groupe se place au-dessus, dans `fiscal-service` seul, et n'apparaît
  jamais dans la clé de balance.
- **État réel constaté le 2026-08-03**, dans le code et non dans les trackers : `balance-service` ne
  porte **aucune** dimension d'entité — la clé vaut `(orgId, exercice.debut, exercice.fin, source,
  version)`, et `societeId`, `entiteId` et `implantation` y sont introuvables. La story qui devait
  l'apporter n'existe ni en fichier ni au tracker. La dimension est donc **à créer**, pas à
  réinterpréter.
- **Condition :** cet AD ne tient que si la dimension d'entité est ajoutée au contrat canonique **avant**
  que `fiscal-service` ne s'y branche (STORY-302 et STORY-320). C'est un travail sur `balance-service`,
  hors de l'autorité de cette colonne, et il doit être planifié comme tel.

### AD-8 — L'obligation est matérialisée et re-dérivable

- **Binds:** FR-F06, FR-F10, FR-F16→F21, NFR-F03
- **Prevents:** un calendrier incapable de signaler ce qui n'a pas encore été fait
- **Rule:** l'obligation est persistée avant toute action humaine, porte échéance, responsable et statut,
  et stocke la **version de paquet** qui l'a dérivée. La re-dérivation à partir de
  `(implantation, version de paquet, période)` est déterministe et ne détruit ni statut ni affectation.

### AD-9 — La déclaration est append-only

- **Binds:** FR-F24, FR-F37, FR-F38, NFR-F08
- **Prevents:** la correction silencieuse d'un montant déjà déposé
- **Rule:** chaque version de déclaration est un document neuf. Aucun chemin applicatif ne met à jour une
  version existante. L'obligation pointe la version courante ; une rectificative en crée une nouvelle en
  conservant motif, auteur et date.

### AD-10 — Le journal d'audit est protégé par le serveur, pas par le code

- **Binds:** NFR-F08, FR-F51, FR-F52
- **Prevents:** un module futur qui efface des traces sans que rien ne casse — déjà rencontré (STORY-079)
- **Rule (isolation) :** le journal vit dans une **base distincte** `fiscal_audit`, sur laquelle le compte
  applicatif ne détient que `find` et `insert`. Un privilège de collection ne suffirait pas : les
  privilèges MongoDB sont **additifs et sans deny**, donc un `readWrite` sur la base métier rendrait
  `remove` au journal quoi qu'on déclare par ailleurs. La séparation de base est la seule montée où
  l'interdiction tient. La purge de rétention emploie un second compte, absent de la configuration du
  service.
- **Rule (chaînage) :** la chaîne d'empreintes est **par périmètre — une chaîne par obligation**, jamais
  une chaîne globale. Chaque entrée porte `(perimetre, seq, empreintePrecedente)` avec un index unique
  sur `(perimetre, seq)`. Deux dossiers n'entrent donc jamais en concurrence, et deux écritures
  simultanées sur le même périmètre échouent proprement au lieu de forker la chaîne. Une chaîne globale
  est interdite : elle sérialiserait tout le service sur une seule ligne.

### AD-11 — Le contenu de la liasse vient de `bilan-service` ; `fiscal-service` en fait l'emballage

- **Binds:** FR-F39, FR-F45
- **Prevents:** deux producteurs de liasse, donc deux liasses possibles pour un même exercice
- **Rule:** pour toute déclaration dont le contenu existe déjà ailleurs — liasse, DSF —
  `fiscal-service` l'obtient par un port et ne le reproduit pas. Il ne produit lui-même que les livrables
  sans autre propriétaire.

### AD-12 — Le canal est un adaptateur ; le noyau ignore comment on dépose

- **Binds:** FR-F39→F44, NFR-F15
- **Prevents:** la logique d'un portail national infiltrée dans le domaine
- **Rule:** un canal est un adaptateur derrière un port unique — produire le livrable, guider, enregistrer
  l'accusé. Le dépôt assisté et un futur connecteur automatisé sont deux implémentations du même port.
  Aucun nom de pays, de portail ou de guichet n'apparaît dans le domaine.
- **Rule (forme du port) :** le port est **asynchrone par nature**. Déposer rend un identifiant de dépôt ;
  l'accusé arrive comme un **fait séparé**, jamais comme valeur de retour. Le dépôt assisté ne peut pas
  rendre l'accusé dans l'appel — un humain le fournira plus tard — et un connecteur automatisé produira
  simplement ce fait immédiatement. Un port synchrone exclurait l'implémentation de la v1.

### AD-13 — Aucun secret de canal n'entre hors du coffre, et aucun n'en sort en clair

*Amendée le 2026-11-25 par STORY-560 (décision PO du 2026-08-28 : le dépôt automatisé est retenu).
L'ancienne règle — « en v1, aucun identifiant ni mot de passe de portail administratif n'entre dans
le service, sous aucune forme, y compris en champ libre » — tient toujours **hors du coffre**.*

- **Binds:** FR-F02, NFR-F05, NFR-F06
- **Prevents:** l'ouverture d'une surface de compromission plus large que le connecteur ne l'exige
- **Rule:** un identifiant de portail n'entre dans le service que par le **coffre des secrets de
  canal** (`coffre-secrets`), déposé par **son propriétaire** (le client, par un lien à usage unique),
  pour une portée `{organisation, dossier, canal}` et sous un **mandat de canal spécifique** (canal,
  actes, dates), vérifié à **chaque usage**. Hors du coffre, aucun champ, aucune note, aucune pièce
  jointe ne l'accepte (garde structurelle).
- **Rule (chiffrement) :** chiffré au repos en enveloppe (AES-256-GCM), sous une clé maîtresse qui
  ne vit pas dans la base ; la portée est authentifiée avec le chiffré.
- **Rule (usage) :** le secret ne sort jamais en clair vers une route, un journal, un export ou une
  réponse d'erreur. Le connecteur reçoit un **jeton d'usage** court, à usage unique, lié à un dépôt ;
  le clair n'existe que le temps de l'acte. Personne — collaborateur, administrateur, support — ne
  le lit.
- **Rule (révocation) :** le client révoque souverainement ; le secret est détruit, les usages en
  cours s'arrêtent, et le canal retombe sur le **dépôt assisté** : la révocation change le chemin,
  jamais la capacité de déclarer. Aucun facteur MFA n'est stocké.

### AD-14 — Le service est agnostique de la source de la balance

- **Binds:** FR-F76, FR-F77
- **Prevents:** du code spécifique par vertical, qui ferait diverger microfinance, assurance et
  distributeur
- **Rule:** le port de balance ne connaît que le contrat canonique et son tag de référentiel. L'origine —
  atelier, import de logiciel comptable, ingestion directe d'un vertical — n'est jamais lue ni testée
  dans le domaine.

### AD-15 — Type d'entité et référentiel comptable ne peuvent pas diverger

- **Binds:** FR-F71, FR-F72, FR-F78
- **Prevents:** un dossier microfinance calculé sur le paquet entreprise
- **Rule:** la résolution du paquet fiscal et celle du référentiel comptable partent du **même** type
  d'entité. Une combinaison incohérente, ou un type sans paquet publié pour son pays et son exercice,
  produit un refus nommé — jamais un repli sur un paquet voisin.

### AD-16 — Gate d'accès local `@RequiresFiscalAccess` [ADOPTED]

- **Binds:** toutes les opérations métier, NFR-F06
- **Prevents:** une autorisation qui dépendrait de la disponibilité d'un autre service
- **Rule:** `emailVerified` (claim) + `OrgKycStatus == APPROVED` (read-model) + entitlement fiscal
  `ACTIVE` (read-model). Tout est local ; aucun appel réseau sur le chemin d'autorisation.

### AD-17 — La dérivation des obligations a un propriétaire unique et une clé d'idempotence

- **Binds:** FR-F06, FR-F10, AD-8
- **Prevents:** des obligations en double, ou aucune, selon l'ordre des événements — chaque unité
  supposant que l'autre a dérivé
- **Rule:** un seul cas d'usage dérive les obligations. Ses déclencheurs légitimes sont exactement trois :
  création ou modification d'une implantation, publication d'une version de paquet, ouverture d'une
  période. Toute dérivation est idempotente sur la clé unique `(implantation, taxe, période)` ; une
  re-dérivation met à jour l'échéance et le montant attendu **sans jamais écraser** le statut, le
  responsable ni les déclarations attachées.

### AD-18 — Tout travail récurrent passe par la file partagée

- **Binds:** FR-F19, FR-F20, AD-17
- **Prevents:** des alertes envoyées en double par deux répliques, et perdues au redémarrage
- **Rule:** alertes d'échéance, dérivations périodiques et rapprochements différés sont des travaux
  BullMQ portant une clé de travail idempotente. Aucun ordonnancement en mémoire de processus —
  ni `setInterval`, ni minuterie applicative — nulle part dans le service.

### AD-19 — Le journal d'audit est sauvegardé et restauré à part

- **Binds:** NFR-F08, NFR-F10, AD-10
- **Prevents:** une restauration de sauvegarde qui réécrit en masse ce que le rôle Mongo interdit
  d'écrire ligne à ligne
- **Rule:** la collection d'audit a sa propre politique de sauvegarde et de restauration, distincte de
  celle des données métier. Une restauration est un acte tracé hors application ; elle ne peut pas être
  déclenchée par un chemin applicatif, et la validité des chaînes d'empreintes est revérifiée après
  toute restauration.

### AD-20 — La base de rémunération est un agrégat propre, keyé bénéficiaire × période, et son import est idempotent par nature

*(Ajoutée le 2026-08-15. ⚠️ **Elle comble un vide, elle ne raffine rien** : `application/remuneration`
n'était nommé qu'une fois dans ce document — dans la ligne I5 de la carte des capacités — et rattaché à
AD-9 et AD-10, deux décisions qui ne parlent pas de rémunération. Sept stories d'EPIC-034 reposaient
sur rien.)*

- **Binds:** FR-F27, FR-F28, **FR-F29**, FR-F30, FR-F32, **FR-F79**, **FR-F80**
- **Prevents:** un réimport qui duplique une période · un import corrigé qui **efface** l'antérieur au
  lieu de le versionner · un dirigeant traité au régime salarié faute de règle
- **Rule:** l'agrégat est **`LigneDeRemuneration`**, keyé `(dossier, période, bénéficiaire)`, et porte
  son **`typeBeneficiaire`** (`SALARIE` | `DIRIGEANT` | `ASSOCIE`, `FR-F79`) comme **attribut** —
  **jamais** une collection par type. Une base par type fabriquerait trois chemins de calcul là où le
  moteur n'en a besoin que d'un, aiguillé.
- **Rule:** l'**idempotence est portée par la clé**, pas par une détection de doublon applicative.
  `FR-F29` exige qu'un réimport ne duplique rien : c'est un **index unique** sur
  `(dossier, période, bénéficiaire, versionDeBase)`, pas un `findOne` avant `insert` — qui laisse
  passer deux imports concurrents, comme la reprise sur `WriteConflict` de `dossier-service` l'a montré.
- **Rule:** un réimport corrigé **versionne** la base : la version antérieure reste lisible et
  attribuée. Une déclaration déjà déposée cite **la version de base qui l'a produite**, jamais
  « la dernière » — sans quoi une correction de paie réécrirait a posteriori le fondement d'un dépôt.
- **Rule:** **import et saisie manuelle produisent le MÊME agrégat**, par le même chemin
  d'application. `FR-F28` les déclare « également prises en charge » : deux modèles internes feraient
  diverger les dossiers sans outil de paie, qui sont précisément ceux qu'on veut ne pas exclure.
- **Rule:** ⛔ **aucun régime de repli** (`FR-F80`). Un type de bénéficiaire dont le régime n'est pas
  résolu depuis le paquet produit une obligation **bloquée et motivée**, jamais un montant. L'absence
  se lit **depuis l'artefact** (`cnss.aCompleter`) ⇒ compléter le paquet débloque **sans livraison de
  code**, conformément à AD-1 (le noyau ne calcule aucun impôt) et AD-4 (une famille sans stratégie
  refuse, elle n'approxime jamais). **AD-20 est l'application d'AD-4 au volet social.**

### AD-21 — La rémunération est de la donnée personnelle de tiers, et elle est la seule du service

*(Ajoutée le 2026-08-15.)*

Toutes les autres données de `fiscal-service` décrivent **l'entreprise cliente**. La base de
rémunération décrit des **personnes physiques qui ne sont pas l'utilisateur** : noms, montants perçus,
avantages en nature. C'est la seule catégorie du service dont le sujet n'a **aucun compte** et
**aucun moyen de savoir** que la donnée existe.

- **Binds:** NFR-F08, NFR-F10, AD-10, AD-20
- **Prevents:** une exposition large de montants individuels dans une réponse pensée pour un agrégat ·
  une conservation sans terme · un journal d'audit qui recopie les montants qu'il trace
- **Rule:** **minimisation** — le service ne stocke que ce qui sert à déclarer (`FR-F27`). Aucun
  identifiant national, aucune coordonnée, aucune donnée de contrat n'entre ici : ce sont des données
  de **paie**, et `[HYPOTHÈSE H2]` borne le service hors du logiciel de paie.
- **Rule:** *(amendement de STORY-563, reporté ici le 2026-12-29)* cette règle vaut **au titre de la
  rémunération**. Un identifiant fiscal n'entre que pour une personne **constituée en redevable**, avec son
  mandat, et il ne descend jamais dans une ligne de rémunération.
- **Rule:** *(ajoutée le 2026-12-29)* Le NIF d'une personne physique n'est rendu en entier que dans un document
  destiné à l'administration fiscale ou au receveur, quand ce document ne peut pas servir sans lui (ordre de
  règlement, D-341-4). Partout ailleurs (liste des redevables, réponse à une création, mandat, refus, journal,
  rémunération), le service ne rend que ses derniers caractères, ou rien.
- **Rule:** **restriction de lecture** — le détail par bénéficiaire n'est servi qu'aux rôles qui en ont
  l'usage déclaratif. Les écrans de contrôle et de rapprochement (`FR-F32`) travaillent sur des
  **totaux par compte de personnel**, jamais sur des lignes nominatives : le rapprochement à la balance
  n'a pas besoin de savoir qui gagne combien.
- **Rule:** **conservation bornée et déclarée** — la base de rémunération suit la durée de prescription
  fiscale de son pays, **lue dans le paquet**, jamais codée en dur. À l'échéance, elle est purgée ou
  anonymisée sans casser les déclarations déposées, qui restent immuables (AD-9).
- **Rule:** ⚠️ **le journal d'audit trace l'ACTE, pas la donnée.** Il enregistre « base de la période
  P importée / corrigée par X », **jamais les montants** — sinon la piste d'audit, qui est
  délibérément inaltérable et conservée à part (AD-10, AD-19), devient **le contournement de toute
  règle de conservation posée ici**. C'est le piège central de cette AD.

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Nommage — domaine | Français métier : `Obligation`, `Declaration`, `Implantation`, `PaquetFiscal`, `FamilleCalcul`, `Canal`. Jamais de nom national dans un type |
| Nommage — événements | `fiscal.<agrégat>.<fait-au-passé>` en v1 : `fiscal.obligation.derivee`, `fiscal.declaration.deposee`, `fiscal.reglement.rapproche` |
| Nommage — fichiers | Convention NestJS déjà en place : `*.schema.ts`, `*.service.ts`, `*.controller.ts`, `*.dto.ts`, `*.spec.ts` |
| Identifiants | `ObjectId` Mongo en interne ; `orgId` et identité d'implantation opaques, issus du jeton ou du référentiel |
| Montants | Entiers en unités mineures. Aucun `number` flottant, aucune conversion implicite |
| Dates et périodes | ISO 8601, UTC en stockage. Une période fiscale est un intervalle fermé `[debut, fin]`, jamais une chaîne libre |
| Erreurs | Codes nommés et stables, jamais un message libre : `PAQUET_NON_PUBLIE`, `FAMILLE_NON_SUPPORTEE`, `REFERENTIEL_INCOHERENT`, `OBLIGATION_CLOTUREE`, `ACCUSE_REQUIS` |
| Erreurs — statut HTTP | Correspondance fixe, jamais au choix de l'appelé : donnée absente du référentiel → `409` · transition interdite sur un état → `409` · intégrité d'artefact → `502` · règle métier violée sur une entrée valide → `422` · validation de forme → `400` · ressource hors organisation → `404` (anti-énumération) |
| Domicile des montants | Tout montant — calculé ou saisi — appartient à la **déclaration**. L'obligation ne porte que l'avancement : échéance, responsable, statut |
| Mutation d'état | Toute transition d'obligation passe par le cas d'usage dédié qui écrit la transition **et** son entrée d'audit dans la même transaction Mongo |
| Idempotence | Toute écriture déclenchée par un événement ou un import est rejouable : clé unique et `findOneAndUpdate`, jamais un `insert` nu |
| Journalisation | `nestjs-pino`, corrélation par `nestjs-cls`. Aucun montant nominatif ni identifiant fiscal en clair dans les journaux applicatifs |
| Configuration | `@nestjs/config`, variables d'environnement uniquement. Aucun taux, seuil ou échéance en configuration — ils viennent du paquet |
| Tests | Le domaine se teste sans infrastructure. Toute famille de calcul est couverte par les valeurs réelles du paquet du pays |

## Stack

Ratifiée depuis le code de `balance-service` — brownfield, on aligne plutôt qu'on invente.

| Name | Version |
| --- | --- |
| Node.js (types) | 22 |
| TypeScript | 5.7 |
| NestJS (`common`, `core`, `platform-express`) | 11 |
| `@nestjs/mongoose` / Mongoose | 11 / 8.24 |
| MongoDB | 7 (réplica set — transactions requises) |
| kafkajs | 2.2.4 |
| `@nestjs/bullmq` / `bullmq` / `ioredis` | 11.0.4 / 5.81 / 5.11 |
| Redis | 7-alpine |
| `@nestjs/config` | 4.0 |
| `@nestjs/swagger` | 11 |
| `@nestjs/terminus` | 11 |
| `@nestjs/throttler` | 6.5 |
| `nestjs-cls` | 6.2 |
| `nestjs-pino` | 4.6 |
| `helmet` | 8 |
| `class-validator` / `class-transformer` | 0.14 / 0.5 |
| Jest | 29 |

## Structural Seed

### Entités du noyau

```mermaid
erDiagram
  IMPLANTATION ||--o{ OBLIGATION : "engendre"
  OBLIGATION ||--|{ DECLARATION : "porte 1..N versions"
  DECLARATION ||--o| ACCUSE : "reçoit"
  DECLARATION ||--o{ REGLEMENT : "est réglée par"
  OBLIGATION ||--o{ ANOMALIE : "signale"
  PAQUET_FISCAL ||--o{ OBLIGATION : "dérive"
  PAQUET_FISCAL ||--|{ ENTREE_CATALOGUE : "déclare"
  ENTREE_CATALOGUE ||--|| FAMILLE_CALCUL : "référence"
  DOSSIER ||--|{ IMPLANTATION : "regroupe"
  OBLIGATION ||--|{ ENTREE_AUDIT : "trace"
  DECLARATION ||--|{ ENTREE_AUDIT : "trace"
```

`DOSSIER` regroupe les implantations d'un même client et **n'existe que dans `fiscal-service`** : il
n'apparaît dans aucune clé partagée. `ENTREE_AUDIT` vit dans la collection protégée par AD-10.

### Cycle de vie de l'obligation

```mermaid
stateDiagram-v2
  [*] --> A_preparer : dérivation
  A_preparer --> En_preparation
  En_preparation --> A_controler
  A_controler --> A_valider
  A_controler --> En_preparation : retour motivé
  A_valider --> Validee
  A_valider --> En_preparation : retour motivé
  Validee --> A_deposer
  A_deposer --> Deposee
  Deposee --> Accuse_recu : accusé enregistré
  Deposee --> En_preparation : rejet administratif
  Accuse_recu --> A_payer
  A_payer --> Payee
  Payee --> Cloturee
  Cloturee --> En_preparation : rectificative
```

### Déploiement et exploitation

Un conteneur `fiscal-service` dans le `docker-compose` racine, port **`:3012`** — `:3005` est réservé à
`paiement-service` ; `:3011` était réservé à `assistant-service`, qui passe à `:3417` (`:3011` reste à `prospera-microfinance-service`). **Deux bases** sur le réplica set `rs0` partagé (les
transactions multi-documents l'exigent) : `fiscal` pour le métier, `fiscal_audit` pour le journal. File
BullMQ sur le Redis partagé. Doit figurer dans l'`AUTH_AUDIENCE` de l'IdP.

| Dimension | Règle |
| --- | --- |
| Comptes de base | **Deux, provisionnés par environnement** : l'applicatif (`readWrite` sur `fiscal`, `find`+`insert` seulement sur `fiscal_audit`) et un compte de maintenance réservé à la purge et à la restauration. Le second n'est jamais présent dans la configuration du service |
| Environnements | Développement, recette, production partagent la **même** définition de rôles. Un environnement où le compte applicatif détient `remove` sur `fiscal_audit` est non conforme, y compris en développement — sinon la contrainte n'est jamais éprouvée avant la production |
| Migrations | Les collections append-only (`audit`, `declarations`) ne se migrent **jamais** par réécriture. Une évolution de forme se fait par nouveau champ optionnel et lecture tolérante ; une transformation rétroactive exige le compte de maintenance et une trace hors application |
| Santé | Le point de santé couvre Mongo (dont l'état du réplica set), Kafka, Redis, et la résolution du paquet fiscal actif. Un paquet irrésoluble rend le service dégradé, pas sain |
| Journalisation | Aucun montant nominatif ni identifiant fiscal en clair. La corrélation passe par `nestjs-cls` |

### Arborescence

```text
fiscal-service/
  src/
    domain/        # obligation, declaration, familles, modificateurs, echeances — sans framework
    application/   # cas d'usage, transactions, orchestration
    ports/         # interfaces sortantes (balance, paquet, liasse, documents, canal, evenements)
    adapters/      # mongo, kafka, http, canaux
    modules/       # controleurs, dto, guards, consumers NestJS
    common/        # gate, filtres d'erreur, cls, pino
  test/
```

## Capability → Architecture Map

| Capacité (incrément PRD) | Vit dans | Gouverné par |
| --- | --- | --- |
| I1 — Socle fiscal (FR-F01→F15, F67→F78) | `domain/familles`, `application/catalogue`, `adapters/catalog` | AD-2, AD-3, AD-4, AD-5, AD-6, AD-7, AD-15 |
| I2 — Calendrier et responsabilité (FR-F16→F21) | `domain/echeances`, `application/calendrier` | AD-8 |
| I3 — Chaîne déclarative (FR-F22→F26, F33→F38, F51, F56, F62→F66) | `application/declaration`, `adapters/balance` | AD-1, AD-8, AD-9, AD-10, AD-14 |
| I4 — Dépôt assisté et preuve (FR-F39→F45, F52→F55, F57→F59) | `adapters/canal`, `adapters/document`, `application/preuve` | AD-11, AD-12, AD-13, AD-16 |
| I5 — Règlement et social (FR-F46→F50, F27→F32, **F79, F80**) | `application/reglement`, `application/remuneration` | AD-9, AD-10, **AD-20**, **AD-21** |

## Deferred

- ~~**Coffre-fort d'identifiants et connecteur automatisé.**~~ Le coffre est livré par STORY-560
  (AD-13 amendé le 2026-11-25) ; le connecteur automatisé reste à STORY-561, derrière le port d'AD-12.
- **Familles `SPECIFIQUE_UNITE`, `PAR_ACTE`, `VALEUR_LOCATIVE`.** Déclarables, non calculables (AD-4).
  Leur arrivée n'ouvre pas de question d'architecture : une stratégie de plus dans le registre.
- **Format d'import de la base de rémunération.** Aucune pièce réelle en main ; décider sans elle
  produirait un adaptateur à jeter.
- **Multi-devises.** La zone franc suffit à la v1 ; l'ouverture touche le contrat canonique, pas ce
  service seul.
- **Stratégie de purge après dix ans.** Le mécanisme est posé (compte de maintenance séparé) ; la
  politique appartient à l'exploitation.
- **Exécution du règlement par mandat habilité.** Suspendue à un cadre légal et technique par pays.
