# STORY-1285 : La lettre adaptée pour un client — les clauses d'une mission ajoutées, retirées ou réécrites sans toucher au modèle du cabinet

Status: done (2026-12-20 ; intégrée par le poste 1 : `prospera-cabinet-service` **#16** → `dev` `af8b6d1`) — fiche écrite le 2026-12-16 par une sous-session du groupe C, **avant le code**, sur la
demande de D du 16/12 (`coordination/recherche-lettre-de-mission-2026-12-16.md` § 5.3, « à numéroter par C ») et les
arbitrages du PO du 16/12 (Fable, reçus de D) ; complétée le 2026-12-17 par le **poste 2** (règle §1.11 de
`REGLES-DES-GROUPES.md`) juste avant le code : « Existant relu », décisions D-1285-11 → 26, questions au PO, contrat
corrigé, « Ce que 1286 doit savoir ». Codée sans Docker, rendue en `code` (PR non fusionnée) pour le groupe C du poste 1.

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

## Contrat (annoncé le 2026-12-17 dans « ⚠ Contrats » du journal de C, avant le code)

**Correction du 17/12** : les routes de la lettre vivent sous celles des missions, **portée du dossier** :
`/api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre/…` (et non `/api/v1/cabinet/missions/{id}/…`) ; la
forme d'une clause garde le nom `segs[]` du code (la fiche disait `segments[]`) : `segs[].verrou` pour un segment texte,
`pourFamilleClient` sur la clause. On ne renomme rien.

- **Neuves** (droit `missions:mission:consulter` pour la lecture, `missions:mission:preparer` pour tout geste) :
  `GET …/lettre/clauses` ; `PUT …/lettre/clauses/{cle}` ; `POST …/lettre/clauses` ; `DELETE …/lettre/clauses/{cle}` ;
  `POST …/lettre/clauses/{cle}/retour-au-modele` ; `POST …/lettre/recomposer` ; `POST
  …/lettre/clauses/{cle}/proposition/confirmation` ; `POST …/lettre/clauses/{cle}/proposition/ecart`.
- **Additifs** : `lettre` de la vue d'une mission porte `nbAdaptations` et `modeleAChange` (un brouillon porte maintenant
  `lettre`, réduite à ces deux champs) ; `historique[]` gagne `clause` et `motif` sur les gestes de la lettre ; la clause
  porte `segs[].verrou` et `pourFamilleClient` au modèle du cabinet (`GET|PUT /cabinet/modele-lettre`) et à la console
  (brouillon, versions) ; `DossierEnPortee` et la projection des dossiers gagnent `typeEntite`.
- **Refus** : neufs `LETTRE_MOTIF_REQUIS`, `LETTRE_CLAUSE_NON_APPLICABLE`, `LETTRE_SOURCES_MANQUANTES`,
  `LETTRE_CLAUSE_INTROUVABLE` (404), `LETTRE_PROPOSITION_INTROUVABLE` (404) ; réemployés `LETTRE_PIED_VERROUILLE` (étendu
  au segment et à la clause verrouillés), `LETTRE_CLAUSE_OBLIGATOIRE`, `LETTRE_VARIABLE_MANQUANTE`,
  `LETTRE_VARIABLE_INCONNUE`, `LETTRE_CLAUSE_INVALIDE`, `MISSION_NON_MODIFIABLE`, `CONFLIT_CONCURRENT`.
- Manifeste `missions` **0.9.0** (une lecture de plus : `GET …/lettre/clauses`), aucun droit neuf, aucun fait publié.
  **→ B** : recopie du manifeste au catalogue. **→ A** : AP-52 lit `segs[].verrou` et `pourFamilleClient` ; FE-144 amendée
  lit les routes ci-dessus.

## Existant relu (poste 2, 2026-12-17)

- **`domaine/modele-lettre.ts`** : une clause = `{ k, nom, titre, segs[] }`, un segment `{ t }` ou `{ v }` ; la base ajoute
  `oblig`, `verrou` (clause, le pied seul), `aide`. `verifierModeleDuCabinet(clauses, base)` est LA règle (informations
  connues, sept obligatoires, clauses obligatoires, pied inchangé et dernier, 1 à 30 clauses, clés uniques) ; elle sert au
  `PUT /cabinet/modele-lettre` et à la console (`verifierClausesDeBase`). Le pied est le seul `verrou` de la 2026.1 et la
  règle ne lit qu'**un** verrou. `rendreClauses` rend sans aucune marque ; `clausesDe(base)` copie les segments par
  `{ ...s }` (un `verrou` de segment survivrait), mais `ClauseDto/SegmentDto`, `ecrireModele` et `clausesRecues` de la
  console **recopient champ à champ** `{ t }` ou `{ v }` : un `verrou` ou un `pourFamilleClient` y serait perdu.
- **`ReglagesService.modeleEnVigueur`** rend les clauses du cabinet (adaptées, sinon la copie de la base en vigueur),
  `versionDeBase` et `version` (0 : jamais adapté) ; la base (`SourceDuModeleDeBase.enVigueur()`) n'est lue que par
  `lireModele` et `ecrireModele`.
- **`MissionsService`** : `preparerLettre` rend `clauses: modele.clauses` ; l'aperçu (brouillon) et l'envoi rendent
  par `rendreClauses` puis `rendrePdfLettre` ; l'envoi fige `LettreFigee` + `clauses` + `donnees` (D-1089-23) ; la
  signature rend depuis `lettre.clauses` : **une clause adaptée figée à l'envoi se retrouve donc à la signature sans autre
  geste**. `vueMission` (exportée, sync) n'a pas de `lettre` pour un brouillon. `avenant` copie lignes, durée, périmètre,
  responsable, signataire, client : aucune adaptation.
- **Le dossier** : la projection `socle_dossiers` ne garde ni `typeEntite` ni la famille ; `dossier.created|updated` v1 de
  dossier-service publie pourtant `typeEntite` (`ENTREPRISE`, `MICROFINANCE`, `ASSURANCE`, `EBNL`) sur tous les dossiers
  (+ `familleEbnl` hors sujet ici). Une clause réservée à `EBNL` se décide donc sur `typeEntite`.
- **Autres branches du dépôt** : `MNV-1089-canal|prospect|vue-lien`, `MNV-1090`, `MNV-1181 → 1183`, `MNV-1226` sont
  fusionnées ou mortes (non touchées). **Seule `MNV-1240` (#15, poste 2, non fusionnée)** chevauche : elle change
  `dto/missions.dto.ts`, `schemas/schemas.ts`, `missions.module.ts`, `socle/invariants.spec.ts`,
  `vendor/manifestes/missions.manifest.ts` et `ORIGINE.json`, que cette story change aussi.

## Décisions prises au code (poste 2, D-1285-11 → 26)

- **D-1285-11 — Base de branche : empilée sur #15.** `git diff --name-only origin/dev...origin/MNV-1240` montre six
  fichiers en commun avec ce que touche 1285 (`missions.dto.ts`, `schemas.ts`, `missions.module.ts`, `invariants.spec.ts`,
  `missions.manifest.ts`, `ORIGINE.json`) : la branche `MNV-1285` part de `origin/MNV-1240`, la PR a pour base `MNV-1240`
  (« à rebaser sur `dev` après #15 »). Intégration : #15 d'abord, puis rebase de #… sur `dev`.
- **D-1285-12 — Les routes** sont celles du « Contrat » corrigé ci-dessus ; la mission d'un **prospect** (portée de D) n'a
  aucune route de la lettre ici : `MissionsService` sait lire sa famille (aucune, donc pas de clause réservée) mais C ne
  l'expose pas (D-1089-29).
- **D-1285-13 — Le stockage est avec la mission** : `adaptations[]` (version courante, une par clé), `propositions[]`
  (avenant), `modeleCompose { versionModeleDuCabinet, versionModeleDeBase }` (posée à la composition, à l'avenant et à
  `recomposer` ; absente sur une mission d'avant la story : `modeleAChange` faux), `lettreRevision` (entier, garde de
  concurrence : un geste qui perd la course ⇒ 409 `CONFLIT_CONCURRENT`, un brouillon devenu envoyé ⇒ 409
  `MISSION_NON_MODIFIABLE`). L'envoi fige dans `lettre` : `adaptations`, `propositionsNonReprises` ; la signature rend depuis
  les clauses figées. Le modèle du cabinet n'est jamais lu en écriture par ces gestes.
- **D-1285-14 — La forme d'une adaptation** : `{ cle, nature, segs?, titre?, nom?, apres?, par, le, motif?, origine,
  sources?, aRevoir? }`. Réécrire = de nouveaux `segs` (texte et informations, comme une clause du modèle) et un `titre`
  facultatif ; ajouter = `{ cle, nom, titre, segs, apres }`. La vue d'une clause rend `segs` ET `texte` (informations entre
  accolades, `{client.nom}`), `modele` (le texte du modèle, pour « Voir l'écart »), `adaptation`, `obligatoire`,
  `verrouillee`, `retiree`. `par` est l'identifiant du membre, comme `historique[].par` ; le nom se résout à l'écran
  (« par Prénom Nom », règle AUTEUR-PARTOUT) comme pour tout l'historique de la mission.
- **D-1285-15 — La règle commune est étendue, pas dupliquée** : `verifierModeleDuCabinet` apprend (a) **toute** clause
  `verrou` de la base (présente, segments identiques) en plus du pied, qui reste dernier ; (b) **le segment verrouillé** :
  un `{ t, verrou: true }` de la base doit se retrouver tel quel (texte exact) dans la clause, sinon 422
  `LETTRE_PIED_VERROUILLE` qui nomme la clause et le segment ; une clause facultative dont un segment est verrouillé ne se
  retire pas non plus (même refus). Au `PUT /cabinet/modele-lettre` et à la console, le même contrôle s'applique (AC-4).
  Le flag `verrou` d'un segment est **re-posé depuis la base** par clé et texte (le cabinet ne le pose pas, la console
  le garde d'une version à l'autre) ; `pourFamilleClient` est re-posé depuis la base au `PUT` du cabinet, accepté tel quel
  à la console.
- **D-1285-16 — Base de vérification d'une mission** : les clauses de la base dont la clé est dans le modèle du cabinet. Un
  cabinet qui garde une copie plus ancienne (une obligation que sa copie n'a pas) ne bloque donc pas ses missions : l'écart
  de copie est l'écart 7 d'AP-52 (hors périmètre).
- **D-1285-17 — Famille de client** : la projection des dossiers garde `typeEntite` (facultatif, lu de
  `dossier.created|updated`) ; `DossierEnPortee.typeEntite` ; la famille est ce `typeEntite`. Absent (dossier projeté avant
  cette story, jusqu'à son prochain `dossier.updated`) : **inconnue, donc la clause réservée n'est pas proposée** (fermé).
  Une clause réservée à une autre famille est absente de `GET …/lettre/clauses` et du rendu ; `POST …/lettre/clauses` avec
  la clé d'une clause du modèle réservée à une autre famille ⇒ 422 `LETTRE_CLAUSE_NON_APPLICABLE`.
- **D-1285-18 — Les gestes, au détail** : une clé inconnue ⇒ 404 `LETTRE_CLAUSE_INTROUVABLE` ; réécrire une clause
  **ajoutée** garde sa nature `AJOUTEE` ; une réécriture **identique** au modèle vaut retour au modèle (aucune adaptation) ;
  retirer une clause **ajoutée** supprime son adaptation (les clauses ajoutées après elle prennent son `apres`) ; retirer
  une clause du modèle pose `RETIREE` ; `retour-au-modele` d'une clause sans adaptation est sans effet (200) et, sur une
  clause ajoutée, refusé (422 `LETTRE_CLAUSE_INVALIDE`, « retirez-la ») ; ajouter : clé neuve (`^[a-z][a-z0-9-]{0,39}$`,
  jamais celle d'une clause du modèle, retirée ou non), `nom` de 1 à 80, `titre` jusqu'à 80, `apres` une clause visible,
  jamais le pied (le pied reste dernier : 422 `LETTRE_PIED_VERROUILLE`).
- **D-1285-19 — L'ordre des contrôles** : clé ⇒ forme des segments ⇒ règle commune (verrou, obligatoire vide, informations)
  ⇒ motif ⇒ sources. Le motif n'est requis (10 à 300) que pour une **réécriture d'une clause obligatoire de la base** ;
  partout ailleurs 0 à 300 (au-delà : 422 `LETTRE_CLAUSE_INVALIDE`).
- **D-1285-20 — L'assistant** : `origine: ASSISTANT` exige `sources` (1 à 20 entrées de 1 à 300 caractères, ou la mention
  « sans source » par phrase) ⇒ sinon 422 `LETTRE_SOURCES_MANQUANTES` ; pour `HUMAIN`, `sources` n'est pas gardé. Le service
  n'appelle pas l'assistant.
- **D-1285-21 — Recomposer** : le modèle du cabinet en vigueur devient la référence (`modeleCompose` mise à jour) ; chaque
  adaptation est essayée **seule** contre ce modèle avec la règle commune : valide ⇒ reprise (`aRevoir` levé), sinon
  `aRevoir: true` avec `raisonARevoir` (code du refus ou `CLAUSE_ABSENTE`). Une adaptation `aRevoir` **n'est pas
  appliquée** au rendu, ne bloque pas l'envoi (défaut, Q-PO-1285-1) et reste à l'historique de la lettre figée. Le geste
  qui la traite (réécrire, retirer, retour au modèle sur la même clé) la remplace.
- **D-1285-22 — Avenant** : `POST …/avenants` pose `propositions[]` = les adaptations de la lettre signée précédente
  (`lettre.adaptations`, sans les `aRevoir`), non appliquées ; `modeleCompose` = le modèle en vigueur. `confirmation` rejoue
  le geste correspondant contre le modèle en vigueur avec les **mêmes refus** (`motif` du corps, facultatif, remplace celui de
  la proposition ; `par` = qui confirme, `origine` et `sources` repris) ; `ecart` l'écarte. Une clé sans proposition ⇒ 404
  `LETTRE_PROPOSITION_INTROUVABLE`. À l'envoi les propositions restantes tombent : `lettre.propositionsNonReprises` (clés)
  et une entrée `PROPOSITION_NON_REPRISE` par clé à l'historique. Aucune route « tout reprendre ».
- **D-1285-23 — L'historique** : chaque geste ajoute `{ le, par, geste, clause, motif? }` avec `geste` parmi `CLAUSE_REECRITE`,
  `CLAUSE_AJOUTEE`, `CLAUSE_RETIREE`, `CLAUSE_RETOUR_AU_MODELE`, `LETTRE_RECOMPOSEE`, `PROPOSITION_CONFIRMEE`,
  `PROPOSITION_ECARTEE`, `PROPOSITION_NON_REPRISE`.
- **D-1285-24 — Le rendu** : `preparerLettre` applique la famille puis les adaptations ; sans adaptation et sans clause
  réservée, la liste de clauses rendue est **la même** (test d'identité : les lettres sans adaptation gardent leurs
  empreintes, 1286 AC-8). À l'envoi, si la lettre porte des adaptations, la règle commune est rejouée sur l'ensemble (un
  modèle changé sous le brouillon ne laisse pas partir une lettre sans clause obligatoire). Aucune marque dans le texte
  rendu : un test regarde le texte des deux PDF.
- **D-1285-25 — `modeleAChange`** : vrai si le modèle du cabinet en vigueur a une `version` ou une `versionDeBase` différente
  de `modeleCompose`, pour un brouillon seulement (envoyée ou signée : faux, une lettre figée ne bouge pas).
- **D-1285-26 — Preuves du poste 2** : domaine pur et service en mémoire (unitaires), mutations sur la règle commune et les
  gestes ; l'e2e sur MongoDB réel est **écrit, non joué** (`test/lettre-adaptee.e2e-spec.ts`) ; l'OpenAPI se génère au
  démarrage (décorateurs et DTO typés), il n'y a pas de fichier `openapi.json` dans ce dépôt.

## Questions au PO (défaut appliqué, on avance)

- **Q-PO-1285-1** — Une lettre dont une adaptation est `aRevoir` peut-elle partir ? **Défaut : oui**, l'adaptation non reprise
  n'est pas appliquée et reste à l'historique ; l'écran (FE-144) montre le bandeau « À revoir » avant l'envoi. Refuser
  l'envoi demanderait un code neuf (`LETTRE_ADAPTATIONS_A_REVOIR`).
- **Q-PO-1285-2** — Forme des `sources` de l'assistant : **défaut** liste de textes (une référence, ou « sans source »). B
  (STORY-1272) peut demander une forme plus riche (référence + phrase) : changement additif.
- **Q-PO-1285-3** — La « famille de client » d'une clause réservée est le `typeEntite` du dossier (`EBNL`, `ENTREPRISE`,
  `MICROFINANCE`, `ASSURANCE`). **Défaut : oui**, sans nouveau champ chez dossier-service.
- **Q-PO-1285-4** — Une réécriture identique au modèle vaut retour au modèle (pas d'adaptation vide). **Défaut : oui.**

## Ce que 1286 doit savoir

- **Les variantes se développent AVANT les adaptations.** Dans `MissionsService.preparerLettre` (poste unique : la liste de
  clauses d'une mission naît là), 1286 choisit les variantes par famille de mission **puis** passe la liste à
  `clausesDeLaLettre` (`domaine/lettre-adaptee.ts`) ; une réécriture garde ses `segs` complets : si les prestations de la
  mission changent après, la clause adaptée ne suit pas. Hook proposé : `modeleCompose` peut porter la liste des familles
  retenues, `modeleAChange` la compare.
- **La règle commune sait déjà** le segment verrouillé (`segs[].verrou`, comparaison par texte) et la clause réservée
  (`pourFamilleClient`). Pour une clause à `variantes`, le contrôle du segment verrouillé doit chercher dans les `segs` de la
  **variante retenue** : le point d'entrée est `segmentsVerrouilles(clauseDeBase)` de `domaine/modele-lettre.ts`.
- **Obligatoire** vient de la base par clé (`oblig`) : les annexes A et B obligatoires, réécrivables, non retirables
  fonctionnent sans autre code (`LETTRE_CLAUSE_OBLIGATOIRE` au retrait, `LETTRE_MOTIF_REQUIS` à la réécriture).
- **Une pastille obligatoire dans SA clause** (`mandat.reference`) n'est pas une règle de 1285 : la règle commune ne
  connaît que les sept informations obligatoires de la lettre entière ; à ajouter dans `verifierModeleDuCabinet` (par clause
  réservée) ou à l'ajout.
- **Informations neuves** : `INFORMATIONS` (liste fermée) et `valeursDeLettre` (`domaine/composition.ts`) ; une information
  inconnue est refusée partout (`LETTRE_VARIABLE_INCONNUE`).
- **`typeEntite`** est déjà projeté et lu (`DossierEnPortee.typeEntite`) : `mandat-registre-donateurs` n'a qu'à porter
  `pourFamilleClient: 'EBNL'`.
- **Empreintes 2026.1** : un test de 1285 prouve qu'une lettre sans adaptation ni clause réservée rend la même liste de
  clauses qu'avant ; 1286 doit garder ce test vert.

## Hors périmètre

Le contenu de la 2027.1 (variantes, annexes, clause du mandat, nouvelles informations : STORY-1286) ; l'écran (FE-144
amendée) ; l'assistant lui-même (FE-190, STORY-1272) ; l'alerte d'un cabinet dont la copie cite une base plus ancienne
(AP-52, écart 7) ; la pièce « mandat du registre des donateurs » (story SYCEBNL de C, bilan-service, lot après 1234).

## Preuves attendues

Specs du domaine (adaptations, segments, motif, propositions, famille de client), du magasin, du service, du contrôleur
(vrais gardes) ; e2e sur MongoDB réel (Docker, sous verrou) ; texte des PDF sans marque ; lint, `tsc`, build, suites
unitaires entières ; OpenAPI régénéré.

## Livraison (poste 2)

- **PR de code** : `prospera-cabinet-service` **#16**, branche `MNV-1285`, base `MNV-1240` (empilée sur #15, STORY-1240 ; à rebaser sur `dev`
  après #15), tête `cba4d7d`, **non fusionnée**. Fichiers communs avec #15 : `missions.dto.ts`, `schemas.ts`, `missions.module.ts`,
  `invariants.spec.ts` (version du manifeste attendue 0.9.0), `missions.manifest.ts`, `ORIGINE.json`. Touché chez D : `prospects.ts` et
  `prospects.service.ts` (le brouillon porte désormais `lettre`).
- **Écarts d'additif au contrat annoncé** : `lettre.nbARevoir` en plus de `nbAdaptations` et `modeleAChange` ; la vue des clauses porte
  aussi `retirees`. Tout est en ajout.
- **Prouvé sans Docker** : eslint `--max-warnings 0`, `tsc`, `nest build` ; `jest` entier 46 suites passées, 581 tests passés (5 ignorés,
  586). Mutations rouges sur l'assertion (9/9) : segment verrouillé accepté, motif exigé partout, motif jamais exigé, clause
  obligatoire retirable, mission hors `BROUILLON` acceptée, retour au modèle sans effet, auteur perdu, lettre figée sans adaptations,
  rendu qui ignore les adaptations. « Modèle du cabinet jamais modifié » est affirmé par `modeleIntact()` dans le spec du service
  (pas de mutation dédiée).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage Nest du contrôleur et du service) ; e2e MongoDB (non écrit : à écrire
  avec la pile, patron `test/cles-en-main.e2e-spec.ts`) ; tests qui chargent le client Kafka ; OpenAPI régénérée à l'exécution ; un dossier
  déjà projeté n'a son `typeEntite` qu'au prochain `dossier.updated` (famille inconnue ⇒ clause réservée non proposée).
- **Pour B** : recopier le manifeste `missions` 0.9.0 (déjà fait dans la PR, sha256 `eed83065…`).

## Intégration (poste 1) — 2026-12-20

**Fusion :** `prospera-cabinet-service` **#16** en « Rebase and merge » → `dev` **`af8b6d1`** (tête de branche testée
`c375659`, arbre identique). Rebase de `cba4d7d` sur `dev` `e60e584` (#15 fusionnée) sans conflit : le commit de #15
(`a76400b`) est sauté, déjà sur `dev`. **#17 (1286)**, empilée sur `MNV-1285`, a `dev` pour base depuis le 20/12 (changée
avant la suppression de la branche), toujours ouverte, à rebaser par son intégrateur.

**Défaut corrigé à la source dans la PR :**
- **Une réécriture identique au modèle laissait une fausse « réécriture » à l'historique.** Elle rendait bien la clause au
  modèle (Q-PO-1285-4), mais le service écrivait une ligne `CLAUSE_REECRITE` (avec son motif) et montait
  `lettreRevision`, même quand la clause n'était pas adaptée. Désormais : sans adaptation avant, rien n'est écrit ; avec,
  l'historique dit `CLAUSE_RETOUR_AU_MODELE`. Spec du service (rouge sur l'ancien code) ; trouvé par l'e2e MongoDB. Forme
  du contrat inchangée.
- L'e2e MongoDB (non écrit sur le poste 2) : `test/lettre-adaptee.e2e-spec.ts`. La pile `scripts/recette/1285/pile-1285.yml`
  et le scénario `gate-1285.mjs`.
- Précision pour l'écran : la durée porte `mission.duree`, l'une des sept informations obligatoires. Son retrait est donc
  refusé (422 `LETTRE_VARIABLE_MANQUANTE`), comme au modèle du cabinet. Avec la 2026.1, aucune clause du modèle ne se
  retire.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) :
- prettier, eslint, tsc et build : 0.
- Unitaires : 46 suites, **583** réussis, 5 sautés. Les suites qui chargent le client Kafka en font partie.
- **e2e sur vrai MongoDB en jeu de répliques : 10 suites, 82/82**, dont `lettre-adaptee` 8/8. Ce scénario couvre :
  - la publication par la console d'une 2026.2 (segment verrouillé, clause réservée aux EBNL) ;
  - les refus nommés ; le segment verrouillé refusé aussi au `PUT /cabinet/modele-lettre` ;
  - le modèle du cabinet intact ;
  - le texte de l'aperçu et de la lettre figée, sans aucune marque ;
  - l'avenant, avec ses propositions une à une et « non reprises » à l'envoi ;
  - la famille EBNL et la recomposition « à revoir ».
- Images `verification` et `runtime` (Node 24). **`docker compose up`** du service (MongoDB rs, Kafka KRaft) : démarré,
  aucune `UnknownDependenciesException`.
- **Scénario `gate-1285` 30/30** sur le vrai service, derrière la vraie garde du module. Il vérifie :
  - `typeEntite` projeté depuis `dossier.created` ;
  - **un dossier d'avant la story** : famille `null`, puis `EBNL` au `dossier.updated` suivant ;
  - les gestes et les refus par l'API, et les droits lus chez « auth » ;
  - le modèle du cabinet intact, et la lecture qui n'écrit rien ;
  - l'envoi qui fige les adaptations, puis 409 ;
  - `modeleAChange`, puis la recomposition ;
  - **l'OpenAPI à l'exécution** : les 8 routes, les corps typés, bearer.

**Reste ouvert :** recopie du manifeste `missions` par B. B la fera **une seule fois, en 0.10.0, après la fusion de #17**
(1286). La 0.9.0 ne se recopie pas seule, et aucune demande « → B » 0.9.0 n'est ouverte. **→ A/C** : FE-144 amendée lit
les routes de la lettre.
