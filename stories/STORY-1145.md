# STORY-1145 : La paie clôturée propose l'écriture de paie du mois

Status: done — **livrée le 2026-12-07** : prospera-comptabilite-service **#51** (`dev` `faa9adf`, remplace #50 après le
rebase sur `dev` `1dfda5b`), platform-catalog-service **#131** (`dev` `3c09576` : `comptabilite` 0.22.0, `paie`
0.3.0 et `paiement` 1.6.0) ; fiche et contrat annoncés avant la fusion (stories **#1303**, `main` `b8e963c`) ; voir « Livraison ». Lot 8 de B, n° 23,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 23 ; identifiant réservé le 26/11, D-L8B-1 ; débloquée par
STORY-1092 de C (prospera-paie-service #2, `dev` `a4e8346`, D-L8B-5).

**Épic :** EPIC-271 · **Points :** 5 · **Dépend de :** 1092 de C (le fait publié), réutilise 1143, 1144 et 1146 (flux),
respecte 1147 (`PERIODE_CLOSE`) et 1148 (brouillard bloquant). **Dépôts :** `prospera-comptabilite-service` (le fait
consommé, l'écriture proposée, le contrôle à la validation) ; `platform-catalog-service` (recopie des manifestes
`comptabilite` 0.22.0 et, groupées, `paie` 0.3.0 — demande « u » — et `paiement` 1.6.0 — demande « w », si la 1211 de C
est fusionnée) ; `prospera-stories` (source du manifeste). La publication côté paie est à C (faite, 1092). **Aucun droit
neuf, aucune route neuve, aucun fait publié ; un fait consommé.**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1145, AC-1 → AC-5) ; `frontend-stories/FE-159.md`
(écran des écritures proposées, maquette de l'écriture de paie) ; `frontend-stories/FE-145.md` (cas de référence) ;
fiche de STORY-1092 (D-1092-12 : la forme du fait).

*En tant que comptable, je retrouve l'écriture de paie du mois au journal des opérations diverses, tirée du livre de
paie et jamais des virements.*

## Ce qui existait (relu avant d'écrire)

- **La paie** (C, 1092) : la clôture d'une période `AAAA-MM` publie `paie.periode.cloturee@1` par l'outbox, clé
  `dossierId` ; schéma fermé `contrat/schemas/paie.periode.cloturee.json` (paie `dev` `a4e8346`, inchangé depuis) :
  `{ eventId, schemaVersion: 1, occurredAt, organisationId, dossierId, periode, clotureeLe, nombreDeBulletins,
  referentiel { nature, pays, annee, empreinte }, totaux }`, FCFA entiers, aucun nom ni identifiant de salarié ; totaux
  `salaire, heuresSupplementaires, primes, rappels, avantagesEnNature, brut, cotisations [{ organisme, code, salarie,
  employeur }], cotisationsSalariales, cotisationsPatronales, retenueSurSalaires, avances, retenues, netAPayer,
  coutEmployeur`. Un rappel produit le fait de la période du rappel (STORY-1091 AC-4). Une période clôturée ne se
  rouvre pas (aucune route).
- **La comptabilité** (1143, 1144, 1146) : faits gardés une fois (`faits_de_flux`, index `un_fait_par_source`), cadre
  commun (dossier, exercice de la tenue locale, table `imputation-des-flux@1`, tenue aux cahiers ignorée, mois clos ⇒
  en attente, reprise `reporter`), écriture `FLUX` au brouillard (index `une_ecriture_par_fait`), piste
  `ECRITURE_PROPOSEE`, ligne `IMPUTATION_A_CHOISIR` bloquante. **Rien pour la paie** : ni consommateur, ni table, ni
  type de fait ; le plan de journaux SN n'a pas de nature « paie » (journal OD).
- **Le plan officiel** (1142, `syscohada-revise@2.4`, `smt-togo@1.1`) : 6611, 6612, 6617, 6641, 4211, 422, 4311 → 4313,
  4333, 4472, 781 existent. Le texte officiel (p. 460, compte 66) : « le compte 66 est débité par le crédit du compte
  422 ou par le crédit du compte 781 — Transferts de charges d'exploitation (avantages en nature) ; des charges
  afférentes par le crédit du compte 43 ». La maquette de FE-159 (générateur `generer-compta-fe159.py`) : 661, 664 au
  débit ; 422, 421, 431, 433 (AMU), 447 au crédit ; « total des charges = coût employeur » sinon `PAIE_ECART_LIVRE`.

## Contrat annoncé avant la fusion du code

- **Fait consommé** `paie.periode.cloturee@1`, recopié **à l'octet** dans `contrat/consommes/paie.periode.cloturee.json`
  (empreinte épinglée dans `contrat/ORIGINE-DES-SCHEMAS.json`, patron de la recopie de `paiement.encaissement.affecte@1`
  en MNV-1090) ; groupe `comptabilite-flux-de-paie` (`KAFKA_FLUX_DE_PAIE_GROUP_ID`).
- **Un fait gardé par période** : type `PAIE_PERIODE_CLOTUREE`, `sourceId` = `<dossierId>:<periode>` (un rejeu, ou une
  republication de la même période, ne repropose rien ; un rappel est une autre période, donc une autre écriture).
- **L'écriture proposée** au brouillard du journal de nature `OPERATIONS_DIVERSES`, datée du **dernier jour de la
  période**, libellé « Paie de <mois> <année> · N bulletins », pièce interne `PAIE-<periode>` ; `fait` = `{ type:
  PAIE_PERIODE_CLOTUREE, id, reference: <periode>, organisationId, eventId, paie: { periode, nombreDeBulletins,
  coutEmployeur, netAPayer } }`. Lignes (comptes de la table, jamais du code) :
  - débit : salaire, heures supplémentaires, rappels (6611), primes (6612), avantages en nature (6617) ; cotisations
    patronales par compte de charge (6641) ;
  - crédit : net à payer (422), avances reprises (4211), chaque cotisation par organisme et branche, part salariale +
    patronale (CNSS : prestations familiales et maternité 4311, risques professionnels 4312, pensions 4313 ; AMU 4333),
    retenue sur salaires (4472), avantages en nature (781, transfert de charges) ; **les retenues diverses** : ligne à
    choisir (`RETENUE_A_IMPUTER`).
- **Table** `imputation-des-flux@1`, SN **version 5**, section `paie` : `journal`, `charges` (le préfixe des charges de
  personnel que contrôle AC-4 : 66), `rubriques` (rubrique → compte), `cotisations` (organisme → code → `{ charge,
  dette }`), `net`, `avances`, `retenueSurSalaires`, `avantagesEnNature` (la contrepartie), `retenues` (`null` : à
  choisir), `devises` (pays du référentiel social → devise de l'écriture). SMT, SFD, CIMA : `REFERENTIEL_SANS_TABLE`.
- **Validation** (AC-4) : une écriture dont le fait source est `PAIE_PERIODE_CLOTUREE` ne se valide que si la somme
  débit − crédit de ses lignes de charges (préfixe `charges` de la table) égale `fait.paie.coutEmployeur` ; sinon
  **422 `PAIE_ECART_LIVRE`** `{ chargesDeLEcriture, coutEmployeur, ecart }`.
- **OpenAPI** (additif) : `TYPES_DE_FAIT_SOURCE` et les filtres `fait` de `GET …/ecritures` et `GET /dossiers/{d}/flux`
  += `PAIE_PERIODE_CLOTUREE` ; `FaitSourceDto.paie` (facultatif) ; `PAIE_ECART_LIVRE` au refus de la validation.
- **Manifeste `comptabilite` 0.22.0** : `consomme` += `paie.periode.cloturee@1`. Aucun droit, aucune route, aucun fait.

## Ce qui doit être vrai à la fin

- AC-1 : le fait de 1092 est lu tel quel (copie à l'octet, empreinte épinglée), sans aucun nom ni identifiant.
- AC-2 : une écriture globale au journal OD, 661/663/664 au débit, 422/421/431/433/447x au crédit, comptes de la table.
- AC-3 : le SMIG (52 500 → net 47 775, coût 64 313) et le cadre (650 000 + 50 000 de prime, deux personnes : retenue
  24 108, net 612 892, coût 857 500) — un livre de deux bulletins — donnent une écriture équilibrée au franc près.
- AC-4 : à la validation, charges de l'écriture ≠ coût employeur ⇒ `PAIE_ECART_LIVRE`.
- AC-5 : un rappel donne l'écriture de sa période ; celle de la période corrigée ne change pas.

## Décisions retenues par défaut (contestables)

- **D-1145-1 — La table rubrique → compte est celle de la comptabilité** (`imputation-des-flux@1`, section `paie`), pas
  du référentiel social de la paie : l'AC-2 dit « publiée avec le référentiel social », mais la paie (C) ne publie
  aucun compte et le plan est celui du dossier comptable ; même règle que 1143 et 1146 (une donnée versionnée du
  service, validée au démarrage contre le plan publié, jamais un numéro dans le code). À valider par un expert.
- **D-1145-2 — Une ligne par rubrique au débit** (salaire, heures supplémentaires, rappels, primes, avantages en
  nature ; montants nuls omis) ; **les cotisations patronales en une ligne par compte de charge** ; **les dettes
  sociales en une ligne par compte de dette** (part salariale + patronale) : la lecture de la maquette FE-159.
- **D-1145-3 — Les avantages en nature** : débit 6617, crédit 781 (transfert de charges d'exploitation), selon le
  texte officiel (p. 460) ; leur coût réel est déjà en charges par nature. Ils entrent au brut et au coût employeur
  (comme le fait, D-1092-5).
- **D-1145-4 — AMU en 4333** (« Assurances et organismes de santé ») même collectée par la CNSS : l'AC-2 (« 431 et
  433 par organisme ») et la maquette ; les trois branches de la CNSS en 4311, 4312, 4313 ; toutes les charges
  patronales en 6641 (personnel national ; 6642 se choisit à la ligne).
- **D-1145-5 — La retenue sur salaires en 4472** (« Impôts sur salaires ») ; les avances reprises en 4211.
- **D-1145-6 — Les retenues diverses sont à choisir** (`IMPUTATION_A_CHOISIR`, motif `RETENUE_A_IMPUTER`) : le fait ne
  dit pas leur nature (opposition 4231, saisie 4232, trop-perçu…) ; jamais un compte de repli.
- **D-1145-7 — Une cotisation inconnue de la table** (organisme ou code) a ses deux lignes à choisir (motif
  `COTISATION_INCONNUE`), jamais un compte de repli.
- **D-1145-8 — Un fait incohérent n'est jamais arrangé** (D-1143-8) : brut ≠ somme des composantes, net ou coût
  employeur ≠ leur règle, somme des parts par branche ≠ totaux salarial ou patronal ⇒ `IGNORE` `FAIT_INCOHERENT`.
  Un livre à zéro (aucun bulletin, ou tout nul) ⇒ `IGNORE` `PAIE_SANS_MONTANT`.
- **D-1145-9 — La devise vient du pays du référentiel social** (`devises` de la table : TG ⇒ XOF) ; un pays absent ⇒
  `IGNORE` `PAYS_SANS_DEVISE`.
- **D-1145-10 — Le contrôle AC-4 se fait à la validation**, sur les lignes telles que l'humain les a laissées : une
  correction au brouillard qui change les charges refuse la validation ; une retenue imputée en charge aussi (elle
  la réduirait). Le coût employeur est figé sur l'écriture (`fait.paie`), à la proposition.
- **D-1145-11 — Même cadre que 1143 → 1146** : dossier porté par le fait ; exercice de la tenue locale ; tenue aux
  cahiers ⇒ `IGNORE` ; journal OD absent ⇒ en attente ; mois clos ⇒ en attente `PERIODE_CLOSE` puis reprise
  `reporter` au premier jour ouvert, date d'origine gardée (1147).

- **D-1145-12 — Un tiers collectif du personnel** (décidée au code, vue par le socle) : 421 et 422 sont des comptes
  collectifs de la catégorie `SALARIE` (`comptes-collectifs@1`) ; leurs lignes portent un tiers. L'écriture est globale
  (aucun salarié sur le fait) : un seul tiers par dossier, « Personnel (paie) », code `PAIE-PERSONNEL`, référence
  externe `paie:<dossierId>`, créé par le flux (`clientDuFlux` reçoit sa catégorie). Code déjà pris par un autre tiers ⇒
  en attente `TIERS_EN_CONFLIT`.

## Hors périmètre (nommé)

- La paie (C) : le fait est publié tel quel ; une nature de retenue sur le fait, un organisme autre que la CNSS, des
  indemnités forfaitaires (663) séparées des primes : demandes à C quand le livre les distinguera.
- Le règlement des salaires (les virements de 1170, jamais lus ici : « jamais des virements ») et le reversement des
  cotisations (1169) : écritures de trésorerie, plus tard.
- Le personnel non national (6642) : à choisir à la ligne ; le fait ne le distingue pas.

## Livraison (2026-12-07)

- **prospera-comptabilite-service #51** (`dev` **`faa9adf`**, `headRefOid` `97e923d`, arbres identiques) : #50 fermée
  (la branche a dû être rebasée sur `dev` `1dfda5b`, CORRECTIFS-6 de A ; poussée sous `MNV-1145-b`). Fait consommé,
  table SN v5, écriture OD, tiers collectif du personnel, contrôle `PAIE_ECART_LIVRE`, OpenAPI régénéré, manifeste 0.22.0.
- **platform-catalog-service #131** (`dev` **`3c09576`**) depuis prospera-stories `765ab65` : `comptabilite` 0.22.0
  (sha256 LF `ed4d6c4d…`), `paie` 0.3.0 (demande « u » de C, `f8a2c067…`) et `paiement` 1.6.0 (demande « w », STORY-1211
  fusionnée : paiement #133, `dev` `010c0e5` ; `f3beccdd…`). Garde verte, 50 manifestes.

### Preuves

- Node 24 (étage `verification`, image de `1cef575`) : **125/125 suites, 1 921 tests** (3 sautés).
- Socle `grp-b` : `flux-paie` **6/6** (sur `97e923d` ; sur `1cef575`, 5/6 : la correction du test d'AC-4 ne gardait pas le
  tiers de 422), `flux` 13/13, `flux-paiement` 8/8, `flux-immobilisations` 4/4, `tiers` 27/27, `validation` 28/28.
- `compose up` sain (image `runtime`, `33c217f`) : santé 200 (Mongo, Kafka), groupe `comptabilite-flux-de-paie` présent
  au broker, `PaieDuFaitDto` au document OpenAPI ; aucun secret dans les journaux.
- Mutation manuelle (`ecriture-de-paie`, `faits-de-paie`, section `paie` de la table) : **29/29 tués** (deux mutants
  équivalents du cumul retirés du code, deux cas ajoutés).
- Lint, `tsc`, cliché `openapi.json` (8/8) ; catalogue : manifestes 111/111, garde verte (50).
- **CI GitHub** : verte pour les unitaires (#50), puis `startup_failure` sans job sur #51 (réglage du dépôt ou quota, hors
  de B) : preuves rejouées sous Docker.
- **Verrou Docker** 19:08 → 19:23, 19:57 → 20:12, 22:12 → 22:19 (flux-paie 6/6 sur 97e923d) ; rendu, aucun conteneur `grp-b`. Verrou orphelin 20:25 → 21:56 (coupure réseau avant le script, rendu par la session de groupe).

### Réponse aux « Écarts » de FE-159

- Écart 1 (table d'imputation) : servi pour la paie (SN v5, section `paie`). Écart 2 (faits à publier) : la paie est
  publiée par C (1092), consommée ici. Écart 7 : rien de promis de plus. `PAIE_ECART_LIVRE` (notes de FE-159) : servi.
- Filtre « paie » de l'écran : `GET …/ecritures?fait=PAIE_PERIODE_CLOTUREE` ; lien vers la période : `fait.paie.periode`.
