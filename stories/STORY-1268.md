# STORY-1268 : La passerelle de langage — compatible OpenAI, masquée, journalisée avant l'envoi, fermée en cas d'échec

Status: done (2026-12-16) — lot 9 de B, n° 3 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 3 ;
identifiant réservé par le plan).

**Épic :** EPIC-255 (passerelle de langage, modèle ouvert hébergé, `llama-server`) · FR-33, FR-34, FR-183 · spine de
l'IA commune AD-3 (différence 2), AD-10, AD-24, AD-25 (repli dit), AD-51 ; spine de l'assistant AD-21.
**Dépôts :** `prospera-plateforme` (`contrats/ia/`, étiquette `contrats-ia-v3`), `prospera-ia-service`
(`src/modules/ia/passerelle/`, adaptateur `source-modele-langage`).
**Points :** 8 · **Rempart :** R7 (confiance) · **Dépend de :** STORY-1245, 1246.
**Attendue par :** 1269 (`llama-server` sous l'agent, mêmes variables), 1270 (modèle hébergé : bascule par
configuration), 1271, 1272, 1254 (capacités de langage : gabarit et repli), 1247 (garde-fous de sortie).
**Sources :** plan du lot 9 §4.2, §4.4 ; `epics-ia-commune-2026-11-13.md` (EPIC-255, « Fini quand ») ; spine de l'IA
commune AD-24, AD-25 ; `architecture-assistant-ia-2026-07-20.md` §2 (`qwen2.5:3b` sous Ollama en développement, pour
la mécanique seulement). Code relu avant la fiche : `prospera-ia-service` `def6b1d` (`ia.module.ts`, `public.ts`,
`sante*.ts`, `capacites/`, `contrat/contrat.ts`, `propositions/port.service.ts`, `depot*.ts`, `registre/chaine.ts`,
`profil/`, `config/`, `scripts/balayage/regles.ts`, `test/ia/`, `test/contrat/`, `docker-compose.yml`, CI) ;
`prospera-plateforme` `287ff86` (`contrats/ia/`, `test/contrats-ia.test.ts` ; aucune bibliothèque de masquage :
`champs-sensibles` chiffre, ne masque pas).

---

## Pourquoi

Les capacités de langage (rédaction sourcée, bilan en clair, courriers) ne doivent parler à un modèle que par un seul
chemin, qui masque ce qui identifie une personne, écrit la trace **avant** d'envoyer, et refuse d'envoyer s'il ne peut
pas l'écrire. Sans modèle, l'écran ne bloque pas : la capacité rend son gabarit et le dit (« Rédigé sans modèle de
langage »). Changer de modèle (Ollama en développement, `llama-server` sur l'instance, modèle hébergé chez Money Vibes)
est une configuration, jamais du code.

## Ce qui existait déjà (relu avant la fiche)

- Le balayage de CI (1245) interdit déjà tout SDK, hôte ou chemin d'API d'un fournisseur hors de
  `src/modules/ia/passerelle/`, et tout SDK de fournisseur dans `package.json` (le paquet `openai` compris).
- Le registre chaîné par organisation (1246) : `ecrire` en une transaction, catégorie `INVOCATION` seulement.
- La fiche de capacité : une règle pure et synchrone ; le port rend `INDISPONIBLE` passé `IA_REPONSE_DELAI_MAX_MS`.
- La route `sante` du module `ia` : aucune ligne de moteur. `profils-ia.json` : différence 2 `source-modele-langage`
  déclarée, aucun adaptateur.
- `prospera-plateforme` n'a **aucune bibliothèque de masquage** (AD-24 la nomme ; `champs-sensibles` chiffre et indexe).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 16/12)

`prospera-plateforme/contrats/ia/` (branche `MNV-1268`, étiquette `contrats-ia-v3` après la fusion), par ajout :
- `codes-ia.json` **v3** : `FOURNISSEUR_HORS_PROFIL` (422, `REFUS`, AD-24) — le démarrage est refusé si l'adresse du
  modèle sort de ce que le profil admet. Les 28 codes v2 inchangés.
- `redaction.schema.json` `@1` (draft-07, objet fermé) : la **rédaction** qu'une capacité de langage met dans son
  `contenu` (`contenu.redaction`) : `texte`, `mode` (`LANGAGE` | `GABARIT`), `versionGabarit`, `modele` (si et
  seulement si `LANGAGE`), `mention` = « Rédigé sans modèle de langage : version simplifiée » (si et seulement si
  `GABARIT`), `motifRepli` (`PASSERELLE_INACTIVE`, `MODELE_INDISPONIBLE`, `DELAI_DEPASSE`, `REPONSE_INVALIDE`,
  `JOURNAL_INDISPONIBLE`) ; avec un exemple de chaque mode. **Pour A** : l'écran d'une capacité de langage affiche
  `mention` quand elle est là (1254, 1272).

`prospera-ia-service` (aucune route neuve, aucun fait Kafka, aucun manifeste) :
- **Configuration** (lue par la passerelle seule) : `LLM_BASE_URL` (base compatible OpenAI, ex.
  `http://ollama:11434/v1` ; **vide = passerelle inactive**, toute capacité de langage rend son gabarit), `LLM_MODEL`,
  `LLM_REGION` (pays ou région d'hébergement, requis si `LLM_BASE_URL` est posée), `LLM_API_KEY` (facultative),
  `LLM_DELAI_MS` (défaut 8 000, strictement sous `IA_REPONSE_DELAI_MAX_MS`), `LLM_HOTES_INTERNES` (liste blanche).
  **Pour 1269** (agent) et **1270** (infrastructure) : ce sont les seules variables à poser.
- **Registre** : catégorie `PASSERELLE` dans la chaîne de l'organisation : `ENVOI_PASSERELLE` (avant l'appel),
  `RESULTAT_PASSERELLE` (lié par `envoiId`), `REFUS_PASSERELLE`. Valeurs codées seulement, jamais le contenu.
- **`sante` du module `ia`** : une ligne de moteur `langage` (`OK` | `DEGRADE`) quand la passerelle est configurée.

## Ce qui doit être vrai à la fin

1. **Un seul chemin** (AD-24) : `src/modules/ia/passerelle/` est le seul code qui parle à un modèle, par l'API
   compatible OpenAI (`POST {LLM_BASE_URL}/chat/completions`, `GET {LLM_BASE_URL}/models`), en `fetch` natif ; le
   balayage le garde (et refuse `LLM_API_KEY` / `LLM_BASE_URL` nommés ailleurs). Changer de modèle = changer
   `LLM_BASE_URL` et `LLM_MODEL`, sans code ; une proposition déjà rendue garde son modèle (`versionLangage`).
2. **Différence 2 d'AD-3** : `LOCAL` n'accepte qu'un hôte interne, `EN_LIGNE` exige `https` hors hôte interne ; sinon
   le service ne démarre pas (`FOURNISSEUR_HORS_PROFIL`).
3. **Masquage** avant l'envoi, restauré sur le service, table jamais persistée ; le faux serveur ne reçoit ni nom, ni
   téléphone, ni courriel ; les montants et les dates passent.
4. **Journal avant l'envoi** : la ligne `ENVOI_PASSERELLE` est acquittée (`w: majority, j: true`) avant l'appel — le
   faux serveur la trouve au registre quand il reçoit la requête ; la ligne `RESULTAT_PASSERELLE` suit ; la chaîne
   reste intègre (`registre/verification`).
5. **Échec fermé** : journal impossible ⇒ aucun octet ne part ; modèle injoignable, en erreur, trop lent, réponse
   illisible ou jeton de masquage inconnu ⇒ réponse jetée. Dans tous ces cas, la capacité rend son **gabarit** avec la
   mention « Rédigé sans modèle de langage : version simplifiée », en `200`, jamais `INDISPONIBLE` pour une cause de
   langage.
6. **Provenance honnête** : rédigé par le modèle ⇒ `origine: LANGAGE` et `versionLangage` = le modèle ; gabarit ⇒
   `origine: REGLE`, `versionLangage: null`.
7. **Santé** : moteur `langage` `OK` si le modèle répond, `DEGRADE` sinon ; le service reste vivant.
8. Prouvé par un **faux serveur compatible OpenAI** dans les tests ; puis, si la mémoire du poste le permet (≥ 4 Go
   libres), une fois avec **`qwen2.5:3b` sous Ollama** dans la pile (mécanique seulement).
9. **Reprise Docker de 1246, en tête de la passe** : `test/mongo` (DepotMongo sur MongoDB 8.0 réel) et `test/pile`
   (décision par Kafka), et la suite de contrat de 1246 par HTTP.

## Décisions retenues par défaut (contestables)

- **D-1268-1** — **Aucun SDK** : le client compatible OpenAI est écrit en `fetch` natif (Node 24) dans la passerelle.
  AD-24 nomme le paquet `openai`, mais le balayage de 1245 interdit tout SDK de fournisseur dans `package.json` ; le
  port, les chemins et la configuration sont ceux de l'API compatible OpenAI (Ollama, `llama-server`, hébergé).
  Arbitrage du PO (17/12) : CONFIRME. Écart de spine : AD-24 devrait dire « un client compatible OpenAI » ; l'amendement revient à l'utilisateur.
- **D-1268-2** — **Un modèle par service** (`LLM_MODEL`) ; le modèle par capacité (`ia.passerelle.modele.<capacite>`)
  vient avec le registre des paramètres. `LLM_BASE_URL` vide = palier P0 : la passerelle n'envoie rien.
  Arbitrage du PO (17/12) : CONFIRME pour le lot 9 ; `ia.passerelle.modele.<capacite>` devient un AC de 1271 (modèle de vision).
- **D-1268-3** — **Hôte interne** = un nom sans point (service Compose) ou un hôte de `LLM_HOTES_INTERNES`. `LOCAL` :
  hôte interne seulement ; `EN_LIGNE` : `https`, ou hôte interne (modèle hébergé dans le même réseau).
- **D-1268-4** — **Le masquage vit dans la passerelle** (aucune bibliothèque de plateforme n'existe ; elle y passera
  avec l'assurance, lot 11). Par type de champ déclaré par le gabarit : `NOM`, `TELEPHONE`, `COURRIEL`,
  `PIECE_IDENTITE`, `ADRESSE`, `POSITION`, `IDENTIFIANT` masqués en jetons `[[TYPE_n]]` ; `MONTANT`, `DATE`, `CODE`
  gardés ; `TEXTE_LIBRE` balayé (courriels, téléphones, et toute valeur masquée qui y reparaît). Un jeton inconnu dans
  la réponse la fait jeter.
  Arbitrage du PO (17/12) : CONFIRME pour le lot 9 ; CHANGE avant toute mise en ligne : un champ TEXTE_LIBRE ne sort de l'instance que sur déclaration explicite du gabarit ou du pack, sinon repli sur le gabarit (AC bloquant de 1270 ; même règle pour les images de pièces en 1271) ; bibliothèque de plateforme au lot 11.
- **D-1268-5** — **Journal** dans le registre unique (catégorie `PASSERELLE`) : modèle, région, version du gabarit,
  taille et empreinte SHA-256 du contenu masqué, types masqués, `envoiId` (porté aussi par l'en-tête
  `X-Prospera-Envoi`). La réponse n'est utilisée qu'après l'écriture de sa ligne de résultat ; le contenu masqué n'est
  pas gardé (rétention 0).
- **D-1268-6** — **Repli** : le gabarit de la capacité, calculé sur le service avec les valeurs d'origine, et
  `motifRepli` ; le délai de la passerelle (`LLM_DELAI_MS`) est strictement sous celui du port, pour que le repli
  arrive avant `INDISPONIBLE`.
- **D-1268-7** — **Provenance** : `LANGAGE` seulement si le texte vient du modèle ; un gabarit est une règle
  (« Règle »).
  Arbitrage du PO (17/12) : CONFIRME.
- **D-1268-8** — **Santé** : `GET /models` borné à 2 s, mis en cache 30 s ; sans configuration, aucune ligne
  `langage` (la mesure du palier et « désactiver en le disant » viennent avec 1269).
- **D-1268-9** — **Capacité d'essai `essai/redaction@1`** (N0, `NON_ENGAGEANT`, servie si `IA_CAPACITE_ESSAI=ACTIVE`),
  pour prouver la passerelle par le port, de bout en bout ; aucune capacité métier ici.
- **D-1268-10** — **Ollama** : service `ollama` du `docker-compose.yml` sous le profil `langage`, jamais dans la pile
  par défaut ; `qwen2.5:3b`, sur processeur, pour la mécanique seulement.
- **D-1268-11** — **Renvoyés** : activation par organisation et accord du client pour un fournisseur externe (1248,
  état publié) ; quota (`QUOTA_INFERENCE_DEPASSE`), tableau des fournisseurs admis (rétention, entraînement),
  `TRANSFERT_NON_DECLARE` (1270) ; `SANTE_HORS_INSTANCE`, détecteur de santé implicite, contrôle des chiffres et des
  citations d'AD-26 (1247) ; `llama-server` et inspection du trafic de l'instance (1269).

## Livraison (16/12)

- **PR** : plateforme **#61** (dev `057c4b8`, étiquette annotée `contrats-ia-v3`) ; prospera-ia-service **#3**
  (dev `a7bad9f`) ; annonce et fiche : stories #1466 ; clôture : branche stories `docs-1268-fin`.
- **Preuves locales en Node 24** (sans CI GitHub) : plateforme 980/980 (dont `contrats-ia` 17/17), typecheck 0,
  mutation du schéma de rédaction 5/5 ; ia-service jest **216/216** hors Docker (51 sautés : MongoDB, pile), passerelle
  36/36 (faux serveur compatible OpenAI : masquage, journal avant l'envoi, échec fermé, cinq motifs de repli, rejeu,
  changement de modèle, santé), tsc, build et lint des fichiers touchés 0 ; **mutation 18/19** (le survivant était
  une condition redondante du repli, simplifiée en `a50e9b3`).
- **Docker** : **à rejouer à une heure creuse**. Passe sous verrou de 14:02 à 14:22 : l'image `verification` n'a pas fini en 900 s (builder saturé, 0 Go libre, comme en 1246) ; pile descendue, verrou rendu. Seconde passe non tentée (0,6 Go libre, verrou tenu par A). Restent : `test/mongo` et `test/pile` (reprise de 1246 et passerelle sur MongoDB réel), suite de contrat par HTTP, `up` des deux conteneurs. Script prêt : construire `verification`, puis jouer `test/mongo test/pile`, puis `test/contrat` avec `CIBLES_CONTRAT`.
- **Ollama (`qwen2.5:3b`)** : **à rejouer** (mémoire libre < 4 Go) : `docker compose --profile langage up ollama`, `ollama pull qwen2.5:3b`, puis `test/pile/langage.spec.ts` avec `PILE_IA` et `PILE_LLM`.

## Nommé pour plus tard

- **1269** : `llama-server` sous l'agent (mêmes variables `LLM_*`, hôte interne), mesure du palier, « désactiver en le
  disant », inspection du trafic de l'instance ; **1270** : modèle hébergé, tableau des fournisseurs admis (rétention,
  entraînement), quota `QUOTA_INFERENCE_DEPASSE`, `TRANSFERT_NON_DECLARE` ; **1247** : `SANTE_HORS_INSTANCE`,
  détecteur de santé implicite, contrôle des chiffres et des citations (AD-26) ; **1248** : activation par
  organisation (état publié) ; registre des paramètres : modèle par capacité (`ia.passerelle.modele.<capacite>`) ;
  **lot 11** : le masquage passe à `prospera-plateforme` quand l'assurance l'emploie.
- **→ A** : `contenu.redaction.mention` à afficher telle quelle sur les écrans des capacités de langage (1254, 1272).
