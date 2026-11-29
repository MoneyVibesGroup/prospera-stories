#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-144 : les données de l'écran « Missions et factures » (Cabinet Diallo & Associés et ses clients de démonstration).

Produit le JSON de #misData du prototype. Rien n'est écrit à la main côté montants : lignes, TVA par ligne (arrondie au
franc, demi vers le haut), totaux, numéros, reste dû, retard et crédit sont CALCULÉS ici, puis relus et recalculés par
le JS (window.__lot8mis.verifier()). Le script s'arrête si une identité ne tient pas :
  - total d'une facture = somme de ses lignes ; TTC = HT + TVA ; TVA de chaque ligne = arrondi au franc ;
  - numéros HON-AAAA-NNNNNN consécutifs sans trou ni doublon, par année ; avoirs AVO-AAAA-NNNNNN de même ;
    un brouillon n'a pas de numéro ;
  - par client et pour le cabinet : facturé - avoirs - encaissé = reste dû - crédit ;
  - un avoir cite une facture émise et ne dépasse pas son TTC ;
  - les NIF des clients sont ceux des cartes du portefeuille du prototype (relus, jamais recopiés).
Aucune donnée de contribuable réelle : clients, signataires et téléphones sont fictifs.

Usage : python generer-honoraires-fe144.py [chemin du prototype]  → JSON sur la sortie standard
"""
import hashlib
import io
import json
import re
import sys
from datetime import date, timedelta

AUJ = '2026-11-29'
DELAI = 30
TVA = 18


def lire_cartes(chemin):
    t = io.open(chemin, encoding='utf-8', newline='').read()
    cartes = {}
    for nom, nif in re.findall(r'<h3>([^<]+)</h3><p class="dc-ident">NIF (\d+)', t):
        cartes[nom.replace('&amp;', '&')] = nif
    return cartes


def plus(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()


def ligne(prest, lib, qte, pu, tva=TVA):
    ht = qte * pu
    t = (ht * tva + 50) // 100          # arrondi au franc, demi vers le haut
    return {'prest': prest, 'lib': lib, 'qte': qte, 'pu': pu, 'tva': tva, 'ht': ht, 'tvaMt': t, 'ttc': ht + t}


def tot(lignes):
    return {'ht': sum(l['ht'] for l in lignes), 'tva': sum(l['tvaMt'] for l in lignes), 'ttc': sum(l['ttc'] for l in lignes)}


def construire(chemin):
    cartes = lire_cartes(chemin)
    CL = [
        ('kossi', 'Ets Kossi Distribution', 'Komlan Kossi', 'Gérant', 'k.kossi@kossi-distribution.example', '+228 90 •• •• 41', 'Boulevard du 13 Janvier, Lomé', 'Kofi Santos'),
        ('golfe', 'Pharmacie du Golfe', 'Dr Yawa Agbeko', 'Pharmacienne titulaire', 'y.agbeko@pharmacie-golfe.example', '+228 91 •• •• 07', 'Route de Aného, Baguida', 'Fatou Adjovi'),
        ('mutuelle', "Mutuelle d'Épargne Bè", 'Ama Lawson', 'Présidente du comité de gestion', 'a.lawson@mutuelle-be.example', '+228 92 •• •• 56', 'Rue des Artisans, Bè, Lomé', 'Awa Diallo'),
        ('togble', 'Menuiserie Togblé', 'Edem Togblé', 'Gérant', 'e.togble@menuiserie-togble.example', '+228 93 •• •• 18', 'Zone industrielle, Lomé', 'Kofi Santos'),
        ('tokoin', 'Boulangerie Tokoin', 'Sena Aklassou', 'Gérante', 's.aklassou@boulangerie-tokoin.example', '+228 98 •• •• 63', 'Rue de Tokoin, Lomé', 'Fatou Adjovi'),
    ]
    clients = []
    for cid, nom, gerant, fonction, mail, tel, adr, resp in CL:
        assert nom in cartes, 'carte du portefeuille introuvable : ' + nom
        clients.append({'id': cid, 'nom': nom, 'nif': cartes[nom], 'adresse': adr, 'signataire': {'nom': gerant, 'fonction': fonction, 'email': mail, 'tel': tel}, 'responsable': resp})

    prest = [
        {'id': 'P01', 'libelle': 'Mise en place de la comptabilité', 'type': 'FORFAIT', 'periodicite': None, 'unite': None, 'pu': 250000, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P02', 'libelle': 'Suivi comptable mensuel', 'type': 'ABONNEMENT', 'periodicite': 'MENSUELLE', 'unite': None, 'pu': 85000, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P03', 'libelle': 'Suivi fiscal trimestriel', 'type': 'ABONNEMENT', 'periodicite': 'TRIMESTRIELLE', 'unite': None, 'pu': 120000, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P04', 'libelle': 'États financiers de fin d\'exercice', 'type': 'ABONNEMENT', 'periodicite': 'ANNUELLE', 'unite': None, 'pu': 300000, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P05', 'libelle': 'Dossier de financement bancaire', 'type': 'FORFAIT', 'periodicite': None, 'unite': None, 'pu': 400000, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P06', 'libelle': 'Archivage à la boîte', 'type': 'VOLUME', 'periodicite': None, 'unite': 'boîte', 'pu': 2575, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P07', 'libelle': 'Bulletin de paie', 'type': 'VOLUME', 'periodicite': None, 'unite': 'bulletin', 'pu': 3500, 'tva': TVA, 'etat': 'ACTIVE'},
        {'id': 'P08', 'libelle': 'Tenue de caisse (ancienne formule)', 'type': 'ABONNEMENT', 'periodicite': 'MENSUELLE', 'unite': None, 'pu': 40000, 'tva': TVA, 'etat': 'RETIREE'},
    ]
    P = {p['id']: p for p in prest}

    def lm(pid, qte=1, pu=None):
        p = P[pid]
        return {'prest': pid, 'lib': p['libelle'], 'type': p['type'], 'periodicite': p['periodicite'], 'unite': p['unite'], 'qte': qte, 'pu': pu if pu is not None else p['pu'], 'tva': p['tva']}

    PERIM = 'Tenue de la comptabilité, déclarations fiscales de la période et états financiers de l\'exercice.'

    def h(txt):
        return hashlib.sha256(txt.encode('utf-8')).hexdigest()[:16]

    missions = [
        {'id': 'M-KOSSI', 'client': 'kossi', 'responsable': 'Kofi Santos', 'lignes': [lm('P01'), lm('P02'), lm('P06', 37)], 'effet': '2026-03-01', 'duree': 12, 'perimetre': PERIM, 'prepareePar': 'Kofi Santos',
         'courante': {'n': 1, 'etat': 'SIGNEE', 'envoyeLe': '2026-02-02', 'signataire': clients[0]['signataire'], 'lien': {'etat': 'UTILISE', 'code': '482619', 'essais': 0}, 'signeLe': '2026-02-09T10:14', 'mode': 'LIEN', 'canalCode': 'SMS', 'empreinte': h('M-KOSSI-v1'), 'fichier': None},
         'historique': []},
        {'id': 'M-GOLFE', 'client': 'golfe', 'responsable': 'Fatou Adjovi', 'lignes': [lm('P01', 1, 200000), lm('P03'), lm('P05')], 'effet': '2026-04-01', 'duree': 12, 'perimetre': PERIM, 'prepareePar': 'Fatou Adjovi',
         'courante': {'n': 1, 'etat': 'SIGNEE', 'envoyeLe': None, 'signataire': clients[1]['signataire'], 'lien': None, 'signeLe': '2026-03-12T16:05', 'mode': 'SCAN', 'canalCode': None, 'empreinte': h('M-GOLFE-v1'), 'fichier': {'nom': 'lettre-mission-golfe-signee.pdf', 'taille': '412 Ko'}},
         'historique': []},
        {'id': 'M-MUTUELLE', 'client': 'mutuelle', 'responsable': 'Awa Diallo', 'lignes': [lm('P02'), lm('P04')], 'effet': '2027-01-01', 'duree': 12, 'perimetre': PERIM, 'prepareePar': 'Awa Diallo',
         'courante': {'n': 1, 'etat': 'ENVOYEE', 'envoyeLe': '2026-11-24', 'signataire': clients[2]['signataire'], 'lien': {'etat': 'ACTIF', 'code': '731905', 'essais': 0}, 'signeLe': None, 'mode': None, 'canalCode': None, 'empreinte': None, 'fichier': None},
         'historique': []},
        {'id': 'M-TOGBLE', 'client': 'togble', 'responsable': 'Kofi Santos', 'lignes': [lm('P01', 1, 180000), lm('P02', 1, 60000)], 'effet': '2026-12-01', 'duree': 12, 'perimetre': PERIM, 'prepareePar': 'Kofi Santos',
         'courante': {'n': 1, 'etat': 'BROUILLON', 'envoyeLe': None, 'signataire': clients[3]['signataire'], 'lien': None, 'signeLe': None, 'mode': None, 'canalCode': None, 'empreinte': None, 'fichier': None},
         'historique': []},
    ]

    # --- les factures (non numérotées d'abord) ------------------------------------------------------------------------
    F = []

    def fac(client, mission, objet, d, lignes, pay=None, emise=True, par='Awa Diallo', cree=None, periode=None):
        F.append({'client': client, 'mission': mission, 'objet': objet, 'date': d, 'lignes': lignes, 'pay': pay or [], 'emise': emise, 'par': par, 'cree': cree, 'periode': periode})

    MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
    mode_alt = ['VIREMENT', 'MOBILE_MONEY']
    fac('kossi', 'M-KOSSI', 'Forfait de mise en place', '2026-02-09', [ligne('P01', 'Mise en place de la comptabilité', 1, 250000)], [(plus('2026-02-09', 11), 295000, 'VIREMENT')])
    for i, m in enumerate(range(3, 12)):
        d = '2026-%02d-01' % m
        ligs = [ligne('P02', 'Suivi comptable mensuel — %s 2026' % MOIS[m - 1], 1, 85000)]
        ttc = tot(ligs)['ttc']
        if m <= 8:
            pay = [(plus(d, 9), ttc, mode_alt[i % 2])]
        elif m == 10:
            pay = [(plus(d, 19), 50000, 'ESPECES')]
        else:
            pay = []
        fac('kossi', 'M-KOSSI', 'Suivi comptable mensuel — %s 2026' % MOIS[m - 1], d, ligs, pay, periode=d[:7])
    fac('golfe', 'M-GOLFE', 'Forfait de mise en place', '2026-03-12', [ligne('P01', 'Mise en place de la comptabilité', 1, 200000)], [('2026-03-25', 236000, 'VIREMENT')])
    for i, (d, lib) in enumerate([('2026-04-01', '2e trimestre 2026'), ('2026-07-01', '3e trimestre 2026'), ('2026-10-01', '4e trimestre 2026')]):
        ligs = [ligne('P03', 'Suivi fiscal trimestriel — ' + lib, 1, 120000)]
        pay = [(plus(d, 12), tot(ligs)['ttc'], 'VIREMENT')] if i < 2 else []
        fac('golfe', 'M-GOLFE', 'Suivi fiscal trimestriel — ' + lib, d, ligs, pay, periode=d[:7])
    # deux brouillons préparés par le collaborateur : ils n'ont PAS de numéro
    fac('kossi', 'M-KOSSI', 'Archivage de 37 boîtes', '2026-11-28', [ligne('P06', 'Archivage à la boîte', 37, 2575)], emise=False, par='Kofi Santos', cree='2026-11-28')
    fac('golfe', 'M-GOLFE', 'Dossier de financement bancaire', '2026-11-27', [ligne('P05', 'Dossier de financement bancaire', 1, 400000)], emise=False, par='Fatou Adjovi', cree='2026-11-27')

    # numéros attribués à l'émission, dans l'ordre des dates (puis du portefeuille), sans trou
    emises = sorted([f for f in F if f['emise']], key=lambda f: (f['date'], [c['id'] for c in clients].index(f['client'])))
    seq = {}
    for f in emises:
        an = f['date'][:4]
        seq[an] = seq.get(an, 0) + 1
        f['numero'] = 'HON-%s-%06d' % (an, seq[an])
    factures = []
    for i, f in enumerate(F, 1):
        t = tot(f['lignes'])
        o = {'id': 'F-%03d' % i, 'client': f['client'], 'mission': f['mission'], 'objet': f['objet'], 'numero': f.get('numero'), 'etat': 'EMISE' if f['emise'] else 'BROUILLON',
             'periode': f['periode'], 'creeLe': f['cree'] or f['date'], 'creePar': f['par'], 'emiseLe': f['date'] if f['emise'] else None, 'emisePar': 'Awa Diallo' if f['emise'] else None,
             'echeance': plus(f['date'], DELAI) if f['emise'] else None, 'lignes': f['lignes'], 'ht': t['ht'], 'tva': t['tva'], 'ttc': t['ttc'],
             'paiements': [{'date': d, 'montant': m, 'mode': md} for d, m, md in f['pay']]}
        factures.append(o)
    # F-xxx : les ids suivent l'ordre de saisie ci-dessus ; les numéros, l'ordre d'émission
    parlib = {(f['client'], f['objet']): f for f in factures}
    f_golfe_t3 = parlib[('golfe', 'Suivi fiscal trimestriel — 3e trimestre 2026')]
    avoirs = [{'id': 'A-001', 'numero': 'AVO-2026-000001', 'facture': f_golfe_t3['id'], 'date': '2026-11-10', 'par': 'Awa Diallo', 'motif': 'Remise accordée sur le 3e trimestre',
               'lignes': [ligne(None, 'Remise sur le suivi fiscal du 3e trimestre 2026', 1, 50000)]}]
    for a in avoirs:
        t = tot(a['lignes'])
        a.update(t)

    # --- verifications d'identité ----------------------------------------------------------------------------------
    byid = {f['id']: f for f in factures}
    for f in factures:
        assert f['ht'] == sum(l['ht'] for l in f['lignes']) and f['tva'] == sum(l['tvaMt'] for l in f['lignes']) and f['ttc'] == f['ht'] + f['tva']
        for l in f['lignes']:
            assert l['tvaMt'] == (l['qte'] * l['pu'] * l['tva'] + 50) // 100 and l['ttc'] == l['ht'] + l['tvaMt'] and l['ht'] == l['qte'] * l['pu']
        if f['etat'] == 'BROUILLON':
            assert f['numero'] is None and not f['paiements']
        else:
            assert re.match(r'^HON-\d{4}-\d{6}$', f['numero'])
            assert sum(p['montant'] for p in f['paiements']) <= f['ttc']
    for an in seq:
        ns = sorted(int(f['numero'][-6:]) for f in factures if f['numero'] and f['numero'][4:8] == an)
        assert ns == list(range(1, len(ns) + 1)), 'numéros HON ' + an + ' : trou ou doublon'
    ns = sorted(int(a['numero'][-6:]) for a in avoirs)
    assert ns == list(range(1, len(ns) + 1)), 'numéros AVO : trou ou doublon'
    for a in avoirs:
        assert a['facture'] in byid and byid[a['facture']]['etat'] == 'EMISE' and a['ttc'] <= byid[a['facture']]['ttc']
        assert a['tva'] == (a['ht'] * TVA + 50) // 100

    def bilan(cl):
        F_ = A_ = E_ = R_ = X_ = RET = 0
        for f in factures:
            if f['etat'] != 'EMISE' or (cl and f['client'] != cl):
                continue
            av = sum(a['ttc'] for a in avoirs if a['facture'] == f['id'])
            cash = sum(p['montant'] for p in f['paiements'] if p['mode'] != 'CREDIT')
            cr = sum(p['montant'] for p in f['paiements'] if p['mode'] == 'CREDIT')
            net = f['ttc'] - av
            reste = max(0, net - cash - cr)
            exces = max(0, cash + cr - net)
            F_ += f['ttc']; A_ += av; E_ += cash; R_ += reste; X_ += exces - cr
            if reste > 0 and f['echeance'] < AUJ:
                RET += reste
        assert F_ - A_ - E_ == R_ - X_, 'identité facturé − avoirs − encaissé = reste dû − crédit'
        return {'facture': F_, 'avoirs': A_, 'encaisse': E_, 'resteDu': R_, 'retard': RET, 'credit': X_}

    totaux = {c['id']: bilan(c['id']) for c in clients}
    totaux['cabinet'] = bilan(None)
    for k in ('facture', 'avoirs', 'encaisse', 'resteDu', 'retard', 'credit'):
        assert totaux['cabinet'][k] == sum(totaux[c['id']][k] for c in clients), k

    return {
        'auj': AUJ, 'delai': DELAI, 'tvaDefaut': TVA,
        'cabinet': {'nom': 'Cabinet Diallo & Associés', 'adresse': '12 rue des Experts, Lomé', 'nif': '1000330219', 'rccm': 'TG-LOM-2016-B-0091', 'tel': '+228 90 12 34 56'},
        'modele': {'version': '2026.1', 'publieLe': '2026-11-20', 'note': "Modèle de base publié par Money Vibes. Aucun modèle de l'Ordre n'a été trouvé : à faire relire par votre cabinet avant usage."},
        'reglages': {'abonnement': 'BROUILLON', 'compte': 'pispi-1', 'delai': DELAI, 'tva': TVA},
        'comptes': [{'id': 'pispi-1', 'libelle': 'Compte professionnel du cabinet · PI-SPI (Banque Atlantique Togo, •••• 4821)'},
                    {'id': 'feda-1', 'libelle': 'Compte FedaPay du cabinet · Mobile Money'}],
        'prestations': prest, 'clients': clients, 'missions': missions, 'factures': factures, 'avoirs': avoirs, 'totaux': totaux,
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else 'prototypes/prospera-prototype.html'
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
