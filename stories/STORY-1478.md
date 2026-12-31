# STORY-1478 : aux cahiers, enregistrer un mouvement d'argent qui n'est ni une charge ni un produit

Status: draft — réservée par A le 2026-12-31, **rédigée par C** le même jour. Rien n'est codé. À relire par B avant le code. **V1**, juste après
STORY-1477.

**Dépôts :** `balance-service` (C), puis `prospera-frontend-expert-comptable` (A).
**Origine :** relecture de STORY-1477 par B (point 6), vérifiée dans le code par C.

---

## L'état réel (lu dans le code le 31/12/2026, rien d'exécuté)

La balance d'un exercice aux cahiers additionne les soldes repris à l'ouverture, les recettes (classe 7) et les dépenses (classe 6), avec leur TVA. **Rien
d'autre n'y entre.** Or l'argent d'une entreprise bouge aussi pour d'autres raisons :

| Mouvement | Fréquence | Aujourd'hui |
|---|---|---|
| Payer la TVA du mois passé | chaque mois, tout client soumis à la TVA | impossible : la dette de TVA grossit, la caisse ne baisse pas |
| Payer un acompte d'impôt sur le résultat | plusieurs fois par an | le module fiscal connaît l'acompte, la balance non |
| Virement de la caisse à la banque, ou d'une banque à l'autre | courant | impossible |
| Client ou fournisseur de l'année, réglé plus tard | courant | on change la ligne d'origine : juste à la clôture, mais la caisse bouge au mauvais mois |
| Emprunt reçu, remboursement | selon le client | impossible ; seuls les intérêts se saisissent |
| Apport ou retrait du dirigeant | courant en petite entreprise | impossible |
| Achat d'un bien immobilisé | selon le client | le registre des immobilisations l'enregistre, la balance non |
| Avance ou prêt au personnel, dépôt de garantie versé | parfois | impossible |

Le rapprochement voit ces mouvements sur le relevé. Il ne propose que de les « justifier », sans rien écrire (STORY-090) : la caisse et la banque
de la balance ne peuvent donc pas tomber juste.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Le cahier des règlements de STORY-1477 accueille ces mouvements. Un seul cahier, une seule fonction pour la limite : elle passe du « solde repris » au « solde du compte à cette date » |
| AC-2 | Le cabinet choisit **ce qui s'est passé** (« payer la TVA », « virement interne »…), pas deux comptes. Chaque nature donne son compte et son sens ; la liste est une donnée par référentiel |
| AC-3 | Aucune nature ne touche la classe 6 ou 7 : le résultat ne bouge jamais |
| AC-4 | **TVA et impôts.** Le paiement s'impute sur la dette de l'année ou reprise. Une amende ou une pénalité payée en même temps reste une dépense, avec sa réintégration |
| AC-5 | **Acompte d'impôt : une seule saisie.** Celui déjà enregistré au module fiscal est proposé, et inversement ; jamais compté deux fois |
| AC-6 | **Virement interne** : une ligne, deux comptes de trésorerie différents. Il se rapproche des deux relevés, même si les dates diffèrent de quelques jours |
| AC-7 | **Emprunt, apport, retrait** : compte du plan du dossier. Une échéance se partage entre capital (ici) et intérêts (dépense) |
| AC-8 | **Bien immobilisé** : l'achat part du registre des immobilisations et entre dans la balance une seule fois ; sa cession aussi. L'écran ne demande pas deux saisies |
| AC-9 | Client ou fournisseur de l'année : un règlement partiel ou tardif garde la date de la vente et sa propre date |
| AC-10 | Un écart du relevé qualifié « virement interne » ou « apport » propose de créer le mouvement. Rien ne se crée sans un geste |
| AC-11 | Droits, gel, exercice clos, passage au journal, effacement, export et aperçu : comme STORY-1477 |
| AC-12 | Aucune trésorerie négative cachée : l'aperçu dit le jour où une caisse passe sous zéro, sans bloquer |

## Propositions de C, à trancher par B

- **D-1478-1 :** livrer en deux fois. D'abord TVA, impôts, virements internes, clients et fournisseurs de l'année (AC-4, 5, 6, 9) ; ensuite emprunt,
  apport et immobilisations (AC-7, 8). La première partie touche chaque client, chaque mois.
- **D-1478-2 :** la TVA mensuelle. Aujourd'hui, 443 et 445 ne sont soldés vers 4441 qu'à la clôture. Payer en cours d'année suppose donc un 4441 débiteur,
  corrigé à la clôture. À vérifier avec le calcul des provisions, qui ne doit pas compter la TVA payée une seconde fois.
- **D-1478-3 :** l'achat d'un bien garde sa source au registre ; la balance le lit, le cabinet ne le ressaisit pas.
- **D-1478-4 :** un compte libre de classe 1 à 5 reste possible pour un cas rare, au même droit, avec un libellé obligatoire.

## À vérifier avant le code

- Ce que `provisions/appliquer` écrit quand 4441 et 441 portent déjà un paiement.
- Ce que `balance-service` fait d'une acquisition du registre quand l'exercice est tenu aux cahiers.
- L'ordre des balances dérivées (inventaire, dotations, provisions) avec un règlement ajouté après coup.

## Essais

- Une année complète d'un petit client : ventes, achats, TVA payée chaque mois, deux acomptes, un virement par semaine, un emprunt, un véhicule. La caisse et la
  banque de la balance sont égales aux relevés.
- Même année avec et sans ces mouvements : même résultat comptable, même résultat fiscal, même déclaration de TVA.
- Deux paiements de la même dette au même moment sur un vrai MongoDB : la limite tient.
- Acompte saisi au module fiscal puis ici : compté une fois.
