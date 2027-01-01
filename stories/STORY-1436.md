# STORY-1436 : deux exercices de la même année ne se confondent plus

Status: in-progress — fiche écrite le 2026-12-26 par C. **Bilan livré le 2027-01-01** : #265 (`a5496c3`) et #268 (`5642901`, AC-5). Restent dossier, balance et l'AC-4.

**Nature :** défaut trouvé par A (index de la liasse), cause remontée par C au nom de l'exercice. **Complexité :** moyenne.
**Dépôts :** `dossier-service` (#87), `bilan-service`, `balance-service`, `prospera-frontend-expert-comptable`.

---

## L'état réel (lu dans le code le 26/12/2026, rien joué sur une vraie base)

- Après un changement de date de clôture, un dossier peut avoir deux exercices dans la même année (janvier-juin, juillet-décembre). `dossier-service` les accepte.
- Leur nom est tiré de leurs dates et valait « 2025 » pour les deux. Ce nom est une clé :
  - bilan : une seule liasse par nom (`409 EXERCICE_A_DEJA_UN_JEU`), garde d'exercice clos, comparaison, consultation, budget EBNL ;
  - dossier : état des balances et des liasses du portefeuille.
- `balance-service` range par ANNÉE de clôture, sans regarder les dates : limite d'imputation des déficits, déficits reportables, contrôle interne, feuilles de justification, programme de travail, revue analytique. Deux exercices de 2025 y partagent la même ligne.
- `bilan-service`, financement : les exercices demandés par un prêteur se cherchent par une année à quatre chiffres. Un exercice à cheval (« 2024-2025 »), cas courant, n'est jamais trouvé : la pièce reste « à importer ».

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | État |
|:--:|---|---|
| AC-1 | Deux exercices qui se suivent n'ont jamais le même nom. Un exercice qui finit avant le 31 décembre nomme son dernier jour (« 2025 au 30-06 ») ; les autres noms ne changent pas | écrit, dossier #87 |
| AC-2 | Chacun des deux exercices a sa liasse, son budget EBNL et sa garde d'exercice clos | par AC-1 ; la liasse est prouvée sur MongoDB (bilan #265, 2/2) ; le budget et la garde restent à y prouver |
| AC-3 | La comparaison et la consultation du bilan suivent les dates, pas les noms | écrit, bilan |
| AC-4 | Dans la balance, les six lignes rangées par année se rangent par exercice du dossier ; la limite d'imputation du premier exercice ne s'applique pas au second. Les écrans qui rangent par année suivent ce contrat : pertes, déficits et impôt de l'atelier (`fiscal-pertes.tsx`, `fiscal-deficits.tsx`, `fiscal-impot.tsx`), clôture du mois (`blocs.tsx`), régime dérogatoire du dossier. L'année y sert aussi au report des pertes | serveur à écrire par C, après balance #233 et #234 ; écrans par A, après le contrat |
| AC-5 | Le financement trouve un exercice à cheval ou court par ses dates, et ne compare pas 6 mois à 12 comme deux années pleines. Le plan mensuel paie les acomptes d'impôt au bon mois, et une année sans clôture couverte par un exercice long n'est pas réclamée à la banque | écrit, bilan, pas encore passé au lot |
| AC-6 | L'écran des états EBNL trie sur les dates (`src/features/bilan/lib/ebnl.ts`) | pris par A, branche `fe-seconde-liasse` |

## Choix faits par C

- Le nom change dans le dossier, à la source, plutôt que l'index du bilan : l'index seul aurait permis la seconde liasse, mais la comparaison et la garde d'exercice clos auraient lu l'une pour l'autre.
- Le nom reste une fonction des seules dates : le portefeuille le recalcule depuis les événements.
- Aucune migration : aucun client n'a utilisé les services.

## À trancher

- Deux exercices qui se CHEVAUCHENT sont acceptés aujourd'hui, et peuvent encore porter le même nom. Les refuser seul enfermerait le cabinet, car les dates d'un exercice ne se corrigent pas : traité par STORY-1437.
- Balance (AC-4) : les déficits s'imputent par année d'origine dans le formulaire ; vérifier ce que la règle fiscale demande pour deux exercices d'une même année avant d'écrire.

## Ordre

Bilan et dossier peuvent fusionner dans n'importe quel ordre ; les deux avant le premier client. AC-4 après la fusion de la chaîne de balance (#233, #234).
