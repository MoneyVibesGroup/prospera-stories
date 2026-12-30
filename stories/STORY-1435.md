# STORY-1435 : une déclaration ne se vise et ne se dépose qu'avec la liasse de son exercice

Status: in-progress — fiche écrite le 2026-12-26, code écrit le 2026-12-30 (lots pas encore joués).

**Nature :** manque trouvé en corrigeant l'écran « Dépôt ». **Complexité :** moyenne.
**Dépôts :** `prospera-fiscal-service` (refus), puis `prospera-frontend-expert-comptable` (l'écran envoie la liasse).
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

1. `prospera-fiscal-service` #143 (la liasse est acceptée), posée sur #142 ;
2. `prospera-frontend-expert-comptable` #236 (l'écran l'envoie), posée sur #230 (STORY-1438) ;
3. `prospera-fiscal-service` #144 (la liasse est exigée), posée sur #143.

⛔ #144 ne se fusionne pas avant #236 : c'est l'écran « Dépôt » qui envoie la liasse et fait passer la déclaration à « Déposée ».

Textes arbitrés le 29 et le 30/12/2026. Relecture et essais MongoDB par le groupe C.

## Ce que le code fait (30/12/2026)

- `POST obligations/:id/transition` prend `jeuEtatsId` et `versionLiasse` (la version que la personne a lue, facultative). La réponse dit `reposeSurUneLiasse` : l'écran n'envoie la liasse que si le service la connaît.
- Seule la DSF de l'entreprise repose sur une liasse. La DSF d'un dirigeant, la TVA, les retenues et les acomptes ne changent pas.
- Refus, rien n'est écrit : `LIASSE_REQUISE`, `LIASSE_AUTRE_EXERCICE`, `LIASSE_INTROUVABLE` (même réponse pour un autre dossier), `LIASSE_SANS_EXERCICE`, `EXERCICE_DE_LA_LIASSE_INTROUVABLE` (la liasse dit son exercice, le service ne le connaît pas encore), `LIASSE_NON_FIGEE`, `LIASSE_VERSION_DEPASSEE`, `VISA_AUTRE_VERSION`. Service des liasses muet : 503 `LIASSE_NON_LUE`.
- Viser de nouveau se fait en un geste (`vers: VALIDEE` depuis « Validée » ou « À déposer »), seulement si le visa ne vaut plus.
- Engager un dépôt par le portail vérifie aussi le visa.

### Une version déjà partie

La version 2 est déposée, puis la version 3 est figée. « À déposer » et « Déposée » gardent la version 2 et son visa ; la version 3 passe par une rectificative.

- Preuve du départ : un dépôt engagé qui porte le visa, ou un dépôt de cette liasse et de cette version, en attente ou accepté (STORY-538). Un dépôt rejeté ne prouve rien. Le dépôt d'une version précédente de la déclaration non plus : son rejet peut n'être noté que dans 334.
- La personne qui dit avoir lu la version 3 n'est pas détournée vers la version 2 : elle reçoit le refus. L'écran propose « Noter que la version 2 a été déposée ».
- La version 3 demande une déclaration rectificative. Aucun écran ne l'ouvre encore : « Dépôt » dit de prévenir Money Vibes. Ce geste a sa propre story.

### Un dépôt noté fait passer la déclaration à « Déposée »

- Après un dépôt transmis, ou noté hors de Prospera, l'écran demande aussitôt « Déposée », avec la liasse et la version déposée. Ce sont deux écritures : le service ne les fait pas encore en une.
- Seconde demande refusée : « Le dépôt est noté, mais la déclaration est encore « À déposer ». » Le bouton « Noter la déclaration déposée » la finit.
- Pas de réponse à la seconde demande : l'écran n'affirme rien, il relit la déclaration.
- Le bouton vaut dès que la version visée est partie et pas rejetée, version d'aujourd'hui comprise. Depuis « Validée », il franchit les deux étapes.
- ⛔ Un dépôt rejeté ne fait jamais passer la déclaration à « Déposée » : `DERNIER_DEPOT_REJETE` tant que rien n'est reparti. Un dépôt engagé avant ce rejet, ou le même jour sans ordre sûr, ne suffit pas.
- La version scellée garde le jour du dépôt (`scellee.deposeLe`), noté dans la suite des dépôts (538), sinon relevé par le connecteur quand le portail a accepté l'envoi (562), à côté de l'instant du geste (`le`). ⛔ Jamais le jour d'un engagement (330) : engager n'est pas transmettre (D-330-7). Le retard, les pénalités, l'ordre de règlement et le calendrier lisent ce jour. Un dépôt fait à temps et noté en retard n'est pas en retard. Personne n'a dit le jour : l'instant du geste compte, comme avant. Un jour futur est refusé.
- Sans le module fiscal, le cabinet n'a pas de déclaration : constater un dépôt n'en note aucune.

### Un dépôt rejeté

- Le rejet noté sur la suite des dépôts (538) s'écrit aussi sur la déclaration « Déposée » avec cette liasse et cette version, dans la même transaction et avec un acte au journal. Son étape ne bouge pas : elle porte `rejet`, « à redéposer » (même règle que 334, D-334-8).
- Une personne fait le retour (`POST /obligations/:id/retour`, vers « À déposer », motif de 10 à 500 caractères). Il ouvre la version suivante de la déclaration. La preuve se lit dans deux sources : le rejet de 334, sinon celui de la suite 538.
- Le rejet d'une autre version, d'une autre liasse ou d'une version précédente de la déclaration ne la touche pas. Un rejet de 334 déjà là est gardé.
- Accusé déjà reçu : `REJET_NON_CONSIGNABLE`, et le rejet n'est pas noté non plus dans la suite. Déclaration pas encore « Déposée » : la suite passe seule.
- « Déposée » et le rejet au même instant : le rejet gagne toujours.
- Nouveau dépôt noté avant le retour : la déclaration reste « à redéposer ». Après le retour, elle se note « Déposée » avec le jour du second dépôt.
- Pénalités après un rejet : la règle de STORY-1414 reste, le risque se dit « non calculable » et la déclaration compte comme non déposée. « Dépôt » dit pourquoi et n'annonce plus une pénalité qui « continue de croître » (texte de FE-095, remplacé).
- L'écran « Dépôt » le dit et propose « Reprendre la déclaration pour la redéposer », puis viser et déposer. Il ne propose plus de viser tant que le retour n'est pas fait. Droit : celui de déposer.

### Les visas donnés avant

Ils ne disent pas leur version. Ils ne permettent plus « À déposer », ni « Déposée », ni d'engager un dépôt : la version du jour se vise en un geste. L'ancien visa reste au journal, aucune donnée n'est réécrite. Une déclaration déjà déposée ne bouge pas.

## Limite

L'obligation ne garde que l'année de clôture. Si deux exercices finissent la même année, le service ne crée qu'une DSF : la seconde liasse n'a pas de déclaration à elle, et l'une ou l'autre liasse passe pour la seule déclaration. Cette limite existait avant STORY-1435. Le rapprochement, lui, compare l'exercice exact.

« Déposée » se note sans date (`POST /obligations/:id/transition` n'en prend pas). Pour une liasse, le vrai jour se saisit avec le dépôt, dans « Dépôt », qui dit que ce jour a été noté par une personne. Pour les autres déclarations (TVA, retenues…), une personne qui note « Déposée » plusieurs jours après ne peut pas donner le vrai jour : le jour du geste compte, et le retard peut être annoncé à tort. Ce manque existait avant STORY-1435 et demande sa propre story.
