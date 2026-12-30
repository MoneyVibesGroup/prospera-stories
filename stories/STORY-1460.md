# STORY-1460 : le contrat signé dit le métier du client, et ce métier choisit l'application installée

Status: proposed  <!-- réservée le 2026-12-30 par le groupe B, après la question de STORY-1408, AC-17 -->

**Epic :** EPIC-153 (moteur d'installation) · **Groupe :** B
**Dépôts :** `prospera-plateforme` (licence, contrat de l'agent, `scripts/raccordements.ts`), `centrale-service`, `agent-instance`
**S'appuie sur :** STORY-1374 (qui répond à la racine), STORY-1379 (ordre de naissance), STORY-1382 (licence). **Attendue par :** STORY-1408 (AC-17).

## Le constat

Lu dans le code le 2026-12-30 (plateforme 2afdef0, centrale e4bf70a, agent 46c3da0).

- L'application de métier est lancée si la licence nomme l'un de ses `modules` (`ecransDeMetier`). Pour le cabinet, le seul module
  qui lui soit propre est `missions`.
- Or `missions` est une option : il n'est pas dans le pack du cabinet, et le produit prévoit un cabinet qui ne l'a pas
  (`MISSIONS_NOT_ENTITLED`). Ce cabinet recevrait la coque à la place de son application.
- Le métier n'est pas dans la licence. Il est dans l'ordre de naissance (`vertical`), signé lui aussi, mais émis **après** la
  licence et consommé une seule fois : l'agent ne peut pas s'y fier à chaque démarrage.

## La décision (arbitrage du PO, 2026-12-30)

**Le contrat dit le métier du client ; ce métier, signé dans la licence, choisit l'application.** `missions` reste une option
vendue à part. Ni les prix ni les packs ne changent.

## Critères d'acceptation

1. La licence porte un champ `metier`, facultatif au schéma : le code du métier au catalogue d'auth (`cabinet`, `distributeur`,
   `imf-sfd`, `assurance-cima`…), même forme que `vertical` de l'ordre de naissance. Une licence déjà signée reste lisible.
2. Le raccordement d'un écran de métier dit les métiers qu'il sert (`metiers`, au moins un), et non plus des modules. Un même
   métier servi par deux écrans d'une version : le manifeste est refusé.
3. Un écran de métier est lancé si, et seulement si, la licence porte l'un de ses métiers. Il prend la racine et la coque n'est
   pas lancée. Tout autre métier : la coque. **Aucun module n'entre dans ce choix.**
4. Une licence expirée, gelée ou sous sanction ne change pas l'application installée.
5. La centrale garde le métier au contrat de l'instance et le recopie dans chaque licence. Sans métier, elle ne signe pas :
   « Ce contrat ne dit pas le métier du client. Choisissez "Cabinet d'expertise comptable" ou "Autre métier", puis signez à
   nouveau : ce choix décide de l'application installée chez le client. »
6. `missions` au contrat d'un autre métier que `cabinet` : la centrale ne signe pas. « Le module Missions n'est vendu qu'aux
   cabinets d'expertise comptable. Retirez-le du contrat, ou corrigez le métier du client. »
7. L'ordre de naissance reprend le métier du contrat. Un `vertical` différent est refusé à la préparation **et** à l'approbation.
8. Une fois une licence signée avec un métier, un autre métier est refusé : une installation ne change pas d'application dans
   la 1.0.
9. L'agent qui ne connaît pas `metier` refuserait la licence entière : la centrale ne l'écrit qu'à un agent qui sait le lire, et
   une version qui porte un écran de métier exige cet agent.
10. `refusDesEcrans` et `DEUX_ECRANS_DE_METIER` (STORY-1374) disparaissent là où un seul métier les rend impossibles ; ce qui
    reste utile est dit dans la PR.
11. Prouvé sur une installation d'essai : un cabinet **sans** `missions` ouvre l'application du cabinet ; un distributeur ouvre
    la coque.

## Ce qui ne change pas

- Un module fermé reste fermé dans l'application du cabinet : le métier choisit l'écran, il n'ouvre aucun droit.
- La console choisit le métier au contrat : son écran et le libellé des autres métiers suivent le contrat de la centrale.

## Place

Avant la première installation chez un client, après la fusion de STORY-1374. Aucune licence n'est signée pour un client à ce
jour : rien n'est à migrer.
