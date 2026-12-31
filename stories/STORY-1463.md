# STORY-1463 : un devis et une facture s'ouvrent dans la coque

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée par B en relisant STORY-1408.
**Complexité :** petite. **Dépôts :** `prospera-app`, puis `raccordements/coque.json` (plateforme) et sa copie dans l'agent.
**Pour :** la V1 (décision de l'utilisateur, 2026-12-30).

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

## Le contrat (ventes-service, lu dans `origin/dev` à `cf424db` le 2026-12-31, rien de joué)

| Geste | Appel, sans session ni cookie | Refus propres |
|---|---|---|
| Lire le devis | `GET /api/facturation/v1/facturation/devis-publics/{jeton}` | 404 `LIEN_INCONNU` ; 410 `LIEN_EXPIRE`, `LIEN_REMPLACE`, `LIEN_DEJA_UTILISE`, `LIEN_BLOQUE`, `DEVIS_ANNULE`, `DEVIS_PLUS_VALABLE` |
| Recevoir un code | `POST …/code` | 409 `CODES_EPUISES` (cinq par lien) ; 422 `CODE_NON_REMIS` ; 503 `ENVOI_DU_CODE_INDISPONIBLE` |
| Accepter | `POST …/acceptation` `{ code, nom }` | 422 `CODE_FAUX`, `CODE_EXPIRE`, `CODE_NON_DEMANDE`, `ACCEPTATION_INVALIDE` |
| Refuser | `POST …/refus` `{ motif? }` | comme la lecture |
| Lire la facture | `GET /api/facturation/v1/facturation/factures-publiques/{jeton}` | 404 `LIEN_INCONNU` seulement |

Vingt appels par minute et par adresse. Une réponse perdue à l'accord n'est dite ni acceptée ni refusée : le lien ne sert qu'une fois, refaire le
geste est sans danger et apprend ce qui s'est passé.

## Où c'est

- Écran : prospera-app, branche `STORY-1463-devis-et-facture`, au-dessus de #41. Pages : `src/app/(public)/devis` et `/facture` ; code :
  `src/modules/facturation/liens/`.
- Raccordement : prospera-plateforme et prospera-agent-service, branches `STORY-1463-pages-de-la-coque`, sur celles de STORY-1408.
- Maquette : onglet « Coque · le devis et la facture, chez le client » du prototype cumulatif.

## Choix

- **Les adresses `/devis` et `/facture`** sont celles des messages déjà envoyés, pas `/p/facturation/…` comme le veut AD-18 : même écart que
  `/accept-invitation` (STORY-1453).
- **`facturation` entre au registre de la coque sans écran** : ni ligne au menu, ni page sous `/m/facturation`, qui dit
  « Cette page n'existe pas dans votre installation. » (arbitré le 31/12 : « non installé » serait faux). Le
  descripteur ne déclare que ses deux pages publiques, et un essai vérifie que chaque page publique est déclarée.
- **AC-5** : `coque.json` reçoit aussi les deux pages de STORY-1453 (`/accept-invitation`, `/reinitialiser-mot-de-passe`), livrées par la même
  image. ⛔ À ne publier qu'avec une image de la coque qui porte 1453 et 1463.
- **AC-4** : aucun jeton de session ni cookie ne part ; l'adresse de la page ne part pas en provenance ; le journal du navigateur garde le statut
  et le code d'une erreur, jamais le texte du serveur, qui peut répéter l'adresse. Le service des ventes masque déjà le jeton dans son journal.

## Limites, les mêmes que dans l'application du cabinet

- La facture ne se paie pas en ligne, et sa page ne montre ni les lignes ni le PDF : le service ne les rend pas.
- Un lien de facture ne finit jamais : il sert toute la vie de la facture (D-1188-3). AC-3 ne concerne donc que le lien inconnu, pour elle.
- La coque n'a pas d'écran pour ENVOYER un devis ou une facture, et n'en aura pas (arbitré le 31/12) : c'est FE-176 et FE-177.
- **Aucune application n'envoie de lien chez un client installé, aujourd'hui.** « Mes ventes » est dans l'application du cabinet, sur le
  téléphone du dirigeant (`/espace`), et masqué tant que FE-176 n'est pas faite ; or cet espace n'est pas livré chez un client en 1.0
  (`raccordements/prospera-cabinet.json`). Les deux pages y sont donc prêtes, mais sans rien à montrer.
- Chez un cabinet, `/devis` et `/facture` sont servies par l'application du cabinet, à la racine ; la coque les sert pour les autres métiers.

## Dépend de

STORY-1408 (liens corrigés), STORY-1453 (pages d'accès de la coque), STORY-1374 (raccordement de la coque).
