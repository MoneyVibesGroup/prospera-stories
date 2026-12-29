# STORY-1438 : une liasse reprend une autre balance validée

Status: in-progress — serveur écrit le 2026-12-26 par C (bilan #266, pas encore passé au lot) ; écran écrit le 2026-12-29 par A (front #230, base #213, pas encore passé au lot). ⛔ **À livrer avant le premier client : aujourd'hui, des comptes corrigés après le figement n'entrent plus jamais dans la liasse.**

**Nature :** blocage connu depuis STORY-381 (« à ficher ») et STORY-450 (« à trancher par le PO »), jamais fiché. Retrouvé en écrivant STORY-1437. **Complexité :** moyenne.
**Dépôts :** `bilan-service`, `prospera-frontend-expert-comptable`.

---

## L'état réel (lu dans le code le 26/12/2026)

Le cabinet fige sa liasse, puis trouve une erreur dans les comptes. Il valide une balance corrigée et rouvre la liasse. Ensuite, tout est fermé :

- `POST /bilan/etats/:id/recalculer` avec la nouvelle balance : `409 BALANCE_DIFFERENTE` ;
- une nouvelle liasse pour le même exercice : `409 EXERCICE_A_DEJA_UN_JEU` ;
- supprimer la liasse rouverte : `409 JEU_A_DES_VERSIONS`.

Le message du premier refus conseille même le geste que le deuxième interdit. Une seule voie passait : recalculer en nommant l'ANCIENNE balance avec les soldes de la nouvelle. La liasse déclarait alors une provenance fausse. Cette voie est fermée ici (AC-11).

## Décision

Arbitrée par Fable le 26/12/2026 : **une liasse en brouillon, jamais figée ou rouverte, reprend une autre balance validée du même exercice.** STORY-381 refusait le changement « en silence » ; il devient demandé, montré avant, vérifié et tracé. Une seule liasse par exercice reste la règle.

- Le geste vaut aussi pour un brouillon jamais figé : les saisies ne se perdent plus. Supprimer n'est plus conseillé pour changer de balance.
- Tout membre affecté au dossier peut le faire, comme le recalcul. Rouvrir une liasse figée reste à l'administrateur, avec son motif.
- Le comparatif N-1 et les compléments saisis restent. Les compléments sont rangés par poste et par note, pas par compte : aucun ne devient orphelin.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | État du serveur |
|:--:|---|---|
| AC-1 | La liasse reprend une balance `VALIDÉE`, du même dossier et du même exercice (`exerciceId`). Autre exercice, autre dossier, brouillon ou rejetée : refus nommé | écrit |
| AC-2 | La demande nomme aussi la balance remplacée (`remplaceBalanceId`). Si ce n'est plus celle de la liasse : refus, rien n'est écrit | écrit |
| AC-3 | Toute la provenance suit ensemble : identifiant, version, sceau et sa version, devise, exposant, devise déclarée, dates de l'exercice, tableau des immobilisations. Jamais un mélange | écrit, MongoDB |
| AC-4 | Autre système comptable ou autre devise que ceux de la liasse : refus avant toute écriture | écrit |
| AC-5 | Les compléments et le comparatif restent. Les contrôles fiscaux se relisent sur la nouvelle balance | écrit |
| AC-6 | Le journal garde qui, quand, ancienne et nouvelle balance, dans la même transaction que le changement ; le journal en panne annule la reprise | écrit, MongoDB |
| AC-7 | Les versions déjà figées ne bougent pas. La suivante porte `balanceChangee: true` (STORY-450) | écrit, MongoDB |
| AC-8 | Deux reprises ensemble, une reprise pendant un recalcul ou pendant un figement : une seule passe, l'autre reçoit un refus nommé | écrit, MongoDB |
| AC-9 | Le message de `BALANCE_DIFFERENTE` ne conseille plus de créer une seconde liasse | écrit |
| AC-10 | L'écran propose le geste dès que la liasse est en brouillon et que la balance choisie est une autre balance validée du même exercice. Il montre l'aperçu avant de confirmer. « Prévenez Money Vibes » disparaît des textes qui parlent de ce cas | écrit (front #230) |
| AC-11 | Les soldes envoyés sont ceux de la balance nommée. Écart prouvé par l'empreinte : refus, à la reprise, à la création et au recalcul. Sans empreinte : refus à la reprise seulement (`SOLDES_NON_VERIFIABLES`) | écrit |
| AC-12 | Exercice clos : refus, comme pour le figement | écrit |
| AC-13 | Une version figée porte les chiffres que la liasse avait au moment du geste. `valider` refuse si le jeu a changé depuis sa lecture | écrit, MongoDB (défaut trouvé en écrivant la story) |

## Contrat

- `POST /bilan/etats/:id/reprendre-balance/apercu` : corps `{ balanceId, remplaceBalanceId, soldesN }`. Rend `{ avant | null, apres: { totalActif, resultatNet }, devise, exposant, versionFigee, dernierDepot }`, n'écrit rien. `avant` est `null` si la liasse actuelle ne se calcule plus ; la reprise reste permise.
- `POST /bilan/etats/:id/reprendre-balance` : même corps. Rend la liasse, comme le recalcul.
- Refus `409` nouveaux : `BALANCE_AUTRE_EXERCICE`, `BALANCE_REJETEE`, `BALANCE_AUTRE_DEVISE`, `SOLDES_DIFFERENTS_DE_LA_BALANCE`, `SOLDES_NON_VERIFIABLES`, `BALANCE_REMPLACEE_ENTRE_TEMPS`, `BALANCE_DEJA_REPRISE`, `JEU_MODIFIE_ENTRE_TEMPS`.
- `JEU_MODIFIE_ENTRE_TEMPS` peut aussi sortir de `recalculer` et de `valider` ; `SOLDES_DIFFERENTS_DE_LA_BALANCE`, de la création et de `recalculer`.

## Liasse déjà déposée, ou visée

- Le visa ne vaut que pour la version de liasse qu'il nomme : STORY-1435, AC-9 (service fiscal).
- Une déclaration rectificative est-elle due quand une liasse déposée est refaite ? Question pour le fiscaliste. L'aperçu rend la date du dernier dépôt, l'écran le rappelle.

## Écran (29/12/2026)

- Le geste est dans Bilan › Validation. Les deux balances se reconnaissent à leur date de validation ; validées le même jour, l'heure est ajoutée.
- Liasse figée : l'écran dit de la rouvrir, puis de reprendre la balance. C'est possible : `rouvrir` remet la liasse en brouillon (`jeu-etats.repository.ts:112`), et la reprise n'exige qu'un brouillon (`jeu-etats.service.ts:1076`). Essai « figer, rouvrir, reprendre, refiger » : `test/mongo/reprendre-balance.mongo-spec.ts:282`. Exercice clos : il le dit avant le geste.
- Sans chiffres d'après, la confirmation est fermée. Sans chiffres d'avant, elle reste ouverte, avec l'explication.
- Réponse perdue : la liasse se relit. Si elle porte la nouvelle balance, c'est une réussite ; sinon « on ne sait pas ».
- Rien sur le visa dans la fenêtre tant que STORY-1435 n'est pas codée.
- Maquette : `prototypes/prospera-prototype.html`, Bilan › Validation, moment « Autre balance choisie ».
- À C : la phrase du contrôle fiscal de bilan-service (`controles-fiscaux.ts`) dit encore de supprimer la liasse ou de prévenir Money Vibes.
- Textes arbitrés par Fable le 29/12/2026 : cinq changés, les autres gardés. Plus de « pas encore » ; « un administrateur du cabinet » ; la prochaine version figée ne se dépose pas toute seule.
- Joué : Prettier, essais purs (94 cas), 12 fautes volontaires de la partie pure, toutes attrapées.
- Pas joué : essais d'écran, 29 autres fautes, images à 1280 et 360, types, ESLint, suite entière, build, parcours simulé.

## Serveur : joué, et pas joué (26/12/2026)

- Joué hors du lot : 342 essais du module ; 8 sur un vrai MongoDB à transactions, dont vingt reprises simultanées ; 17 mutations, toutes attrapées.
- Pas joué : types, ESLint, suite entière, e2e, build, `openapi.json` généré. Le lot en juge.

## Ordre

Après bilan #264 et #265. **Avant STORY-1437**, qui s'appuie dessus : corriger les dates d'un exercice dont la liasse est préparée passe par ce geste.
