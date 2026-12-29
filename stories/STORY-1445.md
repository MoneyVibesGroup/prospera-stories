# STORY-1445 : ranger un brouillon rédigé avec l'assistant, et marquer la phrase sans source qui engage

Status: in-progress (groupe A) — fiche et contrat écrits le 2026-12-29 **avant le code**.

**Nature :** route manquante et donnée manquante, trouvées par FE-190. **Complexité :** moyenne.
**Dépôts :** `prospera-cabinet-service` (le rangement) et `prospera-ia-service` (la marque) : deux PR, un seul numéro. L'écran suit avec FE-190.
**Ancrage :** FE-190 (D-190-1 → D-190-3, AC-3), STORY-1272 (rédaction sourcée), STORY-1246 (décision sur une proposition).
**Relecture :** C pour cabinet-service, B pour ia-service.

---

## Pourquoi

L'écran « Rédiger avec l'assistant » sait faire relire un texte phrase par phrase, mais rien ne le garde : la personne ne peut que le
copier. Et l'assistant dit d'une phrase qu'elle est sans source, sans dire si elle porte un montant ou un article de loi : l'écran arrête
donc toutes les phrases sans source.

**Rien d'existant à étendre.** `cabinet-service` garde des brouillons de mission, de facture et de modèle, jamais un texte libre ; il n'a ni
message ni relance d'honoraires. La décision de STORY-1246 porte sur une proposition d'`ia` et ne garde pas de texte relu : un texte écrit
à la main n'a pas de proposition, et le document du dossier appartient au module qui l'enverra.

## La règle

**Le serveur garde ce que la personne a relu, dit qui et quand, et refuse un texte où une phrase sans source n'a été relue par personne.**
Il n'envoie rien.

## Contrat 1 — `prospera-cabinet-service`

Base : `/api/v1/cabinet/dossiers/{dossierId}/brouillons`, module `missions`.

| Route | Droit | Réponse |
|---|---|---|
| `GET /` | `missions:mission:consulter` | `200 { brouillons: Résumé[] }`, le dernier modifié d'abord, 100 au plus |
| `GET /{brouillonId}` | `missions:mission:consulter` | `200 Brouillon` |
| `POST /` | `missions:mission:preparer` | `201 Brouillon` (version 1) |
| `PUT /{brouillonId}` | `missions:mission:preparer` | `200 Brouillon` (version suivante) : remplace tout le contenu |
| `DELETE /{brouillonId}?versionAttendue=N` | `missions:mission:preparer` | `204` |

**Contenu envoyé** (`POST` et `PUT`)

| Champ | Forme |
|---|---|
| `type` | `LETTRE_DE_MISSION`, `COURRIER_CLIENT`, `NOTE_OTR`, `RELANCE_HONORAIRES` ; ne change plus après la création |
| `objet` | code en majuscules, 60 au plus (`RAPPEL_COURTOIS`…) ; ne change plus après la création |
| `destinataire` | facultatif, 120 caractères au plus |
| `provenance` | `MODELE`, `REGLE` ou `SAISIE` (écrit sans l'assistant) |
| `modele` | nom du modèle, 120 au plus ; obligatoire si `MODELE`, refusé sinon |
| `propositionId` | facultatif, 120 au plus ; refusé si `SAISIE` |
| `phrases` | 1 à 100 |
| `phrases[].texte` | 1 à 2 000 caractères |
| `phrases[].nature` | `FORMULE`, `SOURCEE`, `SANS_SOURCE`, `SAISIE` |
| `phrases[].sources` | 0 à 5 `{ type, ref (200), extrait? (500) }`, `type` dans la liste d'`ia` ou `article-legal` |
| `phrases[].modifiee`, `confirmee` | booléens |
| `phrases[].porte` | facultatif, pour `SANS_SOURCE` seulement : la marque d'`ia` telle que reçue (`MONTANT`, `ARTICLE`, ou liste vide) |
| `cleIdempotence` | `POST` seulement, 8 à 120 caractères : un second envoi de la même demande rend le même brouillon |
| `versionAttendue` | `PUT` (corps) et `DELETE` (adresse) : entier de 1 à 1 000 000 |

Taille totale (textes, références, extraits) : 30 000 caractères au plus.

**`versionAttendue` se lit telle que le client l'a écrite**, avant toute conversion : `""`, `false`, `null`, `"1"` dans un corps, ou un
paramètre d'adresse vide, répété ou non chiffré rendent `400`, jamais 0 ni 1. Même règle pour `modifiee` et `confirmee` : `"false"` ou `1`
ne deviennent pas « vrai », `400`. Les essais e2e montent l'application par `monterApplication`, comme `main.ts`.

**Ce que le serveur rend.** `Brouillon` = `id`, `version`, le contenu, `rangeLe`, `rangePar`, `modifieLe`, `modifiePar`, et par phrase
modifiée ou confirmée `gesteLe` et `gestePar`. `Résumé` = la même chose sans `phrases`, avec `nombreDePhrases`. Les `…Par` sont des
identifiants de membre, comme partout dans ce service. Une date ou un auteur envoyé par le client rend `400`. Au remplacement, une phrase
inchangée garde l'auteur et la date de son geste.

**Refus**

| Statut et code | Quand | `details` |
|---|---|---|
| `422 BROUILLON_PHRASE_SANS_SOURCE` | une phrase `SANS_SOURCE` ni modifiée ni confirmée, sauf si `porte` est présent et vide | `rangs` (à partir de 0) |
| `422 BROUILLON_INCOHERENT` | `SOURCEE` sans source ; source, ou `porte`, sur une phrase qui n'en a pas ; `SAISIE` mêlée à une phrase de l'assistant ; `modele` ou `propositionId` contraire à la provenance | `raison`, `rangs` |
| `422 BROUILLON_TROP_LONG` | plus de 30 000 caractères | `maximum`, `recu` |
| `422 TROP_DE_BROUILLONS` | déjà 100 brouillons dans ce dossier | `maximum` |
| `409 BROUILLON_MODIFIE_ENTRE_TEMPS` | la version lue n'est plus celle en vigueur ; **rien n'est écrit** | `versionEnVigueur`, `modifieLe`, `modifiePar` |
| `409 CLE_IDEMPOTENCE_REUTILISEE` | même clé, autre contenu, ou brouillon retiré depuis | — |
| `409 DOSSIER_ARCHIVE` | écriture dans un dossier archivé (garde existante) | — |
| `404 BROUILLON_INTROUVABLE` | inconnu, retiré, d'un autre dossier ou d'un autre cabinet | — |
| `400`, `401`, `403`, `404 DOSSIER_INTROUVABLE`, `503` | comme le reste du module | — |

**Retirer** vide le texte et garde la trace (qui, quand). L'historique interne porte le geste, l'auteur, la date et la version, jamais le
texte. Le journal du service ne porte pas le texte non plus. Aucun fait publié, aucun envoi, aucun message au client.

**Manifeste `missions` 0.14.0** : les deux lectures entrent dans `routesLectureSeule`. Aucun droit neuf.

## Contrat 2 — `prospera-ia-service`

`cabinet/redaction-sourcee@1`, `contenu.phrases[]` : une phrase `NON_SOURCEE` reçoit **`porte`**, liste parmi `MONTANT` et `ARTICLE`, vide si
elle ne porte ni l'un ni l'autre. Les autres phrases n'ont pas ce champ. Ajout seul : rien d'existant ne change.

- Calculée par la règle, sur le texte du fait reçu, sans modèle de langage.
- `MONTANT` : un nombre qui n'est ni une date ni une année seule, ou les mots d'une somme ou d'un taux (« francs », « FCFA », « % », « pour cent »), même quand le nombre est en lettres.
- `ARTICLE` : un article, une loi, un décret, un arrêté, une ordonnance ou un code cité.
- **Dans le doute, la phrase est marquée** : une marque de trop coûte un geste, une marque qui manque laisse passer un chiffre sans source.
- Absente (service pas encore à jour) : l'écran et `cabinet-service` arrêtent toutes les phrases sans source.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Un texte relu se range, se relit à l'identique, se remplace et se retire |
| AC-2 | Date et auteur viennent du serveur ; ceux du client sont refusés |
| AC-3 | Une phrase sans source que personne n'a relue est refusée par le serveur, même si l'écran l'a laissée passer |
| AC-4 | Deux remplacements simultanés : un seul passe, l'autre reçoit la version en vigueur, rien n'est écrit |
| AC-5 | Un autre cabinet ou un autre dossier ne lit, ne remplace et ne retire rien : `404` |
| AC-6 | Un second envoi de la même création ne fait pas deux brouillons |
| AC-7 | `versionAttendue` vide, fausse, nulle ou en texte : `400` |
| AC-8 | Aucun envoi, aucun fait publié, aucun texte dans le journal |
| AC-9 | `ia` marque la phrase sans source qui porte un montant ou un article ; une date seule ne l'est pas |

## Limites dites

- La nature d'une phrase, ses sources et `porte` sont déclarées par l'écran : `cabinet-service` n'interroge pas `ia` et vérifie leur
  cohérence, pas leur vérité.
- La borne de 100 brouillons se compte avant d'écrire : deux créations au même instant peuvent la dépasser d'une.

## Points du PO (recommandation appliquée)

1. Droit pour ranger : `missions:mission:preparer`, celui qui prépare déjà les missions, y compris pour une note à l'OTR.
2. Plusieurs brouillons du même document par dossier : une relance revient chaque trimestre.
3. Retirer efface le texte et garde qui l'a retiré et quand.
