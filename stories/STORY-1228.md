# STORY-1228 : Les comptes de chaque obligation du catalogue, par référence — paquet fiscal Togo 2026 (Q-D-35)

Status: in-progress — fiche écrite le 2026-12-08 par une sous-session du groupe C (unité U4 du relevé des demandes),
**avant le code** ; annoncée dans « ⚠ Communs » et « ⚠ Contrats » du journal de C.

**Services :** `balance-service` (sources, schéma, validateur et artefact du paquet fiscal Togo : fichiers communs,
D-L8C-1 ; le dépôt est à B au lot 8, accord de B par message avant de pousser) ; `prospera-fiscal-service` (à C : la
copie du paquet, et la lecture du catalogue `domain/obligations/catalogue.ts`).
**Demande :** D, journal de D, « → C (2026-11-27, STORY-337) : relier chaque obligation du catalogue du paquet à ses
comptes, si le PO le veut (Q-D-35) » ; Q-D-35 (journal de D, « Questions »).

## Pourquoi

Le rapprochement des pièces de D (STORY-337, dossier de contrôle) lit les comptes que le chemin d'un montant nomme : seul
le moteur de la TVA en nomme (`tva.declaration.comptes`). Le paquet publie d'autres comptes (`provisions.comptes`, les
comptes de la TPU, `taxes.types[].compteComptable`), mais aucune entrée de `catalogueObligations` ne désigne les siens :
les autres obligations rendent `COMPTES_NON_PUBLIES` (D-337-2). Q-D-35 demande s'il faut les relier.

## Décisions retenues par défaut (contestables)

- **D-1228-1 — Q-D-35 : oui, par référence seulement** (recommandation de la session de groupe de C, appliquée sans
  attendre). Une entrée du catalogue gagne une clé facultative `comptes`, une **référence** de la même forme que celles
  du calendrier et des paramètres (`ref` = chemin, `filtre` = élément d'une liste, `champ` = valeur). Aucun numéro de
  compte n'est écrit dans le catalogue : un compte ne vit qu'à un endroit, la rubrique qui le publie déjà.
- **D-1228-2 — Ce que la référence désigne** : un numéro de compte (texte de chiffres), ou un objet « rôle → numéro de
  compte » (`{ chargeImpot: "891", detteImpot: "441" }`). Le lecteur lit les numéros ; les rôles restent ceux de la
  rubrique.
- **D-1228-3 — Les entrées reliées** (six sur douze), chacune à un compte que le paquet publie déjà :

  | Entrée | Référence | Comptes résolus |
  |---|---|---|
  | `TVA` | `tva.declaration.comptes` | 443, 445, 4441, 4449 |
  | `IS_ACOMPTE` | `provisions.comptes` | 891, 441 |
  | `TAF` | `taxes.types` (`code` = `TAF`), `compteComptable` | 645 |
  | `TCA` | `taxes.types` (`code` = `TCA`), `compteComptable` | 645 |
  | `TPU` | `regimesImposition.synthetique_entreprenant_tpu.comptes` | 641, 441 |
  | `TPU_ACOMPTE` | `regimesImposition.synthetique_entreprenant_tpu.comptes` | 641, 441 |

  La TVA est reliée aussi : son moteur garde son chemin, la référence dit la même chose au même endroit. Les comptes de
  la TPU gardent le `A_CONFIRMER` de leur `comptesSource` (STORY-095) : la référence ne les confirme pas.
- **D-1228-4 — Les entrées sans compte publié restent sans référence**, et donc `COMPTES_NON_PUBLIES` chez D. Aucun
  compte n'est inventé :
  - les quatre `DSF` (déclaratives, aucun impôt propre) et `IRPP_DECLARATION` (une personne physique, sans plan de
    comptes) ;
  - **`RSH`** : le paquet range bien `RSH` sous `taxes.types` (641), mais c'est la retenue **subie** par le bénéficiaire
    (charge et crédit d'impôt, `aussiCreditImpot`), alors que l'obligation du catalogue est celle du **débiteur** qui
    retient et reverse. Sa dette (447 « État, impôts retenus à la source ») n'est publiée nulle part pour la RSH : la
    relier à 641 serait faux, et écrire 447 serait l'inventer.
- **D-1228-5 — Garde du packaging (validateur, règle R9)** : une clé `comptes` présente est une référence (`ref` non
  vide), qui se résout dans le paquet (chemin, puis `filtre` sur une liste, puis `champ`) vers un numéro de compte ou un
  objet non vide de numéros de compte ; sinon le paquet ne se construit pas. Le schéma déclare la clé.
- **D-1228-6 — Lecture côté fiscal** : `lireCatalogue` rend `comptes` (référence, ou `null` si l'entrée n'en porte pas).
  Une clé mal formée ne fait pas écarter l'obligation : elle se lit `null` (la garde du packaging l'interdit déjà), et le
  rapprochement de D dit `COMPTES_NON_PUBLIES`. Un garde de type `estComptesPublies` est exporté pour résoudre la
  référence par `resoudre`. `cheminsUtilises` ne change pas : un compte ne conditionne pas la dérivation d'une
  obligation.
- **D-1228-7 — Rien d'autre ne bouge** : aucune autre rubrique, aucun taux, aucune route, aucun DTO, aucun topic, aucun
  manifeste. `_meta.revision`, artefact régénéré, empreinte nouvelle. La surcouche de la zone franche n'hérite que par
  fusion : son artefact reste à l'octet.

## Critères d'acceptation

1. **Étant donné** le paquet Togo 2026 **quand** `build.mjs` tourne **alors** les six entrées de D-1228-3 portent leur
   référence, les six autres n'en portent pas, l'artefact est régénéré avec sa nouvelle empreinte au registre, et les
   autres artefacts restent identiques à l'octet.
2. **Étant donné** une référence `comptes` qui manque de `ref`, qui ne mène à rien, dont le `filtre` ne trouve aucun
   élément, ou qui mène à autre chose qu'un numéro de compte ou un objet de numéros **quand** le paquet est validé
   **alors** il est refusé, la faute nommant l'entrée (R9).
3. **Étant donné** la copie du paquet dans le fiscal **quand** le catalogue est lu **alors** chaque entrée rend sa
   référence `comptes` (ou `null`) ; résolue par `resoudre` et `estComptesPublies`, elle donne les comptes de D-1228-3.
4. La copie du fiscal est identique à l'octet (LF) à l'artefact de `balance-service`.

## Contrat (annoncé avant le code)

Une clé facultative `comptes` (référence `{ ref, filtre?, champ? }`) sur les entrées de `catalogueObligations` du paquet
fiscal ; `EntreeCatalogue.comptes: Reference | null` dans le fiscal. Additif : aucun lecteur existant ne change.
**→ D** (STORY-337) : la référence est lisible. **→ D ou B** : recopie du paquet dans `dossier-service` (à D tant qu'il
lui est prêté, sinon à B).

## Preuves attendues

Specs du schéma du paquet (`paquet-fiscal-schema.spec.ts` : les six références et leurs comptes, les six absences, les
refus de R9), suites du référentiel de `balance-service`, `build.mjs` rejoué (autres artefacts à l'octet), `nest build`,
lint des fichiers touchés, mutations sur la logique neuve de R9 et de `lireCatalogue` ; dans le fiscal, `catalogue.spec.ts`
et les suites qui lisent la copie du paquet, sous Node 24 (Docker, LF) pour l'empreinte. Sans pile `compose up` : aucun
module, dépendance ni Dockerfile ne change (§1.5).
