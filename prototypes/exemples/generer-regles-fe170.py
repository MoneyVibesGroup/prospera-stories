#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-170 : les règles d'affectation du cabinet (données de #rgData du prototype).

Le script LIT, dans le prototype :
  - #facData (FE-149/150) : le plan d'Ets Kossi (comptes, comptes désactivés), les libellés des comptes (référentiel et plan propre), la
    mémoire des choix (dossier et cabinet), les huit pièces du lot de démonstration (fournisseur, montant, compte retenu) ;
  - #imeData (FE-169) : le plan d'Ets Kossi tel qu'il y est tenu (comptes présents d'office) et le libellé « Loyer boutique Bè ».
Il FABRIQUE l'historique des achats des six derniers mois d'Ets Kossi (1er mai au 31 octobre 2026 : quelques tiers très réguliers, deux
erreurs de compte dans l'historique, factices) et les neuf règles d'exemple (quatre du cabinet, cinq d'Ets Kossi), avec leurs versions.
Il REFAIT le calcul de l'écran (moteur déterministe : un tiers, un mot du libellé ou une fourchette de montant donne un compte, une TVA, un
axe ; la règle du dossier passe avant celle du cabinet, puis la mémoire, puis la suggestion) et s'arrête si :
  - un numéro de règle ou une priorité est en double, un compte d'une règle du dossier n'est pas au plan du dossier (ou est désactivé),
    une règle n'a aucune condition, une règle active n'a pas été essayée, la dernière version d'une règle n'est pas la règle elle-même ;
  - une écriture de l'historique tombe en dehors des six mois, ou un compte de l'historique n'est pas au plan ;
  - un compteur n'est pas la somme de ses parties (concernées = gagnées + dépassées + non appliquées) ;
  - un échantillon, une pièce du lot de factures ou une proposition ne donne pas le résultat annoncé par la conception.
Aucun fichier de contribuable n'est lu ; tiers, montants et historique sont factices (CEET, SODIGAZ, M. AMEGAN sont ceux d'Ets Kossi
ailleurs dans le prototype).

Usage : python -I generer-regles-fe170.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-30'
DEBUT = '2026-05-01'
FIN = '2026-10-31'
PAR = 'Awa Diallo'
AXES = ['Boutique de Bè', 'Dépôt de Kara']
TVA = ('RECUPERABLE', 'NON_RECUPERABLE', 'AUCUNE')


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def norm(s):
    s = unicodedata.normalize('NFD', str(s or '')).encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'\s+', ' ', re.sub(r'[^A-Za-z0-9]+', ' ', s)).strip().upper()


def correspond(r, l):
    """Toutes les conditions données de la règle doivent tenir (ET). Au moins une condition."""
    si = r['si']
    ok = False
    if si.get('tiers'):
        ok = True
        if norm(l['tiers']) not in [norm(t) for t in si['tiers']]:
            return False
    if si.get('libelle'):
        ok = True
        if not any(norm(m) in norm(l['libelle']) for m in si['libelle']):
            return False
    if si.get('min') is not None or si.get('max') is not None:
        ok = True
        if si.get('min') is not None and l['ht'] < si['min']:
            return False
        if si.get('max') is not None and l['ht'] > si['max']:
            return False
    return ok


def dans_plan(plan, compte):
    return any(c['n'] == compte and c.get('actif', True) for c in plan)


def evaluer(regles, plan, l, memoire, suggestions):
    """Rend les quatre étapes, dans l'ordre, et la retenue (la première qui sait)."""
    etapes = []
    for niveau, portee in (('regle_dossier', 'dossier'), ('regle_cabinet', 'cabinet')):
        cand = sorted([r for r in regles if r['portee'] == portee and r['statut'] == 'active' and correspond(r, l)], key=lambda r: r['prio'])
        trouve = None
        ignorees = []
        for r in cand:
            if not dans_plan(plan, r['alors']['compte']):
                ignorees.append(r['n'])
                continue
            trouve = r
            break
        etapes.append({'niveau': niveau, 'n': trouve['n'] if trouve else None, 'compte': trouve['alors']['compte'] if trouve else None, 'ignorees': ignorees})
    mem = None
    for lst in ('dossier', 'cabinet'):
        for m in memoire[lst]:
            if m.get('sens') == 'ACHAT' and norm(m['nom']) == norm(l['tiers']):
                mem = {'compte': m['compte'], 'niveau': lst, 'id': m['id']}
                break
        if mem:
            break
    ecartee = bool(mem) and not dans_plan(plan, mem['compte'])
    etapes.append({'niveau': 'memoire', 'compte': None if (not mem or ecartee) else mem['compte'], 'de': mem['niveau'] if mem else None, 'ecartee': mem['compte'] if ecartee else None})
    sug = suggestions.get(norm(l['tiers']))
    etapes.append({'niveau': 'suggestion', 'compte': sug if sug and dans_plan(plan, sug) else None})
    retenue = None
    for e in etapes:
        if e['compte']:
            retenue = e['niveau'] + (':' + str(e['n']) if e.get('n') else '')
            break
    return {'etapes': etapes, 'retenue': retenue}


def essai(regle, regles, plan, historique):
    """Ce que la règle ferait sur l'historique : concernées, gagnées, changées, dépassées, non appliquées."""
    out = {'concernees': 0, 'gagnees': 0, 'changees': 0, 'depassees': 0, 'nonAppliquees': 0, 'lignes': []}
    for l in historique:
        if not correspond(regle, l):
            continue
        out['concernees'] += 1
        if not dans_plan(plan, regle['alors']['compte']):
            out['nonAppliquees'] += 1
            continue
        autres = [r for r in regles if r['n'] != regle['n'] and r['statut'] == 'active' and correspond(r, l) and dans_plan(plan, r['alors']['compte'])]
        # la règle d'un dossier passe avant celle du cabinet ; à portée égale, la priorité la plus petite
        cle = lambda r: (0 if r['portee'] == 'dossier' else 1, r['prio'])
        if any(cle(r) < cle(regle) for r in autres):
            out['depassees'] += 1
            continue
        out['gagnees'] += 1
        if l['compte'] != regle['alors']['compte']:
            out['changees'] += 1
            out['lignes'].append(l['id'])
    assert out['concernees'] == out['gagnees'] + out['depassees'] + out['nonAppliquees'], 'compteurs d\'essai incohérents'
    return out


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    fac = json_de(H, 'facData')
    PU = json_de(H, 'planDossierData')     # le plan UNIQUE d'Ets Kossi (generer-plan-dossier.py) : lu, jamais recopié ici
    K = PU['plan']['kossi']
    refs = fac['plan']['refs']
    propres = {n: K[n] for n in PU['propres']}

    def libelle(n):
        if n in propres:
            return propres[n]
        if n in K:
            return K[n]
        if n in refs:
            return refs[n]
        for k in range(len(n) - 1, 2, -1):
            if n[:k] in refs:
                return refs[n[:k]]
        raise AssertionError('compte sans libellé : ' + n)

    # ── Plan d'Ets Kossi pour les règles : le plan unique ; seuls les comptes DÉSACTIVÉS (FE-149) ne sont plus proposés ──
    plan = [{'n': n, 'actif': n not in PU['desactives']['kossi'], 'l': K[n]} for n in K]
    assert any(c['n'] == '605900' and not c['actif'] for c in plan), 'le compte désactivé de FE-149 a changé'
    assert not any(c['n'] == '625' for c in plan), '625 ne doit pas être au plan d\'Ets Kossi (cas « non appliquée »)'
    # Modèle du cabinet (FE-148) : un compte de règle du cabinet doit être connu du référentiel (trois premiers chiffres)
    modele = {}
    for n in ['6052', '6053', '631', '625', '628', '6041', '6055', '6015', '622300']:
        modele[n] = libelle(n) if n in dict((c['n'], 1) for c in plan) else (refs.get(n[:3]) or libelle(n))
    assert '625' in modele and refs.get('625'), 'le référentiel ne connaît pas 625'

    # ── Les neuf règles ──
    def v(num, le, par, resume):
        return {'v': num, 'le': le, 'par': par, 'resume': resume}
    regles = [
        {'n': 1, 'portee': 'cabinet', 'prio': 1, 'si': {'tiers': ['CEET'], 'libelle': [], 'min': None, 'max': None},
         'alors': {'compte': '6052', 'tva': 'RECUPERABLE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-09-14',
         'versions': [v(1, '2026-02-20', 'Fatou Adjovi', 'Création : le tiers CEET va au compte 6052.'), v(2, '2026-09-14', PAR, 'La TVA passe de « non précisée » à « récupérable ».')]},
        {'n': 2, 'portee': 'cabinet', 'prio': 2, 'si': {'tiers': [], 'libelle': ['gaz'], 'min': None, 'max': None},
         'alors': {'compte': '6053', 'tva': 'RECUPERABLE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-03-02',
         'versions': [v(1, '2026-03-02', PAR, 'Création : un libellé qui parle de gaz va au compte 6053.')]},
        {'n': 3, 'portee': 'cabinet', 'prio': 3, 'si': {'tiers': [], 'libelle': ['agios', 'frais bancaires'], 'min': None, 'max': None},
         'alors': {'compte': '631', 'tva': 'AUCUNE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-05-18',
         'versions': [v(1, '2026-05-18', 'Fatou Adjovi', 'Création : agios et frais bancaires vont au compte 631, sans TVA.')]},
        {'n': 4, 'portee': 'cabinet', 'prio': 4, 'si': {'tiers': [], 'libelle': ['assurance'], 'min': None, 'max': None},
         'alors': {'compte': '625', 'tva': 'AUCUNE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-06-03',
         'versions': [v(1, '2026-06-03', PAR, 'Création : un libellé d\'assurance va au compte 625, sans TVA.')]},
        {'n': 5, 'portee': 'dossier', 'dossier': 'kossi', 'prio': 1, 'si': {'tiers': ['SODIGAZ'], 'libelle': [], 'min': None, 'max': None},
         'alors': {'compte': '6053', 'tva': 'RECUPERABLE', 'axe': 'Dépôt de Kara'}, 'statut': 'active', 'essaiLe': '2026-10-08',
         'versions': [v(1, '2026-10-08', 'Kofi Santos', 'Création : le tiers SODIGAZ va au compte 6053, axe « Dépôt de Kara ».')]},
        {'n': 6, 'portee': 'dossier', 'dossier': 'kossi', 'prio': 2, 'si': {'tiers': ['M. AMEGAN'], 'libelle': [], 'min': 50000, 'max': 100000},
         'alors': {'compte': '622300', 'tva': 'AUCUNE', 'axe': 'Boutique de Bè'}, 'statut': 'active', 'essaiLe': '2026-10-08',
         'versions': [v(1, '2026-10-08', 'Kofi Santos', 'Création : le loyer de M. AMEGAN (50 000 à 100 000 FCFA) va au compte 622300.'),
                      v(2, '2026-10-20', PAR, 'Le loyer est replacé sur l\'axe « Boutique de Bè ».')]},
        {'n': 7, 'portee': 'dossier', 'dossier': 'kossi', 'prio': 3, 'si': {'tiers': [], 'libelle': ['transit', 'transport'], 'min': None, 'max': None},
         'alors': {'compte': '6015', 'tva': 'RECUPERABLE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-10-08',
         'versions': [v(1, '2026-10-08', 'Kofi Santos', 'Création : transit et transport vont au compte 6015.')]},
        {'n': 8, 'portee': 'dossier', 'dossier': 'kossi', 'prio': 4, 'si': {'tiers': [], 'libelle': ['timbre', 'enveloppe'], 'min': None, 'max': 10000},
         'alors': {'compte': '6055', 'tva': 'AUCUNE', 'axe': None}, 'statut': 'active', 'essaiLe': '2026-10-21',
         'versions': [v(1, '2026-10-21', PAR, 'Création : timbres et enveloppes (10 000 FCFA au plus) vont au compte 6055.')]},
        {'n': 9, 'portee': 'dossier', 'dossier': 'kossi', 'prio': 5, 'si': {'tiers': ['TOTAL TOGO'], 'libelle': [], 'min': None, 'max': None},
         # carburant du camion : 6053 « Fournitures non stockables – Autres énergies », comme le lexique de STORY-1279 ; l'historique
         # l'avait passé en 6041 (matières consommables STOCKÉES) : l'essai le montre (16/12). Sa TVA « récupérable » reste FAUSSE à dessein :
         # FE-191 (e-04, generer-lot9-d.py) la signale à relire (CGI Togo, art. 197, 7°).
         'alors': {'compte': '6053', 'tva': 'RECUPERABLE', 'axe': None}, 'statut': 'essai', 'essaiLe': None,
         'versions': [v(1, '2026-11-27', 'Kofi Santos', 'Création : le tiers TOTAL TOGO va au compte 6053. Pas encore activée.')]},
    ]

    # ── Historique : achats d'Ets Kossi, six mois, factices ──
    hist = []

    def h(date, tiers, lib, ht, compte, tva='RECUPERABLE'):
        hist.append({'id': 'H-%02d' % (len(hist) + 1), 'date': date, 'tiers': tiers, 'libelle': lib, 'ht': ht, 'compte': compte, 'tva': tva})
    for d, ht, c in (('2026-05-12', 80000, '6052'), ('2026-06-11', 82000, '6052'), ('2026-07-13', 85000, '6053'), ('2026-08-11', 92000, '6052'), ('2026-09-10', 85000, '6052'), ('2026-10-09', 90000, '6052')):
        h(d, 'CEET', 'CEET : facture ' + d[5:7] + '/2026', ht, c)
    for d, ht, c in (('2026-05-19', 78000, '6053'), ('2026-07-17', 80000, '6053'), ('2026-08-19', 80000, '6053'), ('2026-09-16', 80000, '6052'), ('2026-10-20', 80000, '6053')):
        h(d, 'SODIGAZ', 'SODIGAZ : gaz du mois ' + d[5:7], ht, c)
    for mois in ('05', '06', '07', '08', '09', '10'):
        h('2026-%s-02' % mois, 'M. AMEGAN', 'Loyer boutique, mois ' + mois, 75000, '622300', 'AUCUNE')
    h('2026-07-23', 'TRANSIT EXPRESS', 'Transit Express : transport de marchandises', 50000, '6015')
    h('2026-09-23', 'TRANSPORTS AGBODJAN', 'Transport de marchandises', 100000, '601')
    for d in ('2026-07-31', '2026-08-31', '2026-09-30'):
        h(d, '', 'Frais bancaires, mois ' + d[5:7], 6500, '631', 'AUCUNE')
    h('2026-08-12', '', 'Timbres et enveloppes', 4000, '6055', 'AUCUNE')
    h('2026-10-12', '', 'Timbres et enveloppes', 5000, '6055', 'AUCUNE')
    for d in ('2026-05-05', '2026-06-05', '2026-07-05', '2026-08-05', '2026-09-05'):
        h(d, 'TOGOCOM', 'Togocom : abonnement ' + d[5:7], 25000, '628')
    for d, ht in (('2026-06-14', 60000), ('2026-07-15', 55000), ('2026-08-17', 62000), ('2026-10-16', 58000)):
        h(d, 'TOTAL TOGO', 'Total Togo : carburant ' + d[5:7], ht, '6041')
    for d, ht in (('2026-06-20', 30000), ('2026-08-22', 28000), ('2026-10-25', 32000)):
        h(d, 'IMPRIMERIE DU GOLFE', 'Imprimerie du Golfe : impression ' + d[5:7], ht, '6055', 'NON_RECUPERABLE')
    for x in hist:
        assert DEBUT <= x['date'] <= FIN, 'historique hors des six mois : ' + x['id']
        assert dans_plan(plan, x['compte']) or x['compte'] in ('601',), 'compte de l\'historique hors plan : ' + x['compte']

    # ── Cohérence des règles ──
    ns = [r['n'] for r in regles]
    assert len(set(ns)) == len(ns) and ns == sorted(ns), 'numéros de règle en double'
    for portee in ('cabinet', 'dossier'):
        ps = [r['prio'] for r in regles if r['portee'] == portee]
        assert len(set(ps)) == len(ps), 'priorités en double (' + portee + ')'
    for r in regles:
        si = r['si']
        assert si['tiers'] or si['libelle'] or si['min'] is not None or si['max'] is not None, 'règle sans condition : ' + str(r['n'])
        assert r['alors']['tva'] in TVA and (r['alors']['axe'] is None or r['alors']['axe'] in AXES)
        if r['portee'] == 'dossier':
            assert dans_plan(plan, r['alors']['compte']), 'compte de la règle %d absent du plan du dossier' % r['n']
        else:
            assert r['alors']['compte'] in modele, 'compte de la règle %d inconnu du modèle du cabinet' % r['n']
        assert r['versions'][-1]['v'] == len(r['versions']), 'versions de la règle %d' % r['n']
        assert (r['statut'] == 'active') <= bool(r['essaiLe']), 'règle active sans essai : %d' % r['n']
        assert r['statut'] in ('active', 'essai', 'off')

    # ── Les suggestions du serveur (FE-056) : démonstration ──
    suggestions = {norm('CEET'): '6052', norm('SODIGAZ'): '6053', norm('TOGOCOM'): '628', norm('TOTAL TOGO'): '6041', norm('IMPRIMERIE DU GOLFE'): '6055'}
    memoire = {'dossier': [m for m in fac['memoire']['ecritures']['dossier']], 'cabinet': [m for m in fac['memoire']['ecritures']['cabinet']]}

    # ── Essai de chaque règle ──
    essais = {}
    for r in regles:
        e = essai(r, regles, plan, hist)
        essais[r['n']] = {k: e[k] for k in ('concernees', 'gagnees', 'changees', 'depassees', 'nonAppliquees')}
    assert essais[1]['concernees'] == 6 and essais[1]['changees'] == 1, essais[1]
    assert essais[5]['concernees'] == 5 and essais[5]['changees'] == 1, essais[5]
    assert essais[2]['gagnees'] == 0 and essais[2]['depassees'] == 5, 'la règle « gaz » du cabinet doit être dépassée par celle de SODIGAZ : %r' % essais[2]
    assert essais[4]['nonAppliquees'] == essais[4]['concernees'] and essais[4]['concernees'] == 0, essais[4]  # l'historique d'Ets Kossi n'a pas d'assurance
    assert essais[9]['concernees'] == 4 and essais[9]['changees'] == 4, essais[9]

    # ── Échantillons de « Qui l'emporte ? » ──
    ech = [
        {'id': 'e1', 'titre': 'SODIGAZ, gaz de novembre', 'tiers': 'SODIGAZ', 'libelle': 'SODIGAZ : gaz de novembre', 'ht': 80000, 'attendu': 'regle_dossier:5'},
        {'id': 'e2', 'titre': 'CEET, facture de novembre', 'tiers': 'CEET', 'libelle': 'CEET : facture de novembre', 'ht': 90000, 'attendu': 'regle_cabinet:1'},
        {'id': 'e3', 'titre': 'TOGOCOM, abonnement de novembre', 'tiers': 'TOGOCOM', 'libelle': 'Togocom : abonnement de novembre', 'ht': 25000, 'attendu': 'memoire'},
        {'id': 'e4', 'titre': 'TOTAL TOGO, carburant de novembre', 'tiers': 'TOTAL TOGO', 'libelle': 'Total Togo : carburant de novembre', 'ht': 60000, 'attendu': 'suggestion'},
        {'id': 'e5', 'titre': 'Assurance du véhicule, novembre', 'tiers': '', 'libelle': 'Assurance du véhicule de livraison', 'ht': 48000, 'attendu': None},
    ]
    for e in ech:
        r = evaluer(regles, plan, e, memoire, suggestions)
        assert r['retenue'] == e['attendu'], (e['id'], r)
    # la règle n° 4 existe pour e5 mais son compte n'est pas au plan d'Ets Kossi
    assert evaluer(regles, plan, ech[4], memoire, suggestions)['etapes'][1]['ignorees'] == [4]

    # ── Les pièces du lot de factures (FE-149/150) ──
    pieces = {}
    for p in fac['pieces']:
        if p.get('statut') == 'ILLISIBLE':
            continue
        l = {'tiers': p['fournisseur'], 'libelle': p['fournisseur'] + ' ' + p['nom'], 'ht': p['ht']}
        r = evaluer(regles, plan, l, memoire, suggestions)
        e = r['etapes']
        pieces[p['id']] = {'retenue': r['retenue'], 'regle': (e[0]['n'] or e[1]['n'])}
    assert pieces['p5']['regle'] == 5 and pieces['p4']['regle'] == 6 and pieces['p6']['regle'] == 7 and pieces['p1']['regle'] == 1, pieces
    assert pieces['p2']['retenue'] == 'memoire' and pieces['p3']['retenue'] == 'suggestion', pieces

    # ── Propositions « à partir de vos choix » : tiers répétés, même compte, sans règle ──
    props = []
    par_tiers = {}
    for l in hist:
        if l['tiers']:
            par_tiers.setdefault(l['tiers'], []).append(l)
    for t, ls in par_tiers.items():
        if len(ls) < 3:
            continue
        comptes = set(x['compte'] for x in ls)
        if len(comptes) != 1:
            continue
        if any(correspond(r, ls[0]) for r in regles if r['statut'] != 'off'):
            continue
        props.append({'tiers': t, 'compte': ls[0]['compte'], 'tva': ls[0]['tva'], 'fois': len(ls)})
    assert [p['tiers'] for p in props] == ['TOGOCOM', 'IMPRIMERIE DU GOLFE'] or sorted(p['tiers'] for p in props) == ['IMPRIMERIE DU GOLFE', 'TOGOCOM'], props

    attendu = {'regles': len(regles), 'cabinet': 4, 'dossier': 5, 'historique': len(hist), 'essais': essais, 'echantillons': dict((e['id'], e['attendu']) for e in ech),
               'pieces': pieces, 'propositions': sorted(p['tiers'] for p in props)}
    assert sum(1 for r in regles if r['portee'] == 'cabinet') == attendu['cabinet'] and sum(1 for r in regles if r['portee'] == 'dossier') == attendu['dossier']
    out = {'auj': AUJ, 'par': PAR, 'debut': DEBUT, 'fin': FIN, 'dossier': {'id': 'kossi', 'nom': 'Ets Kossi Distribution'}, 'modele': modele,
           'axes': AXES, 'regles': regles, 'historique': hist, 'suggestions': dict((k, v_) for k, v_ in suggestions.items()), 'echantillons': ech,
           'memoire': memoire, 'attendu': attendu}
    sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
