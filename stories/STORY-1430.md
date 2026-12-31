# STORY-1430 : analyser les fichiers reçus avec un antivirus

Status: proposed — fiche écrite le 2026-12-26. ⛔ **Moment non décidé : avant ou après la v1.0, c’est à l’utilisateur de choisir.**

**Nature :** protection manquante, commune à plusieurs services. **Complexité :** moyenne à grande.
**Dépôts :** `document-service` d’abord (la place existe), puis chaque service qui reçoit un fichier.
**Origine :** relecture de `noterHorsProspera` (fiscal, STORY-1393) par A et C, 26/12/2026.

---

## L’état réel (lu dans `origin/dev` le 26/12/2026, sans rien exécuter)

**Aucun fichier reçu par Prospera n’est analysé aujourd’hui.**

| Service | Ce qu’il reçoit | Antivirus |
|---|---|---|
| `document-service` | pièces de la GED, espace client, extraction de pièces et de profils | la place existe, aucun outil branché |
| `kyc-service` | pièces d’identité et du cabinet ; type lu dans les octets | aucun |
| `balance-service` | balances, imports Sage, pièces de caisse et de trésorerie, documents du profil | aucun |
| `prospera-comptabilite-service` | factures, écritures, plans de comptes | aucun |
| `prospera-fiscal-service` | classeur déposé, livrable, pièce d’un accusé, paie, dépôt fait hors de Prospera | aucun |
| `bilan-service` | documents d’un dossier de financement | aucun |
| `auth-service` | fichier de l’organisation (logo) | aucun |
| `platform-catalog-service` | référentiels, déposés par Money Vibes seulement | aucun |
| `admin-panel` (BFF) | relaie les fichiers de l’espace client | aucun |

Dans `document-service` : `AntivirusPort` (`src/modules/ged/reception/controles.ts`) rend `SAINE`, `DETECTE` ou `INDISPONIBLE`, et une pièce
peut être `A_SCANNER`, `SAINE` ou `QUARANTAINE`. Mais `ged.module.ts` branche toujours `AntivirusAbsent`, qui répond `INDISPONIBLE` : toute
pièce reste « à scanner », jamais « saine ».

⚠️ À compléter avant le code : le relevé cherche les routes `multipart` de ces dépôts. Il ne couvre pas un fichier reçu autrement (adresse
signée, corps brut, base64), ni les services de l’assurance.

## Ce qui protège déjà

Selon les routes : droit exigé, taille limitée, type contrôlé, archive privée, téléchargement forcé. Cela n’arrête pas un document piégé
qu’un client envoie et qu’un comptable ouvre sur son poste.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Un fichier reçu est analysé avant qu’une autre personne puisse l’ouvrir |
| AC-2 | Fichier détecté : mis de côté, jamais téléchargeable ; la personne qui l’a envoyé et le cabinet le savent, en mots simples |
| AC-3 | Outil en panne : le fichier est gardé « à scanner », jamais dit « sain ». Ce que l’on peut faire en attendant est à décider |
| AC-4 | Une seule manière de faire pour tous les services : partir de `AntivirusPort`, ne pas en inventer une par dépôt |
| AC-5 | Les fichiers déjà reçus sont analysés aussi |
| AC-6 | L’analyse se fait chez nous ou chez le client : aucun fichier ne part vers un service extérieur |
| AC-7 | Une installation chez un client, sans internet, reçoit les mises à jour de la liste des virus, et leur âge se voit |

## À décider

- **L’utilisateur :** avant ou après la v1.0.
- **B :** l’outil, sa mémoire sur le serveur (à mesurer) et son poids dans une installation chez un client ; sa licence.
- **Fable :** peut-on ouvrir un fichier « à scanner » ? Avec quel avertissement ?
