# STORY-1387 : Le paquet fiscal du Togo 2027, droit commun et zone franche

Status: code — 2026-12-25, groupe C. Fiscal PR #122 (`bee5a37`), balance PR à sa suite ; pas encore fusionnées.

**Services :** `prospera-fiscal-service` (générateur), `prospera-balance-service` (publication), `platform-catalog-service`, puis
`prospera-paie-service`. **Suite de :** STORY-1284. **Échéance :** avant les premières paies de janvier 2027.

## Pourquoi

Aucun service n'a de paquet fiscal pour 2027.

| Service | Aujourd'hui, pour 2027 |
|---|---|
| paie | 422 `REFERENTIEL_SOCIAL_INCOMPLET` : aucun bulletin de janvier 2027 ne se calcule |
| balance, fiscal | 409 `PAQUET_FISCAL_NON_PUBLIE` pour un exercice clos en 2027 |
| bilan | relaie le refus de balance |
| dossier | non touché : il ne lit que le jour et le mois des acomptes, sans année |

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
| AC-2 | Les six paquets 2024 à 2026 ne changent pas d'un octet | empreintes tenues par l'essai |
| AC-3 | Les valeurs 2027 sont celles de 2026 ; la mise en garde nomme la loi de finances 2027 et le texte non lu | essai fiscal |
| AC-4 | Balance charge les deux paquets ; un exercice clos en 2027 se calcule ; 2028 reste refusé et nommé | essais, `gate-1284` étendu à 2027 |
| AC-5 | Catalogue : `fiscal-tg-entreprise@2027.1` et `fiscal-tg-entreprise-zone-franche@2027.1` s'ajoutent, aucune version n'est retirée | essai du catalogue |
| AC-6 | La paie calcule janvier 2027 avec le vrai fichier, et les versions 2026.1 à 2026.3 restent lisibles | essai de la paie |

Empreintes : `togo@2027` `5860a65f3e9c0937479bba3413cafb6695f76d4f27f669b22838115a2933096a` ; `togo-zonefranche@2027`
`2b8f55bd6356baea54eb2a8b84429a4afc7b69b68317528a3b03cdb919526218`.

## Ordre de livraison

1. Fiscal #122, puis balance.
2. Catalogue : PR de C, relue et fusionnée par B. Les empreintes se relisent sur le `dev` de balance, en LF.
3. Paie : le fichier se pose après la livraison 2 d'AP-53 (code du groupe A). Aujourd'hui, un second paquet empêcherait la paie de lire
   le premier : `ORIGINE.json` ne porte qu'une année et qu'une empreinte.
4. Sur chaque installation, un administrateur de la plateforme dépose les deux `2027.1` au registre, puis les octroie. L'entrée du
   catalogue seule ne rend rien octroyable.

## Quand le texte de la loi de finances 2027 sera fourni

Le relire en commençant par l'impôt sur les salaires, l'IS, la TVA et la TPU, corriger le générateur, et publier une version
**`2027.2`**. Une `2027.1` publiée ne se modifie jamais. Un mois de paie déjà clôturé garde ses valeurs.
