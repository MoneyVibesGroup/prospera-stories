# Procédure du support : réinitialiser la double authentification d'un membre d'un cabinet

Fiche d'exploitation, 2026-12-23 (groupe B). Pour les opérateurs `PLATFORM_ADMIN`. Source : arbitrages du PO du 23/12, points
7 à 11 (`arbitrages-po-groupe-B-2026-12-23.md`). Route : `prospera-auth-service` #83, contrat au journal de B.

> **PROVISOIRE, en attendant le juriste** : consulter la pièce d'identité du dossier KYC pour cette vérification (preuve B).
> Questions posées : la finalité annoncée à la collecte le permet-elle, et faut-il le dire dans les conditions du service ?
> Le reste de la fiche est tranché.

**Le geste ne se fait pas sans cette fiche.** Il ne donne aucun accès, mais il retire la seule défense contre quelqu'un qui
tient déjà le mot de passe ou la boîte e-mail du membre.

## Avant tout

1. Le membre a-t-il encore ses codes de secours ? Si oui, il s'en sert à la connexion : rien à réinitialiser.
2. Un autre associé du cabinet peut-il se connecter ? Si oui, c'est lui qui réinitialise (Sécurité du cabinet) : le support refuse.
3. L'opérateur a sa propre double authentification active. Il ne réinitialise jamais son propre compte.

## Les deux preuves

Jamais sur la foi d'un e-mail ou d'un appel entrant. Il faut **les deux**, hors de la boîte e-mail du membre.

- **A — le rappel.** Le support rappelle le numéro **inscrit au dossier du cabinet**, jamais un numéro donné dans la demande.
- **B — la pièce (PROVISOIRE).** En visio ou sur place, le demandeur montre la pièce d'identité **déjà au dossier KYC** ; le
  support la compare à celle du dossier. Aucune copie neuve n'est gardée.

Le numéro du dossier est celui du téléphone perdu : la preuve A attend la carte SIM refaite. Si ce n'est pas possible, la
preuve B, plus un délai de **24 heures** après un e-mail d'annonce envoyé à l'adresse du compte.

Le demandeur n'est pas au dossier KYC : **refus**. Un associé décédé ou parti se traite par le changement de représentant du
cabinet, pas par cette fiche.

## Le geste

1. Choisir le motif.
2. Dans « précision », écrire **les preuves vues** : « rappel au numéro du dossier, CNI vue en visio ». **Jamais un numéro de
   pièce** ni un secret : le cabinet lit ces mots dans sa piste.
3. Donner le code de sa propre application (un code neuf à chaque envoi).
4. Lire la réponse. Si l'e-mail au membre ou aux associés n'est pas parti, les appeler aux numéros du dossier. Si celui aux
   autres opérateurs n'est pas parti, les prévenir soi-même.

Le membre se reconnecte avec son mot de passe, puis active une nouvelle double authentification.

## La console répond « Ce cabinet a un associé qui peut le faire »

La plateforme cite les autres associés actifs vus depuis moins de 30 jours. Le support les nomme au demandeur et **s'arrête**.

**Cas « tous bloqués »** (vol au bureau, par exemple). Le support n'agit que si **chacun** des associés cités :

- a passé **lui-même** les deux preuves A et B ;
- a dit **lui-même** qu'il ne peut plus se connecter.

L'opérateur écrit alors une preuve **par associé**, avec ses propres mots (20 à 200 caractères) : ce qu'il a vu pour cette
personne. Deux textes identiques sont refusés.

- Un associé absent, injoignable ou en conflit n'est **pas** bloqué : refus. Il cesse de compter après 30 jours sans activité.
- **Une seule fois par cabinet et par 30 jours** : le support réinitialise **un** associé, qui réinitialise ensuite les autres.
  Un second essai reçoit « dérogation déjà utilisée » : c'est voulu, on ne cherche pas à le contourner.

## Ce qui reste écrit

La piste du cabinet et le journal d'administration gardent l'opérateur, la date, le motif, la précision, la dérogation, la
preuve écrite pour chaque associé et les associés ignorés avec leur dernière activité. Le membre reçoit un e-mail, ainsi que
chaque associé cité ou ignoré, et chaque autre opérateur `PLATFORM_ADMIN`. **Un associé qui rappelle parce qu'il n'était pas bloqué est une alerte** (consigne ajoutée par B) : fermer le compte
réinitialisé (suspension) avant de chercher à comprendre.

## Changer le dirigeant d'un cabinet (STORY-1316)

Tranché par le PO le 23/12 (point 19). **PROVISOIRE, en attendant le juriste** : la liste des actes acceptés, et le droit d'en garder
une copie. Le geste ne vaut que pour un **cabinet** : la console le refuse pour toute autre organisation, et le support s'arrête.

Le dirigeant fixe seul jusqu'où chaque associé peut déléguer à l'automatisation, et donne seul le droit de consentir. Le risque n'est pas un téléphone perdu, c'est
un **conflit entre associés** : la bonne identité ne suffit pas, il faut la preuve de la fonction.

### Les trois preuves, toujours

1. **Le rappel** (preuve A ci-dessus), au numéro inscrit au dossier du cabinet.
2. **La pièce du nouveau dirigeant** (preuve B ci-dessus, PROVISOIRE), en visio ou sur place.
3. **L'acte qui le nomme**, selon le cas ci-dessous.

### L'ancien dirigeant décide du délai

Le délai et l'appel valent dès que l'ancien dirigeant est **vivant**, qu'il soit encore membre du cabinet ou non. **« Parti » ou « suspendu »
ne dispense de rien** : un administrateur peut le suspendre lui-même, puis demander sa place. Le support appelle l'ancien dirigeant au numéro
du dossier et envoie l'e-mail d'annonce à son adresse.

| L'ancien dirigeant | Délai | L'acte accepté |
|---|---|---|
| donne son accord **par écrit** | aucun | l'extrait du RCCM, ou l'acte provisoire ci-dessous |
| est décédé, **acte de décès** vu | aucun | l'extrait du RCCM, ou l'acte provisoire ci-dessous |
| refuse | **72 heures** après l'e-mail d'annonce | l'extrait du RCCM **seul** |
| ne répond pas | **7 jours** après l'e-mail d'annonce, et **deux appels à deux jours différents** | l'extrait du RCCM **seul** |
| n'existe pas (`INCONNU`), ou le fondateur demande lui-même son enregistrement | aucun | l'extrait du RCCM |

Attendre ne coûte rien au cabinet : il travaille, seule l'autorité de l'automatisation reste figée.

### Les actes qu'un cabinet togolais peut fournir

- **L'extrait du RCCM** de moins de trois mois, qui porte le nom du nouveau dirigeant.
- **L'acte provisoire**, hors conflit seulement (accord écrit, ou décès), parce que la modification du RCCM peut prendre des semaines : le
  procès-verbal qui le nomme, **avec** le récépissé de son dépôt. L'extrait à jour est versé au dossier KYC **dans les trois mois**.
- **Dans tous les cas**, l'attestation d'inscription au tableau de l'**ONECCA-Togo** au nom du nouveau dirigeant.

Une copie de l'acte est gardée au dossier KYC, mis à jour **avant** le geste avec le nouveau représentant. Dans « précision » : les preuves
vues, la nature et la date de l'acte, l'accord ou non de l'ancien. **Jamais un numéro de pièce.**

### Le support s'arrête et prévient le responsable de la plateforme

Ce n'est plus un changement de dirigeant, c'est une reprise de cabinet. Il n'agit que sur une décision de justice ou une désignation de
l'Ordre (administrateur provisoire) :

- l'associé unique est décédé : il ne reste personne à désigner, et personne ne peut inviter quelqu'un ;
- le cabinet est en nom propre, et l'expert-comptable est décédé ou radié ;
- le litige est porté devant la justice ou devant l'Ordre.

### Après le geste

L'ancien dirigeant reçoit un e-mail. **S'il rappelle pour contester, c'est une alerte** : remettre l'ancien dirigeant (même geste, motif
« erreur d'enregistrement »), puis chercher à comprendre.

**Question au juriste** : au Togo, quels actes prouvent qu'une personne dirige un cabinet d'expertise comptable (extrait du RCCM,
procès-verbal et récépissé de dépôt, inscription au tableau de l'ONECCA) ? Pour un cabinet en nom propre ? Qui représente le cabinet après
le décès de son dirigeant, et sur quel acte ? Peut-on garder une copie de l'acte ?

## Un opérateur de la plateforme a perdu le sien

Cette route le refuse. Il se sert de ses codes de secours ; sinon, l'exploitant intervient en base, sur décision du
responsable de la plateforme, avec une trace. Deux comptes `PLATFORM_ADMIN` au moins, codes de secours gardés hors ligne, **avant** qu'un
opérateur active la sienne. La console doit d'abord savoir demander le second facteur (demande à D, ouverte).
