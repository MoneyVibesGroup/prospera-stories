# STORY-1461 : noter le dépôt d'une déclaration rectificative

Status: in-progress. Fiche écrite le 2026-12-30 par A, relevée en écrivant l'écran de STORY-1454. **Bilan livré le 2027-01-01** : #274 (`916b5c8`). Reste fiscal #146.
**Complexité :** moyenne. **Dépôt :** `prospera-fiscal-service` (service de C).
**Dépend de :** STORY-1435 (#143, #144). **Débloque :** STORY-1454 (front #237). **Pour :** la v1.0.

---

## Pourquoi

STORY-1454 permet d'ouvrir une déclaration rectificative, de la viser et de préparer son fichier. Son dépôt ne peut pas être noté :
quand la première version est acceptée, `verifierTransmission` (`src/domain/depot/depot.ts`) répond `DEPOT_DEJA_ACCEPTE` ; si la
réponse au premier dépôt n'est pas notée, `DEPOT_EN_COURS`. La déclaration ne revient donc jamais à « Déposée ». Seul un premier
dépôt rejeté se redépose aujourd'hui.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Une rectificative ouverte, et une version plus récente que l'acceptée : le nouveau dépôt est admis. Il cite le dépôt accepté qu'il corrige |
| AC-2 | Sans rectificative ouverte, ou avec la même version, les refus d'aujourd'hui ne changent pas |
| AC-3 | La réponse au premier dépôt se note avant le second dépôt : sans elle, `DEPOT_EN_COURS` reste, avec une phrase claire |
| AC-4 | Pendant la rectificative, le premier dépôt reste « accepté » : la suite, l'accusé et les pièces ne bougent pas |
| AC-5 | Le second dépôt a sa propre suite : accepté, il devient le dépôt en vigueur ; rejeté, le premier reste en vigueur, et le motif et l'auteur de la rectificative sont gardés |
| AC-6 | Le retard et le risque de pénalités ne se recalculent pas sur la rectificative : ni le calendrier, ni les anomalies ne la disent « en retard » |
| AC-7 | `GET /depots` rend `depotRectificatif: true` quand le service sait le faire : l'écran de STORY-1454 montre alors son bouton |
| AC-8 | Deux dépôts rectificatifs en même temps : un seul est enregistré, l'autre reçoit un refus nommé |
| AC-9 | Dépôt manuel, dépôt par connecteur et dépôt assisté suivent la même règle, écrite une seule fois |

## Questions au fiscaliste

Quand une rectificative est due, ses délais et ses pénalités, par pays. En attendant, Prospera n'en dit rien.

## Hors périmètre

Le jour du dépôt des déclarations sans liasse (STORY-1457).
