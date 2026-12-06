# STORY-1209 : Le code saisi à la création du compte, ou ajouté jusqu'au premier paiement

Status: done (2026-12-06, groupe C, lot 8, n° 21 du plan ; prospera-paiement-service #131, `dev` `ca06a94`) — fiche écrite juste
avant le code (story neuve du plan), d'après le plan du lot 8 (§3, ligne 21 ; §3.3, D-L8-13 → 15), la demande de A « → C (30/11, bloc FE-173 → FE-178
+ AP-63) » (journal de A, points 1 → 3) et les écrans FE-178 (côté cabinet : le code à l'inscription, « Mon propre
parrain ») et AP-63 (console : « Rattacher un code », la piste des gestes).

**Service :** `prospera-paiement-service` (tenu par B ; C y tient `src/modules/parrainage` et `src/domain/parrainage`,
D-L8-13, §1.2) · **Points :** 5 · **Epic :** EPIC-282 (le parrainage entre cabinets)
**Dépend de :** STORY-1208 (codes, programme daté et versionné ; paiement #130, `dev` `d20459e`) ; droit
`parrainage:gerer` (servi par D : auth #66, `dev` `5173e39`).
**Débloque :** STORY-1210 (la validation à J+30 lit les parrainages `EN_ATTENTE` et leur programme figé), 1211 ;
FE-178 (le code à l'inscription, « Mon propre parrain ») et AP-63 (« Rattacher un code », la piste des gestes).

---

## Pourquoi

« Le cabinet qui arrive par le lien d'un confrère ne doit rien perdre, même s'il oublie le code ou si le code est mal
saisi » (FE-178). Le code se rattache **après** la création du compte (D-L8-14) : un code faux ne bloque jamais
l'inscription, et la règle « jusqu'au premier paiement » couvre l'oubli. L'équipe commerciale rattache le code qu'un
cabinet a oublié, avec un motif qui reste (AP-63).

## Ce qui est attendu (AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | **Le code se rattache juste après l'inscription, sans toucher la route d'inscription d'`auth-service`** ; un échec du rattachement n'empêche jamais la création du compte (elle est déjà faite, par une autre route, dans un autre service). |
| AC-2 | **Le cabinet l'ajoute lui-même jusqu'au premier paiement** (`POST /v1/parrainage/rattachement`) ; il lit où il en est (`GET /v1/parrainage/mon-parrain`). |
| AC-3 | **L'équipe commerciale le rattache pour un cabinet** (droit `parrainage:gerer`, surface de la plateforme), **motif obligatoire**, auteur et date tracés ; jusqu'au premier paiement aussi. |
| AC-4 | **Refus nommés** : `PARRAINAGE_TROP_TARD` après le premier paiement ; `AUTO_PARRAINAGE` (son propre code ; un cabinet de même NIF quand le NIF sera connu, D-1209-7) ; `PARRAINAGE_DEJA_RATTACHE` (un seul parrain, même sous concurrence) ; `PARRAINAGE_CODE_INCONNU`. Codes dans les seules notes de conception : A les traduit en phrases. |
| AC-5 | **Le parrainage naît `EN_ATTENTE`**, jamais validé à sa création, avec **la version du programme figée** (celle en vigueur à l'instant du rattachement, D-L8-15). |
| AC-6 | **La piste des gestes** (`GET /v1/parrainage/gestes`, console) : programme publié, code rattaché ; qui, quand, quoi, pourquoi. |

## Décisions du groupe C avant le code (2026-12-02) — D-1209-1 → 13

- **D-1209-1 — Où, et ce qui est commun.** Domaine pur `src/domain/parrainage/rattachement.ts` (ordre des refus, motif,
  programme figé) ; module `src/modules/parrainage` : schéma `parrainage_parrainages`, service des rattachements, lecture
  du premier paiement, contrôleur du filleul, contrôleur de la console. **Fichiers communs touchés : deux inventaires
  fermés des gardes de B** — `src/modules/read-models/guards/acces-paiement.invariant.spec.ts` (une exception énumérée au
  gate, D-1209-3) et `src/modules/surfaces-plateforme.invariant.spec.ts` (le contrôleur de la console). Annoncés dans
  « ⚠ Communs », PR rebasée sur `origin/dev` juste avant la fusion, message à B. `app.module.ts` ne bouge pas
  (`ParrainageModule` y est déjà). Aucun fait publié, aucun schéma d'événement, aucun manifeste, aucune migration (une
  collection neuve, index posés par Mongoose au démarrage).
- **D-1209-2 — Comment une inscription se voit, et la voie retenue (la moins couplée).** Relevé du 02/12 :
  `POST /auth/register` rend `{ organizationId, slug, userId, email, message }` **sans jeton** (la session vient après
  la vérification de l'e-mail et la connexion) ; `identity.org.created` porte `orgId, name, slug, country, status,
  createdByUserId` et **aucun champ libre** ; `paiement` le projette déjà dans le read-model `OrgIdentite` (STORY-239).
  Le code ne peut donc pas voyager **par** l'inscription sans toucher `auth`. **Retenu : l'écran garde le code** (le
  paramètre `parrainage` du lien, ou le champ « Code de parrainage (facultatif) ») et le **dépose à la première session
  du compte** par `POST /v1/parrainage/rattachement { code }` ; la réponse dit si le code est retenu (FE-178 : « la
  confirmation dit si le code a été retenu »). Un échec (code faux, service injoignable, écran fermé) ne touche pas le
  compte, déjà créé ; « jusqu'au premier paiement » (le cabinet sur « Abonnement », ou l'équipe commerciale) le
  rattrape. **Écartés** : (a) un champ dans `POST /auth/register` ou dans `identity.org.created` (D-L8-14 l'interdit,
  et c'est un contrat d'`auth`) ; (b) une route publique qui recevrait l'`organizationId` rendu par l'inscription
  (n'importe qui pourrait rattacher son propre code à un cabinet qui vient de naître : un `ObjectId` se devine) ; (c) un
  consommateur `identity.*` de plus (rien n'y porte le code).
- **D-1209-3 — Les routes du filleul sont hors du gate d'AD-16, par une exception énumérée.** Le gate (e-mail vérifié,
  KYC approuvé, module `paiement` actif) garde le chemin de l'argent **du cabinet** ; un cabinet qui vient de naître
  n'a ni KYC approuvé ni module `paiement` (il peut même ne jamais l'acheter) : sous le gate, le rattachement « juste
  après l'inscription » serait impossible pour presque tous les filleuls. Le contrôleur du filleul
  (`parrainage/rattachement.controller.ts` : `GET mon-parrain`, `POST rattachement`) ne porte donc pas
  `@RequiresPaiementAccess()` ; il reste derrière le jeton (`JwtAuthGuard`) et l'e-mail vérifié (`EmailVerifiedGuard`),
  globaux, et l'organisation vient du jeton. Il ne lit et n'écrit que le parrainage de l'organisation du jeton ; il ne
  touche aucune créance, aucun encaissement, aucun contrat. L'invariant de STORY-239 (« aucun contrôleur métier sans le
  gate ») gagne une **liste fermée** d'exceptions (un fichier), avec sa raison, et une garde qui rougit si un fichier de
  la liste disparaît ou porte le gate. `GET mon-code` (1208) **reste sous le gate** : sa question au PO est inchangée.
- **D-1209-4 — Le « premier paiement » : la première échéance d'abonnement intégralement réglée.** C'est la condition
  exacte de `paiement.abonnement.echeance.encaissee` (STORY-278 : `estSoldee` sur le restant certain), celle qui ouvre
  les droits et celle que 1210 lira (« premier versement payé »). Lue dans `paiement`, **en lecture seule et par les
  portes de B** : les contrats d'abonnement de l'organisation (tous statuts, un contrat résilié a pu être payé), leurs
  créances d'échéance par la recherche de `CreancesProjetees` (chez la plateforme, module `ABONNEMENT`, référence
  `<CONTRAT>-`, tête de `referenceDEcheance` ; par pages de 100), et le solde décomposé de chacune
  (`SoldesDeCreances.decomposer`), jusqu'à la première soldée. Aucun contrat : aucun paiement. Un versement partiel ne
  ferme pas la fenêtre. (Amendé à la livraison, D-1209-15.)
- **D-1209-5 — La course entre le rattachement et le premier paiement est tranchée par 1210.** La lecture du premier
  paiement précède l'écriture du parrainage ; un paiement soldé dans la même seconde peut passer entre les deux. Le
  parrainage garde `rattacheLe` : **1210 annule (motif nommé) un parrainage rattaché après l'encaissement de la première
  échéance du filleul** (date du fait `echeance.encaissee`). Écrit pour 1210.
- **D-1209-6 — L'ordre des refus** (amendé avant le code par la condition 3 de B, D-1209-14). D'abord ce qui ne
  dépend que du filleul : (1) un parrainage existe déjà : 409 `PARRAINAGE_DEJA_RATTACHE` (dit avant « trop tard » :
  c'est l'information vraie, quel que soit le paiement) ; (2) le premier paiement est fait : 409
  `PARRAINAGE_TROP_TARD`. Puis le code : (3) mal formé ou sans titulaire : 422 `PARRAINAGE_CODE_INCONNU`, le même mot
  pour mot ; (4) le code du cabinet lui-même : 422 `AUTO_PARRAINAGE`. **Un seul parrain** : index unique sur le
  filleul ; deux rattachements concurrents, un seul réussit, l'autre reçoit `PARRAINAGE_DEJA_RATTACHE`. La plateforme
  n'est jamais filleule (404 commun, comme `mon-code`).
- **D-1209-7 — Le même NIF.** Le NIF d'un cabinet n'est connu **nulle part** aujourd'hui (relevé du 02/12 : ni `auth`,
  ni `kyc-service`, ni `prospera-cabinet-service`, ni `paiement`). `AUTO_PARRAINAGE` couvre donc le propre code ; le
  refus « même NIF » attend une source (la demande de A à B du 30/11, « NIF inconnu de `paiement` au moment du
  parrainage », reste ouverte). Le jour où le NIF est projeté, c'est une règle de plus dans le domaine, au même rang.
- **D-1209-8 — Le parrainage naît `EN_ATTENTE`, programme figé.** Collection `parrainage_parrainages` : filleul
  (unique), parrain, code (tel qu'attribué), `statut` (`EN_ATTENTE` ; `VALIDE` et `ANNULE` seront posés par 1210),
  `programme` figé (`version`, `moisOffertsAuParrain`, `moisOffertsAuFilleul`, `delaiAvantValidationJours`,
  `plafondDeMoisParAn` de la version en vigueur à l'instant du rattachement), `rattacheLe`, `origine` (`CABINET` |
  `EQUIPE_COMMERCIALE`), `rattachePar` (l'utilisateur du jeton), `motif` (console). En 1209, la collection est en
  ajout seul (la garde du module tient) ; 1210 y ouvrira les transitions.
- **D-1209-9 — Côté cabinet, tout membre peut rattacher**, comme il lit `mon-code` : un rattachement ne coûte rien au
  cabinet (il lui offre un mois), et un droit de plus demanderait `auth` pour peu ; l'écran réserve le geste à
  l'associé (FE-178, question 1). Corps `{ code }`, rien d'autre (`forbidNonWhitelisted`).
- **D-1209-10 — Côté console.** `POST /v1/parrainage/rattachements { organisationId, code, motif }`, surface de la
  plateforme (`@SurfacePlateforme`, 404 commun hors Money Vibes), droit `parrainage:gerer` ; motif de 3 à 500
  caractères ; le cabinet doit être connu de `paiement` (read-model `OrgIdentite`), sinon 404 `CABINET_INTROUVABLE` (la
  plateforme aussi) ; `organisationId` mal formé : 422 `RATTACHEMENT_INVALIDE` (champs nommés). Mêmes refus que le
  cabinet.
- **D-1209-11 — `GET /v1/parrainage/mon-parrain`** : `{ parrainage, ajoutPossible, raison }` — `parrainage` `null` ou
  `{ code, parrain: { denomination }, statut, rattacheLe, origine, programme }` (le programme figé, sans préfixe ni
  trace) ; `ajoutPossible` faux et `raison` (`PARRAINAGE_DEJA_RATTACHE` ou `PARRAINAGE_TROP_TARD`) quand l'écran ne
  doit plus proposer le champ. La réponse de `POST rattachement` est la même forme (201).
- **D-1209-12 — La piste des gestes** (D-1208-12) : `GET /v1/parrainage/gestes?limite=` (console, même porte, même
  droit) : les versions **publiées** du programme (l'amorce n'est pas un geste) et les rattachements (du cabinet et de
  l'équipe), du plus récent au plus ancien ; `{ nature, le, par, motif, details }` ; 100 par défaut, 500 au plus. 1210
  y ajoutera les annulations.
- **D-1209-13 — Hors de 1209** : la résolution publique d'un code avant la création du compte (le bandeau « Vous venez
  de la part de… ») — voir la question ; la liste des parrainages de la console et l'annulation motivée avant J+30 :
  **1210** ; les notifications au parrain et au filleul : **1211** (→ D).

### Décisions prises à la livraison — D-1209-14 → 16

- **D-1209-14 — Les trois conditions de B pour l'exception au gate** (réponse de B du 02/12, sans opposition), chacune
  tenue par une garde ou un test : (1) **l'organisation du filleul vient du jeton**, jamais du corps ni de l'URL
  (garde du module : aucun `@Param`, `@Query`, `@Headers`, `@Req`, aucun `organisationId` dans le contrôleur du
  filleul ; son corps `RattacherMonCodeDto` n'a qu'un champ, `code` ; `forbidNonWhitelisted` rend 400 sur tout autre) ;
  (2) **le rattachement est unique** : aucune route ne change un parrain, pas même la console (409
  `PARRAINAGE_DEJA_RATTACHE` des deux côtés ; garde : le service n'a qu'une écriture, la création ; index unique) — un
  changement par la console avec `parrainage:gerer`, que B admettait, n'est pas ouvert en 1209 (AP-63 le range dans
  « pas encore ») ; (3) **le dépôt est borné en débit et ne permet pas d'énumérer les codes** : `@Throttle` de dix
  essais par adresse et par dix minutes sur `POST rattachement` (garde sur la source), l'état du filleul dit avant le
  code (D-1209-6 : déjà rattaché ou trop tard, un code connu et un code inconnu reçoivent la même réponse ; mal formé et
  inconnu, le même refus mot pour mot), et `GET mon-parrain` ne rend du parrain que son nom d'affichage (ni
  identifiant, ni autre donnée).
- **D-1209-15 — Les créances d'échéance se lisent par `CreancesProjetees`**, jamais par le modèle des créances :
  l'invariant de STORY-251 (`creance-materialisation.invariant.spec.ts`) réserve son injection à ce seul service. La
  première écriture (motif ancré sur `_id`) l'a fait rougir ; corrigée avant le push, sans toucher un fichier de B
  (import de `CreancesModule`).
- **D-1209-16 — Le débit se compte par adresse et par route** (`IpThrottlerGuard` du service, global), en mémoire du
  processus : une pile relevée remet le compteur à zéro (la recette le dit).

### Questions au PO (choix par défaut retenu)

- **❓ Le bandeau « Vous venez de la part du Cabinet Diallo & Associés » s'affiche-t-il avant la création du compte ?**
  Il demande une route **publique** qui résout un code en nom de cabinet : une surface non authentifiée de plus (liste
  énumérée de STORY-253, tenue par B), qui dit à qui la devine qu'un cabinet est client de Prospera (les codes sont
  lisibles). **Défaut : pas de route publique** ; l'écran d'inscription montre le code reçu par le lien, sans nom, et la
  confirmation après la première connexion dit le nom du parrain et si le code est retenu. L'autre choix : une route
  publique en lecture, bornée et décidée avec B.

## Routes (paiement, sous `/api/v1`)

| Route | Porte | Réponse |
|---|---|---|
| `GET /parrainage/mon-parrain` | jeton et e-mail vérifié (hors gate, D-1209-3), tout membre | `{ parrainage, ajoutPossible, raison }` ; plateforme : 404 |
| `POST /parrainage/rattachement` | idem ; 10 essais par adresse et par 10 min | 201 `{ parrainage, ajoutPossible: false, raison }` ; 409 `PARRAINAGE_DEJA_RATTACHE`, 409 `PARRAINAGE_TROP_TARD`, 422 `PARRAINAGE_CODE_INCONNU`, 422 `AUTO_PARRAINAGE` ; 400 champ de plus ; 429 |
| `POST /parrainage/rattachements` | surface plateforme, `parrainage:gerer` | 201, le parrainage ; mêmes refus ; 422 `RATTACHEMENT_INVALIDE` ; 404 `CABINET_INTROUVABLE` |
| `GET /parrainage/gestes` | surface plateforme, `parrainage:gerer` | `{ gestes: [{ nature, le, par, motif, details }] }` |

## Livraison (2026-12-06) — groupe C, lot 8, n° 21 du plan

**Code :** `prospera-paiement-service` **#131**, fusionnée en rebase, `dev` **`ca06a94`** (arbre identique au commit poussé
`0172651`). Annonce avant le code : docs #1286 (`main` `720867e`). Fichiers communs : les deux annoncés
(`acces-paiement.invariant.spec.ts`, `surfaces-plateforme.invariant.spec.ts`), rien d'autre ; B prévenu avant le code,
accord avec trois conditions (D-1209-14), SHA envoyé à la fusion.

### Preuves

- **Node 24** (image `verification`, archive du commit) : suite unitaire complète **367 suites, 5 130 tests (2 ignorés d’origine)** ; parrainage, invariants
  du gate, des surfaces, des créances et de l'écriture d'argent, câblage : **327/327** ; `tsc`, lint des fichiers
  touchés, `npm run build` : 0.
- **Conformité sur MongoDB 7 réel** (`test/parrainage.conformite-spec.ts`) **9/9**, dont : l'index unique du filleul ;
  dix rattachements concurrents du même filleul avec dix codes : un seul parrainage, les neuf autres
  `PARRAINAGE_DEJA_RATTACHE`.
- **Pile de STORY-976 + surcouche de 1208** (`grp-c`, image runtime) saine ; **recette 26/26**
  (`scripts/recette/1209/recette-1209.py`) : un filleul né chez auth, sans KYC ni module, lit `mon-parrain` (200) et
  dépose son code hors du gate (`mon-code` reste à 403) ; inconnu et mal formé : le même 422 ; son propre code : 422 ;
  un champ de plus : 400 ; 201 `EN_ATTENTE`, saisie normalisée, programme figé 1 / 3 / 1 / 30 / 12, du parrain son seul
  nom ; second code, connu ou inconnu : le même 409 ; le filleul qui a payé sa première échéance (semée en base) : trop
  tard, le même 409 pour un code inconnu ; console : 404 hors plateforme, 403 sans le droit, 422 nommé, 404
  `CABINET_INTROUVABLE`, 201 motivé et tracé, 409 sur un parrain posé, la piste des gestes ; 429 au-delà de dix essais ;
  index unique ; aucune dénomination dans le journal ; `/health` 200. Journal du service : 0 erreur (niveau 50), aucune
  réponse 500 (les lignes « error » sont les reprises Kafka d'un topic encore inconnu au démarrage, comme en 1208).
- **Mutations 33/33 tuées** (domaine, rattachements, premier paiement, vues ; `mutations-1209.mjs`) ; une survivante de
  la première passe (le contrôle `isValid` de la plateforme dans `estLaPlateforme`, redondant : une organisation
  comparée est toujours un identifiant valide) a été retirée du code.
- Verrou Docker : 21:29 → 21:40 et 21:55 → 22:00 (06/12), rendu par `trap` ; aucun conteneur `grp-c` restant.

### Pour STORY-1210

- Un parrainage rattaché après l'encaissement de la première échéance du filleul (course de D-1209-5) s'annule, motif
  nommé, en comparant `rattacheLe` à la date du fait `echeance.encaissee`.
- La garde « en ajout seul » du module s'ouvre pour les transitions de statut (`VALIDE`, `ANNULE`), et seulement elles.
- La liste des parrainages de la console (AP-63) et l'annulation motivée avant J+30 ; les gestes d'annulation dans la
  piste.

### Ce qui reste ouvert

- La question au PO sur le bandeau public (défaut appliqué : pas de route publique).
- Le refus « même NIF » attend une source du NIF du cabinet (demande de A à B du 30/11).
- Le relais du BFF de la console (B, demande de A du 30/11).

## Hors périmètre

La validation et l'annulation (1210), la prolongation et le plafond appliqué (1211) ; les écrans (A, FE-178, AP-63) ;
le relais du BFF de la console (B, demande de A du 30/11) ; la source du NIF (B).
