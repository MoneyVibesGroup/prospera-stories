# STORY-1211 : L'abonnement du parrain se prolonge seul — mois gagnés, plafond annuel, mois du filleul posé

Status: done (2026-12-07, groupe C, lot 8, n° 23 du plan, dernière story du lot 8 de C ; prospera-paiement-service #133, `dev`
`010c0e5`) — fiche écrite juste
avant le code (story neuve du plan), d'après le plan du lot 8 (§3, ligne 23 ; §3.3, D-L8-13 → 15 ; §6 : → B, → D), la
demande de A « → C (30/11, bloc FE-173 → FE-178 + AP-63) », l'écran FE-178 (« Mes mois gagnés », « Mes filleuls »),
AP-63 (le filtre « plafond atteint ») et ce que STORY-1210 a laissé (« Pour STORY-1211 », D-1210-10).

**Service :** `prospera-paiement-service` (tenu par B ; C y tient `src/modules/parrainage` et `src/domain/parrainage`,
D-L8-13, §1.2 ; la prolongation d'un contrat est un cas d'usage d'`application/abonnements`, fichier commun annoncé)
· **Points :** 8 · **Epic :** EPIC-282 (le parrainage entre cabinets)
**Dépend de :** STORY-1210 (les parrainages `VALIDE`, `valideLe`, le mois du filleul acquis ; paiement #132, `dev`
`a9b95fc`) ; STORY-277 → 282 de B (le contrat, sa prochaine échéance, la suspension et le rétablissement).
**Débloque :** FE-178 (« Mes mois gagnés », « Mes filleuls ») et AP-63 (filtre « plafond atteint », mois crédités) ;
→ B (licence d'une instance sur site, EPIC-150) et → D (notification au parrain et au filleul), par le fait publié.

---

## Pourquoi

« Je vois où en est chacun de mes filleuls et combien de mois j'ai gagnés » (FE-178). Un parrainage validé (1210)
ne vaut quelque chose que s'il repousse la prochaine échéance du parrain, une seule fois, dans la limite du plafond de
l'année ; et le mois offert au filleul, acquis à son premier paiement, doit se poser sur son propre contrat.

## Ce qui est attendu (AC-1 → AC-7)

| AC | Critère |
|---|---|
| AC-1 | **Un parrainage `VALIDE` ajoute les mois du programme figé à la prochaine échéance du parrain**, une seule fois (veille rejouée, deux instances : une prolongation). |
| AC-2 | **Plafond de mois gagnés par an** (programme figé, 12 par défaut) : au-delà, le parrainage reste `VALIDE`, sans crédit, marqué « plafond atteint » ; le reste sous le plafond est crédité. |
| AC-3 | **Un parrain en impayé garde son crédit** : sans contrat actif (suspendu), le crédit attend et s'applique au rétablissement. |
| AC-4 | **Le mois offert au filleul se pose sur son contrat** à la validation, par le même cas d'usage ; un parrainage annulé ne le pose jamais. |
| AC-5 | **Le fait `paiement.abonnement.prolonge@1` est publié** à chaque prolongation (→ B licence, → D notification), dans la transaction du contrat. |
| AC-6 | **Le cabinet voit ses filleuls, leur statut et ses mois gagnés** (`GET mes-filleuls`, `GET mes-mois`). |
| AC-7 | **La console** filtre « plafond atteint » et lit, par ligne, le crédit du parrain et la pose du filleul. |

## Décisions du groupe C avant le code (2026-12-07) — D-1211-1 → 12

- **D-1211-1 — Où, et ce qui est commun.** C : domaine pur `src/domain/parrainage/credit.ts` (année du crédit, mois à
  créditer sous le plafond) ; module `parrainage` : `credits-de-parrainage.service.ts` (le seul écrivain des crédits et
  des poses), la collection `parrainage_mois_gagnes` (un compteur par parrain et par année), deux routes du cabinet, le
  filtre et les champs de la console, une étape de plus dans la veille des validations (aucune minuterie neuve).
  **Fichiers communs (B)**, annoncés dans « ⚠ Communs » : (1) `src/domain/abonnement/prolongation.ts` (neuf, pur :
  l'addition de mois rabattue sur le dernier jour, les bornes, les origines) ; (2)
  `src/application/abonnements/prolonger-le-contrat.usecase.ts` (neuf, et sa spec) ; (3)
  `src/application/abonnements/contrats-d-abonnement.service.ts` (méthode `prolonger`, conditionnelle) ; (4)
  `src/application/abonnements/traces-d-abonnement.ts` (acte `ABONNEMENT_PROLONGE`, topic, fait) ; (5)
  `src/modules/abonnements/abonnements.module.ts` (le cas d'usage fourni et exporté) ; (6)
  `contrat/schemas/paiement.abonnement.prolonge.json` (neuf : le schéma du fait @1, registre de STORY-965) ; (7)
  `src/modules/abonnements/schemas/prolongation.schema.ts` (neuf, D-1211-14).
  `app.module.ts`, la configuration, les listes des gardes (minuteries, consommateurs, surfaces, gate) ne bougent pas.
- **D-1211-2 — La seule écriture sur un contrat : `ProlongerLeContrat`** (D-L8-13). Il lit le contrat **actif** de
  l'organisation, calcule la nouvelle échéance (`prochaineEcheanceLe` + n mois, quantième rabattu sur le dernier jour du
  mois cible, UTC) et l'écrit par une mise à jour **conditionnelle** (`statut: ACTIF` et l'échéance lue dans le filtre,
  patron d'`avancerLEcheance`) dans une `EcritureDArgent` : trace `ABONNEMENT_PROLONGE` sur la chaîne `ABONNEMENT` de
  la plateforme, fait `paiement.abonnement.prolonge`, et l'écriture de l'appelant (le marquage du parrainage) dans la
  même transaction. Contrat déplacé entre la lecture et l'écriture (une échéance générée au même instant) : rien n'est
  écrit, repris au tour suivant. Pas de contrat actif : rien n'est écrit (« sans contrat actif »). Mois 1 → 24, entier.
  Origine fermée : `PARRAINAGE_PARRAIN`, `PARRAINAGE_FILLEUL`.
- **D-1211-3 — « La prochaine échéance » = `prochaineEcheanceLe`**, l'échéance suivante à facturer : la repousser de n
  mois, c'est n mois sans facture. Une échéance déjà générée et ouverte reste due (elle n'est pas effacée : aucune
  créance ne se réécrit).
- **D-1211-4 — Le plafond, par année civile UTC de `valideLe`, sous un compteur.** `parrainage_mois_gagnes`
  `{ parrainOrganisationId, annee, moisGagnes }`, index unique `(parrain, année)`. Mois crédités =
  `min(moisOffertsAuParrain, max(0, plafondDeMoisParAn − moisGagnes))` (valeurs du programme figé du parrainage) ;
  `plafondAtteint` si le crédit est inférieur aux mois du programme. Le compteur avance par une mise à jour
  **conditionnée par la valeur lue** (`moisGagnes: lu`, `$inc`, `upsert`) dans la transaction de la prolongation : deux
  validations du même parrain au même instant ne dépassent jamais le plafond (l'une échoue et repasse au tour suivant).
  Crédit nul (plafond déjà atteint) : le parrainage est marqué sans prolongation ni transaction — le compteur ne fait que
  croître, la décision ne peut pas devenir fausse.
- **D-1211-5 — Un reste sous le plafond est crédité** (9 gagnés, plafond 12, programme à 3 → 3 ; 11 gagnés → 1,
  « plafond atteint »). Avec les valeurs par défaut (3 et 12), le cas ne se présente pas. Voir la question au PO.
- **D-1211-6 — Le parrain en impayé garde son crédit** (AC-3) : sans contrat `ACTIF` (suspendu, ou aucun), rien n'est
  décidé ni compté ; la veille repasse et le crédit s'applique au premier tour après le rétablissement (STORY-282),
  dans l'ordre des validations. Tous les crédits d'un parrain attendent le même contrat : aucun ne double l'autre.
- **D-1211-7 — Le mois du filleul est posé à la validation** (AC-4, précise D-1210-10) : acquis au premier paiement
  (la vue le dit depuis 1210), posé quand le parrainage devient `VALIDE`, par `ProlongerLeContrat`
  (`PARRAINAGE_FILLEUL`), sur le contrat actif du filleul. Une pose avant J+30 ne pourrait pas se défaire (aucune écriture
  ne raccourcit un contrat) ; or un filleul remboursé ne garde pas son mois (question 3 de FE-178, défaut non). Hors
  plafond (le plafond est celui du parrain). Programme à 0 mois : rien à poser.
- **D-1211-8 — Une seule fois, par écriture conditionnelle.** Le parrainage gagne `creditDuParrain { mois,
  moisDuProgramme, plafondAtteint, annee, le, abonnementId?, echeanceAvant?, echeanceApres? }` et `poseDuFilleul { mois,
  le, abonnementId, echeanceAvant, echeanceApres }`, écrits par le seul `credits-de-parrainage.service.ts`, filtres
  `statut: 'VALIDE'` et champ absent. Le contrat, le compteur et le marquage sont dans une transaction : l'un échoue,
  rien n'est écrit. La garde du module nomme ce second écrivain et ses filtres.
- **D-1211-9 — Le fait `paiement.abonnement.prolonge@1`**, clé de la plateforme (comme tous les faits d'abonnement),
  charge `{ abonnementId, organisationAbonnee, mois, echeanceAvant, echeanceApres, statut, origine, reference,
  autreOrganisationId, moisPrevus }` : `reference` = l'identifiant du parrainage (clé de rejeu avec `origine`),
  `autreOrganisationId` = le filleul pour le parrain, le parrain pour le filleul (D nomme l'autre cabinet par son propre
  annuaire), `moisPrevus` = les mois du programme (un écart dit « plafond atteint »). Schéma fermé dans
  `contrat/schemas/` (compatibilité BACKWARD, registre de STORY-965). Le plafond atteint sans aucun crédit ne prolonge
  rien et ne publie rien : il se lit à l'écran.
- **D-1211-10 — Côté cabinet** (gate d'AD-16, tout membre, organisation du jeton) : `GET /v1/parrainage/mes-filleuls`
  → `{ filleuls: [{ filleul { denomination }, statut, rattacheLe, premierPaiementLe, validationPrevueLe, valideLe,
  annulation { le, motif }, credit { mois, moisDuProgramme, plafondAtteint, le, echeanceApres } | null }] }`, du plus
  récent au plus ancien (200 au plus) ; `GET /v1/parrainage/mes-mois` → `{ annee, moisGagnes, plafond,
  plafondAtteint, enAttente { parrainages, mois }, prochaineEcheanceLe }` (la valeur en francs se calcule dans la page,
  au prix qu'elle affiche, FE-178). `plafond` = celui du programme en vigueur ; `enAttente` = les parrainages validés
  dont le crédit attend un contrat actif.
- **D-1211-11 — Côté filleul et console, additif.** La vue du parrainage gagne `moisOffertAuFilleul.poseLe` et
  `.echeanceApres` (`null` avant la pose) ; une ligne de la console gagne `creditDuParrain` et `poseDuFilleul` ; la liste
  accepte `plafondAtteint=true` et ses `compteurs` gagnent `PLAFOND_ATTEINT`. Rien n'est retiré.
- **D-1211-12 — Hors de 1211** : les notifications elles-mêmes (D, sur le fait), la licence d'une instance sur site
  (B, EPIC-150, sur le fait), le relais du BFF (B), les écrans (A), un geste de la console qui créditerait à la main
  (aucun).

### Conditions de B (07/12, réponse à l'annonce) — D-1211-13 → 16

- **D-1211-13 — Le manifeste (condition 1).** `manifestes/paiement.manifest.ts` (prospera-stories) : `publie` gagne
  `paiement.abonnement.prolonge@1`, une ligne « Amendé le 2026-12-07 (STORY-1211, groupe C) » en tête, version
  1.5.0 → 1.6.0 ; empreinte sha256 (octets LF) envoyée à B, qui fait la recopie au catalogue.
- **D-1211-14 — Une prolongation par parrainage et par origine (condition 2).** `ProlongerLeContrat` garde chaque
  prolongation dans la collection `abonnements_prolongations` (`{ origine, reference, abonnementId, organisationAbonnee,
  mois, echeanceAvant, echeanceApres, le }`), **index unique `(origine, reference)`**, écrite **en premier** dans la
  transaction du contrat : un rejeu ou un double appel retombe sur l'index (la transaction est défaite) ou sur la
  lecture préalable, et rend la prolongation déjà acquise, **sans second `ABONNEMENT_PROLONGE` ni second fait**.
  Fichier commun de plus : `src/modules/abonnements/schemas/prolongation.schema.ts` (neuf), enregistré dans
  `abonnements.module.ts`.
- **D-1211-15 — La course avec `avancerLEcheance` (condition 3).** Si la mise à jour conditionnelle du contrat ne
  trouve plus l'échéance lue (une génération au même instant), le cas d'usage **relit le contrat et réessaie, trois
  essais au plus** ; au-delà, il rend `CONTRAT_DEPLACE`, journalisé en avertissement, et rien n'est marqué : le crédit
  reste dû et la veille le reprend au tour suivant. Jamais perdu en silence ; prouvé par un test (deux échéances
  générées entre la lecture et l'écriture : la troisième lecture prolonge).
- **D-1211-16 — Les créances d'abonnement déjà émises ne changent pas (condition 4).** La prolongation ne déplace
  que `prochaineEcheanceLe` du contrat ; aucune créance, aucun montant, aucune échéance générée ne se réécrit.

### Questions au PO (choix par défaut retenu)

- **❓ Sous le plafond, un reste est-il crédité ?** **Défaut : oui** (11 gagnés sur 12, programme à 3 : 1 mois crédité,
  « plafond atteint »). L'autre choix : tout ou rien.
- **❓ L'année du plafond est-elle civile ?** **Défaut : oui**, l'année civile (UTC) de la validation, comme « cette
  année » de la jauge de FE-178. L'autre choix : douze mois glissants.

## Routes (paiement, sous `/api/v1`)

| Route | Porte | Réponse |
|---|---|---|
| `GET /parrainage/mes-filleuls` | gate d'AD-16, tout membre | `{ filleuls }` |
| `GET /parrainage/mes-mois` | gate d'AD-16, tout membre | `{ annee, moisGagnes, plafond, plafondAtteint, enAttente, prochaineEcheanceLe }` |
| `GET /parrainage/parrainages` (1210) | inchangée | `plafondAtteint=true` ; lignes et compteurs additifs |
| `GET /parrainage/mon-parrain` (1209) | inchangée | `moisOffertAuFilleul.poseLe`, `.echeanceApres` |

Fait publié : `paiement.abonnement.prolonge@1` (producteur `paiement`, outbox transactionnelle, clé de la plateforme).
Codes dans les seules notes de conception : A les traduit en phrases.

### Décisions prises à la livraison — D-1211-17 → 19

- **D-1211-17 — Un défaut antérieur du schéma du contrat, toléré par la seule conformité.** Sur un vrai MongoDB, le
  modèle du contrat (`modules/abonnements/schemas/abonnement.schema.ts`, à B) déclare deux index de même clé
  `{ organizationId: 1 }` : l'index simple du champ (`index: true`) et l'index unique partiel « un seul contrat
  `ACTIF` par organisation ». Ils reçoivent le même nom généré, `organizationId_1` ; MongoDB refuse le second
  (« An existing index has the same name as the requested index »), donc **l'index unique partiel n'est jamais posé**.
  Le fichier est à B et n'est pas dans les communs annoncés : C ne le corrige pas ; B reconnaît le défaut et le corrige
  après la fusion (index unique nommé, migration qui cherche d'abord les doublons). La conformité de 1211 tolère ce seul
  refus (`abonnements.init()`, message exact, toute autre panne remonte) ; la prolongation ne s'appuie pas sur cet
  index (filtre `statut: ACTIF` + échéance lue). **Signalé à B** avec le SHA de la fusion.
- **D-1211-18 — Une mutation équivalente.** Dans `moisACrediter`, retirer le `Math.max(0, …)` du reste
  (`plafond - dejaGagnes`) ne change aucun résultat : la ligne suivante, `Math.max(0, Math.min(moisDuProgramme, reste))`,
  rabat déjà un reste négatif à 0. Gardée pour la lecture (« ce qui reste sous le plafond » n'est jamais négatif).
- **D-1211-19 — Un huitième fichier commun, avant la fusion.** La suite complète Node 24 a rougi sur la garde fermée de B
  `src/audit/piste-opposable.invariant.spec.ts` : l'inventaire `ECRITURES_DARGENT` gagne une ligne commentée,
  `prolonger-le-contrat.usecase.ts` (il passe par `EcritureDArgent.executer` avec `tracer`). Annoncé à B par message
  avant la fusion ; pas d'opposition.

## Livraison (2026-12-07) — groupe C, lot 8, n° 23 du plan

**Code :** `prospera-paiement-service` **#133**, fusionnée en rebase, `dev` **`010c0e5`** (arbre identique au commit
poussé `705cb54`, sur `a9b95fc`). Annonces avant le code : docs #1300 (`main` `83d925c` : fiche, « ⚠ Contrats »,
« ⚠ Communs ») et #1301 (`main` `d9536f7` : conditions de B, D-1211-13 → 16 ; manifeste `paiement` 1.6.0). Fichiers
communs : les sept annoncés et un huitième avant la fusion (D-1211-19), rien d'autre ; B prévenu avant le code (accord sous quatre conditions, toutes tenues),
SHA envoyé à la fusion. Fait publié neuf : `paiement.abonnement.prolonge@1` ; manifeste `paiement` 1.6.0 (sha256 LF
`f3beccdd…`) envoyé à B pour la recopie au catalogue ; D prévenu pour la notification au parrain et au filleul.

### Preuves

- **Node 24** (image `verification`, archive du commit) : suite unitaire complète **376 suites, 5 292 tests (5 290 passés, 2 ignorés d'origine)** sur `705cb54` ;
  parrainage, abonnements, invariants (gate, surfaces, créances, écriture d'argent, consommateurs supervisés, pureté,
  encaissement, Kafka) : **54 suites, 857/857** sur `4d8e067` ; `tsc`, lint des fichiers touchés, `npm run build` : 0.
- **Conformité sur MongoDB 7 réel** (`test/parrainage.conformite-spec.ts`) **22/22**, dont les sept de 1211 : index
  uniques (origine, référence) et (parrain, année) ; cinq instances créditent le même parrainage : une prolongation,
  une trace, un fait, +3 mois une fois ; six validés du même parrain sous trois veilles concurrentes : jamais au-delà
  du plafond (12) ; l'échéance avancée deux fois par la génération sous la prolongation : relue, jamais perdue
  (condition 3) ; parrain suspendu : rien n'est compté, rétabli : crédité (AC-3) ; le mois du filleul posé une fois
  (AC-4) ; le filtre « plafond atteint » de la console. Première passe : les sept rouges au démarrage, sur le défaut
  d'index de D-1211-17 (aucun défaut du code de 1211).
- **Pile de STORY-976 + surcouches de 1208 et 1210** (`grp-c`, image runtime, `70b6a09`) saine ; **recette 34/34**
  (`scripts/recette/1211/recette-1211.py`) : six parrainages `VALIDE` d'un parrain crédités dans l'ordre des
  validations, 3, 3, 2 (« plafond atteint »), 0, 0 — 12 au plus ; le contrat repoussé de 8 mois une fois ; le mois du
  filleul posé (02/01 → 02/02/2027), les filleuls sans contrat attendent ; un parrain suspendu : rien compté, rétabli :
  crédité ; cinq faits `paiement.abonnement.prolonge@1` lus sur le bus (clé de la plateforme, enveloppe v1, charge
  du schéma seule) ; cinq traces `ABONNEMENT_PROLONGE` au journal d'audit ; `mes-filleuls` (nommés, sans identifiant
  de filleul ni texte de l'équipe), `mes-mois` (12 sur 12, plafond atteint, 401 sans jeton), `mon-parrain` du filleul
  (mois posé, nouvelle échéance) ; la console (filtre, crédit et pose par ligne, compteur `PLAFOND_ATTEINT`, 422) ;
  cinq tours de veille de plus : rien ne bouge ; index uniques ; aucune dénomination dans le journal ; `/health` 200.
  Journal du service : 0 erreur (niveau 50), aucune réponse 500 (les lignes « error » sont les reprises Kafka d'un
  topic encore inconnu au démarrage, comme en 1208 → 1210).
- **Mutations 64/65 tuées, une équivalente** (D-1211-18) (domaine de la prolongation, cas d'usage, traces, crédits,
  veille, liste, vues, « mes parrainages » ; `mutations-1211.mjs`) : la passe complète en a laissé quatre ; trois sont
  tuées par trois tests de plus (le plafond lu du programme figé, « plafond atteint » de la vue `mes-mois`, l'année de
  la jauge prise au moment), rejouées ; une survivante d'une passe antérieure (la relecture finale après trois essais
  de `ProlongerLeContrat`) était déjà tuée par un test.
- Verrou Docker : 07/12 19:04 → 19:08, 19:23 → 19:30, 19:54 → 19:57, 20:22 → 20:24, rendus par `trap` ; aucun conteneur `grp-c` restant.

**Suite (08/12) :** D-1211-17 retirée (`prospera-paiement-service` #136, `dev` f1a68dd ; correctif d'index de B : #134, `dev` 76ab2f4) ; conformité parrainage verte sur MongoDB 7, tsc et lint verts.

### Ce qui reste ouvert

- **→ B** : la recopie du manifeste `paiement` 1.6.0 au catalogue ; l'index unique partiel du contrat jamais posé
  (D-1211-17), corrigé par B après la fusion. **← B : retirer D-1211-17 après le correctif d'index de B** (C retire la
  tolérance de la conformité quand B annonce sa PR).
- **→ D** : la notification au parrain et au filleul sur `paiement.abonnement.prolonge@1` (demande envoyée, ouverte).
- **→ A** : les écrans FE-178 (« Mes mois gagnés », « Mes filleuls ») et AP-63 (filtre « plafond atteint ») ; le relais
  du BFF de la console (B).
- Les deux questions au PO (un reste sous le plafond est crédité ; l'année civile UTC) : défauts appliqués.

## Hors périmètre

Les notifications (D) ; la licence (B, EPIC-150) ; le relais du BFF de la console (B) ; les écrans (A, FE-178, AP-63) ;
la source du NIF (B).
