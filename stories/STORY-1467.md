# STORY-1467 : l'entrée du serveur d'un client borne ce qu'elle reçoit

Status: proposed  <!-- réservée le 2026-12-30 par le groupe B, sur un constat du groupe A (prospera-app #39) -->

**Epic :** EPIC-148 · **Groupe :** B
**Dépôts :** `prospera-plateforme` (`gabarits/instance/agent.compose.json`), `agent-instance` (`src/routage/routes.ts`)
**S'appuie sur :** STORY-1374 (les routes), STORY-1408 (les routes de session du cabinet)
**Quand :** après la fusion de 1374, avant la première installation chez un client.

## Le constat

Lu le 2026-12-30 (plateforme a2284f0, agent 3c0fb53). Traefik v3.8.3.

- Aucune limite de taille n'est posée à l'entrée.
- Le serveur Next d'un écran attend la fin d'un envoi avant d'appeler la route. Un envoi énorme occupe donc sa mémoire avant tout refus.
  La coque a ramené sa réserve à 128 Kio (prospera-app #39) ; l'écran du cabinet n'a rien.
- **La durée est déjà bornée.** `respondingTimeouts.readTimeout` vaut 60 s par défaut et couvre tout le corps (documentation de Traefik).
- Les API ont leurs propres limites : 5 à 50 Mo pour les fichiers selon le service, moins pour le JSON.
- Les écrans ne reçoivent aucun fichier : leurs seules routes qui lisent un corps sont celles de la session, en petit JSON. Les fichiers
  vont à `/api/…`, que Traefik donne directement au service.

## Le piège

Le middleware `buffering` garde en mémoire jusqu'à 1 Mio, puis **écrit sur le disque**, à l'aller comme au retour. Or le conteneur de
Traefik est en lecture seule, sans dossier temporaire. Posé partout sans précaution, il ferait échouer tout envoi et toute réponse de
plus de 1 Mio.

## La décision

La limite va sur la route de l'écran (`ecran-<espace>`), et sur elle seule. Elle reste sous le seuil de mémoire, donc rien ne s'écrit sur le
disque, et la réponse n'est pas mise en réserve.

## Critères d'acceptation

1. Un envoi de plus de 128 Kio vers l'écran, dans l'essai comme dans le réel, reçoit `413` de Traefik ; l'application n'est pas appelée.
   Vrai aussi pour un envoi sans longueur annoncée (`Transfer-Encoding: chunked`).
2. `buffering` porte `maxRequestBodyBytes: 131072` et `disableResponseBuffer: true`. ⛔ Un essai refuse une limite au-dessus de
   `memRequestBodyBytes` tant que Traefik n'a pas de dossier temporaire.
3. Une page, un fichier de l'application et une réponse de plus de 1 Mio passent par l'écran sans changement ; la page de panne (502, 504)
   marche toujours, et un `413` ne la montre pas.
4. Les routes d'API ne portent pas `buffering` : un fichier de 50 Mo importé dans la balance passe toujours, et un fichier trop gros est
   refusé par le service comme aujourd'hui.
5. Le délai de lecture est écrit dans le gabarit (`readTimeout=60s` sur `websecure`), pour qu'une nouvelle version de Traefik ne le change
   pas sans qu'un essai le dise. ⚠️ Mesurer d'abord un import de 50 Mo sur un réseau lent (60 s demandent environ 7 Mbit/s) ; si c'est
   trop court, l'allonger avec la mesure écrite ici.
6. Relire ce que chaque service lit **avant** de vérifier le jeton : les corps JSON (10 Mo chez les ventes) et les octets bruts (11 Mo au
   cabinet). Écrire ici le total possible, et dire s'il faut une limite du nombre d'envois simultanés par adresse (`inFlightReq`).
7. Preuve sur le vrai Traefik, en lecture seule comme chez un client, par `scripts/passe-traefik.ts` de l'agent. Une faute volontaire
   (limite retirée) rougit.

## Hors périmètre

La v1.0 en ligne a sa propre entrée : même règle à poser quand l'hébergeur est choisi.
