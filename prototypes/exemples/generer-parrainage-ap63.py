#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AP-63 : la console commerciale du parrainage (données de #ap63Data, prototype de la console).

Le script LIT, dans le prototype du cabinet (FE-178) : #prrData, c'est-à-dire la date du jour, le programme, le Cabinet Diallo & Associés
(son code, son numéro fiscal) et ses six filleuls. La console ne les invente pas : ce sont les mêmes statuts, les mêmes dates.
Il FABRIQUE : d'autres parrains fictifs et leurs filleuls, les cabinets qui n'ont pas de parrain (le « code oublié »), la piste des gestes de l'équipe.
Règles (plan du lot 8, §3.3) : un parrainage n'est JAMAIS validé à la création ; validé = premier paiement + délai du programme (30 jours) sans remboursement,
sans résiliation, sans annulation motivée ; les mois gagnés d'un parrain ne dépassent pas le plafond annuel (au-delà : validé, sans crédit, « plafond atteint ») ;
un code est unique et s'écrit PRÉFIXE-NOM ; un cabinet n'a qu'un parrain ; une annulation par l'équipe est toujours motivée.
Il s'arrête si :
  - la date du jour, le programme, le code ou un filleul de Diallo diffère de FE-178, ou si deux calculs indépendants (par parrain, par année) divergent ;
  - un code n'est pas unique ou pas « PRÉFIXE-NOM », un parrainage validé n'a pas de premier paiement de plus de 30 jours, un annulé par l'équipe n'a pas de motif ;
  - les chiffres de tête ne sont pas 14 en attente, 9 validés ce mois, 2 parrains au plafond ; Diallo n'a pas 9 mois gagnés.
Aucune donnée de contribuable n'est lue ; cabinets, numéros fiscaux, adresses et dates sont FICTIFS.

Usage : python -I generer-parrainage-ap63.py [chemin du prototype du cabinet]  -> JSON sur la sortie standard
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
COMMERCIAL = 'a.kokou@moneyvibes.io'
ADMIN = 'admin@moneyvibes.io'


def lire(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def json_de(t, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, t, re.S)
    assert m, 'le prototype ne contient pas #%s' % ident
    return json.loads(m.group(1))


def plus(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()


def normaliser(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'[^A-Z0-9]+', '-', s.upper()).strip('-')


def P(pid, parrain, nom, ins, pay=None, remb=None, res=None, annule=None, par='code'):
    return {'id': pid, 'parrain': parrain, 'filleul': nom, 'inscritLe': ins, 'paiementLe': pay, 'remboursementLe': remb,
            'resiliationLe': res, 'annule': annule, 'programme': 1, 'rattachePar': par}


def statut(p, prog, auj):
    """(statut, date de validation ou d'annulation)"""
    if p['annule']:
        return 'ANNULE', p['annule']['le']
    if not p['paiementLe']:
        return 'EN_ATTENTE', None
    j = plus(p['paiementLe'], prog['delaiJours'])
    if p['remboursementLe'] and p['remboursementLe'] <= j:
        return 'ANNULE', p['remboursementLe']
    if p['resiliationLe'] and p['resiliationLe'] <= j:
        return 'ANNULE', p['resiliationLe']
    return ('VALIDE', j) if j <= auj else ('EN_ATTENTE', j)


def credits(parrainages, prog, auj):
    """Mois crédités par parrainage : on suit le cumul de chaque parrain, année par année."""
    out, cumul = {}, {}
    val = []
    for p in parrainages:
        s, j = statut(p, prog, auj)
        if s == 'VALIDE':
            val.append((p['parrain'], j, p['id']))
    for parrain, j, pid in sorted(val, key=lambda v: (v[0], v[1], v[2])):
        cle = (parrain, j[:4])
        m = max(0, min(prog['moisParrain'], prog['plafondAn'] - cumul.get(cle, 0)))
        cumul[cle] = cumul.get(cle, 0) + m
        out[pid] = m
    return out, cumul


def credits_bis(parrainages, prog, auj):
    """Second calcul, autre chemin : le rang du validé chez son parrain et son année donne ce qu'il reste sous le plafond."""
    groupes = {}
    for p in parrainages:
        s, j = statut(p, prog, auj)
        if s == 'VALIDE':
            groupes.setdefault((p['parrain'], j[:4]), []).append((j, p['id']))
    out = {}
    for lst in groupes.values():
        for rang, (_, pid) in enumerate(sorted(lst)):
            avant = min(prog['moisParrain'] * rang, prog['plafondAn'])
            apres = min(prog['moisParrain'] * (rang + 1), prog['plafondAn'])
            out[pid] = apres - avant
    return out


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    prr = json_de(lire(chemin), 'prrData')
    auj, prog = prr['auj'], prr['programme']
    assert auj == '2026-11-30' and prog['moisParrain'] == 3 and prog['moisFilleul'] == 1 and prog['delaiJours'] == 30 and prog['plafondAn'] == 12, 'FE-178 a changé'
    diallo = prr['cabinets'][0]
    assert diallo['id'] == 'moi' and diallo['code'] == 'FONDATEUR-DIALLO' and diallo['nom'] == 'Cabinet Diallo & Associés'

    def cab(cid, nom, court, nif, ins, pay=None):
        return {'id': cid, 'nom': nom, 'court': court, 'nif': nif, 'code': 'FONDATEUR-' + normaliser(court), 'inscritLe': ins, 'paiementLe': pay}

    cabinets = [
        dict(diallo, inscritLe='2025-12-20', paiementLe=prr['moi']['premierPaiementLe']),
        cab('c2', 'Cabinet Mensah Conseil', 'Mensah', '4000000002', '2026-01-28', '2026-02-10'),
        cab('c3', 'Agbeko Compta & Audit', 'Agbeko', '4000000003', '2026-04-20', '2026-05-04'),
        cab('c5', 'Cabinet Kpodar & Associés', 'Kpodar', '4000000005', '2026-01-05', '2026-01-20'),
        cab('c6', 'Cabinet Atayi Audit', 'Atayi', '4000000006', '2026-02-11', '2026-02-25'),
        cab('c7', 'Sossou Gestion', 'Sossou', '4000000007', '2026-03-03', '2026-03-17'),
        # les cabinets sans parrain : le « code oublié »
        cab('c8', 'Cabinet Dossou Compta', 'Dossou', '4000000008', '2026-11-26'),
        cab('c9', 'Cabinet Adanou Expertise', 'Adanou', '4000000009', '2026-11-29'),
        cab('c10', 'Cabinet Hounkpatin Audit', 'Hounkpatin', '4000000010', '2026-10-20', '2026-11-03'),
        dict(prr['cabinets'][3], inscritLe='2026-11-22', paiementLe=None),
    ]
    # Diallo Conseil : même numéro fiscal que Diallo, code avec suffixe (collision)
    assert cabinets[-1]['nif'] == diallo['nif'] and cabinets[-1]['code'] == 'FONDATEUR-DIALLO-2'
    codes = [c['code'] for c in cabinets]
    assert len(set(codes)) == len(codes), 'deux cabinets ont le même code'
    for c in cabinets:
        assert re.match(r'^FONDATEUR-[A-Z0-9]+(-\d)?$', c['code']), 'code illisible ' + c['code']
    assert [c['nom'] for c in cabinets[1:3]] == [prr['filleuls'][0]['nom'], prr['filleuls'][1]['nom']], 'Mensah et Agbeko sont filleuls de Diallo'

    # Les six filleuls de Diallo : repris de FE-178, mêmes dates.
    par = []
    for f in prr['filleuls']:
        p = P('P-' + f['id'].upper(), 'moi', f['nom'], f['inscritLe'], f['paiementLe'], f['remboursementLe'], f['resiliationLe'], f['annule'])
        par.append(p)
    par += [
        # Mensah : plafond atteint (12 mois), un cinquième validé sans crédit, un sixième qui attend (aucun mois ne sera ajouté)
        P('P-M1', 'c2', 'Cabinet Ayivi Compta', '2026-02-20', '2026-03-05'),
        P('P-M2', 'c2', 'Cabinet Komlan & Frères', '2026-04-08', '2026-04-22'),
        P('P-M3', 'c2', 'Tchalla Expertise', '2026-05-28', '2026-06-10'),
        P('P-M4', 'c2', 'Cabinet Bossou Audit', '2026-09-25', '2026-10-08'),
        P('P-M5', 'c2', 'Cabinet Agbodjan', '2026-10-12', '2026-10-25'),
        P('P-M6', 'c2', 'Cabinet Lakoun', '2026-11-12', '2026-11-20'),
        # Kpodar : plafond atteint pile (4 x 3)
        P('P-K1', 'c5', 'Cabinet Amegan Conseil', '2026-01-19', '2026-02-02'),
        P('P-K2', 'c5', 'Lomé Fiscalité', '2026-03-02', '2026-03-16'),
        P('P-K3', 'c5', 'Cabinet Eklou', '2026-04-24', '2026-05-11'),
        P('P-K4', 'c5', 'Cabinet Folly Gestion', '2026-09-30', '2026-10-14'),
        P('P-K5', 'c5', 'Cabinet Gbeto Compta', '2026-11-05', '2026-11-16'),
        P('P-K6', 'c5', 'Cabinet Nayo Expertise', '2026-11-28'),
        # Atayi
        P('P-A1', 'c6', 'Cabinet Dosseh', '2026-09-22', '2026-10-03'),
        P('P-A2', 'c6', 'Cabinet Wilson & Co', '2026-10-01', '2026-10-12'),
        P('P-A3', 'c6', 'Cabinet Amavi Conseil', '2026-11-10', '2026-11-18'),
        P('P-A4', 'c6', 'Cabinet Sama Audit', '2026-11-26'),
        P('P-A5', 'c6', 'Cabinet Kodjo & Fils', '2026-11-15', '2026-11-24'),
        P('P-A6', 'c6', 'Cabinet Mawuli Conseil', '2026-10-10', '2026-11-04', annule={
            'le': '2026-11-20', 'par': COMMERCIAL, 'motif': "Même dirigeant que le parrain : deux sociétés d'une même personne."}),
        # Sossou
        P('P-S1', 'c7', 'Cabinet Tomety', '2026-10-06', '2026-10-19'),
        P('P-S2', 'c7', 'Cabinet Bakai Expertise', '2026-10-14', '2026-10-27'),
        P('P-S3', 'c7', 'Cabinet Zinsou Audit', '2026-10-29', '2026-11-03'),
        P('P-S4', 'c7', 'Cabinet Akakpo Gestion', '2026-11-27'),
        P('P-S5', 'c7', 'Cabinet Ladde Compta', '2026-11-20'),
        P('P-S6', 'c7', 'Cabinet Dzifa Audit', '2026-09-14', '2026-09-25', res='2026-10-05'),
        # Agbeko
        P('P-G1', 'c3', 'Cabinet Houndji', '2026-09-27', '2026-10-09'),
        P('P-G2', 'c3', 'Cabinet Ekue Conseil', '2026-11-01', '2026-11-09'),
        P('P-G3', 'c3', 'Cabinet Sodji Audit', '2026-11-22', '2026-11-27'),
        P('P-G4', 'c3', 'Cabinet Aziaha', '2026-11-29'),
    ]
    # Le cabinet Tévi Gestion a été rattaché par l'équipe (code oublié)
    for p in par:
        if p['id'] == 'P-F5':
            p['rattachePar'] = 'equipe'
    ids = [p['id'] for p in par]
    assert len(set(ids)) == len(ids), 'deux parrainages ont le même identifiant'
    filleuls = [p['filleul'] for p in par]
    assert len(set(filleuls)) == len(filleuls), 'un cabinet a deux parrains'
    for p in par:
        assert p['parrain'] in [c['id'] for c in cabinets]
        assert p['filleul'] != next(c['nom'] for c in cabinets if c['id'] == p['parrain']), 'auto-parrainage'
        if p['annule']:
            assert p['annule']['motif'].strip() and p['annule']['par'], 'annulé sans motif ni auteur'
    # un cabinet du pool sans parrain ne figure dans aucun parrainage
    for c in cabinets[6:]:
        assert c['nom'] not in filleuls, c['nom'] + ' a déjà un parrain'

    # Statuts, mois, deux calculs
    g, cumul = credits(par, prog, auj)
    assert g == credits_bis(par, prog, auj), 'deux calculs, deux résultats'
    st = {p['id']: statut(p, prog, auj) for p in par}
    for p in par:
        if st[p['id']][0] == 'VALIDE':
            assert p['paiementLe'] and plus(p['paiementLe'], 30) <= auj, 'validé sans 30 jours depuis le premier paiement'
    attente = [i for i, v in st.items() if v[0] == 'EN_ATTENTE']
    valides_mois = [i for i, v in st.items() if v[0] == 'VALIDE' and v[1][:7] == auj[:7]]
    au_plafond = sorted(set(k[0] for k, v in cumul.items() if k[1] == auj[:4] and v >= prog['plafondAn']))
    assert len(attente) == 14, 'en attente : %d' % len(attente)
    assert len(valides_mois) == 9, 'validés ce mois : %d' % len(valides_mois)
    assert au_plafond == ['c2', 'c5'], 'parrains au plafond : %s' % au_plafond
    assert cumul[('moi', '2026')] == 9, 'Diallo : 9 mois gagnés'
    assert [st[i][0] for i in ('P-F1', 'P-F2', 'P-F3', 'P-F4', 'P-F5', 'P-F6')] == ['VALIDE', 'VALIDE', 'VALIDE', 'EN_ATTENTE', 'EN_ATTENTE', 'ANNULE'], 'statuts de Diallo ≠ FE-178'
    assert st['P-F4'][1] == '2026-12-12' and st['P-F6'][1] == '2026-10-20'
    assert g['P-M5'] == 0 and g['P-M4'] == 3 and g['P-K4'] == 3, 'plafond'
    assert 'P-M6' in attente and 'P-A6' not in attente

    trace = [
        {'le': '2026-06-01', 'par': ADMIN, 'geste': 'PROGRAMME_PUBLIE', 'cible': 'Programme, version 1', 'motif': 'Lancement du parrainage entre cabinets.'},
        {'le': '2026-11-20', 'par': COMMERCIAL, 'geste': 'PARRAINAGE_ANNULE', 'cible': 'Cabinet Mawuli Conseil (parrain : Cabinet Atayi Audit)', 'motif': par[[p['id'] for p in par].index('P-A6')]['annule']['motif']},
        {'le': '2026-11-26', 'par': COMMERCIAL, 'geste': 'CODE_RATTACHE', 'cible': 'Cabinet Tévi Gestion → FONDATEUR-DIALLO', 'motif': "Code oublié à l'inscription, confirmé par téléphone avec le dirigeant."},
    ]

    donnees = {
        'auj': auj,
        'programmes': [dict(prog, v=prog['version'], statut='EN_VIGUEUR', publiePar=ADMIN, publieLe='2026-06-01')],
        'cabinets': cabinets, 'parrainages': par, 'trace': trace,
        'equipe': {'email': COMMERCIAL, 'nom': 'A. Kokou', 'admin': ADMIN},
        'attendu': {'enAttente': 14, 'valideCeMois': 9, 'parrainsAuPlafond': 2, 'diallo': {'gagnes2026': 9, 'code': diallo['code'], 'filleuls': 6}},
    }
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
