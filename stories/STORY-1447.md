# STORY-1447 : un envoi trop volumineux répond 413, pas 500

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-29 **avant le code**.

**Nature :** défaut, trouvé en écrivant STORY-1445. **Complexité :** petite, dans chaque service.
**Dépôts :** les services dont `src/common/filters/all-exceptions.filter.ts` ne traduit pas l'erreur du lecteur de corps.
Cabinet est corrigé par STORY-1445 (#32) et fiscal par STORY-1446 (#139) : ils ne sont pas repris ici.
**Pas pour le moment :** terrain, recouvrement, croissance, réseau, assureur-fictif (consigne de l'utilisateur).

---

## Pourquoi

Express refuse un corps JSON de plus de 100 Ko avec sa propre erreur (`type: "entity.too.large"`). Notre filtre ne la reconnaît pas : elle
sort en 500 « erreur interne », et s'écrit au journal comme une panne. La personne lit que le service est en panne et recommence, alors que
son envoi ne passera jamais.

## La règle

1. Cette erreur devient **413**, code `CORPS_TROP_VOLUMINEUX`, message « La demande est trop volumineuse : rien n’a été enregistré. »
2. Elle s'écrit au journal en avertissement, sans aucun morceau du corps.
3. Les limites ne changent pas ici. Une route qui admet par son contrat un corps de plus de 100 Ko relève la sienne, et elle seule, dans sa
   propre story.

Modèle : cabinet-service, commit 022ca13.

## Critères d'acceptation

- AC-1 : un JSON au-dessus de la limite, envoyé par HTTP, reçoit 413 et le code ; rien n'est enregistré.
- AC-2 : un JSON illisible reste un 400, et une panne inconnue reste un 500.
- AC-3 : la ligne du journal est un avertissement et ne cite pas le corps.
- AC-4 : chaque service corrigé a son essai par HTTP, et une faute volontaire (la traduction retirée) le fait échouer.
- AC-5 : liste des routes dont le contrat admet plus de 100 Ko sans que la limite soit relevée, service par service.
