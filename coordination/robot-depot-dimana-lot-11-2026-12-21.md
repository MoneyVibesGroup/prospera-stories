# Le robot de dépôt sur dimana, au lot 11 — note de décision (2026-12-21)

## La décision de l'utilisateur (21/12)

- Le **dépôt automatisé** sur les portails sans API **entre dans la 1.0**. Il sort de la liste « hors 1.0 » du plan
  `PLAN-LOT-9-2026-12-08.md` (rempart 1 : « dépôt réel »).
- Il prend la forme d'un **agent IA qui pilote un navigateur**, un peu comme Claude dans Chrome. Ce navigateur tourne
  **uniquement sur le serveur**, jamais sur le poste du cabinet.
- **On commence par dimana** (déclarations d'impôts, OTR). L'utilisateur fournit les accès.
- **Il est placé au lot 11**, après tout le reste de la 1.0 (lots 9 et 10). Quand le lot 11 commence, on sait que tout
  le reste est fini. GUDEF (liasse) et la CNSS (DRC, dont l'AMU) viennent après dimana, avec le même mécanisme.

## Ce qui existe déjà (lot 7 de D, `prospera-fiscal-service`)

| Story | Ce qu'elle a posé |
|---|---|
| STORY-560 | le coffre des identifiants de portail, adossé au mandat écrit du client |
| STORY-561 | le connecteur déclaré par pays (bloc `automatisation` du paquet pays) ; repli sur le dépôt assisté ; arrêt et passation à l'humain au MFA ; détection de dérive ; conditions d'utilisation affichées et acceptées |
| STORY-562 | la récupération de l'accusé |

## Ce qui manque

1. **Le moteur qui pilote vraiment le navigateur** : au 21/12, aucune dépendance de pilotage de navigateur (Playwright
   ou équivalent) dans `fiscal-service`.
2. **Le parcours dimana**, déclaré dans le paquet Togo : adresses, écrans, champs, marqueurs d'acceptation et de rejet.
   Il s'écrit à partir d'un relevé du vrai portail, fait **en lecture seule** : aucun formulaire validé, arrêt avant
   chaque bouton de dépôt.
3. **L'agent IA** : il écrit le parcours à partir des écrans relevés et retrouve son chemin quand le portail change.
   Le choix du modèle se fait à la planification du lot 11 (voir plus bas).

## Les règles à tenir

- **Le cabinet garde l'acte de dépôt** (règle « l'IA ne valide ni ne dépose rien », STORY-1247) : le comptable valide
  la déclaration dans Prospera ; l'agent remplit le portail avec ces seules valeurs ; il montre la capture de l'écran
  final ; le comptable donne le dernier « Déposer » ; l'agent récupère l'accusé.
- **Aucun identifiant** dans une conversation, un dépôt de code, un journal ou une fiche : seulement dans le coffre de
  STORY-560, lié au mandat.
- **Le MFA n'est jamais contourné** (STORY-561).
- **Le repli sur le dépôt assisté reste toujours possible** : un portail qui change ne bloque jamais une échéance.

## Le modèle de l'agent : à trancher au lot 11

- Un **parcours enregistré** (clics et champs déclarés) s'exécute **sans modèle de langage** : il tourne sur le serveur
  actuel.
- L'**agent** (écrire ou réparer le parcours) demande un modèle qui **voit la page**. `qwen3:8b` est un modèle de texte
  seul ; et sur le serveur actuel, sans carte graphique (≈ 3 Go libres), un modèle de vision de 7-8 Md prend plusieurs
  minutes par page (note `socle-documents-et-lots-2026-12-17.md`).
- Pistes : `qwen3-vl:8b` ou UI-TARS en local, **avec une carte graphique** ; ou un modèle hébergé plus fort, ce qui fait
  sortir des écrans fiscaux du serveur (à décider avec la règle « santé hors instance » de STORY-1247).

## Pour la planification du lot 11

Aucun numéro de story n'est réservé par cette note. Les stories se numérotent à la planification du lot 11 : moteur de
pilotage, relevé et parcours dimana, agent, recette sur un vrai dépôt dimana (avec l'accord de l'utilisateur), puis
GUDEF et la DRC de la CNSS. Le verdict de la 1.0 vient après le lot 11.
