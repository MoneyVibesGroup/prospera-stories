# STORY-1452 : ne pas relancer un client dont le règlement est déjà en comptabilité

Status: code (poste 2, 2026-12-31, partie serveur : comptabilité #101, ventes #37, non fusionnées) — fiche écrite le 2026-12-29 par A à la demande de C ; **relue par C** (comptabilité) le même jour, à relire par D (`ventes-service`).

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

## Relecture de C, côté comptabilité (29/12/2026, code lu sur la branche de STORY-1439, rien exécuté)

La proposition tient : un état complet, publié dans la transaction du lettrage. Cinq points à ajouter.

1. **Le changement d'année perd la facture.** La clôture reporte chaque facture non soldée dans l'exercice suivant par une ligne d'à-nouveaux
   qui garde le numéro de la pièce, mais pas le `factureId` (`src/cloture/a-nouveaux.ts`). Un règlement lettré en 2027 avec une facture de 2026
   ne la retrouverait donc pas. La ligne d'à-nouveaux portera le `factureId`, et l'état publié additionnera les exercices.
2. **Avant la clôture, le lettrage attend.** Avec deux exercices ouverts (STORY-1439), un règlement de janvier 2027 ne se lettre avec une facture
   de 2026 qu'une fois 2026 clos, souvent en avril. Sans autre règle, le client serait relancé pendant ces mois. L'état compte donc aussi le
   règlement **rattaché à la facture** en attente de lettrage (AC-13 de STORY-1439), et le dit : `LETTRE` ou `RATTACHE`. Jamais les deux pour
   le même règlement.
3. **La version** ne peut pas venir du verrou du lettrage, qui est propre à un exercice. Un compteur par facture, avancé dans la même
   transaction, la donne. Clé du message : `factureId`.
4. **Trois gestes publient** : lettrer, accepter une proposition de lettrage (même fonction), délettrer. La contre-passation d'une ligne lettrée
   est déjà refusée : il faut délettrer d'abord, donc l'AC-5 n'a pas de cas à part. Un écart soldé avec le lettrage compte comme réglé : la
   facture ne doit plus rien.
5. **Un avoir lettré n'est pas un paiement.** L'état donne le total réglé et, à part, la part des avoirs. Les PME n'émettent pas encore d'avoir
   dans `ventes` ; le jour où elles le feront, il ne sera pas déduit deux fois.

**AC-4, avis de C.** « Le plus grand des deux » seul relancerait pour trop un client qui a fait deux règlements partiels. Proposition :
- l'état publié donne la liste des règlements (montant, date, référence), pas seulement leur total ;
- `ventes` rapproche ceux qui ont le même montant et une date ou une référence concordante, et garde les autres à part ;
- tant qu'il reste des règlements non rapprochés **des deux côtés**, le reste dû est douteux : les relances automatiques de cette facture
  s'arrêtent, et le dirigeant confirme ce qui reste. Aucun message ne part sur un montant incertain.

**AC-10 peut tomber** : aucun client n'a encore utilisé les services, il n'y a rien à reprendre. À livrer avant le premier client.

**Partage :** C écrit la partie comptabilité après STORY-1439 (pas 1 et 2), dont dépendent les points 1 et 2 ; D écrit `ventes` ensuite.

## Comment (poste 2, 2026-12-31, partie serveur)

Comptabilité : branche `MNV-1452`, posée sur `MNV-1469`. `ventes-service` : branche `MNV-1452`, posée sur `dev`. **AC-4 : avis de C retenu par l'utilisateur** (31/12).

### Le fait `comptabilite.reglement-de-facture.change` v1

L'état complet du règlement d'une facture née de `facturation.facture.emise@1`, écrit dans la transaction du geste. Clé `<organisationId>:<factureId>`.

| Champ | Sens |
|---|---|
| `organisationId`, `dossierId`, `factureId`, `numero`, `devise` | la facture, telle que `ventes` l'a émise |
| `version` | un compteur par facture ; le plus grand l'emporte |
| `regleMineur`, `dontAvoirsMineur` | le total réglé, et la part des avoirs |
| `reglements[]` | `reglementId`, `etat` (`LETTRE`, `RATTACHE`), `nature` (`PAIEMENT`, `AVOIR`, `ECART`), `montantMineur`, `date`, `reference` |

Il part au lettrage, à l'acceptation d'une proposition, au délettrage, et quand un règlement rattaché se valide ou se contre-passe. Rien ne part si l'état n'a pas changé.

### `ventes-service`

Les règlements du comptable sont gardés à part de `payeMineur`. Le réglé retenu vient d'un rapprochement : même montant, et même référence ou sept jours d'écart au plus.
S'il reste des règlements non rapprochés **des deux côtés**, le reste dû est à confirmer : aucune relance ne part, automatique ou à la main, et le dirigeant répond.

| Route | Ce qui change |
|---|---|
| `POST …/factures/{factureId}/reglements/confirmation` | neuve : `{ situation, reponse: LE_MEME \| DEUX_REGLEMENTS }` ; une situation dépassée répond 409 |
| vues de la facture et des impayés | `payeMineur`, `resteDuMineur` et `statutDeReglement` tiennent compte du comptable ; `reglementAConfirmer` dit la question à poser |
| liste des paiements | les règlements notés par le comptable, à part (AC-9) |

### Décisions

- **D-1452-1 :** un règlement est **rattaché** s'il est validé dans un exercice postérieur à celui de la facture, au même client, et cite son numéro en référence.
  Dans le même exercice, il doit être lettré : rien ne l'empêche. Le rattachement attendu par AC-13 de STORY-1439 n'existait pas dans le code.
- **D-1452-2 :** la ligne d'à-nouveaux garde le fait dont elle vient (`faitDOrigine` : facture ou avoir), pas seulement le `factureId`.
- **D-1452-3 :** un lettrage de plusieurs factures répartit les règlements dans l'ordre des lignes.
- **D-1452-4 :** AC-10 tombe (aucun client n'a encore utilisé les services).
- **D-1452-5 :** pendant le doute, les étapes du calendrier sont sautées avec leur motif et ne se rattrapent pas.

## Livraison (poste 2, 2026-12-31)

| PR | Base | Rôle |
|---|---|---|
| comptabilité #101 | `dev`, posée sur #100 (STORY-1469) | publie le règlement de chaque facture émise |
| ventes #37 | `dev` | le lit, rapproche, fait taire les relances, pose la question |

L'ordre entre les deux est libre : `ventes` ne change rien tant que rien n'est publié.

**Prouvé ici.** Comptabilité : 2 997 essais unitaires, 13 essais de bout en bout sur un vrai MongoDB (Kafka simulé en mémoire), dont un délettrage en 2026
pendant une validation en 2027, et 202 essais voisins. Ventes : 1 227 unitaires, 5 essais HTTP neufs sur un vrai MongoDB et 76 voisins. Un rouge à
`relances-pme-http` (« l'index sert chaque page »), le même sur `dev` : le MongoDB de ce poste choisit un autre index.

**À savoir.**
- **D-1452-6 :** une facture contre-passée puis lettrée compte comme un avoir (`nature: AVOIR`) : elle se tait, sans être dite payée par le client.
- Une réponse du dirigeant se corrige en répondant de nouveau ; si un règlement change ensuite, la question revient.
- Un à-nouveau écrit avant cette version ne garde pas sa facture : ses règlements lettrés dans l'exercice suivant ne partent pas vers `ventes`.
- Pendant le doute, la page publique du client montre le reste dû le plus élevé des deux ; aucun message ne part.

**Contrat, pour l'écran (A).**
- Facture et ligne d'impayé : `reglementAConfirmer`, `null` ou `{ situation, saisis[], duComptable[], resteDuSiLeMemeMineur, resteDuSiDeuxMineur }` ;
  chaque règlement : `{ id, montantMineur, le, reference }`.
- Liste des paiements : en plus de `paiements`, `reglementsDuComptable[]` (`paiementId` rempli : le même règlement, déjà saisi par le dirigeant),
  `reglementAConfirmer`, `confirmation` (`reponse`, `par`, `le`).
- Réponse : `POST …/factures/{factureId}/reglements/confirmation`. Refus : `CONFIRMATION_INVALIDE` (400), `REGLEMENTS_CHANGES` (409, avec la question du jour).
- Relancer à la main : `REGLEMENT_A_CONFIRMER` (409). Une étape sautée peut porter ce même motif.

**Reste au poste 1.** Un essai sous Docker et vrai Kafka entre les deux services : lettrer, voir la relance se taire. Ajouter le fait aux manifestes
(`publie` de `comptabilite`, `consomme` de `facturation`), dans les services et ici ensemble. Déclarer `KAFKA_REGLEMENTS_DU_COMPTABLE_GROUP_ID` (facultative)
dans les raccordements de `prospera-plateforme`. **C** relit la comptabilité, **D** relit `ventes`, **A** arbitre les textes et l'écran.
