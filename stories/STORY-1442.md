# STORY-1442 : Remplacer le NIF d'une personne redevable

Status: in-progress (groupe A) — service écrit le 2026-12-29, avec STORY-1450 et dans la même PR ; écran ensuite. Fiche écrite le même
jour, d'après l'arbitrage sur le NIF d'une personne physique.

**Dépôts :** `fiscal-service` (route), `prospera-frontend-expert-comptable` (bouton dans FE-113). **Complexité :** petite.
**Suite de :** STORY-563 (redevables), AD-21 (règle du 29/12/2026).

---

## L'état réel (lu dans le code le 29/12/2026)

- Le contrôleur des redevables a trois routes : lister, constituer, attester le mandat. Aucune ne change un NIF.
- Un NIF mal saisi ne se corrige donc pas, et le même dossier refuse une seconde personne au même NIF. Recréer la personne laisse l'ancienne, avec ses obligations.
- Une réponse ne montre que la fin du NIF : le cabinet peut voir l'erreur, pas la réparer.
- Le NIF est relu au moment où il sert : dépôt par le portail, ordre de règlement, rapprochement d'une quittance.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `POST /redevables/{id}/identifiant-fiscal` reçoit le nouveau NIF et un motif. La réponse montre la fin du nouveau NIF, jamais le numéro entier |
| AC-2 | Droit demandé : `valider`. Le droit `preparer` seul est refusé (403) |
| AC-3 | Refusé, en le disant, sans citer de numéro : le NIF de l'entreprise, le NIF d'une autre personne du dossier, un NIF identique à l'actuel, le redevable `entreprise` (son NIF est celui du dossier), un dossier archivé |
| AC-4 | **Mandat déjà attesté : il reste.** Il vise la personne, pas son numéro, et l'écran le rappelle avant d'enregistrer : « Vous corrigez le numéro de la même personne. Pour une autre personne, ajoutez un redevable. » |
| AC-5 | **Déclarations déjà déposées : rien n'y change**, ni leur preuve de dépôt, ni un règlement déjà rapproché. S'il en existe, le service en rend le nombre et l'écran le dit : « 2 déclarations ont été déposées avant ce changement. Vérifiez sous quel NIF auprès de l'administration. » |
| AC-6 | Un dépôt par le portail en cours pour cette personne : refusé tant qu'il n'est pas fini. Le même parcours ne doit pas partir sous un NIF et finir sous un autre |
| AC-7 | Un ordre de règlement produit après le changement porte le nouveau NIF. Un ordre déjà remis ne se rattrape pas : l'écran invite à en produire un neuf si une échéance reste à payer |
| AC-8 | **Journal** : qui, quand, quel redevable, le motif. Ni l'ancien NIF, ni le nouveau, ni leur fin, ni une empreinte (un numéro court se retrouve par essais). Le motif est refusé s'il contient l'un des deux numéros |
| AC-9 | Deux changements en même temps : un seul passe, l'autre est refusé et relit |
| AC-10 | À l'écran, le NIF se saisit deux fois. Différents : « Les deux saisies ne sont pas identiques. Rien n'a été enregistré. » Le service, lui, n'en reçoit qu'un |

## Choix faits par A

- **Droit `valider`, pas `preparer`** : c'est le droit qui atteste le mandat, et ce numéro part chez le receveur.
- **L'ancien NIF n'est pas gardé** : le conserver ferait un second endroit où il se lit. Contrepartie : Prospera ne peut pas dire sous quel numéro un ancien dépôt est parti. La preuve de dépôt, elle, le porte.

## À vérifier en écrivant

- Ce que garde un règlement déjà rapproché : l'imputation lue sur la quittance porte un NIF. Le contrôle ne doit pas être rejoué contre le nouveau.
- L'unicité du NIF dans le dossier tient par un index : le refus doit venir aussi de la base, sur une vraie base (passage MongoDB).

## Tranché en écrivant le service (29/12/2026)

- **Une lecture avant le geste** : `GET /redevables/{id}/effets-identifiant-fiscal` rend le nombre de déclarations déposées, celles dont
  aucun paiement n'est noté, et si un dépôt par le portail est en cours. Rien n'est écrit.
- **À régler (AC-7)** : une déclaration déposée avant Prospera, ou d'un montant nul, n'y compte pas : aucun ordre de règlement n'en est sorti.
- **AC-6, un dépôt en cours** : un parcours qui tourne encore, ou demandé depuis moins de dix minutes. Un parcours interrompu ne bloque plus.
  Le contrôle se refait dans la transaction du changement.
- **AC-8** : le motif est refusé même si le numéro y est coupé par des espaces, des points ou des tirets.
- **AC-9** : la demande porte `revisionAttendue`, la révision lue à l'écran.
- **Un NIF qui ne diffère que par des espaces ou des majuscules est le même** : refusé comme identique.

## Ordre

Après la fusion du correctif de STORY-563. Service d'abord, bouton « Remplacer le NIF » ensuite, dans l'onglet de FE-113.
