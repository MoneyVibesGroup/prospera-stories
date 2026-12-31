# STORY-1470 : Corriger une tenue choisie par erreur, tant que rien n'est saisi

Status: code (poste 2, 2026-12-31) — PR comptabilité #99 et balance #242, à intégrer par le poste 1 — demandée par A et B le 30/12/2026, protocole écrit **avant le code**, à relire par B. **Entre dans la V1.**

**Dépôts :** comptabilité, balance-service, écran de la tenue (A). **Proposé :** C écrit, B relit.

## Le problème, lu dans comptabilité f56c907
La tenue d'un exercice (au journal ou aux cahiers) se choisit une seule fois : `TENUE_EXCLUSIVE`, et aucune route ne la change. Une erreur le premier jour ne se répare donc pas au cabinet, même si rien n'est encore saisi.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Tant qu'il n'y a aucune écriture, la tenue peut être changée, avec un motif. **Vers le journal**, il faut aussi qu'aucun cahier ne soit saisi (précisé par B le 31/12, D-1470-1) |
| AC-2 | La trace garde qui, quand, l'ancienne tenue, la nouvelle et le motif |
| AC-3 | Dès que quelque chose est saisi : refus clair, qui dit quoi. Rien n'est effacé pour permettre le changement |
| AC-4 | balance-service dit « rien de saisi » et tient ce refus pendant le changement : une saisie faite au même moment ne peut pas se retrouver du mauvais côté. S'il ne répond pas, rien ne change |
| AC-5 | L'écran dit que le choix devient définitif à la première saisie |

## Liens
STORY-1439, 1468, et la story « clore l'exercice même si le suivant change de système ou est tenu aux cahiers ».

## Comment (poste 2, 2026-12-31, partie serveur)

Branches posées sur `STORY-1439-pas2-comptabilite` et `STORY-1439-socle-a-refaire`.

**Lu dans le code.** `balance-service` ignore la tenue : il laisse saisir un cahier sur un exercice tenu au journal. Une saisie restée ouverte à
l'écran tomberait donc du mauvais côté juste après le changement. Dans la comptabilité, toute écriture prend son numéro et consigne la
piste dans sa transaction. La correction aussi : MongoDB fait recommencer la seconde des deux, c'est là que la course se tranche.

### Les routes

| Service | Route | Réponse |
|---|---|---|
| comptabilité | `POST /dossiers/{d}/exercices/{e}/tenue/correction` `{ tenue, motif }`, droit `comptabilite:exercice:ouvrir` | 200, la tenue, avec `correction` `{ ancienne, motif, par, le }`. La même tenue redemandée : 200, rien d'écrit. 409 `EXERCICE_DEJA_SAISI` (`details.ecritures`), `CAHIERS_DEJA_SAISIS` (`details.recettes`, `depenses`, `premiereDate`), `CHANGEMENT_DE_TENUE_EN_COURS`, `EXERCICE_CLOS` ; 503 `BALANCE_SERVICE_INDISPONIBLE` : rien n'a changé |
| balance | `PUT /dossiers/{d}/exercices/{e}/cahiers/gel` | 200 `{ gelId, dureeSecondes }` : aucune ligne de cahier, et plus aucune n'entre. 409 `CAHIERS_DEJA_SAISIS`, `CHANGEMENT_DE_TENUE_EN_COURS` ; 404 `EXERCICE_INTROUVABLE` |
| balance | `POST …/cahiers/gel/issue` `{ gelId, tenue }` | `JOURNAL` : les cahiers de l'exercice restent fermés. `CAHIERS` : ils rouvrent. 409 `GEL_PERIME` |
| balance | saisie d'un cahier (une ligne, un lot, des pièces lues) | refus neufs 409 `CHANGEMENT_DE_TENUE_EN_COURS`, `EXERCICE_TENU_AU_JOURNAL` |

### Le déroulé

1. La comptabilité vérifie qu'elle n'a aucune écriture, puis demande le gel. Pas de réponse : 503, rien ne change.
2. Une seule transaction : aucune écriture (relu), la tenue, le plan de journaux si c'est le journal (D-1470-6), la piste `TENUE_CORRIGEE` avec l'ancienne
   tenue, la nouvelle et le motif.
3. Elle dit l'issue à `balance-service`. Si cet appel se perd, le gel tombe seul au bout de cinq minutes et les cahiers se comportent comme
   aujourd'hui ; redemander la même tenue referme les cahiers.

### Décisions

- **D-1470-1 :** les deux côtés doivent être vides, dans les deux sens (AC-1 à la lettre). Un exercice au journal par erreur, où des cahiers ont
  déjà été saisis, est donc refusé vers les cahiers. **Question à B :** faut-il l'accepter ? Rien ne serait du mauvais côté. **Tranché par B :** oui, voir plus bas.
- **D-1470-2 :** une écriture abandonnée ne compte pas. Les numéros provisoires déjà pris ne sont pas redonnés.
- **D-1470-3 :** les ventes, paies et encaissements ignorés parce que l'exercice était aux cahiers se retrouvent : la reprise des flux les
  reprend une fois l'exercice au journal.
- **D-1470-4 :** l'exercice suivant déjà ouvert garde sa tenue ; seules ses mentions « précédent » et « bascule » suivent la correction.
- **D-1470-5 :** les cahiers d'un exercice choisi d'emblée au journal restent ouverts, comme aujourd'hui. Les fermer est une autre story.
- **D-1470-6 :** aucun plan de journaux n'est supprimé (D-975-6). Un exercice repassé aux cahiers garde le sien, et sa tenue le ferme. De
  retour au journal, il ressert ; il n'est récrit que si le référentiel a changé entre-temps, dans la transaction qui a vérifié qu'aucune
  écriture n'existe.

**AC-5 et l'écran** restent à A.

## Livraison (poste 2, 2026-12-31)

| Dépôt | PR | Base réelle |
|---|---|---|
| `prospera-balance-service` | #242 | `STORY-1439-socle-a-refaire` (#239) |
| `prospera-comptabilite-service` | #99 | `STORY-1439-pas2-comptabilite` (#98) |

**Prouvé ici.** Suites unitaires : comptabilité 2 989 vertes ; balance 6 961 vertes et un rouge déjà connu (`referentiel-assets-coherence`,
rouge aussi sans ce changement). Sur un vrai MongoDB : la correction (11 essais, dont 25 courses avec une écriture), la reprise des flux
(2), le gel des cahiers (10, dont 25 courses avec une saisie). 22 mutations sur 22 tuées.

**À relire en priorité.** La tenue et le plan de journaux sont en ajout seul : la correction est le seul endroit qui les récrit, par le pilote
natif. Toute saisie de cahier passe désormais par une transaction sur un document par dossier.

**Reste au poste 1.** Intégrer après 1439, balance avant comptabilité ; `test:socle` et e2e ; démarrage sous Docker ; un appel réel entre les
deux services (`BALANCE_SERVICE_URL` posée) ; l'écran (A).

**D-1470-1 adaptée le 31/12**, dans les mêmes PR : `PUT …/cahiers/gel` reçoit `{ tenue }` et ne refuse `CAHIERS_DEJA_SAISIS` que vers le journal. Prouvé sur un
vrai MongoDB : 11 essais du gel, 12 de la correction.

## Réponse de B (2026-12-31)

### D-1470-1 : oui, il repasse aux cahiers même si des cahiers sont saisis

C'est le cas le plus probable de l'erreur : les cahiers d'un exercice au journal restent ouverts (D-1470-5), donc le cabinet y saisit avant de voir que
la tenue est fausse. Refuser l'obligerait à effacer des lignes justes pour pouvoir corriger.

| Vers | Écritures en comptabilité | Cahiers |
|---|---|---|
| **les cahiers** | aucune, sinon `EXERCICE_DEJA_SAISI` | vides ou non : acceptés, aucune ligne touchée |
| **le journal** | aucune, sinon `EXERCICE_DEJA_SAISI` | aucun, sinon `CAHIERS_DEJA_SAISIS` |

À changer dans le code : `PUT …/cahiers/gel` reçoit la tenue visée et ne refuse `CAHIERS_DEJA_SAISIS` que vers le journal. Le reste du déroulé ne bouge pas,
l'issue `CAHIERS` comprise : elle rouvre des cahiers qu'une première correction avait fermés.

Essais attendus : des cahiers saisis, correction vers les cahiers acceptée et lignes identiques avant et après ; la même vers le journal refusée ; une écriture
au même instant que la correction vers les cahiers, jamais les deux.

### Lien avec STORY-1469

La correction **vers le journal** crée au brouillard les contrepassations que l'exercice d'avant n'avait pas pu passer (réponse à D-1469-3, point 3). À coder dans
1469, qui est posée sur celle-ci.
