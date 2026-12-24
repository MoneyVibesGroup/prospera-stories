# Architecture : la limite de débit compte par utilisateur

**Date :** 2026-12-23 · **Statut :** tranché, à relire par A, C et D · **Story porteuse :** STORY-1312 (groupe B)
**Complète :** `architecture-proxy-de-confiance-2026-08-06.md` (STORY-133), qui dit d'où vient l'adresse IP
**S'applique à :** tout service qui porte `IpThrottlerGuard` (25 dépôts au 23/12 ; `prospera-comptabilite-service`,
`prospera-ia-service`, `centrale-service`, `agent-instance` et `prospera-apprentissage-service` ne l'ont pas)

## Le problème

`IpThrottlerGuard` comptait 100 demandes par minute **et par adresse IP**. Un appel de service à service porte l'IP du
service appelant : tous les cabinets partageaient donc un seul compteur. Le 23/12, un seul utilisateur en comptabilité a
suffi : 171 appels de `prospera-comptabilite-service` vers `dossier-service` en une minute, 429, puis 503 à l'écran.

Deux faits du code, qui changent le calcul :

- **le compteur est par route.** La clé de `@nestjs/throttler` contient la classe et la méthode. Ce n'est pas le total de 171
  qui a dépassé, ce sont les 98 `GET /dossiers/:id` de comptabilité et les 2 du front. Les 73 lectures d'axes ne comptaient pas ;
- **les clés échues sont déjà retirées.** `StockageThrottlerParCle` (STORY-658) les purge au plus une fois par minute. Le
  commentaire de la garde, qui disait le contraire, datait d'avant et est corrigé.

## Décisions

### D-1312-1 — La clé est l'utilisateur quand le jeton est vérifié, l'IP sinon

`organisation + sub` si la `JwtStrategy` du service accepte le jeton : signature, algorithme, émetteur, audience, expiration.
Dans tous les autres cas, l'IP normalisée, avec la limite d'aujourd'hui. **Aucune clé ne vient d'un jeton refusé ou d'un
en-tête** : l'appelant pourrait la choisir, s'offrir un compteur neuf à chaque demande et faire croître la mémoire (CWE-770).

### D-1312-2 — Une seule garde, qui vérifie le jeton avant de compter

| | Vérifier dans la garde de débit (**retenu**) | Deux gardes : IP avant, utilisateur après |
|---|---|---|
| Utilisateurs derrière une même IP | séparés | toujours bloqués par la première garde, sauf à relever la limite d'IP pour tout le monde |
| Jeton invalide | compté par IP, limite inchangée | compté par IP, mais à la limite relevée |
| Coût | une vérification RS256 de plus par demande | un compteur de plus par demande |
| Changement par service | une garde, une variable | une garde, une variable, et l'ordre des gardes |

La garde passe par `AuthGuard('jwt')`, donc par **la stratégie du service et son cache de clés** : ses règles ne sont pas
recopiées, et une audience ajoutée demain vaut pour les deux. Elle range son résultat à part de `request.user`, que seul
`JwtAuthGuard` pose. Elle ne refuse jamais un jeton : elle compte.

**Rafale de jetons invalides.** Elle tient dans une seule clé (l'IP) et ne gêne pas les utilisateurs vérifiés de la même IP.
Avec une clé de signature inconnue, `jwks-rsa` plafonne déjà les appels à l'IdP à dix par minute pour tout le service. Ce qui
change : une IP déjà bloquée coûte encore une vérification de signature par demande, au lieu de rien.

### D-1312-3 — Les cas particuliers

- **Route `@Public()`** (connexion, inscription, santé, JWKS) : toujours par IP, même avec un jeton.
- **Route avec son propre `@Throttle`** : la valeur de sa limite ne change pas ; sa clé devient l'utilisateur. Un export à
  10 par minute reste à 10, pour chaque utilisateur.
- **Limiteur qui a son propre traceur** (lien public de paiement, désabonnement) : inchangé.
- **Jeton de service** : compté par identité et organisation servie, à la limite d'un utilisateur. Un traitement pour un
  cabinet ne bloque pas les autres. Les routes de moteur déjà en `@SkipThrottle` le restent.
- **Tâche sans jeton** : par IP, à 100.

### D-1312-4 — 600 par minute, par route et par utilisateur

Variable neuve `THROTTLE_LIMIT_UTILISATEUR`, défaut **600**. `THROTTLE_LIMIT` (100) reste la limite par IP. Le service refuse
de démarrer si la valeur est absente de sa configuration ou n'est pas un entier positif.

Mesures de D (pile `grp-d-fe191`, 23/12). Une partie des 171 appels vient de la préparation des données par le test : ce n'est
pas l'usage d'une personne.

| Cas | Sur la route la plus chargée, en une minute | Tient à 600 ? |
|---|---|---|
| Mesuré : la minute du refus | 98 + 2 | oui, six fois moins |
| Après la partie 2 de D (16 doublons de moins sur 171, soit environ 155 appels au total) | entre 84 et 100 | oui, mais **toujours trop près de 100** : réduire les lectures ne suffisait pas |
| Une décision en comptabilité : 13 appels, 11 après la partie 2 | au plus 13, puis 11 | oui : au moins 46 décisions par minute, puis 54, même si tous les appels visaient la même route |
| Lots de 25 propositions acceptées, avant la partie 2 : 102 appels (lu dans le code, pas mesuré) | au plus 102 par lot | cinq lots ; **le sixième peut dépasser** |
| Les mêmes, après la partie 2 : 2 appels (lu dans le code, pas mesuré) | 2 | oui |
| Plusieurs onglets, chacun au rythme de la minute du refus | 98 par onglet | jusqu'à six onglets |
| Plusieurs services au nom du même utilisateur : comptabilité, balance, fiscal, cabinet et le BFF de la console appellent `dossier-service` | 98 chacun, au pire | oui : 5 × 98 + 2 = 492 |
| Plusieurs onglets **et** plusieurs services, tous au maximum | 3 × 492 = 1 476 | **non** |

Le dernier cas suppose que chaque service répète en même temps, dans trois onglets, ce que le test a fait dans un seul. On ne
l'a jamais observé, et la partie 2 en retire la cause principale : on garde 600, et un refus se lit au journal
(D-1312-5). Descendre plus bas rapprocherait les lots de 25 du refus ; monter plus haut laisserait un compte volé ou une
boucle d'écran faire plus de dix demandes par seconde sur une route.

**Mesure à 600 (D, 23/12, 12:53).** Le parcours FE-191 complet passe au vert, avec un seul utilisateur (le robot de test) et
comptabilité `efd7389`, avant la partie 2 : 305 appels vers `dossier-service` en tout, **195 au plus sur 60 secondes
glissantes**, toutes routes confondues. 600 vaut donc trois fois ce pic, soit trois onglets ou trois services à ce rythme, même
si tous les appels visaient une seule route ; la marge réelle est plus large, puisque le compteur est par route. Cette mesure a
été prise avec l'ancienne garde et `THROTTLE_LIMIT=600` : elle valide le chiffre, pas la garde neuve.

### D-1312-5 — Le refus se lit

Le 429 garde son corps et porte `Retry-After` en secondes. Le journal écrit une ligne d'avertissement : la portée
(`utilisateur`, `service` ou `ip`), la route, la limite et le délai. Ni adresse, ni identifiant d'utilisateur ; `tenantId` et
`requestId` y sont ajoutés par le journal du service, comme sur toute ligne.

### D-1312-6 — Le stockage reste en mémoire

Chaque instance compte seule : avec *n* instances, un utilisateur peut atteindre *n* × 600, et un redémarrage remet à zéro.
C'est acceptable pour une limite qui protège une instance de la surcharge, et c'était déjà le cas. Redis n'apporterait ici
qu'une dépendance de plus sur chaque demande. À rouvrir si une limite devient une règle de sécurité ou de facturation.

**Croissance.** Une clé d'utilisateur suppose un jeton émis par l'IdP : leur nombre est borné par les utilisateurs actifs ×
les routes appelées dans la fenêtre, et la purge les retire ensuite.

## Ce que cette décision ne règle pas

- **L'appelant qui reçoit un 429** : comptabilité rend 503. Lire `Retry-After` et réessayer est à décider par service appelant.
- **Dix clés inconnues par minute suffisent à épuiser le quota JWKS** d'un service (`jwksRequestsPerMinute: 10`). Si son cache
  de clés (10 min) expire alors, il ne peut plus relire les clés de l'IdP. Ce défaut existait avant et ne change pas ici ; il
  touche la `JwtStrategy` de tous les services. Il demande sa propre story.
