# STORY-1168 : `zone-franche-togo@1.1` reprend la correction de la cascade des sous-totaux de `@2.2` — une entité en zone franche obtient une liasse `valide: true`

Status: done — **livrée le 2026-12-01** : prospera-bilan-service **#197** (`cdb0f08`, `a64223b` sur `dev`) ; voir « Livraison ».
Écrite le 2026-12-01 par la sous-session du groupe C juste avant de la coder (lot 8, n° 4 de C,
`PLAN-LOT-8-2026-11-27.md` §3.1) ; contrat et fichiers communs annoncés avant le code (« ⚠ Contrats » et « ⚠ Communs »
du journal de C).

**Epic :** EPIC-010 — Référentiels & table de passage · **Points :** 3 · **Constat :** STORY-1118 (AC-2 : « sous `@2.1`
et la zone franche, seul reste le défaut connu de leur cascade (`CASCADE_SOUS_TOTAUX`, STORY-678) »).
**Service :** `prospera-bilan-service` — **dossier de C : les paquets de la zone franche** (plan §1.2 ; le dépôt est
partagé par dossier avec B, D-L8-1) ; rendu par D le 01/12 à `7f96163` ; départ `origin/dev` **`e9d89db`** (STORY-1142
de B, fusionnée ; aucune PR ouverte au départ).
**Dépend de :** STORY-121 ✅ (le paquet de la zone franche), STORY-676 ✅ (la cascade corrigée en `@2.2` : `AD`/`AI`/`AQ`
en sous-totaux), STORY-678 ✅ (le contrôle bloquant `CASCADE_SOUS_TOTAUX`), STORY-701 ✅ (`@2.3`), STORY-1118 ✅
(amortissements rattachés), STORY-1142 ✅ (`@2.4`, plan officiel complet, B).

## Histoire

En tant qu'**expert-comptable** d'une entreprise agréée en zone franche, je veux que sa liasse sorte équilibrée et
validable comme celle d'une entreprise de droit commun, afin de la figer et de la déposer sans contourner le contrôle
qui m'en empêche aujourd'hui.

## Le fait, mesuré (2026-12-01, artefacts embarqués de `e9d89db`, vraie chaîne de production)

`zone-franche-togo@1.0` reprend la présentation de `syscohada-revise@2.1` (mêmes plan, postes, table de passage et
notes) : les titres `AD`, `AI`, `AQ` y sont des lignes de détail qui ne reçoivent que des résidus, et `AZ` n'additionne
que `AP` (STORY-676). Le contrôle `CASCADE_SOUS_TOTAUX` (678) est **bloquant** pour un paquet `a-valider-par-expert`.

| Balance | `@1.0` | `@2.4` (droit commun) |
|---|---|---|
| Cas du ticket de 1118 (`2441` 1 000 000, `28441` 400 000, `101` 800 000, `5711` 200 000) | `AZ` 0, cascade incohérente ⇒ `CASCADE_SOUS_TOTAUX` bloquant, **`valide: false`** | `valide: true` |
| Une entité aux quatre rubriques d'immobilisations (actif 6 550 000) | `AZ` = `AP` = 300 000, `BZ` 2 050 000 face à 6 550 000 ⇒ **`valide: false`** | `valide: true` |

⇒ Aucune liasse d'une entité en zone franche qui porte une immobilisation hors avances ne se valide.

## Critères d'acceptation

1. **(Un bump)** `zone-franche-togo@1.1` est packagé (artefact `zone-franche-togo-1.1.json`, registre, empreinte) ;
   `zone-franche-togo@1.0` reste servi **à l'octet** (`58e5bc99…`) ; aucun autre artefact ne change d'un octet.
2. **(La présentation de `@2.4`, le régime de `@1.0`)** Hors `meta`, chaque bloc de l'artefact (règles, renvois, racines
   de gestion, plan de comptes, postes, table de passage, notes, seuils, alerte des capitaux propres, contrôles
   d'intégrité) est **égal** à celui de `syscohada-revise@2.4`, dans le même ordre de clés ; `paquetFiscal` est celui de
   `@1.0`, inchangé. `meta` : `zone-franche-togo`, `1.1`, OHADA, `TG`, `XOF`, `a-valider-par-expert`, norme « présentation
   comptable identique à syscohada-revise@2.4 ».
3. **(Le cas du ticket de 1118)** Sous `@1.1` : `AM` net 600 000, `AI` et `AZ` 600 000, `BZ` = `DZ` = 800 000, cascade
   cohérente, `CASCADE_SOUS_TOTAUX` `OK`, aucun bloquant en échec, **`valide: true`**. Témoin `@1.0` : `AZ` 0, seul
   `CASCADE_SOUS_TOTAUX` en échec.
4. **(Les quatre rubriques)** Sous `@1.1`, sur l'entité ci-dessus : `AD` 500 000, `AI` 3 100 000, `AP` 300 000, `AQ`
   900 000, `AZ` 4 800 000, `BZ` = `DZ` = 6 550 000, aucun compte non affecté, **`valide: true`**. Témoin `@1.0` : `AZ`
   300 000, `BZ` 2 050 000.
5. **(Ce qui vient avec la présentation)** 185 et 188 ventilés au solde (`BJ`/`DM`, STORY-701) et non plus en `DA` ; 404
   (`DJ`), 413 et 415 (`BI`) rangés (STORY-1142) au lieu de rester sans poste.
6. **(Le reste du service)** Le paquet fiscal se résout comme sous `@1.0` (prévisionnel : barème d'IS dégressif,
   togolais) ; `@1.1` est ponté aux règles de consolidation de l'AUDCIF comme `@1.0` ; il passe les gardes de packaging
   (nomenclature de 1118, marqueurs, notes) et les gardes de cohérence des paquets ; `GET /api/v1/referentiels` le publie
   (dix-sept paquets).
7. **(Preuves)** Spec neuve sur les vrais paquets ; specs qui énumèrent les paquets mises à jour et nommées ; suite
   complète sous Node 24 ; e2e du catalogue et de la liasse ; mutations rouges sur une assertion.

## Contrat annoncé avant le code (2026-12-01)

**Aucune route, aucun champ, aucun code de refus, aucun événement, aucune migration ne change.**

- **Un référentiel packagé de plus : `zone-franche-togo@1.1`** (sha256 annoncé `83413c4a…4e50`, à confirmer au merge).
  `GET /api/v1/referentiels` en publie dix-sept (le Togo est couvert par dix-sept). Une liasse ne le reçoit que si son
  organisation en a l'octroi : **rien ne bascule seul** (le référentiel d'une organisation se lit dans son entitlement,
  jamais « la dernière version »).
- **`@1.0` reste servi à l'octet** : une liasse figée sous `@1.0` garde son snapshot et son tampon ; un brouillon sous
  `@1.0` reste refusé par la cascade tant que l'organisation n'est pas octroyée `@1.1`.
- **Pas de recopie dans `balance-service`** : la zone franche n'y est pas packagée (« ne tient aucune balance », miroir
  de `dossier-service`), comme `@1.0`.

## Décisions (contestables)

- **D-1168-1 — La présentation de `syscohada-revise@2.4`, la plus récente, et non celle de `@2.2` seule.** Le plan dit
  « reprend la correction de la cascade de `@2.2` » ; reprendre `@2.2` tel quel ramènerait deux défauts déjà corrigés
  dans le droit commun : 185/188 (comptes de liaison) en dettes financières (corrigé par le bump `@2.3`, STORY-701) et 404,
  413, 415, comptes du texte sans poste (`@2.4`, STORY-1142) — une liasse portant un 413 resterait `valide: false`
  (`COMPTES_NON_AFFECTES`). `@2.4` contient la correction de `@2.2` et ces deux-là. Le paquet **partage** les sources de
  `@2.4` (plan, table de passage) et de `@2.2` (postes, notes), comme `@1.0` partageait celles de `@2.1` : une révision
  en place de ces sources fait bouger `@1.1` avec elles (empreinte au registre), ce qui est voulu. Si `@2.5` naît (→ C de
  B, 2393/687, D-1142-8), la zone franche suivra par un `@1.2`.
- **D-1168-2 — Un bump, pas une révision en place de `@1.0`.** `@1.0` est cité par le catalogue (familles
  `zone-franche-togo`, octroyable) : changer sa cascade changerait la sortie d'une liasse octroyée (règle du registre
  depuis D-701-1). L'exception de D-1118-5 (aucune liasse jamais valide ne change) vaudrait pour les brouillons bloqués,
  mais pas pour 185/188, qui changent le passif d'une liasse **valide** sous `@1.0`. Le plan dit `@1.1`.
- **D-1168-3 — Garde de dérive dans la spec, pas dans le générateur.** « La présentation est celle de `@2.4` » est
  prouvé bloc par bloc sur les artefacts ; la déclaration du générateur (quatre sources nommées) suffit à la produire,
  aucune règle de `build.mjs` ne change.
- **D-1168-4 — Le DTO des notes annexes** (`notes-annexes-response.dto.ts`, description de `brutN`) cite encore « aucun
  amortissement rattaché » sur `@2.1`, `@2.2`, `@2.3` et `zone-franche-togo@1.0` : faux depuis 1118, mais c'est un texte
  d'OpenAPI (fichier commun) sans lien avec la cascade. Nommé, non corrigé ici.
- **D-1168-5 — Les demandes aux autres groupes**, non bloquantes : → D, le miroir des paquets de `dossier-service`
  (`zone-franche-togo@1.1`, `packageDans: ['bilan-service']`) — sa garde locale `registre-pays.coherence.spec` rougit sur
  le poste jusque-là ; **acceptée**, placée par D juste après sa STORY-1171. → B, la transcription
  `referentiels-packages.snapshot.ts` du catalogue (dix-sept couples) ; **acceptée**, ordre « d » du lot 8 de B, après la
  fusion de 1168.
- **D-1168-6 — Geste de l'utilisateur** : le **dépôt de la version** `zone-franche-togo@1.1` au catalogue
  (`ReferentielVersion`, par un `PLATFORM_ADMIN` ; aucun semis ne le fait) et son **octroi aux organisations en zone
  franche**. Tant qu'il n'est pas fait, elles restent servies en `@1.0` et leurs liasses bloquées par
  `CASCADE_SOUS_TOTAUX`. Aucune migration d'octrois n'est outillée ; ni B ni C ne la font.
- **D-1168-7 — La garde de nomenclature reçoit ses cas par l'entrée standard** (`gardes-nomenclature.spec.ts`, commun) :
  la spec passait le plan et la table d'un paquet réel au processus fils par une variable d'environnement ; sous Linux
  (image Node 24) une variable est bornée à 128 Kio (`E2BIG`), et le plan officiel complet de `@1.1` (1 410 comptes) la
  dépasse — la suite tombait (« Converting circular structure to JSON »), verte sous Windows. Même script, même
  verdict ; seul le canal change.

## Fichiers

Dossier de C (les paquets de la zone franche) : l'artefact neuf `src/modules/bilan/referentiel/assets/zone-franche-togo-1.1.json`,
sa spec `src/modules/bilan/etats/zone-franche-togo-1.1.spec.ts`. **Communs (D-L8-1)** : `scripts/referentiels/build.mjs`
(une entrée), `referentiel-registry.ts` (une entrée), `regles-consolidation-registry.ts` (le pont), et les specs qui
énumèrent les paquets (catalogue, méta, cohérence, consolidation, marqueurs, gardes, prévisionnel) et
`test/referentiels-catalogue.e2e-spec.ts`. Aucun fichier de B (copie du plan de 1142, part « résultat fiscal ») ; ses
sources sont lues, jamais écrites.

## Preuves attendues

Spec neuve (AC-2 → AC-5) ; specs d'énumération à jour ; suite unitaire complète et e2e du catalogue, de la liasse et des
contrôles sous Node 24 ; mutations (sources du paquet, pont, registre) rouges sur une assertion ; lint des fichiers
touchés, `tsc`. Pas de `docker compose up` : aucun module, dépendance ni Dockerfile ne change (§1.5).

## Livraison (2026-12-01)

- **Code** : prospera-bilan-service **#197**, fusionnée en rebase sur `dev` (**`cdb0f08`** le paquet, **`a64223b`** la garde
  de nomenclature ; head `201c84b`, arbre identique). Partie d'`origin/dev` `e9d89db`, qui n'a pas bougé jusqu'à la fusion
  (aucun rebase nécessaire ; B n'avait aucun paquet en vol).
- **Conforme à l'annonce** : un référentiel packagé de plus, `zone-franche-togo@1.1`, sha256
  `83413c4a77bfd3928ffb5956c0882772ca279496889ef8401a37f932820d4e50` ; `@1.0` (`58e5bc99…`) et les seize autres artefacts
  identiques à l'octet (le générateur les réécrit à l'identique) ; dix-sept paquets au catalogue ; aucune route, aucun
  champ, aucun événement, aucune migration. Un commun de plus que l'annonce : `gardes-nomenclature.spec.ts` (D-1168-7).
- **Fichiers** : `scripts/referentiels/build.mjs` (une entrée) ; `src/modules/bilan/referentiel/assets/zone-franche-togo-1.1.json`
  (neuf) ; `referentiel-registry.ts`, `regles-consolidation-registry.ts` (pont) ; `etats/zone-franche-togo-1.1.spec.ts`
  (neuf, 23 tests) ; mis à jour : `meta-complete.spec.ts`, `referentiels-additionnels-coherence.spec.ts` (empreinte, CC1 →
  CC3 en classe 9), `referentiel-catalogue.spec.ts` (17), `regles-consolidation-registry.spec.ts`,
  `inventaire-marqueur.spec.ts`, `gardes-nomenclature.spec.ts` (le paquet passe la garde ; cas par l'entrée standard),
  `projection/fiscalite-loader.spec.ts`, `projection/impot.spec.ts` (même résolution fiscale que `@1.0`),
  `test/referentiels-catalogue.e2e-spec.ts` (17).
- **Preuves** :
  - Mesure (spec neuve, vrais paquets) : cas du ticket de 1118 sous `@1.1` : `AM`/`AI`/`AZ` 600 000, `BZ` = `DZ` = 800 000,
    `CASCADE_SOUS_TOTAUX` `OK`, **`valide: true`** ; sous `@1.0` : `AZ` 0, seul `CASCADE_SOUS_TOTAUX` en échec. Entité aux
    quatre rubriques : `AD` 500 000, `AI` 3 100 000, `AP` 300 000, `AQ` 900 000, `AZ` 4 800 000, `BZ` = `DZ` = 6 550 000,
    **`valide: true`** ; sous `@1.0` : `AZ` 300 000, `BZ` 2 050 000. 185/188 en `BJ`/`DM` (au lieu de `DA`), 404 en `DJ`,
    413 et 415 en `BI` (sans poste sous `@1.0`). Présentation égale à `@2.4` bloc par bloc ; paquet fiscal égal à `@1.0`.
  - **Node 24** (étage `verification`, image de l'archive LF de `201c84b`, sous le verrou) : unitaires **376/376 suites,
    12 978 tests verts (9 ignorés)** en deux moitiés `--shard` (188 suites, 7 696 tests, 877 s ; 188 suites, 5 282 tests,
    899 s) ; e2e **45/45 suites, 3 592 tests**, 121 s, aucun rouge.
  - Node 25 (local) : référentiel, états, prévisionnel, consolidation 125/128 suites, 8 228 tests (les 3 restantes
    chargent le client Kafka natif : Node 24 seulement).
  - **Mutations 9/9** (régénération de l'artefact et registre réépinglé à chaque fois, pour rougir sur l'assertion) :
    présentation de `@1.0` entière (13 tests rouges : AC-2 → AC-5), présentation de `@2.2` (9 : AC-2, AC-5 sur
    185/413…), plan de `@2.3` (AC-2), paquet fiscal du droit commun (AC-2 et `impot.spec`), norme qui cite `@2.1` (AC-2),
    pont de consolidation sans `@1.1` (14) ; **refusées par les gardes du générateur** : table de `@2.1` ou de `@2.3` sur
    le plan complet (garde de nomenclature de 1118 : 4041, 4042… sans poste), notes de `@2.1` (renvois sans note).
  - Lint des fichiers touchés 0 ; `tsc` 0 ; `node --check` du générateur. Sans `docker compose up` : aucun module,
    dépendance ni Dockerfile ne change (§1.5) ; le bout en bout du catalogue est prouvé en vrai HTTP (e2e).
  - **Verrou Docker** : 03:49 → 04:15 (première suite complète : dépassement du `timeout` de 25 min sous la charge du
    poste, et `gardes-nomenclature` tombée, D-1168-7), puis 04:18 → 04:33, 04:33 → 04:48, 04:48 → 04:51 (attente de B de
    04:15 à 04:18). Rendu par le `trap` à chaque fois ; aucun conteneur `grp-c` restant, image de vérification supprimée.

## Nommé, non fait

- **Geste de l'utilisateur** (D-1168-6) : déposer `zone-franche-togo@1.1` au catalogue et l'octroyer aux organisations
  en zone franche ; jusque-là elles restent en `@1.0`.
- → B, ordre « d » : la transcription du catalogue (17 couples) ; → D, après 1171 : le miroir de `dossier-service`.
- Le texte d'OpenAPI de `brutN` (D-1168-4).
- La garde de nomenclature de la spec ne joue toujours pas `syscohada-revise@2.4` ni `smt-togo@1.1` (paquets de B) ;
  le canal par l'entrée standard le permet désormais.
