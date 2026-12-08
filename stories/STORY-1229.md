# STORY-1229 : La CI de bilan-service, et les tests qui lisent un dépôt voisin joués contre un voisin à jour, en local puis en CI

Status: done — **livrée le 2026-12-08**. Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu sur `origin/main` : STORY-1228 ; **1229 libre**). Nom de travail : CORRECTIFS-7. Suite du « non prouvé » de STORY-1224. Règle de l'utilisateur : « corriger, pas contourner ».

## 1. CI GitHub de bilan-service (PR bilan #216, `6e367f1`)
Node 24 : `npm ci`, binaire Kafka natif, lint (`NODE_OPTIONS=--max-old-space-size=6144` : le lint type-checké de ce service dépasse le tas par défaut, « heap out of memory » mesuré), **typecheck** (script `typecheck` ajouté), build, tests unitaires (4066 tests), tests e2e, et un second job sur un **vrai MongoDB** (`mongo:7`, `test/mongo/*.mongo-spec.ts`, STORY-1139). Vert : https://github.com/MoneyVibesGroup/prospera-bilan-service/actions/runs/47988223720 .
Défaut préexistant exposé, corrigé : `test/openapi-contract.e2e-spec.ts` (jamais rejoué depuis CORRECTIFS-6, faute de CI) attendait encore les 37 objets OPAQUES que STORY-1224 a typés (inventaire `RESTE_HORS_PERIMETRE`, quatre listes d'écarts opaques, décompte des états du moteur) : 6 tests rouges en CI. Les attentes passent à « aucun objet opaque » (invariant) ; 570/570.

## 2. Les tests qui comparent à un dépôt voisin
Un petit assistant `test/voisins.ts` (copié dans bilan, balance, comptabilité) : le voisin se trouve par une variable (`PROSPERA_STORIES`, `PROSPERA_PLATEFORME`, `BILAN_SERVICE_DIR`), à défaut par le dépôt frère ; **`VOISINS_REQUIS`** (`1` ou liste de noms) fait d'un voisin requis introuvable un **ROUGE** nommant ce qui manque (avant : test sauté en silence). Les gardes « ce voisin ne porte pas encore le manifeste » (financement, consolidation, conseil) sont rouges elles aussi si le voisin est requis.

| Test | Dépôt | Voisin lu (variable) | Contre un voisin À JOUR | Mutation rouge | CI |
|---|---|---|---|---|---|
| `module.manifest.spec` | comptabilité #52 | `prospera-stories` main (`PROSPERA_STORIES`) | ROUGE le 07/12 : stories annonçait 0.22.0 (STORY-1145) avant la fusion de MNV-1145 (comptabilité #51, copie identique à la source, vérifiée octet par octet) ; vert contre 0.21.0, et vert en CI après #51 | copie allongée d'une ligne : 1 rouge | jouée (stories public, sans clé) |
| `etat-publie.spec`, `series-des-journaux.spec` | comptabilité #52 | `prospera-plateforme` aux étiquettes `garde-etat-publie-v1` et `series-v1` (`PROSPERA_PLATEFORME`) | verts | 1 rouge chacun | **en attente du secret `VOISIN_CLE_PLATEFORME`** (avertissement visible) |
| `financement.manifest.spec`, `consolidation.manifest.spec`, `etat-publie.spec` | bilan #216 | `prospera-stories` main ; `prospera-plateforme` (étiquette) | verts (21/21) | 1 rouge chacun | stories jouée ; plateforme en attente du secret |
| `referentiel-assets-coherence.spec` | balance #199 | `bilan-service` dev (`BILAN_SERVICE_DIR`, clé `VOISIN_CLE_BILAN` déjà posée) | vert | un octet ajouté à un artefact du voisin : rouge | jouée (`VOISINS_REQUIS=bilan-service`) |
| `statut-paquet.spec` (vocabulaire) | balance #199 | `bilan-service` dev | vert | statut du vocabulaire du voisin changé : rouge | jouée |
| `conseil-access.invariant.spec` | balance #199 | `prospera-stories` main | vert | rouge | jouée (stories public) |
| `etat-publie.spec` | balance #199 | `prospera-plateforme` (étiquette) | vert | rouge | en attente du secret |

Le voisin à jour est un `git archive` de `origin` hors des dépôts (jamais les copies de travail de l'utilisateur, dont `prospera-stories` est en retard de 265 commits). `prospera-stories` est PUBLIC : cloné sans clé. `prospera-plateforme` est privé et les copies y sont épinglées à une **étiquette**, pas à une branche : la CI archive l'étiquette (`git archive`).

## 3. Gates
Aucun code de service ne change (CI, assistant de test, tests) : les 18 gates de `e2e/gate/` ne sont pas rejoués ; une pile ne prouverait rien de plus que les CI.

## Non prouvé
- Les comparaisons à `prospera-plateforme` (garde partagée, séries) ne sont pas jouées en CI : il manque le secret `VOISIN_CLE_PLATEFORME` (clé de déploiement en lecture seule de `prospera-plateforme`) dans bilan-service, balance-service et comptabilite-service. Elles sont prouvées en local contre l'étiquette à jour, et la CI le dit par une annotation.
- Les suites unitaire et e2e de bilan, rejouées localement sous une mémoire saturée, ont dépassé leurs délais : la CI GitHub (vert) fait foi.
