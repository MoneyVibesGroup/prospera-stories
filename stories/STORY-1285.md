# STORY-1285 : La lettre adaptée pour un client — les clauses d'une mission ajoutées, retirées ou réécrites sans toucher au modèle du cabinet

Status: à planifier (lot 10) — fiche écrite le 2026-12-16 par une sous-session du groupe C, **avant le code**, sur la
demande de D du 16/12 (`coordination/recherche-lettre-de-mission-2026-12-16.md` § 5.3, « à numéroter par C ») et les
arbitrages du PO du 16/12 (Fable, reçus de D).

**Épic :** EPIC-268 (`epics-services-cabinet-2026-11-18.md`, lot M1). **Points :** 8. **Rempart :** P5. **Lot :** 10
(à planifier).
**Dépôt :** `prospera-cabinet-service` (module `missions`).
**Dépend de :** STORY-1089 (lettre, modèle du cabinet, lettre figée), STORY-1266 (modèle de base publié par la console).
**Voisine :** STORY-1286 (le modèle de base 2027.1 à variantes par famille), qui porte le contenu de la 2027.1 (variantes,
annexes A et B, clause `mandat-registre-donateurs`) ; cette story-ci porte le mécanisme des adaptations et des
protections, valable pour la 2026.1 comme pour la 2027.1.
**Débloque :** FE-144 amendée le 16/12 (étape « Lettre » du composeur).

**Sources :** note de D du 16/12 (§ 5.1 → 5.4, § 7) ; choix 2, 3, 4, 6, 7 et 8 de Fable (journal de C et note, section
« Arbitrages PO du 16/12 (Fable) ») ; STORY-1089 (D-1089-9, D-1089-11, D-1089-23), STORY-1266 (D-1266-8, D-1266-11).

## Pourquoi

Un cabinet a un modèle par défaut (sa copie du modèle de base) mais chaque client a ses particularités : une clause de
reprise de dossier, une durée différente, une vigilance adaptée. Aujourd'hui la lettre se rend depuis le modèle du cabinet
et les données de la mission, sans moyen d'adapter une clause pour un seul client. Le cabinet doit pouvoir le faire, sans
toucher à son modèle, en voyant ce qui est adapté et pourquoi, et sans pouvoir retirer ce que la norme exige.

## Décisions retenues (arbitrages du PO du 16/12 et défauts contestables)

- **D-1285-1 — Trois niveaux, un seul sens** : base Money Vibes → modèle du cabinet → adaptations de la mission. Le niveau
  inférieur ne modifie jamais le niveau supérieur. Les adaptations sont stockées avec la mission (version courante de la
  lettre), jamais dans le modèle du cabinet.
- **D-1285-2 — Les gestes** : réécrire une clause (obligatoire comprise), retirer une clause facultative ou ajoutée,
  ajouter une clause (après une clause existante), revenir au modèle pour une clause. Mission en `BROUILLON` seulement.
- **D-1285-3 — Segment verrouillé (choix 2 de Fable)** : une clause peut porter un ou plusieurs **segments verrouillés**
  (`segments[].verrou`). Toute réécriture qui change ou retire un segment verrouillé est refusée par **422
  `LETTRE_PIED_VERROUILLE`**, qui nomme le segment ; le reste de la clause se réécrit. La 2027.1 verrouille, dans `nature`,
  le segment « ni un audit, ni un examen limité » (STORY-1286) ; la clause `vigilance` reste **obligatoire et
  réécrivable**. La règle vaut aussi pour le modèle du cabinet et pour la publication par la console (règle commune
  `verifierModeleDuCabinet`).
- **D-1285-4 — Motif (choix 4 de Fable, confirmé par l'utilisateur le 16/12, relayé par D)** : le motif est facultatif
  (0 à 300 caractères), **sauf pour la réécriture d'une clause obligatoire** : requis, 10 à 300 caractères, sinon **422
  `LETTRE_MOTIF_REQUIS`**.
- **D-1285-5 — Aucune marque dans le PDF (choix 3 de Fable)** : ni l'aperçu (`X-Lettre-Etat: APERCU`) ni la lettre figée
  ne portent de marque « adaptée » ; la marque vit à l'écran (`adaptation` sur chaque clause) et dans l'historique de la
  mission. Un test le vérifie.
- **D-1285-6 — Avenant (choix 7 de Fable)** : un avenant part du modèle du cabinet en vigueur ; les adaptations de la
  version précédente du même client arrivent en **`proposees`**, non appliquées. **Une route de confirmation par clause** ;
  rien n'est confirmé d'office, aucune route « tout reprendre ». Défaut : une proposition peut aussi être écartée, clause
  par clause ; à l'envoi, une proposition ni confirmée ni écartée tombe et l'historique la garde « non reprise ».
- **D-1285-7 — Clauses obligatoires réécrivables, jamais retirables** : c'est le cas des annexes A et B de la 2027.1
  (choix 6 de Fable, contenu en STORY-1286) comme de toute clause obligatoire.
- **D-1285-8 — Clause réservée à une famille de client (choix 8 de Fable)** : une clause du modèle peut porter
  `pourFamilleClient` (ex. `EBNL`) ; elle n'est proposée, à l'ajout comme à la composition, qu'aux missions dont le
  dossier est de cette famille ; ajoutée ailleurs ⇒ 422 `LETTRE_CLAUSE_NON_APPLICABLE`. Le contenu de la clause
  `mandat-registre-donateurs` relève de STORY-1286.
- **D-1285-9 — Trace** : chaque adaptation garde `par`, `le`, `nature` (`AJOUTEE`, `RETIREE`, `REECRITE`), `motif`,
  `origine` (`HUMAIN` ou `ASSISTANT`, avec `sources[]`). À l'envoi, les adaptations se figent avec la lettre
  (D-1089-23) ; l'historique de la mission les montre.
- **D-1285-10 — L'assistant** : le service ne l'appelle pas ; une adaptation d'origine `ASSISTANT` exige `sources[]` (au
  moins une entrée, ou « sans source » par phrase). Aucune clause ne dit qu'un agent IA agit seul (choix 1 de Fable) :
  l'assistant propose, un humain fait entrer le texte.

## Critères d'acceptation

1. **Lecture** : `GET …/missions/{id}/lettre/clauses` rend les clauses de la lettre de la mission : celles du modèle du
   cabinet (version citée), et pour chacune `adaptation` (`null` ou `{ nature, texte?, par, le, motif?, origine,
   sources? }`), `obligatoire`, `segments[].verrou`, et les propositions d'avenant (`proposee`).
2. **Gestes** : `PUT …/lettre/clauses/{cle}` (réécrire), `POST …/lettre/clauses` (ajouter, `apres`),
   `DELETE …/lettre/clauses/{cle}` (retirer une facultative ou une ajoutée), `POST …/lettre/clauses/{cle}/retour-au-modele` ;
   droit `missions:mission:preparer` (D-1089-5) ; mission hors `BROUILLON` ⇒ 409 `MISSION_NON_MODIFIABLE`.
3. **Refus nommés**, identiques au modèle du cabinet : 422 `LETTRE_PIED_VERROUILLE` (pied, clause ou **segment**
  verrouillé, segment nommé), `LETTRE_CLAUSE_OBLIGATOIRE` (retrait ou texte vide), `LETTRE_VARIABLE_MANQUANTE`,
  `LETTRE_VARIABLE_INCONNUE` ; neufs : `LETTRE_MOTIF_REQUIS` (clause obligatoire réécrite sans motif de 10 à 300
  caractères), `LETTRE_CLAUSE_NON_APPLICABLE` (clause réservée à une autre famille de client).
4. **Segment verrouillé** : dans `nature` (2027.1), réécrire tout sauf « ni un audit, ni un examen limité » passe ;
   changer ou retirer ce segment ⇒ 422 `LETTRE_PIED_VERROUILLE` ; `vigilance` réécrite avec motif passe, retirée ⇒
   `LETTRE_CLAUSE_OBLIGATOIRE`. Même refus au `PUT /cabinet/modele-lettre` et à la publication de la console.
5. **Modèle intact** : le modèle du cabinet n'est jamais modifié par ces routes : contenu et révision identiques avant et
   après (test).
6. **Rendu** : l'aperçu et la lettre figée à l'envoi se rendent depuis le modèle **plus** les adaptations ; la lettre
   figée garde les adaptations et cite la version du modèle du cabinet et celle de la base. **Aucune marque « adaptée »
   dans le PDF**, ni à l'aperçu ni dans la version figée (test sur le texte extrait des deux PDF).
7. **Changement de modèle** : `GET …/missions/{id}` porte `lettre.nbAdaptations` et `lettre.modeleAChange` ;
   `POST …/lettre/recomposer` reprend les adaptations dont la clause existe et marque les autres `aRevoir`.
8. **Avenant** : `POST …/avenants` rend les adaptations de la version précédente en `proposees`, non appliquées ;
   `POST …/lettre/clauses/{cle}/proposition/confirmation` en applique une seule ; `…/proposition/ecart` l'écarte ; aucune
   route n'applique tout ; à l'envoi, les propositions restantes tombent, gardées « non reprises » à l'historique.
9. **Famille de client** : la clause `pourFamilleClient: EBNL` est proposée à la mission d'un dossier EBNL, absente des
   clauses proposées ailleurs ; l'ajouter à une SARL ⇒ `LETTRE_CLAUSE_NON_APPLICABLE`.
10. **Assistant** : `origine: ASSISTANT` sans `sources[]` ⇒ 422 `LETTRE_SOURCES_MANQUANTES`.
11. **Preuves** : unitaires (domaine pur : application des adaptations, segments, refus, recomposition, propositions),
    e2e sur MongoDB réel, mutations sur l'application des adaptations et le contrôle des segments ; OpenAPI à jour.

## Contrat (à annoncer avant le code, journal de C « ⚠ Contrats »)

Routes neuves sous `/api/v1/cabinet/missions/{id}/lettre/…` (AC-1, 2, 7, 8) ; champs neufs `lettre.nbAdaptations`,
`lettre.modeleAChange` ; `segments[].verrou` et `pourFamilleClient` dans la forme d'une clause (modèle du cabinet et
console) ; refus neufs `LETTRE_MOTIF_REQUIS`, `LETTRE_CLAUSE_NON_APPLICABLE`, `LETTRE_SOURCES_MANQUANTES`. Manifeste
`missions` : version mineure. **→ B** : recopie du manifeste ; **→ A** : AP-52 lit `segments[].verrou` et
`pourFamilleClient`.

## Hors périmètre

Le contenu de la 2027.1 (variantes, annexes, clause du mandat, nouvelles informations : STORY-1286) ; l'écran (FE-144
amendée) ; l'assistant lui-même (FE-190, STORY-1272) ; l'alerte d'un cabinet dont la copie cite une base plus ancienne
(AP-52, écart 7) ; la pièce « mandat du registre des donateurs » (story SYCEBNL de C, bilan-service, lot après 1234).

## Preuves attendues

Specs du domaine (adaptations, segments, motif, propositions, famille de client), du magasin, du service, du contrôleur
(vrais gardes) ; e2e sur MongoDB réel (Docker, sous verrou) ; texte des PDF sans marque ; lint, `tsc`, build, suites
unitaires entières ; OpenAPI régénéré.
