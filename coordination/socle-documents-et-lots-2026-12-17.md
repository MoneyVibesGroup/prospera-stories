# Le socle « documents et lots » — note d'épopée (2026-12-17)

Demande de l'utilisateur du 17/12 : intégrer PaddleOCR pour l'analyse des images et tout le processus ; noter Qwen-VL
et olmOCR. Ordre conseillé à l'utilisateur et confirmé par Fable. But affiché de l'utilisateur : **chaque correction du
comptable devient une donnée d'entraînement**, enregistrée dès le départ. Épic de rattachement : EPIC-281 (CH-P3).

## Les six étapes, et qui porte quoi

| # | Étape | Porteur | Ce qui existe | À faire |
|---|---|---|---|---|
| 1 | **Lire sans OCR** quand c'est possible : couche texte du PDF, facture normalisée, relevé en fichier | D (`document-service`) ; relevés : D (comptabilité prêtée) | couche texte lue sans OCR (Tesseract et lecteur GED, STORY-996) ; NIF émetteur qui signale la facture normalisée (STORY-084) | story à numéroter : lecture de la facture normalisée (données structurées) et des relevés bancaires en fichier |
| 2 | **OCR PaddleOCR** pour les photos, tickets et scans ; Tesseract en repli | D | Tesseract derrière `OcrProvider` | **STORY-1287** (sidecar, repli, boîtes, orientation, mesure) |
| 3 | **Extraction par règles** : NIF, numéro, dates, montants, contrôle HT + TVA 18 % = TTC | D | parseur facture (STORY-084 : date, HT, TVA, TTC, fournisseur, numéro, NIF ; provenance par mot) | story à numéroter : contrôle arithmétique, échéance, citation par ligne (boîtes de 1287) |
| 4 | **Modèle de langage** (`qwen3:8b`) pour les seuls champs ambigus, en JSON, chaque champ citant sa source dans la pièce | B (`prospera-ia-service`, passerelle 1268, garde 1248) | passerelle de langage, capacités fermées | story à numéroter : capacité « lecture des champs ambigus » ; aucun champ sans citation (ligne et page) |
| 5 | **Imputation** puis **lettrage**, puis le **brouillard à valider** | D (comptabilité prêtée), B (niveau « modèle » de l'imputation, après le socle, choix de Fable) ; écrans A et C | STORY-1279, STORY-1280 en cours ; FE-191 | rien de neuf : 1279 → 1280 → FE-191 |
| 6 | **Les lots**, par dossier et par mois : doublons, tri, hors période, pièces manquantes, rapport de lot | D (`document-service`, module `ged/lots` de STORY-996) ; écrans A et C | lots de numérisation (`ged.lot.changed`), contrôle humain du type avant archivage | story à numéroter : lot comptable du mois (empreinte et n° de facture + NIF pour les doublons, période, manquants, rapport) |

Écrans (A et C) : dépôt d'un lot, revue des champs lus avec surlignage des zones, rapport de lot, correction en un
geste. Stories à numéroter par la planification du lot 10, **jamais avant** : aucun numéro n'est réservé par cette note.

## Les corrections, données d'entraînement

- **Ce qui s'enregistre déjà** : la décision humaine sur une proposition de l'IA, `ia.proposition.decidee@1`
  (`MODIFIEE` exige `valeurRetenue`, contrat `contrats-ia-v2` de B) — vaut pour l'imputation (1279) et le lettrage
  (1280) ; le type de pièce corrigé au contrôle avant archivage (GED, STORY-996).
- **Ce qui manque** (story D à numéroter, à faire **avec l'étape 3**, pas après) : chaque champ lu puis rectifié — champ,
  valeur lue, valeur retenue, zone et page, moteur et version, confiance, qui et quand — gardé sur l'instance par
  `document-service`, lié à la pièce.
- **`prospera-apprentissage-service`** (B, `dev` `56ac5d8`, STORY-1201 et 1202) **peut les recevoir, sous conditions** :
  il ne lit rien sur l'instance ; il reçoit des **lots tabulaires pseudonymisés** (`lot-export@1` : 64 colonnes au plus,
  textes de 256 caractères au plus, chaque colonne `IDENTIFIANT`, `QUASI_IDENTIFIANT` ou `VALEUR`, k = 5) que l'agent
  prépare depuis la file `<echange>/exports/<organisation>/<finalite>/`, pour une finalité consentie au registre
  (`correction-des-erreurs`, niveau 1 ; `apprentissage-commun`, niveau 3), après **deux approbations** (DG et
  responsable des données), en mTLS avec jeton d'export. **Il ne reçoit ni image ni texte complet de pièce** : les
  images restent sur l'instance. Il manque un **module qui dépose les lots de corrections** dans cette file (source
  `document`, puis `comptabilite`) : demande à B, à numéroter avec la story ci-dessus.

## NOTE — les modèles qui lisent l'image directement

**Qwen-VL** (Qwen2.5-VL, Qwen3-VL) et **olmOCR** (Allen AI, fondé sur Qwen2.5-VL) lisent l'image et rendent du texte
ordonné ou du JSON ; ils sont excellents sur les pièces difficiles (photos de travers, tickets froissés, tableaux,
manuscrit). Mais sur ce poste (i7-1165G7, sans carte graphique utilisable, VM Docker de 7,6 Go), un modèle de 7 Md
prend **plusieurs minutes par page** et la plus grande part de la mémoire. **Pas pour la 1.0** : à reconsidérer avec une
carte graphique (instance hébergée ou serveur du cabinet), en complément de l'étape 4 pour les seules pièces que
PaddleOCR lit mal, jamais à la place de l'OCR. Le plan du lot 9 (§4.4) citait Qwen2.5-VL pour la lecture des pièces :
ce choix devient cette note (Q-D-62, tranchée par l'utilisateur le 17/12 : hors 1.0).
