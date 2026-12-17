# À quel niveau une IA sert dans Prospera : analyse de la maquette (17/12/2026, relue le même jour)

**Demande de l'utilisateur (17/12)** : « Analyse profondément la maquette et dis-moi à quel niveau une IA sera utile. »
**Relecture du 17/12, après sa lecture de la première version (#1541)** : « il y a beaucoup que tu n'as pas pris en compte ». Il cite :
- remplir les classeurs ;
- les prévisions ;
- l'analyse et le rapport au dirigeant ;
- la recherche des anciennes factures aux archives ;
- le conseil fiscal, que l'IA traitera avec un RAG, de façon professionnelle.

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
