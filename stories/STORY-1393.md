# STORY-1393 : le dépôt annuel accepte les versions du plan comptable que les packs octroient

Status: in-progress. Fiche et code écrits le 2026-12-25 par A en relais, à relire par C. Code : `prospera-fiscal-service` #125, puis #128 posée dessus (dépôt fait hors de Prospera, AC-8 à AC-12), en brouillon.

**Complexité :** moyenne (un dépôt)

**Épic :** EPIC-032. **Dépôt :** `prospera-fiscal-service`.
**Origine :** STORY-1391 (AC-14 et « `declarations` »). **Avant :** la recette de la 1.0.

---

## Pourquoi

Les packs octroient `syscohada-revise` 2.7 depuis le 2026-12-18. Le format de dépôt annuel actif, TG × DSF 1.4, n'accepte que 2.1, 2.2 et 2.3. Un cabinet neuf ne peut donc ni produire son fichier de déclaration annuelle, ni voir ce qu'il lui reste à remplir : `REFERENTIEL_NON_ACCEPTE`. Rejoué le 2026-12-25 avec une liasse 2.7 produite par le moteur du bilan.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Le format 1.5 accepte 2.1 à 2.7. La 1.4 ne bouge pas d'un octet : un dépôt préparé en 1.4 reste lisible et vérifiable | régénération à l'octet, empreinte de la 1.4 épinglée |
| AC-2 | Une liasse figée en 2.7 donne son fichier et son décompte | essai de bout en bout, rouge en 1.4 |
| AC-3 | Aucune version acceptée sans mesure de ses postes et de ses notes | essai sur la copie datée des fichiers du bilan |
| AC-4 | Toute version octroyée par un pack est acceptée par le format actif (STORY-1391, AC-14) | essai sur la copie datée du semis des packs ; la même règle, sur la 1.4, nomme les deux packs en défaut |
| AC-5 | Une note du plan que le format ne remplit pas se dit, elle ne disparaît pas | essai sur les notes 2 et 35 |
| AC-6 | Le système minimal est refusé clairement, fichier comme décompte | essai avec `smt-togo` 1.2 |
| AC-7 | Le guidage du dépôt couvre la 1.5 | essai du registre des guidages |
| AC-8 | Une liasse dont **aucun** format de dépôt n'accepte le plan comptable (le système minimal) se note déposée : date et référence saisies, fichier facultatif, `referenceFormat: null`, canal `NON_CONNU` | essai du service avec les vrais formats publiés, essai de bout en bout |
| AC-9 | Une liasse du système normal continue d'exiger son classeur, même dans une version du plan qu'aucun format n'accepte encore. Un plan comptable non connu ferme aussi la voie | essai, et mutation qui retire la garde |
| AC-10 | Un fichier joint n'est jamais présenté comme contrôlé par Prospera : la réponse porte `NON_CONTROLE`, sur le dépôt comme sur la relecture du fichier | essai, et mutation |
| AC-11 | Tous les lecteurs de `referenceFormat` supportent `null`, et les dépôts déjà notés ne bougent pas : aucun champ ajouté, et la base exige toujours le format et le fichier hors du canal `NON_CONNU` | essais du registre et du schéma, mutations |
| AC-12 | L'écran sait avant le geste si la voie est ouverte : `depotSansFormat` sur la chaîne des dépôts | essai pour chaque système, et pour un plan comptable non rendu |

## Ce qui a été mesuré (bilan `6133790`, catalogue `6d7ff96`)

| De → à | Postes | Notes | Comptes qui changent de poste |
|---|---|---|---|
| 2.3 → 2.4 | aucun (169) | aucune (43) | 413 et 415 entrent en BI, 404 en DJ |
| 2.4 → 2.5 | aucun | aucune | 2391 entre en AK ; 2394, 2395 et 2398 en AL ; 687 sort de RN |
| 2.5 → 2.6 | aucun | note 35 ajoutée ; champ `masse` | aucun |
| 2.6 → 2.7 | aucun | note 2 ajoutée (rubriques A à D) | aucun |

- Le champ `masse` ne change aucune case du fichier.
- Le compte 415 a sa ligne en note 7 (« Clients effets escomptés et non échus »). **413 n'en a pas en note 7, ni 404 en note 17.** Dès qu'un de ces comptes porte un montant, toute la note sort vierge, avec le motif et le compte nommé (règle de STORY-688). Le fichier, lui, est produit.
- Note 2 : la feuille a quatre zones de texte (B11, B16, B22, B28), une par rubrique. Note 35 : aucune case de saisie.

## Décisions

- **D-1393-1 : les notes s'épinglent à la 2.7**, et 2.2 à 2.6 sont compatibles. La 2.7 est la seule à déclarer les 45 notes du formulaire, et toute note que le format remplit est la même partout. Le commentaire du schéma est corrigé : « compatible » veut dire que chaque note **remplie** est la même, pas que la liste des notes l'est.
- **D-1393-2 : les notes 2 et 35 sont dites, pas remplies.** Leurs feuilles, « non modélisées » jusqu'ici, deviennent « à compléter », « produites, non transcrites » ou « non déclarées par la version ». Pour la note 2, le cabinet remplit les quatre zones sur le classeur avant de le fournir : Prospera n'y touche pas. Les remplir depuis la saisie demanderait une règle pour plusieurs lignes dans une seule zone, et pour les textes à puces, que le générateur refuse. Suite possible, au choix de C.
- **D-1393-3 : le système minimal reste hors de ce format.** Le classeur relevé est celui du système normal. Aucun formulaire de dépôt du système minimal n'est relevé à ce jour.
- **D-1393-4 : la copie datée des packs** se refait par `scripts/referentiels/relever-versions.mjs`. `npm run referentiels:verifier` la compare aux dépôts voisins. Limite : la CI du service fiscal ne voit pas ces dépôts. Un pack qui passe en 2.8 ne la fait donc rougir qu'une fois la copie refaite.
- **D-1393-5 : un dépôt fait hors de Prospera a sa propre route**, `POST /v1/depots/hors-prospera`. `POST /v1/depots` ne change pas. La règle porte sur le code du plan comptable, dans tous les formats publiés, actifs ou archivés. Conséquence à connaître : la zone franche du Togo, le SYCEBNL, les SFD et la CIMA n'ont pas non plus de format, donc la voie leur est ouverte côté service.
- **D-1393-6 : la référence du dépôt est obligatoire**, en texte libre de 500 caractères au plus : sans numéro, le comptable écrit où et comment il a déposé, et ce qu'il a reçu. Prospera ne connaît pas le guichet, il n'impose donc aucun format. Seul le fichier est facultatif.

### Lecteurs de `referenceFormat`

| Dépôt | Lecteur | Suite |
|---|---|---|
| fiscal | registre Mongo et son schéma, réponse d'un dépôt, trace d'audit, relecture du fichier | corrigés dans #128 |
| fiscal | archives, dépôts d'une déclaration, guidage | autre donnée (`DepotDeclaration.format`), déjà `null` possible : rien à changer |
| fiscal | événement `fiscal.declaration.deposee` | ne porte pas ce champ ; `canal.type` peut valoir `NON_CONNU` |
| front | `depot-view.tsx`, détails du dépôt | à corriger dans la PR front, fusionnée avant #128 |
| bilan | lit `canal.type` en texte libre, jamais `referenceFormat` | rien à changer |
| paie, balance, dossier, document, admin, ia, notification, cabinet | aucune lecture | rien à changer |

## Questions pour l'expert-comptable

1. **Note 7, compte 413** « Clients, chèques, effets et autres valeurs impayés » : sur quelle ligne imprimée du formulaire le porter ? Aucune ne le nomme.
2. **Note 17, compte 404** « Fournisseurs, acquisitions courantes d'immobilisations » : même question.
3. **Note 35** : le formulaire la dit obligatoire au-delà de 250 salariés, sans case où l'écrire. Sous quelle forme la joindre au dépôt ? Une entité plus petite doit-elle y porter une mention ?
4. **Système minimal** : quel formulaire l'OTR attend-il pour le dépôt annuel d'une entité au système minimal ? En existe-t-il un exemplaire vierge ?
