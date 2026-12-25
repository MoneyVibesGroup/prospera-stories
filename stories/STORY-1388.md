# STORY-1388 : noter un appel ou une visite (« Noter l'appel »)

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

**Épic :** EPIC-213 (retrouver un dossier, répondre) — **Dépôt :** `prospera-sinistres-service` — **Groupe :** C (poste 2).
**Branche :** `MNV-1388`, base `MNV-1385` (PR #60), PR `[poste 2]` non fusionnée.
**Demandes :** fiche PRA-102 (Q-102-2), écran Guichet de la maquette assurance (« Appels et visites du jour »).
**Hors périmètre :** le paiement ; l'écran (`prospera-app`) ; ouvrir la réclamation (STORY-1326 le fait) ; marquer une pièce reçue au dossier (`ged` le fait) ; envoyer un message.

## Ce qui doit être vrai à la fin

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `POST sinistres/contacts` note un appel, une visite, un WhatsApp ou un e-mail : date et heure (jamais future), canal, qui (assuré, victime, ayant droit, tiers, courtier, autre), objet d'une liste fermée et versionnée, texte court (200 caractères), suite ; rattaché à un dossier (identifiant), à une `DEC-`, ou à rien ; une clé d'idempotence évite le doublon | un test par cas |
| AC-2 | « Transmis au gestionnaire » crée une tâche pour le gestionnaire **actuel** du dossier (elle le suit s'il change) ; sans gestionnaire, elle est « à attribuer » | tests |
| AC-3 | « Rappel promis » crée un rappel pour l'agent, daté (saisi, sinon le jour ouvré suivant) | tests |
| AC-4 | Tâches et rappels ouverts se lisent dans `GET sinistres/echeancier` (bloc `contacts`, à part des délais) ; « fait » les retire | tests des droits et de la portée |
| AC-5 | « Conteste le montant » **propose** une réclamation (motif, canal, qualité pré-remplis) à qui peut la saisir ; rien n'est ouvert | contre-preuve : aucune réclamation créée |
| AC-6 | `GET sinistres/contacts` : la liste d'un jour (celle de l'agent ou de tous ceux de sa portée), compteurs appels, visites, pièces prises | tests |
| AC-7 | `GET sinistres/dossiers/{id}/contacts` : l'historique ; la fiche d'appel les montre dans « Échanges et relances » (jamais le texte) | tests |
| AC-8 | Chaque contact rattaché écrit une ligne à la piste du dossier, avec l'agent ; la version du dossier et sa dernière action ne bougent pas | tests |
| AC-9 | Droits `sinistres:contact:noter` et `sinistres:contact:consulter` (accueil, gestionnaires, responsable) ; portée respectée ; hors portée : introuvable | contre-preuves |
| AC-10 | Santé : sur un dossier corporel, sans le droit, ni texte ni nom de victime ; la liste du jour ne les porte jamais. Fraude : un mot qui l'évoque est refusé à la saisie | tests |
| AC-11 | Schémas de réponse publiés dans l'OpenAPI et respectés | `ajv` |

## Décisions (défaut appliqué)

- **D-1388-1** — Objets (version 2026.1) : où en est mon dossier, dépôt de pièces, quand serai-je réglé, conteste le montant, déclarer un sinistre, renseignement, autre. « Conteste le montant » est un **objet** : c'est lui qui propose la réclamation, quelle que soit la suite.
- **D-1388-2** — Noter un contact ne change ni la version du dossier ni sa « dernière action » : un appel reçu ne doit pas cacher un dossier muet ni gêner la saisie du gestionnaire.
- **D-1388-3** — « Transmis au gestionnaire » et « Pièce reçue » exigent un dossier. « Pièces prises » compte les contacts de suite « Pièce reçue » ; la réception de la pièce reste à `ged`.
- **D-1388-4** — Délais par défaut (paramètres) : tâche et rappel au jour ouvré suivant.
- **D-1388-5** — Une tâche ou un rappel se marque fait par son destinataire ou par le responsable ; l'acte est tracé.
- **D-1388-6** — L'accueil lit son propre échéancier (pour ses rappels) avec `sinistres:contact:noter`, sans la corbeille (amende D-1385-4).
- **D-1388-7** — Le nom de l'agent vient du registre des gestionnaires ; sinon il est absent (demande à `auth-service` déjà au journal).

## Questions au PO

- **Q-PO-1388-1** — La liste d'objets convient-elle ? Défaut : D-1388-1.
- **Q-PO-1388-2** — La direction et l'audit doivent-ils lire les contacts ? Défaut : non (accueil, gestionnaires, responsable).
- **Q-PO-1388-3** — Un appel doit-il compter comme action sur un dossier muet ? Défaut : non (D-1388-2).
