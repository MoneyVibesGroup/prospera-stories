# STORY-1376 : chaque service sait mettre ses données à jour sur demande, jamais en démarrant

Status: proposed  <!-- fiche écrite le 2027-01-01 par le groupe B ; numéro réservé le 2026-12-25 ; aucun code -->

**Épic :** EPIC-151 (mettre à jour sans peur) · **Groupe :** B écrit le contrat et le modèle (auth, catalogue) ; chaque groupe
l'ajoute à ses services · **Complexité :** moyenne, puis légère par service
**Dépôts :** `prospera-plateforme` (paquet commun, garde de publication), `prospera-auth-service`, `platform-catalog-service`, puis
chaque service · **lu :** `agent-instance`
**Règle :** AD-33. **S'appuie sur :** STORY-1135 (promouvoir), STORY-1197 (sauvegarde avant la migration), STORY-1344
(raccordements), STORY-1418 (index)

## Le constat

Lu le 2027-01-01 sur les branches `dev`.

- L'agent sait déjà lancer `migrer` : `docker compose run --rm --no-deps <service> migrer`, pour chaque service dont le manifeste dit
  `migrer: true`, dans l'essai puis dans le réel, avec une sauvegarde forcée avant le réel. Un code différent de zéro arrête le plan.
- **Aucune image n'a ce point d'entrée.** Les images officielles de Node lancent `node migrer` quand la commande n'existe pas : ce
  serait un échec, pas un oubli silencieux.
- Des reprises se jouent **au démarrage**, ce qu'AD-33 interdit : `organizations-vertical-migration`, `sessions-migration` et
  `reprise-activite` (auth), `migration-banques-multiples` et `reprise-des-fichiers` (bilan). Liste à compléter service par service :
  elle vient d'une recherche par nom de fichier.
- Une fois un client installé, la première version qui change une donnée n'aurait aucun chemin sûr.

## Ce qui est une migration, et ce qui n'en est pas

- **Migration** : réécrire des documents existants, ou poser un index qui peut échouer sur des données existantes.
- **Pas une migration** : les données de référence qu'un service repose à l'identique à chaque démarrage (rôles, modules, packs,
  manifestes). Elles restent au démarrage.

## Le contrat

1. **Une commande dans l'image** : un exécutable `migrer` dans le `PATH`, qui lance `node dist/migrer.js`. Même image, même
   utilisateur, mêmes secrets que le service. Ni port ouvert, ni consommateur Kafka, ni tâche planifiée.
2. **Des migrations nommées**, dans l'ordre : `AAAAMMJJ-nom-court`, au format déjà exigé par `migrations` du manifeste.
3. **Une collection `migrations_jouees`** par base : identifiant, début, fin, nombre de documents vus et changés.
4. **Un verrou** dans la même base, avec une échéance renouvelée : deux lancements ne se croisent pas ; un lancement tué ne bloque
   pas le suivant pour toujours.
5. **Idempotente et reprenable.** Par paquets. Coupée au milieu, elle repart sans rien abîmer.
6. **Additive.** L'ancienne version sert pendant qu'elle se joue, et doit relire les données après : ajouter un champ, jamais en
   renommer ni en retirer un dans la même version.
7. **Codes de sortie** : 0, tout est joué (ou rien à jouer) ; 1, une migration a échoué ; 2, le verrou est pris ; 3, la base est
   injoignable. La sortie nomme la migration et les nombres, **jamais** une donnée.
8. `migrer --liste` écrit les identifiants en JSON, sans base. La construction d'une version s'en sert pour remplir `migrations`.
9. **Le service démarre quand même** si une migration manque : il l'écrit au journal et dans `/health`, sans se dire en panne.

## Ce que la plateforme ajoute

- Un paquet `migrations` copié par les services (modèle `index-absents`, STORY-1418) : registre, verrou, paquets, sortie. Aucun
  service n'écrit le sien.
- La garde de publication refuse : `migrer: true` sans la commande dans l'image ; une liste du manifeste différente de
  `migrer --liste` ; une migration retirée ou déplacée depuis la version précédente.

## Ordre

1. Le paquet et la garde. 2. Auth, puis le catalogue : leurs reprises de démarrage deviennent les premières migrations.
3. Les autres services, par leur groupe. 4. `migrer: true` au manifeste, service par service.

Une instance **neuve** joue aussi la liste : chaque migration y trouve zéro document et se note jouée. Une base neuve et une base
mise à jour finissent pareilles.

## Critères d'acceptation

1. Base de la version N-1, `migrer`, puis les essais de N **et** ceux de lecture de N-1 passent sur la même base.
2. Relancée : zéro document changé, code 0.
3. Tuée au milieu d'un paquet, relancée : même résultat que sans coupure.
4. Deux lancements ensemble : un seul joue, l'autre rend 2 ; après un arrêt brutal, le verrou se libère à son échéance.
5. Une migration qui échoue arrête les suivantes ; l'agent arrête le plan (`MIGRATION_EN_ECHEC`) et l'ancienne version sert toujours.
6. Plus aucune réécriture au démarrage dans auth et le catalogue : un essai compte les écritures au démarrage sur une base à jour.
7. L'image de production, lancée par la commande exacte de l'agent, trouve `migrer` : essai sur l'image, pas sur les sources.
8. La sortie ne contient ni adresse, ni nom, ni secret, même en échec.
9. Chaque refus de la garde a sa version fautive.
10. Sur une pile réelle : promouvoir, saisir, revenir (AD-33), avec une vraie migration d'auth.

## Place

Dans la V1, **avant la première mise à jour d'un client**. Pas nécessaire à la première installation : les premières versions portent
`migrer: false`. Les services sans rien à migrer gardent `false`, sans attendre.
