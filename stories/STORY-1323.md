# STORY-1323 : les filtres cumulables de la recherche, le regroupement sous la police, la ligne de résultat et la mesure de volume

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code** ; code rendu le 2026-12-24 : sinistres PR **#44** (`MNV-1323`, base `MNV-1322`), non fusionnée, à intégrer par le poste 1 après #43.

> **Amendée par STORY-1385 (2026-12-25, décision du PO) :** l'AC-12 ne vaut plus pour le **nom de l'assuré**, qui entre dans les lignes de résultat et dans les files. Le téléphone et la santé restent masqués.

**Complexité :** moyenne à forte (des filtres qui doivent dire la même chose en mémoire et en MongoDB ; une mesure qui doit donner des chiffres réels)

**Épic :** EPIC-213 (retrouver un dossier) — **Dépôt :** `prospera-sinistres-service` (module `sinistres`, dossier `recherche/`, dépôts `dossiers/`) ; aucun fait neuf, aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 7 du poste 2, n° 2 (1322 → 1326), PR empilée sur `MNV-1322`. **Dépend de :** 1322 (l'index et la recherche unique : sa ligne porte déjà volet, statut, gestionnaire, pièces manquantes, `prochainTermeLe`, nœud, dernière action), 988 (le dossier), 1004 (la portée).
**Débloque :** 1324 (le journal des consultations branche le résultat ouvert), 1325 (la fiche).
**Ancrage :** FR-150 (origine de chaque ligne, regroupement sous la police, cote physique affichée jamais cherchée, 5 s au 95e centile), FR-151 (filtres cumulables, étape et dernière action sans ouvrir), FR-250 (cible de performance) ; défauts H-119 (50 000 dossiers), H-120 (cible 1 s, non contractuelle), H-201.
**Hors 1323 :** le journal des consultations (1324) ; la fiche (1325) ; la reprise des dossiers et archives, source de la cote physique (EPIC-219) ; la projection des polices du LC (Q-PO-1322-1) ; tout écran ; tout accès au paiement.

---

## Pourquoi

Après la saisie, l'agent restreint : « mes dossiers du volet matériel, avec des pièces manquantes, hors délai ». Il lit sur la ligne l'étape et la dernière action sans ouvrir le dossier ; quand une police a trois sinistres, il les voit ensemble sous la police. Et la promesse « moins de 5 secondes » se prouve par une mesure sur 50 000 dossiers, pas par une estimation.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **Sept filtres, cumulables (ET)** : `volet`, `statuts` (l'étape), `gestionnaireId`, `sansGestionnaire`, `piecesManquantes`, `horsDelai`, `chequeARemettre` ; chacun se pose seul ou avec les autres ; le cumul ne rend que les lignes qui répondent à tous | tests purs et de service, un cas par filtre et un cumul |
| AC-2 | ⛔ **Une règle, deux exécutions** : le jugement pur (`correspond`) applique les filtres en mémoire, et le filtre Mongo les pose dans la requête ; le dépôt Mongo revérifie chaque candidat par le même jugement | test de parité : pour chaque filtre, le filtre Mongo et le jugement pur disent la même chose sur un jeu de lignes ; mutation |
| AC-3 | ⛔ **« Hors délai »** : `prochainTermeLe` de la ligne est avant l'heure de la recherche (jamais figé à l'écriture) et le dossier est actif (ni clos, ni rejeté, ni sans suite) ; un dossier sans échéance ouverte n'est jamais hors délai | tests purs avec deux heures de recherche différentes |
| AC-4 | ⛔ **Pièces manquantes** : `true` = au moins une pièce obligatoire encore attendue (`false` ne pose aucun filtre, D-1323-1) ; **sans gestionnaire** = aucun gestionnaire au dossier ; `gestionnaireId` + `sansGestionnaire` ensemble sont refusés (`FILTRES_INCOMPATIBLES`) | tests purs et de service |
| AC-5 | ⛔ **« Chèque à remettre »** se lit de l'état déjà rangé au dossier (statut `CHEQUE_A_REMETTRE`, phase 7 Payer) : aucune lecture ni écriture du paiement ; il se cumule avec les autres ; la réponse dit d'où il vient (D-1323-2) | test de service ; invariant : aucun import du paiement |
| AC-6 | ⛔ **Un filtre ne rend jamais une ligne qui n'est pas un dossier** : une « police du LC seulement » n'a ni volet, ni étape, ni gestionnaire : dès qu'un filtre est posé, elle n'est pas rendue (jamais « tout passe ») | test de service |
| AC-7 | ⛔ **Un filtre inconnu ou mal formé est refusé** (`FILTRE_INVALIDE` : volet inconnu, statut inconnu, booléen illisible) avec un message clair ; **une saisie reste obligatoire** (3 caractères au moins) : les filtres restreignent, ils ne remplacent pas la saisie | tests de service et de route |
| AC-8 | ⛔ **Les filtres ne contournent pas la portée** : un `GEST` qui filtre sur un autre volet ne voit rien (la portée se joint au filtre par ET) ; les rôles sans recherche restent refusés | test de service par rôle |
| AC-9 | ⛔ **Le regroupement sous la police** : les lignes qui portent la même police sont rendues ensemble dans `groupes` (`police` telle qu'écrite à la déclaration, `lignes`) ; une police du LC seule qui porte la même police ouvre le groupe ; les lignes sans police forment un dernier groupe sans police ; l'ordre des groupes suit la meilleure ligne de chacun ; `lignes` (la liste à plat classée) reste rendue | tests purs et de service : trois sinistres sous une police |
| AC-10 | ⛔ **La ligne de résultat** porte, sans ouvrir le dossier : `origine` et son libellé (« Dossier Prospera », « Dossier repris », « Police du LC seulement »), l'**étape** (statut et phase), la **dernière action** (date et auteur), le nombre de pièces manquantes, la prochaine échéance et `horsDelai`, le gestionnaire, la police, la **cote physique** si la ligne en a une | test de service |
| AC-11 | ⛔ **La cote physique s'affiche, jamais ne se cherche** : le champ existe à la ligne (dossiers repris, EPIC-219), est rendu, et n'entre dans aucun terme cherché : la saisie d'une cote ne retrouve rien | test pur et de service (saisir la cote exacte : « aucun résultat ») |
| AC-12 | ⛔ **Aucune donnée sensible dans la ligne** : ni nom, ni téléphone, ni pièce, ni santé ; l'auteur de la dernière action est un identifiant et un rôle | test pur (liste blanche des champs rendus) |
| AC-13 | ⛔ **La mesure de volume est un script versionné** (`scripts/mesure/mesure-recherche.ts`) : 50 000 dossiers générés (jeu déterministe), 95e centile par critère (nom, police, téléphone, immatriculation, numéro officiel, `DEC-`, `ARC-`, préfixe, mots cumulés, chaque filtre), contre la **mémoire** et, si une URI MongoDB est donnée, contre un `mongod` réel ; chiffres réels, relevés dans la fiche ; seuil de 5 s au 95e centile vérifié par le script (code de sortie) | exécution du script, sorties dans « Livraison » |
| AC-14 | **La reconstruction rattrape les champs neufs** : l'index passe en version `2026.2` (libellé de police, auteur de la dernière action, cote physique) ; une ligne `2026.1` se lit encore ; `reconstruire` la réécrit | test de service |

## Décisions retenues par défaut (contestables)

- **D-1323-1 — Les filtres restreignent la saisie, ils ne la remplacent pas.** La saisie de 3 caractères au moins reste obligatoire (H-121) : un listing « tout filtré » est le travail des files (`files/`), pas de la recherche, et le refus « jamais tous les dossiers » de 1322 reste vrai. Les filtres se cumulent par ET. Paramètres de la route : `volet`, `statuts` (liste séparée par des virgules), `gestionnaireId`, `sansGestionnaire`, `piecesManquantes`, `horsDelai`, `chequeARemettre` (booléens `true`/`false`).
- **D-1323-2 — « Chèque à remettre » est LU, pas déclaré « non disponible ».** Le dossier porte déjà le statut `CHEQUE_A_REMETTRE` (table des transitions, phase 7 Payer ; la file `guichet-cheques` de 998 le lit déjà) : le filtre est ce statut, rien d'autre. Aucune donnée du paiement n'est lue, aucune écriture, aucun fait. Si le paiement ne pose jamais ce statut sur la pile, le filtre rend zéro ligne, honnêtement : il ne ment pas. La réponse écho le filtre avec sa source (`etatDuDossier`). Un détail de chèque (numéro, date de remise) n'est pas au dossier : il n'est pas rendu.
- **D-1323-3 — « Hors délai »** : `prochainTermeLe < maintenant` (l'heure de la recherche, rendue par une horloge injectée) ET statut actif (`STATUTS_ACTIFS` de `files/`). Aucun champ figé à l'écriture : un dossier devient hors délai sans être réécrit. Le terme est celui que 988 calcule (base + suspensions), recopié dans la ligne par 1322 ; **aucun recalcul ici**.
- **D-1323-4 — « Étape » = le statut (11 statuts actifs et sorties)** ; la **phase** est une donnée de la table des transitions (`phase` du statut, version courante), rendue sur la ligne à côté du statut.
- **D-1323-5 — Le regroupement se fait sur la page rendue**, après la borne de lignes : le groupe ne renvoie que les lignes de la page (un groupe peut donc paraître incomplet si la page est coupée ; `total` dit combien répondent). Clé du groupe : la police compactée (comme l'index) ; le libellé rendu est la police telle qu'elle a été écrite à la déclaration, rangée à la ligne (`policeLibelle`).
- **D-1323-6 — La dernière action** : la date (`derniereActionLe`, déjà à la ligne) et son auteur (`modifiePar` du dossier : identifiant et rôle), l'auteur n'étant rendu que si la dernière écriture du dossier est cette action (jamais la copie dérivée du numéro officiel). Le libellé de l'action (quelle transition) n'est pas à la ligne : l'étape et la date suffisent « sans ouvrir » ; la fiche (1325) donne le détail.
- **D-1323-7 — La cote physique** : champ `cotePhysique` de la ligne, alimenté par la reprise (`SourceExterne`), jamais par un dossier de Prospera (aucune source au dossier) ; rendu tel quel ; **jamais** dans `mots`, `identifiants` ni un index.
- **D-1323-8 — L'index passe en `2026.2`** (nouveaux champs : `policeLibelle`, `derniereActionPar`, `cotePhysique`) ; la version `2026.1` reste publiée et lisible ; la reconstruction (1322) réécrit toutes les lignes ; aucune migration à la main.
- **D-1323-9 — Un point unique pour la requête MongoDB** : le dépôt et le script de mesure appellent la même fonction (`chercherDansMongo`), si bien que le chiffre mesuré est celui de la production.
- **D-1323-10 — La mesure** : 50 000 dossiers (H-119) générés de façon déterministe (graine fixe) avec la vraie fonction d'index, réponse mesurée par le vrai `RechercheService.chercher` en mémoire ; sur MongoDB, le vrai `chercherDansMongo` sur un `mongod` local lancé hors du dépôt (aucun Docker). 95e centile par critère sur 200 recherches au moins, chiffres relevés dans la fiche. Elle tourne à la main (`npm run mesure:recherche`), jamais dans la suite de tests (trop longue).
- **D-1323-11 — Refus** : `FILTRE_INVALIDE` (400), `FILTRES_INCOMPATIBLES` (400) ; les refus de 1322 ne changent pas.

## Questions au PO (défaut appliqué)

- **Q-PO-1323-1 — Faut-il un listing par filtres sans saisie ?** Défaut : non (D-1323-1) ; les files de travail le font ; à rouvrir si l'accueil le demande.
- **Q-PO-1323-2 — « Hors délai » compte-t-il les dossiers dont l'échéance est suspendue ?** Défaut : le terme réel de 988 (base + suspensions) fait foi ; une échéance arrêtée n'est pas ouverte.
- **Q-PO-1323-3 — Le filtre « étape » porte-t-il sur la phase (8) ou sur le statut (11) ?** Défaut : le statut (FR-151 dit « 11 statuts »).
- **Q-PO-1323-4 — Le détail du chèque à remettre (numéro, agence de retrait) s'affiche-t-il sur la ligne ?** Défaut : non, il n'est pas au dossier ; le jour où le paiement l'y recopiera, la fiche (1325) l'affichera.

## Contrat

**Lecture.** `GET /api/v1/sinistres/recherche?q&roleExerce&limite&volet&statuts&gestionnaireId&sansGestionnaire&piecesManquantes&horsDelai&chequeARemettre` → la vue de 1322, plus : `filtres` (écho des filtres appliqués, `chequeARemettre` avec sa source), `groupes: [{ police?, policeLibelle?, lignes }]`, et sur chaque ligne : `origineLibelle`, `etape: { statut, phase }`, `derniereAction: { le, par?: { acteurId, role } }`, `piecesManquantes`, `prochainTermeLe`, `horsDelai`, `police`, `cotePhysique`. Refus nouveaux : `FILTRE_INVALIDE`, `FILTRES_INCOMPATIBLES` (400).
**Écriture.** Aucune neuve.
**Données.** `sinistres_recherche` : champs `policeLibelle`, `derniereActionPar`, `cotePhysique` ; `versionIndex` `2026.2` ; un index `{organisationId, statut, prochainTermeLe}` pour « hors délai » ; `{organisationId, gestionnaireId}` existe.
**Faits :** aucun. **Table :** inchangée. **Manifeste :** inchangé (la route `GET …/recherche` y est déjà). **Script :** `scripts/mesure/mesure-recherche.ts`.

## Reste (hors 1323)

1324 (journal des consultations), 1325 (fiche), 1326 (réclamations) ; la reprise (cote physique, dossiers repris) ; la projection des polices du LC.

---

## Livraison (poste 2)

**2026-12-24** — `prospera-sinistres-service` **#44** (`MNV-1323`, tête `b7b9e06`, base `MNV-1322`, non fusionnée, empilée sur #43) :

- `recherche/recherche.ts` (filtres purs, regroupement, index 2026.2), `recherche.mongo.ts` (la requête MongoDB unique), `recherche.service.ts` (vue enrichie), `recherche.controller.ts` (7 paramètres), `schema-recherche.ts`, `portee/filtre-mongo.ts` (le filtre de portée, sorti du dépôt pour être partagé), `recherche-2026.2.json`, `scripts/mesure/` et `npm run mesure:recherche`.
- **Choix** : « chèque à remettre » est LU du statut `CHEQUE_A_REMETTRE` déjà au dossier (D-1323-2) : il n'a pas été déclaré « non disponible », puisque la donnée existe ; aucune lecture ni écriture du paiement. `false` ne pose pas de filtre ; la saisie reste obligatoire.
- **Défaut de 1322 trouvé et corrigé à la source** : `{...portee, organisationId, ...saisie}` écrasait la clé `$and` de la portée dès que la saisie avait deux termes ; en Mongo réel un `GEST` du volet matériel aurait vu un dossier corporel (la mémoire ne le montrait pas). Conditions jointes par un `$and` de haut niveau ; test de parité mémoire / MongoDB réel (25 questions) ; la mutation rougit 2 tests.
- **Perf corrigée** : la normalisation Unicode des numéros était refaite pour chaque ligne à chaque question ; calculée une fois par ligne.
- **Prouvé sans Docker** : 186 tests sur les 4 specs de `recherche/` (dont 25 questions rejouées contre un `mongod` 7.0.14 local, hors dépôt, arrêté ensuite) ; suite complète : 91 suites vertes, 2 rouges (`app.module.invariant`, `app-cablage.invariant`, prébuild `@confluentinc/kafka-javascript` absent sous win32), 1777 tests verts ; `nest build`, `tsc` (service et script), eslint et prettier propres ; **20 mutations rouges, 0 survivante** (dont 2 refaites car elles ne compilaient pas).
- **Mesure de volume (chiffres réels, 2026-12-24, 52 500 lignes : 40 000 dossiers, 10 000 repris, 2 500 polices du LC ; 200 questions par critère ; Node 25, poste de développement chargé)** : mémoire, 95e centile par critère de 44 à 294 ms (pire : mots cumulés nom + lieu 294 ms) ; MongoDB 7.0.14 jeu de répliques à un nœud, 95e centile de 3 à 625 ms (pire : préfixe de 4 lettres très fréquent 625 ms, p99 999 ms, max 3,6 s ; terme de 3 lettres très fréquent 402 ms) ; **le seuil de 5 s au 95e centile est tenu par chaque critère**, la cible visée de 1 s (H-120) aussi. Une première passe sur MongoDB, faite pendant que le poste était saturé, donnait 1,5 s au 95e centile (max 9 s) sur le terme court : à rejouer sur la pile.

**Reste à prouver sur le poste 1**
- `docker compose up` (aucun câblage neuf), suites de câblage et Kafka, rebase de la pile #34 → #39, #43, puis #44.
- `npm run mesure:recherche -- --mongo <uri>` sur le jeu de répliques de la pile (chiffres de production), puis `POST …/recherche/reconstruction` pour passer l'index en `2026.2` (libellé de police, auteur, cote).
- Hors 1323 : la cote physique n'a toujours pas de source (EPIC-219) ; la police du LC seule n'est toujours pas alimentée (Q-PO-1322-1).
