# STORY-1425 : retirer un reclassement de compte déjà validé

Status: in-progress (groupe A) — fiche écrite le 2026-12-26 avant le code. **Serveur livré le 2027-01-01** : bilan #262 (`e771339`) et #263 (`bc0632d`). Reste l'écran FE-030.

**Nature :** route manquante, rendue nécessaire par STORY-1413. **Complexité :** moyenne.
**Dépôt :** `prospera-bilan-service` ; une ligne à l’écran avec FE-078.
**Ancrage :** STORY-058 (reclassements), STORY-451 (journal), STORY-1413 (contrôle nº 5).
**Accords :** règles données par C, responsable de bilan (26/12) ; en désaccord sur un fait du serveur, C fait foi. C relit avant tout
dépôt de lot et joue l’essai MongoDB.
**Quand :** ⛔ **dans la même livraison que STORY-1413.** `prospera-bilan-service` #261 ne se fusionne pas avant celle-ci.

---

## Pourquoi

Un cabinet peut reclasser un compte vers un autre poste du bilan. Une fois validé, ce reclassement ne se retire plus : les routes savent
proposer, valider, rejeter une proposition et lister, rien d’autre. En valider un second sur le même compte rend `409 SURCHARGE_EXISTE`.

STORY-1413 compare le chiffre d’affaires de la liasse à celui de la liquidation de l’impôt, qui ignore les reclassements. Sortir un
compte 70 du chiffre d’affaires, ou en faire entrer un autre, bloque donc le figement. Sans retrait possible, la liasse ne pourrait plus
jamais être figée.

## La règle

**Un reclassement validé se retire, il ne s’efface pas : on sait toujours qu’il a servi, qui l’a retiré et pourquoi.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Une route retire un reclassement `VALIDATED` du dossier. Motif obligatoire. Un reclassement d’un autre dossier ou d’un autre cabinet rend `404` |
| AC-2 | Droit : `TENANT_ADMIN`, comme pour valider. Aucune séparation de plus : un cabinet peut n’avoir qu’un administrateur |
| AC-3 | Nouveau statut (`RETIRED`), jamais `REJECTED`. `validePar`, `valideAt`, `ancienPoste` et `motif` restent ; s’ajoutent l’auteur, la date et le motif du retrait |
| AC-4 | L’écriture porte le statut `VALIDATED` dans son filtre. Deux retraits simultanés : un seul passe. Autre statut : `409 STATUT_INVALIDE` |
| AC-5 | Après le retrait, un nouveau reclassement du même compte et de la même portée peut être validé |
| AC-6 | Journal : un type d’audit propre, auteur résolu **avant** l’écriture. Le motif du retrait y figure ; celui de la proposition, non (règle de STORY-451) |
| AC-7 | Le retrait vaut pour tous les exercices du dossier, et la description de la route le dit. Les versions figées ne changent pas |
| AC-8 | Brouillons : s’ils sont recalculés à la lecture, rien à annoncer ; sinon, le figement refuse un contenu calculé avant le retrait |
| AC-9 | Portée `RACINE` : la réponse et le message disent que tous les comptes de la racine sont touchés |
| AC-10 | Le message du contrôle nº 5 (STORY-1413) porte alors le geste : « Un administrateur du cabinet peut retirer ce reclassement. » |
| AC-11 | La liste des reclassements connaît le nouveau statut |

## Preuves attendues

- Sur vrai MongoDB : AC-4 (deux retraits ensemble) et AC-5 (l’index unique partiel ne porte que sur `VALIDATED`).
- Le parcours complet : reclasser un compte du chiffre d’affaires, figement refusé, retrait, figement accepté. Dans les deux sens : un
  compte sorti du chiffre d’affaires, un compte étranger qui y entre.
- Une cassure volontaire par critère.
