# STORY-1274 : la boucle locale, les écarts, « qui avait raison » et la calibration de nuit

Status: in-progress (2026-12-24) — lot 10, groupe B. Conception de B, code écrit par A en relais. Contrat annoncé avant le code
(journal de B, « ⚠ Contrats »).

**Points :** 13 · **Dépôts :** `prospera-ia-service` (`MNV-1274-calibration`, empilée sur `MNV-modele-pret`),
`prospera-plateforme` (`MNV-1274-realite`, étiquette `contrats-ia` à poser par B), `prospera-auth-service`
(`MNV-1274-droits-ia`), `agent-instance` (`MNV-1274-fenetre`, empilée sur `MNV-1255`)
**Source :** EPIC-256 ; spine de l'IA commune AD-9, AD-13, AD-14, AD-15, AD-17, AD-43, AD-50 ; PRD FR-56 à FR-60, FR-74, FR-75.
**Arbitrages :** PO, points 21 à 23 (`coordination/arbitrages-po-groupe-B-2026-12-23.md`).
**Dépend de :** STORY-1248 (catalogue), STORY-1317 (`MNV-modele-pret`), STORY-1255 (agent). **Débloque :** STORY-1275 (export consenti).

## Pourquoi

Une proposition porte une confiance fixe, écrite dans la règle : 0,6 pour une imputation, que le cabinet la corrige une fois sur
dix ou une fois sur deux. Au-dessus de 0,80, `balance` coche d'avance. Un chiffre faux fait donc valider sans lire, ou relire pour rien.

Le cabinet sait déjà quand l'IA s'est trompée : il corrige. Cette story range ces corrections, dit qui avait raison quand la
réalité est connue, et ajuste chaque nuit la confiance affichée. Tout reste sur l'instance.

**Ce que la story ne change pas :** le contenu d'une proposition. Seul le nombre affiché à côté bouge.

## Ce qui doit être vrai à la fin

1. **AC-1** — Chaque décision, et chaque expiration, donne un écart et un seul. Rejouer la nuit n'en ajoute aucun. Aucun écart ne porte la
   valeur proposée, la valeur retenue ni un texte libre.
2. **AC-2** — Une correction compte dès qu'elle a lieu. Le silence ne vaut confirmation qu'avec une réalité définitive (publiée à la
   clôture) et une fois l'horizon passé. D'ici là, l'écart est « en attente ».
3. **AC-3** — Une réalité tardive ajoute une nouvelle version du classement. L'ancienne reste lisible.
4. **AC-4** — « Qui avait raison » rend, par capacité, version et sens (modification, rejet), l'effectif, les indécidables, les cas en
   attente, le taux et son intervalle. Les deux sens ne sont jamais additionnés. Un moteur N0 est nommé « règle », jamais « IA ».
5. **AC-5** — Sous 200 cas jugés pour une capacité et une version, aucune calibration : la confiance brute est servie, et la lecture dit
   combien il y en a sur 200.
6. **AC-6** — Une calibration n'est retenue que si elle est meilleure que l'active sur les cas les plus récents, gardés à part. Elle
   bouge de 5 points au plus par nuit et de 30 au plus en tout.
7. **AC-7** — Une hausse au-dessus de ce que l'associé a déjà validé attend sa validation. Une baisse s'active seule, dans la fenêtre du
   cabinet, une fois par semaine au plus. Sans fenêtre, elle reste préparée.
8. **AC-8** — Chaque proposition calibrée porte l'empreinte de sa calibration ; la confiance d'origine reste lisible à côté d'elle et au
   registre. Une calibration illisible n'arrête rien : confiance brute, niveau N0.
9. **AC-9** — Une calibration n'est jamais modifiée. Revenir à la précédente se fait en un geste.
10. **AC-10** — Une capacité qui touche une personne n'est jamais calibrée.
11. **AC-11** — Une nuit coupée reprend où elle en était ; deux répliques ne calculent pas la même organisation en même temps.
12. **AC-12** — Seul qui a le droit et voit tout le portefeuille lit ou agit. Droits illisibles : `503`, jamais ouvert par défaut.
13. **AC-13** — Une capacité servie par un modèle et qui n'a rien à proposer laisse une ligne au registre (PO du 17/12, point 11).
14. **AC-14** — Rien de tout cela ne sort de l'instance.

## Contrat annoncé avant le code

Ajouts seuls ; aucun champ existant ne change de sens.

### Le fait `<module>.realite.constatee@1`

Publié par le module qui sait ce qui s'est passé. Le module du topic est celui de la capacité, sinon le fait est ignoré.

```json
{
  "eventId": "7d2f7f0a-6d0f-4c58-9d53-0f8f1d1f2a10",
  "schemaVersion": 1,
  "organisationId": "6650a1b2c3d4e5f6a7b8c9d0",
  "module": "comptabilite",
  "capacite": { "secteur": "comptabilite", "code": "imputation", "majeure": 1 },
  "propositionId": "6650a1b2c3d4e5f6a7b8c9d1",
  "issue": "AUTRE_VALEUR",
  "definitive": false,
  "echeance": "2027-01-31",
  "constateLe": "2027-01-12T09:30:00.000Z",
  "evenementSource": "ecriture.corrigee"
}
```

| `issue` | Quand le module la publie |
| --- | --- |
| `PROPOSITION_CONFIRMEE` | ce qui est dans les comptes est ce que la proposition disait |
| `DECISION_CONFIRMEE` | ce que la personne avait retenu, différent de la proposition, est resté ; pour un rejet, c'est ce qu'elle a saisi à la place |
| `AUTRE_VALEUR` | ni l'un ni l'autre : corrigé en une troisième valeur |
| `NON_OBSERVABLE` | on ne pourra jamais savoir (pièce supprimée, dossier parti) |

- **À une correction** : publier aussitôt, `definitive: false`. Elle compte dès sa réception.
- **À la clôture** de la période qui porte l'objet (mois clos, sinon exercice clos ; sans clôture, six mois après la fin de l'exercice) :
  publier `definitive: true` pour chaque proposition décidée de la période.
- `echeance` et `evenementSource` : pour la trace, jamais pour le calcul. **Aucune valeur, aucun nom, aucun montant.**

### Le pack

Une ligne de pack gagne `apprentissage`, facultatif : `{ horizonJours, attendLaCloture, regle }`. Sans lui, la capacité n'apprend pas.
Pack cabinet **2026.12** :

| Capacité | Horizon | Attend la clôture | Règle |
| --- | --- | --- | --- |
| `comptabilite/imputation@1` | 90 jours | oui | `qui-avait-raison@1` |
| `comptabilite/lettrage@1` | 90 jours | oui | `qui-avait-raison@1` |
| `balance/rattachement@1` | 365 jours | oui | `qui-avait-raison@1` |

### La règle `qui-avait-raison@1`

Fichier de données `contrats/ia/qui-avait-raison.json`, avec ses cas d'essai, rejoué des deux côtés (AD-43).

| Décision | `PROPOSITION_CONFIRMEE` | `DECISION_CONFIRMEE` | `AUTRE_VALEUR` | `NON_OBSERVABLE` |
| --- | --- | --- | --- | --- |
| acceptée | juste ⏳ | juste ⏳ | faux ⚡ | rien ⏳ |
| modifiée, rejetée | **l'IA avait raison**, juste ⚡ | **l'humain avait raison**, faux ⏳ | **indécidable**, faux ⚡ | **indécidable** ⏳ |
| expirée | juste ⏳ | rien ⏳ | faux ⚡ | rien ⏳ |

⚡ : une correction, qui compte tout de suite. ⏳ : un silence, qui compte avec une réalité définitive et l'horizon passé.
« Juste » et « faux » nourrissent la calibration ; le gras nourrit le taux de désaccord. Une proposition modifiée sans qu'aucun
champ comparé ait changé se juge comme acceptée.

### La proposition

`provenance.empreinteCalibration` (64 caractères hexadécimaux), facultatif, présent seulement si une calibration a servi. Dans ce cas
`maturite` vaut `N2`. Le contenu et `confiance` gardent leur sens.

### Les routes d'`ia` (module `ia`, `/api/v1/ia/{organisationId}`)

| Route | Droit | Rend |
| --- | --- | --- |
| `GET /apprentissage/qui-avait-raison` | `ia:desaccord:lire` | par capacité, version et sens, sur 12 mois glissants |
| `GET /apprentissage/calibrations` | `ia:rapport:lire` | par capacité : cas jugés sur 200, calibration active, calibration en attente et de quoi décider |
| `POST /apprentissage/calibrations/{empreinte}/activer` | `ia:version:promouvoir` | la même ligne, à jour |
| `POST /apprentissage/calibrations/revenir` `{ "capacite": "comptabilite/imputation@1" }` | `ia:version:retirer` | la même ligne, à jour |

Refus : `404 INTROUVABLE` (droit absent, portefeuille partiel, autre organisation, calibration inconnue), `409 PROMOTION_REFUSEE` (la
calibration n'est plus celle qui attend, ou il n'y a rien avant), `503 DROITS_INDISPONIBLES` (`auth-service` muet : réessayer).

**De quoi décider**, sur une calibration `A_VALIDER` : `effectif`, `scoreAvant` et `scoreApres` (score de Brier sur la part de
validation, plus bas est meilleur), et `cocheesEnPlus` : combien de propositions de cette part passeraient en plus au-dessus de 0,80.

Phrases proposées à l'écran : « 64 corrections jugées sur 200 : pas encore de calibration » ; « En attente de votre validation : la
confiance affichée monterait » ; « Baisse prête, elle s'activera dans votre fenêtre » ; « Règle » et non « IA » pour un moteur N0.

### Les quatre droits (`auth-service`)

`ia:version:promouvoir`, `ia:version:retirer`, `ia:desaccord:lire`, `ia:rapport:lire` vont à `CAB_ASSOCIE`. Ils restent hors du jeton et
se lisent par `GET /moi/droits`, à l'instant du geste, sans cache.

### Les réglages

| Variable | Défaut | Bornes | Rôle |
| --- | --- | --- | --- |
| `IA_CALIBRATION_HEURE` | `02:00` | `HH:MM` | l'heure de la nuit, à Lomé |
| `IA_CALIBRATION_FENETRE` | vide | `dim 02:00-05:00` (jour `lun` à `dim`) | quand une baisse s'active seule ; vide : jamais |
| `IA_ROLE` | `TOUT` | `TOUT`, `API`, `TRAVAILLEUR` | `API` : aucun travail de fond ; `TRAVAILLEUR` : travaux et santé, `404` sur toute autre route (AD-50). Il faut les deux, ou `TOUT` |
| `AUTH_SERVICE_URL` | vide | adresse http(s) | lecture des droits ; vide : les quatre routes rendent `503` |
| `AUTH_SERVICE_DELAI_MS` | `3000` | millisecondes | attente de la lecture des droits, puis `503` |
| `IA_CORRECTIONS_URL`, `IA_JETONS_URL`, `IA_JETON_SERVICE` | vides | les trois ou aucune | corrections des lectures de `document-service` (STORY-1288) |
| `AGENT_IA_CALIBRATION_FENETRE` (agent) | vide | même forme | l'agent la pose sur `ia` ; mal écrite, l'agent ne démarre pas |

## Le calcul, en clair

1. Les cas jugés d'une capacité et d'une version, par date de décision. Les 30 % les plus récents (30 au moins) sont mis de côté pour
   la validation.
2. Sur le reste, dix tranches de confiance brute. Une tranche de moins de 20 cas ne bouge pas. Sinon, taux de justes lissé
   vers la confiance moyenne de la tranche (poids 20), et décalage visé = taux lissé − confiance moyenne, en points entiers.
3. Le décalage servi avance vers ce but de 5 points au plus par nuit, dans ±30.
4. Score de Brier avant et après sur la part de validation. Gain de moins de 0,001 : rien n'est retenu.
5. Aucun cas jugé depuis la dernière nuit : rien n'est recalculé.

Le service regarde tous les quarts d'heure si la nuit est à faire. Une nuit manquée ou coupée se reprend dans les cinq heures qui
suivent `IA_CALIBRATION_HEURE` ; au-delà, elle attend le lendemain.

## Décisions

- **D-1274-1 — La réalité désigne la proposition, pas l'objet.** AD-14 demandait `objetRef` ; `propositionId` évite de publier la référence
  d'une écriture et dit sans ambiguïté quelle proposition est jugée. Écart d'architecture, à inscrire dans AD-14.
- **D-1274-2 — `ia` ne devine jamais une clôture.** Elle attend la réalité définitive du module. Tant que personne ne la
  publie, tout silence reste « en attente » et seules les corrections comptent.
- **D-1274-3 — Les écarts se lisent dans le registre, par rang.** Une décision et sa ligne de registre sont dans la même transaction et le
  rang n'a pas de trou : aucune décision n'est sautée, même écrite pendant la nuit.
- **D-1274-4 — AD-17 ne dit rien des hausses.** La règle prudente (une hausse attend l'associé) vient du PO, point 21. Le plafond est tenu
  par tranche ; il part de zéro et redescend quand l'associé revient en arrière. Après un retour en arrière, plus rien ne s'active
  seul, même une baisse, jusqu'à ce que l'associé valide une calibration.
- **D-1274-5 — Une version nouvelle de la capacité repart de la confiance brute**, avec ses propres 200 cas.
- **D-1274-6 — Les corrections des lectures (STORY-1288) sont rangées, pas calibrées.** La confiance d'un champ lu est affichée par
  `document-service`, pas par `ia` : une calibration ici ne serait appliquée par personne. Elles serviront à STORY-1275 et à la mesure.
  `ACCEPTEE` : juste ; `MODIFIEE` : faux ; le reste n'est pas gardé. Les valeurs reçues sont jetées à la lecture.
- **D-1274-7 — Le désaccord se compte sur 12 mois glissants, la calibration sur toute la vie de la version** (PO, point 23).
- **D-1274-8 — Un taux de moins de 100 cas est rendu avec `significatif: false`** et son intervalle de Wilson à 95 %.
- **D-1274-9 — Pas de vue par agent** (AD-15, J-IA-03) : le décideur reste dans l'écart, aucune route ne le rend.
- **D-1274-10 — Une règle calibrée reste une « Règle ».** Une calibration sert la maturité `N2`, mais le moteur affiché est `REGLE` dès que
  l'origine de la proposition est une règle, ou que la maturité est `N0` ; `IA` sinon.
- **D-1274-11 — Une calibration active illisible se dit** : la confiance brute est servie et la lecture porte `activeIllisible: true`.

## Hors de la story

Échantillon relu à l'aveugle, équité, rapport mensuel, export (STORY-1275), faits `ia.ecart.enregistre@1` et `ia.desaccord.tranche@1`
(aucun consommateur). La vue par agent.

## Demandes

- **→ comptabilité (B) et balance (C)** : publier `<module>.realite.constatee@1`, à la correction et à la clôture. **Sans elles, aucune
  capacité n'atteint 200 cas jugés.**
- **→ D (STORY-1288)** : confirmer l'enveloppe de `GET /api/v1/lectures/corrections` : `{ corrections: [...], suivant: "<curseur>" | null }`.
- **→ B (auth, STORY-948)** : une identité de service pour `ia` (aujourd'hui `MOTEUR`, `REPRISE`, `CONNECTEURS`).
- **→ A** : l'écran des calibrations et de « qui avait raison », réservé à l'associé.

## À jouer pendant la passe Docker

1. Vrai Kafka : une réalité publiée sur `comptabilite.realite.constatee` se retrouve classée après la nuit.
2. Vrai MongoDB : la suite `test/mongo` de l'apprentissage (transactions, comparer-et-échanger, bail).
3. Deux conteneurs, `IA_ROLE=API` et `IA_ROLE=TRAVAILLEUR` : la nuit tourne une fois, `GET /health` répond pendant la nuit.
4. `auth-service` coupé : les quatre routes rendent `503`, le port de proposition continue.
