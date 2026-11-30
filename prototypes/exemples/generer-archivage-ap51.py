#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AP-51 : la console voit l'archivage de chaque cabinet (données de #ap51Data, prototype de la console).

Le script LIT, dans le prototype du cabinet (FE-143, FE-151) : #arcData (le fonds du client de démonstration, ses boîtes cotées, son bordereau scellé, les
lots, les deux autres fonds du cabinet que la recherche FE-151 montre, et le bloc `quota`). Le cabinet de référence, le Cabinet Diallo & Associés, a donc
EXACTEMENT les chiffres que son application affiche : 431 292 416 octets sur 20 Go (quota du service). Les compteurs suivent le contrat de STORY-1125 :
  - piecesVersees = les lignes de tous les bordereaux ; pagesVersees = leurs pages (une ligne sans nombre de pages compte 0) ;
  - boitesCotees  = les boîtes cotées sur les rayons ; fonds / fondsOuverts / fondsFermes ; volumeOctets = les versions stockées ;
  - quota = { quotaOctets, source: OFFRE | SERVICE, offre?, poseLe?, posePar? } ; utilisationPourcent = entier arrondi par défaut ; depasse = volume > quota.
Il FABRIQUE (marqué [ASSUMPTION] dans les notes de l'écran) : la répartition mensuelle de Diallo (on sait qu'il a ouvert le fonds de démonstration le 12/10 et versé
le bordereau le 15/10 ; les deux autres fonds du cabinet sont placés en septembre), et les trois autres cabinets de la console (Cabinet Agbéko & Associés, Cabinet Ouédraogo Audit,
Cabinet Ndiaye Conseil : un proche du quota, un au-dessus, un loin du quota). Les noms et paliers d'offre (« Pack 5 Go », « Pack 50 Go ») sont des exemples : le quota
et le prix de l'offre sont la question Q-SC-5, restée à l'utilisateur.
Aucun nom de pièce, de dossier, de client ni de tiers n'est écrit dans le JSON : des compteurs seulement (AC-3).
Il s'arrête si :
  - une identité du cabinet ne tient pas (volume 431 292 416 ; quota 20 Go, source SERVICE ; 25 lignes au bordereau scellé ; 6 boîtes cotées + 2 des deux autres fonds ;
    48 pages au lot de reprise) ;
  - le total d'un cabinet n'est pas la somme de ses mois ;
  - un cabinet ne tombe pas dans l'état voulu (Diallo : loin ; Agbéko : proche, 80 % et plus ; Ouédraogo : au-dessus ; Ndiaye : loin).
Aucune donnée de contribuable n'est lue.

Usage : python -I generer-archivage-ap51.py [chemin du prototype du cabinet]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')
GO = 1073741824
MO = 1048576
AUJ = '2026-11-30'
MOIS = ['2025-12', '2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06', '2026-07', '2026-08', '2026-09', '2026-10', '2026-11']
SEUIL = 80


def stop(msg):
    sys.stderr.write('ARRÊT : %s\n' % msg)
    sys.exit(1)


def arc(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        t = f.read()
    m = re.search(r'<script type="application/json" id="arcData">(.*?)</script>', t, re.S)
    if not m:
        stop('#arcData introuvable dans le prototype du cabinet')
    return json.loads(m.group(1))


def zero():
    return {'fondsOuverts': 0, 'fondsFermes': 0, 'piecesVersees': 0, 'pagesVersees': 0, 'volumeOctets': 0, 'boitesCotees': 0}


def cabinet(org, nom, pays, quota, mois):
    """mois : {'AAAA-MM': dict partiel}. Rend le cabinet avec ses douze mois (zéros compris) et son total (la somme)."""
    ms = {}
    for k in MOIS:
        z = zero()
        z.update(mois.get(k, {}))
        ms[k] = z
    inconnus = set(mois) - set(MOIS)
    if inconnus:
        stop('mois hors de la fenêtre de douze mois : %s' % sorted(inconnus))
    tot = {
        'fonds': sum(m['fondsOuverts'] for m in ms.values()),
        'fondsFermes': sum(m['fondsFermes'] for m in ms.values()),
        'piecesVersees': sum(m['piecesVersees'] for m in ms.values()),
        'pagesVersees': sum(m['pagesVersees'] for m in ms.values()),
        'volumeOctets': sum(m['volumeOctets'] for m in ms.values()),
        'boitesCotees': sum(m['boitesCotees'] for m in ms.values()),
    }
    tot['fondsOuverts'] = tot['fonds'] - tot['fondsFermes']
    return {'orgId': org, 'nom': nom, 'pays': pays, 'total': tot, 'mois': ms, 'quota': quota}


def etat(c):
    q = c['quota']['quotaOctets']
    v = c['total']['volumeOctets']
    pct = (v * 100) // q
    return pct, v > q


def construire(chemin):
    d = arc(chemin)
    # --- Diallo : ce que son application affiche (FE-143, FE-151) -----------------------------------------------------------------
    if d['quota']['volumeOctets'] != 431292416 or d['quota']['quotaOctets'] != 20 * GO or d['quota']['source'] != 'SERVICE' or d['quota']['depasse']:
        stop('le quota du cabinet de référence a changé dans le prototype : %r' % d['quota'])
    scelles = [b for b in d['bordereaux'] if b.get('scelle')]
    if len(scelles) != 1 or len(scelles[0]['pieceIds']) != 25:
        stop('le bordereau scellé du fonds de démonstration doit avoir 25 lignes')
    lot_reprise = [l for l in d['lots'] if l['flux'] == 'REPRISE']
    if len(lot_reprise) != 1 or lot_reprise[0]['pagesAnnoncees'] != 48 or lot_reprise[0]['documentsAnnonces'] != 21:
        stop('le lot de reprise doit annoncer 21 documents et 48 pages')
    pieces = {p['pieceId']: p for p in d['pieces']}
    lignes = scelles[0]['pieceIds']
    avec_pages = [i for i in lignes if pieces[i]['lotId'] == lot_reprise[0]['lotId']]
    if len(avec_pages) != 21:
        stop('21 lignes du bordereau viennent du lot de reprise (les autres n\'ont pas de nombre de pages)')
    cotees = [b for b in d['boites'] if b.get('cote')]
    if len(cotees) != 6:
        stop('six boîtes cotées dans le fonds de démonstration')
    autres = {a['fonds'] for a in d['autres']}
    if len(autres) != 2 or not all(a.get('cote') for a in d['autres']):
        stop('FE-151 montre deux autres fonds du cabinet, une pièce cotée chacun')
    pages_kossi = lot_reprise[0]['pagesAnnoncees']  # les 4 autres lignes : 0 page comptée
    # le volume : 431 292 416 octets en tout, répartis sur les mois où il est arrivé (septembre : deux petits fonds ; octobre : la reprise ; novembre : les lots du courant)
    vol_sep, vol_nov = 9 * MO, 12 * MO
    vol_oct = d['quota']['volumeOctets'] - vol_sep - vol_nov
    diallo = cabinet(
        'ORG-10004', 'Cabinet Diallo & Associés', 'Togo',
        {'quotaOctets': d['quota']['quotaOctets'], 'source': d['quota']['source']},
        {
            '2026-09': {'fondsOuverts': len(autres), 'piecesVersees': len(autres), 'boitesCotees': len(autres), 'volumeOctets': vol_sep},
            '2026-10': {'fondsOuverts': 1, 'piecesVersees': len(lignes), 'pagesVersees': pages_kossi, 'boitesCotees': len(cotees), 'volumeOctets': vol_oct},
            '2026-11': {'volumeOctets': vol_nov},
        })
    t = diallo['total']
    if (t['fonds'], t['piecesVersees'], t['pagesVersees'], t['boitesCotees'], t['volumeOctets']) != (3, 27, 48, 8, 431292416):
        stop('identité de Diallo rompue : %r' % t)

    # --- les trois autres cabinets de la console [ASSUMPTION] -------------------------------------------------------------------
    def serie(octets_mo, fonds, fermes, pieces, pages, boites, debut='2026-06'):
        i0 = MOIS.index(debut)
        out = {}
        for i, k in enumerate(MOIS[i0:]):
            out[k] = {'fondsOuverts': fonds[i], 'fondsFermes': fermes[i], 'piecesVersees': pieces[i], 'pagesVersees': pages[i],
                      'boitesCotees': boites[i], 'volumeOctets': octets_mo[i] * MO}
        return out
    lome = cabinet(
        'ORG-10172', 'Cabinet Agbéko & Associés', 'Togo',
        {'quotaOctets': 20 * GO, 'source': 'SERVICE'},
        serie([3100, 2900, 3400, 3300, 2950, 2150], [4, 3, 5, 2, 3, 2], [0, 1, 0, 0, 1, 0], [310, 280, 340, 300, 260, 190],
              [920, 840, 1010, 890, 790, 560], [12, 9, 14, 11, 10, 6]))
    ouaga = cabinet(
        'ORG-10174', 'Cabinet Ouédraogo Audit', 'Burkina Faso',
        {'quotaOctets': 5 * GO, 'source': 'OFFRE', 'offre': 'Pack 5 Go', 'poseLe': '2026-03-02', 'posePar': 'admin@moneyvibes.io'},
        serie([900, 1100, 1000, 1200, 900, 550], [2, 1, 2, 1, 1, 0], [0, 0, 0, 0, 0, 0], [120, 150, 140, 160, 110, 70],
              [340, 410, 390, 450, 300, 180], [4, 5, 4, 6, 3, 2]))
    thies = cabinet(
        'ORG-10176', 'Cabinet Ndiaye Conseil', 'Sénégal',
        {'quotaOctets': 50 * GO, 'source': 'OFFRE', 'offre': 'Pack 50 Go', 'poseLe': '2026-05-18', 'posePar': 'admin@moneyvibes.io'},
        serie([1900, 2300, 2100, 1800, 2000, 1500], [3, 2, 4, 2, 3, 1], [0, 0, 1, 0, 0, 0], [260, 300, 280, 240, 270, 200],
              [780, 900, 850, 720, 810, 600], [9, 7, 10, 6, 8, 5]))
    cabs = [diallo, lome, ouaga, thies]

    # --- identités -------------------------------------------------------------------------------------------------------------
    voulu = {'ORG-10004': ('ok', 2), 'ORG-10172': ('proche', 86), 'ORG-10174': ('depasse', 110), 'ORG-10176': ('ok', 22)}
    attendu = {'proches': 0, 'depasses': 0, 'archivent': len(cabs)}
    for c in cabs:
        pct, dep = etat(c)
        etat_c = 'depasse' if dep else ('proche' if pct >= SEUIL else 'ok')
        if (etat_c, pct) != voulu[c['orgId']]:
            stop('%s : état %s à %d %% (voulu %r)' % (c['nom'], etat_c, pct, voulu[c['orgId']]))
        attendu['proches'] += etat_c == 'proche'
        attendu['depasses'] += etat_c == 'depasse'
        if c['total']['fondsOuverts'] < 0:
            stop('%s : plus de fonds fermés que de fonds' % c['nom'])
    return {
        'auj': AUJ, 'moisCourant': MOIS[-1], 'mois': MOIS, 'seuilProche': SEUIL, 'quotaService': 20 * GO,
        'cabinets': cabs,
        'attendu': {
            'proches': attendu['proches'], 'depasses': attendu['depasses'], 'archivent': attendu['archivent'],
            'diallo': {'volumeOctets': 431292416, 'pourcent': 2, 'fonds': 3, 'pieces': 27, 'pages': 48, 'boites': 8},
            'ordre': ['ORG-10174', 'ORG-10172', 'ORG-10176', 'ORG-10004'],
        },
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    sortie = json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':'))
    sys.stdout.buffer.write(sortie.encode('utf-8'))
