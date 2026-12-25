# STORY-1392 : les faits « ouvert », « clôturé », « rouvert » ; la carte brune et la compagnie adverse

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25 : sinistres PR **#64** (`MNV-1392`, base `MNV-1369`) et plateforme PR **#88** (`MNV-1392`, base `MNV-1350`), non fusionnées.

**Complexité :** moyenne. **Épic :** EPIC-216 — **Dépôts :** `prospera-sinistres-service`, `prospera-plateforme`.
**Lot :** poste 2, lot 10 (demandes de STORY-1367). **Dépend de :** 991, 1000, 1350, 1367, 1369 (tête de pile `MNV-1369`).
**Ancrage :** FR-269 (amendement du 25/12, §8), FR-266 ; AD-4, AD-6, AD-8, AD-16, AD-23, AD-26 ; table des transitions 2026.2.
**Hors story :** `paiement`, `sinistres.sortie.decidee@1` et les autres faits au manifeste non émis, la procédure entre bureaux de la carte brune, tout écran, tout fichier Docker, `prospera-assurance-service`.

## Pourquoi

Les états T1 et T2 (1367) ne peuvent ni compter la carte brune, ni nommer la compagnie adverse ; le registre et `assurance` attendent les faits « ouvert », « clôturé », « rouvert », déclarés au manifeste mais jamais émis.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `sinistres.dossier.ouvert@1` part une seule fois par dossier, au premier passage au statut `OUVERT` (transitions 1 et 3), dans la transaction de la transition ; un retour à `OUVERT` après une demande de pièces n'en émet pas | tests, mutations |
| AC-2 | `sinistres.dossier.cloture@1` part à chaque passage à `CLOTURE` ; jamais au refus ni au classement sans suite | tests, mutations |
| AC-3 | `sinistres.dossier.rouvert@1` part à chaque sortie d'un statut terminal (39, 40, 41) et dit le statut quitté | tests, mutations |
| AC-4 | Aucune autre transition ni commande n'émet ces trois faits ; une commande rejouée (même clé) n'en émet pas un second ; un refus n'en émet aucun | tests |
| AC-5 | Chaque fait a son schéma dans `prospera-plateforme`, copié à l'octet ; ni montant, ni motif, ni nom | contrat, tests |
| AC-6 | La déclaration automobile saisit la carte brune (`pays`, `bureau` facultatif) ; pays hors liste : `CARTE_BRUNE_PAYS_INCONNU` ; hors automobile : `CARTE_BRUNE_HORS_AUTOMOBILE` | tests, mutations |
| AC-7 | La compagnie adverse est celle de la déclaration (`tiers.assureur`), corrigeable ensuite avec la carte brune, par commande tracée, avec auteur et historique ; dossier terminé : `DOSSIER_CLOS` | tests, e2e, mutations |
| AC-8 | `dossier.changed@1` porte `compagnieAdverse` et `carteBrune` (facultatifs, compatibles avec l'arrière) | contrat, tests |
| AC-9 | Droit par `peut()` : la correction exige `sinistres:dossier:instruire` ; portée d'écriture respectée | tests |

## Décisions retenues (contestables)

- **D-1392-1** : « ouvert » = premier passage au statut `OUVERT` (le libellé de la transition 1 : « Ouvrir »), pas l'inscription au registre (déjà `dossier.changed` version 1). Le premier passage se lit dans la piste d'audit : aucun champ neuf, les dossiers d'avant sont jugés justement.
- **D-1392-2** : `cloture` = le statut `CLOTURE` seul ; le refus et le sans suite sont l'objet de `sinistres.sortie.decidee@1` (hors story). `rouvert` = sortie d'un statut marqué `terminal` par la table.
- **D-1392-3** : émis par le service autour de la transition ; `machine/` n'est pas touchée.
- **D-1392-4** : l'auteur voyage par `auteurId` et `roleExerce`, **jamais par son nom** (AD-16 : aucune donnée personnelle directe dans un fait) ; le nom se résout à la lecture (registre des gestionnaires, puis `auth-service`, demande déjà faite en 1385). Les routes de lecture nomment déjà l'auteur connu.
- **D-1392-5** : la compagnie adverse reste un texte (aucun référentiel des compagnies dans `sinistres`), comme `tiers.assureur` ; elle n'est pas une donnée de personne.
- **D-1392-6** : la carte brune est une présence : `carteBrune: {pays, bureau?}` ; pays en code ISO parmi les États CEDEAO de la carte brune hors Togo (BJ BF CV CI GM GH GN GW LR ML NE NG SN SL) ; la liste est dans le service.
- **D-1392-7** : la correction est un état partiel : champ absent = inchangé, `null` = retiré.

## Questions au PO (défaut appliqué)

- **Q-PO-1392-1 — « Ouvert » au sens du T1 est-il l'inscription (FR-265) ou le statut `OUVERT` ?** Défaut : le fait suit le statut ; 1367 garde l'inscription, inchangée.
- **Q-PO-1392-2 — Une clôture comprend-elle le refus et le sans suite ?** Défaut : non.
- **Q-PO-1392-3 — La liste des pays comprend-elle le Mali, le Burkina et le Niger, sortis de la CEDEAO ?** Défaut : oui (ils restent dans la carte brune à la connaissance de ce poste ; à confirmer par le bureau national).

## Contrat

| Route (`/api/v1`) | Droit | Effet |
|---|---|---|
| `POST /sinistres/dossiers` (`declaration.carteBrune`) | inchangé | saisie |
| `POST /sinistres/dossiers/{id}/adverse` `{roleExerce, versionLue, cleIdempotence, compagnie?, carteBrune?}` | `sinistres:dossier:instruire` | correction tracée |

Vue du dossier : `adverse?: {compagnie?, carteBrune?, par?, roleExerce?, le?}`. Refus : `CARTE_BRUNE_PAYS_INCONNU`, `CARTE_BRUNE_HORS_AUTOMOBILE`, `AUCUNE_CORRECTION` (400), `DOSSIER_CLOS` (409).
Faits : `sinistres.dossier.ouvert@1` (`ouvertLe`), `.cloture@1` (`clotureLe`), `.rouvert@1` (`rouvertLe`, `statutAvant`) ; tous avec `dossierId`, `reference`, `volet`, `branche?`, `numeroOfficiel?`, `survenuLe`, `versionEtat` (celle du `.changed` de la même transaction), `auteurId`, `roleExerce`.
Aucune collection ni index neuf (champ `adverse` du dossier).

---

## Livraison (poste 2)

**Base :** `origin/MNV-1369` (tête de la pile sinistres). Référence avant le code, sans MongoDB : 143 suites, 2 988 tests (22 sautés, specs MongoDB).

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; suite complète avec un mongod 7.0.14 local en jeu de répliques : 148 suites passées, 1 sautée ; 3 261 tests verts, 1 sauté ; e2e 19 suites, 103 tests ; 28 mutations sur 28 rouges (une garde redondante retirée) ; contrats et registre de classification de la plateforme : 162/162 ; mongod arrêté.

**Écarts**

- « Les faits portent `nom: null` » : aucun fait de `sinistres` ne porte de champ `nom`, et AD-16 l'interdit. Les faits neufs donnent `auteurId` et `roleExerce` ; les lectures nomment l'auteur connu du registre (`adverse.parNom`). La réponse d'une commande ne le nomme pas, comme les autres commandes.
- Aucun référentiel des compagnies : la compagnie adverse est un texte (D-1392-5).
- Les dossiers ouverts avant cette story n'émettent rien rétroactivement.
- `sinistres.sortie.decidee@1` et d'autres faits du manifeste restent non émis (hors story).
- Un test du registre (1366, déclarations simultanées sur MongoDB) a rougi une fois sous charge (`ETAT_PERIME`), vert rejoué seul (50/50) : à surveiller.
- Le `npm test` complet de `prospera-plateforme` rougit ici sur `kit-cible` (modules du worktree non résolus) et ses mutations réécrivent des `src/index.ts`, restaurés.

**Reste au poste 1 :** fusionner plateforme #84 puis #88, rebaser la pile sinistres jusqu'à #63 puis #64 ; recopier les schémas à l'étiquette fusionnée (`contrat/ORIGINE-DES-SCHEMAS.json`) ; enregistrer les sujets `sinistres.dossier.ouvert|cloture|rouvert-value` ; `docker compose up`, suites Kafka et de câblage, e2e sur la pile.
