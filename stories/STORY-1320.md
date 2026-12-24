# STORY-1320 : une seule règle de report au jour ouvrable pour les échéances de la paie

Status: in-progress (2026-12-24) — code écrit, tests en file. Lot 9 de C, défaut signalé par STORY-1319.

**Points :** 3 · **Dépôts :** `prospera-fiscal-service` (code et générateur des paquets), `balance-service` (source des paquets),
`platform-catalog-service`, `dossier-service` (copies) ; branche `c-report-social` partout.
**Dépend de :** STORY-1319 (branche empilée), 349 (obligations de la paie), 1236 (jours fériés), 1284 (paquets par loi de finances).

## Le défaut

L'écriture de la paie datait les deux obligations sociales au 15, sans report. La publication des jours fériés les reportait ensuite au
jour ouvrable, toutes les deux. La paie réécrite les ramenait au 15. La date dépendait donc du dernier passage.

## La règle

| Obligation | Report au jour ouvrable | Fondement | Statut |
|---|---|---|---|
| `RETENUE_IRPP` | **oui** | LPF Art. 5 et 19 ; le reversement est fixé par le LPF, Art. 27 | `A_CONFIRMER` |
| `COTISATIONS_SOCIALES` (CNSS et AMU) | **non** : la date du texte, le 15 | aucun texte de report trouvé (décret n° 2023-096/PR, Art. 6 et 32 ; dépliant « Recouvrement » de la CNSS) | `A_CONFIRMER` |

Payer tard coûte 5 % + 2 % tout de suite ; payer un peu tôt ne coûte rien.

## Ce qui doit être vrai à la fin

1. **AC-1** — Paie, puis publication des jours fériés, puis paie : la même date, pour les deux taxes, avec un 15 un samedi et un 15 férié.
2. **AC-2** — La règle est au paquet fiscal, à côté de `jourLimite`. Absente ou illisible : pas de report, et l'obligation le dit.
3. **AC-3** — Une cotisation déjà reportée à tort revient à la date du texte, avec son acte au journal.
4. **AC-4** — Un report accordé par l'administration n'est jamais écrasé, même accordé pendant le recalcul.
5. **AC-5** — Aucun paquet publié n'est réécrit : versions neuves.

## Décisions

- **D-1320-1 — `reportJourNonOuvrable`** sur `irpp.retenueALaSource.reversement` et `cnss.collecte` :
  `{ applicable, articles | motif, statut, aConfirmer }`. Un report sans article qui le fonde est illisible, donc non appliqué.
- **D-1320-2 — une seule fonction**, `echeanceEffective`, à l'écriture (catalogue et paie) et à la publication des jours fériés.
- **D-1320-3 — la règle est recopiée sur l'obligation** à la dérivation : la publication ne relit pas le paquet. L'API la rend
  (`reportJourNonOuvrable` sur l'obligation, champ ajouté, `null` pour une obligation du catalogue).
- **D-1320-4 — le stock sans copie** : le code de taxe suffit. Les cotisations ne se reportent pas ; la retenue se reporte. La prochaine
  écriture de paie pose la copie, qui fait alors foi. Aucune migration. Une cotisation déjà reportée à tort revient au texte à la
  première des deux : paie réécrite, ou publication des jours fériés de son année.
- **D-1320-5 — la publication lit aussi l'année suivante**, comme la dérivation : une échéance du 31 décembre reportée en janvier perdait
  la liste déjà publiée de l'année d'après.
- **D-1320-6 — versions** : `fiscal-tg-entreprise@2024.2`, `@2025.2`, `@2026.3` ; les surcouches zone franche, qui ne portent ni l'IRPP ni
  la CNSS, ne changent pas.

| Paquet | Fichier | sha256 |
|---|---|---|
| `fiscal-tg-entreprise@2024.2` | `paquet-fiscal-togo-2024.json` | `beaaeefa925671cc26e1b143045d5250b4c16256856e5f6b05310d64afde0fc6` |
| `fiscal-tg-entreprise@2025.2` | `paquet-fiscal-togo-2025.json` | `ed7ff53cb0f318b8cc285e00663d8aadddc22d8b3fbd02228199f1609fbff787` |
| `fiscal-tg-entreprise@2026.3` | `paquet-fiscal-togo-2026.json` | `9707a20a304c4459c947a46955368e983f76e9d058cd6064d13d38e0195a112a` |

## Au déploiement

Ordre : balance-service, dossier-service et le catalogue, puis le dépôt des trois versions par un `PLATFORM_ADMIN` et leur octroi, puis
fiscal-service. Tant qu'une organisation lit une version sans la règle (`@2026.2`), sa paie date la retenue d'IRPP au 15 et le dit
(`statut: NON_DECLARE`) : trop tôt, jamais trop tard.

## À confirmer avant la mise en service

Repris au journal de C, « Questions à l'utilisateur ou au PO » (Q-PO-1320-1 à 4) :

1. Loi n° 2011-006, Art. 17 : le délai de versement des cotisations, et un report éventuel (texte non lu).
2. Arrêté n° 002/2012, Art. 50 et 51 : même question (texte non lu).
3. La pratique de la CNSS quand le 15 n'est pas un jour ouvrable.
4. L'Art. 5 du LPF appliqué au reversement de la retenue sur les salaires (Art. 27).

Une réponse contraire se règle au paquet (une version neuve), sans code.

## Hors de cette story

- `prospera-paie-service` : sa copie du calcul social et sa déclaration CNSS rendent la date du texte, sans report. Déjà conforme.
- Aucun écran.
