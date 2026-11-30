#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-178 : le parrainage entre cabinets, côté cabinet (données de #prrData).

Le script LIT, dans le prototype :
  - #tfData (FE-166) : la date du jour ;
  - la page « Abonnement » (/billing) : le prix mensuel de la formule (« 25 000 XOF / mois »), jamais recopié ici.
Il FABRIQUE : le programme daté et versionné (3 mois au parrain, 1 mois au filleul, 30 jours, plafond 12 mois par an : règles de l'utilisateur, plan du lot 8 §3.3),
l'annuaire des codes (préfixe du programme + nom du cabinet normalisé, suffixe en cas de collision), les filleuls du Cabinet Diallo & Associés et la date de renouvellement.
Règles : un code est unique ; il n'est jamais validé à la création ; validé = premier paiement + 30 jours sans remboursement ni résiliation ; les mois gagnés d'une année
ne dépassent jamais le plafond ; les mois s'ajoutent une seule fois à la prochaine échéance du parrain.
Il s'arrête si :
  - un code n'est pas unique, ou n'est pas « PRÉFIXE-NOM » (suffixe -N seulement en cas de collision) ;
  - un parrainage validé n'a pas de premier paiement, ou a moins de 30 jours ;
  - le calcul des mois gagnés (fait ici de deux façons) ne retrouve pas 9 mois en 2026, 12 au 12/12 et 0 de plus ensuite (plafond), ou la nouvelle date de renouvellement n'est pas
    l'ancienne plus les mois à ajouter.
Aucune donnée de contribuable n'est lue ; cabinets, numéros fiscaux et dates sont FICTIFS.

Usage : python -I generer-parrainage-fe178.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
import unicodedata
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')


def lire(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def json_de(t, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, t, re.S)
    assert m, 'le prototype ne contient pas #%s' % ident
    return json.loads(m.group(1))


def plus(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()


def add_mois(iso, n, jour):
    y, m, _ = (int(x) for x in iso.split('-'))
    m0 = m - 1 + n
    y += m0 // 12
    m0 %= 12
    suiv = date(y + (m0 + 1) // 12, (m0 + 1) % 12 + 1, 1)
    dm = (suiv - timedelta(days=1)).day
    return '%04d-%02d-%02d' % (y, m0 + 1, min(jour, dm))


def normaliser(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'[^A-Z0-9]+', '-', s.upper()).strip('-')


def f_(fid, nom, ins, pay, remb=None, res=None, appl=None):
    return {'id': fid, 'nom': nom, 'inscritLe': ins, 'paiementLe': pay, 'remboursementLe': remb, 'resiliationLe': res, 'annule': None, 'appliqueLe': appl, 'programme': 1}


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    t = lire(chemin)
    auj = json_de(t, 'tfData')['auj']
    m = re.search(r'<div class="price">([\d\s  ]+) <small>XOF / mois</small>', t)
    assert m, "la page Abonnement n'a pas de prix mensuel"
    prix = int(re.sub(r'\D', '', m.group(1)))

    prog = {'version': 1, 'depuis': '2026-06-01', 'prefixe': 'FONDATEUR', 'moisParrain': 3, 'moisFilleul': 1, 'delaiJours': 30, 'plafondAn': 12}
    jour_renouv = 15

    cabinets = [
        {'id': 'moi', 'nom': 'Cabinet Diallo & Associés', 'court': 'Diallo', 'nif': '4000000001', 'code': 'FONDATEUR-DIALLO'},
        {'id': 'c2', 'nom': 'Cabinet Mensah Conseil', 'court': 'Mensah', 'nif': '4000000002', 'code': 'FONDATEUR-MENSAH'},
        {'id': 'c3', 'nom': 'Agbeko Compta & Audit', 'court': 'Agbeko', 'nif': '4000000003', 'code': 'FONDATEUR-AGBEKO'},
        {'id': 'c4', 'nom': 'Diallo Conseil', 'court': 'Diallo', 'nif': '4000000001', 'code': 'FONDATEUR-DIALLO-2'},
    ]
    vus = {}
    for c in cabinets:
        base = prog['prefixe'] + '-' + normaliser(c['court'])
        n = vus.get(base, 0) + 1
        vus[base] = n
        attendu = base if n == 1 else '%s-%d' % (base, n)
        assert c['code'] == attendu, 'code de %s : %s au lieu de %s' % (c['nom'], c['code'], attendu)
        assert re.match(r'^[A-Z0-9]+(-[A-Z0-9]+)*$', c['code']), 'code illisible ' + c['code']
    assert len(set(c['code'] for c in cabinets)) == len(cabinets), 'deux cabinets ont le même code'

    F = [
        f_('f1', 'Cabinet Mensah Conseil', '2026-01-28', '2026-02-10', appl='2026-04-15'),
        f_('f2', 'Agbeko Compta & Audit', '2026-04-20', '2026-05-04', appl='2026-07-15'),
        f_('f3', 'Cabinet Amouzou & Fils', '2026-10-05', '2026-10-21'),
        f_('f4', 'Cabinet Lawson Expertise', '2026-10-20', '2026-11-12'),
        f_('f5', 'Cabinet Tévi Gestion', '2026-11-24', None),
        f_('f6', 'Cabinet Adjovi Compta', '2026-09-20', '2026-10-02', remb='2026-10-20'),
    ]
    echeance = '2026-12-15'
    moi = {'paye': True, 'premierPaiementLe': '2026-01-12', 'parrain': None, 'impaye': False}

    def ok30(f, au):
        if not f['paiementLe'] or f['annule']:
            return None
        j30 = plus(f['paiementLe'], prog['delaiJours'])
        if f['remboursementLe'] and f['remboursementLe'] <= j30:
            return None
        if f['resiliationLe'] and f['resiliationLe'] <= j30:
            return None
        return j30 if j30 <= au else None

    # premier calcul : on suit le cumul de chaque année
    def gagnes(filleuls, au):
        cand = sorted((ok30(f, au), f['id']) for f in filleuls if ok30(f, au))
        r, cumul = {}, {}
        for j30, fid in cand:
            an = j30[:4]
            mois = max(0, min(prog['moisParrain'], prog['plafondAn'] - cumul.get(an, 0)))
            cumul[an] = cumul.get(an, 0) + mois
            r[fid] = mois
        return r, cumul

    # second calcul, autre chemin : le rang du validé dans son année donne ce qu'il reste sous le plafond
    def gagnes_bis(filleuls, au):
        valides = sorted((ok30(f, au), f['id']) for f in filleuls if ok30(f, au))
        out = {}
        for an in sorted(set(v[0][:4] for v in valides)):
            rang = 0
            for j30, fid in [v for v in valides if v[0][:4] == an]:
                avant = min(3 * rang, prog['plafondAn'])
                apres = min(3 * (rang + 1), prog['plafondAn'])
                out[fid] = apres - avant
                rang += 1
        return out

    g, cumul = gagnes(F, auj)
    assert g == gagnes_bis(F, auj), 'deux calculs, deux résultats'
    assert cumul.get('2026') == 9 and sum(g.values()) == 9, 'au 30/11 : 9 mois gagnés'
    a_appliquer = sum(g[f['id']] for f in F if f['id'] in g and not f['appliqueLe'])
    assert a_appliquer == 3 and add_mois(echeance, a_appliquer, jour_renouv) == '2027-03-15'
    g2, c2 = gagnes(F, '2026-12-12')
    assert c2['2026'] == 12 and g2 == gagnes_bis(F, '2026-12-12')
    assert add_mois(echeance, sum(g2[f['id']] for f in F if f['id'] in g2 and not f['appliqueLe']), jour_renouv) == '2027-06-15'
    f7 = f_('f7', 'Cabinet Gbadamassi', '2026-11-02', '2026-11-14')
    g3, c3 = gagnes(F + [f7], '2026-12-14')
    assert g3['f7'] == 0 and c3['2026'] == 12 and g3 == gagnes_bis(F + [f7], '2026-12-14'), 'plafond'
    for f in F:
        if f['id'] in g:
            assert f['paiementLe'] and plus(f['paiementLe'], 30) <= auj
    assert 'f5' not in g and 'f6' not in g and 'f4' not in g

    donnees = {
        'auj': auj, 'prix': prix, 'programme': prog, 'jourRenouvellement': jour_renouv, 'echeance': echeance,
        'cabinets': cabinets, 'moi': moi, 'filleuls': F,
        'lien': {'hote': 'https://app.prospera.example/inscription?code='},
        'plus': {'f7': f7},
        'attendu': {'gagnes2026': 9, 'aAppliquer': 3, 'nouvelleDate': '2027-03-15', 'le1212': 12, 'nouvelleDate1212': '2027-06-15'},
    }
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
