# STORY-1284 : Un paquet fiscal Togo par loi de finances (2024, 2025, 2026), chaque valeur citée, « à valider par un fiscaliste » (R1, R2)

Status: done — 2026-12-19 (codée par le poste 2 le 16/12, `REGLES-DES-GROUPES.md` §1.11 ; intégrée par le poste 1 : fiscal
PR #111 → `dev` `969473f` ; groupe C, lot 9 n° 20 bis, EPIC-286, 5 points). **Suite du 20/12 livrée** (verdict
Fable : Q-PO-1284-6 changée, 7 confirmée) : fiscal #114 → `dev` `64ee7ae`, balance #220 → `dev` `2ec517f` (sections
« Suite » et « Livraison de la suite » ci-dessous).
Ajoutée par l'utilisateur le 11/12/2026 (via A). Fiche écrite juste avant le code, annoncée dans « ⚠ Contrats » du
journal de C. **Empilée sur STORY-1243** (fiscal PR #110, branche `MNV-1243`, non fusionnée). Code rendu : fiscal PR **#111**.

**Service :** `prospera-fiscal-service` (module `paquets`, domaine `paquet-fiscal`). **Aucun autre dépôt touché** ; la
publication des paquets (sources, build, registre, catalogue) est au dépôt `balance-service` (à B) : demande « → B ».
**Rempart :** R1 (aucune valeur sans source), R2 (référentiel tenu et garanti). **Analyse :**
`coordination/analyse-fiscale-deficits-togo-2026-12-11.md`. **Débloque :** FE-116/FE-117/FE-118 (leurs règles « relèvent
du paquet du pays, avec leur source »).

## Pourquoi

Le paquet Togo n'existe que pour l'exercice 2026, et il porte par ailleurs les valeurs de l'édition OTR 2025 du CGI, qui
ne consolide que la loi de finances 2023. Un cabinet dépose aussi 2025 (retards, rectificatives, colonne N-1) et 2024
(contrôles). Le choix du paquet **par exercice clos** existe déjà (`anneeDuPaquet`, `selectionnerReference` : version
`<année>.x`) ; il manque les paquets eux-mêmes, et trois rubriques que FE-116/117/118 réclament : le report des
déficits sous forme lisible par un moteur, les amortissements réputés différés (ARD), la case H.

## Ce que le corpus dit, et ne dit pas (relu dans `referentiels/corpus-complet-cgi-lpf-togo.json`, édition OTR 2025)

| Valeur | Dans le corpus ? | Citation |
|---|---|---|
| Report des déficits | **oui**, CGI Art. 101 (p. 58) | « Le déficit subi pendant un exercice est considéré comme une charge de l'exercice suivant et déduit dans la limite de 50% du bénéfice réalisé pendant ledit exercice. Le solde du déficit est reporté sur les exercices suivants sans limitation de durée dans le temps sous les conditions définies à l'alinéa précédent. » |
| Minimum forfaitaire : 1 % du CA HT du dernier exercice clos | **oui**, CGI Art. 120 (p. 69) | « Il est fait application d'un taux de 1% du chiffre d'affaires hors taxe sur la valeur ajoutée (TVA), du dernier exercice clos. » |
| Plancher | **oui : 20 000 FCFA, au régime réel** | « En aucun cas, son montant ne peut être inférieur à vingt mille (20 000) francs CFA pour les contribuables qui sont au régime du bénéfice réel d'imposition. » Le 50 000 et le plafond de 500 M des sources anciennes **ne sont pas** dans le corpus. |
| Dispenses du minimum | oui, CGI Art. 121 | déjà au paquet 2026 |
| ARD : l'existence | **en partie**, CGI Art. 100 (p. 55) | « … y compris les amortissements qui auraient été différés au cours d'exercices antérieurs déficitaires … » |
| ARD : report illimité, condition de la déclaration (« art. 49 »), ordre d'imputation, fin en cas de reprise ou de transfert d'activité | **absent du corpus** | L'Art. 49 du CGI du corpus traite des comptes courants, l'Art. 49 du LPF de la déclaration du résultat : la rédaction de l'analyse du 11/12 vient de sources en ligne anciennes, non primaires. Rien n'est écrit au paquet : `valeur: null`, `statut: ABSENT_DU_CORPUS`. |
| Zone franche, paliers par ancienneté | **non** au corpus CGI/LPF ; **oui** dans la loi n° 2011-018 (19/12) | ~~surcouche Africarrières : 10 ans puis 15 %~~ → loi n° 2011-018, Art. 21 et 22, cités mot pour mot (section « Zone franche : la loi n° 2011-018 ») |
| Case H de la liasse (`IMPOT_REGIME_DEROGATOIRE`) | **non** : règle donnée par l'utilisateur, pas une source primaire | le paquet publie le poste, pas la règle de calcul |
| Lois de finances 2024, 2025, 2026, 2027 | **non** : le corpus s'arrête à la LF 2023 (Loi n° 2022-022 du 27 décembre 2022) | `_meta.loiDeFinances` le dit déjà pour 2026 |

## Décisions retenues par défaut (contestables)

- **D-1284-1 — Le contrat de lecture ne change pas.** Un paquet par loi de finances = une **version de l'année**
  (`2024.x`, `2025.x`, `2026.x`) du même code `fiscal-tg-entreprise`, choisie par l'année de clôture de l'exercice
  (`anneeDuPaquet`). Aucun champ, aucune route renommés. Les rubriques neuves sont **additives**.
- **D-1284-2 — Les sources vivent à `balance-service` ; cette PR livre les copies de contrat du service.** Les trois
  paquets (2024, 2025, 2026 enrichi) et les trois surcouches zone franche sont écrits dans
  `test/fixtures/paquet-fiscal/par-loi-de-finances/`, nommés selon la convention du générateur
  (`paquet-fiscal-togo-<année>.json`), **générés** par `scripts/paquets-lf/construire.mjs` depuis les artefacts à l'octet
  de `balance-service@dev` (2026 : `00ea67a7…`, zone franche : `da92a432…`), JSON à indentation 2, LF, `\n` final, donc
  d'empreinte reproductible. **Le paquet 2026 publié et sa fixture restent intacts** (on ajoute, on ne renomme pas).
  **→ B** : déposer ces sources dans `sources/`, rejouer `build.mjs`, publier les empreintes au catalogue.
- **D-1284-3 — Rien n'est inventé pour 2024 et 2025.** Les valeurs sont celles du corpus (LF 2023 consolidée), donc
  **identiques** à celles du 2026 ; chaque paquet le dit dans `_meta.loiDeFinances` et `_meta.miseEnGarde` : la loi de
  l'exercice n'est pas dans le corpus, un fiscaliste doit la relever. Statut `a-valider-par-expert` ; **aucune entrée
  de `_meta.validations`** : un paquet neuf se lit `A_VALIDER` (1243, AC-5), les validations ne se copient pas.
- **D-1284-4 — Rubriques neuves de chaque paquet** (chacune avec `source`, garde R4 du validateur) :
  `reportDeficits` (Art. 101 mot pour mot, plafond 0,5, durée `null`, imputation obligatoire, stock par année d'origine et
  par nature `ORDINAIRE` / `ARD`), `amortissementsReputesDifferes` (le fragment de l'Art. 100 ; quatre règles
  `ABSENT_DU_CORPUS`), `minimumForfaitairePerception.plafond` (`null`, absent du corpus), `liquidation.caseH`
  (règle de calcul `null`, absente du corpus ; la règle de l'utilisateur citée comme **non primaire**). L'`imputation
  obligatoire` est la lecture de l'Art. 101 (« déduit ») que confirme l'analyse : à valider.
- **D-1284-5 — Le plancher du minimum forfaitaire est 20 000 FCFA, au régime réel seulement** : le corpus tranche
  (Art. 120, texte déjà cité mot pour mot au paquet 2026). **Q-PO-1284-1 est donc close** ; le 50 000 des sources anciennes
  n'est écrit nulle part.
- ~~**D-1284-6**~~ **REMPLACÉE le 19/12 par D-1284-13 → 16** (décision de l'utilisateur du 16/12 : la loi n° 2011-018 au lieu de
  D-901-6). Texte d'origine : **Zone franche : une surcouche par loi de finances** (copies de la surcouche 2026 dont `annee` et `base`
  changent : `togo@2024`, `togo@2025`), mêmes paliers, même mise en garde (source secondaire, non vérifiée pour la LF de
  l'exercice). Le palier de l'ancienneté se **lit** de `is.paliers`, jamais d'un nombre du code.
- **D-1284-7 — Les lecteurs refusent plutôt que de défauter.** Un paquet sans la rubrique, ou dont la règle est
  `ABSENT_DU_CORPUS`, donne un refus nommé (`REGLE_NON_PUBLIEE`, avec le chemin) : aucune valeur de repli dans le moteur
  (NFR-A06). Les ARD ne se calculent donc pas tant que l'Art. ARD n'est pas fourni (Q-PO-1284-2).
- **D-1284-8 — L'imputation consomme le plus ancien déficit d'abord** : choix de traçabilité, sans effet sur l'impôt au
  Togo (report sans limite de durée) ; non issu du texte, dit comme tel. Le montant imputé est `⌊bénéfice × 50 %⌋`, au franc
  inférieur, borné par le stock ; un bénéfice nul ou négatif n'impute rien.
- **D-1284-9 — Le minimum forfaitaire = `max(⌊CA HT × 1 %⌉, plancher)`**, plancher au régime réel seulement ; arrondi
  au franc le plus proche (le texte n'en dit rien : Q-PO-1284-3). Les dispenses de l'Art. 121 restent constatées ailleurs.
- **D-1284-10 — 2027 : aucun paquet.** La LF 2027 n'est pas parue ; le service refuse `PAQUET_FISCAL_NON_PUBLIE` pour un
  exercice clos en 2027 (test). Il suffira de déposer `paquet-fiscal-togo-2027.json`, zéro ligne de code.
- **D-1284-11 — Pas de route nouvelle** (le contrat OpenAPI est déjà touché par 1243 et par 1236 : conflit évité) ; un
  service `ReglesLoiDeFinancesService` rend les règles lues du paquet octroyé ; la route viendra avec l'écran qui la lit.
- **D-1284-12 — Les accents demandés par FE-116** : `exonerations[].libelle` (Art. 121 cité) et `tauxMajore.cas` (Art. 120)
  sont réécrits avec leurs accents dans les trois paquets, sans changer de code ni de valeur.

## Questions au PO (avec leur défaut)

- **Q-PO-1284-1 — Plancher 20 000 ou 50 000 FCFA ?** Défaut : **20 000** (corpus, Art. 120). Close sauf avis contraire.
- **Q-PO-1284-2 — Texte des ARD** (article, report illimité, condition de déclaration, ordre, fin en cas de reprise ou de
  transfert d'activité) : le PO fournit l'article du CGI en vigueur (ou la LF 2024/2025/2026 qui le porte). Défaut : les
  quatre règles restent `ABSENT_DU_CORPUS`, les ARD ne se calculent pas.
- **Q-PO-1284-3 — Arrondi du minimum forfaitaire** (Art. 120 muet). Défaut : au franc le plus proche.
- **Q-PO-1284-4 — Textes des lois de finances 2024, 2025, 2026** (JO) et **2027** à sa parution : à fournir pour relever
  les différences ; sans eux, 2024 et 2025 portent les valeurs de la LF 2023. Défaut : comme décrit, mis en garde.
- **Q-PO-1284-5 — Règle de calcul de la case H** (la part « paliers de la zone franche » est **close le 19/12** : loi
  n° 2011-018, décision de l'utilisateur du 16/12) ; à l'origine : paliers de la zone franche, texte de la loi sur la zone franche
  (n° 2012-016 ou 2011-018) à fournir. Défaut : règle `null`, rien calculé.

## Critères d'acceptation

1. Trois paquets (2024, 2025, 2026 enrichi) et trois surcouches zone franche dans `par-loi-de-finances/`, **acceptés par le
   validateur de `balance-service`** (`exigerPaquetFiscalComplet`, R4 comprise), reproductibles (le générateur rejoué rend
   les mêmes octets), LF, empreintes `sha256` consignées.
2. Chaque paquet neuf se lit `A_VALIDER` par `statutPaquet` (toutes sections, dont les rubriques neuves) ; aucune entrée
   `_meta.validations`.
3. Choix du paquet par exercice : un exercice clos le 31/12/2025 résout `2025.x`, 2024 `2024.x`, 2026 `2026.x` ; 2027
   sans paquet : `PAQUET_FISCAL_NON_PUBLIE`.
4. Report des déficits : imputation à 50 % du bénéfice, durée illimitée, solde reporté, ordre « plus ancien d'abord » ;
   la part et le plafond viennent du paquet (un autre plafond au paquet change le résultat).
5. Minimum forfaitaire : 1 % du CA HT, plancher du paquet au régime réel seulement ; plafond jamais appliqué.
6. Paliers (amendé le 19/12, loi n° 2011-018) : l'ancienneté et la zone d'implantation choisissent le palier de la surcouche —
   zone I (par défaut, lue du paquet) : 0 % (1 à 5), 8 % (6 à 10), 10 % (11 à 20), 20 % (21 et plus) ; zones II et III : 0 %
   (1 à 10) puis l'Art. 21 ; zones IV et V : 0 % (1 à 15) puis l'Art. 21 ; zone inconnue ou hors paliers : refus.
7. ARD et case H : règle `ABSENT_DU_CORPUS` ⇒ `REGLE_NON_PUBLIEE` nommant le chemin, jamais un défaut.
8. Aucune route, aucun DTO, aucun topic renommé ; les 8 suites rouges de 1243 ne sont pas aggravées.

## Hors périmètre

La validation réelle par un fiscaliste ; le stock de déficits par année d'origine (stockage, saisie de la dernière liasse) ;
tout écran (A) ; la publication au catalogue (B) ; le paquet 2027 (LF non parue) ; la route de lecture des règles.

## Demandes

- **→ B** : déposer les trois sources et trois surcouches dans `balance-service/scripts/referentiels/sources/`, rejouer
  `build.mjs`, recopier dans `dossier-service`/`bilan-service` si leurs lecteurs copient le paquet, publier au catalogue.
- **→ A** : FE-117 — l'option « garder le déficit » n'a pas de base légale d'après l'Art. 101 (« déduit ») ; FE-116 — la
  case H et le palier de la zone franche restent sans règle sourcée (Q-PO-1284-5).

## Zone franche : la loi n° 2011-018 (décision de l'utilisateur du 16/12/2026, appliquée à l'intégration le 19/12)

L'utilisateur a remplacé **D-901-6** (base Africarrières, « 10 ans puis 15 % », « 80 % de la production exportée ») par
les articles de la **loi n° 2011-18 du 24 juin 2011 portant statut de zone franche industrielle**, toujours en vigueur au
16/12/2026 (projet de loi ZES adopté en Conseil des ministres le 22/10/2026, ni voté ni promulgué). Le texte est lu dans la
transcription de Droit-Afrique (PDF, sha256 `c8983c14…`), rangé au dépôt (`scripts/paquets-lf/sources/
loi-2011-018-zone-franche.txt`, à confronter au Journal officiel) ; ses 29 citations (`citations-loi-2011-018.json`) sont
**vérifiées au texte et à la page** à chaque génération.

- **D-1284-13 — Version DATÉE du régime.** `_meta.regimeJuridique` : `code: TG-ZONE-FRANCHE-LOI-2011-018`, `numero:
  2011-018`, `date: 2011-06-24`, `remplaceePar: null`, veille (projet ZES ; loi n° 2022-021 textile et code des
  investissements de 2019 non repris). Une loi ZES s'ajoutera comme une **nouvelle version** de la surcouche ; celle-ci ne
  sera jamais réécrite.
- **D-1284-14 — `regimesDerogatoires.zoneFranche`** (champs convenus avec A, FE-118) :
  `zones { liste[{code, region, exonerationIsAnnees, texte, source}], parDefaut: "I", parDefautMotif, decoupage, implantation }`
  (Art. 3) ; `paliersIs { parZone { I, II, III, IV, V : [{de, a, taux, source}] }, lecture, texte[] }` (Art. 21 a, 22) ;
  `anneeAgrementCompteEntiere { valeur: true, regle, nature, texte[] }` (Art. 21 chapeau, Art. 25 ; lecture de l'arbitrage du
  16/12, FE-118 écart 2) ; `conditionsDeMaintien { liste[{code, libelle, article, texte, source}], suivi }` :
  `EXPORTATION_DE_LA_TOTALITE` (Art. 8), `VENTE_LOCALE_PLAFONNEE` (Art. 28, `plafondPartDeLaProduction: 0.3`),
  `MISE_EN_DEMEURE_PUIS_RETRAIT` et `RETRAIT_POUR_FAUSSE_DECLARATION` (Art. 35).
- **D-1284-15 — `is.paliers` = la zone I** (0 / 8 / 10 / 20 %), lue par les liquidations existantes ; les zones II à V se
  lisent par `ReglesLoiDeFinancesService.paliersZoneFranche(…, zone)`. Après l'exonération de l'Art. 22, l'Art. 21 reprend
  **à l'année atteinte** (10 % jusqu'à la 20e, 20 % ensuite) : lecture à valider par un fiscaliste.
- **D-1284-16 — Le reste de la surcouche suit la loi** : impôt sur les dividendes (Art. 21 b : 0 % de 1 à 5, 50 % du droit
  commun de 6 à 10, droit commun ensuite), taxe professionnelle (Art. 21 d : exonérée 5 ans, 5 % de 6 à 20, 15 % ensuite),
  TVA (Art. 21 f), douane (Art. 20) ; `conditionsAgrement` sans le « 80 % » (il n'est pas dans la loi : l'Art. 3 vise
  80 % du personnel pour situer une entreprise de services) ; `_meta.parametrage` vide (plus aucune valeur sans texte).
  Non transcrits (aucun moteur) : taxe sur les salaires (Art. 21 c, 22), taxe foncière (Art. 21 e).
- **Q-PO-1284-6 — Minimum forfaitaire en zone franche.** L'Art. 21 a) prévoit « l'impôt minimum forfaitaire
  proportionnellement correspondant » et l'Art. 22 son exonération 10 ou 15 ans ; la surcouche garde l'exonération totale du
  MFP (CGI Art. 121) que les moteurs appliquent. **Défaut : inchangé dans cette story**, signalé dans `_meta.miseEnGarde` ;
  à trancher par un fiscaliste (l'Art. 38 de la loi dit que le CGI ne la modifie pas).
- **Q-PO-1284-7 — La zone à la liquidation.** La liquidation de `balance-service` lit `is.paliers` (zone I) : une
  entreprise des zones II à V y serait imposée à 8 % les années 6 à 10 au lieu de 0 %. **Défaut : zone I tant que la zone
  d'implantation n'est pas un attribut du régime du dossier** (A, FE-118 compléments) ; `regimesDerogatoires` est déclarée
  dans `_meta.rubriquesNonConsommees`, avec sa justification, pour que l'écart se voie.

## Suite (verdict Fable du 19/12/2026, feu vert de l'utilisateur du 20/12)

Arbitrage du PO par Fable (consigne de l'utilisateur du 16/12), relu sur le texte de la loi n° 2011-018 rangé au dépôt
fiscal. Deux PR de code, l'une après l'autre, chacune avec ses preuves locales (sans CI GitHub), par le groupe C.

- **Q-PO-1284-6 — Minimum forfaitaire en zone franche : CHANGÉE.** L'exonération totale et permanente du MFP (CGI Art. 121,
  base Africarrières écartée le 16/12) ne tient plus. **D-1284-17** : le MFP n'est exonéré que pendant la période à 0 % de
  la zone — années 1 à 5 en zone I (Art. 21 a, 1er tiret, et Art. 23 : exonération de ce qui n'est pas « expressément
  visé »), 1 à 10 en zones II et III, 1 à 15 en zones IV et V (Art. 22). **D-1284-18** : ensuite, l'impôt dû est
  `max(IS au taux du palier, IMF proportionnel)`, l'« impôt minimum forfaitaire proportionnellement correspondant » de
  l'Art. 21 a) étant lu `MFP de droit commun (CGI Art. 120, plancher compris) × taux du palier ÷ 27 %` (8/27, 10/27,
  20/27). La loi ne donne pas ce mode de calcul : c'est une **lecture nommée et paramétrable** du paquet
  (`minimumForfaitairePerception.imfProportionnel.lecture = "ratio-taux-palier-sur-27"`, taux de référence publié, pas
  en dur), avec `miseEnGarde` « formule non écrite par la loi, à valider par un fiscaliste ; autre lecture : MFP entier ».
  L'Art. 38 interdit au CGI de modifier la loi.
- **Q-PO-1284-7 — La zone à la liquidation : CONFIRMÉE, avec un complément.** Zone I par défaut maintenue (l'hypothèse
  qui ne sous-impose pas ; pas de refus de liquider). **D-1284-19** : quand la zone d'implantation n'est pas renseignée,
  la liquidation porte un **avertissement visible** dans sa réponse (pas seulement `_meta`) : « zone d'implantation non
  renseignée : zone I appliquée ; zones II à V : IS et IMF exonérés 10 ou 15 ans, Art. 22 ». Le texte est publié par la
  surcouche ; l'attribut « zone d'implantation » reste à A (FE-118 compléments), puis balance-service lit les paliers de
  la zone.

**PR 1 — `prospera-fiscal-service`** : **nouvelle version** des surcouches `togo-zonefranche` 2024, 2025, 2026 (celles de
`969473f` ne sont pas réécrites : une entrée de plus à `_meta.revision`, nouvelles empreintes) —
`minimumForfaitairePerception.exonerationRegime` bornée (`portee: "PALIER_IS_A_TAUX_NUL"`, `anneesParZone`),
`minimumForfaitairePerception.imfProportionnel` (lecture nommée, `tauxReference`, `regleImpotDu`, `autreLecture`,
`miseEnGarde`), `regimesDerogatoires.zoneFranche.zones.avertissementSansZone`, `is.zonesImplantation` (renvoi vers les
zones, à côté de `is.paliersParZone`) ; citations de la loi n° 2011-018 Art. 21 a), 22, 23, 38 et du CGI Art. 120-121 ;
lecteur pur et `ReglesLoiDeFinancesService` ; tests unitaires et conformité sur MongoDB réel.

**PR 2 — `balance-service`** (après la fusion de la PR 1) : publication des **six paquets** (sources, `build.mjs`,
assets, manifeste : `togo@2024`, `togo@2025`, `togo@2026` nouvelle version, `togo-zonefranche@2024`, `@2025`, `@2026`
nouvelle version) ; liquidation : MFP exonéré tant que le palier d'IS est à 0 %, ensuite `max(IS palier, IMF
proportionnel)` lu dans le paquet ; lecture inconnue ⇒ MFP entier (l'autre lecture, qui ne sous-impose pas) ; zone non
renseignée ⇒ zone par défaut du paquet et avertissement visible ; lecture par zone prête pour l'attribut de A. Aucun
écran, aucune coque, ni dossier-service : la recopie et le catalogue restent à B.

## Livraison de la suite (poste 1, 20/12/2026)

**Statut : `done`** — deux PR de code fusionnées (rebase), preuves locales en commentaire (sans CI GitHub).

- **`prospera-fiscal-service` #114 → `dev` `64ee7ae`** : nouvelle version des trois surcouches zone franche (une entrée de
  plus à `_meta.revision`, bases 2024-2026 inchangées), 30 citations vérifiées au texte (Art. 23 ajouté), lecteur pur
  `lireRegleMinimumZoneFranche` / `calculerImpotZoneFranche` / `avertissementSansZone` et
  `ReglesLoiDeFinancesService.minimumZoneFranche`. Preuves : unitaires 320 suites, 4 868 verts ; e2e 20/20 suites,
  463/463 ; lint, build, tsc 0 ; `openapi.json` inchangé ; conformité MongoDB réel 7/7 + 4/4 + 10/10.
- **`balance-service` #220 → `dev` `2ec517f`** : les six paquets publiés (sources identiques à l'octet à fiscal `64ee7ae`,
  `build.mjs` rejoué, registre) ; liquidation et acompte théorique de N−1 : MFP exonéré tant que le palier d'IS est à 0 %,
  ensuite `max(IS palier, IMF proportionnel)` lu dans le paquet ; portée, lecture ou règle inconnue ⇒ MFP entier et
  avertissement ; zone non renseignée ⇒ zone par défaut, `ZONE_IMPLANTATION_NON_RENSEIGNEE` et
  `zoneImplantation { code, renseignee, avertissement }` dans la réponse ; `imfProportionnel` publié (champs facultatifs,
  `openapi.json` régénéré). Preuves : lint, typecheck, build 0 ; unitaires 337 suites, 6 904 verts ; e2e 42/42 suites,
  2 661/2 661 ; écart OpenAPI 0 ; pile `scripts/recette/1284/` sur l'image de production, Nest démarré sans erreur
  d'injection, `gate-1284` **31/31** (5e année exonérée, 6e année IMF 800 000 = 2 700 000 × 8/27, 21e année 20/27, zone IV
  15e année exonérée, droit commun inchangé, OpenAPI servie).

Paquets publiés et versions de catalogue proposées à B :

| Catalogue | Clé du manifeste balance | Fichier | sha256 |
|---|---|---|---|
| `fiscal-tg-entreprise@2024.1` | `togo@2024` | `paquet-fiscal-togo-2024.json` | `dc27136ca14a2c422a59d2c22dea23e784cc92d0014a3e4ad04aaf54e7a9bdb6` |
| `fiscal-tg-entreprise@2025.1` | `togo@2025` | `paquet-fiscal-togo-2025.json` | `4dc675e59669e166714350c2ea292da59729c93aad008a8e9acbcd7f44c9faf4` |
| `fiscal-tg-entreprise@2026.2` (remplace `@2026.1`) | `togo@2026` | `paquet-fiscal-togo-2026.json` | `b52244dab66863d18ed2ba100eb8ecaa46a928ea27f5101cc7da66ed3d78dff3` |
| `fiscal-tg-entreprise-zone-franche@2024.1` | `togo-zonefranche@2024` | `paquet-fiscal-togo-zonefranche-2024.json` | `a0d696358e3c5bb97a18142d6637239da1f58d5a764bc3a098838e1efb8c5302` |
| `fiscal-tg-entreprise-zone-franche@2025.1` | `togo-zonefranche@2025` | `paquet-fiscal-togo-zonefranche-2025.json` | `407d3418fb89d810e139ef9c01c3d661486ee9cc8f5ca566b3048969f425a196` |
| `fiscal-tg-entreprise-zone-franche@2026.2` (remplace `@2026.1`) | `togo-zonefranche@2026` | `paquet-fiscal-togo-zonefranche-2026.json` | `a5fe891469b8d26aa96aa9c4e1eb014cefef3debcf9692310ff3460980563919` |

**Q-PO encore ouvertes** : la formule de l'IMF proportionnel (`ratio-taux-palier-sur-27`, autre lecture : MFP entier) et la
lecture « l'Art. 21 reprend à l'année atteinte » attendent un fiscaliste togolais ; la transcription Droit-Afrique de la
loi n° 2011-018 est à confronter au Journal officiel ; l'attribut « zone d'implantation » est à A (FE-118 compléments),
balance lit déjà les paliers de la zone ; Q-PO-1284-2 à 5 restent sur leurs défauts.

## Livraison (poste 1, intégration du 19/12/2026)

**Statut : `done`** — fiscal PR **#111** fusionnée (rebase) → `dev` `969473f`. Rebase `--onto origin/dev` (sans les commits de
#110, déjà sur `dev`) : un commit du poste 2 + un commit d'intégration.

**Corrigé à la source dans la même PR** (décisions de l'utilisateur du 16/12) : la zone franche sur la loi n° 2011-018
(D-1284-13 → 16) ; les six paquets régénérés depuis le `tg-2026` de `dev` (la RSH citée au LPF Art. 99, A, FE-094 : le
paquet publié est désormais `6e0df908…`, et non `00ea67a7…`). Demande de A (« → C (12/12, STORY-1284) ») **servie** : le
paquet 2026 enrichi publie `exonerations[].libelle` (Art. 121) et `tauxMajore.cas` (Art. 120, « Ce taux est porté à
2% … ») avec leurs accents et l'article du taux majoré, dans une **nouvelle version** ; `togo@2026` publié n'est pas réécrit.

**Empreintes** : 2024 `dc27136c…`, 2025 `4dc675e5…`, 2026 enrichi `b52244da…` ; zone franche 2024 `0cf3e595…`, 2025
`1d4dfc74…`, 2026 `716764a5…`. Les six acceptées par le validateur de `balance-service@dev` (`5aa06f1`,
`exigerPaquetFiscalComplet`, R4 : un palier de la zone IV sans source est refusé).

**Preuves (SHA `b0dc351`, Node 24)** : lint 0, `tsc` 0, build 0 ; unitaires 320 suites, 4 852 verts ; e2e 20/20 suites, 463/463 ; conformité sur MongoDB réel
(`mongo:7` en jeu de répliques) : `regles-loi-de-finances` 6/6 (neuve : octroi réel, choix par exercice, 2027 refusé, zones,
intégrité), `statut-paquet` 4/4, `versions` 10/10 ; `docker compose up` (pile `grp-c-1284`, MongoDB authentifié, Kafka,
Redis, MinIO) : Nest démarré, 0 erreur de dépendance (provider `ReglesLoiDeFinancesService`), `gate-1243` 14/14 en
non-régression ; `openapi:snapshot` : `openapi.json` inchangé. Mutations du lecteur de zone : 3/4 rouges sur l'assertion, la
4e équivalente (la zone inconnue est refusée par la lecture des paliers).

**Reste** : **→ B** publier les six sources (`balance-service/scripts/referentiels/sources/`, `build.mjs`, catalogue :
`togo@2024`, `togo@2025`, nouvelle version de `togo@2026`, `togo-zonefranche@2024/2025` et nouvelle version de
`togo-zonefranche@2026`). **→ A (FE-118)** : lire `regimesDerogatoires.zoneFranche` (forme ci-dessus) ; la zone
d'implantation devient un attribut du régime (zone I par défaut). Q-PO-1284-2 → 7 ouvertes avec leur défaut.

## Livraison (poste 2, 16/12/2026)

**Statut : `code`** — PR `prospera-fiscal-service` **#111** (base `MNV-1243`, **empilée sur #110**, NON fusionnée), branche
`MNV-1284`, tête `540e2d1`. À rebaser sur `dev` après la fusion de #110 ; à intégrer par le poste 1 (groupe C).

**Livré** : trois paquets (2024, 2025, 2026 enrichi) et trois surcouches zone franche (`test/fixtures/paquet-fiscal/par-loi-de-finances/`,
générés par `scripts/paquets-lf/construire.mjs` ; citations vérifiées au corpus : 9/9) ; domaine pur
`src/domain/paquet-fiscal/regles-loi-de-finances.ts` ; `ReglesLoiDeFinancesService` (module `paquets`). Aucune route, aucun DTO,
`openapi.json` inchangé. Empreintes : 2024 `ea8da4a7…`, 2025 `4813682d…`, 2026 enrichi `17f73625…` ; zone franche 2024
`c00375d3…`, 2025 `f61eaf1c…`, 2026 `a2d64c9e…` ; le paquet 2026 publié (`00ea67a7…`) et sa surcouche (`da92a432…`) restent à l'octet.

**Prouvé sans Docker** : eslint des fichiers touchés (0 avertissement), `tsc`, `npm run build` (prebuild inclus) verts ; fichiers LF ;
les six paquets acceptés par le validateur de `balance-service` (`exigerPaquetFiscalComplet`, R4 : un `source` retiré est refusé) ;
unitaires neufs 41 (25 domaine, 12 paquets, 4 service) ; dossiers `paquets` + `paquet-fiscal` 19 suites / 246 tests verts ; suite
complète 306 suites / 4 686 tests verts, 9 rouges (les 8 de 1243 + `suivi-depot.table`), **les cinq non-Kafka verts seuls** ;
mutations 7/7 rouges sur l'assertion (plafond 50 %, ordre d'imputation, plancher ignoré, plancher à tout régime, borne d'un palier,
refus des ARD, choix du paquet par exercice).

**Vérification demandée sur les quatre suites de 1243** (`livrable-ac7`, `livrable-notes`, `livrable-etats-fiscaux`,
`balayage-lineaire`) : jouées **seules**, `--runInBand`, sur `origin/MNV-1243` : **4/4 suites, 141/141 tests verts**. Elles ne sont
donc pas rougies par 1243 : leur rouge en suite complète vient des délais sous charge de ce poste (`livrable-notes` 563 s en
parallèle, 29 s seule), comme `suivi-depot.table` (rouge en suite complète, verte seule). Non rejouées sur `dev` : verte sur
1243 suffit à innocenter 1243. **Préexistant au poste 2** (charge), aucune correction de 1243 nécessaire.

**Reste à prouver sur le poste 1** : `docker compose up` du service (provider neuf dans `PaquetsModule`) ; e2e sur vrai MongoDB ;
suites Kafka rejouées ; rebase sur `dev` après #110 et `story/1236-ebnl-echeances` ; `npm run openapi:snapshot` (aucun changement
attendu) ; **publication par B des six sources** (`balance-service/scripts/referentiels/sources/`, `build.mjs`, catalogue).

**Écarts** : ARD, case H, plafond du minimum et paliers sourcés : `ABSENT_DU_CORPUS` (Q-PO-1284-2, -4, -5) ; 2027 : aucun paquet
(LF non parue). 2024 et 2025 portent les valeurs de la LF 2023 du corpus, mises en garde. **→ A** : FE-117, l'option « garder le
déficit » n'a pas de base dans l'Art. 101 ; FE-116, case H et paliers sans règle sourcée.
