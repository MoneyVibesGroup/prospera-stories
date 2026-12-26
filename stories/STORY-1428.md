# STORY-1428 : la mission dit son dossier et sa visite ; la mission médicale et l'avis du médecin-conseil

Status: code (poste 2, 2026-12-26).

**Complexité :** grande. **Épic :** EPIC-215 (expertises) — **Dépôts :** `prospera-sinistres-service`, `prospera-auth-service`.
**Lot :** poste 2. **Dépend de :** 1071, 1363, 1365, 1419 ; tête de pile `MNV-1424` (auth : `MNV-1412`). **Écran :** PRA-114.
**Ancrage :** FR-9, FR-53, FR-61, FR-63, FR-71, FR-179 ; art. 244, 245, 272 du Code CIMA ; AD-3, AD-8, AD-16, AD-26.
**Hors story :** dépôt du fichier du rapport par l'expert (STORY-1427, `ged` : la mission ne garde que `pieceId` et
`versionPiece`), envoi de la convocation par `notification`, portail `relais`, accès `DG`/`DT` par dossier, `paiement`,
`machine/table.ts`, tout écran, tout fichier Docker.

## Ce qui existait

Missions, désignation, acceptation, dépôt, complément, validation, contestation, arbitrage (1071) ; droits (1363). La
mission médicale était refusée (`MISSION_MEDICALE_NON_SERVIE`), aucune visite, aucun dossier rendu (seulement
`dossierId`, jamais vérifié), aucun schéma de réponse publié. Le profil du médecin-conseil ne portait que
`expertises:sante:consulter`, alors que le manifeste lui fait accepter et déposer.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | La mission rend `dossier { numero, assure?, survenuLe }` et la visite (date, lieu) ; le nom ne part dans aucun fait |
| AC-2 | Un dossier inconnu ou hors de la portée de l'agent est refusé ; la mission hors portée est introuvable |
| AC-3 | La visite se programme et se constate ; au médical, 15 jours au moins (`CONVOCATION_TROP_TARDIVE`), et l'échéance de 20 jours du rapport est rendue |
| AC-4 | La mission médicale se crée, sur la même machine ; l'expert médical sans qualification est refusé (`QUALIFICATION_NON_VERIFIEE`) |
| AC-5 | Le médecin-conseil rend un avis (taux, ITT, consolidation, soins, observations, conclusion), versionné, lié à la version du rapport, chiffré en base ; la mission médicale ne se valide pas sans lui |
| AC-6 | Le détail médical n'est lu qu'avec le droit santé (ou santé affectée) ; les autres voient l'existence et la conclusion ; chaque lecture de santé est journalisée |
| AC-7 | Aucun montant au corporel : ni à l'avis, ni au rapport, ni à l'arbitrage |
| AC-8 | Tout passe par `peut()` ; schémas de réponse publiés à l'OpenAPI ; auteurs « Prénom Nom » |

## Contrat

- `GET /api/v1/expertises/missions[/{id}]` : `+dossier {numero, assure?, survenuLe}|null`, `visite {prevueLe, lieu,
  realiseeLe?, victimeAbsente?, programmeeLe, programmeePar}|null`, `visites[]`, et au médical `etapeMedicale`,
  `rapportReglementaireAvant`, `victime {rang, nom?}`, `avisMedical {rendu, conclusion?, renduLe?, renduPar?, detail?}`,
  `santeMasquee?`.
- `POST …/missions/{id}/visite` `{roleExerce, cleIdempotence, versionLue, prevueLe, lieu, moyenDeConvocation?}`.
- `POST …/missions/{id}/visite/constat` `{…, realiseeLe, victimeAbsente?}`.
- `POST …/missions/{id}/avis-medical` `{…, tauxIpp?, ittJours?, consolidationAcquise, consolideeLe?, soinsFuturs?,
  observations, conclusion: RAPPORT_VALIDE|RESERVES|COMPLEMENT_NECESSAIRE}`.
- `POST …/missions` : `+victimeRang?`.
- Collections : `expertises_missions` (`+visites`, `avis`, `victimeRang`), `expertises_journal_sante` (ajout seul).
- Détail médical chiffré par `SINISTRES_TROUSSEAU` (`champs-sensibles`) ; absent : `CHIFFREMENT_INDISPONIBLE`.
- Droits neufs : `expertises:avis:rendre` (MED), `expertises:santeaffectee:consulter` (GEST). Profils 2026.2 : MED
  reçoit aussi `mission:accepter` et `rapport:deposer` ; RESP reçoit `sante:consulter`.
- Aucun fait Kafka neuf, `expertises.mission.changed@1` inchangé.

## Décisions retenues (contestables)

- **D-1428-1** : `expertises` lit le dossier par un port (`common/ports`), adapté par `sinistres` et branché à la
  racine de composition : aucun module n'importe l'autre (AD-3) et le nom n'est ni recopié ni publié.
- **D-1428-2** : les sous-étapes médicales (convocation envoyée, examen réalisé, en analyse) sont **dérivées** de la
  visite et de l'avis (`etapeMedicale`), sans état neuf : le contrat du fait que lit `sinistres` ne change pas.
- **D-1428-3** : la table des missions passe en `2026.2` (le médical est servi) ; les missions créées gardent leur table.
- **D-1428-4** : le médecin-conseil voit toutes les missions médicales de l'organisation (avec `avis:rendre`), et les
  siennes.
- **D-1428-5** : la conclusion autorisée aux autres porte sur le rapport, jamais sur l'état de la victime.
- **D-1428-6** : sans droit santé sur une mission médicale, l'objet, les points, les éléments, les motifs et la victime
  sont masqués ; les identifiants de pièce restent (AD-8).
- **D-1428-7** : expert médical qualifié : un diplôme, une inscription, ou 5 ans d'activité (art. 272).

## Questions au PO

- **Q-PO-1428-1** : quelle conclusion le reste du dossier voit-il ? *Défaut appliqué : les trois valeurs sur le rapport.*
- **Q-PO-1428-2** : le gestionnaire affecté lit-il le détail de l'avis (taux, ITT) ? *Défaut appliqué : oui (AD-8, FR-63).*
- **Q-PO-1428-3** : un avis est-il exigé pour valider une mission médicale ? *Défaut appliqué : oui.*

## Livraison (poste 2)

PR **sinistres #72** (`MNV-1428`, tête `53f607a`, base `MNV-1424`) et **auth #110** (`MNV-1428`, tête `6a07719`, base `MNV-1412`). Non fusionnées.

**Prouvé sans Docker** (MongoDB local en réplica set, Kafka doublé hors dépôt) : `tsc` 0, lint 0, build ; suite
unitaire 3 497 verts et 1 sauté (référence 3 481 et 1) ; e2e 133 verts (référence 132) ; un test par règle avec sa
contre-preuve ; mutations rouges (dont « avis d'un ancien rapport » et « qualification ») ; auth : suites des droits
vertes, attributions antérieures gelées par leur empreinte.

**Écarts :** les libellés d'objet et de points d'une mission médicale sont masqués mais non chiffrés (seul le détail de
l'avis l'est) ; l'accès `DG`/`DT` dossier par dossier (AD-8) n'est pas fait ; les pièces médicales se lisent par `ged`
(STORY-1426, 1427), pas par ce module.

**Reste à prouver sur le poste 1 :** `docker compose up` avec `SINISTRES_TROUSSEAU`, e2e sur la pile réelle, suites
Kafka, rebase, `/moi/droits` réel avec les profils d'auth, régénération des types de `prospera-app`.
