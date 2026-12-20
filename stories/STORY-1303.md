# STORY-1303 : les promesses de paiement, déplacées de `paiement` vers le recouvrement ; une promesse non tenue relance

Status: in-progress (poste 2) — fiche écrite le 2026-12-20 **avant le code**.

**Épic :** EPIC-235 (`epics-distributeur-2026-11-13.md`). **Exigences :** **FR-118** (la promesse de paiement), AD-27 (la migration du module `promesses`
codé dans `paiement`, « tâche d'épic, sans perte »). **Dépôts :** `prospera-recouvrement-service` (module `recouvrement`, sous-dossier `promesse/`) **et**
`prospera-paiement-service` (retrait du module `promesses` ; PR à part). **Dépend de :** STORY-1302 (`RelanceService`, `ExecuteurDePalier`), 1301 (l'échelle),
1300 (le journal du dossier) ; **empilée sur `MNV-1302`** (PR recouvrement #5, elle-même sur #4 `MNV-1301`, sur #3 `MNV-1300` ; notification #108 à fusionner avant #5 ;
**rien n'est fusionné**). **Débloque :** 1304 (le blocage : l'outbox posée ici est la sienne ; une promesse avec pièce est une condition de déblocage, FR-119), 1307 (le résultat de
visite « promesse », FR-102). **Hors 1303 :** le blocage du crédit, le résultat de visite côté `terrain`, le paiement depuis le dossier (1305, **retirée par l'utilisateur
le 20/12 : on ne s'y appuie pas**), les écrans (D).

**Numérotation des FR.** La liste de l'utilisateur dit « FR-117, 118 ». Dans le PRD, **FR-117 est la probabilité de recouvrement** (déjà servie par 1301 pour la file du jour,
D-1301-7) ; **la promesse est FR-118**. 1303 réalise FR-118 en entier, sauf ce qui dépend d'un module absent (D-1303-15).

**Sources :** PRD distributeur `#### FR-118` (et FR-102 « un résultat promesse crée la même promesse ») ; PRD `paiement` FR-P28 (la promesse), FR-P29 (le constat) ; amendement `paiement` du
2026-11-13 §1.6 (« le module `promesses` migre vers `recouvrement`… sans perte… `paiement` ne garde que le constat… `recouvrement` publie `recouvrement.promesse.changed@1` »)
et sa ligne de recette (« les promesses existantes sont toutes présentes dans `recouvrement` après la migration ; `paiement` publie encore le constat ») ; spine distributeur AD-27
(« `recouvrement` écrit la promesse ; la tenue est **constatée** par `paiement` ; le module `promesses` est **migré**, pas ratifié »), AD-9 (faits), AD-21 ; manifeste `recouvrement`
(C5 : publie `recouvrement.promesse.changed@1`, consomme `paiement.promesse.constatee` ; C7 : droit `recouvrement:promesse:enregistrer`) ; STORY-265/266 (le code migré), STORY-1301
(D-1301-9 : la promesse remet le dossier dans la file), STORY-1302 (`RelanceService`).

## Pourquoi

Aujourd'hui la promesse « Kiosque du Port paiera 300 000 le 20 » s'écrit dans `paiement`, sur une créance, sans rapport avec le dossier : le recouvrement ne la voit pas, et quand elle
n'est pas tenue personne ne relance. 1303 **déplace l'écriture** de la promesse dans le recouvrement (sur le dossier, sur la Créance), laisse à `paiement` ce qu'il sait seul faire :
**constater** à la date ce qui est réellement rentré ; et **fait de la promesse rompue un acte** : le dossier retourne dans la file, l'escalade monte d'un palier, la relance part.

## Inventaire des consommateurs de l'ancien module (fait avant tout retrait, 2026-12-20)

Recherche (`/promesses`, `promesse.enregistree`, `promesse.constatee`, `promessesEnCours`, `EnregistrerPromesse`, `PromesseVue`) dans **tous les dépôts de l'espace de travail** (`prospera-app`,
fronts, `ventes`, `notification`, `terrain`, `microfinance`, `assurance`, `plateforme`, `recette`, `stories`, jeux de démonstration, manifestes) :

- **Consommateurs HTTP de `POST|GET /creances/{id}/promesses` : aucun.** Ni `prospera-app` (aucun client BFF), ni les fronts, ni `prospera-recette`, ni les jeux de démonstration, ni les graines de `paiement`. Seuls l'écran des restants
  (`GET /creances/{id}/restants`, champ `promessesEnCours`) et les tests e2e de `paiement` (`promesses.e2e-spec.ts`, `recette-uj1`) s'en servent.
- **Consommateurs de faits : aucun.** `paiement.promesse.enregistree` et `paiement.promesse.constatee` figurent au catalogue de faits (`prospera-plateforme/contrats/distributeur/catalogue-faits.json`, copie dans `ventes`) avec
  `consommateurs: []` ; `notification` n'en consomme aucun. **Seul `recouvrement` consomme `paiement.promesse.constatee`** (son manifeste, depuis l'amendement).
- **Manifeste `paiement`** : publie `paiement.promesse.enregistree` et `paiement.promesse.constatee`, mentionne les promesses dans la phrase de désinstallation ; droit `paiement:encaissement:declarer` « (… promesse) ».
- **Conséquence : aucun consommateur hors de ma portée ne dépend de l'ancienne route** ; le retrait ne casse rien en silence. Le catalogue de faits (`prospera-plateforme`, `ventes`) garde une ligne
  `paiement.promesse.enregistree` devenue sans publieur : à retirer par le groupe qui tient ce catalogue (demande écrite au journal, D-1303-14).
- **Données existantes : à vérifier au poste 1 sur les bases réelles.** Le code (STORY-265/266) a été mis en service, mais `paiement` n'a aucune Organisation en production (production fermée, STORY-668) ; la collection
  `promesses` ne contient que des données d'essai. Par prudence, la migration est **codée et idempotente** (D-1303-9).

## Décisions retenues par défaut (contestables)

- **D-1303-1 — La promesse est un enregistrement du recouvrement, sur la Créance, dans le dossier.** `{ id, organisationId, dossierId, creanceId, tiersId, devise, montantPromisMineur, datePromise (jour
  `AAAA-MM-JJ`), canal (APPEL | VISITE | SMS | WHATSAPP | COURRIEL | AUTRE, la liste de `paiement`), note?, accordEcrit? { pieceId }, visiteId?, auteur, enregistreeLe, etat, constat?, grâce?, revision, origine }`.
  `etat` : `EN_COURS`, `EN_GRACE` (rompue la première fois : 24 h pour rattraper, D-1303-5), `TENUE`, `PARTIELLEMENT_TENUE`, `ROMPUE`, `ANNULEE`. Une promesse **n'est pas de l'argent** : elle n'entre dans aucun reste dû (règle de
  `paiement` conservée). Une promesse sur une Créance, jamais sur un dossier entier : seul le constat par Créance est mesurable.
- **D-1303-2 — Enregistrer : `POST /dossiers/{id}/promesses`** `{ creanceId?, montantMineur?, datePromise, canal, note?, accordEcrit?, visiteId? }`, droit **`recouvrement:promesse:enregistrer`**, portée d'écriture, `Idempotency-Key`,
  `201` ; l'auteur est la personne (le backend le garde). Règles (refus nommés, une phrase chacun) : dossier **ouvert** (`409 DOSSIER_CLOS`) ; la Créance est **celle du dossier** et **due** (`creanceId` facultatif **si le dossier n'a qu'une
  Créance due**, sinon `422 CREANCE_A_CHOISIR` avec la liste) ; **montant** : à défaut, **le reste dû de la Créance** ; strictement positif, **au plus le reste dû** (`422 MONTANT_SUPERIEUR_AU_RESTE_DU` : promettre plus que dû n'a pas de sens) ;
  **date** : un jour **au plus tôt aujourd'hui** (UTC) et **au plus 90 jours** plus loin (`422 DATE_INVALIDE`, `PROMESSE_TROP_LOINTAINE`) ; **une seule promesse en cours par Créance** (`409 PROMESSE_DEJA_EN_COURS` : l'annuler d'abord) ;
  **accord écrit** : si le Tiers a **déjà deux promesses rompues** (`ROMPUE`) ou plus, une pièce (`accordEcrit.pieceId`) est exigée (`422 ACCORD_ECRIT_REQUIS`, FR-118). Clé : `PROMESSE:<Idempotency-Key>` ; un rejeu rend la même promesse.
  Au journal : `PROMESSE_ENREGISTREE` (charge : promesseId, creanceId, montant, jour, canal, **sans la note**), qui pose le statut `PROMESSE_EN_COURS` (registre de 1300, déjà déclaré) : le dossier sort de la file du jour (D-1301-9).
- **D-1303-3 — Lire : `GET /dossiers/{id}/promesses`** → `{ promesses: [...], fiabilite }` (l'un des trois droits de lecture, portée de lecture). **`fiabilite` = promesses tenues ÷ promesses faites**, du **Tiers** (toutes ses promesses constatées, tous
  dossiers confondus), **avec leur nombre** : `{ tenues, faites, rompues, taux }` ; **sans promesse constatée, `taux: null`** et le texte dit « aucune promesse » (jamais 0 %). Une promesse `EN_COURS`, `EN_GRACE` ou `ANNULEE` n'est pas « faite » ; une promesse
  `PARTIELLEMENT_TENUE` est « faite » et n'est **pas** tenue. La note n'apparaît qu'ici, jamais au journal ni sur le bus.
- **D-1303-4 — Annuler : `POST /promesses/{id}/annulations`** `{ motif }` (10 caractères au moins), droit `recouvrement:promesse:enregistrer`, portée d'écriture : seule une promesse `EN_COURS` s'annule (`409 PROMESSE_NON_ANNULABLE`) ; `PROMESSE_ANNULEE` au journal
  (effet : le dossier redevient `OUVERT`, il revient dans la file), l'auteur et le motif gardés ; la promesse annulée ne compte ni tenue ni rompue. Le constat tardif d'une promesse annulée est sans effet.
- **D-1303-5 — Le constat est de `paiement`, la conséquence est du recouvrement.** À la date promise (**fin de journée UTC**, pour qu'un versement du jour tienne la promesse), `paiement` somme l'argent confirmé entré **depuis l'enregistrement** sur la Créance
  (le code de STORY-266, conservé) et publie `paiement.promesse.constatee` (`sort` : `TENUE` | `PARTIELLEMENT_TENUE` | `NON_TENUE`, `montantConstateMineur`). `recouvrement` le consomme (groupe `recouvrement-service.promesses`) : `TENUE` → promesse `TENUE`,
  `PROMESSE_TENUE` au journal (le dossier redevient `OUVERT` ; s'il est soldé, la clôture automatique de 1300 le clôt) ; `PARTIELLEMENT_TENUE` ou `NON_TENUE` : **si c'est la première fois pour ce Tiers** (aucune promesse antérieure `ROMPUE` ou `PARTIELLEMENT_TENUE`),
  la promesse passe `EN_GRACE` pour **24 h** (réglage `PROMESSE_GRACE_HEURES`, FR-118 « paramétrable ») : le dossier **reste** `PROMESSE_EN_COURS`, rien ne part ; à la fin de la grâce (reprise horaire), le recouvrement relit la Créance qu'il tient
  (`restantCertainMineur`) : ce qui est rentré **depuis le constat** s'ajoute au montant constaté, et le sort final est recalculé par la **même règle** que `paiement` (`>=` promis : `TENUE`). Sinon, pas de grâce : le sort est final tout de suite. Un constat rejoué
  ne change rien (même état final) ; un constat d'une promesse inconnue (celle d'un autre module, d'avant la migration non faite) est ignoré avec son motif.
- **D-1303-6 — Une promesse rompue relance l'escalade (`Fini quand`).** Sort final `ROMPUE` (aucun versement) : `PROMESSE_ROMPUE` au journal (effet `EN_RELANCE` : le dossier revient dans la file, comme 1301 l'a annoncé), puis **remontée d'un palier** : `palierSuivant`
  (fonction pure de `echelle.ts`) donne le palier d'**au-dessus** de celui où le dossier est (le plus haut de : celui que le retard atteint, celui déjà consigné) ; il est consigné `PALIER_ATTEINT` (clé `PALIER:<code>`, charge `montee: { cause: 'PROMESSE_ROMPUE', promesseId }`) et
  **exécuté par l'exécuteur du palier** si AUTO (la relance de 1302 aujourd'hui, le blocage de 1304 demain) ; si ce palier est `A_VALIDER` (visite, direction), il attend la décision d'un humain **et** une relance part tout de même au dernier palier de relance, par
  `RelanceService.relancerDepuisUnPalier` (clé `PROMESSE:<id>:ROMPUE`). Déjà au sommet : relance au dernier palier de relance. `PARTIELLEMENT_TENUE` final : `PROMESSE_PARTIELLEMENT_TENUE` (effet `EN_RELANCE`), **relance au palier courant, sans montée** (il manque le reste, pas la parole).
  Le reste du dossier est inchangé : un dossier clos n'est pas relancé.
- **D-1303-7 — Le rappel la veille (FR-118).** La reprise horaire envoie, **pour les promesses `EN_COURS` dont la date est demain**, un rappel par `RelanceService` (clé `PROMESSE:<id>:VEILLE`, **un par promesse**, jamais pour une promesse tenue ou annulée), au canal et avec le contact de 1302. Palier synthétique
  `PROMESSE_VEILLE` (AUTO, `WHATSAPP_SINON_SMS`, gabarit **`relance-douce`** faute de gabarit dédié : voir Q-PO-1303-2).
- **D-1303-8 — Les faits.** `recouvrement` **publie** `recouvrement.promesse.changed@1` (état absolu : `organisationId`, `promesseId`, `revision`, `dossierId`, `creanceId`, `tiersId`, `devise`, `montantPromisMineur`, `datePromise`, **`constatLe`** (fin de journée, ISO), `canal`, `etat`,
  `avecPiece`, `enregistreeLe`, jamais la note) par une **outbox** `recouvrement_evenements_sortants` écrite à la suite de chaque changement (idempotente par `(promesseId, revision)` ; la reprise ré-émet une révision non émise : un fait n'est jamais perdu par une panne entre l'état et l'outbox) ; **c'est
  l'outbox de 1304** (`recouvrement.credit.bloque@1`…) : posée ici, nommée, générique. Le **relais Kafka** (`RelaisDeLOutbox`, port `ProducteurDeFaits`, adaptateur du client Confluent) est écrit, éprouvé avec un producteur doublé, branché au balayage horaire ; **sa preuve sur un vrai broker est au poste 1**. `recouvrement`
  **consomme** `paiement.promesse.constatee` (déjà au manifeste). `paiement` **consomme** `recouvrement.promesse.changed@1` (groupe `paiement.promesses`), c'est ce qui lui apprend quoi constater.
- **D-1303-9 — Migration, sans perte, idempotente.** Les promesses déjà dans `paiement` (collection `promesses`) sont reprises par un **script de reprise** (`npm run reprise:promesses`, lit un export JSON Lines de la collection ou la base de `paiement` par `PAIEMENT_MONGODB_URI`, écrit dans `recouvrement_promesses`) :
  chaque promesse garde **son identifiant** (`promesseId` = l'`_id` de `paiement`, donc l'enregistrement de constat de `paiement` correspond sans rien recopier chez lui), `origine: 'MIGRATION'`, l'**état traduit** (`EN_COURS`→`EN_COURS`, `TENUE`, `PARTIELLEMENT_TENUE`, `NON_TENUE`→`ROMPUE`), le constat conservé, l'auteur `saisiePar`, le
  **dossier** retrouvé (ou ouvert) par la Créance (`creanceId` identique des deux côtés, `source:sourceId`) ; **sans dossier** (Créance soldée, jamais projetée) : la promesse est reprise **sans dossier** (`dossierId: null`) et **comptée dans le rapport** (rien n'est perdu, rien n'est inventé). Idempotente (clé `MIGRATION:<id>`),
  rapport `{ lues, reprises, dejaPresentes, sansDossier, refusees: [{ id, motif }] }`. Les promesses migrées ne s'écrivent pas au journal (pas de dossier ouvert) sauf si un dossier ouvert les attend (alors `PROMESSE_ENREGISTREE` est consigné avec la date d'origine).
- **D-1303-10 — Le retrait côté `paiement` (PR `MNV-1303` de `prospera-paiement-service`).** Retirés : `POST /creances/{id}/promesses` et `GET /creances/{id}/promesses` (**la route n'existe plus : `404`**, rien ne répond), le cas d'usage `EnregistrerLaPromesse`, la saisie (`preparerLEngagement`, `exigerUneCreanceNonSoldee`), le DTO d'enregistrement, le fait
  `paiement.promesse.enregistree`, leurs tests. **Gardés, c'est « le constat »** : le registre des promesses **réduit à ce qu'il constate** (un enregistrement `{ promesseId, creanceId, montantPromis, datePromise, enregistreeLe, sort, montantConstate }` **alimenté seulement** par le fait de `recouvrement`), la veille à la date, `constaterLeSort`, le fait
  `paiement.promesse.constatee` (graphie inchangée), `promessesEnCours` de l'écran des restants (il se lit désormais du constat : même chiffre, source nouvelle). Nouveau : `ConsommateurDesPromesses` (groupe `paiement.promesses`) qui enregistre ou met à jour le constat (idempotent par `(promesseId, revision)`) et programme la veille ; une promesse `ANNULEE` n'est plus constatée.
  Manifeste `paiement` amendé **à la source** (version 1.7.0 → 1.8.0 : ne publie plus `paiement.promesse.enregistree`, consomme `recouvrement.promesse.changed@1`), recopié à l'octet là où il est copié.
- **D-1303-11 — Ce que 1307 (le résultat de visite « promesse », FR-102) utilisera, nommé.** La porte est **la même route** : `POST /dossiers/{id}/promesses` avec `canal: 'VISITE'` et `visiteId` (le jeton de l'agent, son `Idempotency-Key` = la clé de la visite) ; la promesse garde la visite qui l'a produite et apparaît « dans la visite de
  l'agent » par `GET /dossiers/{id}/promesses?visiteId=`. Le lien côté `terrain` (appeler cette route à la clôture) est **la demande de 1303 à 1307**, écrite au journal ; **1303 ne le code pas**.
- **D-1303-12 — Droits, portée, organisation.** L'organisation vient du jeton ; la portée est celle de 1300 (échec fermé, `404` hors portée). Le consommateur du constat et la reprise n'ont pas d'utilisateur : l'organisation vient du fait, jamais d'un paramètre ; auteur système `SYSTEME:PROMESSE` pour les actes sans personne (constat, fin de grâce, rappel).
  Aucun droit neuf (`recouvrement:promesse:enregistrer` est au manifeste).
- **D-1303-13 — Configuration.** `PROMESSE_GRACE_HEURES` (24), `PROMESSE_HORIZON_JOURS` (90), `KAFKA_PROMESSES_GROUP_ID` (`recouvrement-service.promesses`) ; `paiement` : `KAFKA_PROMESSES_GROUP_ID` (`paiement.promesses`). **Collections neuves :** `recouvrement_promesses`, `recouvrement_evenements_sortants`.
  Manifeste `recouvrement` amendé **à la source** : `consomme` inchangé (déjà `paiement.promesse.constatee`), la phrase « les promesses… portées par paiement » corrigée en « le constat de la tenue », copié à l'octet, empreinte et commit mis à jour.
- **D-1303-14 — Ce qui n'est pas de 1303 et à qui on le demande.** (a) **→ 1307** : l'appel de la route à la clôture d'une visite « promesse ». (b) **→ le groupe qui tient le catalogue de faits** : retirer `paiement.promesse.enregistree` du catalogue (`prospera-plateforme/contrats/distributeur`, copie `ventes`). (c) **→ poste 1** : le relais Kafka, les deux
  consommateurs, la reprise des promesses sur les bases réelles. (d) **→ notification** : un gabarit dédié « rappel de promesse » (Q-PO-1303-2).
- **D-1303-15 — Ce que 1303 ne fait pas de FR-118.** La **mise en demeure** après deux promesses rompues (le texte dit « accord écrit exigé » : c'est tout ce qui est exigé ici) ; l'**alerte** à la direction (1304) ; la **fiche « mauvais payeur » à deux promesses rompues** de l'IMF (le compteur de rompues est exposé, la fiche est une autre story) ; la promesse **par l'agent hors ligne** (1307).

## ⚠ Contrats (annoncés avant le code)

**`prospera-recouvrement-service`** (`/api/v1/recouvrement`, additif) :

- `POST /dossiers/{id}/promesses` `{ creanceId?, montantMineur?, datePromise, canal, note?, accordEcrit?: { pieceId }, visiteId? }` + `Idempotency-Key` → `201 { promesse }` ; `404 DOSSIER_INTROUVABLE` ; `409 DOSSIER_CLOS | PROMESSE_DEJA_EN_COURS` ; `422 CREANCE_A_CHOISIR |
  MONTANT_SUPERIEUR_AU_RESTE_DU | DATE_INVALIDE | PROMESSE_TROP_LOINTAINE | ACCORD_ECRIT_REQUIS | CREANCE_SOLDEE`. Droit `recouvrement:promesse:enregistrer`.
- `GET /dossiers/{id}/promesses[?visiteId=]` → `{ promesses: [{ promesseId, creanceId, montantPromisMineur, devise, datePromise, canal, etat, auteur, enregistreeLe, note?, accordEcrit?, visiteId?, constat?, grâce?, origine }], fiabilite: { tenues, faites, rompues, taux | null, texte } }`.
- `POST /promesses/{id}/annulations` `{ motif }` → `200 { promesse }` ; `409 PROMESSE_NON_ANNULABLE`.
- `POST /promesses/reprise` (droit `recouvrement:regle:definir`, `200`) → `{ rappels, grâces, emises }` (le minuteur l'appelle aussi) ; le relais de l'outbox est joué par le balayage horaire.
- Faits de journal neufs : `PROMESSE_TENUE`, `PROMESSE_PARTIELLEMENT_TENUE`, `PROMESSE_ROMPUE`, `PROMESSE_ANNULEE` ; `PROMESSE_ENREGISTREE` (déjà au registre de 1300) porte la charge ci-dessus ; `PALIER_ATTEINT` peut porter `montee`.
- **Publie** `recouvrement.promesse.changed@1` (état absolu, clé de partition `promesseId`) ; **consomme** `paiement.promesse.constatee` (groupe `recouvrement-service.promesses`, charge : `{ promesseId, creance, sort, montantPromisMineur, montantConstateMineur, devise, datePromise, constateeLe }`, `orgId`).
- Collections neuves : `recouvrement_promesses`, `recouvrement_evenements_sortants`. Configuration : D-1303-13. Script : `npm run reprise:promesses`.

**`prospera-paiement-service`** (PR `MNV-1303`, **RETRAIT** annoncé) :

- **RETIRÉS** : `POST /api/v1/paiement/creances/{id}/promesses` et `GET …/promesses` (ils répondaient `201`/`200` ; ils répondent `404`), le fait `paiement.promesse.enregistree`. **Aucun consommateur trouvé** (inventaire ci-dessus).
- **Gardés** : `paiement.promesse.constatee` (graphie et charge inchangées), `promessesEnCours` de `GET /creances/{id}/restants` (source : le constat).
- **Neuf** : consomme `recouvrement.promesse.changed@1` (groupe `paiement.promesses`).
- **Ordre de fusion** : `recouvrement` (la chaîne #3 → #4 → #5 → 1303) **avant** `paiement` 1303 : tant que le recouvrement ne publie pas, `paiement` retiré ne saurait plus rien enregistrer ; l'inverse (le recouvrement publie, `paiement` encore ancien) est sans danger (l'ancien module ignore le fait).
- **→ 1304** : l'outbox (`SortieDeFaits.ecrire`, `RelaisDeLOutbox`) est réutilisable telle quelle ; `ExecuteurDePalier` : la montée d'un palier passe par le même chemin que le balayage.
- **→ 1307** : D-1303-11.
- **→ groupe du catalogue de faits** : retirer `paiement.promesse.enregistree` du catalogue (D-1303-14 b).

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1303-1** — une promesse rompue **monte d'un palier** (et le palier AUTO s'exécute) ; une promesse **partielle** relance sans monter. Défaut : cela (FR-118 dit « rompue » pour la montée, « partielle » est une autre conversation).
- **Q-PO-1303-2** — le rappel de la veille et la relance après une promesse non tenue **réutilisent les gabarits de 1302** (`relance-douce`, ceux du palier) : un gabarit dédié « rappel de promesse » est une demande à `notification`. Défaut : réutiliser.
- **Q-PO-1303-3** — la **grâce de 24 h** s'applique à la **première** promesse non tenue (rompue **ou** partielle) d'un Tiers ; la deuxième est jugée tout de suite. Défaut : cela.
- **Q-PO-1303-4** — **une seule promesse en cours par Créance** (il faut annuler la première pour en prendre une autre) ; au plus **90 jours** d'horizon ; montant **au plus** le reste dû. Défaut : cela.
- **Q-PO-1303-5** — la fiabilité compte **par Tiers**, toutes ses promesses constatées ; la partielle est « faite », pas « tenue ». Défaut : cela.
- **Q-PO-1303-6** — les promesses existantes dans `paiement` : script de reprise idempotent, promesse sans dossier gardée **sans dossier** et signalée. Défaut : cela (aucune base réelle n'en porte, à vérifier au poste 1).

## Critères d'acceptation

- **AC-1 (enregistrer)** : « Kiosque du Port paiera 300 000 le 20 » s'enregistre depuis le dossier (201, auteur = la personne, dossier `PROMESSE_EN_COURS`, absent de la file) ; montant par défaut = reste dû ; refus nommés (clos, hors portée `404`, date passée ou au-delà de 90 jours, montant > reste dû, deuxième promesse en cours, Créance à choisir) ; rejeu de la même `Idempotency-Key` = la même promesse.
- **AC-2 (accord écrit)** : un Tiers qui a deux promesses rompues ne peut en enregistrer une troisième sans pièce (`ACCORD_ECRIT_REQUIS`) ; avec pièce, elle est enregistrée et son fait porte `avecPiece: true`.
- **AC-3 (constat)** : `TENUE` → `PROMESSE_TENUE`, le dossier est `OUVERT` (et clos si soldé) ; `PARTIELLEMENT_TENUE`/`NON_TENUE` d'une **première** fois → `EN_GRACE` 24 h, rien ne part ; fin de grâce : un versement entre-temps tient la promesse, sinon sort final ; un constat rejoué, inconnu, ou d'une promesse annulée est sans effet.
- **AC-4 (une promesse non tenue relance)** : sort final `ROMPUE` → `PROMESSE_ROMPUE` (dossier `EN_RELANCE`, dans la file), palier **supérieur** consigné et exécuté si AUTO (une relance part), jamais deux fois (rejeu : rien) ; palier suivant `A_VALIDER` : une relance part quand même au dernier palier de relance ; partielle : relance sans montée ; dossier clos : rien.
- **AC-5 (veille)** : la veille de la date, **un** rappel part par promesse en cours ; pas pour une promesse tenue, annulée ou d'un dossier clos ; un second passage n'en envoie pas.
- **AC-6 (fiabilité)** : tenues ÷ faites avec le nombre ; sans promesse constatée : « aucune promesse », `taux: null` ; partielle = faite non tenue ; en cours/annulée ne comptent pas.
- **AC-7 (migration)** : toutes les promesses de `paiement` sont dans `recouvrement` avec leur identifiant, leur état traduit et leur constat ; deux passages = rien de plus ; une promesse sans dossier est reprise et comptée ; `NON_TENUE` devient `ROMPUE`.
- **AC-8 (l'ancien module ne répond plus)** : `POST|GET /creances/{id}/promesses` de `paiement` répondent `404` (test e2e) ; le fait `paiement.promesse.enregistree` n'est plus publié ; le constat (`paiement.promesse.constatee`) l'est encore pour une promesse venue du fait de `recouvrement`.
- **AC-9 (outbox et faits)** : chaque changement de promesse écrit un fait `recouvrement.promesse.changed@1` complet, sans la note, **une fois par révision** ; la reprise ré-émet ce qui manque ; le relais publie `EN_ATTENTE` → `PUBLIE` et ne republie pas.

## Preuves attendues (poste 2, sans Docker)

`eslint --max-warnings 0`, `tsc --noEmit`, build, tests unitaires (règles pures, service avec dépôts en mémoire, constat, grâce, montée de palier, fiabilité, migration, relais avec producteur doublé, lecture du fait, contrôleur par HTTP avec les vraies gardes), **contrats de dépôt** (promesses, outbox) joués sur la copie en mémoire
**et sur un `mongod` local lancé sans Docker** (`test:int`, en jeu de répliques, arrêté après), **mutations rouges** sur les règles neuves ; côté `paiement` : lint, `tsc`, build, unitaires, e2e en mémoire, le test que l'ancienne route répond 404. **À prouver sur le poste 1** : `docker compose up` des deux services, le relais sur un vrai broker, les deux consommateurs Kafka (groupes
`recouvrement-service.promesses`, `paiement.promesses`), la veille BullMQ de `paiement` programmée par le fait, la reprise des promesses sur les bases réelles.


## Livraison (poste 2, 2026-12-20)

- **PR de code** (non fusionnées) : `prospera-recouvrement-service` **#6** (`MNV-1303`, base `MNV-1302`, empilée sur #5, #4, #3) ; `prospera-paiement-service` **#141** (`MNV-1303`, base `dev`, le retrait). Docs : prospera-stories #1673 (fiche), #1677 (manifestes amendés à la source : `recouvrement` 1.0.1, `paiement` 1.8.0).
- **Prouvé sans pile** : eslint `--max-warnings 0`, `tsc`, `nest build` (les deux dépôts) ; recouvrement : unitaires 749/749 (dont les 2 invariants Kafka, rejoués avec une doublure locale du binding, hors dépôt, jamais commitée) ; `test:int` **63/63** sur MongoDB 7.0 en jeu de répliques lancé localement sans Docker (puis arrêté) : contrats `promesses` et outbox sur base réelle, index uniques, et pour la première fois `dossiers`, `echelle`, `relances` (leurs tests d'index étaient rouges : la base se fermait à la fin du dernier contrat, avant eux ; corrigé) ; paiement : unitaires et e2e du périmètre verts, invariants Kafka rejoués avec doublure (écriture de promesse sortie de l'inventaire de la piste, 13e consommateur). **Mutations rouges** : `>=` du sort, grâce (premiere fois), date passée, horizon, accord écrit, fiabilité, versement pendant la grâce, montée jamais, montée non idempotente, palier courant, promesse annulable par le journal, rompue hors file. Défaut trouvé par le test HTTP et corrigé à la source : la conversion implicite du `ValidationPipe` de production écrasait le tableau de la migration.
- **Écarts à la fiche** : l'enveloppe de l'outbox porte `orgId` (celle du socle) et la charge `organisationId` ; la migration est une route (`POST /recouvrement/promesses/migration`, lots de 500, extended JSON accepté), sans script `npm run reprise:promesses` (un export de la collection `promesses` s'y poste tel quel).
- **Reste au poste 1** : `docker compose up` (câblage Nest réel de `PromesseService`, `RelaisDeLOutbox`, `ConsommateurDesConstats`, `PromessesRecuesConsumer`) ; le relais Kafka et les deux consommateurs (`recouvrement-service.promesses`, `paiement-promesses`) sur un vrai broker ; la veille BullMQ de `paiement` programmée par le fait ; la reprise des promesses sur les bases réelles (exporter `promesses`, rejouer `POST /recouvrement/promesses/migration` **avant** de fusionner le retrait) ; recopie du manifeste `paiement` 1.8.0 au catalogue (`npm run manifestes:copier`) et retrait de `paiement.promesse.enregistree` du catalogue de faits (`prospera-plateforme`, copie dans `ventes`).
- **Ordre de fusion** : notification #108, recouvrement #3, #4, #5, **#6**, puis paiement **#141** (sinon plus aucune promesse n'est écrite nulle part). Rebase sur `dev` après chaque fusion.
- **→ 1304** : base `MNV-1303` ; l'outbox (`DepotDeSortie.ecrire`, `RelaisDeLOutbox`) et `EscaladeService.monter` / `situation` sont réutilisables ; `regles.ts` porte `PROMESSE_*` (la promesse n'est plus annulable par « annuler la dernière action »).
- **→ 1307** : le résultat de visite « promesse » appelle `POST /recouvrement/dossiers/{id}/promesses` avec `canal: VISITE` et `visiteId`.
