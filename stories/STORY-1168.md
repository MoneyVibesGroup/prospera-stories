# STORY-1168 : `zone-franche-togo@1.1` reprend la correction de la cascade des sous-totaux de `@2.2` — une entité en zone franche obtient une liasse `valide: true`

Status: in-progress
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
  le poste jusque-là ; → B, la transcription `referentiels-packages.snapshot.ts` du catalogue (dix-sept couples) et le
  **dépôt de la version** au catalogue pour qu'une organisation puisse être octroyée `@1.1` (geste d'exploitation d'un
  `PLATFORM_ADMIN`, aucun semis ne le fait).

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
