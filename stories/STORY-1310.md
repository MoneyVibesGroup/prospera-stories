# STORY-1310 : les droits des agents sous mandat, et la borne du jeton

Status: in-progress (2026-12-23) — contrat annoncé avant le code. Lot 10 de B (la « story née des arbitrages » D-ak-2, avec la demande
de D pour STORY-1281).

**Points :** 3 · **Dépôt :** `prospera-auth-service` (branche `MNV-1281-droits`, empilée sur `MNV-fe166`, auth #83)
**Dépend de :** 949 et 960 (`GET /moi/droits`), 938 et 1199 (le dirigeant de l'organisation). **Débloque :** 1281 (ia #41).
**Sources :** demande de D du 22/12 (STORY-1281, D-1281-17) ; `arbitrages-po-groupe-B-2026-12-17.md` point 14 (D-ak-2) ;
demande de A du 22/12 (FE-163 : la session du front n'expose aucun droit).

## Ce qui doit être vrai à la fin

1. **AC-1** — L'associé porte sept droits `automatisations:*` dans `perms[]` ; le collaborateur `mandat:consulter` seul ; personne
   d'autre par défaut.
2. **AC-2** — `automatisations:autorite:fixer` est dans `perms[]` du dirigeant du cabinet, et de lui seul.
3. **AC-3** — Aucun rôle, personnalisé ou surchargé, ne peut porter ni retirer ce droit : refus nommé `DROIT_DU_DIRIGEANT`.
4. **AC-4** — Quand le dirigeant change, la version `dv` avance dans la même transaction ; le jeton suivant est juste.
5. **AC-5** — Le pire jeton possible tient dans 3 584 octets, mesuré sur un jeton réellement signé ; jamais de jeton tronqué.
6. **AC-6** — `GET /moi/droits` et le jeton disent la même chose, droit du dirigeant compris.

## Décisions

- **D-1310-1 — le droit du dirigeant tient à la personne, pas au rôle.** Il est au membre que `dirigeantDe` désigne (le
  dirigeant enregistré, sinon le fondateur du compte), tant qu'il est associé ou administrateur d'un cabinet. La règle s'applique
  dans `ResolutionDesDroitsService`, que lisent le jeton et `/moi/droits`. Elle réutilise `dirigeantDe` : pas de seconde définition.
- **D-1310-2 — fermé au moindre doute.** Sans dirigeant connu, ou si le dirigeant n'est plus membre, personne n'a ce droit,
  **pas même un associé unique**. Le moteur pose le dirigeant (`PUT /interne/organisations/{id}/dirigeant`, 1199).
- **D-1310-3 — délai après un changement de dirigeant.** L'ancien garde le droit jusqu'à la fin de son jeton d'accès (15 min par
  défaut), le nouveau l'a à son prochain rafraîchissement. `prospera-ia-service` lit `perms[]`, donc suit ce délai.
- **D-1310-4 — hors du catalogue des rôles.** Le droit n'apparaît pas parmi les droits à cocher d'un rôle, ni dans les droits d'un
  membre rendus par `GET /users` (ce sont ceux de son rôle).
- **D-1310-5 — la borne passe de 54 à 62 droits** ; `MAX_JETON_OCTETS` reste 3 584. Mesure ci-dessous.
- **D-1310-6 — D-ak-2 tranché : lire `/moi/droits`**, pas regrouper par famille. Un droit de famille changerait ce que chaque
  service lit dans `perms[]`, et le détail devrait quand même être lu par `/moi/droits`, qui existe déjà.

## Mesure (23/12, jeton RS256 signé, clé de 2 048 bits)

Claims comptés au plus large : deux rôles, `dv`, `roleMetier` d'un rôle personnalisé, 13 audiences (les 12 de la recette et
`prospera-ia-service`).

| Jeton | Droits | Octets | Marge |
|---|---|---|---|
| Associé dirigeant d'un cabinet | 18 | 1 920 | 1 664 |
| Tous les droits de tenant du jeton | 36 | 2 679 | 905 |
| Pire cas : ces 36 et les 22 de la plateforme | 58 | 3 307 | 277 |
| À la borne, quatre droits de 37 caractères de plus | 62 | 3 520 | 64 |

La mesure d'avant comptait quatre audiences et ni `dv` ni `roleMetier` : elle était trop basse d'environ 300 octets. **Une
audience de plus coûte environ 29 octets** : un service neuf entame la même marge qu'un droit.

**Il reste quatre places.** Ensuite, on ne relève plus la borne : le droit neuf entre hors du jeton, et le service qui le garde lit
`/moi/droits` (comme `financement` et `ged`). Premier à migrer : `prospera-ia-service`, 10 droits du jeton.
