# STORY-1441 : noter un dépôt fait avant l'arrivée du dossier dans Prospera

Status: ready-for-dev — écrite le 2026-12-29 par A. Arbitrage de produit : Fable, 29/12/2026, par délégation de l'utilisateur (textes de l'écran compris).

**Dépôts :** `fiscal-service` (serveur), `prospera-frontend-expert-comptable` (écran Échéances de FE-094, écran Obligations du dossier). **Complexité :** moyenne. **Écrit par** A ; service relu par C.
**Au-dessus de** STORY-1414 (jour d'arrivée du dossier, « Dépôt non noté », jour du service).

---

## Demande

Un cabinet reprend un dossier avec ses exercices passés. Prospera voit des échéances passées avant l'arrivée du dossier et ne sait pas si elles ont été déposées : il écrit « Dépôt non noté ». Aujourd'hui rien ne permet de le noter : un dépôt demande six étapes, un visa, et il est daté du jour du clic. Ces lignes resteraient douteuses pour toujours.

## L'état réel (lu dans le code le 29/12/2026, branche « jour » de STORY-1414)

- `depotNonConsigne` est calculé à la lecture : échéance passée, aucun dépôt consigné ici, et antérieure au jour d'arrivée (ou jour d'arrivée inconnu).
- Les états enregistrés sont les onze du cycle, dans l'ordre (`CYCLE`) ; « déposée » se lit par le rang dans ce cycle, ou par la version scellée.
- Presque toute écriture passe par `verifierNonCloturee`, et MongoDB par le filtre `NON_CLOTUREE`.
- **Défaut voisin trouvé** : une rectificative ouverte sur une déclaration ancienne déjà déposée DANS Prospera est dite « Dépôt non noté ». C'est faux, son premier dépôt est consigné ici. Corrigé dans cette story (AC-2).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Un état enregistré neuf, `DEPOSEE_AVANT_PROSPERA`, **hors du cycle** : aucun rang, donc aucune étape ne s'ouvre ni ne se franchit depuis lui. Il porte la date réelle, la référence ou son absence, le nom de qui a noté et le jour ; l'instant exact est au journal |
| AC-2 | Noter n'est possible que si le service dit lui-même `depotNonConsigne` à cet instant. Sinon : `DEPOT_ANTERIEUR_NON_NOTABLE`, rien n'est écrit. Une rectificative (version 2 et suivantes) n'est jamais « non notée » |
| AC-3 | Droit de **déposer** exigé pour noter, corriger et retirer. Dossier archivé, dossier d'une autre organisation, dossier hors de la portée de la personne : la même réponse, « Obligation introuvable » |
| AC-4 | Date obligatoire, réelle (un 31 février est refusé, comme une année d'avant 2000), jamais après aujourd'hui. Aujourd'hui est le jour du service, dans le pays du dossier : `DATE_DE_DEPOT_FUTURE` |
| AC-5 | Date **avant la fin de la période déclarée** : une confirmation est demandée (`DATE_AVANT_FIN_DE_PERIODE`, avec la fin de la période), et la même demande avec `dateConfirmee` passe. Une période sans bornes connues (un acompte `AAAA-En`) ne demande rien. |
| AC-6 | Référence facultative ; vide ou blanche vaut « sans référence », et la lecture le dit |
| AC-7 | Corriger (date, référence) et retirer demandent un motif. Chaque acte ajoute une ligne au journal chaîné de l'obligation, avant et après, dans la même transaction que l'écriture. Rien n'est effacé : une note retirée se lit encore à l'historique, avec son motif |
| AC-8 | Retirer rend l'obligation à l'état exact d'avant la note. Elle redevient « Dépôt non noté », et le service recalcule son échéance si les règles ont changé entre-temps |
| AC-9 | Deux personnes en même temps : une seule note. La seconde reçoit `DEPOT_ANTERIEUR_DEJA_NOTE` avec le nom de la première. Une correction faite sur une note qui a bougé entre-temps est refusée, sans rien écrire |
| AC-10 | Un dépôt engagé vers le portail et pas encore soldé empêche de noter : sinon la même déclaration partirait et serait notée |
| AC-11 | Aucun événement ne part vers un autre service : ni `fiscal.declaration.deposee`, ni `fiscal.depot.piece-archivee`, ni alerte |
| AC-12 | Tant qu'elle est notée, l'obligation ne se calcule, ne se vise, ne se dépose, ne se règle, ne se reporte et ne s'écarte pas. Seule la personne responsable peut encore être changée. Refus `DEPOT_ANTERIEUR_NOTE` : « Retirez d'abord la note », jamais une phrase qui parle d'une autre étape |
| AC-13 | **Preuve de rien** : ni contrôle, ni cohérence, ni rapprochement avec la liasse, ni accusé, ni dossier de contrôle ne la prend pour une déclaration déposée. Là où un document la cite, il écrit « déposée avant Prospera, non contrôlée » |
| AC-14 | Chaque lecteur du tableau ci-dessous dit ce qui y est écrit, un essai par ligne |
| AC-15 | Écrans : bouton « Noter le dépôt », fenêtre, « Noter et passer au suivant », quatre refus, confirmation, correction et retrait, textes de l'arbitrage. 1280 et 360 |

## Qui lit l'état d'une obligation, et ce qu'il doit dire de celle-ci

| Lecteur | Ce qu'il dit d'une obligation notée |
|---|---|
| Règle d'échéance (`situationDeLEcheance`) | `etatEcheance = DEPOSEE_AVANT_PROSPERA`, `depotNonConsigne = false` ; ni dépassée, ni en retard |
| Calendrier du portefeuille | hors de « à déposer » ; visible sans ce filtre, et filtrable par cet état ; rangée après la dernière étape au tri par état |
| Charge par personne, « 6 ouvertes dont 2 en retard » | non comptée, ni ouverte, ni en retard, ni prochaine échéance |
| Rappels et alertes | aucune, à aucun jour |
| Recalcul des échéances, mise à l'écart d'office, jours fériés | sautée : la note garde l'échéance sur laquelle elle a été écrite |
| Risque de pénalité | non estimé, motif propre ; aucun montant, aucune majoration |
| Montant à régler, ordre de règlement, rapprochement | refus propre ; jamais « avant dépôt » ni un montant |
| Règlement au calendrier et par dossier | `deposee: true`, `payee: false`, règlement `NON_SUIVI`, non mis en évidence |
| Accusé, archive, dépôt par le portail, rejet, suivi | refus d'AC-12 ; aucun paquet de dépôt |
| Rectificative | refus : la première déclaration n'est pas dans Prospera |
| Cohérence, continuité des reports, contrôle de liasse | ignorée, comme si rien n'était déposé ici |
| Dossier de contrôle | citée à part, « déposée avant Prospera, non contrôlée » |
| Historique | trois actes : « Dépôt antérieur noté », « Dépôt antérieur corrigé », « Note de dépôt antérieur retirée » |
| Dépôts de la liasse (DSF) | inchangés : ils ont leur propre état |

## Les autres services

| Service | Ce qu'il reçoit | Effet |
|---|---|---|
| `comptabilite-service`, rapport mensuel (STORY-1318, pas encore fusionnée) | lit `statut`, `deposee`, `payee`, `reglement.etat` par `GET /dossiers/:id/obligations/echeances` | valeurs neuves : `statut` y est un texte libre, recopié ; `reglement.etat` inconnu tombe dans son cas général, « déclarée ; à payer s'il reste un montant dû ». Rien ne casse. À faire plus tard dans STORY-1318 : ne pas rappeler une ligne `NON_SUIVI` |
| `notification-service` | `fiscal.obligation.alerte-echeance` | rien : aucune alerte ne part |
| `bilan-service`, `document-service` | dépôts acceptés, pièces archivées | rien : aucun événement ne part |
| `ia-service` | manifeste des déclarations | rien : l'état n'est lu nulle part |
| Écrans du cabinet | l'état et l'échéance | faits dans cette story |

## Choix faits

- **Hors du cycle**, et non une dixième étape : toutes les portes qui lisent un rang refusent d'elles-mêmes. Une étape de plus aurait ouvert le règlement et la clôture.
- Le motif reste lisible sur l'obligation ; le journal chaîné n'en garde que l'empreinte, comme pour les autres actes.
- Un par un en 1.0 ; l'écran enchaîne.
- Le retard (« avec 27 jours de retard ») vient du service, jamais de l'écran. Aucun retard si l'échéance est inconnue.

## Limite connue

Un dépôt engagé vers le portail dans la même milliseconde que la note passe entre les deux contrôles d'AC-10. Les deux gestes partent du même cabinet, sur une échéance passée d'avant Prospera : le cas est théorique, et la note se retire.

## À vérifier

- Au fiscaliste : quelles déclarations se déposent avant la fin de leur période ; le retard sur une échéance d'une année ancienne.
- MongoDB réelle, par C, une seule fois, sur la tête finale (avec celle de STORY-1414).

## Liens

STORY-1414 (échéances du cabinet), FE-094 (écran Échéances), STORY-325 (versions), STORY-330 (dépôts engagés), STORY-1318 et STORY-1319 (rapport mensuel).
