# STORY-1450 : Corriger une implantation, et relire les motifs de clôture et de révocation

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-29 **avant le code**.

**Nature :** défaut (une faute de frappe est définitive), trouvé en validant l'écran de FE-113. **Complexité :** moyenne.
**Dépôts :** `fiscal-service` d'abord, puis `prospera-frontend-expert-comptable` (onglets de FE-113). **Relecture :** C.
**Suite de :** STORY-362 (implantations), STORY-567 (rattachement), STORY-1414 (calcul des échéances).
**Complète :** STORY-1442, qui traite déjà le NIF d'une **personne** (double saisie, jamais réaffiché). Il n'est pas repris ici.

---

## L'état réel (lu dans le code le 29/12/2026, `dev` 64ee7ae et la branche de STORY-1414)

- **Trois routes pour une implantation** : lister, déclarer, clôturer. Aucune ne corrige l'identifiant ni le régime.
- **L'identifiant est pris pour toujours** : l'index `nif_par_organisation_et_pays` compte aussi les implantations clôturées. Clôturer puis
  redéclarer avec le même numéro est donc refusé, même pour une entreprise qui revient dans le pays.
- **« Je ne le connais pas » bloque pour toujours** : sans régime, les taxes qui en dépendent restent indéterminées et ne sont pas créées.
- **L'identifiant ne sert qu'à l'affichage et à l'unicité.** Aucun calcul, dépôt ou règlement ne le lit. Le régime, lui, décide des obligations.
- **Déclarer ou clôturer une implantation ne demande aucun calcul** à la file de STORY-1414. Il faut mettre la liste à jour à la main.
- STORY-1414 sait déjà écarter ce qu'un régime ne demande plus, sans toucher à ce qui est déposé, y compris pour un autre pays.
- **Les deux motifs ne se relisent pas** : seule leur empreinte est au journal. Le rattachement révoqué n'est plus rendu du tout.
- **Clôturer n'est pas refusé sur un dossier archivé** ; déclarer l'est.
- **Pas de mandat exigé pour proposer un rattachement** : le service vérifie seulement que la personne est dirigeante. L'écran, lui, demande
  le mandat d'abord.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `POST /implantations/{id}/correction` reçoit un motif (3 à 500 caractères) et au moins un changement : l'identifiant fiscal, le régime fiscal, ou les deux. Une demande qui ne change rien est refusée |
| AC-2 | Droit demandé : `valider`. Le droit `preparer` seul est refusé (403) |
| AC-3 | Refusé, en le disant : dossier archivé, identifiant déjà porté par une autre implantation active du cabinet dans ce pays, implantation du pays du dossier (elle suit la fiche du dossier) |
| AC-4 | Un régime connu se corrige, mais ne redevient pas inconnu |
| AC-5 | **Obligations pas encore déposées** : la correction du régime demande un nouveau calcul, dans la même transaction. Celles qui manquaient apparaissent ; celles que le nouveau régime ne demande plus sont écartées avec leur raison (règle de STORY-1414) |
| AC-6 | **Déclarations déjà déposées : rien n'y change**, ni montant, ni preuve, ni règlement. Le service en rend le nombre pour cette implantation, et l'écran le dit avant d'enregistrer |
| AC-7 | Corriger l'identifiant seul ne change aucune obligation et ne demande aucun calcul |
| AC-8 | Déclarer et clôturer une implantation demandent aussi un nouveau calcul, dans leur transaction |
| AC-9 | Implantation clôturée : l'identifiant se corrige, le régime non |
| AC-10 | Seules les implantations **actives** se partagent l'unicité de l'identifiant. Une entreprise qui revient dans un pays se redéclare avec son numéro. L'index est remplacé par une migration, qui ne démarre pas s'il existe déjà deux actives au même numéro |
| AC-11 | **Journal** : qui, quand, pourquoi, avec l'ancienne et la nouvelle valeur. C'est l'identifiant d'une entreprise ; la règle de STORY-1442 (aucun numéro au journal) reste celle des personnes |
| AC-12 | La liste rend, pour une implantation clôturée, la date, l'auteur et le **motif** de clôture ; pour une implantation corrigée, la dernière correction (date, auteur, motif) |
| AC-13 | Le cabinet relit la dernière révocation d'un rattachement : date, côté, auteur et **motif** si c'est lui qui a révoqué. Si c'est la personne, l'écran dit seulement qu'elle a révoqué, sans son motif. La personne ne lit pas non plus celui du cabinet |
| AC-14 | Un motif écrit avant cette story : le service rend « non gardé », jamais un texte vide |
| AC-15 | Clôturer sur un dossier archivé est refusé. Révoquer un rattachement y reste possible : c'est fermer un accès |
| AC-16 | Deux corrections en même temps, ou une correction et une clôture : une seule passe, l'autre est refusée et relit |

## À l'écran (onglets de FE-113)

- Un bouton « Corriger… » sur chaque autre pays, inactif sans `valider`, avec la phrase qui dit à qui le demander.
- La fenêtre montre les valeurs actuelles et demande le motif. L'identifiant se saisit deux fois.
- Une implantation sans régime dit ce que cela bloque et mène à la même fenêtre : « Indiquer le régime… ».
- Les phrases « Il ne se corrige pas ensuite » et « Prospera ne le réaffichera pas » sont retirées : elles deviennent fausses.
- Les motifs se lisent sous l'implantation clôturée et sous le rattachement révoqué.

## Choix faits par A

- **Une seule route pour l'identifiant et le régime** : un seul motif, une seule trace, un seul calcul.
- **Le pays et le type d'entité ne se corrigent pas** : ils changent toutes les règles. On clôture et on redéclare, ce que l'AC-10 permet.
- **AC-10 revient sur STORY-362**, qui gardait le numéro d'une implantation clôturée. À relire par C.
- Le texte d'un motif se range avec les textes du journal (STORY-329), comme pour les obligations : pas un second endroit.

## À vérifier en écrivant

- Une obligation visée mais pas déposée est elle aussi écartée si le régime ne la demande plus : l'écran doit le dire avant d'enregistrer.
- L'ordre de règlement et la quittance prennent le NIF du **dossier** pour toute obligation de l'entreprise, sans regarder le pays. Vérifier
  ce qui arrive à une obligation d'un autre pays ; si l'ordre peut sortir avec le mauvais numéro, le corriger ici.
- Faut-il exiger le mandat pour proposer un rattachement dans le service aussi ? Recommandation : oui, comme l'écran.
- L'index et les gestes simultanés se prouvent sur une vraie base (passage MongoDB).

## Ordre

Après la fusion de STORY-1414 et du correctif de STORY-563. Peut s'écrire avec STORY-1442 : mêmes fichiers, même écran.
