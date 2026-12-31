# STORY-1355 : les petites demandes oubliées

Status: in-progress (2026-12-30) — groupe D, hors lot. **Cloche fusionnée** : `prospera-notification-service` #123, dev
`2d8e1ea`. Le reste du code est écrit et attend sa fusion, sauf le bouton « Prévenir l'associé » et le lien de la cloche à
l'écran (groupe C).

**Origine :** des demandes notées dans les journaux et jamais prises. L'utilisateur a donné son accord le 24/12/2026.
**Sources lues :** arbitrage du PO par Fable (25/12/2026) ; STORY-1092 (clôture de la paie), STORY-1178 (commentaires),
STORY-1267 (référentiel social publié), FE-145, FE-168 ; caisse de `prospera-comptabilite-service`.

## Pourquoi

Quatre gestes se font dans l'application sans que la personne attendue le sache : un caissier signe son arrêté, un
collaborateur finit une paie, Money Vibes change les taux sociaux. Et le client qui reçoit un message lit « Le cabinet »,
sans savoir qui lui écrit.

## Ce qui doit être vrai à la fin

1. **AC-1** — Un caissier signe un arrêté de caisse : chaque associé actif, sauf lui, en est prévenu à la cloche. Un avis
   par signature du caissier (D-1355-8).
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
| `paie.referentiel-social.retire@1` | paie | au retrait d'une version pas encore appliquée (paie #13, groupe A) | version, date d'effet ; aucune organisation |

Les schémas sont fermés (`additionalProperties: false`) et vivent dans `contrat/schemas/` du producteur.

## Les routes

- `POST /api/v1/paie/dossiers/{dossierId}/periodes/{AAAA-MM}/demande-de-cloture`, sans corps, droit `paie:periode:preparer`.
  200 : la période, avec `demandeDeCloture { le, par, bulletins }`, que `GET …/periodes/{AAAA-MM}` rend aussi.
  Refus : 404 `PERIODE_INTROUVABLE` ; 409 `PERIODE_CLOTUREE`, `CLOTURE_DEJA_DEMANDEE { le }` ; 422 `PERIODE_SANS_BULLETIN`,
  `REFERENTIEL_SOCIAL_INCOMPLET { element, salarieIds? }`.
- `GET /api/v1/cloche` (notification) : chaque message peut porter `lien`, le chemin de la page à ouvrir. Absent, il n'en
  ouvre aucune.
- `GET /api/v1/espace-client/fils/{filId}` : `liste[].auteur = { userId, cote, prenom? }`.

## Les avis

| Cas | Titre | Corps | Lien |
|---|---|---|---|
| Caisse | Arrêté de caisse à contrôler | {Prénom} a signé l'arrêté de caisse du {date} d'un dossier. Il attend votre signature de contrôleur. | `/atelier/caisse?dossier={d}` |
| Paie | Paie de {mois} prête à clôturer | {Prénom} a calculé les {n} bulletins de {dossier}. Il reste à clôturer la paie. | `/dossiers/{d}?onglet=paie&mois=AAAA-MM` |
| Taux | Les taux de paie changent le {date d'effet} | Money Vibes a publié de nouveaux taux sociaux pour le Togo. Ils s'appliquent aux bulletins à partir du {date d'effet}. Les paies déjà clôturées ne changent pas. | aucun |
| Taux annulés | Taux de paie : le changement du {date d'effet} est annulé | Money Vibes a retiré les nouveaux taux sociaux du Togo annoncés pour le {date d'effet}. Ils ne s'appliqueront pas. Tout autre changement de taux vous est annoncé par un message à part. | aucun |

Prénom inconnu : « Un membre du cabinet ». Dossier inconnu : « un dossier ».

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

- **D-1355-8 — La cloche ne sait ni remplacer ni retirer un avis** : un arrêté recompté puis signé à nouveau en donne deux, et
  l'avis reste après la signature du contrôleur. Accepté pour la 1.0.
- **Écran de la cloche** : l'application du cabinet n'a pas encore de liste d'avis, le bouton de l'en-tête n'ouvre rien. Le
  groupe C l'écrit après FE-145. D'ici là, aucun associé ne voit ces avis. Le lien de la caisse demande aussi FE-162.
- **D-1355-9 — Le dossier de la caisse n'est pas nommé** : ni le fait ni notification ne connaissent son nom. Le lien y mène.
- **D-1355-10 — Les taux préviennent les organisations qui ont le module `paie` actif à ce moment.** Celle qui le prend plus tard
  ne l'est pas. Une organisation en panne laisse passer les autres, puis le fait est relu, sans doublon.
- **D-1355-11 — Au-delà de 30 jours, un fait ne prévient plus.** C'est aussi ce qui arrête une relecture sans fin.
- **D-1355-12 — Le lien est posé par notification seule** : une demande venue d'un autre service ou d'un utilisateur ne peut pas en
  donner un.
- **D-1355-13 — L'annulation ne se dit qu'à ceux qui ont reçu l'annonce**, s'ils sont encore associés et actifs. Publication et
  retrait arrivent par deux topics, sans ordre : notification retient les deux par version. Un retrait lu en premier empêche
  l'annonce ; lu pendant, il l'arrête et prévient ceux qu'elle a déjà touchés.

## Défauts trouvés en route

- **Paie, la clôture** pouvait figer des bulletins sans un élément saisi pendant leur fabrication. Corrigé par C
  (prospera-paie-service #11, 409 `PERIODE_MODIFIEE`).
- **Auth, la réactivation d'un membre** n'annonce pas que son compte est redevenu actif. Pris par B, avec STORY-1353.
- **Notification, une clé dupliquée avalée dans une transaction** : MongoDB annule la transaction, le message est relu sans
  fin et la partition se bloque. Lu dans le code. Corrigé à l'étage 12, avec une
  date pour le profil et une pour le statut, comme en D-1355-6.

## Où c'est

| Partie | Dépôt et PR | Au-dessus de |
|---|---|---|
| Comptabilité | `prospera-comptabilite-service` #91 | #89 |
| Paie | `prospera-paie-service` #10 (puis #11, C) | #7 |
| Document | `prospera-ocr-service` #64 | #63 |
| Relais | `prospera-admin-panel-service` #64 | dev |
| Écran | `prospera-frontend-expert-comptable` #179 | dev, après document et relais |
| Cloche | `prospera-notification-service` #123 (remplace #119), **fusionnée** | dev |
| Annulation des taux | `prospera-notification-service` #123, **fusionnée** | fait de paie #13 |
| Bouton « Prévenir l'associé », lien de la cloche | front, groupe C | après paie #10 |

Manifeste `notification` 1.5.0 : recopié ici à l'octet le 30/12/2026. À la fusion : manifestes `comptabilite` 0.35.0 et `paie` 0.6.0
(après la 0.5.0 de FE-145). Leur commit remplace `A-POSER-STORY-1355` dans `ORIGINE.json` de la paie et de notification.

## Preuves

- **Joué, à l'outil léger, sans les types** : comptabilité 8 essais et 6 cassures volontaires ; paie 67 et 30 ; document 134
  et 22 ; notification 2042 et 42. Toutes ces cassures ont été attrapées ; une 43e, qui monte l'application, attend le lot.
- **Pas joué** : types, lint, suites complètes, builds, écran et ses captures. Les lots sont déposés.
- **Pas prouvé** : les clics simultanés, l'annulation d'une transaction et la lecture sur Kafka, avec de vrais MongoDB et
  Kafka. Les essais sont écrits ; ils se sautent sans la pile, donc vérifier qu'ils sont **joués** et non sautés.
- **Limite connue** : un fait d'identité déjà purgé par Kafka ne revient pas. Un membre inscrit avant reste « Le cabinet »
  jusqu'à sa prochaine mise à jour de profil.
