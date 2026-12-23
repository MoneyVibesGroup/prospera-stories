# Arbitrages du PO, groupe B : quatrième lot (23/12, sous-agent Fable, consigne de l'utilisateur du 16/12)

11 points lus sur `origin/main` (`f498274`) : `stories/STORY-1255.md`, `coordination/journal-groupe-B.md` (lignes 202,
203, 915, 916, contrats du 22/12), `frontend-stories/FE-183.md` (arbitrages de A, commit `c3868d8`), et le code de
`_wt-b-auth-fe166` (`aefe90b`, PR auth #83 en brouillon). Aucun dépôt modifié, Docker non lancé.

Trois natures :
- **[T]** tranché ;
- **[P]** tranché mais PROVISOIRE : un juriste ou un expert-comptable doit confirmer (question en fin de fichier) ;
- **[U]** réservé à l'utilisateur (dépense, engagement juridique) : non tranché, recommandation seulement.

Bilan : 11 points tranchés (8 [T], 2 [P], 1 mixte [T]/[P] au point 7) ; 9 CONFIRMÉS, dont 5 avec un ajout (2, 3, 6, 8, 11) ; **2 CHANGÉS** (points 7 et 10, FE-166,
tous deux à faire avant l'ouverture du geste) ; 2 suites [U] nommées (points 3 et 5) ; aucun arbitrage de A pour FE-183
n'est contredit.

## STORY-1255 (apprentissage des modèles sous accord du client)

1. **D-1255-2** (le dirigeant de l'entreprise seul donne et retire l'accord ; ni le cabinet, ni `CLIENT_MEMBRE`) — **[P]**
   CONFIRME. Raison : le cabinet a intérêt à l'accord et ne peut pas en être le témoin ; un accord saisi par lui ne
   prouverait rien. Cohérent avec D-183-2 (jamais déduit d'un autre consentement) et avec l'arbitrage 4 de A (pas de
   bouton « Le demander à … »). Reste au juriste : la case de la lettre de mission (D-183-2) vaut-elle accord ? Tant
   qu'il n'a pas répondu, une lettre signée n'ouvre rien : seule la commande `ACCORD_DONNER` au jeton du dirigeant compte.
2. **D-1255-4** (le détail des accords reste sur l'instance ; la copie ne porte que nombre et empreinte) — **[T]** CONFIRME.
   Raison : Money Vibes n'a besoin d'aucun nom de dossier ni de dirigeant pour refuser une sortie ; moins il en reçoit,
   moins il en doit. Ajout : B fait écrire l'écart dans AD-13 (« copie complète, sauf le détail des accords ») ; la
   preuve d'un accord est donc sur l'instance seule, son registre doit être dans la sauvegarde de l'instance (à vérifier
   à la passe Docker, pas un code neuf).
3. **D-1255-5** (texte `PROVISOIRE` = sortie fermée ; à la version `VALIDE`, les anciens accords passent `A_RENOUVELER`)
   — **[T]** CONFIRME. Raison : un accord donné sur un texte non relu ne peut pas porter une sortie. Ajout, dans le sens
   de l'arbitrage 9 de A (« provisoire, pas encore relu par un juriste ») : le geste du dirigeant n'est ouvert à aucun
   vrai client tant que le texte est `PROVISOIRE`, pour ne pas demander deux fois. **[U]** : publier la version `VALIDE`
   est un engagement juridique de Money Vibes ; à l'utilisateur, après l'avis écrit du juriste. Recommandation : une
   seule relecture pour le texte de l'accord et la clause du cabinet.
4. **D-1255-7** (seuils 10 entreprises, 3 cabinets, 30 % ; plancher k = 5 en dur ; effectif arrondi à 5, trois chiffres
   significatifs, une sortie par 30 jours) — **[P]** CONFIRME. C'est D-183-3, déjà tranché le 16/12 (seuils de départ,
   juriste plus tard) : rien n'y est contredit. Les trois garde-fous ajoutés par B sont gardés ; le plancher reste en
   dur, aucun paramètre de console ne descend sous 5.
5. **D-1255-8** (sur site, rien ne sort ; pas d'agrégat partiel) — **[T]** CONFIRME. Raison : avec un seul cabinet, tout
   agrégat désigne ce cabinet. L'écran de A le dit déjà par `contribue: false`. **[U]**, hors de cette story : faire
   contribuer un cabinet sur site demanderait d'envoyer ses valeurs non agrégées à Money Vibes, donc un autre texte et
   une autre clause. Recommandation : non en 1.0.
6. **Demande de l'accord : « à placer, aucune route »** (journal, ligne 203, réponse à A) — **[T]** CONFIRME qu'elle n'est
   pas dans 1255. Placement : avec la page du dirigeant, dans le lot qui suit la relecture juridique, pas avant
   (point 3). `completude` et `codeNaema` (« ouverte ») ne sont pas un point du PO : B et C les règlent entre eux.

## FE-166 (réinitialisation du second facteur d'un membre par le support)

Le risque pesé : le geste ne donne aucun accès à lui seul, mais il retire la seule défense contre quelqu'un qui tient déjà
le mot de passe, ou la boîte e-mail du membre (« mot de passe oublié » passe par l'e-mail). L'e-mail qui prévient le
membre part vers cette même boîte. Le compte visé est celui d'un associé : tous les dossiers du cabinet.

7. **La preuve d'identité que le support exige** (sans défaut) — **[T] pour la règle, [P] pour la pièce.** CHANGE (rien
   n'était fixé). Règle : jamais sur la foi d'un e-mail ou d'un appel entrant. Deux preuves, toutes deux hors de la boîte
   e-mail : (a) le support **rappelle** le numéro inscrit au dossier du cabinet, jamais un numéro donné dans la demande ;
   (b) en visio ou sur place, le demandeur montre la pièce d'identité **déjà au dossier KYC** du cabinet, comparée à
   celle-ci. Si le numéro du dossier est celui du téléphone perdu, (a) attend la carte SIM refaite ; à défaut, (b) et un
   délai de 24 h après un e-mail d'annonce à l'adresse du compte. Un demandeur qui n'est pas au dossier KYC est refusé.
   `precision` dit les preuves vues (« rappel au numéro du dossier, CNI vue en visio »), jamais un numéro de pièce.
   Aucune copie neuve de la pièce n'est gardée. Code : aucun changement de contrat ; B écrit la procédure du support
   (fiche d'exploitation), D en reprend la phrase d'aide sous le champ « précision » de la console. **Avant
   l'ouverture** : oui, le geste ne se fait pas sans la procédure écrite.
8. **Validation par un second opérateur** (défaut : non) — **[T]** CONFIRME. Raison : la plateforme compte un ou deux
   `PLATFORM_ADMIN` ; exiger deux personnes fermerait l'issue aux cabinets d'un seul associé. Compensé par le code de
   l'opérateur à chaque geste, le journal d'administration et les points 7 et 10. Ajout, lot 11, non bloquant : un
   e-mail aux autres `PLATFORM_ADMIN` à chaque `MEMBER_SECOND_FACTOR_RESET`. À rouvrir dès trois opérateurs.
9. **Ouvrir le geste à `PLATFORM_SUPPORT`** (défaut : non) — **[T]** CONFIRME (D-fe166-1). Raison : le rôle ne porte que
   `org:read`, et sa dette (pièces d'identité visibles, STORY-105) n'est pas levée ; le geste le plus sensible de la
   console ne va pas au rôle le moins contrôlé.
10. **Limiter au cas où aucun autre associé ne peut agir** (défaut : non) — **[T]** **CHANGE : oui, avec une issue
    nommée quand tous sont bloqués** (complété le 23/12 sur la remarque du coordinateur). Raison : quand un associé peut
    le faire, il connaît la personne et le support non ; mais deux associés bloqués ensemble (vol au bureau) ne doivent
    pas fermer le cabinet. Code, dans `prospera-auth-service` (#83, avant fusion), après la porte de l'opérateur :
    - **« Peut agir »** = un autre membre `TENANT_ADMIN` de l'organisation, actif, non suspendu, non supprimé, différent
      de la cible, **dont `lastLoginAt` a moins de 30 jours** (`lastLoginAt` n'est posé qu'à l'émission d'une session,
      donc après le second facteur : `auth.service.ts`, trois appels à `touchLastLogin`). Un associé jamais connecté ou
      absent depuis 30 jours ne compte pas : aucune dérogation à demander, la réponse le cite dans `associesIgnores[]`
      et la trace le garde.
      **Précisé par B le 23/12** (`lastLoginAt` seul manquait un associé actif : le rafraîchissement d'une session et
      l'acceptation d'une invitation ne le posent pas). Ce qui compte est la **dernière activité** : la plus récente entre
      `lastLoginAt` et le dernier usage de l'une des sessions du compte, fermée ou expirée comprise. Elle se nomme
      `derniereActiviteAt`, et remplace `lastLoginAt` dans tout ce point : refus, réponse, trace. `lastLoginAt` ne change pas.
    - **S'il en reste un** : `409 UN_ASSOCIE_PEUT_AGIR`, détail `associes[] { userId, nom, lastLoginAt }`. La console
      affiche leurs noms et « Ce cabinet a un associé qui peut le faire. Le support n'agit que si chacun d'eux vous a
      dit lui-même qu'il est bloqué. »
    - **Issue** : le même appel avec `associesEmpeches[] { userId, preuve }`, une entrée **par associé cité, ni plus ni
      moins** (sinon `422 ASSOCIES_EMPECHES_INCOMPLETS`) ; `preuve` : 20 à 200 caractères, écrite pour chacun, deux
      textes identiques refusés. Pas de case à cocher : l'opérateur désigne chaque personne et écrit ce qu'il a vu.
      Règle de la procédure (point 7) : chaque associé cité a passé lui-même les deux preuves et a dit qu'il ne peut
      plus se connecter. Un associé absent, injoignable ou en conflit n'est **pas** empêché : refus, jusqu'aux 30 jours.
    - **Une seule fois** : le support réinitialise un associé, qui réinitialise les autres par sa route. Un second
      geste avec `associesEmpeches` sur la même organisation dans les 30 jours : `409 DEROGATION_DEJA_UTILISEE`.
    - **Trace**, dans la transaction : la piste du cabinet et `MEMBER_SECOND_FACTOR_RESET` portent `derogation: true`,
      `associesEmpeches[]` (qui, preuve) et `associesIgnores[]` (qui, `lastLoginAt`). E-mail à la cible **et à chaque
      associé cité ou ignoré** (« le support a réinitialisé la double authentification de … ; si vous n'êtes pas
      bloqué, appelez-nous ») : variante du modèle demandé à D, sans les mots de l'opérateur.
    - Tests e2e (les deux associés bloqués, l'associé dormant, liste incomplète, second geste), mutants, cliché
      `openapi.json`, ligne de contrat (→ A et D). Un associé décédé ou parti se traite par le changement de
      représentant du cabinet (dossier KYC). **Avant l'ouverture** : oui.
11. **Qui réinitialise un opérateur de la plateforme** (défaut : personne par cette route) — **[T]** CONFIRME (D-fe166-4,
    `COMPTE_DE_LA_PLATEFORME`). Raison : une route où un opérateur désarme un autre opérateur est une montée de
    privilège toute prête. L'opérateur se sert de ses codes de secours ; sinon, intervention de l'exploitant en base,
    tracée, décidée par l'utilisateur. Ajout : deux comptes `PLATFORM_ADMIN` au moins, codes de secours gardés hors
    ligne, avant qu'un opérateur active la sienne ; et la console lit `secondFacteurRequis` d'abord (demande à D, déjà
    ouverte).

## Ce qui change dans le code

| Point | Dépôt | Changement | Avant l'ouverture |
|---|---|---|---|
| 10 | `prospera-auth-service` (#83) | « peut agir » = autre `TENANT_ADMIN` connecté depuis moins de 30 jours ; `409 UN_ASSOCIE_PEUT_AGIR` (détail `associes[]`) ; issue `associesEmpeches[]` (une preuve par associé, `422 ASSOCIES_EMPECHES_INCOMPLETS`, une fois par 30 jours : `409 DEROGATION_DEJA_UTILISEE`) ; trace `derogation`, `associesEmpeches`, `associesIgnores` ; tests, cliché, contrat | oui |
| 10 | notification (D), console (D) | e-mail aux associés cités ou ignorés ; noms des associés et saisie d'une preuve par associé | oui |
| 7 | docs (B), console (D) | procédure du support ; phrase d'aide sous « précision » | oui (procédure) |
| 8 | `prospera-auth-service`, notification (D) | e-mail aux autres opérateurs | non (lot 11) |
| 2 | docs | écart écrit dans AD-13 | non |

## Questions pour le juriste et l'expert-comptable ([P])

- Point 1 : l'accord aux repères de secteur doit-il venir du représentant légal seul ? Une case de la lettre de mission
  signée peut-elle en tenir lieu, et qui l'enregistre alors ? Le secret professionnel de l'expert-comptable (ONECCA
  Togo) demande-t-il une forme particulière pour être levé ?
- Point 4 : 10 entreprises, 3 cabinets, 30 %, plancher 5, arrondis et une sortie par 30 jours suffisent-ils pour qu'un
  agrégat ne soit ni une donnée personnelle (entreprise individuelle, loi 2019-014) ni une information couverte par le
  secret ?
- Point 7 : le support peut-il consulter la pièce du dossier KYC pour cette vérification (finalité annoncée à la
  collecte) ? Faut-il le dire dans les conditions du service ?
- Point 3 (avec [U]) : relecture du texte de l'accord et de la clause du cabinet avant toute version `VALIDE`.

## Réservé à l'utilisateur ([U])

- Point 3 : publier le texte `VALIDE` (engagement juridique). Recommandation : après l'avis écrit du juriste.
- Point 5 : contribution des cabinets sur site. Recommandation : non en 1.0.
