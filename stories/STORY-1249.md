# STORY-1249 : L'ancrage légal — corpus CGI et LPF versionné, index reconstructible, citation résolue

Status: done (2026-12-21, ia-service #27, dev `a1b5cce`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 6 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 6 ; identifiant réservé par le plan). Sera marquée `code` (PR non fusionnée) et intégrée par le poste 1
**après 1248**.

**Épic :** EPIC-099 (« L'ancrage légal — corpus versionné, index reconstructible, citation résolue », 11 pts, repris tel
quel dans EPIC-245 → 261) · FR-IA16 → FR-IA20, NFR-3, SM-2, A3 · spines AD-14 et AD-15 de l'assistant ; spine de l'IA
commune (contrôle déterministe d'AD-26 : « une affirmation à portée légale exige une citation vérifiable d'un texte du
corpus versionné figé »).
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/ancrage/`, corpus dans `src/vendor/corpus-legal/`).
**Points :** 11 · **Rempart :** R2 (l'IA ne cite que ce qui existe) · **Dépend de :** STORY-1245, 1246.
**Attendue par :** 1247 (garde-fous : provenance obligatoire, `NON_SOURCEE`, contrôle des citations), 1250 → 1254
(capacités : règle appliquée et article cité, rédaction sourcée).
**Sources :** plan du lot 9 §4.1, §4.2, §4.4 (« elle dit Règle et cite l'article ») ; `epics-assistant-ia-2026-08-16.md`
(EPIC-099 et ses « Fini quand ») ; `architecture-assistant-ia-2026-07-20.md` §3 ; spine de l'IA commune (AD-26, corpus
légal `ReferentielVersion`) ; `coordination/arbitrages-po-groupe-B-2026-12-16.md` point 1 (aucune capacité métier
avant 1248). Code relu avant la fiche : `prospera-ia-service` `a7bad9f` (`ia.module.ts`, `public.ts`, `capacites/`,
`contrat/`, `vendor/`, `tsconfig.json`, `.gitattributes`) ; contrat de proposition `contrats-ia-v3`
(`provenance`, `sources[]`, `explication.regleAppliquee.article`).

---

## Pourquoi

L'IA du cabinet ne cite un article que s'il existe dans un texte officiel que l'on peut nommer, dater et empreindre. Sans
corpus versionné, une citation « CGI art. 221 » est une phrase, pas une preuve ; avec lui, elle est résolue en texte
exact, version et empreinte, ou elle est refusée. C'est la base des garde-fous de 1247 et de la rédaction sourcée. Aucun
modèle de langage ici : des règles N0.

## Ce qui existait déjà (relu avant la fiche)

- Le **corpus** : `prospera-stories/referentiels/corpus-complet-cgi-lpf-togo.json` (livré le 19/07, 1 185 articles :
  CGI 1 → 644, LPF 541 articles sur 1 → 546 ; chaque article : `livre`, `article`, `page`, `texte` verbatim, et pour 42
  pivots `cle`, `theme`, `usage_bilan`). Édition OTR 2025, extraite d'un PDF, « amorce à valider expert » (`_meta`).
  Octets : sha256 `0e38f784311acbcfc6ee0470855a95aec118842aa05a6cb8eae4d75819abd5f7`, en LF, UTF-8 sans U+FFFD.
- Le contrat de proposition n'a pas de champ « version du corpus » : `sources[]` porte `type`, `ref` (≤ 200), `extrait`
  (≤ 500), `date` ; `explication.regleAppliquee.article` (≤ 120) ; `provenance.versionParametres`. **Aucun changement
  de contrat ici.**
- Le module `ia` a un seul point de câblage (`ia.module.ts`) ; `capacitesServies` ne sert que les capacités d'essai.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 16/12)

Aucune route, aucun fait Kafka, aucun manifeste, aucun changement de `prospera-plateforme`, aucun statut ni code neuf
(la table `codes-ia.json` reste v3 : les motifs de non-résolution sont des **valeurs d'un résultat**, pas des codes
HTTP). Ce que 1247 et les capacités appellent, dans le module `ia` (injection Nest, `AncrageLegal`) :

- `resoudre(reference, { versionCorpus })` → `RESOLUE` : `{ livre, article, ref: "CGI art. 221", texte, page, versionCorpus
  ("corpus-legal-tg@2025.1"), empreinteArticle (sha256 du texte), empreinteCorpus, statutCorpus }` ; ou `NON_RESOLUE` :
  `{ motif, reference }`, motif fermé : `REFERENCE_ILLISIBLE`, `LIVRE_ABSENT`, `ARTICLE_INCONNU`,
  `ARTICLE_ABROGE_OU_ABSENT`, `VERSION_CORPUS_INCONNUE`.
- `qualifierSourcage(citations, { versionCorpus })` → `{ statut: SOURCEE | NON_SOURCEE, resolues, refusees }` (une
  référence non résolue vaut absence de citation ; sans citation résolue : `NON_SOURCEE`, non acceptable).
- `extrait(resolution)` : l'extrait (≤ 500 caractères) est **relu du corpus**, jamais de la réponse d'un modèle ;
  `verifierExtrait(reference, extrait)` refuse un extrait qui n'est pas dans l'article (`EXTRAIT_NON_CONFORME`).
- `chercher(termes)` : candidats par index lexical reconstructible (jamais une source : tout candidat repasse par
  `resoudre`).
- `versions()` : les versions servies (code, version, empreinte, effectifs, statut).
- Forme à poser dans une proposition (à la charge de 1247, qui détient le contrat) : `sources[] = { type:
  "corpus-legal", ref: "CGI art. 221", extrait }` ; `explication.regleAppliquee.article = "CGI art. 221"` ; la version
  figée du corpus dans `provenance.versionParametres` (voir la demande → B ci-dessous).

## Ce qui doit être vrai à la fin

1. **Corpus versionné** : `corpus-legal-tg@2025.1` (code, version, empreinte) ; copie **à l'octet** de la source
   (jamais recopiée à la main), avec `ORIGINE.json` (dépôt, commit, sha256 des octets, empreinte logique) ; l'octet est
   gardé par un test et par `.gitattributes` (`vendor/** -text`).
2. **Intégrité au démarrage, échec fermé** : l'empreinte logique du corpus chargé (sha256 de la suite ordonnée
   `livre, article, texte`) est comparée à celle de l'`ORIGINE.json` ; différence, doublon ou effectif inattendu (≠ 644
   CGI, ≠ 541 LPF) ⇒ le service ne sert aucune citation (le module ne démarre pas).
3. **Index** : par `(livre, numéro)` (exact) et lexical (mots, sans accents ni casse), **construit en mémoire** au
   démarrage et à chaque `reconstruire()`, jamais persisté ni source ; le perdre ne perd aucune donnée ; reconstruit,
   il rend les mêmes résultats.
4. **Citation résolue** : une référence valide rend le texte exact de l'article, la version du corpus et l'empreinte ;
   le **livre est obligatoire** (les numérotations CGI et LPF sont indépendantes) : « art. 22 » sans livre est refusé,
   jamais deviné.
5. **Refus** : un article inexistant, un livre inconnu, une référence illisible, une version de corpus inconnue ⇒
   `NON_RESOLUE` avec son motif ; aucune exception, aucun repli sur « l'article le plus proche ».
6. **Version figée** : la résolution se fait contre la `versionCorpus` donnée (celle figée sur la proposition, AD-15) ;
   une version inconnue refuse ; « sans version » vaut la version courante et le résultat le dit.
7. **`NON_SOURCEE`** : zéro citation résolue ⇒ `NON_SOURCEE`, quelle que soit la forme de l'appel. Preuve de NFR-3 au
   niveau du service : un jeu de questions hors corpus (aucun terme significatif retrouvé) ⇒ aucun candidat ⇒ 100 %
   `NON_SOURCEE`.
8. **Aucune capacité servie** : `capacitesServies` n'est pas touché ; rien n'est ajouté au catalogue public. La PR reste
   en `code` jusqu'à 1248 (garde `IA_NOT_ENTITLED`, arbitrage du 16/12 point 1).

## Décisions retenues par défaut (contestables)

- **D-1249-1** — **Code et version** : `corpus-legal-tg`, version `2025.1` (forme `AAAA.N` de l'épic : édition OTR
  2025, première révision) ; le champ `annee: 2026` de la source est l'année de livraison, pas l'édition. Une édition
  suivante est une **nouvelle ligne** (nouvelle copie, version suivante) ; l'ancienne reste servie pour les propositions
  qui l'ont figée.
- **D-1249-2** — **Copie à l'octet** depuis `prospera-stories` `origin/main` (`a7ffae04`, blob `0e38f784…`), dans
  `src/vendor/corpus-legal/`, jamais retouchée. Les 42 champs `cle/theme/usage_bilan` sont gardés tels quels, ignorés par
  le service.
- **D-1249-3** — **Statut du corpus** : `A_VALIDER` (la source se déclare « amorce à valider expert »). Chaque
  résolution porte `statutCorpus` ; la validation par un fiscaliste le fait passer à `VALIDE` par une nouvelle ligne de
  version, non par du code (Q-PO-1249-1). Un **avertissement** accompagne tout résultat tant que le statut est
  `A_VALIDER`.
- **D-1249-4** — **Référence acceptée** : `CGI art. 221`, `art. 221 du CGI`, `CGI, article 221`, `LPF art. 22`,
  `LPF art. 22 al. 2` (l'alinéa est lu et rendu, la résolution est à l'article), casse et espaces insécables tolérés ;
  `Art. 22` seul : `LIVRE_ABSENT`. Un suffixe (`bis`, `ter`) est lu et refusé tant que le corpus n'en porte pas
  (`ARTICLE_INCONNU`).
- **D-1249-5** — **Articles abrogés** : les cinq LPF que la source nomme abrogés ou absents (356, 360, 362, 367, 382)
  rendent `ARTICLE_ABROGE_OU_ABSENT`, distinct d'`ARTICLE_INCONNU` (le numéro existe dans la loi, sans texte en vigueur).
  Le test vérifie qu'ils sont absents des données et nommés dans le `_meta`.
- **D-1249-6** — **Empreinte de l'article** : sha256 du texte tel que rangé (UTF-8). **Empreinte du corpus** :
  l'empreinte logique ci-dessus (indépendante des fins de ligne et de la sérialisation) ; le sha256 des octets de la
  source reste dans `ORIGINE.json` et est vérifié au test.
- **D-1249-7** — **Index lexical sans embeddings** : mots de 3 lettres ou plus, sans accents ni casse, mots vides
  français retirés ; `chercher` exige **tous** les termes significatifs (ET), classe par nombre d'occurrences puis
  numéro. L'index d'embeddings (`EmbeddingProvider`, `bge-m3`) vient quand un modèle est servi (1270) : il se branchera
  derrière la même interface, sans toucher aux propositions déjà écrites (FR-IA17). 1249 n'en a pas besoin pour la
  citation.
- **D-1249-8** — **Extrait** : relu du corpus, première phrase(s) jusqu'à 500 caractères, coupé à une limite de mot et
  suivi de « … » ; `verifierExtrait` compare après normalisation des espaces et des apostrophes.
- **D-1249-9** — **Pas de route** : une lecture publique du texte n'est pas utile avant qu'un écran (A) en ait besoin ;
  elle ajouterait une surface sans la garde d'état publié de 1248. Elle viendra avec la capacité qui l'affiche. Le
  service s'appelle par injection.
- **D-1249-10** — **Démarrage** : le corpus est chargé et vérifié à la construction du module ; une anomalie lève une
  erreur nommée (`CORPUS_ALTERE`) au démarrage, jamais une citation fausse. Pas de ligne `sante` neuve (le corpus est
  dans l'image).
- **D-1249-11** — **Câblage** : un `ModuleAncrage` propre (`src/modules/ia/ancrage/ancrage.module.ts`) ; `ia.module.ts`
  n'en reçoit que l'import (signalé dans « ⚠ Communs »). `public.ts` n'exporte rien de neuf (`assistant` n'a pas à lire
  le corpus, il passe par le port).

## Questions au PO (avec leur défaut)

- **Q-PO-1249-1** — Qui valide le corpus (extraction automatique d'un PDF de 361 pages) et quand ? **Défaut** : statut
  `A_VALIDER` ; aucune capacité n'affirme « cet article dit » sans que l'écran affiche l'avertissement ; la validation
  par un fiscaliste (référentiel tenu et garanti, plan §1 ligne 2) produit `corpus-legal-tg@2025.2` en `VALIDE`.
- **Q-PO-1249-2** — Le corpus doit-il quitter le dépôt pour le catalogue (`ReferentielVersion`, dont le spine fait la
  source des « jeux de référence datés ») ? **Défaut** : copie épinglée dans le service pour 1.0 ; la publication au
  catalogue et la lecture par `ia` se font au lot 10 (demande de recopie au catalogue), sans changer l'interface.
- **Q-PO-1249-3** — Les 5 articles LPF abrogés et les articles « bis/ter » éventuels : faut-il les ajouter à la main ?
  **Défaut** : non, aucun texte de loi n'est recopié à la main ; une nouvelle extraction les apportera.

## Demande → B (1247, qui détient le contrat de proposition)

Le contrat n'a pas de champ « version du corpus » sur une source. **Défaut sans changement de contrat** : la version
figée (`corpus-legal-tg@2025.1`) va dans `provenance.versionParametres`, la forme `ref` « CGI art. 221 » dans
`sources[]`. Si B préfère un champ dédié, c'est une version `4` du contrat par 1247, que `AncrageLegal` suit sans
changer (il rend déjà `versionCorpus`).

## Rempart : R2

Aucune citation sans article existant, dans une version nommée, avec l'empreinte de ce qui a été lu ; le refus est
porté par le domaine (le service), pas par l'écran.

## Hors périmètre

Embeddings et `EmbeddingProvider` (1270) ; contrôle des chiffres, `NON_SOURCEE` appliquée aux propositions et refus du
contrat (1247) ; catalogue des capacités et état publié (1248) ; route de lecture et écran (A) ; publication au
catalogue ; autres pays (donnée : `corpus-legal-<pays>`).

## Fusion après 1248

La PR de code reste **en `code` (non fusionnée)** jusqu'à 1248 : aucune capacité métier ne fusionne avant la garde
`IA_NOT_ENTITLED` (arbitrage du 16/12, point 1). Ce module n'expose aucune capacité ; il est inerte tant qu'aucune
capacité ne l'appelle.

## Livraison (poste 2, 16/12)

- **PR** : prospera-ia-service **#5** (`MNV-1249`, tête `3450f62`, base `dev`, **non fusionnée**, à intégrer après 1248) ;
  fiche et annonce : stories #1500.
- **Prouvé sans Docker** (Node 25) : ancrage 38/38 ; jest complet 254 verts, 51 sautés (MongoDB, pile) ; tsc, build et
  eslint des fichiers touchés 0 ; le corpus part dans `dist/` et le service s'y charge ; **mutations 13/13 tuées** sur
  l'assertion (abrogé, version figée et ignorée, empreintes d'article et de corpus, garde d'empreinte, `NON_SOURCEE`,
  livre deviné, article voisin, extrait non vérifié, index ET→OU, texte tronqué, version courante).
- **Reste à prouver sur le poste 1** : `docker compose up` d'ia-service (câblage de `ModuleAncrage`), `test/mongo`,
  `test/pile`, suite de contrat par HTTP, suites chargeant le client Kafka de Confluent (Node 24), rebase sur `dev`.
- **Aux décisions de la fiche près, rien d'autre** : D-1249-1 à 11 tenues ; aucune route ; `ia.module.ts` n'a reçu que
  l'import.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #27 (dev `a1b5cce`), qui remplace la PR #5 du poste 2 (rebasée, commit d'origine gardé).
- Mention « Réponse non sourcée » portée par le domaine (arbitrage du PO du 17/12, point 1).
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
