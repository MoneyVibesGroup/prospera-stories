# STORY-1477 : aux cahiers, solder ce qui vient de l'année d'avant

Status: draft — réservée par A le 2026-12-31, **rédigée par C** le même jour. Rien n'est codé. À relire par B avant le code.

**Dépôts :** `balance-service` (C), puis `prospera-frontend-expert-comptable` (A).
**Origine :** constat de B en répondant à STORY-1469 (docs #2253, D-1469-3, point 4).
**Après :** STORY-1469 (balance #243).

---

## L'état réel (lu dans le code le 31/12/2026, rien d'exécuté)

- La balance d'un exercice tenu aux cahiers = les soldes repris à l'ouverture + les recettes et les dépenses de l'année.
- Une dépense ne s'impute que sur la classe 6 (`COMPTE_HORS_CLASSE_6`), une recette que sur la classe 7 (`COMPTE_HORS_CLASSE_7`).
- **Aucun geste ne touche donc un solde repris à l'ouverture.** Il reste tel quel jusqu'à la clôture suivante.

**Le défaut est plus large que le constat d'origine.** Il ne concerne pas seulement les factures non parvenues (408) :

| Repris à l'ouverture | Ce qui se passe l'année suivante | Ce que le cahier en fait aujourd'hui |
|---|---|---|
| Fournisseur 401 : achat de décembre à crédit, 100 000 F | payé en janvier | saisi en dépense, la charge compte **deux fois** et la dette reste ouverte ; pas saisi, la caisse est fausse |
| Client 411 : vente de décembre à crédit | encaissée en janvier | saisie en recette, le produit compte **deux fois** (impôt compris) et la créance reste ouverte |
| Salaires, cotisations, impôts dus (42, 43, 44) | payés en janvier | même défaut |
| 408 : facture non parvenue passée en charge | facture reçue et payée | même défaut (constat de B) |
| 476 : loyer payé d'avance | la charge est celle de la nouvelle année | la charge **manque**, le 476 reste ouvert |
| 418, 477 | en miroir | en miroir |

Le premier cas n'a rien de rare : c'est toute vente ou tout achat à crédit de fin d'année, sans passer par la comptabilité.

## Ce qui doit être vrai à la fin

Deux gestes, parce que ce sont deux choses différentes : **régler** ce qui est dû, et **reprendre** une régularisation.

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | **Régler.** Sur un exercice aux cahiers qui a repris ses soldes, le cabinet enregistre le paiement d'une dette ou l'encaissement d'une créance reprise : date, compte, montant, moyen de paiement (obligatoire), pièce, libellé. Le résultat ne bouge pas |
| AC-2 | Le sens se lit sur le solde repris, jamais demandé : solde créditeur, un paiement ; solde débiteur, un encaissement |
| AC-3 | Comptes admis : ceux de la classe 4 qui portent un solde dans la reprise, sauf les comptes de régularisation (408, 418, 476, 477), qui passent par AC-5. Autre compte : 400 `COMPTE_SANS_SOLDE_REPRIS`, qui le nomme |
| AC-4 | Un règlement peut être partiel. Leur total ne dépasse jamais le solde repris : 409 `REGLEMENT_SUPERIEUR_AU_SOLDE_REPRIS`, avec le reste. Deux saisies au même moment ne passent pas la limite |
| AC-5 | **Reprendre une régularisation.** Le cabinet voit la liste des 408, 418, 476 et 477 repris, avec leur reste. Un geste passe le montant au compte de charge ou de produit de l'année : 408 et 477 en moins sur les charges et en plus sur les produits, 476 et 418 à l'inverse. La facture se saisit ensuite comme une dépense normale : le résultat ne la compte qu'une fois |
| AC-6 | Quand la reprise vient de la comptabilité, le compte de charge ou de produit d'origine est proposé (`contrepassationsNonPassees`, 1469). Sinon le cabinet le choisit ; rien n'est deviné |
| AC-7 | Les deux gestes entrent dans la balance, avec leur niveau de preuve, et dans la partie double publiée comme une ligne de cahier. Un règlement se rapproche d'un relevé comme une recette ou une dépense |
| AC-8 | Reprise refaite (STORY-1439, AC-14) : un règlement qui dépasse le nouveau solde n'est jamais effacé en silence. L'aperçu de la nouvelle reprise le nomme |
| AC-9 | Un exercice qui porte un de ces gestes n'a plus des cahiers vides : le passage au journal (1470) le refuse comme il refuse une ligne saisie |
| AC-10 | Exercice clos, cahiers gelés, droit `balance:cahier:saisir`, portée du dossier : mêmes règles que les cahiers. Les gestes sont au plan d'effacement et d'export |
| AC-11 | L'aperçu et la balance préviennent tant qu'un 408, 418, 476 ou 477 repris n'est pas soldé, montant à l'appui. Un 401 ou un 411 encore ouvert n'est pas une faute : il se montre, sans avertir |
| AC-12 | Écran (A) : une liste « Ce qui vient de l'année d'avant », avec le reste de chaque compte et les deux gestes. À la saisie d'une dépense dont le fournisseur et le montant ressemblent à un solde repris, une question, jamais un blocage |

## Exemples

1. 401 repris : 100 000 F. En janvier, payé 60 000 F en espèces. Balance : 401 à 40 000 F, caisse moins 60 000 F, charges inchangées.
2. 408 repris : 100 000 F, électricité. Le cabinet le reprend au 605 (charge moins 100 000 F). La facture arrive à 118 000 F, dont 18 000 F de TVA
   récupérable : saisie en dépense, charge plus 100 000 F. Résultat de l'année : zéro. 408 : zéro.
3. 476 repris : 300 000 F de loyer. Repris au 622 : charge plus 300 000 F, 476 à zéro. Rien ne sort de la caisse.

## Propositions de C, à trancher par B

- **D-1477-1 :** le périmètre couvre les dettes et les créances ordinaires (401, 411, 42 à 44), pas seulement les régularisations. Sans elles, la
  cause resterait et le cas le plus courant avec.
- **D-1477-2 :** un nouveau cahier (« règlements »), et non une dépense de classe 4. Les dépenses alimentent le résultat fiscal, les
  réintégrations et la TVA ; chacun de ces calculs devrait apprendre à les écarter, et un oubli fausserait l'impôt.
- **D-1477-3 :** la reprise d'une régularisation suit la règle de la comptabilité : elle inverse la charge entière, et la facture se saisit
  pour son montant réel. Un écart entre l'estimé et le facturé tombe donc dans l'année, sans calcul.
- **D-1477-4 :** elle se date du premier jour de l'exercice, en une fois et pour tout le reste du compte. Une reprise partielle attendrait un besoin réel.
- **D-1477-5 :** la TVA d'un achat de décembre payé en janvier ne bouge pas au règlement : elle a compté à la saisie de décembre. À confirmer
  pour les prestations de services, dont la TVA peut suivre l'encaissement.

## Hors de cette story

- Les autres mouvements sans effet sur le résultat (emprunt reçu ou remboursé, apport, virement de la caisse à la banque, achat d'un bien
  immobilisé payé) : à vérifier un par un avant d'ouvrir une story. Rien n'est affirmé ici.
- Le détail par client ou fournisseur : la reprise ne porte que des soldes par compte.

## Essais

- Chaque ligne du tableau « état réel », de la reprise à la balance : résultat et trésorerie au franc près.
- Deux règlements au même moment sur un vrai MongoDB : la limite tient.
- Une reprise refaite avec un solde plus petit que les règlements déjà saisis.
- Résultat fiscal et TVA identiques avec et sans règlement.
- Passage au journal refusé après un seul règlement.
