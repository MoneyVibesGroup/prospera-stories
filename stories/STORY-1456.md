# STORY-1456 : La connexion compte les échecs, plus les réussites

Status: in-progress. Fiche écrite le 2026-12-30 par D. Arbitrée par Fable le 30/12/2026, par délégation de l'utilisateur.
**Complexité :** moyenne. **Dépôts :** `prospera-auth-service`, puis les écrans (cabinet, espace client, console, coque).
**Dépend de :** STORY-1403 (#113 d'auth), STORY-1451 (même branche), FE-072 (l'adresse du navigateur).
**Remplace :** le critère « 5 connexions par minute et par adresse » de STORY-005.

---

## Pourquoi

La limite d'origine comptait toutes les connexions d'une adresse, même justes. Un bureau partage une seule adresse : à
8 h, la sixième personne qui arrivait était refusée. Et une personne suspendue lisait « identifiants invalides » : elle
retapait un mot de passe juste.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dix personnes d'un même bureau se connectent la même minute : dix réussites. La 31e demande de la minute reçoit 429 |
| AC-2 | Cinq mots de passe faux en 15 minutes, même compte et même adresse : 15 minutes de pause, même avec le bon mot de passe. Les collègues continuent |
| AC-3 | Trente échecs en 15 minutes depuis une adresse, tous comptes confondus : 15 minutes de pause pour cette adresse |
| AC-4 | Vingt échecs en une heure sur un compte, d'où qu'ils viennent : une heure de pause, sauf depuis une adresse où ce compte s'est déjà connecté dans les 30 derniers jours |
| AC-5 | Une adresse e-mail sans compte reçoit exactement les mêmes réponses qu'une adresse avec compte |
| AC-6 | Vingt demandes envoyées ensemble : cinq comparaisons de mot de passe au plus |
| AC-7 | Une réussite efface les échecs de ce compte depuis cette adresse, et rien d'autre |
| AC-8 | Redis arrêté : la connexion reste ouverte, la limite par minute reste seule |
| AC-9 | « Mot de passe oublié » mené au bout lève la pause du compte, à l'adresse d'où la personne le fait, et là seulement |
| AC-10 | La suspension est dite seulement après un mot de passe juste. Avant, et au renouvellement, la réponse reste le 401 commun |
| AC-11 | Chaque écran rend la vraie raison : pause, compte suspendu, organisation suspendue. Aucun ne dit alors « identifiants invalides » |
| AC-12 | Chaque écran transmet à auth l'adresse du navigateur, et un en-tête forgé par le navigateur ne change rien |

## Le contrat

| Statut | Code | Avec |
|:--:|---|---|
| 429 | `CONNEXION_EN_PAUSE` | `debloqueLe`, en-tête `Retry-After`, phrase avec la durée |
| 429 | aucun | plus de 30 demandes par minute depuis ce réseau |
| 403 | `COMPTE_SUSPENDU` | la phrase dit de voir un administrateur |
| 403 | `ORGANISATION_SUSPENDUE` | la phrase dit de prévenir Money Vibes |

`debloqueLe` et `essaisRestants` sont écrits **à côté** du code, pas dans un objet `details`.
Par minute et par adresse : connexion 30, second facteur 30, acceptation d'invitation 20.
Une adresse IPv6 compte pour son réseau /64.

## ⛔ Avant de livrer cette version d'auth à un client

Sans l'AC-12, auth ne voit que l'adresse du serveur de l'écran : une seule personne pourrait mettre tout le monde en
pause. Il faut donc, dans cet ordre :

1. les écrans qui transmettent l'adresse ;
2. `TRUSTED_PROXIES` d'auth qui désigne le serveur de chaque écran, joignable seulement par le proxy ;
3. une preuve de bout en bout : deux navigateurs d'adresses différentes, et un `X-Forwarded-For` forgé sans effet.

## Hors périmètre

- Une personne en déplacement, dont le compte est visé et qui n'a pas accès à sa messagerie, attend la fin de l'heure.
- `users/me/password` et `users/me/email` comptent encore cinq demandes par adresse : à compter par utilisateur, plus tard.
