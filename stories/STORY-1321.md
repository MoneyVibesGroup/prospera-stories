# STORY-1321 : l'alerte à l'ancienne adresse, quand un compte change d'e-mail, ne se perd plus

Status: ready-for-dev — contrat publié le 2026-12-24, arbitrage du PO du même jour (point 36), **aucun code écrit**.
Le code attend la branche `MNV-invitation-sms-b` (STORY-1174, complément du 24/12), dont il reprend `mail/remise`.

**Points :** 3 · **Dépôts :** `prospera-auth-service` (B) ; `prospera-notification-service` (D, un modèle) ; console (D, un champ).
**Complète :** STORY-124 (changement d'adresse). **Code relu :** auth `origin/dev` `0f0d90a` et la branche SMS, notification `21e11d0`.
Rien n'a été exécuté.

## 1. Le défaut

`confirmEmailChange` bascule l'adresse, puis met l'alerte en file **après** la transaction. Redis muet : un `warn`, et plus rien.
Notification muette : cinq essais, un peu plus d'une minute, puis plus rien. Le titulaire dont on a volé le compte n'est pas
prévenu, et personne ne le sait.

## 2. Ce que le code fait aujourd'hui

| Question du PO | Constat |
|---|---|
| Les sessions ouvertes | **Toutes révoquées**, dans la transaction du changement (`EMAIL_CHANGE`). Un jeton d'accès déjà émis vit encore 15 minutes au plus (`JWT_ACCESS_TTL`) : aucun service ne relit la session. |
| Le lien de changement | À usage unique, effacé à la bascule. |
| Le lien « mot de passe oublié » | **Reste valable** jusqu'à une heure (`PASSWORD_RESET_TTL`), alors qu'il est parti à l'ancienne adresse. |
| Le défi du second facteur | Survit cinq minutes : une connexion commencée avant la bascule ouvre une session après elle. |
| Changer son mot de passe | **N'annule pas** une demande de changement d'adresse en cours. Réinitialiser le mot de passe, si. |
| Un journal garde-t-il l'ancienne adresse ? | **Oui : `outbox_events`**, la boîte d'envoi d'auth. Chaque `identity.user.registered` et `identity.user.updated` y reste, adresse en clair, **sans aucune limite de durée**. |
| Les autres traces dans auth | `admin_audit_logs` ne tient que des identifiants. Un travail d'e-mail en échec reste dans Redis, sans limite, avec l'adresse (aucun `removeOnFail`). |
| Un travail en échec garde-t-il un lien **encore valable** ? | **Oui.** Le travail s'arrête après un peu plus d'une minute, ou au premier refus définitif, et le lien y reste en clair : 7 jours pour l'invitation d'un client, 72 h pour celle d'un membre, 24 h pour la vérification d'adresse, 1 h pour le mot de passe oublié et le changement d'adresse. Une invitation ou un lien de mot de passe suffit à prendre le compte. Mongo n'en garde que l'empreinte. |
| Hors d'auth | Notification garde l'adresse d'un envoi pris en charge : 13 mois par défaut au journal, sans limite dans `audit_envois` (la preuve d'envoi). |

## 3. Le contrat

### 3.1 Champ neuf `derniereAlerte`

Sur `members[]` de `GET /admin/organizations/{id}` et sur chaque compte de `GET /admin/users` :

```json
"derniereAlerte": {
  "type": "CHANGEMENT_EMAIL",
  "etat": "ECHOUEE",
  "motif": "NOTIFICATION_INDISPONIBLE",
  "le": "2026-12-27T09:12:00.000Z",
  "changementLe": "2026-12-24T09:12:00.000Z",
  "ancienneAdresse": "ancienne@exemple.tg"
}
```

- `etat` et `motif` : les valeurs de `derniereRemise` (`EN_COURS`, `ACCEPTEE`, `ECHOUEE`). `EN_COURS` couvre toutes les
  nouvelles tentatives. `ACCEPTEE` = **remise au service d'envoi**, jamais « reçue ».
- `motif` et `ancienneAdresse` : `null` sauf pour `ECHOUEE`.
- `null` : aucun changement d'adresse depuis 30 jours.
- **Plusieurs changements en 30 jours** : la dernière alerte `ECHOUEE` s'il y en a une, sinon la plus récente. Un second
  changement ne cache donc pas l'échec du premier.
- **Qui le reçoit** : `PLATFORM_ADMIN` et `PLATFORM_SUPPORT`. Pour tout autre rôle, la clé est **absente**. Sur la ligne de son
  propre compte aussi, pour un opérateur.
- **L'auteur du changement n'en sait rien** : ni la réponse de la confirmation, ni son profil, ni `GET /users` du cabinet ne changent.

### 3.2 Route neuve : vérifier l'ancienne adresse de quelqu'un qui conteste

`POST /admin/users/{id}/ancienne-adresse/verification`, corps `{ "adresse": "…" }`, mêmes deux rôles, 10 appels par minute.
Réponse `200 { "resultat": "CONFIRMEE" | "DIFFERENTE" | "INCONNUE" }`.

- `CONFIRMEE` : le compte a porté cette adresse, et l'a quittée depuis 30 jours au plus.
- `INCONNUE` : aucune ancienne adresse à comparer (aucun changement récent, ou compte semé au démarrage, qui n'a pas d'événement).
- La réponse ne donne jamais l'adresse. Son corps ne va dans aucun journal. `404` : compte inconnu ; `403` sur son propre compte.

**Chaque essai laisse une ligne dans `admin_audit_logs`**, écrite avant la réponse :

| Champ | Valeur |
|---|---|
| `actorId` | l'opérateur |
| `targetUserId` | le compte interrogé |
| `at` | l'heure de l'essai |
| `action` | `MEMBER_OLD_EMAIL_CHECKED` (valeur neuve) |
| `resultat` (champ neuf) | `CONFIRMEE`, `DIFFERENTE`, `INCONNUE`, ou `REFUSEE` quand la limite est atteinte |
| `organizationId` | l'organisation que la connexion du compte retient ; **absent** pour un compte sans appartenance active (un opérateur) |

- **Jamais l'adresse essayée ni l'adresse gardée**, ni leur empreinte, ni dans la ligne ni dans un journal technique.
- **Limite : 5 essais par heure pour un même opérateur sur un même compte.** L'heure part du premier essai ; un essai refusé ne la prolonge pas.
  Au-delà, `429` avec l'en-tête `Retry-After` (secondes restantes) et ce corps :

```json
{
  "statusCode": 429,
  "error": "Too Many Requests",
  "message": "Trop de vérifications pour ce compte. Réessayez plus tard.",
  "code": "TROP_DE_VERIFICATIONS",
  "debloqueLe": "2026-12-24T10:12:00.000Z"
}
```

- Un essai refusé est tracé (`REFUSEE`) et ne compare rien : la réponse ne dit pas si l'adresse était la bonne.
- **Pas de trace, pas de réponse** : si la ligne ne peut pas s'écrire, ou si la limite ne peut pas se vérifier, `503 VERIFICATION_INDISPONIBLE`,
  sans `resultat`. Cela vaut aussi pour un essai refusé.
- Un corps mal formé (`400`), un compte inconnu ou le sien (`404`, `403`) ne compare rien : ni compté, ni tracé. La garde de 10 appels par
  minute reste devant ; son `429` à elle n'a pas de `code` et n'est pas tracé.
- **Qui lit ces lignes** : `GET /admin/organizations/{id}/audit` les rend aux rôles `PLATFORM_ADMIN` et `PLATFORM_SUPPORT` seuls, jamais au
  compte interrogé. Pour les autres, elles sont absentes, du `total` aussi : `CONFIRMEE` leur apprendrait le changement (AC-7).

### 3.3 E-mail aux opérateurs à l'échec définitif

À 72 heures, chaque `PLATFORM_ADMIN` actif reçoit le modèle neuf `alerte-changement-email-echec` (D, e-mail, fr et en, sans
surcharge) : variables `nom` (l'opérateur), `membre`, `motif`. **Aucune adresse, aucun lien** : l'ancienne adresse se lit sur la fiche.
Le compte dont l'adresse a changé n'est jamais destinataire, même s'il est opérateur.

**`membre` est un nom, jamais une adresse** : prénom et nom du compte ; s'il n'en a pas, un libellé neutre (fr : « un utilisateur sans nom » ;
en : « an unnamed user »).

**`motif` est écrit par auth** : une phrase courte, dans la langue de l'envoi, **sans point final** (le modèle le met), jamais le code technique
(celui-ci ne se lit que dans `derniereAlerte`).

| Code | fr | en |
|---|---|---|
| `CANAL_NON_CONFIGURE` | l'envoi d'e-mails n'est pas configuré | e-mail sending is not configured |
| `PASSERELLE_NON_CONFIGUREE` | la passerelle d'envoi n'est pas configurée | the sending gateway is not configured |
| `PASSERELLE_DESACTIVEE` | la passerelle d'envoi est désactivée | the sending gateway is disabled |
| `DOMAINE_NON_VERIFIE` | le domaine d'envoi n'est pas vérifié | the sending domain is not verified |
| `NOTIFICATION_INDISPONIBLE` | le service d'envoi n'a pas répondu | the sending service did not respond |
| `ENVOI_REFUSE` | le service d'envoi a refusé le message | the sending service refused the message |

Auth envoie aujourd'hui tous ses messages en français (`langue: 'fr'` dans `notification.client.ts`) : aucun compte ne porte de langue. La
phrase anglaise est prête, la même valeur de `langue` choisit le modèle et le motif.

## 4. Ce qui doit être vrai à la fin

1. **AC-1** — L'alerte est écrite dans la transaction du changement. Transaction annulée : aucune alerte. Redis arrêté : l'alerte part quand même.
2. **AC-2** — Notification muette : essais immédiat, puis après 1, 5, 30 minutes et 2 heures, puis toutes les 6 heures, jusqu'à 72 heures. Le
   changement n'est ni bloqué ni annulé. Un même envoi n'arrive pas deux fois.
3. **AC-3** — Remise acceptée : l'adresse est effacée de l'alerte dans la même écriture. Échec définitif : elle y reste, 30 jours au plus après le changement.
4. **AC-4** — 30 jours après un changement, plus aucune ancienne adresse dans auth, boîte d'envoi comprise, y compris pour les changements d'avant cette story.
5. **AC-5** — Échec définitif : les opérateurs reçoivent un e-mail, le compte concerné jamais ; `derniereAlerte` dit `ECHOUEE`.
6. **AC-6** — Deux changements de suite, le premier en échec : la fiche montre l'échec.
7. **AC-7** — Un marketeur, un auditeur, un membre du cabinet et l'auteur du changement ne voient rien.
8. **AC-8** — Après la bascule, un lien « mot de passe oublié » demandé avant rend 400, et un défi de second facteur ouvert avant est refusé.
9. **AC-9** — Changer son mot de passe annule la demande de changement d'adresse en cours et le lien « mot de passe oublié » en cours.
10. **AC-10** — Aucun travail d'e-mail fini ou définitivement en échec ne reste dans Redis, ni adresse ni lien, y compris le stock d'avant et les
    travaux déjà en file au déploiement. Les cinq essais, `derniereRemise` (invitations) et les 72 heures de l'alerte marchent comme avant.
    **À livrer avant le reste de la story** : une petite correction à part.
11. **AC-11** — L'e-mail aux opérateurs dit le motif en clair. Essai : chaque code du type a sa phrase en fr et en en, un code neuf sans phrase ne
    compile pas, et la variable envoyée ne contient aucun code (ni majuscules soulignées, ni nom de service) ni point final, en fr comme en en.
    `membre` ne contient jamais d'adresse, même pour un compte sans nom.
12. **AC-12** — Chaque vérification laisse une ligne et une seule : opérateur, compte, heure, `resultat` égal à la réponse. Essais : les trois
    réponses, et un compte sans organisation.
13. **AC-13** — **Aucune adresse dans la trace ni au journal.** Essai de bout en bout, avec une adresse gardée et une adresse essayée reconnaissables,
    pour les trois réponses, le 429, le 400 et les deux 503 : ni l'une ni l'autre, ni leur empreinte SHA-256, en minuscules comme dans la casse
    saisie, dans le document brut de `admin_audit_logs` ni dans toute la sortie du journal. L'essai est rouge si l'adresse est ajoutée à la ligne ou à un message.
14. **AC-14** — Le 6e essai de l'heure rend `429 TROP_DE_VERIFICATIONS`, `Retry-After` entre 1 et 3600 et `debloqueLe`, laisse une ligne `REFUSEE`
    et ne lit pas l'ancienne adresse. Essais : une bonne adresse au 6e essai n'est pas confirmée ; un autre opérateur, ou un autre compte, n'est pas
    bloqué ; six appels en même temps donnent cinq réponses et un refus ; après une heure, la vérification reprend.
15. **AC-15** — Écriture de la trace en échec, ou Redis muet : `503 VERIFICATION_INDISPONIBLE`, aucun `resultat` dans le corps. Essai aussi au 6e appel.
16. **AC-16** — Un auditeur, un marketeur et le compte interrogé ne trouvent pas ces lignes dans le journal de l'organisation, et leur `total` ne les compte pas.

## 5. Décisions

- **D-1321-1 — une table `alertes_compte`** : `{ userId, type, destinataire, remise: { ref, etat, motif, le }, changementLe, essais,
  prochainEssaiLe, expireLe }`. `expireLe` = changement + 30 jours, effacé par un index TTL.
- **D-1321-2 — un relais sur le modèle de celui de la boîte d'envoi**, qui appelle notification **sans passer par Redis** : c'est la panne de
  Redis qui perdait l'alerte. Il réserve la ligne (`prochainEssaiLe` avancé d'une écriture atomique) avant d'envoyer, pour tenir à plusieurs
  instances. `cleIdempotence` = `remise.ref`. Tout refus se réessaie jusqu'à 72 heures, même un refus dit définitif.
- **D-1321-3 — l'ancienne adresse se relit dans `outbox_events`, sans empreinte** : le PO ne la demandait que si aucun journal ne la gardait.
  L'adresse y reste donc en clair 30 jours au lieu d'une empreinte ; aucune route ne la rend, § 3.2 ne fait que comparer.
- **D-1321-4 — la règle des 30 jours s'applique à la boîte d'envoi** : le relais retire `payload.email` des événements `identity.user.*`
  **envoyés** dont l'adresse n'est plus celle du compte et qu'un événement plus récent a remplacée depuis 30 jours. Un événement `PENDING`
  ou `FAILED` n'est pas touché. Aucun code d'auth ne relit un événement envoyé.
- **D-1321-5 — l'e-mail aux opérateurs passe par la même table** (`type: ECHEC_AUX_OPERATEURS`, une ligne par opérateur, son `userId` et non son
  adresse), avec les mêmes essais. Son propre échec s'écrit en `error`, sans adresse, et n'en déclenche pas d'autre. Ce type ne se lit pas dans `derniereAlerte`.
- **D-1321-6 — les liens de l'ancienne adresse meurent avec elle** (AC-8, AC-9), dans la transaction : même défaut, corrigé à la source.
- **D-1321-8 — un travail en échec définitif est effacé aussitôt** (AC-10), pas gardé quelques jours : une durée laisserait un lien valable, et
  BullMQ n'applique une durée qu'au passage du travail suivant. La règle se pose une fois, sur l'exécutant de la file, pas à chaque mise en
  file ; au démarrage, il efface les travaux finis et en échec déjà là. Rien n'est perdu : aucun code ne relit un travail en échec, l'état des
  remises vit dans Mongo, l'alerte se reprend depuis `alertes_compte`, et le `warn` garde le nom, l'identifiant et la cause.
- **D-1321-9 — les 72 heures et les 30 jours se règlent par configuration**, avec ces valeurs par défaut : si le juriste demande autre chose, on
  change un réglage, pas le code.
- **D-1321-10 — la trace entre dans `admin_audit_logs` tel qu'il est, à deux ajouts près** : `resultat`, et `organizationId` facultatif, car un
  opérateur n'a pas toujours d'organisation. Le type d'écriture ne permet cette absence qu'à `MEMBER_OLD_EMAIL_CHECKED` ; les autres actes l'exigent
  toujours. `AdminAuditService.record` demande une session : la ligne est écrite dans une transaction, et la réponse part après son `commit`.
  Les lignes sans organisation ne se lisent aujourd'hui qu'en base : aucune route ne rend le journal par compte.
- **D-1321-11 — la limite reprend le compteur Redis des renvois d'invitation** (`incr`, puis `expire` au premier essai), clé
  `ancienne-adresse:verification:{opérateur}:{compte}`, identifiants seuls. `@Throttle` ne peut pas la porter : il compte par IP, et toute la
  console passe par la même. **Trois écarts avec l'existant** : `Retry-After` et `debloqueLe` se lisent dans la durée restante de la clé (aucun quota
  Redis d'auth ne les donne aujourd'hui) ; une clé restée sans échéance la reçoit à l'essai suivant, sinon le blocage serait sans fin ; Redis muet
  **refuse** au lieu de laisser passer, parce que cette limite protège une donnée. `debloqueLe` est déjà relayé par le filtre d'erreurs.
- **D-1321-12 — `req.body.adresse` s'ajoute à la liste `redact` du journal**, à côté de `password`, `token` et `code` : le corps n'y va pas
  aujourd'hui, la règle tient si cela change.
- **D-1321-7 — pas de SMS de secours** : décision après un mois d'échecs comptés (**[U]**, dépense).

## 6. Au déploiement

Ordre : le modèle de D, puis auth, puis la console. Sans le modèle, l'e-mail aux opérateurs échoue et se réessaie ; la fiche dit déjà l'échec.
Le premier passage du relais nettoie les anciennes adresses déjà présentes dans la boîte d'envoi. Le stock de travaux en échec
s'efface au démarrage (AC-10), sans geste à la main.

**Console (D)** : le BFF `admin-panel` remplace aujourd'hui tout `429` d'auth par un message générique, sans `code` ni `Retry-After`
(`rethrowUpstreamError`). Pour cette route, il doit relayer `code`, `debloqueLe` et `Retry-After`, et le `503 VERIFICATION_INDISPONIBLE`. L'écran du journal reçoit une
action neuve, `MEMBER_OLD_EMAIL_CHECKED`, et son `resultat`.

## 7. Points ouverts

- **À ajouter après la réunion de #83, #85 et #86** (suite d'AC-10) : la ligne de journal « Envoi abandonné » nomme le compte ou l'accès concerné, sauf
  pour les e-mails du second facteur réinitialisé et ceux du changement de dirigeant (STORY-1316). Leurs travaux ne portent pas encore
  `compteId` : la ligne dit l'organisation, ou « compte non précisé » pour un opérateur.
- **Q-1321-1 (juriste, point 36)** — garder 30 jours l'ancienne adresse se justifie-t-il au regard de la loi 2019-014, et faut-il le dire dans la politique de confidentialité ?
- **Q-1321-2 (juriste)** — la règle des 30 jours ne vaut que dans auth. Lu par D dans le code de notification : le journal `envois` garde l'adresse
  13 mois par défaut, réglable ; la preuve `audit_envois` la garde en clair et sans fin. **Question** : une durée de 3 ans après la fin de la
  relation, 5 ans au plus, convient-elle, et faut-il plus court pour l'ancienne adresse d'un compte dont l'e-mail a changé ? Sa réponse ne
  bloque que la purge d'`audit_envois`, chez D. **Le code d'auth ne l'attend pas** : 72 heures et 30 jours (point 36), réglables (D-1321-9).
