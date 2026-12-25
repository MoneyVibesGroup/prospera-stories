# STORY-1355 : les petites demandes oubliées

Status: in-progress (2026-12-25) — groupe D, hors lot. **Code écrit** pour la comptabilité, la paie, document, le relais et
l'écran ; la cloche (notification, étage 12) est en cours d'écriture. Suites complètes et passes Docker à jouer.

**Origine :** des demandes notées dans les journaux et jamais prises. L'utilisateur a donné son accord le 24/12/2026.
**Sources lues :** arbitrage du PO par Fable (25/12/2026) ; STORY-1092 (clôture de la paie), STORY-1178 (commentaires),
STORY-1267 (référentiel social publié), FE-145, FE-168 ; caisse de `prospera-comptabilite-service`.

## Pourquoi

Quatre gestes se font dans l'application sans que la personne attendue le sache : un caissier signe son arrêté, un
collaborateur finit une paie, Money Vibes change les taux sociaux. Et le client qui reçoit un message lit « Le cabinet »,
sans savoir qui lui écrit.

## Ce qui doit être vrai à la fin

1. **AC-1** — Un caissier signe un arrêté de caisse : chaque associé actif, sauf lui, en est prévenu à la cloche. Un seul avis
   par arrêté.
2. **AC-2** — Le collaborateur prévient l'associé que la paie du mois est prête à clôturer. Seulement si la clôture
   l'accepterait ; une fois par jour et par mois, tous collaborateurs confondus. Rien n'est clôturé.
3. **AC-3** — À la publication de nouveaux taux sociaux du Togo, les associés des cabinets qui ont la Paie sont prévenus une fois.
4. **AC-4** — Dans l'espace client, un message du cabinet porte le prénom seul de son auteur ; « Le cabinet » si le prénom est
   inconnu, ou si la personne est partie ou suspendue.
5. **AC-5** — Aucun fait ne porte de montant, ni de nom ou d'identifiant de salarié. Aucun nom ni e-mail au journal.
6. **AC-6** — Chaque fait part dans la transaction du geste qui l'annonce : ni geste muet, ni annonce d'un geste annulé.

## Hors de la story (après la 1.0)

Le choix du dossier dans l'espace client, l'e-mail des pièces du financement, les avis de changement des référentiels des
banques et de la lettre de mission. L'alerte de quota d'archives existait déjà (STORY-1166, STORY-1212).

## Les faits

| Fait | Producteur | Quand | Porte |
|---|---|---|---|
| `comptabilite.arrete-de-caisse.signe@1` | comptabilité | à chaque signature | `role` (`CAISSIER`, `CONTROLEUR`), arrêté, compte, jour, signataire |
| `paie.periode.cloture-demandee@1` | paie | au geste « Prévenir l'associé » | dossier et son nom, mois, auteur, nombre de bulletins |
| `paie.referentiel-social.publie@1` | paie | à la publication d'une version | version, date d'effet ; **aucune organisation** : fait de la plateforme |

Les schémas sont fermés (`additionalProperties: false`) et vivent dans `contrat/schemas/` du producteur.

## Les routes

- `POST /api/v1/paie/dossiers/{dossierId}/periodes/{AAAA-MM}/demande-de-cloture`, sans corps, droit `paie:periode:preparer`.
  200 : la période, avec `demandeDeCloture { le, par, bulletins }`, que `GET …/periodes/{AAAA-MM}` rend aussi.
  Refus : 404 `PERIODE_INTROUVABLE` ; 409 `PERIODE_CLOTUREE`, `CLOTURE_DEJA_DEMANDEE { le }` ; 422 `PERIODE_SANS_BULLETIN`,
  `REFERENTIEL_SOCIAL_INCOMPLET { element, salarieIds? }`.
- `GET /api/v1/espace-client/fils/{filId}` : `liste[].auteur = { userId, cote, prenom? }`.

## Décisions

- **D-1355-1 — Le fait de la caisse part aux deux signatures**, avec un rôle : la cloche ne sonne que pour `CAISSIER`, un
  lecteur futur aura les deux.
- **D-1355-2 — La demande de clôture passe par le calcul de la clôture.** Une seule règle dit « prête » : on n'annonce pas une
  paie que la clôture refuserait. Un bulletin non calculé attend toujours un élément du référentiel : pas de code à part.
- **D-1355-3 — « Déjà prévenu » est dans l'écriture**, pas dans une lecture avant elle : de deux clics simultanés, un seul
  publie. Le jour est celui de Lomé (UTC toute l'année).
- **D-1355-4 — Le fait des taux n'a pas d'organisation.** L'outbox de la paie a une méthode à part ; la voie ordinaire exige
  toujours une organisation. Les versions livrées avec le service n'annoncent rien.
- **D-1355-5 — Document ne garde que le prénom**, le statut et l'appartenance. Ni nom de famille, ni e-mail. Le service rend le
  prénom ou rien ; le texte « Le cabinet » appartient à l'écran.
- **D-1355-6 — Deux dates par personne** (prénom, statut) : les faits du compte arrivent par plusieurs topics, sans ordre
  entre eux ; avec une seule date, une suspension lue avant l'inscription effacerait le prénom pour toujours.
- **D-1355-7 — Les routes du cabinet ne changent pas** : l'écran du cabinet nomme déjà ses membres par son annuaire.

## Défauts trouvés en route

- **Paie, la clôture** pouvait figer des bulletins sans un élément saisi pendant leur fabrication. Corrigé par C
  (prospera-paie-service #11, 409 `PERIODE_MODIFIEE`).
- **Auth, la réactivation d'un membre** n'annonce pas que son compte est redevenu actif. Pris par B, avec STORY-1353.
- **Notification, une clé dupliquée avalée dans une transaction** : MongoDB annule la transaction, le message est relu sans
  fin et la partition se bloque. Lu dans le code. Corrigé à l'étage 12.

## Où c'est

| Partie | Dépôt et PR | Au-dessus de |
|---|---|---|
| Comptabilité | `prospera-comptabilite-service` #91 | #89 |
| Paie | `prospera-paie-service` #10 (puis #11, C) | #7 |
| Document | `prospera-ocr-service` #64 | #63 |
| Relais | `prospera-admin-panel-service` #64 | dev |
| Écran | `prospera-frontend-expert-comptable` #179 | dev, après document et relais |
| Cloche | `prospera-notification-service`, branche `MNV-pile-12-petites-demandes` | étage 11 (STORY-1354) |
| Bouton « Prévenir l'associé » | front, groupe C | après paie #10 |

À la fusion : manifestes `comptabilite` 0.35.0, `paie` 0.6.0 (après la 0.5.0 de FE-145) et `notification` recopiés ici à l'octet.

## Preuves

- **Joué, à l'outil léger, sans les types** : comptabilité 8 essais et 6 cassures volontaires ; paie 67 et 30 ; document 134
  et 22. Toutes les cassures ont été attrapées.
- **Pas joué** : types, lint, suites complètes, builds, écran et ses captures. Les lots sont déposés.
- **Pas prouvé** : les clics simultanés, l'annulation d'une transaction et la lecture sur Kafka, avec de vrais MongoDB et
  Kafka. Les essais sont écrits ; ils se sautent sans la pile, donc vérifier qu'ils sont **joués** et non sautés.
- **Limite connue** : un fait d'identité déjà purgé par Kafka ne revient pas. Un membre inscrit avant reste « Le cabinet »
  jusqu'à sa prochaine mise à jour de profil.
