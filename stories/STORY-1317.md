# STORY-1317 : le modèle d'IA est prêt avant le premier appel

Status: in-progress (2026-12-23) — lot 10, groupe B. Contrat annoncé avant le code (journal de B, « ⚠ Contrats »).

**Points :** 5 · **Dépôts :** `prospera-ia-service` (branche `MNV-modele-pret`, empilée sur `MNV-ia-v18`), `prospera-plateforme` (`contrats-ia-v19`)
**Source :** demande de D du 2026-12-23, mesures de FE-191.
**Dépend de :** ia #42 et STORY-1314 (`MNV-ia-v18`), STORY-1268 (passerelle), STORY-1271 (modèle par capacité).

## Pourquoi

Au premier appel, le serveur de modèles charge plusieurs gigaoctets : 177, 325,6 et 383 s mesurés sur le poste de D, pour un
délai de 8 s. L'écran montrait une panne de l'IA alors que le modèle se chargeait.

**La cause est plus profonde que le délai.** Ollama et Docker Model Runner chargent le modèle dans le contexte de la requête
qui le demande : quand le client coupe, le chargement est **abandonné** (sources [O4] et [D3]). La passerelle coupait à 8 s, donc
chaque appel arrêtait le chargement qu'il venait de lancer. Le modèle ne pouvait **jamais** être prêt, quel que soit le nombre
d'essais. Allonger le délai de l'utilisateur ne corrige pas cela : il faut un appel qui tient jusqu'au bout, et aucun appel
d'utilisateur tant que ce n'est pas fait.

| Mesure (D, poste saturé, sans carte graphique, `ai/qwen3:4b-instruct-2507-q4_K_M`, 2,50 Go) | Durée |
| --- | --- |
| Chargement du modèle (trois relevés) | 177 s, 325,6 s, 383 s |
| Première réponse, modèle chargé | 34,0 s |
| Réponse suivante, consigne en cache | 13,7 s |
| Une demande complète de proposition | 75,4 s |

## Ce qui doit être vrai à la fin

1. **AC-1** — Au démarrage, `ia` chauffe chaque modèle configuré, sans donnée de client, sans retarder le démarrage. Si le serveur
   n'est pas là, elle recommence jusqu'à ce qu'il y soit.
2. **AC-2** — L'appel de chauffe tient jusqu'au bout du chargement, même au-delà de 300 s ; rien ne l'interrompt avant son propre délai.
3. **AC-3** — Aucun appel portant une demande ne part vers un modèle qui n'a pas prouvé qu'il répond.
4. **AC-4** — Pendant le chargement, la capacité rend tout de suite son gabarit avec `MODELE_EN_CHARGEMENT`. Une panne reste
   `MODELE_INDISPONIBLE` ; un modèle chargé mais trop lent reste `DELAI_DEPASSE`.
5. **AC-5** — La santé dit `PRET`, `EN_CHARGEMENT` ou `ABSENT`. `/health` et `/health/live` restent à 200 dans les trois cas.
6. **AC-6** — Un modèle tombé, redémarré ou déchargé après avoir été prêt est revu et rechauffé sans redémarrer `ia`.
7. **AC-7** — Le délai d'une réponse se règle selon la machine ; une valeur fausse empêche le démarrage ; le port attend le
   modèle, et le gabarit arrive toujours avant `INDISPONIBLE`.
8. **AC-8** — La pile de développement garde le modèle chargé.
9. **AC-9** (PO, point 27) — Un appelant qui coupe arrête sa demande jusqu'au serveur du modèle. Le registre dit
   `ABANDONNEE_PAR_L_APPELANT`. La même demande, refaite avec la même clé, rend le gabarit aussitôt.
10. **AC-10** — Un abandon pendant `EN_CHARGEMENT` n'annule pas le chargement : la chauffe le tient seule. Un modèle `PRET` le reste.
11. **AC-11** (PO, point 28) — Aucune vérification vers un modèle hébergé facturé à l'usage : `LLM_VERIFICATION_MS=0`.

## Contrat annoncé avant le code

### États du modèle

| État | Sens | Un appel part ? | Motif rendu |
| --- | --- | --- | --- |
| `PRET` | le modèle a répondu | oui | selon la réponse |
| `EN_CHARGEMENT` | le serveur répond, le modèle pas encore (vrai aussi au démarrage, avant la première preuve) | non | `MODELE_EN_CHARGEMENT` |
| `ABSENT` | serveur injoignable ou en erreur, modèle inconnu de lui, ou chargement plus long que le délai de chauffe | non | `MODELE_INDISPONIBLE` |

Un serveur qui refuse la forme de l'appel de chauffe (400, 422) ou limite le débit (429) ne dit rien du modèle : l'état n'est
pas affiché et les appels partent comme avant.

### Où ils se lisent

- `GET /api/v1/instance/ia/{organisationId}/sante` : `moteurs[]` et `capacites[]` gagnent **`modele`**, facultatif (`PRET`,
  `EN_CHARGEMENT`, `ABSENT`). Il est sur la ligne `langage` et sur une capacité qui a son propre modèle. `etat` vaut `DEGRADE`
  tant que `modele` n'est pas `PRET`.
- `GET /api/v1/health` : `modele-langage: { status: "up", etat }`, toujours `up`. Sans modèle configuré, la ligne n'existe pas.

### Motif `MODELE_EN_CHARGEMENT`

Ajouté à `redaction@1` (`motifRepli`) par `contrats-ia-v19`, et aux motifs de non-lecture (`lecture-piece-togo.json`) : « Le
modèle de lecture se prépare encore : la pièce reste à saisir pour l'instant. » Aucun code HTTP neuf.

**Pour redemander après le chargement.** Une rédaction rendue par gabarit est une proposition gardée sous sa clé : rejouer la
même `cleIdempotence` rend le même gabarit. L'appelant envoie une clé neuve, avec `remplace`. Une pièce non lue n'est pas
gardée : la même demande suffit.

### Abandonner une demande

L'appelant **coupe la connexion HTTP** de sa demande ; il n'y a ni route ni champ pour cela. `ia` arrête l'appel au modèle, inscrit
`ABANDONNEE_PAR_L_APPELANT` au registre (`RESULTAT_PASSERELLE`), et garde le gabarit sous la clé de la demande.

- **« Continuer sans l'assistant »** : couper, puis refaire la même demande avec la **même** `cleIdempotence`. Si l'abandon n'est
  pas encore rangé, la seconde demande l'attend ; elle n'appelle pas le modèle. Pour redemander au modèle : clé neuve et `remplace`.
- **Lecture d'une pièce** : rien n'est gardé, la même demande relit la pièce.
- **Avant tout envoi** (modèle en chargement ou absent) : rien n'est parti, il n'y a rien à arrêter.
- **Par un service métier, la coupure ne se transmet pas seule.** Lu le 23/12 : `comptabilite-service` (`port-ia.ts`) et
  `document-service` (`ia-propositions.ts`) n'arrêtent leur appel qu'à leur propre délai. Un service qui appelle `ia` pour un écran
  joint à ce délai un signal armé par le `close` de sa réponse. Un mandataire devant `ia` doit aussi transmettre la coupure
  (nginx : `proxy_ignore_client_abort off`, son défaut).

### Réglages (validés au démarrage)

| Variable | Défaut | Bornes | Pourquoi ce défaut |
| --- | --- | --- | --- |
| `LLM_DELAI_MS` | 90 000 | 100 à 280 000 | la demande complète mesurée, 75,4 s, et un cinquième de marge ; un serveur à carte graphique garde 9 000 (`ia-service.heberge.env.exemple`) |
| `LLM_CHAUFFE_DELAI_MS` | 900 000 | 10 000 à 3 600 000 | plus de deux fois le chargement le plus long, 383 s |
| `LLM_VERIFICATION_MS` | 240 000 | 0 (jamais), ou 30 000 à 3 600 000 | sous les 5 minutes sans appel après lesquelles Ollama et Docker Model Runner déchargent |

`LLM_DELAI_MS` n'est plus borné par `IA_REPONSE_DELAI_MAX_MS` : pour une capacité de langage, le port attend le délai du modèle et
2 s de marge, comme pour une lecture d'image (STORY-1314). Les autres capacités gardent le délai du port.

## Mise en service : garder le modèle chargé

Documentation lue le 2026-12-23. « Source » : lu dans le code du projet, pas dans sa documentation.

| | vLLM | `llama-server` | Ollama | Docker Model Runner |
| --- | --- | --- | --- | --- |
| Quand le modèle se charge | au démarrage, avant d'ouvrir son port [V1] | au démarrage ; à la demande en mode routeur | au premier appel | au premier appel [D1] |
| Déchargement | jamais seul ; la mise en sommeil est un geste, en mode développement [V2] | jamais par défaut (`--sleep-idle-seconds` à -1) [L1] | après 5 min sans appel [O1] | après 5 min sans appel, ou pour un autre modèle [D1] |
| Le garder chargé | rien à régler | ne pas poser `--sleep-idle-seconds` | `OLLAMA_KEEP_ALIVE=-1` [O1] | `docker model configure --keep-alive -1 <modèle>` [D2] |
| Pendant le chargement | le port ne répond pas : `ABSENT` | `/health` : 503 « Loading model » [L1] | la requête attend | la requête attend |
| Point de santé | `/health` (processus), `/health_generate` (le modèle répond) [V1] | `/health` | aucun pour le modèle ; `GET /api/ps` liste les modèles chargés [O2] | aucun documenté |
| Client qui coupe pendant le chargement | sans effet | sans effet | chargement abandonné (source [O4]) | chargement abandonné (source [D3]) |

- **Ollama** : `OLLAMA_LOAD_TIMEOUT` (5 min sans progrès par défaut, source [O3]) arrête un chargement bloqué. Sur une machine
  lente, l'aligner sur `LLM_CHAUFFE_DELAI_MS`.
- **Docker Model Runner** : le préchargement que lance `docker model configure` (et Compose) s'arrête après une minute (source
  [D3]) ; il ne suffit pas à un modèle qui met trois minutes. La chauffe d'`ia` tient plus longtemps. Le lanceur attend un modèle
  environ 5 minutes (600 essais espacés de 500 ms, source [D4]) puis rend une erreur ; `ia` recommence. Le réglage est rattaché au
  modèle : refaire `configure` sans `--keep-alive` peut l'effacer (https://github.com/docker/model-runner/issues/726) : le revérifier après chaque changement.
- **vLLM** : `EN_CHARGEMENT` ne peut pas être dit, le port est fermé jusqu'au bout ; `ia` affiche `ABSENT`, puis `PRET` au plus 30 s
  après l'ouverture. Laisser au conteneur un temps de démarrage assez long (`start_period: 30m` dans notre gabarit).
- **Plusieurs modèles** (`LLM_MODELES_CAPACITES`) : le serveur doit pouvoir les garder tous en mémoire (Ollama :
  `OLLAMA_MAX_LOADED_MODELS`). Sinon ils se chassent l'un l'autre : poser `LLM_VERIFICATION_MS=0`.
- **À vérifier à la mise en service** : `GET /api/v1/health` d'`ia` doit dire `modele-langage: PRET` avant d'ouvrir l'IA aux cabinets.

Sources :
- [V1] https://docs.vllm.ai/en/stable/deployment/k8s/ et https://docs.vllm.ai/en/stable/serving/online_serving/
- [V2] https://docs.vllm.ai/en/stable/features/sleep_mode/
- [L1] https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- [O1] https://docs.ollama.com/faq
- [O2] https://docs.ollama.com/api/ps
- [O3] https://github.com/ollama/ollama/blob/main/envconfig/config.go
- [O4] https://github.com/ollama/ollama/blob/v0.5.7/llm/server.go (la version de notre pile) ; même comportement dans
  https://github.com/ollama/ollama/blob/main/llm/llama_server.go
- [D1] https://docs.docker.com/reference/cli/docker/model/run/
- [D2] https://github.com/docker/model-runner/blob/main/cmd/cli/docs/reference/docker_model_configure.yaml et
  https://docs.docker.com/ai/docker-agent/providers/dmr/
- [D3] https://github.com/docker/model-runner/blob/main/pkg/inference/scheduling/http_handler.go et `loader.go`, même dossier
- [D4] https://github.com/docker/model-runner/blob/main/pkg/inference/scheduling/runner.go

## Décisions

- **D-1317-1 — Rien ne part vers un modèle non prouvé.** L'utilisateur a son gabarit tout de suite au lieu d'attendre le délai, et
  aucun appel court ne peut plus arrêter un chargement.
- **D-1317-2 — La chauffe n'utilise pas `fetch`.** Celui de Node coupe à 300 s sans en-têtes
  (https://undici.nodejs.org/api/Client, `headersTimeout`) ; un chargement de 325 s serait abandonné. Elle passe par `node:http`.
- **D-1317-3 — La chauffe n'est pas au registre.** Le registre est tenu par organisation et trace ce qui sort d'un client. Le texte de
  la chauffe est fixe, sans client ni organisation ; un test en garde les octets.
- **D-1317-4 — Une vérification après 4 minutes sans appel.** Le réglage du serveur reste la règle ; la vérification rend l'état vrai
  quand ce réglage manque ou a été perdu. Elle coûte un jeton.
- **D-1317-5 — Une chauffe à la fois.** Deux chargements ensemble sur la même machine se ralentissent. Le modèle principal d'abord.
- **D-1317-7 — L'abandon garde le gabarit sous la clé.** L'écran l'obtient donc tout de suite, sans champ neuf au contrat. Deux demandes
  de même clé en même temps ne font plus qu'un appel au modèle.
- **D-1317-8 — Après un abandon, le modèle est vérifié.** Si le serveur l'avait déchargé, la demande coupée avait relancé un
  chargement, abandonné avec elle ; la chauffe le reprend et le tient. Avec `LLM_VERIFICATION_MS=0`, non : la demande suivante sans
  réponse le fera voir.
- **D-1317-9 — Hébergé : `LLM_VERIFICATION_MS=0`.** Posé dans `ia-service.heberge.env.exemple` (il y manquait). Il reste un jeton au
  démarrage, et un après une demande sans réponse.
- **D-1317-6 — Aucun code dans `codes-ia.json`.** Le motif vit dans la rédaction, rendue en 200.

## À jouer pendant la passe Docker (avec ia #42 et STORY-1314)

Un vrai modèle, sur `127.0.0.1` et non `localhost` (IPv6 muet sur ce poste). Relever l'heure de chaque état dans les journaux d'`ia`
(`SuiviDuModele`).

1. **Démarrage à froid, Ollama** (`--profile langage`) : `ia` répond à `/health/live` sans attendre le modèle ; `/health` à 200 avec
   `EN_CHARGEMENT`, puis `PRET`. Une rédaction demandée entre les deux : gabarit immédiat, `MODELE_EN_CHARGEMENT`.
2. **Chargement de plus de 300 s, Docker Model Runner** (modèle de FE-191) : la chauffe tient, un seul chargement dans les
   journaux du serveur, aucune ligne « aborting load ».
3. **Après `PRET`** : une rédaction complète avec le délai par défaut ; noter sa durée et la comparer à 90 s.
4. **Serveur arrêté puis relancé** : `ABSENT`, puis `PRET` sans redémarrer `ia` ; pendant l'arrêt, `MODELE_INDISPONIBLE`.
5. **Modèle déchargé à la main** (`ollama stop`, `docker model unload`) : la vérification suivante le recharge.
6. **Garder chargé** : dix minutes sans appel avec `LLM_VERIFICATION_MS=0` ; `GET /api/ps` d'Ollama montre encore le modèle.
7. **Deux modèles** (langage et vision) : les chargements se suivent, et chaque capacité dit l'état du sien dans `sante`.
8. **Modèle inconnu du serveur** : `ABSENT`, `ia` reste en service.
9. **« Continuer sans l'assistant »** : couper une rédaction en cours ; le calcul s'arrête sur le serveur du modèle (processeur
   qui retombe, journal du serveur), la même demande rend le gabarit, le modèle reste chargé. À jouer sous Ollama et Docker Model
   Runner. Le faux serveur prouve que la connexion est coupée, pas que le vrai serveur cesse de calculer.
10. **Deux demandes simultanées sans carte graphique** (PO, point 27) : deux personnes, deux clés, au même instant. Noter la durée de
    chacune et le motif de la seconde. **Non mesuré à ce jour** : la seconde peut dépasser 90 s et recevoir `DELAI_DEPASSE`.
