# STORY-1215 : Lire les statuts à la source — PRETE à la dernière pièce, dirigeant sans civilité, page du champ

Status: done — **livrée le 2026-12-01** : balance-service **#184** (`b9dd2af` + `878d7d5` sur `dev`), document-service **#52** (`ce528eb`) et **#53** (`295f721`), prospera-frontend-expert-comptable **#72** (`243dfc9` sur `dev`). Ajout du 2026-12-01 au lot 7 du groupe A
(`coordination/PLAN-LOT-7-GROUPE-A-2026-11-25.md`), règle de l'utilisateur du 01/12 : « corriger, pas contourner ; tout prouver par les tests ».
Identifiant pris dans la plage ouverte STORY-1200 → 1499 (plafond lu : STORY-1214). Nom de travail : CORRECTIFS-1.

**Épic :** EPIC-SOCLE-PROFIL (STORY-081 / 529) · **Dépôts :** `balance-service`, `document-service` (`prospera-ocr-service`) ·
**Frontal associé :** `FE-041` (écarts levés).

## Pourquoi

FE-041 (« Lire les statuts ») avait **contourné** trois défauts des services et laissé huit points non prouvés :

1. `balance-service` passait la proposition à `PRETE` dès la **première** pièce lue ; la carte CFE était fusionnée plus tard et
   l'écran la perdait. Aucune route ne disait combien de pièces étaient attendues : l'écran attendait « chaque pièce ou 60 s ».
2. `document-service` rendait le dirigeant tel que lu : « MONSIEUR AMA TESTEUR » (civilité, tout en majuscules).
3. « Il n'y a toujours pas de page » : la zone d'un champ était rendue, jamais son numéro de page.

## Contrat

- `GET /dossiers/{id}/profil-societe/ocr/{extractionId}` : `pieces: [{ type: STATUTS | CARTE_CFE, etat: EN_ATTENTE | LUE | ILLISIBLE }]`,
  les pièces **attendues** (celles déposées au démarrage). `statut` = `EN_COURS` tant qu'une pièce est `EN_ATTENTE`, `PRETE` quand chacune a
  rendu son résultat, `ECHEC` si toutes sont illisibles et sans champ. Une proposition d'avant (sans pièces enregistrées) garde l'ancien
  comportement et rend `pieces: []`.
- Chaque champ proposé porte `page` (à partir de 1) quand document-service la donne : ajout **optionnel** de `document.profil.extrait` v1
  (`schemaVersion` inchangé), copié dans les deux dépôts.
- Une pièce de plus de 10 Mo est refusée à l'entrée de balance-service (**413**), plus transmise à document-service (qui répondait 422,
  lu comme une panne : 502 `DOCUMENT_SERVICE_INJOIGNABLE`).

## Décisions

- D-1215-1 : les pièces attendues sont connues au **démarrage** (`creer` les enregistre), le résultat de chaque pièce est rangé dans la même transaction
  que le marqueur d'idempotence ; un rejeu d'`eventId` est ignoré, une pièce reçue deux fois ne compte qu'une fois (le dernier résultat gagne).
- D-1215-2 : le dirigeant est relu dans le texte tel que lu (accents conservés), la civilité retirée (Monsieur, Madame, Mademoiselle, M., Mme, Mlle,
  Melle, Mr, MM…), puis casse normale : particules (de, du, van, von…) en minuscules, noms composés (Jean-Pierre, D'Almeida) et mots déjà en casse mixte conservés.
  Le `brut` garde le texte lu, civilité comprise (traçabilité).
- D-1215-3 : la provenance d'un champ (confiance, zone, **page**) se cherche sur le texte **lu** (`brut`), pas sur la valeur transformée
  (« 10 000 000 » → « 10000000 » n'est le mot d'aucune page) : trouvé par le gate réel, corrigé (document-service #53).
- D-1215-4 : l'écran ne devine plus rien : la revue vient dès `PRETE`, le polling s'arrête. Le seul délai restant est celui de la lecture **trop longue**
  (60 s : « Vérifier à nouveau »), qui ne conditionne plus la revue.

## Preuves

- **balance-service** : jest `profil-societe/ocr` 6 suites / 78 tests (règles pures, projection : ordre d'arrivée carte avant statuts, pièce illisible, rejeu,
  double réception, page conservée ; service ; dépôt) ; e2e `profil-ocr` 30/30 dont pièces servies et 10 Mo (202) / 10 Mo + 1 (413, document-service non appelé).
  ⚠️ la suite complète n'a pas pu être rejouée en local : l'installation sans scripts (Node 25) n'a pas le binaire natif `@confluentinc/kafka-javascript`
  (les suites Kafka échouent pour cette raison, sans rapport avec le changement) ; il n'y a pas de CI sur ce dépôt.
- **document-service** : parseurs, Tesseract, utilitaires, processeur : 14 suites, dont 12 civilités, noms composés, particules, accents, « MARC » n'est pas « M. »,
  page d'un PDF multipage (1 puis 2), page d'un champ à valeur transformée.
- **front** : tsc, eslint, vitest, CI verte ; gate réel `e2e/gate/lecture-statuts.spec.ts` étendu (voir FE-041).

## Rejeté / non fait

- Une proposition qui n'a jamais reçu sa dernière pièce (service de lecture muet) reste `EN_COURS` : pas de délai de grâce côté serveur ; l'écran propose « Vérifier à nouveau ».
