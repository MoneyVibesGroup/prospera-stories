# STORY-1435 : une déclaration ne se vise et ne se dépose qu'avec la liasse de son exercice

Status: ready-for-dev — fiche écrite le 2026-12-26.

**Nature :** manque trouvé en corrigeant l'écran « Dépôt ». **Complexité :** moyenne.
**Dépôts :** `prospera-fiscal-service` (refus), puis `prospera-frontend` (l'écran envoie la liasse).
**Origine :** branche front `fe-seconde-liasse` (80442b11), 26/12/2026.

## L'état réel (lu dans fiscal 5040f56 le 26/12/2026)

L'écran « Dépôt » prenait la déclaration de l'exercice OUVERT du dossier, et non celle de la liasse montrée : avec 2026 ouvert, viser la liasse 2025
faisait avancer la déclaration de 2026. L'écran est corrigé, mais **le service l'a accepté, et l'accepterait encore** :

- `POST obligations/:id/transition` ne reçoit que `vers` : le service ne sait pas quelle liasse la personne regarde ;
- `depots.service.ts` (transmettre, dépôt noté hors de Prospera) reçoit la liasse et sa version, mais aucune obligation ;
- `rapprochement-liasse.service.ts` reçoit l'exercice ET la liasse, et ne les compare pas.

Le port existe déjà : `SourceLiasseDeposee.lireJeu` rend `exerciceId`.

Ajout du 26/12/2026 (relevé par C en écrivant STORY-1438) : le visa enregistré sur l'obligation garde qui et quand (`obligation.schema.ts`, `visa: { par, nom, le }`), sans la liasse ni sa version. Une liasse rouverte puis figée de nouveau garde donc le visa donné à l'ancienne version. D'où AC-9.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Pour une déclaration qui repose sur une liasse (DSF), passer à « Validée », « À déposer » ou « Déposée » demande `jeuEtatsId`. Absent : refus nommé, l'obligation ne bouge pas |
| AC-2 | Liasse d'un autre exercice, d'un autre dossier ou introuvable : refus nommé, rien n'est écrit |
| AC-3 | Liasse ancienne sans `exerciceId` : refus nommé tant que l'exercice ne se déduit pas sans ambiguïté ; jamais une supposition silencieuse |
| AC-4 | Service des liasses muet : panne (503), l'obligation ne bouge pas |
| AC-5 | Le rapprochement compare l'exercice demandé à celui de la liasse, et refuse de la même façon |
| AC-6 | La liasse visée est gardée avec l'obligation et au journal : on sait quelle liasse et quelle version ont été visées |
| AC-7 | L'écran « Dépôt » et la page des déclarations envoient la liasse ; la page des déclarations, qui n'en connaît pas, mène à « Dépôt » sur la liasse de cet exercice |
| AC-8 | Les autres déclarations (TVA, retenues…) ne changent pas |
| AC-9 | Le visa vaut pour UNE version de la liasse. Si la liasse est rouverte puis figée de nouveau, ou reprise sur une autre balance (STORY-1438), l'ancien visa reste au journal, mais ne permet plus de passer à « À déposer » ni à « Déposée » : refus nommé, le geste suivant est de viser la nouvelle version. Une déclaration déjà déposée ne bouge pas |

## Ordre

Après la fusion de la chaîne fiscale. Champ accepté d'abord, l'écran ensuite, l'exigence en dernier : aucune fenêtre où un geste juste est refusé.
Textes des refus à faire arbitrer avant le code. Relecture et essais MongoDB par le groupe C.
