# STORY-1360 : un module désinstallé puis réinstallé garde la période déjà payée

Status: proposed  <!-- fiche écrite le 2027-01-01 par le groupe B ; numéro réservé le 2026-12-25 ; aucun code -->

**Épic :** EPIC-144 · **Groupe :** B · **Complexité :** moyenne
**Dépôts :** `platform-catalog-service` ; phrases d'écran pour la coque et la console (A, D). `prospera-paiement-service` : lu, inchangé
**Décision :** arbitrage du PO du 2026-12-16, point 12 (« une période payée suit le module »), énoncé complété le 2026-12-25
**Suite de :** STORY-1192 (désinstaller et réinstaller)

## Le constat

Lu dans le code le 2026-12-25.

- Désinstaller ferme le module et garde tout : version, configuration, données, terme et échéance. L'abonnement ne change pas : **le
  cabinet continue de payer.**
- Réinstaller avant la fin de la période payée marche déjà : le module revient jusqu'à la même date.
- **Le défaut** : une échéance payée **pendant** que le module est désinstallé n'est notée nulle part (`decisionDOctroi` rend
  `INCHANGE`, raison `REVOQUE`). Réinstallé, le module revient avec son ancienne échéance, donc en préavis ou en lecture seule, alors
  que le cabinet a payé.
- Un module jamais installé est, lui, noté « acquis » avec son échéance (`noterAcquis`), et l'étape `OUVRIR` la reprend. Le
  mécanisme existe.

## La règle

1. Échéance soldée, droit `REVOKED` **et** module `DESINSTALLE` dans l'espace réel : le module est noté « acquis » à l'offre, avec la fin
   de la période couverte. Le droit n'est pas touché, rien n'est rouvert, aucun fait Kafka neuf.
2. Aux échéances suivantes, l'acquis s'allonge. Il ne raccourcit jamais.
3. À la réinstallation, le terme retenu est **la plus tardive** des deux dates : celle du droit gardé et celle de l'acquis. Le préavis
   finit 30 jours après.
4. Un droit `REVOKED` sans module `DESINSTALLE` reste `INCHANGE`.
5. La vue d'un module désinstallé rend `payeJusquau`, la plus tardive des deux dates ; absente pour un droit sans terme. Contrat à
   annoncer à A et D avant la fusion.
6. Une échéance soldée note tous les modules désinstallés du contrat, dépendances comprises. Chaque module porte sa date.
7. Ni frais de réinstallation, ni remboursement, ni report des jours passés désinstallé.

## Cas limites

- Désinstallé et réinstallé le même jour : rien ne change.
- Droit sans terme : pas de période payée, il revient sans terme.
- Espace d'essai : la règle ne s'y applique pas.
- Contrat résilié ou suspendu : plus d'échéance soldée, donc rien de noté ; le module réinstallé suit son ancienne échéance.
- Module sous sanction (`SUSPENDED`) : hors de la story, la sanction garde son remède.
- Le même fait reçu deux fois : rien en double.

## Phrases d'écran, mot à mot

Date au format « 31/03/2027 ». `{Module}` : le nom affiché.

| N° | Où | Phrase |
|---|---|---|
| E1 | Confirmation avant de désinstaller, période payée en cours | « Désinstaller {Module} ? Vos données sont gardées. Le module disparaît du menu et ne peut plus être utilisé ; l'export reste possible. Ce module est payé jusqu'au {date}. Le désinstaller ne donne pas lieu à un remboursement et ne change pas votre abonnement. Si vous le réinstallez avant cette date, il n'y a rien à payer. » |
| E2 | Confirmation avant de désinstaller, module sans échéance | « Désinstaller {Module} ? Vos données sont gardées. Le module disparaît du menu et ne peut plus être utilisé ; l'export reste possible. Vous pourrez le réinstaller à tout moment. » |
| E3 | Fiche d'un module désinstallé, période payée en cours | « Désinstallé le {date}. Payé jusqu'au {date}. Vous pouvez le réinstaller sans rien payer : vous retrouvez vos données. » |
| E4 | Fiche d'un module désinstallé, période payée finie depuis 30 jours au plus | « Désinstallé le {date}. La période payée s'est terminée le {date}. Vous pouvez le réinstaller : vos données sont gardées. Il fonctionnera jusqu'au {date de fin du préavis}, puis passera en lecture seule tant que l'échéance n'est pas payée. » |
| E5 | Fiche d'un module désinstallé, période payée finie depuis plus de 30 jours | « Désinstallé le {date}. La période payée s'est terminée le {date}. Vous pouvez le réinstaller : vos données sont gardées. Il restera en lecture seule tant que l'échéance n'est pas payée. » |
| E6 | Après une réinstallation réussie | « {Module} est réinstallé. Vos données sont là. Payé jusqu'au {date}. » |
| E7 | Refus de désinstaller (dépendance) | « {Module} ne peut pas être désinstallé : {liste des modules} en a besoin. Désinstallez d'abord {liste des modules}. » |
| E8 | Réinstallation qui entraîne une dépendance | « {Module} a besoin de {Dépendance}, désinstallé lui aussi. Les deux seront réinstallés ensemble. » |
| E9 | Sous E1 et E3, en petit | « Pour ne plus payer ce module, demandez la modification de votre abonnement à l'équipe Prospera. » |

## Critères d'acceptation

1. Module désinstallé, puis une échéance soldée : l'offre porte l'acquis avec la fin de la période ; le droit reste `REVOKED`, l'état
   publié `DESINSTALLE`, aucun `entitlement.changed`.
2. Réinstallé après cela : droit `ACTIVE`, échéance égale à la fin de la période payée, état `EN_SERVICE` ; configuration, référentiels
   et données retrouvés.
3. Le terme n'est jamais raccourci : l'acquis plus ancien que le droit, puis l'inverse.
4. Réinstallé après la fin, sans échéance payée : `PREAVIS` jusqu'à J+30, puis `LECTURE_SEULE`. Un `REVOKED` jamais installé reste
   `INCHANGE`.
5. La vue rend `payeJusquau` pour un module désinstallé, et ne rend rien pour un droit sans terme.
6. Deux modules désinstallés du même contrat : une échéance les note tous les deux.
7. Sur une pile : désinstaller, solder une échéance, réinstaller ; le module est en service jusqu'à la nouvelle date.

## À vérifier en ouvrant la story

- L'acquis est-il retiré de l'offre une fois le module installé ? S'il reste, `complementDuContrat` peut poser une échéance plus
  ancienne que celle du droit : d'où le critère 3.
- Un plan de réinstallation ajoute-t-il seul une dépendance désinstallée ? E8 le suppose. Sinon, E8 devient un refus nommé.

## Réservé à l'utilisateur

- Écrire « ni remboursement ni report » dans les conditions commerciales. Recommandation : oui.
- Retirer un module d'un abonnement pour ne plus le payer n'existe pas. E9 renvoie vers l'équipe d'ici là ; ce serait une autre story.
