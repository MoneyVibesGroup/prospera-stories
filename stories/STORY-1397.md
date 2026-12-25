# STORY-1397 : des files paginées, des gestes ouverts et fermés, des réponses publiées

Status: code (poste 2, 2026-12-25) — à intégrer par le poste 1.

**Complexité :** moyenne. **Épic :** EPIC-214 / 216 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (demandes nées de PRA-103 et PRA-109). **Dépend de :** 998, 1385, 1396 (tête de pile `MNV-1396`).
**Ancrage :** FR-136, FR-147, FR-148 ; AD-4, AD-26.
**Hors story :** `paiement`, pagination de l'échéancier, les gestes hors machine (affecter, instruire, relancer), les gestes dans l'échéancier, la part écoulée d'un délai, tout écran, tout fichier Docker. `machine/` intacte.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `GET /sinistres/files/{file}` se pagine (`page`, `limite`) et rend `total`, `page`, `limite` ; au-delà de 200 dossiers, les pages se suivent sans trou ni doublon | tests, e2e, mutations |
| AC-2 | `GET /sinistres/dossiers/{id}` rend `gestes` : les transitions du statut ouvertes à l'agent par ses droits, chacune `ouvert` ou fermée avec une phrase (`motif`) et le rôle à exercer ; aucun code à l'écran | tests, e2e, mutations |
| AC-3 | Les gestes sont jugés par la machine elle-même, avec les mêmes constats calculés que la file | tests (file et dossier d'accord) |
| AC-4 | Un agent sans droit sur une transition ne la voit pas ; un geste exigeant une délégation que son rôle n'a pas est fermé avec sa phrase | tests, mutations |
| AC-5 | L'OpenAPI publie les schémas de réponse de la déclaration, des pièces demandées, des libellés, des échéances du dossier ; les schémas existants suivent les champs neufs ; les réponses réelles les respectent | e2e |
| AC-6 | `GET /sinistres/libelles` rend les libellés des valeurs de choix ; chaque champ `CHOIX` de l'instruction porte ses libellés ; chaque ligne de la piste porte le libellé de son acte | tests, mutations |

## Décisions retenues (contestables)

- **D-1397-1** : pagination par `page` et `limite`, la pratique du journal et du contrôle (pas de curseur) ; défaut 50, maximum 200, inchangés.
- **D-1397-2** : les gestes sont les transitions de la machine. Les commandes hors machine ont leurs propres refus.
- **D-1397-3** : un geste est ouvert si au moins un rôle de l'agent le permet ; sinon la phrase du premier rôle qui le porte.
- **D-1397-4** : les libellés sont une table versionnée à part : les formulaires publiés (empreinte) ne changent pas.
- **D-1397-5** : `gestes` s'ajoute à `transitionsPossibles`, gardé pour ne rien casser.
- **D-1397-6** : les gestes sont jugés avec les rôles propres de l'agent ; une suppléance n'est pas proposée (elle se nomme avec la commande).

## Contrat

- `GET /sinistres/files/{file}?page=` : `+page, limite` dans la réponse.
- `GET /sinistres/dossiers/{id}` : `+gestes:[{transition, libelle, vers, ouvert, motif?, roleExerce, motifObligatoire}]`.
- `GET /sinistres/libelles` : `{version, listes:{<liste>:{<valeur>:<libellé>}}}`.
- Piste : `+libelle` par ligne. Instruction : `+libellesDesValeurs` par champ `CHOIX`.

## Livraison (poste 2)

- **Code :** `prospera-sinistres-service` PR #66, branche `MNV-1397` (tête `66cb72f`), base `MNV-1396`. Non fusionnée.
- **Manifeste :** `manifestes/sinistres.manifest.ts` (PR stories #2027, `3d561204`) : `GET /api/v1/sinistres/libelles` en lecture seule.
- **Corrigé à la source :** la file jugeait les gestes sans la limite de paiement ni la réponse à l'offre ; file et dossier passent par `jugerLeGeste`.
- **Schémas publiés :** déclaration, files, dossier, piste, échéances, instruction, libellés.
- **Gardes touchées, avec raison :** `rolesQuiPortent` au socle des droits (une admission de plus à l'invariant 1363) ; `libelles` classé interne aux messages sortants ; la piste se vérifie sans `libelle`, ajouté à la réponse.
- **Preuves :** `tsc` 0, lint 0, build, unitaires 3 331 verts et 1 sauté, e2e 117/117, 16 mutations rouges.
- **Reste au poste 1 :** `docker compose up`, la pagination sur la pile, les types du front à régénérer (`prospera-app`), rebase de la pile.
