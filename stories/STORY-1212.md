# STORY-1212 : Money Vibes est prévenu quand un cabinet dépasse son quota d'archives

Status: done — livré le 2026-12-01 (prospera-notification-service #99, `dev` `0dccd0f` et `e6e68c4`) ; fiche annoncée avant le code (prospera-stories #1180, `main` `4dad6ff`) — lot 8 de D, n° 6 bis (amendement du 01/12)

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 6 bis. « Fini quand » : les membres actifs
`TENANT_ADMIN` de l'organisation `ORGANISATION_PLATEFORME_ID` reçoivent une cloche et un e-mail (modèle système
`archives-quota-depasse-plateforme`) : nom et pays du cabinet, volume et quota, aucun identifiant interne ; clé
`archives:<eventId>:plateforme`, un seul envoi par fait ; aucune liste d'adresses en configuration ; rien ne change dans
la GED ; le passage d'une organisation à l'autre est borné à ce seul modèle (garde).
**Épic :** EPIC-267 · **Points :** 2 · **Source :** AP-51 de A (« Money Vibes en est prévenu »), D-1166-11 de C,
recommandation de D (journal de D, « Réponses », 01/12).
**Dépôt :** `prospera-notification-service` (titulaire D, `_wt-d-notif`, `origin/dev` `6ed0c01`). Aucun autre dépôt :
ni la GED (`document-service`), ni `auth-service`.

**Rituel (01/12)** : aucune demande neuve à D chez A, B, C sur ce dépôt.

## Ce qui existait déjà

- Le consommateur `alertes-archives` (STORY-1166 de C) lit `ged.quota.depasse@1` (`organisationId`, `volumeOctets`,
  `quotaOctets`) et prévient les associés actifs du cabinet (`archives-quota-depasse`, cloche et e-mail, clé
  `archives:<eventId>`) par la porte interne (`demanderUnMessageInterne`), qui vérifie que le destinataire est membre
  actif de l'organisation où l'`Envoi` s'écrit et résout son adresse projetée de l'IdP.
- Les read-models locaux d'identité : `org_membres` (appartenances, rôle, statut ; `identity.membership.changed`) et
  `org_profils` (pays et fondateur ; `identity.org.created` / `.updated`, qui portent aussi le `name` de
  l'organisation, jusqu'ici non projeté).
- `ORGANISATION_PLATEFORME_ID` (configuration `appelsDeService.organisationPlateforme`) : déjà lu par la porte de la
  plateforme et la route des envois directs.

## Ce qui doit être vrai à la fin (critères)

| AC | Critère |
|---|---|
| AC-1 | Un `ged.quota.depasse` d'un cabinet ⇒ cloche et e-mail à chaque membre actif `TENANT_ADMIN` de l'organisation `ORGANISATION_PLATEFORME_ID`, `Envoi` écrit dans l'organisation de la plateforme, modèle `archives-quota-depasse-plateforme` ; les associés du cabinet sont prévenus comme avant (1166 inchangée). |
| AC-2 | Le message dit le nom et le pays du cabinet, le volume et le quota (« 20,4 Go pour 20 Go ») ; aucun identifiant interne (ni organisation, ni fait). |
| AC-3 | Clé `archives:<eventId>:plateforme` ; un fait rejoué ne fait rien partir de plus. |
| AC-4 | Aucune adresse en configuration : les destinataires sont lus au moment du fait ; un membre suspendu, un autre rôle ou le `TENANT_ADMIN` d'une autre organisation ne reçoit rien. |
| AC-5 | Garde : seul ce chemin écrit un `Envoi` dans une autre organisation que celle du fait, et seulement de ce modèle ; aucun autre fait `ged.*` ne prévient la plateforme. |
| AC-6 | Rien ne change dans la GED ni dans `auth-service` ; aucun fait, aucune route neuve. |

## Décisions retenues par défaut (contestables)

- **D-1212-1 — Les destinataires sont lus dans le read-model local `org_membres`**, le même que 1166 lit pour les
  associés du cabinet : appartenances actives de rôle `TENANT_ADMIN` de l'organisation plateforme, triées. Aucun appel à
  `auth-service` (la route interne de 1177 sert les comptes client d'un dossier, pas les membres d'une organisation ;
  aucune route neuve). Un départ de l'équipe se gère dans l'IdP, rien en configuration.
- **D-1212-2 — Le nom du cabinet vient du read-model local `org_profils`**, qui projette désormais le `name` de
  `identity.org.created` et `.updated` dans un champ `nom` (le pays y est déjà). Écartés : enrichir le fait (la GED ne
  publie aucune raison sociale, D-1123-5, et « rien ne change dans la GED ») ; une lecture à `auth-service` (route neuve).
  Le champ est **lu par ce seul chemin**, jamais servi par une route : `org_profils` ne devient pas un annuaire. Une
  mise à jour sans nom n'efface pas celui qu'on tient (comme le pays).
- **D-1212-3 — Nom ou pays pas encore projeté** (organisation créée avant cette story et jamais mise à jour depuis) : le
  message part quand même, avec « nom non connu » ou « pays non connu » ; la console de l'archivage (AP-51) les dit.
  Le pays s'écrit en code ISO (« TG »).
- **D-1212-4 — Un seul chemin passe d'une organisation à l'autre** : `PrevenirLaPlateformeService` (module
  `alertes-archives`), et seulement pour `ged.quota.depasse` avec le modèle `archives-quota-depasse-plateforme`. Garde
  statique : tout appel à la porte interne nomme l'organisation du fait, sauf cet unique appel, au modèle de la
  plateforme ; le domaine refuse tout autre fait.
- **D-1212-5 — Les deux volets sont indépendants** : le cabinet d'abord (1166, inchangé), puis la plateforme, même quand
  le cabinet n'a aucun associé actif. Un refus métier (destinataire, canal) est journalisé et les autres partent ; une
  panne technique remonte et Kafka rejoue le fait (les clés d'idempotence des deux volets tiennent).
- **D-1212-6 — Rien ne part à la plateforme** si `ORGANISATION_PLATEFORME_ID` est absent ou mal formé (journal
  `PLATEFORME_NON_CONFIGUREE`), si le fait est périmé (72 h, D-1166-9), ou si le cabinet du fait est l'organisation de
  la plateforme elle-même (ses associés l'ont déjà reçu).
- **D-1212-7 — Le manifeste `notification` ne change pas** : il ne liste pas les modèles système, et `consomme` porte
  déjà `ged.quota.depasse@1` et `identity.org.*`. Pas de montée de version, rien à demander à B.

## Contrat annoncé avant le code

Aucun fait, aucune route, aucun schéma publié ne change. Fichiers communs de `prospera-notification-service` (D-L8-1) :
`src/modules/read-models/` (`org_profils` gagne `nom`, projection), l'inventaire des modèles système (50) et les gardes
qui le ferment (porteur de secret, porte interne). Aucune dépendance, aucun Dockerfile, aucune migration (le champ est
facultatif).

## Livré

prospera-notification-service **#99**, fusionnée en « Rebase and merge » : `0dccd0f` (domaine `alerte-plateforme.ts`,
`PrevenirLaPlateformeService`, modèle système et textes fr/en, `org_profils.nom`, gardes, pile de preuve
`scripts/recette/1212/`) et `e6e68c4` (deux contrôles du pilote corrigés, voir Preuves) ; départ `6ed0c01`, `dev` n'a
pas bougé : arbre fusionné identique à la branche éprouvée. Conforme à l'annonce (« ⚠ Communs ») : aucun fait, aucune
route, aucune dépendance, aucun Dockerfile, aucune migration ; manifeste `notification` inchangé (1.2.0, D-1212-7) ; ni
la GED ni `auth-service` touchés.

## Preuves

| AC | Preuve |
|---|---|
| AC-1 | service (cloche puis e-mail à chaque `TENANT_ADMIN` actif de la plateforme, `Envoi` dans l'organisation de la plateforme) ; consommateur (le cabinet, puis la plateforme) ; pile : Essi et Mawuli reçoivent l'e-mail et la cloche, Awa (associée du cabinet) garde le message de 1166 ; quatre envois dans l'organisation de la plateforme, deux dans le cabinet |
| AC-2 | domaine (`variablesPlateforme`), rendu mot pour mot (`modeles/socle/alerte-plateforme.spec.ts`) ; pile : objet « Quota d'archivage dépassé : Cabinet Kodjo & Associés (TG) » (nom repris de la mise à jour `identity.org.updated`, pays gardé), corps « occupe 20,4 Go pour un quota de 20 Go », ni identifiant ni lien ; cabinet créé sans nom : « nom non connu (CI) » |
| AC-3 | domaine (clé `archives:<eventId>:plateforme`, distincte de celle du cabinet) ; pile : le fait rejoué ne fait rien partir (trois e-mails, quatre envois, une cloche) |
| AC-4 | service (faux read-model qui filtre par organisation et statut) ; pile : ni le support (`TENANT_USER`), ni l'ancien administrateur suspendu, ni les associés d'autres cabinets |
| AC-5 | garde `passage-entre-organisations.invariant.spec.ts` (tous les appels des portes internes nomment l'organisation du fait, sauf l'unique appel de la plateforme, au seul modèle de la plateforme ; le réglage n'est lu que là où il l'était) ; pile : un écart d'intégrité ne prévient pas la plateforme ; le quota de la plateforme elle-même ne fait pas de second message |
| AC-6 | aucune PR hors de `prospera-notification-service` |

Node 24 (étage `verification`, archive `abf03ae`) : unitaires **307/307 suites** (4 937 tests), e2e **20/20** (297), `tsc`
du build. Node 25 : suites ciblées 20/20 (1 114 tests ; le consommateur, qui charge le client Kafka natif, sous Node 24).
Lint des fichiers touchés. **Mutations 25/25** rouges (cinq qui cassaient la compilation — comparaisons sans
recouvrement, import sans usage, garde de type — réécrites ; celle des canaux est arrêtée par l'invariant du catalogue
au chargement). **Pile `grp-d`** (`scripts/recette/1212/`, image runtime de la branche, Kafka, MongoDB en jeu de
répliques, Redis, mailhog ; faux IdP par faits `identity.*`, `ged.quota.depasse` à la forme de la GED) : **29/31** ;
les deux KO sont du pilote, pas du produit : il attendait l'identifiant de l'utilisateur dans `destinataireRef` d'un
envoi e-mail, où la porte interne range l'adresse résolue (les envois relevés sont ceux attendus : organisation de la
plateforme, modèle de la plateforme, Essi et Mawuli) ; corrigé dans `e6e68c4`. Objets d'e-mail décodés RFC 2047 octet par
octet (mots adjacents joints, piège de 1177). **0 secret** dans les journaux ; aucun nom de cabinet, aucune adresse en
clair. Verrou Docker : 19:44 → 20:02 (script autonome, rendu par `trap`), B et C prévenus ; aucun conteneur `grp-d`.

## Nommé pour plus tard

- Les organisations projetées avant cette story n'ont pas de nom dans `org_profils` tant qu'aucune mise à jour
  `identity.org.updated` ne passe : le message dit « nom non connu » (D-1212-3). Un rejeu du topic `identity.org.created`
  dans un nouveau groupe les remplirait ; non fait (geste d'exploitation, sans urgence).

## Suivante

STORY-1178 (les commentaires sur une pièce, une demande ou une écriture ; `document-service`).
