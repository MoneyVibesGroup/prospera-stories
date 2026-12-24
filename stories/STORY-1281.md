# STORY-1281 : Les agents sous mandat — types d'action, mandat borné, plafond, interrupteur ; rien d'engageant en automatique

Status: code (2026-12-17) — **poste 2** (règle §1.11) ; lot 9 de D, n° 11 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.1, §6.1, §6.2 ligne 11 ; identifiant réservé par le plan). Marquée `code` (PR non fusionnée, base `dev`) et
intégrée par le poste 1.
**22/12** : ia **#41** remplace #16 (fermée), intégrée sans Docker par D ; elle attend le tour Docker et les droits de B
(voir « Arbitrages du 22/12 » et « Intégration (poste 1, 22/12) »).

**Épic :** EPIC-254 (agents sous mandat et automatisations par règles) · FR-134 (catalogue de types d'action ; seule une
action non engageante et réversible est autonome), FR-135 (mandat borné, plafond cumulé réservé puis confirmé), FR-136
(exécution = demande, idempotente, annulable par compensation), FR-137 (ce que chaque logiciel permet ; interrupteur
fermé par défaut) · spine de l'IA commune AD-6, AD-29, AD-30, AD-45, AD-46.
**Dépôt :** `prospera-ia-service` (dossier `src/modules/automatisations/agents/`, module `automatisations` ; dossier
tenu par D pour 1281 et 1282, B titulaire du dépôt).
**Points :** 13 · **Rempart :** R7 (confiance : rien d'engageant en automatique) · **Dépend de :** STORY-1246, 1247
(fusionnées), 1248 (fusionnée). **Attendue par :** STORY-1282 (règles planifiées, file d'arbitrage, journal), FE-192
(D, maquette validée le 16/12, lot 10).
**Sources :** plan du lot 9 §4.1, §6.2 ; `epics-ia-commune-2026-11-13.md` (EPIC-254) ; fiches 1246, 1247, 1248 ;
`frontend-stories/FE-192.md` (ce que l'écran attend, Q-D-57, D-192-1 → 6, écarts 1 à 6) ; manifeste `automatisations`
(M26, droits, vérifications) ; arbitrages du PO des 16 et 17/12 (B). Code relu avant la fiche : `prospera-ia-service`
`dev` `458feda` (`acces/garde-du-module.ts`, `contrats/codes.ts`, `modules/ia/garde-fous/objets-interdits.ts`,
`contrat/contrat.ts`, `catalogue/`, `public.ts`, `propositions/depot-*.ts`, `portee/affectations.ts`).

---

## Pourquoi

Le cabinet veut déléguer le répétitif sans perdre la main : « lettrer les rapprochements sûrs, préparer le brouillon
des loyers, jusqu'à un plafond, sur les dossiers que je choisis, jusqu'à une date, et couper tout d'un geste ». Un agent
n'agit donc jamais de sa propre autorité : il agit **sous un mandat écrit, borné et daté**, que quelqu'un a délivré, et
seulement pour un **type d'action** que le catalogue déclare non engageant et réversible. Tout le reste (valider,
déposer, payer, écrire à une personne, engager le client) reste une **proposition** soumise à décision humaine.

## Ce qui existait déjà (relu avant la fiche)

- 1245 : `automatisations.module.ts` est une coque (route `sante`), qui n'importe de `ia` que son contrat public
  (`public.ts`) et jamais `assistant` ; la garde `AUTOMATISATIONS_NOT_ENTITLED` est globale (`GardeDuModule`), chaque
  contrôleur déclare `@ModuleDeLaRoute('automatisations')`.
- 1246 : `Mode` (`SUGGESTION`, `VALIDATION`, `AUTO`, `AUTO_SOUS_MANDAT`), `Decideur` `MANDAT` et `decision.mandatId` au
  contrat ; `TYPE_NON_AUTONOMISABLE` ; `PortDesPropositions` exporté par `public.ts`.
- 1247 : `contrats/ia/objets-interdits.json` (`2026.1`, sept objets : crédit, garantie, sinistre, paiement, refus,
  blocage, résiliation) copié dans `src/vendor/` ; `effetsInterdits()` ; « un effet non déclaré vaut engageant ».
- 1248 : la garde d'état publié ; le catalogue des capacités (qui n'est PAS le catalogue des types d'action).
- Manifeste `automatisations` : droits `automatisations:regle:ecrire`, `:regle:activer`, `:arbitrage:decider`,
  `:execution:annuler` ; aucun droit de délivrer un mandat, de le révoquer, de couper, de fixer une autorité.
- Table des codes (`codes-ia.json` v5) : **ni `AUTORITE_INSUFFISANTE`, ni `MODE_NON_PERMIS_CABINET`, ni
  `GRAMMAIRE_FERMEE`** (écart 3 de FE-192, demandé à B pour une v6). Le filtre d'exceptions ne rend que
  `{ statusCode, code, message }`.
- Aucun référentiel des types d'action dans `prospera-plateforme` (écart 2 de FE-192), aucun fait `ia.execution.demandee@1`
  ni `action.executee` / `action.annulee` au contrat (écart 4).
- Le JWT ne porte pas de nom (`sub`, `org`, `roles`, `perms`) : « par Prénom Nom » ne peut pas se lire du jeton.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de D, 17/12)

**Routes** (toutes sous `/api/v1/instance/automatisations/{organisationId}/`, jeton RS256, organisation du jeton
seulement, `@ModuleDeLaRoute('automatisations')`, OpenAPI typée, `Refus` nommés ; les écritures portent `auteurNom`, le
« Prénom Nom » d'affichage fourni par le BFF, l'identité de référence étant `userId` du jeton, D-1281-12) :

| Route | Droit | Rend |
|---|---|---|
| `GET types-action` | `automatisations:mandat:consulter` | le catalogue : `code`, `libelle`, `engage`, `reversible`, `touchePersonne`, `delegable`, `autonomieMax` (`SOUS_MANDAT` \| `VALIDATION`), `moyenAnnulation`, `raison` |
| `GET mandats` | idem | les mandats, avec `statutEffectif` (`ACTIF`, `COUPE`, `SUSPENDU_AUTORITE`, `SUSPENDU_DELIVREUR_PARTI`, `EXPIRE`, `REVOQUE`), consommation du mois (`reserve`, `confirme`, `reste`, `pourcentage`) |
| `POST mandats` | `automatisations:mandat:delivrer` | `201 { delivre: true, mandat }` ou `200 { delivre: false, motif, … }` (motifs : `TYPE_NON_DELEGABLE` → `TYPE_NON_AUTONOMISABLE` en `422`, `AUTORITE_NON_FIXEE`, `AUTORITE_INSUFFISANTE`, `CUMUL_DEPASSE` avec `delegue`, `autorite`, `reste`) |
| `POST mandats/{id}/revoquer` | `automatisations:mandat:revoquer` | le mandat révoqué (effet immédiat sur les demandes suivantes ; ce qui est déjà demandé n'est pas annulé) |
| `GET interrupteur`, `POST interrupteur/couper`, `POST interrupteur/remettre` | `…:mandat:consulter` ; `automatisations:interrupteur:basculer` | `{ enMarche, coupeLe?, coupePar?, mandatsActifs }` ; remettre nomme les mandats qui redeviennent actifs |
| `GET autorites`, `PUT autorites/{userId}` | `…:mandat:consulter` ; `automatisations:autorite:fixer` | l'autorité de délégation par associé (Q-D-57), avec `personneNom` (D-1281-30) ; la baisse suspend les mandats en excédent et rend leurs identifiants à notifier. `PUT` relit le droit chez auth au moment du geste : `503 DROITS_INDISPONIBLES` si auth ne le confirme pas (D-1281-24) |
| `GET autorites/{userId}/effet?plafondMensuel=` | `automatisations:autorite:fixer` | avant le geste, sans rien écrire : `{ userId, plafondMensuel, delegue, delegueApres, mandatsASuspendre }` (D-1281-25) |
| `POST executions` | `automatisations:execution:demander` | une demande d'exécution d'un agent ou d'une règle (idempotente) ; rend l'exécution et son statut |
| `GET executions` | `…:mandat:consulter` | le journal, du plus récent, filtré par dossiers pour qui n'a pas `automatisations:portee:portefeuille` (D-1281-11) |
| `POST executions/{id}/annuler` | `automatisations:execution:annuler` | la demande de compensation ; la ligne d'origine reste |

**Faits : aucun nouveau topic dans cette story** (§1.9 ; D-1281-8). Nommés pour plus tard, **→ B** : `ia.execution.demandee@1`
(AD-45), `ia.execution.terminee@1`, `action.executee@1`, `action.annulee@1`, motifs et codes de la v6.
**Données** : collections `agents_mandats`, `agents_executions`, `agents_interrupteur`, `agents_autorites`,
`agents_evenements` (ajout seul) ; mémoire quand le service est monté sans infrastructure.
**Droits neufs (→ B, auth, `automatisations`)** : `automatisations:mandat:consulter`, `:mandat:delivrer`,
`:mandat:revoquer`, `:interrupteur:basculer`, `:autorite:fixer`, `:execution:demander`, `:execution:annuler`,
`:portee:portefeuille`, huit au total (ajouts au manifeste, au catalogue de permissions du tenant et aux rôles `CAB_ASSOCIE` / `CAB_COLLABORATEUR`).

## Ce qui doit être vrai à la fin

1. **Catalogue des types d'action** (FR-134, AD-46) : chaque type déclare `effets`, `reversible`, `moyenAnnulation`,
   `touchePersonne`, `engage`. Un type est **engageant** s'il le déclare, si ses effets rencontrent
   `objets-interdits.json` (la déclaration est alors ignorée), ou s'il ne déclare pas ses effets. Il est **délégable**
   seulement s'il est non engageant, réversible, avec un moyen d'annulation, et ne touche pas une personne. Seul un
   type délégable peut figurer dans un mandat ou être exécuté seul ; les autres sont `VALIDATION` au plus.
2. **Un mandat est borné** (FR-135) : un type délégable, un périmètre (dossiers nommés ou tout le cabinet), un plafond
   par action et un plafond cumulé du mois en francs CFA (`XOF`, un mandat sans devise est refusé), un nombre d'actions
   par mois facultatif, une échéance au plus douze mois, celui qui l'a délivré. Un mandat sur un type non délégable est
   refusé à la délivrance (`TYPE_NON_AUTONOMISABLE`).
3. **Hors mandat, rien ne s'exécute seul** : type absent du mandat, dossier hors périmètre, mandat échu ou révoqué,
   montant au-dessus du plafond par action, cumul du mois au-dessus du plafond, nombre dépassé ⇒ l'exécution est
   **refusée** avec son motif fermé et placée en file d'arbitrage ; aucune demande n'est déposée à l'exécutant.
4. **Plafond cumulé réservé puis confirmé** : la demande réserve son montant ; le résultat « faite » le confirme ; un
   échec, un refus de l'exécutant ou une annulation le libère. Deux demandes simultanées ne dépassent jamais le plafond
   (une primitive atomique du dépôt).
5. **Idempotence** (FR-136) : même `cleIdempotence` ⇒ même exécution, une seule réservation, une seule demande.
6. **Interrupteur** (FR-137) : coupé, plus rien ne s'exécute seul à la demande suivante, sans rien défaire ; les
   mandats se lisent `COUPE` ; remettre en marche est un geste d'associé tracé. **Fermé par défaut** : un état
   illisible vaut coupé (aucune exécution), un cabinet sans interrupteur écrit est coupé ; le premier mandat délivré
   vaut mise en marche (écrit, tracé par celui qui délivre).
7. **Rien d'engageant en automatique** : une action d'un type engageant ou non délégable devient une **proposition**
   (`EN_FILE`, motif `ACTION_ENGAGEANTE`) et ne s'exécute **jamais** seule, même sous un mandat couvrant (un tel mandat
   ne peut d'ailleurs pas exister) ; `AUTO` et `AUTO_SOUS_MANDAT` restent refusés pour elle (1247).
8. **Annulation par compensation** : annuler une exécution faite ou demandée demande la compensation, libère le
   plafond, garde la ligne d'origine ; refusée pour un type non réversible.
9. **Journal** : chaque exécution (qui a mandaté, quel mandat, quoi, quand, résultat) et chaque acte humain (délivrer,
   révoquer, couper, remettre, fixer une autorité, annuler) est gardé en ajout seul, « par Prénom Nom ».
10. **Autorité de délégation** (Q-D-57) : par associé, fixée par le titulaire, sans valeur par défaut, appréciée en
    cumul des plafonds mensuels de ses mandats actifs ; une baisse suspend les mandats en excédent (les plus récents
    d'abord) et rend leurs identifiants pour notification.
11. **Portée** (D-192-1) : un collaborateur ne lit que les exécutions de ses dossiers ; sans portée connue, il ne lit
    rien (fermé).
12. **Aucun code ni nom de champ à l'écran** : les refus portent un motif fermé que l'écran traduit en phrase ; les
    `Refus` HTTP restent ceux de la table des codes.

## Décisions retenues par défaut (contestables)

- **D-1281-1 — Le catalogue des types d'action est une donnée du service** (`agents/types-action.ts`), en attendant le
  référentiel de `prospera-plateforme` (écart 2, **→ B**) ; l'interface du chargeur est celle qu'il aura. Amorce :
  `comptabilite/ecriture-brouillon` (préparer un brouillon d'écriture), `comptabilite/lettrer` (lettrer, se défait en
  délettrant), `comptabilite/rapprochement-preparer` (préparer un rapprochement) : **délégables** ;
  `relance/piece-client` (relancer un client pour une pièce) : touche une personne, ne se reprend pas ⇒ jamais seul
  (D-192-5, plus strict que le PRD, voulu pour la 1.0) ; `comptabilite/ecriture-valider`, `fiscal/declaration-deposer`,
  `paiement/emettre` : engageants, jamais seuls. Les types sous mandat ne sont pas `JURIDIQUE_OU_FINANCIER` (D-192-2).
- **D-1281-2 — Délégable = non engageant ∧ réversible ∧ moyen d'annulation ∧ ¬ touche une personne.** L'engagement se
  dérive (déclaration, `objets-interdits.json` copié, effets absents), il ne se déclare pas seulement.
- **D-1281-3 — Un mandat** : `typeAction`, `perimetre` (`{ tous: true }` ou `{ dossierIds[] }`, non vide),
  `plafondParAction` et `plafondPeriode` entiers en francs CFA (`plafondParAction ≤ plafondPeriode`), `nombreMax`
  facultatif, `devise: 'XOF'` obligatoire, `expireLe` au plus douze mois après la délivrance, `delivrePar`.
  La période du plafond est le **mois civil** (UTC, Lomé). Un mandat est `EXPIRE` à `expireLe`, sans événement : il se
  lit à la volée.
- **D-1281-4 — Ordre d'évaluation d'une demande** (fonction pure) : interrupteur → type connu → type délégable (sinon
  proposition) → mandats du type couvrant le dossier et actifs → plafond par action → nombre → cumul du mois. Le premier
  obstacle donne le motif ; s'il y a plusieurs mandats candidats, le premier qui a de la place est retenu.
- **D-1281-5 — Réserver, confirmer, libérer** : `RESERVE` à l'acceptation de la demande, `CONFIRME` au résultat
  « faite », libéré au refus, à l'échec, à l'annulation. Primitive atomique du dépôt `reserver(mandat, mois, montant,
  plafond, nombreMax)` (MongoDB : mise à jour conditionnelle d'un seul document de consommation ; mémoire : même
  garde).
- **D-1281-6 — Fermé par défaut** : aucun enregistrement d'interrupteur = coupé ; une erreur du dépôt à la lecture de
  l'interrupteur ou du mandat = refus `INTERRUPTEUR_ILLISIBLE`, jamais une exécution.
- **D-1281-7 — Un refus de bornes est une exécution `REFUSEE`** (journal, avec motif et chiffres) et **entre en file
  d'arbitrage** (`enFile: true`) ; une action engageante est `EN_FILE`. Les motifs sont fermés : `INTERRUPTEUR_COUPE`,
  `INTERRUPTEUR_ILLISIBLE`, `AUCUN_MANDAT`, `HORS_PERIMETRE`, `MANDAT_EXPIRE`, `MANDAT_REVOQUE`, `MANDAT_SUSPENDU` (autorité abaissée), `PLAFOND_PAR_ACTION`, `PLAFOND_DE_LA_PERIODE`,
  `NOMBRE_MAX_ATTEINT`, `ACTION_ENGAGEANTE`.
- **D-1281-8 — « L'assistant décide, il n'exécute pas »** (AD-45) : cette story ne publie rien et n'écrit dans la base
  d'aucun module. Elle décide, réserve et journalise, puis remet la demande à un **port `ExecuteurDAction`** (jeton
  d'injection). L'adaptateur livré est `ExecuteurEnAttente` : la demande reste `DEMANDEE`, réservée, jusqu'à ce qu'un
  résultat arrive (`enregistrerResultat`, méthode du service). Le dépôt de `ia.execution.demandee@1` et la
  consommation de `ia.execution.terminee@1` viennent avec le contrat de B (**→ B**) et l'exécutant `assistant`
  (poste 1). Faute d'exécutant, **rien ne s'exécute, et le dit** : c'est le comportement voulu du « Fini quand »
  (« sans module exécutant, l'agent n'a aucune action »).
- **D-1281-9 — Annuler** = demander la compensation (délettrer, retirer du brouillard) : statut `ANNULEE` (par qui,
  quand, pourquoi), réservation libérée, ligne d'origine gardée ; refusé pour un type non réversible
  (`TRANSITION_REFUSEE`) et pour une exécution déjà annulée ou refusée.
- **D-1281-10 — Un seul compteur** (AD-45, dérogation du 22/12 : D-1281-15) : la consommation d'un mandat est tenue ici,
  par `(mandat, mois)`, et nulle part ailleurs.
- **D-1281-11 — Portée d'un collaborateur par un port** (`PorteeDesDossiers`) : `automatisations:portee:portefeuille`
  lit tout le cabinet ; sinon la portée vient du port, dont l'adaptateur par défaut est **vide** (fermé) : `ia` détient
  les affectations de dossiers mais ne les exporte pas par `public.ts` (**→ B**, une ligne ; branchement par 1282 ou
  le poste 1). **Fait le 22/12 dans #41** : export `AFFECTATIONS` accordé par B, port branché (D-1281-23).
- **D-1281-12 — L'auteur** : `userId` du jeton signé est l'identité de référence ; `auteurNom` (« Prénom Nom », 1 à 120
  signes) vient du corps, fourni par le BFF, **pour l'affichage seulement** (le jeton ne porte pas de nom, Q-1281-1).
  Chaque acte garde les deux ; jamais l'un sans l'autre.
- **D-1281-13 — Les refus de délivrance sont des résultats typés** (`200 { delivre: false, motif }`) tant que la table
  des codes n'a pas `AUTORITE_INSUFFISANTE` ; ils passent en `Refus` quand B publie la v6 (changement de forme à
  annoncer alors). Les cas qui ont déjà un code en gardent un : `TYPE_NON_AUTONOMISABLE`, `ROLE_NON_AUTORISE`,
  `INTROUVABLE`, `TRANSITION_REFUSEE`, `DEMANDE_INVALIDE`.
- **D-1281-14 — L'autorité** (Q-D-57) : `autorites[userId] = { plafondMensuel, fixeePar, fixeeLe }`, **sans valeur par
  défaut** ; fixée par `automatisations:autorite:fixer` (le titulaire). Délivrer exige `Σ plafondPeriode(actifs de
  celui qui délivre) + nouveau ≤ autorité`. Une baisse suspend, du plus récent au plus ancien, les mandats en excédent
  (`SUSPENDU_AUTORITE`, aucune exécution seule) et rend leurs identifiants dans la réponse pour la notification (le
  fait de notification est hors story, **→ B**). « Le titulaire » est le dirigeant du cabinet (D-1281-17).

### Arbitrages du 22/12

Décisions prises par délégation du PO (sous-agent Fable, 22/12).

- **D-1281-15 — Compteur, `Execution` et file restent dans `automatisations/agents` pour la 1.0** : dérogation datée à
  AD-45 (note dans la spine), parce qu'`assistant` n'est qu'une coque. Un seul écrivain du compteur : `AgentsService`.
- **D-1281-16 — Une demande encore `DEMANDEE` lors d'une coupure ou d'une révocation n'est jamais exécutée.** L'exécutant
  relit `AgentsService.empechement` juste avant d'écrire ; s'il y a un empêchement, la demande passe `REFUSEE`, entre en
  file et sa réservation est libérée. C'est une obligation du port `ExecuteurDAction` ; son test de contrat s'écrit avec
  le premier exécutant.
- **D-1281-17 — `automatisations:autorite:fixer` : le dirigeant l'a, aucun autre associé ne l'a par défaut.** La ligne
  « associé : tous » des demandes contredisait D-1281-14 ; elle est corrigée. Le mécanisme est choisi par la story de B.
- **D-1281-18 — Durée maximale d'un mandat : douze mois**, confirmée ; le paramètre `ia.mandat.duree_max_jours` vaut 365
  pour le cabinet, 90 reste le défaut du socle (AD-29).
- **D-1281-19 — Une clé d'idempotence n'engage qu'une action.** Même `cleIdempotence` et même demande : l'exécution
  d'origine est rendue. Même clé, mais type, dossier, objet, montant ou demandeur différent : `DEMANDE_INVALIDE`, y compris
  quand les deux demandes arrivent ensemble. Codé dans #41.
- **D-1281-20 — Montant d'au moins 1 F pour un type délégable** (0 échapperait aux plafonds : `DEMANDE_INVALIDE`) ; 0 reste
  permis pour un type non délégable, qui n'est que proposé. Codé dans #41. **L'exécutant vérifie le montant réel** et rend
  un échec s'il dépasse le montant réservé ; le montant réel est à porter dans le résultat (story de l'exécutant).
- **D-1281-21 — Abonnement expiré** : rien ne se déclenche ni ne s'écrit hors `EN_SERVICE` (à coder avec 1282), mais
  **couper et révoquer restent possibles** (demande à B, acceptée).
- **D-1281-22 — Une autorité remontée ne réactive pas un mandat suspendu** : on le redélivre. FE-192 le dit à l'écran.
- **D-1281-23 — Portée d'un collaborateur branchée** sur les affectations d'`ia` (export `AFFECTATIONS`, accord de B du
  22/12, cet export seul) : il lit les exécutions de ses dossiers, jamais celles des autres ; des affectations illisibles
  sont un refus, jamais une liste vide.

### Arbitrage du 23/12

Demande de B, tranchée par délégation du PO (sous-agent Fable).

- **D-1281-24 — `automatisations:autorite:fixer` est relu chez auth au moment du geste.** Après un changement de
  dirigeant, l'ancien garde ce droit dans son jeton d'accès jusqu'à quinze minutes ; fermer ses sessions n'y change rien.
  `PUT autorites/{userId}` exige le droit dans le jeton, puis appelle `GET /api/v1/moi/droits` avec le jeton de l'appelant
  et l'organisation de la route, et le cherche dans `droits` ∪ `droitsHorsJeton`. Sans cache.
  - Droit retiré, ou appartenance inactive (403 d'auth) : le même refus qu'un droit absent (`INTROUVABLE`).
  - Auth muet, lent, en erreur, réponse hors contrat ou pour quelqu'un d'autre, adresse non configurée : `503
    DROITS_INDISPONIBLES`. Rien n'est écrit, jamais d'accord par défaut.
  - **Ce droit seul** : les sept autres restent lus dans le jeton, sans appel à auth.
  - Réglages : `AUTH_SERVICE_URL` (préfixe `/api/v1` compris), `AUTH_SERVICE_DELAI_MS` (3 000 par défaut). Une adresse fausse
    empêche le démarrage ; une adresse absente ne ferme que ce geste (une instance sans `automatisations` n'en a pas besoin).

### Suites du 23/12 (écarts relevés en dessinant FE-192)

- **D-1281-25 — L'effet d'un plafond se lit avant le geste.** `GET autorites/{userId}/effet?plafondMensuel=` rend les mandats
  que ce plafond suspendrait, calculés par la règle du geste (`mandatsEnExces`), avec le cumul délégué avant et après. Rien
  n'est écrit ; le droit du jeton suffit. Un montant vide est refusé (400) : il vaudrait 0. Si un mandat est délivré ou révoqué
  entre la lecture et le geste, la réponse du geste (`mandatsSuspendus`) fait foi. Codé sur `MNV-1281-suites`.
- **D-1281-26 — L'associé dont les mandats sont suspendus est prévenu** (Q-D-57), sauf s'il a fait le geste lui-même. Un fait
  `automatisations.mandat.suspendu@1` par geste, écrit dans la transaction de la suspension, puis relayé : une panne n'annule
  pas le geste et ne perd pas l'avis. Codé le 23/12, **tests pas encore joués** :
  - ia (`MNV-1281-suites`) : `automatisations` écrit par la façade `BoiteDEnvoi` d'`ia` (`deposer(faits, session)`, topics en
    liste fermée, schéma contrôlé avant l'écriture ; `declencher()` après la validation). Une délivrance relit l'autorité
    dans sa transaction : elle ne se croise plus avec une baisse.
  - notification-service (`MNV-1281-notif`) : groupe `notification-mandats`, clé `mandat-suspendu:<eventId>`, modèle
    `agents-mandats-suspendus`, cloche et e-mail, membre actif seulement. Pas de péremption : une suspension est définitive,
    l'avis lu en retard reste vrai.
- **D-1281-27 — On ne fixe une autorité que pour un associé du cabinet.** La personne est vérifiée chez auth au moment
  d'écrire (`GET /organizations/me/associes/{userId}`). Codé le 23/12 sur `MNV-1281-suites`, **tests pas encore joués**.
  - `ASSOCIE` : on écrit. `SANS_LE_ROLE`, `HORS_DU_CABINET` : `422 PERSONNE_NON_ASSOCIEE`.
  - 403 d'auth (`DROIT_DU_DIRIGEANT`, `APPARTENANCE_INACTIVE`) : celui qui agit a perdu son droit, même refus qu'au geste
    (`INTROUVABLE`).
  - Identifiant mal formé : `400 DEMANDE_INVALIDE`, sans appel à auth. 400 d'auth malgré tout, 404, panne, délai, réponse
    hors contrat : `503 DROITS_INDISPONIBLES`, rien n'est écrit.
  - Une baisse, ou la même valeur, se passe de cette vérification : la comparaison se fait avec la valeur en base, dans la
    transaction. Le droit de celui qui agit est toujours relu.
- **D-1281-28 — Un mandat ne survit pas au départ de l'associé qui l'a délivré.** Codé le 23/12 (`MNV-1281-suites` et
  `MNV-1281-notif`), **tests pas encore joués**.
  - `ia` consomme `identity.droits.changed@1` et relit l'état des délivreurs chez auth (`POST /interne/associes/etats`, secret
    `ASSOCIES_JETON_IA`) ; même lecture en rattrapage, toutes les cinq minutes, un cabinet par seconde.
  - `SANS_LE_ROLE` ou `HORS_DU_CABINET` : ses mandats actifs sont suspendus, avec un fait par délivreur (cause `DELIVREUR_PARTI`,
    adressé au dirigeant en place), dans la même transaction. S'il revient, ils restent suspendus.
  - Pas de dirigeant : la suspension n'attend pas ; l'avis part au premier dirigeant en place, une seule fois.
  - Auth muet, 401, 429 ou réponse hors contrat : rien n'est suspendu, l'échec est au journal, le passage suivant relit.
  - Seul un `200` avec `cabinet: true` suspend, même si le cabinet n'a plus aucun associé. `cabinet: false`, champ absent ou 404
    (`ORGANISATION_INCONNUE`, ou route pas déployée) : rien n'est suspendu, et le journal le dit en erreur.
  - Le mandat dit pourquoi : `statutEffectif` vaut `SUSPENDU_DELIVREUR_PARTI` (et `SUSPENDU_AUTORITE` pour un plafond abaissé) ;
    `mandat.suspenduCause` vaut `DELIVREUR_PARTI` ou `AUTORITE_ABAISSEE`, et reste lisible une fois le mandat échu ou révoqué.
- **D-1281-29 — Un fait impubliable n'arrête plus la boîte d'envoi** (défaut relevé le 23/12, confié par B). Topic inconnu de la
  version, ou fait hors contrat : écarté (`ecarteLe`, `ecarteMotif`), dit en erreur, relu toutes les heures et publié sous le même
  `eventId` dès que la version le sait. Une panne de Kafka n'écarte rien. Codé, **tests pas encore joués**.

- **D-1281-30 — Le nom de l'associé visé est gardé avec son autorité** (relevé par la maquette de FE-192 : un associé parti n'a plus
  d'endroit où lire son nom). `PUT autorites/{userId}` reçoit `personneNom` (« Prénom Nom », 1 à 120 signes), fourni par le BFF
  **pour l'affichage seulement**, comme `auteurNom` (D-1281-12) ; l'identité de référence reste `userId`. `GET autorites` le rend.
  Exigé pour fixer ou relever ; facultatif pour une baisse, qui garde le nom déjà connu : sinon l'autorité d'un associé parti au nom
  inconnu ne pourrait plus être abaissée. Jamais reçu : champ absent, jamais inventé. Codé, **tests pas encore joués**.
- **D-1281-31 — Une baisse ne suspend que des mandats que la personne a vus** (demandé par FE-192, 24/12). `PUT autorites/{userId}`
  reçoit `mandatsConfirmes`, les `id` de `mandatsASuspendre` lus par l'effet (2000 au plus ; absent : aucun). Si le plafond
  suspendrait un mandat qui n'y est pas (délivré entre l'aperçu et le geste, par exemple), `409 TRANSITION_REFUSEE` et rien n'est
  écrit : l'écran relit l'effet et redemande. Un identifiant en trop est ignoré. Codé dans `MNV-1282-sur-1281` (6deb417), les deux
  stories réunies ; tests ciblés joués au harnais léger, lot complet en file.

## Questions au PO (avec leur défaut)

- **Q-1281-1** : le jeton d'accès ne porte pas le nom de l'utilisateur. Défaut retenu : `auteurNom` fourni par le BFF
  dans le corps des écritures (D-1281-12) ; sinon **→ B (auth)** : ajouter un claim `name` au jeton, et le corps cesse
  de le porter.
- **Q-1281-2** : un mandat peut-il couvrir « tous les dossiers du cabinet » ? Défaut : oui (`{ tous: true }`), le
  périmètre nommé restant la forme conseillée à l'écran.
- **Q-1281-3** : plafond cumulé sur le mois civil (retenu) ou sur 30 jours glissants ? Défaut : mois civil, lisible
  pour le cabinet et pour les jauges de FE-192.
- **Q-1281-4** : un message à une personne est-il un jour délégable (relance de pièces) ? Défaut : **non** (D-192-5),
  à rouvrir avec un juriste (lettre de mission, Q-D-57 bis).

## Demandes

- **→ B (auth, `automatisations`)** : les huit droits ci-dessus, au manifeste (`droits`), au catalogue de permissions
  du tenant et aux rôles du cabinet (associé : tous **sauf `autorite:fixer`**, que le dirigeant a et qu'aucun autre associé
  n'a par défaut ; collaborateur : `mandat:consulter` seul), et dans le jeton ; un claim `name` (Q-1281-1).
  **Réponse de B du 22/12** : B prend les huit droits, la borne du jeton (`MAX_PERMS_PAR_JETON`, 54 → 62 d'après notre
  compte) et l'ouverture de « couper » et « révoquer » en `LECTURE_SEULE` (ces deux gestes seulement, avant le premier
  exécutant). Ils passent après FE-166, PR à venir. **#41 ne se fusionne pas avant les droits.**
- **→ B (contrats)** : `codes-ia.json` v6 (`AUTORITE_INSUFFISANTE`, `MODE_NON_PERMIS_CABINET`, `GRAMMAIRE_FERMEE`) ;
  référentiel des types d'action (`prospera-plateforme`) ; faits `ia.execution.demandee@1`, `ia.execution.terminee@1`,
  `action.executee@1`, `action.annulee@1` ; `public.ts` d'`ia` : exporter la portée des dossiers (D-1281-11 ;
  ✅ accordé le 22/12, dans #41).
- **→ B (contrats, 23/12)** : ajouter à `codes-ia.json` `DROITS_INDISPONIBLES` (503, `ERREUR`, public, AD-11 ; D-1281-24). D'ici
  là, `ia` le déclare à part (`CODES_EN_ATTENTE`), et un test exige d'y retirer la ligne dès que la copie la sert.
- **→ B (recette, 23/12)** : `AUTH_SERVICE_URL: http://auth-service:3001/api/v1` sur `ia-service` dans
  `docker-compose.ia.yml` (D-1281-24) ; sans elle, « fixer l'autorité » y rend 503.
- **→ B (contrats, 23/12)** : schéma du fait `automatisations.mandat.suspendu@1` et sa ligne `publie` au manifeste (D-1281-26) ;
  `PERSONNE_NON_ASSOCIEE` (422, `REFUS`, public, AD-29) dans `codes-ia.json` (D-1281-27). ✅ `contrats-ia-v18` (#1813), étiquette
  pas encore posée : `ia` garde ses copies provisoires jusque-là.
- **→ B (auth, 23/12)** : `GET /api/v1/organizations/me/associes/{userId}`, qui rend `etat` parmi `ASSOCIE`, `SANS_LE_ROLE`,
  `HORS_DU_CABINET` (D-1281-27). ✅ contrat #1814, livrée avec STORY-1316.
- **→ B (auth, 23/12)** : `POST /api/v1/interne/associes/etats` (D-1281-28). ✅ contrat #1815, amendé par #1819
  (`cabinet` toujours présent, 404 `ORGANISATION_INCONNUE`) ; seconde cause du fait, #1816.
- **→ poste 1** : l'exécutant `assistant` (consommer la demande, publier le résultat) ; les suites de pile.

## Rempart : R7

Rien d'engageant en automatique : tenu par construction (le type engageant n'est jamais délégable, donc jamais
couvert par un mandat), par l'évaluation (proposition) et par le journal (aucune ligne « faite » sans mandat cité).
Mutations : retirer un contrôle de plafond, d'expiration, de périmètre, d'interrupteur, ou la dérivation de
l'engagement fait rougir un test.

## Hors périmètre

- **STORY-1282** : règles planifiées, grammaire fermée, modes `SUGGESTION` / `VALIDATION` / `AUTO` des règles, file
  d'arbitrage (décisions, groupage 25 / 100, expiration à 30 jours, signal des 90 %), quotas de sollicitation,
  journal des déclenchements, notification d'une règle qui retombe.
- **FE-192** (l'écran, D, lot 10) ; le référentiel des types d'action de la plateforme ; `assistant` (l'exécutant).

## Ce que 1282 doit savoir

- Le module exporte `AgentsService` (`agents/agents.service.ts`) : `demanderExecution`, `statutDesMandats`,
  `interrupteur`, `annuler`, `enregistrerResultat`. Une règle sous mandat **demande** par `demanderExecution`
  (jamais d'écriture directe) avec `demandeur: { type: 'REGLE', ref }` ; la réponse dit `FAITE | DEMANDEE | REFUSEE |
  EN_FILE`, le motif, le mandat cité (plafond, échéance).
- Une règle sous mandat est **« à valider »** tant que `statutEffectif ≠ ACTIF` (coupé, expiré, révoqué, suspendu) :
  lire `AgentsService.mandatActifPour(org, type, dossier)`, ne jamais recalculer.
- `EN_FILE` et `REFUSEE` avec `enFile: true` sont **les éléments de la file d'arbitrage** : 1282 y ajoute la décision
  (accepter, écarter), la borne 25 / 100, l'expiration à 30 jours ; ne pas dupliquer le journal des exécutions.
- Les motifs sont l'énumération fermée de D-1281-7 ; les types, le catalogue de D-1281-1 ; un type neuf se déclare
  dans `types-action.ts` (la dérivation de l'engagement le range).
- La portée par dossiers est un port (D-1281-11), **branché dans #41** : `PorteeVide` n'existe plus. L'organisation lue
  dans la route se met en minuscules avant tout usage (la garde compare sans la casse) ; la notification (mandat expiré, autorité
  abaissée) n'est pas émise ici.
- L'exécutant n'existe pas encore : une demande reste `DEMANDEE` (plafond réservé) ; ne pas la compter « faite ».

## Livraison (poste 2, 17/12)

- **PR de code** : `prospera-ia-service` **#16** (base `dev`, branche `MNV-1281`, NON fusionnée, tête `a8426e3`) ; docs :
  fiche #1557, clôture ci-jointe.
- **Code** : `src/modules/automatisations/agents/` (`types-action.ts`, `mandat.ts` règles pures, `agents.service.ts`,
  `depot*.ts` mémoire et MongoDB, `ports.ts`, `dto.ts`, `agents.controller.ts`) ; `automatisations.module.ts` (seul
  fichier existant touché, dans le dossier de D) ; `openapi.json` régénéré ; `test/ia/agents-comportement.ts` (joué sur la
  mémoire et sur MongoDB) et `test/mongo/agents.mongo.spec.ts`. Aucun fichier d'`ia`, aucun fait Kafka, aucun registre.
- **Preuves (sans Docker)** : eslint 0, tsc 0, `nest build`, balayage 52/52 ; jest complet 25 suites vertes, 434 tests
  (3 suites et 95 tests sautés hors pile) dont 53 des agents (règles pures 25, comportement sur dépôt mémoire 20, HTTP
  et cliché OpenAPI) ; **mutations 22/22 rouges sur l'assertion** (plafond par action, cumul du mois, expiration,
  révocation, périmètre, nombre, interrupteur, engageant exécutable, effet interdit, effets non déclarés, personne
  touchée, réservation sans plafond, fermé par défaut, plafond non libéré à l'annulation, course de même clé, autorité,
  auteur du journal, portée, type non délégable délivré, devise, échéance de douze mois). Le retrait de la lecture
  anticipée de la clé d'idempotence ne rougit pas : le dépôt (clé unique) et la libération de la réservation tiennent
  seuls la garantie, et c'est eux que la mutation « course de même clé » vérifie.
- **Reste à prouver sur le poste 1** : `test/mongo/agents.mongo.spec.ts` (le comportement complet sur `DepotAgentsMongo`,
  surtout `reserver` sous demandes simultanées) ; `docker compose up` des profils ; suites de pile et tests chargeant
  `@confluentinc/kafka-javascript` ; **droits dans auth (→ B)** : les sept droits de la fiche (sans eux toute route rend
  `INTROUVABLE`) ; l'exécutant `assistant` et les faits `ia.execution.*` ; la portée des dossiers exportée par `public.ts`
  d'`ia` ; la notification d'un mandat suspendu ; le claim `name` ou la confirmation de `auteurNom` (Q-1281-1).
- **Écart de forme à annoncer** : `ROLE_NON_AUTORISE` est rendu `404 INTROUVABLE` par la table des codes (le droit
  absent ne se trahit pas) ; l'écran lit donc un collaborateur sans droit comme « introuvable ».

## Intégration (poste 1, 22/12)

- **PR** : `prospera-ia-service` **#41** (branche `MNV-1281-integ`, base `dev`, tête `e7435a9`, NON fusionnée) ; le commit du
  poste 2 y est gardé tel quel ; #16 est fermée, sa branche `MNV-1281` reste la base de #18.
- **Défauts corrigés, tests rouges d'abord** : coupure, révocation ou suspension pendant une demande ; coupure effacée par
  le premier mandat ; autorité dépassée par deux délivrances simultanées ; plafond compté deux fois ; mandats illisibles ;
  action faite notée échouée ; écritures hors de la portée du collaborateur ; **organisation écrite en majuscules dans la
  route : elle avait son propre interrupteur, la coupure se contournait** ; et les gardes D-1281-19, 20 et 23.
- **Preuves (sans Docker)** : eslint 0, tsc 0, `nest build` ; jest complet 37 suites vertes, 910 tests (3 suites et 111 tests sautés :
  MongoDB et pile) ; contrat 36/36 ; mutations 27/27 puis 20/20 rouges.
- **Reste à prouver** : le tour Docker (`test/mongo/agents.mongo.spec.ts`, suite de contrat contre les conteneurs, Kafka).

## Fusion

#41 est **non fusionnée** : elle attend son tour Docker et les droits de B (auth). L'exécutant vient après ; sans lui, rien
ne s'exécute. 1282 (#18) part de la branche `MNV-1281` : à rebaser après la fusion de #41.
