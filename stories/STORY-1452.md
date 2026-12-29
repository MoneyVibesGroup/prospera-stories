# STORY-1452 : ne pas relancer un client dont le règlement est déjà en comptabilité

Status: proposed — fiche écrite le 2026-12-29 par A à la demande de C ; à relire par D (`ventes-service`) et C (comptabilité).

**Nature :** défaut trouvé en répondant à C sur STORY-1439 (AC-13) ; il existe déjà avec un seul exercice ouvert. **Complexité :** moyenne.
**Dépôts :** `prospera-ventes-service` (D) et `prospera-comptabilite-service` (le fait à publier). Écran : si la vue change, A.
**Origine :** STORY-1188 (relances), STORY-1189 (D-1189-6, Q-D-55 : les paiements saisis ne publient aucun fait).

---

## L’état réel (lu sur `origin/dev` le 29/12/2026, rien exécuté)

- `ventes-service`, `src/modules/facturation/pme/relances/` : le reste dû d’une facture = TTC − `payeMineur`, et `payeMineur` n’augmente que par
  `POST …/factures/{factureId}/paiements`, saisi par le dirigeant. La liste des impayés et le planificateur des relances n’utilisent que ce reste.
- La facture émise arrive bien en comptabilité (`facturation.facture.emise@1`) et l’écriture garde son `factureId` (`FaitSource`).
- Dans l’autre sens, rien : la comptabilité ne publie aucun fait de règlement ou de lettrage, et `ventes` n’en lit aucun.
- **Conséquence :** le cabinet passe le règlement (relevé bancaire, caisse), le lettre avec la facture, et le client reçoit quand même les relances
  automatiques par SMS et e-mail pour une facture qu’il a payée.
- L’inverse existe aussi : un paiement saisi dans `ventes` n’arrive pas en comptabilité. Il est décidé ainsi (D-1189-6) et reste **hors de cette story**.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Quand un règlement **lettré avec la facture** la solde en comptabilité, plus aucune relance ne part, et la facture quitte la liste des impayés |
| AC-2 | Un règlement partiel lettré avec la facture baisse le reste dû montré et relancé ; le reste demeure relançable |
| AC-3 | Un crédit au compte du client sans lien avec la facture (acompte, règlement non lettré) ne change rien : il ne fait jamais taire une vraie relance |
| AC-4 | Le même règlement saisi des deux côtés n’est **jamais compté deux fois** : le reste dû n’est pas faussé et ne devient pas négatif |
| AC-5 | Délettrage ou contre-passation du règlement : le reste dû revient, et les relances reprennent à l’étape du calendrier en cours, sans rattraper celles qui sont passées |
| AC-6 | Le fait porte l’organisation, le dossier et le `factureId`. Un fait d’une autre organisation, d’un autre dossier, d’une facture inconnue ou d’un montant illisible ne change rien et se trace |
| AC-7 | Rejeu ou désordre des messages : même résultat, l’état le plus récent l’emporte |
| AC-8 | Une PME sans comptabilité dans Prospera ne voit aucun changement |
| AC-9 | L’écran du dirigeant dit d’où vient le règlement (« Noté par votre comptable » ou « Saisi par vous ») ; textes à arbitrer |
| AC-10 | Les règlements lettrés **avant** la livraison sont repris une fois, sans envoyer aucun message |

## Proposition (à trancher par D et C avant le code)

- La comptabilité publie, par sa boîte d’envoi et dans la transaction du lettrage, l’**état** du règlement d’une facture née d’un fait de vente :
  total lettré avec elle, date, version croissante. Un état complet, pas une hausse : rejeu et désordre sont alors sans danger (AC-7).
- `ventes` garde ce total **à part** de `payeMineur`, sans jamais les additionner. Règle proposée pour AC-4 : payé = le plus grand des deux.
  ⚠ Limite : deux règlements partiels réellement différents, un de chaque côté, seraient sous-comptés, donc le client serait relancé pour trop.
  D et C doivent choisir : l’accepter, ou rapprocher les deux règlements (date, montant, référence).
- Le contrôle se refait **au moment de l’envoi**, pas seulement quand la relance est programmée.

## Hors de la story

- Publier vers la comptabilité les paiements saisis dans `ventes` (Q-D-55).
- Le module recouvrement, mis de côté.
