# STORY-1351 : Signer un abonnement n'est pas consentir

Status: in-progress — correction exigée dans la 1.0 ; code écrit par le groupe A en relais, pour le groupe B, le 2026-12-24.

**Ancien numéro :** annoncée d'abord sous un autre numéro, pris sur `main` par les sinistres. Les branches de code et leurs premiers
commits le portent encore.

**Épic :** EPIC-157 (consentements) · FR-27 · AD-13, AD-17 du moteur · **Points :** 2
**Dépôts :** `prospera-plateforme` (contrat), `agent-instance` (code). **Dépend de :** 1199 (livrée), 1255 et 1274 (PR en brouillon).
**PR (brouillon) :** plateforme #79, agent #21. **Source :** arbitrage de STORY-1275, point 4 (Fable, par délégation de l'utilisateur, 24/12) : une case à part, jamais cochée
d'avance, hors de la signature ; signer n'écrit aucune ligne ; refuser ne change ni le prix ni le service.

## Le défaut

1. Quand un cabinet signait son abonnement, l'agent de la plateforme écrivait au registre un consentement par clause du contrat,
   daté du jour et au nom du signataire. Personne n'avait rien accepté à part.
2. Chaque nouveau contrat réécrivait ces lignes : un accord que le dirigeant avait retiré revenait tout seul.

STORY-1199 le demandait (critère 6, D-1199-10), sur une décision du PO du 10/11. L'arbitrage du 24/12 la remplace.
Aucun client réel n'utilise la plateforme : aucune donnée à migrer.

## Critères d'acceptation

1. **Étant donné** un contrat signé portant les quatre finalités, **quand** l'agent le reçoit, **alors** il enregistre le DG et les
   clauses, et le registre ne porte **aucune ligne**. `CONTRAT_SIGNE_RECU` est journalisé, jamais `CONSENTEMENT_DONNE`.
2. **Quand** le DG dépose ensuite `CONSENTEMENT_DONNER`, **alors** la ligne s'écrit. Une autre personne : `CONSENTEMENT_RESERVE_AU_DG`.
   Une finalité sans clause : `CLAUSE_ABSENTE`.
3. **Étant donné** un accord retiré, **quand** un nouveau contrat est signé, **alors** il reste retiré.
4. **Étant donné** un accord en vigueur, **quand** un nouveau contrat est signé, **alors** la ligne ne change pas : ni son niveau, ni sa
   date, ni son auteur, ni ses références.
5. Le contrat publié dit que le niveau est le plafond de la clause, jamais un accord.

## Contrat

- `consentements.json` : `plateforme.regleDuNiveau` et deux descriptions réécrites. `plateforme.niveau` reste 3. Aucun schéma, code,
  refus ni événement ne change. Étiquette à poser par B : la suivante de `contrats-agent-v1.15`.
- Le fait `paiement.abonnement.contrat.signe@1` ne change pas.

## Décisions

- **D-1351-1** — Le registre avance toujours d'un rang à la signature : il porte le DG enregistré, qui peut avoir changé.
- **D-1351-2** — Un accord en vigueur reste, même si le nouveau contrat ne reprend plus sa clause ou nomme un autre DG. Le nouveau DG
  peut le retirer. *Tranché par B le 24/12 : l'arrêt d'un accord dont la clause a disparu se fera avec STORY-1275 ; un changement de DG ne coupe
  pas l'accord.*
- **D-1351-3** — `agent-0.17.0` ne change pas : cette version n'est pas encore fusionnée (PR agent #19).

## Ce qui change pour les autres

| Qui | Effet |
|---|---|
| Repères de secteur (1255) | Il faut maintenant l'accord du DG du cabinet, en plus de celui de l'entreprise. `CLAUSE_DU_CABINET_ABSENTE` couvre aussi « clause signée, accord non donné ». Rien ne sortait : le texte est provisoire. Ses essais comptaient sur la signature : corrigés. |
| Exports (1201, 1202) | Le code ne change pas. Sans accord du DG, un lot déposé est supprimé (`LOT_SANS_CONSENTEMENT`). Aucun module n'en dépose encore. Leurs essais donnaient déjà l'accord par commande. |
| Sur site | Rien : les clauses viennent de l'état voulu, qui n'a jamais écrit de ligne. |
| `centrale-service` | Aucun code. Copie du contrat à reprendre à la prochaine étiquette. |
| `prospera-paiement-service` | Aucun code. Un commentaire et une description d'API disent encore que la signature alimente le registre : à corriger dans la prochaine PR de ce dépôt. |
| Écran | Aucun écran ne dépose `CONSENTEMENT_DONNER`. Il viendra avec celui de STORY-1275, après la 1.0. |

## Essais

- Agent : zéro ligne pour les quatre finalités ; le DG consent ensuite, sous le plafond ; retrait puis nouvelle signature ; accord en
  vigueur puis nouvelle signature, clause reprise ou non ; repères fermés quand seules les clauses sont signées.
- Neuf mutants : deux refont le défaut du critère 1, quatre celui des critères 3 et 4, trois le DG, le plafond et le journal.
- Plateforme : la règle du niveau, et le contrat régénéré à l'identique.
