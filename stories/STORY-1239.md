# STORY-1239 : NAEMA facultatif ; indicateurs calculés et gardés à chaque balance validée, sans affichage ; rien ne bloque sans NAEMA (P8, R6)

Status: done (2026-12-19 ; codée le 16/12 par le poste 2, `REGLES-DES-GROUPES.md` §1.11 ; groupe C, lot 9 n° 17, EPIC-286, 4 points).
Amendée P8 le 08/12/2026 (décision de l'utilisateur). Fiche écrite juste avant le code, annoncée dans « ⚠ Contrats » du
journal de C. Intégrée par le poste 1 : balance **#215** → `dev` `5aa06f1`, bilan **#227** → `dev` `8b34b8d`. Dépôts : `prospera-balance-service` (le code NAEMA ne bloque rien) et `prospera-bilan-service` (les
indicateurs gardés).

**Rempart :** R6 (données de tous les cabinets) · **Proposition :** P8 (les repères de secteur) · **Écran :** FE-183 (A,
amendée P8), **non fait ici** · **Registre des consentements :** STORY-1255 (B, lot 10), **hors de cette story**.
**Sources :** `coordination/PLAN-LOT-9-2026-12-08.md` §2.3 (P8), §5.5 **D-L9-6** ; `frontend-stories/FE-141.md` et
`stories/STORY-1076.md` (les 19 indicateurs) ; `frontend-stories/FE-183.md` (ce que l'écran attend).

## Pourquoi

P8 : le code NAEMA devient **facultatif**. S'il est saisi, il est gardé et les 19 indicateurs de l'analyse financière sont
calculés **et gardés à chaque balance validée**, sans aucun affichage ; sinon, rien ne bloque. D-L9-6 : « un dossier sans
NAEMA valide ses balances ; les 19 indicateurs sont calculés et gardés pour toute balance validée ; le NAEMA, s'il est
saisi, les classe. Rien n'est affiché ni ne sort sans le consentement de 1255. » Le but est d'amorcer des repères de
secteur (l'écran « par rapport au secteur » viendra après ≈ 300 dossiers consentants) sans rien demander de plus au cabinet.

## Ce que le code fait aujourd'hui (relevé du 16/12, `origin/dev`)

- **balance-service** : `codeNaema` est un champ **facultatif** du profil de la société (DTO `@IsOptional`, absent de
  `CHAMPS_BLOQUANTS_DSF`, vidable) ; la validation d'une balance, la création du dossier, la DSF ne le lisent pas. **Un
  seul endroit le réclame** : la complétude du profil le range parmi les champs *optionnels* qui font qu'un profil « n'est
  pas complet » (`complet: false`, `champsManquants` contient `codeNaema`) — FE-183 AC-2 interdit qu'un message le réclame.
- **bilan-service** : les 19 indicateurs sont **calculés à la lecture** (`AnalyseService`, lecture pure, « aucune
  persistance »), appréciés contre les repères du paquet pour le NAEMA du dossier (`normaliserNaema`, STORY-553/1076) ;
  rien n'est gardé. Le service reçoit la balance par deux faits (`balance.created`, `balance.etat.document.change`) qui **ne
  portent pas les lignes** ; ses soldes arrivent avec la création du jeu d'états (`creerBrouillon`, qui exige déjà
  `exigerBalancePortante` : balance **validée**) ou son rafraîchissement.

## Décisions retenues par défaut (contestables)

- **D-1239-1 — balance-service : `codeNaema` quitte la complétude.** Il sort de `CHAMPS_OPTIONNELS_DSF` : un profil sans
  NAEMA est `complet`, n'a aucun champ manquant à ce titre, et ne reçoit aucun avertissement. **Corrigé le 23/12** (le code
  du dossier est la seule source, arbitrage du 22/12) : le code se saisit au **dossier** (`dossier-service`), et c'est lui que
  `bilan-service` emploie pour classer (`codeNaemaDuDossierCourant`, `analyse.service.ts`) ; le profil le montre et ne
  l'enregistre plus. À la livraison du 19/12, le champ du profil était encore saisissable, gardé, vidable ; rien d'autre ne change (aucune route, aucun DTO, aucun fait renommé). Un test de non-régression prouve
  que création, mise à jour, complétude et lecture passent sans code.
- **D-1239-2 — bilan-service : le calcul a lieu quand le service tient les soldes d'une balance validée.** Il n'y a pas
  d'autre moment : le fait de validation ne porte pas les lignes, et le service n'a pas de jeton pour les redemander à
  `balance-service`. Donc à chaque **création** et chaque **rafraîchissement** d'un jeu d'états sur sa balance validée. Un
  appel est ajouté en fin de ces deux méthodes de `JeuEtatsService` (ajout minimal, aucune ligne existante modifiée).
  **Q-PO-1239-1** : faire porter les soldes par le fait de validation (couvrir une balance validée sans jeu) ? Défaut : non.
- **D-1239-3 — rien ne bloque, jamais.** Le calcul est tenté **après** l'écriture du jeu ; toute erreur est journalisée et
  avalée : la création ou le rafraîchissement du jeu réussit comme avant. Sans NAEMA : les indicateurs sont gardés, sans
  classement par secteur (`classeParNaema: false`). Avec NAEMA : ils sont gardés avec les verdicts que le paquet déclare pour
  ce secteur (`classeParNaema: true`, `codeNaema` normalisé).
- **D-1239-4 — le stockage.** Collection **`indicateurs_gardes`** (module neuf `bilan/indicateurs-gardes`, hors `analyse`
  pour ne pas gonfler le moteur), par dossier (`DossierScopedRepository`), **une ligne par `(organisation, dossier,
  balanceId)`**, écrite par `upsert` : rejouer le même fait ne crée rien de plus (idempotent), un second calcul sur la même
  balance **remplace** la ligne (le NAEMA a pu être saisi entre-temps ; pas de journal ici). Champs : `exercice`,
  `jeuEtatsId`, `balanceId`, `balanceVersion`, `referentiel {code, version}`, `statut` (`CALCULE` | `NON_APPLICABLE`),
  `codeNaema` (`null` sans), `classeParNaema`, `indicateurs[]` (le code, `n`, `n1`, l'unité et, quand le paquet en déclare
  un, le `niveau` du verdict), `nombre`, `gardeLe`. `@Prop` : `SchemaTypes.ObjectId` (REGLES §1.9).
- **D-1239-5 — jamais exposés.** Aucun agrégat, aucun fait sortant, aucun topic, **aucun nouveau consommateur Kafka**.
  Une seule lecture, **interne au dossier et sans aucune valeur** : `GET …/dossiers/{d}/bilan/indicateurs-gardes` rend, par
  balance, `{ exercice, balanceId, balanceVersion, nombre, classeParNaema, gardeLe }` — exactement ce que FE-183 affiche
  (« combien, pour quel exercice, sur quelle balance validée »). Ni valeur, ni verdict, ni code NAEMA.
- **D-1239-6 — effacement oui, export non.** La collection entre au plan d'effacement C13 (tout ce que le service tient de
  l'organisation part avec elle). Elle est **non exportée, justifiée** : une donnée dérivée de la liasse, que la route
  d'export ne doit pas faire sortir avant le consentement de 1255 (R6).
- **D-1239-7 — pas de reprise du passé.** Les balances validées avant la livraison ne sont pas recalculées ; leurs
  indicateurs seront gardés au prochain rafraîchissement de leur jeu. **Q-PO-1239-2** : un balayage de rattrapage ?
  Défaut : non.

## Questions au PO (avec leur défaut)

- **Q-PO-1239-1** — Une balance validée sans jeu d'états garde-t-elle ses indicateurs ? Il faudrait que le fait
  `balance.etat.document.change` porte les soldes (changement du contrat de B). Défaut : non, au moment du jeu (D-1239-2).
- **Q-PO-1239-2** — Rattrapage des balances déjà validées ? Défaut : non (D-1239-7).
- **Q-PO-1239-3** — Que devient la ligne quand l'entreprise **retire** son accord (STORY-1255) ? Défaut : elle reste, mais
  rien ne sort ; la règle de sortie est celle de 1255.

## Critères d'acceptation

1. **AC-1 (balance)** — Création, mise à jour, lecture et complétude d'un profil **sans** code NAEMA réussissent ;
   `complet: true` et `champsManquants` sans `codeNaema` ; un code saisi reste lu et gardé ; vidé, il n'est pas réclamé.
2. **AC-2 (bilan)** — Une balance validée dont le jeu d'états est créé ou rafraîchi garde ses indicateurs (une ligne, le
   `nombre` d'indicateurs de l'analyse) ; sans NAEMA : `classeParNaema: false`, `codeNaema: null` ; avec NAEMA : `true` et
   les verdicts du paquet.
3. **AC-3** — Rien ne bloque : si le calcul ou l'écriture lève, le jeu est créé ou rafraîchi quand même et l'erreur est
   journalisée.
4. **AC-4** — Idempotence : le même calcul rejoué laisse une seule ligne ; un second calcul la remplace.
5. **AC-5** — Aucune route ne rend de valeur d'indicateur gardé ; la route de lecture ne rend que des métadonnées ; aucun fait
   n'est publié ; la collection est au plan d'effacement et nommée « non exportée » au plan d'export.
6. **AC-6** — Isolation : la ligne et sa lecture sont celles de l'organisation et du dossier du contexte, jamais d'un autre.

## Hors périmètre

L'écran (FE-183, A) ; le **registre des consentements** et la finalité « repères sectoriels » (STORY-1255, B, lot 10) ;
tout agrégat entre dossiers, tout seuil d'anonymat, toute sortie vers une centrale (1255 et suivantes) ; l'écran « par
rapport au secteur » ; le rattrapage du passé ; la nomenclature NAEMA publiée par la console (écart 3 de FE-183).

## Demandes

- **→ A (FE-183)** : la route `GET …/bilan/indicateurs-gardes` rend le « combien / quel exercice / quelle balance » ; le
  code NAEMA s'écrit au **dossier**, et le profil de la société rend celui du dossier (corrigé le 23/12) ; sans code, la
  complétude ne dit plus rien.
- **→ B (1255)** : la lecture de l'état de l'accord et la règle de sortie sont à vous ; les indicateurs gardés sont au
  `bilan-service`, par dossier, **sans** route de valeur : à ouvrir par 1255, derrière le consentement.

## Livraison (poste 2, 16/12/2026)

**Statut : `code`** — `prospera-balance-service` PR **#215** (`MNV-1239`, tête `b1f8ce3`, base `dev`) et `prospera-bilan-service` PR **#227**
(`MNV-1239`, tête `27fafe7`, base `dev`), **non fusionnées**, à intégrer par le poste 1.

**Livré.** balance : `codeNaema` quitte `CHAMPS_OPTIONNELS_DSF` (D-1239-1) ; 3 tests neufs, attendus de l'e2e `GET /completude` mis à
jour. bilan : module `indicateurs-gardes` (collection `indicateurs_gardes`, règle pure, service, dépôt par dossier, route de métadonnées),
appel ajouté à la fin de `JeuEtatsService.creerBrouillon` et `recalculer`, plans C13 (effacement oui, export non justifié), `openapi.json`
régénéré. Aucun topic, aucun fait sortant, aucun consommateur Kafka neuf.

**Prouvé sans Docker.** balance : tsc, eslint ; `profil-societe` 24 suites sur 25, 366 tests ; mutation (NAEMA réclamé de nouveau) : 4 rouges.
bilan : tsc, build, eslint ; `indicateurs-gardes` 4 suites / 16 tests ; `jeu-etats.service.spec` 188/188 (5 neufs) ; plans C13 verts ;
`openapi.spec` 10/10 ; mutations (classement sans NAEMA, jeu sans balance, garde qui bloque, `upsert`, fuite du code, appel de création retiré) :
6/6 rouges sur l'assertion.

**Reste à prouver sur le poste 1.** `docker compose up` des deux services ; e2e sur vrai MongoDB (jeu sur balance validée ⇒ une ligne, rejeu ⇒
une ligne, index unique ; e2e `profil-societe` de balance) ; les 5 suites qui chargent `@confluentinc/kafka-javascript` (balance
`profil-societe.module.spec`, bilan `bilan.module.*.spec` x3 et `declaration-deposee-consumer.bootstrap.spec`) ; suite complète de bilan (non
rejouée : plus de 5 minutes par suite sous charge) ; régénération d'`openapi.json` après rebase sur `c/story-1234` et `a-ecarts-lot9`.

**Écarts.** Le fait de validation ne porte pas les lignes : une balance validée **sans jeu d'états** ne garde rien (Q-PO-1239-1) ; pas de
rattrapage du passé (Q-PO-1239-2) ; la règle de sortie au retrait de l'accord est celle de 1255 (Q-PO-1239-3). **→ A** : FE-183 lit
`GET …/bilan/indicateurs-gardes` pour le « combien / quel exercice / quelle balance » ; le code NAEMA s'écrit au dossier et le profil rend
celui du dossier (corrigé le 23/12) ; la complétude ne le réclame plus.

## Intégration (poste 1) — 2026-12-19

**Fusions** (« Rebase and merge », balance d'abord : aucune dépendance de contrat entre les deux PR) :
`prospera-balance-service` **#215** → `dev` **`5aa06f1`** (tête testée `fbb0c8e`) ; `prospera-bilan-service` **#227** → `dev`
**`8b34b8d`** (tête testée `4de0997`, arbre identique). Rebases sur `dev` (balance `f24fbec`, après FE-077 et les recopies
2.6 et 2.7 ; bilan `b780f85`, après 1234, 1237, 2.7, les cumuls et 1241) sans conflit textuel, `core.autocrlf=false` ;
`openapi:snapshot` rejoué dans les deux dépôts : `openapi.json` **inchangé**. Contrat inchangé (forme annoncée le 16/12).

**Défauts d'intégration corrigés à la source dans #227** (le contrôleur neuf arrive après STORY-1235, qui a pris le rang
précédent) : `dossier-scope.invariant.spec` (44 contrôleurs gardés, 38 nichés) et la batterie
`bilan-dossier-portee-collaborateur.e2e-spec` (38 contrôleurs, 26 hors consolidation ; la route neuve passe 857/857).
**Écart comblé** : `bilan.module.indicateurs-gardes.spec.ts` (7) — la garde est `@Optional()` dans `JeuEtatsService` : un
provider oublié ne casserait pas le démarrage et plus rien ne serait gardé, sans erreur ; le graphe réel de `BilanModule`
prouve que le jeu d'états la reçoit (cas voisin : privé d'elle, le module se compile encore et n'en porte plus).

**Ajouté :** `test/mongo/indicateurs-gardes.mongo-spec.ts` (paquet, production, calcul, read-model du dossier et repères
réels) ; `scripts/recette/1239/pile-1239.yml` et `gate-1239.mjs` dans les deux dépôts.

**Prouvé sur le poste 1** (commentaires « Preuves locales (sans CI GitHub) » des deux PR) :
- **balance** : lint, tsc, build 0 ; unitaires 337 suites, 6 880 réussis (dont `profil-societe.module.spec`, binaire Kafka
  chargé) ; e2e 42 suites, 2 661/2 661 (dont `profil-societe`) ; `docker compose up` (Nest démarré, 0 erreur de
  dépendance) ; **`gate-1239` 14/14** : profil créé, lu et `complet: true` **sans NAEMA**, aucun champ manquant ne le nomme ;
  `4711` saisi, gardé, relu et rangé en base ; vidé par `null` (champ retiré en base), plus réclamé ; témoin `sigle` réclamé.
- **bilan** : lint, tsc, build 0 ; unitaires 442/442 suites, 15 891 réussis (dont les quatre suites Kafka de la fiche) ;
  e2e 54 suites, 4 113/4 113 ; **repères sur vrai MongoDB 6 suites, 30/30** (`indicateurs-gardes` 7/7 : index unique, une
  ligne sans NAEMA avec 19 indicateurs en `ObjectId`, rejeu ⇒ une ligne, NAEMA saisi ⇒ ligne remplacée et classée,
  **cinq gardes simultanées ⇒ une ligne**, lecture sans valeur, isolation ; mutation `upsert` retiré : 6/7 rouges) ;
  `docker compose up` (Nest démarré, 0 erreur de dépendance) ; **`gate-1239` 13/13** : OpenAPI (une route en lecture,
  six métadonnées), 401, KYC/état publié/dossiers lus sur Kafka, index unique posé par le service au démarrage (E11000 sur
  un doublon), deux lignes relues sans valeur ni verdict ni code NAEMA, isolation par dossier.

**Reste ouvert** (inchangé) : Q-PO-1239-1 → 3 (défauts appliqués). **→ A (FE-183)** : rien ne change de forme ; la route
`GET …/bilan/indicateurs-gardes` est sur `dev`. **Note pour les intégrations suivantes** (#231, #236, #237) : un contrôleur
gardé de plus reprend les deux comptes ci-dessus (44/38 et 38/26 à ce jour).
