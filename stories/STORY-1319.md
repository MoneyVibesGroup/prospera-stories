# STORY-1319 : les échéances d'un dossier sur un mois, en une lecture

Status: in-progress (2026-12-24) — contrat écrit avant le code. Lot 9 de C, demande de B (STORY-1318, le reporting mensuel du dirigeant).

**Points :** 3 · **Dépôt :** `prospera-fiscal-service` (branche `c-echeances-du-dossier`)
**Dépend de :** STORY-315 (calendrier du portefeuille), 317 et 1236 (les deux reports), 343 (déposée, payée), 349 (obligations sociales).
**Débloque :** STORY-1318, § 4 « La source, ensuite ».

## Pourquoi

Le PDF du dirigeant dit ce qui est à payer le mois suivant. Avec `GET /obligations/calendrier`, B doit lire deux années, choisir la bonne
date et suivre les pages. Surtout, une liste vide y veut dire quatre choses : rien à payer, rien de calculé, dossier hors de la portée,
dossier inconnu. Le dirigeant lirait « rien à payer » alors que personne n'a rien calculé.

## Ce qui doit être vrai à la fin

1. **AC-1** — Les échéances d'un dossier entre deux dates se lisent en un appel, toutes années d'obligation confondues, chacune avec la date à
   montrer. La TVA de décembre due en janvier est dans janvier.
2. **AC-2** — Un report qui fait changer de mois déplace la ligne, dans les deux sens.
3. **AC-3** — Dossier inconnu, d'une autre organisation, hors de la portée, archivé ou pas encore projeté : le même `404 DOSSIER_INTROUVABLE`.
   Jamais une liste vide.
4. **AC-4** — L'état du fiscal et celui du social sont rendus à part, pour les années et les mois dont les échéances tombent dans la plage.
   `ETABLI` n'est rendu que s'il est prouvé.
5. **AC-5** — Les obligations sans date sont rendues à part, avec leur nombre.
6. **AC-6** — Un plafond atteint se dit (`complet: false`).
7. **AC-7** — La lecture passe par un index ; elle ne charge pas toutes les années du dossier.

## Décisions

- **D-1319-1 — le chemin** est `dossiers/{id}/obligations/echeances`, pas `dossiers/{id}/echeances` : `GET /echeances` existe déjà et ne
  connaît que le dépôt de la liasse.
- **D-1319-2 — la date est celle qui est en base.** `echeance` est déjà la date applicable : la dérivation y écrit la date du jour ouvrable, le
  report de l'administration la remplace (`echeanceApplicable`). Aucune seconde règle n'est écrite.
- **D-1319-3 — la dérivation enregistre son constat** (implantations laissées de côté, taxes indéterminées, personnes). Son rapport n'était
  rendu qu'à l'appelant puis perdu : « tout est calculé » n'était donc pas prouvable. Sans constat, l'état est `A_CONFIRMER`.
- **D-1319-4 — l'année d'avant compte toujours** : on ne déduit pas ses échéances du paquet d'une autre année.
- **D-1319-5 — sans base de rémunération, le social est `NON_ETABLI`**, même pour une entreprise sans salarié : le fiscal ne le sait pas.
- **D-1319-6 — les obligations des personnes physiques sont rendues**, avec leur `redevableId` : c'est à l'appelant de choisir ce qu'il montre.

## Signalé, hors de cette story

- **Le jour ouvrable des obligations sociales.** Elles naissent à la date du texte (le 15), sans report au jour ouvrable ; la publication des
  jours fériés les reporte ensuite, et une base réécrite les ramène au 15. Question de droit à trancher d'abord : l'article 5 du LPF vaut-il
  pour les cotisations de la CNSS ? D'ici là, la route rend la date en base, comme le calendrier du portefeuille.
  → Corrigé à la source par **STORY-1320**.

## Contrat

### La route

`GET /api/v1/dossiers/{dossierId}/obligations/echeances?echeanceDu=2026-11-01&echeanceAu=2026-11-30`

- Au **jeton du membre**, comme `GET /obligations/calendrier` : rôles `TENANT_ADMIN` ou `TENANT_USER`, accès fiscal ouvert.
- `echeanceDu`, `echeanceAu` : obligatoires, `AAAA-MM-JJ`, bornes incluses, **62 jours au plus**.
- Ce n'est pas `GET /echeances`, qui ne connaît que le dépôt de la liasse. Les deux se lisent ensemble.
- Pas de pagination.

### La réponse 200

```json
{
  "dossierId": "66f1c0de5e1f4a0012ab0d01",
  "echeanceDu": "2027-01-01",
  "echeanceAu": "2027-01-31",
  "complet": true,
  "lignes": [
    { "obligationId": "…", "redevableId": "entreprise", "implantationId": "principale", "pays": "TG",
      "taxe": "TVA", "libelle": "Taxe sur la valeur ajoutée", "periode": "2026-12",
      "echeance": "2027-01-15", "statut": "DEPOSEE", "deposee": true, "payee": false,
      "reglement": { "etat": "RIEN_A_REGLER", "miseEnEvidence": false, "rapproche": 0, "nombre": 0, "reste": null, "proposition": null,
                     "chemin": "/api/v1/obligations/…/reglements" } }
  ],
  "sansDate": { "nombre": 0, "lignes": [] },
  "ecartees": 0,
  "etabli": {
    "fiscal": { "etat": "ETABLI", "annees": [
      { "annee": 2026, "etat": "ETABLI", "deriveeLe": "2026-02-03T09:12:00.000Z", "motifs": [] },
      { "annee": 2027, "etat": "ETABLI", "deriveeLe": "2027-01-04T08:00:00.000Z", "motifs": [] } ] },
    "social": { "etat": "ETABLI", "periodes": [ { "periode": "2026-12", "etat": "ETABLI", "motifs": [] } ] }
  }
}
```

- **`echeance` : la date à montrer, déjà calculée.** B n'a rien à recalculer. C'est elle que le filtre lit : un report qui change de mois
  déplace la ligne, dans les deux sens. L'année de l'obligation ne compte pas : la TVA de décembre 2026 est dans janvier 2027.
  - Sans report de l'administration : la date du texte, repoussée au premier jour ouvrable quand cette règle s'applique.
    La retenue d'IRPP se reporte ; **les cotisations sociales, non : toujours la date du texte, le 15**, même un samedi ou un jour férié
    (STORY-1320, à confirmer avant la mise en service).
  - Avec un report de l'administration : la date accordée, **telle quelle**. Le jour ouvrable n'est pas recalculé dessus. Si la date
    légale (jour ouvrable compris) devient plus tardive que la date accordée, c'est elle qui vaut.
- `lignes` : triées par date. Les obligations écartées par le cabinet n'y sont pas ; `ecartees` dit combien il y en avait.
- `redevableId` : `entreprise`, ou l'identifiant d'une personne physique du dossier (l'IRPP d'un gérant). **B filtre `entreprise` si la page
  ne doit pas montrer la déclaration personnelle d'un gérant.**
- `pays` : celui de l'implantation ; `null` s'il n'est pas connu.
- `deposee` et `payee` : deux faits distincts, les mêmes que sur le calendrier du portefeuille.
- `reglement` (ajouté le 24/12, demande de STORY-1318) : la situation du règlement, la même que sur le calendrier du portefeuille
  (STORY-343), avec `etat` et `reste` :

| `reglement.etat` | Sens | `reste` | Ce que l'appelant peut écrire |
|---|---|---|---|
| `NON_DEPOSEE` | la version courante n'est pas déposée | `null` | à déclarer |
| `RIEN_A_REGLER` | déposée, montant déclaré nul | `null` | déposée, rien à payer |
| `SANS_MONTANT` | déclaration qui ne porte pas de montant | `null` | déposée, rien à payer |
| `DEPOSEE_SANS_REGLEMENT` | déposée, aucun règlement enregistré | `null` | déposée, aucun règlement enregistré |
| `REGLEMENT_PARTIEL` | un règlement ne couvre pas tout | le reste, en unités mineures | déposée, reste X à payer |
| `REGLEE_A_CONFIRMER` | les règlements enregistrés couvrent le dû | `0` | déposée, réglée |
| `RESTE_A_RELIRE` | réglée sur une version antérieure de la déclaration | `null` | déposée, règlement à vérifier |
| `PAYEE` | le cabinet l'a marquée payée | selon les règlements | payée |

  **`DEPOSEE_SANS_REGLEMENT` ne prouve pas qu'il reste un dû** : des acomptes peuvent le couvrir, ou le paiement n'a pas été enregistré.
  Ne pas écrire « à payer » dessus. Le montant exact, acomptes déduits, se lit obligation par obligation (STORY-340).
- `sansDate` : les obligations dont la date n'est pas connue (« date à confirmer »), mêmes champs, `echeance: null`. Sont rendues celles qui
  peuvent tomber dans la plage : une période mensuelle ou trimestrielle, du premier jour de son dernier mois à la fin du mois suivant ; toute
  autre période (annuelle, acompte), pendant son année et l'année suivante. Une même ligne revient donc sur plusieurs mois tant que sa date
  n'est pas fixée.
- `complet: false` : plus de 1 000 lignes datées, ou plus de 1 000 sans date. La liste est alors coupée : ne pas la présenter comme entière.

### `etabli` : trois états, jamais un booléen

| État | Sens | Ce que B peut écrire |
|---|---|---|
| `ETABLI` | tout ce qui devait être calculé pour la plage l'a été | une liste vide veut dire « rien à échéance » |
| `A_CONFIRMER` | une partie manque, ou rien ne prouve que c'est complet ; `motifs` dit quoi | montrer les lignes, et dire que la liste peut être incomplète |
| `NON_ETABLI` | rien n'a été calculé pour l'entreprise | **ne jamais écrire « rien à payer »** |

Pour STORY-1318 : `ETABLI` → `DISPONIBLE`, `A_CONFIRMER` → `INCONNU`, `NON_ETABLI` → `NON_ETABLI`, tout refus → `INDISPONIBLE`.

Les lignes rendues restent vraies dans les trois cas (`NON_ETABLI` peut porter la ligne d'IRPP d'un gérant).
L'état d'ensemble : `ETABLI` si tout l'est, `NON_ETABLI` si rien ne l'est, `A_CONFIRMER` sinon.

#### `fiscal` : par année d'obligation
Années regardées : **chaque année de la plage et celle d'avant** (la TVA de décembre se paie en janvier ; les déclarations annuelles l'année
suivante). Hors janvier, l'année d'avant ne peut porter que des obligations annuelles : B peut le dire dans sa phrase.
Une année est `ETABLI` si sa dernière dérivation a produit au moins une obligation **de l'entreprise**, n'a rien laissé de côté, et couvre
toujours les implantations actives, les personnes et le type d'entité du dossier d'aujourd'hui. Pour le savoir, la dérivation enregistre désormais son constat.

| `motifs[].code` | État | Sens | Champs |
|---|---|---|---|
| `EXERCICE_ABSENT` | `NON_ETABLI` | aucun exercice du dossier ne finit cette année-là : rien à dériver dans Prospera | |
| `EXERCICE_NON_DERIVE` | `NON_ETABLI` | l'exercice existe, ses obligations n'ont pas été calculées | |
| `DERIVATION_SANS_CONSTAT` | `A_CONFIRMER` | calculées avant cette story : relancer la dérivation suffit | |
| `IMPLANTATION_NON_DERIVEE` | `A_CONFIRMER` | implantation laissée de côté, ou ajoutée depuis | `implantationId`, `detail` |
| `IMPLANTATION_SANS_OBLIGATION` | `A_CONFIRMER` | implantation calculée, aucune obligation trouvée | `implantationId` |
| `OBLIGATION_INDETERMINEE` | `A_CONFIRMER` | on ne sait pas si cette taxe s'applique (régime fiscal inconnu…) | `taxe`, `implantationId`, `redevableId`, `detail` |
| `CATALOGUE_MAL_FORME` | `A_CONFIRMER` | des entrées du paquet fiscal sont illisibles | `implantationId`, `redevableId` |
| `REDEVABLE_NON_DERIVE` | `A_CONFIRMER` | personne physique ajoutée depuis, ou laissée de côté | `redevableId` |
| `REDEVABLE_SANS_OBLIGATION` | `A_CONFIRMER` | personne calculée, aucune obligation au catalogue | `redevableId` |
| `TYPE_ENTITE_CHANGE` | `A_CONFIRMER` | le type d'entité du dossier a changé depuis | `detail` |

Si aucune obligation de l'entreprise n'est sortie (« seulement l'IRPP du gérant »), l'année est `NON_ETABLI`, avec les motifs ci-dessus.
Une obligation écartée par le cabinet ne change pas l'état : elle a été calculée, puis écartée par un choix motivé.
**À savoir pour un client repris cette année** : si l'exercice d'avant n'est pas dans Prospera, l'état d'ensemble reste `A_CONFIRMER` toute
l'année (motif `EXERCICE_ABSENT` sur l'année d'avant). Le fiscal ne peut pas distinguer une entreprise neuve d'une entreprise reprise. B lit
`annees[]` s'il veut une phrase plus précise (« hors déclarations annuelles de 2025 »).
Limite : l'état vaut à la date `deriveeLe`. Un régime fiscal changé depuis, chez dossier-service, ne se voit qu'à la dérivation suivante.
**Associations (`EBNL`)** : leurs obligations ne passent pas par ici. La route rend `NON_ETABLI` ; lire `GET /dossiers/{id}/ebnl/obligations-fiscales`.

#### `social` : par mois de paie
Mois regardés : **le mois qui précède chaque mois de la plage** (les cotisations et la retenue d'octobre se paient en novembre).
Un mois est `ETABLI` si ses deux obligations existent : `COTISATIONS_SOCIALES` et `RETENUE_IRPP`. Elles naissent quand la base de
rémunération du mois est écrite (saisie, import, clôture de la paie).

| `motifs[].code` | État | Sens |
|---|---|---|
| `PERIODE_SANS_OBLIGATION_SOCIALE` | `NON_ETABLI` | aucune des deux. **Un employeur sans base écrite et une entreprise sans salarié se ressemblent : le fiscal ne peut pas trancher** |
| `OBLIGATION_SOCIALE_MANQUANTE` | `A_CONFIRMER` | l'une manque (`taxe`) |
| `ECHEANCE_DANS_LE_MOIS` | `A_CONFIRMER` | la date tombe dans le mois de paie lui-même (`taxe`) : la règle du mois suivant ne vaut pas ici |

### Exemples
**Vide mais établi** : `"lignes": [], "sansDate": {"nombre":0,"lignes":[]}, "etabli": {"fiscal":{"etat":"ETABLI",…},"social":{"etat":"ETABLI",…}}`

**Non établi** (nouveau dossier, rien de calculé ; novembre 2026) :
```json
{ "complet": true, "lignes": [], "sansDate": { "nombre": 0, "lignes": [] }, "ecartees": 0,
  "etabli": {
    "fiscal": { "etat": "NON_ETABLI", "annees": [
      { "annee": 2025, "etat": "NON_ETABLI", "deriveeLe": null, "motifs": [ { "code": "EXERCICE_ABSENT" } ] },
      { "annee": 2026, "etat": "NON_ETABLI", "deriveeLe": null, "motifs": [ { "code": "EXERCICE_NON_DERIVE" } ] } ] },
    "social": { "etat": "NON_ETABLI", "periodes": [
      { "periode": "2026-10", "etat": "NON_ETABLI", "motifs": [ { "code": "PERIODE_SANS_OBLIGATION_SOCIALE" } ] } ] } } }
```

**Date à confirmer** :
```json
{ "sansDate": { "nombre": 1, "lignes": [
  { "obligationId": "…", "redevableId": "entreprise", "implantationId": "principale", "pays": "TG", "taxe": "DSF",
    "libelle": "Déclaration statistique et fiscale", "periode": "2026", "echeance": null, "statut": "A_PREPARER", "deposee": false, "payee": false } ] } }
```

### Les refus
| Statut | Code | Quand |
|---|---|---|
| 400 | `PLAGE_INVALIDE` | date qui n'existe pas, fin avant le début, plus de 62 jours |
| 400 | sans code | paramètre absent, mal formé ou inconnu ; identifiant mal formé |
| 401, 403 | ceux de `GET /obligations/calendrier` | jeton, rôle, accès fiscal |
| **404** | **`DOSSIER_INTROUVABLE`** | dossier inconnu, d'une autre organisation, **hors de la portée du membre**, archivé, ou **pas encore arrivé dans fiscal-service** : la même réponse dans tous les cas |

`{ "statusCode": 404, "error": "Not Found", "message": "Dossier introuvable.", "code": "DOSSIER_INTROUVABLE" }`

**B : un 404 n'est jamais « aucune échéance ».** Écrire que les échéances n'ont pas pu être lues.

### Lecture en base
Index neuf `echeances_du_dossier` `{ orgId, dossierId, echeance, _id }`, créé au démarrage, sans rien retirer. Il sert les lignes datées et les
sans date. Collection neuve `constats_derivation` : une ligne par dossier et par année, écrite dans la transaction de la dérivation. Aucune reprise de données.
