# STORY-1219 : La passe unique des 15 gates sur dev fusionné, `financement` vert, la correction proposée du rejet conservée et rendue à l'octet, le login qui dit la vraie cause

Status: done — **livrée le 2026-12-04** : prospera-fiscal-service **#103** (`695e709`), prospera-frontend-expert-comptable **#76** (`1f3d551`), **#77** (`1791bb1`), **#78** (`b756457`). Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1218 ; 1219 libre sur `origin/main`). Nom de travail : CORRECTIFS-3. Suite de STORY-1218, règles de l'utilisateur : « corriger, pas contourner » et « il faut prouver ».

## Pourquoi
Après CORRECTIFS-2-ter, un gate (`financement`) restait rouge, le rattrapage des profils au démarrage de balance-service n'était prouvé que par tests unitaires, la « correction proposée » par un avis de rejet n'existait pas côté serveur, et les 14 gates n'avaient jamais été joués d'une seule traite sur le `dev` fusionné.

## Ce qui a été fait
| Trou | Correction | Où |
|---|---|---|
| `financement` rouge | Les préconditions de PRET (MNV-1104, MNV-1107) sont posées **par les API des services** en préparation du gate, comme `octroyer` : exercice validé et liasse figée (à l'écran), pro forma adossé à sa pièce, projection retenue, plan mensuel exporté, plan d'affaires rédigé et validé, pièces signées, pièces bancaires. L'écran prouve ensuite le passage en PRET. « Remis » sur la demande entière : le serveur répond `TRANSITION_PAR_BANQUE`, l'écran le dit en une phrase (avant : « Refusé par le service ») | front #76 (`e2e/gate/financement*.ts`, `financement-presentation.ts`) |
| Rattrapage au démarrage | Le gate `profil-rattrapage` **redémarre le conteneur balance-service** ; deux profils (NIF et activité vides ; NIF saisi) lus en base avant et après : complétés, le NIF saisi n'est jamais écrasé, le journal du service le dit | front #76 |
| Correction proposée du rejet | fiscal-service conserve `correctionProposee` de l'avis de rejet et la sert **à l'octet** ; l'écran la rend telle quelle (`depot-correction-proposee`) ; « Corriger la liasse » est rejoué sur la vraie pile par le gate `rejet` jusqu'à la liasse `DEPOSE` | fiscal #103 (suite 306 suites / 4 681 tests ; 4 mutations rouges), front #77 |
| Login | Un 429 de l'IdP (5 connexions/minute) ou une panne 5xx était rendu « Identifiants invalides » : la personne aurait changé un mot de passe qui était bon. Le formulaire dit maintenant la vraie cause (trois tests, rouges sans la correction) ; `seConnecter` des gates attend la fenêtre de l'IdP quand l'écran l'annonce | front #78 |
| Gate `depot` périmé | Depuis FE-095 la fenêtre « Réponse de l'administration » demande d'abord le sens (acceptée ou rejetée) : le gate clique « Acceptée » | front #78 |
| e2e fragiles | `import-sage` et `atelier-saisie` exigeaient une URL en `$` alors que l'application ajoute `?dossier=` juste après la navigation : le test gagnait ou perdait la course (rouge en CI le 04/12, vert le 03/12). L'URL attendue admet la requête | front #78 |

## La passe unique — pile `grp-a` neuve (`down -v`), 10 images reconstruites depuis `origin/dev`, front construit depuis dev à `b756457`
Images : catalogue `72282af`, auth `5173e39`, notification `9aa4b43`, balance `84e30dc`, bilan `cb4f08a`, dossier `207e1a6`, fiscal `695e709`, comptabilité `d52cb92`, document `4b59cd3`, kyc `eb22962`. Rien ne s'est corrigé entre deux gates ; la première passe (sur `1791bb1`) a donné 12/15 : `depot`, `export`, `memoire` rouges. Les défauts ci-dessus (login, gate depot) ont été corrigés et fusionnés, puis **la passe complète a été rejouée** : le tableau vient de cette seconde passe.

| Gate | Résultat | Durée |
|---|---|---|
| analyse | vert | 365 s |
| depot | vert | 465 s |
| export | vert | 367 s |
| factures | vert | 125 s |
| financement | vert | 440 s |
| lecture-statuts | vert | 297 s |
| memoire | vert | 216 s |
| obligations | vert | 168 s |
| octroi-moteur | vert | 83 s |
| parcours-cabinet-dossier | vert | 438 s |
| plan-comptable | vert | 110 s |
| profil-rattrapage | vert | 137 s |
| profil-societe | vert | 220 s |
| rejet | vert | 486 s |
| tenue | vert | 104 s |

## Pièges
- **`GATE_CLASSEUR`** : sans cette variable (classeur synthétique) le gate `depot` n'échoue pas, il **saute** l'étape du classeur (annotation « GATE_CLASSEUR absent ») : un vert qui ne prouve rien. À poser avec `GATE_CLASSEUR_NIF`, `GATE_CLASSEUR_SANS_NIF` et `GATE_PAQUET_FISCAL`.
- **`TRANSITION_PAR_BANQUE`** (409, MNV-1107) : on ne remet pas la demande entière à une banque ; la remise se fait banque par banque, et une banque non figée répond `VERSION_FIGEE_ABSENTE`.
- **Préconditions de PRET** : posées par les API (la saisie à l'écran viendra avec FE-142 et suivantes). Le gate prouve l'écran de passage en PRET, pas la saisie du projet financé ni des pièces.
- **fiscal-service n'a pas de CI GitHub** : sa suite (306 suites / 4 681 tests) ne se joue que sur le poste. À ouvrir comme pour balance, document et dossier.
- **Le formulaire de rejet n'a pas de champ pour la correction proposée** : il faut d'abord une maquette (validation de l'utilisateur) ; le gate la pose par l'API fiscale, l'écran la rend à l'octet.
- Une horloge qui saute sur le poste (veille) fait annoncer des durées absurdes (« 3,4 h ») ; les timeouts de test restent ceux de la configuration.
- Un `export` rouge à la première passe (la sélection de la balance ne changeait pas l'URL) n'a **pas été reproduit** : vert seul, vert dans la seconde passe. Non expliqué ; s'il revient, garder `--output` par gate pour conserver la trace.

## Reste non prouvé
- La saisie à l'écran des préconditions de PRET (projet financé, pro forma, pièces bancaires) : FE-142 et suivantes.
- La saisie de la correction proposée par le cabinet au rejet : maquette à faire.
- L'`export` rouge de la première passe, non reproduit.
- `VOISINS_TOKEN` (comparaison avec les dépôts voisins en CI de dossier et de balance) : toujours à poser par l'utilisateur.
