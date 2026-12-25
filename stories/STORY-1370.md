# STORY-1370 : une réponse de renouvellement perdue ne ferme plus la session

Status: code. Fiche écrite le 2026-12-25 par A en relais, **après le code**, d'après l'arbitrage du 2026-12-25, le contrat accepté par B et ce qui est livré. Code approuvé par B (auth #102, front #199, console #70). Rien n'est fusionné.

**Complexité :** moyenne dans `auth-service`, petite dans les deux écrans.

**Épic :** EPIC-002. **Dépôts :** `auth-service`, `prospera-frontend-expert-comptable`, `frontend-admin-panel`, puis une ligne dans `prospera-plateforme`.
**Livré dans :** auth #101, reprise dans la chaîne auth #102 ; front #199, console #70. **Exigée avant la 1.0**, avec STORY-1372.
**Aucune migration.** Aucun évènement ne change. Un paramètre facultatif s'ajoute au contrat public (AC-9).

---

## Pourquoi

Une session gardait l'empreinte d'**un seul** jeton de renouvellement. À chaque renouvellement, un jeton neuf remplaçait l'ancien. Si la réponse se perdait en route (téléphone qui change de réseau, coupure), le navigateur revenait avec l'ancien jeton ; auth y voyait un vol et fermait la session d'une personne honnête, au milieu de son travail.

Deux renouvellements en même temps s'écrasaient aussi l'un l'autre : chacun recevait un jeton, un seul marchait.

## Ce qui doit être vrai à la fin

### Le délai

| # | Critère d'acceptation | Preuve |
|:--:|---|---|
| AC-1 | Le jeton remplacé reste admis **120 secondes** après la rotation. La reprise donne un jeton neuf, qui remplace celui dont la réponse s'est perdue. La réponse peut se perdre plusieurs fois | même jeton à 119 s : accepté ; à 121 s : 401, session fermée (`REJEU_DETECTE`) |
| AC-2 | Le délai se compte depuis la rotation et **ne s'allonge jamais** : une reprise ne le déplace pas | `graceJusquau` identique avant et après la reprise |
| AC-3 | **Tout autre jeton** ferme la session, comme avant : un successeur remplacé qui revient, un jeton plus ancien, un délai dépassé, un jeton sans `sid` (d'avant STORY-126) | un essai par cas |
| AC-4 | Tous les contrôles restent joués à la reprise : session fermée ou expirée, compte suspendu, second facteur exigé par le cabinet | un essai par cas |
| AC-5 | Deux renouvellements simultanés du même jeton passent tous les deux. Chaque écriture exige le jeton présenté : aucune n'en écrase une autre. Celui qui perd relit **une seule fois**, avec tous les contrôles ; encore rien : 401, **sans** fermer la session | mémoire et vrai MongoDB, 2 puis 8 appels |
| AC-6 | Une session fermée entre la lecture et l'écriture n'est jamais rouverte | « fermer cet appareil » glissé entre les deux : 401, empreinte inchangée |
| AC-7 | `REFRESH_GRACE_S` règle le délai : entier de 0 à 300, 120 par défaut. Hors bornes **ou vide**, le service refuse de démarrer. À 0, aucun jeton remplacé n'est admis, même par un délai ouvert avant | essais de configuration ; délai à 0 |

### La déconnexion

L'écran se déconnecte en deux temps : il renouvelle le jeton du cookie pour obtenir un jeton d'accès, puis ferme la session. Avec le délai, une fermeture qui échoue aurait laissé l'ancien jeton admis 120 secondes.

| # | Critère d'acceptation | Preuve |
|:--:|---|---|
| AC-8 | **Une déconnexion ne laisse jamais d'ancien jeton valable**, même si la fermeture échoue, si sa réponse se perd ou si elle est rejouée. Le jeton d'un renouvellement précédent, encore dans son délai, est effacé aussi. Un renouvellement normal garde ses 120 s | un essai par cas, dont deux appels en même temps sur un vrai MongoDB |
| AC-9 | L'écran le demande par `POST /auth/refresh?deconnexion=true`. C'est un paramètre d'adresse et non un champ du corps : une version d'auth qui ne le connaît pas l'ignore, alors qu'elle refuserait un champ inconnu (400). Présent et autre que « false », il vaut oui | essais du contrôleur ; essais des trois routes de déconnexion des écrans |
| AC-10 | Fermer une session **efface** le jeton gardé : se déconnecter, fermer cet appareil, fermer tous les autres, changer ou réinitialiser le mot de passe, suspendre un compte. Le motif de la fermeture reste, un rejeu ne le remplace pas | un essai par geste |

### Le journal

| # | Critère d'acceptation | Preuve |
|:--:|---|---|
| AC-11 | Une ligne d'avertissement par reprise : compte, session, secondes depuis la rotation, rang de la reprise, même adresse, même navigateur. **Jamais** un jeton, une empreinte, une adresse ni un navigateur | valeurs témoins cherchées dans tout ce qui est écrit |
| AC-12 | Les deux écrans transmettent le navigateur au renouvellement et à la déconnexion. L'adresse et le navigateur ne décident de rien | essais des routes |

## Décisions

| Décision | Qui, quand |
|---|---|
| 120 secondes, et non 60 : les nouveaux essais de l'écran tombent à 1, 3, 8, 18, 38, 78 et 138 s ; 120 s en couvre six sur sept | arbitrage du 2026-12-25 |
| Ne pas exiger la même adresse ni le même navigateur : l'adresse change justement quand le réseau change, et un navigateur se copie | arbitrage du 2026-12-25 |
| Aucun plafond de reprises, aucun e-mail, aucune ligne au journal du cabinet | arbitrage du 2026-12-25 |
| Celui qui perd une course relit une fois, au lieu de recevoir 401 : sinon l'écran efface le cookie commun et tous les onglets sortent | contrat, accord de B le 2026-12-25 |
| Aucun ancien jeton après une déconnexion | accord de B le 2026-12-25 |

**Risque accepté** (arbitrage) : un voleur qui rejoue l'ancien jeton dans les 120 s obtient une session de 15 minutes au plus. Au renouvellement suivant de la personne, son jeton remplacé ferme la session, et le voleur est dehors.

## Limite connue : deux onglets

Deux onglets renouvellent ensemble avec le même jeton, et la réponse du premier arrive en **dernier**. Les deux sont servis, mais le navigateur garde un jeton déjà remplacé : la session se ferme au renouvellement suivant, et la personne se reconnecte. C'est rare, et mieux qu'avant, où la session pouvait se fermer tout de suite. Le verrou commun aux onglets l'évite, quand le navigateur l'offre (en HTTPS).

## Écarts entre le contrat et le code

1. **Délai à 0.** Le contrat disait « exactement le comportement actuel ». Une seule différence : de deux renouvellements **simultanés** du même jeton, un seul passe ; l'autre reçoit 401 et la session reste ouverte. Avant, les deux recevaient un jeton, et l'un des deux était déjà mort.
2. **Réglage vide.** Le contrat ne parlait que des valeurs hors bornes. Une variable présente mais vide aurait valu 0, donc coupé le délai sans le dire : le service refuse de démarrer. Variable absente : 120.
3. **Journal, « inconnu ».** L'arbitrage prévoyait oui ou non. Quand l'adresse ou le navigateur manque d'un côté, la ligne dit « inconnu » : « non » aurait été faux.
4. **Contrat public.** Le contrat disait qu'il ne changeait pas. Il gagne `deconnexion`, facultatif, ajouté après coup avec l'accord de B (AC-9).
5. **Le verrou commun aux onglets** (`navigator.locks`), prévu avec cette story, est livré à part, dans les PR des écrans qui gardent la session quand auth est en panne. Ce qui reste sans lui : voir « Limite connue ».
6. **L'adresse est peu sûre** : derrière un écran, auth voit celle de son serveur. La ligne de journal le dit.

## Repères

- Quatre champs neufs sur `sessions`, `null` par défaut : `empreintePrecedente` (index partiel), `tourneeLe`, `graceJusquau`, `reprises`. Une session d'avant n'a de délai qu'après sa prochaine rotation.
- **Mot de passe changé pendant le délai** (STORY-1372) : le jeton gardé et ses successeurs sont refusés, et une reprise en cours ne rouvre rien. Les essais croisés sont écrits dans la chaîne qui réunit les deux stories, en mémoire et sur un vrai MongoDB.
- Pendant une mise à jour, une ancienne version d'auth peut fermer une session sans effacer le jeton gardé : la reprise vérifie donc toujours aussi que la session est ouverte.

## À la livraison

1. **D'abord le modèle d'e-mail `alerte-changement-email-echec`**, écrit par D, sur `dev` de `prospera-notification-service`, **avant** auth #102 : la chaîne porte aussi STORY-1321, qui l'emploie pour prévenir les opérateurs.
2. **Les écrans (front #199, console #70) avant l'image d'auth, ou avec elle. JAMAIS après** : un écran d'avant n'envoie pas `deconnexion`, et une déconnexion dont la fermeture échoue laisserait l'ancien jeton admis 120 secondes. Dans l'autre sens, rien à craindre : une auth d'avant ignore ce paramètre.
3. Dans `prospera-plateforme`, avec l'image d'auth qui porte ce code : `raccordements/auth.json`, premier bloc de `omises`, ajouter `"REFRESH_GRACE_S"` entre `"PASSWORD_RESET_TTL"` et `"THROTTLE_LIMIT"`, et mettre `lu.commit` au commit d'auth publié. Sinon la publication refuse l'image (`VARIABLE_NON_DECLAREE`).

## Reste ouvert

- **Console** : quand un renouvellement normal montre que la personne n'a plus le droit d'entrer, la console ferme la session par `/auth/logout`. Si cette fermeture échoue, l'ancien jeton reste admis jusqu'à 120 s. Auth joue ses contrôles à chaque reprise ; la console, elle, refuse encore l'entrée.
- Preuves : à l'écriture de cette fiche, seuls les essais légers ont été joués. Types, suite entière, e2e, mutations et vrai MongoDB attendent le lot de la chaîne.
