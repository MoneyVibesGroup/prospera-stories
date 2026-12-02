# STORY-1208 : Le code de parrainage de chaque cabinet, et son lien

Status: done (2026-12-02, groupe C, lot 8, n° 20 du plan ; prospera-paiement-service #130, `dev` `d20459e`) — fiche écrite juste avant le code (story neuve du plan),
d'après le plan du lot 8 (§3, ligne 20 ; §3.3, règles de l'utilisateur du 27/11 et D-L8-13 → 15), la demande de A
« → C (30/11, bloc FE-173 → FE-178 + AP-63) » (journal de A) et les écrans FE-178 (côté cabinet : « mon code et mon
lien ») et AP-63 (console : « le programme daté et versionné »), qui nomment tous deux STORY-1208 pour le programme.

**Service :** `prospera-paiement-service` (tenu par B ; C y tient `src/modules/parrainage` et `src/domain/parrainage`,
D-L8-13, §1.2) · **Points :** 5 · **Epic :** EPIC-282 (le parrainage entre cabinets)
**Dépend de :** rien (première story du parrainage).
**Débloque :** STORY-1209 (le code saisi ou ajouté jusqu'au premier paiement : résout un code, lit la version du
programme en vigueur et la fige sur le parrainage), 1210, 1211 ; FE-178 (« mon code, mon lien ») et AP-63 (le programme).

---

## Pourquoi

« J'envoie mon lien à un confrère en un geste » (FE-178). Chaque cabinet a un code lisible, `FONDATEUR-DIALLO`, et un
lien qui remplit ce code à l'inscription. Les valeurs du programme (3 mois au parrain, 1 mois au filleul, 30 jours sans
remboursement, 12 mois gagnés par an au plus) sont celles de l'utilisateur, **modifiables**, et ne s'appliquent qu'aux
parrainages rattachés après leur entrée en vigueur (D-L8-15) : ce sont des données datées et versionnées, jamais des
constantes du code.

## Ce qui est attendu (AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | **Un code unique par cabinet, lisible** : `PRÉFIXE-NOM` (préfixe du programme, nom du cabinet normalisé), par exemple `FONDATEUR-DIALLO` ; suffixe `-2`, `-3`… en cas de collision ; jamais deux codes pour un cabinet, jamais un code pour deux cabinets, même sous concurrence (plusieurs instances, veille et lecture simultanées). |
| AC-2 | **Attribué aux cabinets existants et à chaque cabinet créé**, sans toucher `auth-service`, et sans que rien ne dépende d'une action du cabinet. |
| AC-3 | **Le lien** qui remplit le code à l'inscription est servi avec le code (`GET /v1/parrainage/mon-code`). |
| AC-4 | **Le programme est une donnée datée et versionnée** : mois du parrain, mois du filleul, délai de remboursement, plafond annuel, préfixe ; une version publiée ne se réécrit jamais ; la version en vigueur à un instant se lit par sa date. Aucune valeur du programme n'est lue en dur par le code. |
| AC-5 | **L'équipe commerciale publie une version** (`parrainage:gerer`, surface de la plateforme) : date d'effet à partir du lendemain, une seule version programmée à la fois, motif obligatoire, auteur et date tracés ; refus nommés (codes dans les seules notes de conception, A les traduit en phrases). |
| AC-6 | **Un code attribué ne change plus** (renommage du cabinet, nouveau préfixe) : il a pu être partagé. |

## Décisions du groupe C avant le code (2026-12-02) — D-1208-1 → 12

- **D-1208-1 — Où, et ce qui est commun.** Tout vit dans `src/domain/parrainage` (pur : normalisation du nom, forme du
  code, contrôle et choix du programme, lien) et `src/modules/parrainage` (schémas, services, veille, contrôleurs,
  garde du droit). **Fichiers communs touchés : `src/app.module.ts`** (l'import de `ParrainageModule`), et, à la livraison, deux
  inventaires fermés des gardes de B (D-1208-14, 15), annoncés dans
  « ⚠ Communs » du journal de C, PR rebasée sur `origin/dev` juste avant la fusion, message à B. Aucun schéma
  d'événement, aucun fait publié, aucun manifeste (`paiement` n'en publie aucun au catalogue : rien à recopier), aucune
  migration (deux collections neuves, index posés par Mongoose au démarrage comme partout dans le service).
- **D-1208-2 — La source des cabinets : le read-model `OrgIdentite` de `paiement`, en lecture seule (voie la moins
  couplée).** `paiement` projette déjà `identity.org.created` et `identity.org.updated` d'`auth-service` (STORY-239,
  dossier `read-models` de B) : identifiant, dénomination, statut. Le parrainage le **lit** (comme les abonnements, les
  cloches, les avis le font déjà), sans rien y changer. Écartés : (a) un groupe Kafka propre sur `identity.*` (second
  jeu d'offsets, supervision, réglage commun, et la même limite de rétention) ; (b) étendre la projection de B (fichier
  commun, pour un champ dont on n'a pas besoin) ; (c) appeler `auth` à chaud ; (d) toucher la route d'inscription
  (interdit par D-L8-14).
- **D-1208-3 — Deux portes, un seul cas d'usage idempotent.** (1) **La veille des codes** (minuterie de
  `modules/parrainage`, toutes les 60 s par défaut, `PARRAINAGE_VEILLE_INTERVALLE_MS`, `0` l'arrête) attribue un code à
  toute organisation du read-model qui n'en a pas, par lots de 100, 20 lots au plus par tour : **les cabinets existants
  au premier tour**, chaque cabinet créé dans la minute qui suit sa projection. (2) **`GET /v1/parrainage/mon-code`
  l'attribue au premier besoin** : une organisation absente du read-model (son `identity.org.created` est sorti de la
  rétention de Kafka avant le premier démarrage de `paiement`) reçoit son code quand elle le demande. Deux index
  uniques (organisation ; code) tiennent l'unicité : la veille de plusieurs instances et la lecture concurrente ne
  produisent jamais deux codes ; un conflit sur l'organisation rend le code déjà attribué, un conflit sur le code passe
  au rang suivant (25 essais au plus, puis 409 `ATTRIBUTION_CONCURRENTE`).
- **D-1208-4 — La forme du code : `PRÉFIXE-SOUCHE`, puis `PRÉFIXE-SOUCHE-2`, `-3`…** La souche vient de la dénomination :
  accents retirés, majuscules, tout autre caractère que `A-Z0-9` sert de séparateur ; **les mots génériques sont
  retirés** (liste fermée : formes juridiques `SA`, `SARL`, `SARLU`, `SAS`, `SASU`, `SCP`, `SCS`, `SNC`, `GIE`, `SUARL`,
  `ETS` ; `CABINET`, `ETABLISSEMENT(S)`, `ASSOCIE(S)`, `EXPERT(S)`, `EXPERTISE`, `COMPTABLE(S)`, `CONSEIL(S)`, `AUDIT`,
  `GROUPE`, `CIE`, `COMPAGNIE` ; mots outils `ET`, `DE`, `DU`, `DES`, `D`, `L`, `LA`, `LE`, `LES`, `AU`, `AUX`, `EN`) ;
  les **deux premiers mots significatifs**, joints par `-`, 20 caractères au plus (coupés au mot, sinon net). Rien de
  significatif : les mots tels quels ; dénomination inconnue ou vide : `CABINET`. « Cabinet Diallo & Associés » →
  `FONDATEUR-DIALLO` ; « SARL Kossi Mensah Expertise » → `FONDATEUR-KOSSI-MENSAH`. Collision : rang = plus grand rang
  existant de la même racine + 1. Le code est stocké en majuscules ; la saisie d'un code (1209) se normalise par la même
  fonction (`normaliserLeCodeSaisi` : espaces et `_` → `-`, casse et accents ignorés).
- **D-1208-5 — Un code attribué ne change plus** (AC-6). Il garde la trace de son attribution : dénomination lue, préfixe
  et version du programme du moment, origine (`VEILLE` ou `DEMANDE`), date. Un renommage du cabinet ou un nouveau
  préfixe ne touche que les codes attribués ensuite.
- **D-1208-6 — Qui reçoit un code : toute organisation connue de `paiement`, sauf la plateforme.** Le read-model ne
  porte pas le métier (`vertical`) ; un code n'ouvre aucun droit et n'offre rien à lui seul : c'est 1209 qui décide d'un
  rattachement. L'organisation plateforme (`ORGANISATION_PLATEFORME`, Money Vibes) n'en reçoit jamais : la veille
  l'écarte, et sa demande rend le `404` commun.
- **D-1208-7 — Le lien.** `lien` = l'URL absolue de l'inscription de l'instance (réglage `PARRAINAGE_URL_INSCRIPTION`,
  http ou https) avec le paramètre **`parrainage=<code>`** (ajouté proprement à une URL qui porte déjà des
  paramètres). Réglage absent ou invalide : **`lien: null`**, jamais une adresse inventée ; le code reste servi. Le
  paramètre `parrainage` est le contrat avec l'écran d'inscription (A, FE-178 ; le champ et le lien qui le remplit sont
  des écrans, D-L8-14).
- **D-1208-8 — Le programme, donnée datée et versionnée** (AC-4). Collection `parrainage_programmes`, **en ajout seul**
  (aucune mise à jour ni suppression dans le code, garde sur les sources) : `version` (entier, unique, croissant),
  `entreEnVigueurLe`, `prefixe`, `moisOffertsAuParrain`, `moisOffertsAuFilleul`, `delaiAvantValidationJours` (D-1208-13),
  `plafondDeMoisParAn`, `origine` (`AMORCAGE` | `PUBLICATION`), `publiePar`, `publieLe`, `motif`. **En vigueur à un
  instant** : la version de plus grande date d'effet ≤ instant. **La version 1 est amorcée au démarrage** si la
  collection est vide (valeurs de l'utilisateur du 27/11 : `FONDATEUR`, 3, 1, 30, 12, en vigueur le 2026-11-27), par un
  `upsert` idempotent ; ces valeurs vivent dans **un seul fichier de données d'amorçage** que seule l'amorce importe
  (garde). 1209 → 1211 liront la version **figée à la naissance du parrainage** (D-L8-15).
- **D-1208-9 — Publier une version** (AC-5, AP-63 point 2). `POST /v1/parrainage/programmes`, surface de la plateforme
  (`@SurfacePlateforme`, `404` commun hors Money Vibes), droit **`parrainage:gerer`** (droit de plateforme du rôle
  « Équipe commerciale », lu dans `perms[]` du jeton par une garde du module ; **→ D**, qui tient `auth`). Corps : les
  quatre valeurs, `prefixe` facultatif (repris de la version précédente), `entreEnVigueurLe` (date ISO), `motif` (3 à
  500 caractères). Règles : entiers bornés (mois du parrain et du filleul 0 → 24, délai 1 → 365 jours, plafond 0 → 120,
  préfixe `^[A-Z][A-Z0-9]{1,15}$`) ; date d'effet **à partir du lendemain** (minuit UTC, l'heure de Lomé) ; **une seule
  version programmée à la fois** ; jamais réécrite. Refus : 422 `PROGRAMME_INVALIDE` (champs nommés), 422
  `DATE_D_EFFET_TROP_TOT`, 409 `PROGRAMME_DEJA_PROGRAMME`, 409 `PUBLICATION_CONCURRENTE`, 403 sans le droit.
  `GET /v1/parrainage/programmes` (même porte, même droit) : la version en vigueur, la version programmée et l'historique.
- **D-1208-10 — Lire son code : tout membre du cabinet, sans droit.** Le code est fait pour être partagé ; l'écran le
  réserve à l'associé (FE-178, question 1). Le gate d'accès d'AD-16 (e-mail vérifié, KYC approuvé, module `paiement`
  actif) s'applique comme à toute route métier du service (invariant de STORY-239, aucune exception ouverte) : voir la
  question ci-dessous.
- **D-1208-11 — La réponse de `GET /v1/parrainage/mon-code`** : `{ code, lien, attribueLe, programme: { version,
  entreEnVigueurLe, moisOffertsAuParrain, moisOffertsAuFilleul, delaiAvantValidationJours, plafondDeMoisParAn } }` — le
  programme **en vigueur** (ce qu'un parrainage rattaché aujourd'hui obtiendrait), sans le préfixe ni la trace.
- **D-1208-12 — Hors de 1208** : résoudre un code à l'inscription (le bandeau « Vous venez de la part de… », route
  publique) et le rattacher, les refus `AUTO_PARRAINAGE`, `PARRAINAGE_TROP_TARD`… : **1209** ; la piste commune des
  gestes (`GET …/gestes`) : 1209, qui y lira aussi les versions publiées (auteur, date, motif sont sur la version).

### Question au PO (choix par défaut retenu)

- **❓ Un cabinet sans le module `paiement` actif (ou au KYC non approuvé) voit-il son code ?** Le gate d'AD-16 couvre
  toute route métier de `paiement` ; l'ouvrir au seul parrainage est une exception à l'invariant de STORY-239, tenu par
  B. **Défaut : le gate s'applique** ; l'équipe commerciale lit tout code par la console (1209). L'autre choix : une
  exception nommée pour `modules/parrainage` (authentifié, sans KYC ni module), décidée avec B.

## Routes (paiement, sous `/api/v1`)

| Route | Porte | Réponse |
|---|---|---|
| `GET /parrainage/mon-code` | gate d'AD-16, tout membre | `{ code, lien, attribueLe, programme }` ; plateforme : 404 |
| `GET /parrainage/programmes` | surface plateforme, `parrainage:gerer` | `{ enVigueur, programmee, versions[] }` |
| `POST /parrainage/programmes` | surface plateforme, `parrainage:gerer` | 201, la version publiée ; 422 / 409 nommés |

## Livraison (2026-12-02) — groupe C, lot 8, n° 20 du plan

**Code :** `prospera-paiement-service` **#130**, fusionnée en rebase, `dev` **`d20459e`** (arbre identique au commit
poussé `2b847ac`). Annonces avant le code et avant la fusion : docs #1277 (`main` `1a67a83`), #1279 (`d45df77`), #1282
(`e4cccdb`). **Droit servi par D** : `parrainage:gerer`, droit de plateforme dans `perms[]` (auth-service #66, `dev`
`5173e39` ; rôle système `PLATFORM_SALES`, « Équipe commerciale », qui n'a que ce droit, et `PLATFORM_ADMIN` ; docs
#1278 ; recopie de `permission.enum.ts` par B).

### Décisions prises à la livraison — D-1208-13 → 16

- **D-1208-13 — Le délai du programme s'appelle `delaiAvantValidationJours`**, et non `delaiDeRemboursementJours` :
  l'invariant AC-4 de `paiement` (`aucun-remboursement.invariant.spec.ts`) refuse tout identifiant `rembours` ou
  `refund` dans le code de production, parce que le service ne rembourse jamais. Le sens est le même : les jours sans
  remboursement avant la validation (D-L8-15). Annoncé au journal avant la fusion.
- **D-1208-14 — L'organisation plateforme se lit par sa porte** (`PorteDeLaPlateforme.organisation()`, la question « qui
  est la plateforme ? » sans jeton), jamais dans le réglage : invariant de STORY-289. La veille et la lecture l'écartent
  toutes deux (casse ignorée ; réglage absent ou mal formé : personne n'est écarté, rien ne lève).
- **D-1208-15 — La veille des codes est inscrite aux porteurs de minuterie** (`PORTEURS_DE_MINUTERIE`,
  `ecriture-argent.invariant.spec.ts`, fichier commun annoncé) : elle choisit les organisations sans code et délègue ;
  elle ne date aucun fait et n'écrit aucun fait d'argent ; une minuterie perdue retarde un code, que la première lecture
  du cabinet attribue de toute façon. Elle est aussi à l'inventaire des surfaces plateforme pour le contrôleur du
  programme (`surfaces-plateforme.invariant.spec.ts`).
- **D-1208-16 — Le doublon d'index se lit au premier champ** (`keyPattern`, sinon le nom de l'index dans le message,
  coupé au premier `_1`) ; un doublon illisible remonte tel quel, jamais pris pour un autre.

### Preuves

- **Node 24** (image `verification`, archive du commit) : suite unitaire complète **364 suites, 5 080 tests** (2 ignorés
  d'origine) ; parrainage et invariants 272 tests ; `tsc`, lint des fichiers touchés, `npm run build` : 0.
- **Conformité sur MongoDB 7 réel** (`test/parrainage.conformite-spec.ts`) **7/7** : index uniques posés ; cinq
  instances qui amorcent : une seule version 1 ; vingt cabinets « Diallo » en même temps : vingt codes, rangs 1 → 20 ;
  dix lectures concurrentes du même cabinet : un code ; deux veilles concurrentes sur 230 cabinets : un code chacun,
  plateforme exclue, aucun doublon ; cabinet absent du read-model : `FONDATEUR-CABINET`, puis `-2` ; cinq
  publications concurrentes : une seule version, les autres 409.
- **Pile de STORY-976 + surcouche 1208** (`grp-c`, image runtime) saine ; **recette 30/30**
  (`scripts/recette/1208/recette-1208.py`) : deux cabinets de même nom nés chez auth reçoivent `FONDATEUR-<NOM>` et
  `-2` par la veille sans aucune action ; `mon-code` rend le code, le lien `…/inscription?parrainage=<code>` et le
  programme 3 / 1 / 30 / 12 ; un cabinet absent du read-model reçoit son code à la demande, le même à la relecture ;
  plateforme 404 ; cabinet sans module 403 ; console : 404 hors plateforme, 403 sans le droit, 422 nommés, 422 le jour
  même, 400 champ inconnu, 201 version 2 (préfixe repris, trace en base), 409 déjà programmée, la version 1 reste en
  vigueur ; deux index uniques ; aucune dénomination dans le journal ; `/health` 200. Journal du service : 0 erreur
  (niveau 50), aucune réponse 500.
- **Mutations 46/46 tuées** (domaine, services, veille, garde, doublon, vues ; `mutations-1208.mjs`).
- Verrou Docker : 15:32 → 15:56 et 16:20 → 16:26, rendu par `trap` ; aucun conteneur `grp-c` restant.

### Ce qui reste ouvert

- La question au PO sur le gate d'AD-16 (défaut appliqué : le gate s'applique).
- Le réglage `PARRAINAGE_URL_INSCRIPTION` de chaque instance (sans lui, `lien: null`) : à poser au gabarit de l'instance
  quand A fixe l'adresse de l'inscription (FE-178, question 6).
- Le relais du BFF de la console (B, demande de A du 30/11).

## Hors périmètre

Le rattachement et ses refus (1209), la validation (1210), la prolongation et le plafond appliqué (1211) ; les écrans
(A, FE-178, AP-63) ; le relais du BFF de la console (B, demande de A du 30/11).
