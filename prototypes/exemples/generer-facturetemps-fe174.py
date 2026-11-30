#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-174 : la facture au temps passé et la rentabilité (données de #tftData du prototype).

Ce que le script LIT (jamais recopié) : les factures d'honoraires, leurs avoirs, leurs paiements, les missions et les clients dans
#misData (FE-144) ; les saisies, les semaines validées, le temps repris et les membres dans #tpsData (FE-173). Ce qu'il FABRIQUE : les
taux horaires de l'équipe (taux facturé HT et coût de l'heure, par collaborateur), les missions dont le temps se facture en plus (les
autres sont couvertes par leur forfait ou leur abonnement), et les chiffres ATTENDUS que le JS recalculera à l'écran.

Règles de calcul (les mêmes que le JS, qui les relit dans window.__lot8e174.verifier()) :
  - temps valorisé d'une saisie = minutes x coût de l'heure du collaborateur / 60, arrondi au franc (demi vers le haut), saisie par saisie ;
  - facturé d'une mission = HT des factures émises moins HT des avoirs (le brouillon ne compte pas) ;
  - encaissé d'une mission = paiements reçus (hors « crédit du client »), ramenés au HT de leur facture, sans dépasser le HT net de la facture ;
  - marge = facturé - temps valorisé de la mission ; le temps « vie du cabinet » n'est pas rattaché à un dossier ;
  - part d'un collaborateur dans une mission = facturé de la mission réparti selon ce que valent ses heures au TAUX FACTURÉ (minutes x taux facturé,
    plus fort reste, en entiers) : une heure d'associé pèse plus qu'une heure de collaborateur ; sa marge = sa part - le coût de ses heures ;
  - le mois en cours (celui de « aujourd'hui ») n'est pas une perte : son temps pas encore facturé (temps valorisé - facturé, s'il est positif) est montré à part ;
  - un mois d'avant novembre 2026 se range dans « Avant novembre » (le temps détaillé commence le 02/11) ;
  - facture au temps : une ligne par collaborateur, montant = heures x taux facturé, arrondi au franc ; seul le temps VALIDÉ (semaine verrouillée
    par l'associé), d'une mission signée dont le temps se facture, et pas déjà dans une facture, y entre.
Il S'ARRÊTE si : une identité ne tient pas (facturé = somme des dossiers = somme des collaborateurs = somme des mois ; idem encaissé et temps
valorisé ; marge = facturé - valorisé à chaque niveau ; heures x taux = montant d'une ligne) ; un taux manque pour un collaborateur qui a du temps ;
la démonstration ne tient plus (Pharmacie du Golfe doit coûter plus qu'elle ne rapporte, Ets Kossi doit rapporter, Ets Kossi doit avoir du temps
validé à facturer, Pharmacie du Golfe ne doit pas être facturée au temps). Aucune donnée de contribuable ; collaborateurs et clients fictifs.

Usage : python -I generer-facturetemps-fe174.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))

# taux horaires (FCFA, HT) : facturé au client / coût de l'heure du collaborateur pour le cabinet
TAUX = {
    'awa': (20000, 12000), 'emmanuel': (20000, 12000),
    'kofi': (10000, 6000), 'fatou': (8000, 5000), 'mariam': (8000, 4000),
}
# le temps se facture-t-il en plus de l'abonnement ? (Ets Kossi : travaux hors abonnement ; Pharmacie du Golfe : le forfait est censé tout couvrir)
FACTURABLE = {'M-KOSSI': True, 'M-GOLFE': False, 'M-MUTUELLE': False, 'M-TOGBLE': False}
GENRE = {'kossi': 'm', 'golfe': 'f', 'mutuelle': 'f', 'togble': 'f', 'tokoin': 'f'}


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def lundi(iso):
    d = date.fromisoformat(iso)
    return (d - timedelta(days=d.weekday())).isoformat()


def valo(minutes, taux):
    return (minutes * taux * 2 + 60) // 120          # arrondi demi vers le haut de minutes x taux / 60, en entiers


def mois_de(iso, debut):
    return 'AVANT' if iso[:7] < debut[:7] else iso[:7]


def repartir(total, poids):
    """Plus fort reste, en entiers : rend {cle: part} dont la somme est exactement total."""
    S = sum(poids.values())
    out, restes = {}, []
    for k in sorted(poids):
        q, r = divmod(total * poids[k], S)
        out[k] = q
        restes.append((-r, k))
    restes.sort()
    for _, k in restes[: total - sum(out.values())]:
        out[k] += 1
    assert sum(out.values()) == total
    return out


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    MIS, TPS = json_de(H, 'misData'), json_de(H, 'tpsData')
    debut = TPS['debut']
    membres = {m['id']: m for m in TPS['membres']}
    clients = {c['id']: c for c in MIS['clients']}
    missions = {m['id']: m for m in MIS['missions']}
    for mid in FACTURABLE:
        assert mid in missions, 'mission inconnue ' + mid
    assert set(FACTURABLE) == set(missions), 'une mission sans réglage de facturation au temps'
    assert set(TAUX) >= set(membres), 'un collaborateur sans taux'
    for mem, (f, c) in TAUX.items():
        assert 0 < c <= f and f % 1000 == 0 and c % 1000 == 0, ('taux', mem)

    # --- facturé et encaissé (HT) par mission et par mois --------------------------------------------------------------
    fact, enc, fact_m, enc_m = {}, {}, {}, {}
    avoirs_f = {}
    for a in MIS['avoirs']:
        avoirs_f[a['facture']] = avoirs_f.get(a['facture'], 0) + a['ht']
    for f in MIS['factures']:
        if f['etat'] != 'EMISE':
            continue
        mi = f['mission']
        assert mi in missions, f['id']
        fact[mi] = fact.get(mi, 0) + f['ht']
        k = mois_de(f['emiseLe'], debut)
        fact_m[k] = fact_m.get(k, 0) + f['ht']
        net = max(0, f['ht'] - avoirs_f.get(f['id'], 0))
        cum = 0
        for p in sorted([p for p in f['paiements'] if p['mode'] != 'CREDIT'], key=lambda p: p['date']):
            h = (p['montant'] * f['ht'] * 2 + f['ttc']) // (2 * f['ttc'])
            take = min(h, net - cum)
            cum += take
            enc[mi] = enc.get(mi, 0) + take
            km = mois_de(p['date'], debut)
            enc_m[km] = enc_m.get(km, 0) + take
    for a in MIS['avoirs']:
        f = next(x for x in MIS['factures'] if x['id'] == a['facture'])
        fact[f['mission']] = fact.get(f['mission'], 0) - a['ht']
        k = mois_de(a['date'], debut)
        fact_m[k] = fact_m.get(k, 0) - a['ht']

    # --- temps valorisé ---------------------------------------------------------------------------------------------
    lignes = [{'mission': a['mission'], 'membre': a['membre'], 'min': a['min'], 'mois': 'AVANT'} for a in TPS['anterieur']]
    lignes += [{'mission': e['mission'], 'membre': e['membre'], 'min': e['min'], 'mois': mois_de(e['date'], debut)} for e in TPS['entrees']]
    min_m, val_m, par_mem, interne = {}, {}, {}, {'min': 0, 'valo': 0}
    poids_m = {}
    val_mois = {}
    mem_t = {}
    for l in lignes:
        assert l['membre'] in TAUX, ('taux manquant', l['membre'])
        v = valo(l['min'], TAUX[l['membre']][1])
        if l['mission'] == 'INTERNE':
            interne['min'] += l['min']
            interne['valo'] += v
            continue
        mi = l['mission']
        min_m[mi] = min_m.get(mi, 0) + l['min']
        val_m[mi] = val_m.get(mi, 0) + v
        par_mem.setdefault(mi, {})
        par_mem[mi][l['membre']] = par_mem[mi].get(l['membre'], 0) + l['min']
        poids_m.setdefault(mi, {})
        poids_m[mi][l['membre']] = poids_m[mi].get(l['membre'], 0) + l['min'] * TAUX[l['membre']][0]
        val_mois[l['mois']] = val_mois.get(l['mois'], 0) + v
        t = mem_t.setdefault(l['membre'], {'min': 0, 'valo': 0})
        t['min'] += l['min']
        t['valo'] += v

    # --- dossiers, collaborateurs, mois ---------------------------------------------------------------------------------
    dos = {}
    for mi in missions:
        d = {'fact': fact.get(mi, 0), 'enc': enc.get(mi, 0), 'min': min_m.get(mi, 0), 'valo': val_m.get(mi, 0)}
        d['marge'] = d['fact'] - d['valo']
        assert d['enc'] <= d['fact'], ('encaissé > facturé', mi)
        dos[mi] = d
    part, part_e, sans = {}, {}, {'fact': 0, 'enc': 0}
    for mi, d in dos.items():
        if d['min'] and (d['fact'] or d['enc']):
            pf = repartir(d['fact'], poids_m[mi]) if d['fact'] >= 0 else None
            pe = repartir(d['enc'], poids_m[mi])
            for mem in par_mem[mi]:
                part[mem] = part.get(mem, 0) + pf[mem]
                part_e[mem] = part_e.get(mem, 0) + pe[mem]
        else:
            sans['fact'] += d['fact']
            sans['enc'] += d['enc']
    mem = {}
    for m_, t in mem_t.items():
        mem[m_] = {'fact': part.get(m_, 0), 'enc': part_e.get(m_, 0), 'min': t['min'], 'valo': t['valo']}
        mem[m_]['marge'] = mem[m_]['fact'] - t['valo']
    mois = {}
    for k in set(fact_m) | set(enc_m) | set(val_mois):
        mois[k] = {'fact': fact_m.get(k, 0), 'enc': enc_m.get(k, 0), 'valo': val_mois.get(k, 0)}
        mois[k]['marge'] = mois[k]['fact'] - mois[k]['valo']
        if k == TPS['auj'][:7]:
            mois[k]['enCours'] = True
            mois[k]['attente'] = max(0, mois[k]['valo'] - mois[k]['fact'])
    tot = {'fact': sum(d['fact'] for d in dos.values()), 'enc': sum(d['enc'] for d in dos.values()), 'valo': sum(d['valo'] for d in dos.values())}
    tot['marge'] = tot['fact'] - tot['valo']

    # --- identités ----------------------------------------------------------------------------------------------------
    assert tot['fact'] == sum(x['fact'] for x in mem.values()) + sans['fact'] == sum(x['fact'] for x in mois.values()), 'facturé : dossiers, collaborateurs, mois'
    assert tot['enc'] == sum(x['enc'] for x in mem.values()) + sans['enc'] == sum(x['enc'] for x in mois.values()), 'encaissé : dossiers, collaborateurs, mois'
    assert tot['valo'] == sum(x['valo'] for x in mem.values()) == sum(x['valo'] for x in mois.values()), 'temps valorisé : dossiers, collaborateurs, mois'
    ht_emis = sum(f['ht'] for f in MIS['factures'] if f['etat'] == 'EMISE') - sum(a['ht'] for a in MIS['avoirs'])
    assert tot['fact'] == ht_emis, 'facturé ≠ HT émis - avoirs'

    # --- la facture au temps passé de la démonstration ---------------------------------------------------------------
    verrou = {(s['membre'], s['sem']) for s in TPS['semaines'] if s['statut'] == 'VERROUILLEE'}
    signees = {mi for mi, m in missions.items() if m['courante']['etat'] in ('SIGNEE', 'TERMINEE')}
    a_facturer = {}
    for e in TPS['entrees']:
        mi = e['mission']
        if mi == 'INTERNE' or mi not in signees or not FACTURABLE[mi] or e['date'][:7] != '2026-11':
            continue
        if (e['membre'], lundi(e['date'])) not in verrou:
            continue
        a_facturer.setdefault(mi, {}).setdefault(e['membre'], 0)
        a_facturer[mi][e['membre']] += e['min']
    demo = {}
    for mi, par in a_facturer.items():
        L = []
        for m_, mn in sorted(par.items()):
            montant = valo(mn, TAUX[m_][0])
            assert montant == mn * TAUX[m_][0] // 60 and (mn * TAUX[m_][0]) % 60 == 0, ('montant de ligne non exact', m_)
            L.append({'membre': m_, 'min': mn, 'taux': TAUX[m_][0], 'ht': montant})
        demo[mi] = {'min': sum(x['min'] for x in L), 'ht': sum(x['ht'] for x in L), 'lignes': L}

    # --- la démonstration tient --------------------------------------------------------------------------------------
    for k_, x_ in mem.items():
        assert x_['marge'] > -0.25 * max(1, x_['valo']), ('un collaborateur très en perte : la règle de répartition est à revoir', k_, x_)
    assert dos['M-GOLFE']['marge'] < 0, 'Pharmacie du Golfe doit coûter plus qu\'elle ne rapporte'
    assert dos['M-KOSSI']['marge'] > 0, 'Ets Kossi doit rapporter'
    assert not FACTURABLE['M-GOLFE'] and 'M-GOLFE' not in demo
    assert demo.get('M-KOSSI') and demo['M-KOSSI']['min'] > 0, 'Ets Kossi doit avoir du temps validé à facturer'
    assert dos['M-KOSSI']['marge'] + demo['M-KOSSI']['ht'] > dos['M-KOSSI']['marge']
    assert dos['M-MUTUELLE']['min'] == 0 and dos['M-TOGBLE']['min'] == 0, 'les missions non signées ne portent pas de temps'

    sortie = {
        'auj': TPS['auj'], 'debut': debut,
        'taux': {k: {'fact': v[0], 'cout': v[1]} for k, v in TAUX.items()},
        'facturable': FACTURABLE, 'genre': GENRE,
        'attendus': {
            'signature': {'verrouillees': sum(1 for x in TPS['semaines'] if x['statut'] == 'VERROUILLEE'), 'entrees': len(TPS['entrees']), 'minutes': sum(e['min'] for e in TPS['entrees']), 'factures': len(MIS['factures']), 'avoirs': len(MIS['avoirs'])},
            'dossiers': dos, 'collaborateurs': mem, 'sans': sans, 'mois': mois, 'total': tot, 'interne': interne,
            'aFacturer': {'2026-11': demo},
        },
    }
    sys.stdout.buffer.write(json.dumps(sortie, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
