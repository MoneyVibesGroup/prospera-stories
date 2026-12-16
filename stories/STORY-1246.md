# STORY-1246 : Le contrat de proposition, le port unique, le registre, la décision humaine, la file « à valider »

Status: done (2026-12-16) — lot 9 de B, n° 2 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 2 ;
identifiant réservé par le plan).

**Épic :** EPIC-246 (contrat de proposition, port unique, registre ★) · FR-4, FR-12, FR-13, FR-15 → FR-17, FR-23, FR-40,
FR-180, FR-181 · spine de l'IA commune AD-1, AD-4, AD-5, AD-10, AD-37, AD-41, AD-42, AD-47, AD-51 ; PRD de l'IA commune,
annexe B.
**Dépôts :** `prospera-plateforme` (`contrats/ia/`, étiquette `contrats-ia-v2`), `prospera-ia-service` (module `ia`)
**Points :** 13 · **Rempart :** P4 (l'IA propose, le cabinet signe) · **Dépend de :** STORY-1245
**Attendue par :** STORY-1279, 1280 (D, imputation et lettrage proposés), 1281 (D, agents sous mandat, avec 1247),
FE-181 (A, « À valider aujourd'hui »), FE-182 (A, par 1252 → 1254).
**Sources :** plan du lot 9 §2.3 (P4), §4.2, §4.4, §6.2 ; `epics-ia-commune-2026-11-13.md` (EPIC-246, « Fini quand ») ;
PRD de l'IA commune, annexe B (champs, énumérations, transitions, codes) et annexe D (IA-P01, délais, rétentions) ;
spine de l'IA commune. Code relu avant la fiche : `prospera-ia-service` `0b6ca30` (le socle : `app.module.ts`,
`contrats/codes.ts`, `filtre-des-codes.ts`, `auth/gardes.ts`, `profil/`, `kafka/`, `test/contrat/`, balayage),
`prospera-plateforme` `efb2a3f` (`contrats/ia/`, `test/contrats-ia.test.ts`), `prospera-comptabilite-service`
`303e580` (consommateur de l'état publié, boîte d'envoi, schémas de faits), manifeste `ia` (C5 : les trois faits
`ia.proposition.*` y sont déjà déclarés).

---

## Pourquoi

Le cabinet doit voir ce que l'IA propose, d'où ça vient (« Règle », article cité) et le signer lui-même (P4). Avant la
première capacité (1248 → 1254) et avant l'imputation et le lettrage de D (1279, 1280), il faut le contrat unique d'une
proposition, le seul port qui en rend une, le registre qui en garde la trace, la voie unique d'une décision humaine et
la file de ce qui attend une signature.

## Ce qui existait déjà (relu avant la fiche)

- `prospera-ia-service` (1245) : trois modules, deux profils, table des codes (18), filtre, gardes `Jwt →
  GardeOrganisation`, client Kafka chargé à la demande, suite de contrat en processus sur les deux profils. Aucune
  route métier, aucune collection, aucun fait.
- `prospera-plateforme/contrats/ia/` : `codes-ia.json` (v1) et `profils-ia.json`. Aucun contrat de proposition.
- Manifeste `ia` : publie `ia.proposition.rendue@1` et `ia.proposition.statut.change@1`, consomme
  `ia.proposition.decidee@1` (déjà au catalogue) : **aucun manifeste à changer**, rien à recopier au catalogue.
- Le comptable : aucune capacité d'IA déclarée (`comptabilite.manifest.ts`, C11 : « viendront de prospera-ia-service »).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 15/12)

`prospera-plateforme/contrats/ia/` (plateforme `MNV-1246`, étiquette `contrats-ia-v2` après la fusion), draft-07, objets
fermés :
- `proposition.schema.json` `@1` : annexe B ; `capacite {secteur, code, majeure, famille}` (AD-47), `origine`
  (`REGLE`, `MODELE`, `LANGAGE`), `niveau`, `maturite`, `categorieEffet` (`JURIDIQUE_OU_FINANCIER`, `NON_ENGAGEANT`),
  `statut` (`PROPOSEE`, `ACCEPTEE`, `MODIFIEE`, `REJETEE`, `EXPIREE`), `decideur` + `decision {auteur, date, motifCode,
  valeurRetenue?, mandatId?}` présents **si et seulement si** le statut est décidé, `mode`, `provenance
  {versionRegleOuModele, versionLangage, dateCalcul, donneesUtilisees[], versionParametres}`, `confiance`, `sources[]`,
  `explication` (une forme : `facteurs`, `regleAppliquee {code, libelle, article?}` ou `sourcesCitees`), `contenu`
  (typé par la capacité), `interdictions[]`, `simulation`, `masquee` (AD-16), `remplace`, `expireLe`, `creeLe`,
  `condensat`, `condensatPrecedent`.
- `demande-proposition.schema.json` `@1` : `module`, `capacite {secteur, code, majeure}`, `vocabulaire`, `objetRef`,
  `donnees` (par nom de champ déclaré), `versionParametres`, `cleIdempotence`, `remplace?`, `simulation?`, `mode?`.
- `reponse-proposition.schema.json` `@1` : `{ proposition }` OU `{ etat, motif? }` (`INDISPONIBLE`, `NON_INSTALLE`,
  `DEGRADE`, `CAPACITE_BIENTOT`), toujours en `200`.
- `faits/ia.proposition.rendue.v1`, `ia.proposition.decidee.v1` (fait d'intention du consommateur : `statut`
  `ACCEPTEE | MODIFIEE | REJETEE`, `decideur`, `decideLe`, `decision` ; `MODIFIEE` exige `valeurRetenue`, `MANDAT` exige
  `mandatId`), `ia.proposition.statut.change.v1` (écrit par `ia` seul ; `correction`, `numero`).
- `codes-ia.json` v2, par ajout : `DEMANDE_INVALIDE` 400, `CAPACITE_NON_DECLAREE` 403, `DECISION_TARDIVE` 409,
  `TRANSITION_REFUSEE` 409, `VERSION_CAPACITE_INCONNUE`, `FORME_APPEL_INTERDITE`, `ENTREE_NON_DECLAREE`,
  `TYPE_NON_AUTONOMISABLE`, `DECIDEUR_NON_PERMIS`, `MOTIF_HORS_LISTE` 422.

Routes servies par `prospera-ia-service` (cliché `openapi.json`), toutes sous la garde d'organisation :
- `POST /api/v1/ia/{organisationId}/propositions` — le port (forme synchrone) ;
- `GET /api/v1/ia/{organisationId}/propositions/a-valider?limite=&apres=` — **la file « à valider »** ;
- `GET /api/v1/ia/{organisationId}/propositions/{propositionId}` — une proposition et son statut courant ;
- `GET /api/v1/ia/{organisationId}/registre/verification` — `registre-complet` (C13) : compte et chaîne.

## Ce qui doit être vrai à la fin

1. **Contrat** : les fichiers ci-dessus dans `prospera-plateforme`, gardés par `test/contrats-ia.test.ts` (fautes
   plantées) ; copiés à l'octet dans le service (`src/vendor/prospera-plateforme/`, empreintes) et **validés par Ajv**
   à chaque sortie (proposition rendue, fait publié) et à chaque entrée (demande, fait reçu).
2. **Port unique** : une demande valide d'une capacité connue rend une proposition conforme ; un rejeu de la même clé
   `(cleIdempotence, capacité, objet)` rend **la même** proposition ; capacité inconnue `CAPACITE_NON_DECLAREE`, majeure
   inconnue `VERSION_CAPACITE_INCONNUE`, autre forme `FORME_APPEL_INTERDITE`, champ non déclaré `ENTREE_NON_DECLAREE`,
   droit absent `ROLE_NON_AUTORISE` (rendu `404`), `AUTO` sur un effet juridique ou financier `TYPE_NON_AUTONOMISABLE`,
   corps hors schéma `DEMANDE_INVALIDE`. **Jamais bloquant** : délai dépassé ou base indisponible ⇒ `200 { etat:
   'INDISPONIBLE' }`.
3. **Registre** (AD-10) : base séparée, en ajout seul, **une chaîne par organisation** (`rang`, `condensatPrecedent`,
   JCS + SHA-256) ; une entrée par proposition rendue, par transition et par décision refusée ; la proposition porte le
   condensat de son entrée. Le contexte brut (valeurs des `donnees`) est purgé à l'échéance courte, la trace reste.
   **Journal des accès** : chaque lecture (proposition, file, vérification) y est tracée. `registre/verification` rend
   le nombre de propositions, le nombre d'entrées `PROPOSITION_RENDUE` et l'intégrité de la chaîne.
4. **Décision humaine, un seul écrivain** (AD-41) : seul le fait `ia.proposition.decidee@1` décide ; `ia` dérive la
   transition (événement de statut en ajout seul) et publie `ia.proposition.statut.change@1`. Refus nommés (journalisés,
   sans fait) : `INTROUVABLE`, `TRANSITION_REFUSEE`, `DECISION_TARDIVE`, `DECIDEUR_NON_PERMIS` (`REGLE` ou `MANDAT` sur
   `JURIDIQUE_OU_FINANCIER`), `MOTIF_HORS_LISTE`. **Aucune route REST n'écrit un statut** (balayage).
5. **Expiration** : un travail idempotent passe à `EXPIREE` ce qui dépasse `expireLe` + délai de grâce ; une décision
   dont `decideLe ≤ expireLe` arrivée après corrige (événement `correction: true`) ; la course est rejouée au test
   (décision, expiration, décision tardive, rejeu).
6. **File « à valider »** : les propositions `PROPOSEE` non échues de l'organisation que l'utilisateur a le droit de
   voir, la plus pressée d'abord, paginées.
7. **Suite de contrat** : les routes du port jouées contre les deux profils (même statut, même corps), en processus et
   par HTTP contre les deux conteneurs.
8. **Reprise Docker de 1245** : `/health` des deux profils, suite de contrat par HTTP, « `ia-local` ne publie aucun
   port », plus la décision par Kafka et l'expiration par BullMQ, prouvés dans la pile (sous verrou, ≤ 30 min).

## Décisions retenues par défaut (contestables)

- **D-1246-1** — La capacité d'une proposition est `{secteur, code, majeure, famille}` : l'identité d'AD-47 et la
  famille de l'annexe B ; la version de la règle ou du modèle va dans `provenance.versionRegleOuModele`.
- **D-1246-2** — Seule la forme **synchrone** est servie : toute capacité N0 répond dans le délai. La fiche déclare
  déjà `appel` ; une capacité `ASYNC` appelée en synchrone rend `FORME_APPEL_INTERDITE`. Le `202` et la lecture
  différée viennent avec la première capacité asynchrone (lecture de pièces, 1271).
- **D-1246-3** — `CAPACITE_NON_DECLAREE` = capacité absente du registre des capacités du service. Le croisement avec
  la clause C11 du manifeste du module (`module` de la demande, présent dès `@1`) vient avec le catalogue de
  l'instance (1248), qui croise modules installés et packs.
- **D-1246-4** — La garde de l'état publié (`IA_NOT_ENTITLED`, D-1245-1) passe à **1248** : elle exige le
  consommateur de l'état publié, dont le catalogue de l'instance se dérive aussi. Les codes restent fermés.
  - Arbitrage du PO (16/12) : CONFIRME, sous condition : la garde `IA_NOT_ENTITLED` est un AC bloquant de 1248 ; aucune capacité métier ne fusionne avant elle. Point 1.
- **D-1246-5** — Le « module d'essai » du « Fini quand » est la capacité `essai/parite@1` (N0, `NON_ENGAGEANT`, règle
  citée), servie **seulement** si `IA_CAPACITE_ESSAI=ACTIVE` (fermé, défaut `INACTIVE`) : la suite de contrat par HTTP
  et les clients de D et A s'y essaient. Aucune capacité métier ici (1248 et suivantes).
  - Arbitrage du PO (16/12) : CONFIRME, avec un ajout à la fiche 1269 : refuser le montage si `IA_CAPACITE_ESSAI=ACTIVE` hors développement et recette. Point 3.
- **D-1246-6** — Les droits : la fiche de capacité déclare `droitRequis` ; sans lui, la demande est refusée
  (`ROLE_NON_AUTORISE`, rendu `404`) et la proposition n'apparaît ni dans la file ni en lecture (AD-11 : droits à
  l'entrée et à la sortie). `registre/verification` exige `ia:registre:lire`.
  - Arbitrage du PO (16/12) : CONFIRME, avec deux ajouts. (1) `ia:registre:lire` va à l'associé du cabinet et au DG du distributeur (règle de D-1131-5), pas à `DIST_ADMIN`. (2) FE-181 AC-6 attend que le serveur limite la file aux dossiers du collaborateur : si le code ne le fait pas, c'est un AC de 1248, à livrer avant la gate e2e de FE-181. Point 4.
- **D-1246-7** — Registre : base `MONGODB_BASE_REGISTRE` (défaut `ia_service_audit`), une chaîne par organisation
  (`rang` unique ; genèse = 64 zéros). L'ajout seul tient par le code et par une règle neuve du balayage
  (`registre-en-ajout-seul`) ; la protection par un **rôle MongoDB** vient avec le gabarit d'instance (1269) ; le
  chiffrement par champ et la clé par organisation, avec la première donnée personnelle au registre (aucune ici :
  références et codes seulement).
  - Arbitrage du PO (16/12) : CONFIRME, sous condition : aucune donnée personnelle n'entre au registre sans chiffrement ; la première capacité qui en porte l'a en AC bloquant. La protection par rôle MongoDB reste en 1269. Point 5.
- **D-1246-8** — Le contexte brut (valeurs des `donnees`) vit dans `contextes` de la base du registre ; la purge
  retire les valeurs et garde le document (aucune suppression). Défaut : 7 jours (`ia.retention_contexte_brut_jours`).
  - Arbitrage du PO (16/12) : CONFIRME (7 jours, valeur provisoire : calibrage et validation juridique de la durée de conservation) ; la purge de tout contexte brut à 7 jours est gardée. CHANGE : le nom canonique est celui de `prd.md`, `ia.registre.contexte_brut_jours` ; `ia.retention_contexte_brut_jours` et `IA_REGISTRE_CONTEXTE_BRUT_JOURS` sont des alias. Point 6.
- **D-1246-9** — Paramètres de l'annexe D en configuration, avec leur défaut, jusqu'au registre des paramètres
  (`ia:parametre:regler`) : `IA_PROPOSITION_EXPIRATION_JOURS` (IA-P01, 30), `IA_PROPOSITION_GRACE_S` (300),
  `IA_REPONSE_DELAI_MAX_MS` (10 000, `ia.delai_reponse_max_s`), `IA_REGISTRE_CONTEXTE_BRUT_JOURS` (7).
  - Arbitrage du PO (16/12) : CONFIRME (30 j, grâce 300 s, plafond 10 s : valeurs provisoires). CHANGE : noms canoniques de `prd.md` `ia.proposition.expiration_jours`, `ia.reponse.delai_max_s`, `ia.registre.contexte_brut_jours` ; `IA_PROPOSITION_EXPIRATION_JOURS`, `IA_PROPOSITION_GRACE_S`, `IA_REPONSE_DELAI_MAX_MS`, `ia.delai_reponse_max_s`, `IA_REGISTRE_CONTEXTE_BRUT_JOURS` sont des alias. Point 6.
- **D-1246-10** — Les travaux (expiration, relais de la boîte d'envoi, purge) sont des **job schedulers BullMQ** à clé
  fixe (AD-37), dans le même processus ; les deux rôles d'AD-50 viennent avec le premier calcul lourd (1274). Redis
  entre dans la pile.
- **D-1246-11** — Les faits partent par une **boîte d'envoi** écrite dans la transaction, relayée aussitôt puis par le
  travail (au moins une fois ; dédoublonnage par `eventId`). Chaque message est validé par Ajv contre la copie épinglée,
  à l'émission et à la réception ; l'enregistrement dans Karapace vient avec la recette de l'IA (1255).
- **D-1246-12** — Une décision refusée n'émet aucun fait : une entrée `DECISION_REFUSEE` (avec le code) au registre et
  le journal ; le consommateur relit le statut par `GET`.
- **D-1246-13** — `AUTO` et `AUTO_SOUS_MANDAT` sont refusés sur une capacité `JURIDIQUE_OU_FINANCIER`
  (`TYPE_NON_AUTONOMISABLE`) : la première moitié d'AD-6 ; mandat et types d'action en 1247 et 1281.
  - Arbitrage du PO (16/12) : CONFIRME. Point 7.
- **D-1246-14** — `NON_SOURCEE` (une `ANALYSE` sans source n'est pas rendue) vient avec la provenance obligatoire
  (1247) ; `masquee` est au contrat dès `@1`.
  - Arbitrage du PO (16/12) : CONFIRME, sous condition : aucune capacité de famille `ANALYSE` n'est servie avant 1247. Point 8.
- **D-1246-15** — La file « à valider » : `PROPOSEE`, `expireLe` à venir, triée par `expireLe` puis `id`, `limite` ≤ 100
  (défaut 50), curseur `apres` ; elle rend `total` (même filtre). Le geste de décision appartient au module
  consommateur de la proposition (`vocabulaire`, `capacite`, `objetRef` disent lequel) : `ia` n'a pas de route de
  décision (AD-41).
  - Arbitrage du PO (16/12) : CONFIRME ; aucun tri par montant ou par dossier en 1.0. Point 9.

## Livraison (15 → 16/12)

- **PR** : plateforme **#60** (dev `287ff86`, étiquette annotée `contrats-ia-v2`) ; prospera-ia-service **#2**
  (dev `def6b1d`) ; annonce et fiche : stories #1454 ; clôture : stories #1462.
- **Preuves locales en Node 24** (sans CI GitHub) : plateforme 977/977, typecheck 0 ; ia-service jest 178/178
  hors Docker (35 sautés ; suite de contrat rendue robuste à la charge : délai de 30 s), build 0, tsc 0, lint des fichiers touchés 0 ; **mutation 19/19** (15
  au premier passage ; les 4 survivants, dont un introuvable, sont tués par `chaine.spec.ts`, `relais.spec.ts` et
  l'espion du rejeu : le rejeu ne rejoue pas la règle).
- **Passe Docker 1** (verrou 23:35 → 00:06, script autonome) : pile entière `up --wait` saine (kafka-ia sain avec
  les délais KRaft relevés) ; **`ia-local` ne publie aucun port** (`docker port` vide ; `ia-en-ligne`
  `127.0.0.1:3417`) ; **`/health` des deux profils** `ok` (MongoDB `rs0` primaire, Kafka `up`) ; suite de contrat
  de 1245 **par HTTP contre les deux conteneurs 15/15** ; travaux BullMQ planifiés (expiration, relais, purge) et
  consommateur abonné à `ia.proposition.decidee`. L'image `verification` de 1246 n'a pas été construite (BuildKit :
  « no such job », incident du poste) : le reste a été rejoué à la passe 2.
- **Passe Docker 2** : build de l'image `verification` en échec (BuildKit « no such job », puis 2 × 600 s en timeout), puis passe 3 sans build (MongoDB 8.0 seul, `test/mongo` depuis l'hôte) arrêtée à 30 min : poste à court de mémoire (fork 0xC0000017), même un seul test dépasse 140 s. **`test/mongo` (DepotMongo) et `test/pile` (décision par Kafka) ne sont pas prouvés** : à rejouer en tête de STORY-1268, à une heure creuse (délai de 60 s posé sur les deux suites, `6816a09`).
- **Reprise de 1245** : les trois points (`/health` des deux profils, contrat par HTTP, aucun port publié par
  `ia-local`) sont prouvés.

## Nommé pour plus tard

- **1268 (en tête)** : rejouer `test/mongo` et `test/pile` en Docker (non prouvés ici, poste saturé).
- **1247** : garde-fous (`NON_SOURCEE`, mandat, `SANTE_HORS_INSTANCE`) ; **1248** : catalogue, C11, garde de l'état
  publié ; **1268** : passerelle (origine `LANGAGE`) ; **1269** : rôle MongoDB du registre, ports de l'instance ;
  **1271** : forme asynchrone ; **1274** : deux rôles d'AD-50 ; **1255** : Karapace et recette.
- **→ D (1279 → 1281)** : déclarer la capacité au manifeste (C11) ; demander par le port avec le jeton de
  l'utilisateur ; garder la décision et publier `ia.proposition.decidee@1` ; la capacité elle-même (fiche et règle N0)
  s'ajoute dans `src/modules/ia/capacites/` : à demander à B (passation limitée) ou par B.
- **→ A (FE-181)** : la file est servie ; le geste « accepter / modifier / rejeter » passe par la route du module
  consommateur.
