# STORY-1270 : le modèle ouvert hébergé chez Money Vibes — déploiement, fiche de licence, bascule par configuration

Status: in-progress (2026-12-22, prête pour la passe Docker : contrats fusionnés, PR de code en brouillon) — lot 10 de B, n° 14 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 14 ;
identifiant réservé par le plan). Story neuve : rien au tracker, dans `stories/` ni dans
`coordination/journal-poste-2.md` le 22/12.

**Épic :** EPIC-255 · FR-33, FR-34, FR-183 · spine de l'IA commune AD-24 (en ligne, le modèle par défaut est un modèle
ouvert hébergé chez Money Vibes ; changer de modèle = configuration), AD-25 (licence vérifiée modèle par modèle), AD-27
(texte libre sensible par défaut) ; `architecture-assistant-ia-2026-07-20.md` §2 et §11 point 1 (GLM-5, Qwen2.5-72B ou
Mistral Large, à comparer ; serveur à processeur graphique).
**Dépôts :** `prospera-plateforme` (`contrats/ia/` → `contrats-ia-v16`), `prospera-ia-service` (garde au démarrage,
texte libre hors de l'instance, gabarit de déploiement `deploiement/modele-heberge/`). « infra » : `prospera-infra`
existe mais ne porte qu'un README et le compte du poste n'y a qu'une lecture (journal de A, 18/11) : voir D-1270-7.
**Points :** 5 · **Dépend de :** 1268 (passerelle : `LLM_BASE_URL`, `LLM_MODEL`, `LLM_REGION`, `LLM_API_KEY`,
`LLM_DELAI_MS`), 1269 (fiche de licence de l'instance, `IA_ENVIRONNEMENT`), 1271 (`LLM_MODELES_CAPACITES`,
`horsInstanceDeclare`, délai du port D-1271-15).
**Sources :** plan §4.2, §4.4, §8 (le serveur à fournir avant le 04/01) ; arbitrages du PO du 17/12, point 7 (**AC
bloquant de 1270**) ; STORY-1268 « Nommé pour plus tard » (tableau des fournisseurs admis, `TRANSFERT_NON_DECLARE`).
**Code relu avant la fiche :** `prospera-ia-service` `5b0de8e` (`MNV-1269`, empilée sur #37 → 1272 → #38) :
`passerelle/configuration.ts`, `passerelle.service.ts`, `gabarit.ts`, `masquage.ts`, `config/env.validation.ts`,
`profil/adaptateurs/source-modele-langage.ts`, `capacites/essai-redaction.ts`, `redaction/redaction.service.ts`,
`docker-compose.yml`, `test/ia/faux-modele.ts`, `test/ia/passerelle-comportement.ts`, `test/pile/redaction-langage.spec.ts` ;
`prospera-plateforme` `68ff7fd` (`contrats/ia/modeles-langage*.json`, `redaction.schema.json`).

---

## Pourquoi

En ligne, l'IA du cabinet doit pouvoir passer du repli « sans modèle de langage » à un grand modèle ouvert hébergé chez
Money Vibes **sans une ligne de code** : poser l'adresse, le nom du modèle, le jeton et le délai. Avant qu'un octet
parte, deux choses doivent être vraies : le modèle a une licence vérifiée qui admet l'usage commercial, et un texte libre
ne sort de l'instance que si on l'a déclaré (arbitrage du PO). Le poste n'a ni carte graphique ni serveur hébergé :
la story livre tout ce qui se prouve sans eux, et écrit le geste réservé à l'utilisateur.

## Ce qui existait déjà

- La passerelle (1268) lit `LLM_*`, refuse en ligne une adresse ni `https` ni interne (`FOURNISSEUR_HORS_PROFIL`),
  masque, journalise avant l'envoi, échoue fermée ; `LLM_API_KEY` est facultative ; délai 8 s sous le port 10 s.
- La fiche de licence (1269, `contrats-ia-v15`) ne couvre que les GGUF de l'instance (palier P1/P2).
- `rediger` envoie un champ `TEXTE_LIBRE` masqué vers tout modèle, hors de l'instance compris ; seule la lecture d'une
  pièce (1271) exige `horsInstanceDeclare`.
- Aucun gabarit de déploiement d'un modèle hébergé ; aucune garde sur le modèle posé en production.

## Contrats annoncés avant le code (« ⚠ Contrats » du journal de B, 22/12)

**`contrats-ia-v16`** (`prospera-plateforme/contrats/ia/`, étiquette vérifiée libre juste avant la pose) :
1. `modeles-heberges.json` + schéma (`ia.modele.licence_verifiee`, part « hébergé », version 1) : un modèle par
   entrée (`code` = nom servi = `LLM_MODEL`, dépôt d'origine, famille, paramètres totaux et actifs, précision,
   `vision`, licence, `licenceVerifiee`, `verifieeLe`, `sourceLicence`, `usageCommercial`, `conditions`, `statut`
   `PAR_DEFAUT` | `CANDIDAT` | `ECARTE`, serveur : moteur, version minimale, cartes et mémoire par carte) ;
   `hebergeur: MONEY_VIBES`, rétention 0, aucun entraînement. Un statut autre qu'`ECARTE` exige licence vérifiée et
   usage commercial ; un seul `PAR_DEFAUT` pour le texte.
2. `redaction.schema.json` (`redaction@1`) : `motifRepli` admet **`TRANSFERT_NON_DECLARE`** (ajout à une liste
   fermée, en `GABARIT` seulement).
Aucune route, aucun fait Kafka, aucun code d'erreur neuf. Variable neuve d'`ia` : `LLM_TEXTE_LIBRE_HORS_INSTANCE`.

## Ce qui doit être vrai à la fin (critères d'acceptation)

1. **Fiche de licence par modèle candidat**, sources officielles (fiche Hugging Face du dépôt d'origine : métadonnée
   `license` et fichier de licence), datée du 22/12 : `glm-5`, `qwen2.5-72b-instruct`, `mistral-large-3`,
   `qwen2.5-vl-32b-instruct` (vision) ; `mistral-large-instruct-2411` inscrit `ECARTE` (licence de recherche).
2. **Bascule par configuration, sans code** : le profil « hébergé » (`IA_PROFIL=EN_LIGNE`, `IA_ENVIRONNEMENT=PRODUCTION`,
   `LLM_BASE_URL=https://…/v1`, `LLM_MODEL`, `LLM_REGION`, `LLM_API_KEY`, `LLM_DELAI_MS`) est un fichier d'exemple du
   dépôt ; le même service, rejoué contre un faux serveur compatible OpenAI, envoie le nom du modèle et le jeton
   `Bearer` ; changer `LLM_MODEL` d'un candidat à l'autre change le modèle figé des nouvelles propositions, pas des
   anciennes.
3. **Garde au démarrage** (en ligne, `IA_ENVIRONNEMENT=PRODUCTION`, passerelle active) : `LLM_MODEL` et chaque modèle
   de `LLM_MODELES_CAPACITES` sont à la fiche des modèles hébergés, statut autre qu'`ECARTE` (un modèle de vision y est
   `vision: true`) ; un hôte qui n'est pas interne exige `LLM_API_KEY`. Sinon le service ne démarre pas, la liste des
   manques le dit. Développement et recette (Ollama `qwen2.5:3b`) et profil local (licence vérifiée par l'agent,
   1269) : inchangés.
4. **AC bloquant (arbitrage du PO du 17/12, point 7)** : vers un modèle hors de l'instance, une demande dont un champ
   `TEXTE_LIBRE` porte une valeur ne part que si le gabarit le déclare (`texteLibreHorsInstance: true`) ou si
   l'exploitant le déclare pour la capacité (`LLM_TEXTE_LIBRE_HORS_INSTANCE`) ; sinon : le gabarit, mention « Rédigé
   sans modèle de langage : version simplifiée », motif `TRANSFERT_NON_DECLARE`, une ligne `REFUS_PASSERELLE` (noms des
   champs seulement), **aucun octet envoyé**. En local (modèle de l'instance) : rien ne change.
5. **Gabarit de déploiement** (`deploiement/modele-heberge/`) : un `docker-compose.yml` vLLM sur cartes NVIDIA (nom
   servi = `code` de la fiche, jeton exigé, journal des requêtes coupé, écoute sur la boucle locale derrière le
   mandataire TLS de Money Vibes) et le fichier d'exemple du profil « hébergé » d'`ia` ; un README qui dit le geste de
   l'utilisateur.

## Décisions retenues par défaut (contestables)

- **D-1270-1** — **Modèle hébergé par défaut : `glm-5`** (`zai-org/GLM-5`, licence MIT lue le 22/12, 744 Md de
  paramètres dont 40 Md actifs, poids FP8 `zai-org/GLM-5-FP8` ≈ 750 Go ; vLLM ≥ 0.19, 8 cartes de 141 Go en parallèle
  de tenseurs, classe H200), le candidat de
  l'architecture et du plan ; **comparé à `qwen2.5-72b-instruct`** (français, raisonnement fiscal, citation) sur le
  serveur fourni avant la mise en service. Si le serveur fourni ne tient pas GLM-5 (moins de huit cartes de 141 Go),
  `qwen2.5-72b-instruct` (`Qwen/Qwen2.5-72B-Instruct-AWQ`, deux cartes de 80 Go) devient le défaut, par configuration
  seulement (`LLM_MODEL`, et `MODELE_DEPOT`, `CARTES` du gabarit). **Au PO.**
- **D-1270-2** — **Qwen2.5-72B** : licence « Qwen License Agreement » (pas Apache) : usage commercial admis sous
  100 millions d'utilisateurs actifs par mois, avis d'attribution à garder dans une copie distribuée, « Built with
  Qwen » si un modèle dérivé est distribué ; inscrite `licenceVerifiee: true` avec ces conditions. Mistral Large 3
  (`mistralai/Mistral-Large-3-675B-Instruct-2512`) : Apache-2.0, FP8 sur un nœud de 8 × H200/B200. Mistral Large 2411 :
  licence de recherche (MRL), `ECARTE`. Vision : `qwen2.5-vl-32b-instruct` (Apache-2.0) pour `piece/lecture@1`.
- **D-1270-3** — **Fiche à part** (`modeles-heberges.json`), pas dans `modeles-langage.json` : la fiche de l'instance
  reste celle de l'agent (GGUF, palier), aucun consommateur ne change.
- **D-1270-4** — **Fournisseurs admis** : en 1.0, **aucun fournisseur externe** ; la fiche ne porte que des modèles
  ouverts hébergés par Money Vibes (rétention 0, aucun entraînement). Un fournisseur externe (accord du client, accord
  de traitement, rétention bornée, AD-24) est nommé pour plus tard.
- **D-1270-5** — **Déclaration du texte libre** : celle du gabarit (code versionné, revu) ou celle de l'exploitant par
  capacité (`LLM_TEXTE_LIBRE_HORS_INSTANCE`, liste fermée de `secteur/code@majeure`), qui tient lieu de déclaration du
  pack tant que le schéma du pack n'a pas ce champ (lot 11, avec la bibliothèque de masquage). Seule l'essai
  (`essai/redaction@1`, développement et recette, données fictives) se déclare ; **`cabinet/redaction-sourcee@1`
  n'est pas déclarée** : hébergée, elle rend son gabarit tant que l'exploitant ne la déclare pas. **Au PO.**
- **D-1270-6** — **Délai du profil hébergé** : `LLM_DELAI_MS=9000` sous le délai du port par défaut (10 s, D-1271-15) ;
  si la latence mesurée sur le serveur l'exige, relever `IA_REPONSE_DELAI_MAX_MS` avec lui (configuration).
- **D-1270-7** — **Où vit le gabarit de déploiement** : `prospera-ia-service/deploiement/modele-heberge/` (dépôt de B),
  faute d'accès en écriture à `prospera-infra` ; l'utilisateur le déplace s'il le veut.
- **D-1270-8** — **Garde seulement en production** : la garde de la fiche ne vaut qu'en `IA_ENVIRONNEMENT=PRODUCTION`
  (le défaut, fermé) ; développement et recette gardent Ollama `qwen2.5:3b` (licence de recherche).

## État au 22/12 (tout ce qui se fait sans Docker)

- **Annonce** : prospera-stories #1712 (fiche, tracker, « ⚠ Contrats », main `c4c04d8`).
- **Plateforme #74** fusionnée (dev `94aa362`), étiquette annotée **`contrats-ia-v16`** (vérifiée libre juste avant) :
  `modeles-heberges.json` + schéma, `redaction@1` admet `TRANSFERT_NON_DECLARE`. Preuves (Node 24) : typecheck 0,
  `npm test` 1000/1000, `contrats-ia` 36/36, mutations du schéma et de la fiche 7/7 tuées.
- **ia-service #40 (brouillon, empilée sur #39)**, branche `MNV-1270` : `passerelle/heberge.ts` (garde),
  `configuration.ts` (`LLM_TEXTE_LIBRE_HORS_INSTANCE`), `passerelle.service.ts` (`texteLibreNonDeclare`, repli
  `TRANSFERT_NON_DECLARE`), `gabarit.ts`, `essai-redaction.ts` (déclarée), copies `contrats-ia-v16`,
  `deploiement/modele-heberge/` (gabarit vLLM, profil « hébergé »), README et `.env.example`. La garde suit
  l'adaptateur du profil (`modeleSurLInstance`), pas le nom du profil (balayage `branche-de-profil`).
  Tests ajustés : `configuration.spec.ts` (Ollama = `DEVELOPPEMENT`), `redaction.spec.ts` et
  `test/pile/redaction-langage.spec.ts` (la rédaction sourcée déclarée par l'exploitant ; un test de son repli sans
  déclaration).
- Preuves sans Docker (Node 24) : tsc 0, lint 0, build 0 ; `passerelle` + `redaction` + balayage 183/183 ;
  `heberge.spec.ts` (garde, profil livré rejoué contre le faux serveur, bascule glm-5 → qwen2.5-72b-instruct, texte
  libre déclaré ou non, local) ; suite complète 1024 réussis / 84 sautés (MongoDB, pile, Kafka : Docker) / 0 échec ;
  mutations 16/16 tuées (un survivant, « écarté mais licence vérifiée », tué par un test ajouté). Dernier SHA poussé :
  `b95a8ac`.
- **Reste à la passe Docker de B** : rebase de #40 sur `dev` après #37 → 1272 → #38 → #39 ; étage `verification`
  (= la CI : suites Kafka) ; `test/mongo` (passerelle sur MongoDB) ; `test/pile/redaction-langage.spec.ts` sur Ollama
  (avec la déclaration) ; `up` des deux profils ; puis fusion et clôture des docs.

## Preuves prévues

- Sans Docker : plateforme (`contrats-ia` : schéma, fiche, motif, mutations) ; ia-service : jest par chemin (garde,
  profil hébergé contre un faux serveur, texte libre déclaré ou non), lint, tsc, build, balayage, mutation sur la
  logique neuve.
- **Passe Docker (file de B)** : étage `verification` de l'image ia (= la CI), `test/mongo` (la passerelle sur
  MongoDB), `test/pile` (rédaction sourcée sur Ollama avec la déclaration de l'exploitant), `up` des deux profils.
- **Hors du poste (geste de l'utilisateur)** : le serveur à cartes graphiques ou l'hébergeur compatible OpenAI, puis
  `docker compose up` du gabarit, la comparaison GLM-5 / Qwen2.5-72B et la bascule réelle.

## Nommé pour plus tard

- Quota d'inférence (`QUOTA_INFERENCE_DEPASSE`) ; fournisseur externe admis (accord, rétention) ; champ du pack pour
  la déclaration du texte libre (lot 11) ; index d'embeddings de l'ancrage légal (1249) quand un modèle est servi ;
  banc de comparaison des candidats (jeu de questions fiscales sourcées) sur le serveur fourni.
