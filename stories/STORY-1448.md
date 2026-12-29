# STORY-1448 : rien ne s'écrit sous un dossier qui vient d'être archivé

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-29 **avant le code**.

**Nature :** défaut (deux gestes en même temps), trouvé en écrivant STORY-1445. **Complexité :** moyenne.
**Dépôt :** `prospera-cabinet-service`, sur la branche de STORY-1445 (#32).
**Relecture :** C.

---

## Pourquoi

Les missions et les factures vérifient l'archivage du dossier, et la portée du membre, dans la garde, avant l'écriture. Si le dossier est
archivé (ou retiré du portefeuille) entre la garde et l'écriture, celle-ci passe quand même. STORY-1445 l'a corrigé pour les brouillons ;
les autres écritures ont le même trou.

## La règle

Toute écriture sous un dossier relit ce dossier et le retient dans sa propre transaction (`RegistreDesDossiers.retenir`). Relire seul ne
suffit pas : l'archivage peut passer entre la lecture et la fin. Les réponses et les codes d'erreur ne changent pas.

## Critères d'acceptation

- AC-1 : liste de toutes les écritures sous un dossier, avec celles qui restent permises sur un dossier archivé et pourquoi.
- AC-2 : pour chacune des autres, archivage et écriture lancés ensemble (MongoDB) : si l'archivage gagne, rien n'est écrit et la réponse est
  celle de la garde.
- AC-3 : même essai avec le retrait du portefeuille.
- AC-4 : deux écritures ordinaires en même temps sous le même dossier réussissent toutes les deux.
- AC-5 : une faute volontaire (la retenue retirée) fait échouer l'essai.
