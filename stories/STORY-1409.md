# STORY-1409 : les données de l’assuré lues chez `liaison-assureur` passent derrière des droits

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : liaison-assureur PR **#11** (`MNV-1409`, tête `1642c12`, base `dev`), non fusionnée.

**Nature :** sécurité (loi togolaise 2019-014, données à caractère personnel).
**Complexité :** moyenne.
**Épic :** EPIC-212 — **Dépôt :** `prospera-liaison-assureur-service`, branche `MNV-1409` depuis `origin/dev`.
**Ancrage :** FR-9, FR-10, FR-194 → FR-205, AD-8, AD-16, AD-26 ; défaut relevé par STORY-1404 (assurance PR #36).
**Hors story :** tout autre service, `paiement`, écrans, fichiers Docker.

---

## Pourquoi

`GET /api/v1/liaison-assureur/echange/projections/assure/{cle}` rend la fiche entière de l’assuré (pièce d’identité, date de
naissance, téléphone) à tout membre d’une organisation qui a le module : aucun droit n’est jugé. La même fiche sort aussi
par la file d’envoi (déclarant, victime, bénéficiaire) et par la file des écarts (les deux valeurs en entier).

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Toute route qui rend une donnée personnelle juge un droit ; sans lui : 403 `DROIT_INSUFFISANT`, rien du contenu. Droits illisibles : même refus |
| AC-2 | La fiche complète de l’assuré exige `liaison-assureur:identite:consulter` ; chaque lecture est journalisée (qui, quand, quoi) ; journal en échec : aucune donnée ne sort |
| AC-3 | Une lecture réduite par numéro de police rend : nom d’affichage, téléphone masqué, immatriculation, nom du courtier, et rien d’autre |
| AC-4 | Le téléphone en clair demande un geste explicite, un droit propre, et laisse une trace |
| AC-5 | Dans les autres réponses (projections, envois, écarts), les valeurs personnelles sont masquées sans le droit fort ; un champ inconnu est masqué par défaut |
| AC-6 | Un service autorisé, avec son secret, n’obtient que la lecture réduite ; un autre secret, un jeton d’utilisateur ou l’absence de secret : 401. Module hors service : 403 |

## Les routes et leurs droits

Préfixe `/api/v1`. Toutes les réponses ci-dessous portent `Cache-Control: no-store`.

| Route | Droit | Journal |
|---|---|---|
| `GET …/echange/projections/assure/{cle}` | `identite:consulter` | `FICHE_COMPLETE` |
| `GET …/echange/projections/{objet}/{cle}` (autres) | `assure:consulter`, `echange:consulter` ou `identite:consulter` | si le droit fort démasque une valeur |
| `GET …/echange/envois` | `echange:consulter` | idem |
| `GET …/echange/ecarts` | `ecart:consulter` | idem |
| `POST …/echange/ecarts/{id}/resolution` | `ecart:resoudre` | idem |
| `GET …/echange/declaration/polices/{numeroPolice}` (neuve) | `assure:consulter` | non |
| `GET …/echange/declaration/polices/{numeroPolice}/telephone` (neuve) | `assure:reveler` | `TELEPHONE_REVELE` |
| `GET /api/v1/interne/liaison-assureur/organisations/{organisationId}/polices/{numeroPolice}/declaration` (neuve) | secret de service | `LECTURE_SERVICE` |

(Tous les droits portent le préfixe `liaison-assureur:`.)

| Droit | Rôles de base |
|---|---|
| `liaison-assureur:assure:consulter` (neuf) | ACC, GEST, GREC, RESP, DG |
| `liaison-assureur:assure:reveler` (neuf) | ACC, GEST, GREC, RESP |
| `liaison-assureur:identite:consulter` (neuf) | RESP, DG |
| `liaison-assureur:echange:consulter` | RESP, GEST, CPT, AUD |
| `liaison-assureur:ecart:consulter` | RESP, GEST, CPT, AUD |
| `liaison-assureur:ecart:resoudre` | RESP, GEST, CPT |

## Contrat

Lecture réduite (utilisateur et service) :

```json
{
  "numeroPolice": "POL-1",
  "assure": { "etat": "DISPONIBLE", "nomAffichage": "AFI MENSAH", "telephoneMasque": "+228 •• •• •• 12" },
  "immatriculation": "TG-1234-AB",
  "courtier": { "nom": "Cabinet Alpha" }
}
```

`assure` vaut `{ "etat": "NON_TRANSMIS" }` si la compagnie ne l’a pas transmis ; `immatriculation` et `courtier` sont absents
s’il n’y en a pas (un agent général n’est pas rendu). Police inconnue : 404 `PROJECTION_INCONNUE`.
Téléphone : `{ "numeroPolice", "telephone" }` ; absent : 404 `TELEPHONE_ABSENT`.

Collection neuve `consultations_donnees_personnelles` (ajout seul) : `organisationId`, `le`, `par`, `parType`
(`UTILISATEUR` | `SERVICE`), `roles`, `nature`, `objet`, `cles`, `champs`, `requestId` ; index `{organisationId, le}`.

Configuration : `AUTH_SERVICE_URL` (lecture de `GET /moi/droits` ; absente : tout est fermé), `LIAISON_JETON_ASSURANCE`
(32 caractères au moins ; absent : la route de service refuse tout).

## Consommateurs

| Consommateur | Aujourd’hui | Désormais |
|---|---|---|
| `assurance`, `GET /assurance/polices/{numero}/declaration` (1404, PR #36) | projections `assure`, `police`, `intermediaire` avec le jeton de l’appelant | un seul appel : `GET …/echange/declaration/polices/{numeroPolice}`, même jeton. **Story suivante à réserver.** D’ici là, la projection `assure` répond 403 : l’écran dit « non disponible », la déclaration n’est pas refusée |
| Écrans `/echange` de `prospera-app` (pas encore codés) | — | valeurs « ••• » sans le droit fort |

Aucun autre consommateur trouvé dans les dépôts frères.

## Décisions retenues par défaut (contestables)

- **D-1409-1** : la lecture réduite se fait par numéro de police : un appel au lieu de trois, et `assurance` n’a plus à tenir la fiche.
- **D-1409-2** : la projection `assure` n’est pas réduite en silence ; elle est refusée sans le droit fort. Un même chemin ne rend pas deux formes.
- **D-1409-3** : le masquage est une liste blanche des champs sans donnée personnelle : un champ neuf du contrat est masqué tant qu’il n’est pas classé. Une réponse masquée ne porte pas l’empreinte du contenu (elle permettrait de deviner un numéro).
- **D-1409-4** : la police et l’intermédiaire restent lisibles en clair par qui déclare (immatriculation, souscripteur, courtier : le besoin de la déclaration).
- **D-1409-5** : la trace est écrite avant la réponse ; si elle échoue, rien ne sort.
- **D-1409-6** : révéler est un `GET` distinct, comme chez `sinistres` (1325) : il reste permis en lecture seule.
- **D-1409-7** : la route de service a un secret par service appelant (patron 1407), ne rend que la lecture réduite, jamais la fiche ni le numéro en clair.
- **D-1409-8** : la trace porte l’identifiant de l’auteur ; le jeton ne porte pas son nom.

## Questions au PO (défaut appliqué)

- **Q-PO-1409-1 — Qui voit la pièce d’identité et la date de naissance ?** Défaut : le responsable et le dirigeant ; la compagnie peut cocher le droit sur un autre rôle.
- **Q-PO-1409-2 — Faut-il un écran (ou une route) pour lire le journal des consultations ?** Défaut : pas dans cette story ; le journal est écrit, sa lecture est à réserver.
- **Q-PO-1409-3 — Les écritures de l’échange (envoyer au logiciel de la compagnie, relever, reporter un numéro) sont ouvertes à tout membre.** Défaut : hors de cette story (aucune donnée ne sort), à réserver en priorité.

## Hors story

La bascule d’`assurance`, l’ouverture des droits dans `auth-service`, la recopie du manifeste au catalogue, le compose.

## Livraison (poste 2)

**Prouvé (sans Docker ; client Kafka doublé hors dépôt, pas de prébuild win32 ; aucun `mongod` démarré, le dépôt teste sur dépôts en mémoire) :**

- au départ, sur `dev` (`5ba3256`) : 44 suites, 498 tests verts (4 ignorés) ; e2e 2 suites, 21 ;
- à la fin : 46 suites, **536 tests verts** (4 ignorés) ; e2e 3 suites, **64** ;
- **28 mutations sur 28 rouges** ;
- `tsc` 0, lint 0, `nest build`.

**Reste au poste 1 :** rebase sur `dev` (la PR brouillon #10 touche le filtre d’erreurs) ; `docker compose up` (modèle `ConsultationDeDonneesPersonnelles`, deux contrôleurs neufs) ; `AUTH_SERVICE_URL` et `LIAISON_JETON_ASSURANCE` au compose ; audience de l’IdP ; `GET /moi/droits` réel avec les six droits ouverts ; l’écriture du journal sur un vrai MongoDB ; suites Kafka et de câblage avec le vrai client.

## Ce que chacun doit faire

- **`auth-service`** : ouvrir hors jeton, avec les rôles du tableau, `liaison-assureur:assure:consulter`, `:assure:reveler`, `:identite:consulter`, `:echange:consulter`, `:ecart:consulter`, `:ecart:resoudre`. **Bloquant** : sans eux, les routes répondent 403 à tous.
- **`assurance`** (story à réserver) : remplacer les trois lectures de projection par `GET /api/v1/liaison-assureur/echange/declaration/polices/{numeroPolice}` (même jeton) ; `telephoneMasque` arrive déjà masqué : **ne pas le remasquer** (les deux derniers chiffres se perdraient) ; `vehicule` et `courtier` se lisent dans la même réponse.
- **Catalogue** : recopier le manifeste `liaison-assureur` (trois droits neufs, version inchangée).
- **`prospera-app`** (écrans `/echange`) : une valeur `•••` se rend telle quelle ; 403 `DROIT_INSUFFISANT` porte le droit manquant.
