# STORY-1458 : une restauration remet aussi les messages entre services au même instant

Status: proposed  <!-- réservée le 2026-12-30 par le groupe B, après une question du groupe A (STORY-1432) -->

**Epic :** EPIC-153 (sauvegardes et restauration) · **Groupe :** B (moteur d'installation)
**Dépôts :** `prospera-plateforme` (gabarits de sauvegarde, de restauration et de test), `agent-instance`
**S'appuie sur :** STORY-1196 (sauvegarder), STORY-1197 (restaurer), STORY-1399 (restaurer après une mise à jour), STORY-1432
(un message plus ancien que l'état en place est ignoré), AD-16.

## Le constat

Lu dans le code le 2026-12-30 (`agent-instance` 8d4b745, `prospera-plateforme` dev). **Pas encore reproduit sur une pile.**

- Une restauration remet MongoDB et MinIO à l'instant de la sauvegarde. Toutes les bases d'un espace sont dans un seul MongoDB,
  prises et rejouées ensemble : une base ne revient jamais seule en arrière.
- Kafka n'est ni sauvegardé, ni vidé, ni arrêté (`nonSauvegardes`, `sansSuspension` de `sauvegardes.json`). Il garde ses messages
  et la position de lecture de chaque service, donc l'état de l'instant de la **restauration**.
- D-1196-2 dit que l'outbox et l'époque suffisent. L'outbox ne renvoie que ses lignes `PENDING` ; une ligne `SENT` ne repart pas.
  Les `eventId` lus (`dossier-service`) sont des `randomUUID()` : l'époque n'y entre pas, et elle ne réglerait pas ce qui suit.

Soit T0 l'instant de la sauvegarde et T1 celui de la restauration.

1. **Un message perdu.** `dossier-service` publie un changement juste avant T0 (`SENT`) ; `balance-service` ne l'a pas encore lu à
   T0, et le lit après. Après la restauration, la base de balance ne l'a plus, la position de lecture l'a dépassé et l'outbox ne
   le renvoie pas. Les deux services diffèrent jusqu'au prochain changement de ce dossier.
2. **Un message d'un passé effacé.** Un service arrêté ou en retard à T1 n'a pas lu des messages publiés entre T0 et T1. Il les
   lit après la restauration : il applique la version 12 d'un dossier que `dossier-service` a ramené à la version 10. Depuis
   STORY-1432, les versions 11 et 12 suivantes, les vraies, sont ignorées ou jugées déjà vues. Le cas est probable : on restaure
   souvent parce qu'un service ne marche plus.

Personne n'est prévenu : la restauration dit « réussie ». Le retour d'une version `AVEC_PERTE` passe par le même chemin.

Redis (`redis-donnees`) a la même question : une tâche mise en file entre T0 et T1 peut viser un enregistrement qui n'existe plus.

## Voies à mesurer avant d'écrire

- **V1 — Kafka entre dans le jeu de sauvegarde** : le volume `kafka-donnees` pris au même instant que MongoDB, services suspendus,
  et rejoué avec lui. Les messages, les positions et les schémas de Karapace redeviennent ceux de T0. À mesurer : la taille, la
  durée ajoutée à la suspension horaire, et si une copie prise Kafka en marche se relit sans perte (sinon, un arrêt bref).
- **V2 — Kafka vidé, puis l'outbox renvoyée** : les lignes `SENT` d'une fenêtre avant T0 repassent `PENDING`. Les services
  dédoublonnent par `eventId`. Touche chaque base de service, et ne rend pas les messages sans outbox.
- ⛔ Écarté : reculer seulement les positions de lecture. Les messages d'entre T0 et T1 seraient rejoués, ce qui aggrave le cas 2.

Préférence du groupe B : V1, si la mesure le permet. Elle ne demande rien aux services.

## Critères d'acceptation

1. Un message publié avant T0 et lu après T0 est appliqué après la restauration.
2. Un message publié entre T0 et T1 et pas encore lu n'est jamais appliqué après la restauration.
3. Après la restauration, un changement de dossier est appliqué par tous les services qui le lisent, au premier essai.
4. Les tâches de Redis nées entre T0 et T1 ne s'exécutent pas ; celles d'avant T0 qui comptent sont nommées, avec leur sort.
5. Une restauration arrêtée au milieu laisse tout arrêté, Kafka compris (règle de STORY-1399).
6. Le test mensuel relit aussi cette partie du jeu ; un jeu d'avant cette story reste restaurable, et le résultat dit que les
   messages n'ont pas été remis au même instant.
7. La durée de la suspension horaire est mesurée avant et après, sur une base de taille réaliste.
8. Prouvé sur une pile réelle : les cas 1 et 2 d'abord **reproduits** sans le correctif, puis corrigés.

## Place

À faire **avant la première installation chez un client**. Après, une restauration laisserait des écarts entre services que
personne ne verrait. Aucun client n'est installé à ce jour, donc aucune donnée n'est à rattraper.
