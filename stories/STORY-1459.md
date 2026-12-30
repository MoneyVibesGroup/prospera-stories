# STORY-1459 : ne pas proposer l'invitation d'un salarié quand l'espace du déclarant n'est pas réglé

Status: proposed. Fiche écrite le 2026-12-30 par A ; contrat figé par C le même jour. C fait le service, A fait
l'écran (`prospera-frontend-expert-comptable` #243).
**Complexité :** petite. **Dépôts :** `prospera-fiscal-service` (C), `prospera-frontend-expert-comptable` (A).
**Dépend de :** fiscal #118. **Pour :** la première installation chez un client.

---

## Pourquoi

L'e-mail d'invitation porte l'adresse de l'espace du déclarant (`ESPACE_DECLARANT_URL`). Une installation chez un client ne règle pas
cette adresse (STORY-1374). Aujourd'hui, sans elle, le service enregistre quand même l'invitation et la note « échec d'envoi » ; un
rappel est consommé pour rien. La personne croit avoir invité son salarié.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Sans `ESPACE_DECLARANT_URL`, inviter et rappeler sont refusés AVANT toute écriture : code `INVITATIONS_INDISPONIBLES`, phrase claire, aucune invitation créée, aucun rappel consommé, aucun e-mail |
| AC-2 | `GET …/disponibilite`, à côté des routes d'invitation, rend `{ disponible: true \| false }`, avec le même droit que la liste. La liste garde sa forme |
| AC-3 | Accepter, décliner et révoquer ne changent pas |
| AC-4 | L'écran ne propose pas d'inviter ni de rappeler quand ce n'est pas disponible, et dit pourquoi en une phrase. La liste des invitations reste lisible |
| AC-5 | Avec le réglage posé, rien ne change |

## Contrat du service

- `GET /dossiers/:dossierId/invitations/disponibilite` rend `{ disponible: true | false }`, même accès que la liste.
- `POST /dossiers/:dossierId/invitations` et `POST /invitations/:id/rappel` : `409 INVITATIONS_INDISPONIBLES`, sans `details`, avant toute
  écriture.

## L'écran

Maquette : `prototypes/prospera-prototype.html`, Atelier, « Impôts et taxes », « Implantations et redevables », bloc STORY-1459.

- Indisponibles : ni formulaire ni bouton de rappel. Une phrase dit pourquoi, au-dessus de la liste. Une personne sans le droit
  d'inviter lit la même phrase : demander ce droit ne servirait à rien.
- Pas encore de réponse, ou lecture en échec : l'écran n'affirme ni l'un ni l'autre, rien ne part, et « Réessayer » repose la question.
  En échec, « Inviter » et « Envoyer un rappel » ne sont pas proposés avant « Réessayer ».
- Refus à l'envoi alors que la lecture disait oui : « Rien n'est parti et rien n'a été enregistré », puis les deux gestes disparaissent.
  Un rappel ainsi refusé n'est pas compté comme fait.

## Hors périmètre

Ouvrir l'espace du déclarant dans une installation chez un client.
