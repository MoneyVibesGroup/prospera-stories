# STORY-1361 : la comptabilité dit à l'IA ce qui est vraiment arrivé à ses propositions

Status: in-progress  <!-- fiche écrite le 2027-01-01 par le groupe B ; partie auth codée, partie comptabilité à écrire -->

**Épic :** EPIC-256 (la boucle d'apprentissage) · **Groupe :** B · **Complexité :** moyenne
**Dépôts :** `prospera-auth-service` (identité de service `IA`, **fait** : 5c67a48), `prospera-comptabilite-service` (**reste**)
**Contrat :** `contrats/ia/faits/realite.constatee.v1.schema.json` (`contrats-ia-v20`), **inchangé**
**S'appuie sur :** STORY-1274 (la boucle locale), STORY-1279 (imputation proposée), STORY-1280 (lettrage proposé), STORY-1147
(clôture du mois). **Après :** la suite comptabilité #105.

## Le constat

Lu dans `prospera-comptabilite-service` (03ad607) et `prospera-ia-service` (7a71e2f).

- `ia` écoute `comptabilite.realite.constatee`. **Personne ne le publie.** Toute proposition reste « en attente », et la confiance
  affichée n'est jamais ajustée. C'est sans danger, mais la boucle ne sert à rien.
- Deux capacités de la comptabilité apprennent : l'imputation et le lettrage (horizon de 90 jours, clôture attendue).
- La comptabilité garde ce qu'il faut : la valeur proposée, la valeur retenue, la décision, l'écriture ou les lignes visées
  (`propositions_au_brouillard`, `lettrages_proposes`).

## Quelles propositions

Celles qui viennent de l'IA (`provenance.ia.propositionId`) **et** qu'une personne a décidées : acceptées, modifiées, rejetées.
Jamais une proposition d'une règle ou de la mémoire du cabinet, ni une proposition échue, écartée ou remplacée sans décision.

## L'imputation

Un brouillard n'est pas une réalité : tant que l'écriture n'est pas validée, rien ne part.

**Retrouver la ligne.** Une correction du brouillard peut déplacer les lignes, le numéro ne suffit donc pas. On recalcule
`empreinteDeLaLigne` de chaque ligne avec le compte d'avant la proposition (`compteActuel`), et on compare à l'empreinte gardée.
Plusieurs lignes : celle du même numéro, sinon aucune. Aucune : on ne devine pas.

| Ce qui arrive | `issue` |
|---|---|
| Le compte validé est celui de la proposition | `PROPOSITION_CONFIRMEE` |
| Il diffère de la proposition, et c'est ce que la personne avait retenu (ou laissé, après un rejet) | `DECISION_CONFIRMEE` |
| Ni l'un ni l'autre | `AUTRE_VALEUR` |
| Ligne introuvable, écriture abandonnée ou contre-passée | `NON_OBSERVABLE` |

Les champs comparés sont ceux que `ia` compare pour la même capacité.

Une contre-passation ne dit pas **pourquoi** : un doublon se contre-passe comme un mauvais compte, et rien ne relie l'écriture
juste à l'ancienne. Dire « la proposition était fausse » serait une invention.

**Quand.** À la validation, seulement si le résultat n'est pas une simple confirmation de la décision ; à la contre-passation ; puis
à la clôture du mois, pour toutes.

## Le lettrage

| Ce qui arrive | `issue` |
|---|---|
| Accepté, et le lettrage tient encore | `PROPOSITION_CONFIRMEE` |
| Accepté, puis délettré | `AUTRE_VALEUR` |
| Rejeté, puis les mêmes lignes lettrées ensemble | `PROPOSITION_CONFIRMEE` |
| Rejeté, et rien de tel | `DECISION_CONFIRMEE` |
| Une des lignes a été contre-passée | `NON_OBSERVABLE` |

« Les mêmes lignes » : exactement les mêmes clés. Un délettrage suivi du même lettrage redonne la première ligne du tableau.

**Quand.** Au lettrage et au délettrage, si le geste touche une proposition décidée ; puis à la clôture de **l'exercice** : un
lettrage réunit souvent deux mois.

## Publier à la clôture

- Un mois peut porter des milliers de propositions. La transaction de la clôture n'écrit **qu'un relevé à faire**, une ligne.
- Un travailleur le reprend ensuite par paquets, et pose les faits à l'outbox. Arrêté au milieu, il reprend où il en était.
- `eventId` est déterministe (proposition, clôture, issue) : un paquet rejoué ne compte pas deux fois.
- Toutes les propositions décidées de la période partent avec `definitive: true`, **y compris celles déjà corrigées**. N'en publier
  qu'une partie fausserait la calibration.
- Rouvrir un mois ne publie rien. Une correction faite ensuite part avec `definitive: false` ; la nouvelle clôture republie tout.
- Une clôture ne rate jamais à cause de l'IA : le relevé attend, un journal le dit.

## Critères d'acceptation

1. Chaque ligne des deux tableaux a son essai, avec le fait validé contre le schéma épinglé.
2. Une ligne déplacée dans le brouillard est retrouvée ; une ligne coupée en deux donne `NON_OBSERVABLE`.
3. Aucune proposition d'une règle ou de la mémoire ne part ; aucune proposition sans décision.
4. Un fait ne porte ni compte, ni montant, ni libellé, ni nom. Le schéma, fermé, le refuse.
5. Clôture d'un mois de 3 000 propositions : sa durée ne change pas de façon mesurable ; tout part, une seule fois.
6. Le travailleur arrêté au milieu reprend sans trou ni doublon.
7. Mois rouvert, corrigé, reclos : `ia` lit la dernière issue.
8. `ia` absente de l'offre du cabinet : aucune proposition, donc aucun fait ; rien n'échoue.
9. Un cabinet ne publie jamais pour un autre ; la clé de partition est l'organisation.
10. Sur une pile réelle, avec Kafka : accepter, valider, clore, puis la nuit d'`ia` classe le cas. Le topic est créé par la
    comptabilité, et `ia`, démarrée avant lui, le lit sans être relancée.
11. Manifeste de la comptabilité : le fait publié est ajouté, version mineure.

## Hors périmètre

- La balance (`balance.realite.constatee`) : groupe C.
- Repérer qu'une opération diverse a déplacé un montant d'un compte à un autre : sans lien écrit, ce serait deviné.
- Tout écran : ceux de STORY-1274 affichent le résultat.
