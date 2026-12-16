# STORY-1286 : Le modèle de base 2027.1 à variantes par famille de mission — la lettre prend les variantes des prestations de la mission

Status: à planifier (lot 10) — fiche écrite le 2026-12-16 par une sous-session du groupe C, **avant le code**, sur la
demande de D du 16/12 (`coordination/recherche-lettre-de-mission-2026-12-16.md` § 4 et § 5.3 AC-9) et les arbitrages du
PO du 16/12 (Fable, choix 5 : une story à part).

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

`famille` sur la prestation du catalogue ; `variantes` dans la forme d'une clause (console et modèle du cabinet) ;
informations neuves ; refus neuf `LETTRE_AUCUNE_FAMILLE`. Manifeste `missions` : version mineure. **→ B** : recopie du
manifeste. **→ A** : AP-52 édite les variantes par famille et marque les segments verrouillés.

## Hors périmètre

La relecture par l'expert-comptable (l'utilisateur) ; la publication de la 2027.1 (console, après relecture) ; la pièce
« mandat du registre des donateurs » (story SYCEBNL de C, bilan-service) ; l'écran (FE-144 amendée, AP-52) ; les
adaptations par client (STORY-1285).

## Preuves attendues

Specs du domaine (variantes, annexes, informations, clause réservée), du catalogue, de la console ; e2e sur MongoDB réel
(Docker, sous verrou) ; non-régression des empreintes 2026.1 ; lint, `tsc`, build, suites unitaires entières ; OpenAPI
régénéré.
