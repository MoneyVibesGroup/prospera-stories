# STORY-1397 : des files paginées, des gestes ouverts et fermés, des réponses publiées

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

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

## Contrat

- `GET /sinistres/files/{file}?page=` : `+page, limite` dans la réponse.
- `GET /sinistres/dossiers/{id}` : `+gestes:[{transition, libelle, vers, ouvert, motif?, roleExerce, motifObligatoire}]`.
- `GET /sinistres/libelles` : `{version, listes:{<liste>:{<valeur>:<libellé>}}}`.
- Piste : `+libelle` par ligne. Instruction : `+libellesDesValeurs` par champ `CHOIX`.
