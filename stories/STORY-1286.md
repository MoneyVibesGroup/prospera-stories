# STORY-1286 : Le modèle de base 2027.1 à variantes par famille de mission — la lettre prend les variantes des prestations de la mission

Status: done (2026-12-20 ; intégrée par le poste 1 : `prospera-cabinet-service` **#17** → `dev` `46fbd80` ; la **2027.1 n'est pas publiée** : elle attend la relecture d'un expert-comptable inscrit) — fiche écrite le 2026-12-16 par une sous-session du groupe C, **avant le code**, sur la
demande de D du 16/12 (`coordination/recherche-lettre-de-mission-2026-12-16.md` § 4 et § 5.3 AC-9) et les arbitrages du
PO du 16/12 (Fable, choix 5 : une story à part) ; complétée le 2026-12-18 par le **poste 2** (règle §1.11 de
`REGLES-DES-GROUPES.md`) juste avant le code : « Existant relu », D-1286-9 → 27, questions au PO, contrat corrigé. Codée sans
Docker, empilée sur la PR cabinet #16 (STORY-1285), rendue en `code` (PR #17 non fusionnée) pour le groupe C du poste 1.

**Épic :** EPIC-268 (`epics-services-cabinet-2026-11-18.md`, lot M1). **Points :** 5. **Rempart :** P5. **Lot :** 10
(à planifier).
**Dépôt :** `prospera-cabinet-service` (module `missions`, module `modele-de-base` de STORY-1266).
**Dépend de :** STORY-1266 (publication par la console), STORY-1089 (catalogue, lettre) ; STORY-1285 pour les segments
verrouillés et les clauses réservées à une famille de client (`segments[].verrou`, `pourFamilleClient`).
**Ordre imposé :** **livrée AVANT la publication de la 2027.1** : la clause `travaux` n'existe que par ses variantes, la
2027.1 ne peut pas se publier sans cette story. **La publication attend aussi la relecture** de la 2027.1, des annexes A
et B et des points [D] de la note par un **expert-comptable inscrit au Tableau de l'ONECCA-Togo** (« relu par … le … »,
D-1266-10).
**Débloque :** la publication de la 2027.1 par la console (AP-52, A) ; Q-SC-2 « répondue » au PRD.

**Sources :** note de D du 16/12 (§ 1.3 le modèle réel retenu, Guide pratique OHADA Tome 2 ; § 4 la proposition 2027.1 ;
§ 4.4 les informations) ; choix 1, 5, 6 et 8 de Fable (journal de C et note, « Arbitrages PO du 16/12 (Fable) »).

## Pourquoi

La note de D propose une 2027.1 sur le plan du Guide pratique OHADA (Tome 2, NP 2300) : 21 clauses et deux annexes, dont
`nature` et `travaux` dont le texte dépend de la famille de mission (tenue et présentation, social, fiscal, conseil).
Le modèle de 2026.1 n'a pas de variantes : une clause a un seul texte. Sans cette story, la 2027.1 ne peut ni se saisir
à la console ni se rendre pour une mission.

## Décisions retenues (arbitrages du PO du 16/12 et défauts contestables)

- **D-1286-1 — Plan (choix 1 de Fable)** : le plan du Guide OHADA Tome 2 est confirmé pour la 2027.1. La publication
  attend la relecture par un expert-comptable inscrit. **Aucune clause ne dit qu'un agent IA agit seul.**
- **D-1286-2 — Familles** : `TENUE_PRESENTATION`, `SOCIAL`, `FISCAL`, `CONSEIL` ; champ `famille` (facultatif) sur chaque
  prestation du catalogue (complète D-1089-7). Une prestation sans famille n'apporte aucune variante.
- **D-1286-3 — Variantes** : une clause porte un texte commun, des `variantes{famille → segments}`, ou les deux. La lettre
  d'une mission prend les variantes des familles de ses lignes, dans l'ordre des familles ci-dessus. Une clause sans
  texte commun ni variante retenue ⇒ 422 `LETTRE_AUCUNE_FAMILLE` (« Choisissez au moins une prestation rattachée à une
  famille de mission »).
- **D-1286-4 — Segment verrouillé de `nature`** : dans la variante `TENUE_PRESENTATION`, le segment « ni un audit, ni un
  examen limité » porte `verrou` (mécanisme de STORY-1285, refus 422 `LETTRE_PIED_VERROUILLE` sur ce segment seulement).
  `vigilance` reste obligatoire et réécrivable.
- **D-1286-5 — Annexes A et B (choix 6 de Fable)** : `annexe-conditions` et `annexe-repartition`, **obligatoires,
  réécrivables, non retirables**, présentes à l'étape « Lettre » du composeur. L'annexe B est **préremplie depuis les
  prestations de la mission** : l'information `repartition` est calculée par famille (lignes « tâche · client · cabinet »
  des familles retenues) et se réécrit comme une clause.
- **D-1286-6 — Mandat du registre des donateurs (choix 8 de Fable)** : le mandat reste une **pièce à part** (story
  SYCEBNL de C, bilan-service, lot après 1234 ; rien à coder ici sur la pièce). La 2027.1 gagne une clause **facultative**
  `mandat-registre-donateurs`, `pourFamilleClient: EBNL`, avec une pastille **obligatoire** `mandat.reference`
  (« référence du mandat ») et l'information `mandat.date`. L'empreinte de la lettre prend la référence et la date de la
  pièce. **Révoquer ou renouveler le mandat n'impose pas d'avenant.** Défaut : tant que la pièce n'existe pas au service,
  la référence et la date se saisissent à l'étape « Lettre ».
- **D-1286-7 — Informations neuves** (note § 4.4) connues du service, avec leur source ; obligatoires en plus des sept de
  D-1089-9 : `cabinet.inscription`, `referentiel`, `lettre.date`, `mission.preavis` ; `mandat.reference` obligatoire dans
  sa clause.
- **D-1286-8 — Le texte** : la 2027.1 se saisit à la console (AP-52) depuis le texte [R] de la note ; elle n'est pas
  écrite dans le code (la 2026.1 y reste, D-1266-4). Le pied devient « Lettre établie avec Prospera · modèle … » (note § 3).

## Existant relu (18/12, sur `MNV-1285`, tête `cba4d7d`)

- **`domaine/modele-lettre.ts`** : `Clause { k, nom, titre, segs, pourFamilleClient? }`, `Segment` (texte avec `verrou?` ou
  information), `INFORMATIONS` (20, liste fermée), `INFORMATIONS_OBLIGATOIRES` (sept), `rattacherALaBase`,
  `verifierModeleDuCabinet` (règle commune : cabinet, console, mission), `segmentsVerrouilles(clause)`, `clausesDe`,
  `rendreClauses`. **Aucune notion de variante ni de famille de mission.**
- **`domaine/lettre-adaptee.ts`** (1285) : `clausesApplicables`, `clausesARendre(modele, adaptations, famille)`, `refusDeLaLettre`
  (règle commune sur la lettre de la mission, base filtrée par `baseDeVerification`), `recomposer`, gestes. Une réécriture
  garde ses `segs` complets.
- **`missions.service.ts`** `preparerLettre` : poste unique où naît la liste des clauses (aperçu, envoi) ; la lettre figée
  garde `clauses` et `donnees` (la signature re-rend depuis cette source : toute valeur neuve doit être dans `donnees`).
  `lettre-adaptee.service.ts` `contexte()` : `modele.clauses`, `base`, `familleDe(typeEntite)`.
- **Ligne de mission** : copie du catalogue à la composition (`champsDe`), sans famille. **Prestation** : sans famille.
  **Identité du cabinet** : `nom, adresse, nif, rccm` (pas d'inscription). **Modèle de base** : `ModeleDeBaseLu`, la console
  (`modele-de-base.domaine.ts` `clausesRecues`) recopie champ à champ : une variante serait silencieusement perdue.
- Le test de 1285 « sans adaptation ni clause réservée, rendu identique » (`missions-lettre-adaptee.spec.ts`) doit rester vert.

## Décisions du poste 2 (18/12, défauts contestables : voir « Questions au PO »)

- **D-1286-9 — Où se développent les variantes** : nouveau `domaine/variantes.ts`, fonctions pures. `developperClauses(clauses,
  familles)` produit, pour une mission, des clauses **sans variantes** : texte commun, puis la variante de chaque famille
  retenue (dans l'ordre `TENUE_PRESENTATION`, `SOCIAL`, `FISCAL`, `CONSEIL`), séparées par un saut de ligne. Le modèle du
  cabinet **et** la base sont développés **avant** `clausesARendre` et la règle commune : les gestes de 1285 travaillent sur
  des `segs` à plat. Une réécriture garde ses `segs` : si les prestations changent ensuite, la clause adaptée ne suit pas ;
  `modeleAChange` passe à vrai (D-1286-18) et la règle rejouée à l'envoi refuse un segment verrouillé perdu.
- **D-1286-10 — La famille d'une ligne** : copiée du catalogue à la composition (`lignes[].famille`), comme le prix ; une
  ligne sans famille (missions d'avant, prestation sans famille) n'apporte aucune variante ; l'avenant reprend les lignes.
  `PrestationDto.famille` : une des quatre, absente pour la retirer ; la vue du catalogue la rend.
- **D-1286-11 — `LETTRE_AUCUNE_FAMILLE`** (422, « Choisissez au moins une prestation rattachée à une famille de mission ») :
  une clause sans texte commun dont aucune variante n'est retenue. Refusé à la composition et à la modification de la mission
  (si le modèle en vigueur a une telle clause), à l'aperçu, à l'envoi et à la lecture des clauses.
- **D-1286-12 — Variantes dans la règle commune** (`verifierModeleDuCabinet`) : les familles d'une clause sont connues
  (sinon 422 `LETTRE_CLAUSE_INVALIDE`) ; les informations, longueurs et segments verrouillés des variantes se vérifient comme
  ceux du texte commun ; **un segment verrouillé d'une variante de la base se retrouve dans la même variante du modèle
  adapté** (`LETTRE_PIED_VERROUILLE`, qui nomme famille et segment) ; une clause obligatoire à variantes n'est pas « vide »
  tant qu'une variante a du texte ; `rattacherALaBase` scelle aussi les segments des variantes.
- **D-1286-13 — Obligatoires par la base** : `INFORMATIONS_OBLIGATOIRES` (sept) reste ; s'y ajoutent, pour la lettre, celles de
  `cabinet.inscription`, `referentiel`, `lettre.date`, `mission.preavis` **que la base porte dans ses clauses**. La 2026.1 n'en
  porte aucune : sa règle est inchangée (AC-8). La 2027.1, saisie à la console, les porte (note § 4.3).
- **D-1286-14 — Informations connues** : toute la table du § 4.4 de la note rejoint `INFORMATIONS` (sinon la console refuse le
  texte [R] : `LETTRE_VARIABLE_INCONNUE`). Valeurs portées par le service : `cabinet.inscription` (identité du cabinet,
  nouveau champ facultatif), `referentiel` (dérivé du `typeEntite` : EBNL → « le SYCEBNL », sinon « le SYSCOHADA révisé »),
  `lettre.date` (jour d'envoi, figé dans `donnees` ; aperçu : aujourd'hui), `mission.preavis` (mois, champ de la mission,
  défaut 3), `mandat.reference` et `mandat.date` (D-1286-16), `repartition` (D-1286-17), `rapport.forme` (déduite de la
  famille). **Les autres informations du § 4.4** (`cabinet.ville`, `client.forme`, `client.rccm`, `exercice.cloture`…) sont
  connues mais **le service n'en détient pas encore la source** (fiche client, KYC, fiscal) : elles se rendent « … » jusqu'aux
  stories de projection ; l'écran les montre à compléter (réécriture de la clause).
- **D-1286-15 — Pastille obligatoire dans sa clause** : table `INFORMATIONS_PAR_CLAUSE` (clé de clause → informations) ;
  `mandat-registre-donateurs` exige `mandat.reference`. Vérifiée par la règle commune quand la clause est présente
  (`LETTRE_VARIABLE_MANQUANTE`, qui nomme clause et information). Aucun champ neuf chez la console.
- **D-1286-16 — Mandat du registre des donateurs** : en attendant la pièce (bilan-service), la mission porte `mandat`
  `{ reference, date? }` (champ facultatif du corps de la mission, reprise à l'avenant) ; `mandat.reference` et `mandat.date`
  se rendent depuis `donnees` (figées à l'envoi : l'empreinte de la lettre change si l'un des deux change, puisque la
  référence et la date sont dans le texte). **Envoi** refusé en 422 `LETTRE_VARIABLE_MANQUANTE` si la lettre porte la clause et
  que la référence manque ; l'aperçu rend « … ». Révoquer le mandat : aucun lien avec le service, donc aucun avenant.
  `mandat-registre-donateurs` porte `pourFamilleClient: EBNL` (mécanisme de 1285) : rien d'autre à coder.
- **D-1286-17 — Annexe B préremplie** : `repartition` = une ligne par tâche des familles retenues, « tâche — client : [ ] ·
  cabinet : [ ] » ; le cabinet coche en réécrivant la clause (annexe B, obligatoire, réécrivable). Les tâches de
  `TENUE_PRESENTATION` sont celles de la note § 4.3 (classement et envoi des pièces ; saisie ; rapprochements bancaires ;
  inventaire physique des stocks ; écritures d'inventaire ; états financiers ; liasse) ; celles de `SOCIAL`, `FISCAL` et
  `CONSEIL` sont tirées des variantes de `nature` et `travaux` de la note, **à valider par un expert-comptable**. Sans famille
  retenue : une ligne « à compléter ».
- **D-1286-18 — `modeleAChange` suit aussi les familles** : `modeleCompose` garde les familles de la composition ; si les
  prestations de la mission ont changé depuis, le brouillon le dit (le texte adapté ne suit pas).
- **D-1286-19 — Identité du cabinet** : `identite.inscription` (facultatif, 0 à 60 caractères) ; si la lettre rendue porte
  `cabinet.inscription` et que l'inscription manque, l'envoi est refusé en `IDENTITE_DU_CABINET_INCOMPLETE` (comme pour
  `nif` ou `rccm`).
- **D-1286-20 — Aucune clause n'est écrite dans le code** : la 2027.1 reste à saisir à la console (D-1286-8). Les tests
  portent une **2027.1 d'essai** reprise mot pour mot de la note (§ 4.3 [R]) ; le texte des annexes A et B (« à écrire avec
  l'expert-comptable relecteur ») est marqué **« à valider par un expert-comptable »** dans la fixture, jamais inventé.
- **D-1286-21 — Manifeste `missions` 0.10.0** (la forme visible change : `famille`, `mandat`, `preavisMois`, `variantes`,
  `inscription`, refus neuf). → B : recopie.
- **D-1286-22 — Ordre de composition** : variantes développées, puis clauses réservées (famille de client), puis
  adaptations ; la règle commune se rejoue sur le résultat.
- **D-1286-23 — Hors code** : le texte des annexes, la relecture, la publication, l'écran. L'OpenAPI se génère au démarrage.
- **D-1286-25 — La console déclare l'obligation** (`ClauseDto.oblig`, console seule) : la 2027.1 ne pouvait pas rendre ses annexes A et B
  obligatoires (une clause ajoutée était toujours facultative, D-1266-8). L'obligation ne fait que croître d'une version à
  l'autre (la base la garde, la console l'ajoute) ; une clause déclarée obligatoire et vide : `LETTRE_CLAUSE_OBLIGATOIRE`. Le modèle du
  cabinet ignore `oblig` : il le reçoit de la base.
- **D-1286-26 — Le pied reformulé par la console** (D-1286-8) : le pied de la 2026.1 était intouchable même pour la console (D-1266-8) ;
  la 2027.1 le reformule (« Lettre établie avec Prospera… »). La console peut changer son texte tant qu'il reste verrouillé, en dernier et
  porte les mêmes informations (`modele.version`, `lettre.version`, `lettre.empreinte`) ; le cabinet, lui, ne le change toujours pas.
  Le cas « pied privé d'une information » reste refusé (`LETTRE_PIED_VERROUILLE`).
- **D-1286-27 — L'ordre des clauses de la 2027.1** : les annexes A et B précèdent le pied, qui reste la dernière clause (la note les
  liste après lui). Les informations obligatoires doivent se trouver dans le **texte commun** (une information qui n'est que dans une
  variante manquerait aux lettres des autres familles).
- **D-1286-24 — Sans régression** : toute clause sans `variantes` se rend comme avant ; le test de 1285 « rendu identique »
  et un test d'empreinte (même liste de clauses 2026.1 avant/après) le prouvent.

## Questions au PO (défaut appliqué, on avance)

- **Q-PO-1286-1** — Annexe B : qui fait quoi n'est pas inscrit d'avance (« client : [ ] · cabinet : [ ] ») ; le cabinet
  coche. **Défaut : oui**, aucune répartition proposée sans l'avis de l'expert-comptable relecteur.
- **Q-PO-1286-2** — Préavis de dénonciation : **défaut 3 mois**, modifiable par mission (`preavisMois`, 1 à 24).
- **Q-PO-1286-3** — Référentiel comptable dérivé du type d'entité (EBNL → SYCEBNL, sinon SYSCOHADA révisé), sans lecture du
  dossier comptable. **Défaut : oui.**
- **Q-PO-1286-4** — Les informations du § 4.4 sans source au service (fiche client, KYC, fiscal) se rendent « … » jusqu'à leur
  story de projection. **Défaut : oui** ; la 2027.1 reste « à relire » et n'est pas publiable sans elles pour un usage réel.
- **Q-PO-1286-5** — Le mandat se saisit sur la mission en attendant la pièce (D-1286-16). **Défaut : oui**, comme la fiche.
- **Q-PO-1286-6** — `{{mission.perimetre}}`, une des sept informations obligatoires, n'est employée par **aucune** clause du texte [R] de
  la note (§ 4.3) : la note la range en variante `CONSEIL`, mais une information obligatoire doit se trouver dans le texte commun. La 2027.1
  d'essai la place dans `ouverture`. **Défaut : oui** (à placer dans une clause commune à la saisie de la 2027.1 à la console).
- **Q-PO-1286-7 — ⚠ La console ne peut pas publier la 2027.1 telle que la note la dessine.** Le plan du Guide OHADA retire `objet` et
  `responsabilites`, obligatoires dans la 2026.1 : la règle de la console (D-1266-8) refuse de retirer une clause obligatoire
  (`LETTRE_CLAUSE_OBLIGATOIRE`). Non levé dans cette story (un retrait délibéré demande un champ de brouillon, une revue et un
  texte de différences). **Défaut : la 2027.1 garde les clés `objet` et `responsabilites`** (par exemple `objet` porte
  `{{mission.perimetre}}`, ce qui règle aussi Q-PO-1286-6) ; sinon, une story de plus : `retraits` explicites au brouillon.
- **Q-PO-1286-6 et Q-PO-1286-7 — tranchées par Fable le 20/12 : défaut CONFIRMÉ.** La 2027.1 garde `objet` et
  `responsabilites`, obligatoires ; pas de story `retraits` (à ouvrir seulement si le relecteur exige un vrai retrait).
  `objet` = le paragraphe d'ouverture du plan OHADA (M4 : termes, objectif, nature, limites), au rang 5, avec
  `{{mission.perimetre}}` et `{{mission.date_entretien}}` : la clé `ouverture` n'est pas créée. `responsabilites` = les
  responsabilités de la direction et du professionnel (M8, M9 : « Vous demeurez responsable… », diligence, éthique),
  sorties de `notre-mission`, qui garde normes, référentiel et usage prévu. Appliqué à la 2027.1 d'essai
  (`test/fixtures/modele-2027-1.ts`) et à la note (§ 4.2, § 4.3). **La publication reste bloquée** par la relecture d'un
  expert-comptable inscrit, faite sur le texte ainsi réparti. Point à vérifier à la saisie (« la console laisse-t-elle
  placer `objet` au rang 5 ? ») : **vérifié à l'intégration** sur la 2027.1 d'essai (spec de la console et e2e MongoDB :
  vérifiée et publiée dans la base du test après la 2026.1, `objet` au rang 5 ; sans `objet` ou `responsabilites` :
  `LETTRE_CLAUSE_OBLIGATOIRE`).

## Critères d'acceptation

1. **Catalogue** : une prestation porte `famille` (une des quatre ou absente) ; lue et écrite par les routes du catalogue.
2. **Variantes** : un brouillon de la console qui porte `variantes` sur `nature` et `travaux` se vérifie et se publie ;
   une famille inconnue ⇒ 422 `LETTRE_CLAUSE_INVALIDE`.
3. **Composition** : une mission « tenue + paie » rend `nature` et `travaux` avec les variantes `TENUE_PRESENTATION` puis
   `SOCIAL` ; une mission sans prestation rattachée à une famille ⇒ `LETTRE_AUCUNE_FAMILLE`.
4. **Segment** : le segment « ni un audit, ni un examen limité » se rend dans la lettre et ne se change pas (STORY-1285).
5. **Annexes** : A et B présentes dans toute lettre 2027.1 ; retirées ⇒ `LETTRE_CLAUSE_OBLIGATOIRE` ; B préremplie depuis
   les prestations (une ligne par tâche des familles retenues).
6. **Mandat** : la clause `mandat-registre-donateurs` est proposée à la mission d'un dossier EBNL seulement ; ajoutée
   sans `mandat.reference` ⇒ `LETTRE_VARIABLE_MANQUANTE` ; l'empreinte de la lettre change si la référence ou la date
   change ; une révocation du mandat ne crée pas d'avenant.
7. **Informations** : les informations neuves sont connues ; les quatre obligatoires manquantes ⇒
   `LETTRE_VARIABLE_MANQUANTE`.
8. **Sans régression** : un cabinet sur la 2026.1 (sans variantes) rend ses lettres à l'identique (empreintes des lettres
   existantes inchangées).
9. **Preuves** : unitaires (composition des variantes, annexes, clause réservée), e2e sur MongoDB réel, OpenAPI à jour.

## Contrat (à annoncer avant le code, journal de C « ⚠ Contrats »)

`famille` sur la prestation du catalogue (`PrestationDto`, vue) et sur les lignes d'une mission ; `variantes` dans la forme
d'une clause (`ClauseDto` : `variantes{ FAMILLE → segs[] }`, console et modèle du cabinet) ; `mandat { reference, date? }` et
`preavisMois` sur le corps d'une mission ; `identite.inscription` aux réglages ; informations neuves (liste fermée) ; refus neuf
`422 LETTRE_AUCUNE_FAMILLE` ; `LETTRE_VARIABLE_MANQUANTE` s'étend à la pastille d'une clause. Tout est additif. Manifeste
`missions` **0.10.0**. **→ B** : recopie du manifeste. **→ A** : AP-52 édite les variantes par famille et marque les segments
verrouillés ; FE-144 lit `famille`, `variantes`, la répartition préremplie.

## Hors périmètre

La relecture par l'expert-comptable (l'utilisateur) ; la publication de la 2027.1 (console, après relecture) ; la pièce
« mandat du registre des donateurs » (story SYCEBNL de C, bilan-service) ; l'écran (FE-144 amendée, AP-52) ; les
adaptations par client (STORY-1285).

## Preuves attendues

Specs du domaine (variantes, annexes, informations, clause réservée), du catalogue, de la console ; e2e sur MongoDB réel
(Docker, sous verrou) ; non-régression des empreintes 2026.1 ; lint, `tsc`, build, suites unitaires entières ; OpenAPI
régénéré.

## Livraison (poste 2)

- **PR de code** : `prospera-cabinet-service` **#17**, branche `MNV-1286`, base `MNV-1285`, tête `f939bdd`, **non fusionnée** (empilée sur
  #16, elle-même sur #15 ; à rebaser sur `dev` après #15 puis #16). Aucun défaut trouvé dans #16 (toujours ouverte, tête `cba4d7d`).
  Fichiers communs avec #15 et #16 : `missions.dto.ts`, `schemas.ts`, `modele-lettre.ts`, `modele-de-base.domaine.ts`,
  `missions.service.ts`, `lettre-adaptee.service.ts`, `invariants.spec.ts`, `missions.manifest.ts`, `ORIGINE.json`.
- **Manifeste** `missions` **0.10.0** (prospera-stories `207915c1`, sha256 `a26ffa75…`, copié à l'octet). → B : recopie. Aucune route, aucun
  droit, aucun fait neuf.
- **Prouvé sans Docker** : eslint `--max-warnings 0`, `tsc`, `nest build` ; `jest` entier 52 suites passées, 660 tests passés (5 ignorés,
  665). **11/11 mutations rouges sur l'assertion** : variante prise sans la famille, segment verrouillé de variante accepté, quatre
  obligatoires exigées pour la 2026.1, `oblig` de la console ignoré, pastille du mandat non exigée, `LETTRE_AUCUNE_FAMILLE` jamais levée,
  référence du mandat non exigée à l'envoi, inscription non exigée, modèle du cabinet modifié par le développement, annexe B non
  préremplie, date de la lettre non portée. Le test de 1285 « rendu identique » reste vert. La 2027.1 des tests est une **2027.1 d'essai**
  (`test/fixtures/modele-2027-1.ts`), jamais publiée.
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage Nest) ; **e2e MongoDB non écrit** (famille au catalogue, composition,
  lettre 2027.1, console ; patron `test/missions.e2e-spec.ts`) ; OpenAPI régénérée à l'exécution ; rebase après #15 et #16 ; la
  publication de la 2027.1 attend la relecture par un expert-comptable **et** la réponse à Q-PO-1286-7.
- **Pour A (AP-52, FE-144, portées par C)** : lire/écrire `variantes`, `oblig`, `famille` ; saisir `mandat`, `preavisMois`, `inscription`.

## Intégration (poste 1) — 2026-12-20

**Fusion :** `prospera-cabinet-service` **#17** en « Rebase and merge » → `dev` **`46fbd80`** (tête de branche testée
`cb90d00`, arbre identique). Rebase de `f939bdd` sur `dev` `af8b6d1` (#16 fusionnée) sans conflit : les commits de #15
(`a76400b`) et de #16 (`cba4d7d`) sont sautés, déjà sur `dev`. **La 2027.1 n'est pas publiée** (relecture d'un
expert-comptable inscrit).

**Défauts corrigés dans la PR** (le code du service n'a pas changé ; les tests étaient périmés par le contrat de 1286, jamais
joués sur le poste 2) :
- `modele-de-base-console.e2e-spec.ts` (e2e sans conteneur) attendait 20 informations : la liste fermée en compte 49.
  **Rouge sur la tête rebasée.**
- Sur un vrai MongoDB, **10 rouges** dans `missions.e2e-spec.ts` (l'identité des réglages porte `inscription: ''` ; 49
  informations) et `lettre-adaptee.e2e-spec.ts` (sa 2026.2 d'essai publiait une clause `mandat-registre-donateurs` sans
  `{{mandat.reference}}`, que D-1286-15 refuse). Tests mis au contrat ; scénario de 1285 inchangé.
- Q-PO-1286-7 (Fable, 20/12) appliquée à la 2027.1 d'essai, avec un test de la console (`objet` au rang 5, retraits
  refusés).
- L'e2e MongoDB (non écrit sur le poste 2) : `test/modele-2027-variantes.e2e-spec.ts`. La pile
  `scripts/recette/1286/pile-1286.yml` et le scénario `gate-1286.mjs`.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) :
- prettier, eslint, tsc et build : 0. Unitaires : 52 suites, **663** réussis, 5 sautés.
- **e2e sur vrai MongoDB en jeu de répliques : 11 suites, 89/89**, dont `modele-2027-variantes` 7/7 :
  - la famille au catalogue (écrite, relue, modifiée ; `AUDIT` refusée) ;
  - la console : la 2027.1 d'essai publiée dans la base du test (famille inconnue : `LETTRE_CLAUSE_INVALIDE` ; `objet` ou
    `responsabilites` retirés : `LETTRE_CLAUSE_OBLIGATOIRE`) ;
  - « tenue + paie » : `TENUE_PRESENTATION` puis `SOCIAL` dans `nature` et `travaux`, segment verrouillé, annexes A et B
    (B préremplie), préavis, référentiel ; `LETTRE_AUCUNE_FAMILLE` dès la composition ; gestes refusés ;
  - l'inscription exigée à l'envoi ; la clause du mandat (EBNL seul, référence exigée, figée dans la lettre, SYCEBNL).
- Images `verification` et `runtime` (Node 24). **`docker compose up`** du service (MongoDB rs, Kafka KRaft) : démarré,
  aucune `UnknownDependenciesException`.
- **Scénario `gate-1286` 18/18** sur le vrai service, derrière la vraie garde du module : famille au catalogue ; **sans
  régression sur la 2026.1** (mission sans famille, 10 clauses, envoi sans inscription) ; inscription aux réglages ; mandat
  d'un EBNL ; console (refus nommés, brouillon à variantes programmé et relu en base) ; **OpenAPI à l'exécution**
  (`famille`, `variantes`, `oblig`, `preavisMois`, `mandat`, `inscription`).

**Reste ouvert :** **→ B** : recopie du manifeste `missions` **0.10.0** (une seule, pour #16 et #17 ; journal de C).
**→ A/C** : AP-52 et FE-144 (variantes, `oblig`, `famille`, `mandat`, `preavisMois`, `inscription`). La publication de
la 2027.1 par la console, après relecture.
