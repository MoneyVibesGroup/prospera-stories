# STORY-1106 : Les garanties saisies par le cabinet, leur décote et la couverture retenue

Status: done — **livrée le 2026-12-01** (groupe C, lot 8, n° 7) : `prospera-bilan-service` #200 (`dev` `90491ad`) ; contrat
annoncé avant le code (#1149, #1153, #1155), décisions D-1106-10 → 24 ci-dessous. AVANT : ready-for-dev — **créée le 2026-11-21** à la demande de l'utilisateur, après validation de la maquette de FE-140
(PR #741). Non slottée : à placer au prochain plan.

**Service :** `prospera-bilan-service`, module `financement` · **Points :** 5
**Dépend de :** STORY-1083 (livrée), STORY-1104 (le montant demandé, le pro forma du gage, le contrat des documents).
AP-50 porte les décotes par défaut ; sans lui, la table de repli de D-1106-3 s'applique.
**Débloque :** STORY-1086 (les garanties retenues dans la synthèse), STORY-1109 (note et plan d'affaires), FE-154.
**Écran :** FE-154 (étape 5 « Les garanties »).
**Suite :** STORY-1110.

---

## Pourquoi

STORY-1083 a laissé un champ texte libre `garanties`. Une banque ne retient pas la valeur qu'on lui déclare : elle applique une
**décote** (un camion vaut 60 % de sa valeur de pro forma pour elle, une hypothèque 70 %) et juge la **couverture** du prêt
sur cette valeur retenue. Le cabinet doit donc saisir les garanties **une à une**, voir la couverture déclarée et la couverture
retenue, et fournir la pièce qui justifie chacune.

**Décision de l'utilisateur (20-21/11) :** les garanties sont **saisies par le cabinet**, jamais prédéfinies ; la suggestion du
gage (le matériel financé) n'est **jamais ajoutée d'office**.

## Ce qui est attendu

1. **Des garanties structurées**, 20 au plus, saisies, modifiées, retirées par le cabinet.
2. **Pour chacune** : type, garant ou bien, description, valeur déclarée (ou pourcentage de couverture pour un fonds de
   garantie), **décote** de la banque (proposée selon le type, modifiable), **valeur retenue**, pièce justificative.
3. **Les deux couvertures** : déclarée et retenue, en pourcentage du prêt demandé.
4. **Une suggestion**, jamais appliquée seule : le matériel financé comme gage.

## Décisions retenues par défaut (contestables)

- **D-1106-1 — Une garantie** : `id`, `type` ∈ `HYPOTHEQUE`, `GAGE_MATERIEL`, `NANTISSEMENT_FONDS`, `CAUTION`,
  `DEPOT_A_TERME`, `FONDS_GARANTIE`, `ASSURANCE_DELEGATION`, `AUTRE` ; `garant` (2 à 200, le nom du garant ou du bien) ;
  `description` (3 à 500) ; `valeurDeclaree` (entier FCFA ≥ 0) ; `pourcentageCouverture` (0 à 100, **seulement** pour
  `FONDS_GARANTIE`) ; `patrimoineDeclare` (entier, **seulement** pour `CAUTION`) ; `decotePct` (0 à 100, une décimale) ;
  `decoteSurchargee` (booléen) ; `valeurRetenue` (calculée) ; `document` (la pièce justificative, contrat de STORY-1104
  D-1104-9, `cible = GARANTIE`, facultative à la saisie, attendue par STORY-1085).
- **D-1106-2 — Les calculs** (arithmétique entière, demi vers le haut, NFR-3).
  - `valeurRetenue` = `valeurDeclaree` × (100 − `decotePct`) ÷ 100, arrondie au franc.
  - Un `FONDS_GARANTIE` n'a pas de valeur saisie : `valeurDeclaree` = `pourcentageCouverture` × montant demandé ÷ 100. Référence :
    ANPGF, couverture 50 % du prêt de 25 000 000 ⇒ valeur 12 500 000, décote 0 %.
  - Une `ASSURANCE_DELEGATION` a `valeurDeclaree` = 0 : elle **ne s'ajoute pas à la couverture** (elle protège la banque, elle ne
    la couvre pas) ; elle reste dans la liste et dans le dossier.
  - **Couverture déclarée** = Σ `valeurDeclaree` ÷ montant demandé × 100 ; **couverture retenue** = Σ `valeurRetenue` ÷ montant
    demandé × 100 (une décimale). Le montant demandé est celui du dossier (STORY-1104) : un changement du montant recalcule la
    couverture et le pourcentage du fonds de garantie ; ils sont **figés** avec le dossier à `PRET`.
  - **Valeur de référence (maquette)**, prêt de 25 000 000 :

    | Garantie | Déclarée | Décote | Retenue |
    |---|---:|---:|---:|
    | Gage du camion Toyota Dyna (pro forma CFAO Motors Togo) | 31 250 000 | 40 % | 18 750 000 |
    | Caution personnelle et solidaire de Komlan Kossi | 25 000 000 | 28 % | 18 000 000 |
    | Fonds de garantie ANPGF (50 % du prêt) | 12 500 000 | 0 % | 12 500 000 |
    | Assurance décès-invalidité du gérant | 0 | 0 % | 0 |
    | Assurance du camion (tous risques) | 0 | 0 % | 0 |
    | **Total** | **68 750 000** | | **49 250 000** |

    ⇒ couverture **déclarée 275 %**, couverture **retenue 197 %**. La retenue est celle qui compte.
- **D-1106-3 — Les décotes par défaut** (valeurs de démonstration, **à confirmer avec les banques**) : hypothèque 30 %, gage de
  matériel 40 %, nantissement du fonds de commerce 50 %, dépôt à terme nanti 0 %, fonds de garantie 0 % (sur sa quote-part),
  assurance 0 %, autre 30 %. **Caution** : la décote suit le patrimoine déclaré de la caution :
  décote = 100 − (`patrimoineDeclare` × 100 ÷ `valeurDeclaree`), au plus 100 et au moins 0, une décimale ; référence : patrimoine
  18 000 000 pour une caution de 25 000 000 ⇒ **28 %** (retenue 18 000 000). Sans patrimoine déclaré : 30 %.
  Source : le référentiel `exigences-bancaires-uemoa` (AP-50, `garanties.decotes`) ; **table de repli** dans le code si le
  référentiel ne la porte pas encore. Le cabinet peut **surcharger** la décote (`decoteSurchargee = true`, la valeur saisie
  prime), par exemple quand la banque lui a donné la sienne.
- **D-1106-4 — Les pièces attendues par type** (nom proposé à l'écran, non bloquant ici ; STORY-1085 les compte parmi les
  exigences) : hypothèque, titre foncier ; gage, carte grise ou facture pro forma ; nantissement du fonds, acte de nantissement ;
  caution, acte de caution ; dépôt à terme, contrat de dépôt à terme ; fonds de garantie, convention du fonds ; assurance, police
  d'assurance. Le dépôt et l'aperçu suivent le contrat de STORY-1104 (D-1104-9) : **bouton de téléversement réel** et « Voir ».
- **D-1106-5 — La suggestion de gage.** `GET /garanties/suggestions` rend, pour un dossier d'investissement ou de crédit-bail, le
  matériel financé : `{ type: GAGE_MATERIEL, garant: <raison sociale>, description: <matériel du pro forma>, valeurDeclaree:
  <TTC du pro forma>, decotePct: 40, document: <le pro forma> }` (référence 31 250 000). **Rien n'est ajouté tant que le cabinet
  n'a pas cliqué** : la suggestion passe par un `POST /garanties` ordinaire.
- **D-1106-6 — Les routes** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes, portée et droits que
  1083 ; écriture en `BROUILLON` seulement, sinon 409 `DOSSIER_FINANCEMENT_NON_MODIFIABLE`) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /garanties` | consulter | les garanties, les deux couvertures, les avertissements |
  | `POST /garanties` | préparer | ajoute une garantie (201) ; 21e : 422 `GARANTIES_TROP_NOMBREUSES` |
  | `PUT /garanties/{garantieId}` | préparer | remplace une garantie |
  | `DELETE /garanties/{garantieId}` | préparer | retire une garantie (204) |
  | `GET /garanties/types` | consulter | les types, leur décote par défaut et leur pièce attendue |
  | `GET /garanties/suggestions` | consulter | D-1106-5 |

- **D-1106-7 — Refus** : 404 `GARANTIE_INTROUVABLE`, 422 `GARANTIE_TYPE_INCONNU`, 422 `VALEUR_OU_POURCENTAGE_REQUIS` (ni l'un ni
  l'autre selon le type), 422 `POURCENTAGE_HORS_TYPE` (pourcentage sur un autre type que le fonds de garantie), 422
  `PATRIMOINE_HORS_TYPE`, 422 `DECOTE_INVALIDE`, 409 `CONFLIT_CONCURRENT`.
  **Avertissements non bloquants** dans la réponse : `COUVERTURE_SOUS_REPERE` (repère par défaut : plus de 100 % de couverture
  retenue pour une société établie, **150 % ou davantage** pour une jeune société, profil de STORY-1105 ; le référentiel AP-50 les
  porte ensuite), `GARANTIE_SANS_PIECE`.
- **D-1106-8 — Le champ texte `garanties` de 1083 est remplacé.** Les dossiers existants gardent leur texte en lecture seule
  (`garantiesTexteHerite`, affiché comme une note) ; l'écriture de `garanties` est refusée 400 `CHAMP_REMPLACE`
  (`details.parGaranties`). Aucune conversion automatique du texte en garanties : il ne dit ni valeur ni décote.
- **D-1106-9 — Piste d'audit** : `FINANCEMENT_MODIFIE` avec `garantie` et `geste` (`AJOUT`, `REMPLACEMENT`, `RETRAIT`), comme
  D-1084-14. Le manifeste M49 passe en 0.3.0 avec les deux lectures neuves en lecture seule. Effacement C13 : rien de neuf (les
  garanties vivent dans `dossiers_financement`).

## Critères d'acceptation

- **AC-1** : le tableau de référence de D-1106-2 est reproduit au franc : couverture déclarée **275 %**, retenue **197 %**,
  valeur retenue totale **49 250 000**, écrites en dur dans le test ; la caution à patrimoine 18 000 000 donne la décote 28 %.
- **AC-2** : une assurance avec délégation ne change pas la couverture ; un fonds de garantie à 50 % suit le montant demandé
  (le montant change, la valeur change) ; une décote surchargée prime, et le retour à la valeur par défaut est possible.
- **AC-3** : rien n'est jamais ajouté sans appel du cabinet : `GET /garanties/suggestions` ne modifie rien (mutation :
  l'ajout automatique rougit le test).
- **AC-4 (upload)** : la pièce d'une garantie se téléverse (vrai fichier, contrat D-1104-9), se **voit** en aperçu dans
  l'application avant tout téléchargement, se remplace en gardant l'ancienne dans l'historique.
- **AC-5** : l'écriture est refusée hors `BROUILLON` ; 21 garanties refusées ; chaque refus nommé de D-1106-7 est éprouvé.
- **AC-6** : le texte hérité d'un dossier existant se lit, et ne s'écrit plus ; droits et portée comme 1083 ; contrat publié, typé
  dans l'OpenAPI, annoncé dans « ⚠ Contrats » avant le code.

## Mise à jour du 2026-12-01 (groupe C, lot 8) — ce que le code fait, décidé avant le code

État hérité : 1104 et 1105 livrées (bilan `dev` `5969124`, manifeste 0.4.0). Le manifeste passe donc en **0.5.0** (et non
0.3.0 comme l'écrivait D-1106-9), avec **trois** lectures neuves.

- **D-1106-10 — Le rangement.** Sur le dossier, `garantiesSaisies[]` (20 au plus) et un compteur `revisionGaranties` (une
  saisie ne s'applique que sur le compteur lu : deux saisies simultanées, la seconde est refusée `409 CONFLIT_CONCURRENT`).
  Les garanties font partie du **contenu de la version** : archivées avec elle, gardées par la correction n+1, figées avec
  le dossier hors `BROUILLON`. Une garantie rangée : `id`, `type`, `garant`, `description`, `valeurDeclaree` (`null` pour un
  fonds de garantie), `pourcentageCouverture` (fonds seul), `patrimoineDeclare` (caution seule), `decotePct`,
  `decoteSurchargee`, `proformaId` (une suggestion retenue, sinon `null`). La valeur retenue, la valeur du fonds de garantie
  et les couvertures se **calculent à la lecture** (le montant demandé change : elles suivent). **Aucune migration** : le
  texte `garanties` de 1083 reste où il est.
- **D-1106-11 — La décote.** `decotePct` envoyé ⇒ surchargée (`decoteSurchargee = true`) ; absent ou `null` ⇒ la décote par
  défaut (D-1106-3), recalculée à chaque écriture : un `PUT` sans `decotePct` est le **retour au défaut**. 0 à 100, une
  décimale au plus, sinon `422 DECOTE_INVALIDE`. Source des défauts : la **table de repli** du code (`source: REPLI`) ; le
  référentiel AP-50 la remplacera. **Remplacée par D-1106-25 pour le `PUT` sans `decotePct`** (AP-50, E5).
- **D-1106-12 — La valeur selon le type.** `FONDS_GARANTIE` : `pourcentageCouverture` exigé, `valeurDeclaree` calculée
  (envoyée : `422 VALEUR_HORS_TYPE`, **code neuf**). `ASSURANCE_DELEGATION` : `valeurDeclaree` absente ou 0 (sinon
  `422 VALEUR_HORS_TYPE`), décote 0. Les autres : `valeurDeclaree` exigée (`422 VALEUR_OU_POURCENTAGE_REQUIS`). Un
  pourcentage hors fonds : `422 POURCENTAGE_HORS_TYPE` ; un patrimoine hors caution : `422 PATRIMOINE_HORS_TYPE` ; un type
  inconnu : `422 GARANTIE_TYPE_INCONNU` (`details.types`). Ordre des contrôles : type, champs hors type (pourcentage,
  patrimoine, valeur), champ exigé, décote. Bornes de forme (400) : `garant` 2 à 200, `description` 3 à 500, valeur et
  patrimoine entiers de 0 à 10¹², pourcentage de 0 à 100 à une décimale.
- **D-1106-13 — L'arithmétique.** Entiers (BigInt), pourcentages en dixièmes de point, demi vers le haut. Décote d'une
  caution : (`valeurDeclaree` − `patrimoineDeclare`) × 100 ÷ `valeurDeclaree`, bornée à [0, 100] ; sans patrimoine ou à
  valeur nulle : 30 %. Montant demandé nul : couvertures `null`, aucun avertissement de couverture, fonds de garantie à 0.
  Chaque garantie publie aussi sa part de couverture retenue (`couvertureRetenuePct`).
- **D-1106-14 — Le repère de couverture.** Profil de `GET …/profil` (figé à `PRET`) : `ETABLIE`, couverture retenue
  **strictement** au-dessus de 100 % ; `JEUNE`, **150 % ou davantage**. La comparaison se fait sur les sommes exactes
  (Σ retenue × 100 face à repère × montant), jamais sur le pourcentage arrondi. Avertissements :
  `COUVERTURE_SOUS_REPERE` (`couvertureRetenuePct`, `repereMinPct`, `strict`, `profil`) et `GARANTIE_SANS_PIECE`
  (`garanties` : les identifiants ; un type sans pièce attendue, `AUTRE`, n'y entre pas).
- **D-1106-15 — La pièce d'une garantie.** Son `document` : le document **courant** de la cible `GARANTIE` (id de la
  garantie) s'il y en a un, sinon la pièce du pro forma d'une suggestion retenue, sinon `null` — résolu à la lecture : un
  dépôt n'écrit rien dans le dossier et ne heurte jamais une saisie. `POST …/documents` accepte désormais la cible
  `GARANTIE` quand la garantie existe dans ce dossier (sinon `404 CIBLE_INTROUVABLE`), dans un brouillon. Une garantie
  retirée laisse ses documents dans l'historique (D-1104-9 : jamais effacés).
- **D-1106-16 — La suggestion.** Pour `INVESTISSEMENT` et `CREDIT_BAIL`, dans un brouillon : une par pro forma,
  `{ proformaId, type: GAGE_MATERIEL, garant: <raison sociale du dossier client, null si inconnue>, description: <matériel>,
  valeurDeclaree: <TTC>, decotePct: 40, document, dejaRetenue }` (`dejaRetenue` : une garantie porte ce `proformaId`).
  `TRESORERIE`, ou hors brouillon : liste vide. La lecture n'écrit **jamais** rien (AC-3) ; retenir = `POST …/garanties`
  avec `proformaId` (inconnu : `404 PROFORMA_INTROUVABLE`).
- **D-1106-17 — Le texte hérité.** La réponse du dossier garde `garanties` (déprécié, même valeur) et ajoute
  `garantiesTexteHerite` ; `GET …/garanties` le rend aussi (`texteHerite`). Toute écriture qui porte `garanties`
  (`POST`, `PATCH`, `POST …/versions`) : `400 CHAMP_REMPLACE` (`details.champ = garanties`, `details.parGaranties`).
- **D-1106-18 — Les réponses.** `GET`, `POST` (201), `PUT` rendent la même lecture : `garanties[]` (rangée, plus
  `valeurDeclaree` calculée, `valeurRetenue`, `couvertureRetenuePct`, `compteDansLaCouverture`, `pieceAttendue`,
  `document`), `totaux` (`valeurDeclaree`, `valeurRetenue`), `montantDemande`, `couvertureDeclareePct`,
  `couvertureRetenuePct`, `repere` (`profil`, `repereMinPct`, `strict`), `avertissements`, `max` (20), `texteHerite`.
  `DELETE` : 204.
- **D-1106-19 — La piste d'audit.** `FINANCEMENT_MODIFIE` avec `version`, `garantie` (l'id) et `geste` (`AJOUT`,
  `REMPLACEMENT`, `RETRAIT`).
- **D-1106-20 — `GET …/garanties/types`.** Les huit types : `type`, `libelle`, `saisie` (`VALEUR`, `POURCENTAGE`, `AUCUNE`),
  `decotePctDefaut`, `regleDecote` (`FIXE`, ou `PATRIMOINE` pour la caution), `pieceAttendue` (D-1106-4, `null` pour
  `AUTRE`), `compteDansLaCouverture`, `source` (`REPLI`).
- **D-1106-21 — Le manifeste M49 0.5.0** : `GET …/garanties`, `…/garanties/types`, `…/garanties/suggestions` dans
  `routesLectureSeule` ; aucun droit neuf, aucun fait. Effacement et export C13 : rien de neuf (les garanties vivent dans
  `dossiers_financement`, leurs pièces dans `documents_financement`, déjà couverts).
- **D-1106-22 — Les fichiers communs (D-L8-1).** Un contrôleur niché de plus (`FinancementGarantiesController`) ⇒ les deux
  gardes de compte (`read-models/guards/dossier-scope.invariant.spec.ts`, `test/bilan-dossier-portee-collaborateur.e2e-spec.ts`) ;
  la copie du manifeste et `ORIGINE.json`. Aucune migration, aucune dépendance, aucun module Nest neuf ; le module
  `financement` lit la raison sociale dans le read-model `dossiers_dossier` (modèle déjà enregistré en lecture par 1105).

- **D-1106-23 — L'adaptateur réel des mois mouvementés des comptes 52** (ajouté le 01/12 à la demande de la session de
  groupe de C, après la livraison de STORY-1144 par B : comptabilité #27, `dev` `0a541df`). Le port
  `MouvementsBancairesDuDossier` de 1105 (D-1105-11) n'est plus branché sur « aucune source » mais sur
  `MouvementsBancairesDeLaComptabilite` : `GET {comptabilite}/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes
  ?depuis=AAAA-MM&jusqua=AAAA-MM` (droit `comptabilite:dossier:consulter`), **jeton du membre relayé tel quel**, dossier
  posé par la garde de portée, fenêtre de 1105 (douze mois). **Jamais bloquant** : adresse vide, pas de jeton ni de
  dossier, délai dépassé, panne, statut autre que 200 (401, 403, 404, 422, 503…) ou réponse hors contrat ⇒ `null`, la
  relation reste `NOUVEAU_CLIENT`, `PAR_DEFAUT`. Adresse : `COMPTABILITE_SERVICE_URL`, sinon
  `http://comptabilite-service:3420/api/v1` (port par défaut de la comptabilité, D-958-1) ; `-` coupe la source ; délai
  `COMPTABILITE_SERVICE_DELAI_MS` (3 000 ms). Sans cache. **AC-2 de STORY-1105** (« déduit sur la vraie comptabilité »)
  est ainsi couvert, au contrat de B. Commun touché de plus : `src/config/configuration.ts` (une clé
  `comptabiliteService`, ajout seul).
- **D-1106-24 — Le refus de la comptabilité se dit** (recommandation de la session de groupe de C, sur la remarque de B
  le 01/12). Un membre sans `comptabilite:dossier:consulter` reçoit 403 de la comptabilité : le repli reste (jamais
  bloquant, relation `NOUVEAU_CLIENT`, source `PAR_DEFAUT`), mais la **provenance** est distincte : la suggestion porte
  la raison **`MOUVEMENTS_NON_AUTORISES`** (valeur ajoutée à `raison`, à côté de `MOUVEMENTS_INDISPONIBLES` qui reste
  celle d'une source absente, en panne ou hors contrat), et bilan journalise un **warn** (dossier nommé, aucun jeton).
  Dans le modèle de 1105, la provenance d'une suggestion est sa `raison` ; `relationSource` dit seulement d'où vient la
  valeur retenue (ici : le défaut).

## Livraison (2026-12-01) — groupe C, lot 8, n° 7

- **Code** : `prospera-bilan-service` **#200** (`dev` **90491ad**, head `40d41aa`, départ `5969124` inchangé jusqu'à la fusion,
  arbre identique), dossier de C `src/modules/financement` (`garanties/`, `financement-garanties.controller.ts`,
  `dto/garanties*.ts`, `banques/mouvements-comptabilite.http.ts`) et les communs annoncés : les deux gardes de compte (34
  contrôleurs, 29 nichés ; e2e de portée 29, hors consolidation 17), la copie à l'octet du manifeste 0.5.0 (`e33ddb02…`) et son
  `ORIGINE.json` (`ea363be`), `config/configuration.ts` (clé `comptabiliteService`). Aucune migration, aucune dépendance.
- **Ce qui est livré** : `GET`/`POST`/`PUT`/`DELETE …/garanties`, `GET …/garanties/types`, `GET …/garanties/suggestions` ;
  `garantiesSaisies` dans le contenu de chaque version, `garantiesTexteHerite` sur le dossier ; la cible `GARANTIE` des
  documents ; `garanties` (texte) refusé à l'écriture ; l'adaptateur réel des mois mouvementés des comptes 52 (D-1106-23) et
  la raison `MOUVEMENTS_NON_AUTORISES` (D-1106-24).
- **Preuves** :
  - unitaires (Node 25, par chemin) : `garanties.spec.ts` (AC-1 au franc écrit en dur : 68 750 000, 49 250 000, 275 %, 197 %,
    caution 28 % ; AC-2 ; refus et leur ordre ; repère strict et large sur les sommes exactes ; montant nul ; suggestion),
    `ports.spec.ts` (raison sociale), `mouvements-comptabilite.http.spec.ts` (contrat de B, jeton relayé, 403 ⇒ NON_AUTORISE
    et warn, autres statuts, panne, hors contrat ⇒ `null`, adresse), `financement.repositories.spec.ts` (écritures
    conditionnelles, borne 20, compteur), `financement.service.spec.ts` (`CHAMP_REMPLACE`), `banques.spec.ts` (nouvelle raison) ;
  - e2e `test/financement-garanties.e2e-spec.ts` **29/29** (vraies gardes, vrais services dossier, banques et profil, projet,
    documents, garanties ; AC-1 → AC-6 : les cinq garanties de la référence saisies par l'API, la suggestion qui n'écrit rien,
    le vrai téléversement sur la cible `GARANTIE`, l'aperçu PDF, le remplacement gardé dans l'historique, chaque refus nommé,
    la 21e garantie, `CONFLIT_CONCURRENT`, le texte hérité, droits et portée) ; `financement-banques` 23/23 (raison
    `MOUVEMENTS_NON_AUTORISES`) ;
  - Node 24 (image `verification` depuis l'archive LF de `40d41aa`) : unitaires **386 suites (13 161 réussis, 9 sautés)**, e2e
    **48 suites (3 781/3 781)** ;
  - mutations : **45/45 tuées** — 38 sur les garanties (4 survivantes : assurance rangée avec une valeur, montant nul sans
    garantie, cible `GARANTIE` parmi plusieurs, pièce propre à chaque garantie ; tuées par des cas ajoutés et rejouées), 7 sur
    l'adaptateur et la raison (le `.trim()` du jeton, mutation équivalente à l'expression régulière, retiré du code) ; dont
    **AC-3** : l'ajout automatique des suggestions dans `GET …/suggestions` rougit l'e2e ;
  - `docker compose -p grp-c up` de bilan depuis l'image de HEAD (§1.5 : module Nest changé) : sain (healthy, /health mongodb et
    kafka up) ; `…/garanties`, `/types`, `/suggestions`, `POST`, `DELETE` 401 sans jeton ; les routes publiées dans l'OpenAPI ;
    verrou pris une fois (10:33 → 10:43), rendu ;
  - lint des fichiers touchés, `tsc` vert.
- **AC-2 de STORY-1105** (« déduit sur la vraie comptabilité ») : couvert par D-1106-23, au contrat de STORY-1144 de B.
- **Ouvert** : recopie de `financement` 0.5.0 au catalogue → **B** (SHA de bilan envoyé à la fusion) ; à **A** (FE-152, FE-154) :
  la forme de D-1106-18 et un texte d'écran pour `MOUVEMENTS_NON_AUTORISES` ; le référentiel AP-50 remplacera la table de repli
  des décotes ; STORY-1213 de D rangera les pièces des garanties avec les autres documents du financement.

## Amendement du 2026-12-24 (AP-50, E5 ; décision de C)

Avec AP-50, la décote proposée vient des exigences publiées des banques du dossier : elle change quand une banque ou une
version change. Un `PUT` qui ne parle pas de la décote ne doit donc plus la recalculer en silence.

- **D-1106-25 — La décote au remplacement** (`PUT …/garanties/{garantieId}`) :
  - `decotePct` **absent** : la décote enregistrée est **gardée**, et `decoteSurchargee` avec elle ;
  - elle est **recalculée** (proposée du moment, non surchargée) si le **type** change ; et, pour une **caution non
    surchargée**, si `valeurDeclaree` ou `patrimoineDeclare` change (sa décote se calcule sur eux) ;
  - `decotePct: null` : **retour à la décote proposée** du moment, `decoteSurchargee = false` ;
  - `decotePct` envoyé : surchargée, comme avant. Au `POST`, absent ou `null` : la décote proposée, comme avant.
  - **Écran (FE-154)** : « revenir à la décote proposée » envoie `decotePct: null` ; omettre le champ ne suffit plus.
- **AC-2, précisé** : le retour à la valeur par défaut se fait par `decotePct: null`.
- Code : `prospera-bilan-service` #249 (non fusionnée au moment d'écrire).

## Hors périmètre

- Les décotes réellement pratiquées par chaque banque (AP-50 les recevra, relues par une banque avant la première vente).
- La commission de l'ANPGF et ses conditions : à préciser (valeur de démonstration dans la maquette).
- L'inscription ou la constitution de la garantie (acte, inscription au registre) : le cabinet ne la fait pas ; elle apparaît comme
  condition préalable au décaissement (STORY-1108).
