# STORY-1243 : Le statut du paquet fiscal, lisible — « validé par un fiscaliste le …, par … » (P7, R2)

Status: done (2026-12-19 ; codée le 2026-12-16 par le poste 2, `REGLES-DES-GROUPES.md` §1.11 ; groupe C, lot 9 n° 20,
EPIC-286, 2 points ; fiche écrite juste avant le code, annoncée dans « ⚠ Contrats » du journal de C ; intégrée par le
poste 1 : `prospera-fiscal-service` **#110** → `dev` `33edba8`).

**Service :** `prospera-fiscal-service` (module `paquets`, domaine `paquet-fiscal`). Aucun autre dépôt.
**Proposition :** P7 « la garantie » · **Rempart :** R2 (référentiel tenu et garanti) · **Dépend de :** STORY-298
(`_meta.validations`, `lireValidations`, `statutElement`). **Débloque :** FE-102 (A, amendée P7) ; **STORY-1284**
(un paquet par loi de finances) l'emprunte pour que chaque paquet neuf se lise « à valider ».

## Pourquoi

Les paquets fiscaux portent déjà « à valider par un fiscaliste » (`_meta.statut`, `_meta.miseEnGarde`) et, depuis 298,
une liste `_meta.validations` (`chemin`, `par`, `le`). Le service sait dire le statut d'**un élément** à qui lui donne des
chemins (`…/validation?chemins=`), mais aucune lecture ne dit **le statut du paquet** : validé en entier, en partie, ou
pas du tout, par qui et quand, section par section. L'écran FE-102 (le marqueur « Validé par un fiscaliste le …, par … »
et le détail des sections) n'a rien à lire. La story donne ce statut, calculé du paquet vérifié, jamais supposé.

## Décision de périmètre : la garantie est retirée de l'écran (D-1243-1)

Le 16/12/2026, l'utilisateur a retiré la garantie de FE-102 (`frontend-stories/FE-102.md`, « Garantie retirée sur
décision de l'utilisateur le 16/12/2026 » ; `frontend-sprint-status.yaml` 5.81.28) : ni la garantie, ni son plafond, ni
son texte ne sont affichés, ils sont suspendus. Cette décision est la plus récente et prime sur le plan du 08/12 (§2.3 P7,
« le texte de la garantie »). **La story ne livre donc que le statut du paquet.** Aucun champ « garantie », « plafond » ni
texte juridique n'est créé ; aucun texte n'est inventé. Hors code, restent à l'utilisateur : la validation réelle par un
fiscaliste, le plafond, l'assurance, le texte définitif (si la garantie revient, elle s'ajoutera en champ facultatif
additif, sans rien renommer).

## Critères d'acceptation

1. **Route.** `GET /api/v1/paquets-fiscaux/{type}/{pays}/{annee}/statut` (mêmes droits et mêmes refus que
   `GET …/{type}/{pays}/{annee}` : accès fiscal, 403 sans droit actif, 502 sur un paquet altéré ou invalide) rend le statut
   du paquet **octroyé** à l'organisation. Aucun droit neuf.
2. **Statut du paquet** : `VALIDE` si toutes les sections sont `VALIDE` ; `A_VALIDER` si aucune section n'est ni `VALIDE`
   ni `PARTIEL` ; `PARTIEL` sinon. Un paquet sans section est `A_VALIDER`. Fail-closed : une entrée de validation
   incomplète (sans valideur, sans date, chemin invalide, statut autre que `VALIDE`) ne valide rien.
3. **Sections** : une par rubrique de premier niveau du paquet, hors `_meta`, dans l'ordre du paquet. Une section est
   `VALIDE` si **elle-même** porte une validation complète (`valideePar`, `valideeLe` rendus) ; `PARTIEL` si seuls des
   éléments **en dessous** d'elle sont validés (`elementsValides` les compte, `valideePar`/`valideeLe` à `null`) ;
   `A_VALIDER` sinon. Une validation d'un ancêtre ne peut pas exister (une rubrique est la racine).
4. **Le marqueur** : `derniereValidation` `{ par, le }` = la validation complète la plus récente du paquet (date, puis
   rang dans la liste), `null` s'il n'y en a aucune ; `valideurs` = les noms distincts, dans l'ordre de première
   apparition. `statutPublie` = `_meta.statut` tel que publié (texte libre) ou `null` : l'écran ne le montre pas comme un
   statut, c'est la mention d'origine.
5. **Identité de la version** : `code`, `version`, `checksum` rendus, ceux de la version octroyée, vérifiée par
   empreinte. Une mise à jour du paquet (nouvelle version, FR-F68) repart de ses propres validations : une validation
   ne passe jamais d'une version à l'autre.
6. **Lecture seule** : aucune écriture, aucun fait publié. Basculer un élément en `VALIDE` reste un acte de données
   (nouvelle version publiée du paquet, par un fiscaliste), jamais un appel à ce service.
7. **OpenAPI typée** (DTO dédiés, aucun objet opaque) ; l'enum du statut est publiée.

## Décisions retenues par défaut (contestables)

- **D-1243-1** — La garantie est hors du code (voir ci-dessus), conformément à la décision du 16/12.
- **D-1243-2 — Une route neuve plutôt qu'un champ de plus dans le paquet.** Le paquet complet pèse des centaines de
  rubriques ; l'écran n'a besoin que du statut. `…/validation?chemins=` reste à l'octet.
- **D-1243-3 — Les sections sont les rubriques de premier niveau.** C'est le grain des validations de l'artefact
  (`tva`, `is`, `cnss`…) ; un grain plus fin reste lisible par `…/validation?chemins=`.
- **D-1243-4 — `par` est rendu tel que consigné au paquet** (texte libre : le nom du fiscaliste, sa qualité). Le
  backend ne porte pas d'identifiant utilisateur ici : la règle « Prénom Nom partout » est tenue par la donnée (la
  validation d'un paquet est un acte humain consigné par nom dans une version publiée). L'écran affiche `par` tel quel.
- **D-1243-5 — Rien ne prouve que `par` est un fiscaliste** : le service ne vérifie pas la qualité du valideur, il
  relaie ce que la version publiée du paquet dit. La qualité est portée par le texte de `par` (« Me … », « Fiscaliste
  agréé … »). Pas de droit neuf, pas de « → B ».
- **D-1243-6 — Aucun fait publié, aucun topic, aucun manifeste** : lecture pure.

## Questions au PO (défaut appliqué)

- **Q-PO-1243-1 — La garantie revient-elle ?** Défaut : non, suivre la décision du 16/12 ; aucun champ. Si oui : un
  champ facultatif `garantie` additif (texte, version, plafond) vide tant que l'utilisateur ne le fixe pas.
- **Q-PO-1243-2 — Le statut global exige-t-il que TOUTES les rubriques soient validées ?** Défaut : oui (`VALIDE` =
  toutes) ; sinon `PARTIEL`. Un paquet ne se dit jamais « validé » sur une partie seulement.

## Contrat

```
GET /api/v1/paquets-fiscaux/{type}/{pays}/{annee}/statut  → 200
{
  code, version, checksum,
  statut: "VALIDE" | "PARTIEL" | "A_VALIDER",
  statutPublie: string | null,
  derniereValidation: { par, le } | null,
  valideurs: string[],
  sections: [{ chemin, statut: "VALIDE"|"PARTIEL"|"A_VALIDER",
               valideePar: string|null, valideeLe: string|null, elementsValides: number }]
}
```

## Hors périmètre

La garantie (texte, plafond, assurance) ; la validation réelle par un fiscaliste ; le grain sous la rubrique ;
tout écran (FE-102, à A) ; la publication d'un paquet validé.

## Ce que STORY-1284 doit savoir

- Le statut se **calcule** de `_meta.validations` : un paquet neuf (2025, 2026, 2027, 2024) sans entrée de validation
  se lit `A_VALIDER` avec toutes ses sections `A_VALIDER`, sans rien faire. Ne **pas** copier les validations d'un
  paquet dans un autre : elles ne valent que pour la version qui les porte (AC-5).
- Une section `VALIDE` suppose une entrée `{ chemin: "<rubrique>", statut: "VALIDE", par, le }` ; la date au format
  `AAAA-MM-JJ` réelle, le valideur non vide. Sinon l'entrée est ignorée (fail-closed).
- Le statut lit les rubriques de premier niveau de **chaque** paquet : une rubrique ajoutée (déficits, amortissements
  différés, minimum forfaitaire, zone franche, case H) apparaît d'elle-même, `A_VALIDER`.
- Module : `src/domain/paquet-fiscal/statut-paquet.ts` (fonction pure `statutPaquet`) ; service
  `PaquetsService.statutDuPaquet` ; DTO `src/modules/paquets/dto/statut-paquet.dto.ts`. `openapi.json` régénéré par
  `npm run openapi:snapshot`.
- La branche `MNV-1243` du dépôt est la base de 1284.

## Livraison (poste 2, 16/12/2026)

**Statut : `code`** — PR `prospera-fiscal-service` **#110** (base `dev`, NON fusionnée), branche `MNV-1243`, tête
`23701b6`. À intégrer par le poste 1 (groupe C).

**Prouvé sans Docker** : eslint (fichiers touchés, 0 avertissement), `tsc`, `nest build` (prebuild inclus) verts ;
unitaires domaine + service + contrôleur 75/75 (9 tests neufs du domaine, 2 du service, 1 du contrôleur) ; mutations
des règles neuves 6/6 rouges sur l'assertion (tous les statuts, PARTIEL sous une rubrique, rubrique propre seule,
`_meta` exclu, validation la plus récente) ; `openapi.json` régénéré (+181 lignes, aucune suppression), contrat
`src/openapi.spec.ts` 11/11 ; suite complète 304 suites / 4721 tests verts, 8 suites rouges étrangères aux fichiers
touchés (kafka-producer, outbox-relay, `app.module.invariant`, `app-cablage.invariant`, livrable-ac7, livrable-notes,
livrable-etats-fiscaux, balayage-lineaire : Kafka Confluent et délais de ce poste).

**Reste à prouver sur le poste 1** : `docker compose up` du service ; e2e sur vrai MongoDB (la route lit le paquet
octroyé d'une vraie organisation) ; les 8 suites rouges rejouées ; **régénération d'`openapi.json` après rebase sur
`story/1236-ebnl-echeances`** (`npm run openapi:snapshot`, conflit attendu).

**Écart** : la garantie n'est pas livrée (D-1243-1, décision du 16/12). **→ A (FE-102)** : le marqueur lit `statut`,
`derniereValidation` ; le détail lit `sections[]` ; en cas d'échec de lecture (502), « Statut non lu » (le statut n'est
jamais supposé validé).

**Vérification des quatre suites non-Kafka (poste 2, 16/12, par STORY-1284)** : `livrable-ac7`, `livrable-notes`,
`livrable-etats-fiscaux`, `balayage-lineaire` jouées seules (`--runInBand`) sur `origin/MNV-1243` : 4/4 suites, 141/141 tests verts. Leur
rouge en suite complète est un délai sous charge du poste 2, **préexistant** ; 1243 ne les fait pas rougir, aucune correction.

## Intégration (poste 1) — 2026-12-19

**Fusion :** `prospera-fiscal-service` **#110** en « Rebase and merge » → `dev` **`33edba8`** (tête testée `6e650b0`,
puis `234e5e0` qui ne touche que `scripts/recette/1243`). Rebase de `23701b6` sur `dev` `d34c98a` (après 1236 #109,
Q-PO-1236-2 #112 et la RSH #113) **sans conflit**, avec `core.autocrlf=false` ; `openapi:snapshot` rejoué : `openapi.json`
**inchangé**. Contrat inchangé (forme annoncée le 16/12). **Aucun défaut trouvé** ; aucun changement de `src/` à
l'intégration. La garantie reste hors du serveur (décision de l'utilisateur du 16/12, relayée par A).

**Ajouté dans la PR :** `test/statut-paquet.conformite-spec.ts` (MongoDB réel : l'octroi d'une vraie organisation rangé en
base, PARTIEL par rubrique avec valideur et date, l'entrée sans valideur ignorée ; une nouvelle version octroyée repart
de SES validations ; octroi révoqué et objet altéré refusés) ; deux cas e2e de la route dans `test/paquets.e2e-spec.ts` ;
la pile `scripts/recette/1243/pile-1243.yml` (MongoDB authentifié de STORY-295, Kafka, Redis, MinIO, service en image de
production) et le scénario `gate-1243.mjs`.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) : binaire Kafka natif chargé ;
eslint, tsc, build : 0 ; **unitaires 317 suites, 4 803 réussis, 2 sautés, 0 rouge** (les 8 suites rouges du poste 2 sont
vertes ici en suite complète) ; **e2e 20 suites, 463/463** ; **conformité sur `mongo:7` en jeu de répliques** :
`statut-paquet` 4/4, `rattachements-paquet` 5/5, `versions` 10/10 ; **`docker compose up`** : Nest démarré, aucune erreur
de dépendance ; **`gate-1243` 14/14** : 401, 403 `KYC_NOT_APPROVED`, 200 `PARTIEL` (sections dans l'ordre, `_meta` exclu,
dernière validation, valideurs, `statutPublie`), aucune garantie ni plafond, nouvelle version `A_VALIDER` partout, objet
altéré 502 `REFERENTIEL_INTEGRITY`, lecture seule, OpenAPI du service (route et enum).

**Reste ouvert :** **→ A (FE-102)** : le marqueur lit `statut` et `derniereValidation`, le détail `sections[]` ; 502 →
« Statut non lu ». STORY-1284 (#111) repassée en base `dev` avant la fusion, intégrée ensuite.
