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
| 8 bis | STORY-1327 la zone du tiers : le dossier de recouvrement entre dans la portée réseau | recouvrement #8 (base `MNV-1304`) | **préalable : notification #108, recouvrement #3 → #7 fusionnées, rebase sur `dev`** ; `docker compose up` (câblage de `SuiviDesZones` et `ConsommateurDesZones`) ; un vrai broker avec un fait `pdv.point-de-vente.changed@1` (groupe `recouvrement-service.zones`) ; **charge utile à confirmer par pdv/reseau** ; inscrire `recouvrement` aux consommateurs de la ligne du catalogue de faits (prospera-plateforme) ; manifeste `recouvrement` 1.0.2 | **Groupe D** |
| 8 ter | STORY-1328 la prévision d'encaissement et la provision : barème par organisation, provision saisie, prévision par jour, horizon et zone | recouvrement #9 (base `MNV-1327`) | **préalable : notification #108, recouvrement #3 → #8 fusionnées, rebase sur `dev`** ; `docker compose up` (câblage de `PrevisionService`, `BaremeService`, `PrevisionController`) ; `finance-transactions` lira `GET /recouvrement/provisions` pour l'écriture 657100 / 491200 (aucune écriture ici) ; manifeste `recouvrement` inchangé (1.0.2) | **Groupe D** |
| 47 | STORY-1322 l'index de recherche `sinistres_recherche` et la recherche unique : sept critères (nom, police, téléphone, immatriculation, numéro de sinistre, `DEC-`, `ARC-`), accents et casse ignorés, repli par préfixe, mots cumulés, téléphone à l'égalité par index aveugle, portée du rôle, 3 caractères au moins (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1295) | **code** (24/12) : à intégrer par le poste 1 (après #34 → #39) | sinistres #43 |
| 48 | STORY-1323 les filtres cumulables de la recherche, le regroupement sous la police, la ligne de résultat (origine, étape, dernière action, cote physique affichée), et la mesure de volume : 5 s au 95e centile sur 50 000 dossiers (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1322) | **code** (24/12) : à intégrer par le poste 1 (après #43) | sinistres #44 |
| 49 | STORY-1324 le journal des consultations : chaque ouverture de dossier, de fiche ou de résultat tracée (qui, quand, écran, donnée sensible lue), refus tracés, ajout seul et chaîné, lu par AUD seul, « mon historique », export (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1323) | **code** (24/12) : à intégrer par le poste 1 (après #44) | sinistres #45 |
| 50 | STORY-1325 la fiche « répondre pendant l'appel » : identité, étape, pièces x sur y, cinq montants distincts, dernière et prochaine action, fraîcheur du LC, origine, échanges ; provision et santé selon le rôle ; téléphone masqué et révélé par un geste tracé (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1324) | **code** (24/12) : à intégrer par le poste 1 (après #45) | sinistres #46 |
| 51 | STORY-1326 les réclamations des assurés : enregistrées et rattachées au dossier, accusé J+5, réponse J+30, escalade J+60 au DG, verdict fondée / non fondée avec preuve, plan d'action de la qualité à 3 réclamations sur un motif en 365 jours ; le dossier n'est jamais modifié (lot 7, EPIC-213) | C | `prospera-sinistres-service` (empilée sur 1325) | **code** (24/12) : à intégrer par le poste 1 (après #46) | sinistres #47 |
| 52 | STORY-1327 la zone du tiers : le dossier de recouvrement entre dans la portée réseau (lot 7, EPIC-235) | D | `prospera-recouvrement-service (lit un fait de reseau)` (empilée sur 1304) | **code** (24/12) : recouvrement #8 (base `MNV-1304`, tête e859778) : à intégrer par le poste 1 (après #7) | — |
| 53 | STORY-1328 la prévision d'encaissement et la provision, règles avec provenance (lot 7, EPIC-235) | D | `prospera-recouvrement-service` (empilée sur 1327) | **code** (24/12) : recouvrement #9 (base `MNV-1327`, tête 854d284) : à intégrer par le poste 1 (après #8) | — |
| 54 | STORY-1329 le terrain apprend les commerciaux et l'état des tiers, et propose le plan chaque soir (lot 7, EPIC-233) | D | `prospera-terrain-service (lit des faits de reseau et de paiement, sans toucher paiement)` (empilée sur 1309) | **code** (24/12) : terrain #9 (base `MNV-1309`, tête e052d61) : à intégrer par le poste 1 (après #8) | — |
| 55 | STORY-1330 les zones non couvertes, le recensement et le carnet de prospects (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1329) | **code** (24/12) : terrain #10 (base `MNV-1329`, non fusionnée) : à intégrer par le poste 1 (après #9) | — |
| 56 | STORY-1484 le recours dans l’échéancier et la file, fait sinistres.recours.changed@1 | C | `prospera-sinistres-service`, `prospera-plateforme` | en cours (02/01/2027) | |
| STORY-1331 l'entonnoir et son goulot, les garde-fous de la première commande et du carnet (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1330) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 57 | STORY-1332 l'ouverture créée à la première commande livrée, sa survie à M+1 et M+3, sa valeur nette (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1331) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 58 | STORY-1333 la passation (« Transférer ») au commercial du secteur (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1332) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 59 | STORY-1334 les objectifs par zone, par commercial et par point de vente ; l'atterrissage et la projection de fin de mois (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1333) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 60 | STORY-1335 le mix produit, la marge et la distribution numérique (lot 7, EPIC-238) | D | `prospera-terrain-service (module conquete-objectifs)` (empilée sur 1334) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 61 | STORY-1336 la visite de recouvrement : planifiée depuis le dossier, son résultat « promesse » revient au dossier (lot 7, EPIC-235) | D | `prospera-recouvrement-service et prospera-terrain-service` (empilée sur 1328 et 1335) | réservée (24/12), codée dans l'ordre du lot 7 | — |
| 62 | STORY-1337 les traités de réassurance par millésime (quote-part, excédent de sinistre), versionnés sans écraser, saisis par DT ou DG ; la cession de chaque dossier au traité en vigueur à sa date de survenance, recalculée en mouvement à chaque provision, « sans traité » jamais cédé à zéro ; le seuil de sinistre majeur repéré (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (base `dev`) | **code** (24/12) | — |
| 63 | STORY-1338 la clé de coassurance : lue du LC ou saisie avec pièce (« saisie »), somme 100 %, apériteur ou coassureur ; appliquée à la provision et à la cession ; la charge nette après coassurance puis réassurance (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1337) | **code** (24/12) | — |
| 64 | STORY-1339 l'état des provisions (PSAP) à une date d'arrêté choisie, par exercice de survenance : brut, part cédée, part des coassureurs, net, dernier mouvement ; reconstruit des mouvements, total = somme des dossiers au franc près ; colonne IBNR importée, jamais calculée ; export tableur (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1338) | **code** (24/12) | — |
| 65 | STORY-1340 l'export pour la comptabilité des provisions et des cessions (dotations, reprises, cessions) : proposition de mouvements numérotée, par période, idempotente par clé d'origine, débits = crédits, table nature → compte de la compagnie ; jamais une écriture au grand livre ; les règlements restent à paiement (lot 7 groupe 1 suite, EPIC-215) | C | `prospera-assurance-service` (empilée sur 1339) | **code** (24/12) | — |
| 66 | STORY-1345 le cockpit des sinistres par rôle et par portée : dossiers par statut et branche, bloqués et pourquoi, sans action depuis 30 jours, charge, pièces attendues, validations en attente, délais qui expirent, indicateurs de délai et de qualité recalculés depuis les faits, chaque nombre menant à sa liste ; ce qui dépend du paiement est « non disponible » (lot 9, EPIC-216) | C | `prospera-sinistres-service` (empilée sur 1326) | **code** (24/12) : à intégrer par le poste 1 (après #47) | sinistres #48 |
| 67 | STORY-1346 le plan de contrôle exécuté sur les données (SEP-01, SEP-03, fractionnement, échantillon tiré au sort, dossiers sensibles, silences, agents sans trace, trous de la série DEC-, revue mensuelle visée), les constats qualifiés puis justifiés ou corrigés sans jamais être supprimés, les files de AUD et l'export de la piste d'audit (lot 9, EPIC-216) | C | `prospera-sinistres-service` (empilée sur 1345) | **code** (24/12) | sinistres #49 |
| 68 | STORY-1347 le dossier de contrôle pour la CRCA en un geste (un numéro ou un lot) : contrôle de complétude avant l'export, document et tableur, empreintes, journal ; pièces médicales par type seulement ; règlements et quittances « non disponibles » (lot 9, EPIC-216) | C | `prospera-sinistres-service` (empilée sur 1346) | **code** (25/12) : à intégrer par le poste 1 (après #49) | sinistres #50 |
| 69 | STORY-1348 les neuf signaux de fraude et leurs poids paramétrables, le score plafonné à 100 sur quatre niveaux, expliqué, daté et historisé, recalculé sur événement et chaque nuit, « non calculé » quand la source manque ; aucun effet sur le dossier (lot 9, EPIC-212) | C | `prospera-sinistres-service` (empilée sur 1347) | **code** (25/12) : à intégrer par le poste 1 (après #50) | sinistres #51 |
| 70 | STORY-1349 la revue humaine obligatoire et motivée (NON_REVU, EN_REVUE, ECARTE ou CONFIRME), l'avis écrit de AUD, la séparation des fonctions, la confirmation par la direction, la file priorisée par exposition, score et ancienneté (lot 9, EPIC-212) | C | `prospera-sinistres-service` (empilée sur 1348) | **code** (25/12) : à intégrer par le poste 1 (après #54) | sinistres #55 |
| 71 | STORY-1350 le dossier BLOQUE : le score écrit les signaux bloquants que la machine lit déjà, les constats de la revue ouvrent les transitions 37 et 38, l'escalade du corporel sous 3 jours ouvrés, aucun message à l'assuré ne dit « fraude » ; la suspension côté paiement est une demande au groupe C ; aucune ligne de la table des transitions modifiée (lot 9, EPIC-212) | C | `prospera-sinistres-service` (empilée sur 1349) | **code** (25/12) : à intégrer par le poste 1 (après #55) | sinistres #56 |
| 72 | STORY-1362 les droits à la place des rôles codés en dur, partie (a) : droits hors jeton `sinistres:*` et `expertises:*` et profils par défaut du vertical assurance dans `auth-service`, `peut()` lu de `GET /moi/droits` et module `sinistres` (lot 10) | C | `prospera-auth-service et prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 | sinistres #52, auth #92, catalogue #164 |
| 73 | STORY-1363 les droits, partie (b) : le module `expertises` et le reste du service passent par `peut()`, plus aucun code de rôle sur un chemin d’autorisation (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #52) | sinistres #53, auth #93 |
| 74 | STORY-1364 les délais CIMA 004/2021 en nouvelle version datée (6 mois, 1 mois après pièces complètes, 2 mois, 15 jours, 15 jours, procès-verbal 2 mois), l’ancienne version gardée, date d’effet paramétrable à confirmer par un juriste (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #53) | sinistres #54 |
| 75 | STORY-1365 les victimes non conductrices indemnisées même fautives, et les exceptions de garantie non opposables à la victime : qualité de la victime, refus et exclusion bloqués, réserve « recours contre l’assuré » (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1365` sur `MNV-1381` | sinistres #58 |
| 76 | STORY-1366 le registre des sinistres : numéro continu sans trou, par exercice de survenance, évaluations jamais écrasées, liste mensuelle et annuelle exportable ; payé et recours « non disponibles » (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1366` sur `MNV-1365` | sinistres #59 |
| 77 | STORY-1367 les états trimestriels T1 et T2 (ouverts, clos, prestations payées, recours entre compagnies et carte brune) ; ce qui lit le payé « non disponible » (lot 10) | C | `prospera-assurance-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1367` sur `MNV-1380` | assurance #33 |
| 78 | STORY-1368 le procès-verbal : réception qui arrête le suivi, relance en un geste à l’unité de police ou de gendarmerie, procès-verbal rectificatif sans écraser, dossier qui avance sans lui (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1368` sur `MNV-1388` | sinistres #62 ; stories #1987 |
| 79 | STORY-1369 la notification numérique admise avec preuve de réception : mention de dénonciation de l’offre en nouvelle version, dénonciation reçue par voie numérique, moyens en paramètre (lot 10) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #62) ; `MNV-1369` sur `MNV-1368` | sinistres #63 |
| 80 | PRA-100 écran : socle `sinistres` : descripteur, droits, « Ma journée », emplacements | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (avec sinistres #52, #53, auth #92, #93, catalogue #164) ; base `dev` | app #10 |
| 81 | PRA-101 écran : la recherche unique | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #10) ; base `pra-100` | app #11 |
| 82 | PRA-102 écran : la fiche « répondre pendant l’appel » | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #11) ; base `pra-101` | app #12 |
| 83 | PRA-103 écran : ma file et le dossier : gestes ouverts et fermés avec motif | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #13) ; base `pra-109` | app #14 |
| 84 | PRA-104 écran : déclarer et recevoir les pièces (premier écran `ged`) | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #14) ; base `pra-103` | app #15 |
| 85 | PRA-105 écran : les réclamations | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #15) ; base `pra-104` | app #16 |
| 86 | PRA-106 écran : la décision et l’offre | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #16) ; base `pra-105` | app #17 |
| 87 | PRA-107 écran : le cockpit | C (écran) | `prospera-app` | **code** (25/12) ; base `pra-106` | app #18 |
| 88 | PRA-108 écran : le contrôle et le dossier CRCA | C (écran) | `prospera-app` | **code** (26/12) ; base `pra-107` | app #19 |
| 89 | STORY-1380 la provision à zéro à la confirmation de fraude (FR-133, AD-11 ; demande de 1350), corporel signalé (EPIC-215) | C | `prospera-assurance-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1380` sur `MNV-1340` | assurance #32, plateforme #85 |
| 90 | STORY-1381 lire la provision remise à zéro pour fraude ; le gestionnaire ne voit pas la fraude (demande de 1380, Q-PO-1348-3) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1381` sur `MNV-1350` ; volet auth : `MNV-1381-auth` sur `MNV-1363` | sinistres #57, auth #95 |
| 91 | STORY-1385 les données dont les écrans ont besoin (demandes de PRA-100 et PRA-101 ; AC-12 de 1323 amendé ; `1382` était prise par B) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1385` sur `MNV-1366` ; porte aussi les champs de la fiche d’appel (PRA-102) | sinistres #60 ; stories #1966, #1968, #1971 |
| 92 | STORY-1388 noter un appel ou une visite (« Noter l’appel », demande de PRA-102, Q-102-2) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 ; `MNV-1388` sur `MNV-1385` | sinistres #61 ; stories #1977, #1978, #1979 |
| 93 | STORY-1392 les faits `dossier.ouvert`, `.cloture`, `.rouvert` émis ; carte brune CEDEAO et compagnie adverse au dossier et au fait (demandes de 1367) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #63 et plateforme #84) ; `MNV-1392` sur `MNV-1369` | sinistres #64 ; plateforme #88 |
| 94 | PRA-109 jetons de marque et marque blanche dans la coque ; PRA-100 à 102 au style v2 | C (écran) | `prospera-app` | **code** (25/12) : à intégrer par le poste 1 (après #12) ; base `pra-102` | app #13 |
| 95 | STORY-1394 T2 : carte brune et recours par compagnie ; provision à zéro à `dossier.cloture`, rétablie à `.rouvert` (demandes de 1392) | C | `prospera-assurance-service` | **code** (25/12, corrigé : provision rouverte « à confirmer ») : à intégrer par le poste 1 (après #33 et plateforme #88) ; `MNV-1394` sur `MNV-1367` | assurance #34 |
| 96 | STORY-1395 la charge et la réassurance pour la direction (demande de PRA-109) | C | `prospera-assurance-service` | **code** (25/12) : à intégrer par le poste 1 (après #34) ; `MNV-1395` sur `MNV-1394` | assurance #35 |
| 97 | STORY-1396 la déclaration complète et les pièces demandées (demandes de PRA-104) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #64) ; `MNV-1396` sur `MNV-1392` | sinistres #65 |
| 98 | STORY-1397 files paginées, gestes du dossier, schémas de réponse, libellés (demandes de PRA-103) | C | `prospera-sinistres-service` | **code** (25/12) : à intégrer par le poste 1 (après #65) ; `MNV-1397` sur `MNV-1396` | sinistres #66 |
| 99 | STORY-1400 la portée de l’art. 231 : délais et pénalité au corporel automobile seul (défaut vu à PRA-106) | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #66) ; base `MNV-1397` | sinistres #67 |
| 100 | STORY-1401 registre des réclamations et file de décision (demandes de PRA-105 et PRA-106) | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #67) ; base `MNV-1400` | sinistres #68 |
| 101 | STORY-1404 lire une police par son numéro pour pré-remplir la déclaration (suite de PRA-104) | C | `prospera-assurance-service` | **code** (26/12) : à intégrer par le poste 1 (après #35) ; base `MNV-1395` | assurance #36 |
| 102 | STORY-1407 droits en attente des sinistres et de l’assurance, et nom des personnes pour les services | C | `prospera-auth-service` | **code** (26/12) : à intégrer par le poste 1 (après #95) ; `MNV-1407` sur `MNV-1381-auth` | auth #106 |
| 103 | STORY-1409 les données de l’assuré derrière des droits, lecture réduite pour la déclaration (défaut relevé par 1404) | C | `prospera-liaison-assureur-service` | **code** (26/12) : à intégrer par le poste 1 ; base `dev` | liaison-assureur #11 |
| 104 | PRA-104 à 108, retouches : branche envoyée, contrat prérempli (STORY-1404), champs de 1400 et 1401 | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #19) ; `pra-108-suite` | app #20 |
| 105 | PRA-110 écran : l’accueil (Ma journée du guichet, Guichet et pièces) | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #20) ; base `pra-108-suite` | app #21 |
| 106 | STORY-1411 les gestes de l’échange derrière des droits, envois tracés (Q-PO-1409-3) | C | `prospera-liaison-assureur-service` | **code** (26/12) : à intégrer par le poste 1 (après #11) ; `MNV-1411` sur `MNV-1409` | liaison-assureur #12 |
| 107 | PRA-111 écran : le responsable (affectation, retards, revue de fraude, expertises) | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #21) ; base `pra-110` | app #22 |
| 108 | STORY-1412 les droits de liaison-assureur au catalogue d’auth | C | `prospera-auth-service` | **code** (26/12) : à intégrer par le poste 1 (après #106) ; `MNV-1412` sur `MNV-1407` | auth #107 |
| 109 | PRA-112 écran : les gestionnaires spécialisés (victimes, devis, majeurs, qui me retient, offres) | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #22) ; base `pra-111` | app #23 |
| 110 | STORY-1415 lecture réduite de la police et noms des auteurs | C | `prospera-assurance-service` | **code** (26/12) : à intégrer par le poste 1 (après #36) ; `MNV-1415` sur `MNV-1404` | assurance #37 |
| 111 | PRA-113 écran : le poste des recours | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #23) ; base `pra-112` | app #24 |
| 112 | STORY-1417 listes par métier sans ouvrir les dossiers (PRA-112) | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #68) ; `MNV-1417` sur `MNV-1401` | sinistres #69 |
| 113 | PRA-114 écran : les postes de l'expert | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #24) ; base `pra-113` | app #25 |
| 114 | STORY-1419 les noms des personnes et « rappelé par » | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #69) ; `MNV-1419` sur `MNV-1417` | sinistres #70 |
| 115 | PRA-115 écran : la numérisation et l'archiviste | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #25) ; base `pra-114` | app #26 |
| 116 | PRA-116 écran : le directeur technique (provisions, gros sinistres, réassurance, états CIMA, experts) | C (écran) | `prospera-app` | **code** (26/12) : à intégrer par le poste 1 (après #26) ; base `pra-115` | app #27 |
| 116 | STORY-1424 le recours : liste, mise en demeure, négociation, contentieux | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #70) ; `MNV-1424` sur `MNV-1419` | sinistres #71 |
| 117 | STORY-1426 `ged` autorise selon les droits `ged:*` | C | `prospera-document-service` | **code** (26/12) : à intégrer par le poste 1 (après les droits chez `auth-service`) ; PR #68 | |
| 118 | STORY-1427 `ged` : dépôt de l’expert, recherche par numéro, listes | C | `prospera-document-service` | **code** (26/12) : à intégrer par le poste 1 (après #68) ; PR #69, base `MNV-1426` | |
| 119 | STORY-1428 expertises : dossier et visite sur la mission, missions médicales, avis du médecin-conseil | C | `prospera-sinistres-service`, `prospera-auth-service` | **code** (26/12) : à intégrer par le poste 1 (après #71 ; auth après #107) ; `MNV-1428` sur `MNV-1424` | sinistres #72, auth #110 |
| 120 | STORY-1429 expertises : barèmes datés, notes d’honoraires | C | `prospera-sinistres-service` | **code** (26/12) : à intégrer par le poste 1 (après #72) ; `MNV-1429` sur `MNV-1428` | sinistres #73 |

Une story « prévue » n'est **pas** réservée : seule la ligne « en cours » d'un journal de groupe et l'entrée du tracker
la réservent. Si le poste 1 en a besoin avant, il la prend et l'écrit ici.

**25/12 : lot 10 réservé (décisions du PO du 25/12, note « architecture des modules sinistres »).**
- **⚠ Changement d'ordre.** Les droits et les délais passent **juste après 1348, avant 1349 et 1350** : pile sinistres
  1348 → 1362 → 1363 → 1364 → 1349 → 1350 → 1365 → 1366 → 1368 → 1369. 1349 repart de `MNV-1364`. STORY-1367 est dans
  `prospera-assurance-service`, sur `MNV-1340`.
- **Écrans PRA-100 → 108** dans `prospera-app`, dans cet ordre. Le §1.11 point 1 dit « pas d'écran » pour le poste 2 :
  **la consigne du PO du 25/12 l'emporte**. **DP-9 révisé le 25/12** : la démo `prospera-assurance` n'est **pas** une
  maquette (source d'idées, à ne pas recopier). Une maquette modulaire se dessine dans `prospera-stories` et se valide par
  blocs : 1 (PRA-100), 2 (101, 102), 3 (103, 104), 4 (105, 106), 5 (107, 108). **Aucun écran ne se code avant la
  validation de son bloc.**

**24/12 : lot 9 réservé** : STORY-1345 → 1350 (EPIC-216 et fraude d'EPIC-212, `prospera-sinistres-service`), une
sous-session à la fois, PR empilées sur `MNV-1326`. Hors lot : le recours (il naît d'un paiement), la vue finance
(FR-229, elle lit le payé), l'affichage `dashboard` et les écrans, l'IA (FR-132, FR-208, FR-209).

**24/12 : lot 7 groupe 1 suite réservé** : STORY-1337 → 1340 (EPIC-215, `prospera-assurance-service`), en parallèle
de 1322 → 1326 (autre dépôt), une sous-session par story, PR empilées sur `dev`.

**24/12 : lot 7 réservé (consigne de l'utilisateur : « fais évoluer le backend des sinistres sans toucher au paiement
ni à Docker »).** STORY-1322 → 1326 (EPIC-213), une sous-session par story, PR empilées sur `MNV-1295`.

🏁 **lot 7 sinistres terminé (24/12)** : STORY-1322 → 1326 en `code` (sinistres #43 → #47, piles à intégrer dans l'ordre après #34 → #39). EPIC-213 n'a plus de story côté poste 2 ; restent l'IA (FR-154, 155, 157), les dossiers repris et les écrans.

🏁 lot 6 terminé (1290 → 1295 en `code`, pile #34 → #39 à intégrer dans l'ordre)

**20/12 : lot 6 arrêté après STORY-1295 (décision de l'utilisateur).** STORY-1296 → 1299 (ordre de règlement,
quittance et chèque, espèces/LBC-FT/72 h/export, clôture) touchent au paiement : rendues au groupe C, sans fiche.

### Lot 11 du poste 2 (30/12, accord de l'utilisateur)

| Story | Groupe | Dépôts | État | PR |
|---|:-:|---|---|---|
| STORY-1289 le dossier créé par l'assistant envoie la validation des lectures | C | `dossier-service` | **code** (30/12) | #90 |
| STORY-1447 un envoi trop volumineux répond 413, pas 500 | A | 16 services, sans `paiement` ; `comptabilite` et `ia` répondent déjà 413 | **code** (30/12) | admin-panel #81, auth #115, balance #240, bilan #275, document #76, dossier #91, expert-comptable #15, kyc #44, catalogue #183, assurance #38, liaison-assureur #13, microfinance #21, notification #125, paie #16, sinistres #74, ventes #36 |
| STORY-1475 grandes balances et grands états du bilan | C | `balance-service`, `bilan-service` (sur `MNV-1447`) | **code** (31/12) | balance #241, bilan #276 |
| STORY-1418 un index MongoDB refusé se voit | B | `prospera-plateforme` (le paquet) | **code** (31/12) | plateforme #111 |
| STORY-1470 corriger une tenue choisie par erreur | C | `comptabilite`, `balance` (sur 1439) | **code** (31/12) : à intégrer par le poste 1 | balance #242, comptabilité #99 |
| STORY-1469 clore même si l'exercice suivant change de système | C | `comptabilite`, `balance` (sur 1470) | **code** (31/12) : à intégrer par le poste 1 | balance #243, comptabilité #100 |
| STORY-1452 ne pas relancer un client déjà réglé | D, C | `comptabilite` (sur 1469), `ventes` (sur `dev`) | **code** (31/12) : à intégrer par le poste 1 | comptabilité #101, ventes #37 |
| STORY-1440 banques et pièces ajoutées par Money Vibes | C | `bilan-service` (sur sa chaîne) | **code** (31/12) : à intégrer par le poste 1 | bilan #277 |
| STORY-1437 corriger les dates d'un exercice | C | `dossier-service` et les cinq services lecteurs | **code** (01/01/2027) : points de C et B corrigés, suppression ajoutée partout ; **prêt**, à relire par C et B, puis à intégrer | balance #246, bilan #278, fiscal #149, comptabilité #104, document #77, stories #2291, dossier #94 |
| STORY-1478 mouvements d'argent aux cahiers, première partie | C | `balance-service` (sur 1437) | **code** (02/01/2027) : à relire par C et B, puis à intégrer par le poste 1 | balance #247 |
| STORY-1331 l'entonnoir et les garde-fous | D | `prospera-terrain-service` | travail en cours sauvegardé (`MNV-1331`, `8404dc1`), non testé | — |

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

**Groupe A**

| Ordre | Story | PR de code | Préalable | Intégrée |
|:-:|---|---|---|---|
| 1 | STORY-1447 un envoi trop volumineux répond 413 | admin-panel #81, auth #115, balance #240, bilan #275, document #76, dossier #91, expert-comptable #15, kyc #44, catalogue #183, assurance #38, liaison-assureur #13, microfinance #21, notification #125, paie #16, sinistres #74, ventes #36 | aucun ; PR indépendantes, dans n'importe quel ordre | — |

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
| 20 | STORY-1322 l'index `sinistres_recherche` et la recherche unique (sept critères, index aveugle, portée du rôle) | sinistres #43 (base `MNV-1295`, codée sans Docker sur le poste 2) | #34 → #39 fusionnées d'abord (#43 rebasée sur `dev`, puis sur #40 → #41 si elles sont fusionnées avant : conflit possible sur `sinistres.module.ts`) ; `docker compose up` (modèle `SinistresRecherche`, `RechercheController`, `IndexeurDeRecherche`), suites de câblage et Kafka, **banc MongoDB réel** (requête `$regex` ancrée, `replaceOne` upsert en transaction, `bulkWrite`), puis `POST …/recherche/reconstruction` sur les dossiers existants ; le manifeste `sinistres` n'a pas changé | — |
| 20 bis | STORY-1323 les filtres cumulables, le regroupement sous la police, la ligne de résultat et la mesure de volume | sinistres #44 (base `MNV-1322`, codée sans Docker sur le poste 2) | #43 fusionnée d'abord (#44 rebasée sur `dev`) ; `docker compose up` (aucun câblage neuf), suites Kafka, **banc sur la pile** : `npm run mesure:recherche -- --mongo <uri>` sur le replica set de production, puis `POST …/recherche/reconstruction` (l'index passe en 2026.2) ; manifeste inchangé ; 1324 → 1326 empilées dessus | — |
| 20 ter | STORY-1324 le journal des consultations | sinistres #45 (base `MNV-1323`, codée sans Docker sur le poste 2) | #43 puis #44 fusionnées d'abord (#45 rebasée sur `dev`) ; `docker compose up` (`JournalController`, `JournalInterceptor`, modèle `SinistresJournal`), suites de câblage et Kafka, index de `sinistres_journal` sur le replica set, une lecture puis `GET …/journal/integrite` ; manifeste `sinistres` amendé (stories `205e3213`) : mettre à jour l'empreinte au rebase |
| 20 quater | STORY-1325 la fiche « répondre pendant l'appel » | sinistres #46 (base `MNV-1324`, codée sans Docker sur le poste 2) | #43, #44 puis #45 fusionnées d'abord (#46 rebasée sur `dev`) ; `docker compose up`, suites de câblage et Kafka ; manifeste amendé (`09dac4a9`) | — |
| 20 quinquies | STORY-1326 les réclamations des assurés | sinistres #47 (base `MNV-1325`, codée sans Docker sur le poste 2) | #43 → #46 fusionnées d'abord (#47 rebasée sur `dev`) ; `docker compose up`, suites de câblage et Kafka, un jalon réel sur Redis ; manifeste amendé (`8412a4a0`) | — |
| 21 | STORY-1337 les traités de réassurance par millésime et la cession de chaque dossier | assurance #28 (base `dev`, codée sans Docker sur le poste 2) | aucun ; `docker compose up` (modèles `AssuranceReassuranceTraite`, `…Cession`, `…Avis`, `AssuranceDossierContexte`, index uniques), e2e sur vrai MongoDB, consommateur Kafka du groupe `assurance.sinistres-dossier` ; 1338 → 1340 empilées dessus | |
| 22 | STORY-1338 la clé de coassurance et la charge nette après coassurance puis réassurance | assurance #29 (base `MNV-1337`, codée sans Docker sur le poste 2) | #28 fusionnée d'abord (#29 rebasée sur `dev`) ; `docker compose up` (modèles `AssuranceCoassuranceCle` et `…Rattachement`, index uniques, champ `coassurance` de la cession), e2e sur vrai MongoDB ; 1339 → 1340 empilées dessus | |
| 23 | STORY-1339 l'état des provisions (PSAP) à une date d'arrêté, reconstruit des mouvements, IBNR renseigné, export CSV | assurance #30 (base `MNV-1338`, codée sans Docker sur le poste 2) | #28 puis #29 fusionnées d'abord (#30 rebasée sur `dev`) ; `docker compose up` (agrégations `alArrete`, `contextesDe`, index `une_version_par_ibnr`), e2e sur vrai MongoDB ; 1340 empilée dessus | |
| 24 | STORY-1340 l'export pour la comptabilité des provisions et des cessions | assurance #31 (base `MNV-1339`, codée sans Docker sur le poste 2) | #28, #29 puis #30 fusionnées d'abord (#31 rebasée sur `dev`) ; `docker compose up` (modèles `AssuranceComptaExport`, `…Ligne`, `AssuranceComptaTable`, index uniques, index de période des mouvements et des cessions), e2e sur vrai MongoDB | |
| 25 | STORY-1345 le cockpit des sinistres par rôle et par portée | sinistres #48 (base `MNV-1326`, codée sans Docker sur le poste 2) | #43 → #47 fusionnées d’abord (#48 rebasée sur `dev`) ; `docker compose up` (câblage `PilotageController`, `PilotageService`), suites de câblage et Kafka sans doublure, mesure du cockpit à volume ; manifeste `sinistres` au SHA `75b0c376` | |
| 26 | STORY-1346 le plan de contrôle interne exécuté sur les données, les files de AUD, l'export de la piste d'audit | sinistres #49 (base `MNV-1345`, codée sans Docker sur le poste 2) | #43 → #48 fusionnées d'abord (#49 rebasée sur `dev`) ; `docker compose up` (câblage `ControleController`, `ControleService`, `DepotControleMongo`, `TirageAleatoire`, quatre modèles), suites de câblage et Kafka sans doublure, exécution réelle du plan et mesure à volume | |
| 27 | STORY-1347 le dossier prêt pour la CRCA en un geste | sinistres #50 (base `MNV-1346`, codée sans Docker sur le poste 2) | #43 → #49 fusionnées d'abord (#50 rebasée sur `dev`) ; `docker compose up` (câblage `CrcaController`, `CrcaService`), suites de câblage et Kafka sans doublure, export sur la pile ouvert au tableur et au navigateur, mesure à volume ; manifeste `sinistres` au SHA `0e781148` | |
| 28 | STORY-1348 les signaux de fraude et le score à quatre niveaux | sinistres #51 (base `MNV-1347`, codée sans Docker sur le poste 2) | #43 → #50 fusionnées d'abord (#51 rebasée sur `dev`) ; `docker compose up` (câblage `FraudeController`, `FraudeService`, `BalayageDeNuit`, `PlanificationAvecSignaux`, file `sinistres-fraude`), suites de câblage et Kafka sans doublure, balayage sur vrai Redis, police lue chez `assurance`, volume ; manifeste `sinistres` au SHA `4c7f67d3` | |
| 29 | STORY-1362 les droits à la place des rôles codés en dur, partie (a) | sinistres #52 (base `MNV-1348`), auth #92, catalogue #164 (codées sans Docker sur le poste 2) | #43 → #51 fusionnées d'abord (#52 rebasée sur `dev`) ; #92 avant ou avec #52 ; `docker compose up` (`DroitsModule`, `AUTH_SERVICE_URL`, `NAISSANCE_AUTH_URL` au catalogue), lecture réelle de `/moi/droits`, rôles par défaut semés sur une base existante, menus de la coque | |
| 30 | STORY-1363 les droits, partie (b) : `expertises` et tout `src/` | sinistres #53 (base `MNV-1362`), auth #93 (codées sans Docker sur le poste 2) | #52 et #92 d'abord ; `docker compose up`, lecture réelle de `/moi/droits` avec un rôle composé, rôles par défaut resemés sur une base existante ; manifeste `expertises` au SHA `07d8e32c` | |
| 31 | STORY-1364 les délais CIMA 004/2021 (`2026.2`) | sinistres #54 (base `MNV-1363`, codée sans Docker sur le poste 2) | #53 d'abord ; rebase ; `docker compose up`, suites Kafka et de câblage, recalcul sur une base existante, jalons sur vrai Redis | |
| 32 | STORY-1349 la revue humaine de la fraude | sinistres #55 (base `MNV-1364`, codée sans Docker sur le poste 2) | #54 d'abord ; rebase ; `docker compose up`, suites Kafka et de câblage, rattrapage des revues sur une base existante (balayage de nuit) ; manifeste `sinistres` au SHA `335e834c` | |
| 33 | STORY-1350 le dossier BLOQUE | sinistres #56 (base `MNV-1349`, codée sans Docker sur le poste 2) | #55 d'abord ; plateforme #84 d'abord (recaler `ORIGINE-DES-SCHEMAS.json`) ; rebase (`dossiers.service.ts`) ; `docker compose up`, suites Kafka et de câblage, schéma au registre, manifeste `sinistres` au SHA `a9beeeb8`, rattrapage des dossiers existants (balayage de nuit) | |
| 34 | STORY-1380 la provision à zéro à la fraude confirmée | assurance #32 (base `MNV-1340`), plateforme #85 (codées sans Docker sur le poste 2) | pile assurance 1337 → 1340 d’abord ; plateforme #84 puis #85 (recaler `ORIGINE-DES-SCHEMAS.json`) ; le lecteur de `sinistres` AVANT le déploiement (demande ci-dessous) ; `npm run schemas:enregistrer`, `docker compose up`, suites Kafka et de câblage | |
| 35 | STORY-1381 provision à zéro pour fraude lue ; le gestionnaire ne voit pas la fraude | sinistres #57 (base `MNV-1350`, codée sans Docker sur le poste 2) | #56 d'abord ; auth #92 → #93 → #95 (le gestionnaire perd `sinistres:fraude:consulter`) ; plateforme #85 ; `docker compose up`, suites Kafka et de câblage | |
| 36 | STORY-1365 les victimes non conductrices | sinistres #58 (base `MNV-1381`, codée sans Docker sur le poste 2) | #57 d'abord ; rebase (`dossiers.service.ts`) ; `docker compose up`, suites Kafka et de câblage, e2e sur la pile | |
| 37 | STORY-1366 le registre des sinistres | sinistres #59 (base `MNV-1365`, codée sans Docker sur le poste 2) | #58 d'abord ; rebase ; `docker compose up` (collection et index neufs, rattrapage des dossiers existants), suites Kafka et de câblage, e2e sur la pile ; droits `sinistres:livre:*` dans auth-service ; manifeste `sinistres` au SHA `7ad46e02` | |
| 38 | STORY-1426 `ged` par les droits `ged:*` | document-service #68 (base `dev`, codée sans Docker sur le poste 2) | `auth-service` attribue les droits `ged:*` AVANT | |
| 39 | STORY-1427 `ged` : expert, numéro, listes | document-service #69 (base `MNV-1426`, codée sans Docker sur le poste 2) | #68 fusionnée ; `SINISTRES_SERVICE_URL` au compose | |
| 40 | STORY-1289 les valeurs retenues des pièces lues | dossier #90 | aucun ; topic `document.lecture.validee` à créer s'il manque | — |
| 41 | STORY-1475 grandes balances et grands états du bilan | balance #241, bilan #276 | STORY-1447 (balance #240, bilan #275) | — |
| 42 | STORY-1470 corriger une tenue choisie par erreur | balance #242, puis comptabilité #99 | STORY-1439 (balance #239, comptabilité #98) ; `BALANCE_SERVICE_URL` au compose de la comptabilité | — |
| 43 | STORY-1469 clore même si l'exercice suivant change de système | balance #243, puis comptabilité #100 | STORY-1470 (balance #242, comptabilité #99) | — |
| 44 | STORY-1452 ne pas relancer un client déjà réglé | comptabilité #101, ventes #37 (ordre libre) | STORY-1469 (comptabilité #100) ; topic `comptabilite.reglement-de-facture.change` à créer s'il manque | — |
| 45 | STORY-1440 banques et pièces ajoutées par Money Vibes | bilan #277 (base `STORY-1475-sur-la-chaine`) | toute la chaîne bilan (#274, #275, #276) ; rebase sur `dev` ; B branche `preteurs:verifier` | — |
| 46 | STORY-1437 corriger les dates d'un exercice, partie `dossier-service` | dossier #93 (base `STORY-1439-pas3-dossier`) | dossier #86, #87, #89 ; topic `dossier.exercice.dates-corrigees` à créer ; `SERVICES_DES_EXERCICES` et `JETON_DES_EXERCICES` à poser quand les autres services sont livrés | — |
| 47 | STORY-1437, `balance-service` | balance #246 (base `STORY-1477-solder-l-ouverture`) | **prêt** ; balance #238 et #245 ; `JETONS_DE_SERVICE=dossier-service:<jeton>` et `DOSSIER_SERVICE_URL` | — |
| 48 | STORY-1437, `bilan-service` | bilan #278 (base `MNV-1440`) | **prêt** ; bilan #277 ; les mêmes variables | — |
| 49 | STORY-1437, `fiscal-service` | fiscal #149 (base `story-1461-depot-rectificatif`) | **prêt** ; fiscal #146 et #148 ; `JETONS_DE_SERVICE` ; jouer `migrate:exercice-des-declarations` une fois | — |
| 50 | STORY-1437, comptabilité | comptabilité #104 (base `MNV-1452`) | **prêt** ; comptabilité #98 → #101, puis la suite de B (`MNV-suite-comptabilite`) ; `JETONS_DE_SERVICE` | — |
| 51 | STORY-1437, `document-service` | document #77 (base `story-1432-ordre-des-messages`) | **prêt** ; document #74 ; `JETONS_DE_SERVICE` | — |
| 52 | STORY-1437, manifestes | stories #2291 | avec le code des lignes 47 à 50, après les manifestes de STORY-1446 | — |
| 53 | STORY-1437, chevauchement à l'ouverture et suppression | dossier #94 (base `c-1437-dossier`) | **en dernier** : les lignes 47 à 52 intégrées ; topic `dossier.exercice.supprime` à créer | — |
| 54 | STORY-1478, première partie | balance #247 (base `MNV-1437`) | **prêt** ; après balance #246. Aucune variable, aucun topic, aucune migration | — |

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
| 13 | STORY-1418 un index MongoDB refusé se voit (le paquet) | plateforme #111 | aucun ; étiquette `index-absents-v1` après la fusion | — |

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
| 8 | STORY-1329 le terrain apprend les commerciaux et l'état des tiers, et propose le plan chaque soir | terrain #9 (base `MNV-1309`) | **préalable : #5, #6, #7 puis #8 fusionnées, rebase sur `dev`** ; `docker compose up` ; vrai broker Kafka avec `reseau.commercial.changed` et `paiement.creance.changed` ; tâche du soir sur plusieurs instances ; `openapi.json` à régénérer ; `npm run test:int` | — |
| 9 | STORY-1330 les zones non couvertes, le recensement et le carnet de prospects (conquete-objectifs) | terrain #10 (base `MNV-1329`) | **préalable : #5 → #9 fusionnées, rebase sur `dev`** ; `docker compose up` (câblage du module et du consommateur `terrain-service.conquete`) ; vrai broker Kafka avec `reseau.noeud.created`, `pdv.point-de-vente.changed`, `reseau.commercial.changed` (création avant abonnement, rattrapage) ; relais de l'outbox `conquete-objectifs_evenements_sortants` ; `openapi.json` à régénérer ; `npm run test:int` ; contenu de `pdv.point-de-vente.changed` à confirmer par pdv/reseau | **Groupe D** |

Demandes mécaniques à B qui accompagnent ces PR : recopie au catalogue de `paie` 0.4.0 (1169) et `missions` 0.8.0
(1240) ; publication des six paquets fiscaux de 1284 dans `balance-service`.

**Écrans (poste 2)**

| Story | PR de code | Préalable | Intégrée |
|---|---|---|---|
| PRA-100 module d’écran `sinistres` | app #10 (base `dev`) | sinistres #52, #53 ; auth #92, #93 ; catalogue #164 ; `sinistres-service` au compose racine ; Integration Gate (fiche « Livraison ») | — |
| PRA-101 la recherche unique | app #11 (base `pra-100`) | #10 fusionnée ; sinistres #43 → #45 et la pile jusqu’à `MNV-1381` ; reconstruction de l’index ; Integration Gate (fiche « Livraison ») | — |
| STORY-1385 données des écrans | sinistres #60 (base `MNV-1366`) | sinistres jusqu’à `MNV-1366` ; `ASSURANCE_URL` pour la police de la fiche ; Integration Gate (fiche « Livraison ») | — |
| PRA-102 la fiche d’appel | app #12 (base `pra-101`) | #11 fusionnée ; sinistres jusqu’à `MNV-1381` (puis `MNV-1385` pour les noms) ; Integration Gate (fiche « Livraison ») | — |
| PRA-109 marque et style v2 | app #13 (base `pra-102`) | #12 fusionnée ; sinistres jusqu’à `MNV-1385` (échéancier) ; Integration Gate (fiche « Livraison ») | — |
| PRA-103 ma file et le dossier | app #14 (base `pra-109`) | #13 fusionnée ; pile sinistres jusqu’à `MNV-1392` ; Integration Gate (fiche « Livraison ») | — |
| PRA-104 déclarer et recevoir les pièces | app #15 (base `pra-103`) | #14 fusionnée ; `ged` (document-service) et sinistres jusqu’à `MNV-1392` ; Integration Gate (fiche « Livraison ») | — |
| PRA-105 les réclamations | app #16 (base `pra-104`) | #15 fusionnée ; sinistres jusqu’à `MNV-1392` (routes de STORY-1326) ; droits `sinistres:reclamation:*` ; Integration Gate (fiche « Livraison ») | — |
| PRA-106 la décision et l’offre | app #17 (base `pra-105`) | #16 fusionnée ; sinistres jusqu’à `MNV-1392` ; droits `sinistres:decision:valider`, `comite:consulter`, `offre:*`, `accord:enregistrer`, `denonciation:recevoir` ; Integration Gate (fiche « Livraison ») | — |
| PRA-107 le cockpit | app #18 (base `pra-106`) | #17 fusionnée ; assurance `MNV-1395` (`GET /assurance/charge`) ; sinistres `pilotage/*` ; droit `assurance:etats:consulter` ; module Assurance installé |
| PRA-108 le contrôle et le dossier CRCA | app #19 (base `pra-107`) | #18 fusionnée ; sinistres `controle/*`, `journal*`, `crca/*`, `livre*` ; droits `sinistres:controle:*`, `journal:consulter`, `crca:preparer`, `livre:consulter/exporter`, `registre:consulter` |
| PRA-104 à 108 retouches | app #20 (base `pra-108`) | #19 fusionnée ; sinistres jusqu’à `MNV-1401` ; assurance `MNV-1404` ; droit `assurance:police:consulter` | — |
| PRA-110 l’accueil | app #21 (base `pra-108-suite`) | #20 fusionnée ; sinistres jusqu’à `MNV-1401` ; droits `sinistres:contact:*`, `file:guichet`, `proces-verbal:suivre` | — |
| PRA-111 le responsable | app #22 (base `pra-110`) | #21 fusionnée ; droits `sinistres:dossier:attribuer`, `file:responsable`, `fraude:consulter/revoir/ecarter/confirmer` | — |
| PRA-112 les gestionnaires | app #23 (base `pra-111`) | #22 fusionnée ; droits `sinistres:sante-affectee:consulter`, `file:corbeille`, `relance:envoyer`, `offre:suivre`, `expertises:mission:consulter` | — |
| PRA-113 les recours | app #24 (base `pra-112`) | #23 fusionnée ; droits `sinistres:recours:gerer`, `file:corbeille`, `relance:envoyer` | — |
| PRA-114 les expertises | app #25 (base `pra-113`) | #24 fusionnée ; module `expertises` publié, droits `expertises:mission:accepter`, `rapport:deposer`, `ged:piece:recevoir` | — |
| PRA-115 les documents | app #26 (base `pra-114`) | #25 fusionnée ; module `ged` publié, droits `ged:piece:recevoir/rattacher/controler`, `ged:fonds:verifier/verser/sceller`, `sinistres:dossier:rechercher` pour rattacher | — |
| PRA-116 le directeur technique | app #27 (base `pra-115`) | #26 fusionnée ; modules `assurance` et `expertises` publiés, droits `assurance:etats:consulter/exporter`, `expertises:historique:consulter`, `expertises:expert:gerer` | — |
| STORY-1388 appels et visites | sinistres #61 (base `MNV-1385`) | sinistres jusqu’à `MNV-1385` ; les deux droits `sinistres:contact:*` dans `auth-service` ; Integration Gate (fiche « Livraison ») | — |
| STORY-1368 le procès-verbal | sinistres #62 (base `MNV-1388`) | sinistres jusqu’à `MNV-1388` ; le droit `sinistres:proces-verbal:suivre` dans `auth-service` ; Integration Gate (fiche « Livraison ») | — |
| STORY-1369 la notification numérique | sinistres #63 (base `MNV-1368`) | #62 fusionnée ; le droit `sinistres:denonciation:recevoir` dans `auth-service` ; Integration Gate (fiche « Livraison ») | — |
| STORY-1367 les états trimestriels T1 et T2 | assurance #33 (base `MNV-1380`, codée sans Docker sur le poste 2) | pile assurance jusqu’à #32 d’abord ; rebase ; `AUTH_SERVICE_URL` au compose ; droits `assurance:etats:*` dans `auth-service` ; `docker compose up`, suites Kafka et de câblage, e2e sur la pile | |
| STORY-1392 faits du cycle, carte brune | sinistres #64 (base `MNV-1369`) ; plateforme #88 (base `MNV-1350`) | plateforme #84 puis #88 ; sinistres jusqu’à #63 ; sujets Kafka et schémas ; Integration Gate (fiche « Livraison ») | |
| STORY-1394 T2 et provision au cycle | assurance #34 (base `MNV-1367`, codée sans Docker sur le poste 2) | plateforme #84 puis #88 ; pile assurance jusqu’à #33 ; rebase ; sujets Kafka et schémas ; Integration Gate (fiche « Livraison ») | |
| STORY-1395 charge et réassurance pour la direction | assurance #35 (base `MNV-1394`, codée sans Docker sur le poste 2) | pile assurance jusqu’à #34 ; rebase ; `assurance:etats:consulter` dans `auth-service` ; `docker compose up`, e2e sur la pile | |
| STORY-1396 déclaration complète, pièces demandées | sinistres #65 (base `MNV-1392`, codée sans Docker sur le poste 2) | pile sinistres jusqu’à #64 ; rebase ; `docker compose up` ; Integration Gate (fiche « Livraison ») | |
| STORY-1397 files, gestes, schémas | sinistres #66 (base `MNV-1396`) | #65 fusionnée ; rebase ; `prospera-app` régénère ses types ; Integration Gate (fiche « Livraison ») | |
| STORY-1400 portée de l’art. 231 | sinistres #67 (base `MNV-1397`, codée sans Docker sur le poste 2) | #66 fusionnée ; rebase ; rattrapage des dossiers ouverts sur MongoDB réel ; Integration Gate (fiche « Livraison ») | |
| STORY-1401 réclamations et décision | sinistres #68 (base `MNV-1400`) | #67 fusionnée ; rebase ; droits `sinistres:comite:*` dans `auth-service` ; `prospera-app` régénère ses types ; Integration Gate (fiche « Livraison ») | |
| STORY-1404 police pour la déclaration | assurance #36 (base `MNV-1395`, codée sans Docker sur le poste 2) | pile assurance jusqu’à #35 ; rebase ; `LIAISON_ASSUREUR_SERVICE_URL` et audience de l’IdP au compose ; droit `assurance:police:consulter` ; Integration Gate (fiche « Livraison ») | |
| STORY-1407 droits en attente et nom des personnes | auth #106 (base `MNV-1381-auth`, codée sans Docker sur le poste 2) | #92 → #93 → #95 d’abord ; rebase ; `NOMS_JETON_SINISTRES` et `NOMS_JETON_ASSURANCE` au compose ; `docker compose up` | |
| STORY-1409 données de l’assuré derrière des droits | liaison-assureur #11 (base `dev`, codée sans Docker sur le poste 2) | aucune PR avant ; rebase ; `AUTH_SERVICE_URL` et `LIAISON_JETON_ASSURANCE` au compose ; droits `liaison-assureur:*` dans `auth-service` ; `docker compose up` | |
| STORY-1411 gestes de l’échange derrière des droits | liaison-assureur #12 (base `MNV-1409`, codée sans Docker sur le poste 2) | après #11 : rebase, `docker compose up`, droits dans `auth-service`, trace sur un vrai MongoDB, suites Kafka avec le vrai client. | |
| STORY-1412 droits de liaison-assureur | auth #107 (base `MNV-1407`, codée sans Docker sur le poste 2) | après #106 : rebase sur `dev`, `docker compose up`, `/moi/droits` réel. | |
| STORY-1415 lecture réduite et noms des auteurs | assurance #37 (base `MNV-1404`, codée sans Docker sur le poste 2) | `AUTH_JETON_NOMS` (= `NOMS_JETON_ASSURANCE`) et `AUTH_SERVICE_URL` au compose ; `docker compose up`, appel réel des noms et de la lecture réduite (après liaison-assureur #11). | |
| STORY-1417 listes par métier | sinistres #69 (base `MNV-1401`, codée sans Docker sur le poste 2) | #68 fusionnée ; rebase ; `docker compose up` ; `prospera-app` régénère ses types et lit les listes | |
| STORY-1419 noms des personnes | sinistres #70 (base `MNV-1417`, codée sans Docker sur le poste 2) | #69 fusionnée ; rebase ; `AUTH_JETON_NOMS` (= `NOMS_JETON_SINISTRES`) au compose ; `docker compose up` ; appel réel des noms ; `prospera-app` régénère ses types | |
| STORY-1424 le recours | sinistres #71 (base `MNV-1419`, codée sans Docker sur le poste 2) | #70 fusionnée ; rebase ; `docker compose up` ; e2e sur la pile ; droits chez `auth-service` ; `prospera-app` régénère ses types | |
| STORY-1428 mission médicale et médecin-conseil | sinistres #72 (base `MNV-1424`) puis auth #110 (base `MNV-1412`), codées sans Docker sur le poste 2 | #71 et #107 fusionnées ; rebase ; `SINISTRES_TROUSSEAU` au compose ; `docker compose up` ; e2e sur la pile ; `prospera-app` régénère ses types | |
| STORY-1429 barèmes et honoraires | sinistres #73 (base `MNV-1428`, codée sans Docker sur le poste 2) | #72 fusionnée ; rebase ; `docker compose up` ; e2e sur la pile ; `prospera-app` régénère ses types | |

## Demande à `sinistres` — ce que la recherche ne rend pas (PRA-101, 25/12)

Non bloquant ; l’écran dit « non disponible ». Dans la ligne de `GET /sinistres/recherche` : assuré (NOM Prénom, arbitrage
PO : AC-12 de STORY-1323 l’exclut), date de survenance, immatriculation, libellé de la dernière action, total des pièces
obligatoires ; noms du gestionnaire et de l’auteur (ou une liste `id + nom` lisible avec `sinistres:dossier:rechercher`) ;
dans `journal/mon-historique` : numéro, assuré, statut ; schémas de réponse dans l’OpenAPI.

## Demande à `sinistres` — ce que la fiche d’appel attend (PRA-102, 25/12)

Non bloquant sauf le premier point ; rien n’est simulé. (1) Enregistrer un appel ou une visite reçus (objet, canal,
auteur) et le rendre dans les échanges : sans lui, « Noter l’appel », geste principal, reste fermé (story à réserver,
Q-102-2). (2) Dans `GET …/dossiers/{id}/fiche` : `volet`, `urgenceCorporelle`, `suspendu`, date et lieu du sinistre, date
de déclaration, produit et échéance de la police, libellé de la dernière action.

✅ **Faites par STORY-1385** (sinistres #60) : la ligne de recherche, les noms et les schémas demandés par PRA-101 (sauf
`journal/mon-historique`) ; le point (2) de PRA-102. Le point (1) de PRA-102 (appel reçu) reste à réserver.

**À l’écran PRA-102 (`prospera-app`), non bloquant :** la fiche rend désormais « +228 •• •• •• 94 » ; `telephoneMasque()`
remasque à partir des chiffres et perd l’indicatif : afficher la valeur du serveur.

## Demande à `auth-service` (C, ou le poste 1) — nommer un auteur hors registre (STORY-1385, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : contrat au bas de la fiche ; la consommation reste à réserver (`sinistres`, `assurance`).

Non bloquant. `sinistres` ne nomme que les personnes de son registre des gestionnaires et des affectations : l’accueil, la
direction ou l’auditeur restent « auteur non disponible ». Il faudrait un contrat qui rende « Prénom Nom » pour une liste
d’identifiants de la même organisation, lisible avec le jeton de l’agent. Aucun appel n’est fait sans ce contrat.

## Demande à `auth-service` (C, ou le poste 1 à l’intégration de #92) — ouvrir les appels et visites (STORY-1388, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `sinistres:contact:noter` et `:consulter`.

**Bloquante avant la mise en service de « Noter l’appel »** : sans ces droits, les routes `sinistres/contacts` répondent 403 à tous.
Dans `src/modules/rbac/table-d-acces-assurance.ts` (branches `MNV-1362`/`MNV-1363`/`MNV-1381-auth`, PR #92/#93/#95), déclarer deux droits
hors jeton du module `sinistres` : `['sinistres:contact:noter', ['ACC', 'GEST', 'GREC', 'RESP']]` et
`['sinistres:contact:consulter', ['ACC', 'GEST', 'GREC', 'RESP']]`. Aucun autre rôle. Rôles composés et surcharges intacts.

La demande « nommer un auteur hors registre » (STORY-1385) pèse plus lourd : l’accueil note les contacts et reste sans nom.

✅ Le point (1) de PRA-102 (appel reçu) est **fait** : STORY-1388 (sinistres #61).

## Demande à `auth-service` (C, ou le poste 1 à l’intégration de #92) — ouvrir les états T1 et T2 (STORY-1367, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `assurance:etats:consulter` et `:exporter`. Au poste 1 : `AUTH_SERVICE_URL` au compose d’`assurance`.

**Bloquante avant la mise en service des états** : sans ces droits, `GET /api/v1/assurance/etats/…` répond 403 à tous.
Déclarer deux droits hors jeton du module `assurance` et les donner aux rôles par défaut :
`['assurance:etats:consulter', ['DG', 'DT', 'RESP', 'AUD', 'CPT']]` et `['assurance:etats:exporter', ['DG', 'DT', 'RESP', 'AUD']]`.
`GET /moi/droits` doit les rendre à un jeton appelé par `assurance-service`. Poste 1 : `AUTH_SERVICE_URL` au compose d’`assurance`.

## Demande à `sinistres` — ce que l’état T2 attend (STORY-1367, FR-269, 25/12)

Non bloquante : d’ici là, T2 affiche « non disponible ». (a) Le marquage **carte brune** (CEDEAO) avec le bureau gestionnaire
et le pays ; (b) la **compagnie adverse** d’un dossier de recours. Tous deux en champs facultatifs de
`sinistres.dossier.changed@1` (ou d’un fait au choix). Et : `sinistres.dossier.ouvert@1`, `.cloture@1`, `.rouvert@1` sont au
manifeste `sinistres` mais jamais émis : les émettre ou les retirer.

## Demandes reçues du poste 1

**Réponse du poste 2 (01/01, soir) : c'est prêt.** Tous les points de C et de B sont corrigés sur les mêmes branches, et les cinq services ont la suppression d'un exercice vide. Le détail est à la fin de la
fiche, « Corrections livrées ». À relire : par B, la tenue marquée supprimée et non effacée (D-1437-20) ; par C, D-1437-21, D-1437-22 et la limite de l'import de STORY-1173.

**01/01, groupe C : STORY-1437, les cinq PR sont relues, aucune ne s'intègre encore.** Sept défauts bloquants, quatre dans `balance` (#246) et trois dans `fiscal` (#149) ; `bilan` (#278), `comptabilité` (#104)
et `document` (#77) ont des points à corriger avant l'intégration. Le détail et les preuves attendues sont à la fin de la fiche, « Relecture de C (2027-01-01) ». Les trois plus graves : si l'ouverture du nouvel
exercice est lue avant la correction de l'ancien, les saisies gardées n'y entrent jamais (B1) ; deux exercices finissant la même année partagent une seule DSF (F1) ; une liasse déjà transmise n'empêche
pas la correction (F3). Corrigez sur les mêmes branches et dites ici quand c'est prêt. D-1437-14 est acceptée, une fois D1 corrigé.
B a relu la comptabilité (#104) à son tour : D-1437-12 et D-1437-13 sont acceptées, trois points de plus à corriger, G3 à G5 (« Relecture de B (2027-01-01) », même fiche). #104 s'intégrera après la suite
comptabilité de B.

**Réponse du poste 2 (01/01) :** relectures lues. Le dernier morceau (AC-8 et AC-11) est codé côté dossier, PR #94, sur votre branche `c-1437-dossier` : à relire par C. Le contrat de suppression est à la fin de la
fiche. Les défauts B1 à B4, F1 à F3 et les autres points restent à corriger par le poste 2 ; ce n'est **pas encore prêt**. Sur votre branche, `dossiers.repository.spec.ts` est rouge : `relire` manque à sa liste.

**31/12, groupe C : STORY-1437, avant d'écrire balance, bilan, comptabilité, fiscal et document.** #93 est relue : la transaction, les droits et les accords sont bons. Le contrat
commun a des trous : les compléments K-1 à K-12 sont dans la fiche, juste après « Le fait publié ». Les quatre qui changent le code de chaque service : un accord n'expire pas
sans relire le dossier (K-1), une correction se traite une fois par `accordId` même après une `version` plus grande (K-2), on renomme par `exerciceId` (K-3), les saisies gardées
entrent à chaque fait (K-4). Pour `fiscal` : une déclaration
mensuelle déposée ne bloque que si sa période sort des nouvelles dates, avec deux refus et un effet neufs (K-10), que C ajoute à `accords.contrat.ts`.
C corrige `dossier-service` lui-même, sur sa suite unique : ne poussez plus rien sur `dossier` pour 1437. L'ouverture sans chevauchement et la suppression (D-1437-9) restent à vous.

**Réponse du poste 2 (01/01) :** les cinq services sont codés avec K-1 à K-11. Trois points à relire, à la fin de la fiche : `document-service` ne refuse jamais (D-1437-14), la tenue
est mise à jour sur place et non ajoutée à la suite (D-1437-13, écart avec K-5), un acompte se juge à sa date limite (D-1437-11). En passant, trois essais HTTP de la GED
(`ged-reversibilite`, `ged-cabinet`) sont rouges depuis le 1er janvier : ils attendent un numéro « 2026 ».

**31/12, groupe C : STORY-1440, relue, C corrige.** Droits, transactions et concurrence bons. Deux défauts sérieux, que C corrige à l'intégration de #277 : un ajout confirmé malgré un nom
ressemblant se rattachait à l'institution existante et la modifiait ; un ajout annulé après un export restait livré. Rien à faire de votre côté : ne poussez plus sur `MNV-1440`.

**31/12, groupe C — comptabilité #100, avant son intégration : les lignes dans `contrepassationsNonPassees`.** Demande de B, relecture de STORY-1477.
Aujourd'hui : un montant et une liste de comptes. Il faut aussi `lignes` : `[{ compte, debit, credit }]`, celles de l'écriture de régularisation, équilibrées.
Une facture non parvenue porte de la TVA (charge 100 000 et 4455 18 000 au débit, 4081 118 000 au crédit) : sans les lignes, les cahiers ne peuvent
pas la reprendre juste. `montant` et `comptes` peuvent rester. À faire par le poste 2 dans #100 (schéma, vue, DTO, `openapi.json`), avec un essai sur
une régularisation qui porte de la TVA. Pas de changement d'événement : `balance-service` lira la clôture par la route de la comptabilité.
C n'intègre pas #100 avant. Si vous préférez que C le fasse, répondez ici.

**Réponse du poste 2 (01/01) : ✅ fait dans #100** (`8a6776a`), reporté dans #101 et #104. Essai avec votre exemple de TVA : `test/socle/cloture` 39 sur 39, vrai MongoDB, Kafka simulé.

**31/12, groupe C — STORY-1469 : le poste 2 la garde.** C l'avait écrite dans la nuit sans voir la réservation. C s'arrête là et n'ouvre pas de PR.
Le travail est poussé, à prendre ou à laisser :

- comptabilité `STORY-1469-clore-autre-systeme` (`d1bc843`) : posée sur les fichiers du grand livre (STORY-1474, pas encore en PR), elle-même sur #98 ;
- balance `STORY-1469-reprise-autre-systeme` (`db31ab2`), sur #239.

Non prouvé : types, ESLint et vrai MongoDB, jamais joués. Fautes volontaires attrapées : 10 sur 13 et 13 sur 15.

Ce qui peut servir :

- **D-1469-3 (suivant aux cahiers), proposition de C, B tranche :** refuser la contrepassation bloque la validation de la régularisation, donc la clôture.
  Chez C, la régularisation se valide sans contrepassation, la garde comme non passée (`contrepassation.nonPassee`, piste) et la liste dit `NON_PASSEE`.
- **D-1469-4 (vers le SMT), proposition de C, B tranche :** même blocage. Chez C, à défaut de journal d'opérations diverses, elle va au journal de trésorerie.
- **Le socle prend le référentiel de l'exercice qu'il ouvre.** Avec celui de la source, `balance-service` refuse la reprise de SN à SMT
  (`REFERENTIEL_CONTRADICTOIRE`), même quand le résultat est calculé.
- `arreteeAu` (votre choix) est meilleur : C n'avait qu'un avertissement pour une balance arrêtée en cours d'année.
- Essais sur vraie base déjà écrits dans `test/socle/cloture.socle-spec.ts` et `regularisations.socle-spec.ts` : SMT vers SN et retour, cahiers, cinq
  clôtures simultanées, rouvrir puis reclore. C les adaptera à votre contrat et les jouera à l'intégration.

**Réponse du poste 2 (31/12) :** merci. Repris de C tels quels : la contrepassation non passée aux cahiers et celle au journal de trésorerie du SMT, avec leurs
essais. Le reste est écrit ici (balance #243, comptabilité #100) et joué sur un vrai MongoDB. Les branches `STORY-1469-*` de C n'ont plus à être intégrées.
**Pour B :** les quatre conditions de D-1469-3, D-1469-4 et D-1470-1 sont codées. Un écart, D-1469-5 : `nonPassee` n'est pas retiré, car une
écriture validée ne se réécrit pas. **Pour C :** la story des cahiers qui soldent une dette de l'année précédente reste à réserver.

**L'ordre dans la comptabilité :** C pose STORY-1474 et 1473 sur #98. #99 et 1469 passent avant ou après, C règle les conflits à l'intégration.
1437, 1440 et 1452 restent à vous, C n'y touche pas.

**31/12, groupe B — STORY-1469 et STORY-1470 : les trois questions sont tranchées**, à la fin de chaque fiche. D-1469-3 : la régularisation se valide sans
contrepassation, quatre conditions. D-1469-4 : journal de trésorerie. D-1470-1 : oui vers les cahiers, même saisis ; le code de balance #242 est adapté (31/12).

## Pièges du poste 2

- Le checkout `prospera-frontend-expert-comptable` du poste 2 porte 21 fichiers modifiés du 27/11 et 118 commits de
  retard : ne jamais y travailler, partir d'un worktree sur `origin/dev`.

- **STORY-1362 (25/12)** : fiche et contrat posés. 95 droits `sinistres:*` au manifeste `sinistres` (version inchangée). La correction de
  `droitsEffectifs` (`platform-catalog-service`) est faite dans la story et non plus demandée à B.
- **STORY-1363 (25/12)** : fiche et contrat posés. 4 droits `expertises:*` neufs au manifeste `expertises` (version inchangée) : `historique:consulter`, `mission:creer`, `mission:consulter`, `mission:arbitrer`.
- **STORY-1364 (25/12)** : code. Une version publiée après coup ne se trie pas par date d'effet : la dernière publiée applicable gagne (D-1364-1).

## Demande à `assurance` — provision à zéro à la confirmation de fraude (FR-133, AD-11 ; STORY-1350, 25/12)

**Côté `sinistres` : fait** (PR #56, contrat plateforme PR #84, non fusionnées). **Côté `assurance` : fait** (STORY-1380, PR #32, contrat plateforme PR #85, non fusionnées).

1. **Le fait** : `sinistres.fraude.confirmee@1`, une fois par dossier, par l'outbox, avec `dossierId`, `reference`, `organisationId`, `volet`, `branche` (facultative), `confirmeeLe`, `versionEtat`.
2. **Côté `assurance`** : consommer ce fait et écrire le mouvement qui ramène à zéro la provision du dossier (motif dédié `FRAUDE_CONFIRMEE`, auteur système), idempotent par dossier ; sans provision, rien.
3. **Exception** (FR-121, art. 237) : ne pas mettre à zéro un dossier `CORPOREL` tant que l'offre légale à la victime reste due. *Défaut retenu : on ne touche à aucun dossier `CORPOREL`, on le signale à la direction.*
4. **À décider** : une proposition de provision reçue après la confirmation. *Défaut : `assurance` l'écrit, une personne l'ayant proposée.*

## Demande à `sinistres` — lire le mouvement de la fraude (STORY-1380, 25/12)

**Bloquante avant le déploiement d'`assurance` #32.** `assurance.provision.changed@1` porte désormais le motif `FRAUDE_CONFIRMEE` et l'origine `SYSTEME` (plateforme #85). `provisionDuFait` (`src/modules/sinistres/provision/provision-en-vigueur.ts`) écarte tout motif ou origine qu'il ne connaît pas : le dossier continuerait de montrer l'ancienne provision. À faire : recopier le schéma, accepter les deux valeurs à la LECTURE seulement (jamais dans les motifs que `sinistres` propose). Si le fait a été écarté avant la correction, repositionner le groupe `sinistres-service.provision`.

**À `B` (notification), non bloquant :** prévenir la direction d'un corporel à fraude confirmée ; aujourd'hui il se lit dans l'état PSAP (`fraudesAArbitrer`) et l'export comptable.

## Demande à `auth-service` (C, ou le poste 1 à l'intégration de #92) — le gestionnaire ne lit pas la fraude (STORY-1381, 25/12)

✅ **faite (PR auth #95, 25/12)** : `MNV-1381-auth` sur `MNV-1363`, non fusionnée. Pas de migration à part : l'amorce du démarrage réaligne les rôles du socle ; les rôles composés et les surcharges restent intacts. À intégrer après #92 puis #93.

**Bloquante avant la mise en service des droits.** Décision du PO (Q-PO-1348-3) : le gestionnaire voit seulement « Dossier suspendu ».
Dans `src/modules/rbac/table-d-acces-assurance.ts` (branches `MNV-1362`/`MNV-1363`, PR #92/#93), la ligne devient
`['sinistres:fraude:consulter', ['DG', 'DT', 'RESP', 'AUD']]`. `sinistres:fraude:signaler` ne change pas. L'accueil n'a déjà pas
le droit. Si le rôle par défaut a déjà été semé sur une base, retirer le droit du rôle gestionnaire existant.

La demande à `sinistres` de STORY-1380 (lire le mouvement de la fraude) est **faite** : sinistres #57.

## Demande à `auth-service` (C, ou le poste 1 à l'intégration de #92) — ouvrir le registre des sinistres (STORY-1366, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `sinistres:livre:consulter` et `:exporter`.

**Bloquante avant la mise en service du registre** : sans ces droits, `GET /api/v1/sinistres/livre` répond 403 à tous.
Dans `src/modules/rbac/table-d-acces-assurance.ts` (branches `MNV-1362`/`MNV-1363`/`MNV-1381-auth`, PR #92/#93/#95),
déclarer deux droits hors jeton du module `sinistres` et les donner aux rôles par défaut directeur général, directeur
technique, responsable des sinistres et auditeur :
`['sinistres:livre:consulter', ['DG', 'DT', 'RESP', 'AUD']]` et `['sinistres:livre:exporter', ['DG', 'DT', 'RESP', 'AUD']]`.
Aucun autre rôle. Les rôles composés et les surcharges restent intacts.

## Demande à `auth-service` (C, ou le poste 1 à l’intégration de #92) — ouvrir le procès-verbal (STORY-1368, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `sinistres:proces-verbal:suivre`.

**Bloquante avant la mise en service du procès-verbal** : sans ce droit, les écritures de `…/dossiers/{id}/proces-verbal` répondent 403 à tous.
Dans `src/modules/rbac/table-d-acces-assurance.ts`, déclarer un droit hors jeton du module `sinistres` :
`['sinistres:proces-verbal:suivre', ['ACC', 'GEST', 'GREC', 'RESP']]`. Aucun autre rôle. Rôles composés et surcharges intacts.

## Demande à `auth-service` (C, ou le poste 1 à l’intégration de #92) — noter la dénonciation (STORY-1369, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `sinistres:denonciation:recevoir`.

**Bloquante avant la mise en service de la dénonciation** : sans ce droit, `POST …/dossiers/{id}/denonciation` répond 403 à tous.
Dans `src/modules/rbac/table-d-acces-assurance.ts`, déclarer un droit hors jeton du module `sinistres` :
`['sinistres:denonciation:recevoir', ['ACC', 'GEST', 'RESP']]`. Aucun autre rôle. Rôles composés et surcharges intacts.

## Demande au groupe B — réglages de marque de l’organisation (PRA-109, 25/12)

Non bloquant ; sans eux la coque applique la marque Prospera. L’`accueil` de l’état publié porte nom, logo et deux
couleurs (`additionalProperties: false`). Il manque : `couleurs.barre`, `police` (`montserrat` | `source-sans` |
`work-sans`), `propulseParProspera` ; un logo servi à la **même origine** (l’URL présignée de MinIO est refusée par la
CSP) ; et une route de réglage de la marque, que le moteur d’installation dépose à la pose.

## Demande à `sinistres` — la page de la direction et le gestionnaire (PRA-109, 25/12)

Non bloquant ; l’écran dit « non disponible ». Historique sur 4 et 12 mois ; charge par contrat et part des
réassureurs ; synthèse pour l’autorité de contrôle (CRCA) ; pièces attendues groupées par type (« une relance,
plusieurs dossiers »).

## Constat de la coque — CSP et `sonner` (PRA-109, 25/12)

`sonner` injecte sa feuille de style sans nonce : la CSP la refuse sur chaque page (console du navigateur). Antérieur à
PRA-109, non corrigé ; à traiter dans une story de coque.

## Demande à `sinistres` — le geste et la place du gestionnaire (PRA-109, revue du 25/12)

Non bloquant. (1) Dans chaque ligne de `GET /sinistres/echeancier` : les `gestes` du rôle exercé (ou le geste suivant)
et la `prochaineAction` de la fiche (relance comprise) : aujourd'hui l'écran les rapproche des files, bornées à 200.
(2) « Ma place dans le volet » : charge et délais du gestionnaire comparés à ceux du volet, sans nommer les autres.

## Demande à `sinistres` — la page d’un dossier (PRA-103, 25/12)

> Servi par STORY-1397 (25/12) : schémas de réponse, `gestes` au dossier, libellés d’audit et de `CHOIX`, page suivante des files (`page`). Restent : les montants payés et de recours, la part écoulée d’un délai, les schémas des évaluations et des candidats.

- Publier les schémas de RÉPONSE à l’OpenAPI (dossier, files, audit, échéances, instruction, évaluations, candidats) :
  `prospera-app` les recopie à la main, seuls les corps de requête sont générés.
- `GET dossiers/{id}` : rendre les gestes OUVERTS ou FERMÉS avec leur phrase, comme les files. Aujourd’hui la page les
  lit sur la ligne de file, donc pas pour qui consulte le dossier sans droit de file.
- Audit : un libellé en toutes lettres par commande et par transition (l’écran dit « Acte sur le dossier »).
- Instruction : un libellé par valeur d’un champ `CHOIX` (l’écran met le code en mots).
- Montants de la page : payé, reste à payer et recours, quand `paiement` et les recours les tiendront.
- Files : une page suivante (au-delà de `limite` = 200, l’écran ne peut pas montrer la suite).
- Échéances d’un dossier : rendre la part écoulée d’un délai, pour que l’horloge se remplisse.

## Demande à `sinistres` et `ged` — déclarer et recevoir les pièces (PRA-104, 25/12)

> Servi par STORY-1396 (25/12) : délit de fuite, constat, qui déclare, unité du PV, pièces demandées. Restent : la lecture d’une police (ci-dessous) et les sources `ged`.

- `sinistres` : **une lecture de police par numéro** (`GET /sinistres/polices/{numero}`, droit `sinistres:declaration:saisir`),
  au schéma publié à l'OpenAPI : assuré, période de validité, produit, véhicule (immatriculation) et téléphone masqué ;
  refus dit quand le numéro est inconnu ou le contrat illisible. Elle préremplit la déclaration (saisie à la main en attendant).
- `sinistres` : des champs pour le délit de fuite et l'état du constat (aujourd'hui écrits dans les circonstances).
- `sinistres` : une route « pièces demandées » par type et circonstances, et le rapport de police exigé seulement s'il y a
  un blessé, un délit de fuite, ou un constat absent ou contesté.
- `sinistres` : « qui déclare » et l'unité du procès-verbal au corps de déclaration (présents dans la maquette).
- `ged` : les sources `TELEPHONE` et `COURTIER`.

## Demande à `auth-service` — la charge pour la direction (STORY-1395, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `assurance:etats:consulter`.

**Bloquante avant la mise en service** : `GET /api/v1/assurance/charge` se juge sur `assurance:etats:consulter`
(`DG`, `DT`, `RESP`, `AUD`, `CPT`), demandé par STORY-1367 et pas encore au catalogue. Aucun code neuf.

## Demande à `sinistres` — les réclamations (PRA-105, 25/12)

> Servi par STORY-1401 (sinistres #68), sauf l’envoi par `notification` (intention dans la fiche).

- Au registre : le nom du réclamant, le numéro officiel du dossier, les trois termes et les jours de retard (les alertes ne
  vont qu'au responsable et à la direction).
- La part accusée sous 5 jours et répondue sous 30 sur 12 mois, et les fondées sur la même période.
- Publier les schémas de RÉPONSE (registre, réclamation, alertes, plan d'action).
- `notification` : l'envoi de l'accusé et de la réponse (aujourd'hui constaté par l'agent).

## Demande à `sinistres` — la décision et l'offre (PRA-106, 25/12)

> Servi par STORY-1401 (sinistres #68) ; aucun droit d’écriture neuf (`composer`, présidence, siège).

- Rendre le NOM à côté de chaque identifiant d'auteur (fiche, visas, renvois, offre, envoi) : qui signe n'a pas toujours
  le droit de lire le registre des gestionnaires.
- File `validation` : provision, écart, expert et terme de l'offre sur chaque ligne (maquette du poste du DT).
- Séances du comité : le nom de la victime sur chaque dossier inscrit, et le droit d'écrire distinct de `comite:consulter`.
- Publier les schémas de RÉPONSE (décision, offre, dénonciation, séances).

## Demande à `auth-service` (C, ou le poste 1 à l’intégration de #92) — ouvrir le comité sinistres (STORY-1401, 26/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : rien à ajouter : les trois droits sont au catalogue depuis 1362 (`:decider` sans rôle de base, Q-PO-1407-3).

Droits au catalogue et attribuables : `sinistres:comite:composer` (`DG`), `sinistres:comite:consulter` (`RESP`, `DT`,
`DG`, `AUD`) et `sinistres:comite:decider` (« siéger »). La présidence se juge sur les droits de signature du `RESP`,
à défaut du `DG`. Rien de neuf au manifeste.

## Recommandation — lire une police par son numéro (suite de PRA-104, 25/12)

> ✅ **Servie par STORY-1407** (auth #106, non fusionnée) : `assurance:police:consulter` (ACC, GEST, GREC, RESP, DG).

> Servi par STORY-1404 (assurance #36) : `GET /api/v1/assurance/polices/{numero}/declaration[?date=]`, droit `assurance:police:consulter` (demandé à `auth-service`). Nom et téléphone se lisent chez `liaison-assureur`.

**Les polices vivent dans `assurance`** (`prospera-assurance-service`) : la copie de lecture du LC, reçue par
`liaison-assureur` (contrats C-1 assuré, C-2 police, C-4 produit). `sinistres` n'en tient aucune. La route existe :
`GET /api/v1/assurance/polices/{numero}` (module `assurance`, `POLICE_INCONNUE_DU_LC`), sans nom d'assuré, sans schéma
de réponse, et brute.
Proposé pour une prochaine story, **dans `assurance`** : `GET /api/v1/assurance/polices/{numero}/declaration` — nom et
téléphone masqué de l'assuré (C-1), période, statut, libellé du produit, `immatriculation` (C-2), état de lecture ;
schéma publié ; `prospera-app` l'appelle directement. Pas de recopie dans `sinistres`.

## Demande à `sinistres` — l’accueil (PRA-110, 26/12)

- Les suites non faites (rappels promis) de tous les jours, pour qui les a promises : la liste servie est celle d’un jour.
- Sur les lignes des files du guichet, les pièces manquantes (ou leur nombre) et le téléphone masqué.
- Les déclarations du jour et des 7 derniers jours (tuile de la maquette non montrée).

## Demande à `sinistres` — auteurs du contrôle et du journal (retouches de PRA-108, 26/12)

- STORY-1400 et 1401 ne nomment rien sur `controle/*` et `journal*` : rendre le nom à côté de chaque identifiant.

## Demande à `sinistres` et `assurance` — nommer les auteurs hors registre (STORY-1407, 26/12)

**Servie côté `assurance` le 26/12** (STORY-1415, assurance #37) ; reste `sinistres`.

Non bloquante ; une story par service à réserver. Appeler `POST {AUTH_SERVICE_URL}/interne/personnes/noms` (secret `AUTH_JETON_NOMS`)
pour les seuls identifiants que le registre ne nomme pas : `{organisationId (du jeton), userIds[1..200]}` rend
`personnes: {id: {prenom, nom} | null}`. Lot unique par réponse, cache de 5 minutes, échec ou `null` : la mention actuelle reste.
Détail : `stories/STORY-1407.md`, « Consommer le nom des personnes ».

## Demande à `sinistres` — le responsable (PRA-111, 26/12)

- Publier les schémas de réponse des revues de fraude et de la lecture de la fraude ; nom de l’assuré sur chaque ligne.
- Montant et « ce qui retient » sur les lignes de l’échéancier.
- La version du dossier sur les lignes de la file `a-attribuer` (sinon le dossier est relu avant chaque affectation).
- Contacts : `action.faiteParNom` (le serveur garde `faite.par` mais ne sert que `faiteLe`), pour « Rappelé le … par Prénom Nom ».
- `expertises` : les missions sont servies (correction du 26/12) ; il manque la lecture des honoraires à viser, et le numéro du dossier sur chaque mission.

## Demande à `sinistres` — les gestionnaires spécialisés (PRA-112, 26/12)

- Des listes pour mes dossiers (victimes, attentes et relances, évaluation et provision) : l’écran lit les dossiers un à un,
  40 au plus, et chaque lecture s’inscrit au journal des consultations.
- Certificat médical et avis du médecin-conseil par victime (états seulement) ; devis et garage ; capital déclaré.
- Nom de l’assuré sur les lignes de `offres/a-envoyer`.

## Demande à `sinistres` — les recours (PRA-113, 26/12)

- Une liste des recours par gestionnaire : compagnie adverse, étape, montant réclamé, montant accepté, prochaine échéance, nom de l'assuré.
- Les objets et les routes des mises en demeure, des négociations et encaissements, et du contentieux : aucun n'est servi.

## Demande à `sinistres` (module `expertises`), `ged` et `auth-service` — les postes de l'expert (PRA-114, 26/12)

- La mission servie doit porter le numéro du dossier, le nom de l'assuré, la date et le lieu de la visite : l'expert n'a aucun droit de lire le dossier.
- Publier le schéma de réponse des missions, et typer `chiffrage` en entier (`RapportDeposeDto` le publie comme un objet).
- `ged` et `auth-service` : laisser l'expert désigné (`EXPI`, `EXPE`) déposer le rapport de sa mission (`ged:piece:recevoir` est réservé à l'accueil et à la numérisation) ; sans cela, le dépôt reste fermé à l'écran.
- Médecin-conseil : missions `MEDICAL` non servies, avis, convocations et examens, barèmes ; et `expertises:mission:accepter` pour `MED` (le manifeste le dit, `profils-2026.1.json` non).
- Honoraires du cabinet : aucune route.

## Demandes de STORY-1417 (poste 2, 26/12)

- **`prospera-app` :** remplacer les lectures dossier par dossier de PRA-112 par `sinistres/listes/*` et `offres/a-envoyer`.
- **`expertises` :** la mission médicale (avis du médecin-conseil demandé, rendu) n'est pas servie ; les honoraires à viser restent à lister.
- **PO :** seuil des sinistres majeurs (Q-PO-1417-1, défaut : aucun).

## Demande à `document-service` (`ged`) et `auth-service` — les documents (PRA-115, 26/12)

- Listes : pièces à contrôler, lots de numérisation, dossiers terminés à verser, chemises sorties, reconstitutions, échéances de conservation (rien de tout cela hors du cabinet comptable).
- Publier les schémas de réponse de `ged` dans l'OpenAPI.
- La numérisation (`NUM`) n'a aucun droit `sinistres:` : elle ne peut pas retrouver un dossier pour rattacher. Lui ouvrir une recherche par numéro, ou le rattachement par numéro dans `ged`.
- `ged` garde ses gestes par rôles du jeton (`acces.ts`) et non par les droits `ged:*` que l'écran lit : à aligner.
- Un aperçu de la pièce avec ses droits, pour le contrôle à l'écran.

## Demande à `assurance` et `auth-service` — le directeur technique (PRA-116, 26/12)

- Les provisions et la réassurance jugent encore le rôle du jeton : ouvrir des droits `assurance:`.
- Publier les schémas de réponse (`assurance`, experts).
- Aucune route : barèmes ; propositions de provision en attente de décision.

**série 2 arrêtée à PRA-116 sur décision du PO, 117 à 119 restent à faire**

## Demandes de STORY-1419 (poste 2, 26/12)

- **Poste 1 :** `AUTH_JETON_NOMS` et `AUTH_SERVICE_URL` au compose de `sinistres`.
- **`prospera-app` :** afficher les champs `…Nom` après régénération des types.
- **PO :** noms dans les exports journal, piste d'audit et archive CRCA (Q-PO-1419-1, défaut : non, identifiants).

## Demandes de STORY-1424 (poste 2, 26/12)

> ✅ **Droits écrits par C le 2026-12-31** : auth, branche `c-droits-assurance-suite` (0a02523) sur `MNV-1428` (#110), non fusionnée. À intégrer avant sinistres #71.

- **`auth-service` (C, ou le poste 1) :** déclarer `sinistres:recours:consulter` (GEST, GREC, RESP, DG, DT, AUD), `sinistres:recours:qualifier` (GEST, GREC, RESP), `sinistres:recours:valider` (RESP) ; donner `sinistres:recours:gerer` à RESP comme à GREC.
- **`prospera-app` (PRA-113) :** brancher la liste et les gestes du recours après régénération des types ; les encaissements restent « non installé · module Paiement ».
- **Plateforme :** le fait `sinistres.recours.changed@1` n'est pas publié.
- **PO :** Q-PO-1424-1 (constat à la main du paiement de l'assuré suffisant, défaut oui), -2 (`GEST` lit et note « aucun tiers », défaut oui), -3 (arbitrage entre assureurs actif, défaut oui), -4 (négociation au corporel chiffrée à la main, défaut oui).

## Demandes de STORY-1426 et 1427 (poste 2, 26/12)

> ✅ **Droits écrits par C le 2026-12-31** : auth, branche `c-droits-assurance-suite` (0a02523) sur `MNV-1428` (#110), non fusionnée. À intégrer avant document #68 et #69. `expertises:mission:accepter` pour `MED` était déjà dans #110.

- **`auth-service` (C, ou le poste 1), AVANT de fusionner document-service #68** — attribuer les droits `ged:*` (aucun rôle de l'assurance n'en a sur `MNV-1412` ; sans eux, tout `ged` est fermé ; `ADMIN` et `TENANT_ADMIN` d'une compagnie : aucun) :
  - `ged:piece:consulter` ACC NUM GEST GREC RESP DT DG CPT AUD MED ARCH ; `ged:sante:consulter` GEST GREC RESP DT MED ;
  - `ged:piece:recevoir` ACC NUM GEST GREC RESP ; `ged:piece:rattacher` NUM GEST RESP ; `ged:piece:controler` ACC NUM GEST GREC RESP ;
  - `ged:controle:tous` (neuf) NUM GEST GREC RESP ; `ged:lot:numeriser` NUM RESP ;
  - `ged:fonds:verser` et `ged:fonds:sceller` ARCH ; `ged:fonds:verifier` ARCH AUD ; `ged:fonds:consulter` (neuf) ARCH AUD GEST GREC RESP DT DG ;
  - `ged:dossier:retrouver` (neuf) ACC NUM GEST GREC RESP ; `ged:rapport:deposer` (neuf) EXPI EXPE MED ;
  - `expertises:mission:accepter` pour `MED` (sinon `expertises` lui refuse sa mission).
- **Poste 1 :** `AUTH_SERVICE_URL` et `SINISTRES_SERVICE_URL` au compose de `document-service`.
- **`prospera-app` (PRA-114, PRA-115) :** régénérer les types et brancher les routes de STORY-1427.
- **`ged`, à planifier :** chemises sorties et reconstitutions (FR-170, 171, 173 : aucune écriture n'existe) ; sources `TELEPHONE` et `COURTIER`.
- **PO :** Q-PO-1427-1 (sorties et reconstitutions dans une story à part, défaut oui), Q-PO-1427-2 (l'expert ne relit pas son dépôt, défaut oui).

## Demandes de STORY-1428 (poste 2, 26/12)

- **Poste 1 :** `SINISTRES_TROUSSEAU` doit être au compose de `sinistres` pour rendre un avis médical.
- **`prospera-app` (PRA-114) :** régénérer les types (`dossier`, `visite`, `avisMedical`) et brancher les trois routes neuves.
- **`ged` (STORY-1426, 1427) :** le médecin-conseil doit pouvoir lire les pièces médicales de ses missions, et l'expert y déposer son rapport.
- **Plateforme :** aucun fait neuf pour la visite ni l'avis ; le portail `relais` de l'expert reste à faire.
- **PO :** Q-PO-1428-1 (les trois conclusions visibles sur le rapport, défaut oui), -2 (le gestionnaire affecté lit le détail de l'avis, défaut oui), -3 (avis exigé pour valider une mission médicale, défaut oui).

## Demandes de STORY-1429 (poste 2, 26/12)

- **`prospera-app` (PRA-114, « Experts et barèmes ») :** brancher les barèmes (marques « à confirmer »), les notes et leurs signaux ; règlement « non installé · module Paiement ».
- **Plateforme :** `expertises.honoraires.vises@1` reste à créer avec le visa (FR-182), à coder.
- **PO :** Q-PO-1429-1 (tarifs des experts de la compagnie ; défaut : valeurs de la démo marquées « à confirmer »).

## Demandes de STORY-1289 (poste 2, 30/12)

- **Écran (A) :** garder le `lectureId` de chaque lecture dans l'assistant « nouveau dossier » et le poster dans `lectures`.
- **`document-service` (D) :** traiter `SARLU` et `SUARL` comme la même forme en comparant lu et retenu.
- **`dossier-service` (C ou B) :** ajouter `smt-togo@1.2` au miroir du registre ; `registre-pays.coherence.spec.ts` est rouge face au `dev` de `bilan-service`. ✅ Fait, dans la suite unique de `dossier-service`.

## Demandes de STORY-1447 (poste 2, 30/12)

- **`paiement` (poste 1) :** appliquer la même traduction, le poste 2 n'y touche pas.
- **`balance`, puis `bilan` (A, C) :** relever la limite de `POST …/balances` et des états du bilan. Une balance d'environ 580 comptes est refusée aujourd'hui. Liste complète : AC-5 de la fiche.
