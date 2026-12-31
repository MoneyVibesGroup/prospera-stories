# STORY-1463 : un devis et une facture s'ouvrent dans la coque

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée par B en relisant STORY-1408.
**Complexité :** petite. **Dépôts :** `prospera-app`, puis `raccordements/coque.json` (plateforme) et sa copie dans l'agent.
**Pour :** avant la première installation, chez un client, d'un métier qui a la facturation et qui n'est pas un cabinet. Pas pour la v1.0.

---

## Pourquoi

Le module des ventes envoie par courriel un lien vers le devis ou la facture. Depuis STORY-1408, ce lien mène à `/devis/{jeton}` et
`/facture/{jeton}` : des pages, plus des données. L'application du cabinet a ces deux pages (FE-176, FE-177). La coque, servie aux autres
métiers, ne les a pas : le contrôle du raccordement le dit (`PAGE_SANS_ECRAN`), et le client de l'entreprise tomberait sur une page absente.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `/devis/{jeton}` et `/facture/{jeton}` s'ouvrent dans la coque, sans connexion, sur téléphone et sur ordinateur |
| AC-2 | On y fait les mêmes gestes que dans l'application du cabinet, avec les mêmes textes et les mêmes refus |
| AC-3 | Lien expiré, annulé ou inconnu : un texte dit quoi faire, et ne dit rien de plus sur le document |
| AC-4 | Le jeton ne part ni dans les journaux, ni dans une adresse envoyée ailleurs |
| AC-5 | Les deux chemins sont dans les `pages` de `raccordements/coque.json` ; `PAGE_SANS_ECRAN` disparaît pour eux |
| AC-6 | Maquette dans le prototype cumulatif, images vues à 1280 et 360 |

## Dépend de

STORY-1408 (liens corrigés), STORY-1453 (pages d'accès de la coque), STORY-1374 (raccordement de la coque).
