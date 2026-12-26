# STORY-1419 : après une mise à jour avec perte, restaurer remet aussi la version d’avant

Status: proposed (groupe B, écrite par A en relais) — réservée le 2026-12-26, **avant le code**. Constat lu dans l’agent `75cfe63`, pas joué.

**Nature :** trou dans le chemin de retour d’une installation chez un client. **Complexité :** forte.
**Dépôts :** `agent-instance`, puis `prospera-plateforme` (contrats, publication), `prospera-app` (le panneau « Restaurer une sauvegarde »).
**Ancrage :** STORY-1389, 1391, 1398, 1399 (`RETOUR_AVEC_PERTE`).
**Accords :** découpage décidé avec B le 26/12, pendant 1399.
**Quand :** ⛔ **avant la première version `AVEC_PERTE` livrée à un client.** Après STORY-1399.

---

## Pourquoi

Une version `AVEC_PERTE` ne se quitte pas en relançant l’ancienne : il faut restaurer la sauvegarde d’avant la mise à jour. Or, une
fois la version promue, l’agent ne sait que remettre des **données** : il laisse la version neuve en place. Il ne repose la version
d’avant que pour une mise à jour interrompue. Le client se retrouverait avec d’anciennes données sous une version qui les a déjà
transformées une fois, sans que rien ne le dise.

STORY-1399 ferme le danger, pas le trou : elle garde et nomme la sauvegarde d’avant, refuse de restaurer un jeu pris sous une autre
version, et fait refuser à la publication toute version `AVEC_PERTE`. **Cette story ouvre le vrai chemin, puis lève ce verrou.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Restaurer le jeu d’avant une mise à jour `AVEC_PERTE` repose, dans un seul geste, les données **et** la version sous laquelle elles ont été prises |
| AC-2 | Avant le geste, l’écran et la machine disent : la date du jeu, la version qui revient, et que tout ce qui a été saisi depuis sera perdu. La confirmation porte ce qui a été montré, comme en 1399 |
| AC-3 | Une sauvegarde forcée de l’état présent est prise avant de toucher au réel. Si elle échoue, le geste s’arrête : ici, contrairement au retour simple, ce qu’elle garde va être effacé |
| AC-4 | Coupure de courant ou arrêt à chaque étape : au redémarrage, l’agent finit ou revient à l’état d’avant ; jamais l’ancienne version sur les données neuves, ni l’inverse |
| AC-5 | Après le geste, la version en service, la licence, l’accusé et la proposition disent tous la version revenue |
| AC-6 | Marche avec auth et catalogue arrêtés, depuis la machine |
| AC-7 | Le verrou de `construireVersion` posé par 1399 est levé dans la même livraison, jamais avant |

## Preuves attendues

- Parcours réel sur MongoDB et MinIO : installer N, écrire, passer à N+1 `AVEC_PERTE`, écrire, restaurer, relire et modifier.
- Une coupure provoquée à chaque étape d’AC-4 ; une cassure volontaire par critère.

## Ouvert

- Le délai pendant lequel la sauvegarde d’avant est gardée, et la place disque qu’elle demande : à fixer avec 1399.
- Les textes de l’écran : à arbitrer avant le code.
