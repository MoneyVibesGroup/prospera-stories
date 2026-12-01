# STORY-1178 : les commentaires sur une pièce, une demande ou une écriture

Status: in-progress — fiche et contrat annoncés avant le code (2026-12-01) — lot 8 de D, n° 7

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 7. « Fini quand » : un fil par objet ; auteur, date,
mention d'un membre ; lu ou non lu ; un commentaire ne modifie jamais l'objet ; le client ne commente que les objets de
son dossier. Lecture d'une écriture par la route de la comptabilité (→ B, pour information).
**Épic :** EPIC-278 · **Points :** 5 · **Dépend de :** STORY-1174 ✅ (et 1175, 1176, 1177, livrées).
**Maquettes :** FE-167 (point 5 « Les commentaires » : un fil par pièce, demande ou écriture ; mentions ; lu / non lu ;
un fil d'écriture est interne ; écart 7 : « Mentions : notification à brancher (D) »), FE-168 (point 4 « Messages » :
le dirigeant voit les fils de pièce et de demande et y répond, jamais un fil d'écriture ; AC-4, AC-6).
**Dépôts :** `document-service` (`prospera-ocr-service`, titulaire D, `_wt-d-document`, `origin/dev` `c8501c4`) ;
`prospera-notification-service` (titulaire D, `_wt-d-notif`, `origin/dev` `e6e68c4`) ; `prospera-comptabilite-service`
en lecture seule (B). Aucun changement dans `auth-service`, `dossier-service` ni `prospera-plateforme`.

**Rituel (01/12)** : aucune demande neuve à D chez A, B, C sur ces dépôts ; la demande de A (30/11, bloc FE-166 → 172,
point (2) « notifications de mention ») est servie par cette story.

## Ce qui existait déjà

- **`document-service`** : la porte des dossiers (`DossierGate`, `filtrePorteeDossier` : associé = toute
  l'organisation ; collaborateur = son portefeuille ; client = les dossiers de son jeton ; 404 sinon) ; les pièces
  (`piece_extractions`, `trouverPieceDesDossiers` : origine `CLIENT` ou `CABINET`, déposant) ; les demandes de pièces
  (1176, `trouver`) ; l'audience `espace-client` gardée (`@OuvertAuClient`, 403 `ESPACE_CLIENT_HORS_PORTEE`) ; l'outbox
  et les faits `document.demande-de-pieces.*` (1177) ; le relais du jeton du membre vers un autre service
  (`JetonDuMembre`, `GET /moi/droits` de la GED).
- **`comptabilite`** : `GET /api/v1/dossiers/{d}/exercices/{e}/ecritures/{id}` (STORY-962, D-958-9 : ouverte à tout
  membre dont la portée couvre le dossier ; 404 `DOSSIER_INTROUVABLE` hors portée, `ECRITURE_INTROUVABLE`). Elle lit déjà
  `document-service` avec le jeton du membre (`?pieceId=`, STORY-962 et lot de factures 1097) : 1178 fait le chemin
  inverse, sans rien changer chez B.
- **`notification`** : le consommateur des faits de 1177 (`document.demande-de-pieces.*`), le port `ClientsDuDossier`
  (route interne d'`auth-service`, comptes client activés d'un dossier, avec leur rôle), la porte interne
  `demanderUnMessageInterne` (cloche et e-mail à un membre actif de l'organisation), la projection `OrgMembre` (rôle du
  membre dans l'organisation ; un compte client y est `TENANT_USER`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Un fil par objet** : pièce du dossier, demande de pièces du dossier, écriture d'un exercice du dossier. Le fil
  naît au premier commentaire ; deux premiers commentaires simultanés sur le même objet donnent un seul fil.
- **AC-2 — Le commentaire** porte son auteur (identifiant, côté cabinet ou client), sa date, son texte, ses mentions,
  son rang dans le fil ; les commentaires se lisent dans l'ordre.
- **AC-3 — La mention** ne prévient qu'un membre qui a accès au dossier (et, pour un client, à l'objet) : associé de
  l'organisation, collaborateur affecté au dossier, compte client activé du dossier. Cloche et e-mail, sans texte du
  commentaire, sans nom, sans lien ; un fait rejoué ne fait partir aucun message de plus.
- **AC-4 — Lu ou non lu, par lecteur** : chaque lecteur a ses non-lus par fil ; marquer lu ne touche pas les autres
  lecteurs ; deux marquages simultanés ne perdent rien.
- **AC-5 — Un commentaire ne modifie jamais l'objet** : ni la pièce, ni la demande, ni l'écriture (lectures seules).
- **AC-6 — Le client** ne lit et ne commente que les fils des objets de son dossier qu'il voit (les pièces qu'il voit,
  les demandes non closes) ; jamais un fil d'écriture ; lecture croisée : autre dossier, autre cabinet, collaborateur hors
  portée ⇒ 404 au corps identique à l'inexistant, rien d'écrit.
- **AC-7 — Conservation** : un commentaire ne s'efface ni ne se modifie (aucune route, aucune suppression au dépôt).

## Décisions retenues par défaut (contestables)

- **D-1178-1 — Module `echanges` de `document-service`**, hors de `ged`. Collections `fils_de_commentaires` (un fil par
  `orgId, dossierId, objet.type, objet.id`, index unique), `commentaires` (index unique `filId, rang`),
  `lectures_de_fils` (une ligne par `filId, lecteurId`, index unique). Le commentaire vit chez `document`.
- **D-1178-2 — Les objets** : `PIECE` (`id` = l'identifiant de la pièce du dossier, celui que rendent les listes de
  pièces), `DEMANDE` (une demande de pièces ; un commentaire sur une ligne va au fil de la demande), `ECRITURE` (`id` de
  l'écriture et `exerciceId`, obligatoire). L'objet est vérifié dans le dossier à chaque commentaire écrit (pièce :
  `trouverPieceDesDossiers` ; demande : `trouver`) ; inconnu ou d'un autre dossier ⇒ 404 `OBJET_INTROUVABLE`.
- **D-1178-3 — L'écriture se lit chez la comptabilité, avec le jeton du membre relayé** (chemin inverse de STORY-962) :
  `GET {COMPTABILITE_SERVICE_URL}/dossiers/{d}/exercices/{e}/ecritures/{id}` ; 200 dont `id` et `dossierId` concordent
  ⇒ elle existe dans la portée du membre ; 404 ou 400 ⇒ 404 `OBJET_INTROUVABLE` ; délai dépassé (`COMPTABILITE_SERVICE_DELAI_MS`,
  défaut 3 000), réseau, autre statut, réponse hors contrat, adresse non configurée ⇒ 503 `COMPTABILITE_INDISPONIBLE`
  (jamais « l'écriture existe sans doute »). Vérifiée à chaque commentaire écrit, pas à la lecture du fil (la porte des
  dossiers suffit, le fil est déjà borné au dossier). Rien ne change chez B.
- **D-1178-4 — Ce que voit le client** : jamais un fil d'écriture (interne, FE-167 Q4, FE-168 AC-4) ; le fil d'une
  pièce que le client voit (le dirigeant : les pièces déposées par le client au dossier ; un salarié : les siennes,
  D-1175-1) ; le fil d'une demande non close (comme `GET /espace-client/demandes`). Hors de ce qu'il voit : 404
  `FIL_INTROUVABLE` ou `OBJET_INTROUVABLE`, au corps identique à l'inexistant. Il commente ces mêmes objets, et
  seulement eux.
- **D-1178-5 — Aucun effacement, pas même logique** : un commentaire ne se modifie ni ne s'efface (aucune route,
  aucune suppression dans le dépôt, garde statique). Un commentaire erroné se corrige par un autre, comme une écriture
  validée se contre-passe (Q-D-47).
- **D-1178-6 — Un commentaire ne modifie jamais l'objet** : le module ne reçoit des pièces et des demandes que des
  lectures (ports en lecture seule) ; une garde statique le vérifie, et les tests relisent l'objet après commentaire.
- **D-1178-7 — Le rang et l'ordre** : chaque commentaire prend le rang suivant du fil par incrément atomique du
  compteur du fil (deux commentaires simultanés : deux rangs distincts). Le fil est rendu dans l'ordre des rangs,
  500 commentaires au plus par lecture (nommé : la pagination) ; la liste des fils, 200 au plus.
- **D-1178-8 — Lu ou non lu, par lecteur** : `luJusqua` (un rang) par fil et par lecteur, monté par `$max` (jamais
  redescendu), créé par upsert avec reprise sur clé dupliquée (piège connu des upserts concurrents). Écrire un
  commentaire marque le fil lu jusqu'à lui pour son auteur. `nonLus = dernierRang − luJusqua`. Marquer lu :
  `POST …/fils/{f}/lecture` (jusqu'au dernier rang au moment de l'appel) ; la lecture du fil (`GET`) ne marque rien.
- **D-1178-9 — Les mentions dans le commentaire** : 0 à 10 identifiants (24 hexadécimaux), dédoublonnés, l'auteur
  retiré ; gardées telles qu'écrites. **La décision « a-t-il accès ? » se prend chez `notification`**, qui tient les
  sources : les comptes client du dossier (route interne d'`auth-service`, 1177, avec le rôle) ; le rôle dans
  l'organisation (`OrgMembre` : `TENANT_ADMIN` = associé, accès à tout dossier) ; l'affectation du dossier
  (responsable et contributeurs, que `document` met dans le fait depuis sa projection) ; la portée client de l'objet
  (dans le fait). Un mentionné sans accès n'est pas prévenu (journal `MENTION_HORS_DOSSIER`, sans texte ni coordonnée).
  `document` ne sait pas qui est associé ni qui est client d'un dossier : il ne refuse donc pas une mention à
  l'écriture (contrat du commentaire inchangé) ; la mention d'un membre sans accès ne fait rien partir.
- **D-1178-10 — Le fait `document.commentaire.mentionne` v1**, publié par l'outbox dans la transaction du commentaire,
  seulement s'il y a au moins une mention ; `eventId` déterministe (le commentaire) ; clé de partition l'organisation.
  Charge : `organisationId`, `dossierId`, `filId`, `commentaireId`, `objetType`, `auteurId`, `mentionnes` (1 à 10),
  `collaborateurs` (responsable et contributeurs du dossier ; vide pour le dossier du cabinet), `porteeClient`
  (`AUCUNE` | `TOUS` | `DIRIGEANTS_ET_DEPOSANT`), `deposantId` (le client qui a déposé la pièce). Jamais le texte, un
  nom, une coordonnée. Schéma source dans `contrat/schemas/`.
- **D-1178-11 — `notification` prévient le mentionné** (groupe `notification-commentaires`, clé
  `commentaire-mention:<eventId>`) : cloche et e-mail par la porte interne ; modèle système `commentaire-mention`
  (fr, en ; variable `objet` : « une pièce », « une demande de pièces », « une écriture » ; ni texte, ni nom, ni
  lien). Règle : compte client du dossier ⇒ prévenu si `porteeClient` le couvre (`TOUS` ; `DIRIGEANTS_ET_DEPOSANT` :
  dirigeant, ou salarié déposant) ; sinon associé (`TENANT_ADMIN`) ⇒ prévenu ; sinon collaborateur ⇒ prévenu s'il est
  dans `collaborateurs` ; sinon rien. Lecture d'auth non configurée ou en panne : les mentions de membres du cabinet
  partent, celles qui exigeraient de savoir si c'est un client sont rejouées (erreur technique : le fait est relu).
- **D-1178-12 — Routes.** Cabinet (`TENANT_ADMIN`, `TENANT_USER`, porte des dossiers) : `GET /dossiers/{d}/fils`
  (filtres `objetType`, `objetId`), `GET /dossiers/{d}/fils/{f}`, `POST /dossiers/{d}/commentaires`,
  `POST /dossiers/{d}/fils/{f}/lecture`. Client (`@OuvertAuClient`, D-1175-3 pour le dossier) :
  `GET /espace-client/fils`, `GET /espace-client/fils/{f}`, `POST /espace-client/commentaires`,
  `POST /espace-client/fils/{f}/lecture`. Le BFF relaie (STORY-1179). Les huit routes entrent au recensement de la
  portée (`dossier-portee-collaborateur`) ; les quatre du client à l'invariant de l'espace client.
- **D-1178-13 — Dossier archivé** : les fils se lisent et se marquent lus ; aucun commentaire neuf (409
  `DOSSIER_ARCHIVE`, comme un dépôt).
- **D-1178-14 — Le texte** : 1 à 2 000 signes après retrait des blancs de bord ; jamais journalisé.
- **D-1178-15 — L'auteur** se rend par son identifiant et son côté (`CABINET` | `CLIENT`) ; le nom se résout par
  l'écran (FE-167, FE-168), comme ailleurs dans `document-service`.

## Questions au PO

- **Q-D-46** — Le fil d'une pièce déposée par le cabinet est-il visible du client ? Choix retenu par défaut : **non**
  (le client ne voit pas cette pièce, D-1175-1) ; le cabinet commente une pièce du client, ou une demande, pour lui parler.
- **Q-D-47** — Un commentaire peut-il être effacé ou masqué par son auteur ? Choix retenu par défaut : **non** (D-1178-5).

## Contrat annoncé avant le code

- Routes `document-service` (D-1178-12) : réponses `FilDeCommentairesDto` (`id`, `dossierId`, `objet { type, id,
  exerciceId? }`, `visibleAuClient`, `commentaires` (nombre), `dernierLe`, `nonLus`, `luJusqua`), `FilLuDto` (le fil
  et `commentaires[]` : `id`, `rang`, `auteur { userId, cote }`, `le`, `texte`, `mentions[]`, `lu`),
  `CommentaireEcritDto` (`fil`, `commentaire`). Corps `POST …/commentaires` : `{ objet { type, id, exerciceId? }, texte,
  mentions? }` (+ `dossierId` facultatif côté client). Refus : 400 `OBJET_INVALIDE`, `TEXTE_INVALIDE`,
  `MENTION_INVALIDE` ; 404 `DOSSIER_INTROUVABLE`, `OBJET_INTROUVABLE`, `FIL_INTROUVABLE` ; 409 `DOSSIER_ARCHIVE` ;
  503 `COMPTABILITE_INDISPONIBLE`.
- Fait `document.commentaire.mentionne` v1 (D-1178-10), publié par `document-service`, consommé par `notification`
  (groupe `notification-commentaires`).
- Modèle système `commentaire-mention` (in-app, e-mail ; fr, en).
- Variables d'environnement : `COMPTABILITE_SERVICE_URL`, `COMPTABILITE_SERVICE_DELAI_MS` (document) ;
  `KAFKA_COMMENTAIRES_GROUP_ID` (notification, défaut `notification-commentaires`).
- Manifeste `notification` 1.3.0 (`prospera-stories`, `manifestes/`) : `consomme` gagne
  `document.commentaire.mentionne@1` ; → B : recopie au catalogue.

## Suivante

STORY-1179 (le BFF de l'espace client : relais `/espace-client/…`, dont les fils de 1178).
