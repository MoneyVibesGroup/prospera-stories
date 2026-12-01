# STORY-1142 : Le plan SYSCOHADA révisé complet, chargé depuis le texte officiel

Status: done — **livrée le 2026-12-01** : bilan-service **#196** (`e9d89db`), balance-service **#181** (`d4c4620`),
prospera-comptabilite-service **#23** (`56bc40d`), platform-catalog-service **#93** (`3af822f`) ; voir « Livraison ».
Fiche écrite le 2026-12-01 par une sous-session du groupe B (lot 8, n° 1 de B,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 1 et §2.3 ; identifiant réservé le 26/11, D-L8B-1).

**Épic :** EPIC-270 · **Points :** 8 · **Dépôts :** `balance-service` (le référentiel du plan : extracteur, source,
écarts ; recopie des paquets), `bilan-service` (**la copie du plan de comptes**, dossier de B, D-L8-1 ; les deux paquets
y sont produits, D-1142-1), `prospera-comptabilite-service` (plans publiés), `platform-catalog-service` (relevé des
paquets, packs ; D-1142-9)
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1142, AC-1 → AC-6) ; plan du lot 8 §2.3 ; le texte
officiel déposé le 27/11 : `ACTE UNIFORME SYSCOHADA REVISE.pdf` (1 204 pages, sha256
`a42d966c1c5c8ce2094791c47d700f4b83758fb2b94613a24d47b381cb69ce9b`), titre VII, chapitre 2, section 3 « Liste des
comptes », **pages 223 à 276** (la page 222 est la section 2, la page 277 l'intercalaire du chapitre 3 ; le numéro
imprimé est celui de la page du PDF) ; fiches STORY-701, 1118, 1020 (D-1020-11), 671 (précédent CIMA), 1094 ; FE-159 → 165
(« Écarts ») ; code relu sur `origin/dev` : balance `1bc539d`, bilan `7f96163`, comptabilité `69ea8ab`, catalogue `480c445`.

---

## Pourquoi

Le plan publié (`syscohada-revise@2.3`, 296 comptes ; `smt-togo@1.0`, 291) s'arrête le plus souvent à trois chiffres :
ni 4452, ni 4431, ni 552, ni 891 ou 895 n'y ont leur compte. La saisie passe par la racine la plus proche, aucune écriture
produite ne peut nommer son compte, et le libellé affiché est celui de la racine. Toutes les écritures produites du lot 8
(1143 → 1164) lisent le plan complet : 1142 passe d'abord.

## Ce qui existait (relu avant d'écrire)

- Les paquets SYSCOHADA sont **produits par `bilan-service`** (`scripts/referentiels/build.mjs`, sources `plan-comptable-
  syscohada*.json`, tables de passage, postes) et **recopiés à l'octet** dans `balance-service` (D-078-2 ; dernière
  recopie : STORY-1020 pour STORY-1118, `f6d3f8f`). STORY-1118 (D) a complété en place le plan des trois versions et du
  SMT (291 et 296 comptes, D-1020-11) depuis plan-comptable-ohada.com, non depuis le texte.
- `prospera-comptabilite-service` porte un plan publié par référentiel (`plans-publies.json`, `plan-publie@1`, STORY-1094),
  généré depuis les assets de balance ; un compte propre est une subdivision d'une racine de ce plan.
- Le catalogue relève les couples packagés (`referentiels-packages.snapshot.ts`) et ses packs `distributeur` et `cabinet`
  octroient `syscohada-revise@2.3` ; `dossier-service` a un miroir des paquets (`paquets-packages.miroir.ts`).

## Contrat annoncé avant la fusion (2026-12-01)

1. **Deux paquets neufs (bumps)**, `syscohada-revise@2.4` (`e7a3d1a3f9c154c3612bd93dd9b91ed0ef162527199d8bf55f947ad14b1d902a`)
   et `smt-togo@1.1` (`e92560ddda1f8e7dc0cb8ecc5639e96102e1617835a891677759dbc75c1b1e35`), produits par `bilan-service`,
   recopiés à l'octet dans `balance-service`. `@2.1` → `@2.3` et `smt-togo@1.0` restent packagés et servis, à l'octet.
2. **Le plan de comptes** de ces deux paquets : 1 410 comptes (classes 1 à 9 ; 85 à deux chiffres, 439 à trois, 886 à
   quatre), le libellé du texte, et quatre champs **facultatifs** par compte : `sensNormal` (`DEBIT` | `CREDIT` |
   `MIXTE`), `categorie` (`BILAN` | `GESTION` | `HAO` | `HORS_BILAN` | `ANALYTIQUE`), `page` (223 à 276) ou `horsTexte`
   (motif). Les autres paquets n'ont aucun de ces champs.
3. **OpenAPI de `bilan-service`** : `CompteReferentielDto` (`GET …/bilan/referentiel/plan-de-comptes`) gagne ces quatre
   champs facultatifs (`enum` publiés) ; rien d'autre ne change. **→ A** : types à régénérer si l'écran lit le plan du
   bilan.
4. **`balance-service`** : le tag `SN` sert `@2.4` en tête (`['2.4', '2.3', '2.2', '2.1']`), le tag `SMT` passe au patron
   multi-versions (`['1.1', '1.0']`) : l'habilitation choisit, un octroi existant reste servi. La cible du tag (celle que
   réclame un refus `REFERENTIEL_NON_HABILITE`) devient `syscohada-revise@2.4` / `smt-togo@1.1`. `GET …/referentiels/
   plan-comptes` inchangé dans sa forme ; avec `@2.4`, il rend le plan officiel. Créances et dettes en devises : 413, 415
   et 404 deviennent réévaluables (D-1142-11).
5. **`prospera-comptabilite-service`** : `plans-publies.json` (`plan-publie@1`, forme inchangée) régénéré : SN ←
   `syscohada-revise@2.4`, SMT ← `smt-togo@1.1`.
6. **Catalogue** : le relevé des paquets compte seize couples ; les packs `distributeur` et `cabinet` octroient
   `syscohada-revise@2.4` (une seule version ; une base déjà semée garde `@2.3`, `$setOnInsert`).
7. **Fichiers communs (D-L8-1)** : dans `bilan-service`, `scripts/referentiels/build.mjs`, les sources
   `plan-comptable-syscohada-2.4.json` (copie), `table-de-passage-syscohada-2.4.json`, `table-de-passage-smt-1.1.json`,
   les deux assets, le registre, le pont de consolidation et le DTO ; dans `balance-service`, les deux assets et le
   registre ; dans la comptabilité, `plans-publies.json`. Aucune migration, aucun topic, aucun manifeste de module ne
   change ; aucune route neuve.

## Ce qui doit être vrai à la fin

| # | Critère (epics, STORY-1142) | Preuve |
|---|---|---|
| AC-1 | Source = le texte officiel ; chaque compte porte sa page ; le plan du livre et le fichier 01 ne sont pas la source | `extraire.mjs` (empreinte du PDF vérifiée) ; `plan-syscohada-officiel.spec.ts` (balance) et `syscohada-2.4.spec.ts` (bilan) : page de chaque compte, 687 seul hors texte ; ni 120 « report à nouveau » ni 895 « consolidation » |
| AC-2 | `syscohada-revise@2.4` et `smt-togo@1.1` : tous les comptes à 2, 3 et 4 chiffres, libellé, classe, sens normal, catégorie ; les versions publiées ne se réécrivent pas | 1 410 comptes, compte des longueurs, vocabulaires ; `@2.3` et `@1.0` à l'octet (registres, `git status` des assets après `build.mjs`) |
| AC-3 | 121, 129, 131, 139, 4431, 4435, 4441, 4449, 4451, 4452, 4454, 4455, 476, 477, 491, 552, 571, 585, 6594, 7594, 6911, 7911, 891, 895 avec leur libellé officiel | `syscohada-2.4.spec.ts` : 24 cas, libellé et page, dans `@2.4` et `smt-togo@1.1` |
| AC-4 | La table de passage donne le même poste pour chaque compte de `@2.3` et ses sous-comptes de `@2.4` (sur toute la liste) | `syscohada-2.4.spec.ts` : aucun des 1 415 numéros (`@2.3` ∪ `@2.4`) ne change de poste ; seuls 404, 413, 415 et leurs subdivisions gagnent un poste (ils n'en avaient pas) ; même mesure pour le SMT |
| AC-5 | Plan publié de la comptabilité régénéré depuis `@2.4` ; un dossier sur `@2.3` continue de saisir ; un dossier sur `@2.4` voit les libellés officiels | `plan-publie.spec.ts` (comptabilité) ; `test/referentiel.e2e-spec.ts` (balance) : org habilitée `@2.4` → plan officiel (552, 4452), `@2.3` seule toujours servie |
| AC-6 | Paquet, empreintes et copie à l'octet selon §1.7 et §1.8 | empreinte LF du plan (`067b0666…`) vérifiée des deux côtés ; garde locale de byte-identité ; assets `-text` dans balance |

## Le relevé du texte (D-1142-2 → 6)

`balance-service/scripts/referentiels/plan-syscohada/extraire.mjs` lit le PDF (hors dépôt, empreinte vérifiée) par
`pdftotext -simple -enc UTF-8` (xpdf-tools 4.00, celui de Git for Windows) page par page — `-layout` mêle deux colonnes
page 251 (4812 → 4818) —, puis écrit la source du plan et la liste des écarts
(`scripts/referentiels/plan-syscohada/ecarts-2.3-2.4.json`). Rejouer : `node scripts/referentiels/plan-syscohada/extraire.mjs
"<PDF>"` (mêmes octets). Ce qu'il décide, et qu'il écrit :

| Décidé | Où (page) | Retenu | Raison |
|---|---|---|---|
| numéro mal imprimé | 245 : « 412 Organismes Internationaux, Effets à recevoir », en subdivision après 4121, 4122, 4124 | **4125** | 412 est la tête de section ; la fratrie de 411 (4115 « organismes internationaux ») |
| numéro mal imprimé | 275 : second « 907 AUTRES ENGAGEMENTS ACCORDÉS », subdivisions 9081 → 9088 | **908** | la page 274 annonce « 905 à 908 » |
| plage | 275 : « 911 à 914 CONTREPARTIE DES ENGAGEMENTS OBTENUS, 901 à 904 » | **911 → 914**, « Contrepartie des engagements obtenus (901) »… | un compte par engagement contrepassé |
| plage | 275 : « 915 à 918 CONTREPARTIE DES ENGAGEMENTS ACCORDÉS, 905 à 908 » | **915 → 918** | idem |
| coquille | 225 : 130 « EN INSANCE D'AFFECTATION » | INSTANCE | 1301, 1309 |
| coquille | 242 : 393 « APPOVISIONNEMENTS » | APPROVISIONNEMENTS | 33 |
| coquille | 245 : 412 « CLIENTS, ÉFFETS » | EFFETS | 4121 |
| coquille | 241 : 3352 « Emballages rcupérables… » | récupérables | — |
| renvois | « (1) », « (2) » en fin de libellé (545, 4816 → 4818…) | retirés | renvois de bas de page |

**Comptes à deux chiffres imprimés deux fois** (le tableau de la classe, puis la tête de section) : la première
occurrence fait foi (D-1142-4) ; cinq ont des mots différents, listés : 27 « AUTRES IMMOBILISATIONS FINANCIÈRES »
(p. 230 ; p. 235 : « IMMOBLISATIONS »), 59 « … POUR RISQUES A COURT TERME » (p. 253 ; p. 256 : « RISQUE »), 73
« VARIATIONS DE STOCKS DE BIENS ET DE SERVICES PRODUITS » (p. 266 ; p. 268 : « DES STOCKS »), 77 « REVENUS FINANCIERS ET
ASSIMILÉS » (p. 266 ; p. 269 : « … ET PRODUITS ASSIMILÉS »), 86 « REPRISES HORS ACTIVITÉS ORDINAIRES » (p. 271 ; p. 272 :
« REPRISES DE CHARGES, PROVISIONS ET DEPRECIATIONS HAO. »).

**Le libellé est celui du texte, dans sa casse** (D-1142-2) : le texte imprime les comptes à deux et trois chiffres en
capitales, souvent sans accents (« ETABLISSEMENTS », « INTERETS ») ; les remettre en minuscules sans dictionnaire
produirait des fautes. Aucune reconstitution : « libellé officiel » au sens de l'AC-3. Un écran qui veut une autre casse
la fait à l'affichage.

**Sens normal et catégorie** (D-1142-6) : par préfixe (le plus long l'emporte), tables `SENS` et `CATEGORIES` de
l'extracteur. Classe 1 créditrice (sauf 104, 12, 13, 185, 188 mixtes ; 109, 129, 1309, 139, 186, 1962 débiteurs), 2, 3 et
5 débitrices (28, 29, 39, 56, 59 créditrices ; 58 mixte), 4 mixte par défaut avec ses comptes tranchés (40, 419, 42, 43,
441 → 443, 4441, 446, 447, 4486, 477, 479, 481, 482, 484, 49 créditeurs ; 409, 41, 421, 4287, 4387, 4449, 445, 4487, 449,
476, 478, 485, 488 débiteurs), 6 débitrice (603 mixte ; 6019, 6029, 6049, 6059, 6089 rabais obtenus créditeurs), 7
créditrice (73 mixte ; 7019 → 7069 rabais accordés débiteurs), 8 : 81, 83, 85, 87, 89 débiteurs, 82, 84, 86, 88, 899
créditeurs, 9 : 901 → 904 et 915 → 918 débiteurs, 905 → 908 et 911 → 914 créditeurs, 92 → 99 mixtes. Catégorie :
classes 1 à 5 `BILAN`, 6 et 7 `GESTION`, 81 → 86 et 88 `HAO`, 87 et 89 `GESTION`, 90 et 91 `HORS_BILAN`, 92 → 99
`ANALYTIQUE`. Ce sont des règles écrites, pas un relevé : le paquet reste `a-valider-par-expert`. Le champ s'appelle
`categorie` et non `nature` : `nature` est déjà au contrat du paquet (compte de regroupement, STORY-522).

## Les écarts entre le texte et le plan publié (`@2.3`), un par un (D-1142-k)

**Comptes de `@2.3` absents du texte** (6) :

| Compte | Libellé de `@2.3` | Au texte | Décision |
|---|---|---|---|
| 2821 | Amortissements des terrains agricoles et forestiers | 282 « AMORTISSEMENTS DES TERRAINS » (p. 236) ne porte que 2824 | **non repris** (D-1142-5) : un solde sur 2821 se rattache à 282, même poste (AJ) |
| 2825 | Amortissements des terrains de gisement | idem | **non repris**, idem |
| 4981 | Dépréciations des créances sur cessions d'immobilisations | 498 (p. 252) : **4985** « Créances sur cessions d'immobilisations » | **non repris** : le texte numérote 4985 ; 4981 se rattache à 498 (BA) |
| 4982 | Dépréciations des créances sur cessions de titres de placement | **4986** | **non repris**, idem |
| 4983 | Dépréciations des autres créances H.A.O. | **4988** | **non repris**, idem |
| 687 | Dotations aux amortissements à caractère financier | la classe 68 n'y porte que 681 (p. 265) | **gardé, `horsTexte`** : la table de passage le range en RN ; le retirer changerait son poste (AC-4). À revoir avec la table (→ C) |

Ces six numéros restent saisissables dans un dossier `@2.3` comme dans un dossier `@2.4` (subdivisions de 282, 498 ; 687
au plan) ; ils l'étaient depuis STORY-1118 seulement (D a complété le plan le 25/11 depuis un site de transcription).

**Libellés de `@2.3` que le texte dit autrement** (34 ; `@2.4` prend le texte, `@2.3` ne bouge pas) — les cinq marqués ⚠
changent de sens, pas seulement de mots :

| Compte | `@2.3` | Texte (`@2.4`), page |
|---|---|---|
| 109 | Actionnaires, capital souscrit non appelé | APPORTEURS, CAPITAL SOUSCRIT, NON APPELÉ, 224 |
| 17 | Dettes de crédit-bail et contrats assimilés | DETTES DE LOCATION ACQUISITION, 223 |
| 18 | Dettes liées à des participations et comptes de liaison | … DES ÉTABLISSEMENTS ET SOCIÉTÉS EN PARTICIPATION, 223 |
| 181 ⚠ | Dettes liées à des participations (groupe) | DETTES LIÉES À DES PARTICIPATIONS (1811 groupe, 1812 hors groupe), 228 |
| 182 ⚠ | Dettes liées à des participations (hors groupe) | DETTES LIÉES À DES SOCIÉTÉS EN PARTICIPATION, 228 |
| 211 | Frais de développement et de prospection | FRAIS DE DÉVELOPPEMENT, 230 |
| 215 | Fonds commercial et droit au bail | FONDS COMMERCIAL, 230 |
| 2193 | Logiciels | Logiciels et internet, 230 |
| 234 | Installations techniques | AMENAGEMENTS, AGENCEMENTS ET INSTALLATIONS TECHNIQUES, 232 |
| 235 | Aménagements, agencements et installations techniques | AMENAGEMENTS DE BUREAUX, 232 |
| 2393 ⚠ | Aménagements et agencements | Ouvrages d’infrastructure en cours, 233 |
| 2912 | … brevets, licences, marques concessions… | … brevets, licences, concessions et droits similaires, 237 |
| 294 | Dépréciations du matériel, du mobilier… | DÉPRÉCIATIONS DE MATÉRIEL, DU MOBILIER…, 238 |
| 2949 | Dépréciations du matériel en cours | Dépréciations de matériel en cours, 238 |
| 39 | Dépréciations des stocks | … ET ENCOURS DE PRODUCTION, 240 |
| 394 | Dépréciations des produits en cours | DÉPRÉCIATIONS DES PRODUCTIONS EN COURS, 242 |
| 441 ⚠ | État et autres collectivités publiques | ÉTAT, IMPÔT SUR LES BÉNÉFICES, 247 |
| 442 | État, impôts et taxes recouvrables sur des tiers | ÉTAT, AUTRES IMPÔTS ET TAXES, 247 |
| 46 | Associés et groupe | APPORTEURS ASSOCIÉS ET GROUPE, 244 |
| 4911, 4912 | Dépréciations des comptes clients — créances litigieuses / douteuses | Créances litigieuses / douteuses, 251 |
| 4962, 4963, 4966 | Dépréciations des comptes associés… / groupe… | Associés, comptes courants / opérations faites en commun / Groupe, comptes courants, 252 |
| 499 | Provisions pour risques à court terme (HAO) | PROVISIONS POUR RISQUES À COURT TERME, 252 |
| 566 ⚠ | Billets de trésorerie | BANQUES, CREDITS DE TRESORERIE, INTERETS COURUS, 256 |
| 59 | … (Trésorerie) | DÉPRÉCIATIONS ET PROVISIONS POUR RISQUES A COURT TERME, 253 |
| 599 | Provisions pour risques à court terme (Trésorerie) | … À CARACTÈRE FINANCIER, 256 |
| 62, 63 | Services extérieurs A / B | SERVICES EXTÉRIEURS / AUTRES SERVICES EXTÉRIEURS, 257 |
| 691, 697 | Dotations aux provisions et dépréciations d'exploitation / à caractère financier | DOTATIONS AUX PROVISIONS ET AUX DEPRECIATIONS D'EXPLOITATION / FINANCIÈRES, 265 |
| 73 | Variations des stocks de biens et services produits | VARIATIONS DE STOCKS DE BIENS ET DE SERVICES PRODUITS, 266 |
| 77 | Revenus financiers et produits assimilés | REVENUS FINANCIERS ET ASSIMILÉS, 266 |

Les postes de ces comptes ne bougent pas (AC-4), et ils sont justes au sens du texte, **sauf un** :

- **⚠ 2393 « Ouvrages d'infrastructure en cours »** : la table (depuis STORY-676) le range en `AL` (aménagements,
  agencements), d'après le libellé d'un site de transcription ; au sens du texte il va avec 233 « Ouvrages
  d'infrastructure », en `AK`. Symétriquement, 2394 et 2395 (aménagements en cours, p. 233) tombent en `AK` par le préfixe
  239. **Non corrigé** (D-1142-8) : corriger change la liasse d'un dossier qui porte un solde sur ces comptes, ce que
  l'AC-4 interdit à 1142 ; → C (la table de passage de la liasse) : à trancher dans une story à part (`@2.5`).

**Comptes du texte absents de `@2.3`** (1 119, tous ajoutés à `@2.4`, chacun avec sa page dans la source) :

- **Classe 1** (129) : 1011, 1012, 1013, 1014, 1018, 1021, 1022, 1028, 1041, 1042, 1043, 1047, 1048, 1051, 1052, 1053, 1054, 1058, 1061, 1062, 1131, 1132, 1133, 1134, 1138, 1181, 1188, 121, 129, 1291, 1292, 130, 1301, 1309, 131, 132, 133, 134, 135, 136, 137, 138, 1381, 1382, 1383, 1384, 139, 141, 1411, 1412, 1413, 1414, 1415, 1416, 1417, 1418, 148, 151, 152, 153, 1531, 1532, 154, 155, 1551, 156, 1561, 1562, 157, 158, 161, 1611, 1612, 1613, 1618, 162, 163, 164, 165, 1651, 1652, 166, 1661, 1662, 1663, 1664, 1665, 1667, 1668, 167, 1671, 1672, 1673, 1674, 168, 1681, 1682, 1683, 1684, 1685, 1686, 172, 173, 174, 176, 1762, 1763, 1764, 1768, 178, 1811, 1812, 186, 187, 191, 192, 193, 194, 195, 196, 1961, 1962, 197, 198, 1981, 1983, 1984, 1985, 1988
- **Classe 2** (176) : 2121, 2122, 2123, 2128, 2131, 2132, 2181, 2182, 2183, 2184, 2188, 219, 2198, 221, 2211, 2212, 2218, 222, 2221, 2228, 223, 2231, 2232, 2234, 2235, 2238, 224, 2241, 2245, 2248, 225, 2251, 226, 2261, 227, 228, 2281, 2285, 2286, 2288, 229, 2291, 2292, 2295, 2298, 2311, 2312, 2313, 2314, 2315, 2316, 2321, 2322, 2323, 2324, 2325, 2326, 2331, 2332, 2333, 2334, 2335, 2338, 2341, 2342, 2343, 2344, 2345, 2351, 2358, 237, 239, 2391, 2394, 2395, 2398, 2411, 2412, 2413, 2414, 2416, 2421, 2422, 2426, 2441, 2442, 2443, 2444, 2445, 2446, 2447, 2451, 2452, 2453, 2454, 2455, 2456, 2457, 2458, 2461, 2462, 2463, 2465, 2468, 247, 2471, 2472, 2478, 248, 2481, 2488, 249, 2491, 2492, 2493, 2494, 2496, 2497, 2498, 261, 262, 263, 265, 266, 268, 271, 2711, 2712, 2713, 2714, 2718, 272, 2721, 2722, 2728, 273, 2731, 2733, 2734, 2738, 274, 2741, 2742, 2743, 2744, 2745, 2746, 2748, 275, 2751, 2752, 2753, 2754, 2755, 2756, 2757, 2758, 276, 2761, 2762, 2763, 2764, 2765, 2767, 2768, 277, 2771, 2772, 2773, 2774, 278, 2781, 2782, 2784, 2785, 2788
- **Classe 3** (69) : 311, 3111, 3112, 312, 3121, 3122, 313, 3131, 3132, 318, 321, 322, 323, 331, 332, 333, 334, 335, 3351, 3352, 3353, 3358, 338, 341, 3411, 3412, 342, 3421, 3422, 343, 3431, 3432, 344, 3441, 3442, 345, 3451, 3452, 351, 3511, 3512, 352, 3521, 3522, 361, 362, 363, 3631, 3632, 3638, 371, 3711, 3712, 372, 3721, 3722, 3723, 373, 3731, 3732, 3738, 381, 382, 383, 386, 387, 3871, 3872, 388
- **Classe 4** (207) : 4011, 4012, 4013, 4016, 4017, 4021, 4022, 4023, 404, 4041, 4042, 4046, 4047, 4081, 4082, 4083, 4086, 4091, 4092, 4093, 4094, 4098, 4111, 4112, 4114, 4115, 4116, 4117, 4118, 4121, 4122, 4124, 4125, 413, 4131, 4132, 4133, 4138, 4141, 4142, 4146, 4147, 415, 4161, 4162, 4181, 4186, 4191, 4192, 4194, 4198, 4211, 4212, 4213, 4231, 4232, 4233, 424, 4241, 4242, 4245, 4248, 425, 4251, 4252, 4258, 426, 4261, 4264, 428, 4281, 4286, 4287, 4311, 4312, 4313, 4314, 4318, 432, 433, 4331, 4332, 4333, 4381, 4382, 4386, 4387, 4421, 4422, 4423, 4424, 4426, 4428, 4431, 4432, 4433, 4434, 4435, 4441, 4449, 445, 4451, 4452, 4453, 4454, 4455, 4456, 446, 4471, 4472, 4473, 4474, 4478, 4486, 4487, 449, 4491, 4492, 4493, 4494, 4495, 4496, 4497, 4499, 451, 452, 458, 4581, 4582, 461, 4611, 4612, 4613, 4614, 4615, 4616, 4617, 4618, 4619, 462, 4621, 4626, 463, 4631, 4636, 465, 466, 467, 471, 4711, 4712, 4713, 4715, 4716, 4717, 4718, 4719, 472, 4721, 4726, 473, 4731, 4732, 4733, 4734, 4739, 474, 4746, 4747, 475, 4751, 4752, 476, 477, 4781, 4782, 4783, 4784, 4786, 4788, 4791, 4792, 4793, 4794, 4797, 4798, 4811, 4812, 4813, 4816, 4817, 4818, 4821, 4822, 4851, 4852, 4853, 4854, 4855, 4857, 4858, 4985, 4986, 4988, 4991, 4997, 4998
- **Classe 5** (76) : 501, 5011, 5012, 5013, 5016, 502, 5021, 5022, 5023, 5024, 5025, 5026, 503, 5031, 5032, 5033, 5035, 5036, 504, 5042, 5043, 505, 506, 5061, 5062, 5063, 508, 511, 512, 513, 514, 515, 518, 5181, 5182, 5185, 5186, 5187, 521, 5211, 5215, 522, 523, 524, 525, 526, 5261, 5267, 531, 532, 533, 536, 538, 541, 542, 543, 544, 545, 551, 552, 553, 554, 558, 571, 5711, 5712, 572, 5721, 5722, 573, 5731, 5732, 581, 582, 585, 588
- **Classe 6** (246) : 6011, 6012, 6013, 6014, 6015, 6019, 6021, 6022, 6023, 6024, 6025, 6029, 603, 6041, 6042, 6043, 6044, 6045, 6046, 6047, 6049, 6051, 6052, 6053, 6054, 6055, 6056, 6057, 6058, 6059, 6081, 6082, 6083, 6085, 6089, 612, 613, 614, 616, 618, 6181, 6182, 6183, 621, 622, 6221, 6222, 6223, 6224, 6225, 6226, 6228, 623, 6232, 6233, 6234, 6238, 624, 6241, 6242, 6243, 6244, 6248, 625, 6251, 6252, 6253, 6254, 6255, 6257, 6258, 626, 6261, 6265, 6266, 627, 6271, 6272, 6273, 6274, 6275, 6276, 6277, 6278, 628, 6281, 6282, 6283, 6288, 631, 6311, 6312, 6313, 6314, 6315, 6316, 6317, 6318, 632, 6322, 6324, 6325, 6326, 6327, 6328, 633, 634, 6342, 6343, 6344, 6345, 6346, 635, 6351, 6358, 637, 6371, 6372, 638, 6381, 6382, 6383, 6384, 6385, 641, 6411, 6412, 6413, 6414, 6415, 6418, 645, 646, 6461, 6462, 6463, 6464, 6468, 647, 6471, 6472, 6473, 6474, 6478, 648, 651, 6511, 6515, 652, 6521, 6525, 654, 6541, 6542, 656, 657, 658, 6581, 6582, 6583, 6588, 659, 6591, 6593, 6594, 6598, 661, 6611, 6612, 6613, 6614, 6615, 6616, 6617, 6618, 662, 6621, 6622, 6623, 6624, 6625, 6626, 6627, 6628, 663, 6631, 6632, 6633, 6634, 6638, 664, 6641, 6642, 666, 6661, 6662, 667, 6671, 6672, 668, 6681, 6682, 6683, 6684, 6685, 6686, 6687, 6688, 671, 6711, 6712, 6713, 6714, 672, 6722, 6723, 6724, 6728, 673, 674, 6741, 6742, 6743, 6744, 6745, 6748, 675, 676, 677, 6771, 6772, 678, 6781, 6782, 6784, 679, 6791, 6795, 6798, 6812, 6813, 6911, 6913, 6914, 6971, 6972
- **Classe 7** (111) : 7011, 7012, 7013, 7014, 7015, 7019, 7021, 7022, 7023, 7024, 7025, 7029, 7031, 7032, 7033, 7034, 7035, 7039, 7041, 7042, 7043, 7044, 7045, 7049, 7051, 7052, 7053, 7054, 7055, 7059, 7061, 7062, 7063, 7064, 7065, 7069, 7071, 7072, 7073, 7074, 7075, 7076, 7077, 7078, 711, 712, 713, 714, 718, 7181, 7182, 7183, 721, 722, 7221, 7222, 724, 726, 734, 7341, 7342, 735, 7351, 7352, 736, 737, 7371, 7372, 751, 752, 7521, 7525, 754, 7541, 7542, 756, 758, 7581, 7582, 7588, 759, 7591, 7593, 7594, 7598, 771, 7712, 7713, 772, 7721, 7722, 773, 774, 7745, 7746, 775, 776, 777, 778, 7781, 7782, 7784, 779, 7791, 7795, 7798, 7911, 7913, 7914, 7971, 7972
- **Classe 8** (47) : 811, 812, 816, 821, 822, 826, 831, 833, 834, 835, 836, 837, 839, 841, 843, 844, 845, 846, 847, 848, 849, 851, 852, 853, 854, 858, 861, 862, 863, 864, 868, 871, 874, 878, 881, 884, 886, 888, 891, 8911, 8912, 8913, 892, 895, 899, 8991, 8994
- **Classe 9** (58) : 90, 901, 9011, 9012, 9013, 9014, 9018, 902, 9021, 9022, 9023, 9024, 9028, 903, 9031, 9032, 9033, 9038, 904, 9041, 9043, 9048, 905, 9051, 9058, 906, 9061, 9062, 9063, 9064, 9068, 907, 9071, 9072, 9073, 9078, 908, 9081, 9082, 9083, 9088, 91, 911, 912, 913, 914, 915, 916, 917, 918, 92, 93, 94, 95, 96, 97, 98, 99

## Les « Écarts » de FE-159 → FE-165 qui touchent au plan (D-L8B-3)

- **FE-161 : « compte 192 des garanties absent du plan (garantie en 1988) »** — 192 « PROVISIONS POUR GARANTIES DONNÉES
  AUX CLIENTS » est au texte (p. 228) et au plan `@2.4`. 1988 « Provisions pour divers risques et charges » (p. 229) est un
  autre compte. Réponse : **1151 lira 192** (table d'imputation), plus 1988.
- **FE-162 : « le sous-compte 552-01 par portefeuille est une convention de la maquette »** — 552 « MONNAIE
  ELECTRONIQUE - TELEPHONE PORTABLE » (p. 255) est au plan ; le texte ne le subdivise pas. Un portefeuille est un compte
  propre sous 552 (`552100`, `552200`…, `plan-publie@1` : subdivision d'une racine) : la forme « 552-01 » n'est pas un
  numéro (`MOTIF_COMPTE`). **1155** posera la convention de numérotation.
- **FE-160 : « comptes 616, 6052, 4452 à confirmer »** — confirmés : 616 « TRANSPORTS DE PLIS » (p. 259), 6052
  « Fournitures non stockables - Electricité » (p. 258), 4452 « T.V.A. récupérable sur achats » (p. 248).
- **FE-159 : « 6812 ou 6813, 4431, 552 par portefeuille »** — 6812 et 6813 (p. 265), 4431 « T.V.A. facturée sur ventes »
  (p. 247) au plan ; 552 ci-dessus. La table d'imputation est l'affaire de 1143 → 1146.
- **FE-161 : « natures HAO/financière non outillées »** — `categorie` distingue désormais `HAO` (81 → 86, 88) ; la nature
  « financière » d'une provision se lit du compte (697, 6971, 7971) : rien de plus à 1142.

## Décisions retenues par défaut (contestables)

- **D-1142-1 — Le texte se relève dans `balance-service`, le paquet se produit dans `bilan-service`.** Le plan (§1.2) met
  le référentiel à balance et « la copie du plan de comptes » à bilan ; le code produit les paquets dans bilan depuis
  ses sources (D-078-2). Les deux tiennent : l'extracteur et la source du plan vivent dans balance (dépôt de B), bilan
  en reçoit **la copie à l'octet** (`scripts/referentiels/sources/plan-comptable-syscohada-2.4.json`, empreinte LF
  vérifiée par un test des deux côtés), la déclare dans `build.mjs` et produit les deux paquets, dont les octets
  reviennent à balance (le circuit de 1118 → 1020). Fichiers communs annoncés (« ⚠ Communs »), C prévenu.
- **D-1142-2 — Libellé du texte, dans sa casse** (ci-dessus). **D-1142-3** — numéros mal imprimés et plages (ci-dessus).
  **D-1142-4** — la première occurrence d'un compte à deux chiffres fait foi.
- **D-1142-5 — Six comptes de `@2.3` absents du texte** : cinq non repris, 687 gardé `horsTexte` (ci-dessus).
- **D-1142-6 — Sens normal et catégorie par règles écrites** ; champ `categorie`, pas `nature`.
- **D-1142-7 — Tables propres à `@2.4` et `smt-togo@1.1`** : 404 (« Fournisseurs, acquisitions courantes
  d'immobilisations ») avec 401, 402, 408 (DJ ; SMT PA4), 413 (« Clients, chèques, effets et autres valeurs impayés »)
  et 415 (« Clients, effets escomptés non échus ») avec 411 → 418 (BI ; SMT AC3) : comptes de bilan du texte qu'aucun
  préfixe de `@2.3` ne rangeait, que la garde de STORY-1118 refuse de packager sans poste. Aucun préfixe de `@2.3` ne
  change de poste (mesuré sur toute la liste). Postes, notes, paquet fiscal : ceux de `@2.3`.
- **D-1142-8 — 2393 / 2394 / 2395 signalés, non corrigés** (AC-4) : → C.
- **D-1142-9 — `@2.4` est la cible des nouveaux octrois** : tête du pont `SN` de balance, packs du catalogue ; `SMT`
  sert `@1.1` puis `@1.0`. Le catalogue n'octroie rien de lui-même : une base déjà semée garde `@2.3` (semis en
  `$setOnInsert`) ; un `PATCH` du pack, ou une base neuve, bascule. Pas de migration d'octrois (comme 701, 671).
- **D-1142-10 — Un plan publié par référentiel dans la comptabilité** (`plan-publie@1` inchangé) : SN = `@2.4`, SMT =
  `@1.1`. Un dossier tenu sur `@2.3` continue de saisir (tout compte de `@2.3` est au plan `@2.4` ou subdivise un compte
  du texte) et voit les libellés du texte ; c'est voulu (le texte fait foi). La branche « classe 9 hors plan » (D-1094-5)
  ne sert plus qu'au SFD-BCEAO et à la CIMA.
- **D-1142-11 — 413, 415 et 404 deviennent réévaluables en devises** (balance, `creances-dettes-devises`) : la règle
  écrite y est « les comptes du poste BI / DJ de l'artefact » ; `@2.4` les y range, la règle les suit. Sur `@2.3`, ce
  sont des subdivisions de 41 et 40 : réévaluables de même.
- **D-1142-12 — Le DTO du plan de bilan publie les quatre champs** (facultatifs) : `pkg.planDeComptes` est rendu tel
  quel ; ne pas les déclarer ferait servir des champs hors contrat (piège « le BFF publiait moins que ce qu'il relayait »).
- **D-1142-13 — Le PDF n'entre dans aucun dépôt** ; l'extracteur y entre, avec l'empreinte du PDF et de la source ;
  dans l'image (CI), seuls les tests sur la source produite tournent.
- **D-1142-14 — Sans pile Docker** : aucun module, fournisseur, dépendance ni Dockerfile neuf (données, registres,
  DTO facultatif, tests) ; preuves par les suites des quatre services sous Node 25, et les suites rouges du poste
  (client Kafka de Confluent) qui touchent la story rejouées avec une doublure du client.

## Demandes

- **→ D** (`dossier-service`, prêté à D) : ajouter `syscohada-revise@2.4` et `smt-togo@1.1` au miroir
  `src/modules/pays/paquets-packages.miroir.ts` (patron de STORY-701/671 : zone OHADA, pays, `packageDans`
  `['balance-service', 'bilan-service']`) ; `registre-pays.coherence.spec` (garde locale qui lit les dépôts voisins)
  rougit sur le poste jusque-là. Information, non bloquant.
- **→ C** (table de passage de la liasse, `bilan-service`) : 2393 / 2394 / 2395 (D-1142-8) ; 687 « hors texte » dans
  la table (RN). Décision attendue, aucune urgence.
- **→ A** (information) : `CompteReferentielDto` de bilan gagne quatre champs facultatifs ; le plan servi aux dossiers
  `@2.4` porte les libellés du texte (capitales pour 2 et 3 chiffres) ; la console (`referentiels-servis.ts`, miroir
  manuel) peut citer `syscohada-revise@2.4` et `smt-togo@1.1` ; aucun écran débloqué par 1142 seule (FE-159 → 165 attendent
  1143 → 1164).

## Hors périmètre

- La table d'imputation (nature d'opération → compte) : 1143 → 1146, 1149 → 1155.
- Le fonctionnement des comptes (pages 279 et suivantes) : pas relevé ; le sens normal est déduit par règles.
- Les paquets `@2.1` → `@2.3`, `zone-franche-togo@1.0`, `smt-togo@1.0` : inchangés à l'octet.
- La correction de la table pour 2393 / 2394 / 2395 (D-1142-8).

## Livraison (2026-12-01)

Annonce et fiche fusionnées avant le code : stories **#1101** (`main` `572f823`). Code fusionné en rebase, arbres
identiques à la branche poussée, sans PR de C ou D en vol dans ces dépôts :

| Dépôt | PR | `dev` | Commits |
|---|---|---|---|
| `bilan-service` | #196 | `e9d89db` | build.mjs (deux bumps, normPlan, vocabulaires), copie du plan, tables `@2.4` et SMT `@1.1`, assets, registre, pont de consolidation, DTO, `syscohada-2.4.spec.ts` et six gardes d'énumération |
| `balance-service` | #181 | `0ed626d`, `447e598`, `d4c4620` | extracteur, source et écarts ; assets, registre, pont `SN`/`SMT`, réévaluation 413/415/404, specs, e2e ; garde du pont SMT |
| `prospera-comptabilite-service` | #23 | `56bc40d` | `generer.mjs`, `plans-publies.json`, specs |
| `platform-catalog-service` | #93 | `3af822f` | relevé des paquets, packs, specs |

### Preuves (Node 25 sur le poste, sans Docker : D-1142-14)

- **Extraction** : `extraire.mjs` rejoué deux fois sur le PDF, mêmes octets ; empreinte de la source `067b0666…` vérifiée
  dans balance (`plan-syscohada-officiel.spec.ts`, 7 tests) et sur la copie de bilan (`syscohada-2.4.spec.ts`, 51 tests).
- **bilan-service** : `src/modules/bilan/referentiel` 46 suites vertes ; suite complète 12 689 verts, 14 suites rouges du
  poste rejouées avec une doublure du client Kafka (config jest hors dépôt) : 292/293, la seule rouge est
  `dossier-scope.invariant` (rouge connue de `dev`) ; e2e `referentiels-catalogue` 13/13 ; `nest build` 0.
- **balance-service** : unitaires 5 950 verts (rouges du poste : binding Kafka, `devise-paquet.exhaustivite` aux chemins
  Windows, `export-balance` vert seul) ; e2e `referentiel` (56, dont deux neufs : AC-5), `suggestion`, `tpu`, `balance`,
  `inventaire` : 212/212 ; `nest build` 0.
- **comptabilité** : unitaires 1 067 verts (4 suites rouges du poste, binding et copies voisines) ; `nest build` 0.
- **catalogue** : `referentiels-cites`, `packs` 145/145 ; essai, installation, octroi, suspension 114/114 ; e2e
  `essais-console` 17/17 ; `nest build` 0.
- **Lint** des fichiers touchés : 0 partout (`--max-warnings 0`).
- **Mutations** : extracteur **12/12** (sur une copie : corrections 412 et 907 retirées, plages, tête de classe sans
  chiffre, suites de libellé ignorées, renvois gardés, coquille 130, doublon pris à la seconde occurrence, 687 non gardé,
  sens de 445, catégorie de 88 — source différente ou levée ; empreinte du PDF ignorée — un autre PDF passe) ; services
  **11/11** (413 ou 404 non réévaluables, `SN` encore `@2.3` en tête, `SMT` sans `@1.0` — **survivante d'abord, tuée par une
  garde ajoutée**, `d4c4620` —, empreinte de `@2.4` fausse au registre, plan publié SN depuis `@2.3`, page ou sens normal
  non portés par `build.mjs`, `@2.4` sur la table de `@2.3` ou 413 retiré — le générateur lève —, copie du plan altérée).
- **Verrou Docker** : jamais pris (aucune pile).

### Écarts à l'annonce

Aucun. Une garde ajoutée après l'annonce (pont `SMT`), sans changement de contrat.
