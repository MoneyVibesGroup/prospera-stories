# Programme sans Dev A, de S5 à S14 : le cabinet d'abord, l'assurance ensuite, le reste après

> **Amendé le 08/12 par [`PLAN-LOT-9-2026-12-08.md`](PLAN-LOT-9-2026-12-08.md)** (consignes de l'utilisateur du 08/12) :
> les lots 9 et 10 des quatre groupes servent d'abord **l'expert-comptable 1.0, complète vers le 15/01** (décisions de
> l'utilisateur du 08/12 : SYCEBNL, écarts Pennylane, propositions P1 → P8 et remparts, toute l'IA du cabinet hors
> Copilot, WhatsApp et voix ; revue de la date le 18-19/12). A ne fait ni le distributeur ni les écrans `sinistres`
> avant ≈ 11/01 ; l'assurance de C et de D commence vers le 08/01, celle de B (217) vers le 18/01 ; la démo de
> l'assurance du 15/01 et la mise en service du 19/02 glissent (≈ 29/01 et ≈ 05/03, §9 du plan). Jusqu'à la 1.0, c'est
> ce plan qui fait foi ; le reste de ce programme est inchangé.

> **Date :** 2026-12-08 (S5) · **Statut :** proposition de C (sous-session de planification), **à valider par
> l'utilisateur**. Ce document propose ; il ne lance rien. **C'est l'utilisateur qui lance chaque lot.**
> **Demande de l'utilisateur (08/12) :** « Tout ce qui revient à Dev A, il sera là en février : refais le programme pour
> que cela ne bloque rien. »
> **Ordre imposé par l'utilisateur (08/12) :** 1) tout ce qui touche à l'expert-comptable (le cabinet) ; 2) l'assurance,
> la verticale à maximiser ; 3) après seulement : le distributeur, la microfinance, le reste de l'IA commune, la Reprise.
> Ce qui ne tient pas part au retour de Dev A.
> **Décision du 08/12 déjà prise :** C fait PRA-07 → 11 (toute la fin de la coque) et l'écran d'EPIC-159 (l'app du
> cabinet sur l'état publié), pour le 18/12. Trois sous-sessions de C tournent (PRA-07, PRA-08, écran 159).
> **Sources :** relevé d'avancement du 07/12 (C) ; `PLAN-FEVRIER-2027-TOUT-CHARGE-2026-11-14.md` §2, §3.1, §3.3, §4,
> §5, §7.1 ; `amendement-plan-fevrier-2026-11-14.md` §3 → §7 ; `coordination/PLAN-COQUE-EPIC-265-2026-11-24.md` ;
> `coordination/PLAN-LOT-8-2026-11-27.md` ; l'« État » des journaux de A, B, C et D au 08/12 ; `gh repo list` et
> `gh api user/memberships/orgs/MoneyVibesGroup` (08/12).

---

## 1. En bref

- **Qui prend quoi.** **A** : le frontend du cabinet jusqu'à sa clôture (08/01), puis **tous les écrans** des
  verticales dans `prospera-app` (assurance d'abord). **B** : la fin du moteur (lot 8), puis **l'IA commune** utile au
  cabinet et à l'assurance, le relais, le **montage de l'assureur (221)** et les restes de 149, 150, 151. **C** : la fin
  de la coque et l'écran 159, puis **le dossier sinistre de bout en bout** (209 → 213, 216, 219), puis le catalogue et
  le stock. **D** : les autres dépôts de l'assurance qu'il tient déjà, **la Reprise** (162 → 168), les points de vente,
  puis la chaîne du distributeur.
- **Ce qui tient.** 18/12 : cabinet sur le moteur et PRA-11 ✅. 08/01 : cabinet clôturé, agent et licence ✅.
  15/01 : plateforme, cabinet, **assurance de `DECLARE` à `CLOTURE` avec une proposition d'IA à provenance** ✅.
  29/01 : montage de l'assureur, feu vert de la Reprise ✅. 19/02 : **cabinet et assurance mis en service** ✅.
- **Ce que l'ordre fait perdre.** **La démo du distributeur du 15/01 est réduite** : réseau, points de vente et
  reprise d'un fichier de points de vente ; **ni catalogue, ni prix, ni stock, ni IA du distributeur**. **La
  microfinance n'est pas montrée le 15/01** et **son démarrage en S9 (18/01) est perdu** : toute l'IMF (180 → 200)
  part au retour de Dev A. Le distributeur est mis en service le 19/02 sur son **parcours « facture juste »** ; la
  tournée sur mobile (234) et les modules 236 → 243 partent après.
- **Charge.** ≈ 2 700 points placés de S6 à S13, contre ≈ 3 200 de capacité (≈ 100 par semaine et par groupe). Les
  épics non chiffrés sont **estimés** ici (le chiffrage du 04/12 n'a pas eu lieu) : si les estimations sont basses,
  c'est le distributeur (priorité 3) qui recule, jamais le cabinet ni l'assurance.
- **Décisions de l'utilisateur.** Valider ce programme ; **lancer les lots 9** (C et D dès le 11/12, B vers le 14/12,
  A quand ses correctifs du cabinet le permettent) ; accepter les pertes ci-dessus ; rendre `prospera-sinistres-service`
  de D à C ; fournir les entrées extérieures du §6 (la plus proche : **infrastructure du moteur et juriste avant le
  04/01**).
- **Dépôts neufs.** Le compte `gh` du poste est **admin** de l'organisation : chaque groupe crée son dépôt à sa première
  story. Aucun geste de l'utilisateur n'est nécessaire.

---

## 2. La répartition

**Règles suivies.** Chaque groupe reste sur des dépôts qu'il connaît. **Un dépôt = un groupe à la fois** (les dépôts
partagés par dossier restent partagés par dossier : `prospera-app`, `prospera-plateforme`, `agent-instance`,
`centrale-service`). Les écrans vont à **A** (il a écrit PRA-01 → 06), sauf la fin de la coque (C, décision du 08/12).
**Points** : chiffrage d'août quand il existe ; sinon **« ≈ » = estimation de ce document** (fourchette du relevé : 13 à
45 par épic ; ≈ 6,4 points par story). Pour un épic commencé, les points sont **ce qui reste**. **Prio** : 1 = cabinet,
2 = assurance (et ce dont elle dépend), 3 = le reste.

### 2.1 Les dépôts : qui tient quoi, de S6 à S13

| Dépôt | Titulaire | Remarque |
|---|---|---|
| `prospera-frontend-expert-comptable` | **A** | passation limitée à C pour l'écran 159 (décision du 08/12), rendue à la fusion |
| `prospera-app` (par dossier) | **A** : mécanique, modules métier (`sinistres`, `expertises`, `assurance`, `reprise`, `pdv`, `catalogue`, `stock`, distributeur), `instance` 2e partie (PRA-15) · **C** : `bandeaux`, `habillage`, `emplacements`, `espace`, `instance` (PRA-09), `reseau` (PRA-10) | C ne garde ses dossiers que jusqu'à PRA-11 (18/12) ; ensuite tout le dépôt est à A |
| `prospera-sinistres-service` | **C** (rendu par D au début du lot 9 de C) | C a écrit 205 → 209 ; D n'y a rien en cours |
| `prospera-assurance-service`, `prospera-liaison-assureur-service`, `prospera-assureur-fictif`, `document-service`, `prospera-notification-service` | **D** | déjà à D |
| `prospera-ia-service` (neuf), `prospera-relais` (neuf), `apprentissage-service` (neuf), `agent-instance`, `centrale-service`, `platform-catalog-service`, `prospera-comptabilite-service` | **B** | B crée les trois dépôts neufs |
| `prospera-paiement-service` | **B** | prêté à D pour 231 (S6) et 232 (S12) |
| `auth-service` | **B** | prêté à D pour 202 (S7) et 223 (S10) ; B n'y entre pas ces semaines-là |
| `reprise-service`, `prospera-adaptateurs`, `pdv-service` (neufs) | **D** | D crée les trois dépôts |
| `catalogue-produits-service`, `stock-service` (neufs) | **C**, à partir de S9 | C crée les deux dépôts |
| `prospera-ventes-service`, `-terrain-`, `-recouvrement-`, `-pilotage-`, `-croissance-` | **D** | déjà à D |
| `prospera-microfinance-service` et les dépôts de l'IMF | **personne** jusqu'au retour de Dev A | §7 |
| `prospera-plateforme` (par dossier) | B : moteur, kit, contrats de l'IA · D : `contrats/assurance`, `contrats/distributeur`, `series`, jeux · C : `champs-sensibles`, `classification-sante` | inchangé |

**Dépôts neufs.** `pdv-service`, `catalogue-produits-service`, `stock-service`, `reprise-service`,
`prospera-adaptateurs`, `prospera-ia-service`, `prospera-relais` et `apprentissage-service` n'existent pas (vérifié le
08/12). Le compte `gh` du poste de B, C et D est **admin** de `MoneyVibesGroup` (`role: admin`, `state: active`) : le
groupe titulaire crée le dépôt à sa première story (`gh repo create MoneyVibesGroup/<nom> --private`, puis `main`,
`dev` par défaut, « Rebase and merge » seul, comme `prospera-paie-service`).

### 2.2 Le cabinet (priorité 1)

| Épic | Objet | Groupe | Semaine | Points | Dépôt |
|---|---|:-:|---|--:|---|
| 265★ | Coque : PRA-07, 08, 09, 10, 11 | **C** | S5-S6 (≤ 18/12) | 21 | `prospera-app` |
| 159★ (écran) | L'app du cabinet lit l'état publié : menu, garde C8, bandeaux | **C** | S5-S6 (≤ 18/12) | ≈ 10 | `prospera-frontend-expert-comptable` |
| — | Cabinet clôturé (08/01) : recette des quatre états de contrat, correctifs | **A** | S5 → S7 | ≈ 180 | frontend du cabinet |
| 099 | L'ancrage légal (corpus versionné) | **B** | S7 | 11 | `prospera-ia-service` |
| 100 | Le mapping de comptes du cabinet et l'écart annoncé | **B** | S8 | 13 | `prospera-ia-service` |
| 117 | Imputation et lettrage assistés (IA) | **B** | S11 | ≈ 20 | `prospera-comptabilite-service` |
| 155★ | Node 24 et socle dans les dépôts neufs | chaque titulaire | au passage | 0 | — |
| — | Recette de mise en service du cabinet | **A** | S12-S13 | ≈ 25 | — |

La comptabilité (111 → 120, sauf 117) est à B depuis le lot 3 et le lot 8 : elle se finit dans le lot 8 de B. Le
profil hébergé (263) ne conditionne pas le cabinet (AD-43 ne vise que le distributeur) : il reste en priorité 3.

### 2.3 L'assurance (priorité 2)

| Épic | Objet | Groupe | Semaine | Points | Dépôt |
|---|---|:-:|---|--:|---|
| 201★ | Socle (reste) | D | S6 | ≈ 5 | `document-service` |
| 202★ | Rôles, portées, séparation des tâches (reste) | D | S7 | ≈ 13 | `auth-service` (prêt) |
| 203★ | Échange avec le logiciel de la compagnie (reste) | D | S6 | ≈ 13 | `prospera-liaison-assureur-service` |
| 204★ | Compagnie fictive et recette (reste) | D | S6 | ≈ 6 | `prospera-assureur-fictif` |
| 205★, 206★, 207★ | Machine à états, déclarer, instruire (restes) | **C** | S6 | ≈ 25 | `prospera-sinistres-service` |
| 208★ | Experts et missions d'expertise (reste) | **C** | S6 | ≈ 20 | `prospera-sinistres-service` |
| 209★ | Décider et offrir | **C** | S6 | ≈ 30 | `prospera-sinistres-service` |
| 210★ | Payer (chèque et virement ; Mobile Money avec 264) | **C** | S7 | ≈ 30 | `prospera-sinistres-service` |
| 211★ | Clore, sortir, rouvrir | **C** | S7 | ≈ 25 | `prospera-sinistres-service` |
| 213★ | Retrouver : recherche unique, fiche, réclamations | **C** | S7 | ≈ 25 | `prospera-sinistres-service` |
| 212★ | Recours et fraude | **C** | S8 | ≈ 30 | `prospera-sinistres-service` |
| 216★ | Pilotage et contrôle interne | **C** | S8 | ≈ 30 | `prospera-sinistres-service` |
| 214★ | Pièces (en mince ; GED et OCR de lot après) | D | S7-S8 | ≈ 20 | `document-service` |
| 215★ | Contrats lus, provision (reste) | D | S6 | ≈ 6 | `prospera-assurance-service` |
| 231★ | Créance et amendement de `paiement` (reste ; avant 210) | D | S6 | ≈ 6 | `prospera-paiement-service` (prêt) |
| 160★ (assurance) | Offre d'essai et jeu de l'assurance pour le 15/01 | D | S6-S7 | ≈ 15 | `prospera-plateforme` (jeu) ; l'offre au catalogue : demande à B |
| 217★ | IA de l'assurance pour la démo (propositions à provenance) | B | S8 | ≈ 25 | `prospera-ia-service` |
| 218★ | IA avancée : orientation, devis, complétude, refus | B | S11-S12 | ≈ 30 | `prospera-ia-service` |
| 219★ | Reprise des archives, vie en parallèle | **C** | S11 | ≈ 30 | `prospera-sinistres-service` |
| 220★ | Prévenir : notification, relais, portail des cabinets (reste) | D | S9-S10 | ≈ 25 | `prospera-notification-service` (relais après 262) |
| 221★ | **Montage de l'instance de l'assureur** (non placé jusqu'ici) | **B** | S10 | ≈ 30 | `agent-instance`, `centrale-service` |
| 149★, 150★, 151★ (restes) | Confiance hors ligne, sanction de la licence, mise à jour (non placés) | **B** | S9 | ≈ 40 | `agent-instance`, `centrale-service` |
| 262★ | `prospera-relais` (avant 220 et le site de l'assureur) | **B** | S9 | ≈ 30 | `prospera-relais` |
| 264★ (Mobile Money sortant) | Règlement des sinistres par Mobile Money | B | S10 | ≈ 20 | `prospera-paiement-service` |
| Écrans | Modules `sinistres`, `expertises`, `assurance`, PRA-15 (Administration 2) | **A** | S6 → S12 | ≈ 230 | `prospera-app` |

### 2.4 Ce dont l'assurance dépend : l'IA commune et la Reprise (priorité 2)

| Épic | Objet | Groupe | Semaine | Points | Dépôt |
|---|---|:-:|---|--:|---|
| 245★ (avec 095) | Socle de `prospera-ia-service` | **B** | S6-S7 | ≈ 30 | `prospera-ia-service` |
| 246★ (avec 097, 098) | Contrat de proposition, port unique, registre | **B** | S6-S7 | ≈ 30 | `prospera-ia-service` |
| 247★ | Garde-fous | **B** | S7 | ≈ 25 | `prospera-ia-service` |
| 248★ | Catalogue des capacités, niveaux, premiers packs | **B** | S7 | ≈ 30 | `prospera-ia-service` |
| 250★ | Capacités de lecture : pièces, cohérence, fraude | **B** | S7-S8 | ≈ 30 | `prospera-ia-service` |
| 251★ | Langage et calcul (la part de l'assurance) | **B** | S8 | ≈ 25 | `prospera-ia-service` |
| 253★ | Copilot en texte, lecture seule | B | S9 | ≈ 25 | `prospera-ia-service` |
| 255 (avec 096) | Passerelle de langage, modèle ouvert (après le choix du 11/01) ; débloque 1207 de D | B | S10 | ≈ 25 | `prospera-ia-service` |
| 162★ | `prospera-adaptateurs` : lire un fichier du client | **D** | S6 | ≈ 30 | `prospera-adaptateurs` |
| 163★ | Le lot de la Reprise : déposer, lire, contrôler, rapporter | **D** | S7 | ≈ 30 | `reprise-service` |
| 164★ | Valider, livrer, retrouver ses données | **D** | S8 | ≈ 25 | `reprise-service` |
| 165★ | Points d'import : `pdv` (D, S8), `sinistres` (C, S7), `assurance` (D, S9), `catalogue` et `stock` (C, S9-S10) | chaque titulaire | S7 → S10 | ≈ 30 | chaque dépôt |
| 166★ | Feu vert, reprise fraîche, écart nul (avant toute mise en service) | **D** | S9 | ≈ 25 | `reprise-service` |
| 168★ | Les reprises de février de bout en bout | D | S11-S12 | ≈ 30 | `reprise-service` |
| Écrans | Reprise (163, 164, 166), provenance de l'IA | A | S8 → S10 | ≈ 50 | `prospera-app` |

**Pourquoi la Reprise passe en priorité 2.** Le plan dit « sans feu vert, la partie A refuse » (166) : sans Reprise,
l'assurance ne se met pas en service, et 219 (archives) en dépend. La Reprise a besoin d'une première cible : c'est le
fichier de points de vente, déjà choisi par le plan (jalon du 08/01). D a de la place en S7-S8 pour `pdv-service`.

### 2.5 Le distributeur (priorité 3)

| Épic | Objet | Groupe | Semaine | Points | Dépôt |
|---|---|:-:|---|--:|---|
| 044 → 053 | Réseau (backend) | fait (D, lot 2) | — | 0 | `reseau-service` ; écran : PRA-10 (C, S5) |
| 063, 064 | Passerelles, réponses entrantes | fait (D, l'été) | — | 0 | `prospera-notification-service` |
| 085★, 086★, 087★ | Points de vente : socle, lien au stock, portefeuille | **D** | S7 | 42 | `pdv-service` |
| 091★, 092★, 093★ | Vue 360°, carte, plafond de crédit | **D** | S8 | 39 | `pdv-service` |
| 160★ (distributeur) | Démo réduite : réseau, points de vente, Reprise | D | S8 | ≈ 10 | `prospera-plateforme` (jeu) |
| 065★, 066★, 067★, 068★, 069, 070★ | Catalogue et prix résolu | **C** | S9 | 81 | `catalogue-produits-service` |
| 075★, 076★, 077★, 078★, 082★, 083★ | Stock | **C** | S10 | 83 | `stock-service` |
| 071, 073, 079 | Double tarif, import, lots | C | S11 | 42 | catalogue, stock |
| 072, 074, 080, 081 | Profil commercial, droits, valorisation, balance de stock | C | S12 | 60 | catalogue, stock |
| 084 | Capital dormant, réseau détaillant | C | S13 | 18 | `stock-service` |
| 167★ | Comptage d'ouverture du stock | C | S11 | ≈ 15 | `stock-service` |
| 263★ | Profil hébergé (AD-43) ; deuxième machine requise | **D** | S9 | ≈ 30 | infra du distributeur |
| 222★, 223★, 224★, 225★ | Socle, rôles, séries, garde-fous (restes) | D | S9-S10 | ≈ 55 | services de D (`auth-service` prêté pour 223) |
| 227★, 228★ | Référentiels, commande (restes) | D | S10-S11 | ≈ 45 | `prospera-ventes-service` |
| 229★, 230★ | Entrepôt ; facture juste (reste) | D | S11 | ≈ 50 | services de D |
| 232★, 233★ | Encaisser et prévenir ; le terrain (web) | D | S12 | ≈ 70 | services de D, `paiement` prêté |
| 235★, 226★, 244★ | Recouvrement ; jeu et recette ; reprise depuis Sage | D | S13 | ≈ 90 | services de D, `reprise-service` |
| 036★ (reste), 264 | FedaPay (STORY-247) ; Mobile Money sortant | B | S10 | ≈ 10 (+ 264 au §2.3) | `prospera-paiement-service` |
| 249★, 252, 256, 257 | IA : jugement, terrain, boucle locale, export | B | S10 → S12 | ≈ 100 | `prospera-ia-service` |
| 254 (avec 101 → 105), 261 | Agents sous mandat ; feuille de route | B | S13 | ≈ 48 | `prospera-ia-service` |
| 156 | Vagues et fenêtre N/N-1 | B | S12 | ≈ 20 | `centrale-service` |
| Écrans | PRA-12 (pdv), PRA-13 (catalogue), PRA-14 (stock), DI-01 → 11 et suivants | **A** | S8 → S13 | ≈ 220 | `prospera-app` |

### 2.6 Ce qui n'est pas placé avant le 19/02 (voir §5)

| Épic | Objet | Pourquoi |
|---|---|---|
| 180★ → 199, 160★ (IMF) | Toute la microfinance | priorité 3, ≈ 500 points sans les écrans ; démarrage après le retour de Dev A |
| 200 | Instance de l'IMF (B) | suit l'IMF |
| 234★ | Application Flutter `prospera-terrain` | ≈ 45 points ; la tournée se fait sur le web (233) en février |
| 088, 089, 090, 094 | Points de vente, non ★ | 47 points |
| 236 → 243 | Freelance, approvisionnement, conquête, équipes, croissance, finance, automatisations, tableau de bord | non ★, ≈ 200 points |
| 258, 259, 260 | Centrale de l'IA, secteurs et pays, exploitation de l'IA | ≈ 80 points |
| 038, 042 (restes) | STORY-267, STORY-287 | déjà « après février » (amendement §7) |
| 214 (GED, OCR de lot) | | déjà hors démo (amendement §6) |
| 170 → 179 | Connecteurs | hors février (AD-32), inchangé |

---

## 3. Le calendrier, S5 → S14

Capacité : **≈ 100 points par semaine pleine et par groupe** (lot 8 : ≈ 20 par jour). S5 est déjà engagée (lots 8,
coque). S6 = 14 → 18/12, puis **pause du 21/12 au 01/01**. S7 commence le 04/01. Les chiffres sont la charge placée.

### 3.1 Semaine par semaine

| Sem. | A | B | C | D |
|---|---|---|---|---|
| **S5** 07 → 11/12 | Cabinet : correctifs (100) | Lot 8 : 1192 → 1197 (100) | PRA-07, 08, 09, 10 ; écran 159 (≈ 30) | Lot 8 : fin (≈ 60) |
| **S6** 14 → 18/12 | Cabinet (50) ; écrans `sinistres` : déclarer, dossier (40) — **90** | Lot 8 : fin (40) ; 245, 246 (45) — **85** | PRA-11 ✔ 18/12 ; suites de 159 (8) ; 205 → 207, 208, 209 (75) — **83** | 201, 203, 204, 215, 231 (36) ; 160 assurance (15) ; 162 (30) — **81** |
| *21/12 → 01/01* | *pause* | *pause* | *pause* | *pause* |
| **S7** 04 → 08/01 | 🎯 cabinet clôturé (30) ; écrans instruire, expertise, décider (50) — **80** | 246, 247, 248 (70) ; 099 (11) ; 250 (15) — **96** | 210, 211, 213 (80) ; point d'import `sinistres` (6) — **86** | 202 (13) ; 085 → 087 (42) ; 163 (30) ; 214 (10) — **95** |
| **S8** 11 → 15/01 | Écrans payer, clore, polices (40) ; Reprise (25) ; PRA-12 (15) ; recette (10) — **90** | 250, 251 (40) ; 217 (25) ; 100 (13) ; recette (10) — **88** | 212, 216 (60) ; 🎯 recette de la démo de l'assurance (25) — **85** | 164 (25) ; point d'import `pdv` (6) ; 091 → 093 (39) ; 160 distributeur (10) ; 214 (10) — **90** |
| **S9** 18 → 22/01 | Écrans 208, 212, 213 (40) ; PRA-15 (20) ; 202, IA (20) — **80** | 262 (30) ; 149, 150, 151 (40) ; 253 (25) — **95** | Catalogue 065 → 070 (81) ; point d'import (6) — **87** | 263 (30) ; 166 (25) ; 220 (15) ; 222 (10) ; point d'import `assurance` (6) — **86** |
| **S10** 25 → 29/01 | Écrans 216, 220, 166 (50) ; PRA-13 (15) ; distributeur (15) — **80** | 🎯 221 (30) ; 255 (25) ; 036, 264 (30) ; recette croisée (10) — **95** | Stock 075 → 078, 082, 083 (83) ; point d'import (6) — **89** | 220 relais (10) ; 223, 224, 225 (45) ; 228 (20) ; recette croisée (10) ; 1207 (6) — **91** |
| **S11** 01 → 05/02 | PRA-14 (15) ; 219 (15) ; 227, 228, 229 (50) — **80** | 117 (20) ; 256 (25) ; 249 (25) ; 218 (15) — **85** | 219 (30) ; 167 (15) ; 071, 073, 079 (42) — **87** | 227 (25) ; 229 (35) ; 230 (15) ; 168 (15) — **90** |
| **S12** 08 → 12/02 | 230, 232, 233 (55) ; 167 (10) ; cabinet (10) — **75** | 218 (15) ; 252 (25) ; 257 (25) ; 156 (20) — **85** | 072, 074, 080, 081 (60) ; recette de l'assurance (20) — **80** | 232, 233 (70) ; 168 (15) — **85** |
| **S13** 15 → 19/02 | 235, 226, 244 (40) ; 🎯 recettes de mise en service (30) — **70** | 🎯 site de l'assureur (30) ; 254, 261 (48) — **78** | 🎯 assurance : corrections (30) ; 084 (18) ; recette du distributeur (30) — **78** | 235 (35) ; 226 (20) ; 244 (35) — **90** |
| **S14** 22 → 26/02 | Réserve | Réserve | Réserve | Réserve |
| **Total S6 → S13** | **645** / 800 | **707** / 800 | **675** / 800 | **708** / 800 |

**Marge.** ≈ 12 à 20 % par groupe, plus S14. Elle couvre des estimations un peu basses, pas une erreur d'un facteur
deux. Si une semaine glisse, on coupe d'abord **dans la priorité 3** (§5).

### 3.2 Le chemin de la démo du 15/01, tenu en premier

| Ligne de la démo | Chaîne | Qui | Fin |
|---|---|---|---|
| Plateforme | PRA-07 → 11, offres d'essai (moteur fait) | C, B | 18/12 |
| Cabinet | écran 159 → cabinet clôturé | C puis A | 18/12, puis 08/01 |
| **Assurance** | 205 → 209 (S6) → 210, 211, 213 (S7) → écrans (S6 → S8) → 160 assurance (S6-S7) → recette `DECLARE` → `CLOTURE` (S8) | C, A, D | 15/01 |
| IA à provenance (règle N0) | 245, 246 (S6-S7) → 247, 248 (S7) → 250, 251, 217 (S8) | B | 15/01 |
| Distributeur (réduit) | 162 (S6) → 085 → 087, 163 (S7, rapport du 08/01) → 164, 091 → 093, PRA-12 (S8) | D, A | 15/01 |
| Microfinance | — | — | **non montrée** |

---

## 4. Les lots

Le lot 9 se lance **dès qu'un groupe est libre**, sans attendre les autres. Les fiches s'écrivent juste avant de coder
(règles des groupes §1.1). **Identifiants** : pas de réservation ; chaque fiche prend le numéro suivant de
`story_id_high_water_mark` au commit qui la crée (plage STORY-1200 → 1499) ; les écrans prennent PRA-12 → 15 et
PRA-100 → 199 (plage réservée de la coque). Une sous-session neuve par story. Une demande à un autre groupe passe avant
la story suivante.

| Lot | Groupe | Début proposé | Contenu (ordre) | Points | Stories (≈) |
|---|:-:|---|---|--:|--:|
| **9** | **C** | **dès la fusion de l'écran 159 et de PRA-10 (≈ 11/12)** | passation de `prospera-sinistres-service` (D → C) ; 205, 206, 207 (restes) → 209 → 208 → 210 → 211 → 213 → point d'import `sinistres` → 212 → 216 → recette de la démo de l'assurance | ≈ 245 | ≈ 38 |
| **9** | **D** | **dès la fin de son lot 8 (≈ 11/12)** | 231, 215, 203, 204, 201 (restes) → 160 assurance → 162 → 202 → 085 → 087 → 163 → 214 (mince) → 164 → point d'import `pdv` → 091 → 093 → 160 distributeur | ≈ 265 | ≈ 41 |
| **9** | **B** | **dès la fin de son lot 8 (≈ 14/12)** | 245 → 246 → 247 → 248 → 099 → 250 → 251 → 217 → 100 → recette de l'IA de la démo | ≈ 230 | ≈ 36 |
| **9** | **A** | **quand ses correctifs du cabinet le permettent (au plus tard le 14/12)** | cabinet (recette des quatre états, clôture du 08/01) ; écrans `sinistres` : déclarer, dossier, instruire, expertise, décider, payer, clore, polices ; écrans de la Reprise (163, 164) ; PRA-12 | ≈ 260 | ≈ 40 |
| **10** | C | 18/01 | catalogue 065 → 070 → stock 075 → 078, 082, 083 → points d'import | ≈ 175 | ≈ 27 |
| **10** | D | 18/01 | 263 → 166 → 220 → 222 → point d'import `assurance` → 223 → 224 → 225 → 228 → 1207 | ≈ 175 | ≈ 27 |
| **10** | B | 18/01 | 262 → 149, 150, 151 (restes) → 253 → 221 → 255 → 036 → 264 | ≈ 190 | ≈ 30 |
| **10** | A | 18/01 | écrans 208, 212, 213, 202, 216, 220, 166 ; PRA-15 ; PRA-13 | ≈ 160 | ≈ 25 |
| **11** | C | 01/02 | 219 → 167 → 071, 073, 079 → 072, 074, 080, 081 → 084 ; recettes de mise en service | ≈ 245 | ≈ 38 |
| **11** | D | 01/02 | 227 → 229 → 230 → 168 → 232 → 233 → 235 → 226 → 244 | ≈ 265 | ≈ 41 |
| **11** | B | 01/02 | 117 → 256 → 249 → 218 → 252 → 257 → 156 → site de l'assureur → 254 → 261 | ≈ 250 | ≈ 39 |
| **11** | A | 01/02 | PRA-14 ; écrans 219, 227 → 230, 232, 233, 235, 226, 244 ; recettes de mise en service | ≈ 225 | ≈ 35 |
| *S14* | tous | 22/02 | réserve : rien de neuf | — | — |

**Avant chaque lot**, une sous-session de C écrit son plan (format du lot 8 : titulaires, dossiers partagés,
passations limitées, ordre, décisions par défaut). Le plan du lot 9 peut s'écrire le jour où l'utilisateur valide ce
programme.

---

## 5. Ce qui ne tient pas, et ce qu'on repousse

**L'ordre de l'utilisateur fait perdre ceci, et il faut le voir :**

| Ce qui est perdu ou réduit | Jalon touché | Ce qu'on garde |
|---|---|---|
| **Démo du distributeur du 15/01 réduite** : ni catalogue, ni prix résolu, ni stock, ni IA du distributeur | 15/01 (distributeur) | réseau, points de vente (vue 360°, carte), reprise d'un fichier de points de vente |
| **Microfinance non montrée le 15/01** | 15/01 (IMF) | rien |
| **Démarrage client de la microfinance en S9 perdu** ; aucune mise en service de l'IMF en février | 18/01 et 19/02 (IMF) | l'IMF démarre au retour de Dev A (mars au plus tôt) |
| Rapport d'un fichier de points de vente au 08/01 : **tenu de justesse** (162, 085, 163 en S6-S7) | 08/01 | 🟠 : il glisse au 15/01 si 162 déborde |
| Recette croisée des deux hébergements au 29/01 : **tenue de justesse** (263 en S9) | 29/01 | 🟠 : elle peut glisser au 05/02 |
| Distributeur au 19/02 sur le **parcours « facture juste »** et la tournée sur le web ; **sans** l'application mobile (234★), le recouvrement IA, ni les modules 236 → 243 | 19/02 (distributeur) | les 22 modules attendus moins `approvisionnement`, `equipe`, `controle-gestion`, `marketing`, `studio-social`, `finance-transactions`, `automatisations`, `dashboard` |
| IA commune : 258, 259, 260 après février | — | l'IA de l'assurance et du cabinet, le Copilot en texte |

**À la recette du distributeur (C, S13), ajouté le 23/12** : reprendre les trois critères de `stories/STORY-1316.md` (qui peut être dirigeant chez un
distributeur ; l'appel de la route `dirigeant` par la partie A, groupe B ; la preuve de bout en bout).

**Repoussé au retour de Dev A (après le 19/02)** : la microfinance entière (180 → 199, 160 IMF ; 200 avec B), 234★,
088, 089, 090, 094, 236 → 243, 258 → 260, les restes de 038 et 042, la GED et l'OCR de lot, Connecteurs (inchangé).
Total ≈ 1 000 points hors écrans.

**Si la capacité manque encore** (estimations trop basses), on coupe dans cet ordre, sans toucher au cabinet ni à
l'assurance : 1) 254, 261, 256, 257, 252 (IA hors démo) ; 2) 084, 081, 080, 072, 074 (stock et catalogue non ★) ;
3) 244 (reprise depuis Sage : reprise par fichiers, faite avec le client) ; 4) 235 et 226 → S14 ; 5) le distributeur
passe à la mise en service de mars, avec Dev A. **On ne coupe jamais** : PRA-07 → 11, l'écran 159, la clôture du cabinet,
205 → 213, 216, 219, 221, 262, 166, l'IA de la démo de l'assurance.

---

## 6. Les actions de l'utilisateur, datées

| Quand | Action | Ce qu'elle débloque |
|---|---|---|
| **08 → 11/12** | Valider ce programme ; lancer le lot 9 de C et de D dès qu'ils sont libres, puis de B et de A | tout |
| **08 → 11/12** | Accepter les pertes du §5 (démo du distributeur réduite, IMF non montrée, démarrage IMF repoussé) | — |
| 08 → 11/12 | Rendre `prospera-sinistres-service` de D à C (passation au lot 9 de C) | 209 → 213 |
| 08 → 11/12 | Dire la **date de retour de Dev A** si elle est connue | §7 |
| **avant le 14/12** | Exports de l'ancien logiciel du distributeur (A-4) ; besoin réel au plus tard le **18/01** avec ce programme (224 en S10) | 224, 244 |
| **avant le 04/01** | **Infrastructure du moteur** : registre d'images, autorité de certificats, cérémonie des clés, second hôte de la centrale, second support de sauvegarde ; **deuxième machine** de l'hébergé | 148 → 151, 153, 221, 263 |
| **avant le 04/01** | **Juriste : lancer la revue juridique de l'assurance** (46 points) ; celle de l'IMF peut attendre | mise en service de l'assurance |
| **avant le 11/01** | Choix du **modèle de langage** et des paliers matériels | 255, 253 ; 1207 de D |
| **avant le 11/01** | Choix du **stockage de production** (Q-3) | 214, 221 |
| avant le 11/01 | Taille du client (A-3), gamme du jeu (A-5) ; compte WhatsApp et passerelle SMS de production | 226, 232 |
| **avant le 15/01** (au plus tard le 22/01) | **Séance d'immersion** avec la compagnie | ajustements de 205 → 209 |
| **15/01** | Compte marchand **FedaPay** | 036, 232 |
| **22/01** | Contrats **Mobile Money** (T-Money, Flooz) ; **documents de la compagnie** A-1, A-2, A-5 ; issue de la revue juridique ; mentions légales de la facture (expert-comptable du client) | 264, 210 ; 205 → 209 ; mise en service ; 230 |
| **29/01** | Documents A-4, A-6, A-7 de la compagnie ; logiciel de la compagnie (nom, API, fichiers) ; **accès au serveur de la compagnie** | 208, 207, 221 ; 203, 219 ; 221 |
| février | Juriste : loi 2019-014 avant la première signature ; GPS avant `terrain` (S12) | 157, 247, 233 |
| quand il arrive | Cabinet pilote et accès GUDEF et dimana | STORY-1102 |

Aucune action n'est requise pour **créer les dépôts** : le compte du poste est admin de l'organisation (§2.1).

---

## 7. Le retour de Dev A en février

Comme le plan de la coque §5 : **on ne lui passe que des fiches non commencées**. Une story en cours se finit par le
groupe qui l'a ouverte, et le dépôt n'est rendu qu'à la fusion de sa dernière story.

| Ce qu'on lui passe à son arrivée | Dépôts | Conflit avec un groupe |
|---|---|---|
| **Toute la microfinance** : 180 → 199, la part IMF de 160 ; 200 se fait avec B | `prospera-microfinance-service` et les dépôts neufs de l'IMF | aucun : personne n'y travaille |
| 258, 259, 260 (IA) | `prospera-ia-service`, `prospera-ia-centrale` | passation de B à la fin de son lot 11 |
| 088, 089, 090, 094 (points de vente, non ★) | `pdv-service` | passation de D à la fin de son lot 11 |
| 234★ (Flutter), 236 → 243 | dépôts du distributeur | passation de D à la fin de son lot 11 |
| Les fiches des lots 10 et 11 **non commencées** à son arrivée, s'il les veut | selon l'épic | écrites dans « Passations » du journal du titulaire |

**À son arrivée**, A, B, C et D écrivent dans leur journal la passation des fiches non commencées qu'ils lui rendent,
avec le SHA de `dev` du dépôt. S'il arrive le 01/02 (S11), il peut commencer l'IMF tout de suite, sans toucher aux lots
en cours : la mise en service de l'IMF vise alors mars.
