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

> **PROPOSITION de B du 23/12, pas encore tranchée.** Le geste ne s'ouvre pas avant.

Le dirigeant fixe seul ce que l'automatisation peut faire et donne seul le droit de consentir. Le risque n'est pas un téléphone perdu, c'est
un **conflit entre associés** : la bonne identité ne suffit pas, il faut la preuve de la fonction. Il faut les **trois** :

1. **Le rappel** (preuve A ci-dessus), au numéro inscrit au dossier du cabinet.
2. **La pièce du nouveau dirigeant** (preuve B ci-dessus, PROVISOIRE), en visio ou sur place.
3. **L'acte qui le nomme** : un extrait du registre du commerce (RCCM) de moins de trois mois qui porte son nom. À défaut, le procès-verbal
   de l'assemblée qui le nomme, avec la preuve de son dépôt au registre.

Puis, selon l'ancien dirigeant :

- **Il est toujours membre du cabinet** : le support l'appelle au numéro du dossier. Il est d'accord : on continue. Il refuse, ou reste
  injoignable : seul l'extrait du registre compte, et le geste attend **72 heures** après un e-mail d'annonce envoyé à son adresse.
- **Il est parti, suspendu ou décédé** : l'acte suffit, sans délai.
- **Personne n'était enregistré** (`INCONNU`, ou le fondateur en tenait lieu et demande lui-même son enregistrement) : le rappel et la pièce,
  puis l'extrait du registre.

Le dossier KYC est mis à jour **avant** le geste, avec le nouveau représentant. Un désaccord porté devant la justice : le support s'arrête
et prévient l'utilisateur. Dans « précision » : les trois preuves vues, et l'accord ou non de l'ancien. Jamais un numéro de pièce.

L'ancien dirigeant reçoit un e-mail. **S'il rappelle pour contester, c'est une alerte** : remettre l'ancien dirigeant (même geste, motif
« erreur d'enregistrement »), puis chercher à comprendre.

## Un opérateur de la plateforme a perdu le sien

Cette route le refuse. Il se sert de ses codes de secours ; sinon, l'exploitant intervient en base, sur décision de
l'utilisateur, avec une trace. Deux comptes `PLATFORM_ADMIN` au moins, codes de secours gardés hors ligne, **avant** qu'un
opérateur active la sienne. La console doit d'abord savoir demander le second facteur (demande à D, ouverte).
