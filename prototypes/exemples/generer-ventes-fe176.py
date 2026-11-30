#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-176 : la PME facture ses clients (1) : devis, proforma, acceptation en ligne, conversion en facture (données de #vteData).

Le script LIT, dans le prototype :
  - #misData (FE-144) : la fiche d'Ets Kossi Distribution (nom, NIF, adresse, dirigeant) ;
  - le texte du prototype : le RCCM d'Ets Kossi, écrit à côté du même NIF (« NIF 1000745307 · RCCM TG-LOM-2019-A-1204 ») ;
  - #pmeData (FE-168) : la date du jour, le prénom du dirigeant, le nom du dossier.
Il FABRIQUE : le catalogue d'articles de la PME (une distribution alimentaire), six clients fictifs de la PME, six devis et proformas, deux factures
déjà émises, la suite reprise (dernier numéro avant Prospera : FAC-2026-000142), les liens d'acceptation et les traces d'acceptation (nom déclaré,
date, canal, empreintes SHA-256).
Règle des montants (celle de prospera-ventes-service, FR-45) : TVA calculée PAR TAUX sur le total HT du document, un seul arrondi par taux, au franc
(arrondi à l'unité : (base × taux + 50) // 100). Ce n'est pas la règle par ligne de FE-144 (honoraires du cabinet) : deux documents, deux services.
Empreintes : empreinte du document = SHA-256 de « numéro|client|lignes|HT|TVA|TTC » (lignes = article:quantité:prix:taux, séparées par des virgules) ;
empreinte de l'acceptation = SHA-256 de « empreinte du document|nom déclaré|date ».
Il s'arrête si :
  - l'identité d'Ets Kossi (NIF, RCCM, adresse, dirigeant) ne se retrouve pas dans le prototype ;
  - un total n'est pas la somme de ses lignes, ou une TVA n'est pas celle de la règle ci-dessus ;
  - les numéros d'une série ne se suivent pas sans trou (factures : à partir du dernier numéro repris), ou un brouillon porte un numéro ;
  - une facture issue d'un devis n'est pas ligne à ligne, total à total, le devis accepté ;
  - un devis accepté n'a pas sa trace (nom, date, canal, deux empreintes justes) ou un lien utilisé est encore actif ;
  - un chiffre attendu ne se retrouve pas (devis en attente, à transformer, lien expiré, factures, prochains numéros).
Aucune donnée de contribuable n'est lue ; clients, téléphones et NIF des clients sont FICTIFS.

Usage : python -I generer-ventes-fe176.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import hashlib
import io
import json
import os
import re
import sys
from datetime import date, timedelta

ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')
VALIDITE = 15      # jours de validité d'un devis
LIEN_JOURS = 7     # durée du lien d'acceptation (patron de FE-144)
DELAI = 30         # échéance d'une facture, en jours

ARTICLES = [
    ('A01', 'RIZ-25', 'Riz brisé', 'sac de 25 kg', 14500),
    ('A02', 'HUI-20', 'Huile végétale', 'bidon de 20 L', 28000),
    ('A03', 'SUC-10', 'Sucre en poudre', 'carton de 10 kg', 9800),
    ('A04', 'FAR-50', 'Farine de blé', 'sac de 50 kg', 21500),
    ('A05', 'TOM-24', 'Tomate concentrée', 'carton de 24 boîtes', 17400),
    ('A06', 'SAV-24', 'Savon de ménage', 'carton de 24', 12000),
    ('A07', 'EAU-12', 'Eau minérale', 'pack de 12', 3600),
]
CLIENTS = [
    ('c1', 'Boutique Chez Ablavi', 'Mme Ablavi Dosseh', '+228 91 •• •• 12', 'Marché de Bè, Lomé', None),
    ('c2', 'Épicerie du Marché de Hanoukopé', 'M. Kokou Mensah', '+228 92 •• •• 33', 'Hanoukopé, Lomé', None),
    ('c3', 'Revendeur Tchalla et Frères', 'M. Moussa Tchalla', '+228 93 •• •• 54', 'Zongo, Lomé', '1000398421'),
    ('c4', 'Restaurant Le Palmier', 'Mme Afi Gbeto', '+228 90 •• •• 68', 'Agoè, Lomé', None),
    ('c5', 'Supérette d’Adidogomé', 'M. Yao Koffi', '+228 91 •• •• 75', 'Adidogomé, Lomé', '1000611203'),
    ('c6', 'Boutique Ahlon', 'Mme Sika Ahlon', '+228 92 •• •• 81', 'Tokoin, Lomé', None),
]


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def lire(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def json_de(t, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, t, re.S)
    assert m, 'le prototype ne contient pas #%s' % ident
    return json.loads(m.group(1))


def calcul(lignes):
    """HT, TVA par taux (un arrondi par taux), TVA, TTC."""
    for l in lignes:
        l['ht'] = l['qte'] * l['pu']
    ht = sum(l['ht'] for l in lignes)
    bases = {}
    for l in lignes:
        bases[l['tva']] = bases.get(l['tva'], 0) + l['ht']
    par = [{'taux': t, 'base': b, 'mt': (b * t + 50) // 100} for t, b in sorted(bases.items())]
    tva = sum(p['mt'] for p in par)
    return {'ht': ht, 'tvaParTaux': par, 'tva': tva, 'ttc': ht + tva}


def canon(numero, client, lignes, tot):
    ls = ','.join('%s:%d:%d:%d' % (l['art'], l['qte'], l['pu'], l['tva']) for l in lignes)
    return '|'.join([numero, client, ls, str(tot['ht']), str(tot['tva']), str(tot['ttc'])])


def plus(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    t = lire(chemin)
    mis, pme = json_de(t, 'misData'), json_de(t, 'pmeData')
    auj = pme['auj']
    kossi = [c for c in mis['clients'] if c['id'] == 'kossi']
    assert len(kossi) == 1 and kossi[0]['nom'] == 'Ets Kossi Distribution', 'la fiche d’Ets Kossi a changé'
    kossi = kossi[0]
    m = re.search(r'NIF %s · RCCM (TG-LOM-\d{4}-[A-Z]-\d+)' % re.escape(kossi['nif']), t)
    assert m, 'le RCCM d’Ets Kossi n’est plus écrit à côté de son NIF'
    assert kossi['signataire']['nom'] == 'Komlan Kossi' and pme['prenom'] == 'Komlan', 'le dirigeant a changé'
    emetteur = {'nom': kossi['nom'], 'nif': kossi['nif'], 'rccm': m.group(1), 'adresse': kossi['adresse'],
                'tel': kossi['signataire']['tel'], 'dirigeant': kossi['signataire']['nom'], 'fonction': kossi['signataire']['fonction']}
    annee = auj[:4]
    arts = dict((a[0], {'id': a[0], 'ref': a[1], 'lib': a[2], 'unite': a[3], 'pu': a[4], 'tva': 18}) for a in ARTICLES)
    clients = [{'id': c[0], 'nom': c[1], 'contact': c[2], 'tel': c[3], 'adresse': c[4], 'nif': c[5]} for c in CLIENTS]

    def lignes(*qs):
        r = []
        for a, q in qs:
            x = arts[a]
            r.append({'art': a, 'lib': x['lib'] + ', ' + x['unite'], 'ref': x['ref'], 'qte': q, 'pu': x['pu'], 'tva': x['tva']})
        return r

    docs, fac = [], []

    def doc(i, typ, numero, cl, ls, cree, envoye, etat, lien, accept=None, refus=None, facture=None):
        d = {'id': 'D%d' % i, 'type': typ, 'numero': numero, 'client': cl, 'lignes': ls, 'creeLe': cree, 'envoyeLe': envoye,
             'valableJusquau': plus(envoye, VALIDITE) if envoye else None, 'etat': etat, 'lien': lien, 'acceptation': None,
             'refus': refus, 'facture': facture}
        d.update(calcul(ls))
        if accept:
            e = sha(canon(numero, cl, ls, d))
            d['acceptation'] = {'par': accept[0], 'le': accept[1], 'canal': 'SMS', 'empreinteDoc': e, 'empreinte': sha('%s|%s|%s' % (e, accept[0], accept[1]))}
        docs.append(d)
        return d

    p = annee + '-'
    d1 = doc(1, 'DEVIS', 'DEV-' + p + '000001', 'c2', lignes(('A01', 20), ('A02', 5)), '2026-11-21', '2026-11-21', 'FACTURE',
             {'code': '482913', 'envoyeLe': '2026-11-21', 'etat': 'UTILISE', 'essais': 0}, ('Kokou Mensah', '2026-11-22T09:15'), facture='F1')
    doc(2, 'DEVIS', 'DEV-' + p + '000002', 'c3', lignes(('A04', 10), ('A03', 20)), '2026-11-22', '2026-11-22', 'ENVOYE',
        {'code': '730456', 'envoyeLe': '2026-11-22', 'etat': 'ACTIF', 'essais': 0})
    doc(3, 'DEVIS', 'DEV-' + p + '000003', 'c4', lignes(('A02', 2), ('A05', 6)), '2026-11-23', '2026-11-23', 'REFUSE',
        {'code': '155208', 'envoyeLe': '2026-11-23', 'etat': 'UTILISE', 'essais': 0}, refus={'le': '2026-11-24T16:05', 'motif': 'Le prix est trop élevé pour ce mois-ci.'})
    doc(4, 'DEVIS', 'DEV-' + p + '000004', 'c1', lignes(('A01', 10), ('A07', 30), ('A06', 4)), '2026-11-26', '2026-11-26', 'ACCEPTE',
        {'code': '609371', 'envoyeLe': '2026-11-26', 'etat': 'UTILISE', 'essais': 0}, ('Ablavi Dosseh', '2026-11-28T10:42'))
    doc(5, 'DEVIS', 'DEV-' + p + '000005', 'c5', lignes(('A04', 20), ('A01', 15)), '2026-11-27', '2026-11-27', 'ENVOYE',
        {'code': '274850', 'envoyeLe': '2026-11-27', 'etat': 'ACTIF', 'essais': 0})
    doc(6, 'PROFORMA', 'PRO-' + p + '000001', 'c4', lignes(('A02', 4), ('A07', 20)), '2026-11-28', '2026-11-28', 'ENVOYE',
        {'code': '918042', 'envoyeLe': '2026-11-28', 'etat': 'ACTIF', 'essais': 0})
    doc(7, 'DEVIS', None, 'c6', lignes(('A01', 4)), '2026-11-29', None, 'BROUILLON', None)

    reprise = {'dernier': 142, 'annee': int(annee), 'par': 'Awa Diallo', 'le': '2026-11-20'}

    def facture(i, numero, cl, ls, emise, doc_id):
        f = {'id': 'F%d' % i, 'numero': numero, 'doc': doc_id, 'client': cl, 'lignes': ls, 'emiseLe': emise, 'echeance': plus(emise, DELAI),
             'envoyeeLe': emise,
             'mentions': {'emetteur': dict((k, emetteur[k]) for k in ('nom', 'nif', 'rccm', 'adresse', 'tel')),
                          'client': dict((k, [c for c in clients if c['id'] == cl][0][k]) for k in ('nom', 'adresse', 'nif'))}}
        f.update(calcul(ls))
        fac.append(f)

    facture(1, 'FAC-' + p + '%06d' % (reprise['dernier'] + 1), 'c2', [dict(l) for l in d1['lignes']], '2026-11-23', 'D1')
    facture(2, 'FAC-' + p + '%06d' % (reprise['dernier'] + 2), 'c1', lignes(('A07', 40)), '2026-11-25', None)

    # ───────── les garde-fous ─────────
    for x in docs + fac:
        assert x['ht'] == sum(l['qte'] * l['pu'] for l in x['lignes']), ('HT ≠ somme des lignes', x['id'])
        for pt in x['tvaParTaux']:
            base = sum(l['ht'] for l in x['lignes'] if l['tva'] == pt['taux'])
            assert pt['base'] == base and pt['mt'] == (base * pt['taux'] + 50) // 100, ('TVA par taux', x['id'])
        assert x['tva'] == sum(pt['mt'] for pt in x['tvaParTaux']) and x['ttc'] == x['ht'] + x['tva'], ('TTC', x['id'])

    def suite(typ):
        return [d['numero'] for d in docs if d['type'] == typ and d['numero']]

    for typ, pre in (('DEVIS', 'DEV-'), ('PROFORMA', 'PRO-')):
        ns = suite(typ)
        assert ns == [pre + p + '%06d' % (k + 1) for k in range(len(ns))], ('numéros qui ne se suivent pas', typ, ns)
    nf = [f['numero'] for f in fac]
    assert nf == ['FAC-' + p + '%06d' % (reprise['dernier'] + 1 + k) for k in range(len(nf))], ('factures : trou', nf)
    assert sorted([f['emiseLe'] for f in fac]) == [f['emiseLe'] for f in fac], 'les factures ne sont pas dans l’ordre des dates'
    assert all(d['numero'] is None for d in docs if d['etat'] == 'BROUILLON') and all(d['numero'] for d in docs if d['etat'] != 'BROUILLON'), 'un brouillon ne porte pas de numéro'
    for f in fac:
        if f['doc']:
            d = [x for x in docs if x['id'] == f['doc']][0]
            assert d['etat'] == 'FACTURE' and d['facture'] == f['id'] and d['client'] == f['client'], ('facture ≠ devis', f['id'])
            assert [(l['art'], l['qte'], l['pu'], l['tva']) for l in f['lignes']] == [(l['art'], l['qte'], l['pu'], l['tva']) for l in d['lignes']], 'lignes de la facture ≠ devis'
            assert (f['ht'], f['tva'], f['ttc']) == (d['ht'], d['tva'], d['ttc']), 'totaux de la facture ≠ devis'
    for d in docs:
        if d['etat'] in ('ACCEPTE', 'FACTURE'):
            a = d['acceptation']
            assert a and a['par'] and a['le'] and a['canal'] == 'SMS', ('trace d’acceptation incomplète', d['id'])
            assert a['empreinteDoc'] == sha(canon(d['numero'], d['client'], d['lignes'], d)), ('empreinte du document', d['id'])
            assert a['empreinte'] == sha('%s|%s|%s' % (a['empreinteDoc'], a['par'], a['le'])), ('empreinte de l’acceptation', d['id'])
        if d['lien'] and d['etat'] in ('ACCEPTE', 'FACTURE', 'REFUSE'):
            assert d['lien']['etat'] == 'UTILISE', ('un lien utilisé doit être fermé', d['id'])
    attendus = {
        'enAttente': sorted(d['id'] for d in docs if d['etat'] == 'ENVOYE' and d['lien']['etat'] == 'ACTIF' and (date.fromisoformat(auj) - date.fromisoformat(d['lien']['envoyeLe'])).days <= LIEN_JOURS),
        'aTransformer': sorted(d['id'] for d in docs if d['etat'] == 'ACCEPTE'),
        'lienExpire': sorted(d['id'] for d in docs if d['etat'] == 'ENVOYE' and (date.fromisoformat(auj) - date.fromisoformat(d['lien']['envoyeLe'])).days > LIEN_JOURS),
        'factures': len(fac), 'facturesTtc': sum(f['ttc'] for f in fac),
        'prochaines': {'FACTURE': 'FAC-' + p + '%06d' % (reprise['dernier'] + len(fac) + 1), 'DEVIS': 'DEV-' + p + '%06d' % (len(suite('DEVIS')) + 1),
                       'PROFORMA': 'PRO-' + p + '%06d' % (len(suite('PROFORMA')) + 1)},
    }
    assert attendus['enAttente'] == ['D5', 'D6'] and attendus['aTransformer'] == ['D4'] and attendus['lienExpire'] == ['D2'], ('la démonstration veut deux devis en attente, un à transformer, un lien expiré', attendus)
    assert attendus['prochaines']['FACTURE'] == 'FAC-%s-000145' % annee, attendus
    noms = [c['nom'] for c in clients]
    assert len(set(noms)) == len(noms), 'deux clients du même nom'

    sortie = {'auj': auj, 'delai': DELAI, 'validite': VALIDITE, 'lienJours': LIEN_JOURS, 'emetteur': emetteur, 'reprise': reprise,
              'prefixes': {'DEVIS': 'DEV-', 'PROFORMA': 'PRO-', 'FACTURE': 'FAC-'}, 'articles': [arts[a[0]] for a in ARTICLES], 'clients': clients,
              'docs': docs, 'factures': fac, 'attendus': attendus}
    sys.stdout.buffer.write(json.dumps(sortie, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
