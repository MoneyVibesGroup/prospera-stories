# STORY-1210 : Le parrainage validé — premier versement payé et 30 jours sans remboursement

Status: done (2026-12-07, groupe C, lot 8, n° 22 du plan ; prospera-paiement-service #132, `dev` `a9b95fc`) — fiche
écrite juste avant le code (story neuve du plan), d'après le plan du lot 8 (§3, ligne 22 ; §3.3, D-L8-13 → 15), la
demande de A « → C (30/11, bloc FE-173 → FE-178 + AP-63) » (journal de A, points 1 → 3), les écrans FE-178 (« Mes
filleuls », « Mon propre parrain ») et AP-63 (la liste de tous les parrainages, « Annuler un parrainage »), et ce que
STORY-1209 a laissé (« Pour STORY-1210 »).

**Service :** `prospera-paiement-service` (tenu par B ; C y tient `src/modules/parrainage` et `src/domain/parrainage`,
D-L8-13, §1.2) · **Points :** 8 · **Epic :** EPIC-282 (le parrainage entre cabinets)
**Dépend de :** STORY-1209 (le parrainage `EN_ATTENTE`, programme figé, `rattacheLe` ; paiement #131, `dev` `ca06a94`) ;
STORY-278 de B (le fait `paiement.abonnement.echeance.encaissee`).
**Débloque :** STORY-1211 (la prolongation lit les parrainages `VALIDE` et le mois acquis du filleul) ; FE-178 (le statut
et la phrase de chaque filleul) et AP-63 (la liste, les chiffres de tête, « Annuler »).

---

## Pourquoi

« Un parrainage n'est jamais validé à la création du compte » (FE-178, AC-2 ; AP-63, AC-5) : il l'est quand le filleul
a payé sa première échéance et l'a gardée trente jours (le délai du programme figé). Ce que le code connaît d'un
remboursement est un avoir qui annule la première facture, ou un contrat résilié (D-L8-15) ; un remboursement fait hors
de Prospera devient une annulation motivée de l'équipe commerciale, avant la validation.

## Ce qui est attendu (AC-1 → AC-7)

| AC | Critère |
|---|---|
| AC-1 | **Le premier paiement du filleul se lit sur le fait** `paiement.abonnement.echeance.encaissee` (le premier, par cabinet) ; il date le parrainage et fixe sa validation prévue : paiement + `delaiAvantValidationJours` du programme figé. |
| AC-2 | **À l'échéance**, si aucun avoir n'annule la première échéance, qu'elle reste soldée et que son contrat n'est pas résilié, le parrainage passe à `VALIDE` ; sinon à `ANNULE`, **motif nommé**. **Jamais validé à la création du compte**, ni sans premier paiement. |
| AC-3 | **Un rattachement fait après le premier encaissement s'annule** (course de D-1209-5), motif nommé. |
| AC-4 | **Un planificateur rejoué ne valide jamais deux fois** : `EN_ATTENTE` → `VALIDE` ou `ANNULE` une seule fois, même avec deux instances, même contre une annulation de l'équipe au même instant. |
| AC-5 | **L'équipe commerciale annule un parrainage en attente**, motif obligatoire, tracé (qui, quand, pourquoi) ; un parrainage validé ne s'annule plus (`PARRAINAGE_DEJA_VALIDE`) ; l'annulation entre dans la piste des gestes. |
| AC-6 | **La console lit tous les parrainages** (AP-63) : filtres par statut, recherche par cabinet ou par code, chiffres de tête ; le cabinet filleul lit son statut, sa date de validation prévue et son mois offert (`GET mon-parrain`). |
| AC-7 | **Le filleul reçoit son mois offert à son premier paiement** : le mois est acquis au premier paiement (D-1210-10). |

## Décisions du groupe C avant le code (2026-12-06) — D-1210-1 → 13

- **D-1210-1 — Où, et ce qui est commun.** Domaine pur `src/domain/parrainage/validation.ts` (échéance, décision à
  l'échéance, motifs, refus de l'annulation). Module `src/modules/parrainage` : le consommateur du premier paiement, sa
  projection `parrainage_premiers_paiements`, le service des validations, la veille des validations, deux routes de plus
  sur le contrôleur de la console. **Deux fichiers communs, tous deux des inventaires fermés des gardes de B** :
  `src/application/ecriture-argent/ecriture-argent.invariant.spec.ts` (la liste `PORTEURS_DE_MINUTERIE` gagne
  `modules/parrainage/veille-des-validations.service.ts`, D-1210-11) et `src/kafka/consommateurs-supervises.invariant.spec.ts`
  (la liste des consommateurs gagne `premiers-paiements-consumer.bootstrap.ts`, douze au lieu de onze). Annoncés dans
  « ⚠ Communs », PR rebasée sur `origin/dev` juste avant la fusion, message à B. `app.module.ts` et `configuration.ts` ne
  bougent pas (le groupe Kafka se lit par `ConfigService`, comme l'intervalle de la veille des codes). Aucun fait publié,
  aucun schéma d'événement, aucun manifeste, aucune migration (une collection neuve, index posés au démarrage) : **rien à
  recopier au catalogue**.
- **D-1210-2 — Le premier paiement se lit sur le fait, et pourquoi.** Relevé du 06/12 : `paiement.abonnement.echeance.encaissee`
  est produit par `paiement` lui-même (STORY-278, `faitsDEcheanceEncaissee`), dans la transaction de l'encaissement qui
  **solde** une échéance d'abonnement (`estSoldee`, le restant certain), enveloppe `{ schemaVersion: 1, eventId, orgId (la
  plateforme), occurredAt }`, charge `{ abonnementId, organisationAbonnee, modules, periodicite, creanceId, echeanceLe,
  montantMineur, devise }`, clé Kafka de la plateforme (un seul ordre pour tous les contrats). C'est le seul endroit où la
  **date** du solde existe : une créance ne garde pas de date de solde (`clotureeLe` est une clôture manuelle), et la
  recalculer depuis les encaissements referait les règles de B (validations, contre-passations). **Retenu** : un
  consommateur du dossier `parrainage` (groupe `paiement-parrainage`, `KAFKA_PARRAINAGE_GROUP_ID`, `fromBeginning`) qui
  écrit **le premier paiement de chaque cabinet**, qu'il ait un parrainage ou non : `{ organisationId (unique), payeLe
  (occurredAt), abonnementId, creanceId, echeanceLe, eventId }`. Le premier arrivé reste (index unique, la partition unique
  garde l'ordre) ; un rejeu retombe sur l'index sans rien écrire ; un fait d'une autre organisation que la plateforme, ou
  sans ses identifiants, est ignoré (journalisé). Les créances et soldes restent lus par les portes de B
  (`CreancesProjetees`, `SoldesDeCreances`, invariant de STORY-251), jamais par leur modèle.
- **D-1210-3 — Le constat du premier paiement sur le parrainage.** Un parrainage `EN_ATTENTE` sans premier paiement reçoit
  `premierPaiement { payeLe, abonnementId, creanceId }` et `validationPrevueLe = payeLe + delaiAvantValidationJours` (jours
  de 24 h, en UTC) — par le consommateur quand le parrainage existe déjà, par la veille sinon (un parrainage rattaché
  après le fait, ou un constat perdu). Écriture conditionnelle : `statut: EN_ATTENTE` et pas encore de premier paiement.
- **D-1210-4 — Rattaché après le premier paiement : annulé tout de suite** (D-1209-5). `rattacheLe > payeLe` ⇒ `ANNULE`,
  motif `RATTACHE_APRES_LE_PREMIER_PAIEMENT`, au constat, sans attendre J+30. À la même milliseconde, le rattachement
  compte comme antérieur (sa lecture du premier paiement l'a précédé).
- **D-1210-5 — À l'échéance (maintenant ≥ `validationPrevueLe`), trois questions, dans cet ordre**, lues par les portes
  de B : (1) le contrat de la première échéance (`abonnementId`) est `RESILIE` ⇒ `ANNULE`, `CONTRAT_RESILIE` ; (2) le solde
  décomposé de la première échéance (`CreancesProjetees.lire` chez la plateforme, puis `SoldesDeCreances.decomposer`) dit
  des avoirs au moins égaux au montant d'origine ⇒ `ANNULE`, `PREMIERE_FACTURE_ANNULEE_PAR_AVOIR` ; (3) elle n'est plus
  soldée (`estSoldee` faux : un versement contre-passé) ⇒ `ANNULE`, `PREMIER_PAIEMENT_CONTRE_PASSE` ; sinon `VALIDE`. Le
  contrat ou la créance introuvables : aucune décision (journalisé, repris au tour suivant) — jamais validé sur une preuve
  absente. **Relevés du 06/12** : aucun cas d'usage ne résilie encore un contrat (le statut `RESILIE` existe dans le
  domaine, la veille des échéances le respecte) — le statut est lu tel quel à l'échéance ; aucun avoir ne vise encore une
  échéance d'abonnement (`facturation.avoir.emis@1`, producteur `prospera-ventes-service`, réduit la Créance
  `(FACTURE, factureId)` ; l'avoir d'honoraires, la `HONORAIRE`) — la règle lit le cumul d'avoirs du solde décomposé, où
  qu'il vienne, et ne consomme pas le topic elle-même (B le consomme déjà, registre des avoirs) : le jour où l'abonnement
  aura sa facture et ses avoirs, rien ne change ici. Un avoir **partiel** n'annule pas (voir la question).
- **D-1210-6 — Les transitions, une seule fois.** `EN_ATTENTE` → `VALIDE` (`valideLe`) ou → `ANNULE` (`annulation { le,
  motif, commentaire?, par? }`), par une écriture conditionnelle sur `statut: EN_ATTENTE` : un planificateur rejoué, deux
  instances, l'équipe et la veille au même instant — une seule transition passe, l'autre ne modifie rien. `VALIDE` et
  `ANNULE` sont terminaux. La garde « ajout seul » du module s'ouvre **pour ce seul service** : seul
  `validations-de-parrainage.service.ts` écrit autre chose qu'une création, par `updateOne` uniquement, et chacun de ses
  filtres porte `statut: 'EN_ATTENTE'` ; le service des rattachements garde sa création unique (condition 2 de B,
  D-1209-14) ; codes et programmes restent en ajout seul.
- **D-1210-7 — L'annulation par l'équipe.** `POST /v1/parrainage/parrainages/{id}/annulation { motif }` (surface de la
  plateforme, `parrainage:gerer`, motif de 3 à 500 caractères) : tant que le parrainage est `EN_ATTENTE` (avant comme après
  le premier paiement : « avant J+30 » veut dire avant la validation). Réponse 200, le parrainage vu de la console.
  Refus : 409 `PARRAINAGE_DEJA_VALIDE`, 409 `PARRAINAGE_DEJA_ANNULE`, 404 `PARRAINAGE_INTROUVABLE` (identifiant inconnu ou
  mal formé), 422 `ANNULATION_INVALIDE` (motif). Motif nommé `ANNULE_PAR_L_EQUIPE`, le texte de l'équipe en
  `commentaire`, l'utilisateur du jeton en `par`. La piste des gestes gagne `PARRAINAGE_ANNULE` (les annulations de
  l'équipe ; les annulations automatiques sont des constats, lisibles dans la liste, pas des gestes).
- **D-1210-8 — La liste de la console** (AP-63) : `GET /v1/parrainage/parrainages?statut=&q=&limite=&depuis=` : une ligne
  par parrainage, `{ id, parrain { organisationId, denomination, code }, filleul { organisationId, denomination }, statut,
  origine, rattacheLe, rattachePar, motif, programme, premierPaiementLe, validationPrevueLe, valideLe, annulation }`, du
  plus récent rattachement au plus ancien ; `limite` 1 → 200 (50 par défaut), `depuis` ≥ 0 ; `q` : le début d'un code
  (normalisé) ou un morceau du nom d'un cabinet, parrain ou filleul (insensible à la casse, échappé, 500 cabinets au
  plus) ; `nombreTotal` du filtre et `compteurs { EN_ATTENTE, VALIDE, ANNULE }` de toute la collection (les chiffres de
  tête ; « validés ce mois » se lit sur `valideLe`). Statut inconnu : 422 `FILTRE_INVALIDE`. Le filtre « plafond atteint »
  et les mois crédités : 1211.
- **D-1210-9 — Côté cabinet, additif.** La vue du parrainage (`GET mon-parrain`, et la réponse de `POST rattachement`)
  gagne `premierPaiementLe`, `validationPrevueLe`, `valideLe`, `annulation { le, motif }` (le motif nommé ; le texte de
  l'équipe reste dans la console) et `moisOffertAuFilleul { mois, acquisLe }` ou `null`. Rien n'est retiré.
- **D-1210-10 — Le mois offert au filleul est acquis à son premier paiement** (AC-7) : `moisOffertAuFilleul` = le
  `moisOffertsAuFilleul` du programme figé, acquis à `payeLe`, tant que le parrainage n'est pas annulé. **Sa pose sur le
  contrat** (la prochaine échéance repoussée d'autant) passe par le **seul** cas d'usage de prolongation que 1211 écrit
  dans `application/abonnements` (D-L8-13 : « la seule écriture sur un contrat passe par un cas d'usage des
  abonnements », un fichier commun annoncé une fois, pour le parrain et pour le filleul). Un parrainage annulé avant la
  pose la perd (défaut de la question 3 de FE-178 : un filleul remboursé ne garde pas son mois). Écrit pour 1211.
- **D-1210-11 — La veille des validations, une minuterie inscrite** (`PARRAINAGE_VALIDATION_INTERVALLE_MS`, 60 s par
  défaut, `0` l'arrête ; lots de 100, vingt au plus par tour, un tour jamais doublé) : (1) les constats manqués (parrainage
  `EN_ATTENTE` sans premier paiement dont le filleul a le sien) ; (2) les échus (`EN_ATTENTE`, `validationPrevueLe` ≤
  maintenant, index `{ statut, validationPrevueLe }`). Inscrite à `PORTEURS_DE_MINUTERIE` : elle choisit les lignes échues
  et délègue ; l'échéance vit en base (écrite au constat), rien en mémoire ; un tour perdu ne coûte que de la latence ;
  elle n'écrit aucun fait d'argent (le crédit de mois est 1211, par les abonnements).
- **D-1210-12 — Jamais validé sans preuve.** La décision du domaine rend « attendre » sans premier paiement, avant
  l'échéance, ou sur un statut terminal ; la création (1209) écrit toujours `EN_ATTENTE`.
- **D-1210-13 — Hors de 1210** : la prolongation (parrain et filleul), le plafond, « plafond atteint », les filleuls et
  les mois du parrain (1211) ; les notifications (1211, → D) ; la reprise d'un parrainage annulé (AP-63, question 3 :
  défaut non, aucune route) ; le relais du BFF de la console (B).

### Décisions prises à la livraison — D-1210-14 → 16

- **D-1210-14 — La condition de B : le consommateur est idempotent au rejeu complet du sujet** (réponse de B du 06/12,
  sans objection aux deux fichiers communs). Le groupe `paiement-parrainage` lit depuis le début : rejouer tout
  `paiement.abonnement.echeance.encaissee` ne change ni **la date du premier paiement** d'un cabinet (la plus ancienne
  reste : la projection est créée une fois, index unique, et ne se remplace que par un fait **plus ancien**, écriture
  conditionnée par `payeLe: { $gt: … }`), ni **un parrainage tranché** (le constat et les transitions sont conditionnés
  par `statut: EN_ATTENTE`). Tenu par un test unitaire (le sujet rejoué deux fois après la validation : parrainages et
  projection identiques à l'octet), par la conformité sur MongoDB réel (dix faits concurrents dans le désordre, rejoués :
  une ligne, la date la plus ancienne ; un parrainage `VALIDE` inchangé après cinq rejeux) et par la recette (le même fait
  et un fait plus récent produits sur le bus : rien ne bouge). Une garde du module vérifie que la seule mise à jour de la
  projection porte ce filtre.
- **D-1210-15 — La forme d'une ligne de la console** (précise D-1210-8) : la vue de la console du parrainage (1209 :
  `code`, `parrain { denomination }`, `filleulOrganisationId`, `parrainOrganisationId`, `rattachePar`, `motif`, statut,
  programme…) gagne `id`, l'annulation entière (`commentaire`, `par`) et `filleul { organisationId, denomination }` ; la
  réponse de l'annulation est cette même ligne.
- **D-1210-16 — Une veille sans progrès ne relit pas son lot** : un lot d'échus dont aucun n'a pu être jugé (preuves
  absentes, D-1210-5) arrête l'étape du tour ; il est repris au tour suivant.

### Questions au PO (choix par défaut retenu)

- **❓ Un avoir partiel sur la première échéance annule-t-il le parrainage ?** **Défaut : non** — seul un avoir qui
  annule toute la première échéance (« un avoir qui annule la première facture », D-L8-15) l'annule ; un avoir partiel
  est un geste commercial. L'autre choix : tout avoir annule.

## Routes (paiement, sous `/api/v1`)

| Route | Porte | Réponse |
|---|---|---|
| `GET /parrainage/parrainages` | surface plateforme, `parrainage:gerer` | `{ parrainages, nombreTotal, compteurs }` ; 422 `FILTRE_INVALIDE` |
| `POST /parrainage/parrainages/{id}/annulation` | surface plateforme, `parrainage:gerer` | 200, le parrainage ; 409 `PARRAINAGE_DEJA_VALIDE`, 409 `PARRAINAGE_DEJA_ANNULE`, 404 `PARRAINAGE_INTROUVABLE`, 422 `ANNULATION_INVALIDE` |
| `GET /parrainage/mon-parrain` (1209) | inchangée | la vue du parrainage gagne les champs de D-1210-9 |
| `GET /parrainage/gestes` (1209) | inchangée | gagne `PARRAINAGE_ANNULE` |

Motifs d'annulation nommés : `RATTACHE_APRES_LE_PREMIER_PAIEMENT`, `CONTRAT_RESILIE`, `PREMIERE_FACTURE_ANNULEE_PAR_AVOIR`,
`PREMIER_PAIEMENT_CONTRE_PASSE`, `ANNULE_PAR_L_EQUIPE`. Codes dans les seules notes de conception : A les traduit en phrases.

## Livraison (2026-12-07) — groupe C, lot 8, n° 22 du plan

**Code :** `prospera-paiement-service` **#132**, fusionnée en rebase, `dev` **`a9b95fc`** (arbre identique au commit poussé
`e6960e5`, sur `ca06a94`). Annonce avant le code : docs #1294 (`main` `222e254`). Fichiers communs : les deux annoncés
(`ecriture-argent.invariant.spec.ts`, `consommateurs-supervises.invariant.spec.ts`), rien d'autre ; B prévenu avant le
code (pas d'objection, une condition : D-1210-14), SHA envoyé à la fusion. Aucun fait publié, aucun manifeste : rien à
recopier.

### Preuves

- **Node 24** (image `verification`, archive du commit) : suite unitaire complète **371 suites, 5 221 tests (5 219 passés, 2
  ignorés d'origine)** sur `3aedf10` ; parrainage, invariants (gate, surfaces, créances, écriture d'argent, consommateurs
  supervisés, aucun remboursement) : **645/645** sur `3aedf10` et sur `15c37bc` (= l'arbre fusionné ; entre les deux, la
  recette et un test) ; `tsc`, lint des fichiers touchés, `npm run build` : 0.
- **Conformité sur MongoDB 7 réel** (`test/parrainage.conformite-spec.ts`) **15/15**, dont les six de 1210 : index unique
  du premier paiement et index des échus ; dix faits concurrents dans le désordre, rejoués : une ligne, la date la plus
  ancienne ; un parrainage `VALIDE` inchangé après cinq rejeux ; cinq veilles et l'équipe au même instant : une seule
  transition ; un rattachement postérieur au fait trouvé par `$lookup` et annulé ; la liste (compteurs, filtre, nom, code).
- **Pile de STORY-976 + surcouches de 1208 et 1210** (`grp-c`, image runtime) saine ; **recette 37/37**
  (`scripts/recette/1210/recette-1210.py`) : quatre filleuls rattachés avant tout paiement restent `EN_ATTENTE` ; le fait
  produit sur le bus date le premier paiement ; payé il y a 31 jours, échéance soldée, contrat actif : `VALIDE`, validation
  prévue = paiement + 30 j, mois offert acquis ; contrat résilié : `ANNULE` `CONTRAT_RESILIE`, le mois perdu ; payé hier :
  daté, « sera validé le … » ; un rattachement fait après le fait : `RATTACHE_APRES_LE_PREMIER_PAIEMENT` ; le même fait
  rejoué et un fait plus récent : rien ne bouge (condition de B) ; l'annulation de l'équipe (404 hors plateforme, 403, 422,
  400, 404 inconnu, 200 tracé, 409 déjà annulé, 409 déjà validé ; le filleul ne lit que le motif nommé ; la piste) ; la
  liste (nom, code, filtre, compteurs, 422, 403) ; index unique ; validé une seule fois malgré des dizaines de tours ; aucune
  dénomination dans le journal ; `/health` 200. Journal du service : 0 erreur (niveau 50), aucune réponse 500 (les lignes
  « error » sont les reprises Kafka d'un topic encore inconnu au démarrage, comme en 1208 et 1209). Première passe : 29/37,
  un défaut **de la recette** (rattachement daté d'aujourd'hui, paiement semé il y a 31 jours : annulé à raison, D-1210-4) ;
  corrigé en antidatant le rattachement semé.
- **Mutations 68/68 tuées** (domaine, validations, veille, liste, vues, piste ; `mutations-1210.mjs`) ; la seule
  survivante de la première passe (le retour anticipé « attendre » avant l'échéance) est tuée par un test de plus : rien
  n'est lu avant l'échéance.
- Verrou Docker : 06/12 22:38 → 07/12 00:00 (la suite complète a tourné sous Node 24 une heure, poste chargé par les
  mutations), puis 07/12 17:59 → 18:04, rendus par `trap` ; aucun conteneur `grp-c` restant.

### Pour STORY-1211

- Les parrainages `VALIDE` (avec `valideLe`) attendent leur crédit : 1211 marque le crédit appliqué (ou « plafond
  atteint ») ; l'écriture reste celle d'un seul service, conditionnée par le statut ; la garde du module
  (`parrainage.invariant.spec.ts`) nomme l'écrivain des transitions et se rouvre pour lui.
- Le mois offert au filleul est acquis à son premier paiement (`moisOffertAuFilleul`, D-1210-10) ; sa pose sur le contrat
  passe par le même cas d'usage de prolongation que celle du parrain (`application/abonnements`, fichier commun) ; un
  parrainage annulé avant la pose la perd.
- Le filtre « plafond atteint » et les mois crédités de la liste de la console ; « Mes filleuls » du parrain.

### Ce qui reste ouvert

- La question au PO sur l'avoir partiel (défaut appliqué : il n'annule pas).
- Aucun cas d'usage ne résilie encore un contrat, aucun avoir ne vise encore une échéance d'abonnement : les deux règles
  lisent l'état tel quel et sont prêtes pour ce jour-là.
- Le relais du BFF de la console (B, demande de A du 30/11).

## Hors périmètre

La prolongation et le plafond (1211) ; les notifications (1211, → D) ; les écrans (A, FE-178, AP-63) ; le relais du BFF
de la console (B, demande de A du 30/11) ; la source du NIF (B).
