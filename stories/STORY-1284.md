# STORY-1284 : Un paquet fiscal Togo par loi de finances (2024, 2025, 2026), chaque valeur citée, « à valider par un fiscaliste » (R1, R2)

Status: in-progress — 2026-12-16 (poste 2, `REGLES-DES-GROUPES.md` §1.11 ; groupe C, lot 9 n° 20 bis, EPIC-286, 5 points).
Ajoutée par l'utilisateur le 11/12/2026 (via A). Fiche écrite juste avant le code, annoncée dans « ⚠ Contrats » du
journal de C. **Empilée sur STORY-1243** (fiscal PR #110, branche `MNV-1243`, non fusionnée).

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
| Zone franche, paliers par ancienneté | **non** : source secondaire (Africarrières, 06/08/2026) | surcouche existante : exonération années 1 à 10, 15 % ensuite ; paramétrable, loi 2012-016 ou 2011-018 non tranchée |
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
- **D-1284-6 — Zone franche : une surcouche par loi de finances** (copies de la surcouche 2026 dont `annee` et `base`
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
- **Q-PO-1284-5 — Règle de calcul de la case H** et paliers de la zone franche : texte de la loi sur la zone franche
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
6. Paliers : l'ancienneté choisit le palier de la surcouche (années 1 à 10 : 0 %, 11 et plus : 15 %) ; hors paliers : refus.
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
