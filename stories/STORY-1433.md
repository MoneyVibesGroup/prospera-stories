# STORY-1433 : une installation arrêtée chez un client prévient tout de suite

Status: ready-for-dev — fiche écrite le 2026-12-26. ⛔ **À livrer avec l’agent 0.22.0 : pas de première installation chez un client sans elle.**

**Nature :** manque trouvé en écrivant STORY-1399. **Complexité :** moyenne.
**Dépôts :** `prospera-plateforme` (contrat de contact), `agent-instance`, `centrale-service`, `prospera-notification-service` (modèle de courrier, groupe D).
**Origine :** STORY-1399, AC-32 (PR agent #30), 26/12/2026.

---

## L’état réel (lu dans l’agent et la centrale le 26/12/2026)

Depuis STORY-1399, une restauration arrêtée au milieu laisse les applications du client **fermées** jusqu’à une restauration réussie : c’est voulu,
on ne laisse pas saisir sur des données à moitié remises. Mais **personne n’est prévenu** :

- `RESTAURATION_EN_ECHEC` et `RESTAURER_D_ABORD` restent au journal de l’agent et dans `resultat-<id>.json` ;
- le contact avec la centrale part une fois par jour et ne dit que « services dégradés » ;
- la console passe à l’orange, sans alerte ni courrier, ni au responsable informatique du client, ni à Money Vibes.

Le chemin, lui, est bon : agent, centrale, puis service d’envoi de Money Vibes. Il ne dépend d’aucune application du client.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Contrat de contact **v1.24** (pas un ajout à v1.23) : `supervision.sauvegardes.restaurationEntameeLe`, date ou `null`, facultatif ; absent = agent plus ancien. C’est un état, redit à chaque contact, donc une coupure ne le perd pas |
| AC-2 | L’agent prend contact tout de suite quand une restauration a **échoué**, quand il redémarre et trouve la marque, et quand l’état finit ; **jamais** à l’instant où une restauration normale vide les données. En échec, il réessaie sans se bloquer |
| AC-3 | La centrale ouvre une alerte propre, avec l’heure et le nom du client ; elle se ferme quand l’état finit. **L’écran n’est pas dans cette story** : la console ne lit pas encore les alertes de la centrale ; c’est AP-64 qui les montre en rouge |
| AC-4 | Un courrier part au responsable informatique du client et à Money Vibes, une seule fois par restauration : ce qui est arrêté, depuis quand, quoi faire |
| AC-5 | Second état daté, dans le même v1.24 : des conteneurs du réel sont arrêtés par une restauration et ne repartent pas (Docker muet avant de rien vider, ou démarrage en échec après). `CLE_ARRETES` garde donc sa date. Texte propre : les données sont saines, le cabinet est arrêté |
| AC-6 | Un agent muet reste signalé par son silence, comme aujourd’hui ; une ancienne version d’agent, sans ce champ, est acceptée par la centrale |

## Ordre

Contrat, puis centrale, puis modèles de courrier, puis agent. La centrale déployée doit connaître le champ avant que l’agent 0.22.0 l’envoie.
Textes à faire arbitrer avant le code.

Contrat relu par le groupe B le 26/12/2026. L’objet est en `additionalProperties: false` : la centrale se déploie d’abord. STORY-1399 se fusionne sans cette
story ; l’agent 0.22.0 ne se publie pas sans elle.

## Ajouts après la relecture des PR (groupe B, 26/12/2026)

**Ce qu’AP-64 doit montrer.** Les trois natures d’alerte de cette story, le nom du client et, d’abord, les alertes dont un courrier n’est pas parti.
Sans cet écran, un arrêt découvert après coup et resté sans courrier n’est vu de personne : **AP-64 est livrée avant la première installation**.

**À faire à la mise en ligne de la centrale.** Renseigner `CENTRALE_ALERTES_EMAIL` (l’adresse de Money Vibes) : sans elle, le courrier interne ne part pas
et l’alerte porte `SANS_ADRESSE`. Renseigner aussi l’adresse du responsable informatique de chaque client quand on crée le client.

**Limite acceptée.** Si le courrier « fermé » est en cours d’envoi, ou accepté par le service d’envoi mais noté en échec faute de réponse, au moment où le
réel rouvre, le client reçoit « fermé » et jamais « rouvert ». La réouverture doit tomber dans ces quelques secondes, et l’écran du client marche déjà : rien à coder.

**Ordre de livraison.** Modèles de courrier (D), centrale, puis agent 0.22.0.
