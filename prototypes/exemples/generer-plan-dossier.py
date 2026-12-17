#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le plan de comptes UNIQUE de chaque dossier (données de #planDossierData du prototype) : corrige l'écart « deux plans » (30/11).

Avant, chaque écran de la comptabilité portait SA copie du plan d'Ets Kossi Distribution (FE-159, 160, 161, 163 : une liste à plat ;
FE-169 et FE-171 : un plan par comptabilité ; FE-170 : une liste de comptes de charge ; FE-149/150 : le référentiel et des comptes propres).
Elles ne se recoupaient pas : un compte créé dans FE-169 n'existait pas dans FE-159. Désormais :
  - CE script est la seule source : un plan pour Ets Kossi Distribution (« kossi »), un pour le cabinet (« cabinet ») ; il est écrit dans
    #planDossierData, et les écrans le lisent par window.planDossier(<comptabilité>) (aucun écran n'en garde de copie) ;
  - les gestes qui ajoutent un compte (« Créer ce compte » de FE-169, « Ajouter au plan » de FE-172) l'écrivent dans CE plan, avec
    leur origine, donc tous les écrans le voient ; le plan de DÉPART ne contient aucun des comptes que ces gestes ajoutent.

Le script LIT le prototype pour recouper : le plan des comptes propres de FE-148 (#planData), les comptes que chaque écran emploie
(FE-159, 160, 161, 162, 163, 169, 170, 171, 172, 149/150 : tout compte d'Ets Kossi est au plan d'Ets Kossi, tout compte du cabinet au plan du
cabinet), et qu'AUCUN bloc de données ne porte plus son propre plan. Il S'ARRÊTE si :
  - deux comptes portent le même numéro, un compte n'a pas de libellé ou un libellé diffère entre les deux comptabilités ;
  - un compte employé par un écran manque au plan de sa comptabilité (hors les comptes que les gestes ajoutent : 162 et 671 de FE-172,
    625, 632, 658 du fichier d'exemple de FE-169, qui doivent, eux, être ABSENTS du plan de départ) ;
  - un bloc de données porte encore une copie du plan (clé « plan » portant des comptes).
Aucun fichier de contribuable n'est lu ; libellés repris des plans du prototype (FE-148, FE-159, FE-163) et du référentiel SYSCOHADA du dépôt.

Usage : python -I generer-plan-dossier.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))

# ───────────── Le plan d'Ets Kossi Distribution : l'union des comptes que ses écrans emploient ─────────────
# (numéro, libellé). 6041, 6052, 6053, 6055 : libellés LUS au plan publié syscohada-revise@2.5 (src/plan-propre/plans-publies.json de la
# comptabilité, 16/12) ; ils étaient inventés. 605900 est un compte du dossier désactivé (FE-149) : il reste au plan mais n'est plus proposé.
PLAN_KOSSI = [
    ('162', 'Emprunts et dettes auprès des établissements de crédit'),   # plan publié syscohada-revise@2.5 (FE-172, 17/12) : l'emprunt du camion
    ('671', 'Intérêts des emprunts'),   # plan publié syscohada-revise@2.5 (FE-172, 17/12)
    ('191', 'Provisions pour litiges'),
    ('1981', 'Provisions pour amendes et pénalités'),
    ('1988', 'Provisions pour divers risques et charges'),
    ('245', 'Matériel de transport'),
    ('2813', 'Amortissements des logiciels'),
    ('2831', 'Amortissements des bâtiments'),
    ('2835', 'Amortissements des aménagements'),
    ('2841', 'Amortissements du matériel'),
    ('2844', 'Amortissements du mobilier et du matériel de bureau'),
    ('2845', 'Amortissements du matériel de transport'),
    ('401', 'Fournisseurs'),
    ('401LOME', 'Fournisseurs Lomé'),
    ('408', 'Fournisseurs, factures non parvenues'),
    ('411', 'Clients'),
    ('411KARA', 'Clients Kara'),
    ('411KOSSI', 'Clients grands comptes Kara'),
    ('411LOME', 'Clients Lomé'),
    ('416', 'Clients douteux ou litigieux'),
    ('418', 'Clients, produits à recevoir (factures à établir)'),
    ('421', 'Personnel, avances et acomptes'),
    ('422', 'Personnel, rémunérations dues'),
    ('431', 'Sécurité sociale'),
    ('433', 'Organismes sociaux (AMU)'),
    ('443', 'État, TVA facturée'),
    ('4452', 'État, TVA récupérable sur achats'),
    ('447', 'État, impôts retenus à la source'),
    ('471', 'Débiteurs et créditeurs divers'),
    ('476', "Charges constatées d'avance"),
    ('477', "Produits constatés d'avance"),
    ('485', "Créances sur cessions d'immobilisations"),
    ('491', 'Dépréciations des comptes clients'),
    ('521', 'Banques locales'),
    ('521100', 'BOA Lomé'),
    ('521200', 'Orabank Lomé'),
    ('521300', 'Ecobank Lomé'),
    ('552', 'Monnaie électronique (mobile money)'),
    ('571', 'Caisse siège social'),
    ('571100', 'Caisse principale'),
    ('571300', 'Caisse boutique Bè'),
    ('585', 'Virements internes'),
    ('601', 'Achats de marchandises'),
    ('601100', 'Achats de marchandises locales'),
    ('6041', 'Matières consommables'),
    ('605', 'Autres achats'),
    ('6052', 'Fournitures non stockables - Electricité'),
    ('6053', 'Fournitures non stockables – Autres énergies'),
    ('605900', 'Autres achats'),
    ('6055', 'Fournitures de bureau non stockables'),
    ('6015', 'Frais sur achats'),   # plan publié syscohada-revise@2.5 (revue du 16/12) : les règles de FE-170 y rangent le transport sur achats
    ('616', "Primes d'assurance"),
    ('622300', 'Loyer boutique Bè'),
    ('628', 'Frais de télécommunications'),
    ('631', 'Frais bancaires'),
    ('651', 'Pertes sur créances adhérents, clients et autres débiteurs'),
    ('6594', 'Charges pour dépréciations sur créances'),
    ('661', 'Rémunérations directes du personnel national'),
    ('661100', 'Salaires du personnel'),
    ('664', 'Charges sociales'),
    ('681', "Dotations aux amortissements d'exploitation"),
    ('6911', 'Dotations aux provisions pour risques et charges'),
    ('701100', 'Ventes de marchandises Lomé'),
    ('706', 'Services vendus'),
    ('707', 'Produits accessoires'),
    ('7594', 'Reprises de charges pour dépréciations sur créances'),
    ('7911', 'Reprises de provisions pour risques et charges'),
    ('812', "Valeurs comptables des cessions d'immobilisations"),
    ('822', "Produits des cessions d'immobilisations"),
]

# Le plan du cabinet (sa propre comptabilité)
PLAN_CABINET = [
    ('411', 'Clients'),
    ('443', 'État, TVA facturée'),
    ('706', 'Services vendus'),
    ('707', 'Produits accessoires'),
    ('521', 'Banques locales'),
    ('571', 'Caisse siège social'),
    ('552', 'Monnaie électronique (mobile money)'),
    ('661', 'Rémunérations directes du personnel national'),
    ('664', 'Charges sociales'),
    ('422', 'Personnel, rémunérations dues'),
    ('421', 'Personnel, avances et acomptes'),
    ('431', 'Sécurité sociale'),
    ('433', 'Organismes sociaux (AMU)'),
    ('447', 'État, impôts retenus à la source'),
    ('681', "Dotations aux amortissements d'exploitation"),
    ('812', "Valeurs comptables des cessions d'immobilisations"),
    ('822', "Produits des cessions d'immobilisations"),
    ('485', "Créances sur cessions d'immobilisations"),
    ('2813', 'Amortissements des logiciels'),
    ('2831', 'Amortissements des bâtiments'),
    ('2835', 'Amortissements des aménagements'),
    ('2841', 'Amortissements du matériel'),
    ('2844', 'Amortissements du mobilier et du matériel de bureau'),
    ('2845', 'Amortissements du matériel de transport'),
    ('245', 'Matériel de transport'),
]

# comptes désactivés dans le plan du dossier (restent au plan, ne sont plus proposés à la saisie)
DESACTIVES = {'kossi': ['605900'], 'cabinet': []}
# comptes que les GESTES ajoutent au plan : ils ne sont PAS au plan de départ (FE-169 : fichiers d'exemple ; FE-172 : emprunt)
ABSENTS_DE_DEPART = {'kossi': ['625', '632', '658'], 'cabinet': ['604', '622', '625', '631']}


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'id="' + ident + r'"[^>]*>(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def comptes_de(o, compta, sortie, ignore=('plan', 'attendu', 'exemples')):
    """Tous les comptes cités (clés « compte… ») sous un objet, avec la comptabilité de l'enveloppe la plus proche."""
    if isinstance(o, dict):
        if o.get('compta') in ('kossi', 'cabinet'):
            compta = o['compta']
        for k, v in o.items():
            if k.startswith('compte') and isinstance(v, str) and re.match(r'^\d{2,6}[A-Z]*$', v):
                sortie.append((compta, v))
            elif k not in ignore:
                comptes_de(v, compta, sortie, ignore)
    elif isinstance(o, list):
        for v in o:
            comptes_de(v, compta, sortie, ignore)


def construire(chemin):
    H = lire(chemin)
    kossi = {}
    for n, l in PLAN_KOSSI:
        assert n not in kossi, 'compte en double : ' + n
        assert l and l.strip(), 'compte sans libellé : ' + n
        kossi[n] = l
    cabinet = {}
    for n, l in PLAN_CABINET:
        assert n not in cabinet, 'compte du cabinet en double : ' + n
        assert l and l.strip(), 'compte du cabinet sans libellé : ' + n
        cabinet[n] = l
    for n in cabinet:
        if n in kossi:
            assert kossi[n] == cabinet[n], 'le compte ' + n + ' a deux libellés : « ' + kossi[n] + ' » et « ' + cabinet[n] + ' »'
    plan = {'kossi': kossi, 'cabinet': cabinet}
    for c, l in DESACTIVES.items():
        for n in l:
            assert n in plan[c], 'compte désactivé absent du plan : ' + n
    for c, l in ABSENTS_DE_DEPART.items():
        for n in l:
            assert n not in plan[c], 'le compte ' + n + ' (ajouté par un geste) ne doit pas être au plan de départ de ' + c
    # comptes propres d'Ets Kossi : ceux de FE-148 (modèle du cabinet + comptes du dossier), actifs
    P = json_de(H, 'planData')
    propres = [c['n'] for c in P['cab']['comptes'] if c['a']] + [c['n'] for c in P['cli']['comptes'] if c['a']]
    for c in P['cab']['comptes'] + P['cli']['comptes']:
        if c['a']:
            assert kossi.get(c['n']) == c['l'], 'compte propre ' + c['n'] + ' : libellé du plan ≠ libellé de FE-148'
    refs = {r['n']: r['l'] for r in P['refs']}

    # ── aucun bloc ne porte plus sa propre copie du plan ──
    for m in re.finditer(r'<script type="application/json" id="([^"]+)">(.*?)</script>', H, re.S):
        if m.group(1) in ('planDossierData',):
            continue
        d = json.loads(m.group(2))
        assert not (isinstance(d, dict) and isinstance(d.get('plan'), dict) and any(re.match(r'^\d', k) for k in d['plan'])), \
            'le bloc ' + m.group(1) + ' porte encore sa propre copie du plan'

    # ── tout compte employé par un écran est au plan de sa comptabilité ──
    nb = 0
    for ident in ('ecrData', 'clmData', 'fxeData', 'caiData', 'anoData', 'broData', 'recData', 'mdrData'):
        sortie = []
        comptes_de(json_de(H, ident), 'kossi', sortie)
        for c, n in sortie:
            if ident == 'recData' and n in ABSENTS_DE_DEPART['kossi']:
                continue    # (17/12 : plus aucun compte de FE-172 n'est ajouté par un geste ; 162 et 671 sont au plan publié)
            assert n in plan[c], ident + ' : le compte ' + n + ' n\'est pas au plan de ' + c
            nb += 1
    fac = json_de(H, 'facData')
    sortie = []
    comptes_de({'pieces': fac['pieces'], 'ventes': fac['ventes'], 'brouillards': fac['brouillards'], 'dossier': fac['memoire']['ecritures']['dossier']}, 'kossi', sortie)
    for p in fac['pieces']:
        if p.get('compte'):
            sortie.append(('kossi', p['compte']))
    for b in fac['brouillards']:
        for l in b.get('lignes', []):
            sortie.append(('kossi', l['compte']))
    for c, n in sortie:
        assert n in kossi, 'facData : le compte ' + n + ' n\'est pas au plan d\'Ets Kossi'
    for g in fac['comptes']:
        assert g['n'] in kossi, 'facData : le compte proposé ' + g['n'] + ' n\'est pas au plan d\'Ets Kossi'
        assert set(g) == {'n'}, 'facData : le compte proposé ' + g['n'] + ' porte son propre libellé ou son propre état (le plan unique les donne)'
    for m in fac['memoire']['ecritures']['cabinet']:   # la mémoire du cabinet vaut pour tous les dossiers : le référentiel suffit
        assert any(m['compte'].startswith(r) for r in refs), 'mémoire du cabinet : compte hors référentiel : ' + m['compte']
    rg = json_de(H, 'rgData')
    for r in rg['regles']:
        if r['portee'] == 'dossier':
            assert r['alors']['compte'] in kossi, 'règle ' + str(r['n']) + ' : compte hors plan d\'Ets Kossi'
        else:
            assert r['alors']['compte'] in rg['modele'], 'règle ' + str(r['n']) + ' : compte hors modèle du cabinet'
    for n in rg['modele']:
        assert n in kossi or any(n.startswith(r) for r in refs), 'modèle du cabinet : ' + n + ' hors référentiel'
    for x in rg['historique']:
        assert x['compte'] in kossi, 'historique de FE-170 : compte hors plan ' + x['compte']
    ime = json_de(H, 'imeData')
    for c in ('kossi', 'cabinet'):
        for a in ime['attendu'][c]['comptesAbsents']:
            assert a['compte'] not in plan[c], 'FE-169 : le compte « absent » ' + a['compte'] + ' est au plan de ' + c
            assert a['compte'] in ABSENTS_DE_DEPART[c], 'FE-169 : ' + a['compte'] + ' n\'est pas déclaré « ajouté par un geste »'
    return {
        'version': 1,
        'dossiers': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution'}, {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés'}],
        'plan': plan, 'desactives': DESACTIVES, 'propres': propres, 'absentsDeDepart': ABSENTS_DE_DEPART,
        'attendu': {'kossi': len(kossi), 'cabinet': len(cabinet), 'propres': len(propres), 'desactives': 1, 'employes': nb},
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
