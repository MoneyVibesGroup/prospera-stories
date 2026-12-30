# STORY-1461 : noter le dépôt d'une déclaration rectificative

Status: proposed. Fiche écrite le 2026-12-30 par A, relevée en écrivant l'écran de STORY-1454.
**Complexité :** moyenne. **Dépôts :** `prospera-fiscal-service` (service de C, #146) et `prospera-bilan-service` (#274).
**Ordre de fusion :** fiscal #143, #144, puis #146 ; bilan #271, #273, puis #274. #272 (C, valeurs brutes) part aussi de #271 : elle se réunit avec #273 et #274
(DTO, dont trois lignes de `deposer-liasse.dto.ts`), puis `openapi.json` se régénère. À l'installation, `bilan-service` passe avant `fiscal-service`, ou avec
lui : un accusé refusé par l'ancien `bilan-service` est écarté pour de bon, il ne se rejoue pas.
**Dépend de :** STORY-1435 (#143, #144). **Débloque :** STORY-1454 (front #237). **Pour :** la v1.0.

---

## Pourquoi

STORY-1454 permet d'ouvrir une déclaration rectificative, de la viser et de préparer son fichier. Son dépôt ne peut pas être noté :
quand la première version est acceptée, `verifierTransmission` (`src/domain/depot/depot.ts`) répond `DEPOT_DEJA_ACCEPTE` ; si la
réponse au premier dépôt n'est pas notée, `DEPOT_EN_COURS`. La déclaration ne revient donc jamais à « Déposée ». Seul un premier
dépôt rejeté se redépose aujourd'hui.

## Ce qui doit être vrai à la fin

Une **version de la déclaration** (1, 2…) n'est pas une version de la liasse : une rectificative peut corriger une annexe ou un montant
déclaré seul, sur la même liasse. C'est la version de la déclaration qui compte.

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Une rectificative ouverte et visée : le nouveau dépôt est admis, **même sur la même version de la liasse**. Il cite le dernier dépôt de la suite |
| AC-2 | Sans rectificative ouverte et visée, ou si elle a déjà son dépôt, les refus d'aujourd'hui restent : ils arrêtent une double saisie |
| AC-3 | La réponse au premier dépôt se note avant le second : acceptée, rejetée, ou « Aucune réponse à ce jour ». Sans elle, `DEPOT_EN_COURS`, avec la version et la date |
| AC-4 | « Aucune réponse à ce jour » garde qui et quand. Le dépôt n'est jamais dit « accepté ». Une vraie réponse se note encore après, même après le second dépôt |
| AC-5 | Une réponse tardive au premier dépôt se note sur le premier : l'état de la rectificative ne change pas, même si c'est un rejet |
| AC-6 | Le second dépôt a sa propre suite. Rejeté, le motif et l'auteur de la rectificative sont gardés, et le premier reste le dernier accepté. Le service rend des faits (dernier dépôt accepté, sa date), jamais « en vigueur » |
| AC-7 | Une rectificative n'est jamais « en retard » : ni calendrier, ni alertes, ni dépôt, ni risque de pénalités |
| AC-8 | `GET /v1/depots` rend `depotRectificatif: true` |
| AC-9 | Deux seconds dépôts au même instant : un seul est enregistré, l'autre reçoit un refus nommé (essai MongoDB) |
| AC-10 | Dépôt manuel, connecteur et assisté suivent la même règle, écrite une seule fois |
| AC-11 | Une déclaration déjà « Déposée » sans dépôt noté : son dépôt se note, pour tout plan comptable, avec une trace. Avant, `CLASSEUR_REQUIS` le refusait en système normal |
| AC-12 | Une rectificative déjà ouverte, dépôt d'origine non noté : le service dit quelle liasse et quelle version étaient parties, et ce dépôt se note |
| AC-13 | Dossier repris d'un autre outil : un premier dépôt fait hors de Prospera peut dater d'avant le jour où la liasse a été figée ici, au plus tôt la fin de l'exercice, jamais dans le futur. Le journal garde le jour où la liasse a été figée. Un dépôt parti de Prospera garde la limite d'avant |
| AC-14 | `bilan-service` accepte l'accusé de ce premier dépôt, avec la même limite : la liasse passe « déposée », et le journal garde le jour où la version a été figée. La saisie à la main dans `bilan-service` garde la limite d'avant |
| AC-15 | Aucun accusé ne se perd : un second accusé sur une liasse déjà « déposée » s'ajoute à `depots[]`, sans changer l'état. Le même accusé rejoué ne s'ajoute pas deux fois |
| AC-16 | L'accusé d'une version ancienne de la liasse, une autre figée depuis, est gardé, mais la liasse reste « validée ». Elle passe « déposée » avec l'accusé de sa dernière version |
| AC-17 | L'accusé qui arrive sur une liasse **rouverte** est gardé ; la liasse reste un brouillon et rien n'est publié. Un brouillon jamais validé n'a pas de version : l'accusé est refusé |

## Contrat pour l'écran (STORY-1454)

### Lire : `GET /v1/depots?dossierId&jeuEtatsId&pays&etat`

Les champs d'aujourd'hui ne changent pas. En plus :

| Champ | Valeur |
|---|---|
| `depotRectificatif` | `true`, toujours |
| `depotDejaFait` | `true` : la déclaration est « Déposée » (ou au-delà), et aucun dépôt n'est noté. Proposer « Noter ce dépôt », texte d de l'arbitrage |
| `depotANoter` | `null`, ou ce qu'il faut envoyer : `{ jeuEtatsId, version, declaration, partieSansAccuse, auPlusTot, auPlusTard }`. Voir ci-dessous |
| `dernierAccepte` | `{ depotId, version, declaration, accepteLe }` ou `null` : le dernier dépôt accepté de la suite. `version` : celle de la liasse ; `declaration` : le numéro de la version de la déclaration, ou `null` |
| `depots[].declaration` | `{ obligationId, numero }` ou `null` (dépôt noté avant cette story, ou déclaration non trouvée) |
| `depots[].sansReponse` | `{ le, enregistreLe, par }` ou `null`. `le` : `AAAA-MM-JJ`. **Reste rempli après une vraie réponse** : pour afficher « aucune réponse », lire aussi `statut === 'TRANSMISE'` |

`depots[].statut` garde ses trois valeurs. « Aucune réponse à ce jour » est `TRANSMISE` avec `sansReponse`.

### Noter le dépôt d'origine : `POST /v1/depots/hors-prospera`

Envoyer `jeuEtatsId` et `version` de **`depotANoter`**, jamais ceux de l'écran : la rectificative peut porter une autre version, ou une
autre liasse. `precedentId` absent. La suite de la liasse d'origine et celle de la rectificative rendent le même `depotANoter`.

| Champ | Valeur |
|---|---|
| `declaration` | le numéro de la version de la déclaration à noter |
| `partieSansAccuse` | `true` : la déclaration est partie par le connecteur ou le dépôt assisté, et son accusé n'est pas revenu. Dire « La déclaration d'origine est partie, mais son accusé n'est pas revenu. Notez son dépôt, avec sa date et sa preuve. », jamais « n'est pas noté » |
| `auPlusTot` | la date la plus ancienne permise : la fin de l'exercice ; partie de Prospera, le jour où la version a été figée. `null` : date non connue ; ne pas mettre de minimum, le service juge |
| `auPlusTard` | la date la plus récente permise : le jour d'ouverture de la rectificative, sinon le jour du service |

Hors de ces dates : 422 `DATE_HORS_BORNES` (`auPlusTot`, `auPlusTard`), ou `DEPOT_D_ORIGINE_NON_NOTE` après l'ouverture de la
rectificative. Ensuite, noter la réponse, puis le dépôt de la rectificative. Si celle-ci est sur une autre liasse, `precedentId` reste absent.

### Noter « Aucune réponse à ce jour » : `POST /v1/depots/:id/sans-reponse`

Sans corps. Droit de déposer, comme l'accusé. Rend le dépôt (200). L'accusé (`/accuse`) et le rejet (`/rejet`) restent ouverts après.

| Refus | Quand |
|---|---|
| 409 `SANS_REPONSE_DEJA_NOTEE` | déjà noté ; `details : { le }` |
| 409 `DEPOT_DEJA_ACCEPTE`, `DEPOT_DEJA_REJETE` | la réponse est déjà là |
| 404 `DEPOT_INTROUVABLE` | dépôt inconnu ou hors de la portée |

### Noter le dépôt de la rectificative : `POST /v1/depots` ou `POST /v1/depots/hors-prospera`

Corps inchangé. **`precedentId` = le dernier de `depots[]`**, accepté, rejeté ou sans réponse à ce jour.

| Refus (409) | Quand | `details` |
|---|---|---|
| `DEPOT_EN_COURS` | la réponse au dernier dépôt n'est pas notée. Rectificative : « La réponse de l'administration au dépôt du 20 mars 2026 (version 2) n'est pas notée. Rien n'a été changé. Notez-la d'abord : acceptée, rejetée, ou aucune réponse à ce jour. » | `depotId, version, transmisLe` |
| `DEPOT_EN_COURS` | « aucune réponse à ce jour » est noté, mais aucune rectificative visée n'attend son dépôt | `depotId, version, transmisLe, sansReponse: true` |
| `DEPOT_DEJA_ACCEPTE` | le dernier dépôt est accepté, et aucune rectificative visée n'attend son dépôt | `depotId` |
| `RECTIFICATIVE_NON_LIEE` | la rectificative est prête, mais `precedentId` manque | `precedentId` à citer |
| `PRECEDENT_NON_TETE` | un autre dépôt que le dernier est cité | `precedentId` à citer |
| `DEPOT_DEJA_RETRANSMIS` | un second dépôt vient d'être noté par quelqu'un d'autre : relire la suite | |
| `DEPOT_D_ORIGINE_NON_NOTE` | une rectificative est ouverte, et le dépôt d'origine n'est noté nulle part : texte d. Le dépôt d'origine se reconnaît à sa liasse et à sa version, et il date au plus tard du jour d'ouverture | `ouverteLe, jeuEtatsId, version` : la liasse à noter |
| `ACCUSE_D_ORIGINE_NON_REVENU` | même cas, mais l'origine est partie par le connecteur ou le dépôt assisté, sans accusé ni rejet : même geste, autre phrase | les mêmes |

422 `DATE_HORS_BORNES` : la date ne peut pas être avant le dépôt cité (avant le jour du rejet, s'il est rejeté).
`RETRANSMISSION_NON_LIEE`, `PRECEDENT_HORS_CHAINE` et les autres refus ne changent pas.

### Déclaration

`versionCourante.rectificative` (motif, auteur, date) reste après le rejet de la rectificative et sa reprise ; `nature` reste
`RECTIFICATIVE`. Au calendrier, une rectificative garde la date limite d'origine, mais `joursRestants` est `null` et son état n'est
jamais `ECHEANCE_DEPASSEE` ni `EN_RETARD_DE_PREPARATION`.

Accusé et rejet d'un dépôt engagé (connecteur, assisté) : `retard.qualification` a une valeur de plus, `RECTIFICATIVE`. Ni jours, ni retard.

## Les quatre cas de C, prouvés par des essais

1. Rectifier sans changer la version de la liasse : le second dépôt est admis, et la déclaration prend son jour, pas celui du premier.
2. « Aucune réponse à ce jour », second dépôt, puis réponse au premier : elle se note sur le premier. Un rejet ne change ni l'étape, ni
   « à redéposer » de la rectificative ; il laisse une ligne au numéro de la première version.
3. Sans rectificative visée, ou si elle a déjà son dépôt : refusé.
4. Deux seconds dépôts au même instant : un seul passe.

## Données

Aucune migration. « Aucune réponse à ce jour » se range en base sous `SANS_REPONSE`, hors de l'index du dépôt en attente ; l'index
`precedentId`, déjà unique, ne laisse passer qu'un second dépôt.

## Limites dites

- Origine non notée, rectificative sur la **même** version de la liasse et partie le jour de l'ouverture : le dépôt est noté comme celui d'origine.

- Rectificative ouverte sur une déclaration **rejetée** jamais redéposée : rien n'a été reçu, le retard d'origine reste dit.
- Rejet tardif du premier dépôt : le risque de pénalités se dit « non calculable », il n'est pas chiffré.
- Une retransmission ou une rectificative faite hors de Prospera ne peut pas être datée avant le jour où sa version de la liasse a été figée.
- `bilan-service` ne connaît pas l'exercice du jeu : la limite du jour figé reste, l'accusé est refusé (`DEPOT_DATE_INVALIDE`).
- Liasse **rouverte** : l'accusé est gardé par `bilan-service`, mais `GET /v1/depots` montre `ACCUSE_NON_REPORTE_SUR_LA_LIASSE` jusqu'à la version suivante,
  car il ne lit que l'état de la liasse. Il n'y a rien à noter à la main.
- `POST …/deposer` de `bilan-service` ne change pas : une version ancienne nommée à la main y dit encore la liasse « déposée ».
  L'écran envoie toujours la dernière version : seul un appel direct de l'API y arrive.
- Accusé déjà saisi à la main dans `bilan-service` : reconnu s'il porte la même version et le même numéro ; sinon il s'ajoute, et `depots[]` a deux
  entrées pour le même dépôt. L'état de la liasse reste juste.
- Une déclaration déposée avant STORY-1435 ne dit pas quelle liasse était partie : `depotANoter` reste `null`. Aucun client n'en a.
- Le jour gardé avec la première version ne se récrit pas quand son dépôt est noté après coup.

## Contrat de `bilan-service`

L'événement `fiscal.declaration.deposee` ne change pas : `canal.type` à `NON_CONNU` y dit déjà « hors de Prospera », aussi chez un émetteur
ancien. `depots[]` est rendu par version puis par date de dépôt : **le dernier est celui qui fait foi**. Une liasse `VALIDE` peut en porter.
Au journal, `LIASSE_DEPOSEE` a deux clés de plus, seulement quand elles servent : `versionFigeeLe`, et `effet: ACCUSE_AJOUTE`.

## À reprendre par C dans STORY-1457

- **Même limite** pour une déclaration qui porte une liasse : au plus tôt la fin de l'exercice (`borneBasseHorsProspera`, `src/domain/depot/depot.ts`),
  par un refus. Le point 4 de STORY-1457 (« à confirmer ») vaut pour les autres déclarations : un acompte se verse avant la fin de sa période.
- Dépôt d'origine noté **après** « Déposée » : la suite prouve le vrai jour, mais la version gardée porte encore le jour du geste, et le
  retard se compte dessus. La correction de STORY-1457 doit reprendre ce jour prouvé.

## Questions au fiscaliste

1. Quand une rectificative est due, ses délais et ses pénalités, par pays.
2. Une rectificative rejetée : quelle déclaration vaut, celle d'origine ou aucune ?
3. Un premier dépôt resté sans réponse : peut-on déposer une rectificative, et que vaut le premier ?
4. Un premier dépôt rejeté après le second : lequel compte pour la date et les pénalités ?

En attendant, Prospera n'en dit rien : il rend des faits et des dates.

## Hors périmètre

Le jour du dépôt des déclarations sans liasse (STORY-1457).
