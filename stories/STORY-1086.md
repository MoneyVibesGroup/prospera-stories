# STORY-1086 : Le dossier pour la banque, assemblé et figé, un par banque

Status: done — **livrée le 2026-12-02** (groupe C, lot 8, n° 12) : `prospera-bilan-service` #206 (`dev` `599f723`) ;
contrat annoncé avant le code (#1206) — **fiche écrite le 2026-12-01** juste avant le code ; « ⚠ Contrats » du journal de C. La story n'avait pas de fiche : sa source est son bloc de
`epics-services-cabinet-2026-11-18.md` (AC-1 → AC-5, amendement du 21/11 AC-6 → AC-13).

**Service :** `prospera-bilan-service`, module `financement` (dossier de C) ; range les fichiers chez `document-service`
(port `EntrepotDeFichiers`, 1104 bis) · **Points :** 13 · **Épic :** EPIC-266 (FR-4, FR-5, FR-16, FR-17)
**Dépend de :** STORY-1085 (exigences par banque), STORY-1105 (banques, relation, profil), STORY-1106 (garanties),
STORY-1109 (documents générés), STORY-1110 (trésorerie mensuelle), STORY-1111 (aides, scénario prudent).
**Débloque :** STORY-1107 (la remise banque par banque exige une version figée non périmée), FE-142 (l'étape 6
« Le dossier » de FE-140).
**Écran :** FE-142. **Suite :** STORY-1107.

---

## Pourquoi

*En tant qu'associé, je génère le dossier que je remets à chaque banque, je le relis, je le fige, et je retrouve
exactement ce que j'ai remis.* Depuis une liasse validée, le dossier de prêt sort sans qu'aucun chiffre soit ressaisi
(salle des cabinets, V8) : seuls l'objet, le montant, les banques et l'identité se renseignent.

## Ce qui est attendu (épic, AC-1 → AC-13)

- **AC-1, AC-12** : un PDF par banque — synthèse d'une page, présentation, projet (pro forma, coût), historique,
  analyse (19 indicateurs, indicateurs de dette, verdicts), prévisionnel, trésorerie mensuelle si la banque l'exige,
  plan de financement, échéancier, garanties (décote, valeur retenue), note ou plan d'affaires, pièces jointes **de
  cette banque** ; l'Excel porte les tableaux. Les chiffres du PDF sont ceux de l'API (test qui compare).
- **AC-2** : figer garde le contenu, les hypothèses, la version du référentiel et l'empreinte SHA-256 ; retélécharger
  rend les mêmes octets ; aucun recalcul après figement.
- **AC-3** : les ratios et l'analyse entrent aussi dans les exports existants des états (ajout seul) — voir D-1086-14.
- **AC-4, AC-11** : « préparé par <cabinet> », la date, la version ; en pied de **chaque page** : « Établi par
  <cabinet> sur la base des informations fournies par le client. Ne constitue pas une certification des comptes. » ;
  aucune transmission à la banque.
- **AC-6** : un dossier par banque, son PDF, son Excel, son nom de fichier ; états `A_GENERER`, `GENERE`, `FIGE`.
- **AC-7** (amende AC-5) : générer en `BROUILLON` et `PRET` ; figer exige les exigences bloquantes de la banque et
  aucun pro forma expiré ; une modification après le figement passe la version `PERIMEE` ; `PRET` → `REMIS` exige une
  version figée non périmée (`VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`).
- **AC-8, AC-9** : synthèse d'une page (qui, projet, garanties, capacité à rembourser, relation) ; points forts et de
  vigilance tirés de règles, chacun avec son chiffre, sans texte libre généré ni IA.
- **AC-10** : le scénario prudent en annexe (couverture, trésorerie, résultat net, central et prudent, repères).
- **AC-13** : le PDF et l'Excel se voient dans l'application avant tout téléchargement.

## Décisions retenues par défaut (contestables) — groupe C, 2026-12-01, avant le code

- **D-1086-1 — Le découpage** : une PR de code dans le dossier de C `modules/financement/dossier-banque/` : des unités
  pures (`contenu` : les types du dossier d'une banque, l'empreinte des données, le nom de fichier ; `synthese` : la
  synthèse, les points forts et de vigilance ; `mise-en-pages` : les sections, communes au PDF et à l'Excel ;
  `rendu-pdf-dossier`, `rendu-xlsx-dossier`), l'assemblage des données (`donnees-dossier-banque`), le service, un port
  de l'analyse, et un contrôleur niché neuf `FinancementDossierBanqueController`. AC-3 a sa propre décision (D-1086-14).
- **D-1086-2 — Le paquet : un PDF et un Excel par banque, rendus dans bilan** (`pdfkit` et `exceljs`, déjà employés ;
  **aucune dépendance neuve**). document-service range, il ne rend ni ne fusionne (D-1109-13) : **aucune fusion de PDF,
  aucun ZIP**. La note de présentation ou le plan d'affaires est **remis en page dans le PDF depuis son contenu
  structuré** quand sa version courante est celle que Prospera a générée ; une version **modifiée déposée** (Word ou PDF
  du cabinet) n'est pas recopiée : le PDF la cite avec son nom et son empreinte, et elle se remet à côté. Les pièces
  jointes ne sont pas incluses dans le fichier : le PDF en donne la liste de cette banque (libellé, statut, source,
  date, empreinte quand la pièce est un document du dossier) ; le cabinet les remet (aucune transmission, D-SC-2).
- **D-1086-3 — Générer** (`POST …/banques/{banqueId}/dossier/generer`, droit `preparer`, `BROUILLON` ou `PRET`,
  sinon `409 DOSSIER_FINANCEMENT_NON_MODIFIABLE`) : assemble les données du moment, rend le PDF et l'Excel, les range
  chez document-service (cible `DOSSIER_BANQUE`, `cibleId` `<banqueId>-PDF` et `<banqueId>-XLSX` : une chaîne de
  versions par banque et par format, D-1085-17) et inscrit la génération n de la banque (n = compteur de la banque).
  Requis : l'identité de l'entreprise (D-1109-17) et le prêt du projet, sinon `422 DONNEES_MANQUANTES`
  (`details.champs`). **Sans prévisionnel retenu** (jeune société sans projection, D-1109-23), le dossier se génère :
  les sections du prévisionnel, de l'annexe prudente et du plan de financement disent « non disponible » avec le motif,
  la capacité à rembourser est « non calculée », aucun point n'est tiré d'un chiffre absent ; rien n'est inventé (le
  figement restera refusé tant que l'exigence « prévisionnel » bloque). Une nouvelle génération remplace la précédente
  si elle n'était pas figée ; les versions figées restent.
- **D-1086-4 — Le nom de fichier** : `Dossier-<client>-<objet>-<banque>[-generique]-v<n>.pdf` (et `.xlsx`), mots
  sans accents ni espaces, coupés à 24 caractères chacun ; `-generique` quand la banque lit la version « banque
  générique UEMOA » du référentiel. Exemple : `Dossier-Kossi-camion-BOA-v1.pdf`.
- **D-1086-5 — Figer** (`POST …/banques/{banqueId}/dossier/figer`, droit **`valider`** : c'est la validation de
  l'associé, AC-6) : fige **la dernière génération telle qu'elle a été relue**, sans la rendre de nouveau (mêmes
  octets, même empreinte). Exige, dans l'ordre : `BROUILLON` ou `PRET` (`409 DOSSIER_FINANCEMENT_NON_MODIFIABLE`) ;
  une génération (`409 DOSSIER_BANQUE_A_GENERER`) ; une génération à jour (`409 DOSSIER_BANQUE_PERIME`, « à
  régénérer » : on ne fige pas ce qui ne correspond plus au dossier) ; aucun pro forma expiré (`409 PROFORMA_EXPIRE`,
  `details.proformas`) ; les exigences bloquantes **de cette banque** remplies (`409 EXIGENCES_BANCAIRES_INCOMPLETES`,
  `details.banques[]` de la forme de D-1085-10). Figer une génération déjà figée rend 200 sans rien écrire.
- **D-1086-6 — La version figée** garde : la version n, la date et l'auteur de la génération et du figement, l'état et
  la version du dossier de financement à la génération, le PDF et l'Excel (document, nom, taille, **SHA-256**, les 16
  premiers caractères à l'écran), la version du référentiel des exigences de la banque, les jeux d'hypothèses (retenu
  et prudent), l'**empreinte des données** (D-1086-7), la synthèse et les points. Retélécharger rend les octets rangés
  (en-tête `X-Empreinte-Sha256`) ; la réponse relit la synthèse rangée : **aucun recalcul**.
- **D-1086-7 — Périmée** : l'empreinte des données est le SHA-256 du JSON canonique (clés triées) de tout ce que le
  dossier de la banque montre (chiffres, textes, statuts des pièces, empreintes des documents), **hors** la date de
  génération, la version et le cabinet. À la lecture, au figement et à la remise, bilan réassemble et compare : une
  différence passe la génération (figée ou non) `perimee: true` (« à régénérer »). Ainsi toute modification compte,
  quel que soit son chemin (brouillon rouvert, pièce déposée, exercice validé, document régénéré, pièce qui expire),
  sans toucher les autres écritures du module.
- **D-1086-8 — `PRET` → `REMIS`** (port `VersionsFigees` de 1083, D-1083-9) : le port rend désormais l'état des
  versions figées du dossier — `FIGEE` si au moins une banque a sa dernière version figée à jour, `PERIMEE` si des
  versions figées existent mais toutes périmées, `ABSENTE` sinon — et la transition refuse `409 VERSION_FIGEE_ABSENTE`
  ou `409 VERSION_FIGEE_PERIMEE` (`details.banques[]` : banque, état). STORY-1107 le passera banque par banque. Le
  service des dossiers de banque **s'inscrit** auprès du port (registre, comme `GardesAvantPret`) : aucune dépendance
  circulaire, et un montage sans le module garde `AucuneVersionFigee`.
- **D-1086-9 — La synthèse d'une page (AC-8)** : *Qui* (raison sociale, forme, NIF, activité, date de création,
  ancienneté en années révolues) ; *Le projet* (objet, coût, apport et sa part, montant demandé, durée, différé) ; *Les
  garanties* (couverture retenue, couverture déclarée, valeur retenue) ; *La capacité à rembourser* (couverture du
  service de la dette centrale et prudente, **la plus basse** des exercices projetés, avec son exercice ; autonomie
  financière de la 1re année, indicateur de 1084) ; *Relation avec la banque* (celle de cette banque) ; puis les points.
- **D-1086-10 — Les points (AC-9)**, une table fermée de règles, chacune avec son chiffre mis en forme, aucune autre :
  forts — `COUVERTURE_CENTRALE` (minimale ≥ 1,20), `COUVERTURE_PRUDENTE` (minimale ≥ 1,20), `AUTONOMIE` (1re année ≥
  33 %), `GARANTIES` (couverture retenue au repère du profil, D-1106-14), `APPORT` (au repère du profil, D-1105),
  `RELATION` (`CLIENT_MOUVEMENTE`) ; vigilance — `COUVERTURE_PRUDENTE_FAIBLE` (< 1,20), `TRESORERIE_PRUDENTE_NEGATIVE`
  (exercice et montant, 1111), `CA_A_JUSTIFIER` (l'hypothèse et sa valeur, crédibilité de 1111),
  `MONTANT_SUPERIEUR_AU_SOUTENABLE` (le montant soutenable), `APPORT_SOUS_REPERE`, `GARANTIES_SOUS_REPERE`,
  `MOIS_DE_TRESORERIE_NEGATIF` (le premier mois et son solde, 1110). Les seuils 1,20 et 33 % sont des valeurs de
  démonstration (question 4 de A du 21/11).
- **D-1086-11 — Les sections du PDF**, dans l'ordre : 1 synthèse (une page), 2 l'entreprise, 3 le projet (pro forma,
  frais, coût, apport, prêt), 4 l'historique (jusqu'à trois exercices validés : compte de résultat — chiffre
  d'affaires, marge brute, EBE, produits, charges, résultat net ; bilan — total, dettes financières, BFR ; flux —
  trésorerie d'ouverture, de clôture, variation ; la liasse complète est une pièce jointe), 5 l'analyse (les 19
  indicateurs du dernier exercice validé, N et N-1, verdict ; les trois indicateurs de dette par exercice projeté),
  6 le prévisionnel retenu, 7 la trésorerie mensuelle (si la banque exige le plan mensuel), 8 le plan de financement,
  9 l'échéancier du prêt, 10 les garanties, 11 la note de présentation ou le plan d'affaires, 12 l'annexe « scénario
  prudent » (AC-10 : couverture, trésorerie de clôture, résultat net, central et prudent, repères 1,20, 0, 0), 13 les
  pièces jointes de cette banque. L'Excel reprend chaque tableau sur sa feuille, valeurs écrites telles quelles (aucune
  formule, comme D-1110-17). Pied de chaque page : la mention d'AC-11, « Préparé par <cabinet> », la date, la version et
  la page (cabinet inconnu : « le cabinet », D-1109-13).
- **D-1086-12 — L'analyse** est lue par un port `AnalyseDuDossier` (adaptateur : `AnalyseService` du module `bilan`,
  exporté par `BilanModule` — fichier commun) ; aucun exercice validé, ou analyse impossible : la section le dit.
  L'historique lit en plus, dans le même snapshot, le total du bilan, les dettes financières, les produits, les charges
  et les trois montants du tableau des flux (champs ajoutés à `ExerciceHistorique`, lus `null` s'ils manquent).
- **D-1086-13 — Voir avant de télécharger (AC-13)** : le PDF et l'Excel sont des documents du dossier : la réponse
  donne leur `documentId` et l'URL de `…/documents/{id}/apercu` (le PDF se voit tel quel ; l'Excel généré en tableau
  relu de ses octets, D-1110-18). Aucune route d'aperçu neuve.
- **D-1086-14 — AC-3 (l'analyse dans les exports existants des états)** : hors de cette PR — ces exports vivent dans
  `modules/bilan/export`, hors du dossier de C (D-L8-1), et ne touchent pas le parcours du dossier pour la banque, qui
  porte déjà l'analyse (D-1086-11). Nommé dans « Ouvert » (une story à placer, avec B pour le jeu d'états).
- **D-1086-15 — Le stockage** : le dossier de financement porte `dossiersBanque[]` (par banque : compteur de
  générations, dernière génération, versions figées) sous un compteur `revisionDossiersBanque` (deux gestes en même
  temps : `409 CONFLIT_CONCURRENT`). Aucune collection neuve, **aucune migration** (absent ⇒ `A_GENERER`).
- **D-1086-16 — Le contrat.** Routes (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et
  portée que 1083) : `GET /banques/{banqueId}/dossier`, `GET /banques/{banqueId}/dossier/pdf?version=` et
  `GET /banques/{banqueId}/dossier/xlsx?version=` (consulter, lecture seule ; sans `version` : la dernière génération) ;
  `POST /banques/{banqueId}/dossier/generer` (préparer) ; `POST /banques/{banqueId}/dossier/figer` (valider).
  Changement : `PRET` → `REMIS` lit les versions figées (D-1086-8). Refus neufs : 404 `DOSSIER_BANQUE_INTROUVABLE`
  (aucune génération, ou `version` inconnue) ; 409 `DOSSIER_BANQUE_A_GENERER`, `DOSSIER_BANQUE_PERIME`,
  `PROFORMA_EXPIRE`, `VERSION_FIGEE_PERIMEE` ; repris : 404 `BANQUE_INTROUVABLE`, 409 `EXIGENCES_BANCAIRES_INCOMPLETES`,
  `DOSSIER_FINANCEMENT_NON_MODIFIABLE`, `CONFLIT_CONCURRENT`, 422 `DONNEES_MANQUANTES`. Piste : `FINANCEMENT_MODIFIE`,
  `projet: 'DOSSIER_BANQUE'`, gestes `GENERATION`, `FIGEMENT`. Manifeste M49 **0.10.0** : trois lectures dans
  `routesLectureSeule`, **aucun droit neuf, aucun fait**.

## Critères d'acceptation (tests)

- Unitaires purs : synthèse et points sur la référence de la maquette (Ets Kossi : couverture retenue 197 %, déclarée
  275 %, valeur retenue 49 250 000, couverture centrale 1,56, prudente 1,12, autonomie 37,7 %, coût 31 250 000, apport
  6 250 000 (20 %), demandé 25 000 000, 48 mois, sans différé ; vigilance : prudente 1,12, trésorerie 2027 −754 142,
  soutenable 20 492 000) écrits en dur ; chaque règle de D-1086-10 aux deux bords ; empreinte stable et sensible à
  chaque champ ; nom de fichier ; le PDF (texte non compressé) porte la mention sur chaque page et les chiffres de la
  synthèse ; l'Excel porte les tableaux.
- e2e (harnais des aides, vrai moteur) : générer, relire, figer, retélécharger à l'identique ; refus de D-1086-5 ;
  périmée après une modification du brouillon ; `PRET` → `REMIS` refusé puis accepté ; droits ; les chiffres de l'Excel
  et de la synthèse sont ceux des routes de 1104 → 1111 (test qui compare) ; OpenAPI.
- Pile grp-c avec le vrai document-service : générer, aperçu, figer, retélécharger les mêmes octets, périmer, remettre.

## Livraison (2026-12-02) — groupe C, lot 8, n° 12

- **Code** : `prospera-bilan-service` #206, fusionnée en rebase (`dev` `599f723`, départ `174d6bb`), un commit. Dossier de C
  `modules/financement/dossier-banque/` (contenu et empreinte, synthèse et points, mise en pages, rendus PDF et Excel,
  assemblage, port de l'analyse, service), `FinancementDossierBanqueController` et son DTO ; `financement.service`
  (la remise lit les versions figées), `versions-figees` (registre), historique (résumé des trois états). Fichiers
  communs annoncés (D-L8-1) : copie du manifeste 0.10.0 et `ORIGINE.json`, `BilanModule` exporte `AnalyseService`,
  comptes de contrôleurs gardés (34 et 22 ; 39 et 34 nichés). Aucune dépendance neuve, aucune migration.
- **Conforme à D-1086-1 → 16.** Précisions :
  - **D-1086-17** — le nom de fichier reprend l'objet du dossier tel qu'il est saisi, coupé à 24 caractères
    (`Dossier-Kossi-Distribution-Achat-d-un-camion-de-liv-Orabank-Togo-v1.pdf`) ; l'exemple de la maquette suppose un
    objet court (« camion »).
  - **D-1086-18** — la remise (`PRET` → `REMIS`) et la lecture réassemblent le dossier de chaque banque qui a une
    version figée : une lecture coûte un assemblage (aides, exigences, pièces chez document-service). Mesuré sur la
    pile : une génération en 2 s.
  - **D-1086-19** — sur la pile réelle, la jeune société (créée le 01/02/2025, sans exercice validé ni prévisionnel,
    D-1109-23) ne peut pas être figée : `PREVISIONNEL` et le plan d'affaires sont bloquants. Le figement, la version
    figée relue à l'identique, la péremption et la remise sont prouvés par l'e2e (vrai moteur, société établie).
- **Preuves** :
  - unitaires neufs : `dossier-banque.spec.ts` (31 : synthèse sur la référence Ets Kossi écrite en dur, chaque règle de
    D-1086-10 aux deux bords, empreinte, noms, mentions, treize sections, texte du PDF non compressé — la mention sur
    chaque page —, Excel relu) et `ports.spec.ts` (2) ;
  - e2e neuf `test/financement-dossier-banque.e2e-spec.ts` : 9 tests (générer et comparer la synthèse et l'Excel aux
    routes de 1104 → 1111, aperçu et octets identiques, refus, jeune société, droits, figer et ses quatre refus,
    périmée puis remise, remise sans version figée, OpenAPI) ;
  - Node 24 (image `verification`) : e2e 53 suites (3 981) ; unitaires 1/2 201 suites (7 975 réussis, 6 sautés), 2/2 201 suites (5 484 réussis, 3 sautés) ; invariant de portée 7/7 ; e2e rejouées 5 suites (844) ; après les tests ajoutés, rejeu final sur `4017326` (e2e 4 suites (863), unitaires du module 37 suites (620 réussis, 1 sauté)) ; mutations 42/42 tuées (3 survivantes de la passe — le préfixe juridique en tête seulement, le soutenable à égalité, les trois derniers exercices — tuées par des tests ajoutés et rejouées) ; pile grp-c avec bilan (image de la branche) et le VRAI document-service (95a9466) : 22/22 contrôles OK : génération, noms, synthèse sans prévisionnel, aperçu PDF et Excel relus chez D, téléchargements à
    l'identique (PDF 21 419 octets, Excel 20 181), figer refusé (pièces bloquantes d'Orabank seule ; Ecobank à générer),
    périmée après un dépôt, régénérée (v1 `REMPLACE`, v2 `COURANT` chez D), `PRET` refusé ; 0 jeton dans les journaux.
- **Verrou** : 00:29 → 00:44 (Node 24, passe 1), 00:44 → 00:59 (passe 2 et pile), 01:00 → 01:02 (pile), 01:28 → 01:32 (rejeu final, après la fenêtre de D) ;
  B et D sont passés entre les passes ; rendu par `trap`, aucun conteneur `grp-c`.
- **Ouvert** :
  - → B : recopie de 0.10.0 au catalogue (groupée, SHA envoyé).
  - D-1086-14 : l'analyse dans les exports existants des états (AC-3), hors du dossier de C — à placer.
  - Question au PO (journal de C) : l'unité des montants de la liasse lus par le module `financement`.

## Amendement — AC-3 livré (02/12)

`prospera-bilan-service` #209 (`dev` `6e58956`, départ `d3ffbde`), un commit rejoué, arbres identiques. Fichiers
communs (`modules/bilan/export`, D-L8-1) avec l'accord de B du 02/12, annoncés dans « ⚠ Communs » du journal de C
avant la fusion (docs #1233, `main` `0b225d3`). D-1086-14 est servie : l'AC-3 n'est plus ouverte.

- **D-1086-20 — Où et quoi** : l'export des états (`GET …/bilan/export/etats/{jeuEtatsId}`, PDF et Excel) reçoit
  l'analyse du **même jeu**, la version figée exportée ou le brouillon (`AnalyseService.analyserJeu`, `exercice` et
  `version` de la source). Elle se pose en **ajout seul**, **après** les sections de `modeleLiasse`, qui ne changent ni
  de contenu ni d'ordre. Elle tient en deux sections : « ratios et délais », puis « montants ». L'export du
  prévisionnel ne change pas. Le code vit dans un fichier neuf, `export/modele-analyse.ts` (pur), appelé par
  `export.service.ts`.
- **D-1086-21 — Une seule division** : un indicateur `MONTANT` entre en unités mineures dans une colonne `MONTANT`,
  et `montant.ts` le met à l'échelle au rendu. Il reste le seul diviseur de l'export. L'analyse lue par le module
  `financement` (déjà en francs, D-1107-13) n'est pas employée ici.
- **D-1086-22 — Les valeurs sans devise** :
  - pourcentage : une décimale et « % » ;
  - ratio : deux décimales ;
  - années : une décimale et « ans » ;
  - jours : arrondis, avec « j » ;
  - la virgule est française, et un « -0 » s'écrit « 0 » ;
  - une valeur indéterminée s'écrit « n.d. », jamais 0 ;
  - une colonne N-1 absente reste vide ;
  - famille et appréciation s'écrivent en libellés : Structure, Liquidité, Rentabilité, Exploitation ; Très bon, Bon,
    Acceptable, Risqué.
- **D-1086-23 — Jamais un export en échec** : une analyse qui lève une erreur, non applicable ou sans indicateurs rend
  une seule section « Analyse financière » qui le dit, avec sa raison.
- **D-1086-24 — Le montage** : `AnalyseService` est injecté en `@Optional` dans `ExportService`, et `BilanModule` le
  fournit déjà. Un montage qui ne le fournit pas (les e2e et unitaires d'avant) exporte exactement le document
  d'avant. Les sections ajoutées portent la mention d'unité des états. L'audit `EXPORT_EFFECTUE` garde ses clés,
  sans aucun montant. L'empreinte d'un export change, puisque son contenu s'agrandit, mais deux exports de la même
  version gardent la même empreinte (AC-11 de 073).
- **Preuves** :
  - les tests existants de l'export passent sans changement ;
  - `modele-analyse.spec.ts` (15) : formats aux bords, ordre, colonnes, montant passé tel quel puis divisé une fois
    (PDF 1 234 567,89 ; Excel 1 234 567,89), sections d'indisponibilité ;
  - `export.service.spec.ts` (+7) : l'ajout seul vérifié section par section, en brouillon et en version figée ; la
    même version que les états ; l'unité ; l'Excel relu (une seule division) ; l'échec ; le prévisionnel et l'audit
    inchangés ;
  - Node 24 (image `verification` de `a9a2bcb`) : unitaires du module bilan 270 suites (11 559 réussis, 7 sautés) ;
    e2e export, audit, portée et OpenAPI, 4 suites (693) ;
  - mutations 21/21 tuées ;
  - aucune pile compose : aucune route ne change.
- **Verrou** : 05:58 → 06:12, libre à la prise ; rendu par `trap`, aucun conteneur `grp-c`.

## Correctif du 2026-12-23 (trouvé en codant FE-155) — les pièces d'une banque, sans celles des autres

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1086-25** — Les pièces jointes du dossier d'une banque se lisent pour cette banque seule. Avant, le nom, la date et l'empreinte
  venaient de la banque la plus en défaut, ou de la première : une lettre signée « par banque » perdait sa source et son empreinte tant
  qu'une autre banque n'avait pas la sienne, puis portait le nom de la lettre de la première banque ; et déposer la lettre d'une
  autre banque périmait ce dossier.
  Un dossier touché, pas encore remis, devient périmé : il se régénère. Pour une banque **déjà remise**, rien ne se régénère : une
  version figée sur l'ancienne lecture reste à jour et son visa n'est pas caduc.

## Correctif du 2026-12-24 (trouvé en codant FE-142) — la raison d'une version périmée, l'ancienneté, un texte à trous

Codé dans `prospera-bilan-service`, branche `c-financement-fe142` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1086-26** — `raisonsPeremption` sur chaque génération : `{ code, etape, changements: [{ libelle, nature }] }`. Une génération garde
  désormais l'empreinte de chaque élément montré à la banque (un montant, un pro forma, une garantie, une pièce, un texte), pas
  seulement l'empreinte de l'ensemble ; la lecture compare élément par élément. Codes : `PROJET`, `CHIFFRES`, `GARANTIES`, `PIECES`,
  `TEXTES`, `ENTREPRISE`, `BANQUE`, `PIECE_EXPIREE`. Une génération d'avant ce correctif n'a que l'empreinte de l'ensemble : périmée,
  elle rend une liste vide, « raison inconnue ». Rien n'est deviné, aucune migration.
- **D-1086-27** — L'ancienneté de l'entreprise (en années) entrait dans l'empreinte au jour de la lecture : à la date anniversaire, une version
  figée devenait périmée, son visa caduc et la remise refusée, sans que rien ait changé. Une génération se compare maintenant avec
  l'ancienneté au jour où elle a été générée. L'empreinte elle-même ne change pas : la retirer aurait périmé toutes les versions figées.
  Une pièce ou un pro forma qui expire périme toujours : la banque lirait « fournie » pour une pièce qui ne l'est plus.
- **D-1086-28** — Figer refuse `409 TEXTE_A_PRECISER` si un texte imprimé dans le dossier de la banque contient encore « [à préciser : …] » ;
  `details.textes` dit lequel, dans quel bloc et sur quelle ligne. Un Word déposé par le cabinet n'est pas relu : le dossier le cite
  sans l'imprimer.
  La même règle vaut pour **viser** et pour **remettre** une version figée avant elle. On le sait sans deviner : à jour, une version imprime
  les textes d'aujourd'hui, que son empreinte couvre ; périmée, le visa et la remise étaient déjà refusés. La version n'est pas modifiée et
  reste lisible, même déjà remise (elle ne se vise alors plus). Le remède : corriger le texte dans la demande en brouillon, régénérer, figer.
- **D-1086-29** — Un bloc resté vide s'imprime « [À compléter : …] ». Cela arrive quand le profil a changé : le plan d'affaires commencé pour
  une jeune société reste imprimé une fois la société établie, où la banque ne l'exige plus (et l'inverse pour la note). Figer, viser et
  remettre refusent alors `409 BLOCS_A_COMPLETER` ; `details.documents` dit quel document, quelle section et quel bloc.

## Hors périmètre

- AC-3 (D-1086-14), **livré le 02/12 (amendement ci-dessus)** ; la remise banque par banque, les compléments et la réponse (STORY-1107, 1108) ; l'écran (FE-142).
- La fusion des pièces jointes dans un seul fichier ; l'envoi à la banque (D-SC-2).
- La projection d'une jeune société depuis le questionnaire (D-1109-23, question au PO).
