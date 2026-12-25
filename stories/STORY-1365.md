# STORY-1365 : les victimes non conductrices (conducteur, passager, piéton)

Status: code (poste 2) — fiche et contrat écrits le 2026-12-25 **avant le code** (docs #1959) ; code rendu le 2026-12-25 : sinistres PR **#58** (`MNV-1365`, tête `fe7acd8`, base `MNV-1381`), non fusionnée.

**Complexité :** moyenne (une donnée neuve au dossier et des gardes sur trois chemins existants)

**Épic :** EPIC-212 / EPIC-216. **Dépôt :** `prospera-sinistres-service`. Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** poste 2, lot 10, PR empilée sur `MNV-1381`. **Dépend de :** 1001 (garantie), 1290, 1293 (offre), 1362 (droits), 1381 (tête de pile).
**Ancrage :** FR-267 (amendement du 25/12 §2), FR-41, FR-54, FR-70, FR-121 ; art. 210, 227, 228, 237 du Code CIMA ; AD-8, AD-26.

---

## Pourquoi

Au corporel automobile, la responsabilité se juge par victime. Le passager ou le piéton est indemnisé même s'il est fautif, et les exceptions de garantie (suspension, déchéance, exclusion) ne lui sont pas opposables : la compagnie paie, puis réclame à son assuré. Aujourd'hui rien ne le sait : la déclaration porte `victime` en texte libre et `REFUS_DE_GARANTIE` est offert sans regarder.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Chaque victime d'un dossier corporel automobile est enregistrée avec sa qualité (conducteur, passager, piéton), son auteur et sa date ; une correction s'ajoute à son historique | tests, e2e |
| AC-2 | Avec une victime non conductrice, `REFUS_DE_GARANTIE` est refusé avec sa phrase, et les transitions 4, 13 et 24 aussi ; sans qualité enregistrée, le refus est refusé et demande la qualité | tests, e2e, mutations |
| AC-3 | Le conducteur reste soumis aux motifs : un dossier dont les victimes sont toutes conductrices se refuse et se réduit | tests |
| AC-4 | Baisser le montant (validation 10a, offre) d'un dossier corporel automobile exige de dire pourquoi ; pour une victime non conductrice, un motif de garantie est refusé, et la faute aussi sauf dommage volontaire | tests, mutations |
| AC-5 | Le dossier porte la réserve « recours contre l'assuré à examiner » quand une victime non conductrice et un motif de garantie coexistent ; la fiche de décision le dit | tests, mutations |
| AC-6 | La vue du dossier porte une phrase claire ; le nom de la victime et le motif du dommage volontaire suivent le masque de santé | tests |
| AC-7 | Un dossier de dommages aux biens ou de matériel n'est pas concerné | tests |

## Décisions retenues par défaut (contestables)

- **D-1365-1 : les victimes sont une liste du dossier** (`victimes`, rang 1, 2…), saisie par une route à part : un accident en blesse souvent plusieurs, la déclaration n'en porte qu'une en texte libre.
- **D-1365-2 : droits.** Aucun droit neuf : saisir et corriger demandent `sinistres:dossier:instruire` ; retirer la protection (un passager devient conducteur) ou constater un dommage volontaire demandent en plus `sinistres:garantie:decider` et un motif de 10 caractères.
- **D-1365-3 : « corporel automobile »** = type `AUTO_CORPOREL`, ou volet corporel de la branche automobile.
- **D-1365-4 : un dossier mêlé** (conducteur et passager) ne se refuse pas : le refus atteindrait le passager.
- **D-1365-5 : le refus exige la qualité.** Corporel automobile sans aucune victime qualifiée : refus fermé, on la demande d'abord.
- **D-1365-6 : la réduction.** Quand le montant validé ou proposé est inférieur au montant évalué ou validé, `causeDeLaReduction` est exigée : faute de la victime, suspension, déchéance, exclusion, préjudice pas encore établi, autre raison. L'offre peut désigner la victime (`victimeRang`) ; sans désignation, la protection vaut dès qu'une victime est non conductrice.
- **D-1365-7 : la réserve se déduit** à chaque écriture : victime non conductrice, et une décision de garantie autre qu'« acquise » ou un point bloquant de la recevabilité. Elle disparaît avec son motif.
- **D-1365-8 : la faute, donnée et garde.** Le barème corporel n'est pas codé : la vue porte `fauteOpposable` par victime (conducteur : oui ; autres : seulement si le dommage est volontaire), que le barème lira.
- **D-1365-9 : un dommage volontaire** ne rend pas la garantie opposable (art. 210) ; il permet de réduire pour faute, et, si toutes les victimes non conductrices l'ont voulu, de refuser.
- **D-1365-10 : défaut trouvé et corrigé :** `DECISION_GARANTIE`, exigée par les transitions 4, 13 et 24, n'était posée par personne : aucun refus ne passait jamais. La décision `REFUS_DE_GARANTIE` la pose, toute autre décision la retire.

## Questions au PO (défaut appliqué)

- **Q-PO-1365-1 : aucun contrat du tout chez la compagnie (véhicule non assuré chez elle) : le refus reste-t-il fermé au passager ?** Défaut : oui, fermé.
- **Q-PO-1365-2 : dossier mêlé conducteur et passager : comment refuser le seul conducteur ?** Défaut : pas dans ce dossier ; on réduit ou on ouvre un dossier à part.
- **Q-PO-1365-3 : l'accueil saisit-il la qualité à la déclaration ?** Défaut : non, c'est un acte d'instruction.
- **Q-PO-1365-4 : la confirmation de fraude (transition 38) reste-t-elle ouverte contre un passager ?** Défaut : oui, la fraude n'est pas un motif de garantie ; son examen vise la personne.

## Contrat

- `POST /api/v1/sinistres/dossiers/{id}/victimes` : `roleExerce`, `versionLue`, `cleIdempotence`, `rang?` (correction), `qualite` (`CONDUCTEUR` | `PASSAGER` | `PIETON`), `nom?`, `dommageVolontaire?`, `motif?`. Refus : `DOSSIER_NON_CONCERNE`, `DOSSIER_CLOS`, `VICTIME_INCONNUE`, `MOTIF_ECRIT`, `DROIT_INSUFFISANT`, `ETAT_PERIME`, `CLE_REUTILISEE`.
- Vue du dossier : `victimes[]` (`rang`, `qualite`, `libelle`, `nom?`, `dommageVolontaire`, `fauteOpposable`, `phrase`, `par`, `roleExerce`, `le`, `historique`), `protectionDesVictimes?` (`phrase`).
- Garantie et transitions 4, 13, 24 : `409 REFUS_INOPPOSABLE_A_LA_VICTIME`, `409 QUALITE_DE_VICTIME_ABSENTE`.
- Validation (10a) et `POST :id/offre` : `causeDeLaReduction?` (l'offre : `victimeRang?`) ; `400 CAUSE_DE_LA_REDUCTION_ABSENTE`, `409 REDUCTION_INOPPOSABLE_A_LA_VICTIME`.
- Réserve neuve : `RECOURS_CONTRE_L_ASSURE_A_EXAMINER`. Fiche de décision : vigilance du même code.
- Mongo : champ `victimes` du dossier ; aucun index, aucune collection, aucun fait.

## Hors story

Barème corporel (FR-70), courrier de recours, écran `prospera-app`, `auth-service`, `assurance-service`, paiement, table des transitions.

---

## Livraison (poste 2)

**Prouvé (sans Docker, `mongod` 7.0.14 local en jeu de répliques arrêté ensuite, Kafka doublé hors dépôt) :**

- au départ, sur `MNV-1381` : 137 suites, 2 889 tests verts, 1 sauté ;
- à la fin : 138 suites, **2 920 tests verts, 1 sauté** (`--maxWorkers=2`) ; e2e **80/80** (14 suites) ; les tests de la story jouent aussi sur le vrai MongoDB ;
- **44 mutations sur 44 rouges** ;
- `tsc` 0, lint 0, `nest build`.

**Ajouts aux décisions**

- **D-1365-11 : l'envoi (10b) rejuge** la validation et l'offre : une victime qualifiée ou corrigée après coup bloque l'envoi d'un montant baissé. La cause est gardée sur la décision et sur l'offre.
- **D-1365-12 : le motif et le nom d'une victime** ne vont ni dans la piste d'audit ni dans un fait ; ils suivent le masque de santé.

**Écarts**

- L'évaluation (montant arrêté) n'est pas gardée : sans barème corporel, il n'y a pas de montant de départ contre lequel juger une baisse.
- La cause d'une baisse est déclarée par l'agent : « autre raison » passe, sous son motif écrit et son nom.
- Les transitions 4, 13 et 24 restent listées dans « transitions possibles » ; elles sont refusées avec leur phrase. L'écran (PRA) montre `protectionDesVictimes.phrase`.
- L'auteur est gardé par identifiant et rôle, comme la décision de garantie.
- Aucune victime n'apparaît sur la fiche d'appel ni au dossier CRCA.

**Reste au poste 1 :** rebase de la pile (`dossiers.service.ts`) ; `docker compose up` du service ; e2e/banc sur la pile ; suites Kafka et de câblage sans doublure ; les dossiers corporels automobiles déjà en cours devront recevoir la qualité de leurs victimes avant un refus, et une validation baissée d'avant devra être refaite avant l'envoi de l'offre.
