# STORY-1447 : un envoi trop volumineux répond 413, pas 500

Status: code (poste 2, 2026-12-30) — 16 PR, à intégrer par le poste 1. Fiche écrite le 2026-12-29 avant le code.

**Nature :** défaut, trouvé en écrivant STORY-1445. **Complexité :** petite, dans chaque service.
**Dépôts :** les services dont `src/common/filters/all-exceptions.filter.ts` ne traduit pas l'erreur du lecteur de corps.
Cabinet est corrigé par STORY-1445 (#32) et fiscal par STORY-1446 (#139) : ils ne sont pas repris ici.
**Pas pour le moment :** terrain, recouvrement, croissance, réseau, assureur-fictif (consigne de l'utilisateur).

---

## Pourquoi

Express refuse un corps JSON de plus de 100 Ko avec sa propre erreur (`type: "entity.too.large"`). Notre filtre ne la reconnaît pas : elle
sort en 500 « erreur interne », et s'écrit au journal comme une panne. La personne lit que le service est en panne et recommence, alors que
son envoi ne passera jamais.

## La règle

1. Cette erreur devient **413**, code `CORPS_TROP_VOLUMINEUX`, message « La demande est trop volumineuse : rien n’a été enregistré. »
2. Elle s'écrit au journal en avertissement, sans aucun morceau du corps.
3. Les limites ne changent pas ici. Une route qui admet par son contrat un corps de plus de 100 Ko relève la sienne, et elle seule, dans sa
   propre story.

Modèle : cabinet-service, commit 022ca13.

## Critères d'acceptation

- AC-1 : un JSON au-dessus de la limite, envoyé par HTTP, reçoit 413 et le code ; rien n'est enregistré.
- AC-2 : un JSON illisible reste un 400, et une panne inconnue reste un 500.
- AC-3 : la ligne du journal est un avertissement et ne cite pas le corps.
- AC-4 : chaque service corrigé a son essai par HTTP, et une faute volontaire (la traduction retirée) le fait échouer.
- AC-5 : liste des routes dont le contrat admet plus de 100 Ko sans que la limite soit relevée, service par service.

## Livraison (poste 2, 2026-12-30)

**PR** (branche `MNV-1447`, base `dev`, non fusionnées, indépendantes) : admin-panel #81, auth #115, balance #240, bilan #275, document #76, dossier #91, expert-comptable #15, kyc #44, catalogue #183, assurance #38, liaison-assureur #13, microfinance #21, notification #125, paie #16, sinistres #74, ventes #36.

La même traduction partout : `src/common/filters/corps-trop-volumineux.ts`, appelée à l'entrée du filtre. L'erreur devient une exception 413
ordinaire, donc le journal reçoit un avertissement sans pile.

### Les services non touchés

- **`paiement`** : à faire par le poste 1 (le poste 2 n'y touche pas).
- **`ia`** : répond déjà 413, avec le code `PAYLOAD_TOO_LARGE`. À aligner ou non : décision de A.
- **`comptabilite`** : n'a pas de filtre à elle ; Nest répond déjà 413, sans code ni message français.

### Prouvé ici

- AC-1 à AC-4 : essai par HTTP dans chaque service ; la traduction retirée fait échouer les 16 essais.
- Suites unitaires complètes : aucun échec dû au changement. Les suites rouges ici le sont aussi sur `dev` avec les mêmes dépendances ; quatre
  tests à délai ont échoué sous charge et passent seuls.

### Reste au poste 1

Types et suite complète avec les dépendances à jour (`auth`, `bilan`, `microfinance`, `notification`, `paie`, `ventes` : paquets absents ou
périmés sur le poste 2), e2e, `docker compose up`. La CI GitHub ne démarre pas (facturation du compte).

### AC-5 : routes dont le contrat admet plus que la limite

Limite en vigueur : 100 Ko, sauf `notification` (1 Mo), `paie` (3 Mo), `ventes` (10 Mo). Seuils estimés sur une ligne ordinaire.

| Service | Route | Le contrat admet | Refusé à partir d'environ |
|---|---|---|---|
| **balance** | `POST /dossiers/{id}/balances` | lignes sans maximum | **580 comptes** |
| **bilan** | `POST …/bilan/etats` et `…/etats/{id}/recalculer` | 5 000 soldes par exercice | 1 570 soldes, tous exercices réunis |
| bilan | `POST …/bilan/table-de-passage/dry-run` et les six `…/etats/*/dry-run` | 5 000 soldes par exercice | 1 570 soldes |
| balance | `POST …/cahiers/depenses/lot` | 500 lignes | 390 lignes |
| balance | `POST …/cahiers/recettes/lot` | 500 lignes | à mesurer, même ordre |
| balance | éléments d'une feuille de révision (`RemplacerElementsDto`) | 200 éléments de 500 lignes | selon le contenu |
| balance | `POST …/pieces/ocr/{lotId}/appliquer` | 100 pièces, valeurs libres | selon le contenu |
| document | `POST /ged/cabinet/fonds/{n}/recolements` | 5 000 boîtes | selon les numéros |
| document | `POST /ged/cabinet/fonds/{n}/destructions` | 5 000 pièces | 2 600 à 3 800 |
| document | `POST /ged/pieces/{id}/versions/{v}/lecture/saisie` | 200 000 caractères | 100 000 caractères |
| notification | `POST /envois` | pièces jointes jusqu'à 8 Mo en base64 | 1 Mo au total |

Relevé fait sur les bornes des DTO. Les corps relayés sans contrat par `admin-panel` et ceux que `assurance`, `sinistres`, `microfinance` et
`liaison-assureur` valident à la main n'ont pas de borne lisible : non relevés.

**À planifier en premier** : `POST /dossiers/{id}/balances`, puis les deux routes des états du bilan.
