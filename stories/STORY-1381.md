# STORY-1381 : lire la provision remise à zéro pour fraude ; le gestionnaire ne voit pas la fraude

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25 : sinistres PR **#57** (`MNV-1381`, tête `6e4898e`, base `MNV-1350`), non fusionnée.

**Complexité :** moyenne (un lecteur de fait élargi ; un droit retiré et toutes les lectures vérifiées)

**Épic :** EPIC-215 / EPIC-212 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2, demande de STORY-1380 et question Q-PO-1348-3 tranchée par le PO. **Dépend de :** 1068 (provision lue), 1348 → 1350 (score, revue, suspension), 1362 (droits), 1380 (le fait élargi).
**Ancrage :** FR-133, FR-128, FR-130, FR-125, AD-11.
**Contrats :** `assurance.provision.changed@1` amendé (motif `FRAUDE_CONFIRMEE`, origine `SYSTEME` ; plateforme PR #85), lu seulement.
**Hors story :** `paiement`, `assurance-service`, `auth-service` (demande écrite), `machine/table.ts`, tout écran.

---

## Pourquoi

Le lecteur écarte le motif et l'origine neufs : le dossier garde l'ancienne provision. Et le serveur laisse le gestionnaire lire le score et les signaux, ce que le PO refuse : il voit « Dossier suspendu », rien d'autre ; l'accueil non plus.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Le fait avec `FRAUDE_CONFIRMEE` et `SYSTEME` est appliqué ; les faits `HUMAIN` et `REPRISE` le restent ; `sinistres` ne peut toujours pas proposer ce motif | tests, contrat copié à l'octet, mutations |
| AC-2 | La provision du dossier et de la fiche d'appel passe à zéro | tests, e2e |
| AC-3 | La provision du dossier porte son historique ; la remise à zéro s'y lit « Remise à zéro par le système, fraude confirmée » avec le droit de lecture fraude, « Provision révisée par le système » sinon, sans motif ni référence du fait | tests, e2e, mutations |
| AC-4 | Le profil par défaut du gestionnaire ne porte plus `sinistres:fraude:consulter` ; l'accueil ne l'a pas | tests |
| AC-5 | Sans ce droit : ni score, ni signaux, ni revue sur le score, la file de revue, le dossier, la piste, la décision, la fiche d'appel, la recherche, le cockpit, le contrôle interne et le dossier CRCA ; avec le droit, ils sont rendus | un test par route, contre-preuves, mutations |
| AC-6 | Sans ce droit, le statut `FRAUDE_SUSPECTEE` se lit `SUSPENDU`, et un filtre sur ce statut est refusé | e2e, mutations |

## Décisions retenues par défaut (contestables)

- **D-1381-1** : le droit est `sinistres:fraude:consulter`. Les profils sont des données versionnées : `profils-2026.2.json` retire ce seul droit à `GEST` ; `2026.1` reste.
- **D-1381-2** : le gestionnaire garde `sinistres:fraude:signaler` (il signale sans relire le score).
- **D-1381-3** : la file, le détail et les actes de revue exigent un droit de revue **et** le droit de lecture fraude (un rôle composé par la compagnie ne les sépare pas).
- **D-1381-4** : le masque est appliqué à la sortie de tous les contrôleurs du module (test de présence) : `FRAUDE_SUSPECTEE` devient `SUSPENDU` pour qui n'a pas le droit. Le statut rangé, la table et les faits ne changent pas.
- **D-1381-5** : sans le droit, la piste du dossier perd le motif et les conditions des lignes de signalement ou de fraude ; la piste rangée et son chaînage ne changent pas.
- **D-1381-6** : l'historique de la provision est tenu par `sinistres` à partir des faits reçus (collection `sinistres_provisions_historique`, ajout seul) ; les mouvements d'avant n'y sont qu'après un rejeu du groupe.

## Questions au PO (défaut appliqué)

- **Q-PO-1381-1 — Le gestionnaire qui a signalé voit-il « fraude suspectée » ?** Défaut : non, « Dossier suspendu » comme les autres.
- **Q-PO-1381-2 — Le gestionnaire peut-il encore demander le recalcul du score (qui relit la police) ?** Défaut : non, la route exige le droit de lecture.

---

## Livraison (poste 2)

**Prouvé (sans Docker, `mongod` 7.0.14 local en jeu de répliques arrêté ensuite, Kafka doublé hors dépôt) :**

- au départ, sur `MNV-1350` (copie propre) : 2 873 verts, 1 sauté, 1 rouge (`modules-isoles`, dû à la copie hors dépôt ; vert sur la branche) ;
- à la fin : 137 suites sur 138, **2 889 tests verts, 1 sauté** (`--maxWorkers=2`) ; e2e **79/79** (14 suites, dont `fraude-masquee`, 9 essais) ;
- **37 mutations sur 37 rouges** sur le comportement ;
- `tsc` 0, lint 0, `nest build`.

**Routes vérifiées** (gestionnaire et accueil sans le droit, contre-preuve avec) : score, recalcul, règles ; file, détail et actes de revue ; dossier ; piste du dossier ; fiche d'appel ; recherche et son filtre d'étape ; files ; cockpit, lignes et export ; contrôle interne (files, constats, piste, export) ; dossier CRCA ; décision (essais unitaires).

**Ajouts aux décisions**

- **D-1381-7** : sans le droit, la fiche de décision ne dit ni « aucun signal » ni « signal bloquant » : un dossier fermé à la décision se lit « Dossier suspendu ».
- **D-1381-8** : sans le droit, l'étape se demande `SUSPENDU` (recherche, cockpit) ; `FRAUDE_SUSPECTEE` est refusé comme inconnu.

**Écarts**

- Le cockpit n'affiche aucune provision : rien à y remettre à zéro.
- La table des transitions n'est pas touchée : qui a `fraude:signaler` voit toujours l'action « Signaler une suspicion de fraude » (le gestionnaire signale).
- Le journal des consultations (route réservée à `journal:consulter`, et sa section du dossier CRCA) garde les écrans `FRAUDE` et `REVUE_FRAUDE` : il dit qu'on a consulté, jamais un score ni un signal.
- Un motif de la piste d'un dossier corporel reste masqué à tous dans le contrôle interne (santé), comme avant.
- Les réponses des commandes rejouées sont masquées à la sortie, pas dans la base.

**Demande à `auth-service`** (au journal) : retirer `GEST` de `sinistres:fraude:consulter`. Tant que ce n'est pas fait, **en service le gestionnaire lit toujours la fraude** : les droits viennent de `GET /moi/droits`.

**Reste au poste 1 :** auth #92/#93 amendées avant la mise en service ; plateforme #84 puis #85 et recaler `ORIGINE-DES-SCHEMAS.json` sur `dev` ; rebase de la pile (`dossiers.service.ts`) ; `docker compose up` (modèle `SinistresProvisionHistorique`) ; suites Kafka et de câblage sans doublure ; si un fait `FRAUDE_CONFIRMEE` a été écarté avant #57, ou pour remplir l'historique, repositionner le groupe `sinistres-service.provision`.
