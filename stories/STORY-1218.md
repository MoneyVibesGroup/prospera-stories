# STORY-1218 : Les vérifications d'installation servies par la fiscalité, les gates rejoués sur la tête du catalogue, le registre des pays gardé en CI, les profils déjà créés complétés

Status: done — **livrée le 2026-12-03** : prospera-fiscal-service **#102** (`f501abc`), prospera-dossier-service **#69** (`207e1a6`), prospera-balance-service **#192** (`3f9c6ff`) et **#193** (`84e30dc`), prospera-frontend-expert-comptable **#75**, prospera-recette **#41**. Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1217). Nom de travail : CORRECTIFS-2-ter. Suite de STORY-1217, règle de l'utilisateur : « il faut prouver ».

## Pourquoi
Après CORRECTIFS-2-bis, cinq trous de preuve restaient : le moteur d'installation demandait à fiscal-service une vérification qu'il ne servait pas (le gate `octroyer` contournait par un `PUT` transitoire), les 14 gates n'avaient pas été rejoués sur la tête du catalogue, `registre-pays.coherence.spec` de dossier-service était rouge sans CI, `referentiel-assets-coherence` de balance ne tournait pas en CI, et les profils déjà créés ne recevaient pas le NIF et l'activité du dossier.

## Ce qui a été fait

| Trou | Correction | Où |
|---|---|---|
| **1. Vérification d'installation** | `POST` de vérification `verification-installation@1` servi par fiscal-service (module `instance-c13`, identité MOTEUR, garde d'écriture nommée dans `garde-routes-ecriture.spec`). Le gate `octroyer` ne passe plus que par l'offre et le plan : le moteur installe lui-même les modules de gate, `declarations` compris | fiscal-service, front (`e2e/gate/pile.ts`, `octroi-moteur.spec.ts`) |
| **3. Cohérence des pays** | CI de dossier-service calquée sur celle de balance ; `registre-pays.coherence.spec` lit les dépôts voisins (`VOISINS_DIR`, `.voisins`, dépôts frères), détecte un voisin périmé et exige les voisins listés dans `VOISINS_REQUIS` | dossier-service |
| **4. Actifs du référentiel** | `referentiel-assets-coherence` joué en CI de balance (jeton optionnel `VOISINS_TOKEN` pour lire le dépôt voisin ; sans lui, le test saute proprement) | balance-service |
| **5. Profils déjà créés** | À la lecture du profil et au rattrapage de démarrage, le NIF (format valide, jamais écrasé) et l'activité (objet social, code NAEMA, secteur, en bloc, seulement si le profil n'en porte aucune) sont repris du dossier. Auteur d'audit `systeme:dossier`. Un champ qu'un humain a touché (audit d'un auteur non `systeme:*`) n'est jamais rempli de nouveau, même vidé | balance-service (`complement-depuis-dossier.regles.ts`, `profil-societe.service.ts`, `rattrapage-profils.service.ts`, `champsTouchesParUnHumain`) |

## Gates rejoués (point 2) — pile `grp-a` neuve, images reconstruites depuis `origin/dev`
Images : catalogue `72282af`, auth `5173e39`, notification `9aa4b43`, balance `84e30dc`, bilan `cb4f08a`, dossier `207e1a6`, fiscal `f501abc`, comptabilité `d52cb92`, document `4b59cd3`, kyc `eb22962` ; front construit depuis la branche de la PR #75.

| Gate | Résultat | Durée |
|---|---|---|
| octroi-moteur | vert (balance, bilan, comptabilité, déclarations installés par le moteur) | 18 s |
| profil-rattrapage (nouveau, point 5) | vert | 164 s |
| profil-societe | vert | 311 s |
| lecture-statuts | vert | 402 s |
| analyse | vert | 407 s |
| depot | vert | 423 s |
| export | vert | 365 s |
| factures | vert | 138 s |
| memoire | vert | 277 s |
| obligations | vert | 154 s |
| plan-comptable | vert | 107 s |
| rejet | vert | 481 s |
| tenue | vert | 132 s |
| parcours-cabinet-dossier | vert | 447 s |
| **financement** | **ROUGE** | — |

## Défauts trouvés en rejouant, et ce qui les a réglés
- **`.env.local` du front** sans `NEXT_PUBLIC_COMPTABILITE_URL` ni `NEXT_PUBLIC_FISCAL_URL` (depot, rejet, obligations) : variables ajoutées côté poste ; la recette (prospera-recette #41) les documente.
- **comptabilite-service sans CORS** pour l'origine du front (tenue, factures, memoire, plan-comptable) : `CORS_ALLOWED_ORIGINS` posé dans `docker-compose.recette.yml`, attendu par `profil-de-recette.spec`.
- **Bouton « Vider » du profil** (balance) corrigé à la source, prouvé par `profil-societe`.
- **Contrat `banque` → `banques[]`** (changement réel du contrat du bilan-service) : le front envoie `banques: [{ code?, libelle }]` ; `financement.test.tsx` et `analyse.spec.ts` mis à jour. Le gate était périmé face à un vrai changement de contrat, il a été mis à jour.
- **Course de projection Kafka** (lecture-statuts) : le gate attend que balance connaisse le dossier avant la première étape. **Fenêtre de l'IdP** (5 connexions par minute) : pause de 65 s dans `beforeAll` de plan-comptable.

## Ce qui reste rouge, et pourquoi
**`financement`** : la création de la demande passe désormais, mais passer la demande en PRET exige (MNV-1104, MNV-1107) un projet financé complet avec pro forma adossé à une pièce, et des pièces bancaires bloquantes. Aucun écran du front ne saisit ces pièces ni ce projet (FE-142 et suivantes). Le défaut n'est pas dans un service ; le gate ne peut pas être rendu vert sans ces écrans, et le contourner par l'API reviendrait à ne rien prouver de l'écran. Reste ouvert, à reprendre avec FE-142.

## Reste non prouvé
- Le rattrapage **au démarrage** du service (complétion des profils déjà créés) n'est prouvé que par tests unitaires ; le gate `profil-rattrapage` prouve le chemin de lecture sur la vraie pile.
- La comparaison avec les dépôts voisins en CI ne tourne que si le secret `VOISINS_TOKEN` (lecture des dépôts voisins) est posé dans dossier-service et balance-service ; sinon le test saute. Le jeton personnel de l'utilisateur n'a pas été enregistré comme secret.
