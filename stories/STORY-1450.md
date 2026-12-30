# STORY-1450 : Corriger une implantation, et relire les motifs de clôture et de révocation

Status: in-progress (groupe A) — service écrit le 2026-12-29, avec STORY-1442, dans une PR empilée sur fiscal-service #140 ; écran écrit le 2026-12-30, dans une PR empilée sur FE-113 (#221). Service et écran se fusionnent d'affilée.
Fiche écrite et relue par C le même jour, avant le code.

**Nature :** défaut (une faute de frappe est définitive), trouvé en validant l'écran de FE-113. **Complexité :** forte (moyenne avant la relecture : clôture, reprise et migration s'ajoutent).
**Dépôts :** `fiscal-service` d'abord, puis `prospera-frontend-expert-comptable` (onglets de FE-113). **Relecture :** C.
**Suite de :** STORY-362 (implantations), STORY-567 (rattachement), STORY-1414 (calcul des échéances).
**Complète :** STORY-1442, qui traite déjà le NIF d'une **personne** (double saisie, jamais réaffiché). Il n'est pas repris ici.

---

## L'état réel (lu dans le code le 29/12/2026, `dev` 64ee7ae et la branche de STORY-1414)

- **Trois routes pour une implantation** : lister, déclarer, clôturer. Aucune ne corrige l'identifiant ni le régime.
- **L'identifiant est pris pour toujours** : l'index `nif_par_organisation_et_pays` compte aussi les implantations clôturées. Clôturer puis
  redéclarer avec le même numéro est donc refusé, même pour une entreprise qui revient dans le pays.
- **« Je ne le connais pas » bloque pour toujours** : sans régime, les taxes qui en dépendent restent indéterminées et ne sont pas créées.
- **L'identifiant sort sur les paiements.** Depuis fiscal-service #140 (brouillon), l'ordre de règlement, la comparaison avec la quittance et
  l'envoi au portail prennent celui de l'implantation, même clôturée. Avant, ils prenaient à tort le NIF du dossier. Le régime, lui, décide
  des obligations.
- **Déclarer ou clôturer une implantation ne demande aucun calcul** à la file de STORY-1414. Il faut mettre la liste à jour à la main.
- STORY-1414 sait déjà écarter ce qu'un régime ne demande plus, sans toucher à ce qui est déposé, y compris pour un autre pays. **Mais
  seulement pour une implantation active** : le calcul laisse de côté les clôturées, donc clôturer n'écarte rien aujourd'hui.
- **La date de reprise n'existe pas.** Une implantation active se calcule sur toute l'année, sans date de début.
- **Le nombre d'obligations écartées n'est rendu qu'après l'enregistrement**, jamais avant.
- **La période d'une obligation se lit** (`bornesDeLaPeriode`) pour un mois, un trimestre ou une année. Les acomptes à dates fixes
  (`2026-E1`) n'ont pas de bornes.
- **Les deux motifs ne se relisent pas** : seule leur empreinte est au journal. Le rattachement révoqué n'est plus rendu du tout.
- **Clôturer n'est pas refusé sur un dossier archivé** ; déclarer l'est.
- **Pas de mandat exigé pour proposer un rattachement** : le service vérifie seulement que la personne est dirigeante. L'écran, lui, demande
  le mandat d'abord.
- **Un règlement ne se note que sur une déclaration déposée** : le service refuse avant.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | `POST /implantations/{id}/correction` reçoit un motif (3 à 500 caractères) et au moins un changement : l'identifiant fiscal, le régime fiscal, ou les deux. Une demande qui ne change rien est refusée |
| AC-2 | Droit demandé : `valider`. Le droit `preparer` seul est refusé (403) |
| AC-3 | Refusé, en le disant : dossier archivé, identifiant déjà porté par une autre implantation active du cabinet dans ce pays, implantation du pays du dossier (elle suit la fiche du dossier) |
| AC-4 | Un régime connu se corrige, mais ne redevient pas inconnu |
| AC-5 | **Obligations pas encore déposées** : la correction du régime demande un nouveau calcul, dans la même transaction. Celles qui manquaient apparaissent ; celles que le nouveau régime ne demande plus sont écartées avec leur raison (règle de STORY-1414) |
| AC-6 | **Déclarations déjà déposées : rien n'y change**, ni montant, ni preuve, ni règlement. Le service en rend le nombre pour cette implantation, et l'écran le dit avant d'enregistrer |
| AC-7 | Corriger l'identifiant seul ne change aucune obligation et ne demande aucun calcul. **Il change le numéro des ordres demandés ensuite et celui auquel une quittance se compare** (voir « Corriger l'identifiant ») |
| AC-8 | Déclarer et clôturer une implantation demandent aussi un nouveau calcul, dans leur transaction. **Clôturer trie les obligations** (voir « Clôturer ») |
| AC-9 | Implantation clôturée pour « Activité terminée » : l'identifiant **et le régime** se corrigent. Corriger le régime demande un calcul, qui s'arrête toujours à la date de clôture. Implantation « Déclarée par erreur » : rien ne se corrige |
| AC-10 | Seules les implantations **actives** se partagent l'unicité de l'identifiant. Une entreprise qui revient dans un pays se redéclare avec son numéro, **et une date de reprise** (AC-17). L'index est remplacé par une migration (voir « Migration ») |
| AC-11 | **Journal** : qui, quand, pourquoi, avec l'ancienne et la nouvelle valeur. C'est l'identifiant d'une entreprise ; la règle de STORY-1442 (aucun numéro au journal) reste celle des personnes |
| AC-12 | La liste rend, pour une implantation clôturée, **lequel des deux choix a été fait** (AC-19), la date, l'auteur et le **motif** de clôture ; pour une implantation corrigée, la dernière correction (date, auteur, motif) |
| AC-13 | Le cabinet relit la dernière révocation d'un rattachement : date, côté, auteur et **motif** si c'est lui qui a révoqué. Si c'est la personne, l'écran dit seulement qu'elle a révoqué, et la date : **aucun motif ne lui est demandé**. Elle ne lit pas non plus celui du cabinet |
| AC-14 | Un motif écrit avant cette story : le service rend « non gardé », jamais un texte vide |
| AC-15 | Clôturer sur un dossier archivé est refusé. Révoquer un rattachement y reste possible : c'est fermer un accès |
| AC-16 | Deux corrections en même temps, ou une correction et une clôture : une seule passe, l'autre est refusée et relit |
| AC-17 | **Date de reprise** : obligatoire si le même dossier a déjà, dans ce pays, une implantation clôturée pour « Activité terminée ». Elle est postérieure à la **dernière** de ces clôtures. Absente ou trop tôt : refus nommé (`DATE_DE_REPRISE_REQUISE`, `DATE_DE_REPRISE_INVALIDE`). **Le jour de la reprise compte** : se calculent les périodes qui finissent ce jour-là ou après, et les acomptes à date fixe dus ce jour-là ou après, sauf ce qui revient à une ancienne implantation (AC-21, AC-24) |
| AC-18 | **Mandat** : proposer un rattachement à une personne sans mandat attesté est refusé, code `MANDAT_ABSENT` (déjà employé pour ses obligations). Rien de rétroactif : les rattachements et les codes en place restent valables |
| AC-19 | **Clôturer demande un choix** : « Activité terminée dans ce pays » ou « Déclarée par erreur ». Le second suit les règles de la section du même nom |
| AC-20 | **Avant d'enregistrer** une clôture ou une correction de régime, le service rend le nombre d'obligations qui seront écartées, dont celles déjà visées, et le nombre de déclarations déposées. Rien n'est écrit par cette lecture. L'enregistrement recompte dans sa transaction |
| AC-21 | **Période partagée, jugée sur les dates.** Une période appartient à l'ancienne implantation si celle-ci devait la même taxe et si la période a commencé avant la clôture ou le jour même. La nouvelle ne la calcule pas. Une taxe que l'ancienne ne devait pas (autre régime) se calcule pour la nouvelle |
| AC-22 | **Le moment du calcul ne change rien** : calcul passé avant ou après la clôture, même liste d'obligations, pour l'ancienne comme pour la nouvelle |
| AC-23 | **Toutes les clôtures du pays comptent**, pas seulement la dernière. Clôture en mars, reprise en avril, clôture en juin, reprise en septembre : la déclaration annuelle appartient à la première implantation, et aucune des deux suivantes ne la calcule |
| AC-24 | **Un acompte à date fixe gardé pour l'ancienne ne se recalcule pas pour la nouvelle**, même si son échéance tombe après la reprise |
| AC-25 | **Mention d'une période où l'activité a repris** : elle remplace celle de la cessation (voir « La date de reprise ») |
| AC-26 | **Régime indiqué après la clôture** : les taxes restées indéterminées se calculent pour les périodes commencées jusqu'à la clôture, et pour aucune autre |
| AC-27 | **Un dépôt automatisé en cours bloque « Déclarée par erreur »** : refus nommé, rien n'est écarté |

## Corriger l'identifiant : ordres et quittances (AC-7)

- Un ordre demandé après la correction porte le nouveau numéro. Un ordre déjà remis au client garde l'ancien : l'écran le dit.
- Une quittance déjà rapprochée ne bouge pas. Elle garde l'empreinte de l'ordre de son jour, qui n'est plus celle d'un ordre redemandé.
- **Une quittance reçue, pas encore rapprochée, se compare au nouveau numéro.** Si elle porte le bon et que Prospera avait la faute, elle
  était refusée ; elle passe après la correction. Si elle porte l'ancien, elle est refusée (`AUTRE_REDEVABLE`) : le versement a été
  imputé sur un mauvais numéro, et cela se corrige auprès du receveur, pas dans Prospera.

## Clôturer : « Activité terminée dans ce pays » (AC-8)

| Obligation pas encore déposée | Ce qui arrive |
|---|---|
| La période commence après la clôture | Écartée, avec sa raison |
| La période est finie à la clôture | Gardée : encore due |
| La période couvre la date de clôture | Gardée, avec une mention |
| Acompte à date fixe de l'année de la clôture | Gardé : il n'a pas de bornes, rien n'est retiré dans le doute. Mention : « À confirmer selon les règles de cessation de ce pays. » |
| Acompte à date fixe d'une année suivante | Écarté, avec sa raison |

- Ce qui est déposé ne bouge jamais, quelle que soit sa période.
- La mention : « Période en cours à la date de clôture. À confirmer selon les règles de cessation de ce pays. » Elle n'empêche ni de viser
  ni de déposer. **Délais de cessation : à confirmer par un fiscaliste.**
- **À écrire :** l'écart ne peut pas passer par `reglesRelues`, qui ne connaît que les implantations actives. Il lui faut sa propre règle.
- **À écrire :** le calcul doit continuer de lire une implantation clôturée jusqu'à sa clôture. Sinon, clôturer avant que le calcul de l'année
  soit passé ferait disparaître des périodes encore dues (AC-22).
- **Le régime se corrige après la clôture** (AC-9) : sans cela, une implantation clôturée avec un régime inconnu garderait pour toujours des
  taxes indéterminées.

## Clôturer : « Déclarée par erreur » (AC-19)

Arbitré par Fable le 29/12/2026, par délégation de l'utilisateur. L'implantation est tenue pour n'avoir jamais existé.

- **Droit** `valider`. **Explication obligatoire**, 3 à 500 caractères. Aucune date de fin n'est demandée ; le jour du geste est gardé.
- **Tout ce qui n'est pas déposé est écarté**, avec sa raison, obligations visées comprises, et aussi celles qu'une personne avait reprises.
- **Refusé si une déclaration est déposée.** Comptent aussi : un dépôt rejeté, un dépôt fait avant Prospera, une rectificative en cours.
- **Refusé si un règlement est noté.** C'est un ajout de l'arbitrage, accepté par C. Aujourd'hui un règlement suppose un dépôt : ce
  contrôle ne sert donc que de garde, au cas où cette règle changerait.
- **Refusé si un dépôt automatisé est en cours** (AC-27) : parti vers le portail, pas encore confirmé, il peut aboutir à tout moment.
- **Refusé sur un dossier archivé** (AC-15).
- La ligne reste parmi les clôturées, sous l'étiquette « Déclarée par erreur ». Son identifiant redevient libre (AC-10).
- Redéclarer ensuite ce pays ne demande pas de date de reprise, sauf si une clôture « Activité terminée » plus ancienne l'exige (AC-17).
- Le geste ne se défait pas.

## La date de reprise (AC-17)

- **Pourquoi** : la clé d'une obligation porte `implantationId`. Sans date, la nouvelle implantation redemanderait des périodes déjà déposées.
- **À écrire** : le champ, son contrôle, et un calcul qui part de lui.
- **Une période n'est déclarée qu'une fois.** Clôture le 10 juin, reprise le 20 juin : juin appartient à l'ancienne implantation, la nouvelle
  commence en juillet. La règle lit les dates et les taxes dues, **jamais les obligations déjà créées** : sinon son résultat dépendrait du
  moment où le calcul est passé (AC-21, AC-22).
- **Deux contrôles, deux lectures** : la date de reprise se compare à la dernière clôture ; les périodes, à toutes (AC-23).
- **Les implantations « Déclarée par erreur » ne comptent pas** : elles n'ont jamais existé, donc ne gardent aucune période.
- **Acomptes à dates fixes** : même règle. Ce que l'ancienne garde ne se recalcule pas. Pour une taxe que l'ancienne ne devait pas, l'acompte se
  calcule s'il est dû le jour de la reprise ou après.
- **La mention, quand l'activité reprend dans la même période** : « L'activité a repris le 20 juin 2026, dans la même période : une seule
  déclaration couvre les deux. À confirmer selon les règles de ce pays. » Celle de la cessation serait fausse dans ce cas.

## Migration de l'index (AC-10)

1. S'arrêter en le disant si deux implantations actives d'un cabinet ont le même numéro dans un pays.
2. Créer le nouvel index, **sous un nouveau nom**, limité aux actives.
3. Supprimer l'ancien (`nif_par_organisation_et_pays`), **seulement ensuite** : l'unicité n'est jamais sans index.

`traduireDoublon` connaît les deux noms : pendant le passage, l'un ou l'autre peut refuser, et le refus doit rester lisible.
Les implantations clôturées avant cette story n'ont pas de choix enregistré : elles valent « Activité terminée » pour la date de reprise,
et s'affichent « Clôturée le … ».

## À l'écran (onglets de FE-113)

- Un bouton « Corriger… » sur chaque autre pays, inactif sans `valider`, avec la phrase qui dit à qui le demander.
- La fenêtre montre les valeurs actuelles et demande le motif. L'identifiant se saisit deux fois.
- Une implantation sans régime dit ce que cela bloque et mène à la même fenêtre : « Indiquer le régime… ».
- Les phrases « Il ne se corrige pas ensuite » et « Prospera ne le réaffichera pas » sont retirées : elles deviennent fausses.
- Les motifs se lisent sous l'implantation clôturée et sous le rattachement révoqué.
- Sans le droit `valider`, le bouton de clôture est inactif : « Demandez à un administrateur du cabinet. »
- Une clôture par le premier choix s'affiche « Clôturée le 30 juin 2026 », suivie de son motif, et jamais « Activité terminée ».

**Phrases arbitrées**

| Où | Texte |
|---|---|
| Premier choix | « Activité terminée dans ce pays » : « L'entreprise a bien eu une activité ici, et elle s'arrête. Vous indiquez la date de fin. Les déclarations des périodes déjà commencées restent à faire. » |
| Second choix | « Déclarée par erreur » : « L'entreprise n'aurait pas dû être déclarée ici : mauvais pays ou mauvais type. Tout ce qui n'est pas déposé est écarté. » |
| Champ du second choix | « Expliquez l'erreur » |
| Avant d'enregistrer l'erreur | « 4 obligations à venir seront écartées, dont 1 déjà visée. Aucune déclaration n'a été déposée pour ce pays. » puis « Ce choix ne se défait pas. Si l'entreprise s'installe un jour dans ce pays, vous la déclarerez à nouveau. » |
| Second choix refusé | « Ce pays ne peut pas être marqué « Déclarée par erreur » : 2 déclarations y ont déjà été déposées. Rien n'a été changé. » puis « Si seul le numéro ou le régime est faux, utilisez « Corriger… ». » puis « Sinon, clôturez avec « Activité terminée dans ce pays » et écrivez dans le motif ce qui s'est passé. Les déclarations déposées restent dans le dossier. » |
| Reprise | « Ce pays a déjà été clôturé le 30 juin 2026. À quelle date l'activité reprend-elle ? » puis « Prospera calcule les déclarations dont la période finit ce jour-là ou après, et les acomptes dus ce jour-là ou après. L'ancienne ligne reste dans la liste, clôturée. » |
| Période où l'activité a repris | « L'activité a repris le 20 juin 2026, dans la même période : une seule déclaration couvre les deux. À confirmer selon les règles de ce pays. » |
| Période qui finit le jour de la reprise | « L'activité a repris le dernier jour de cette période. À confirmer selon les règles de ce pays. » |
| Acompte dû le jour de la reprise | « L'activité a repris le jour de cette échéance. À confirmer selon les règles de ce pays. » |
| Envoi au portail sans issue connue | « Un envoi au portail du 12 mars 2026 n'a pas d'issue connue : la déclaration a peut-être été déposée. Vérifiez sur le portail, puis notez le résultat ici. » puis « Ce pays pourra ensuite être marqué « Déclarée par erreur » si rien n'a été déposé. » |
| Reprise refusée | « La date de reprise doit être après le 30 juin 2026, date de la clôture. » Refusée par le service, l'écran relit la liste et donne la date de la dernière clôture |
| Compte illisible | « Prospera n'a pas pu compter ce que ce geste change. Tant que ce compte manque, rien ne peut être enregistré. Réessayez. » |
| Dossier archivé | « Ce dossier est archivé : vous pouvez tout lire, rien ne se modifie. Une seule exception : une personne qui a le droit de valider peut encore révoquer un rattachement. » |
| Révocation par le cabinet, sous le motif | « Entre 3 et 500 caractères. Votre cabinet pourra le relire. La personne ne le lira pas. » |
| Révocation par la personne (écran à venir) | « Le cabinet verra que vous avez révoqué cet accès, et la date. » Aucun champ de motif |

Le second choix est inactif dès l'ouverture de la fenêtre si une déclaration est déposée, avec la première phrase du refus.

**Règles de l'écran, posées en l'écrivant :**

- Aucun des deux choix n'est coché d'avance. Le compte de ce choix, à cette date, doit être arrivé avant que le bouton s'ouvre ; sinon l'écran le dit et propose « Réessayer ». Une exception : corriger l'identifiant seul n'attend pas le compte, car rien ne s'écarte (AC-7).
- « Déclarée par erreur » se vérifie dès l'ouverture : refusé, il est grisé avec sa raison et quoi faire à la place.
- Un envoi sans issue connue se note depuis cette fenêtre : « Rien n'a été déposé », puis une confirmation (« J'ai vérifié sur le portail… »). Droit `deposer`. Si la déclaration est sur le portail, elle se note « Déposée » dans « Obligations ».
- Si la ligne change pendant la saisie (un collègue l'a corrigée ou clôturée), la fenêtre se ferme et le dit.
- Le nouvel identifiant se saisit deux fois, comme le NIF d'une personne.
- Sur un dossier archivé, seule la révocation d'un rattachement reste ouverte (AC-15).
- L'écran dit « une personne qui a le droit de valider », pas « un associé » : l'associé a ce droit par défaut, mais un cabinet peut le donner à un autre rôle.
- Rétablir une obligation d'un pays « Déclarée par erreur » est refusé, et l'écran des obligations le dit.

## Choix faits par A

- **Une seule route pour l'identifiant et le régime** : un seul motif, une seule trace, un seul calcul.
- **Le pays et le type d'entité ne se corrigent pas** : ils changent toutes les règles. On marque « Déclarée par erreur », puis on redéclare.
- **AC-10 revient sur STORY-362**, qui gardait le numéro d'une implantation clôturée. Accepté par C, avec la date de reprise.
- Le texte d'un motif se range avec les textes du journal (STORY-329), comme pour les obligations : pas un second endroit.

## À vérifier en écrivant

- Une obligation visée mais pas déposée est elle aussi écartée si le régime ne la demande plus : l'écran doit le dire avant d'enregistrer.
- L'index, la migration et les gestes simultanés se prouvent sur une vraie base (passage MongoDB).
- Une déclaration déposée entre la lecture du nombre et l'enregistrement : « Déclarée par erreur » est alors refusée, rien n'est écarté.
- Corriger le régime d'une implantation clôturée change les taxes qu'elle devait, donc les périodes partagées : le calcul doit aussi refaire
  l'implantation qui a repris.
- Une taxe encore indéterminée chez l'ancienne, dans une période partagée. Recommandation : la laisser signalée chez elle, sans la créer
  chez la nouvelle, jusqu'à ce que le régime soit indiqué.

## Essais attendus

- Trois implantations successives dans le même pays, avec une déclaration annuelle (AC-23).
- Un acompte dont l'échéance tombe après la reprise (AC-24), et un acompte dû le jour même (AC-17).
- Le même cas, calcul passé avant puis après la clôture : listes identiques (AC-22).
- Un régime indiqué après la clôture (AC-26).
- Une clôture et une reprise dans le même mois, même régime puis régime différent (AC-21, AC-25).
- « Déclarée par erreur » pendant un dépôt automatisé (AC-27).

## Tranché en écrivant le service (29/12/2026)

- **Une période qui finit le jour même de la reprise est calculée** (arbitrage du 29/12, relecture de C) : ce jour-là, l'entreprise est en
  activité. Une déclaration affichée en trop se vérifie ; une déclaration absente ne se voit pas. Mention : « L'activité a repris le dernier
  jour de cette période. À confirmer selon les règles de ce pays. » **L'acompte à date fixe suit la même règle** (arbitrage
  du 30/12) : dû le jour de la reprise ou après, il est calculé. Dû ce jour-là, sa mention : « L'activité a repris le jour de cette échéance.
  À confirmer selon les règles de ce pays. »
- **Un envoi au portail resté sans issue connue a une sortie.** Une personne regarde sur le portail, puis note le résultat. La déclaration y
  est : passage à « Déposée », qui existait déjà. Elle n'y est pas : `POST /connecteurs-depot/depots/{depotId}/resultat`, créé ici (droit
  « déposer »), daté, signé, au journal du dépôt. Sans lui, le pays restait bloqué pour toujours. Un dépôt accepté par le portail ne se nie
  pas, et un parcours fini après la vérification la rend sans effet. Un parcours figé qui se réveille après elle s'arrête à l'étape suivante ; si son envoi
  était déjà parti, l'issue reste inconnue et se revérifie. L'annonce de la clôture nomme les envois en cause.
- **« Déclarée par erreur » et une obligation rétablie au même instant** : la réactivation touche l'implantation dans la même transaction.
  L'une des deux recommence et voit l'autre.
- **AC-27, ce qui compte comme un dépôt en cours** : tout envoi au portail dont l'issue n'est pas connue, même ancien, car il a pu aboutir.
  Un parcours arrêté avant l'envoi n'en est pas, ni un envoi vérifié par une personne. Un dépôt demandé dont le parcours n'a pas commencé compte dix minutes. « Activité
  terminée » reste toujours possible.
- **Une date donnée là où elle n'a pas de sens est refusée** : date de fin pour « Déclarée par erreur », date de reprise dans un pays où
  l'activité n'a jamais cessé, clôture antérieure à la reprise.
- **Plusieurs reprises dans la même période** : la mention cite la dernière. Elle ne remplace celle de la cessation que si la nouvelle
  implantation doit la même taxe à coup sûr.
- **Un numéro qui ne diffère que par des espaces ou des majuscules n'est pas un changement.**
- **Une obligation d'une implantation « Déclarée par erreur » ne se réactive pas à la main** (`IMPLANTATION_DECLAREE_PAR_ERREUR`) : « Ce
  pays a été marqué « Déclarée par erreur » : ses obligations ne se rétablissent pas. Si l'entreprise y a bien une activité, déclarez de
  nouveau ce pays. »
- **AC-13** : la personne qui révoque ne donne plus de motif (arbitrage du 30/12). Personne ne l'aurait lu, et révoquer est son droit. Le
  service ne le demande plus ; ni texte, ni empreinte au journal. Son écran n'existe pas encore : il ne montrera aucun champ de motif. Ceci
  revient sur STORY-567, qui le demandait des deux côtés. Pour le cabinet, il reste obligatoire.
- **AC-18** : `MANDAT_ABSENT` est rendu en 422.
- **La demande de clôture change** : `choix` et `revisionAttendue` y sont obligatoires. L'écran de FE-113 doit suivre le service, pas le
  précéder.

## À confirmer

- **Par un fiscaliste** : la période qui finit le jour même de la reprise est-elle due ? L'acompte à date fixe dû ce jour-là l'est-il ? Pour chaque pays et chaque taxe, la dernière période est-elle due en entier, en partie, ou sous un autre délai ?
  Que faire auprès de l'administration d'un pays où une déclaration a été déposée à tort ? L'écran n'en dit rien.

## Ordre

Après la fusion de STORY-1414, du correctif de STORY-563 et de fiscal-service #140 (le numéro du pays sur l'ordre de règlement). Peut s'écrire avec STORY-1442 : mêmes fichiers, même écran.
