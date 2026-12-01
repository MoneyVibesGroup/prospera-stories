# TICKET-BACKEND — quatre suites e2e de `prospera-notification-service` sont rouges sur `dev`

**Cible :** `prospera-notification-service` (titulaire : **D** ; prêté à C pour STORY-1165 et 1166)
**Ouvert par :** STORY-1165 (groupe C, 2026-12-01), constaté en jouant la suite e2e sous Node 24
**Priorité :** Should — aucun service ne tombe (unitaires 292/292, pile saine), mais la suite e2e ne protège plus les
routes d'envoi, la route directe ni `/health`
**État :** ouvert

---

## Le constat

Image `verification` construite depuis `git archive` de **`749b3cd`** (`origin/dev` au 01/12, avant STORY-1165), puis
`npx jest --config test/jest-e2e.json -w 2` : **4 suites rouges sur 20, 68 tests sur 297** — exactement les mêmes avec
STORY-1165 (`45fb9e9`), qui n'y touche pas.

| Suite | Cause lue |
|---|---|
| `test/envois.e2e-spec.ts` | `Nest can't resolve dependencies of the EnvoisService (… ?, FinsDeChaine)` : **`UtilisateurModel`** (index 12, injecté par STORY-651 pour l'adresse d'un membre) n'est pas fourni par le module de test |
| `test/appel-de-service.e2e-spec.ts` | idem |
| `test/rail-notification.e2e-spec.ts` | idem |
| `test/health.e2e-spec.ts` | le faux client Kafka n'a pas `admin().listTopics` (STORY-940 / 957 : la supervision crée les topics avant `subscribe`) : `kafka.message` vaut `admin.listTopics is not a function` au lieu du nom du groupe attendu, et `/health` rend 503 |

## Ce qu'il faut faire (D)

- Ajouter `{ name: Utilisateur.name, schema: UtilisateurSchema }` (ou un faux `getModelToken(Utilisateur.name)`) aux
  modules de test des trois suites d'envoi.
- Donner au faux client Kafka de `health.e2e-spec.ts` un `admin()` avec `connect`, `listTopics`, `createTopics`,
  `disconnect`.
- Rejouer la suite e2e sous Node 24 (étage `verification`).

C ne corrige pas : le dépôt est à D (règle §1.4 des groupes).
