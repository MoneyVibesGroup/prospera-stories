# STORY-1400 : le délai de l'art. 231 et sa pénalité, au corporel automobile seul

Status: code (poste 2, 2026-12-26).

**Complexité :** moyenne. **Épic :** EPIC-213 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (défaut vu à l'écran de PRA-106). **Dépend de :** 1294, 1364, 1397 (tête de pile `MNV-1397`).
**Ancrage :** FR-14, FR-85, FR-86 ; Code CIMA art. 231, 232, 233, 235, 236 ; amendement du 25/12 §1.
**Hors story :** `paiement`, `machine/table.ts`, tout écran, les postes détaillés de l'art. 243.

## Constat

- **Ce que l'écran montrait** (« Offre à présenter, J-162, pénalité de retard » sur un dossier matériel) venait d'un **jeu
  d'essai de `prospera-app`** (`outils/jeux-sinistres/jeux.json`), retiré par `86bd521`. Le référentiel et le
  chronomètre du service limitent bien l'art. 231 au volet `CORPOREL` et à la branche `AUTOMOBILE`.
- **Défaut trouvé en vérifiant, à l'inverse :** `prospera-app` n'envoie pas `branche`, et le service ne la déduisait pas
  du type. Un corporel automobile déclaré à l'écran n'avait donc **ni délai, ni pénalité, ni suivi du procès-verbal**, et
  portait le paiement interne des autres volets.
- **Second défaut :** les mentions des art. 232 et 235, et les 15 jours de dénonciation, suivaient le seul volet
  `CORPOREL` (individuelle accident et accident du travail compris).

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Lignes de la loi, chronomètre et pénalité au corporel automobile ; aucune au matériel ni au corporel hors automobile, pour chaque volet, produit et version du référentiel | matrice `portee-art-231.spec.ts`, e2e |
| AC-2 | Un type `AUTO_*` donne la branche `AUTOMOBILE` à la création, même sans `branche` | tests, e2e |
| AC-3 | Au démarrage, un dossier non terminé sans cette branche est corrigé : branche posée, lignes exclues retirées, lignes dues posées depuis les faits datés (arrêts compris), ancienne liste et piste gardées ; rejouable | tests, mutations |
| AC-4 | Mentions des art. 232 et 235 et délai de dénonciation au corporel automobile seul ; une offre préparée qui les porte à tort ne part pas (`OFFRE_PERIMEE`) | tests, mutations |

## Décisions retenues (contestables)

- **D-1400-1** : le type de sinistre déclaré l'emporte sur la branche reçue (un `AUTO_*` est de l'automobile).
- **D-1400-2** : échéances posées à tort ou manquantes : **recalcul tracé** (`recalculs`, piste `RECALCULER_ECHEANCES`),
  pas d'effacement. Une ligne légale due mais déjà dépassée apparaît dépassée : c'est la réalité de la loi.
- **D-1400-3** : un dossier terminé n'est pas réécrit.
- **D-1400-4** : une offre **déjà partie** garde ses mentions et le délai qu'elle a annoncé à la victime.

## Questions au PO

- **Q-PO-1400-1** : au corporel hors automobile, faut-il garder les postes détaillés (art. 243), le gestionnaire
  obligatoire (art. 242) et le refus de l'offre partielle ? *Défaut appliqué : inchangés (règles de produit).*
- **Q-PO-1400-2** : un dossier créé sans type de sinistre ni branche n'a aucun délai légal. *Défaut appliqué : inchangé.*

## Contrat

- Aucune route ni champ de réponse neuf. `dossier.branche` est posée pour les types `AUTO_*`.
- `dossiers.recalculs[]` : `+branche {avant?, apres}`.

## Livraison (poste 2)

- `prospera-sinistres-service` PR #67, branche `MNV-1400`, tête `9a2daf7`, base `MNV-1397`, non fusionnée.
- **Prouvé :** `tsc` 0, lint 0 sur les fichiers suivis, build ; 152 suites + 1 sautée, 3395 verts + 1 sauté (référence
  sur la base : 3331 + 1) ; e2e 21 suites, 118/118 ; 11 mutations rouges. Sans Docker.
- **Reste au poste 1 :** `docker compose up`, rattrapage des dossiers ouverts sur MongoDB réel (vérifier les traces
  `recalculs`), e2e sur la pile, suites Kafka et de câblage, rebase de la pile.
