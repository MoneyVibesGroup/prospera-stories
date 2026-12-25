# STORY-1357 : Dire d'où viennent les repères et les décotes des banques

Status: approuvée par C le 25/12/2026, phrases arbitrées par Fable ; maquettes à valider par C sur les captures ; aucun code d'écran

**Épic :** AP-EPIC-005 (suite d'AP-50). **Points :** 5 (proposition).
**Dépôts :** `bilan-service` (C relit), `prospera-frontend-expert-comptable` (C relit), `frontend-admin-panel` (A). BFF : rien, il relaie sans lire.
**Pourquoi :** le service sert déjà la banque d'origine de chaque valeur (#249), aucun écran ne la montre. Et elle ne suffit pas : pour une valeur que BOA n'a pas fixée, l'origine rendue est quand même « BOA Togo ». En 1.0 aucune banque n'a de valeur à elle : « Repère de BOA Togo : au moins 1,20 » serait faux partout.

## Règle
- **R1.** Une valeur n'est dite « propre à » une banque que si elle a été fixée pour elle. Sinon, c'est le repère général, préparé par Prospera, que cette banque reprend.
- **R2.** « Propre à BOA Togo » ne veut pas dire « confirmé par BOA Togo ». La relecture porte sur la liste des pièces, pas sur les repères.
- **R3.** Origine absente, illisible ou en cours de lecture : on montre la valeur et on dit qu'on ne sait pas. Jamais une banque nommée par défaut.
- **R4.** Une valeur changée par le cabinet se dit la sienne ; la proposition reste lisible à côté.
- **R5.** Le cabinet ne lit jamais la source tapée dans la console (elle peut nommer une personne de la banque).
- **R6.** Le choix de la valeur ne change pas (arbitrage AP-50, a) : la plus exigeante, la première banque ajoutée à égalité.

## Contrat (`bilan-service`, ajouts seuls, rien en base)
**1. Cabinet.** `OrigineSeuil` reçoit `propre`, partout où elle est déjà rendue : `seuilsRetenus` (projet, banques, garanties, indicateurs de dette, aides, questionnaire), `garanties/types[].origine`, `garanties/suggestions[].origineDecote`.
```json
"origine": { "banqueId": "…", "code": "BOA-TG", "nom": "BOA Togo", "version": "1.1", "propre": true }
```
`propre` : vrai si `seuils` ou `decotes` de cette banque, dans la version qu'elle garde, porte la clé, même égale à la valeur commune. Faux pour la générique et pour une banque absente du référentiel. Calculé dans `exigencesDeLaBanque`, seul endroit où une valeur propre se pose.

**2. Console.** `enVigueur`, `programmee`, `GET /versions/{v}` et `brouillon` reçoivent `provenances`, une ligne par seuil et par décote :
```json
"provenances": [{ "chemin": "banques.BOA-TG.decotes.HYPOTHEQUE", "version": "1.1", "dateEffet": "2026-12-15", "publieeLe": "2026-12-09", "source": "Courrier de BOA Togo du 05/12/2026", "depart": false }]
```
- `chemin` : ceux des différences (`seuils.X`, `garanties.TYPE`, `banques.CODE.seuils.X`, `banques.CODE.decotes.TYPE`).
- `version` : la dernière où la valeur a changé (fixée, changée, rendue puis refixée). `depart: true` : jamais changée depuis la 1.0.
- Brouillon : une valeur changée dans le brouillon porte `version`, `dateEffet`, `publieeLe` et `source` à `null`.

Aucun refus neuf, aucun droit neuf.

## Ce que lit le cabinet
« Propre » = `propre: true` ; « général » = `propre: false` ou `banqueId: null`.

| Où | Cas | Phrase |
| --- | --- | --- |
| Tout repère | une banque, propre | « Repère propre à BOA Togo : au moins 1,30 fois. » |
| | une banque, général | « Repère général de Prospera : au moins 1,20 fois. Prospera n'a pas de repère propre à BOA Togo. » |
| | plusieurs, propre | « Repère le plus exigeant de vos 3 banques : au moins 1,30 fois (propre à BOA Togo). » |
| | plusieurs, général | « Repère le plus exigeant de vos 3 banques : au moins 1,20 fois (repère général de Prospera). » |
| | aucune banque | « Repère général de Prospera, tant que vous n'avez pas choisi de banque : … » |
| | origine inconnue | « Repère : au moins 1,20 fois. Son origine n'a pas pu être lue. » |
| Le projet | apport | « de 25 % (propre à BOA Togo) à 40 % du coût (repère général…) » si les deux bornes n'ont pas la même origine ; sinon une seule fois |
| Les chiffres | sous les indicateurs | les trois repères, puis : « Calculé avec les repères les plus exigeants de vos banques. Le document de chaque banque utilise ses propres repères. » (dès 2 banques) |
| | hypothèse « Apport du client » | « Retenu : 20 % du coût. Repère : 25 à 30 %. », puis « En dessous du repère. » : les mêmes données et le même jugement qu'à l'étape « Le projet », jamais une phrase figée |
| | taux du prêt à créer | « Taux proposé : 12 %, taux général de Prospera. À ajuster selon l'offre de la banque. » Un prêt enregistré : son taux, sans origine |
| Bilan › Analyse | « Si le prêt est accordé » (FE-141) | le verdict et les repères servis y sont depuis le front #178 ; 1357 y ajoute l'origine, avec les phrases de « sous les indicateurs » |
| Questionnaire | marge | « Marge proposée : 25 %, repère général de Prospera (version 1.0). » |
| Suivi | assurance estimée | « Estimée à 0,30 % du montant par an, le taux que Prospera retient pour BOA Togo. » (un taux par banque s'ils diffèrent) ; taux saisi par le cabinet : « au taux que vous avez saisi » |
| Pièces | sous la liste, par banque | les trois phrases de l'arbitrage AP-50 (e) : « Liste confirmée par… », « Liste préparée par Prospera, pas encore confirmée par… », « Liste générale UEMOA… » |

**Décote d'une garantie** (formulaire, tableau, suggestion de gage) :
- Proposée, propre : « Décote proposée : 35 %, propre à BOA Togo. Vous pouvez la changer. » À plusieurs : « …, la plus forte de vos 3 banques (propre à BOA Togo). »
- Proposée, générale : « Décote proposée : 30 %, décote générale de Prospera. Vous pouvez la changer. »
- **Changée par le cabinet** (`decoteSurchargee`) : « Fixée par votre cabinet. Prospera propose 35 %, propre à BOA Togo. » Le bouton « Reprendre la décote proposée (35 %) » existe déjà.
- **Enregistrée, non changée, différente de la proposition du jour** (banque ajoutée depuis) : « Proposée quand la garantie a été enregistrée. Aujourd'hui, Prospera propose 35 %, propre à BOA Togo. » L'origine de l'ancienne n'est pas gardée : on ne la nomme pas.
- Caution : « Calculée sur le patrimoine déclaré. » Sans patrimoine : « Décote de départ de Prospera, faute de patrimoine déclaré. »
- Dossier qui ne se modifie plus : « Fixée par votre cabinet. » ou « Proposée par Prospera à l'enregistrement. »
- Types non lus : la décote, et « L'origine des décotes n'a pas pu être lue. » avec « Réessayer ».

**Version d'une banque introuvable** (`seuilsRetenus: null`) : « Les repères de cette banque n'ont pas été retrouvés : retirez-la ou remplacez-la. » Les calculs restent refusés, comme aujourd'hui.
« Continuer : les garanties » reste ouvert, parce que rien n'est calculé avec un repère absent. Vérifié dans bilan-service : les indicateurs, la liste des garanties, leurs types, la suggestion de gage et le document de la banque passent tous par `seuilsPour`, qui répond 422 `REFERENTIEL_INTROUVABLE` avant tout calcul. À l'écran : aucun indicateur, aucun taux proposé (« Le taux proposé n'a pas pu être lu : indiquez celui de la banque »), aucune garantie ni couverture, seulement la phrase et « Aller aux banques ». Un prêt déjà enregistré garde son échéancier : il ne dépend d'aucun repère.

**À corriger à la source, dans le même écran** (`fe-154`, 2bc7e56) :
- « Les chiffres » juge avec 1,20 et 33 % écrits dans l'écran (`verdictIndicateur`) et ignore le `verdict` servi. Dès une 1.1, l'écran et le document de la banque se contrediraient. Lire `verdict.mot` (« Fragile » remplace « Insuffisante »).
- 12 % (`DEFAUTS_DE_CREATION`) et 0,30 % (offres) sont aussi en dur : lire `tauxIndicatifPct` et `assurance.tauxAnnuelPct`.
- « Pièces » : l'avertissement unique, tiré de `versions[].aRelire`, est remplacé par les phrases par banque.

## Ce que lit la console (`/catalogue/exigences-bancaires`)
L'écran dit déjà « comme la banque générique » ou « propre à cette banque ». Il manque depuis quand et d'après quoi. Pire : le bandeau écrit « Source : Courrier de BOA » au-dessus de toute la version, donc aussi des valeurs que ce courrier n'a pas changées.
- **Sous chaque seuil et décote :**
  - départ : « Valeur de départ de Prospera (version 1.0), sans document d'une banque. »
  - changée : « Depuis le 15 décembre 2026 (version 1.1). Source de cette publication : « Courrier de BOA Togo du 05/12/2026 ». » ; version programmée : « À partir du 15 décembre 2026 (version 1.1). … » (une source couvre toute une publication : on ne dit pas « source de cette valeur »)
  - brouillon : « Changée dans ce brouillon : sa source se dira à la publication. »
  - banque qui suit la générique : « comme la banque générique », puis la provenance de la valeur générique.
  - caution : « Selon le patrimoine déclaré de la caution », sans provenance.
- **Bandeau et liste des versions :** « Source : … » devient « Source de ses changements : … », sauf pour la première version, qui n'a rien changé (D-1357-M1).
- **Service pas à jour** (`provenances` absent) **ou ligne manquante :** rien de plus qu'aujourd'hui.
- Source longue : coupée à deux lignes, « Lire la suite ». Aucun défilement de côté à 360.

## Effets
- **Dossier de banque déjà généré :** rien. Ni l'origine ni `propre` n'entrent dans son contenu, copié champ par champ : même empreinte, pas périmé, pas refait. Il cite la version de la banque, comme avant.
- **Dossier ouvert :** aucun chiffre ne bouge. Seul un mot de verdict peut changer, là où l'écran jugeait avec ses propres seuils.
- **Publication d'une version :** un dossier avec banque garde sa version, donc ses phrases. Sans banque, il suit la générique en vigueur.
- **Relecture annulée (1356) :** la phrase des pièces revient à « pas encore confirmée » ; repères et décotes ne bougent pas.

## Maquettes : deux, avant les écrans
1. **Cabinet**, dans `prospera-prototype.html`, même Artifact, via C : étapes Projet, Pièces, Chiffres, Garanties, Suivi ; états une banque, trois banques, aucune, origine inconnue, décote du cabinet.
2. **Console**, dans `docs/mockups/ap-02-organisations.html` (`#panel-exigences`), à partir de la tête de #45 : la ligne de provenance, le brouillon, le bandeau.
Captures ouvertes à 1280 et 360 avant validation.

## Critères d'acceptation
- **AC-1** : avec la seule 1.0, aucun repère ni aucune décote n'est dit propre à une banque.
- **AC-2** : une valeur fixée pour BOA se dit propre à BOA, même égale à la générale ; jamais « confirmée ».
- **AC-3** : origine inconnue, lecture en échec ou service ancien : aucune banque nommée.
- **AC-4** : décote du cabinet, décote d'avant et décote proposée se lisent en trois phrases différentes.
- **AC-5** : aucun seuil de banque n'est écrit en dur dans l'écran ; le verdict montré est celui du service.
- **AC-6** : la console ne prête jamais la source d'une publication à une valeur qu'elle n'a pas changée.
- **AC-7** : un dossier généré avant reste à jour, même empreinte ; la source de la console n'est dans aucune réponse du cabinet.

## Tests attendus
- **Bilan :** `propre` (fixée, égale, héritée, banque inconnue, générique, égalité entre deux banques, marge à plusieurs) ; `provenances` sur trois versions (changée, rendue, refixée, banque ajoutée puis retirée, programmée, brouillon) ; empreinte d'un dossier identique avant et après ; aucune `source` dans les réponses du cabinet ; OpenAPI.
- **Cabinet :** chaque phrase, dont l'origine absente et `propre` absent ; verdicts à la borne avec 1,30 ; parcours simulé à une, trois et aucune banque ; captures.
- **Console :** chaque phrase, service ancien, source de 500 caractères ; parcours simulé ; gate réel (publier une décote propre, la lire dans la console puis dans le dossier).

## Ordre de fusion
bilan #252 → #254 → **1357 bilan** (sur la tête de #254, `openapi.json` régénéré) → les deux écrans : cabinet après #157 → #166, console après #42 → #45. Fiches à amender : STORY-1106, STORY-1265, AP-50, FE-152 à FE-155 ; FE-157 reprendra les mêmes phrases.

## Questions
1. **(C) `propre` dans `OrigineSeuil`**, ou nommer la générique comme origine quand la valeur est héritée ? Recommandé : `propre`. L'autre voie perdrait la banque retenue et changerait le sens d'un champ servi.
2. **(C) `provenances` calculées par le service**, ou par l'écran à partir des différences de chaque version ? Recommandé : le service, il a déjà toutes les versions en main.
3. **(C) `versions[].aRelire`** : le retirer du service dans cette story ? Recommandé : non, dans une petite PR après la fusion de l'écran, seul lecteur connu.
4. **(C) Source de la 1.0** : la console affiche « FE-140 » et « [ASSUMPTION] ». Recommandé : récrire ce texte dans le code (« Valeurs de départ préparées par Prospera, à faire relire par une banque »), contenu inchangé ; un test (`exigences.spec.ts:165`) est à accorder.
5. **(B)** Rien à coder : le BFF rend la réponse telle quelle (`proxy.service.ts`). Recommandé : le confirmer, et un essai qui garde `provenances`.
6. à 8. **Arbitrés par Fable le 25/12/2026, par délégation de l'utilisateur :** « Repère général de Prospera », sans « UEMOA » (vaut aussi pour AP-50, a : phrases à amender) ; la relecture d'une banque confirme sa liste de pièces, pas ses repères ; « 2 repères deviennent plus exigeants » = story à part, après la 1.0. **Avant le premier cabinet réel**, un professionnel (banquier ou expert-comptable) relit les valeurs de départ : personne à choisir par l'utilisateur.

## Précisions de C (fiche approuvée le 25/12 ; questions 1 à 4 : les recommandations)
- **a.** `provenances` ne se déduit PAS de `differences()` (une banque ajoutée avec ses valeurs n'y donne qu'une ligne `banques.CODE`) : comparer les valeurs d'une version à celles de la précédente. Essai : banque ajoutée en 1.1 avec une décote propre.
- **b.** Chaque ligne porte aussi `dateEffet`. Valeur en vigueur : dire la date d'EFFET ; version programmée : « à partir du … ». Pas « publiée le … » seul.
- **c.** Les provenances de `enVigueur` s'arrêtent à cette version : une 1.2 programmée n'y paraît jamais (essai). Brouillon : partir de sa version `depuis`.
- **d.** À égalité, l'origine reste celle de la PREMIÈRE banque (R6), même si la suivante a fixé la même valeur : ce n'est pas un défaut.
- **Source de la 1.0** : récrire aussi `publieePar` (« Équipe financement (version 1, livrée avec bilan-service) »). `[ASSUMPTION]` reste dans le commentaire du fichier, jamais à l'écran. Rien en base.
- **Seuils en dur** (« À corriger à la source ») : corrigés dans **#166**, pas ici. 1357 y ajoute seulement l'origine.
- **Maquette du cabinet** : écrite par A à partir de `docs/fe-142-dossier` (#1837, 6dabbd6e) ; C ouvre les captures à 1280 et 360 et valide AVANT les écrans.

## Maquettes (25/12/2026)
**Cabinet** : `prototypes/prospera-prototype.html`, onglet Financement, banc d'essai « STORY-1357 » ; contrôle `window.__fin1357.verifier()`. **Console** : `docs/mockups/ap-02-organisations.html` de `frontend-admin-panel` ; contrôle `window.__ap50.verifier()`.

Ce que les maquettes ont dû décider (à relire par C sur les captures) :
- **D-1357-M1** : première version, « Source : … » reste, puisqu'elle n'a rien changé.
- **D-1357-M2** : une banque, deux bornes d'apport d'origines différentes : « Repère pour BOA Togo : un apport de 25 % (propre à BOA Togo) à 30 % du coût (repère général de Prospera). »
- **D-1357-M3** : taux d'assurance différents : une phrase par banque, « BOA Togo : assurance estimée à 0,35 % du montant par an, le taux que Prospera retient pour cette banque. »
- **D-1357-M4** : origine inconnue du taux ou de la marge : « Taux proposé : 12 %. Son origine n'a pas pu être lue. »
- **D-1357-M5** : plusieurs banques, version d'une seule introuvable : la phrase est précédée du nom de cette banque, avec « Aller aux banques ».
- **D-1357-M6** : « L'apport actuel (20 %) est en dessous. » se dit dès que l'apport passe sous le repère retenu, pour toute société (la maquette ne le disait que pour une jeune société).
- **D-1357-M7** : console, `publieePar` de la 1.0 = « Équipe Prospera ».

## Au téléphone (demandé par C sur les captures, 25/12/2026)
Aucune valeur ne se cache à droite. L'écran et la maquette suivent la même règle :
- **Indicateurs de dette** : sous 1024 px, une fiche par indicateur, l'année devant chaque valeur (`financement-chiffres.tsx` a aujourd'hui `min-w-[36rem]` : 2027 et 2028 y sont cachés à 360). Le tableau du scénario prudent suit la même règle.
- **Garanties** : sous 1280 px, une fiche par garantie, comme l'écran déjà écrit.
- **Comparer les offres**, « Montant soutenable » et « Un différé de 6 mois » : sous 640 px, le libellé de la ligne au-dessus, les colonnes côte à côte.
- Un long bouton passe à la ligne ; une étiquette (« Obligatoires ») passe sous son titre au lieu de le recouvrir.
- **Console** : la source se lit en entier, sans « Lire la suite » ; une source qui finit déjà par un point n'en reçoit pas un second ; « Les valeurs de départ de Prospera restent à confirmer par une banque. »
