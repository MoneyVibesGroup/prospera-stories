# STORY-1411 : les gestes de l’échange avec le logiciel de la compagnie passent derrière des droits et se tracent

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : liaison-assureur PR **#12** (`MNV-1411`, tête `063d6fa`, base `MNV-1409`), non fusionnée.

**Nature :** sécurité.
**Complexité :** moyenne.
**Épic :** EPIC-212 — **Dépôt :** `prospera-liaison-assureur-service`, branche `MNV-1411` depuis `origin/MNV-1409` (PR #11).
**Ancrage :** FR-9, FR-10, FR-196 → FR-199, AD-6, AD-13, AD-26 ; Q-PO-1409-3.
**Hors story :** `prospera-paiement-service` et ses faits, tout autre service, écrans, fichiers Docker.

---

## Pourquoi

Tout membre d’une organisation qui a le module peut envoyer au logiciel de la compagnie (règlement compris), relever les
fichiers et reporter un numéro officiel. Rien ne dit non plus qui l’a fait pour un envoi.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Chaque geste juge un droit ; sans lui, ou droits illisibles : 403 `DROIT_INSUFFISANT`, rien n’est écrit, rien n’est tracé |
| AC-2 | Transmettre un règlement exige son droit propre : le droit d’envoi ne suffit pas, et inversement |
| AC-3 | Chaque envoi mis en file est tracé (qui, quand, quoi), y compris celui qu’un fait de `sinistres` met en file seul (auteur : automate) ; aucune valeur personnelle ni montant dans la trace |
| AC-4 | La trace s’écrit avant l’écriture : si elle échoue, rien n’est mis en file, relevé, reporté ni marqué |
| AC-5 | Le relevé, le report d’un numéro et le marquage « saisie » sont tracés |
| AC-6 | Les droits sont au manifeste et dans un profil ; une route d’écriture neuve qui n’est pas classée fait rougir un test |

## Routes, droits, trace

Préfixe `/api/v1/liaison-assureur/echange`.

| Route | Droit (`liaison-assureur:` devant) | Trace | Rôles de base |
|---|---|---|---|
| `POST /envois`, objet `declaration`, `evaluation`, `recours`, `decision` | `envoi:transmettre` (neuf) | `ENVOI` | RESP, GEST |
| `POST /envois`, objet `reglement` | `reglement:transmettre` (neuf) | `ENVOI` | RESP, CPT |
| `POST /releves` | `releve:declencher` (neuf) | `RELEVE_DEMANDE` | RESP, GEST |
| `POST /numeros` | `numero:reporter` (déjà au manifeste) | `NUMERO_REPORTE` | RESP, GEST, ACC |
| `POST /a-saisir/{id}/saisie` | `numero:reporter` | `SAISIE_MARQUEE` | RESP, GEST, ACC |

Collection neuve `actes_sur_l_echange` (ajout seul) : `organisationId`, `le`, `par`, `parType` (`UTILISATEUR` | `AUTOMATE`),
`roles`, `nature`, `objet`, `cles`, `version`, `requestId` ; index `{organisationId, le}`.

## Décisions retenues par défaut (contestables)

- **D-1411-1** : le règlement a son droit à part ; celui qui instruit ne transmet pas le paiement.
- **D-1411-2** : le marquage « saisie dans le logiciel » est protégé avec le report : c’est la même personne et le même geste, il était ouvert lui aussi.
- **D-1411-3** : la trace d’un envoi s’écrit dans le service qui met en file, après les contrôles et avant l’écriture ; un rejeu identique n’envoie rien et ne se trace pas.
- **D-1411-4** : la trace du relevé, du report et du marquage porte le geste demandé (écrite avant), même s’il est ensuite refusé par une règle.
- **D-1411-5** : l’envoi automatique porte `par = sinistres`, `parType = AUTOMATE`.

## Questions au PO (défaut appliqué)

- **Q-PO-1411-1 — La lecture de la liste « à saisir », son export, le journal des échanges, les refus et le numéro officiel restent ouverts à tout membre** (aucune donnée de personne, mais des montants dans la liste). Défaut : inchangés ici, à réserver.
- **Q-PO-1411-2 — Faut-il un écran pour lire la trace des gestes ?** Défaut : pas dans cette story.

## Hors story

Ouverture des droits dans `auth-service` (STORY suivante), recopie du manifeste au catalogue, compose.

## Livraison (poste 2)

**Prouvé (sans Docker ; client Kafka doublé hors dépôt ; aucun `mongod` démarré, le dépôt teste sur dépôts en mémoire) :**

- au départ, sur `MNV-1409` : 46 suites, 536 tests verts (4 ignorés) ; e2e 3 suites, 64 ;
- à la fin : 46 suites, **542 tests verts** (4 ignorés) ; e2e 4 suites, **98** ;
- **20 mutations sur 20 rouges** ;
- `tsc` 0, lint 0, `nest build`.

**Écart :** sous la charge du poste, les e2e ont dépassé une fois le délai d’un crochet ; rejoués seuls, 98 sur 98.

**Reste au poste 1 :** après #11 : rebase sur `dev` ; `docker compose up` (modèle `ActeSurLEchange`) ; droits ouverts dans `auth-service` ; trace sur un vrai MongoDB ; suites Kafka et de câblage avec le vrai client.
