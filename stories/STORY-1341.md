# STORY-1341 : dix jetons à clé inconnue ne font plus refuser les jetons valides

Status: in-progress (2026-12-25) — défaut reproduit, paquet commun écrit ; aucun service modifié.

**Points :** 5 (paquet et pilote) · **Dépôts :** `prospera-plateforme` (paquet `cles-idp`), puis les services listés plus bas
**Née de :** STORY-1316 · **Porte :** groupe B pour le paquet et le pilote ; chaque groupe pour ses dépôts

## Constat

Chaque service vérifie les jetons avec les clés publiques d'`auth-service`, lues par `jwks-rsa` 3.2.2 avec un quota de dix
lectures par minute. Ce quota est **commun** aux clés connues et inconnues, et la clé est cherchée avant toute vérification.

- Dix jetons portant un `kid` inventé, sans signature valable, suffisent à épuiser le quota. Le service refuse alors les
  jetons **valides** chaque fois qu'il doit lire la clé : à froid, à l'expiration du cache (10 min), pendant une rotation.
- Une clé déjà en cache n'est pas touchée. Sur une heure simulée, dix inconnus groupés par minute font refuser 50 à 100 %
  des requêtes valides ; étalés, presque aucune.
- Le refus est un **401**, comme pour un jeton faux. Une panne de l'IdP donne le même 401 : le client ne peut pas savoir
  que le service est seulement incapable de vérifier.
- 26 dépôts ont ce réglage, chacun avec sa copie. Augmenter le quota ne corrige rien : la rafale grossit d'autant.

## Règles

1. **R-1 — le jeu entier** : une lecture réussie remplace toutes les clés d'un coup. Une lecture ratée (vide, illisible,
   trop grande, redirigée, trop lente) n'efface rien.
2. **R-2 — clé connue** : jeu lu il y a moins de 10 min, réponse sans lecture. Un `kid` inconnu ne peut pas la gêner.
3. **R-3 — `kid` inconnu** : une lecture au plus toutes les 10 s, partagée par toutes les requêtes ; sinon 401 immédiat.
4. **R-4 — jeu expiré** : relecture de 3 s au plus ; en échec, l'ancien jeu sert encore, 30 min au plus après la dernière
   lecture **réussie**.
5. **R-5 — plus aucune clé utilisable** : `503`, avec `code: "VERIFICATION_JETON_INDISPONIBLE"` et `Retry-After: 10`.
   **Sens garanti : la garde refuse avant le service, donc rien n'a été écrit.** La demande peut être refaite telle quelle.
6. **R-6 — ce qui est accepté** : clés RSA de signature (`use: sig`), RS256 seul, vingt clés au plus. Un jeton sans `kid`
   est refusé (`jwks-rsa` l'acceptait si l'IdP n'avait qu'une clé ; `auth-service` pose toujours le `kid`).
7. **R-7 — journal** : un avertissement par minute au plus pendant une panne, jamais un jeton, un `kid` ni le contenu lu.

## Délais garantis

| Situation | Délai |
|---|---|
| Clé neuve acceptée | à la première requête ; sous attaque, 10 s au plus, plus une lecture |
| Clé retirée refusée | 10 min au plus ; 30 min si l'IdP est injoignable |
| IdP en panne | service normal 30 min au plus après la dernière lecture réussie, puis 503 |
| IdP revenu après un 503 | un essai toutes les 2 s |
| Lectures de l'IdP, par instance | six par minute au plus ; trente s'il n'y a aucun jeu utilisable |

Pourquoi 30 min : un jeton d'accès vit 15 min et ne se renouvelle pas sans l'IdP. Au-delà, il n'y a plus de jeton à servir.

## Critères d'acceptation

1. **AC-1** — À froid, au jeu expiré et pendant une rotation, dix ou cent `kid` inconnus ne font refuser aucun jeton valide
   d'une clé déjà publiée au moment de la dernière lecture.
2. **AC-2** — Les délais du tableau sont tenus, à la milliseconde près avec une horloge injectée.
3. **AC-3** — Cinquante jetons valides ensemble à froid ne font qu'une lecture.
4. **AC-4** — Un jeu vide, un JSON illisible, une réponse énorme, une redirection, un IdP muet : l'ancien jeu sert toujours.
5. **AC-5** — Clés indisponibles : statut 503, `code` et `Retry-After: 10`, contrôlés en HTTP **dans chaque service**, à
   travers son filtre d'erreurs. Un jeton faux reste un 401.
6. **AC-6** — `jwks-rsa` a disparu du `package.json` et du verrou de chaque service traité ; la copie est épinglée par son
   empreinte.
7. **AC-7** — Le pilote (`prospera-ia-service`) est vérifié contre un vrai `auth-service` avant toute distribution.

## Tests

- **Paquet** : les cas du constat, les lectures simultanées, les réponses hostiles, la mémoire bornée, le journal, la garde ;
  mutations sur les règles sensibles. Sans Docker.
- **Par service** : un essai HTTP (IdP en panne ⇒ 503 complet ; IdP revenu ⇒ 200 ; dix inconnus puis un valide ⇒ 200), plus
  la suite du service. La recette est dans `paquets/cles-idp/README.md` de `prospera-plateforme`.

## Points d'attention relevés dans le code

- **ia** : `FiltreDesCodes` rend tout 503 de Nest en `500 ERREUR_INTERNE`. Le code doit entrer dans la table
  `contrats/ia/codes-ia.json` (ajout, version suivante), et la garde passer par `Refus`.
- **BFF (`admin-panel`)** : `src/admin/referentiels-console/relais-console.ts` rend tout 5xx amont en 503 **sans code**. Le BFF
  doit relayer `VERIFICATION_JETON_INDISPONIBLE` et son `Retry-After` quand ils viennent de l'amont, **et ce code-là seul** ;
  les autres 5xx restent neutralisés. Il a aussi deux stratégies de jeton : un seul fournisseur, partagé.
- **document, notification, ventes** : leur garde redéfinit déjà `handleRequest` et ignore `info` ; la ligne neuve va en tête.
- **dossier** : le limiteur de débit lit aussi le jeton (`LecteurDuPorteur`) ; il n'est pas à changer.
- **balance** : `amorcerJwks` (essais) prend tout code autre que 401 pour un succès ; il doit aussi réessayer sur 503.

## Ordre de livraison et dépôts (à confirmer par chaque groupe)

| Ordre | Groupe | Dépôts | État de la confirmation |
|---|---|---|---|
| 1 | B | `prospera-plateforme` : paquet, puis étiquette `cles-idp-v1` après fusion | — |
| 2 | B | `prospera-ia-service` (pilote) | — |
| 3 | B | comptabilite, dossier, kyc, platform-catalog, paiement, admin-panel (BFF, deux emplacements) | — |
| 4 | A | expert-comptable | à confirmer |
| 4 | C | balance, bilan, fiscal, cabinet, paie, posés au-dessus de la branche `c-debit-et-kafka` de chaque dépôt | confirmé par C |
| 4 | D | document et notification (avec STORY-1355), ventes (après ses PR #28 à #31) | confirmé par D |
| 5, après la 1.0 | D | pilotage | confirmé par D |
| 5, après la 1.0 | Session « Avancement partie assurance et distributeur » | sinistres, liaison-assureur | à confirmer |
| 5, après la 1.0 | Propriétaire à confirmer | assurance, microfinance | à confirmer |

Les seize dépôts des rangs 2 à 4 sont exposés dès la 1.0. Les fronts lisent le code neuf quand le premier service le rend.

## Hors périmètre

- Les cinq dépôts à part, sans plan pour le moment : terrain, recouvrement, croissance, reseau, assureur-fictif.
- `auth-service` : `SigningKeyService.rotate()` n'est appelé nulle part, et signe avec la clé neuve sans l'avoir publiée
  d'avance ; la route du JWKS subit la garde de débit. À traiter dans une story à part.
- `agent-instance`, `centrale-service`, `prospera-apprentissage-service` : pas de `jwks-rsa`, non concernés.
