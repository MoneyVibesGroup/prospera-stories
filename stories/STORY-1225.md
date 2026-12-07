# STORY-1225 : Le livrable de la DSF remplit « Résultat fiscal » et « Liquidation IS_IR_MP » depuis la liasse figée

Status: in-progress (2026-12-07, groupe C, hors plan : demande de B « → C (02/12, STORY-1163) », confiée par
l'utilisateur après la fin du lot 8 de C). Fiche écrite juste avant le code.

**Service :** `prospera-fiscal-service` (à C en entier ; dossier `depots` à D, non touché) · **Points :** 5
**Dépend de :** STORY-1163 de B (bilan #212, `dev` `cb4f08a` : `liasse.etatsFiscaux` scellé au figement,
`etats.RESULTAT_FISCAL` / `etats.LIQUIDATION_IS` et `etatsFiscaux` dans `…/versions/{v}/contenu`) ; STORY-537, 556, 680,
690, 701 (le paquet `TG` × `DSF`, sa correspondance de complétude, le livrable).
**Débloque :** la demande de B (« les feuilles « Résultat fiscal » et « Liquidation IS_IR_MP » peuvent quitter
`NON_MODELISEE` ») ; les contrôles E18 et E21 du classeur couverts.

---

## Pourquoi

Depuis 1163, la liasse figée porte le résultat fiscal (cases 10 → 170) et la liquidation de l'IS (A → L). Le livrable de
la DSF laissait pourtant ces deux feuilles au cabinet (`NON_MODELISEE`) et les contrôles E18 (résultat comptable du compte
de résultat = case 10) et E21 (case 170 = case E) sans couverture. Le cabinet ressaisissait ce que le produit sait déjà.

## Ce qui est attendu (AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | **Un paquet `TG` × `DSF` v1.4** (la v1.3 entière, plus les cases de saisie des deux feuilles fiscales), construit par le script depuis le gabarit, jamais à la main ; la v1.3 archivée, servie quand on la nomme. |
| AC-2 | **Le livrable écrit chaque case depuis `liasse.etatsFiscaux`** de la version figée qu'il lit déjà (`GET …/versions/:version`) : `RESULTAT_FISCAL|<case>|montantN`, `LIQUIDATION_IS|<lettre>|montantN`, et le paiement (total des acomptes, solde à verser ou crédit) depuis la synthèse. Aucun taux, aucun calcul d'impôt. |
| AC-3 | **Un `montantN` à `null` laisse la case vierge** (`NON_PRODUIT`), avec son motif ; jamais un zéro inventé. |
| AC-4 | **États fiscaux `NON_PRODUITS`, ou absents** (version figée avant 1163, référentiel qui ne les déclare pas) : toutes les cases fiscales `NON_PRODUIT`, motif de `bilan-service` relayé ; la complétude range les deux feuilles dans `nonModelisees` avec ce motif. |
| AC-5 | **Contrôles E18 et E21 repris tels que `bilan-service` les donne** (`RESULTAT_FISCAL_ARTICULE`, `RESULTAT_FISCAL_LIQUIDE`) : la correspondance 1.4 les désigne, la complétude relaie leur verdict ; un contrôle fiscal bloquant non satisfait refuse le livrable. Jamais recalculés. |
| AC-6 | **Le contrat consommé est recopié de `bilan-service`** (extrait de son `openapi.json`, origine et empreinte épinglées) et la lecture le suit strictement (`502` sur une forme hors contrat). |

## Décisions

- **D-1225-1 — Numéro.** Plafond lu sur toutes les branches de `prospera-stories` : STORY-1224 (CORRECTIFS-6, groupe A ;
  la marque du tracker était restée à 1218). STORY-1225 réservée dans la plage STORY-1200 → 1499 (B, C, D) par cette
  fiche ; `story_id_high_water_mark` porté à STORY-1225. Story neuve plutôt qu'une suite : 556/701 sont closes, et la
  demande touche un contrat (le paquet actif).
- **D-1225-2 — Paquet v1.4, pas une réécriture de la v1.3.** Un paquet est scellé par empreinte et un livrable garde le
  format qui l'a produit (AC-5 de 680) : la v1.4 ajoute les cases, la v1.3 passe `actif: false`. La correspondance de
  complétude 1.4 classe les deux feuilles `ETAT` (« un état que la liasse produit ») et désigne les contrôles 3 et 4.
- **D-1225-3 — Aucun appel neuf.** Le livrable lit déjà `GET …/versions/:version` ; `liasse.etatsFiscaux` y est scellé
  (`LiasseProduiteDto`). La complétude lit déjà `…/contenu` : elle y prend `etatsFiscaux` et les `null` de
  `etats.RESULTAT_FISCAL` / `etats.LIQUIDATION_IS`.
- **D-1225-4 — Le paiement.** H28 = `synthese.totalAcomptes` ; H29 (solde à verser) et H30 (crédit) selon `synthese.sens`
  (`A_PAYER` / `CREDIT`) sur `|solde|` — `balance-service` sort le solde en valeur absolue avec son sens
  (`liquidation.regles.ts`), alors que la description de `bilan` dit « signé » : la valeur absolue lit les deux. Un autre
  `sens` ⇒ les deux cases `NON_PRODUIT`. H24 → H27 (acomptes par échéance) : la liasse ne les porte pas, hors gabarit.
- **D-1225-5 — Hors gabarit, dit au motif.** Les lignes libres des autres réintégrations (B20:D31) et déductions
  (B40:D47) : leur détail relève de « Détail Autres réintég. », toujours `NON_MODELISEE` ; les cases 80 et 125 portent
  les totaux que `balance-service` produit.
- **D-1225-6 — La transcription des postes fiscaux** (« aucun montant perdu sans bruit », revue C1 de 537) ne se juge
  que sous un paquet qui modélise les états fiscaux : sous la v1.0 → 1.3, ces feuilles restent au cabinet.
- **D-1225-7 — Le guidage DSF 1.1** = le 1.0 qui guide aussi la v1.4 (un seul guidage actif par couple) ; le 1.0 archivé.

## Contrats

Annoncés dans « ⚠ Contrats » du journal de C avant le code : paquet `TG` × `DSF` **1.4 actif** (1.3 archivée), guidage
DSF **1.1** actif, complétude (deux feuilles en `produites`, ou en `nonModelisees` avec le motif de `bilan`), trace du
livrable (cases fiscales). Aucun fait, aucun droit, manifeste `declarations` inchangé, aucune migration.

## Livraison

(à compléter)
