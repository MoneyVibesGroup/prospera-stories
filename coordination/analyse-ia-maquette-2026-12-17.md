# À quel niveau une IA sert dans Prospera : analyse de la maquette (17/12/2026)

**Demande de l'utilisateur (17/12)** : « Analyse profondément la maquette et dis-moi à quel niveau une IA sera utile. »
**Auteur** : groupe D, sous-session d'analyse. Aucun code écrit ; aucune maquette dessinée.
**Ce qui a été lu** :
- la maquette `prototypes/prospera-prototype.html` (`origin/main` `f8f25dd`, 51 913 lignes), lue par extraits : 23 pages, 21 onglets de l'Atelier, 10 onglets de la fiche dossier, 10 panneaux du Bilan, 14 sections de « Impôts et taxes » ;
- les fiches FE-041, 043, 149, 150, 170, 181, 182, 190 → 193 ;
- les stories 1097, 1247, 1249, 1279, 1280 et le plan du lot 9 (`PLAN-LOT-9-2026-12-08.md`, lignes 246 → 277) ;
- la spine de l'IA commune (AD-24, 25, 26, 43) ;
- `prospera-ia-service` (`580111e`), `prospera-apprentissage-service` (`56ac5d8`), `document-service` (OCR) et `prospera-comptabilite-service` (factures) ;
- le corpus `referentiels/corpus-complet-cgi-lpf-togo.json`.

**Note sœur, du même jour** : `coordination/socle-documents-et-lots-2026-12-17.md`, avec **STORY-1287** (PaddleOCR dans `document-service`, ready-for-dev).
- Le socle trace la chaîne de lecture des pièces en six étapes.
- La présente note la replace parmi tous les écrans de la maquette.
- Les deux notes s'accordent. Le propriétaire de l'enregistrement des corrections est celui du socle : `document-service`, sur l'instance.

## Le verdict

1. **L'IA rapporte d'abord à la saisie** : lire la pièce, puis proposer le compte. C'est 60 à 70 % du temps d'un collaborateur de cabinet sur un dossier de PME. Tout le reste vient loin derrière.
2. **La moitié des écrans n'a besoin d'aucune IA.** Une règle, un calcul du paquet fiscal ou un gabarit suffisent : TVA, liquidation, liasse, paie, CNSS, échéances, clôture, temps, facturation. Y mettre un modèle de langage ajoute du risque sans rien gagner.
3. **Le socle est déjà en place.** La maquette porte déjà le dépôt de factures en lot, la relecture à côté de l'image et les corrections (FE-149 et FE-150, livrées), ainsi que la provenance « Règle / IA / article » sur chaque proposition (FE-181, FE-191). Il manque surtout trois choses :
   - un **meilleur moteur de lecture** : Tesseract aujourd'hui ;
   - l'**enregistrement champ par champ des corrections** ;
   - une **boîte de dépôt du cabinet, multi-dossiers et par mois**.
4. **Le conseil fiscal est l'usage le plus risqué.** Il ne doit venir qu'après le corpus versionné (STORY-1249), sous trois conditions : citation vérifiée mot pour mot, aucun chiffre produit par le modèle, visa de l'expert-comptable.

---

## 1. Le tableau principal, geste par geste

Légende :
- **Technique** : *Règle* (code déterministe, paquet, gabarit) ; *OCR* (lecture de caractères et extraction de champs) ; *Recherche* (recherche floue ou sémantique, RAG) ; *Classeur* (petit modèle d'apprentissage classique sur données tabulaires ou texte court) ; *LLM* (modèle de langage) ; *Vision* (modèle d'image et de langage).
- **Priorité** : P1 = dans la 1.0 ; P2 = après le socle ; P3 = plus tard ; « — » = pas d'IA.

### 1.1 Saisie, pièces, OCR

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Déposer un lot de factures** (Atelier › Factures, `atl-tab=factures`, FE-149) | Tape tiers, date, numéro, HT, TVA et TTC pour chaque facture | Lire les champs, contrôler HT + TVA = TTC, repérer le doublon | **OCR + règles d'extraction** (NIF, totaux, taux). Tesseract aujourd'hui ; **PaddleOCR** (PP-OCRv4 et PP-Structure pour les tableaux) bien meilleur sur les photos et les tickets, sur processeur seul | Fort : 2 à 4 min par facture → 20 à 40 s de relecture | Fiscal : TVA déduite à tort, date hors exercice. Données personnelles : faibles (factures d'entreprises) | STORY-1097, FE-149/150 livrées ; `OcrProvider` abstrait dans `document-service` (Tesseract) ; **STORY-1287** (PaddleOCR, ready-for-dev) ; signaux `ECART_HT_TVA_TTC`, `DOUBLON_PROBABLE`, `TVA_ABSENTE` | **P1** (changer de moteur) |
| **Relire une pièce à côté de son image** (FE-149, vue « Relecture ») | Compare l'image et les valeurs, corrige | Montrer la **confiance par champ** et surligner la zone lue sur l'image | OCR (boîtes englobantes : `extractDetailed` existe déjà pour les statuts) | Moyen : l'œil va droit au champ douteux | Aucun de plus | Image à côté et valeurs modifiables : livrées. Zone surlignée : absente | P1 |
| **Pièce que l'OCR ne lit pas** (FE-172 « assistant », STORY-1207 / 1271) | Saisie à la main… qui n'est **pas** dans le contrat de FE-149 (« la saisie à la main d'une pièce illisible » est absente) | Un modèle de vision lit la pièce, avec une confiance par champ | **Vision** : Qwen2.5-VL 3B/7B ; olmOCR pour les PDF denses. Voir §6 | Moyen : 10 à 20 % des pièces (photos floues, manuscrites) | Élevé : un chiffre inventé passe pour lu. Garde : cohérence HT/TVA/TTC obligatoire, jamais « prête » sans relecture | 1271 (B) et 1207 (D) au lot 10 ; rien de codé | P1 au plan ; **P2 conseillé** (poste sans carte graphique) |
| **Vente : choisir le client** (D-1097-3 : l'OCR ne lit que l'émetteur) | Choisit le client dans la liste | Rapprocher le nom ou le NIF lu des tiers du dossier | **Recherche floue** (trigrammes, NIF exact) | Faible à moyen | Faible | Rien | P2 |
| **Choisir le compte d'une ligne** (Brouillard, FE-191, STORY-1279) | Choisit le compte 6xx ou 7xx, la TVA, l'axe | Proposer compte, TVA et axe avec la provenance | Dans l'ordre : **règles d'affectation** (FE-170) → **mémoire des choix** (FE-150) → lexique N0 (1279) → plus tard un **classeur** entraîné sur les corrections | Fort sur le volume : la plupart des lignes reviennent chaque mois | Fiscal moyen : charge non déductible, TVA non récupérable | FE-170 et FE-150 livrées ; 1279 = lexique N0, capacité **fermée** jusqu'à 1248 | **P1** règles ; P3 classeur |
| **Écritures proposées des flux** (FE-159) | Rien : la vente, l'encaissement, la paie et les dotations produisent l'écriture | — | **Règle** (schéma d'écriture) | — | — | STORY-1143 → 1146 | — |
| **Écritures récurrentes** (FE-172) | Repère le loyer ou l'abonnement qui revient | Détecter la répétition | **Règle** : même tiers, montant voisin, période | Faible | Faible | STORY-1206 | — |
| **Actions en masse, lot « prêtes »** (FE-171) | Coche et valide | — : « prête » repose sur des critères factuels, jamais sur la confiance | Règle | — | — | STORY-1205 | — |
| **Cahiers : photo d'un cahier tenu à la main** (FE-043/044, STORY-084) | Le commerçant photographie le cahier ; le cabinet relit | Lire l'écriture manuscrite et le montant ; proposer le poste de dépense (aucun aujourd'hui, par choix) | OCR manuscrit : Tesseract est faible ici, **PaddleOCR** moyen, **Vision** bon. Poste : **classeur** sur le libellé | Fort pour la clientèle informelle | Élevé : document opposable ; un poste « au hasard » est interdit (FE-044) | Dépôt OCR livré (084) ; relecture « l'image en face du chiffre » livrée | P2 |
| **Caisse et mobile money** (FE-162) | Saisit les captures et les SMS TMoney et Flooz | Lire capture et SMS : montant, référence, date, correspondant | **Règle** : expressions régulières sur le format fixe des SMS. OCR pour les captures | Moyen | Données personnelles : numéros de téléphone | Rien de lu ; « la preuve reste la capture ou le SMS » | P2 |
| **Importer des écritures** (FE-169) ; **profils d'import de balance** (FE-048) | Dépose un fichier | Reconnaître les colonnes | **Règle** (titres de colonnes, profil) | — | — | Livré ou en cours | — |
| **Rattacher un compte inconnu d'une balance importée** (STORY-1250) | Choisit le compte du plan SYSCOHADA | Proposer le compte d'après le libellé et la classe | **Recherche** sur le plan + règle de classe | Moyen, à la reprise d'un client | Faible : l'écart est recalculé | 1250 (B), lot 9 | P1 |
| **Classer une pièce dans les archives** (FE-143, FE-151) | Choisit le type et le fonds | Proposer le type (facture, relevé, statuts, contrat…) | **Classeur** simple sur le texte OCR + mémoire de classement | Faible à moyen | Faible | Mémoire de classement (1100) | P2 |
| **KYC, statuts, carte CFE** (page `kyc`, FE-041) | Relit les champs pré-remplis | — de plus (déjà fait) | OCR + règles | Déjà acquis | **Élevé** : pièces d'identité. Ne jamais les envoyer hors de l'instance (AD-24, masquage) | STORY-081 livrée | (fait) |

### 1.2 Banque, lettrage, anomalies, clôture

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Rapprochement : pointage** (`atl-tab=rapprochement`, FE-049/069) | Pointe la banque contre les cahiers | Apparier montant, date ±n jours, référence | **Règle**. Recherche floue sur les libellés bancaires obscurs, en second | Moyen | Faible : le pointage se défait | Pointage livré (71 appariements dans l'exemple) | P1 règle |
| **Relevé bancaire en PDF** | **Refusé** (« CSV ou Excel uniquement ») : le client doit trouver l'export | Lire le tableau du relevé PDF | **OCR de tableau** (PP-Structure de PaddleOCR) ; texte natif du PDF d'abord (`pdfjs-dist` est déjà là) | **Fort** au Togo : beaucoup de PME n'ont que le PDF | Moyen : solde de contrôle obligatoire (ouverture + mouvements = clôture) | Rien | **P2** (premier après le socle) |
| **Lettrage** (Brouillard, FE-191, STORY-1280) | Lettre facture et règlement | Proposer les rapprochements | **Règle N0** : somme exacte, référence. Un classeur seulement pour les partiels | Moyen | Faible : réversible | 1280 en cours (règle N0, fermée jusqu'à 1248) | P1 règle |
| **Anomalies du journal** (FE-163, STORY-1157) | Regarde les dix points | — en 1.0 : les dix règles suffisent | **Règle**. Plus tard, **détection statistique** : montant atypique pour ce tiers, TVA à un taux inattendu | Moyen | Faux positifs → lassitude | 10 règles (1157) | P1 règles ; P3 statistique |
| **Clôture du mois** (FE-160) ; **fin d'exercice** (FE-161) | Coche les contrôles, passe les régularisations | — : la dépréciation des créances se calcule à l'ancienneté, la provision se décide | **Règle** + jugement humain | — | Fiscal : provisions déductibles (CGI) | 1147 → 1152 | — |

### 1.3 Fiscal, liasse, paie

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **TVA du mois** (`fis-tab=tva`) | Relit collectée, déductible, écartée | — : l'écart « TVA jamais déduite sur charge non déductible » est une règle sur le compte et la catégorie | **Règle** (paquet fiscal) | — | Fiscal élevé si un modèle s'en mêlait | Paquet fiscal, liste des charges exclues | — |
| **Impôt à payer, TPU, minimum forfaitaire, déficits, régime** (FE-116, FE-118) | Relit | — **jamais de modèle** : le chiffre vient du moteur | **Règle** (moteur fiscal) | — | — | Livré | — |
| **Obligations, échéances, dépôt, classeur** (FE-112, FE-094, FE-081, FE-096) | Suit le calendrier | — | **Règle** | — | — | Livré | — |
| **Optimisation légale** (FE-052, STORY-1277) | Cherche les leviers à la main | Proposer des leviers, chacun avec son article ; expliquer | **Règle** pour les leviers connus ; **RAG + LLM** pour l'explication ; **le chiffrage reste au moteur** | Moyen pour l'associé | **Élevé** : la frontière avec l'abus de droit (LPF) | 1277 en code (poste 2) | P2 |
| **Préparer un contrôle fiscal** (FE-193, STORY-1276) | Rassemble pièces et articles, rédige la réponse à l'OTR | Délais (LPF art. 205, 227, 233, 316), redressement gonflé repéré, brouillon de réponse cité | **Règle** pour les délais ; **RAG + LLM** pour la rédaction (FE-190) | Fort quand le cas se présente (rare) | **Élevé** juridique : rien n'est envoyé par l'assistant | 1276 en code | P2 |
| **Question fiscale libre** (« conseil fiscal ») | Cherche dans le CGI papier ou le PDF | Répondre avec les articles cités | **RAG + LLM**, sous les conditions du §4 | Fort pour un petit cabinet | **Le plus élevé** | **Aucun écran** ; le Copilot est hors de la 1.0 | P3 |
| **États, liasse, validation** (Bilan, panneaux `etats` et `validation`) | Relit, valide, fige | — | **Règle** (calcul, contrôles bloquants) | — | — | Livré | — |
| **Notes annexes** (44 notes) | Rédige les notes en texte (méthodes, événements postérieurs, engagements) | Brouillon des notes de texte à partir du dossier ; chiffres pris dans les états | **Gabarit** d'abord ; **LLM** pour adapter, chiffres verrouillés (AD-26) | Moyen | Moyen : document déposé | Notes chiffrées livrées ; notes de texte à la main | P2 |
| **Analyse financière** (FE-141) ; **bilan en langage clair** (STORY-1254) | Commente les ratios pour le dirigeant | Phrases sourcées sur les 19 indicateurs | **Règle** pour les indicateurs ; **gabarit**, puis LLM pour le ton | Moyen | Faible si les chiffres sont verrouillés | 1254 (B) | P1 gabarit ; P2 LLM |
| **Prévisionnel et projection** (FE-035/036) | Pose les hypothèses | Suggérer des hypothèses | — en 1.0 | — | Engage le cabinet devant la banque | Calcul livré | P3 |
| **Paie, bulletins, DRC de la CNSS** (onglet `paie`, FE-145) | Saisit ou importe les éléments variables | — : un calcul réglementaire | **Règle** (référentiel social publié) | — | **Données personnelles maximales** (salaires, numéro CNSS, arrêts maladie = santé, AD-27) : aucun envoi hors de l'instance | 1091, 1092, 1170 | — |

### 1.4 Révision, client, cabinet, financement, pilotage

| Écran ou geste | Le comptable aujourd'hui | Ce que l'IA ferait | Technique suffisante | Gain estimé | Risque | Ce qui existe | Prio. |
|---|---|---|---|---|---|---|---|
| **Révision : ce qui a bougé** (onglet `revision`, FE-164) | Explique chaque variation significative | Proposer une explication à partir des écritures du compte (« honoraires et assurance en hausse ») | Seuils par **règle** ; explication : **gabarit** sur les écritures (nouveaux tiers, plus gros mouvements), puis **LLM** | **Fort** à la révision | Moyen : une explication fausse et signée | Seuils dessinés ; « explication proposée » sans moteur (1159) | P2 |
| **Feuilles de justification des soldes** (FE-164) | Rassemble les justificatifs | — : le pré-remplissage se fait par règle | **Règle** | — | — | 1160 | — |
| **Contrôle de balance qui explique** (STORY-1251) | Cherche pourquoi la balance cloche | Phrase d'explication | **Règle** + gabarit | Moyen | Faible | 1251 (B) | P1 |
| **Lettre de mission** (onglet `mission`, FE-144, FE-190, STORY-1272) | Part du modèle publié (AP-52) | Adapter les clauses au client | **Gabarit** (modèle publié) ; LLM sourcé en option | Faible à moyen | **Juridique** : la responsabilité du cabinet, les règles de l'Ordre | Modèle AP-52 ; FE-190 prête | P2 |
| **Avec le client : demander les pièces, relancer** (onglet `client`, FE-167) | Liste ce qui manque, écrit la relance | — pour la liste (une règle croise FE-149, FE-160 et FE-163) ; texte de relance | **Règle** + **gabarit** ; LLM seulement pour le ton | Moyen | Message à une personne : jamais seul, même sous mandat (D-192-5) | 1174 → 1178 | P1 règle |
| **Reporting du dirigeant** (FE-165) | Écrit trois messages par mois | — : trois phrases choisies parmi cinq, par règle | **Règle** ; LLM pour reformuler | Faible | Faible | 1164 | P2 |
| **Veille du portefeuille, trésorerie à 13 semaines, dossiers fragiles, score de santé** (page `veille`, FE-182) | Rien d'outillé aujourd'hui | Signaler les dossiers à risque, expliquer pourquoi | **Règles** T-01 → T-03 et S-01 ; plus tard un **classeur**, sous le même contrat | Moyen (valeur commerciale forte) | Moyen : jamais un prix, jamais bloquant | 1252 → 1254, 1273 | P1 règles |
| **« À valider aujourd'hui »** (page `avalider`, FE-181) | — | File des propositions, avec leur provenance | Aucune IA en soi (c'est la porte de décision) | — | — | 1246 livrée | P1 |
| **Agents sous mandat** (page `agents`, FE-192, STORY-1281/1282) | — | Exécuter seul un type **non engageant et réversible** | **Règle** planifiée + mandat | Faible à moyen | Élevé si mal borné ; le cabinet ne délègue ni dépôt ni validation | Maquette proposée le 16/12 | P2 |
| **Temps passé** (FE-173) ; **facturation, rentabilité** (FE-144, FE-174) ; **prospects** (FE-175) ; **tableau de bord, échéances** | Chrono, facture, suivi | — | **Règle** (chrono, habitudes, calcul) | — | — | Lot 8 de D | — |
| **Dossier de crédit** (onglet `financement`, FE-152 → 157) | Rassemble pièces et chiffres ; rédige la note de présentation et le CV du promoteur | Brouillon de la note à partir du dossier | **Gabarit** (« modèles remplis, aucun appel à une IA » : décision ouverte à l'utilisateur) ; LLM sourcé en option | Moyen | Engagement du cabinet (dossier **signé**, P3) | Gabarits dessinés | P2 |
| **Assurance** | — | — | — | — | — | **Aucun écran** dans la maquette (seulement des référentiels CIMA) ; l'IA commune la servira plus tard | hors périmètre |

**En résumé, sur une cinquantaine de gestes :**
- environ 22 n'ont besoin d'aucune IA ;
- environ 12 se règlent par une règle ou un gabarit déjà prévu ;
- environ 8 demandent de l'OCR ou de la recherche ;
- 5 ou 6 seulement justifient un modèle de langage ou d'image.

## 2. Les niveaux d'IA, du plus sûr au plus risqué

| Niveau | Où il sert dans la maquette | Garde-fou |
|---|---|---|
| **1. Automatisation par règles** | Règles d'affectation (FE-170), mémoire des choix (FE-150), flux (FE-159), récurrentes (FE-172), anomalies (FE-163), clôture (FE-160), relances (FE-167), veille (FE-182), échéances | La règle est une phrase lisible et versionnée ; sa provenance est citée sur chaque ligne (« Règle n° 5 ») ; un humain valide l'écriture |
| **2. Extraction (OCR, champs)** | Factures (FE-149), cahiers (FE-043/044), KYC et statuts (FE-041), captures mobile money, relevés PDF (à venir) | DO-1 : « l'OCR propose, l'humain décide » ; confiance par champ ; contrôle HT + TVA = TTC ; **rien n'est écrit sans relecture**, l'inscription crée un brouillard, jamais une écriture validée |
| **3. Classement et proposition** | Imputation (1279), lettrage (1280), compte inconnu (1250), classement GED, poste d'une dépense, client d'une vente | **Choix fermé dans le plan du dossier** : un compte hors plan est refusé ; catégorie `JURIDIQUE_OU_FINANCIER`, jamais `AUTO` ; « prête » repose sur des critères factuels, pas sur la confiance |
| **4. Détection d'anomalies** | Anomalies (FE-163), révision (FE-164), score de santé (1273), dossiers fragiles (1252), contrôle fiscal (1276 : redressement gonflé) | Une raison nommée par alerte ; « C'est normal » avec un motif dans une liste fermée, tracé ; jamais bloquant, jamais un prix |
| **5. Rédaction sourcée** | Lettre de mission, relance, courrier (FE-190, 1272), bilan en clair (1254), explication de révision, notes annexes, note de présentation du crédit | **Citation obligatoire** : une phrase sans source est marquée (FE-190) ; **aucun chiffre inventé** (AD-26 : un nombre absent des entrées fait jeter le texte) ; brouillon jamais envoyé seul ; repli « Rédigé sans modèle de langage » |
| **6. Conseil fiscal** | Optimisation (1277), contrôle fiscal (1276) ; plus tard une question libre | Citation **résolue mot pour mot** contre une version figée du corpus (1249, `verifierExtrait`) ; chiffre du moteur seulement ; **visa de l'expert-comptable** ; refus listés (§4) |
| **7. Agent sous mandat** | Agents (FE-192, 1281/1282) | Seul un type **non engageant et réversible** agit seul ; mandat borné (périmètre, plafond, échéance, révocable) ; interrupteur général qui ferme tout ; aucun dépôt, aucune validation, aucun message à une personne sans humain |

Le contrat commun (STORY-1246, AD-41) vaut pour tous les niveaux. L'IA propose et le module consommateur décide (accepter, modifier, rejeter avec un motif d'une liste fermée). L'IA n'a aucune route de décision et ne valide ni ne dépose rien.

## 3. Les données d'entraînement : ce qu'il faut enregistrer dès le départ

### 3.1 Ce que chaque écran produit quand le comptable corrige

| Écran | L'événement d'apprentissage | Les champs à garder | Qui le garde |
|---|---|---|---|
| Factures (FE-149), cahiers (FE-043/044), captures | **Champ rectifié** | pièce (empreinte SHA-256), champ, **valeur lue**, **valeur retenue**, confiance, **zone sur l'image**, moteur OCR et version, page, sens (achat ou vente), auteur pseudonymisé, date | **À créer** (voir l'encadré) |
| Pièce illisible saisie à la main | **Étiquette complète** (rien de lu) | pièce + toutes les valeurs saisies + raison de l'échec | À créer (ce geste n'existe pas encore, §5) |
| Imputation (FE-191, 1279), règles (FE-170), mémoire (FE-150) | **Compte changé** | proposition (compte, TVA, axe, origine `REGLE` / `MODELE`, version), **valeur retenue**, libellé, tiers, montant, sens, plan du dossier | `ia.proposition.decidee@1` avec `MODIFIEE` et la valeur retenue (contrat 1246) ; la mémoire apprend déjà la clé → compte |
| Lettrage (1280) | **Lettrage refusé ou modifié** | lignes proposées, lignes retenues, **motif codé** | `ia.proposition.decidee@1` (`REJETEE` + motif) |
| Anomalies (FE-163), révision (FE-164) | **Faux positif** (« C'est normal ») ; **explication réécrite** | règle, écritures, motif ; texte proposé contre texte retenu | historique du dossier (déjà prévu) → à relier à la proposition |
| Rédaction (FE-190, 1272), contrôle (1276), optimisation (1277) | **Réponse corrigée** | texte proposé, **texte signé**, citations gardées et citations retirées, version du corpus, du gabarit et du modèle | à créer : la version signée doit être reliée à la proposition |
| Veille, score de santé (1252, 1273) | **Qui avait raison** | prédiction, réalité constatée **définitive**, horizon | AD-43 : `ia.prediction.enregistree@1` et `<module>.realite.constatee@1` ; classement calculé une fois, sur l'instance |
| Classement GED (FE-151) | **Type de pièce changé** | type proposé, type retenu | mémoire de classement (1100) |

> **Le trou le plus important.** À l'inscription d'une facture, `prospera-comptabilite-service` trace `ACCEPTEE` ou `MODIFIEE`. Il applique les `corrections` (« une correction prime sur la lecture »). Mais il **ne garde pas** le couple champ par champ (valeur lue, valeur retenue, zone) : `lot-de-factures.schema.ts` ne contient pas les corrections. C'est pourtant la donnée la plus précieuse pour améliorer l'OCR et la lecture par modèle.

**À ajouter avant toute mise en service, avec l'étape 3 du socle et pas après :** un enregistrement par champ rectifié.
- Il est **gardé par `document-service`**, qui détient l'image, sur l'instance et lié à la pièce (choix de la note du socle).
- Comme les corrections arrivent à la comptabilité au moment de l'inscription, **la comptabilité doit les remettre** à `document-service` par un fait publié.
- C'est une story de D, à numéroter, plus une demande à C (titulaire de la comptabilité) pour la remise.
- Côté B, il faut ensuite le module qui dépose ces lots dans la file d'export (§3.2).

**Règles d'enregistrement :**
- **Motif codé** dans une liste fermée, pour chaque rejet. La spine prévoit que l'IA ne lit que le motif codé, jamais le commentaire libre.
- **Versions figées** sur chaque proposition : modèle, règle, gabarit, corpus. Sans elles, une correction ne dit pas à quoi elle répondait.
- **L'image reste sur l'instance.** Seuls les pseudonymes et les valeurs sortent, et seulement avec consentement (§3.2).

### 3.2 Ce que fait `prospera-apprentissage-service` (groupe B, 0.2.0)

**Ce que c'est : la réception centrale, chez Money Vibes**, des échantillons préparés sur les instances des cabinets. Il **n'entraîne rien** et **ne collecte pas les corrections** lui-même.

**Ce qu'il fait :**
- **STORY-1201 (niveau 1, finalité `correction-des-erreurs`)** :
  - il reçoit un export (manifeste et approbation du DG, signés ES256), puis des morceaux JSONL de 256 Kio au plus ;
  - il vérifie le certificat de l'instance (mTLS), le jeton d'export et l'approbation du responsable des données ;
  - il range le tout en SQLite, en ajout seul et journalisé.
- **STORY-1202** : copie signée du **registre des consentements** (périmée après 14 jours), **quarantaine** d'un export dont le consentement est retiré, **niveau 3** (`apprentissage-commun`). Le **niveau 2 est fermé**.

**Ce que fait l'instance avant l'envoi** (contrat `apprentissage.json`) :
- l'agent remplace chaque identifiant par un HMAC-SHA256 salé, avec un sel par export ;
- il retire les groupes de moins de **k = 5** lignes ;
- la table de correspondance ne quitte jamais l'instance.

**Ce qui reste à faire :**
- **1274** : la boucle locale (écarts, calibration de nuit, « qui avait raison ») ;
- **1275** : l'export consenti, qui alimente ce service ;
- toutes deux au lot 10, B.

**Conséquence pour l'entraînement :** les **images** de pièces ne peuvent pas partir telles quelles. Le schéma n'admet que des colonnes `PSEUDONYME`, `QUASI_IDENTIFIANT` ou `VALEUR`. Il y a deux voies :
- l'affinage d'un modèle de lecture se fait **sur l'instance**, ou sur un jeu constitué **avec l'accord écrit** de cabinets pilotes ;
- le centre n'apprend que sur les **valeurs** : couples libellé → compte, champ lu → champ retenu, sans image.

## 4. Le conseil fiscal : ce qu'il faut pour qu'il soit sûr

**L'état du corpus aujourd'hui :**
- `corpus-complet-cgi-lpf-togo.json` contient 1 185 articles (CGI 644, LPF 541) ;
- il est extrait de l'édition **OTR 2025** du PDF, avec livre, article, page et texte verbatim ;
- 42 articles pivots sont marqués ;
- son statut est « **amorce à valider expert** » ;
- **aucune date d'entrée en vigueur par article** et **aucune loi de finances 2026 intégrée**.

STORY-1249 le fige en `corpus-legal-tg@2025.1` (empreinte, citation résolue, `verifierExtrait`, refus `LIVRE_ABSENT` et `ARTICLE_ABROGE_OU_ABSENT`).

**Les conditions d'une réponse sûre :**
1. **RAG sur le CGI et le LPF**, en recherche hybride : mots-clés (BM25) et plongements multilingues. Le **livre est obligatoire**, parce que les numérotations du CGI et du LPF sont indépendantes.
2. **Citation vérifiée mot pour mot.** Chaque extrait cité doit se retrouver à l'octet dans l'article de la version figée. Sinon la phrase est retirée, et pas seulement marquée.
3. **Version du texte en vigueur.** Il faut une version du corpus **par loi de finances**, avec la date d'effet. La réponse se résout contre la version applicable à l'exercice du dossier, et la question dit pour quel exercice elle vaut. Tant que la LF 2026 n'est pas intégrée, la réponse porte l'avertissement « texte de l'édition 2025 ».
4. **Aucun chiffre du modèle** (AD-26). Un taux, un seuil ou un montant vient du **paquet fiscal validé** (statut `VALIDE`, FE-102) ou du moteur de calcul. Un paquet `A_VALIDER` ou `ABSENT` entraîne une réponse sans chiffre.
5. **Visa de l'expert-comptable.** La réponse est un brouillon. Elle ne devient un avis qu'une fois signée (nom, date, version), et tout est journalisé (registre chaîné). Le texte signé est la donnée d'apprentissage du §3.
6. **Validation du corpus par un fiscaliste** (pilier 2 du plan) avant toute ouverture aux cabinets.

**Les cas où l'IA doit refuser :**
- aucun article pertinent n'est trouvé, ou les passages trouvés se contredisent ;
- l'exercice n'est couvert par aucune version du corpus, ou l'article est abrogé ;
- la question demande un **montant d'impôt** (renvoi au moteur, jamais une estimation) ;
- la question porte sur une **dissimulation**, une fraude ou un montage dont le but est d'éluder l'impôt (abus de droit, LPF) ;
- un **contentieux en cours** ou une affaire **pénale** : renvoi à l'associé ou à l'avocat ;
- un droit **hors corpus** : conventions fiscales, directives UEMOA, droit OHADA, code du travail et de la CNSS, doctrine et rescrits de l'OTR ;
- toute donnée de **santé** ou d'une personne nommée (AD-27, masquage) ;
- une question posée par un rôle qui n'a pas le droit fiscal du dossier.

## 5. Les écrans qui manquent pour que l'IA soit utile

Je les cite sans les dessiner. Toute maquette ira dans le prototype cumulatif.

1. **La boîte de dépôt du cabinet.** On dépose un paquet de pièces de plusieurs clients et de plusieurs mois. Prospera propose le **dossier** (NIF ou nom lu) et le **mois** (date lue), puis forme des lots « dossier × mois ». Aujourd'hui, FE-149 ne travaille que sur un dossier et un exercice déjà ouverts.
2. **Le rapport de lot.** Après l'inscription : lues, prêtes, corrigées (par champ), en échec, temps passé, taux de correction par fournisseur. C'est aussi la preuve du gain.
3. **La saisie à la main d'une pièce illisible**, à côté de l'image. Elle manque au contrat de FE-149. Elle sert à la fois de repli et d'étiquette d'entraînement.
4. **La zone lue surlignée et la confiance par champ** dans la relecture de FE-149. L'image est déjà à côté ; il manque le lien du champ vers sa zone.
5. **L'import d'un relevé bancaire en PDF**, avec contrôle du solde (aujourd'hui refusé).
6. **La lecture des captures et SMS de mobile money** dans « Caisse et mobile money ».
7. **La question fiscale** : on pose la question, on lit la réponse avec ses articles verbatim, la version du corpus, le visa et les refus en clair. Le Copilot est hors de la 1.0 ; l'écran est à prévoir pour la suite.
8. **La qualité de l'IA pour l'associé.** Taux d'acceptation par capacité et par collaborateur, « qui avait raison », motifs de rejet les plus fréquents. FE-192 ne signale que les mandats au-delà de 90 %.
9. **Le consentement à l'export d'apprentissage et la revue de l'échantillon avant envoi** (DG et responsable des données, 1275). Il n'est pas dans la vue `app` ; il relève peut-être de la console d'instance. À trancher.

## 6. Les contraintes du poste pour les essais

**Le poste :**
- i7-1165G7 : 4 cœurs, 8 fils, AVX-512, carte graphique Iris Xe non utilisable pour l'inférence ;
- VM Docker de 7,6 Go ;
- `qwen3:8b` sous Ollama, de 30 à 60 s par appel ;
- Docker en pause aujourd'hui.

**Faisable en local :**
- **Tesseract** (déjà là) et **PaddleOCR** sur processeur (PP-OCRv4 mobile, environ 1 à 3 s par page, moins de 1 Go de mémoire). PaddleOCR est en Python : il se branche derrière l'`OcrProvider` de `document-service`, comme service à part, sans toucher au code métier. C'est le meilleur rapport gain sur effort ;
- l'extraction des champs par règles, les contrôles de cohérence, la lecture du texte natif des PDF ;
- la **recherche** sur le corpus : BM25 et petits plongements multilingues (`multilingual-e5-small` ou `bge-m3` quantifié). Les 1 185 articles s'indexent en quelques minutes ;
- les **classeurs** classiques (régression logistique, fastText, LightGBM) entraînés sur les corrections : quelques secondes ;
- la **rédaction** par `qwen2.5:3b` ou `qwen3:8b`, en **tâche de fond** (brouillons préparés la nuit, lots). Pas en interactif : 30 à 60 s par appel ne tiennent pas devant un collaborateur.

**Demande une carte graphique ou un modèle hébergé :**
- **les modèles de vision** :
  - Qwen2.5-VL 3B tourne sur processeur, mais à 1 à 3 min par page : bon pour quelques essais, pas pour un lot ;
  - Qwen2.5-VL 7B et **olmOCR** (7B) demandent une carte de 16 à 24 Go ;
- l'**affinage** (LoRA) d'un modèle de 3 à 8 milliards de paramètres sur les corrections ;
- l'évaluation de lots de plusieurs centaines de pièces ;
- la rédaction interactive.

**L'hébergement (AD-24 et AD-25) :**
- en ligne, le modèle par défaut est un **modèle ouvert hébergé chez Money Vibes** (STORY-1270). Le **pays ou la région d'hébergement** figure dans la configuration de chaque modèle et dans le journal ;
- un **fournisseur externe** n'est utilisé qu'avec l'**accord du client**, sous contrat interdisant l'entraînement et bornant la rétention, et toujours après masquage ;
- un contenu de santé ou un pays qui interdit la sortie des données : modèle hébergé seulement, sinon refus ;
- chez le cabinet, palier **P0 par défaut** sans carte graphique : règles, OCR, classeurs et gabarits, avec la mention « Rédigé sans modèle de langage ». P1 et P2 sont mesurés au démarrage (1269) ;
- la loi togolaise sur les données personnelles (loi n° 2019-014, à confirmer par la revue juridique) s'applique aux pièces d'identité, à la paie et aux relevés.

**Mon conseil d'ordre de marche :**
1. PaddleOCR derrière `OcrProvider` (**STORY-1287**), et l'enregistrement champ par champ des corrections (§3.1) ;
2. la boîte de dépôt et le rapport de lot ;
3. le relevé bancaire en PDF ;
4. un classeur d'imputation entraîné sur les corrections réelles ;
5. le RAG fiscal sur le corpus validé et versionné ;
6. en dernier, la lecture par modèle de vision, sur un modèle hébergé.

*Notes pour plus tard :* **Qwen2.5-VL** et **olmOCR** sont les deux candidats de la lecture par modèle (1271). Ils sont à évaluer sur un jeu de 200 pièces togolaises réelles, relues, avant tout choix. Ce jeu sera constitué par l'enregistrement des corrections décrit au §3.
