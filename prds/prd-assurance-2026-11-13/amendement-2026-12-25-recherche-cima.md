# Amendement du 2026-12-25 — les apports de la recherche CIMA et du terrain

**Statut : ✅ VALIDÉ par le PO le 2026-12-25** (« ajoute cela pour que cela soit pris en compte »). Il s'applique à `prd.md` : en cas d'écart, **cet amendement fait foi**. Le reste du PRD n'est pas réécrit.

**Source :** la note « Architecture des modules sinistres » du 25/12/2026, §1 bis (recherche), dont les marques `[S n]` sont reprises ici. Le Code a été lu dans son édition de 2018 : les articles non touchés par les règlements cités sont à revérifier (revue juridique, FR-24).

---

## 1. Délais de l'indemnisation des victimes (règlement CIMA 004/2021) — modifie FR-14, FR-85, FR-141, annexe D

Le règlement n° 004/CIMA/PCMA/PCE/2021 (signé le 09/02/2022) [S1] modifie les art. 230, 231, 236 et 256.

| Règle (corporel automobile) | Ancienne version (`2026.1`), gardée | Nouvelle version datée |
|---|---|---|
| Offre à la victime (art. 231) | 12 mois après l'accident | **6 mois**, à la victime dont la consolidation est constatée par un expert |
| Offre en cas de décès (art. 231) | 8 mois après le décès | **1 mois après réception de toutes les pièces, et au plus 6 mois** après le décès |
| Offre provisionnelle (art. 231) | consolidation inconnue à 6 mois | quand l'assureur n'est pas informé de la consolidation (terme : 6 mois) |
| Offre définitive (art. 231) | 6 mois après information de la consolidation | **2 mois** |
| Réponse à une demande motivée (art. 231) | 30 jours | **15 jours** |
| Paiement après le délai de dénonciation (art. 236) | 1 mois | **15 jours** |
| Transmission du procès-verbal aux assureurs (art. 230) | 3 mois | **2 mois** |

La pénalité de 5 % par mois (art. 233 et 236) et la dénonciation en 15 jours (art. 235) ne changent pas.

- **La version précédente reste** : un sinistre survenu avant la date d'effet garde ses anciennes échéances (AD-12, FR-14).
- **La date d'effet est un paramètre**, marqué « **à confirmer par un juriste** » (**J-47**). Défaut appliqué : **01/08/2023** (seule date trouvée, presse [S10] ; le texte dit « le premier jour du mois suivant la publication »).
- **Prescription de l'action en responsabilité (art. 256)** : 5 ans, **10 ans** quand la consolidation est longue ou pour les ayants droit ; à appliquer quand la prescription est calculée (**J-48**).
- **Correction** : le paiement tardif relève de l'**art. 236** et la dénonciation de l'**art. 235** ; les références « art. 235 » portées au paiement dans FR-141 se lisent « art. 236 ».
- L'alerte d'une échéance réglementaire courte (15 jours) ne peut pas partir 45 jours avant : chaque ligne porte son propre seuil.

## 2. Les victimes non conductrices et l'inopposabilité — nouveau **FR-267**, précise FR-41, FR-54, FR-70, FR-121

- **FR-267.1** — Au corporel automobile, la responsabilité se juge **par victime**. Une victime **non conductrice** (passager, piéton) est indemnisée **même fautive**, sauf recherche volontaire du dommage (art. 228). La faute du **conducteur** limite ou exclut sa propre indemnisation (art. 227) ; circonstances indéterminées : moitié.
- **FR-267.2** — La suspension de garantie, la déchéance et les exclusions **ne sont pas opposables à la victime** (art. 210, 237) : un tel motif ne permet ni de refuser le dossier ni de réduire l'offre de la victime ; l'assureur paie, puis réclame à son assuré. Prospera le dit au moment de la décision et pose la réserve « recours contre l'assuré à examiner » (**J-42** reste ouvert sur l'étendue).

**Testable :** un refus « non garanti » d'un dossier corporel automobile dont la victime est non conductrice est refusé avec sa phrase ; une faute du piéton ne change pas son offre ; un dossier de dommages aux biens n'est pas concerné.

## 3. Le registre des sinistres — nouveau **FR-265** (art. 415, 416 ; règlement CIMA 010/2024 [S5]), précise FR-192

- Un **registre continu** : numéro d'ordre sans trou, inscription dès la connaissance du sinistre, par **exercice de survenance** ; y figurent les évaluations successives (jamais écrasées), les paiements (principal et frais), les recours et les actions en justice.
- Il se lit **chaque mois** (liste mensuelle et annuelle), s'exporte en tableur, avec l'auteur de la demande ; il est tiré des dossiers, sans ressaisie.
- Les paiements et recours, tant qu'ils ne sont pas connus de Prospera, s'affichent « **non disponible** », jamais zéro.
- Le règlement 010/2024 demande aussi la journalisation et les provisions (déjà là : FR-13, FR-188), et donne à la compagnie l'accès aux données (art. 15). Délai de conformité des compagnies : vers **début 2027** (**J-49** : date de publication).
- **Question ouverte (Q-PO-AM-1)** : le registre officiel est-il celui de Prospera ou celui du logiciel de la compagnie ? Défaut : Prospera **produit le registre** des dossiers qu'il suit, sans se dire officiel.

## 4. Les états trimestriels T1 et T2 — nouveau **FR-266** (art. 422-2, 425-2), précise FR-189, FR-192

- **T1** : sinistres ouverts, clos, prestations payées, par trimestre. **T2** : recours entre compagnies et **carte brune**, par compagnie, en stock et en flux.
- Remis par voie électronique dans le mois suivant le trimestre ; Prospera produit les **données de base**, datées, avec l'auteur, échéance affichée.
- Ce qui dépend des montants payés ou du recours s'affiche « **non disponible** » avec sa raison, jamais zéro.

## 5. La notification numérique (règlement CIMA 006/2024 [S3], en vigueur au 01/01/2025) — **J-39 est levé et remplacé**, modifie FR-82, FR-86, FR-111, FR-114

**Nouveau texte de J-39 :** « Tout moyen faisant foi de la réception, **y compris numérique**, est admis à côté de la lettre recommandée, notamment pour la dénonciation de la transaction (art. 235) et les notifications. La **preuve de réception** est exigée et versée au dossier ; les moyens admis sont un paramètre. » La mention de dénonciation portée par l'offre corporelle le dit (**J-50** : rédaction exacte et mises en cause du recours).

## 6. Les procès-verbaux — nouveau **FR-268**, précise FR-44 à FR-46, FR-141

Constat : les procès-verbaux arrivent tard, incomplets ou erronés [S17].

- Suivi à **2 mois** (nouvelle version, §1) ; la réception du procès-verbal **arrête** le suivi.
- **Relance** en un geste à la police ou à la gendarmerie, courrier prêt, unité destinataire notée.
- **Procès-verbal rectificatif** : une nouvelle version se verse sans effacer l'ancienne, avec le motif « PV à corriger ».
- Le dossier **avance sans attendre le PV** pour tout ce que la loi permet (ouverture, accusé, provision, offre provisionnelle) ; le PV manquant est une réserve visible, et il ne suspend aucun délai légal.

## 7. Les réclamations des assurés — précision, **aucune FR nouvelle**

L'enquête de la Ligue des consommateurs (2025, 1 156 personnes) : près de 8 sur 10 jugent leur réclamation mal traitée [S11]. L'accusé (J+5) et la réponse (J+30) **sont tenus et mesurés** : FR-156, livré par **STORY-1326** ; les deux taux de tenue restent au cockpit.

## 8. Autres apports — modifient FR-70, FR-192, annexe D ; nouveaux **FR-269**, **FR-270**

- **FR-269 — Carte brune CEDEAO** [S20] : un sinistre causé par un véhicule étranger, ou survenu à l'étranger, est marqué « carte brune » avec le bureau gestionnaire et le pays ; il nourrit T2. Aucune procédure de remboursement entre bureaux au premier jour.
- **FR-270 — Frais de santé futurs** (règlement CIMA 001/2022 [S2]) : poste du décompte corporel, évalué après avis d'expert, options présentées à la victime par écrit ; la **lettre de garantie** de soins (art. 258) se prépare depuis le dossier. Aucun montant n'est proposé par l'IA (FR-71).
- **Seuil des grands sinistres (C10d)** : il est défini par la circulaire 00006/CIMA/CRCA/PDT/2011, **pas** un choix de la compagnie ; `etat_crca.seuil_grande_ampleur` devient un paramètre réglementaire dès la circulaire lue (**H-250 et H-152 levés** sur le principe, **J-51** : la valeur).

## 9. Stories

| Story | Objet | Exigences |
|---|---|---|
| STORY-1364 | délais 004/2021 en nouvelle version datée | §1 |
| STORY-1365 | victimes non conductrices et inopposabilité | FR-267 |
| STORY-1366 | registre des sinistres | FR-265 |
| STORY-1367 | états trimestriels T1 et T2 | FR-266 |
| STORY-1368 | procès-verbaux : relance et rectificatif | FR-268 |
| STORY-1369 | notification numérique | §5 |

**Sans story à ce jour :** FR-269 (seul son marquage sera lu par T2 ; « non disponible » d'ici là), FR-270 (avec le barème corporel), art. 256 (avec le calcul de la prescription), valeur du seuil C10d (circulaire à lire).
