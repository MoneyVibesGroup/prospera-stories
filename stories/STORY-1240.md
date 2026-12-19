# STORY-1240 : Sept missions clés en main et le compteur « honoraires facturés grâce à Prospera » (P5)

Status: done (2026-12-19 ; fiche écrite le 2026-12-16 par le **poste 2** (règle §1.11 de `REGLES-DES-GROUPES.md`), **avant
le code**, codée le même jour ; intégrée par le poste 1 : `prospera-cabinet-service` **#15** → `dev` `e60e584`).

**Épic :** EPIC-286 (lot 9, plan §5.3, n° 18). **Points :** 5. **Proposition :** P5. **Rempart :** P5 (le cabinet vend plus
de missions, et le voit). **Dépôt :** `prospera-cabinet-service` (dossiers `missions` et `honoraires`).
**Dépend de :** STORY-1266 (le modèle de lettre publié par la console : livrée, `dev` `3d840cb`).
**Débloque :** FE-144 amendée P5 (C, plus tard : « Missions clés en main » en tête du Catalogue, compteur en tête de
« Facturation des clients »).

**Sources :** plan du lot 9 §2.3 (P5), §5.3 n° 18, §5.5 D-L9-5 ; STORY-1089 (catalogue, missions, lettre), STORY-1090
(factures, avoirs), STORY-1226 (encaissé HT, rentabilité de D) ; FE-144 (amendement P5, maquette FE-188).

## Pourquoi

Prospera ne fait pas seulement gagner du temps du cabinet : il lui fait **vendre** des missions. Sept missions sont
proposées toutes prêtes, chacune avec le livrable que la plateforme produit ; le cabinet les ajoute à son catalogue en
fixant son prix, les met dans une lettre de mission (le modèle publié par la console, STORY-1266), les facture comme
toute mission. Le tableau de bord montre chaque mois ce que ces missions ont rapporté : « honoraires facturés grâce à
Prospera ».

## Les sept missions (nom et livrable ; code stable)

| Code | Mission | Livrable produit par Prospera | Nature |
|---|---|---|---|
| `DOSSIER_FINANCEMENT` | Dossier de financement | le dossier bancaire complet, signé | ponctuelle |
| `ARCHIVAGE_PROBANT` | Archivage numérique probant | archives classées, horodatées, consultables 10 ans | ponctuelle et abonnement |
| `CONTROLE_FISCAL` | Préparation d'un contrôle fiscal | le dossier de justification, articles du CGI à l'appui | ponctuelle |
| `OPTIMISATION_FISCALE` | Optimisation fiscale légale | le comparatif « déposé / optimisé » et sa justification | annuelle |
| `TRESORERIE_ALERTE` | Plan de trésorerie et alerte | la trésorerie sur 13 semaines, remise à jour chaque mois | abonnement |
| `PAIE_SOCIALE` | Paie et déclarations sociales | bulletins, CNSS, AMU, paiement | abonnement |
| `AIDES_MESURES` | Aides et mesures publiques | « vous êtes concerné » et le dossier prérempli | ponctuelle |

## Décisions retenues par défaut (contestables)

- **D-1240-1 — Les sept sont dans le code** du service (référentiel `2026.1`, `domaine/cles-en-main.ts`), pas en base :
  nom, livrable, nature, périmètre suggéré pour la lettre, prestations à créer. Les changer = une livraison. Aucune
  route d'écriture sur le référentiel.
- **D-1240-2 — Adopter = créer les prestations du cabinet.** `POST …/{code}/adoption` ajoute au catalogue du cabinet
  la ou les prestations de la mission, **marquées** `cleEnMain: <code>` (champ neuf, facultatif, additif). Ensuite le
  cabinet compose sa mission et sa lettre par les routes de 1089, sans rien de neuf : la lettre prend le modèle publié
  (STORY-1266), le périmètre suggéré est servi pour pré-remplir le champ « périmètre ». Aucune mission, aucune facture
  n'est créée par l'adoption ni par le compteur.
- **D-1240-3 — Nature → prestation :** ponctuelle ⇒ une prestation au forfait ; annuelle ⇒ un abonnement annuel ;
  abonnement ⇒ un abonnement mensuel ; archivage ⇒ **deux** prestations (la mise en archive au forfait, la
  conservation en abonnement annuel). Libellés = le nom de la mission (et « — conservation » pour la seconde).
- **D-1240-4 — Le prix conseillé est vide (D-L9-5).** La lecture rend `prixConseilleHt: null` pour chaque prestation ;
  l'adoption exige le prix du cabinet (422 `PRIX_A_FIXER`, nomme la prestation). Le jour où l'utilisateur fixe un prix,
  il se pose dans la table `PRIX_CONSEILLE_HT` du code : la lecture le sert, l'adoption le prend si le cabinet n'en
  donne pas. Le service n'invente aucun prix.
- **D-1240-5 — Une mission déjà adoptée ne se réadopte pas** tant qu'une de ses prestations est active : 409
  `MISSION_CLE_DEJA_ADOPTEE`. Code inconnu : 404 `MISSION_CLE_INCONNUE`. Libellé déjà pris par une prestation active :
  409 `PRESTATION_EN_DOUBLE` (refus de 1089), sans rien créer (retour arrière si la seconde prestation échoue).
- **D-1240-6 — « Grâce à Prospera » = la ligne de facture reprend une prestation marquée.** Une prestation que le
  cabinet crée lui-même ne compte pas, même au libellé semblable ; la marque suit la prestation (modifier le libellé ou
  le prix ne la retire pas ; une prestation retirée garde la marque).
- **D-1240-7 — Ce que compte le compteur** (`GET /api/v1/cabinet/facturation/honoraires-prospera?mois=AAAA-MM`, mois
  courant par défaut) : le **HT** des lignes marquées des factures **émises** dans le mois (pas les brouillons ; une
  facture annulée, c'est-à-dire émise puis soldée par avoir, compte, et son avoir la retire : corrigé à l'intégration),
  **moins** la part marquée des avoirs émis dans le mois (au prorata du HT des lignes marquées dans la facture,
  arrondi au franc), au total et par mission clé en main. **Facturé, pas encaissé** (Q-PO-1240-3). Entiers en FCFA.
- **D-1240-8 — Portée et droit :** tout le cabinet (organisation), sans nom de client ; lecture sous
  `missions:mission:consulter`, comme la synthèse de facturation. L'adoption : `missions:catalogue:gerer`. Le prix de
  l'abonnement Prospera, affiché à côté par l'écran, ne vient pas de ce service (hors périmètre).
- **D-1240-9 — Manifeste `missions` 0.8.0** : deux lectures neuves (`routesLectureSeule`), aucun droit, aucun fait ni
  topic. **→ B** : recopie au catalogue.
- **D-1240-10 — Additif seulement :** `cleEnMain` s'ajoute à la prestation (et à sa vue) ; rien n'est renommé, aucun
  index neuf, aucune migration, les prestations existantes n'ont pas la marque.

## Questions au PO (défaut appliqué, on avance)

- **Q-PO-1240-1 — Le prix conseillé de chaque mission.** Défaut : **vide** (D-L9-5), jusqu'à ce que l'utilisateur le fixe.
- **Q-PO-1240-2 — Les sept et leur nature.** Défaut : le tableau ci-dessus (note P5) ; l'archivage en deux prestations
  (mise en archive, conservation annuelle). À confirmer.
- **Q-PO-1240-3 — Facturé ou encaissé ?** Défaut : **facturé, net d'avoirs** (« honoraires facturés », mot de la
  proposition). L'encaissé HT (STORY-1226) pourrait s'ajouter à la lecture sans changer la forme.
- **Q-PO-1240-4 — Les prestations du catalogue créées avant la 1240** qui ressemblent à une des sept ne sont pas
  marquées après coup. Défaut : non ; le cabinet adopte la mission (et retire l'ancienne prestation s'il veut).

## Contrat

Trois routes neuves (OpenAPI typée) :

- `GET /api/v1/cabinet/catalogue/missions-cles-en-main` (`missions:mission:consulter`) : `{ version: '2026.1',
  missions: [{ code, nom, livrable, nature, perimetreSuggere, adoptee, prestations: [{ ref, libelle, mode,
  periodicite?, prixConseilleHt: null | number, prestationId?, prixHt?, statut? }] }] }`.
- `POST /api/v1/cabinet/catalogue/missions-cles-en-main/{code}/adoption` (`missions:catalogue:gerer`) : corps `{ prix:
  [{ ref, prixHt }] }` (entiers FCFA) ; 201, les prestations créées (forme `PrestationVue` de 1089 + `cleEnMain`).
  Refus : 404 `MISSION_CLE_INCONNUE`, 409 `MISSION_CLE_DEJA_ADOPTEE`, 409 `PRESTATION_EN_DOUBLE`, 422 `PRIX_A_FIXER`,
  400 de validation (le `ValidationPipe` de tout le service ; « 422 » corrigé à l'intégration).
- `GET /api/v1/cabinet/facturation/honoraires-prospera?mois=AAAA-MM` (`missions:mission:consulter`) : `{ devise:
  'XOF', mois, factureHt, avoirsHt, netHt, factures, parMission: [{ code, nom, factureHt, avoirsHt, netHt, factures }] }` ;
  mois mal formé : 422 `MOIS_INVALIDE`.

`PrestationVue` gagne `cleEnMain?` (additif). Le manifeste `missions` passe à **0.8.0**. Aucun topic, aucun fait.

## Critères d'acceptation

1. **Étant donné** un cabinet sans adoption **quand** il lit les missions clés en main **alors** il voit les sept, aucune
   adoptée, chaque `prixConseilleHt` à `null`.
2. **Adopter** `DOSSIER_FINANCEMENT` avec un prix ⇒ une prestation au forfait marquée au catalogue ; sans prix ⇒ 422
   `PRIX_A_FIXER` ; une seconde fois ⇒ 409 `MISSION_CLE_DEJA_ADOPTEE` ; `ARCHIVAGE_PROBANT` crée deux prestations (forfait
   et abonnement annuel) ; un code inconnu ⇒ 404 ; un libellé déjà pris ⇒ 409 sans rien créer.
3. **Le compteur** : une facture émise ce mois-ci avec une ligne d'une prestation marquée (100 000) et une ligne libre
   (50 000) compte 100 000 ; un brouillon, une facture d'un autre mois, une ligne d'une prestation non marquée ne comptent
   pas ; un avoir émis dans le mois sur cette facture retire sa part marquée au prorata ; le détail par mission somme au
   total.
4. **Rien d'automatique** : adopter ne crée ni mission ni facture ; lire le compteur n'écrit rien.
5. **Droits** : sans `missions:mission:consulter` la lecture est refusée ; l'adoption exige `missions:catalogue:gerer`.
6. **Invariants** : chaque route est gardée par `missions` avec un droit du manifeste 0.8.0 ; les lectures sont dans
   `routesLectureSeule` ; l'écriture n'exige pas `consulter`.

## Rempart

P5 : le tableau de bord affiche « honoraires facturés grâce à Prospera ce mois-ci » à côté du prix de l'abonnement.

## Hors périmètre

L'écran (FE-144 amendée P5, C plus tard) ; le prix de l'abonnement Prospera ; la création automatique d'une mission ou
d'une facture ; le prix conseillé (D-L9-5) ; la production des livrables eux-mêmes (autres stories du lot 9) ; le
marquage rétroactif des prestations existantes ; l'encaissé (Q-PO-1240-3).

## Preuves attendues (poste 2, sans Docker)

Specs du domaine (sept missions, prestations, prix, calcul du compteur et du prorata), du service (magasin doublé),
invariants du socle (manifeste 0.8.0, routes) ; lint, `tsc`, build, suites unitaires entières ; mutations des règles
neuves rouges sur l'assertion. E2e sur MongoDB réel écrit, non joué : à prouver sur le poste 1.

## Livraison (poste 2, 2026-12-16)

`prospera-cabinet-service` **PR #15**, branche `MNV-1240`, SHA `a76400b4…` (`a76400b4b32d9b256a88480661c2b249e24c41d4`), base `dev`,
**non fusionnée**. Écarts à la fiche : refus ajouté `PRIX_INCONNU` (422 : un prix pour une prestation que la mission n'a pas,
ou donné deux fois) ; `Prestation` est aussi enregistrée dans le module `honoraires` (le compteur la lit) ; les sept
missions sont toujours rendues par le compteur, à zéro si rien n'est facturé. Manifeste `missions` 0.8.0 : copie à l'octet
et `ORIGINE.json` (commit `baa178df`).

**Prouvé sans Docker :** eslint `--max-warnings 0` sur `src` et `test` (0), prettier conforme, `tsc` 0, `nest build` OK ;
`jest` entier **43 suites, 527 réussis, 5 sautés** ; mutations des règles neuves 9 sur 9 rouges sur l'assertion (prix
conseillé posé, ligne non marquée comptée, arrondi du prorata, brouillon compté, borne de fin du mois, « déjà adoptée » levé,
retour arrière de l'adoption, marque non posée).

**Reste à prouver sur le poste 1 :** `docker compose up` du service (câblage Nest) ; `test/cles-en-main.e2e-spec.ts` (écrit,
non joué) sur MongoDB en jeu de répliques ; l'OpenAPI générée ; les routes derrière la vraie garde du module. **→ B** :
recopie du manifeste `missions` 0.8.0. **→ A/C** : FE-144 amendée P5 lit les trois routes (`prixConseilleHt` toujours `null`
tant que D-L9-5 tient ; le prix de l'abonnement Prospera ne vient pas de ce service).

## Intégration (poste 1) — 2026-12-19

**Fusion :** `prospera-cabinet-service` **#15** en « Rebase and merge » → `dev` **`e60e584`** (tête de branche testée
`2b672d1`, arbre identique). La branche partait déjà de `dev` `d8776e8` : rebase sans changement. STORY-1285 (#16) et
1286 (#17), empilées sur `MNV-1240`, n'étaient pas sur `dev` : #16 a désormais `dev` pour base (à rebaser par son
intégrateur).

**Défauts corrigés à la source dans la PR :**
- **Une facture annulée était retirée deux fois.** Le compteur excluait les factures `ANNULEE` tout en retirant leurs
  avoirs du mois ; or une facture n'est `ANNULEE` qu'une fois émise puis soldée par avoir sans encaissement. L'exclure
  donnait un net négatif et réécrivait le mois de son émission. Le compteur lit désormais toute facture émise (sauf
  `BROUILLON`) ; ses avoirs la retirent (D-1240-7 précisée). Spec du service, cas du domaine, e2e MongoDB (facture annulée
  par un avoir total dans le mois : net inchangé). Forme du contrat inchangée.
- **L'e2e écrit sur le poste 2 n'avait jamais tourné** : les avoirs posés en base doivent porter un numéro (index unique
  `{ organisationId, numero }`).
- Le refus de validation est un **400** (règle du service), pas 422 : fiche corrigée, code inchangé.
- La pile `scripts/recette/1240/pile-1240.yml` et le scénario `gate-1240.mjs`, que le poste 2 n'avait pas pu écrire.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) : prettier, eslint, tsc, build : 0 ;
unitaires 43 suites, **528** réussis, 5 sautés ; **e2e sur vrai MongoDB en jeu de répliques : 9 suites, 74/74** (dont
`cles-en-main.e2e-spec.ts` 3/3) ; images `verification` et `runtime` (Node 24) ; **`docker compose up`** du service
(MongoDB rs, Kafka KRaft) : démarré, aucune `UnknownDependenciesException` ; **scénario `gate-1240` 31/31** sur le vrai
service derrière la vraie garde du module (403 `MISSIONS_NOT_ENTITLED` avant l'état publié, lu ensuite sur Kafka) : les
sept, prix conseillé `null`, adoptions et refus (403, 422 `PRIX_A_FIXER` et `PRIX_INCONNU`, 400, 409 ×2, 404), rien de
créé d'automatique, mission signée puis facture émise et avoir **par l'API** : 300 000 comptés (ligne propre exclue),
avoir de 70 000 → 60 000 au prorata, net 240 000, détail = total ; 422 `MOIS_INVALIDE` ; lectures sans écriture ;
**OpenAPI** : les trois routes, `AdoptionDto`, paramètres `code` et `mois`, bearer.

**Reste ouvert :** **→ B** recopie du manifeste `missions` 0.8.0 au catalogue (inchangé à l'intégration). **→ A/C** :
FE-144 amendée P5 lit les trois routes.
