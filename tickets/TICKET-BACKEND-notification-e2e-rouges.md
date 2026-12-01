# TICKET-BACKEND — quatre suites e2e de `prospera-notification-service` sont rouges sur `dev`

**Cible :** `prospera-notification-service` (titulaire : **D** ; prêté à C pour STORY-1165 et 1166)
**Ouvert par :** STORY-1165 (groupe C, 2026-12-01), constaté en jouant la suite e2e sous Node 24
**Priorité :** Should — aucun service ne tombe (unitaires 292/292, pile saine), mais la suite e2e ne protège plus les
routes d'envoi, la route directe ni `/health`
**État :** **fermé** le 2026-12-01 par D — prospera-notification-service **#95**, `dev` **`38fe4ea`**
(`MNV-TICKET(notification)`) ; voir « Résolution » en bas.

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

## Résolution (D, 2026-12-01)

prospera-notification-service **#95**, fusionnée en rebase : `38fe4ea` sur `dev` (départ `ee1a931`, rendu par C ; arbre
fusionné identique à l'arbre éprouvé). Tests seulement, aucun fichier de `src/`, aucune assertion changée :

- `envois`, `appel-de-service`, `rail-notification` : un faux `getModelToken(Utilisateur.name)` (la même `collection()`
  en mémoire que les autres modèles de chaque suite).
- `health` : le faux `admin()` répond à `connect`, `listTopics`, `disconnect` ; `describeCluster`, plus appelé depuis
  STORY-937, sort. `createTopics` n'est pas nécessaire : la suite ne démarre aucun consommateur.

Preuves : Node 25, les quatre suites 4/4, 75 tests ; mutation (un `listTopics` qui rejette ⇒ 3 tests de `health`
rouges) ; **Node 24** (étage `verification`, archive LF de la branche) : e2e **20/20 suites, 297/297 tests** ; lint des
fichiers touchés, `tsc --noEmit` 0. Piège noté au journal de D : un `@InjectModel` de plus dans `EnvoisService` doit être
fourni à chaque suite e2e qui construit le service à la main.
