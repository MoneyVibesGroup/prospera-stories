# STORY-1245 : Le socle de `prospera-ia-service` : dépôt neuf, module `ia`, deux profils

Status: done (2026-12-15) — lot 9 de B, n° 1 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 1 ;
identifiant réservé par le plan).

**Épic :** EPIC-245 (le socle : `prospera-ia-service`, les deux façons de tourner ★) · FR-1 → FR-3, FR-8, FR-11, FR-25,
FR-30 → FR-32, FR-38, FR-39, FR-42, FR-43, FR-178, FR-186 · spine de l'IA commune AD-2 (trois modules, aucun import
croisé), AD-3 (un code, deux profils, liste fermée), AD-11 (isolation, `ORGANISATION_HORS_JETON` → `404`), AD-33
(route `sante`), AD-37, AD-47, AD-50, AD-51 (table unique des codes) ; spine de l'assistant AD-14 → AD-23 (ratifiées).
**Dépôts :** `prospera-ia-service` (neuf, créé par l'utilisateur le 15/12 ; `src/modules/automatisations/` est à D à
partir de 1281), `prospera-plateforme` (`contrats/ia/`, part « moteur » de B)
**Points :** 8 · **Rempart :** — · **Dépend de :** EPIC-155 (stack du moteur), EPIC-143 (manifestes au catalogue)
**Sources :** plan du lot 9 §4.2 (n° 1), §4.4 ; `epics-ia-commune-2026-11-13.md` (EPIC-245, « Fini quand ») ;
spine de l'IA commune ; manifestes `ia`, `assistant`, `automatisations` (`manifestes/`, écrits le 14/11). Code relu
avant la fiche : `prospera-comptabilite-service` `8f36ef9` (le socle de STORY-958 : `main.ts`, `app.module.ts`,
`config/`, `auth/`, `health/`, `kafka/`, `Dockerfile`, `docker-compose.yml`, CI), `platform-catalog-service` `fbb7fc3`
(`copies.json` : les trois manifestes y sont déjà ; `resolution-des-dependances.ts`), `prospera-plateforme` `42bc813`
(README, `test/contrats.test.ts`, `@prospera/point-de-decision` qui rend déjà `MODULE_DEPENDANCE_MANQUANTE`).

---

## Pourquoi

Toute l'IA du cabinet (et demain de l'assurance) vit dans un service qui n'existe pas encore. Avant la première
proposition (1246), il faut le service lui-même, ses trois modules et la règle qui les sépare, ses deux façons de
tourner sans branche de code, la table des codes qu'aucune story ne redéfinira, et la garde de CI qui empêche un module
d'appeler un modèle en direct.

## Ce qui existait déjà (relu avant la fiche)

- **Dépôt** : vide (créé par l'utilisateur le 15/12 à 10:53). `assistant-service` n'a jamais été codé : rien à renommer.
- **Manifestes** : `ia`, `assistant` (dépend de `ia`), `automatisations` (dépend de `ia`) sont écrits dans
  `prospera-stories/manifestes/` et **déjà recopiés au catalogue** (`copies.json`, garde des manifestes verte) ; la
  console refuse déjà une offre `assistant` sans `ia` (`@prospera/point-de-decision`, `MODULE_DEPENDANCE_MANQUANTE`).
  Rien à recopier dans cette story.
- **Modèle de forme** : le socle de `prospera-comptabilite-service` (STORY-958) : Nest 11, Node 24, MongoDB en jeu de
  répliques, Kafka de Confluent, relying party RS256/JWKS, santé bornée, Dockerfile à étage `verification`.
- **`prospera-plateforme`** : aucun `contrats/ia/`.

## Contrat annoncé avant la fusion (« ⚠ Contrats » du journal de B, 15/12)

`prospera-plateforme/contrats/ia/` (neuf, étiquette `contrats-ia-v1` après la fusion) :
- `codes-ia.json` (+ schéma draft-07 `@1`) : la table unique `(code, HTTP, catégorie)` d'AD-51 ; `ETAT` en 200, `REFUS`
  en 4xx, `ERREUR` en 5xx ; un code `interne` (`ORGANISATION_HORS_JETON`, `ORGANISATION_HORS_INSTANCE`,
  `ROLE_NON_AUTORISE`) est rendu `INTROUVABLE` (404). Fermées avant le port : les quatre états (`INDISPONIBLE`,
  `NON_INSTALLE`, `DEGRADE`, `CAPACITE_BIENTOT`), `MODULE_DEPENDANCE_MANQUANTE` 422, `SANTE_HORS_INSTANCE` 422,
  `PROMOTION_REFUSEE` 409, `FORMAT_NON_SUPPORTE` 415, `QUOTA_INFERENCE_DEPASSE` 429, les trois gates 403,
  `NON_AUTHENTIFIE` 401, `ERREUR_INTERNE` 500. 1246 **ajoute** ses codes (jamais ne change un statut).
- `profils-ia.json` (+ schéma `@1`) : `EN_LIGNE`, `LOCAL`, et les dix différences d'AD-3 dans l'ordre (`isolation`,
  `source-modele-langage`, `source-droits`, `gel`, `transport-modeles`, `garde-consentements`, `copie-calibration`,
  `preparation-lot`, `decision-promotion`, `calcul-n2`).

Routes servies par `prospera-ia-service` (cliché `openapi.json`) : `GET /api/v1/instance/{ia|assistant|automatisations}/
{organisationId}/sante` (C13 des trois manifestes). → A : rien à générer pour un écran (aucune route de client).

## Ce qui doit être vrai à la fin

1. `prospera-ia-service` : Nest 11, Node 24, `:3417`, MongoDB 8.0 (jeu de répliques exigé), client Kafka de Confluent
   (chargé à la construction seulement), relying party RS256/JWKS, `/api/v1/health` (MongoDB + Kafka bornés) et
   `/health/live` ; Dockerfile (`base`, `verification`, `build`, `runtime`) ; `docker-compose.yml` ; CI.
2. **Trois modules** : `ia`, `assistant`, `automatisations` (deux coques), chacun avec sa route `sante` ; `IA_MODULES`
   choisit ce qui est servi ; `assistant` ou `automatisations` sans `ia` ⇒ le service ne démarre pas
   (`MODULE_DEPENDANCE_MANQUANTE`), les dépendances lues dans les manifestes copiés à l'octet.
3. **Deux profils** : `IA_PROFIL` lu une fois, fermé ; un registre d'adaptateurs par différence d'AD-3 ; la différence 1
   (isolation) posée : en ligne l'organisation du jeton, en local en plus la seule de l'instance (`IA_ORGANISATION_ID`).
4. **Isolation** : toute route non publique porte `:organisationId` ; une autre organisation, un jeton sans organisation
   et une route inconnue rendent le **même** `404 INTROUVABLE` ; le code interne va au journal.
5. **Suite de contrat** identique contre les deux profils (même statut, même corps), jouée dans le processus par
   `npm test` et par HTTP contre les deux conteneurs.
6. **Balayage de CI** (dans `npm test`) : import croisé `assistant` ↔ `automatisations`, import de `ia` hors `public.ts`,
   SDK / hôte / chemin d'API d'un fournisseur hors de `src/modules/ia/passerelle/`, SDK dans `package.json`, nom de
   profil hors de `src/profil/`, adaptateur hors de la liste, base ou collection supprimée.
7. **Docker** : les deux profils sains dans la même pile ; `ia-local` ne publie aucun port.
8. `contrats/ia/` amorcé et gardé dans `prospera-plateforme` ; copies épinglées dans le service (empreintes, comparaison
   au voisin quand il est posé).

## Décisions retenues par défaut (contestables)

- **D-1245-1** — La garde de l'état publié (`IA_NOT_ENTITLED`, `ASSISTANT_NOT_ENTITLED`, `AUTOMATISATIONS_NOT_ENTITLED`)
  vient avec la **première route métier** (1246) : les seules routes du socle sont des routes d'instance (`sante`), que le
  moteur appelle quel que soit l'état publié (patron de STORY-975). Les trois codes sont déjà fermés dans la table.
  - Arbitrage du PO (16/12) : CONFIRME, sous condition. La garde `IA_NOT_ENTITLED` est un AC bloquant de la fiche 1248 ; aucune capacité métier (1249 et suivantes) ne fusionne avant elle. Voir `coordination/arbitrages-po-groupe-B-2026-12-16.md`, point 1.
- **D-1245-2** — Les manifestes ne changent pas : ils décrivent déjà le service (`:3417`, trois modules, routes `sante`).
  Le service en tient une copie à l'octet (`src/vendor/prospera-stories/`) d'où il lit les dépendances ; le catalogue a
  déjà la sienne. Aucune recopie au catalogue.
- **D-1245-3** — La table des codes et la liste d'AD-3 vivent dans `prospera-plateforme/contrats/ia/` (Consistency
  Conventions : « le contrat … dans `prospera-plateforme/contrats/ia/` ») et non dans le service : 1246 y ajoute le
  contrat de proposition, les clients générés y lisent les codes.
- **D-1245-4** — Un code interne est rendu `INTROUVABLE` (404, public), et une route inconnue rend le même corps : la
  réponse ne distingue pas « autre organisation » de « rien ici » (AD-5, AD-11).
  - Arbitrage du PO (16/12) : CONFIRME (`INTROUVABLE` 404 identique pour « autre organisation » et « rien ici »). Point 2.
- **D-1245-5** — Le profil local se prouve « sans port entrant » par l'absence de publication de son conteneur ; le
  balayage complet des ports d'une instance montée (`prospera-plateforme/scripts/balayage-instance.ts`, STORY-1190) se
  joue quand le service entre au gabarit d'instance (1269).
- **D-1245-6** — Le balayage de CI est un test jest (`scripts/balayage/`) plutôt qu'un script à part : il tourne dans
  `npm test`, donc dans toute CI et dans l'étage `verification`, et chaque règle est prouvée par une faute plantée.
- **D-1245-7** — La suite de contrat monte les deux profils **sans infrastructure** (ni MongoDB, ni Kafka) : rien du socle
  n'en dépend, et le binaire natif de Kafka est bloqué sur les postes (Smart App Control). `/health` se prouve en Docker.
- **D-1245-8** — Les routes de santé du processus sont hors du cliché OpenAPI (ce ne sont pas des routes de client) ; le
  cliché ne contient que les trois routes `sante`.

## Nommé pour plus tard

- **1246** : contrat de proposition (annexe B) dans `contrats/ia/`, port unique, registre, décision humaine, file « à
  valider » ; la garde de l'état publié (D-1245-1) ; Karapace et le premier fait (`ia.proposition.rendue@1`).
- **1268** : la passerelle (`src/modules/ia/passerelle/`, seul endroit permis par le balayage) ; différence 2 d'AD-3.
- **1247** : garde-fous ; **1248** : catalogue des capacités et pack cabinet (les `capacites` de la route `sante`).
- **AD-50** (deux rôles API et travailleur) : avec le premier travail BullMQ (expiration des propositions, 1246).
- **Désinstaller `ia` ne supprime rien (aller-retour)** : le socle ne stocke rien encore ; le balayage interdit déjà toute
  suppression de base ou de collection ; le test aller-retour vient avec le registre (1246).
- `auth-service` : ajouter `prospera-ia-service` à `AUTH_AUDIENCE` quand une route de client sera servie (1246).
- `src/modules/automatisations/` : à D (1281, 1282).

## Livraison (2026-12-15)

- **prospera-plateforme #59** → dev `efb2a3f`, tag annoté `contrats-ia-v1` : `contrats/ia/` contient `codes-ia.json`
  (18 codes, ETAT 200 / REFUS 4xx / ERREUR 500) et `profils-ia.json` (EN_LIGNE et LOCAL, les 10 différences d'AD-3),
  avec leurs schémas draft-07 fermés. Tests 971/971, mutation 4/4.
- **prospera-ia-service #1** → dev `0b6ca30` (rejeu de `ffa891a`, arbre identique). Dépôt créé par l'utilisateur.
  Livré : NestJS 11 sur :3417 en Node 24 ; MongoDB 8.0 en jeu de répliques ; client Kafka de Confluent chargé à la
  demande ; modules `ia`, `assistant` et `automatisations` (ces deux derniers en coquilles).
  Le profil est lu de façon fermée, avec un adaptateur par différence (isolation). La table unique des codes est servie
  par un filtre. `MODULE_DEPENDANCE_MANQUANTE` est levé au démarrage. Le balayage de CI couvre six règles.
  Les copies vendues sont épinglées par sha256 et l'instantané OpenAPI est figé.
  Preuves locales, sans CI GitHub :
  - lint 0, typecheck 0, build OK ;
  - jest 119/119 (contrat en processus sur les deux profils) ;
  - mutation 15/15.
- **Job `profils` (Docker) non joué.** Les deux images se construisent. `kafka-ia` est pourtant resté unhealthy en
  5 min : le broker perdait ses propres heartbeats KRaft sur un poste saturé, avec une config identique aux piles déjà
  prouvées. La pile a été abandonnée à 30 min, `down -v` fait et le verrou rendu. `/health`, le contrat en HTTP et
  « ia-local sans port publié » restent à rejouer en Docker. Ils le seront avec la première story qui touche la pile
  (1246).
- Manifestes inchangés : rien à faire au catalogue (D-1245-2).
- Fiche et annonce « ⚠ Contrats » avant le code : stories #1445.
