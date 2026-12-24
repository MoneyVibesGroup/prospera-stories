# STORY-1187 : les factures récurrentes de la PME

Status: done — livré le 2026-12-02 (prospera-ventes-service #21, `dev` `99beb36`) ; fiche et contrat annoncés avant
le code (prospera-stories #1274, `main` `37ec96e`) — lot 8 de D, n° 17

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 17. « Fini quand » : modèle, périodicité, date de
fin ; génération planifiée en brouillon ou émise (réglage) ; jamais deux factures pour une même échéance, même après
une reprise du planificateur.
**Épic :** EPIC-280 (CH-P5, « la PME cliente facture ses propres clients ») · **Points :** 5 · **Dépend de :** 1185
(fusionnée : ventes #18, `dev` `62e77ef`) ; s'appuie sur 1186 (ventes #19, `dev` `bfec2c2`).
**Maquette :** FE-177 (validée le 30/11, bloc FE-173 → 178), blocs 5 et 6 : « Faire revenir cette facture » (quand :
mois, trimestre, année ; jusqu'à quand : sans fin ou une date ; à la date : « un brouillon à relire » par défaut ou
« émise et envoyée ») ; « Factures qui reviennent » (prochaine date, dernière date, nombre en tout, « Mettre en
pause », « Arrêter ») ; un brouillon n'a pas de numéro, il est numéroté à l'émission ; chaque échéance est retenue sous
la clé `modèle|échéance` (brouillon, émise, supprimée, sautée) ; un brouillon supprimé ne se refait pas ; une pause ne
se rattrape pas. Choix par défaut de FE-177 retenus : Q1 (brouillon à relire par défaut, « émise » en réglage).
Écarts servis ici : 3 (le brouillon de facture, sans numéro) et 7 (le planificateur : heure, fuseau, reprise après
panne) ; l'écart 2 (fait sans commande, `dossierId`) reste à 1189.
**Dépôt :** `prospera-ventes-service` (D titulaire ; worktree `_wt-d-ventes`, branche `MNV-1187` depuis `origin/dev`
`7261d5e`). Aucun autre dépôt : aucun droit neuf (`facturation:facture:emettre` du dirigeant suffit), aucun modèle de
message (l'envoi au client est celui de 1188).

**Rituel (02/12)** : demande de A « → D (30/11, bloc FE-173 → FE-178) », point (5) — « récurrentes : planificateur
idempotent par modèle + échéance, facture créée en brouillon » — servi ici pour sa première moitié ; les relances, le
paiement partiel et l'arrêt au paiement complet (même point) vont à 1188 ; le rattachement des faits au dossier du
cabinet à 1189. En tête : la demande de B (ordre « t », D-1185-12) — `scripts/recette/1185` sans `zone-franche-togo` —
servie par ventes **#20** (`dev` `7261d5e`). Aucune autre demande neuve à D chez A, B, C sur ce dépôt.

## Ce qui existait déjà

- **1185** : la facture du dirigeant à lignes libres (`POST /facturation/pme/{dossierId}/factures`, `Idempotency-Key`),
  série `factures@<dossierId>` sans perte (numéro et facture dans une transaction `majority`), TVA par taux au barème du
  pays, mentions jugées et figées dans la transaction, fiche légale de la PME lue chez `dossier-service` **avec le jeton
  de l'émetteur** (D-1185-11), délai de règlement de la PME (échéance de paiement).
- **1186** : le chemin commun d'émission (`FacturationsDesPme.emettreLaDemande`) que la conversion d'un devis emprunte,
  avec une transition sous condition dans la transaction du numéro et un index unique partiel pour filet.
- **Le socle** : l'horloge injectée (`Horloge`), le balayage périodique (patron du PDF de 1065 : `setInterval` non
  bloquant, un passage à la fois), l'état des modules (`EtatDesModules`) que lit la garde.
- **Rien** n'existait d'un modèle récurrent, d'un planificateur de factures ni d'un brouillon de facture (FE-177,
  « Routes », relevé du 30/11).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le modèle** : le dirigeant (`facturation:facture:emettre`) programme une facture qui revient, depuis une
  facture de sa PME (`factureSourceId` : client et lignes recopiés) ou depuis un client et des lignes donnés ;
  périodicité `MENSUELLE`, `TRIMESTRIELLE` ou `ANNUELLE` ; première échéance (par défaut, depuis une facture : sa date
  d'émission plus une période) ; date de fin facultative (sans fin par défaut) ; mode `BROUILLON` (défaut) ou `EMISE`.
  Il le lit (prochaine échéance, dernière, nombre généré, les échéances traitées), le met en pause, le reprend, l'arrête.
- **AC-2 — Le calendrier** : les échéances sont des dates calendaires (UTC, l'heure de Lomé) : la première, puis une
  période de plus à chaque fois, au jour de la première ; un mois plus court prend son dernier jour (31/01 → 28/02 →
  31/03) ; aucune après la date de fin. Le modèle se lit `TERMINE` quand plus aucune échéance ne reste.
- **AC-3 — La génération planifiée** : un planificateur génère chaque échéance arrivée (≤ aujourd'hui) d'un modèle
  actif : en mode `BROUILLON`, un **brouillon de facture sans numéro** ; en mode `EMISE`, une **facture émise** de la
  série de la PME (le chemin de 1185 : mentions jugées, numéro sans perte). Un planificateur arrêté (panne, redéploiement)
  rattrape à sa reprise les échéances échues, dans l'ordre.
- **AC-4 — Jamais deux factures pour une même échéance** : chaque échéance traitée est retenue sous la clé unique
  `(modèle, échéance)` dans la transaction de ce qu'elle produit ; le planificateur rejoué, redémarré, lancé deux fois en
  même temps ou sur deux répliques ne crée rien de plus ; un brouillon supprimé ne se refait pas ; une pause ne se
  rattrape pas (les échéances tombées pendant la pause sont retenues « sautées ») ; un numéro n'est consommé que par une
  facture écrite.
- **AC-5 — Le brouillon** : le dirigeant liste ses brouillons, les relit, les corrige (client, lignes), les supprime, ou
  les **émet** (`Idempotency-Key`) : le numéro `FAC-` suivant de la série de la PME est donné à l'émission, jamais avant ;
  un brouillon ne s'émet qu'une fois (émissions concurrentes : une facture, un numéro).
- **AC-6 — Rien ne se crée sans le dire** : en mode `EMISE`, une émission refusée pour une raison métier (mention
  manquante, taux hors barème) devient un brouillon qui porte son motif, jamais une échéance perdue ; une organisation
  dont `facturation` n'est plus en service ne reçoit rien (l'échéance est retenue « sautée », avec son motif).
- **AC-7 — Lecture croisée** : une PME ne voit ni ne touche les modèles et les brouillons d'une autre (404) ; un cabinet
  ne voit que les siens ; le salarié (`CLIENT_MEMBRE`) et l'associé n'agissent pas (403) ; l'associé lit deux chiffres
  dans la vue de la PME (factures qui reviennent, brouillons à relire).

## Décisions retenues par défaut (contestables)

- **D-1187-1 — Le jour de la première échéance est le jour du modèle** : pas de champ `jour` séparé (FE-177 le
  proposait) — il ne pourrait que contredire la première échéance. L'échéance de rang n est la première plus n
  périodes (1, 3 ou 12 mois), au jour de la première, bornée au dernier jour du mois (jamais cumulée : 31/01, 28/02,
  31/03). La première échéance est aujourd'hui au plus tôt, dans un an au plus tard ; la fin, s'il y en a une, n'est pas
  avant la première.
- **D-1187-2 — Une échéance traitée, une ligne** : `facturation_echeances_recurrentes_pme`, clé unique
  `(organisationId, modeleId, echeance)`, issue `BROUILLON`, `EMISE`, `SAUTEE` (motif `PAUSE` ou
  `FACTURATION_INACTIVE`) ou `SUPPRIMEE` ; elle s'écrit **dans la transaction** du brouillon, ou de la facture et de son
  numéro. C'est son existence, pas son issue, qui interdit une seconde génération. La facture planifiée porte en plus la
  clé d'idempotence `recurrente:<modeleId>:<echeance>` (unique par organisation, le filet de 1185).
- **D-1187-3 — Le curseur** : le modèle garde le rang de sa prochaine échéance et sa date (index du balayage) ; il
  avance après chaque échéance traitée, sous condition (deux passages concurrents : l'un avance, l'autre trouve la ligne
  déjà écrite et passe). Un passage traite au plus douze échéances par modèle (un rattrapage plus long continue au
  passage suivant).
- **D-1187-4 — Le planificateur** : un balayage toutes les heures (`FACTURATION_RECURRENTES_INTERVALLE_MS`, 3 600 000 par
  défaut ; 0 : arrêté), un passage à la fois par instance, sans verrou entre répliques (la clé unique tranche) ;
  « aujourd'hui » est le jour UTC de l'horloge du service (Lomé = UTC). La facture émise par le planificateur est datée
  du jour où elle est émise (jamais antidatée à l'échéance manquée) ; son échéance de paiement suit le délai de la PME.
- **D-1187-5 — Pause, reprise, arrêt** : la pause suspend la génération ; à la reprise, les échéances tombées pendant la
  pause (avant le jour de la reprise) sont écrites `SAUTEE` (`PAUSE`) et le curseur passe à la première échéance du jour
  ou d'après ; l'arrêt est définitif (un modèle arrêté ne reprend pas ; on en programme un autre). `TERMINE` est **lu**
  (plus aucune échéance avant la fin), aucun travail ne l'écrit.
- **D-1187-6 — Le brouillon de facture** : collection `facturation_brouillons_pme`, sans numéro ni mentions (elles se
  jugent à l'émission) ; statuts `BROUILLON`, `EMIS`, `SUPPRIME`. L'émission passe par le chemin commun de 1185 et 1186 :
  dans la transaction du numéro, le brouillon passe `BROUILLON → EMIS` sous condition, l'échéance passe `EMISE` ; index
  unique partiel `brouillonId` sur les factures de la PME. Supprimer un brouillon retient l'échéance `SUPPRIMEE`.
- **D-1187-7 — Le mode `EMISE` sans jeton** (Q-D-52) : le planificateur n'a pas le jeton du dirigeant, et la fiche
  légale de la PME ne se lit qu'avec lui (D-1185-11). Elle est donc lue à la source **à la programmation et à chaque
  reprise** d'un modèle `EMISE`, avec le jeton du dirigeant, et gardée dans le modèle ; les émissions planifiées
  l'impriment. Tout le reste (paramètres du cabinet, barème, mentions, délai de la PME) est relu dans la transaction du
  numéro, comme pour une émission à la main. Un modèle `BROUILLON` ne lit rien : l'émission du brouillon par le
  dirigeant lit la fiche avec son jeton.
- **D-1187-8 — Le repli en brouillon** : une émission planifiée refusée pour une raison métier
  (`MENTION_OBLIGATOIRE_MANQUANTE`, `TAUX_DE_TVA_HORS_BAREME`, `PAYS_SANS_BAREME_DE_TVA`, `FACTURATION_PME_NON_OUVERTE`)
  devient un brouillon qui porte le motif (« à relire ») ; aucun numéro consommé. Une panne technique (base, transaction)
  n'écrit rien : le passage suivant reprend l'échéance.
- **D-1187-9 — Les droits** : `facturation:facture:emettre` pour tout (programmer, lire, suspendre, reprendre, arrêter
  un modèle ; lire, corriger, supprimer, émettre un brouillon) : c'est le droit du dirigeant de 1185 ; ni droit neuf, ni
  changement dans `auth-service`. Le cabinet ne lit que deux chiffres de la vue de la PME (`recurrentesActives`,
  `brouillonsARelire`, le bloc du bandeau de FE-177).
- **D-1187-10 — L'offre en service, au passage** : le planificateur lit l'état du module de l'organisation
  (`EtatDesModules`, comme la garde : `ACTIVE` et non expirée) ; sinon l'échéance est retenue `SAUTEE`
  (`FACTURATION_INACTIVE`) — rien ne se crée pour une offre coupée, et rien ne se rattrape à son retour.
- **D-1187-11 — Une facture source, un modèle vivant** : une facture de la PME n'a qu'un modèle actif ou en pause à la
  fois (`409 MODELE_DEJA_PROGRAMME`, index unique partiel) ; arrêté, on peut en programmer un autre. Un modèle qui ne
  produira plus rien (terminé, ou en pause et sa fin passée) lâche sa facture quand on la reprogramme ; il ne change pas
  autrement. *Amendée le 24/12 (prospera-ventes-service #28, brouillon) : un modèle terminé la retenait, il fallait
  l'arrêter d'abord.*
- **D-1187-12 — Aucun fait neuf, aucune Créance** : comme 1185 et 1186, la facture de la PME ne publie rien et n'ouvre
  pas de Créance (1188 : relances et lien de paiement ; 1189 : faits portant le dossier). La facture garde son origine
  (`brouillonId`, `modeleId`, `echeanceDuModele`).

## Contrat (annoncé avant le code)

Sous `/api/v1/facturation/pme/{dossierId}`, garde du module `facturation`, ouvertes au client (jeton `espace-client`,
son dossier), toutes `facturation:facture:emettre` ; refus de la garde inchangés.

- **`POST /modeles-recurrents`** — corps `{ factureSourceId?, client?, lignes?, periodicite: MENSUELLE | TRIMESTRIELLE |
  ANNUELLE, premiereEcheance?: AAAA-MM-JJ, finLe?: AAAA-MM-JJ | null, mode?: BROUILLON | EMISE }` : `factureSourceId`
  **ou** `client` et `lignes` (ceux de la facture de 1185) ; `premiereEcheance` exigée sans facture source. 201 la vue
  `{ modeleId, dossierId, statut: ACTIF | SUSPENDU | ARRETE | TERMINE, periodicite, premiereEcheance, finLe, mode,
  client, lignes, tva, montantHtMineur, montantTvaMineur, montantTtcMineur, devise, factureSourceId,
  factureSourceNumero, prochaineEcheance, derniereEcheance, generees, creeLe, creePar, suspenduLe, arreteLe,
  revision }`.
- **`GET /modeles-recurrents`** (les plus récents d'abord, 100 au plus) ; **`GET /modeles-recurrents/{modeleId}`** (la
  vue `+ echeances` : les 24 dernières traitées, `{ echeance, issue, motif, brouillonId, factureId, factureNumero, le }`).
- **`POST /modeles-recurrents/{modeleId}/suspension`**, **`…/reprise`**, **`…/arret`** — 200 la vue.
- **`GET /brouillons`** (à relire, les plus anciennes échéances d'abord, 100 au plus) ; **`GET /brouillons/{brouillonId}`**
  — la vue `{ brouillonId, dossierId, statut: BROUILLON | EMIS | SUPPRIME, modeleId, echeance, motif, client, lignes,
  tva, montantHtMineur, montantTvaMineur, montantTtcMineur, devise, creeLe, factureId, factureNumero, revision }`.
- **`PUT /brouillons/{brouillonId}`** `{ client, lignes }` (brouillon seul) — 200 ; **`DELETE /brouillons/{brouillonId}`**
  (brouillon seul) — 204.
- **`POST /brouillons/{brouillonId}/emission`** — en-tête `Idempotency-Key` (8 à 128). 201 la facture de 1185 (`+
  brouillonId`, `modeleId`, `echeanceDuModele`, `rejeu`).
- Refus : `400 MODELE_RECURRENT_INVALIDE` (`details.champs`), `FACTURE_PME_INVALIDE`, `CLE_D_IDEMPOTENCE_MANQUANTE` ;
  `404 FACTURATION_PME_INCONNUE`, `MODELE_RECURRENT_INCONNU`, `BROUILLON_INCONNU`, `FACTURE_INCONNUE` (facture source) ;
  `409 FACTURATION_PME_NON_OUVERTE`, `MODELE_DEJA_PROGRAMME` (`details.modeleId`), `MODELE_NON_MODIFIABLE`
  (`details.statut`), `BROUILLON_DEJA_EMIS` (`details.factureId`, `factureNumero`), `BROUILLON_SUPPRIME`,
  `MENTION_OBLIGATOIRE_MANQUANTE`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE` ; `422 TAUX_DE_TVA_HORS_BAREME`,
  `PAYS_SANS_BAREME_DE_TVA` ; `503 FICHE_DU_DOSSIER_INDISPONIBLE` (programmation ou reprise d'un modèle `EMISE`).
- **Vue de la PME** (`GET /facturation/pme/{dossierId}`) : `+ recurrentesActives`, `brouillonsARelire` (champs ajoutés).
- **Facture de la PME** : `+ brouillonId`, `modeleId`, `echeanceDuModele` (`null` pour une facture émise à la main ou
  convertie d'un devis).
- Configuration : `FACTURATION_RECURRENTES_INTERVALLE_MS` (0 à 86 400 000 ; 3 600 000 par défaut ; 0 : planificateur
  arrêté).
- Aucun fait neuf ni changé ; aucun droit neuf ; manifeste inchangé. Collections neuves
  `facturation_modeles_recurrents_pme`, `facturation_echeances_recurrentes_pme` (index unique `(organisationId,
  modeleId, echeance)`), `facturation_brouillons_pme` ; index unique partiel `brouillonId` sur `facturation_factures_pme`.

## Fichiers communs (D-L8-1)

`ventes` (D titulaire) : `src/config/configuration.ts` et `src/config/env.validation.ts`
(`FACTURATION_RECURRENTES_INTERVALLE_MS`) ; `src/modules/facturation/facturation.module.ts` (deux contrôleurs, deux
services). Aucun manifeste changé, aucune migration (index Mongoose), aucune dépendance (le planificateur est un
`setInterval`, patron du PDF de 1065), aucun Dockerfile.

## Demandes

- **→ A** (information) : les types de « Factures qui reviennent » et « Facture à relire » se génèrent de l'OpenAPI
  vivant de `ventes` ; le banc « Le temps passe » de la maquette n'a pas d'équivalent public (le planificateur suit
  l'horloge du service).

## Nommé pour plus tard

- L'envoi de la facture émise au client (« émise et envoyée ») : avec le lien de paiement et les relances (1188).
- Les faits de la facture et le `dossierId` (1189) ; un jeton de service vers `dossier-service` pour relire la fiche
  légale à chaque émission planifiée (Q-D-52).
- Modifier un modèle (on l'arrête et on en programme un autre) ; un modèle porté par un dirigeant qui perd son droit.

## Livré (2026-12-02)

- **prospera-ventes-service #21** (`dev` `99beb36`) : `src/modules/facturation/pme/recurrentes/` (calendrier en
  fonctions pures `recurrence.ts`, schémas des modèles, des échéances traitées et des brouillons, service des modèles
  et des brouillons, `PlanificateurDesRecurrentes`, contrôleurs `modeles-recurrents` et `brouillons`) ;
  `FacturationsDesPme.emettreLeBrouillon` et `emettreALEcheance` sur le chemin commun d'émission de 1185 et 1186 ; vue
  de la PME `recurrentesActives`, `brouillonsARelire` ; facture `brouillonId`, `modeleId`, `echeanceDuModele`. Communs
  (annoncés) : configuration, validation d'environnement (`FACTURATION_RECURRENTES_INTERVALLE_MS`), module
  `facturation`. Aucun manifeste, aucune migration, aucun fait, aucune dépendance, aucun Dockerfile.
- **prospera-ventes-service #20** (`dev` `7261d5e`, en tête de la story, demande de B, D-1185-12) : la recette de 1185
  n'OUVRE plus `facturation` avec `zone-franche-togo@1.1` ni ne le dépose au registre (catalogue #126 : `facturation`
  sans famille de référentiels, `422 REFERENTIEL_NOT_APPLICABLE`).

## Preuves

- **Node 24** (archive git de `a11181a`, MongoDB 7 en jeu de répliques sur un réseau `grp-d-1187`) : intégration
  **21/21 suites (224 tests)**, dont `recurrentes-pme-http` **5/5** (mode `BROUILLON` : programmée depuis une facture,
  brouillon sans numéro à l'échéance, rejoué sans doublon, corrigé, émis une fois ; pause sautée, panne rattrapée dans
  l'ordre, arrêt définitif ; mode `EMISE` : facture à l'échéance, **quatre répliques concurrentes ⇒ une facture, un
  numéro**, repli en brouillon nommé, fin du modèle ; offre coupée ⇒ `SAUTEE` `FACTURATION_INACTIVE` ; lecture croisée,
  droits, corps invalides), `devis-pme-http` et `facturation-pme-http` verts ; unitaires **73/73 suites (838 tests)** ;
  e2e **2/2 (32)** ; `npm run build`.
- **Mutations** : service **13/13** rouges sur leur assertion (intégration Node 24) — S4 « la pause se rattrape »
  survivait (le planificateur relisait les sautées sans rien créer, l'index unique tranchait) : tuée par une assertion
  de plus (`dejaTraitees: 0` au passage qui suit la reprise) ; S5 « offre coupée ignorée » réécrite pour compiler
  (`noUnusedLocals`) ; fonctions pures **10/10** (Node 25, trois réécrites pour compiler).
- **Node 25** : `tsc`, lint des fichiers touchés, unitaires `pme` 92 verts.
- **Pile `grp-d`** (ventes `a11181a`, auth, dossier, notification, kyc, catalogue, paiement de `origin/dev` ; §1.5) :
  recette `facturation-pme` de 1185 rejouée sans référentiel à OUVRIR (D-1185-12) : **6/6**, **BILAN-1185 31/31** (installation seule par le moteur, garde, `FAC-2026-000143`, 20 émissions concurrentes sans trou, lecture croisée, aucun secret sur 18) ; `ventes` **healthy**, aucune `UnknownDependenciesException`, routes `modeles-recurrents` montées (7) et `brouillons` (6), `GET …/modeles-recurrents` sans jeton `401` ; `down -v`.
- **Verrou Docker** : 14:38 → 14:44 (Node 24 et mutations), 14:49 → 15:02 (final), 15:04 → 15:32 (images de la pile,
  **coupé à 28 min** par la consigne des 30 min, C en attente), 15:56 → 16:06 (images restantes), 16:15 → 16:20
  (recette) ; rendu à chaque fois par `trap EXIT`, 90 s au moins avant toute reprise ; aucun conteneur `grp-d`.

## Pièges

- **Une construction de la pile sur un poste chargé** : `npm ci` du catalogue a pris plus de 9 min ; construire les
  images en deux sessions plutôt que dépasser 30 min sous le verrou (`SERVICES=… pile.sh construire`).
- **Une mutation survivante derrière une clé unique** : avec le curseur non avancé à la reprise, le planificateur
  rejoue les échéances de la pause, la clé `(modèle, échéance)` les refuse et rien ne se crée — le comportement visible
  est le même, seul le bilan du passage le trahit (`dejaTraitees`). L'assertion porte sur le bilan.
- **`noUnusedLocals`** : un mutant qui court-circuite une expression (`true || …`) laisse un import sans usage et ne
  compile pas ; garder l'expression d'origine derrière `Date.now() > 0 ||`.
- **Le planificateur balaie toute la base** : dans les bancs, arrêter les modèles d'un scénario avant le suivant.
