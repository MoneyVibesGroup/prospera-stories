# STORY-1457 : dire le vrai jour du dépôt d'une déclaration sans liasse

Status: proposed. Fiche écrite le 2026-12-30 par A ; contrat à relire par C.
**Complexité :** petite. **Dépôts :** `prospera-fiscal-service` (C), `prospera-frontend-expert-comptable` (A).
**Dépend de :** STORY-1435. **Pour :** la v1.0.

---

## Pourquoi

Relevé en corrigeant STORY-1435. Pour une liasse, le vrai jour du dépôt se saisit dans l'écran « Dépôt ». Pour la TVA, les
retenues et les autres déclarations, `POST /obligations/:id/transition` ne prend pas de date : « Déposée » compte le jour du clic.

Une TVA déposée le 14 pour une échéance au 15, notée le 18, paraît déposée en retard. Prospera annonce alors un retard, et
peut-être une pénalité, qui n'existent pas.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | En notant « Déposée », la personne peut donner le jour du dépôt ; sans réponse, c'est aujourd'hui, et l'écran le montre avant de valider |
| AC-2 | Un jour futur est refusé, avec une phrase claire |
| AC-3 | Le retard et le risque de pénalités se jugent sur ce jour, pas sur l'instant du clic |
| AC-4 | L'instant du clic et la personne restent au journal ; l'écran dit que le jour a été noté par une personne, pas relevé |
| AC-5 | Une déclaration déjà notée garde son jour ; une correction laisse une trace |
| AC-6 | La même règle que pour une liasse, écrite une seule fois dans le service |

## Hors périmètre

La date qui compte devant l'administration (dépôt, accusé, paiement) reste une question posée au fiscaliste.
