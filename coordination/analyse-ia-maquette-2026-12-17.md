# À quel niveau une IA sert dans Prospera : analyse de la maquette (17/12/2026, relue le même jour)

**Demande de l'utilisateur (17/12)** : « Analyse profondément la maquette et dis-moi à quel niveau une IA sera utile. »
**Relecture du 17/12, après sa lecture de la première version (#1541)** : « il y a beaucoup que tu n'as pas pris en compte ». Il cite :
- remplir les classeurs ;
- les prévisions ;
- l'analyse et le rapport au dirigeant ;
- la recherche des anciennes factures aux archives ;
- le conseil fiscal, que l'IA traitera avec un RAG, de façon professionnelle.

**Deuxième relecture du 17/12** : passe dédiée, écran par écran et geste par geste, sur trois grands parcours :
- **l'Atelier** (§8) ;
- **le dossier de financement** (§9) ;
- **le module Bilan** (§10).

Elle met à jour le classement (§11) et mesure la couverture de chaque module dans la note (§12). Les sections 1 à 7 restent valables ; quand elles divergent, ce sont les sections 8 à 12 qui font foi.

**Auteur** : groupe D, sous-session d'analyse. Aucun code écrit ; aucune maquette dessinée.

**Note sœur** : `coordination/socle-documents-et-lots-2026-12-17.md` (la chaîne de lecture des pièces en six étapes, STORY-1287 PaddleOCR). Les deux notes s'accordent. Le propriétaire de l'enregistrement des corrections est `document-service`, sur l'instance.

## Ce qui a été relu

**Environ 100 écrans et vues**, dans la maquette `prototypes/prospera-prototype.html` (`origin/main` `561a719`, 51 913 lignes, lue par extraits) :
- 23 pages ;
- 20 onglets de l'Atelier ;
- 10 onglets de la fiche dossier ;
- 10 panneaux du Bilan ;
- 14 sections de « Impôts et taxes » ;
- environ 23 vues rendues par le script : connexion, double authentification, téléphone du dirigeant, ventes de la PME, parrainage, administration, SYCEBNL, lot 9.

Lus aussi :
- les fiches FE-041, 043, 096, 143, 149, 150, 164, 165, 170, 181 → 193 ;
- les stories 1097, 1109, 1111, 1164, 1247, 1249, 1279, 1280 ;
- le plan du lot 9 ;
- la spine de l'IA commune (AD-24, 25, 26, 43) ;
- dans le code : `prospera-ia-service`, `prospera-apprentissage-service`, `document-service` (OCR, index de recherche de la GED, STORY-1122) et `prospera-comptabilite-service` (factures) ;
- le corpus CGI et LPF.

**Les vues que la première version n'avait pas couvertes, ou trop vite** :
- **Classeurs** :
  - le classeur de dépôt de la DSF (FE-096 : 92 feuilles, dont 36 non prises en charge) ;
  - les feuilles de justification, le programme de travail, la grille de contrôle interne et la lettre de recommandations de la révision (FE-164, STORY-1160 → 1162) ;
  - les six documents du dossier de crédit et leurs blocs « à compléter » (STORY-1109).
- **Prévisions** :
  - les hypothèses et la projection (FE-035, FE-036) ;
  - les aides à la décision (STORY-1111) ;
  - la trésorerie mensuelle du projet (1110) ;
  - le budget et l'exécution budgétaire, les états par bailleur et les contributions en nature des associations et projets (SYCEBNL, FE-189) ;
  - le registre des donateurs (FE-188).
- **Analyse et rapport au dirigeant** :
  - le reporting du mois (FE-165, STORY-1164) ;
  - l'analyse financière (FE-141) ;
  - le bilan en langage clair (1254, livré par le poste 2 le 17/12, en intégration) ;
  - l'impact d'une mesure et ses courriers (1253) ;
  - les repères de secteur NAEMA (FE-183) ;
  - la rentabilité du cabinet (FE-174) ;
  - le tableau de bord d'accueil.
- **Archives** : la **recherche** de FE-143 (« retrouver en moins de trois gestes », FR-9) et l'index aveugle de `document-service` (STORY-1122).
- **Fiscal** :
  - le résultat fiscal, réintégrations et déductions par code de la DSF (FE-050) ;
  - les déficits (FE-117) ;
  - le statut du paquet et sa garantie (FE-102 amendée) ;
  - les implantations et la base de rémunération (FE-113, FE-114).
- **Côté PME** :
  - l'espace du dirigeant sur son téléphone (FE-168) ;
  - les devis, proformas et factures de la PME (FE-176) ;
  - les factures récurrentes et les relances d'impayés (FE-177).
- **Le reste** :
  - immobilisations et amortissements (FE-097, FE-098), inventaire (FE-084) ;
  - notes annexes publiées (FE-092), contrôles de la liasse (FE-078) ;
  - plan comptable propre (FE-148), tenue de l'exercice (FE-158), axes (FE-146) ;
  - profil de la société (FE-040), portefeuille et création de dossier (FE-D00, FE-D01), fil d'activité (FE-068) ;
  - double authentification (FE-166), rôles (FE-115), parrainage (FE-178), administration (PRA-08, PRA-09).

## Le verdict (revu)

1. **La saisie reste le premier gisement.** Lire la pièce, puis proposer le compte : c'est 60 à 70 % du temps d'un collaborateur sur un dossier de PME.
2. **Remplir les classeurs vient juste après**, et la première version l'avait manqué.
   - Le classeur de dépôt de la DSF a 92 feuilles : 36 ne sont pas prises en charge, 27 se saisissent et 4 se recopient à la main.
   - Il faut y ajouter les feuilles de révision et les documents du dossier de crédit.
   - Les trois quarts de ce remplissage relèvent de **règles d'agrégation** sur des données que Prospera a déjà. Le reste, de l'**extraction** des pièces et d'une **rédaction sourcée**.
3. **Le conseil fiscal devient un usage de premier plan, sous la forme d'un assistant RAG professionnel (§4).**
   - Il repose sur un corpus validé et daté, des citations vérifiées mot pour mot, des refus quand la source manque et le visa de l'expert-comptable.
   - Il **explique, repère et prépare**. Le **moteur fiscal calcule**.
   - Il n'est plus classé « dangereux » : il est encadré.
4. **Le rapport au dirigeant et l'analyse** sont un usage naturel de la rédaction sourcée. Les chiffres viennent des états, les phrases citent leur poste (1254, 1164, FE-141). Un écran manque : le rapport de gestion annuel.
5. **La recherche aux archives est utile si elle est bien faite (§5).**
   - La requête en langage naturel est traduite en filtres visibles.
   - La recherche porte sur les champs extraits et sur le texte lu, **sans jamais sortir du droit d'accès** ni de l'index chiffré du cabinet.
6. **Les prévisions ont surtout besoin de statistiques simples**, pas d'un modèle de langage : saisonnalité, délais de paiement des clients, repères de secteur. Le langage ne sert qu'au récit du plan d'affaires.
7. **Restent sans IA** :
   - le **calcul** de la TVA, de l'impôt et de la liasse, au moteur fiscal ;
   - la paie et la CNSS, au calcul réglementaire ;
   - la clôture, le temps, la facturation et la double authentification.

---

## 1. Le tableau principal, geste par geste

Légende :
- **Technique** : *Règle* (code déterministe, paquet, gabarit) ; *OCR* (lecture de caractères et extraction de champs) ; *Recherche* (recherche floue ou sémantique) ; *RAG* (recherche dans un corpus, puis réponse citée) ; *Stat.* (statistique simple : moyenne saisonnière, délai moyen) ; *Classeur* (petit modèle d'apprentissage classique) ; *LLM* (modèle de langage) ; *Vision* (modèle d'image et de langage).
- **Priorité** : P1 = dans la 1.0 ; P2 = après le socle ; P3 = plus tard ; « — » = pas d'IA.
- La marque **(revu)** signale une ligne changée par la relecture.

### 1.1 Saisie, pièces, OCR

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Déposer un lot de factures** (Atelier › Factures, FE-149) | Tape tiers, date, numéro, HT, TVA et TTC pour chaque facture | Lire les champs, contrôler HT + TVA = TTC, repérer le doublon | **OCR + règles d'extraction**. **PaddleOCR** (STORY-1287) remplace Tesseract sur les photos et les tickets, sur processeur seul | Fort : 2 à 4 min par facture → 20 à 40 s de relecture | Fiscal : TVA déduite à tort, date hors exercice | STORY-1097, FE-149/150 livrées ; `OcrProvider` (Tesseract) ; STORY-1287 ready-for-dev | **P1** |
| **Relire une pièce à côté de son image** (FE-149) | Compare l'image et les valeurs, corrige | Confiance par champ ; zone lue surlignée | OCR (boîtes de STORY-1287) | Moyen | — | Image à côté : livrée. Zone surlignée : absente | P1 |
| **Pièce que l'OCR ne lit pas** (FE-172, STORY-1207 / 1271) | Saisie à la main, **absente** du contrat de FE-149 | Lire les seuls champs ambigus, chacun citant sa source dans la pièce | Étape 4 du socle : **LLM** (`qwen3:8b`) sur le texte OCR ; **Vision** (Qwen-VL, olmOCR) seulement avec une carte graphique | Moyen : 10 à 20 % des pièces | Élevé : un chiffre inventé. Garde : cohérence arithmétique, citation, relecture | 1271 et 1207 au lot 10 | P2 |
| **Vente : choisir le client** (D-1097-3) | Choisit dans la liste | Rapprocher le nom ou le NIF lu des tiers du dossier | **Recherche floue** | Faible à moyen | Faible | Rien | P2 |
| **Choisir le compte d'une ligne** (Brouillard, FE-191, STORY-1279) | Choisit compte, TVA, axe | Proposer, avec la provenance | Règles (FE-170) → mémoire (FE-150) → lexique N0 (1279) → plus tard un **classeur** entraîné sur les corrections | Fort sur le volume | Fiscal moyen | FE-170, FE-150 livrées ; 1279 fermée jusqu'à 1248 | **P1** règles ; P3 classeur |
| **Écritures des flux, récurrentes, actions en masse** (FE-159, 172, 171) | Valide | — | Règle | — | — | 1143 → 1146, 1205, 1206 | — |
| **Photo d'un cahier tenu à la main** (FE-043/044) | Le commerçant photographie, le cabinet relit | Lire l'écriture manuscrite ; proposer le poste de dépense | PaddleOCR (moyen sur le manuscrit), Vision (bon). Poste : **classeur** sur le libellé | Fort pour la clientèle informelle | Élevé : document opposable ; jamais de poste « au hasard » | 084 livrée | P2 |
| **Pièces envoyées par le dirigeant depuis son téléphone** (FE-168, FE-167 « Ranger cette pièce ») **(revu)** | Range chaque pièce reçue sur la demande qui l'attend | Contrôler la photo (floue, coupée), reconnaître le type, proposer la demande et le mois | **Règle** pour la netteté ; **Classeur** pour le type ; OCR pour la date | Moyen | Faible | Rangement « sur la première ligne qui l'attend » | P2 |
| **Caisse et mobile money** (FE-162) | Saisit captures et SMS | Lire montant, référence, date | **Règle** (format fixe des SMS) ; OCR pour les captures | Moyen | Numéros de téléphone | Rien | P2 |
| **Imports, profils, plan comptable, tenue, axes** (FE-169, FE-048, FE-148, FE-158, FE-146) | Dépose, règle | — | Règle | — | — | Livré ou en cours | — |
| **Compte inconnu d'une balance importée** (STORY-1250) | Choisit le compte | Proposer d'après le libellé | **Recherche** + règle de classe | Moyen | Faible | 1250 (B) | P1 |
| **KYC, statuts, carte CFE, profil de la société** (FE-041, FE-040) | Relit le pré-rempli | — de plus | OCR + règles | Acquis | **Élevé** (pièces d'identité) : sur l'instance seulement | 081 livrée | (fait) |

### 1.2 Banque, lettrage, anomalies, clôture

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Pointage** (Rapprochement, FE-049/069) | Pointe | Apparier montant, date, référence | **Règle** ; recherche floue sur les libellés obscurs | Moyen | Faible | Livré | P1 règle |
| **Relevé bancaire en PDF** | **Refusé** (« CSV ou Excel uniquement ») | Lire le tableau, contrôler le solde | Texte natif du PDF, puis **OCR de tableau** (PaddleOCR) | **Fort** au Togo | Moyen : solde de contrôle obligatoire | Rien ; étape 1 du socle | **P2** |
| **Lettrage** (FE-191, STORY-1280) | Lettre | Proposer | **Règle N0** ; classeur pour les partiels | Moyen | Faible | 1280 en cours | P1 règle |
| **Anomalies du journal** (FE-163) | Regarde les 10 points | — en 1.0 ; plus tard, montants atypiques | **Règle** ; **Stat.** ensuite | Moyen | Faux positifs | 1157 | P1 ; P3 stat. |
| **Clôture du mois, fin d'exercice, inventaire, immobilisations** (FE-160, 161, 084, 097, 098) | Passe les régularisations | — | Règle + jugement humain | — | Fiscal (provisions) | Livré ou en cours | — |

### 1.3 Classeurs : les remplir à partir des pièces et des données **(nouveau)**

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Classeur de dépôt DSF : les 27 feuilles « à saisir »** (Bilan › Classeur, FE-096) : notes 1, 3A → 3E, 4, 7, 8, 12, 13, 15 → 19, 27B, 28, 31 → 34 | Saisit chaque tableau de note | Pré-remplir depuis la balance, le registre des immobilisations, les tiers et les écritures | **Règle d'agrégation**, sans aucun modèle | **Fort** : des heures par liasse | Fiscal : document déposé. Garde : chaque case porte sa source (la route `…/trace` existe) | 17 feuilles remplies, 8 calculées | **P1** (règles) |
| **Les 36 feuilles « non prises en charge »** : résultat fiscal, liquidation, déficits, détail des charges et des produits (P64 → P69), CA fiscal, dettes et créances fiscales, TVA, TVM, provisions, amortissements, principaux clients et fournisseurs, dirigeants, fiche d'identification 2 | Recopie à la main dans GUDEF | Remplir depuis le moteur fiscal (résultat, liquidation, déficits), la balance et les tiers (détails, listes), les **statuts lus par OCR** (dirigeants) | **Règle** pour la plupart ; **OCR** pour les dirigeants ; **Classeur** pour ventiler un compte en rubriques de détail quand le plan ne suffit pas | **Fort** | Fiscal élevé : chaque montant cite son origine, rien n'est déposé sans visa | Le moteur calcule déjà ces montants ; la transcription manque | **P1 → P2** (par lots de feuilles) |
| **Les 4 feuilles « à recopier »** (notes 21, 22, 26, 30) | Recopie | Idem | Règle | Moyen | — | — | P2 |
| **Notes de texte** (note 2 : informations obligatoires, règles et méthodes ; note 35 : informations sociales et environnementales) | Rédige | Brouillon à partir du dossier : référentiel, méthodes d'amortissement, effectif, événements | **Gabarit** d'abord ; **LLM** sourcé (FE-190), chiffres verrouillés (AD-26) | Moyen | Moyen : document déposé | Rien | P2 |
| **Feuilles de justification des soldes** (Révision, FE-164, STORY-1160) | Rassemble les justificatifs par cycle : relevé au 31/12, factures non payées, PV de caisse | Retrouver la pièce aux archives (« le relevé de décembre n'est pas aux archives » → demande au client), lister les non-lettrés, rapprocher le solde | **Règle** (lettrage, soldes) + **Recherche** aux archives (§5) | **Fort** à la révision | Moyen : une pièce mal rattachée. Garde : la revue par une autre personne | Éléments pré-remplis dessinés | **P2** |
| **Programme de travail** (13 travaux, STORY-1161) | Coche | — | Règle | — | — | Dessiné | — |
| **Grille de contrôle interne** (STORY-1162 : « la même personne saisit et paie ? »…) | Interroge le client, coche | Proposer une réponse **observée** dans les données (qui saisit et qui valide les paiements, factures de vente sans trou de numéro) | **Règle** sur la piste d'audit et la numérotation | Moyen | Moyen : une réponse déduite à tort. Toujours « proposée, à confirmer » | Grille « proposée, à valider par l'expert » | P2 |
| **Lettre de recommandations** (STORY-1162) | Rédige depuis les constats | Brouillon : un constat → un risque → une recommandation, chacun relié à son observation | **Gabarit** ; **LLM** sourcé (FE-190) | Moyen | Juridique : la responsabilité du cabinet | Lettre générée depuis les observations (gabarit) | P2 |
| **Dossier de crédit : six documents, blocs « à compléter »** (onglet `financement`, STORY-1109) : note de présentation, plan d'affaires, lettres, décision des associés | Rédige les blocs (parcours du promoteur, marché, stratégie) ; « modèles remplis, sans IA » par décision | Brouillon des blocs à partir du dossier et d'un entretien ; les chiffres viennent de la projection | **Gabarit** (existant) ; **LLM** sourcé, option à ouvrir par l'utilisateur (FR-IA07, FR-IA09) | Moyen à fort : le dossier est signé (1241) | Engagement du cabinet devant la banque | 1109 livrée (gabarits) | P2 |
| **Ce que la banque exige, et ce qu'il manque** (STORY-1085) | Cherche chaque pièce exigée | Retrouver les pièces exigées aux archives, dire ce qui manque | **Recherche** + **Classeur** de type de pièce | Moyen | Faible | Liste des exigences (1085, 1265) | P2 |

### 1.4 Prévisions **(nouveau ou revu)**

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Hypothèses de prévisionnel** (Bilan › Prévisionnel, FE-035) ; **aides à la décision** (STORY-1111) | Pose les hypothèses ; les suggestions viennent de l'historique, avec leur crédibilité | Ajouter la **saisonnalité** mensuelle et le **repère de secteur** de chaque hypothèse | **Stat.** (moyennes saisonnières sur les ventes mensuelles) ; repères NAEMA agrégés et consentis (FE-183, P8) | Moyen | Engage le cabinet devant la banque. Toujours « suggérée, avec sa source » | 1111 livrée (règles) | P2 |
| **Projection 3 ans, trésorerie mensuelle, scénarios** (FE-036, STORY-1110) | Lit | — : un calcul | Règle | — | — | Livré | — |
| **Récit du plan d'affaires** (STORY-1109) | Rédige | Brouillon sourcé : chaque phrase cite une hypothèse ou un chiffre de la projection | **LLM** sourcé | Moyen | Moyen | Gabarits | P2 |
| **Trésorerie à 13 semaines** (Veille, FE-182, STORY-1252) | Rien d'outillé | Prévoir les encaissements au **délai de paiement réel** de chaque client | Règles T-01 → T-03 ; puis **Stat.** (délai moyen observé par client) | Moyen | Moyen : jamais bloquant | 1252 | P1 règles ; P2 stat. |
| **Budget et exécution budgétaire, états par bailleur, contributions en nature** (SYCEBNL, FE-189) | Saisit le budget ; ventile les charges par bailleur | Rattacher les lignes du budget aux comptes ; proposer le bailleur d'une charge ; commenter les écarts | **Règle** (axes) + **Classeur** ; commentaire en **gabarit**, puis LLM | Moyen | Moyen : compte rendu au bailleur | FE-189 dessinée | P2 |
| **Budget annuel d'une PME, prévu contre réalisé** | — (pas d'écran) | Comparer chaque mois, expliquer l'écart | Règle + gabarit | Moyen | Faible | **Manque** (§6) | P3 |

### 1.5 Analyse et rapport au dirigeant **(revu)**

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Reporting du mois** (Atelier › Reporting, FE-165, STORY-1164) | Envoie la page ; écrit le « mot » (faits marquants, décisions attendues) | Brouillon des **faits marquants** depuis les écritures du mois : nouveau gros client, charge inhabituelle, trésorerie sous un seuil | Trois messages choisis par **règle** (existant) ; faits marquants : **Règle** de détection + **LLM** sourcé, chiffres verrouillés | Moyen par dossier, **fort à l'échelle du portefeuille** | Faible : relu, puis envoyé par un humain | 1164 | P1 règles ; P2 LLM |
| **Analyse financière** (FE-141) ; **bilan en langage clair** (STORY-1254, livrée par le poste 2 le 17/12, en intégration) | Commente les 19 indicateurs | Phrases sourcées, chacune reliée à son poste, son montant et son exercice | **Gabarit** (1254) ; **LLM** pour le ton | Moyen | Faible si chiffres verrouillés | 1254 en intégration | P1 |
| **Commentaire des écarts N / N-1** (Révision › ce qui a bougé, FE-164) | Explique chaque variation | Explication proposée depuis les écritures du compte | **Règle** (seuils) + **gabarit**, puis **LLM** | **Fort** | Moyen | Seuils dessinés | P2 |
| **Rapport de gestion annuel et procès-verbal d'approbation des comptes** | Rédigés dans Word | Brouillon depuis la liasse figée et le bilan en clair | **Gabarit** + **LLM** sourcé | Fort (chaque dossier, chaque année) | Juridique (OHADA) : signé par le dirigeant | **Manque** (§6) | P2 |
| **Veille du portefeuille, dossiers fragiles, impact d'une mesure et courriers, score de santé** (FE-182, 1252 → 1254, 1273) | Rien d'outillé | Signaler, expliquer, préparer le courrier | **Règles** ; plus tard un **classeur** sous le même contrat | Moyen (valeur commerciale forte) | Moyen : jamais un prix, jamais bloquant | B, lot 9 | P1 |
| **Repères de secteur** (FE-183) | — | Situer le dossier face à son secteur | **Stat.** sur des agrégats consentis (k ≥ 5) | Moyen | Données d'autres cabinets : agrégats seulement | FE-183, 1255 | P2 |
| **Rentabilité du cabinet, temps, facturation** (FE-174, FE-173, FE-144) | Lit | Repérer une mission sous-facturée (heures contre forfait) | **Règle** | Faible | — | Lot 8 de D | — |
| **Tableau de bord, fil d'activité, échéances** (accueil, FE-068, FE-094) | Lit | — | Règle | — | — | Livré | — |

### 1.6 Fiscal : le moteur calcule, l'assistant explique, repère et prépare **(revu)**

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **TVA, impôt, TPU, minimum forfaitaire, déficits, liasse** (FE-116, 117, 118, `fis-tab=tva`) | Relit | **Le calcul reste au moteur, jamais à un modèle** | **Règle** (paquet fiscal) | — | — | Livré | — |
| **Expliquer un calcul** (à côté de chaque montant du moteur) | Refait le raisonnement pour le client ou pour l'OTR | Expliquer la trace du moteur en phrases, avec l'article de chaque étape | **Gabarit** sur la trace + **RAG** pour l'article cité | Moyen | Faible si la trace fait foi | Trace du moteur ; marqueur du paquet (FE-102) | **P2** |
| **Repérer un oubli : réintégrations** (Résultat fiscal, FE-050) | Saisit les réintégrations par code de la DSF | Proposer les réintégrations probables (amendes et pénalités, charges somptuaires, TVA non récupérable, provisions non déductibles, dons au-delà du plafond), chacune avec son article | **Règle** sur les comptes + **Classeur** sur les libellés + **RAG** pour la citation | **Fort** : le redressement le plus fréquent | Fiscal : toujours une proposition, montant pris aux écritures | Saisie par code | **P2** |
| **Repérer un oubli : obligations** (FE-112, FE-113) | Suit la liste dérivée | Signaler l'obligation manquante (retenues à la source, TVM) | **Règle** (dérivation) | Moyen | — | 1.0 | — |
| **Optimisation légale** (FE-052, STORY-1277) | Cherche les leviers | Leviers avec base légale ; chiffrés par le moteur | **Règle** + **RAG** | Moyen | Frontière de l'abus de droit : refus (§4) | 1277 en code | P2 |
| **Préparer un contrôle fiscal** (FE-193, STORY-1276) | Rassemble, rédige la réponse à l'OTR | Délais (LPF), redressement gonflé, brouillon de réponse cité | **Règle** + **RAG** + **LLM** (FE-190) | Fort quand le cas se présente | Juridique : rien n'est envoyé par l'assistant | 1276 en code | P2 |
| **Question fiscale** (assistant RAG, §4) | Cherche dans le CGI | Réponse citée, datée, visée | **RAG professionnel** (§4) | **Fort** pour un petit cabinet | Encadré par le dispositif du §4 | **Aucun écran** (Copilot hors 1.0) | **P2** dès que le corpus est validé |
| **Obligations, échéances, dépôt, rejet, export** (FE-094, FE-081, FE-095, FE-038) | Suit, dépose | — | Règle | — | — | Livré | — |

### 1.7 Archives, relation client, missions, cabinet

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Retrouver une ancienne pièce** (Archives du client, FE-143, recherche) **(nouveau)** | Tape un tiers ou une référence ; filtre par nature, exercice, mois, montant | Comprendre « la facture CEET de mars 2025 » et la traduire en filtres visibles ; trouver par les champs extraits ; trouver par le sens | Requête → filtres : **Règle** + dictionnaire des tiers ; champs extraits : **index** ; sens : **Recherche** sémantique **sur l'instance seulement** (§5) | **Fort** à la révision, au contrôle et au dossier de crédit | Droits d'accès, pièces sensibles, fuite d'un index (§5) | Index aveugle (1122), recherche par mots et filtres, « chez mes autres clients » | **P2** |
| **Classer une pièce dans les archives** (FE-151) | Choisit type et fonds | Proposer le type | **Classeur** + mémoire de classement | Faible à moyen | Faible | 1100 | P2 |
| **Lettre de mission** (FE-144, FE-190, 1272) | Part du modèle publié | Adapter les clauses | **Gabarit** ; LLM sourcé en option | Faible à moyen | Juridique | AP-52, FE-190 | P2 |
| **Demandes, relances, commentaires** (FE-167) ; **relances d'impayés de la PME** (FE-177) | Liste, relance | — pour la liste ; ton du texte | **Règle** + **gabarit** | Moyen | Jamais seul (D-192-5) | 1174 → 1178, FE-177 | P1 règle |
| **Devis, proformas, factures de la PME** (FE-176) | Le dirigeant facture | — | Règle | — | — | Dessiné | — |
| **Paie, bulletins, DRC de la CNSS** (FE-145) | Saisit ou importe | — : calcul réglementaire | Règle | — | **Données personnelles maximales** (AD-27) | Livré | — |
| **À valider aujourd'hui** (FE-181) ; **agents sous mandat** (FE-192) | — | File ; actions non engageantes sous mandat | Contrat 1246 ; règle + mandat | Faible à moyen | Élevé si mal borné | 1246 livrée ; 1281/1282 | P1 / P2 |
| **Prospects, parrainage, double authentification, rôles, administration** (FE-175, 178, 166, 115, PRA-08/09) | — | — | Règle | — | — | — | — |
| **Assurance** | — | — | — | — | — | Aucun écran (référentiels CIMA seulement) | hors périmètre |

**En résumé, sur une soixantaine de gestes :**
- environ 25 n'ont besoin d'aucune IA ;
- environ 15 se règlent par une règle ou un gabarit (dont le gros du remplissage des classeurs) ;
- environ 10 demandent de l'OCR, de la recherche ou des statistiques simples ;
- environ 10 justifient un modèle de langage, toujours avec ses sources (rédaction, RAG fiscal, champs ambigus).

## 2. Les niveaux d'IA, du plus sûr au plus risqué

| Niveau | Où il sert dans la maquette | Garde-fou |
|---|---|---|
| **1. Automatisation par règles** | Règles d'affectation, mémoire, flux, récurrentes, anomalies, clôture, relances, veille, **remplissage des classeurs** (DSF, feuilles de révision), **trace du moteur fiscal** | Règle lisible, versionnée, citée sur chaque ligne ; **chaque case d'un classeur porte sa source** |
| **2. Extraction (OCR, champs)** | Factures, cahiers, pièces du téléphone, KYC et statuts (dont les **dirigeants de la DSF**), captures, relevés PDF | DO-1 : l'OCR propose, l'humain décide ; confiance par champ ; cohérence arithmétique ; rien n'est écrit sans relecture |
| **3. Classement, proposition, recherche** | Imputation, lettrage, compte inconnu, type de pièce, poste de dépense, bailleur d'une charge, **réintégrations probables**, **recherche aux archives** | Choix fermé dans le plan du dossier ; jamais `AUTO` ; **la recherche filtre par les droits avant de classer** |
| **4. Détection d'anomalies et statistiques** | Anomalies, révision, score de santé, dossiers fragiles, **saisonnalité et délais de paiement** des prévisions, repères de secteur | Une raison nommée par alerte ; jamais bloquant ; agrégats consentis seulement (k ≥ 5) |
| **5. Rédaction sourcée** | Lettre de mission, relances, courriers, **faits marquants du mois**, bilan en clair, **rapport de gestion**, **notes de texte**, **lettre de recommandations**, **blocs du dossier de crédit**, récit du plan d'affaires | Une phrase sans source est marquée ; aucun chiffre inventé (AD-26) ; brouillon jamais envoyé seul |
| **6. Assistant fiscal RAG** | Question fiscale, explication d'un calcul, oublis, optimisation, contrôle | Le dispositif du §4 : corpus validé et daté, citation vérifiée mot pour mot, refus, visa ; **le moteur calcule** |
| **7. Agent sous mandat** | FE-192 | Type non engageant et réversible ; mandat borné ; interrupteur ; ni dépôt, ni validation, ni message à une personne sans humain |

## 3. Les données d'entraînement : ce qu'il faut enregistrer dès le départ

### 3.1 Ce que chaque écran produit quand le comptable corrige

| Écran | L'événement d'apprentissage | Les champs à garder | Qui le garde |
|---|---|---|---|
| Factures, cahiers, pièces du téléphone, captures | **Champ rectifié** | pièce (empreinte), champ, valeur lue, valeur retenue, confiance, zone et page, moteur et version, sens, auteur pseudonymisé, date | **`document-service`**, sur l'instance, lié à la pièce. La comptabilité, qui reçoit les corrections à l'inscription, les lui remet (à créer) |
| Pièce illisible saisie à la main | **Étiquette complète** | pièce + valeurs saisies + raison de l'échec | `document-service` (geste à créer, §6) |
| Imputation, règles, mémoire | **Compte changé** | proposition et valeur retenue, libellé, tiers, montant, sens, plan | `ia.proposition.decidee@1` (`MODIFIEE` exige `valeurRetenue`) |
| Lettrage | **Lettrage refusé ou modifié** | lignes proposées et retenues, motif codé | `ia.proposition.decidee@1` |
| **Classeur DSF, feuilles de révision** | **Case corrigée** | feuille, case, valeur proposée, valeur retenue, source citée | à créer, côté `fiscal` (classeur) et `balance` (révision) |
| **Réintégrations proposées** | **Réintégration refusée ou ajoutée** | code de la DSF, compte, montant, article, décision | `ia.proposition.decidee@1` (capacité à créer) |
| **Recherche aux archives** | **Le bon résultat** | requête (sur l'instance seulement), filtres interprétés, pièce ouverte, filtre corrigé à la main | `document-service`, **jamais exporté en clair** (la requête peut contenir un nom) |
| Rédaction (courriers, faits marquants, rapport de gestion, notes, recommandations, crédit) | **Texte réécrit** | texte proposé, texte signé, citations gardées et retirées, versions | à relier à la proposition |
| **Assistant fiscal** | **Réponse corrigée ou refusée par l'expert** | question, articles trouvés, réponse proposée, réponse visée, citations gardées et retirées, version du corpus | registre de l'IA + module fiscal ; c'est le **jeu d'évaluation** du RAG |
| Veille, prévisions | **Qui avait raison** | prédiction, réalité définitive, horizon | AD-43 |

> **Le trou le plus important** reste celui de la première version.
> - La comptabilité trace `ACCEPTEE` ou `MODIFIEE`, mais elle **ne garde pas** le couple champ par champ (valeur lue, valeur retenue, zone).
> - L'enregistrement est à faire **avec l'étape 3 du socle**, pas après. C'est une story de D, plus une demande à C pour la remise des corrections.
> - Côté B, il faut ensuite le module qui dépose ces lots dans la file d'export.

**Règles d'enregistrement :**
- motif codé dans une liste fermée (l'IA ne lit pas le commentaire libre) ;
- versions figées sur chaque proposition (modèle, règle, gabarit, corpus) ;
- l'image et le texte complet d'une pièce restent sur l'instance.

### 3.2 Ce que fait `prospera-apprentissage-service` (groupe B, 0.2.0)

**Ce que c'est : la réception centrale, chez Money Vibes**, d'exports consentis. Il **n'entraîne rien** et **ne collecte pas les corrections** lui-même.

**Ce qu'il fait :**
- **STORY-1201 (niveau 1, finalité `correction-des-erreurs`)** :
  - un manifeste et l'approbation du DG, signés ES256 ;
  - des morceaux JSONL de 256 Kio au plus ;
  - mTLS et jeton d'export portant l'approbation du responsable des données ;
  - SQLite, en ajout seul.
- **STORY-1202** :
  - la copie du registre des consentements (périmée après 14 jours) ;
  - la quarantaine d'un export dont le consentement est retiré ;
  - le niveau 3 (`apprentissage-commun`). Le niveau 2 est fermé.

**Ce que fait l'instance avant l'envoi :**
- l'agent pseudonymise (HMAC-SHA256 salé, un sel par export) ;
- il retire les groupes de moins de 5 lignes ;
- la table de correspondance reste sur l'instance.

**Ce qu'il ne reçoit pas :** ni image, ni texte complet de pièce. Un modèle de lecture s'affine donc sur l'instance, ou sur un jeu constitué avec l'accord écrit de cabinets pilotes. Le centre n'apprend que sur des valeurs : libellé → compte, champ lu → champ retenu.

**Ce qui reste à faire :** la boucle locale (1274) et l'export consenti (1275), au lot 10, B.

## 4. L'assistant fiscal : un RAG professionnel

### 4.1 Le partage des rôles

- **Le moteur fiscal calcule** : TVA, IS et IR, minimum forfaitaire, TPU, déficits, liasse, DSF. Ses chiffres font foi, et l'assistant n'en produit aucun (AD-26).
- **L'assistant explique, repère et prépare** :
  - il **explique** un calcul du moteur, étape par étape, avec l'article de chaque étape ;
  - il **repère un oubli** : réintégration probable, obligation manquante, TVA récupérée sur une charge qui ne l'ouvre pas ;
  - il **prépare** un contrôle (délais, dossier de justification, brouillon de réponse) et une optimisation légale (leviers et base légale, chiffrés par le moteur) ;
  - il **répond à une question** de droit fiscal togolais, avec ses sources.

### 4.2 Le dispositif

1. **Un corpus validé et daté**, qui est la condition de tout le reste :
   - le **CGI et le LPF** consolidés par édition : aujourd'hui l'édition OTR 2025, 1 185 articles, statut « amorce à valider expert » ;
   - les **lois de finances successives** (LF 2026 d'abord), chacune comme une **version** qui modifie des articles ;
   - une **date d'entrée en vigueur** par article et par version (« en vigueur du … au … ») ;
   - les **notes et circulaires de l'OTR**, rangées comme une source de rang inférieur à la loi ;
   - plus tard, dans des corpus distincts, chacun avec son rang : les directives UEMOA (TVA) et les actes uniformes OHADA utiles (comptabilité, sociétés).
   - **Chaque version est validée par un fiscaliste** avant d'être servie (pilier 2 du plan). Le corpus est figé (`corpus-legal-tg@AAAA.N`, empreinte : STORY-1249).
2. **Un découpage par article et par alinéa.** Chaque morceau porte livre, article, alinéa, version, dates d'effet et rang de la source. Le livre est obligatoire : les numérotations du CGI et du LPF sont indépendantes.
3. **Une recherche hybride** :
   - mots-clés (BM25), pour les termes exacts : « minimum forfaitaire », « TVM » ;
   - plongements multilingues, pour le sens ;
   - un reclassement ;
   - **le filtre de version** : seuls les articles en vigueur pour l'exercice du dossier.
4. **Une génération contrainte**, en réponse structurée :
   - la règle ;
   - les conditions ;
   - les exceptions ;
   - les articles cités ;
   - l'exercice visé ;
   - ce qui reste à vérifier.
   Le modèle ne reçoit que les passages trouvés, avec la consigne de ne rien affirmer hors d'eux.
5. **La citation vérifiée mot pour mot.** Chaque extrait cité doit se retrouver à l'octet dans l'article de la version applicable (`verifierExtrait` de 1249). Sinon, la phrase est **retirée**. Une réponse dont l'essentiel perd sa source est **refusée**.
6. **Des chiffres seulement venus du paquet validé ou du moteur.** Un paquet `A_VALIDER` ou `ABSENT` donne une réponse sans chiffre.
7. **Le visa de l'expert-comptable.** La réponse reste un brouillon jusqu'à sa signature (nom, date, version du corpus), journalisée dans le registre chaîné. Seule la réponse visée sort du cabinet.
8. **La veille.** Quand une loi de finances modifie un article, chaque réponse visée qui le cite passe en « à revoir ».
9. **L'évaluation.** Avant toute ouverture, et à chaque version du corpus :
   - un jeu de 200 à 300 questions et réponses écrit par un fiscaliste ;
   - mesures : exactitude des citations, taux de refus justes, absence de chiffres hors source ;
   - les réponses corrigées par les experts l'enrichissent ensuite (§3).

### 4.3 L'ordre de construction

1. Valider l'édition 2025 et ajouter les dates d'effet (fiscaliste + D) ; intégrer la LF 2026 comme version suivante.
2. La résolution des citations et le contrôle mot pour mot : **STORY-1249**, en code.
3. L'index hybride, sur l'instance et chez Money Vibes, et le filtre de version.
4. L'**explication d'un calcul** et les **réintégrations probables** : sur la trace du moteur, peu de génération libre, donc le risque le plus bas. Premier usage à ouvrir.
5. Le contrôle fiscal (1276) et l'optimisation (1277), déjà en code, sur ce socle.
6. Le jeu d'évaluation et l'écran de question avec visa (§6).
7. Les circulaires de l'OTR, puis les corpus UEMOA et OHADA.

### 4.4 Quand l'assistant refuse

- Aucun article en vigueur ne répond, ou les passages se contredisent.
- L'exercice n'est couvert par aucune version validée du corpus.
- On lui demande de **calculer** un impôt : il renvoie au moteur.
- Dissimulation, fraude, ou montage dont le but est d'éluder l'impôt (abus de droit).
- Contentieux en cours ou affaire pénale : il renvoie à l'associé.
- Droit hors corpus (convention fiscale, code du travail et de la CNSS, doctrine absente) : il le dit, sans improviser.
- Données de santé ou personne nommée (AD-27).
- Le demandeur n'a pas le droit fiscal du dossier.

## 5. La recherche dans les archives : utile, si elle est bien faite

**Ce qui existe :**
- FE-143 : recherche par début de mot sur le tiers et la référence, par mot entier dans le texte lu ; filtres nature, exercice, mois, montant ; option « chercher aussi chez mes autres clients », sous droits.
- `document-service` (STORY-1122) : un **index aveugle**. Chaque mot y devient un jeton HMAC sous une clé propre au cabinet ; le texte lu n'est déchiffré qu'à l'indexation ; le texte des natures **sensibles** (bulletins de paie) n'est jamais indexé ; l'entrée d'une pièce détruite est vidée.

**Ce que l'IA ajoute :**
1. **La requête en langage naturel, traduite en filtres visibles.** « La facture CEET de mars 2025 » devient tiers = CEET, nature = facture d'achat, mois = 2025-03. Les filtres s'affichent en étiquettes modifiables, et l'utilisateur voit ce qui a été compris.
   - Une **règle** suffit pour l'essentiel : dictionnaire des tiers du cabinet, noms de mois, natures, montants.
   - Un petit **LLM local** ne sert que pour les phrases ambiguës.
2. **Les champs extraits comme filtres** : HT, TVA, TTC, numéro, NIF, échéance (étape 3 du socle). Exemples : « les factures SODIGAZ de plus de 50 000 F », « la facture n° SG-4100 ».
3. **La recherche par le sens**, pour « la facture du groupe électrogène » quand la pièce dit « fourniture d'un générateur ».
   - Des plongements calculés **sur l'instance**, gardés **chiffrés sous la clé du cabinet**, à côté de l'index aveugle.
   - **Jamais envoyés à la centrale**, ni à un fournisseur : un vecteur laisse deviner le texte.
4. **Les questions chiffrées** (« combien a-t-on payé à CEET en 2025 ? ») sont **calculées sur les écritures** par la comptabilité, et chaque pièce est citée. **Jamais une somme écrite par un modèle.**
5. **Les usages qui en dépendent** : feuilles de justification de la révision, pièces exigées par la banque, préparation d'un contrôle.

**Ce que la recherche ne doit jamais faire :**
- sortir de l'organisation, ou d'un dossier sans droit. **Le filtre de droits s'applique avant le classement**, pas après : sinon le nombre de résultats trahit l'existence d'une pièce ;
- indexer ou résumer le texte d'une pièce sensible ;
- montrer un extrait sans lien vers la pièce et son empreinte ;
- inventer une pièce ou un résumé ;
- envoyer le texte lu ou la requête à un modèle hors de l'instance ;
- retrouver une pièce détruite à l'échéance de conservation.

## 6. Les écrans qui manquent pour que l'IA soit utile

Je les cite sans les dessiner. Toute maquette ira dans le prototype cumulatif.

**Déjà listés par la première version et par la note du socle :**
1. la **boîte de dépôt du cabinet**, multi-dossiers, en lots « dossier × mois » ;
2. le **rapport de lot** ;
3. la **saisie à la main d'une pièce illisible**, à côté de l'image ;
4. la **zone lue surlignée** et la confiance par champ ;
5. l'**import d'un relevé bancaire en PDF** ;
6. la **lecture des captures et SMS** de mobile money ;
7. un **tableau de la qualité de l'IA** pour l'associé ;
8. le **consentement à l'export d'apprentissage** et la revue de l'échantillon (peut-être dans la console d'instance).

**Ajoutés par la relecture :**

9. **Les feuilles « non prises en charge » du classeur DSF** : par feuille, la valeur proposée, sa source (règle, écriture, statuts lus) et la correction en un geste. Une extension de FE-096.
10. **La trace d'une case du classeur** : la route `…/trace` existe, l'écran non.
11. **L'assistant fiscal** : la question, la réponse structurée, les articles en texte exact avec leur version et leur date d'effet, les refus en clair, le visa, et le marquage « à revoir » après une loi de finances.
12. **L'explication d'un calcul**, à côté de chaque montant du moteur (impôt, TVA, minimum forfaitaire).
13. **Les réintégrations probables**, dans le résultat fiscal (FE-050) : proposées, avec article et montant, acceptées une par une.
14. **La recherche en langage naturel** dans les archives (FE-143), avec ses filtres interprétés en étiquettes modifiables.
15. **Le rapport de gestion annuel et le procès-verbal d'approbation des comptes**, depuis la liasse figée.
16. **Le budget annuel d'une PME, prévu contre réalisé**, pour le dirigeant. Il existe pour les associations (FE-189), pas pour une entreprise.
17. **La gestion du corpus légal** (console) : versions, dates d'effet, validation par le fiscaliste, circulaires.

## 7. Les contraintes du poste pour les essais

**Le poste :**
- i7-1165G7 : 4 cœurs, 8 fils, sans carte graphique utilisable ;
- VM Docker de 7,6 Go ;
- `qwen3:8b` sous Ollama, de 30 à 60 s par appel ;
- Docker en pause aujourd'hui.

**Faisable en local :**
- **PaddleOCR** (1 à 3 s par page) et Tesseract en repli ;
- l'extraction par règles ;
- le **remplissage des classeurs** : des règles, sans modèle ;
- la **recherche** hybride sur le corpus (1 185 articles indexés en quelques minutes) et sur les archives ;
- les statistiques des prévisions ;
- les classeurs (régression logistique, LightGBM) ;
- la **rédaction et le RAG en tâche de fond** : brouillons préparés la nuit, faits marquants du mois en lot.

**Demande une carte graphique ou un modèle hébergé :**
- les modèles de vision (Qwen-VL, olmOCR : plusieurs minutes par page sur ce processeur) ;
- l'affinage d'un modèle ;
- l'**assistant fiscal interactif** (une réponse en moins de 10 s) ;
- l'évaluation de lots de centaines de pièces.

**L'hébergement (AD-24 et AD-25) :**
- en ligne, le modèle par défaut est un modèle ouvert hébergé chez Money Vibes, avec son **pays ou sa région d'hébergement** dans la configuration et dans le journal ;
- un fournisseur externe n'est utilisé qu'avec l'accord du client, sans entraînement, avec une rétention bornée, et après masquage ;
- chez le cabinet, **P0 par défaut** sans carte graphique : règles, OCR, recherche, statistiques, gabarits, avec la mention « Rédigé sans modèle de langage » ;
- la loi togolaise sur les données personnelles (loi n° 2019-014, à confirmer par la revue juridique) s'applique aux pièces d'identité, à la paie, aux relevés et aux archives.

**Ordre de marche conseillé (revu) :**
1. PaddleOCR (STORY-1287) et l'enregistrement champ par champ des corrections ;
2. la boîte de dépôt et le rapport de lot ;
3. le **remplissage des classeurs** par règles (DSF, feuilles de révision) ;
4. le **corpus fiscal validé et daté**, puis l'explication des calculs et les réintégrations probables ;
5. la recherche aux archives (requête → filtres, champs extraits) ;
6. le relevé bancaire en PDF ;
7. la rédaction sourcée du rapport au dirigeant ;
8. le classeur d'imputation entraîné sur les corrections ;
9. l'assistant fiscal ouvert aux questions ;
10. en dernier, les modèles de vision, sur un modèle hébergé.

---

## 8. L'Atelier, geste par geste (deuxième relecture)

**Ce que l'Atelier est.** C'est le module amont (D13). Il **reconstruit une balance** à partir de trois sources : un export de logiciel (Sage, SAARI), une saisie ou ingestion directe (IMF, distributeur), ou les cahiers et pièces photographiés. Depuis le lot 8, il tient aussi la saisie au journal.

**Les deux services**, et qui les tient :
- `balance-service` (à C depuis le 15/12) : sources, profils, cahiers, rattachement, rapprochement, fiscal, balances ;
- `prospera-comptabilite-service` : factures, écritures, brouillard, clôture.

**Vues relues** (page `atelier`, 20 onglets, plus ce qui y mène) :
- l'entrée « d'où vient votre balance ? » (accès, refus e-mail, KYC, droit) ;
- les **sources** (choix de la source, paramétrage du référentiel et du paquet, attente des axes FE-146) ;
- les **profils d'import** (FE-048), les **balances stockées** et leur validation (FE-027, FE-058), la **reprise d'à-nouveaux** ;
- les **cahiers** de recettes et de dépenses (FE-043, FE-044 : dépôt des images, relecture, application) ;
- le **rattachement** au plan (FE-046) ;
- le **rapprochement** (FE-049, FE-069 ; état et export FE-077) ;
- **Impôts et taxes** (FE-051, FE-050) ;
- les factures (FE-149/150), les écritures proposées (FE-159), le brouillard (FE-171, FE-191), les récurrentes (FE-172), la clôture du mois (FE-160), la fin d'exercice (FE-161), la caisse et le mobile money (FE-162), les anomalies et l'export (FE-163), l'import d'écritures (FE-169), le reporting (FE-165), les immobilisations (FE-097/098), l'inventaire (FE-084) ;
- côté dossier : le **plan comptable propre** (FE-148) et le **profil de la société lu par OCR** (FE-040/041) ;
- côté Bilan : la **table de passage** (FE-030, route de suggestion FE-056).

**Stories relues** : 082 → 085, 086, 089/090, 100 → 102, 391/392, 403, 418 → 425, 1020, 1097 → 1099, 1287, 1288.

| # | Geste (vue) | L'utilisateur aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain | Risque | Ce qui existe | Prio. | Correction à enregistrer |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Choisir la source (Sources) | Choisit Sage, directe ou cahiers | — | Règle | — | — | Livré | — | — |
| A2 | Créer un profil d'import (FE-048) | Désigne les colonnes compte, libellé, solde, mouvements | Reconnaître les colonnes par l'en-tête **et par le contenu** (format d'un numéro de compte, montants, colonnes par paire) | **Règle** (déjà « Suggéré » sur l'en-tête) | Faible | Une colonne décalée reste plausible : l'aperçu brut est gardé | Suggestion sur l'en-tête | P3 | Colonne réaffectée (le profil la garde déjà) |
| A3 | Importer un export Sage ou SAARI → balance | Dépose, analyse, enregistre | — | Règle + contrôle d'équilibre | — | — | Livré | — | — |
| A4 | Saisie directe ; **statut de preuve** (fichier, OCR, saisie, estimé) (Balances) | Saisit ; une balance « majoritairement estimée » est signalée | Pour chaque ligne estimée, **retrouver aux archives la pièce qui la justifierait**, ou la demander au client | **Recherche** aux archives (§5) + règle | Moyen : une balance justifiée se défend mieux | Faible | Statut de preuve servi | P2 | Pièce rattachée ou refusée |
| A5 | Reprise d'à-nouveaux | Prévisualise, reporte | — | Règle | — | — | Livré | — | — |
| A6 | **Plan du client** à 8 caractères, plan du cabinet (FE-148), compte inconnu (STORY-1250) | Choisit le compte du plan | Proposer le compte d'après le libellé et la classe | **Recherche** + règle | Moyen à la reprise d'un client | Faible | Voie B (8 caractères) livrée ; 1250 (B) | **P1** | Compte retenu (`ia.proposition.decidee@1`) |
| A7 | **Table de passage** : un compte non reconnu → un poste de la liasse | « Affecter à un poste », compte par compte ; le compte d'attente se solde | Proposer le poste d'après le libellé, et **la surcharge déjà posée par le cabinet** dans un autre dossier | Règle (route de suggestion FE-056) + **mémoire** des surcharges | Moyen | Fiscal : un poste faux déplace la liasse. Le compte d'attente n'est jamais proposé | Suggestion servie | **P1** | Surcharge locale posée = étiquette |
| A8 | **Cahiers : déposer les images du mois** (photos de cahier, captures mobile money, factures normalisées) | Déclare le type de pièce : « jamais deviné du format » | **Lire** (PaddleOCR) ; plus tard, **proposer le type** au dépôt, confirmé d'un geste, pour ne plus avoir deux dépôts séparés | **OCR** (STORY-1287) ; type : **Classeur** sur l'image et le texte | **Fort** pour la PME informelle | Une facture lue comme un reçu perd son HT, sa TVA et son NIF : le type reste confirmé par l'humain | Dépôt OCR (084), 1287 ready-for-dev | **P1** OCR ; P2 type | Type de pièce corrigé |
| A9 | **Relire le lot** : `DATE_MANQUANTE`, `SENS_CONTRAIRE`, `DOUBLON_PROBABLE` | Saisit la date illisible ; décide | Proposer la date à partir des lignes voisines de la même page (une page de cahier suit l'ordre des jours) | **Règle** (encadrement par les voisines), jamais appliquée sans geste | Faible à moyen | Un mois faux dans un document opposable : jamais par défaut | Signaux servis ; rien n'est pré-coché sous le seuil | P2 | Date saisie (STORY-1288) |
| A10 | **Appliquer** (`POST …/pieces/ocr/{lotId}/appliquer`) | Applique les pièces retenues | — | Règle | — | — | `auditOcr` sur chaque ligne (lot, pièce, confiance, brut) | — | **Le couple lu / retenu** : `balance-service` doit le remettre à `document-service` (trou relevé par STORY-1288) |
| A11 | **Rattacher les recettes** (classe 7) : règle exacte sur le libellé ou le tiers → mots-clés → **701 par défaut** | Pose des règles. « SODIGAZ » ne prend pas « SODIGAZ SA » ni « Sodigaz Lomé » : une règle par écriture exacte | (a) **Regrouper les variantes d'un tiers** et proposer la règle qui les couvre ; (b) remplacer le **701 par défaut** (« pas un choix ») par une proposition apprise des corrections | (a) **Recherche floue** sur les tiers ; (b) **Classeur** sur libellé, tiers et activité | **Fort** : un CA mal ventilé passe inaperçu, la balance restant équilibrée | Fiscal moyen. Une règle reste décidée par un humain | Règles, mots-clés, origine `REGLE` / `MOT_CLE` / `ACTIVITE` / `DEFAUT` (418) | **P1** (a) ; P2 (b) | Compte changé après `DEFAUT` ou `MOT_CLE`. **À garder : l'origine n'est pas conservée à l'écriture** (limite écrite dans la maquette) |
| A12 | **Cahier de dépenses** : la catégorie porte le compte ; aucune n'est pré-sélectionnée | Choisit la catégorie de chaque dépense | Proposer la catégorie (mémoire, puis classeur), **jamais pré-cochée** | **Mémoire** (STORY-1099) + **Classeur** | Moyen | Fiscal : la déductibilité est portée par la catégorie | Mémoire des choix des cahiers | P2 | Catégorie retenue |
| A13 | Page mixte (recettes et dépenses sur la même image) | — : la destination par ligne est servie (403) | — | Règle (sens lu) | — | — | Livré | — | — |
| A14 | **Profil de la société lu par OCR** (statuts, carte CFE → `profil-societe/ocr/{extractionId}/appliquer`) | Relit, corrige, applique | Meilleure lecture (PaddleOCR) ; dirigeants et capital repris dans la DSF (§1.3) | **OCR** | Moyen | Données personnelles (dirigeants) : sur l'instance | 081 livrée | P1 | Champ rectifié (STORY-1288, source `profil`) |
| A15 | **Relevé bancaire** : profil de relevé, vocabulaire de l'opérateur (« Cash-in », « Frais ») | Classe chaque mot en entrée ou en sortie : « aucune machine ne sait » | Proposer le sens d'un mot inconnu à partir des montants et du solde après opération (le solde qui s'enchaîne dit le sens) | **Règle** (chaîne des soldes) | Faible | Une sortie rangée en entrée fausse la trésorerie : toujours confirmé | Refus `SENS_INDETERMINE` | P3 | Sens classé |
| A16 | Relevé en **PDF** | Refusé | Lire le tableau, contrôler la chaîne des soldes | Texte du PDF, puis **OCR de tableau** | **Fort** | Moyen | Rien ; étape 1 du socle | P2 | Lignes corrigées |
| A17 | **Pointage** : l'exact est appliqué seul, le reste est « à trancher » (date décalée, remise groupée, règlement fractionné) | Confirme ou rejette | — de plus : des règles le font déjà, avec leur motif | Règle | — | — | Livré | — | Proposition refusée (déjà tracée) |
| A18 | **Qualifier les écarts** : encaissements et décaissements non déclarés, recettes sans encaissement | Justifie ou marque « à corriger », motif obligatoire | Proposer la **nature** de l'écart d'après le libellé bancaire : « VERSEMENT ESPECES GUICHET » = virement interne de la caisse, **pas une recette non déclarée** ; « PRLV ECHEANCE PRET » = remboursement d'emprunt (capital et intérêts) ; « FRAIS TENUE DE COMPTE » = frais bancaires | **Règle** (lexique bancaire des banques togolaises) + **Classeur** ensuite | **Fort** : c'est là que se jouent la TVA et l'IS | **Fiscal élevé** : jamais tranché d'office ; la décision reste signée | Qualification à la main | **P2** | Qualification retenue et motif |
| A19 | État de rapprochement, export PDF ou XLSX (FE-077) | Exporte, signe banque par banque | — | Règle | — | — | Livré (1020) | — | — |
| A20 | **Impôts et taxes** de l'Atelier (FE-051, FE-050) | Relit ; saisit les réintégrations | Le moteur calcule. L'assistant **explique** et propose les **réintégrations probables** (§1.6, §4) | Règle + **RAG** | Fort | Fiscal | Moteur livré | P2 | Réintégration acceptée ou refusée |
| A21 | **Valider ou rejeter la balance** (FE-058), motif obligatoire | Valide, engage sa responsabilité | Avant le geste, une **liste des risques** : lignes estimées, écarts non qualifiés, lignes au 701 par défaut, compte d'attente non soldé | **Règle** | Moyen : évite une balance fausse et figée | Faible | Statut de preuve, équilibre | **P1** | — |
| A22 | **Passer au fiscal et au Bilan** (STORY-100 → 102 : contrat canonique, ingestion directe `balance.submitted`) | — : la balance validée est disponible | — | Règle (contrôle d'équilibre FR-A25) | — | — | Livré | — | — |
| A23 | Factures, flux, brouillard, récurrentes, clôture, fin d'exercice, caisse, anomalies, import, reporting, immobilisations, inventaire | Voir §1.1, §1.2, §1.5 | Voir §1.1, §1.2, §1.5 | — | — | — | — | — | Voir §3.1 |

**Ce que la relecture de l'Atelier change :**
- **Quatre usages nouveaux** :
  - regrouper les variantes d'un tiers dans le rattachement (P1) ;
  - qualifier les écarts de rapprochement (P2) ;
  - lister les risques avant de valider une balance (P1, par règles) ;
  - retrouver les pièces des lignes estimées (P2).
- **Deux enregistrements à ne pas oublier** :
  - le couple lu / retenu à l'application d'un lot de cahier, qui manque aussi côté `balance-service` (STORY-1288) ;
  - l'**origine** du compte (`DEFAUT`, `MOT_CLE`…), aujourd'hui perdue à l'écriture : sans elle, impossible d'apprendre quelles propositions étaient fausses.

## 9. Le dossier de financement, geste par geste (deuxième relecture)

**Ce que c'est.**
- L'onglet `financement` de la fiche dossier : la liste des demandes de prêt.
- L'écran d'une demande, en sept étapes : **projet, banques, pièces, chiffres, garanties, dossier pour la banque, suivi**.
- Il s'appuie sur le **prévisionnel** et la **projection** du Bilan (FE-035, FE-036).
- Le service est `bilan-service` (C, module financement). Les fichiers sont rangés par `document-service` (STORY-1213, **hors de la GED**).

**Vues relues** :
- la liste des demandes (états brouillon, prêt, remis, accordé, refusé, abandonné) ;
- la création et l'abandon (motif) ;
- les étapes 1 à 7 et leurs variantes : jeune société ou société établie ; pro forma expiré ou deux pro forma ; dette existante ; projection retenue ; montant soutenable et différé ; garanties ; dossier figé ; suivi par banque (remis, compléments, comité, accord, contre-proposition, refus, offres comparées, conditions préalables, décaissement).

**Stories relues** : 1083, 1084, 1085, 1086, 1104 → 1111, 1213, 1241, 1265, AP-50 ; `prospera-microfinance-service` (README, modules).

**Les SFD.** La maquette ne fait demander un prêt qu'à des **banques** : BOA, Orabank, Ecobank, ou une « banque générique de l'UEMOA ». Une SFD n'apparaît que comme **client** du cabinet, avec le référentiel `sfd-bceao`.

`prospera-microfinance-service` tient le **portefeuille d'une SFD** : membres, dépôts, crédits par événements, échéancier, classement et provisionnement BCEAO, états DIMF, ratios prudentiels. Ce n'est **pas** un canal de demande de prêt pour une PME.

| # | Geste (étape) | L'utilisateur aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain | Risque | Ce qui existe | Prio. | Correction à enregistrer |
|---|---|---|---|---|---|---|---|---|---|
| F1 | Créer la demande : objet, type (investissement, trésorerie, crédit-bail), durée, différé (1) | Saisit | — | Règle | — | — | 1083 | — | — |
| F2 | **Déposer le pro forma** (1, STORY-1104) | Dépose le fichier **et saisit** fournisseur, numéro, date, validité, TTC (« le TTC est le montant lu sur la pièce ») | **Lire le pro forma** comme une facture : fournisseur, numéro, date, TTC ; HT et TVA se déduisent ; validité calculée ; expiré = bloquant | **OCR + règles** : même chaîne que les factures (socle, STORY-1287) | Moyen (2 à 5 pro forma par demande), mais presque gratuit une fois le socle fait | Montant financé faux → relecture obligatoire, rien n'est figé sans le geste | Rangement 1213 ; lecture : rien | **P1** (réutilise le socle) | Champ rectifié → STORY-1288, avec une **source `financement`** à ajouter |
| F3 | Frais annexes, apport, montant demandé (1) | Coche, saisit l'apport | — ; le repère d'apport (20 à 30 %, 30 à 40 % pour une jeune société) est une règle | Règle | — | — | 1104 | — | — |
| F4 | Profil de l'entreprise, établie ou jeune (3) | Lit le profil déduit, le modifie | — | Règle (date de création, exercices validés) | — | — | Dessiné | — | — |
| F5 | Choisir 1 à 3 banques et la relation du client avec chacune (2) | Coche « déjà client, compte mouvementé » ou « nouveau » | **Déduire la relation** des comptes bancaires du dossier (compte 521 par banque, ancienneté, mouvements au rapprochement) | **Règle** sur les données de l'Atelier | Faible à moyen | Faible | « Préremplie quand elle est connue » (à venir) | P2 | Relation corrigée |
| F6 | **Les pièces exigées** par banque (3, STORY-1085 : 32 exigences ; AP-50, 1265) | « Ce qui est déjà dans Prospera est coché » ; dépose le reste | **Retrouver la pièce aux archives** (statuts, RCCM, carte NIF, attestations OTR et CNSS, relevés), **lire sa date de validité**, dire « expirée » | **Recherche** (§5) + **Classeur** de type + **OCR** de la date | **Fort** : la chasse aux pièces est le temps mort du dossier | Une attestation périmée remise à la banque : la date lue est relue | Statuts fournie, manquante, expirée, sans objet | **P2** | Pièce rattachée ou refusée ; date corrigée |
| F7 | Demander au client les pièces manquantes (message WhatsApp ou e-mail prêt) | Envoie | — | Gabarit | — | Jamais envoyé seul | Dessiné | — | — |
| F8 | **Dettes existantes** (4, STORY-1084) | « Un clic : nous préparons la ligne, vous vérifiez » | (a) Lire le **tableau d'amortissement** ou le contrat du prêt en cours ; (b) **repérer une dette non déclarée** aux prélèvements « ÉCHÉANCE PRÊT » du rapprochement et aux comptes 16 | (a) **OCR** ; (b) **Règle** | Moyen | **Élevé** : une dette oubliée rend le dossier faux devant la banque | Emprunts du dossier, échéancier calculé | P2 | Dette ajoutée ou retirée |
| F9 | **Créer la projection depuis l'historique** (4, STORY-1111) : hypothèses reprises des exercices validés, projet injecté | Complète les trois informations propres au projet (« brouillon proposé ») | Brouillons des informations propres au projet appuyés sur des **repères** : projets comparables du cabinet, secteur NAEMA, en agrégats consentis | **Stat.** (agrégats, k ≥ 5) ; jamais un LLM | Moyen | **Élevé** : une hypothèse gonflée trompe la banque. Toujours « brouillon, avec sa source » | Hypothèses de l'historique (1111 livrée) | P3 | Valeur retenue contre brouillon |
| F10 | **« Les hypothèses tiennent-elles ? »** (vert, ambre, rouge) (4) | Lit « À justifier : appuyez-le sur des contrats » | Rédiger la **justification** à partir des pièces déposées (contrats, bons de commande, tournées) et la placer dans la note de présentation | **LLM** sourcé (chaque phrase cite sa pièce) | Moyen | Moyen | Repères par règle (1111) | P2 | Texte réécrit |
| F11 | Ratios de la banque (couverture du service de la dette, capacité d'endettement, autonomie), montant soutenable, différé, scénario prudent (4) | Lit, ajuste | — : du calcul ; l'assistant peut **expliquer** un ratio | Règle (moteur 1111) | — | — | Livré | — | — |
| F12 | **Garanties** (5, STORY-1106) : type, bien, valeur, décote, couverture ; « la suggestion du gage n'est jamais ajoutée d'office » | Saisit | Pré-remplir la description du bien depuis la pièce (carte grise, titre foncier, police d'assurance) ; **jamais la valeur** | **OCR** | Faible | La valeur et la décote restent humaines | Dessiné, 1106 | P3 | Champ corrigé |
| F13 | **Synthèse d'une page** en tête du dossier pour la banque (6, STORY-1086) : points forts et de vigilance « tirés de règles, sans texte libre généré ni IA » | Relit, fige | — : la décision D-1086 est bonne ; une reformulation peut venir plus tard | Règle | — | — | 1086 | P3 | — |
| F14 | **Documents générés** (6, STORY-1109) : note de présentation (société établie), plan d'affaires (jeune société, questionnaire court), lettre de demande, décision des associés, engagement de domiciliation, CV du promoteur ; blocs « à compléter » | Rédige les blocs dans Word ; « modèles remplis, sans IA » (option IA à décider par l'utilisateur) | Rédiger les **blocs à compléter** (parcours du promoteur, marché, clients, stratégie) à partir du **questionnaire** et d'un entretien. Les chiffres et tableaux restent ceux de Prospera | **LLM** sourcé (FE-190, AD-26) | **Fort** : c'est l'heure de rédaction la plus longue du dossier | Engagement du cabinet (visa 1241) : une phrase sans source est marquée | Gabarits livrés (1109) | **P2** (premier usage du langage dans le financement) | **Le texte déposé qui remplace le généré** : les deux restent dans l'historique, c'est un couple d'entraînement tout fait |
| F15 | Visa du cabinet, figement, un dossier par banque (6, STORY-1241) | Signe | — | Humain | — | — | 1241 | — | — |
| F16 | **Suivi par banque** (7, STORY-1107) : compléments demandés, comité, accord, contre-proposition, refus ; **offre détaillée** (taux, durée, différé, frais, assurance, garanties exigées, conditions préalables) | Saisit chaque réponse et chaque offre | **Lire la lettre d'offre ou le courrier de la banque** et pré-remplir l'offre et la liste des conditions préalables, chaque champ citant sa ligne | **OCR** + **LLM** (champs ambigus, étape 4 du socle) | Moyen | Un taux mal lu fausse la comparaison : relecture champ à champ | Saisie à la main | **P2** | Champ rectifié |
| F17 | **Comparer les offres** (7) | Lit le comparatif | — : un calcul (coût total, mensualité) ; l'assistant peut l'expliquer | Règle | — | — | 1107 | — | — |
| F18 | **Lever les conditions préalables, décaisser** (7, STORY-1108) | Joint une pièce ou un motif par condition | Proposer la pièce qui lève la condition (attestation d'assurance, gage enregistré, apport versé vu au relevé) | **Recherche** + règle (l'apport se voit au rapprochement) | Faible à moyen | Faible | 1108 | P3 | Pièce acceptée ou refusée |
| F19 | Rangement des fichiers (STORY-1213) | — | — | — | — | Les fichiers du financement sont **hors de la GED** : la recherche aux archives (§5) ne les voit pas. À décider : les indexer, ou non | 1213 livrée | — | — |
| F20 | **Demander un prêt à une SFD** | — (pas d'écran) | Exigences d'une SFD : montants plus petits, caution solidaire, groupe, épargne préalable | Règle (référentiel des exigences) | Moyen pour la petite clientèle | — | **Manque** (§11) | P3 | — |
| F21 | Côté **SFD cliente** : classement des crédits, provisionnement, DIMF, ratios (`prospera-microfinance-service`) | Calculé par le service | **Aucun scoring de crédit par l'IA** : décision sur des personnes, données personnelles, risque de discrimination ; hors cadre sans revue juridique (STORY-1247, point 2) | Règle (réglementation BCEAO) | — | **Élevé** | Service livré | — (refus) | — |

**Ce que la relecture du financement change :**
- **Trois usages nouveaux à fort gain** :
  - lire les pro forma (P1, presque gratuit avec le socle) ;
  - retrouver et dater les pièces exigées (P2) ;
  - rédiger les blocs à compléter des documents (P2).
- **Deux usages moyens** : lire les offres et courriers des banques (P2) ; repérer une dette non déclarée (P2).
- **Ce qui reste de la règle ou du calcul** : la synthèse (D-1086), les ratios, le montant soutenable, le scénario prudent.
- **Un refus net** : le scoring de crédit.

## 10. Le module Bilan, geste par geste (deuxième relecture)

**Ce que c'est.**
- Le module aval : `bilan-service`, à C.
- Il construit la liasse sur une **balance validée** de l'Atelier, et ses chiffres **viennent du moteur, jamais d'un modèle**.
- Dix onglets : **Balance source, Table de passage, États, Validation, Export, Dépôt, Classeur, Analyse, Prévisionnel, Projection**.

**Vues relues** :
- l'accès (e-mail, KYC, droit) ;
- la balance source (FE-029) ;
- la table de passage (FE-030, FE-056) ;
- les **états** : bilan (FE-031), compte de résultat et SIG (FE-079), **TFT** et ses compléments (FE-032, FE-080), **notes annexes** (FE-033, FE-080, FE-092 : 43 notes, 16 alimentées par la balance, 27 « à compléter »), **contrôles de cohérence** (FE-033, FE-078 : les 8 contrôles intermontants de l'administration, dont 1 calculé et 1 en partie) ;
- la **validation, les versions et la piste** (FE-034) ;
- l'**export** (FE-038) ;
- le **dépôt et l'accusé** (FE-081), le **rejet** (FE-095) ;
- le **classeur** (FE-096) ;
- l'**analyse** (FE-141), le **prévisionnel** (FE-035), la **projection** (FE-036) ;
- les référentiels : **SMT** (FE-091), **SYCEBNL** (FE-180, FE-188, FE-189 : budget, bailleurs, contributions en nature, registre des donateurs), **SFD** (l'analyse rend « non applicable » ; les états DIMF et les ratios prudentiels sont servis par `prospera-microfinance-service`, **sans écran dans le Bilan**).

**Stories relues** : 400, 401, 436, 441 → 454, 457 → 485, 537, 538, 552 → 556, 681 → 691, 1159.

| # | Geste (onglet) | L'utilisateur aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain | Risque | Ce qui existe | Prio. | Correction à enregistrer |
|---|---|---|---|---|---|---|---|---|---|
| B1 | Choisir la balance source (Balance source) | Choisit une balance validée | — | Règle | — | — | Livré | — | — |
| B2 | **Table de passage** : comptes non reconnus (ex. 4762, 1815, le compte d'attente 999999), triés par montant | Affecte chaque compte à un poste ; une surcharge locale au dossier | Proposer le poste (libellé, mémoire des surcharges du cabinet) ; **ne jamais proposer d'affecter un compte d'attente** : il se solde à l'Atelier | Règle (FE-056) + **mémoire** | Moyen | Fiscal : un poste faux déplace la liasse | Suggestion servie | **P1** | Surcharge posée (= A7) |
| B3 | **États** : bilan, compte de résultat, SIG (États) | Relit le brouillon recalculé | **Expliquer les écarts N / N-1 par poste**, en reprenant les explications de la revue analytique (FE-164) | **Gabarit** + **LLM** sourcé, chiffres du moteur | Moyen | Faible | États livrés ; revue analytique dessinée | P2 | Explication réécrite |
| B4 | **TFT : les 4 lignes à compléter** (acquisitions et cessions d'immobilisations, augmentations de capital…) (FE-080) | Saisit hors balance | **Pré-remplir** depuis le registre des immobilisations (acquisitions, cessions) et les écritures de capital et d'emprunt | **Règle** | Moyen | Faible : le TFT porte sa propre ligne de contrôle | Compléments saisis (STORY-436) | **P1** | Valeur corrigée |
| B5 | **Notes annexes : les 27 « à compléter »** (trames hors balance : ventilation des créances et des dettes par échéance, tableau des immobilisations 3A, engagements hors bilan, effectifs et masse salariale…) | Saisit chaque trame | **Pré-remplir** : échéances depuis les factures non lettrées et l'échéancier des emprunts ; immobilisations depuis le registre (FE-097) ; effectifs depuis la paie ; **engagements hors bilan** depuis les garanties données au financement (F12) et les contrats | **Règle** surtout ; **OCR** pour les contrats | **Fort** | Moyen : une note fausse est un motif de rejet (FE-095) | 16 notes par la balance ; 27 à la main | **P1 → P2** | Case corrigée |
| B6 | **Notes de texte** (informations obligatoires, méthodes, événements postérieurs, informations sociales) | Rédige | Brouillon sourcé : référentiel, méthodes d'amortissement du registre, événements du dossier | **Gabarit** + **LLM** sourcé | Moyen | Moyen : document déposé | Rien | P2 | Texte réécrit |
| B7 | **Notes manquantes ou incohérentes** | Découvre l'écart au rejet de l'OTR (« la note 8 ne concorde pas avec le poste Créances ») | **Détecter avant le dépôt** : chaque note contre son poste du bilan, notes « sans objet » déclarées vides alors que le poste a un solde | **Règle** : pas d'IA, un contrôle | **Fort** : évite le rejet et le redépôt | — | 2 contrôles sur 8 couverts | **P1** | — |
| B8 | **Contrôles de cohérence** : les 8 contrôles intermontants de la DSF (résultat au CR et au passif, CA au CR et à la liquidation, etc.) | Lit « 1 calculé, 1 pour partie, sur 8 » | — : **les 6 contrôles manquants sont des règles à écrire**, pas de l'IA | Règle | **Fort** | — | Batterie partielle | **P1** (règles) | — |
| B9 | **Résultat non affecté** (`RESULTAT_NON_AFFECTE`), exercices de durées différentes | Lit le refus | — ; c'est l'assemblée qui affecte : renvoi au **PV d'approbation** (B15) | Règle | — | — | Livré | — | — |
| B10 | **Validation, versions, piste** (FE-034) | Valide, rouvre, refige | Avant la validation, une **liste des points** : notes à compléter, contrôles en anomalie, écarts N / N-1 non expliqués | **Règle** | Moyen | — | Contrôles bloquants | P1 | — |
| B11 | **Export** de la liasse (FE-038) | Exporte | — | Règle | — | — | Livré | — | — |
| B12 | **Classeur de dépôt** (FE-096) | Voir §1.3 | Voir §1.3 | Règle surtout | Fort | Fiscal | 17 remplies, 8 calculées | P1 → P2 | Case corrigée |
| B13 | **Dépôt et accusé** (FE-081) | Dépose sur GUDEF, saisit le numéro d'accusé, la date, le signataire | Lire l'accusé (numéro, date) | **OCR** | Faible | Faible | Saisie | P3 | Champ rectifié |
| B14 | **Rejet de l'OTR** (FE-095) : message en majuscules, en texte libre | Lit, cherche la note en cause, corrige, redépose | **Relier le motif** au contrôle, à la note et au poste concernés, et ouvrir le bon écran | **Règle** sur le vocabulaire des 8 contrôles ; **LLM local** en repli pour un texte inattendu | Moyen | Faible : l'humain corrige | Rejet, retransmission | **P2** | Lien motif → note confirmé |
| B15 | **Approbation des comptes** : procès-verbal d'assemblée, affectation du résultat | — (pas d'écran) | Brouillon du PV depuis la liasse figée : résultat, proposition d'affectation, quitus | **Gabarit** (aucun modèle n'est nécessaire) | Fort (chaque dossier, chaque année) | Juridique (OHADA, AUSCGIE) : signé par les associés | **Manque** | **P2** | Texte réécrit |
| B16 | **Rapport de gestion** du dirigeant | — (pas d'écran) | Brouillon sourcé : activité, résultats, événements, perspectives ; les chiffres viennent des états, les phrases du bilan en clair (1254) | **Gabarit** + **LLM** sourcé | Fort | Juridique : signé par le dirigeant | **Manque** | **P2** | Texte réécrit |
| B17 | **Retraitements fiscaux** (réintégrations, déductions) et **écritures d'inventaire** | Voir §1.6 (FE-050) et §1.2 (FE-161, FE-084) | Réintégrations probables (§1.6) | Règle + **RAG** | Fort | Fiscal | — | P2 | Réintégration décidée |
| B18 | **Analyse** (FE-141), **prévisionnel** (FE-035), **projection** (FE-036) | Voir §1.4, §1.5 | Voir §1.4, §1.5 | — | — | — | — | — | — |
| B19 | **SMT** (FE-091) | Liasse simplifiée | — | Règle | — | — | Livré | — | — |
| B20 | **SYCEBNL** (FE-180, FE-189, FE-188) : budget et exécution, états par bailleur, contributions en nature, registre des donateurs | Saisit le budget, ventile les charges par bailleur | Rattacher le budget aux comptes ; proposer le bailleur d'une charge ; **rédiger le compte rendu au bailleur** | Règle + **Classeur** ; **LLM** sourcé pour le compte rendu | Moyen | Moyen : redevabilité envers le bailleur | Dessiné | P2 | Bailleur corrigé ; texte réécrit |
| B21 | **États SFD** (DIMF 2000 et 2080, ratios prudentiels BCEAO) | Servis par `prospera-microfinance-service` ; l'analyse du Bilan dit « non applicable » | — pour le calcul (règle réglementaire) ; plus tard, un commentaire sourcé des ratios | Règle ; gabarit | Moyen pour un cabinet qui tient des SFD | Réglementaire (BCEAO) | Service livré, **pas d'écran dans le Bilan** | P3 | — |

**Ce que la relecture du Bilan change :**
- **L'essentiel du gain du Bilan vient de règles, pas d'IA** :
  - les 6 contrôles manquants de la DSF ;
  - la concordance des notes avec leurs postes ;
  - le pré-remplissage des 27 notes et du TFT.
  Tout cela évite le rejet de l'OTR.
- **L'IA y sert à expliquer** (écarts N / N-1), à **rédiger avec ses sources** (notes de texte, rapport de gestion, compte rendu au bailleur) et à **relier un rejet** à sa cause.
- **Deux écrans manquent** : le PV d'approbation et le rapport de gestion.

## 11. Le classement mis à jour et les écrans manquants ajoutés

### 11.1 Les usages, du plus utile au moins utile (toutes sections)

| Rang | Usage | Technique | Prio. | Sections |
|---|---|---|---|---|
| 1 | **Lire les pièces** : factures, cahiers, captures, pro forma, profil de la société | OCR (PaddleOCR) + règles | P1 | §1.1, A8, A14, F2 |
| 2 | **Proposer le compte** : imputation, rattachement (variantes des tiers, fin du 701 par défaut), table de passage | Règles → mémoire → classeur | P1 → P2 | §1.1, A6, A7, A11, B2 |
| 3 | **Remplir les classeurs et les annexes** : DSF, 27 notes, TFT, feuilles de révision ; **et les contrôles** qui évitent le rejet | **Règles** | P1 | §1.3, B4, B5, B7, B8 |
| 4 | **Qualifier les écarts de rapprochement** ; repérer une dette non déclarée | Règle (lexique bancaire) + classeur | P2 | A18, F8 |
| 5 | **Assistant fiscal RAG** : expliquer, repérer les réintégrations, préparer un contrôle, répondre | RAG + moteur | P2 | §1.6, §4 |
| 6 | **Rédiger avec ses sources** : blocs du dossier de crédit, notes de texte, rapport de gestion, PV, faits marquants, compte rendu au bailleur | Gabarit + LLM sourcé | P2 | F14, B6, B15, B16, §1.5 |
| 7 | **Retrouver et dater les pièces** : archives, pièces exigées par les banques, justificatifs des lignes estimées | Recherche + OCR | P2 | §5, F6, A4 |
| 8 | **Lire les courriers** : offres des banques, rejet de l'OTR, accusés | OCR + LLM ou règles | P2 | F16, B14, B13 |
| 9 | **Prévisions** : saisonnalité, délais de paiement, repères | Statistiques | P2 → P3 | §1.4, F9 |
| — | **Refus** : calcul des impôts et des états par un modèle, paie, scoring de crédit | — | — | §1.6, F21 |

### 11.2 Les écrans manquants ajoutés par cette relecture

**Atelier :**
- la **qualification proposée des écarts** de rapprochement ;
- le **regroupement des variantes d'un tiers** dans le rattachement ;
- la **liste des risques avant la validation** d'une balance ;
- plus tard, le **type de pièce proposé** au dépôt des cahiers.

**Financement :**
- la **lecture du pro forma** au dépôt ;
- la **lecture de la lettre d'offre et des courriers** de la banque ;
- le **questionnaire du plan d'affaires** d'une jeune société (« à venir » dans la maquette) ;
- les **justificatifs des hypothèses** à partir des pièces ;
- la **demande de prêt à une SFD**.

**Bilan :**
- le **PV d'approbation des comptes et l'affectation du résultat** ;
- le **rapport de gestion** ;
- les **6 contrôles DSF manquants et la concordance notes / postes** avant le dépôt ;
- le **rejet de l'OTR relié à sa note** ;
- les **états SFD** (DIMF, ratios prudentiels) dans le Bilan.

## 12. La couverture des modules dans la note (mesurée le 17/12)

**Méthode.** Nombre de mentions de chaque module de la maquette dans cette note, après la deuxième relecture, par `grep` sur son nom et ses fiches.

| Module de la maquette | Mentions | Verdict |
|---|---|---|
| Fiscal (Impôts et taxes, conseil, DSF) | 54 | couvert (§1.6, §4, B12, B14, B17) |
| Bilan, liasse | 28 | couvert (§10) |
| Révision | 27 | couvert (§1.3, §1.5) |
| Archives, GED | 25 | couvert (§5) |
| Financement, crédit | 23 | couvert (§9) |
| SFD, microfinance | 16 | couvert (F20, F21, B21) |
| Prévisionnel, projection | 14 | couvert (§1.4, F9 → F11) |
| Atelier | 12 (et les 23 gestes du §8) | couvert (§8) |
| Paie | 12 | **mince en profondeur** : une seule ligne de tableau (voir plus bas) |
| Agents sous mandat | 10 | couvert (§2, §1.7) |
| Téléphone du dirigeant (FE-168), ventes de la PME (FE-176/177) | 8 et 6 | couvert (§1.1, §1.7) |
| Veille, repères (FE-182, FE-183) | 7 et 7 | couvert (§1.5) |
| Administration (PRA-08/09) | 7 | sans IA (§1.7) |
| Avec le client, relances (FE-167) | 6 | couvert (§1.7) |
| SYCEBNL | 5 | couvert (§1.4, B20) |
| Caisse et mobile money, reporting | 5 et 5 | couvert |
| Double authentification (FE-166) | 5 | sans IA |
| Missions, lettre de mission, honoraires (FE-144) | 4 | juste |
| Rentabilité (FE-174), parrainage (FE-178), plan comptable (FE-148), KYC | 4 chacun | sans IA ou couvert |
| **Temps passé (FE-173)** | **2** | **moins de 3** |
| **Prospects (FE-175)** | **2** | **moins de 3** |
| **« À valider aujourd'hui » (FE-181)** | **2** | **moins de 3** |
| Assurance | 4 (référentiels CIMA seulement) | aucun écran dans la maquette |

### Les modules signalés (moins de 3 mentions), et un mot sur chacun

**Temps passé (FE-173).**
- Le collaborateur lance le chrono et valide sa semaine, pré-remplie par le chrono et ses habitudes.
- **Une règle suffit** : pré-remplir la semaine à partir du **fil d'activité** (FE-068 : qui a travaillé sur quel dossier, et quand).
- Aucun modèle. Priorité P3.

**Prospects (FE-175).**
- Cinq étapes et une prochaine action datée.
- **Aucune IA utile en 1.0.** Plus tard (P3), un brouillon de proposition commerciale à partir du catalogue (FE-144), par gabarit.

**« À valider aujourd'hui » (FE-181).**
- Ce n'est pas un usage de l'IA : c'est **la porte de décision de tous les autres**.
- Chaque acceptation, modification ou rejet avec son motif y produit la donnée d'entraînement (§3).
- Son écart (pas de filtre par dossier ni par capacité, B) compte pour l'ergonomie, pas pour l'IA.

**Paie (FE-145), mince en profondeur.**
- Le calcul et la DRC de la CNSS restent au calcul réglementaire.
- Deux usages raisonnables :
  - **contrôler l'import** des éléments variables : écart au mois précédent, salarié sorti encore payé. C'est une **règle**, en P2 ;
  - **lire les pièces de paie** (contrat, avenant), en P3, **sur l'instance seulement**.
- Les arrêts de maladie relèvent de la **santé** (AD-27) : aucun envoi hors de l'instance.

**Missions et honoraires (FE-144), juste.**
- Le catalogue, la facturation et les avoirs sont des calculs.
- L'IA ne sert qu'à la lettre de mission (FE-190) et, plus tard, à repérer les missions sous-facturées (règle, FE-174).
