#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-177 : la PME facture ses clients (2) : factures qui reviennent, relances des impayés, ventes dans la comptabilité du dossier (données de #vtfData).

Le script LIT, dans le prototype :
  - #vteData (FE-176) : l'émetteur, les clients, les deux factures déjà émises (FAC-2026-000143 et 144) et leurs lignes ;
  - #pmeData (FE-168) : la date du jour ;
  - #planDossierData : le plan UNIQUE d'Ets Kossi Distribution (les comptes de ventes, de clients, de TVA et de trésorerie y sont lus, jamais recopiés).
Il FABRIQUE : un paiement partiel de la première facture (par le lien de paiement), un avoir sur la seconde (fait avec le cabinet), le calendrier de relances proposé
(3 jours avant, le jour, 7, 15 et 30 jours après l'échéance), une facture qui revient (modèle tiré de la seconde facture, chaque mois le 25, jusqu'au 25/03/2027),
les adresses e-mail fictives des clients, et les écritures que ces faits proposent à la comptabilité d'Ets Kossi.
Règles : reste dû d'une facture = TTC - avoirs - paiements ; une écriture de vente = client (TTC) au débit, ventes (HT) et TVA facturée au crédit ; un avoir la renverse ;
un encaissement = trésorerie au débit, client au crédit. Rien n'est passé : toutes les écritures sont PROPOSEES.
Il s'arrête si :
  - la facture n'est pas celle de FE-176 (numéro, TTC) ou un compte utilisé n'est pas au plan d'Ets Kossi ;
  - un avoir dépasse sa facture, un paiement dépasse le reste dû, ou une écriture ne balance pas ;
  - le TTC d'une écriture n'est pas celui de sa facture, de son avoir ou de son paiement ;
  - les échéances de la facture qui revient ne sont pas celles attendues, ou le nombre de relances à une date ne retrouve pas le calcul indépendant fait ici.
Aucune donnée de contribuable n'est lue ; clients, e-mails et téléphones sont FICTIFS.

Usage : python -I generer-relances-fe177.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')

COMPTES = {'client': '411', 'ventes': '701100', 'tva': '443', 'mobile': '521', 'caisse': '571'}
CAL = [('av3', -3), ('j0', 0), ('ap7', 7), ('ap15', 15), ('ap30', 30)]
EMAILS = {'c1': 'ablavi.dosseh@exemple.tg', 'c2': None, 'c3': 'tchalla.freres@exemple.tg', 'c4': None, 'c5': 'yao.koffi@exemple.tg', 'c6': None}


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
    dm = (date(y + (m0 + 1) // 12, (m0 + 1) % 12 + 1, 1) - timedelta(days=1)).day
    return '%04d-%02d-%02d' % (y, m0 + 1, min(jour, dm))


def calcul(lignes):
    bases = {}
    for l in lignes:
        l['ht'] = l['qte'] * l['pu']
        bases[l['tva']] = bases.get(l['tva'], 0) + l['ht']
    ht = sum(l['ht'] for l in lignes)
    tva = sum((b * t + 50) // 100 for t, b in bases.items())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva}


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    t = lire(chemin)
    vte, pme, planj = json_de(t, 'vteData'), json_de(t, 'pmeData'), json_de(t, 'planDossierData')
    plan = planj['plan']['kossi']
    auj = vte['auj']
    assert auj == pme['auj'], 'les deux écrans (FE-168, FE-176) ne sont pas au même jour'
    for k, n in COMPTES.items():
        assert n in plan, ('le compte %s (%s) n’est pas au plan d’Ets Kossi' % (n, k))
    fac = dict((f['id'], f) for f in vte['factures'])
    f1, f2 = fac['F1'], fac['F2']
    assert f1['numero'] == 'FAC-2026-000143' and f1['ttc'] == 507400, 'la première facture de FE-176 a changé'
    assert f2['numero'] == 'FAC-2026-000144' and f2['ttc'] == 169920, 'la seconde facture de FE-176 a changé'
    cl = dict((c['id'], c) for c in vte['clients'])

    # ── ce que la PME a déjà encaissé et corrigé ──
    paiements = [{'id': 'P1', 'facture': 'F1', 'le': '2026-11-27', 'montant': 300000, 'mode': 'TMONEY', 'via': 'LIEN'}]
    ligne_av = [{'art': 'A07', 'lib': 'Eau minérale, pack de 12', 'ref': 'EAU-12', 'qte': 4, 'pu': 3600, 'tva': 18}]
    av = {'id': 'A1', 'numero': 'AV-2026-000001', 'facture': 'F2', 'le': '2026-11-28', 'lignes': ligne_av, 'motif': 'Quatre packs d’eau repris : abîmés à la livraison.', 'par': 'Awa Diallo (cabinet)'}
    av.update(calcul(av['lignes']))
    avoirs = [av]
    assert av['ttc'] == 16992 and av['ttc'] <= f2['ttc'], 'l’avoir dépasse sa facture'

    def reste(f, au):
        r = f['ttc']
        r -= sum(a['ttc'] for a in avoirs if a['facture'] == f['id'] and a['le'] <= au)
        r -= sum(p['montant'] for p in paiements if p['facture'] == f['id'] and p['le'] <= au)
        return r
    assert reste(f1, auj) == 207400 and reste(f2, auj) == 152928, 'restes dus inattendus'
    for p in paiements:
        assert 0 < p['montant'] <= reste(fac[p['facture']], plus(p['le'], -1)), 'un paiement dépasse le reste dû'

    # ── les écritures proposées à la comptabilité d'Ets Kossi ──
    def vente(f, signe):
        ht, tva, ttc = f['ht'], f['tva'], f['ttc']
        if signe > 0:
            L = [(COMPTES['client'], ttc, 0), (COMPTES['ventes'], 0, ht), (COMPTES['tva'], 0, tva)]
        else:
            L = [(COMPTES['ventes'], ht, 0), (COMPTES['tva'], tva, 0), (COMPTES['client'], 0, ttc)]
        return [l for l in L if l[1] or l[2]]

    ecr = []
    for f in (f1, f2):
        ecr.append({'id': 'E-' + f['numero'], 'date': f['emiseLe'], 'journal': 'VE', 'lignes': [list(x) for x in vente(f, 1)], 'ttc': f['ttc']})
    for a in avoirs:
        ecr.append({'id': 'E-' + a['numero'], 'date': a['le'], 'journal': 'VE', 'lignes': [list(x) for x in vente(a, -1)], 'ttc': a['ttc']})
    for p in paiements:
        cpt = COMPTES['caisse'] if p['mode'] == 'ESPECES' else COMPTES['mobile']
        ecr.append({'id': 'E-ENC-%s-%s' % (fac[p['facture']]['numero'], p['le']), 'date': p['le'], 'journal': 'CA' if p['mode'] == 'ESPECES' else 'MM',
                    'lignes': [[cpt, p['montant'], 0], [COMPTES['client'], 0, p['montant']]], 'ttc': p['montant']})
    ecr.sort(key=lambda e: (e['date'], e['id']))
    for e in ecr:
        d = sum(l[1] for l in e['lignes'])
        c = sum(l[2] for l in e['lignes'])
        assert d == c == e['ttc'], ('écriture qui ne balance pas ou qui n’est pas le TTC de son fait', e['id'], d, c, e['ttc'])
        for l in e['lignes']:
            assert l[0] in plan, ('compte hors plan', e['id'], l[0])

    # ── les relances : calcul indépendant du reste dû à chaque date ──
    def relances_au(jour):
        n = 0
        for f in (f1, f2):
            for k, j in CAL:
                d = plus(f['echeance'], j)
                if auj < d <= jour and reste(f, plus(d, -1)) > 0:
                    n += 1
        return n
    rel = {'2026-12-28': relances_au('2026-12-28'), '2027-01-05': relances_au('2027-01-05'), '2027-01-30': relances_au('2027-01-30')}
    assert rel == {'2026-12-28': 4, '2027-01-05': 6, '2027-01-30': 10}, ('les relances attendues ne sont pas celles de la démonstration', rel)

    # ── la facture qui revient : modèle tiré de la seconde facture ──
    jour = int(f2['emiseLe'][8:])
    debut = add_mois(f2['emiseLe'], 1, jour)
    fin = '2027-03-25'
    ech, k = [], 0
    while True:
        d = add_mois(debut, k, jour)
        if d > fin:
            break
        ech.append(d)
        k += 1
    assert ech == ['2026-12-25', '2027-01-25', '2027-02-25', '2027-03-25'], ('échéances de la facture qui revient', ech)
    modele = {'id': 'M1', 'client': f2['client'], 'lignes': [dict(l) for l in f2['lignes']], 'per': 'M', 'jour': jour, 'debut': debut, 'fin': fin,
              'mode': 'BROUILLON', 'source': 'F2', 'sourceNum': f2['numero'], 'creeLe': f2['emiseLe'], 'creePar': vte['emetteur']['dirigeant'], 'suspendu': False, 'arrete': False}
    modele.update(calcul(modele['lignes']))
    assert (modele['ht'], modele['tva'], modele['ttc']) == (f2['ht'], f2['tva'], f2['ttc']), 'le modèle n’est pas la facture dont il vient'
    brou = {'2026-12-28': 1, '2027-01-05': 1, '2027-01-30': 2, '2027-04-01': 4}

    dus = sum(reste(f, auj) for f in (f1, f2))
    assert dus == 360328
    sortie = {'auj': auj, 'delai': vte['delai'], 'comptes': COMPTES, 'libelles': dict((n, plan[n]) for n in COMPTES.values()),
              'calendrier': [{'k': k, 'jours': j, 'actif': True} for k, j in CAL], 'canaux': {'sms': True, 'email': True},
              'emails': EMAILS, 'paiements': paiements, 'avoirs': avoirs, 'modeles': [modele],
              'lien': {'hote': 'https://paiement.prospera.example/l/', 'modes': {'TMONEY': 'TMoney', 'FLOOZ': 'Moov Money', 'ESPECES': 'Espèces', 'VIREMENT': 'Virement'}},
              'attendus': {'restes': {'F1': reste(f1, auj), 'F2': reste(f2, auj)}, 'dus': dus, 'ecritures': ecr, 'relances': rel, 'brouillons': brou, 'echeances': ech}}
    sys.stdout.buffer.write(json.dumps(sortie, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
