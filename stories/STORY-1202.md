# STORY-1202 : L'apprentissage garde le consentement ; contributions et modèle commun (FR-28 → FR-31)

Status: done (2026-12-10) — lot 8, n° 36 et dernière de B (`coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 36 ;
identifiant réservé par le plan).

**Épic :** EPIC-158 (apprentissage : échantillons, contributions, modèle commun) · FR-28, FR-29, FR-30, FR-31 · AD-13 (la
garde du registre chez `apprentissage-service` : copie la plus récente par rang, quarantaine, 14 jours), AD-14 (niveau 2
fermé ; niveau 3 par le chemin du niveau 1, purgé à 30 jours ; modèle commun en artefact signé — amendé par AD-21 de l'IA
commune : ligne de modèles, usage `modele`), AD-39 (calibration sœur, la précédente gardée pour le retour arrière), AD-7
**Dépôts :** `prospera-plateforme` (part « moteur », étiquette neuve `contrats-agent-v1.13`, ajouts seuls),
`agent-instance` (0.15.0), `prospera-apprentissage-service` (0.2.0), `centrale-service` (copie `v1.13` seulement)
**Points :** 8 · **Dépend de :** STORY-1201 (n° 35, livrée : plateforme `9b373b3`, agent `091eb1f`, centrale `f29df3e`,
service `9cb6231`), STORY-1199 (le registre des consentements et sa copie signée, livrée)
**Sources :** plan du lot 8 §2.2 (n° 36) ; `epics-moteur-installation-2026-11-11.md` (EPIC-158 : `apprentissage-service`,
niveaux 2 et 3, modèle commun, « Fin de l'épic ») ; spine du moteur AD-13, AD-14, AD-39 ; spine de l'IA commune AD-17,
AD-21 ; PRD moteur FR-27 → FR-31. Code relu sur `origin/dev` : service `9cb6231` (`src/service.ts`, `http.ts`, `main.ts`),
agent `091eb1f` (`src/apprentissage/*`, `src/consentements/registre.ts`, `src/contact/contact.ts`, `main.ts`,
`src/executeur/cles.ts`, `versions.ts`, `src/verification.ts`), centrale `f29df3e` (`src/exports.ts`), plateforme
`9b373b3` (`scripts/contrats-agent.ts`, `scripts/generer-vecteurs.ts`, `paquets/signature/src/index.ts`).

---

## Pourquoi

La 1201 a ouvert le niveau 1 : un échantillon préparé sur l'instance, approuvé deux fois, reçu par morceaux. Il manque la
**garde du consentement chez Money Vibes** (AD-13) : le service ne lit pas le registre, donc il recevrait encore ce qu'un
retrait a interdit et garderait lisible ce qu'un retrait retire. Il manque aussi le **niveau 3** (les contributions au
modèle commun, purgées sur l'instance après 30 jours), la **descente du modèle commun** (un artefact signé, installé à
côté du précédent) et la preuve que le **niveau 2 reste fermé**.

## Ce qui existait déjà (relu avant la fiche)

- **service** (`9cb6231`) : ouverture, morceaux, état ; jeton, manifeste et approbation du DG vérifiés hors ligne. Aucune
  table de registre, aucun refus de consentement, aucun état de quarantaine ; `echantillon()` rend tout export `RECU`.
- **agent** (`091eb1f`) : la préparation ne connaît que les finalités du niveau 1 (`correction-des-erreurs`) ; un export
  non prêt à 30 jours est `EXPIRE`, mais un export `PRET` jamais envoyé reste ; la table d'un export envoyé est gardée
  (D-1201-13, « purge : 1202 »). La copie du registre est écrite par l'exécuteur (`<echange>/registre/copie.json`) et
  signée par le contact pour la centrale seulement. Les certificats de clé de tout usage s'apprennent par le dépôt (1134) ;
  aucun artefact de la ligne de modèles.
- **plateforme** : `modele` est un usage de clé (`USAGES`) mais aucun `typ` ne lui est signé, aucune clé de test ; le
  manifeste d'export n'admet que `niveau: 1`.
- **centrale** : juge les manifestes d'export par le schéma copié (aucune finalité en dur) ; rien d'autre à changer.

## Contrat annoncé avant le code (2026-12-10, « ⚠ Contrats » du journal de B)

- **prospera-plateforme**, étiquette **`contrats-agent-v1.13`**, ajouts seuls :
  - `contrats/agent/apprentissage.json` : `niveaux` (1 : `correction-des-erreurs` ; **2 : `FERME`**, motif
    `POSTE_D_ACCES_ABSENT` ; 3 : `apprentissage-commun`), `contributions` (niveau 3, purge à 30 jours), `tables` (purge à
    30 jours), `registre` (la garde du service : 14 jours, rafraîchi toutes les 24 h par le contact), `modeleCommun` (le
    `typ`, l'usage, le dépôt, les refus, le journal) ; refus et événements neufs (agent et service) ; les clés de 1201
    restent à l'identique.
  - `lot-export@1`, `manifeste-export@1` : la finalité `apprentissage-commun` et `niveau` ∈ {1, 3} (1 ⇔
    `correction-des-erreurs`, 3 ⇔ `apprentissage-commun`).
  - `contrats/agent/modele-commun.schema.json` (neuf, `modele-commun@1`) : l'artefact du modèle commun, **diffusé**,
    signé EdDSA par une clé d'usage **`modele`** (`prospera-modele-commun+jws`) : capacité, version, fichiers (taille,
    sha256), fenêtre d'installation.
  - `paquets/signature` : `prospera-modele-commun+jws` → `modele`, dans `TYPES_DIFFUSES`.
  - `vecteurs/` : clé et certificat de test `modele-test-2026-2036` (usage `modele`), vecteurs `modele-commun-valide` et
    `modele-commun-par-ci` (refusé : `USAGE_NON_COUVERT`) ; les autres vecteurs inchangés à l'octet.
  - `apprentissage.openapi.json` **1.1.0** : `PUT /api/apprentissage/v1/registre` (la copie signée du registre) ; l'état
    `QUARANTAINE` ; les refus neufs.
  - `agent-executeur.openapi.json` **1.11.0** : `GET /exports` gagne `modeles` (facultatif : les modèles communs
    installés, la version courante et la précédente par capacité).
- **agent-instance 0.15.0** : copie `v1.13` ; niveau 3 ; purge à 30 jours ; le contact pousse la copie du registre au
  service ; `src/modeles/` (le modèle commun).
- **prospera-apprentissage-service 0.2.0** : la garde du registre, la quarantaine, la lecture gardée.
- **centrale-service** : copie `v1.13` (les manifestes de niveau 3 passent).
- **⚠ Communs** : aucun (aucun fait Kafka, aucun manifeste de module, aucun droit neuf). **A** : `GET /exports` (champ
  `modeles`), nommé pour la coque. **C**, **D** : rien.

## Ce qui doit être vrai à la fin

1. ⛔ **Le service refuse toute donnée dont la finalité n'est pas couverte par la copie la plus récente du registre** :
   l'ouverture et chaque morceau exigent une copie reçue de l'instance (`403 REGISTRE_ABSENT`) qui porte, pour
   l'organisation et la finalité du manifeste, une ligne au niveau du manifeste au moins (`403 CONSENTEMENT_ABSENT`).
2. **La copie la plus récente** est celle du plus haut `rang` reçu de l'instance, en mTLS, signée par la clé de son
   certificat, au schéma `registre-consentements@1`, à l'empreinte chaînée juste ; une copie de rang inférieur est
   refusée (`409 REGISTRE_RECULE`, la plus récente reste), une autre copie au même rang aussi (`409 REGISTRE_DIVERGENT`).
3. ⛔ **Une copie de plus de 14 jours n'autorise rien** : ouverture, morceau et lecture refusés `403 REGISTRE_PERIME`.
4. **Quarantaine** : à l'arrivée d'une copie plus récente, tout export de l'instance qu'elle ne couvre plus passe
   `QUARANTAINE` (journalisé, sans contenu) ; il ne se lit plus jamais et n'accepte plus de morceau.
5. **La lecture est gardée** : l'échantillon d'un export ne se lit qu'à travers la garde (reçu, pas en quarantaine, copie
   pas périmée, finalité couverte), sinon le refus nommé.
6. **Niveau 3** : une contribution (`apprentissage-commun`, consentie au niveau 3) suit le chemin du niveau 1 (lot,
   préparation, deux approbations, jeton, morceaux) avec `niveau: 3`.
7. **Purge à 30 jours sur l'instance** : un export (niveau 1 ou 3) pas `ENVOYE` 30 jours après sa préparation est abandonné
   (`EXPIRE`, échantillon et table supprimés), même `PRET` ; la table de correspondance d'un export envoyé est supprimée
   30 jours après sa préparation (`TABLE_PURGEE`).
8. **Niveau 2 fermé** : le contrat le dit, aucun chemin ne l'ouvre, un manifeste de niveau 2 est refusé (test).
9. **Le modèle commun redescend en artefact signé** (`modele-commun@1`, clé d'usage `modele`, diffusé) : vérifié une fois,
   hors ligne, à l'heure scellée (chaîne, usage, contrat, fenêtre, chaque fichier) ; invalide, il est refusé entier.
10. **En calibration sœur** : il s'installe dans un dossier neuf à côté du précédent, qui reste intact (empreinte identique
    avant et après) et désigné pour le retour arrière ; jamais par-dessus une version installée.

## Décisions retenues par défaut (contestables)

- **D-1202-1 — La copie arrive au service par une route neuve** `PUT /api/apprentissage/v1/registre` (`{ registre: JWS }`,
  la copie `registre-consentements@1` signée ES256 par l'identité de l'instance, la même que celle de la centrale). Le
  contact la pousse à chaque copie neuve et au moins toutes les 24 h, avant ses envois ; **aucun jeton** n'est exigé :
  un retrait doit atteindre le service même après un recul ou une bifurcation (le jeton reste exigé pour les données).
- **D-1202-2 — L'âge d'une copie** est le temps écoulé depuis la dernière fois que le service l'a reçue de l'instance
  (`vueLe`, horloge du service), pas son `etabliLe` : un registre stable reste vrai, et c'est l'instance qui le
  réaffirme. Plus de 14 jours sans la revoir : `REGISTRE_PERIME`.
- **D-1202-3 — Couvert** : une ligne de la copie pour l'organisation et la finalité du manifeste, de niveau ≥ celui du
  manifeste. Le rang de la tête portée par le manifeste n'est pas comparé : la règle est « la plus récente ».
- **D-1202-4 — La quarantaine garde les morceaux mais ne les rend jamais** : un consentement redonné couvre les envois
  suivants, pas ceux d'avant le retrait. La suppression des morceaux en quarantaine est nommée pour plus tard (avec le
  compte de service de l'IA, C11).
- **D-1202-5 — Niveau 3 = `apprentissage-commun`** (le vocabulaire lui donne le niveau 3). `agregats-de-mesure`, aussi
  de niveau 3, reste sur l'instance (AD-48 de l'IA) : aucun lot de cette finalité n'est préparé ; comme en 1201, ses lots
  sont supprimés et journalisés (`LOT_SANS_CONSENTEMENT`).
- **D-1202-6 — La purge des 30 jours** vaut pour les deux niveaux (FR-30 la dit pour les contributions ; une table gardée
  plus longtemps n'a pas d'usage). Chez Money Vibes, « gardée jusqu'au tour qui l'emploie » est nommé
  (`prospera-ia-centrale`, C11).
- **D-1202-7 — Niveau 2 fermé** : ni route ni dépôt ; `niveaux["2"]` = `FERME` au contrat ; le manifeste n'admet que 1 et
  3 (`MANIFESTE_INVALIDE`). Le registre garde le droit de consentir au niveau 2 (1199, inchangé) : c'est une décision du
  client, sans effet tant que le poste d'accès enregistré n'existe pas.
- **D-1202-8 — Le modèle commun arrive par un fichier** : un dossier `<echange>/modeles/<paquet>/` (`modele.jws` et les
  fichiers qu'il nomme), déposé par le DSI ou un outil (FR-22). Le chemin réseau (la réponse de la centrale, le tunnel
  déclaré) est nommé. Le certificat de la clé `modele` s'apprend par le dépôt (1134) ou vient de l'étiquette.
- **D-1202-9 — Calibration sœur** : `<AGENT_MODELES>/<capacite>/<version>/` (dossier neuf), `courant.json` repointe et
  garde `precedente` ; même version aux mêmes octets : déjà installée ; à d'autres octets : `MODELE_EN_CONFLIT` ; version
  antérieure à la courante : `VERSION_ANTERIEURE` (jamais appliquée seule ; la commande `modele.revenir` d'AD-37 est
  nommée). La recalibration de l'organisation sur le nouveau modèle (AD-17 de l'IA) est le travail du service de l'IA
  (C11) : nommée.
- **D-1202-10 — Le service sans migration lourde** : SQLite, `CREATE TABLE IF NOT EXISTS registres`, colonne
  `quarantaine_le` ajoutée si absente (une base de 0.1.0 se relit).

## Nommé pour plus tard

- La suppression des morceaux en quarantaine et « gardée jusqu'au tour d'entraînement » (C11, `prospera-ia-centrale`) ;
  le compte de service de l'IA qui lira par la garde.
- Le chemin réseau du modèle commun, la commande de retour arrière `modele.revenir`, la recalibration de l'organisation.
- `agregats-de-mesure` (AD-48 de l'IA) ; le poste d'accès enregistré (niveau 2) ; les écrans (console `AP-`, coque).

## Livraison (2026-12-10)

- **prospera-plateforme #58** (`dev` **`42bc813`**, `headRefOid` `4910db4`) : étiquette **`contrats-agent-v1.13`** posée
  sur le SHA fusionné.
- **prospera-apprentissage-service #2** (`dev` **`56ac5d8`**, `headRefOid` `4d89d7a`) : **0.2.0**, la garde du registre,
  la quarantaine, la lecture gardée.
- **centrale-service #18** (`dev` **`3e1c7fb`**, `headRefOid` `93befa4`) : copie `v1.13`, un test de niveau 3.
- **agent-instance #17** (`dev` **`ef6c09d`**, `headRefOid` `08b3cda`) : **agent-0.15.0**.
- **Preuves locales** (sans CI GitHub, Node 25.2.1, sans Docker ; commentaire « Preuves locales » sur chaque PR) :
  - `tsc` vert ;
  - tests : plateforme 963/963, service 16/16 (serveur HTTPS réel), centrale 219/219, agent 346/346 ;
  - mutations : service 12/12 ; agent 18/22, les 4 survivants équivalents (contrôle du `typ` après `verifierArtefact`,
    saut de `refuses/`, saut d'un export en cours dans la purge, `niveau >=` alors que `apprentissage-commun` ne s'ouvre
    qu'au niveau 3).
- **Verrou Docker** : jamais pris.
- **Écarts à la fiche** :
  - `contact.openapi.json` passe aussi en **1.11.0** : l'élargissement de la finalité des manifestes portés change son
    corps.
  - Les vecteurs du modèle sont rangés dans `vecteurs/modeles/` (leur propre `index.json`) : l'index principal et les
    16 vecteurs existants restent identiques à l'octet.
  - Le dossier des modèles de l'exécuteur se règle par `AGENT_MODELES` (défaut : `<dossier du magasin>/modeles`).
  - La purge des 30 jours remplace l'ancienne attente de 30 jours sans approbation (`attenteMaxJours`) : elle s'applique
    aussi à un export `PRET` jamais envoyé.
- **Demandes** : aucune neuve. Hors de la story, toujours ouvertes : « a » de C (plan SYCEBNL, 1230) et les deux demandes
  PRA-09.
