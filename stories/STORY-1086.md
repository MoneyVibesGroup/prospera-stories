# STORY-1086 : Le dossier pour la banque, assemblé et figé, un par banque

Status: in-progress — **fiche écrite le 2026-12-01** juste avant le code (groupe C, lot 8, n° 12) ; contrat annoncé
avant le code dans « ⚠ Contrats » du journal de C. La story n'avait pas de fiche : sa source est son bloc de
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

## Hors périmètre

- AC-3 (D-1086-14) ; la remise banque par banque, les compléments et la réponse (STORY-1107, 1108) ; l'écran (FE-142).
- La fusion des pièces jointes dans un seul fichier ; l'envoi à la banque (D-SC-2).
- La projection d'une jeune société depuis le questionnaire (D-1109-23, question au PO).
