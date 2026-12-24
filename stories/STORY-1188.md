# STORY-1188 : les relances automatiques des factures impayées de la PME

Status: done — livré le 2026-12-08 (prospera-ventes-service #22, `dev` `0432d8c` ; prospera-notification-service
#104, `dev` `6a3be8b`) ; fiche et contrat annoncés avant le code (prospera-stories #1285) — lot 8 de D, n° 18

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 18. « Fini quand » : calendrier de relance
paramétrable (avant, à et après l'échéance) ; e-mail et SMS avec le lien de paiement existant ; arrêt au paiement
complet.
**Épic :** EPIC-280 (CH-P5, « la PME cliente facture ses propres clients ») · **Points :** 5 · **Dépend de :** 1186
(ventes #19, `dev` `bfec2c2`), 1187 (ventes #21, `dev` `99beb36`).
**Maquette :** FE-177 (validée le 30/11, bloc FE-173 → 178), blocs 1 → 4 et 8 : « Qui me doit de l'argent » (en retard
d'abord, puis à venir ; par facture le reste dû, l'échéance, le déjà reçu, les relances parties ; un interrupteur par
client) ; le calendrier proposé (3 jours avant, le jour même, 7, 15 et 30 jours après ; un interrupteur par étape, les
jours qui se décalent, SMS et e-mail ; « avant » reste avant, « après » reste après) ; ce que reçoit le client (un SMS
avec le lien, le même pour toute la vie de la facture, et un e-mail s'il en a un) ; arrêt au paiement complet, paiement
partiel = relance du reste, facture pas encore envoyée jamais relancée, client coupé non relancé et étape manquée non
rattrapée, « Relancer maintenant » une fois par jour, « Il a payé en espèces » solde le reste en un geste. Choix par
défaut de FE-177 retenus : Q2 (calendrier −3, 0, +7, +15, +30 ; SMS et e-mail ; une relance manuelle par jour), Q3 (un
paiement partiel relance le reste), Q4 (payer une partie : oui — voir Q-D-53). Écarts servis ici : 4 (le reste dû,
pour la PME), 5 (SMS et e-mail au client sans compte), 7 (le planificateur des relances), 8 (les modèles de messages, en
français et en anglais) ; l'écart 6 (le compte d'encaissement de la PME) reste ouvert (Q-D-53).
**Dépôts :** `prospera-ventes-service` (D titulaire ; worktree `_wt-d-ventes`, branche `MNV-1188` depuis `origin/dev`
`99beb36`) ; `prospera-notification-service` (D titulaire ; branche `MNV-1188-notification`) : deux modèles et le
périmètre de l'appelant `ventes-service`. Aucun droit neuf (`auth-service` inchangé).

**Rituel (02/12)** : demande de A « → D (30/11, bloc FE-173 → FE-178) », point (5) — « relances avant, à et après
l'échéance, arrêt au paiement complet, paiements partiels » — servi ici (la première moitié, les récurrentes, l'a été
par 1187) ; le rattachement des faits au dossier du cabinet reste à 1189. Dette de 1186 jouée ici : la recette de bout
en bout sur la pile `grp-d` avec le SMS réel (`notification` et le faux agrégateur de `prospera-recette`), pour le
devis (lien et code) et pour la facture (envoi et relance). Aucune autre demande neuve à D chez A, B, C sur ces dépôts.

## Ce qui existait déjà

- **1185** : la facture de la PME (série `factures@<dossierId>`, TTC figé, échéance = émission + délai de la PME), sans
  Créance (D-1185-2 : `facturation` ne dépend plus de `paiement`) ni envoi.
- **1186** : l'envoi au client de la PME par la route directe de `notification` (appelant `ventes-service`, jeton de
  service, `cleIdempotence`), le patron du lien sans compte (jeton de 128 bits, empreinte seule gardée), la page
  publique limitée en débit.
- **1187** : le planificateur horaire (patron `setInterval`, un passage à la fois, la clé unique tranche entre
  répliques), le mode « émise et envoyée » dont l'envoi était renvoyé ici.
- **Rien** n'existait d'un reste dû de la facture de la PME, d'un paiement saisi, d'un envoi de la facture, d'une
  relance de facture ni d'un réglage de relance (FE-177, « Routes », relevé du 30/11).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — L'envoi de la facture** : le dirigeant envoie une facture de sa PME à son client : un SMS au téléphone du
  client et un e-mail s'il en a un, avec le montant, l'échéance et **le lien de la facture**. La facture est
  « envoyée » dès qu'un canal est parti ; une facture planifiée en mode « émise et envoyée » (1187) part toute seule.
- **AC-2 — Le lien, le même pour toute la vie de la facture** : il ouvre sans compte une page qui dit l'émetteur, le
  numéro, l'échéance, le total, le déjà payé, le reste dû et les modalités de paiement de la PME ; soldée, elle le
  dit et ne demande plus rien. Un jeton inconnu ou mal formé rend la même réponse.
- **AC-3 — Le reste dû et les paiements** : reste dû = TTC − paiements reçus, jamais négatif, jamais saisi ; le
  dirigeant enregistre un paiement, partiel ou du reste (« Il a payé en espèces », un geste) ; un paiement plus grand
  que le reste est refusé avec le reste ; deux paiements concurrents ne dépassent jamais le TTC ; une même clé
  d'idempotence n'enregistre rien deux fois.
- **AC-4 — Le calendrier paramétrable** : par PME, cinq étapes (avant, le jour même, trois après), chacune active ou
  non, les jours décalables (avant reste avant, après reste après, dans l'ordre), SMS et e-mail ; les défauts de
  FE-177 ; un interrupteur général et un par client.
- **AC-5 — La relance planifiée** : chaque étape active part **une fois par facture**, le jour de l'échéance plus
  l'étape, avec le reste dû de ce moment et le même lien ; **jamais** pour une facture soldée, non envoyée, d'un client
  coupé, d'une PME aux relances coupées ou d'une offre hors service (l'étape est retenue sautée et ne se rattrape
  pas), ni le jour même de l'envoi (24/12) ; un planificateur arrêté n'envoie à sa reprise que la plus récente des étapes échues ; rejoué, redémarré ou
  sur deux répliques, il n'envoie rien de plus.
- **AC-6 — Relancer maintenant** : une fois par jour et par facture, pour une facture envoyée et non soldée.
- **AC-7 — Qui me doit de l'argent** : le total restant dû, les factures en retard d'abord puis à venir, par facture le
  reste, le déjà reçu, l'échéance, l'envoi, les relances parties, l'interrupteur de son client.
- **AC-8 — Lecture croisée et droits** : une PME ne voit ni ne touche les factures, paiements, relances et réglages
  d'une autre (404) ; le salarié et l'associé n'agissent pas (403) ; rien ne bloque sans un code nommé.

## Décisions retenues par défaut (contestables)

- **D-1188-1 — L'envoi** : `POST …/factures/{factureId}/envoi`. Canaux : SMS si le client a un téléphone et que le SMS
  est permis par les réglages, e-mail s'il a une adresse et que l'e-mail est permis ; aucun des deux ⇒
  `409 CLIENT_INJOIGNABLE`. Chaque canal a son issue (`ENVOYE`, `NON_CONFIGURE`, `ECHEC`) ; `envoyeeLe` est posé au
  premier envoi dont un canal est `ENVOYE`, sinon rien. Renvoyer est permis : la clé d'idempotence de `notification`
  est `facture-envoi:<factureId>:<jour>`, deux envois le même jour ne font partir qu'un message par canal. Une facture
  du mode « émise et envoyée » de 1187 est marquée `aEnvoyer` à son émission ; le planificateur des relances l'envoie
  (clé `facture-envoi:<factureId>:auto`), et réessaie au passage suivant après une panne. Une facture dont aucun canal
  n'est réglé attend hors de la file, et part au premier passage où un de ses canaux est prêt. Chaque passage prend les
  factures à tour de rôle entre organisations. *Amendée le 24/12.*
- **D-1188-2 — Le lien de la facture, un pour sa vie** : le jeton (128 bits, base64url, 22 caractères, la forme de
  1065) est **dérivé** : HMAC-SHA256 de `FACTURATION_FACTURES_LIENS_SECRET` (32 caractères au moins) sur
  `facture-pme|<organisationId>|<factureId>`. Il se recalcule à chaque message (rien de secret n'est gardé en base),
  son empreinte SHA-256 est posée sur la facture avant que le lien ne sorte (envoi, relance, D-1188-14 ; index unique
  partiel) et sert seule à la lecture ; elle est récrite si le secret a changé, pour que le lien d'aujourd'hui s'ouvre.
  Pas d'expiration. Sans secret ni adresse (`FACTURATION_FACTURES_LIENS_BASE_URL`) : l'envoi est refusé
  `503 LIEN_DE_FACTURE_NON_CONFIGURE`, la relance retenue `NON_CONFIGUREE`. Changer le secret change tous les liens
  (nommé : la rotation). *Amendée le 24/12 (relais).*
- **D-1188-3 — La page publique** : `GET /api/v1/facturation/factures-publiques/{jeton}`, sans compte, 20 requêtes par
  minute et par adresse, `no-store`, `noindex`, `no-referrer` (patron de 1186) : `{ emetteur, numero, emiseLe,
  echeanceLe, client: { nom }, devise, montantTtcMineur, payeMineur, resteDuMineur, statutDeReglement, soldeeLe,
  modalitesDePaiement }` ; ni lignes, ni adresse, ni téléphone. `404 LIEN_INCONNU` (inconnu ou mal formé).
- **D-1188-4 — Le reste dû tenu par `ventes`** (Q-D-53) : la facture de la PME n'a pas de Créance (D-1185-2) ; elle
  porte `payeMineur` et `soldeeLe`. `POST …/factures/{factureId}/paiements` (`Idempotency-Key`) `{ montantMineur?,
  moyen: ESPECES | MOBILE_MONEY | VIREMENT | CHEQUE | AUTRE, recuLe?: AAAA-MM-JJ, reference? }` : sans montant, le reste
  (« Il a payé en espèces ») ; dans une transaction, la ligne de paiement et une hausse **sous condition** de
  `payeMineur` (`TTC − payé ≥ montant`), puis `soldeeLe` quand le reste tombe à 0. Refus : `422
  PAIEMENT_SUPERIEUR_AU_RESTE_DU` (`details.resteDuMineur`), `409 FACTURE_SOLDEE`, `409
  CLE_REUTILISEE_AVEC_AUTRE_CHARGE`. L'annulation d'un paiement saisi : D-1188-15.
- **D-1188-5 — Le calendrier** : réglages par PME (`facturation_relances_pme_reglages`, un par dossier, défauts tant
  qu'aucun n'est écrit) : `{ actives, canaux: { sms, email }, etapes: { AVANT: { jours, actif }, ECHEANCE: { actif },
  APRES_1, APRES_2, APRES_3: { jours, actif } }, modalitesDePaiement }` ; défauts `true`, SMS et e-mail, −3, 0, 7, 15, 30
  tous actifs. Règles : `AVANT` ∈ [−30, −1] ; `ECHEANCE` à 0 (il ne se déplace pas) ; `APRES_1 < APRES_2 < APRES_3` dans
  [1, 120] ; un canal au moins ; `modalitesDePaiement` ≤ 300 caractères ou `null`. Une étape s'identifie par son code,
  pas par ses jours : décaler une étape ne la fait pas repartir.
- **D-1188-6 — Le client coupé** : sans carnet de clients (FE-176 écart 5), un client est reconnu par `clientCle` :
  16 caractères hexadécimaux de SHA-256 des chiffres de son téléphone, sinon de son nom réduit (minuscules, espaces
  simples). `PUT …/relances/clients/{clientCle}` `{ actif }` ; la facture et « Qui me doit » portent `clientCle` et
  `relancesClientActives`.
- **D-1188-7 — Une relance, une ligne** : `facturation_relances_pme`, clé unique `(organisationId, factureId, cle)` —
  `cle` = le code de l'étape, ou `MANUELLE:<jour>`. La ligne s'écrit **avant** l'envoi (`A_ENVOYER`) : seul celui qui
  l'a écrite envoie ; puis son issue (`ENVOYEE`, `ECHEC`, `NON_CONFIGUREE`, avec l'issue par canal) ; ou `SAUTEE` avec
  son motif (`RATTRAPAGE`, `RELANCES_COUPEES`, `CLIENT_COUPE`, `CLIENT_INJOIGNABLE`, `FACTURATION_INACTIVE`,
  `FACTURE_ENVOYEE_CE_JOUR`). Elle garde le reste relancé. **Une ligne dont rien n'est parti se reprend** (`ECHEC`,
  `NON_CONFIGUREE`, ou restée `A_ENVOYER` plus de cinq minutes après un arrêt du service) : la même ligne, la même clé d'idempotence — un `ECHEC` couvre un délai
  dépassé, donc un message peut-être parti —, le reste du moment, un seul gagnant. Une étape planifiée se réessaie **une
  fois par jour** (à chaque passage, un numéro invalide serait réessayé chaque heure pendant 120 jours) ; elle est
  sautée (`RATTRAPAGE`) dès qu'une étape plus tardive ou un « Relancer maintenant » parti la remplace. Un `200` de
  `notification` dont l'envoi est `echoue` ou `ecarte` se lit `ECHEC`. *Amendée le 24/12 (relais) : elle disait « ne se
  réessaie pas seule », et la relance du jour ratée était bloquée jusqu'au lendemain. L'essai quotidien d'une étape
  planifiée, jusqu'à l'étape suivante et sous la même clé d'envoi, est confirmé par l'arbitrage du 24/12.*
- **D-1188-8 — Le planificateur des relances** : un balayage par heure (`FACTURATION_RELANCES_INTERVALLE_MS`,
  3 600 000 par défaut ; 0 : arrêté), un passage à la fois par instance, sans verrou entre répliques (la clé unique
  tranche) ; « aujourd'hui » est le jour UTC (Lomé). Il envoie d'abord les factures `aEnvoyer`, puis, pour chaque
  facture envoyée, non soldée, d'échéance entre aujourd'hui − 120 et aujourd'hui + 30 jours : les étapes **dues** sont
  les étapes actives dont la date (échéance + jours) est **strictement après** le jour de l'envoi (`envoyeeLe`, par
  message ou à la main), au plus tard aujourd'hui, et qui n'ont pas de ligne, ou une ligne dont rien n'est parti (D-1188-7) ; la plus récente part si aucune étape plus tardive n'est déjà
  faite, les autres sont retenues `SAUTEE` (`RATTRAPAGE`). Relances coupées, client coupé ou injoignable, offre hors
  service (lue comme 1187, D-1187-10) : toutes les dues sont retenues `SAUTEE` avec leur motif. L'étape dont la date
  est le jour même de l'envoi est retenue `SAUTEE` (`FACTURE_ENVOYEE_CE_JOUR`) et ne se rattrape pas : le client vient de
  recevoir la facture. *Arbitrage du 24/12 : avant, elle partait le jour même.*
  Le balayage examine toutes les factures de la fenêtre, sans plafond, à tour de rôle entre organisations, une fois
  par jour chacune ; une facture dont l'examen a échoué est reprise au passage suivant. *Amendée le 24/12.*
- **D-1188-9 — Relancer maintenant** : `POST …/factures/{factureId}/relances` : `409 FACTURE_NON_ENVOYEE`,
  `409 FACTURE_SOLDEE`, `409 CLIENT_INJOIGNABLE`, `409 RELANCE_DEJA_FAITE_AUJOURD_HUI` (partie, ou en cours d'envoi) ;
  permise pour un client coupé (le geste est explicite). Ratée, elle se refait le jour même (D-1188-7). *Amendée le
  24/12 (relais).*
- **D-1188-10 — Les messages** (`notification`, route directe, appelant `ventes-service`) : `facturation-facture-lien`
  (`emetteur`, `numero`, `montant`, `echeance`, `lien`) et `facturation-facture-relance` (`emetteur`, `numero`,
  `reste`, `echeance`, `lien`), en SMS (GSM 03.38) et en e-mail, français et anglais ; porteurs de secret (le lien).
  Les montants sont écrits en texte (`207 400 XOF`), les dates en `JJ/MM/AAAA`.
- **D-1188-11 — L'e-mail du client** : `client.email` facultatif (254 caractères, forme `x@y.z`) sur la facture de 1185
  et le modèle de 1187 ; l'empreinte d'idempotence ne le compte que s'il est donné (les clés d'avant gardent la leur).
  Le devis ne le porte pas encore (nommé).
- **D-1188-12 — Droits et lecture croisée** : `facturation:facture:emettre` pour tout (envoyer, saisir un paiement,
  régler les relances, couper un client, relancer, lire « Qui me doit ») — le droit du dirigeant de 1185 ; aucun droit
  neuf. Une facture d'une autre PME ou d'un autre cabinet : `404 FACTURE_INCONNUE`.
- **D-1188-13 — Aucun fait, aucune Créance** : comme 1185 → 1187 ; les faits de la facture et de ses paiements portant
  le dossier sont à 1189.

Les trois suivantes viennent de l'arbitrage de FE-177 (24/12), code en relais de D par A :

- **D-1188-14 — L'adresse du lien, rendue au dirigeant** : la même que dans les messages, aussi pour un client sans
  téléphone ni e-mail. La rendre (ou la copier) ne note rien : la facture reste non envoyée. L'adresse ouvre la facture
  sans compte : ni journal ni piste ne la portent.
- **D-1188-15 — Annuler un paiement saisi** : le dirigeant, sans délai, une fois, avec un motif (`MAUVAIS_MONTANT`,
  `MAUVAISE_FACTURE`, `REVENU_IMPAYE`, `AUTRE` et sa phrase). La ligne reste, marquée ; dans la même transaction le payé
  baisse et `soldeeLe` se vide. Une facture **soldée** ainsi rouverte garde le jour (`rouverteLe`) : ses étapes jusqu'à
  ce jour compris ne se rattrapent pas, aucun message ne part, la suivante part pour le nouveau reste. Une facture
  jamais soldée garde son calendrier. *La reprise à l'étape suivante est confirmée par l'arbitrage du 24/12.*
  La clé d'idempotence du paiement annulé ne rend plus « noté » : `409 PAIEMENT_ANNULE`. La piste garde le code du motif, la phrase d'`AUTRE` reste sur la ligne.
- **D-1188-16 — « Je l'ai transmise »** : pose `envoyeeLe` et sa trace (`transmiseLe`, `transmisePar`), aucun message ne
  part, les relances suivent le calendrier. Ne se retire pas ; refait, rend le premier geste. Une facture partie par
  message n'en a pas besoin (`409 FACTURE_DEJA_ENVOYEE`). Transmise le jour d'une étape, cette étape ne part pas
  (`FACTURE_ENVOYEE_CE_JOUR`, D-1188-8) ; la suivante part. *Arbitrage du 24/12.*

## Contrat (annoncé avant le code)

Sous `/api/v1/facturation/pme/{dossierId}`, garde du module `facturation`, ouvertes au client (jeton `espace-client`,
son dossier), toutes `facturation:facture:emettre` ; refus de la garde inchangés.

- **`POST /factures/{factureId}/envoi`** — 200 `{ factureId, envoyeeLe, canaux: { sms: ENVOYE | NON_CONFIGURE | ECHEC |
  null, email: … | null } }`.
- **`GET /factures/{factureId}/paiements`** ; **`POST /factures/{factureId}/paiements`** — en-tête `Idempotency-Key` (8 à
  128) ; 201 `{ paiementId, factureId, montantMineur, moyen, recuLe, reference, saisiPar, saisiLe, resteDuMineur,
  statutDeReglement, rejeu }`.
  *24/12 :* `+ annulation: { le, par, motif, precision } | null` ; `resteDuMineur` reste celui d'après ce paiement.
- *24/12* **`POST /factures/{factureId}/paiements/{paiementId}/annulation`** — `{ motif, precision? }` (`precision` : 3 à
  200 caractères, obligatoire pour `AUTRE`, refusée pour les autres) ; 200 `{ paiement, facture: { factureId, payeMineur,
  resteDuMineur, statutDeReglement, soldeeLe } }`.
- *24/12* **`POST /factures/{factureId}/lien`** (sans corps) — 200 `{ factureId, adresse }`, `no-store`, la même à chaque
  appel.
- *24/12* **`POST /factures/{factureId}/transmission`** (sans corps) — 200 `{ factureId, envoyeeLe, transmiseLe,
  joignable }` ; `joignable: false` : aucune relance ne partira.
- **`GET /factures/{factureId}/relances`** (les lignes, les plus récentes d'abord) ; **`POST
  /factures/{factureId}/relances`** — 201 la ligne `{ relanceId, factureId, cle, etape, jour, issue, motif, canaux,
  resteDuMineur, le }` ; *24/12 :* refaite après un échec, la même `relanceId` ; motifs neufs d'une
  étape `SAUTEE` : `CLIENT_INJOIGNABLE`, `FACTURE_ENVOYEE_CE_JOUR`.
- **`GET /relances`**, **`PUT /relances`** — les réglages (D-1188-5), 200 `+ revision`.
- **`PUT /relances/clients/{clientCle}`** `{ actif }` — 200 `{ clientCle, actif }`.
- **`GET /impayes`** — `{ devise, resteDuTotalMineur, factures, enRetard: [...], aVenir: [...] }`, chaque ligne
  `{ factureId, numero, client: { nom }, clientCle, relancesClientActives, montantTtcMineur, payeMineur, resteDuMineur,
  echeanceLe, joursDeRetard, envoyeeLe, transmiseLe, relancesParties, derniereRelanceLe }` (200 au plus).
- **Facture de la PME** (vue) : `+ payeMineur`, `resteDuMineur`, `statutDeReglement` (`NON_PAYEE`,
  `PARTIELLEMENT_PAYEE`, `PAYEE`), `soldeeLe`, `envoyeeLe`, `transmiseLe` (24/12), `clientCle` ; `client.email` (facultatif, D-1188-11).
- **Public** : `GET /api/v1/facturation/factures-publiques/{jeton}` (D-1188-3).
- Refus : `400 REGLAGES_DE_RELANCE_INVALIDES` (`details.champs`), `PAIEMENT_INVALIDE`, `CLE_D_IDEMPOTENCE_MANQUANTE` ;
  `404 FACTURATION_PME_INCONNUE`, `FACTURE_INCONNUE`, `LIEN_INCONNU` ; `409 CLIENT_INJOIGNABLE`, `FACTURE_SOLDEE`,
  `FACTURE_NON_ENVOYEE`, `RELANCE_DEJA_FAITE_AUJOURD_HUI`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE` ;
  `422 PAIEMENT_SUPERIEUR_AU_RESTE_DU` ; `503 LIEN_DE_FACTURE_NON_CONFIGURE`. *24/12 :* `400 ANNULATION_INVALIDE`
  (`details.champs`), `404 PAIEMENT_INCONNU`, `409 PAIEMENT_DEJA_ANNULE`, `PAIEMENT_ANNULE` (`details.paiementId`),
  `FACTURE_DEJA_ENVOYEE`.
- Configuration : `FACTURATION_RELANCES_INTERVALLE_MS` (0 à 86 400 000 ; 3 600 000 par défaut),
  `FACTURATION_FACTURES_LIENS_BASE_URL`, `FACTURATION_FACTURES_LIENS_SECRET` (≥ 32 caractères ; facultatifs : sans
  eux, D-1188-2).
- `notification` : deux modèles système (D-1188-10), dans le périmètre de l'appelant `ventes-service` et parmi les
  porteurs de secret.
- Aucun fait neuf ni changé ; aucun droit neuf ; manifeste inchangé. Collections neuves `facturation_paiements_pme`
  (index unique `(organisationId, cle)`), `facturation_relances_pme` (index unique `(organisationId, factureId, cle)`),
  `facturation_relances_pme_reglages` (unique `(organisationId, dossierId)`), `facturation_clients_sans_relance_pme`
  (unique `(organisationId, dossierId, clientCle)`) ; sur `facturation_factures_pme`, index unique partiel
  `lienEmpreinte` et index du balayage.

## Fichiers communs (D-L8-1)

`ventes` (D titulaire) : `src/config/configuration.ts`, `src/config/env.validation.ts` (trois variables),
`src/modules/facturation/facturation.module.ts` (contrôleurs et services des relances). `notification` (D titulaire) :
`src/domain/envoi/appelants-de-service.ts`, `src/domain/envoi/porteur-de-secret.ts`, le catalogue et l'inventaire des
modèles système. Aucun manifeste, aucune migration (index Mongoose), aucune dépendance, aucun Dockerfile.

## Demandes

- **→ A** (information) : les types de « Qui me doit de l'argent », du réglage des relances et de la page de la facture
  se génèrent de l'OpenAPI vivant de `ventes` ; l'adresse du lien est `FACTURATION_FACTURES_LIENS_BASE_URL` + jeton (la
  page de A au déploiement) ; la page de paiement de FE-177 (TMoney, Moov Money) attend Q-D-53.

- **→ A** (24/12) : la clé d'idempotence d'un paiement ne doit pas revenir après une annulation. Formée de la facture et
  du déjà payé, elle reprend sa valeur d'avant et reçoit `409 PAIEMENT_ANNULE` : y ajouter le nombre de paiements lus.
- **→ A** (24/12, écran de FE-177) : deux motifs neufs à écrire. `FACTURE_ENVOYEE_CE_JOUR` : « non envoyée : votre
  client a eu la facture ce jour-là » ; `CLIENT_INJOIGNABLE` : « non envoyée : aucun moyen d'écrire à ce client ».
- **`notification`** (D, constaté le 24/12 sur `262bf1d`) : après un `422` ou un `429`, rien n'est écrit et la même clé
  envoie vraiment. Après un délai dépassé, elle rend l'envoi déjà écrit. Il manque : (a) dire qu'une réponse est un rejeu
  (`rejeu: true`) : le message parti portait l'ancien reste, la ligne garde le nouveau ; (b) remettre en file un envoi
  resté `prepare` (arrêt ou panne de Redis entre l'écriture et la file) : aujourd'hui `200 prepare`, et rien ne part ;
  (c) refaire sous la même clé un envoi `echoue` : la relance reste sinon `ECHEC` jusqu'au lendemain.

## Nommé pour plus tard

- Le paiement en ligne depuis le lien (une demande de `paiement` vers le compte d'encaissement de la PME : FE-177 écart
  6, B et D ; Q-D-53).
- Les avoirs de la PME (série `AV-`, avec le cabinet) et leur effet sur le reste dû.
- La rotation du secret des liens ; l'e-mail du client sur le devis ; un échec survenu après l'acceptation par
  `notification` (le fait `ENVOI_ECHOUE` n'est pas écouté : la relance reste `ENVOYEE`).
- Les faits de la facture et de ses paiements, portant le dossier (1189).

## Suivi du 24/12 (prospera-ventes-service #28, brouillon ; relais de D par A)

Branche `MNV-suivi-ventes`, empilée sur `MNV-sms-pret-ventes` : D-1188-2, 7, 8 et 9 amendées, D-1188-14 à 16, et
D-1187-11. À fusionner après relecture par D, le lot déposé et les `int-spec` sous MongoDB (`relances-pme-http`,
`recurrentes-pme-http`, `devis-pme-http`).

Arbitrage du 24/12 (Fable, par délégation de l'utilisateur) : (1) une étape planifiée ratée se réessaie une fois par
jour jusqu'à l'étape suivante, sous la même clé d'envoi (D-1188-7) ; (2) l'étape du jour de l'envoi ou de la transmission
ne part pas et ne se rattrape pas (D-1188-8, 16) ; (3) une facture rouverte par une annulation reprend à l'étape suivante
(D-1188-15).

## Livré (2026-12-08)

- **prospera-ventes-service #22** (`dev` `0432d8c`) : `src/modules/facturation/pme/relances/` (fonctions pures
  `relances.ts` : calendrier, décision du planificateur, jeton dérivé, clé du client, reste dû, lecture des réglages et
  d'un paiement ; schémas des paiements, relances, réglages, clients coupés ; `RelancesDesFacturesPme` ;
  `PlanificateurDesRelances` ; contrôleurs `RelancesPmeController` et `FacturesPubliquesController`) ; facture de la PME
  `payeMineur`, `soldeeLe`, `envoyeeLe`, `aEnvoyer`, `lienEmpreinte`, `clientCle`, `client.email` (D-1188-11) ; la
  facture du mode « émise et envoyée » de 1187 marquée `aEnvoyer`. Communs (annoncés) : configuration, validation
  d'environnement (trois variables), module `facturation`. Aucun manifeste, aucune migration, aucun fait, aucune
  dépendance, aucun Dockerfile.
- **Correctif de 1186 trouvé par la recette** : le corps de la route directe de `notification` portait le canal en
  majuscules (`SMS`) ; `notification` n'admet que `sms`, `email`… (`NOMS_CANAUX`) et rendait **400** — le banc
  doublait `notification`, la recette de bout en bout de 1186 n'avait pas été jouée. Le canal part en minuscules
  (`corpsDeLEnvoi`, spec). Même défaut constaté dans `prospera-cabinet-service` (1089 de C) : C prévenu, **servi** par C
  (prospera-cabinet-service #3, `dev` `e459ba2`, D-1089-27).
- **prospera-notification-service #104** (`dev` `6a3be8b`) : modèles système `facturation-facture-lien` et
  `facturation-facture-relance` (SMS GSM 03.38 et e-mail, fr et en), porteurs de secret, dans le périmètre de
  l'appelant `ventes-service`. Manifeste inchangé : aucune recopie au catalogue.

## Preuves

- **Node 24** (archive git, MongoDB 7 en jeu de répliques) : intégration **22/22 suites (230 tests)** sur `1755cc6`, dont `relances-pme-http` **6/6** (envoi SMS et e-mail avec le lien, renvoi le lendemain sans changer `envoyeeLe` ; page sans compte, `no-store`, `noindex`, `no-referrer`, jeton inconnu ou mal formé : même 404, 21e requête 429 ; paiements : clé manquante, corps invalide, plus que le reste avec le reste, partiel, rejeu, clé réutilisée, « Il a payé en espèces », soldée ; calendrier réglé, refus nommés ; **quatre répliques ⇒ une relance** ; reste du moment ; décalage sans redépart ; **rattrapage : la plus récente seule** ; client coupé, relances coupées, offre hors service sautés sans rattrapage ; relance manuelle une fois par jour, permise au client coupé ; échec non réessayé ; « émise et envoyée » de 1187 ; lien non configuré 503 et `NON_CONFIGUREE` ; injoignable ; **dix « Il a payé » concurrents ⇒ un, payé = TTC ; une même clé cinq fois ⇒ un paiement ; dix « Relancer maintenant » ⇒ une** ; lecture croisée 404, salarié et associé 403), e2e **2/2 (32)**, `npm run build` ; sur `f9df954` (après le correctif de l'invariant) : unitaires **74/74 suites (867 tests)**, `relances-pme-http` 6/6.
- **Mutations** : service **18/18** rouges (intégration Node 24 ; six réécrites pour compiler, `noUnusedLocals`) ; fonctions pures **12/12** rouges (Node 25 ; trois réécrites ; deux assertions ajoutées d'abord : l'ordre du premier « après », deux clients sans téléphone).
- **Node 25** : `relances.spec.ts` 28/28, `devis.spec.ts` 35/35, `acces.invariant.spec.ts` 14/14 ; `tsc` ; lint des fichiers touchés.
- **Correctif du contrôle final** : `acces.invariant.spec.ts` rougissait — la page de la facture admise parmi les routes publiques nommées (`src/socle/acces/route-publique.decorator.ts`, AD-33, D-1188-3).
- **Pile `grp-d`** (ventes `0432d8c`, auth, dossier, notification `6a3be8b`, kyc, catalogue, paiement à leur `origin/dev` ;
  images runtime ; §1.5) : la recette de bout en bout avec le SMS réel (`scripts/recette/1188/relances-pme.recette.ts` : passerelle SMS du cabinet armée par le support de Money Vibes vers le faux agrégateur, devis de 1186 par SMS et code, facture par SMS et e-mail, relance planifiée, paiements, lecture croisée, secrets) a tourné une fois jusqu'aux envois (07/12 19:30) et **a trouvé un défaut de 1186** : `notification` rendait 400 au canal `SMS` en majuscules (corrigé, voir « Livré »). **Non jouée jusqu'au bout, cause environnement** : poste surchargé le soir du 07/12 (cache de construction perdu, coupure DNS, Kafka unhealthy, amorçage en deux passes : plus de 25 min de mise en place sous le verrou), alors que la règle des 30 min tient ; la session de groupe a demandé de conclure sans elle. Compose `grp-d` : ventes et notification **healthy** à chaque levée (§1.5), `UnknownDependencies` 0, routes `relances` et `factures-publiques` mappées, 401 sans jeton. Nommée : la rejouer sur un poste calme (`s1188/pile.sh recette`).
- **Verrou Docker** : 07/12 18:17 → 18:20 et 18:20 → 18:23 (Node 24, deux copies d'un même script), 18:25 → 18:35 (Node 24 et mutations), 18:37 → 18:50 et 18:52 → 19:04 (images de la pile, en deux), 19:30 → 19:54 (recette, coupée à la main), 20:12 → 20:22 (recette, image périmée, coupée), 21:51 → 22:12 (recette, Kafka), **22:19 → 22:59 (recette : 40 min, au-delà de la règle des 30 min — amorçage lent et `down -v` expiré ; douze conteneurs laissés, retirés par la session de groupe à 23:05)** ; 08/12 00:29 → 00:35 (final), 00:46 → 00:50 (unitaires) ; rendu par `trap EXIT` ; le trap de la pile vérifie désormais zéro conteneur `grp-d` avant de rendre (règle du 07/12) ; aucun conteneur `grp-d`.

## Pièges

- **Un banc qui double le service appelé ne prouve pas le contrat** : le canal `SMS` passait le banc de 1186 et de
  1188 et rendait 400 sur la vraie `notification`. La recette de bout en bout (nommée par 1186) l'a trouvé.
- **Une facture sans adresse du client** est refusée à l'émission (`409 MENTION_OBLIGATOIRE_MANQUANTE`) : les clients
  de passage d'un banc portent une adresse.
- **Le cache de construction peut disparaître entre deux sessions** (poste partagé) : `up --build` de la recette a
  reconstruit toutes les images (12 min) ; garder de la marge sous les 30 min du verrou.
- **`noUnusedLocals`** : les mutants qui retirent le seul usage d'une variable (`jour`, `jeton`, `parti`, `dossierId`,
  `joursEntre`) se réécrivent pour garder l'usage.

## Suivante

STORY-1189 (les faits de la facture et de ses paiements portant le dossier ; `_wt-d-ventes`). Sa preuve attendait 1143
de B : **fusionnée** (comptabilité #26, `dev` `7278bd2`).
