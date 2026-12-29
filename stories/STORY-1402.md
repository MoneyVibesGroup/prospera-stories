# STORY-1402 : sur site, ouvrir l'assistance de Money Vibes depuis l'écran, et prévenir le dirigeant

Status: proposed. Fiche écrite le 2026-12-26 par A en relais ; relue par B et textes arbitrés par Fable le même jour. Aucun code. B relira le code.

**Complexité :** forte (cinq dépôts, un écran)

**Épic :** EPIC-154. **Dépôts :** `agent-instance`, `prospera-plateforme` (contrats), `platform-catalog-service`, `auth-service`, le front de l'Administration.
**Dépend de :** 1198 (les ouvertures), 1379 (le rôle et le premier administrateur), 1399 (la route des commandes, `AGENT_AUTH_JWKS`). **Avant :** la première ouverture chez un client.
**Ancrage :** AD-9, AD-20, AD-37, FR-23, FR-35.

---

## Pourquoi

STORY-1198 a livré les deux ouvertures que tient l'agent : le **tunnel** et les **comptes Money Vibes**, bornés dans le temps et écrits au journal chaîné. Trois choses manquent avant de s'en servir chez un client. Constats relus dans le code le 2026-12-26 :

| Constat | Où |
|---|---|
| **Personne n'est prévenu.** Ouvrir, prolonger et fermer s'écrivent au journal et se lisent dans `GET /support` ; rien ne part vers quelqu'un | agent `src/support/support.ts` (`tour()`, `jouer()`), 1f541f2 |
| **Aucun écran ne peut ouvrir.** Une commande n'entre que par un fichier déposé dans `<echange>/commandes/support-*.json` | même fichier, `deposees()` ; la route d'AD-37 est nommée pour plus tard par D-1198-2 |
| **Fermer les comptes ne ferme rien.** L'agent tient l'ouverture, mais `auth-service` ne la lit pas : un compte `PLATFORM_*` se connecte et renouvelle sa session sur une instance de client, à toute heure. D-1198-5 le demandait à D ; rien n'est commencé (confirmé par D) | auth 1f93bb8 : ni `login`, ni `renouveler`, ni les autres ouvertures de session de `auth.service.ts` ne regardent l'ouverture |

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **L'écran ouvre, prolonge et ferme**, séparément pour le tunnel et pour les comptes Money Vibes. Chaque geste passe par `POST /api/instance/v1/commandes` (1399), type `commande-support@1`, droit `instance:support:ouvrir` ; l'agent revérifie le jeton comme aujourd'hui. ⛔ **Money Vibes n'ouvre ni ne prolonge son propre accès** : un compte `PLATFORM_*` peut fermer, rien d'autre, quels que soient ses droits. Aucune prolongation automatique | essais : chaque geste, sur chaque ouverture ; l'autre ne bouge pas ; sans le droit, refusé ; un compte `PLATFORM_*` qui porte le droit ferme, mais n'ouvre ni ne prolonge |
| AC-2 | L'écran montre l'état des deux ouvertures (qui, depuis quand, jusqu'à quand) et **le journal** : ouvertures, prolongations, fermetures, refus, chaque passage par l'accès à la machine avec sa durée (`SUPPORT_SESSION`, agent), et **chaque connexion et chaque refus d'un compte `PLATFORM_*`** en `SITE`, tracés par auth (AD-20) | essais, dont une connexion et un refus lus à l'écran ; captures |
| AC-3 | **Un avis au dirigeant à chaque ouverture et à chaque prolongation**, même s'il a ouvert lui-même : qui, quand, jusqu'à quand, laquelle des deux. L'ouverture part tout de suite ; les prolongations d'une même ouverture dans les 10 minutes font **un seul message**, avec la dernière échéance, et il part avant l'heure de fin déjà annoncée. Prolongé puis fermé avant l'envoi : l'avis part quand même et dit que c'est fermé. Une prolongation qui ne change pas l'échéance ne dit rien. Aucun plafond, pas d'avis à la fermeture. Une fois par événement, même si le catalogue ou l'agent redémarre | essais : ouverture, deux prolongations groupées, puis séparées, échéance avant les 10 minutes, fermeture avant l'envoi, échéance inchangée, redémarrages |
| AC-4 | **Dirigeant inconnu, ou sans compte actif** : l'avis va aux porteurs du rôle « Administrateur de l'installation », celui qui a ouvert compris, et l'écran le dit. **S'il est le seul**, l'écran le dit avant d'ouvrir et tant que l'accès est ouvert, et la supervision le montre ; l'ouverture n'est pas refusée | essais des deux cas, du seul porteur, et du cas où personne ne peut le recevoir |
| AC-5 | ⛔ **Un envoi raté ne bloque ni ne ferme l'ouverture.** Il se rejoue ; puis l'écran et la supervision le montrent. Jamais d'adresse dans un journal | essais : courrier en panne, puis revenu ; courrier jamais configuré |
| AC-6 | ⛔ **Fermer est toujours possible**, y compris par le dirigeant **sans le rôle** : l'agent connaît `dgEnregistre.utilisateurId`, signé (1199), et l'admet pour les deux fermetures seulement ; la route et l'écran lui montrent cette page. En gel, avis en échec, catalogue sans courrier, session de support en cours | un essai par cas ; le dirigeant sans le rôle ferme, et ne peut ni ouvrir ni prolonger |
| AC-7 | ⛔ **Auth, sur site : la connexion d'un compte `PLATFORM_*` est refusée** si l'ouverture des comptes est fermée, échue ou illisible. Fermé par défaut : l'agent injoignable, c'est fermé. Un seul verrou, dans `issueSession`, par où passent toutes les sessions. auth croit `ouvert`, jugé par l'agent sur l'horloge scellée ; il ne recalcule jamais `jusqua` avec son heure. « Fermé » et « illisible » se disent par deux refus distincts | un essai par façon d'ouvrir une session et par état, dont l'agent injoignable, une réponse hors contrat, et l'horloge d'auth fausse |
| AC-8 | ⛔ **Son renouvellement aussi** : l'ouverture se lit AVANT de consommer le jeton. « Fermé » dit par l'agent : la session est close, sinon elle revivrait à l'ouverture suivante sans second facteur. « Illisible » : refus seulement, la session reste. ⛔ **Fermé puis rouvert sans renouvellement entre les deux clôt aussi** : la session garde l'identifiant de l'ouverture où elle est née (voir « Ce qu'auth lit »), et s'il diffère ou manque, toute la session se ferme, pas seulement le jeton présenté. Le jeton d'accès déjà émis vit au plus 15 minutes (`JWT_ACCESS_TTL`) ; l'écran ne promet donc pas une coupure immédiate | essais : ouvert, connecté, fermé, renouvellement refusé, puis rouvert : la session ne revit pas ; illisible, puis lisible : elle reprend ; fermé puis rouvert, ou échu puis rouvert, sans renouvellement entre les deux : refusé et session close ; prolongé : rien ne coupe ; session sans identifiant : close ; jeton rejoué dans le délai de grâce après une réouverture : refusé |
| AC-9 | ⛔ **Rien ne change sur l'hébergé**, ni pour les comptes du client sur site : pas un appel de plus | essai, mêmes gestes en `PLATEFORME`, et d'un compte du client en `SITE` |
| AC-10 | Le refus d'un compte `PLATFORM_*` ne dit pas à un inconnu que le compte existe : il ne se lit qu'après un mot de passe juste, **et avant l'envoi du second code**. Deux lectures, pas une : celle d'`issueSession` (AC-7) reste le seul verrou ; une lecture plus tôt dans la connexion sert seulement à ne pas envoyer de code, et n'ouvre jamais rien | essais : mauvais mot de passe, même réponse qu'aujourd'hui ; mot de passe juste et accès fermé, aucun code envoyé ; accès fermé entre les deux lectures, le code est juste et la session est refusée |
| AC-11 | L'écran marche au clavier et à 360 pixels ; « Ouvrir » n'a jamais le focus à l'ouverture | captures à 1280 et 360 |
| AC-12 | ⛔ **Une instance de client ne se croit jamais hébergée.** Le gabarit pose `INSTANCE_HEBERGEMENT=SITE` à auth, le juge du gabarit le vérifie, et auth refuse de démarrer en `SITE` sans l'adresse de l'agent | essais : gabarit sans la variable, refusé ; auth en `SITE` sans l'adresse, ne démarre pas |
| AC-13 | ⛔ **Sur site, seul l'ordre signé change le dirigeant** : `PUT /admin/organizations/{id}/dirigeant` est refusé en `SITE` | essai en `SITE` et en `PLATEFORME` |

## Comment

**L'avis.** L'agent ne peut écrire à personne. Le catalogue de l'espace réel lit chaque minute, au port réservé aux services de l'espace (3404, celui de l'heure, 1389), `GET /acces-money-vibes?apres=<rang>` : le journal chaîné a un rang, donc rien ne se perd ni ne se répète. Pas de champ de plus sur le bus ; `dernierRetour` (1399) y reste, avec son plafond.

⚠ **Limite connue.** Après une réinstallation de l'agent, son journal repart de zéro. Le catalogue le voit quand le dernier rang est plus petit que celui qu'il avait lu, et reprend au début. Si le nouveau journal a déjà dépassé l'ancien rang avant la première lecture, il ne le voit pas : les ouvertures d'avant ce rang ne préviennent personne.

**Fermer.** Le catalogue remet la commande à l'agent sans rien lire, ni sa base ni auth : l'une ou l'autre en panne, fermer marche. L'agent juge seul le jeton signé : l'organisation, le droit, le dirigeant, un compte `PLATFORM_*`. Ouvrir, prolonger et répondre à un retour gardent le contrôle de l'organisation dans le catalogue.

**Le dirigeant.** Celui qui est ENREGISTRÉ, `dirigeantId`, jamais `dirigeantDe()`, qui se replie sur le fondateur.

**Le nom de la personne.** Le journal de l'agent ne tient que le `sub` du jeton. Le catalogue demande le nom à auth au moment d'écrire l'avis ; s'il ne l'a pas, l'avis dit « un administrateur de l'installation ».

**Ce qu'auth lit.** Le même port 3404 rend `GET /comptes-money-vibes` : `{ ouvert, jusqua, ouverture }`, et rien du tunnel ni du journal. Auth la lit à chaque connexion et à chaque renouvellement d'un compte `PLATFORM_*`, avec un délai court et sans garder la réponse. Le bus n'aurait pas convenu : il n'est pas signé, quiconque y écrit ouvrirait les comptes. ⚠ L'agent arrêté ferme donc aussi les comptes Money Vibes ; le secours reste la machine.

**L'identifiant de l'ouverture** (accord de B, 2026-12-29). `ouverture` est tiré au hasard (UUID) par l'agent à chaque ouverture des comptes, jamais un compteur ni une heure : une restauration de l'agent ferait revenir une valeur déjà servie. Il ne change pas tant que l'accès n'a pas cessé ; après une fermeture ou une échéance, il est neuf. Ce n'est jamais celui du tunnel. `ouvert: true` l'exige, `ouvert: false` exige `null` ; toute autre réponse est illisible.

- À la connexion, auth range sur la session l'identifiant lu dans `issueSession`. S'il diffère de celui lu avant l'envoi du second code, la connexion est refusée et se recommence.
- Au renouvellement, y compris d'un jeton rejoué dans le délai de grâce (`REFRESH_GRACE_S`), auth compare celui de la session à celui qu'il vient de lire, et ne réécrit jamais le premier.
- ⛔ Il ne sort pas d'auth : ni jeton d'accès, ni réponse, ni message d'erreur.

⚠ **Livraison : l'agent avant auth.** Un agent d'avant ne rend pas `ouverture` : auth le lit « illisible » et refuse tous les comptes Money Vibes.

**Le juge du gabarit** (`ECOUTE_OUVERTE`) n'admet au port 3404 que l'exécuteur et le catalogue : y ajouter auth nommément, sans l'assouplir. Les deux routes entrent dans la liste fermée de ce port.

## Les textes

Arbitrés par Fable le 2026-12-26, par délégation de l'utilisateur, avec le complément écrit après la relecture de B.

Quatre règles : « tunnel » ne s'écrit nulle part ; « Prospera », jamais « nous » ; une heure de fin porte sa date dès qu'elle ne tombe pas le jour même ; sans nom lisible, « par un administrateur de l'installation ». Durées : 2 heures, prolongation de 2 heures, 8 heures au plus devant soi, sans choix.

| Endroit | Texte |
|---|---|
| Titre de l'écran | « Assistance de Money Vibes » |
| Titres des deux blocs | « Accès à la machine » (le tunnel) / « Connexion à Prospera » (les comptes) |
| Machine, fermé | « Fermé. Money Vibes ne peut pas intervenir à distance sur la machine où Prospera est installé. » |
| Machine, ouvert | « Ouvert jusqu'à 16 h 30 par Afi Mensah. Money Vibes peut intervenir à distance sur la machine où Prospera est installé. » |
| Connexion, fermée | « Fermée. Aucune personne de Money Vibes ne peut se connecter à Prospera ici. » |
| Connexion, ouverte | « Ouverte jusqu'à 16 h 30 par Afi Mensah. Les personnes de Money Vibes qui vous aident peuvent se connecter à Prospera ici. » |
| Avant d'ouvrir la machine | « Money Vibes pourra intervenir à distance sur la machine où Prospera est installé, pendant 2 heures. Chaque passage est noté ici, avec l'heure, la durée et l'identifiant que Money Vibes a donné à la personne. Vous pouvez fermer à tout moment. Le dirigeant sera prévenu par courrier. » |
| Avant d'ouvrir la connexion | « Les personnes de Money Vibes pourront se connecter à Prospera ici pendant 2 heures. Chaque connexion est notée ici, avec le nom de la personne et l'heure. Vous pouvez fermer à tout moment ; une personne déjà connectée garde alors la main 15 minutes au plus. Le dirigeant sera prévenu par courrier. » |
| Avant d'ouvrir, seul à pouvoir être prévenu | « Vous êtes la seule personne que Prospera peut prévenir : personne d'autre ne saura que cet accès est ouvert. » |
| Boutons | « Ouvrir pour 2 heures » / « Prolonger de 2 heures » / « Fermer maintenant » |
| Durée la plus longue atteinte | « L'accès ne peut pas rester ouvert plus de 8 heures devant soi. Vous pourrez le prolonger plus tard. » |
| Connexion fermée ou échue depuis moins de 15 minutes | « Fermée. Plus personne de Money Vibes ne peut se connecter. Une personne déjà connectée peut encore lire ou agir pendant 15 minutes au plus. » Puis le texte « Fermée » ordinaire. Le nombre vient de `JWT_ACCESS_TTL` |
| Journal, un passage par la machine | « Opérateur de Money Vibes n° 4821, de 14 h 42 à 15 h 10. » Sous le journal : « Pour savoir qui porte un identifiant, demandez-le à Money Vibes. » |
| Dirigeant sans le rôle, un accès ouvert | le bouton « Fermer maintenant », et : « Vous pouvez fermer cet accès à tout moment. Pour l'ouvrir ou le prolonger, demandez à un administrateur de l'installation. » |
| Dirigeant sans le rôle, tout fermé | aucun bouton, et : « Seul un administrateur de l'installation peut ouvrir l'accès de Money Vibes. » |
| Sans le droit | « Seul un administrateur de l'installation peut ouvrir l'assistance de Money Vibes. » |
| Dirigeant inconnu | « Prospera ne sait pas qui est le dirigeant. L'avis est parti aux administrateurs de l'installation. » |
| Dirigeant sans compte actif | « Le compte du dirigeant n'est pas actif. L'avis est parti aux administrateurs de l'installation. » |
| Dirigeant inconnu, seul administrateur | « Prospera ne sait pas qui est le dirigeant, et il n'y a pas d'autre administrateur de l'installation. L'avis vous a été envoyé, à vous seul. Nommez un second administrateur de l'installation. » |
| Dirigeant sans compte actif, seul administrateur | « Le compte du dirigeant n'est pas actif, et il n'y a pas d'autre administrateur de l'installation. L'avis vous a été envoyé, à vous seul. Nommez un second administrateur de l'installation. » |
| Personne ne peut le recevoir | « Personne n'a pu être prévenu : aucun administrateur de l'installation n'a d'adresse où écrire. L'accès reste ouvert jusqu'à 16 h 30. » |
| Avis pas parti | « L'avis au dirigeant n'est pas parti. Si vous n'êtes pas le dirigeant, prévenez-le vous-même. L'accès reste ouvert jusqu'à 16 h 30. » |
| Compte Money Vibes refusé, accès fermé | « L'accès de Money Vibes est fermé sur cette installation. Demandez à un administrateur de l'installation de l'ouvrir : Administration, puis Assistance de Money Vibes. » |
| Compte Money Vibes refusé, état illisible | « Prospera n'arrive pas à vérifier si l'accès de Money Vibes est ouvert sur cette installation. Par sécurité, la connexion est refusée. » |
| Session Money Vibes qui ne se renouvelle plus | « L'accès de Money Vibes à cette installation est fermé. Votre session est terminée. » |

**L'avis** ne porte aucun lien, seulement le chemin dans Prospera : un courrier qui demande de cliquer pour fermer un accès est ce qu'un fraudeur imiterait.

| Avis | Texte |
|---|---|
| Objet | « Accès de Money Vibes ouvert sur votre installation Prospera » / « Accès de Money Vibes prolongé sur votre installation Prospera » |
| Machine ouverte | « Afi Mensah a ouvert à Money Vibes l'accès à la machine où Prospera est installé, le 12 janvier 2027 à 14 h 30, jusqu'à 16 h 30. Si vous ne l'attendiez pas, fermez-le dans Prospera : Administration, puis Assistance de Money Vibes. » |
| Connexion ouverte | « Afi Mensah a ouvert aux personnes de Money Vibes la connexion à Prospera sur votre installation, le 12 janvier 2027 à 14 h 30, jusqu'à 16 h 30. Si vous ne l'attendiez pas, fermez-la dans Prospera : Administration, puis Assistance de Money Vibes. » |
| Machine prolongée | « L'accès de Money Vibes à la machine où Prospera est installé a été prolongé jusqu'à 18 h 30. Dernière prolongation : Afi Mensah, le 12 janvier 2027 à 16 h 10. Si vous ne l'attendiez pas, fermez-le dans Prospera : Administration, puis Assistance de Money Vibes. » |
| Connexion prolongée | « La connexion des personnes de Money Vibes à Prospera sur votre installation a été prolongée jusqu'à 18 h 30. Dernière prolongation : Afi Mensah, le 12 janvier 2027 à 16 h 10. Si vous ne l'attendiez pas, fermez-la dans Prospera : Administration, puis Assistance de Money Vibes. » |
| Prolongé, puis fermé avant l'envoi | « … a été prolongé le 12 janvier 2027 à 16 h 10 par Afi Mensah, puis fermé à 16 h 15. Il est fermé. » (« prolongée », « fermée », « Elle » pour la connexion) |

⚠ À vérifier au code : la machine ne porte pas la phrase des 15 minutes parce que 1198 coupe le tunnel des deux côtés à la fermeture. Si ce n'est pas immédiat, le dire de la même façon.

## Hors de cette story

- Le bout Money Vibes du tunnel, et la liste des opérateurs : centrale, STORY-1198.
- L'engagement de Money Vibes sur ce que ses personnes font une fois entrées : au contrat, à un juriste.
- **Le nom de l'opérateur** dans le passage par la machine : l'agent ne reçoit qu'un identifiant. Demande à la centrale, story à part ; le texte devient alors « avec le nom de la personne, l'heure et la durée ».
- **À l'utilisateur** : la première ouverture chez un client attend-elle l'engagement écrit de Money Vibes ?
- **À un juriste** : ce que ces personnes peuvent voir une fois connectées (dossiers des clients du cabinet, secret professionnel). Rien ne s'affiche là-dessus avant sa relecture.
