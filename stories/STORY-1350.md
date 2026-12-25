# STORY-1350 : le dossier BLOQUE

Status: code (poste 2). Fiche et contrat écrits le 2026-12-25, avant le premier commit de code ; code rendu le 2026-12-25 : sinistres PR **#56** (`MNV-1350`, base `MNV-1349`), non fusionnée, à intégrer par le poste 1 après #55.

**Complexité :** forte (effet de la revue sur le dossier, écriture système chaînée, escalade, mots sortants)

**Épic :** EPIC-212. **Dépôt :** `prospera-sinistres-service`. Aucune modification du paiement, de Docker, de la table des transitions ni d'`auth-service`.
**Lot :** lot 9 du poste 2, n° 6, PR empilée sur `MNV-1349`. **Dépend de :** 1348 (score), 1349 (revue), 988 (machine, D-988-1 : constats).
**Ancrage :** FR-125, FR-130, FR-133, AD-4, AD-5, AD-22, H-101, J-17.

---

## Pourquoi

Le score et la revue ne touchaient à rien. Un dossier bloqué pouvait encore être validé, offert et mis en règlement, et les transitions 37 et 38 restaient fermées à tous.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Un score `BLOQUE` non écarté pose `signauxBloquants` (un seul code neutre, `CONTROLE_INTERNE`) ; une baisse du score ne lève rien ; une confirmation garde la suspension ; l'écartement la vide | tests, mutations |
| AC-2 | Les transitions de la table qui portent `AUCUN_SIGNAL_BLOQUANT` (10a, 10b, 14, 17, 18, 20) et le comité sont refusés sur un dossier bloqué ; l'instruction continue | tests générés de la table |
| AC-3 | La revue pose les constats `REVUE_ECARTE`, `REVUE_CONFIRME`, `AVIS_AUD_REQUIS` : 37 et 38 s'ouvrent à un droit habilité, et à lui seul | tests, mutations |
| AC-4 | Un nouveau signalement (31 à 36) retire ces constats dans la même écriture : une revue passée n'ouvre ni 37 ni 38 | tests, mutations |
| AC-5 | L'écriture est celle du système : piste chaînée au motif neutre, `dossier.changed`, idempotente, sans avancer la dernière action d'un agent ; rattrapée au calcul suivant | tests, mutations |
| AC-6 | La vue du dossier dit « Dossier suspendu » et « Dossier en cours d’instruction » ; sans droit de revue, les constats de la revue n'y sont pas ; la fiche d'appel ne dit que « dossier en cours d’instruction » | tests, mutations |
| AC-7 | Corporel automobile suspendu, revue non conclue : escalade après plus de 3 jours ouvrés, ou quand le terme légal d'une offre est à 3 jours ouvrés ou passé ; visible à la file, au détail, au cockpit ; tracée | tests, mutations |
| AC-8 | La décision d'escalade (pénalité qui court, offre motivée, offre sous réserve) s'enregistre avec son motif, droit `sinistres:fraude:confirmer` ; elle ne lève rien | tests, e2e, mutations |
| AC-9 | Confirmation : conservation longue (constat durable), alerte LBC à examiner, « indu à examiner » non disponible | tests, mutations |
| AC-10 | Aucun modèle de message sortant ne contient « fraude », « suspicion », « soupçon » ni « blanchiment » ; tout nouveau fichier de paramètres doit être classé sortant ou interne ; sur un dossier suspendu, un texte libre vers l'assuré ou un tiers qui les emploie est refusé (`MOT_INTERDIT`) | test qui lit les modèles |

## Décisions retenues par défaut (contestables)

- **D-1350-1** : le mécanisme est celui des constats (D-988-1) et de `signauxBloquants` ; la table n'est pas modifiée.
- **D-1350-2** : `signauxBloquants` ne porte que `CONTROLE_INTERNE` : le gestionnaire lit ce champ, il ne doit rien lui apprendre de la revue.
- **D-1350-3** : suspendu = le dernier cycle est `CONFIRME`, ou il n'est pas conclu et a atteint `BLOQUE`. Le statut `FRAUDE_SUSPECTEE` suspend déjà par la table.
- **D-1350-4** : l'état est recalculé du dossier et de la revue à chaque calcul du score et à chaque avis ou conclusion ; rien à rejouer en cas d'échec.
- **D-1350-5** : les transitions 37 et 38 restent des gestes humains ; conclure la revue ne change pas le statut.
- **D-1350-6** : la conclusion enregistre le niveau et les signalements lus à cet instant : un calcul en retard ne rouvre ni ne périme la revue qu'on vient de rendre.
- **D-1350-7** : escalade réservée au corporel automobile ; délai = celui de la revue (3, `revue-2026.1.json`) ; « 3 jours avant l'échéance » lu au plus protecteur (le terme est à 3 jours ouvrés ou moins). Terme légal = échéance réglementaire `OFFRE_*` non arrêtée.
- **D-1350-8** : la décision d'escalade est à la direction (`sinistres:fraude:confirmer`, aucun droit neuf) ; elle s'ajoute à la revue.
- **D-1350-9** : la conservation longue est un constat du dossier jamais retiré (`CONSERVATION_LONGUE`), lisible par l'archivage.
- **D-1350-10** : `sinistres.fraude.signalee@1` et `sinistres.realite.constatee@1` ne sont pas publiés : aucun schéma dans `contrat/` (demande à la plateforme).
- **D-1350-12** : la confirmation publie `sinistres.fraude.confirmee@1`, une seule fois par dossier, dans la transaction qui pose `CONSERVATION_LONGUE` (marque jamais retirée) ; des clés, la branche, la date et la version, ni motif, ni montant, ni acteur. Contrat : plateforme PR #84.
- **D-1350-11** : le calcul du score suit l'écriture sans que la commande l'attende. Avant tout geste qui exige l'absence de suspension (transitions 10a, 10b, 14, 17, 18, 20 ; offre ; accord ; accord du comité), la garde refait le calcul elle-même, sur les dossiers et non sur l'index, et refuse au moindre doute (échec, résultat non rangé, dossier qui a bougé) : `VERIFICATION_EN_COURS`, « Dossier en cours de vérification, réessayez dans un instant. ». Table des transitions intacte.

## Questions au PO (défaut appliqué)

- **Q-PO-1350-1** : un dossier rouvert après une fraude confirmée reste-t-il suspendu ? *Défaut : oui ; un nouveau signalement ouvre un cycle que la direction peut écarter.*
- **Q-PO-1350-2** : « offre motivée » ou « sous réserve » autorise-t-elle un envoi sur un dossier bloqué ? *Défaut : non, la décision est seulement enregistrée.*
- **Q-PO-1350-3** : la suspension s'applique-t-elle au mot « fraude » du courrier de refus après confirmation (J-17) ? *Défaut : la garde des textes libres cesse à la confirmation ; les modèles restent sans le mot.*

## Contrat

- Dossier : `signauxBloquants` = `['CONTROLE_INTERNE']` ou vide ; constats `REVUE_ECARTE`, `REVUE_CONFIRME`, `AVIS_AUD_REQUIS`, `CONSERVATION_LONGUE` ; vue : `suspension {libelle, mentionExterne}`.
- Piste : commandes `SUSPENSION_DU_DOSSIER`, `LEVEE_DE_SUSPENSION`, `CONSTATS_DU_CONTROLE_INTERNE`, rôle `SYSTEME`.
- Revue (`sinistres_revues_de_fraude`) : champ `escalade {le, motifs, decisions[]}` ; événements `ESCALADE`, `DECISION_ESCALADE`.
- `GET …/fraude/revues` : `escalade` par ligne, `alertesBlanchiment` ; `GET {dossierId}` : `escalade`, `consequences`.
- `POST …/fraude/revues/{dossierId}/escalade` `{roleExerce, decision: PENALITE_COURT|OFFRE_MOTIVEE|OFFRE_SOUS_RESERVE, motif}`. Refus : `DROIT_INSUFFISANT`, `SEPARATION_DES_TACHES`, `MOTIF_ECRIT`, `REVUE_INTROUVABLE`, `REVUE_CLOSE`, `ESCALADE_SANS_OBJET`, `ETAT_PERIME`.
- Cockpit : dimension `escalade` de `REVUES_DE_FRAUDE`. Relance et réponse à une réclamation : refus `MOT_INTERDIT`.

## Hors story (dépend d'un autre)

Suspension d'un ordre de règlement, opposition d'un chèque, quittance annulée (`paiement`, groupe C) ; notification du `DG`, d'`AUD` et du responsable LBC (`notification`, groupe B) ; provision à zéro à la confirmation ; courrier de refus (FR-122) ; écrans.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Sinistres PR #56 (`MNV-1350`, tête `ece0a34`, base `MNV-1349`), non fusionnée.

**Ce qui est livré** : `src/modules/sinistres/suspension/` (ce que la revue porte au dossier, seul écrivain ; la garde des mots), `revue/escalade.ts`, la route de décision d'escalade. Hors des dossiers neufs : `dossiers.service.ts` (vue « suspendu », constats retirés au signalement, `MOT_INTERDIT` à la relance), la fiche d'appel, la réponse aux réclamations, la dimension `escalade` du cockpit.

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite ; doublure Kafka hors dépôt) :

- au départ, sur `MNV-1349` : 133 suites sur 134 exécutées, 2 810 tests verts, 1 sauté ; e2e 67/67 ;
- à la fin : 136 suites sur 137, 2 874 tests verts, 1 sauté (`--maxWorkers=2`) ; e2e 70/70 ;
- mutations des règles neuves : 54 sur 54 rouges à la livraison, puis 15 sur 15 pour la garde de vérification (D-1350-11) et 2 sur 2 pour le fait de confirmation (D-1350-12) ;
- `tsc` 0 erreur, lint 0, `nest build`.

**Écarts avec le brief et le PRD**

- La fiche d'appel disait « dossier en cours d’examen » pour `FRAUDE_SUSPECTEE` ; elle dit « dossier en cours d’instruction » (FR-125). Le paramètre `fiche-2026.1.json`, figé par empreinte, n'est pas modifié.
- Un geste sensible relit le portefeuille et recalcule le score (au-delà de ce qui se lit en une fois, l'index fait foi). Reste hors garde : une écriture voisine validée entre la vérification et la fin de la commande, rattrapée par le calcul de ce voisin et au geste suivant.
- La provision à zéro à la confirmation (FR-133) n'est pas faite ici : par AD-11 `assurance` l'écrit, à partir de `sinistres.fraude.confirmee@1` (demande au journal poste 2).

**Reste au poste 1** : fusionner la plateforme PR #84 avant #56 puis recaler `ORIGINE-DES-SCHEMAS.json` sur le SHA de `dev`, enregistrer le schéma au registre (`npm run schemas:enregistrer`), réenregistrer le manifeste `sinistres` au catalogue ; `docker compose up` (câblage `SuspensionDuDossier`, `VerificationDuDossier`), mesure du temps d'un geste sensible à volume, suites Kafka et de câblage sans doublure, rattrapage des dossiers existants par le balayage de nuit (vrai Redis), rebase de la pile (`dossiers.service.ts` : 1296, 1297, 1311, 1298).

