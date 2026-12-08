# STORY-1226 : Le budget d'heures de la mission et l'encaissé hors taxe des honoraires — ce que le temps et la rentabilité de D lisent

Status: done — **livrée le 2026-12-08** : prospera-cabinet-service **#4** (`35e5032` sur `dev`) ; voir « Livraison ». Fiche
écrite le 2026-12-07 par une sous-session du groupe C (unité U1 du relevé des demandes), **avant le code** ; contrat
annoncé dans « ⚠ Contrats » du journal de C (docs #1312).

**Service :** `prospera-cabinet-service` (dossiers `modules/missions` et `modules/honoraires`, à C ; D tient `temps`,
`rentabilite`, `prospects`, D-L8-2).
**Suite de :** STORY-1089 (la mission), STORY-1090 (les factures d'honoraires et leur encaissement).
**Demande :** A, journal de A, « → C (30/11, bloc FE-173 → FE-178 + AP-63) », point 4 ; FE-173 écart 1, FE-174 écart 4.
**Débloque :** STORY-1181 → 1183 de D (le temps et son budget, la facture au temps, la rentabilité).

## Pourquoi

FE-173 montre « 113 h 15 sur 140 h » sous la mission : le budget d'heures vient de la mission, et la mission de
FE-144 n'en a pas. FE-174 compare les honoraires encaissés au temps valorisé, hors taxe des deux côtés : le service
sait ce qui est encaissé TTC, pas sa part hors taxe. La ligne de facture `TEMPS` est déjà servie (1090, D-1090-16).

## Critères d'acceptation

1. **Étant donné** un brouillon de mission **quand** le cabinet le compose ou le modifie avec `budgetMinutes` (entier de
   0 à 600 000) **alors** la mission le garde et le rend en lecture ; sans le champ, `budgetMinutes` vaut `null`.
2. **Étant donné** une mission en brouillon, envoyée ou signée en vigueur **quand** l'associé fixe son budget
   (`PUT …/budget-heures`) **alors** le budget change, sans toucher à la lettre, et le geste entre à l'historique ; une
   mission terminée, résiliée ou remplacée par un avenant signé répond 409 `BUDGET_NON_MODIFIABLE` ; un collaborateur
   sans le droit d'envoyer reçoit 403.
3. **Étant donné** un avenant préparé **alors** il reprend le budget de la version signée.
4. **Étant donné** une facture émise **quand** on la lit (dossier, détail, liste du cabinet) **alors** elle dit
   `encaisseHT` : la part hors taxe des encaissements imputés, jamais au-delà du HT net des avoirs ; 0 pour un brouillon.
5. **Étant donné** des encaissements sur plusieurs mois **quand** un module du service lit l'encaissé HT par mission et
   par mois **alors** la somme des mois d'une facture égale son `encaisseHT`, et le TTC égale la somme des parts imputées.

## Contrat annoncé avant le code (2026-12-07) — ajouts seuls

- **Mission** : `budgetMinutes?: integer 0 … 600 000` dans le corps de `POST /api/v1/cabinet/dossiers/{dossierId}/missions`
  et de `PUT …/missions/{missionId}` (brouillon ; le PUT remplace tout : champ absent = budget retiré). Les lectures
  (`GET …/missions`, `GET …/missions/{missionId}`, et toute réponse qui rend une mission) disent
  `budgetMinutes: number | null`.
- **`PUT /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/budget-heures`** `{ minutes: integer 0 … 600 000 | null }`
  (`null` retire le budget ; corps vide : 400) → 200, la mission. Droit **`missions:mission:envoyer`** (l'associé fixe
  les budgets, FE-173 point 7). États : `BROUILLON`, `ENVOYEE`, `SIGNEE` non remplacée ; sinon 409
  `BUDGET_NON_MODIFIABLE`. Historique : geste `BUDGET_FIXE`. La lettre ne cite pas le budget.
- **Facture** : chaque vue de facture (`GET …/factures`, `GET …/factures/{factureId}`, `GET /api/v1/cabinet/factures`,
  et les réponses des gestes) dit **`encaisseHT`** (entier, FCFA) :
  `imputé = net − avoirApplique − resteDu` (la part des encaissements imputée sur la facture, excédent exclu) ;
  `encaisseHT = min(HT net, ⌊(imputé × HT + ⌊TTC/2⌋) / TTC⌋)`, `HT net = HT − HT des avoirs` ; TTC nul ou brouillon : 0.
  La règle de la maquette FE-174 : le paiement TTC ramené au HT de sa facture, sans dépasser le HT net.
- **Port interne pour D** (`HonorairesModule` exporte **`EncaissementsHtService`**) :
  `parMissionEtParMois(organisationId, { du?: 'AAAA-MM', au?: 'AAAA-MM', dossierIds?: string[] })` →
  `{ dossierId, missionId, chaineId, mois, encaisseHT, encaisseTTC }[]`, trié par mois, dossier, mission. Le mois est
  celui de `recuLe` de l'encaissement ; la part HT d'un encaissement est la différence des cumuls de la règle ci-dessus,
  encaissements d'une facture pris par `recuLe`, puis création. `missionId` est la version facturée, `chaineId` la
  mission à travers ses avenants. Aucune route : D garde son droit `rentabilite:consulter` et la portée de ses routes.
- **Manifeste `missions` inchangé (0.2.0)** : aucun droit, aucune route de lecture, aucun fait neuf ; pas de recopie.

## Décisions

- **D-1226-1** — Une story neuve, pas une suite de 1089 ou 1090 : la demande vient de FE-173 et FE-174 (validées le
  30/11), après la livraison de 1089 et 1090, et touche leurs deux dossiers ; 1089 et 1090 restent closes sur leurs
  critères. Numéro : marque haute STORY-1225 vue sur toutes les branches le 07/12.
- **D-1226-2** — Le budget se fixe à part du brouillon (`PUT …/budget-heures`), parce qu'il change après la signature
  (FE-173 : « l'associé peut augmenter le budget ») et qu'une mission signée ne se modifie pas ; droit
  `missions:mission:envoyer` (associé) pour ne pas ajouter de droit au manifeste. Le brouillon garde le champ (droit
  `preparer`) : il est relu par l'associé avant l'envoi.
- **D-1226-3** — `encaisseHT` se calcule à la lecture depuis les montants déjà gardés sur la facture : aucune migration,
  aucun champ neuf en base.
- **D-1226-4** — L'encaissé HT par mois est servi par C (port interne) plutôt que calculé dans `rentabilite` : une seule
  source par fait (FE-174), et la règle d'arrondi reste à côté des encaissements. Si D préfère le calculer lui-même, le
  port reste et n'oblige à rien.
- **D-1226-5** — Borne de 600 000 minutes (10 000 h) : une faute de frappe ne passe pas, un vrai budget annuel tient.
- **D-1226-6** — Le validateur du service convertit implicitement les nombres (`enableImplicitConversion`) : `"60"`
  vaut 60 au brouillon, comme `dureeMois` ; une chaîne non numérique est refusée (400). Sur `budget-heures`, le type
  `number | null` n'est pas converti.
- **D-1226-7** — Limite connue, voulue par la règle de FE-174 : un avoir émis après le paiement complet réduit le HT net,
  donc l'encaissé HT de la facture ; l'argent passé au crédit du client et imputé plus tard sur une autre facture est un
  crédit imputé, pas un encaissement. La rentabilité ne le compte pas deux fois.

## Livraison (2026-12-08)

- **missions** : `budgetMinutes` au schéma, au DTO (`MAX_BUDGET_MINUTES`), à la vue ; `BudgetHeuresDto` ;
  `MissionsService.fixerBudget` (mise à jour conditionnelle sur l'état, geste `BUDGET_FIXE`) ; `modifier` retire le budget
  absent ; `avenant` le reprend ; route `PUT :missionId/budget-heures` (`missions:mission:envoyer`).
- **honoraires** : `encaisseHtDe` et `imputeDe` (domaine, entiers longs) ; `encaisseHT` dans `vueFacture` ;
  `encaissements/encaissements-ht.service.ts` (règle pure `encaisseHtParMissionEtParMois` et port exporté).
- README du dépôt : mode d'emploi pour D (« Le budget d'heures et l'encaissé HT »).

**Preuves** :
- tsc et lint des fichiers touchés verts ; build de l'image de production vert.
- **Node 24** (image `verification`) : unitaires **28 suites, 350 tests** ; **e2e sur vrai MongoDB en jeu de répliques
  20/20** (deux suites : budget au brouillon, bornes, 403 du collaborateur, envoyée puis signée sans changer la lettre,
  avenant qui reprend le budget, 409 sur la version remplacée et la terminée ; `encaisseHT` de chaque facture recalculé
  depuis la base, port par mois qui retrouve les mêmes totaux, filtres de mois et de dossiers, mois mal formé refusé).
- **Mutations** : unitaires **16/16** (Node 25) ; e2e du budget **6/6** (Node 24).
- **§1.5** : `docker compose -p grp-c up` du service, **healthy** (un fournisseur neuf dans `HonorairesModule`) ; gate 1090
  rejoué en régression **19/19**.
- Verrou : 23:43 → 23:57 (07/12) et 00:26 → 00:29 (08/12), rendu ; aucun conteneur `grp-c` restant. B tenait le verrou depuis 22:59 (« B demande x »), au-delà de 30 min.
