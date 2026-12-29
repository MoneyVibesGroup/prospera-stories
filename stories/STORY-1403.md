# STORY-1403 : la centrale reconnaît les personnes de Money Vibes

Status: ready-for-dev. Fiche écrite le 2026-12-26 par A en relais, approuvée par B le même jour ; ses quatre décisions et ses ajouts sont ci-dessous. Le code attend STORY-1399 et STORY-1402.

**Complexité :** forte (huit dépôts, voir « Les PR »)

**Épic :** EPIC-148. **Dépôts :** `centrale-service`, `prospera-auth-service` (les droits, et leurs trois autres copies), `prospera-plateforme` (contrats), `agent-instance`.
**Dépend de :** 1379. **Avant :** la première installation chez un client. **Après elle :** AP-64, les écrans de la console.

---

## Pourquoi

Lu dans `centrale-service` (`src/http.ts`, `src/operateur.ts`, `src/support.ts`) :

- hors simulation, **toutes** les routes d'opérateur répondent `503 OPERATEUR_NON_LIVRE` : ni jeton d'enrôlement, ni version cible, ni ordre de naissance, ni accès au tunnel. Aucune installation chez un vrai client ne peut commencer ;
- en simulation, l'auteur d'un geste vient du **corps** de la demande. « Deux personnes » (STORY-1379) est donc déclaré, pas prouvé ;
- le journal du client montre un identifiant d'opérateur que personne n'a vérifié.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | La centrale vérifie le jeton de la console : RS256 seulement, signé par une clé de l'auth **de Money Vibes**, émetteur, audience et `exp`. Un jeton de client, d'une instance ou d'une autre audience, **même en plus de `centrale`**, est refusé (401). Auth ne délivre ce jeton qu'à une session dont le **second facteur est passé** ; elle le vérifie elle-même, sans compter sur STORY-1359 | un essai par refus, mutations ; chez auth, une session sans second facteur n'obtient rien |
| AC-2 | Les clés de l'auth sont illisibles, ou l'identifiant de clé est inconnu : **refus**, jamais un passage. Une clé neuve est relue une fois, avec une borne : un flot de jetons à clé inconnue ne ferme pas la porte aux bons (paquet `cles-idp`, MNV-1341) | essais |
| AC-3 | Un droit par geste (tableau plus bas), lu dans le jeton. Absent : 403, et rien n'est fait | un essai par route, tenu par une liste fermée : une route neuve sans droit fait échouer l'essai |
| AC-4 | **Préparer et approuver sont deux droits.** Qui porte les deux n'approuve jamais ce qu'il a préparé : la comparaison porte sur l'identifiant du compte, pas sur un nom ni une adresse | essai et mutation |
| AC-5 | L'auteur vient **toujours** du jeton. Un auteur écrit dans le corps est refusé (400 `AUTEUR_DANS_LE_CORPS`) hors simulation, pas ignoré | essai par geste ; l'essai de 1379 « un seul endroit dit qui agit » tient toujours |
| AC-6 | Un geste **qui signe ou qui ouvre** relit, auprès de l'auth, que le compte est actif et porte encore ce droit, par la route interne (décision 2) : un jeton vit après une suspension. Auth ne répond pas : refus | essai : suspendu il y a une minute, jeton encore bon ; session fermée ; droit retiré ; auth muette |
| AC-7 | La simulation est refusée hors de l'environnement `test` : la centrale ne démarre pas. **D'abord**, lister qui lance la centrale en simulation (recette, compose racine, essais des autres dépôts) et les passer dans l'environnement `test`, dans la même livraison | essai de démarrage, pour chaque réglage de simulation ; la liste dans la PR |
| AC-8 | Chaque geste, accepté ou refusé, est au journal de la centrale : qui (identifiant), quoi, quelle instance, quand. Ni jeton, ni adresse, ni nom du client. Les refus **sans jeton valable** se comptent, ils ne s'écrivent pas un par un : un inconnu ne remplit pas le journal | essai à valeur témoin ; cent demandes sans jeton, une seule ligne de décompte |
| AC-9 | Le tunnel transmet l'identifiant **et le nom** de la personne à l'installation. Le nom va dans un champ **à part**, facultatif : un agent plus ancien l'ignore et montre l'identifiant seul. `operateurMotif` (`support.json`) accepte déjà un identifiant de compte : il ne s'élargit pas au nom | cas de contrat dans les deux sens |
| AC-10 | Chez le client, le journal dit « avec le nom de la personne, l'heure et la durée », le nom suivi de l'identifiant (textes : `arbitrage-1403.md`, voir D-1403-g). Sans nom reçu, le texte d'avant reste | essai des deux cas |
| AC-11 | **Couper et refuser** une instance : le tunnel et ses accès tombent, et toute nouvelle liaison est refusée jusqu'à ce qu'une personne lève le refus. Gardé en base : il tient après un redémarrage | essai, redémarrage compris |
| AC-12 | Couper est un droit large ; lever le refus est réservé à un administrateur | essai |
| AC-13 | Un accès au tunnel tombe avec la suspension du compte ou à la fin de la session, pas seulement à l'échéance de l'ouverture. La question est reposée à auth toutes les 30 secondes : « non » coupe tout de suite, auth muette coupe après deux minutes | essai, chaque délai compris |
| AC-14 | Les routes d'opérateur ont **leur propre écoute**, distincte de celle des agents, qui est ouverte sur Internet. Seul le BFF de la console la joint | essai : une route d'opérateur demandée sur l'écoute des agents rend 404 |
| AC-15 | Le secret d'accès au tunnel ne sert qu'une fois, pendant 60 secondes, pour le compte, la session et l'instance qui l'ont demandé. Seule son empreinte est en base | essais : rejoué, expiré, autre instance, session fermée ; mutations |

## Un droit par geste

Lus dans le jeton de la centrale (décision 3), jamais dans le jeton ordinaire.

| Droit | Gestes | Signe ou ouvre ? |
|---|---|---|
| `centrale:parc:consulter` | parc, alertes, correctifs, maintenance, montage, mise à jour, modules, support, consentements, indicateurs, repères | non |
| `centrale:instance:enroler` | donner un jeton d'enrôlement | **oui** |
| `centrale:contrat:tenir` | contrat du client, modules et avenant d'une licence | **oui** |
| `centrale:version:publier` | publier une version | **oui** |
| `centrale:version:viser` | version cible et fenêtre d'une instance, report d'un correctif | **oui** |
| `centrale:naissance:preparer` | préparer un ordre de naissance, l'effacer | non |
| `centrale:naissance:approuver` | approuver, donc faire signer | **oui** |
| `centrale:export:approuver` | approuver un manifeste d'export (responsable des données) | **oui** |
| `centrale:support:acceder` | ouvrir un accès par le tunnel | **oui** |
| `centrale:support:couper` | couper et refuser | non, il ferme |
| `centrale:support:retablir` | lever le refus | **oui** |

Les « tours » (supervision, correctifs, maintenance) prennent un instant dans le corps : ils servent aux essais et **restent fermés hors `test`**, sans droit.

## Points d'attention, lus dans le code

- **Le catalogue des droits existe en quatre copies**, à l'octet près : auth, kyc, catalogue, admin-panel. En oublier une fait refuser en 400 un rôle qu'auth accepte.
- **La taille du jeton est bornée**, et auth refuse de démarrer si le membre le plus chargé dépasse la limite : d'où le jeton à part (décision 3).
- **L'accès au tunnel est un port sur la boucle locale de la centrale.** Le jeton prouve qui l'a fait ouvrir, pas qui s'y connecte : toute personne ayant un accès à cette machine passerait sous le nom d'une autre. Chaque connexion doit donc être rattachée à la personne (décision 1).
- **Qui lance la centrale en simulation, déjà trouvé** (à compléter avant AC-7) : les `docker-compose.yml` de `centrale-service` et d'`agent-instance`, tous deux déjà en `CENTRALE_ENVIRONNEMENT: test`. Rien dans le compose racine ni sur les branches récentes de `prospera-recette`.
- `quiAgit` (`src/operateur.ts`) est la seule fonction à remplacer. Elle devient asynchrone, et rend un refus au lieu d'un texte vide.

## Tranché par B le 2026-12-26

### 1. Le tunnel : la centrale ne voit que des octets chiffrés

- Le port sur la boucle locale de la centrale **disparaît**. La connexion ne passe pas non plus par la console : Money Vibes lirait tout.
- La console donne un **secret à usage unique** : 60 secondes, son empreinte seule en base, lié au compte, à la session et à l'instance.
- Un petit programme sur le poste de la personne lit ce secret sur son **entrée standard** (ni argument, ni variable, ni fichier), ouvre **une** liaison TLS vers la centrale et y porte ses connexions.
- Le TLS va de bout en bout, du navigateur au Traefik du client. Chaque canal porte l'identifiant de la personne.

### 2. La relecture du compte : une route interne étroite chez auth

- Une identité de service propre à la centrale, sur le modèle de `POST /api/v1/interne/associes/etats` (son propre secret).
- Entrée : un compte, une session, un droit. Sortie : `autorise`, vrai ou faux, **sans cause**.
- Vrai seulement si, à cet instant, le compte est actif, la session vivante, le second facteur passé et le droit porté.
- La même question sert à AC-13, toutes les 30 secondes tant qu'un accès est ouvert : « non » coupe tout de suite ; auth muette coupe après deux minutes.
- Pour ouvrir ou signer, auth muette vaut refus, immédiatement.

### 3. L'audience : un jeton à part

- **Pourquoi** : le jeton ordinaire est plein. `borne-du-jeton.ts` (auth) : 61 droits au pire cas, 3 439 octets pour un maximum de 3 584 ; 62 droits au plus, et un essai rougit dès le 62e. Avec les onze droits et une audience de plus, il ferait 72 droits et environ 3 850 octets (calculé sur les mêmes valeurs) : auth refuserait de l'émettre.
- Le jeton de la centrale vit **5 minutes**, avec l'audience `centrale` **seule** (comme `espace-client`). Il porte `sub`, `sid` et les seuls droits `centrale:*`.
- Ces droits ne vont **jamais** dans le `perms[]` ordinaire.
- Le BFF de la console le demande côté serveur. Il n'arrive jamais au navigateur.
- La centrale refuse un jeton qui porte une autre audience, même en plus de la sienne.

### 4. Les rôles du premier jour

| Rôle de la console | Droits `centrale:*` |
|---|---|
| Administrateur de la plateforme (`PLATFORM_ADMIN`) | les onze |
| Direction (`PLATFORM_EXECUTIVE`) | `parc:consulter`, `naissance:approuver`, `export:approuver`, `support:couper` |
| Support (`PLATFORM_SUPPORT`) | `parc:consulter`, `support:acceder`, `support:couper` |
| Les autres, commercial compris | aucun |

Lever le refus (`support:retablir`) reste à l'administrateur seul (AC-12). Les deux administrateurs suffisent pour signer un ordre de naissance.

**Décision de l'utilisateur, le 2026-12-29** : il accepte ce partage. Administrateur : tout. Direction : voir, approuver, et couper, car couper ne fait que fermer. Assistance : voir, entrer quand le client a ouvert l'accès, et couper. Les autres : rien.

**Qui répond quand un client demande de couper** (utilisateur, 2026-12-29) : Money Vibes aujourd'hui, le service client quand il existera. L'écran du client dit « Money Vibes », avec le numéro et les heures du réglage ; il ne promet aucune réponse en dehors de ces heures.

## Décisions prises en écrivant le code (29/12/2026)

- **D-1403-a, d'où vient le nom.** Le jeton ne le porte pas et la relecture ne rendait que `autorise` : AC-9 n'avait pas de source. La relecture ajoute `nom` à son seul « oui » pour `centrale:support:acceder`. Un nom absent ne refuse jamais l'accès. Accord de B.
- **D-1403-b, un agent plus ancien.** Il ne sait pas ignorer une trame : un type inconnu ferme le tunnel. L'agent dit donc qu'il lit le nom, par l'en-tête `x-support-nom: 1`. Sans cet en-tête, la centrale n'envoie aucune trame `NOM`. Accord de B.
- **D-1403-c, `PUT …/ordres-de-naissance/fin`** n'était pas dans le tableau : c'est « l'effacer », sous `centrale:naissance:preparer`. Accepté par B.
- **D-1403-d, le second facteur.** La session ne disait pas s'il était passé. Un champ neuf l'écrit à la connexion, jamais au renouvellement. Une session ouverte avant la livraison d'auth doit se reconnecter.
- **D-1403-e, la simulation** (`test` seulement) garde une seule écoute, pour ne pas casser les essais des autres dépôts. AC-14 vaut partout ailleurs.
- **D-1403-f, AC-10 se lit dans la coque**, qui n'était pas un dépôt de la fiche : prospera-app #32, posée sur #30 (STORY-1402). « Pour savoir qui porte un identifiant… » ne s'y affiche que s'il reste un passage sans nom.
- **D-1403-g, les textes du client** (Fable, `arbitrage-1403.md`, par délégation de l'utilisateur). Le journal : « Accès à la machine : Awa Mensah, de Money Vibes (n° 4821), de 14 h 42 à 15 h 10, soit 28 minutes. » (un identifiant réel fait 24 caractères, comme `6650a1b2c3d4e5f6a7b8c9d1`) ; sans nom reçu, « une personne de Money Vibes (n° 4821) » ; sur deux jours, les deux dates. Avant l'ouverture : « Le journal dira qui est venu, à quelle heure et combien de temps. » Une session encore ouverte ne se montre pas : l'agent ne note un passage qu'une fois fini.
- **D-1403-h, « rétablir » est à l'administrateur seul**, jamais dans un rôle composé. Auth le refuse à la création et à la modification d'un rôle ; déjà écrit dans un autre rôle, il ne donne rien. La relecture de la centrale applique la même règle sur le rôle, sans se fier à la liste des droits. Le refus : « Le droit de rétablir l'assistance d'une installation est réservé à l'administrateur de la plateforme. Il ne se met dans aucun autre rôle. Rien n'a été enregistré. Retirez-le, puis enregistrez de nouveau. »
- **D-1403-i, ce que « couper » ferme.** L'accès à la machine, et lui seul. Une « Connexion à Prospera » se juge dans l'installation, que seul le client ferme : la phrase « demandez que l'accès soit coupé de leur côté » ne s'affiche que pour l'accès à la machine. Pour l'autre, quand fermer échoue : « La fermeture a échoué. La connexion de Money Vibes à Prospera est encore ouverte. Elle se fermera au plus tard à 16 h 30. Redemandez la fermeture. Si elle échoue encore, prévenez Money Vibes…, et demandez que la personne se déconnecte. » Sans certitude (pas de réponse, ou rien n'a encore changé) : « La fermeture n'est pas confirmée. La connexion de Money Vibes à Prospera est peut-être encore ouverte. » L'écran connaît l'heure de fin ; absente ou passée, elle ne se dit pas.
- **D-1403-j, une coupure se dit à part.** Un secret rendu avant elle ne sert plus jamais, même une fois l'accès rétabli ; présenté pendant le refus, il répond `403 SUPPORT_REFUSE`. Une liaison déjà ouverte tombe, et le programme du poste dit « La liaison est fermée. », sans la cause : la dire demanderait une trame de plus au contrat.
- **D-1403-k, un compte sans second facteur** a sa réponse, `SECOND_FACTEUR_ABSENT` : se reconnecter ne lui servirait à rien.
- **D-1403-m, les textes du complément du 29/12** (Fable, `arbitrage-1403.md`). Le programme du poste dit « code », jamais « secret ». Approuver un export : « Approuver l'envoi de données de clients sous pseudonymes, pour l'apprentissage ou pour la correction des erreurs. » Cette description vit dans auth seul ; qui peut porter ce droit reste au juriste.
- **D-1403-l, un secret inventé** est écarté par une lecture simple, avant toute transaction : un inconnu ne fait pas attendre les signatures.

### Ce que la console dit de chaque refus de la centrale (pour AP-64)

La centrale ne rend que des codes. Auth rend les siens avec leur phrase.

| Code | Phrase |
|---|---|
| `DROIT_ABSENT` | « Votre rôle ne permet pas ce geste. Rien n'a été fait. Demandez à un administrateur de la plateforme. » |
| `AUTORISATION_INDISPONIBLE`, `CLES_INDISPONIBLES` | « Votre accès n'a pas pu être vérifié. Rien n'a été fait. Réessayez. » |
| `NON_AUTORISE` | « Votre compte ne permet plus ce geste. Rien n'a été fait. Reconnectez-vous. Si le refus revient, demandez à un administrateur de la plateforme. » |

Phrase arbitrée, pas encore affichable : « Votre accès a été fermé : votre compte ne le permet plus. Reconnectez-vous à la console. Si le refus revient, demandez à un administrateur de la plateforme. » Quand la centrale ferme une liaison ouverte, elle ne dit pas pourquoi au programme du poste, qui affiche « La liaison est fermée. » Il faut une trame de plus au contrat (voir D-1403-j).

## Les PR, dans l'ordre

| Ordre de fusion | Dépôt | PR | Posée sur |
|:--:|---|---|---|
| 1 | `prospera-plateforme` (contrats v1.26) | #106 (remplace #104) | #105 |
| 2 | `kyc-service`, `admin-panel-service`, `platform-catalog-service` (le catalogue des droits) | #42, #74, #180 | `dev`, `dev`, #179 |
| 3 | `prospera-auth-service` | #113 | #111 |
| 4 | `centrale-service` | #25 | #24 |
| 5 | `agent-instance` | #33 | #32 |
| 6 | `prospera-app` (la coque) | #32 (remplace #31) | #30 |

**Mise en service :** les trois copies du catalogue, puis auth, puis la centrale ; l'agent avant ou après la centrale ; la coque en dernier.

**AC-7, liste complète :** seuls les `docker-compose.yml` de `centrale-service` et d'`agent-instance` lancent la centrale en simulation, tous deux déjà en `CENTRALE_ENVIRONNEMENT: test`.

## Ce que cette story rend possible ailleurs

- **Écran de l'assistance (STORY-1402)** : la phrase « demandez que l'accès soit coupé de leur côté » en a été retirée, parce que c'était impossible. Elle redevient vraie avec AC-11 : à redemander à Fable, avec le moyen de joindre Money Vibes.
- **STORY-1406** (remplacer l'administrateur) : il faudra deux personnes pour ordonner et **une seule pour arrêter**. Son droit d'arrêter se crée avec elle, pas ici ; `quiAgit` et la règle des deux personnes se réemploient tels quels.

## Pas ici

- **Les écrans de la console** pour ces gestes : AP-64. Sans elle, ces gestes se feraient par des appels à la main.
- Remplacer **tous** les administrateurs d'une installation en service : STORY-1406, qui s'appuie sur celle-ci.
- Porter à auth le dirigeant changé par l'état voulu signé : STORY-1405.
- Ouvrir l'assistance côté client, et prévenir le dirigeant : STORY-1402.
