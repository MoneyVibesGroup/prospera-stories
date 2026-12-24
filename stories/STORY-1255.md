# STORY-1255 : la finalité « repères sectoriels » au registre des consentements, et la recette de l'IA du cabinet

Status: in-progress (2026-12-22) — code écrit et prouvé sans Docker, passe Docker en file (« Livré » ci-dessous). Lot 10 de B,
n° 18 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 18 ; identifiant réservé par le plan). Story neuve : aucune PR
du poste 2.

**Épics :** EPIC-157 (consentements), EPIC-260 (recette de l'IA) · **Points :** 5 · **Proposition :** P8 · **Rempart :** R6
**Dépôts :** `prospera-plateforme` (étiquette `contrats-agent-v1.15`), `agent-instance`, `centrale-service`,
`prospera-recette` ; et deux dépôts de B que la story touche de peu : `prospera-dossier-service` (la lecture que l'écran
appelle, D-1255-6) et `prospera-apprentissage-service` (recopie du schéma du registre, D-1255-9).
**Dépend de :** 1199 (le registre), 1201 et 1202 (exports, garde), 1174 (le jeton du client du cabinet), 1239 (les indicateurs
gardés, C). **Écran :** FE-183 (A), **non fait ici**.
**Sources :** plan du lot 9 §2.3 (P8), §4.2, D-L9-6 ; arbitrage du PO du 16/12, point 11 (Q-B-L8-5 : la version 1 garde trois
finalités, « Repères sectoriels » fait la version 2) ; FE-183 (points 1 et 2, AC-4, D-183-2, D-183-3) ; STORY-1239
(D-1239-5, Q-PO-1239-3) ; spine du moteur AD-13, AD-14 ; `analyse-ia-maquette-2026-12-17.md` lignes 168 et 212 (k ≥ 5).

> ⚠ **PROVISOIRE.** Le texte de l'accord et celui de la clause du cabinet n'ont été relus par aucun juriste. Tant que le
> contrat les marque `PROVISOIRE`, **aucune valeur ne sort** (D-1255-5), même avec tous les accords.

## Pourquoi

Les 19 indicateurs d'un dossier sont gardés à chaque balance validée (1239), sans affichage ni sortie. Pour en faire un jour
des repères de secteur, il faut l'accord de l'entreprise, dossier par dossier, et la clause du cabinet. Cette story pose
l'accord, sa lecture, son retrait et la règle de sortie.

## Ce qui existait déjà

- Le registre (1199) tient une ligne par **organisation** et par finalité, écrite par le DG du cabinet. Rien ne porte un accord
  par **dossier**, ni la voix de l'entreprise cliente. Vocabulaire `1`, liste fermée de trois finalités.
- Le jeton du client du cabinet (1174) : audience `espace-client`, `roleMetier` `CLIENT_DIRIGEANT` ou `CLIENT_MEMBRE`,
  `dossiersClient`, `org` = le cabinet. Il ne porte aucun droit.
- `GET /consentements` de l'exécuteur : réseau interne de l'instance seulement ; aucun écran ne peut l'appeler.
- Le contact est borné à 128 Kio par la centrale : une copie du registre avec une ligne par dossier la dépasserait vers
  300 dossiers et ferait taire l'instance.

## Ce qui doit être vrai à la fin

1. **AC-1** — Vocabulaire `2` : une quatrième finalité, `reperes-sectoriels`, de portée `DOSSIER`. Les trois premières ne
   changent pas ; une ligne donnée sous la version 1, quelle que soit sa finalité, ne vaut jamais pour elle.
2. **AC-2** — Seul le **dirigeant de l'entreprise** (jeton du client, `CLIENT_DIRIGEANT`, le dossier dans `dossiersClient`) donne
   ou retire l'accord de son dossier. Un membre du cabinet, son DG compris, reçoit `ACCORD_RESERVE_A_L_ENTREPRISE`.
3. **AC-3** — L'état de l'accord d'un dossier se lit : donné, à renouveler (texte changé), retiré, jamais donné ; par qui, quand,
   quelle version du texte ; et la clause du cabinet. Registre muet : une erreur, jamais « pas d'accord » ni « accord ».
4. **AC-4** — Une valeur n'entre dans un calcul que si, **au moment du calcul**, l'accord du dossier est en vigueur sur le texte
   courant **et** la clause du cabinet est en vigueur. Tout doute (registre absent ou altéré, gel, réponse hors contrat) ferme.
5. **AC-5** — Seuls des agrégats sortent : au moins 10 entreprises et 3 cabinets par case et par indicateur, aucune entreprise
   au-delà de 30 % du chiffre d'affaires de la case (D-183-3) ; jamais sous le plancher k = 5, quoi que dise le contrat.
   Ni identifiant de dossier, ni cabinet, ni valeur isolée dans ce qui sort.
6. **AC-6** — Un retrait (de l'entreprise ou du cabinet) supprime l'agrégat en attente **avant** d'être écrit ; le calcul suivant
   se fait sans le dossier. Si la suppression échoue, le retrait attend et se rejoue.
7. **AC-7** — Texte `PROVISOIRE` : rien ne sort.
8. **AC-8** — La centrale refuse de garder un agrégat hors contrat (seuil, forme, instance), sans refuser le contact.
9. **AC-9** — Une recette croisée joue le parcours de l'IA du cabinet, dont l'accord et son retrait (écrite ici, jouée à la passe
   Docker).

## Le contrat (annoncé avant le code, « ⚠ Contrats » du journal de B, 2026-12-22)

### Pour l'écran : `prospera-dossier-service`

`GET /api/v1/dossiers/{dossierId}/accord-reperes` — lecture seule. **Droit** : celui de lire le dossier (`TENANT_ADMIN` : tout
dossier du cabinet ; `TENANT_USER` : ses affectations), sans droit neuf. Fermée au jeton du client (`403
ESPACE_CLIENT_HORS_PORTEE`).

```json
{ "dossierId": "…", "finalite": "reperes-sectoriels",
  "accord":  { "etat": "DONNE", "donneLe": "…Z", "donnePar": "<id>", "retireLe": null, "retirePar": null, "versionTexte": "1" },
  "cabinet": { "etat": "ACCEPTEE", "le": "…Z", "par": "<id>", "referenceContrat": "…" },
  "texte":   { "version": "1", "statut": "PROVISOIRE", "corps": "…" },
  "contribue": false, "motifs": ["TEXTE_PROVISOIRE"] }
```

| `accord.etat` | Sens | Champs remplis |
|---|---|---|
| `NON_DONNE` | aucune trace d'un accord. Le registre **ne sait pas** si une demande est partie | aucun |
| `DONNE` | accord en vigueur, sur le texte courant | `donneLe`, `donnePar`, `versionTexte` |
| `A_RENOUVELER` | accord donné sur un texte remplacé depuis : il ne vaut plus | les mêmes |
| `RETIRE` | retiré ; reste visible jusqu'à un nouvel accord | les mêmes, plus `retireLe`, `retirePar` |

- `cabinet.etat` : `ACCEPTEE` ou `ABSENTE` (la clause du contrat d'abonnement ; `le`, `par`, `referenceContrat` à `null`).
- `contribue` : `true` si les valeurs du dossier peuvent entrer dans un agrégat. Sinon `motifs[]`, parmi `ACCORD_NON_DONNE`,
  `ACCORD_A_RENOUVELER`, `ACCORD_RETIRE`, `CLAUSE_DU_CABINET_ABSENTE`, `TEXTE_PROVISOIRE`. Aujourd'hui toujours `false`.
- `donnePar`, `retirePar`, `par` : des identifiants d'utilisateur, jamais un nom (le registre n'en garde pas).
- **Refus** : `404 DOSSIER_INTROUVABLE` (hors portée ou inconnu), `503 REGISTRE_DES_CONSENTEMENTS_INDISPONIBLE` (agent non
  configuré, muet, ou réponse hors contrat). Un `503` n'est **jamais** un état : l'écran dit qu'il ne sait pas.
- **Retrait** : la lecture passe à `RETIRE` dès le tour suivant de l'agent (quelques secondes) ; « le dossier sort au calcul
  suivant, rien de publié n'est recalculé » (FE-183) est exact.
- **Pas de route pour demander l'accord ni pour le donner** : la commande entre par l'échange de l'agent, comme toutes celles
  du registre (D-1199-3), tant que la partie A ne sert pas `POST /api/instance/v1/commandes`. FE-183 n'affiche donc pas de
  bouton « Le demander à … » actif.

### Entre services : `contrats-agent-v1.15` (ajouts seuls)

- `consentements.json` : `vocabulaire` `2` ; `finalites[].portee` (`ORGANISATION` ou `DOSSIER`) ; `reperes-sectoriels` (niveau 3) ;
  `accords` (texte versionné et son statut, commandes, refus, événements, seuils, cas rejoués).
- `commande-consentement@1` : types `ACCORD_DONNER` (`finalite`, `dossierId`, `versionTexte`) et `ACCORD_RETIRER` (`finalite`,
  `dossierId`). Le jeton est celui du client du cabinet.
- `registre-consentements@1` : `vocabulaire` admet `2` ; une organisation porte `accords` facultatif, `{ enVigueur, empreinte }`.
- `agregats-reperes@1` (neuf) et, au contact, `agregatsReperes` facultatif.
- `valeurs-reperes@1` (neuf) : ce que `bilan-service` rendra à l'agent.
- Exécuteur 1.13.0 : `GET /consentements/dossiers/{dossierId}?organisationId=…`. Contact 1.13.0 : `GET …/instances/{id}/reperes`.

**Ordre de déploiement** : centrale et apprentissage d'abord (corps fermés), l'agent ensuite.

### Demande à C (`bilan-service`), non pressante

Une route **interne** que l'agent appellera avec les seuls dossiers dont l'accord est en vigueur :
`POST /api/v1/interne/reperes-sectoriels/valeurs` `{ organisationId, dossierIds[] (1 à 200) }` →
`{ format: "valeurs-reperes@1", organisationId, lignes: [{ dossierId, exercice, codeNaema, referentiel, chiffreAffaires,
indicateurs: [{ code, valeur }] }] }`. Identité de service, jamais un jeton d'utilisateur ; un dossier non demandé ne paraît
pas ; une ligne sans NAEMA ou `NON_APPLICABLE` est omise. Rien ne sort tant que le texte est `PROVISOIRE` : à placer dans un
lot de C, après la relecture juridique. La ligne gardée reste au retrait (Q-PO-1239-3 : confirmé).

## Décisions retenues par défaut (contestables)

- **D-1255-1 — Deux accords, pas un.** L'accord de l'entreprise (par dossier) et la clause du cabinet (ligne d'organisation de
  1199). L'un ne se déduit jamais de l'autre, ni d'une autre finalité.
- **D-1255-2 — Le dirigeant de l'entreprise seul.** Ni le cabinet, ni un salarié du client (`CLIENT_MEMBRE`).
- **D-1255-3 — Le retrait laisse une trace** (qui, quand) jusqu'à un nouvel accord : FE-183 l'affiche.
- **D-1255-4 — Le détail des accords reste sur l'instance.** La copie signée qui part à Money Vibes ne dit que leur nombre et leur
  empreinte (écart assumé à « copie complète » d'AD-13) : aucun identifiant de dossier ni de dirigeant ne sort. Une
  empreinte qui ne correspond plus au détail ferme tout (`REGISTRE_ALTERE`).
- **D-1255-5 — Texte `PROVISOIRE` = sortie fermée.** Les accords s'enregistrent, rien ne part. La relecture juridique publiera une
  version de texte `VALIDE`, et les accords donnés sur l'ancienne passeront `A_RENOUVELER` : ils sont à redonner.
- **D-1255-6 — La lecture de l'écran est à `dossier-service`** : il sait qui voit quel dossier, le front l'appelle déjà, et
  l'agent n'ouvre aucun port au navigateur (AD-1). Variable `AGENT_EXECUTEUR_URL`, facultative ; sans elle, `503`.
- **D-1255-7 — Les seuils** : 10 entreprises, 3 cabinets, 30 % (D-183-3), à faire valider par un juriste ; plancher k = 5 en dur.
  Effectif rendu arrondi au multiple de 5 inférieur, valeurs à trois chiffres significatifs, une sortie tous les 30 jours au
  plus : pour qu'une différence entre deux sorties ne désigne personne.
- **D-1255-8 — Sur site, rien ne sort** : l'instance d'un seul cabinet n'atteint jamais 3 cabinets. Pas d'agrégat partiel.
- **D-1255-9 — `apprentissage-service` recopie le schéma du registre** : sans cela, il refuserait toute copie de vocabulaire `2`
  et bloquerait les exports de 1201 et 1202.

## Hors périmètre

L'écran (FE-183) ; la route qui dépose une commande et l'espace du dirigeant ; la demande d'accord et la lettre de mission ;
la route de `bilan-service` (C) ; les classes de taille ; l'écran « par rapport au secteur ».

## Livré (2026-12-22, sans Docker)

| Dépôt | PR | État |
|---|---|---|
| `prospera-plateforme` | #75, `ff08cc4` → dev `6f3124e` | **fusionnée**, étiquette `contrats-agent-v1.15` |
| `centrale-service` | #20, `8d2f32e` → dev `04ad63d` | **fusionnée** |
| `prospera-apprentissage-service` | #3, `40a43da` → dev `a49f581` | **fusionnée** |
| `agent-instance` (0.17.0) | #19, `c952bf5`, empilée sur #18 (1269) | brouillon : image à construire |
| `prospera-dossier-service` | #79, `a62f827` | brouillon : `docker compose up` et suites Kafka à jouer |
| `prospera-recette` | #46, `db4be83` | brouillon : la recette n'a jamais tourné |

**Preuves sans Docker** (Node 24, poste Windows)

- Plateforme : 1023/1023 (la conformité MongoDB est sautée). Centrale : 224/224, mTLS réel, 10 mutants sur 10.
  Apprentissage : 17/17.
- Agent : 401/401, mTLS réel, 48 mutants sur 48 sur les règles d'accord et de sortie.
- Dossier : 438/438 en e2e, lint et `tsc` 0, 11 mutants sur 12 tués par un test (le 12e est équivalent : même 503).
  jest 2069/2070 : 6 suites sur 126 sont rouges, parce que le binaire natif Kafka est bloqué sur le poste ; elles passent
  avec une doublure du client Kafka.
- Recette : 228/228 aux tests des aides. `npm run verifier` sort en 1 pour un fichier déjà mal formaté sur `dev`
  (`src/profil-de-recette.spec.ts`), non touché ici.

**Jamais exécuté**

- La recette `ia-cabinet` (9 contrôles) et sa surcouche `docker-compose.ia.yml` : ni levée, ni lue par `docker compose config`.
  AC-9 n'est donc qu'écrite. La mesure p95 n'existe pas ; elle ne vaudra que pour le palier P0.
- Les images de l'agent 0.17.0 et de `dossier-service` ; un jeton d'un vrai `auth-service` devant l'agent ; Karapace.
- Un agrégat calculé sur de vraies valeurs : `bilan-service` n'a pas la route, les tests emploient une source écrite pour eux.

**Reste pour la passe Docker**

1. Agent : #18 (1269) d'abord, puis #19 rebasée sur `dev` ; image et tests dans l'image.
2. Dossier : étage `verification` (les suites que le binaire Kafka bloque sur le poste), `docker compose up`, puis fusion.
3. `RECETTE_SURCOUCHES="../../docker-compose.socle.yml;../../docker-compose.ia.yml" npm run recette -- ia-cabinet`, puis fusion.

**Limites connues**

- **Aucun produit ne dépose encore un accord** : la route qui dépose une commande signée du dirigeant et la page de son espace
  n'existent pas. La recette écrit la commande dans l'échange de l'agent. En production, tout dossier se lit `NON_DONNE`.
- **Avant toute sortie réelle** : la relecture du texte, de la clause et des seuils par un juriste, puis une version `VALIDE`.
