# STORY-1387 : Le paquet fiscal du Togo 2027, droit commun et zone franche

Status: code — 2026-12-25, groupe C. Fiscal #122 (`2ef9e91`), balance #231 (`4119b85`), dossier #86 (`a56f38f`) ; pas encore fusionnées.

**Services :** `prospera-fiscal-service` (générateur), `prospera-balance-service` (publication), `dossier-service` (copie et
registre des pays), `platform-catalog-service`, puis `prospera-paie-service`. **Suite de :** STORY-1284. **Échéance :** avant les premières paies de janvier 2027.

## Pourquoi

Aucun service n'a de paquet fiscal pour 2027.

| Service | Aujourd'hui, pour 2027 |
|---|---|
| paie | 422 `REFERENTIEL_SOCIAL_INCOMPLET` : aucun bulletin de janvier 2027 ne se calcule |
| balance, fiscal | 409 `PAQUET_FISCAL_NON_PUBLIE` pour un exercice clos en 2027 |
| bilan | relaie le refus de balance |
| dossier | calcule déjà ses acomptes en 2027 (jour et mois, sans année), mais son registre des pays s'arrête à 2026 |

## Ce que contient le paquet

Les valeurs de 2026, reconduites. Comme les paquets 2024 à 2026, elles viennent de l'édition OTR 2025 du CGI et du LPF, qui
consolide la loi de finances 2023. Le statut reste « à valider par un expert ».

La loi de finances 2027 a été votée définitivement le 22/12/2026 (site officiel de la République togolaise, lu le 25/12/2026).
Les articles de presse lus ne citent aucun changement du barème de l'impôt sur les salaires, de la CNSS ni du SMIG, mais **le texte
officiel n'a pas été lu**. Le paquet le dit dans sa mise en garde. L'utilisateur n'a pas encore ce texte.

## Critères

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Deux fichiers 2027 produits par le générateur de STORY-1284, empreintes reproductibles | essai fiscal |
| AC-2 | Dans les six paquets 2024 à 2026, seuls des textes changent : aucune valeur, aucune clé | comparaison avec `dev`, empreintes tenues par l'essai |
| AC-2 bis | Aucun texte des huit paquets ne porte une de nos références de travail | garde du générateur et essai fiscal |
| AC-3 | Les valeurs 2027 sont celles de 2026 ; la mise en garde nomme la loi de finances 2027 et le texte non lu | essai fiscal |
| AC-4 | Balance charge les deux paquets ; un exercice clos en 2027 se calcule ; 2028 reste refusé et nommé | essais, `gate-1284` étendu à 2027 |
| AC-5 | Catalogue : `2024.2`, `2025.2`, `2026.3` et `2027.1` s'ajoutent, en droit commun et en zone franche ; aucune version n'est retirée | essai du catalogue |
| AC-5 bis | Dossier : copie 2026 à l'octet, `togo@2027` et `togo-zonefranche@2027` au registre des pays | registre confronté à balance |
| AC-6 | La paie calcule janvier 2027 avec le vrai fichier, et les versions 2026.1 à 2026.3 restent lisibles | essai de la paie |

## Textes nettoyés

Les paquets se montrent à l'écran et dans les justificatifs. Leurs textes citaient nos numéros de story et nos notes de relecture :
ils sont récrits dans les huit fichiers. Les octets changent, donc les versions aussi.

| Version | Droit commun | Zone franche |
|---|---|---|
| 2024.2 | `4f7e62a015934d2d581c7a2f776308f889643f9b2c6d0c0d55ed43ba6a0a5158` | `7dfd68b43f092b0e2a0bcedf30b99919b62009db8c2cc43d7a6683e7f1c74290` |
| 2025.2 | `4453976da034b606e1482091b9cc21dfbade469cde3685864a7f53af397b68e2` | `901ccf833357153be3c7b5928c66f2dd2305533d121982069af7822584d6f3b8` |
| 2026.3 | `f4261a26f8aaa9ea69716fbc2e7647761d5d02981a3431b4804bdb3cd994edb5` | `7dd6da5c551c556364472f1d6b228ab126f11aec3a232af81a9a9ddab778849d` |
| 2027.1 | `7704a00d56505856f66f274422f7339785bdc51fdbd546fe157e43f59b8325b9` | `6394afbbe85b185ca33612216e02fdd2acaa1fa9c3c66c59fa4aebb8c70b6982` |

## Ordre de livraison

1. Fiscal #122, balance #231, puis dossier #86 aussitôt.
2. Catalogue : PR de C, relue et fusionnée par B. Les empreintes se relisent sur le `dev` de balance, en LF.
3. Paie : le fichier se pose après la livraison 2 d'AP-53 (code du groupe A). Aujourd'hui, un second paquet empêcherait la paie de lire
   le premier : `ORIGINE.json` ne porte qu'une année et qu'une empreinte.
4. Sur chaque installation, un administrateur de la plateforme dépose les huit versions au registre, puis les octroie. L'entrée du
   catalogue seule ne rend rien octroyable.

## Quand le texte de la loi de finances 2027 sera fourni

Le relire en commençant par l'impôt sur les salaires, l'IS, la TVA et la TPU, corriger le générateur, et publier une version
**`2027.2`**. Une `2027.1` publiée ne se modifie jamais. Un mois de paie déjà clôturé garde ses valeurs.
