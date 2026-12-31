# STORY-1446 : garder le contrôle fiscal d'un dossier

Status: in-progress (groupe A) — fiche et contrat écrits le 2026-12-29 **avant le code**.

**Nature :** donnée et routes manquantes, trouvées par FE-193. **Complexité :** moyenne.
**Dépôts :** `prospera-fiscal-service` (ce qui est gardé) et `prospera-ia-service` (ce que la règle sait dire en plus) : deux PR, un seul
numéro. L'écran suit avec FE-193.
**Ancrage :** FE-193, STORY-1276 (aide au contrôle fiscal), D-190-3 (la réponse à l'OTR se range dans le module fiscal).
**Relecture :** B pour ia-service, C pour l'usage par ses écrans.

---

## Pourquoi

`ia` sait dire les délais, les repères et le dossier de justification d'un contrôle, à partir de faits qu'on lui passe. Aucun service ne
garde ces faits (cherché le 29/12 dans fiscal, cabinet, dossier, balance, bilan, paie, ia) : l'avis reçu, la notification et ses chefs, les
pièces déjà réunies, la réponse préparée. Sans eux, l'écran ne peut dire ni « un contrôle est en cours » ni « aucun contrôle ».

## La règle

**Le serveur garde ce que le cabinet a relevé sur les papiers de l'administration, dit qui et quand, et ne perd aucune version.**
Il ne calcule ni délai, ni montant dû, ni conclusion : c'est `ia`. Il n'envoie rien et ne dépose rien.

## Contrat 1 — `prospera-fiscal-service`

Base : `/api/v1/dossiers/{dossierId}/controles-fiscaux`. Accès au module déclarations, cabinet du jeton, dossier dans la portée de la
personne, comme les implantations. `preparer` et `valider` sont `fiscalite:declaration:preparer` et `fiscalite:declaration:valider`.

| Route | Droit | Réponse |
|---|---|---|
| `GET /` | lecture du module | `200 { jour, controles: Résumé[] }`, les ouverts d'abord, puis le dernier modifié |
| `POST /` | `preparer` | `201 Contrôle` (version 1) |
| `GET /{controleId}` (`?version=n` facultatif) | lecture | `200 Contrôle` |
| `PUT /{controleId}` | `preparer` | `200 Contrôle` : remplace tout le contenu, version suivante |
| `GET /{controleId}/historique` | lecture | `200 { versions: [{ version, geste, faitLe, faitPar, motif? }] }`, la dernière d'abord |
| `POST /{controleId}/cloture` | `valider` | `200 Contrôle` : `{ versionAttendue, closLe, motif }` |
| `POST /{controleId}/reouverture` | `valider` | `200 Contrôle` : `{ versionAttendue, motif }` |
| `PUT /{controleId}/echeance-de-reponse` | `preparer` | `200 ÉchéanceGardée` ; n'avance pas la version du contrôle |
| `GET /{controleId}/brouillons/{objet}` | lecture | `200 Brouillon` ; jamais rangé : `version: 0`, `contenu: null` |
| `PUT /{controleId}/brouillons/{objet}` | `preparer` | `200 Brouillon` |
| `DELETE /{controleId}/brouillons/{objet}?versionAttendue=n` | `preparer` | `200 Brouillon`, `contenu: null` |

`jour` est le jour du serveur (`AAAA-MM-JJ`) : l'écran n'en prend jamais un autre. Une liste vide veut dire « aucun contrôle gardé », et
rien d'autre : dossier inconnu, droit absent et panne ont chacun leur refus.

**Contenu** (`POST`, avec `cleIdempotence` de 8 à 120 caractères ; `PUT`, avec `versionAttendue`). Tout champ non relevé vaut `null`, jamais
une valeur de repli.

| Champ | Forme |
|---|---|
| `type` | `{ forme, partiel }` ; `forme` : un des neuf codes du référentiel (`VERIF_COMPTABILITE`, `VERIF_PONCTUELLE`…) ou `null` (« à préciser ») ; `partiel` : booléen ou `null` |
| `regime` | `SMT`, `NORMAL`, `DGE` ou `null` |
| `perimetre` | `{ exercices: année[≤ 20], impots: [IS, IR, TVA, ENREGISTREMENT, AUTRE_DROIT], precision: texte ≤ 300 ou null }` |
| `avis` | `null` ou `{ recuLe, mentions: [{ code, reponse }], prorogationDemandeeLe, documentId }` ; `documentId` : la référence de l'avis chez `document-service`, facultative, jamais le fichier ; `code` : `MENTIONS_OBLIGATOIRES`, `DROIT_A_UN_CONSEIL`, `CHARTE_CONTRIBUABLE` ; `reponse` : `OUI`, `NON`, `A_VERIFIER` |
| `intervention` | `null` ou `{ debutLe, finLe }` |
| `notification` | `null` ou `{ recueLe, agissementsFrauduleux: booléen ou null, chefs: Chef[≤ 50] }` |

`Chef` : `id` (choisi par l'écran, unique dans le contrôle, 64 au plus), `libelle` (200), `impot`, `exercice`, `droits`, `base`, `taux` (0 à 1),
`majoration` (`null` ou `{ fondement: DISSIMULATION | TAXATION_OFFICE | AUTRE, taux, montant, dissimulationQualifiee, regulariseeSous15Jours }`), le `taux` de la majoration va de 0 à 5,
`penaliteRetard` (`null` ou `{ montantDiffere, moisDeRetard, montant }`), `articlesCites` (20 × 120), `pieces` (`[≤ 50] { id, libelle, presente }`).
**Montants en francs CFA entiers**, de 0 à 1 000 000 000 000 : jamais de centimes, jamais d'unités mineures.

**Ce que le serveur rend.** `Contrôle` = `id`, `dossierId`, `version`, `versionEnVigueur`, `jour`, `statut` (`OUVERT` ou `CLOS`), `cloture`
(`null` ou `{ closLe, motif, faitLe, faitPar }`), le contenu, `creeLe`, `creePar`, `modifieLe`, `modifiePar`,
`brouillons: [{ objet, version, range, modifieLe, modifiePar }]`, et **`demandeAssistant`** : l'`objetRef`
(`{ type: "controle-fiscal", id }`) et les `donnees` exactes que `fiscal/controle-fiscal@1` attend, jour du serveur compris. L'écran les
passe telles quelles à `ia` : rien n'est recopié ni traduit dans le navigateur. `Résumé` = identité, statut, type, périmètre, dates clés,
nombre de chefs, `modifieLe`, `modifiePar`. Une date de geste ou un auteur envoyé par le client rend `400`.

**Échéance de réponse gardée.** `ia` calcule la date ; elle ne répond plus quand l'abonnement est expiré ou le module suspendu, alors que le
délai court. L'écran range donc ici, module en service, la dernière échéance qu'`ia` a rendue : `{ versionDuControle, propositionId,
dateLimite, dateAvantReport }`, les trois derniers pouvant être `null`.

- **La version du contrôle n'avance pas.** `versionDuControle` doit être celle en vigueur, sinon `409` et rien n'est écrit : un calcul fait
  sur une version ancienne n'écrase jamais celui d'une version plus récente, même lancé en même temps.
- **`ia` ne rend plus de date** (notification retirée, `indisponibles`) : `dateLimite: null` remplace l'ancienne par « pas de date », avec le
  jour du calcul.
- Le contrôle rend `echeanceDeReponse` : `null` (jamais calculée) ou `{ dateLimite, dateAvantReport, joursRestants, calculeeLe,
  versionDuControle, aJour, propositionId, rangeePar }`. `calculeeLe` et `joursRestants` viennent du jour du serveur ; `joursRestants` est
  négatif quand la date est passée. `aJour` est faux si le contenu a changé depuis ; clore ou rouvrir ne change pas le contenu.
- La même échéance pour la même version n'est pas réécrite.
- Qui ne peut pas préparer ouvre l'écran normalement : rien n'est rangé, aucune erreur ne s'affiche.

**Brouillons.** `objet` : `REPONSE_A_UN_AVIS` ou `DEMANDE_DE_DELAI`, un de chaque par contrôle. **Même forme que celle de FE-190 dans
`cabinet-service`** (`type: NOTE_OTR`, `objet`, `destinataire`, `provenance`, `modele`, `propositionId`, `phrases[]` avec `texte`, `nature`,
`sources`, `modifiee`, `confirmee`, `porte`), mêmes bornes (20 sources par phrase), mêmes refus, `gesteLe` et `gestePar` par phrase rendus par le serveur. Sa version
est la sienne : ranger la réponse ne gêne pas la saisie d'un chef. `versionAttendue: 0` la première fois. Retirer efface le texte et garde
qui et quand ; la version continue.

**`versionAttendue`, montants, taux et booléens se lisent tels que le client les a écrits**, avant toute conversion : `""`, `false`, `null`
là où il n'est pas permis, `"1"` dans un corps, un paramètre d'adresse vide ou répété rendent `400`, jamais 0. Un montant vide ne devient
pas « 0 franc ».

**Remettre un contenu identique à celui en vigueur** n'écrit rien et rend la version en vigueur : un envoi répété après une coupure ne fait
ni refus ni version de plus.

**Refus**

| Statut et code | Quand | `details` |
|---|---|---|
| `409 CONTROLE_FISCAL_MODIFIE_ENTRE_TEMPS` | la version lue n'est plus celle en vigueur ; **rien n'est écrit** | `versionEnVigueur`, `modifieLe`, `modifiePar` |
| `409 CONTROLE_FISCAL_CLOS` | écriture (contenu ou brouillon) sur un contrôle clos, **même clos pendant l'envoi** | `closLe` |
| `409 CONTROLE_FISCAL_OUVERT` | rouvrir un contrôle qui n'est pas clos | — |
| `409 CLE_IDEMPOTENCE_REUTILISEE` | même clé, autre contenu | — |
| `409 DOSSIER_ARCHIVE` | toute écriture ; la lecture reste ouverte | — |
| `422 CONTROLE_FISCAL_INCOHERENT` | rien de relevé (ni avis, ni intervention, ni notification) ; chef, pièce ou mention en double | `raison`, `champ` |
| `422 DATES_DU_CONTROLE_INCOHERENTES` | réception, fin ou clôture dans le futur ; clôture avant une réception ; fin avant le début ; prorogation demandée avant l'avis ; échéance rangée sans notification, ou qui ne suit pas sa réception ; date avant report après la date limite | `raison`, `champ` |
| `422 TROP_DE_CONTROLES_FISCAUX` | déjà 50 contrôles dans ce dossier | `maximum` |
| `409 BROUILLON_MODIFIE_ENTRE_TEMPS`, `422 BROUILLON_PHRASE_SANS_SOURCE`, `BROUILLON_INCOHERENT`, `BROUILLON_TROP_LONG` | comme FE-190 | comme FE-190 |
| `413 CORPS_TROP_VOLUMINEUX` | envoi de plus de 3 Mo ; rien n'est écrit. Le plus gros contrôle que les bornes admettent fait 2,8 Mo ; ces routes ont leur propre limite, les autres gardent 100 Ko | — |
| `404 CONTROLE_FISCAL_INTROUVABLE` | inconnu, d'un autre dossier ou d'un autre cabinet, version inconnue | — |
| `400`, `401`, `403`, `404 DOSSIER_INTROUVABLE` | comme le reste du module | — |

**Traces.** Chaque écriture ajoute une entrée au journal d'audit chaîné (`controle-fiscal:{id}`), dans la même transaction : le geste,
l'auteur, la date, la version et l'empreinte du contenu, **jamais un montant, un libellé ni un texte** (ce journal ne s'efface pas). Aucun
fait publié, aucun message.

## Contrat 2 — `prospera-ia-service`, `fiscal/controle-fiscal@1`

Relu par B le 29/12, chaque point vérifié dans le code et le référentiel épinglé. Base : `cc75ed5`. `version` de la fiche de capacité :
1.0.0 → 1.1.0. Tout vient du référentiel épinglé, sans modèle de langage.

**Où s'applique l'article 227 du LPF** (avis préalable de 7 jours, prorogation, trois mentions) :

| Forme du contrôle | Mentions, prorogation, intervention au plus tôt |
|---|---|
| `VERIF_COMPTABILITE`, `VERIF_SITUATION_FISCALE_ENSEMBLE` | servies |
| absente, `VERIF_PONCTUELLE`, `COMPTABILITE_INFORMATISEE` | servies avec « si ce contrôle relève de l'article 227 » et sans `respectee` ; `indisponibles: ARTICLE_227_A_CONFIRMER` |
| toutes les autres (contrôle inopiné, contrôle au bureau…) | rien |

`INTERVENTION_MINIMALE` suit la même règle : **défaut en service corrigé**, un contrôle inopiné régulier (LPF 211, avis remis au début) y
recevait `respectee: false`.

| Entrée (dans `controle` ou `chefs`) | Sortie (dans `contenu`) |
|---|---|
| `mentions: [{ code, reponse }]` | `mentionsDeLAvis: [{ code, libelle, reponse, phrase, article }]`, trois lignes dès que l'avis est daté ; une mention non transmise vaut `A_VERIFIER` ; la nullité n'est dite que pour le droit à un conseil, au conditionnel |
| `dateDemandeDeProrogation` | échéance `DEMANDE_DE_PROROGATION` : `dateLimite` (dernier jour du délai de 7 jours, sans report), `joursAuPlus: 8`, `respectee` si la demande est datée ; à `false`, `reserve` dit que cette date est prudente et que le texte ne précise pas le cas d'une demande tardive |
| — | `REPONSE_NOTIFICATION` porte `dateAvantReport` et `articleDuReport` quand la date tombait un samedi ou un dimanche |
| majoration de fondement `AUTRE`, ou sans taux | le montant connu entre dans `droitsReclames` ; `indisponibles: MAJORATION_NON_CONTROLEE` |
| majoration avec un taux et sans montant | comptée 0, et `MAJORATION_SANS_MONTANT` le dit |
| pénalité incomplète | le montant connu entre dans `droitsReclames` ; `PENALITE_NON_CONTROLEE` ; sans montant, comptée 0 et `PENALITE_SANS_MONTANT` le dit |
| `agissementsFrauduleuxNotifies` absent | quand la réponse change le constat, `FRAUDE_A_PRECISER`, et `REPRISE_PRESCRITE` porte la condition dans `reserve` au lieu d'être affirmée |
| chef sans droits | reste dans `points` avec ses articles, ses pièces et sa reprise ; compté 0 ; `CHEF_SANS_DROITS` |
| pièces attendues | 200 caractères au lieu d'une coupe à 64 sans le dire |

`totaux.horsTotal` liste `[{ pointId, code }]` : ce qui est réclamé et que le total ne compte pas. **L'écran ne montre jamais un total
réclamé sans dire ce qui n'y est pas.**

**Un constat de reprise sous condition de fraude compte en entier dans `montantEnCauseRepere`** : l'écran montre donc sa `reserve` à côté du
total. `montantEnCause` est absent quand le montant n'est pas connu (chef sans droits, durée dépassée sans aucun montant) : l'écran dit
« montant inconnu », jamais rien ni 0.

**Préparer à nouveau le même objet.** Demandé pour que rien ne s'empile dans « à valider ». **Déjà réglé sur la chaîne de B par `b7ae334`** :
une analyse `NON_ENGAGEANT` sans effet n'entre plus dans la file. C'est le cas de `fiscal/controle-fiscal@1` et de
`cabinet/redaction-sourcee@1` (FE-190). Confirmé par B. Le port commun ne change donc pas ; un essai fixe ce comportement pour le contrôle fiscal : deux
préparations du même contrôle, file vide, les deux restent lisibles. À savoir : les propositions rangées avant `b7ae334` n'ont pas cette
marque et restent dans la file jusqu'à leur expiration.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Un contrôle se crée, se relit à l'identique, se remplace, se clôt et se rouvre ; chaque version passée reste lisible |
| AC-2 | Dates de geste, auteurs et jour viennent du serveur ; ceux du client sont refusés |
| AC-3 | Deux remplacements simultanés : un seul passe, l'autre reçoit la version en vigueur, rien n'est écrit |
| AC-4 | `versionAttendue`, montant, taux ou booléen vide, faux, nul ou en texte : `400`, jamais 0 |
| AC-5 | Un autre cabinet, ou une personne sans accès au dossier, ne lit et n'écrit rien : `404` |
| AC-6 | Dossier archivé ou contrôle clos : lisible, aucune écriture |
| AC-7 | Un second envoi de la même création ne fait pas deux contrôles |
| AC-8 | Le brouillon garde la forme de FE-190 ; une phrase sans source que personne n'a relue est refusée |
| AC-9 | Aucun montant, libellé ni texte dans le journal ; aucun envoi |
| AC-10 | `demandeAssistant` passé tel quel à `ia` rend les délais, les mentions et le dossier de justification |
| AC-11 | `ia` ne tait plus un chef, une majoration, une pénalité ou une fraude qu'elle n'a pas contrôlés ; le total dit ce qui n'y est pas |
| AC-12 | L'article 227 n'est opposé qu'aux formes qu'il vise ; un contrôle inopiné régulier n'est plus signalé en faute |
| AC-13 | Abonnement expiré ou module suspendu : les lectures passent, les écritures sont refusées |
| AC-14 | Ranger l'échéance n'avance pas la version du contrôle ; « pas de date » remplace l'ancienne ; un calcul ancien n'écrase pas un plus récent |
| AC-15 | Sans droit de préparer, l'écran s'ouvre sans rien ranger et sans erreur |

## Limites dites

- Une intervention qui commence avant l'avis **se garde** : c'est un fait à relever contre l'administration, pas une faute de saisie.
- Le fichier de l'avis n'est pas gardé ici : seulement sa référence, que ce service ne vérifie pas auprès de `document-service`.
- **L'échéance gardée est celle que l'écran a transmise** : ce service la borne, il ne la recalcule pas et ne la vérifie pas auprès d'`ia`.
- La nature d'une phrase et ses sources sont déclarées par l'écran : le service vérifie leur cohérence, pas leur vérité.
- Les jours fériés ne sont pas connus du référentiel : une date reportée l'est pour un samedi ou un dimanche seulement.
- La borne de 50 contrôles se compte avant d'écrire : deux créations au même instant peuvent la dépasser d'une.
- `ia` doit être à jour avant l'écran : une version antérieure ignore les champs neufs.
- À la fusion, la PR de fiscal-service se repose après la chaîne #123 → #134 (`app.module.ts`, `openapi.json`, index), **après #133 en tout cas** :
  le manifeste 1.4.0 contient la 1.3.0, qui n'est vraie qu'avec elle.
- `ia` lit au plus 2,5 Mo : un contrôle aux bornes, écrit en français, en fait environ 1,3. Si un serveur frontal est posé devant les
  services, il doit laisser passer 3 Mo ; aucun n'est décrit dans nos dépôts.
- Essais sur un vrai MongoDB écrits ici et joués par C : remplacements simultanés, clé d'idempotence répétée en parallèle, journal chaîné dans
  la même transaction.

## Points du PO (recommandation appliquée)

1. Clore et rouvrir demandent le droit de valider ; saisir et ranger la réponse, celui de préparer.
2. Un contrôle clos par erreur se rouvre, avec un motif ; l'historique garde les deux gestes.
3. Un contrôle ne se supprime pas : une saisie faite par erreur se clôt avec son motif.
4. Une seule réponse et une seule demande de délai par contrôle.
5. **Abonnement expiré, module suspendu ou désinstallé : le contrôle, son historique et ses brouillons se lisent toujours**, les écritures
   sont fermées. Un délai de réponse court toujours, et le silence vaut acceptation. Il y faut les trois : `@SorteDeRoute('export')` sur
   les lectures, `ROUTES_D_EXPORT_ET_D_ETATS`, et `routesLectureSeule` du manifeste `declarations` **1.4.0** (après la 1.3.0 de
   STORY-1414). Le calendrier et les déclarations, eux, ne s'ouvrent pas sous suspension : hors de cette story.
6. Texte de l'écran, module fermé et échéance gardée : « À répondre avant le …, calculé le … », avec les jours restants du service ; si le
   contrôle a changé depuis, il le dit.
7. Texte de repli, rien de gardé : « Notification reçue le …. Prospera ne calcule pas le délai de réponse pendant la suspension : vérifiez
   la date limite sur la notification. »

## Pour le fiscaliste (non tranché par le texte)

1. L'avis de 7 jours et les trois mentions valent-ils pour une vérification ponctuelle ? Le texte ne le dit pas.
2. Même question pour le contrôle de comptabilité informatisée, qui est une modalité de la vérification.
3. En contrôle inopiné, l'avis remis au début doit-il porter la mention du droit à un conseil, sous la même nullité ?
4. Le dernier jour pour demander la prorogation est-il reporté au premier jour ouvrable (LPF 5) ? Servi sans report, par prudence.
