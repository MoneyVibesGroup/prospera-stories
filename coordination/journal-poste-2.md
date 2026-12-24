# Journal du poste 2

> Écrit par le poste 2 seulement. Règle : `REGLES-DES-GROUPES.md` §1.11 (décision de l'utilisateur du 2026-12-16).
> Le poste 2 code sans Docker des stories de C et de B prises en fin de liste, les rend en `code` (PR non fusionnée) ;
> le groupe titulaire les intègre sur le poste 1.

## État

| # | Story | Groupe | Dépôt | État | PR |
|:-:|---|:-:|---|---|---|
| 1 | STORY-1169 déclaration CNSS mensuelle (DRC) | C | `prospera-paie-service` | **done** (19/12) : intégrée par le poste 1, dev `4ff8690` | paie #6 |
| 2 | STORY-1278 rôle métier dans la réponse des membres | B | `prospera-auth-service` | **code** (16/12) : à intégrer par le poste 1 | auth #77 |
| 3 | STORY-1240 sept missions clés en main et compteur | C | `prospera-cabinet-service` | **done** (19/12) : intégrée par le poste 1, dev `e60e584` | cabinet #15 |
| 4 | STORY-1241 dossier pour la banque signé par le cabinet | C | `bilan-service` (module `financement`, hors des branches ouvertes de 1234 et de A) | **done** (19/12) : intégrée par le poste 1, dev `b780f85` | bilan #226 |
| 5 | STORY-1249 ancrage légal | B | `prospera-ia-service` | **done** (21/12) : intégrée par le poste 1, dev `a1b5cce` | ia #5 (rebasée sur dev le 17/12, tête e8c2315) |
| 6 | STORY-1243 statut du paquet fiscal et texte de la garantie (lot 2) | C | `prospera-fiscal-service` (module `paquets`) | **done** (19/12) : intégrée par le poste 1, dev `33edba8` | fiscal #110 |
| 7 | STORY-1284 un paquet fiscal Togo par loi de finances (lot 2) | C | `prospera-fiscal-service` (module `paquets`, après 1243) | **done** (19/12) : intégrée par le poste 1, dev `969473f` | fiscal #111 |
| 8 | STORY-1239 NAEMA facultatif, indicateurs gardés (lot 2) | C | `balance-service`, `bilan-service` (hors modules de 1234 et de A) | **done** (19/12) : intégrée par le poste 1, dev balance `5aa06f1`, bilan `8b34b8d` | balance #215, bilan #227 |
| 9 | STORY-1276 aide au contrôle fiscal (lot 2) | B | `prospera-ia-service` (sur 1249, après 1248) | **done** (21/12) : intégrée par le poste 1, dev `eac061e` | ia #10 |
| 10 | STORY-1277 optimisation fiscale légale (lot 2) | B | `prospera-ia-service` (sur 1249, après 1248) | **done** (21/12) : intégrée par le poste 1, dev `800efcc` | ia #11 |
| 11 | STORY-1262 SYCEBNL : budget, engagements, tableau d'exécution budgétaire (lot 3) | C | `bilan-service` (module `ebnl`) | **done** (19/12) : intégrée par le poste 1, dev `dcbf0e5` | bilan #231 |
| 12 | STORY-1254 bilan en langage clair, sourcé (lot 3) | B | `prospera-ia-service` (module propre, fusion après 1248) | **done** (21/12) : intégrée par le poste 1, dev `f47296f` | ia #13 |
| 13 | STORY-1281 agents sous mandat (lot 4) | D | `prospera-ia-service` (`src/modules/automatisations`) | **code** (17/12) : à intégrer par le poste 1 | ia #16 |
| 14 | STORY-1282 automatisations planifiées (lot 4) | D | `prospera-ia-service` (`src/modules/automatisations`, après 1281) | **code** (17/12) : à intégrer par le poste 1 (après #16) | ia #18 |
| 15 | STORY-1285 lettre adaptée pour un client (lot 4) | C | `prospera-cabinet-service` (module `missions`, empilée sur #15) | **done** (20/12) : intégrée par le poste 1, dev `af8b6d1` | cabinet #16 |
| 16 | STORY-1286 modèle de base 2027.1 à variantes (lot 4) | C | `prospera-cabinet-service` (module `missions`, après 1285) | **done** (20/12) : intégrée par le poste 1, dev `46fbd80` | cabinet #17 |
| 17 | STORY-1273 score de santé du dossier (lot 4) | B | `prospera-ia-service` (module propre `sante-dossier`) | **done** (24/12) : intégrée par le poste 1, dev `8b12b24` | ia #19, puis #45 |
| 18 | STORY-1251 contrôle de balance qui explique (lot 5, lot 9 du plan) | B | `prospera-ia-service` (module propre `controle-balance`) | **done** (21/12) : intégrée par le poste 1, dev `16730b5` | ia #20 |
| 19 | STORY-1250 rattachement d'un compte inconnu, écart annoncé / recalculé (lot 5, lot 9 du plan) | B | `prospera-ia-service` | **done** (21/12) : intégrée par le poste 1, dev `0e61638` | ia #21 |
| 20 | STORY-1252 trésorerie à 13 semaines et dossiers fragiles (lot 5, lot 9 du plan) | B | `prospera-ia-service` | **done** (21/12) : intégrée par le poste 1, dev `36699a3` | ia #22 |
| 21 | STORY-1253 impact d'une mesure sur le portefeuille, courrier prêt (lot 5, lot 9 du plan) | B | `prospera-ia-service` (empilée sur #22) | **done** (21/12) : intégrée par le poste 1, dev `e7d2dbc` | ia #23 |
| 22 | STORY-1264 SYCEBNL : contributions volontaires en nature (classe 9) (lot 5, lot 10 du plan) | C | `bilan-service` (module `ebnl`, empilée sur 1262) | **done** (20/12) : intégrée par le poste 1, dev `986bc70` | bilan #236 |
| 23 | STORY-1271 lecture d'une pièce que l'OCR ne lit pas (modèle de vision) (lot 5, lot 10 du plan) | B | `prospera-ia-service` (module propre `lecture-piece`) | **done** (21/12) : intégrée par le poste 1, ia #36, dev `98d666e` | ia #24 |
| 24 | STORY-1207 lecture d'une pièce par le modèle quand l'OCR échoue (lot 5, lot 10 du plan) | D | `prospera-document-service` | **code** (19/12) : à intégrer par le poste 1 (avec ia #24) | ocr #58 |
| 25 | STORY-1272 rédaction sourcée : lettre de mission, courrier, note à l'OTR, relance (lot 5, lot 10 du plan) | B | `prospera-ia-service` | **done** (23/12) : intégrée par le poste 1, ia #44, dev `7aa2e7b` | ia #25 |
| 26 | STORY-1263 SYCEBNL : suivi par bailleur (lot 5, lot 10 du plan) | C | `balance-service, bilan-service` (bilan empilée sur 1264) | **done** (21/12) : intégrée par le poste 1, dev balance `836a23c`, bilan `9fc92a3` | balance #219, bilan #237 |
| 27 | STORY-1290 envoyer en validation avec une fiche de décision préparée ; tolérances affichées au signataire, renvoi motivé (lot 6, EPIC-209) | C | `prospera-sinistres-service` | **code** (19/12) : à intégrer par le poste 1 | sinistres #34 |
| 28 | STORY-1291 appliquer la matrice de délégation à la décision ; celui qui décide ne paie pas (lot 6, EPIC-209) | C | `prospera-sinistres-service` (empilée sur 1290) | **code** (19/12) : à intégrer par le poste 1 (après #34) | sinistres #35 |
| 29 | STORY-1292 le comité sinistres : quorum, votes, procès-verbal (lot 6, EPIC-209) | C | `prospera-sinistres-service` (empilée sur 1291) | **code** (20/12) : à intégrer par le poste 1 (après #34, #35) | sinistres #36 |
| 30 | STORY-1293 l'offre définitive ou provisionnelle, envoyée sous 48 heures ouvrées (lot 6, EPIC-209) | C | `prospera-sinistres-service` (empilée sur 1292) | **code** (20/12) : à intégrer par le poste 1 (après #34, #35, #36) | sinistres #37 |
| 31 | STORY-1294 les délais légaux du corporel et la pénalité de 5 % par mois (lot 6, EPIC-209) | C | `prospera-sinistres-service` (empilée sur 1293) | **code** (20/12) : à intégrer par le poste 1 (après #34, #35, #36, #37) | sinistres #38 |
| 32 | STORY-1295 l'accord enregistré, la contre-proposition, le refus qui mène au litige, les relances d'une offre sans réponse (lot 6, EPIC-209, EPIC-211) | C | `prospera-sinistres-service` (empilée sur 1294) | **code** (20/12) : à intégrer par le poste 1 (après #34, #35, #36, #37, #38) | sinistres #39 |
| 33 | STORY-1296 l'ordre de règlement né de l'accord : stable, immuable une fois libéré, plusieurs par dossier, rejet par la comptabilité (lot 6, EPIC-210) | C | `prospera-sinistres-service` (empilée sur 1295) | ↩ **rendue au groupe C** (20/12, décision de l'utilisateur : touche au paiement) | — |
| 34 | STORY-1297 la quittance signée avant paiement, le chèque remis au guichet, le chèque non retiré (lot 6, EPIC-210) | C | `prospera-sinistres-service` (empilée sur 1296) | ↩ **rendue au groupe C** (20/12, décision de l'utilisateur : touche au paiement) | — |
| 35 | STORY-1298 les espèces plafonnées, les contrôles LBC/FT, le paiement sous 72 h, l'export pour la comptabilité (lot 6, EPIC-210) | C | `prospera-sinistres-service` (empilée sur 1297) | ↩ **rendue au groupe C** (20/12, décision de l'utilisateur : touche au paiement) | — |
| 36 | STORY-1299 clore, sortir, rouvrir : solde à zéro avec motif, refus motivé, classement sans suite, réouverture (lot 6, EPIC-211) | C | `prospera-sinistres-service` (empilée sur 1298) | ↩ **rendue au groupe C** (20/12, décision de l'utilisateur : touche au paiement) | — |
| 37 | STORY-1300 le dossier de recouvrement par tiers, ouvert depuis les créances échues (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service` | **code** (19/12) : à intégrer par le poste 1 | recouvrement #3 |
| 38 | STORY-1301 l'échelle d'escalade paramétrable et la file du jour, triée par ce qu'elle rapporte (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service` (empilée sur 1300) | **code** (19/12) : à intégrer par le poste 1 (après #3) | recouvrement #4 |
| 39 | STORY-1302 la relance qui part vraiment : WhatsApp, avec repli SMS (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service (envoi par notification)` (empilée sur 1301) | **code** (20/12) : à intégrer par le poste 1 (après #3, #4) | recouvrement #5, notification #108 |
| 40 | STORY-1303 les promesses de paiement, déplacées de paiement vers le recouvrement ; une promesse non tenue relance (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service, prospera-paiement-service (retrait du module promesses)` (empilée sur 1302) | **code** (20/12) : recouvrement #6 (base `MNV-1302`) + paiement #141 (retrait), non fusionnées : à intégrer par le poste 1 (après notification #108, recouvrement #3, #4, #5 ; #141 en dernier, après la reprise des promesses) | — |
| 41 | STORY-1304 le crédit bloqué après 60 jours d'échéance ; seul le DAF le débloque (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service, prospera-ventes-service (applique le blocage)` (empilée sur 1303) | **code** (20/12) : recouvrement #7 (base `MNV-1303`) et ventes #24 (base `dev`), non fusionnées : à intégrer par le poste 1 (après notification #108, recouvrement #3 → #6, paiement #141 après #6, puis #7 ; ventes #24 à tout moment) | — |
| 42 | STORY-1305 un paiement enregistré depuis le dossier ; le même reste dû partout (lot 6 groupe 2, EPIC-235) | D | `prospera-recouvrement-service (par paiement)` (empilée sur 1304) | ⏸ **retirée du lot par l'utilisateur (20/12), pour le moment** : non commencée, réservation levée | — |
| 43 | STORY-1306 le plan de journée et la tournée ordonnée (lot 6 groupe 2, EPIC-233) | D | `prospera-terrain-service (module terrain)` | **code** (19/12) : à intégrer par le poste 1 (terrain #5) | terrain #5 |
| 44 | STORY-1307 la visite : « Y aller », clôture à moins de 200 m ou avec un motif, une seule visite comptée (lot 6 groupe 2, EPIC-233) | D | `prospera-terrain-service (module terrain)` (empilée sur 1306) | **code** (19/12) : à intégrer par le poste 1 (après #5) | terrain #6 |
| 45 | STORY-1308 la commande et l'encaissement d'espèces en visite, la remise de caisse et son écart (lot 6 groupe 2, EPIC-233) | D | `prospera-terrain-service (vers commande et paiement)` (empilée sur 1307) | **code** (20/12) : à intégrer par le poste 1 (après #5, #6) | terrain #7 |
| 46 | STORY-1309 la vue du superviseur : la tournée telle qu'elle s'est passée (backend seul ; l'écran de prospera-app reste à D) (lot 6 groupe 2, EPIC-233) | D | `prospera-terrain-service (module terrain)` (empilée sur 1308) | **code** (20/12) : terrain #8 (`MNV-1309`, base `MNV-1308`, tête 9283f67, non fusionnée) : à intégrer par le poste 1 (après #5, #6, #7) | — |
| 47 | STORY-1322 l'index de recherche `sinistres_recherche` et la recherche unique : sept critères (nom, police, téléphone, immatriculation, numéro de sinistre, `DEC-`, `ARC-`), accents et casse ignorés, repli par préfixe, mots cumulés, téléphone à l'égalité par index aveugle, portée du rôle, 3 caractères au moins (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1295) | en cours (24/12) | — |
| 48 | STORY-1323 les filtres cumulables de la recherche, le regroupement sous la police, la ligne de résultat (origine, étape, dernière action, cote physique affichée), et la mesure de volume : 5 s au 95e centile sur 50 000 dossiers (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1322) | prévue (24/12) | — |
| 49 | STORY-1324 le journal des consultations : chaque ouverture de dossier, de fiche ou de résultat tracée (qui, quand, écran, donnée sensible lue), refus tracés, ajout seul et chaîné, lu par AUD seul, « mon historique », export (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1323) | prévue (24/12) | — |
| 50 | STORY-1325 la fiche « répondre pendant l'appel » : identité, étape, pièces x sur y, cinq montants distincts, dernière et prochaine action, fraîcheur du LC, origine, échanges ; provision et santé selon le rôle ; téléphone masqué et révélé par un geste tracé (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1324) | prévue (24/12) | — |
| 51 | STORY-1326 les réclamations des assurés : enregistrées et rattachées au dossier, accusé J+5, réponse J+30, escalade J+60 au DG, verdict fondée / non fondée avec preuve, plan d'action de la qualité à 3 réclamations sur un motif en 365 jours ; le dossier n'est jamais modifié (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1325) | prévue (24/12) | — |
| 52 | STORY-1327 la zone du tiers : le dossier de recouvrement entre dans la portée réseau (lot 7, EPIC-235) | D | `prospera-recouvrement-service (lit un fait de reseau)` (empilée sur 1304) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 53 | STORY-1328 la prévision d'encaissement et la provision, règles avec provenance (lot 7, EPIC-235) | D | `prospera-recouvrement-service` (empilée sur 1327) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 54 | STORY-1329 le terrain apprend les commerciaux et l'état des tiers, et propose le plan chaque soir (lot 7, EPIC-233) | D | `prospera-terrain-service (lit des faits de reseau et de paiement, sans toucher paiement)` (empilée sur 1309) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 55 | STORY-1330 les zones non couvertes, le recensement et le carnet de prospects (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1329) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 56 | STORY-1331 l'entonnoir et son goulot, les garde-fous de la première commande et du carnet (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1330) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 57 | STORY-1332 l'ouverture créée à la première commande livrée, sa survie à M+1 et M+3, sa valeur nette (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1331) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 58 | STORY-1333 la passation (« Transférer ») au commercial du secteur (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1332) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 59 | STORY-1334 les objectifs par zone, par commercial et par point de vente ; l'atterrissage et la projection de fin de mois (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1333) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 60 | STORY-1335 le mix produit, la marge et la distribution numérique (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1334) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 61 | STORY-1336 la visite de recouvrement : planifiée depuis le dossier, son résultat « promesse » revient au dossier (lot 7, EPIC-235) | D | `prospera-recouvrement-service et prospera-terrain-service` (empilée sur 1328 et 1335) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 62 | STORY-1337 les traités de réassurance par millésime (quote-part, excédent de sinistre), versionnés sans écraser, saisis par DT ou DG ; la cession de chaque dossier au traité en vigueur à sa date de survenance, recalculée en mouvement à chaque provision, « sans traité » jamais cédé à zéro ; le seuil de sinistre majeur repéré (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (base `dev`) | en cours (24/12) | — |
| 63 | STORY-1338 la clé de coassurance : lue du LC ou saisie avec pièce (« saisie »), somme 100 %, apériteur ou coassureur ; appliquée à la provision et à la cession ; la charge nette après coassurance puis réassurance (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1337) | prévue (24/12) | — |
| 64 | STORY-1339 l'état des provisions (PSAP) à une date d'arrêté choisie, par exercice de survenance : brut, part cédée, part des coassureurs, net, dernier mouvement ; reconstruit des mouvements, total = somme des dossiers au franc près ; colonne IBNR importée, jamais calculée ; export tableur (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1338) | prévue (24/12) | — |
| 65 | STORY-1340 l'export pour la comptabilité des provisions et des cessions (dotations, reprises, cessions) : proposition de mouvements numérotée, par période, idempotente par clé d'origine, débits = crédits, table nature → compte de la compagnie ; jamais une écriture au grand livre ; les règlements restent à paiement (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1339) | prévue (24/12) | — |

Une story « prévue » n'est **pas** réservée : seule la ligne « en cours » d'un journal de groupe et l'entrée du tracker
la réservent. Si le poste 1 en a besoin avant, il la prend et l'écrit ici.

**24/12 : lot 7 groupe 1 suite réservé** : STORY-1337 → 1340 (EPIC-215, `prospera-assurance-service`), en parallèle
de 1322 → 1326 (autre dépôt), une sous-session par story, PR empilées sur `dev`.

**24/12 : lot 7 réservé (consigne de l'utilisateur : « fais évoluer le backend des sinistres sans toucher au paiement
ni à Docker »).** STORY-1322 → 1326 (EPIC-213), une sous-session par story, PR empilées sur `MNV-1295`.

🏁 lot 6 terminé (1290 → 1295 en `code`, pile #34 → #39 à intégrer dans l'ordre)

**20/12 : lot 6 arrêté après STORY-1295 (décision de l'utilisateur).** STORY-1296 → 1299 (ordre de règlement,
quittance et chèque, espèces/LBC-FT/72 h/export, clôture) touchent au paiement : rendues au groupe C, sans fiche.

## Attribuées au poste 2, pas encore commencées (décision de l'utilisateur, 17/12)

L'utilisateur a attribué ces stories au poste 2 le 17/12, **sans lancer leur code pour l'instant**. Elles ne sont pas
réservées au tracker (règle §1.11 point 2 : la réservation se fait juste avant le code) ; **les sessions du poste 1 ne
les prennent pas sans un accord de l'utilisateur**. Quand le code est lancé, chacune est réservée comme les autres.

**17/12 : 1250 → 1253 rendues à B par l'utilisateur ; 1281 réservée (lot 4).** Aucune story attribuée en attente.

| Story | Groupe | Objet | Pts | Dépôt et module | Préalable |
|---|:-:|---|:-:|---|---|

## File d'intégration (règle §1.11 point 7 : une PR à la fin de chaque story du groupe)

Le groupe titulaire prend **la première ligne de sa file dont les préalables sont remplis**, et la coche ici
(« ✅ fusionnée le …, dev `<sha>` ») dans sa PR de docs.

**Groupe C**

| Ordre | Story | PR de code | Préalable | Intégrée |
|:-:|---|---|---|---|
| 1 | STORY-1169 DRC CNSS | paie #6 | aucun | ✅ fusionnée le 19/12, dev `4ff8690` |
| 2 | STORY-1240 missions clés en main et compteur | cabinet #15 | aucun (→ B : recopie `missions` 0.8.0) | ✅ fusionnée le 19/12, dev `e60e584` |
| 3 | STORY-1241 dossier pour la banque signé | bilan #226 | aucun ; `openapi.json` à régénérer si 1234 est fusionnée avant | ✅ fusionnée le 19/12, dev `b780f85` |
| 4 | STORY-1239 NAEMA facultatif, indicateurs gardés | balance #215 + bilan #227 | aucun ; `openapi.json` à régénérer | ✅ fusionnée le 19/12, dev balance `5aa06f1`, bilan `8b34b8d` |
| 5 | STORY-1243 statut du paquet fiscal | fiscal #110 | rebase sur 1236 si elle est fusionnée avant | ✅ fusionnée le 19/12, dev `33edba8` |
| 6 | STORY-1284 un paquet par loi de finances | fiscal #111 | #110 fusionnée (rebase sur `dev`) ; → B : publication des six paquets | ✅ fusionnée le 19/12, dev `969473f` |
| 7 | STORY-1262 budget SYCEBNL | bilan #231 | aucun ; `openapi.json` à régénérer ; conflit probable avec #227 sur `instance-c13/plan-d-*.ts` | ✅ fusionnée le 19/12, dev `dcbf0e5` (#236 reciblée sur `dev`) |
| 8 | STORY-1285 lettre adaptée | cabinet #16 | (#15 si empilée) : #15 fusionnée d'abord, #16 rebasée sur `dev` ; → B : recopie `missions` 0.9.0 | ✅ fusionnée le 20/12, dev `af8b6d1` (recopie des missions : une seule, en 0.10.0, après #17) |
| 9 | STORY-1286 modèle de base 2027.1 à variantes | cabinet #17 | #15 puis #16 fusionnées, #17 rebasée sur `dev` ; → B : recopie `missions` 0.10.0 ; ⚠ Q-PO-1286-7 avant la publication de la 2027.1 | ✅ fusionnée le 20/12, dev `46fbd80` (Q-PO-1286-7 tranchée par Fable : défaut confirmé ; → B : recopie `missions` 0.10.0 inscrite au journal de C ; 2027.1 non publiée, relecture d'un expert-comptable) |
| 10 | STORY-1264 contributions en nature SYCEBNL (classe 9) | bilan #236 | #231 fusionnée (#236 rebasée sur `dev`) ; `openapi.json` à régénérer ; e2e Mongo et lecture réelle du paquet fiscal | ✅ fusionnée le 20/12, dev `986bc70` (paquet `@2026.2` lu sur vrai fiscal-service ; défaut de l'année du paquet corrigé, Q-PO-1264-6 ; #237 reciblée sur `dev`, à rebaser `--onto origin/dev b99d5f9`) |
| 11 | STORY-1263 suivi par bailleur SYCEBNL | balance #219 + bilan #237 | #231 puis #236 fusionnées (#237 rebasée sur `dev`) ; `openapi.json` à régénérer ; conflits attendus avec #227 sur `bilan.module.ts`, `plan-d-*.ts` ; e2e Mongo (`ebnl_bailleurs`) | ✅ fusionnée le 21/12, dev balance `836a23c`, bilan `9fc92a3` (défaut de 1237 corrigé dans #237 : `projet` perdu par `PUT …/complements`) |
| 12 | STORY-1290 envoi en validation, fiche de décision, tolérances, renvoi motivé | sinistres #34 | aucun ; manifeste `sinistres` à recopier depuis le SHA fusionné de la PR de docs ; suites de câblage et Kafka, banc MongoDB réel, e2e sans stub ; première de la pile 1290 → 1299 (les suivantes s'empilent) | |
| 13 | STORY-1291 matrice de délégation appliquée à la décision, suppléance, celui qui décide ne paie pas | sinistres #35 | #34 fusionnée d'abord (#35 rebasée sur `dev`) ; manifeste `sinistres` à recopier depuis le SHA fusionné de la PR de docs de 1291 ; `docker compose up` (modèle Mongo `SinistresSuppleance`), suites de câblage et Kafka, banc MongoDB réel, e2e sans stub | |
| 14 | STORY-1292 comité sinistres, visa du DT | sinistres #36 | #34 puis #35 fusionnées d'abord (#36 rebasée sur `dev`) ; `docker compose up` (modèles Mongo `SinistresComiteComposition`, `SinistresComiteSeance`), suites de câblage et Kafka, banc MongoDB réel, e2e sans stub ; manifeste `sinistres` : origine `5ce965a9` déjà fusionnée, rien à recopier | |
| 16 | STORY-1294 les délais légaux du corporel et la pénalité de 5 % par mois | sinistres #38 | #34 → #37 fusionnées d'abord (#38 rebasée sur `dev`) ; `docker compose up` (route `delais-legaux`), suites de câblage et Kafka, banc MongoDB réel (`delaisLegaux` en Mixed), e2e sans stub ; manifeste `sinistres` : origine `7f151b7f` déjà fusionnée, rien à recopier | |
| 17 | STORY-1295 l'accord, la contre-proposition, le refus, les relances d'une offre sans réponse | sinistres #39 | #34 → #38 fusionnées d'abord (#39 rebasée sur `dev`) ; `docker compose up` (routes `offre/accord`, `offre/retour`), suites de câblage et Kafka, banc MongoDB réel (`offres.accord` en Mixed), e2e sans stub ; manifeste `sinistres` inchangé, rien à recopier | |
| 15 | STORY-1293 l'offre, envoyée sous 48 heures ouvrées | sinistres #37 | #34, #35 et #36 fusionnées d'abord (#37 rebasée sur `dev`) ; `docker compose up` (contrôleur `OffresController`), suites de câblage et Kafka, banc MongoDB réel (`offres` en Mixed), e2e sans stub ; manifeste `sinistres` : origine `7830b30a` déjà fusionnée, rien à recopier | |
| 18 | STORY-1296 l'ordre de règlement né de l'accord : identité et empreinte, libération 24 h, suspension, rejet par la comptabilité (19) | sinistres #40 (base `MNV-1295`, codée sans Docker sur le poste 1) | #34 → #39 fusionnées d'abord (#40 rebasée sur `dev`) ; `docker compose up` (routes `reglements/:ordreId/liberation` et `/suspension`), suites de câblage et Kafka des quatre topics (`sinistres.reglement.ordonne`, `.libere`, `.annule`, `sinistres.ordre.suspendu`), banc MongoDB réel (`reglements` en Mixed), e2e sans stub ; manifeste `sinistres` inchangé, rien à recopier ; **publier les quatre schémas dans `prospera-plateforme` (`contrats/assurance/sinistres/`) puis recopier à l'octet** (clé `aPublier`) ; → D : le côté paiement (consommateurs, registre par `ordreId`, `paiement.reglement.changed@1`) | |
| 19 | STORY-1297 la quittance signée avant paiement, le chèque émis (17), remis au guichet (20), opposé (21), le chèque non retiré | sinistres #41 (base `MNV-1296`, codée sans Docker sur le poste 1) | #34 → #40 fusionnées d'abord (#41 rebasée sur `dev`) ; `docker compose up` (route `reglements/:ordreId/quittance`, champs `cheque`, `remise`, `opposition` de la route unique), suites de câblage et Kafka des deux topics (`sinistres.quittance.changed`, `sinistres.remise.constatee`), banc MongoDB réel (`quittances`, `cheques`, `remise` dans `reglements` en Mixed ; `chequeDejaEmis`), e2e sans stub ; manifeste `sinistres` inchangé, rien à recopier ; **publier les deux schémas dans `prospera-plateforme` (`contrats/assurance/sinistres/`) puis recopier à l'octet** (clé `aPublier`) ; → D : points 7 → 9 du côté paiement (remise consommée, chèque par tentative, état du chèque dans `paiement.reglement.changed@1`) | |

**Groupe B**

| Ordre | Story | PR de code | Préalable | Intégrée |
|:-:|---|---|---|---|
| 1 | STORY-1278 rôle métier dans la réponse des membres | auth #77 | aucun | ✅ fusionnée le 21/12 (#80, remplace #77), dev `0f0d90a` |
| 2 | STORY-1249 ancrage légal | ia #5 | **1248 fusionnée** | ✅ fusionnée le 21/12 (#27), dev `a1b5cce` |
| 3 | STORY-1276 aide au contrôle fiscal | ia #10 | #5 fusionnée ; inscription au pack cabinet (1248) | ✅ fusionnée le 21/12 (#28), dev `eac061e` |
| 4 | STORY-1277 optimisation fiscale légale | ia #11 | #10 fusionnée ; inscription au pack cabinet (1248) | ✅ fusionnée le 21/12 (#29), dev `800efcc` |
| 5 | STORY-1254 bilan en langage clair | ia #13 | 1248 fusionnée ; inscription au pack cabinet | ✅ fusionnée le 21/12 (#30), dev `f47296f` |
| 6 | STORY-1273 score de santé du dossier | ia #19 | 1248 fusionnée ; inscription au pack cabinet (ligne `dossier/sante@1`, module à confirmer) ; conflit trivial possible avec #13 (`ia.module.ts`) | ✅ fusionnée le 24/12 (#45), dev `8b12b24` ; plateforme #71, #72, catalogue #157 |
| 7 | STORY-1251 contrôle de balance qui explique | ia #20 | 1248 fusionnée ; inscription au pack cabinet (ligne `balance/controle-explique@1`, module `balance`) ; conflit trivial possible avec #13 et #19 (`ia.module.ts`) | ✅ fusionnée le 21/12 (#31), dev `16730b5` |
| 8 | STORY-1250 rattachement d'un compte inconnu | ia #21 | 1248 fusionnée ; inscription au pack cabinet (lignes `balance/rattachement@1` et `balance/rattachement-recalcule@1`, module `balance`) ; conflit trivial possible avec #13, #19, #20 (`ia.module.ts`) | ✅ fusionnée le 21/12 (#32), dev `0e61638` |
| 9 | STORY-1252 trésorerie à 13 semaines et dossiers fragiles | ia #22 | 1248 fusionnée ; inscription au pack cabinet (ligne `cabinet/tresorerie-13-semaines@1`, module `comptabilite`) ; conflit trivial possible avec #13, #19, #20, #21 (`ia.module.ts`) | ✅ fusionnée le 21/12 (#33), dev `36699a3` |
| 10 | STORY-1253 impact d'une mesure sur le portefeuille, courrier prêt | ia #23 | **#22 fusionnée** (PR empilée, base `MNV-1252`, à rebaser sur `dev`) ; 1248 fusionnée ; inscription au pack cabinet (ligne `cabinet/impact-mesure@1`, module `comptabilite`) ; première mesure réelle à publier (C, PO) ; conflit trivial possible avec #13, #19, #20, #21, #22 (`ia.module.ts`) | ✅ fusionnée le 21/12 (#34), dev `e7d2dbc` |
| 11 | STORY-1271 lecture d'une pièce que l'OCR ne lit pas (modèle de vision) | ia #24 | 1248 fusionnée ; inscription au pack cabinet (ligne `piece/lecture@1`, module `comptabilite` à confirmer) ; un vrai modèle de vision (`LLM_MODELES_CAPACITES`) ; conflit trivial possible avec #13, #19, #20, #21, #22 (`ia.module.ts`) ; touche `passerelle/`, `capacites/fiche.ts`, `port.service.ts`, `main.ts` | ✅ fusionnée le 21/12 (#36, #24 fermée), dev `98d666e` ; plateforme #67 (`contrats-ia-v9`) |
| 12 | STORY-1272 rédaction sourcée : lettre de mission, courrier, note à l'OTR, relance | ia #25 | 1248 fusionnée ; inscription au pack cabinet (ligne `cabinet/redaction-sourcee@1`, module `missions` à confirmer) ; après 1249 : lier `ANCRAGE_REDACTION` à `AncrageLegal` ; après 1271 : crochet `verifier` de la passerelle ; conflit trivial possible avec #13, #19 → #24 (`ia.module.ts`) | ✅ fusionnée le 23/12 (#44, #25 fermée), dev `7aa2e7b` ; plateforme #69 (`contrats-ia-v11`), #70 (`contrats-ia-v12`), catalogue #156 |

**Groupe D**

| Ordre | Story | PR de code | Préalable | Intégrée |
|:-:|---|---|---|---|
| 1 | STORY-1281 agents sous mandat | ia #16 | aucun ; droits auth (→ B : `automatisations:mandat:consulter\|delivrer\|revoquer`, `:interrupteur:basculer`, `:autorite:fixer`, `:execution:demander`, `:portee:portefeuille`) ; `test/mongo/agents.mongo.spec.ts` à rejouer ; `openapi.json` à régénérer si une autre PR l'a changé | |
| 2 | STORY-1282 automatisations planifiées | ia #18 | #16 fusionnée ; capacité `cabinet/arbitrage@1` au catalogue (→ B) ; `test/mongo/regles.mongo.spec.ts`, Redis et Kafka à rejouer ; `openapi.json` à régénérer après rebase | |
| 3 | STORY-1207 lecture d'une pièce par l'assistant quand l'OCR échoue | ocr #58 | ia #24 fusionnée ; `IA_SERVICE_URL` au compose ; test Mongo de `lectureAssistant`, vrais PDF, jeton réel à rejouer | — |
| 4 | STORY-1300 le dossier de recouvrement par tiers, ouvert depuis les créances échues | recouvrement #3 | aucun ; `docker compose up`, `npm run test:int` sur vrai MongoDB (`dossiers.int-spec.ts`), 2 suites Kafka à rejouer ; droit `recouvrement:creance:abandonner` au catalogue d'auth et au rôle DAF (→ B) ; **1301 → 1305 s'empilent sur `MNV-1300`** (à fusionner dans l'ordre) | |
| 5 | STORY-1301 l'échelle d'escalade paramétrable et la file du jour, triée par ce qu'elle rapporte | recouvrement #4 (base `MNV-1300`) | **préalable : #3 fusionnée, puis rebase sur `dev`** ; `docker compose up`, `npm run test:int` (`echelle.int-spec.ts`, `dossiers.int-spec.ts`), 2 suites Kafka ; `recouvrement:regle:definir` à DIST_ADMIN et au DAF (→ B) ; **1302 → 1305 s'empilent sur `MNV-1301`** | |
| 6 | STORY-1302 la relance qui part vraiment : WhatsApp, avec repli SMS | recouvrement #5 (base `MNV-1301`), notification #108 | **préalable : notification #108 fusionnée, #3 puis #4 fusionnées, rebase sur `dev`** ; `docker compose up`, `npm run test:int` (`relances.int-spec.ts`), 2 suites Kafka + consommateur d'accusés, jeton `recouvrement-service` dans `JETONS_DE_SERVICE`, `NOTIFICATION_SERVICE_URL` / `NOTIFICATION_JETON_DE_SERVICE`, un envoi réel WhatsApp puis SMS ; **1303 → 1305 s'empilent sur `MNV-1302`** | |
| 7 | STORY-1303 les promesses de paiement déplacées de `paiement` vers le recouvrement ; une promesse non tenue relance | recouvrement #6 (base `MNV-1302`), paiement #141 | **préalable : notification #108, #3, #4, #5 fusionnées, rebase sur `dev`** ; `docker compose up` (câblage), relais Kafka et consommateurs `recouvrement-service.promesses` / `paiement-promesses`, veille BullMQ de `paiement`, `test:int` ; **reprise des promesses (`POST /recouvrement/promesses/migration`) AVANT de fusionner #141** ; recopier le manifeste `paiement` 1.8.0 au catalogue ; retirer `paiement.promesse.enregistree` du catalogue de faits | **Groupe D** |
| 8 | STORY-1304 le crédit bloqué après 60 jours d'échéance ; seul le DAF le débloque | recouvrement #7 (base `MNV-1303`), ventes #24 | **préalable : notification #108, #3, #4, #5, #6 fusionnées (paiement #141 après #6), rebase sur `dev`** ; `docker compose up` des deux services (câblage de `BlocageService`, des deux exécuteurs de palier, de `ConsommateurDesBlocages`) ; `npm run test:int` (`blocages.int-spec.ts` neuf) ; relais Kafka (`recouvrement.credit.bloque`, `.debloque`, `recouvrement.alerte-direction.emise`) et consommateur `ventes-service.blocages` sur un vrai broker ; droit `recouvrement:credit:debloquer` au DAF seul (→ B) ; régénérer `openapi.json` ; bout en bout : créance à 61 jours, commande refusée `CREDIT_BLOQUE`, déblocage par le DAF après un acompte ; ⚠ le premier balayage bloque les tiers déjà à plus de 60 jours (prévenir avant) | |
| 4 | STORY-1306 le plan de journée et la tournée ordonnée | terrain #5 | aucun ; `docker compose up`, `npm run test:int` (`plans.int-spec.ts` neuf, `instance-c13`, `parametres` mis à jour), e2e et invariants avec le vrai binding Kafka ; consommateurs `reseau.commercial.changed@1` et `paiement.creance.changed@1`, tâche du soir hors story. **1307 → 1309 s'empilent sur cette PR** (intégrer 1306 d'abord) | |
| 5 | STORY-1307 la visite : « Y aller », clôture à 200 m ou avec motif, une seule visite comptée | terrain #6 (base `MNV-1306`) | **préalable : #5 fusionnée, puis rebase sur `dev`** ; `docker compose up` ; relais Kafka de l'outbox `terrain_evenements_sortants` (patron `ventes`, STORY-1056) pour `terrain.visite.changed@1` ; e2e et invariants avec le vrai binding Kafka ; suites int déjà vertes sur MongoDB 7 local. **1308 → 1309 s'empilent sur cette PR** | |
| 6 | STORY-1308 la commande et l'encaissement d'espèces en visite, la remise de caisse et son écart | terrain #7 (base `MNV-1307`) | **préalable : #5 puis #6 fusionnées, rebase sur `dev`** ; `docker compose up` ; relais Kafka de `terrain.remise.declaree@1` ; aller-retour réel avec `ventes` et `paiement` (droits de lecture de l'historique de créance et de validation, variables `VENTES_SERVICE_URL` / `PAIEMENT_SERVICE_URL`). **1309 s'empile sur cette PR** | |
| 7 | STORY-1309 la vue du superviseur : la tournée telle qu'elle s'est passée | terrain #8 (base `MNV-1308`) | **préalable : #5, #6 puis #7 fusionnées, rebase sur `dev`** ; `docker compose up` ; relais Kafka ; régénérer `openapi.json` ; l'écran « Tournées » au **Groupe D** ; FR-108 hors de cette PR | **Groupe D** |

Demandes mécaniques à B qui accompagnent ces PR : recopie au catalogue de `paie` 0.4.0 (1169) et `missions` 0.8.0
(1240) ; publication des six paquets fiscaux de 1284 dans `balance-service`.

## Demandes reçues du poste 1

(aucune)

## Pièges du poste 2

- Le checkout `prospera-frontend-expert-comptable` du poste 2 porte 21 fichiers modifiés du 27/11 et 118 commits de
  retard : ne jamais y travailler, partir d'un worktree sur `origin/dev`.
