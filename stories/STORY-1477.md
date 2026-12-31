# STORY-1477 : aux cahiers, solder ce qui vient de l'année d'avant

Status: code — réservée par A le 2026-12-31, rédigée par C, relue par B le même jour. Codée : `balance-service` #245 (brouillon, sur #244) ; preuves en cours. Écran : A.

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
2. *(cas sans TVA dans la reprise ; avec TVA, voir « Relecture de B », point 1)* 408 repris : 100 000 F, électricité. Le cabinet le reprend au 605 (charge moins 100 000 F). La facture arrive à 118 000 F, dont 18 000 F de TVA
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

## Relecture de B (2026-12-31)

Lu dans le code de `balance-service`, dans STORY-1149 et STORY-1469 (`MNV-1469` des deux dépôts) et dans le CGI du Togo
(`referentiels/corpus-complet-cgi-lpf-togo.json`). Rien n'a été exécuté.

### Les cinq points

| Point | Réponse |
|---|---|
| D-1477-1 | **Oui**, 401, 411 et 42 à 44 dans cette story. Voir le point 3 pour 409, 419, 428, 438 et 448 |
| D-1477-2 | **Oui**, un cahier à part. Il protège aussi les réintégrations, qui se calculent sur les lignes de dépense |
| D-1477-3 | **Oui**, mais on inverse **toute l'écriture**, TVA comprise (point 1), avec sa réintégration (point 2) |
| D-1477-4 | **Oui** pour le premier jour. **Par régularisation** quand la comptabilité en donne la liste, par compte sinon (point 4) |
| D-1477-5 | **Oui**, le règlement ne bouge jamais la TVA, services compris. L'erreur des services est ailleurs (point 5) |

### 1. Une facture non parvenue porte aussi de la TVA (AC-5, AC-6 à corriger)

La comptabilité écrit, pour 100 000 F hors taxes : charge 100 000 et **4455** 18 000 au débit, **4081** 118 000 au crédit. En face, une facture à établir
porte **4435**. AC-5 passe tout le 408 en moins sur la charge : la charge baisserait de 118 000 F au lieu de 100 000, et le 4455 resterait ouvert.

- La reprise solde ensemble le compte de tiers (408, 418), sa TVA (4455, 4435) et la charge ou le produit. Elle est équilibrée au franc, sinon refusée.
- `contrepassationsNonPassees` (1469, comptabilité #100) ne donne qu'un montant et des comptes. Il lui faut les **lignes** (compte, débit, crédit).
  À demander dans #100 avant son intégration, c'est le bon moment.
- Sans la comptabilité, l'écran propose le solde repris du 4455 ou du 4435 ; le cabinet confirme la part de TVA.
- 4455 et 4435 rejoignent les comptes réservés d'AC-3 et l'avertissement d'AC-11.
- La reprise n'entre pas dans la déclaration de TVA : la facture, saisie ensuite, y entre seule.

### 2. Une charge non déductible serait réintégrée deux fois

Les réintégrations se lisent sur les lignes de dépense. Une charge non déductible estimée en N y est réintégrée ; la facture saisie en N+1 le serait encore,
alors que la charge de N+1 est nulle. La reprise porte donc le même code de réintégration, **en moins**. Essai : le résultat **fiscal** de N+1 est le même
avec et sans régularisation, pour une charge déductible et pour une charge qui ne l'est pas.

### 3. Les autres comptes de la classe 4

- **428, 438, 448** (charges à payer du personnel, des organismes sociaux, de l'État) : les deux gestes sont permis, au choix du cabinet. Le total des deux
  ne dépasse pas le solde repris.
- **409 et 419** (avances versées ou reçues) : le solde dit « encaissement » pour une avance versée, alors que l'argent ne revient pas, la facture la
  consomme. Le geste s'appelle « imputer l'avance » : la facture se saisit pour son montant entier, l'avance s'impute à la même date et par le même moyen.
  La trésorerie nette est juste. Vérifier qu'un seul mouvement de relevé peut se rapprocher des deux lignes.
- **444 et 4449 débiteurs** (crédit d'impôt ou de TVA) : un crédit reporté n'est pas encaissé. Il reste ouvert, sans avertissement.
- La liste des comptes réservés, permis et exclus est **une donnée par référentiel**, pas une condition dans le code.

### 4. La reprise s'annule

Tant que l'exercice est ouvert. Si une facture n'arrive jamais, le cabinet annule la reprise de celle-là, et la dette reste au bilan. C'est la raison de la reprise
par régularisation : tout le compte d'un coup obligerait à tout défaire.

### 5. TVA des services : un défaut distinct, à sa source

Art. 191 et 199 du CGI : pour un bien, la TVA est due et déductible à la livraison ; pour une **prestation de services**, elle est due à **l'encaissement** et
déductible dans **le mois du paiement** (sauf autorisation de payer sur les débits). Or la déclaration des cahiers prend la date de la ligne, payée ou non.

- Un service de décembre non réglé est donc déclaré, ou déduit, **un mois trop tôt**. Le compter aussi au règlement le compterait deux fois : on n'y touche pas ici.
- **Story à part, à réserver par C** (déclarer la TVA des services au règlement). Pour la rendre possible, un règlement garde, quand on le connaît, le lien vers la
  ligne d'origine. À faire confirmer par un expert.

### 6. À vérifier avant de fermer la fiche : la TVA et l'impôt de l'année

Aucun geste ne semble non plus payer la TVA **de l'année en cours** : collectée chaque mois en 443, réglée le mois suivant, elle n'est ni une charge ni un solde
repris. C'est la même cause, et cela touche chaque mois tout client soumis à la TVA. Ne pas élargir cette story, mais :

- le modèle du règlement calcule sa limite dans **une seule fonction**, pour que la suite l'étende du « solde repris » au « solde du compte » ;
- si la vérification le confirme, **story à réserver par C, dans la V1**, juste après celle-ci.

### Essais à ajouter

- Facture non parvenue **avec TVA**, du 408 validé en comptabilité jusqu'à la balance de N+1 : 408, 4455 et résultat à zéro.
- Même chose en facture à établir (418, 4435), chiffre d'affaires compris.
- Deux reprises du même compte au même moment sur un vrai MongoDB : une seule passe. Un règlement et une reprise du même 428 : la limite tient.
- Reprise annulée puis refaite : même balance qu'au premier passage.

## Suites de C (2026-12-31)

- Les cinq réponses et les corrections de B sont prises telles quelles ; là où elles diffèrent du tableau d'AC, **elles l'emportent**.
- Point 1 : les lignes sont demandées au poste 2 dans #100 (`journal-poste-2.md`). `balance-service` lira la clôture au jeton du membre, par la
  route de la comptabilité qu'il connaît déjà ; aucun événement ne change.
- Point 6, **vérifié dans le code** : la balance des cahiers additionne les soldes repris, les recettes (classe 7) et les dépenses (classe 6), avec
  leur TVA. Rien d'autre n'y entre. Aucun geste ne paie donc la TVA ou l'acompte d'impôt de l'année, et aucun n'enregistre un emprunt, un apport,
  un virement de la caisse à la banque ou l'achat d'un bien immobilisé. Une story à part, dans la V1, juste après celle-ci.

## Livraison de C (2026-12-31)

Code : `balance-service` #245, sur #244 (STORY-1451). Essais en cours dans la suite unique de balance ; vrai MongoDB encore à jouer. Contrat pour l'écran :
journal de C, « ⚠ Contrats ».

Choix faits en écrivant, à relire :
- **Reprise par compte** : en plusieurs parts et vers plusieurs comptes de charge ou de produit, jusqu'au reste. Elle remplace D-1477-4 quand la comptabilité n'a pas donné la liste.
- **443 et 445** (TVA due ou à récupérer d'un mois de l'an dernier) se règlent comme une dette ou une créance. **49, 478 et 479** restent ouverts, sans geste.
- **4098 et 4198** (rabais à obtenir ou à accorder) se règlent.
- **Hors SYSCOHADA** (microfinance, assurances, entités à but non lucratif) : 422 `OUVERTURE_NON_SOURCEE`, faute d'une liste de comptes sourcée.
- Un geste se **supprime** et se ressaisit ; il ne se modifie pas.
- **Comptabilité indisponible** : la page le dit, et la reprise par compte reste possible.
- Une **avance imputée** reste dans les écarts du rapprochement, jusqu'à ce que le cabinet la rapproche avec sa facture.

Constat hors de la story : supprimer une ligne de cahier déjà rapprochée laisse un rapprochement orphelin. C'était déjà vrai des recettes et des dépenses.
