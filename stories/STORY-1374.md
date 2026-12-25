# STORY-1374 : les routes de Traefik d'une instance, écrites par l'agent

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B. Aucun code.

**Complexité :** moyenne

**Épic :** EPIC-148. **Dépôts :** `agent-instance`, `prospera-plateforme`.
**Dépend de :** 1344. **Avant :** la première instance ; le lien d'invitation de 1379 mène à une page de l'essai.
**Ancrage :** AD-10, AD-36, NFR-2 ; amendement du 2026-12-25.

---

## Pourquoi

Traefik lit ses routes dans le volume `routage`, mais aucun code n'y écrit. Les services tournent, et personne ne peut les atteindre.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'agent écrit les routes de chaque espace d'après les services posés : un nom d'hôte par espace, un chemin par service, déclaré à son raccordement | essais, vrai Traefik |
| AC-2 | Un service non posé, une route interne (`/interne`, santé, métriques) ou un service du socle ne sont **jamais** joignables de l'extérieur | juge du gabarit, puis essai de connexion |
| AC-3 | La route d'un espace ne mène jamais à un service de l'autre | essai |
| AC-4 | Les routes changent après la santé des services neufs, et avant l'arrêt des anciens ; un retour arrière remet les anciennes | essai, coupure entre deux gestes |
| AC-5 | Le fichier s'écrit d'un coup (`src/ecriture.ts`) ; un fichier refusé par Traefik laisse servir les routes d'avant, et l'agent le dit | vrai Traefik |
| AC-6 | La coque a son raccordement : écran et API sous la même adresse, celle de l'espace | essai, page ouverte |
| AC-7 | Les adresses publiques des liens (réinitialisation, invitation, logos, factures) mènent à une page qui existe, dans le bon espace | parcours en L5 |
| AC-8 | Un lien présigné de MinIO s'ouvre depuis le navigateur sans publier MinIO entier : lecture seule, buckets déclarés seulement | essai ; écriture et liste refusées |
| AC-9 | Certificat TLS de l'instance : posé par le client ou son autorité ; absent ou expiré, le bilan le dit | essai |
| AC-10 | Traefik en v3.8.x, à empreinte ; configuration d'aujourd'hui rejouée dessus | juge, vrai Traefik |

## Traefik : quelle version

Vu le 2026-12-25 sur la source officielle ([calendrier](https://doc.traefik.io/traefik/deprecation/releases/), [versions](https://github.com/traefik/traefik/releases)) :

| Version | État |
|---|---|
| v3.3 (celle du gabarit) | plus aucun correctif |
| v3.6 et v2.11 | finies en août et septembre 2026 |
| v3.7 (écrite dans la spine) | correctifs de sécurité seulement ; v3.7.23 le 17/12/2026 |
| **v3.8** | soutien actif depuis le 23/11/2026 ; v3.8.3 le 17/12/2026 |

Depuis la 3.6, chaque version mineure est suivie environ six mois : le choix se refait à chaque veille (STORY-1384). Le passage de 3.3 à 3.8 traverse cinq versions ; lire leurs notes de migration d'abord.

## Repères

- `adresseDe` (`src/executeur/raccordement.ts`) rend `essai.<nom>` : provisoire, se fixe ici.
- L'adresse de Traefik est fixe par espace (`TRUSTED_PROXIES` en dépend) : ne pas la changer.
- `routage` est déjà monté en écriture chez l'exécuteur, en lecture chez Traefik.

## Reste à trancher

- **Au PO** : le nom de l'essai (`essai.<nom>`, ou un nom choisi par le client) ; le client doit créer deux noms dans son réseau.
- **Au PO** : le certificat, fourni par le client ou par une autorité propre à l'instance à installer sur ses postes.
