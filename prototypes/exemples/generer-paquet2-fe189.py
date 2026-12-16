#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-189 : les chiffres de « SYCEBNL (2) à l'écran » (données de #fe189Data), dans la vue « Espace applicatif ».

Le script LIT :
  - dans le prototype : #fe188Data (FE-188 : le projet « Eau potable de Kloto » et son tableau emplois-ressources, les
    fonds en fin d'exercice ; l'association « Lumière du Zio » et son registre des donateurs, dont le don en nature) et
    #paieData (FE-145 : version du référentiel social et SMIG mensuel) ;
  - dans referentiels/ : sycebnl-amorce.json (colonnes du tableau d'exécution budgétaire et leurs formules ; suivi par
    bailleur par suffixe de compte ; contributions volontaires en nature, cas APP20), plan-comptable-sycebnl.json
    (libellés des comptes 900 à 914), paquet-fiscal-togo-2026.json (SMIG mensuel et horaire, et leur texte),
    etats-sycebnl-projets-smt.json (libellés FA, FB, GR du tableau emplois-ressources), acte-sycebnl-articles.json
    (art. 12 : ce que montre le tableau d'exécution budgétaire).
Il FABRIQUE (organisations, personnes et montants FICTIFS) :
  - le budget 2025 du projet par ligne de sa nomenclature, ses engagements hors comptabilité (contrats, bons de
    commande) et le tableau d'exécution budgétaire (budget, décaissement, engagement, réalisation = 2 + 3, crédit
    disponible = 1 - 4, exécution = 4 / 1) ;
  - le partage du projet entre deux bailleurs (suffixes 25 et 42, ceux de l'exemple du guide) : ressources reçues,
    emplois par poste, solde par bailleur, et la variante « comptes sans suffixe » ;
  - les contributions volontaires en nature 2025 de l'association (classe 9, note 1), le bénévolat au SMIG horaire.
Il s'arrête si les décaissements du budget ne retombent pas, poste par poste, sur le tableau emplois-ressources de
FE-188, si un engagement ne retrouve pas sa ligne, si les bailleurs ne retombent pas sur le tableau combiné ou sur les
fonds de fin d'exercice, si le SMIG lu dans le paquet n'est pas celui du référentiel social, si la classe 9 n'est pas
équilibrée, ou si le don en nature du registre n'est pas dans les contributions.

Usage : python -I generer-paquet2-fe189.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
REF = os.path.join(RACINE, 'referentiels')


def lire_json(nom):
    with open(os.path.join(REF, nom), encoding='utf-8') as f:
        return json.load(f)


def arrondi(x):
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def dixiemes(part, tout):
    """Pourcentage en dixièmes de point (963 = 96,3 %) ; None sans budget."""
    return None if not tout else arrondi(part * 1000 / tout)


def budget(projet):
    amorce = lire_json('sycebnl-amorce.json')
    cols = amorce['tableauExecutionBudgetaire']['colonnes']
    assert [c['formule'] for c in cols[3:]] == ['2 + 3', '1 − 4', '4 / 1'], 'colonnes 4 à 6 du tableau'
    art12 = [a for a in lire_json('acte-sycebnl-articles.json')['articles'] if a['article'] == '12'][0]['texte']
    assert 'engagements non encore payés' in art12 and 'crédit disponible' in art12
    # Lignes de la nomenclature budgétaire du projet (fictive) : code, libellé, poste du tableau emplois-ressources,
    # budget voté, décaissement de l'exercice, comptes (racines du plan SYCEBNL) qui portent la ligne.
    lignes = [
        ['1.1', "Forages et adduction d'eau", 'FH', 120000000, 112000000, ['234']],
        ['2.1', 'Équipements et fournitures', 'FM', 7000000, 6000000, ['604', '605']],
        ['3.1', 'Études, contrôle et suivi des travaux', 'FO', 11500000, 9500000, ['6261']],
        ['3.2', 'Sensibilisation des communautés', 'FO', 4000000, 3575000, ['627']],
        ['3.3', 'Audit des comptes du projet', 'FO', 2500000, 0, ['6324']],
        ['4.1', 'Taxes et droits', 'FP', 150000, 170000, ['64']],
        ['5.1', 'Personnel du projet', 'FR', 9600000, 8755000, ['66']],
    ]
    plan = {x['numero']: x['libelle'] for x in lire_json('plan-comptable-sycebnl.json')}
    tous = [c for l in lignes for c in l[5]]
    assert all(c in plan for c in tous + ['6384']), 'un compte hors du plan SYCEBNL'
    assert not any(a != b and b.startswith(a) for a in tous for b in tous), 'un compte porte deux lignes'
    # Engagements hors comptabilité (art. 12 : « engagements non encore payés ») : le bilan du projet (FE-188) n'a pas
    # de dette fournisseur ; tous sont des contrats ou des bons de commande signés et non exécutés au 31/12.
    engagements = [
        ['Avenant n° 1 au marché de forage', '2025-11-20', 'Forages du Plateau (exemple)', '1.1', 'Contrat', 5000000],
        ['BC-2025-031', '2025-12-05', 'Quincaillerie de Kpalimé (exemple)', '2.1', 'Bon de commande', 400000],
        ['Contrôle des travaux, dernière tranche', '2025-10-01', "Bureau d'études Agou (exemple)", '3.1', 'Contrat', 1200000],
        ["Lettre de mission de l'auditeur, exercice 2025", '2025-12-10', 'Cabinet Audit Mono (exemple)', '3.3', 'Contrat', 2500000],
    ]
    codes = [l[0] for l in lignes]
    assert len(set(codes)) == len(codes)
    assert all(e[3] in codes for e in engagements), 'un engagement sans ligne'
    # Les décaissements retombent, poste par poste, sur le tableau emplois-ressources de FE-188.
    ter = {x[0]: x[2] for x in projet['immo'] + projet['fonct']}
    par_poste = {}
    for l in lignes:
        par_poste[l[2]] = par_poste.get(l[2], 0) + l[4]
    assert par_poste == ter, ('décaissements ≠ emplois du tableau', par_poste, ter)
    assert sum(l[4] for l in lignes) == projet['GU']
    sortie = []
    for code, lib, poste, bud, dec, comptes in lignes:
        eng = sum(e[5] for e in engagements if e[3] == code)
        rea = dec + eng
        sortie.append({'code': code, 'libelle': lib, 'poste': poste, 'comptes': comptes, 'budget': bud, 'decaissement': dec, 'engagement': eng,
                       'realisation': rea, 'disponible': bud - rea, 'execution': dixiemes(rea, bud)})
    tot = {k: sum(l[k] for l in sortie) for k in ['budget', 'decaissement', 'engagement', 'realisation', 'disponible']}
    tot['execution'] = dixiemes(tot['realisation'], tot['budget'])
    assert tot['realisation'] == tot['decaissement'] + tot['engagement'] and tot['disponible'] == tot['budget'] - tot['realisation']
    depassements = [l['code'] for l in sortie if l['disponible'] < 0]
    assert depassements == ['4.1'], 'un seul dépassement dans l\'exemple'
    # Variante « à compléter » : deux lignes décaissées sans budget saisi (exercice 2026 en cours, par exemple).
    sans_budget = ['3.2', '3.3']
    return {'projet': projet['entite'], 'exercice': projet['exercice'], 'lignes': sortie, 'tot': tot,
            'engagements': engagements, 'depassements': depassements, 'sansBudget': sans_budget,
            'colonnes': [c['libelle'] for c in cols], 'source': amorce['tableauExecutionBudgetaire']['source']}


def bailleurs(projet):
    amorce = lire_json('sycebnl-amorce.json')
    assert '245125' in amorce['mecanismes']['suiviParBailleur'] and '245142' in amorce['mecanismes']['suiviParBailleur']
    ter = lire_json('etats-sycebnl-projets-smt.json')['projets']['etats'][0]
    lib = {p['code']: p['libelle'] for p in ter['postes']}
    assert lib['FA'].startswith('Fonds reçus, Bailleurs') and lib['FB'].startswith('Fonds reçus, Bailleurs')
    postes = [x[0] for x in projet['immo'] + projet['fonct']]
    noms = {x[0]: x[1] for x in projet['immo'] + projet['fonct']}
    liste = [
        {'code': 'FA', 'nom': 'Bailleur A (exemple)', 'suffixe': '25', 'recu': 100000000,
         'emplois': {'FH': 80000000, 'FM': 2000000, 'FO': 8000000, 'FP': 170000, 'FR': 6000000}},
        {'code': 'FB', 'nom': 'Bailleur B (exemple)', 'suffixe': '42', 'recu': 50000000,
         'emplois': {'FH': 32000000, 'FM': 4000000, 'FO': 5075000, 'FP': 0, 'FR': 2755000}},
    ]
    assert sum(b['recu'] for b in liste) == projet['recu']
    for p in postes:
        assert sum(b['emplois'][p] for b in liste) == {x[0]: x[2] for x in projet['immo'] + projet['fonct']}[p], p
    for b in liste:
        b['total'] = sum(b['emplois'].values())
        b['debut'] = 0
        b['solde'] = b['debut'] + b['recu'] - b['total']
        assert b['solde'] >= 0
    assert sum(b['solde'] for b in liste) == projet['FX'] == projet['GX'], 'les soldes ne retrouvent pas les fonds de fin'
    # Variante « à compléter » : des comptes de services extérieurs du bailleur B arrivés sans suffixe.
    non_affecte = {'poste': 'FO', 'montant': 1250000, 'comptes': 3, 'bailleur': 'FB'}
    assert liste[1]['emplois']['FO'] >= non_affecte['montant']
    return {'liste': liste, 'postes': postes, 'noms': noms, 'nonAffecte': non_affecte, 'GU': projet['GU'],
            'recu': projet['recu'], 'FX': projet['FX']}


def nature(asso, paie):
    pc = {x['numero']: x['libelle'] for x in lire_json('plan-comptable-sycebnl.json')}
    for c in ['900', '901', '902', '904', '910', '911', '914']:
        assert pc[c.ljust(3)]
    cnss = lire_json('paquet-fiscal-togo-2026.json')['cnss']
    smig = cnss['assiette']['smig']
    assert smig['mensuel'] == paie['ref']['calc']['smig'] == 52500, 'SMIG du paquet ≠ référentiel social'
    assert abs(smig['horaire'] - smig['mensuel'] / 173.33) < 0.01
    don_nature = [r for r in asso['registre'] if r[4] == 'Nature']
    assert len(don_nature) == 1
    dn = don_nature[0]
    heures = 32 * 25
    lignes = [
        # date, catégorie, personne, objet, méthode, quantité, valeur unitaire, montant, compte d'emploi, compte de ressource, pièce
        [dn[0], 'Don en nature', dn[1], 'Impressions et fournitures pour la campagne de santé', 'Valeur de la facture pro forma du donateur',
         None, None, dn[3], '901', '910', 'Registre des donateurs, don du ' + '/'.join(reversed(dn[0].split('-')))],
        ['2025-12-31', 'Mise à disposition', 'Commune de Tsévié (exemple)', 'Local du siège prêté gratuitement, 12 mois',
         "Loyer d'un local comparable (attestation d'une agence)", 12, 120000, 1440000, '901', '910', 'Convention de mise à disposition'],
        ['2025-07-19', 'Prestation en nature', 'Dr Kafui Amouzou (exemple)', 'Consultations gratuites pendant la campagne',
         'Tarif horaire du praticien (attestation)', 20, 15000, 300000, '902', '911', 'Attestation du praticien'],
        ['2025-07-19', 'Bénévolat', '32 bénévoles (feuille de présence)', 'Campagne de santé, 25 heures chacun',
         'SMIG horaire du pays', heures, smig['horaire'], arrondi(heures * smig['horaire']), '904', '914', 'Feuille de présence signée'],
    ]
    for l in lignes:
        if l[5] is not None:
            assert l[7] == arrondi(l[5] * l[6]), l
    total = sum(l[7] for l in lignes)
    emplois, ressources = {}, {}
    for l in lignes:
        emplois[l[8]] = emplois.get(l[8], 0) + l[7]
        ressources[l[9]] = ressources.get(l[9], 0) + l[7]
    assert sum(emplois.values()) == sum(ressources.values()) == total, 'classe 9 déséquilibrée'
    note1 = {'emplois': [[c, pc[c], emplois[c]] for c in sorted(emplois)], 'ressources': [[c, pc[c], ressources[c]] for c in sorted(ressources)]}
    sans_methode = ['2025-09-06', 'Mise à disposition', 'Garage du Zio (exemple)', "Véhicule prêté pour la tournée d'octobre", None, None, None, None, '901', '910', None]
    return {'entite': asso['entite'], 'exercice': asso['exercice'], 'lignes': lignes, 'total': total, 'note1': note1,
            'sansMethode': sans_methode, 'libelles': {c: pc[c] for c in ['900', '901', '902', '904', '910', '911', '914']},
            'smig': {'mensuel': smig['mensuel'], 'horaire': smig['horaire'], 'texte': 'arrêté n° 3790/MFPTDS/DGT du 31 décembre 2022',
                     'depuis': smig['enVigueurDepuis'], 'version': paie['ref']['version'], 'heures': 173.33}}


def donateur(asso):
    # L'écriture « à signer » du registre de FE-188 : une personne physique dont l'adresse électronique manque.
    r = [x for x in asso['registre'] if not x[5]]
    assert len(r) == 1 and r[0][2] == 'personne physique'
    r = r[0]
    return {'numero': asso['registre'].index(r) + 1, 'date': r[0], 'nom': r[1], 'montant': r[3], 'mode': r[4],
            'domicile': 'Quartier Agbélouvé, Tsévié (exemple)'}


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, 'prototypes', 'prospera-prototype.html')
    with open(chemin, encoding='utf-8') as f:
        html = f.read()
    d188 = json.loads(re.search(r'<script type="application/json" id="fe188Data">(.*?)</script>', html, re.S).group(1))
    paie = json.loads(re.search(r'<script type="application/json" id="paieData">(.*?)</script>', html, re.S).group(1))
    donnees = {
        'budget': budget(d188['projet']), 'bailleurs': bailleurs(d188['projet']),
        'nature': nature(d188['association'], paie), 'don': donateur(d188['association']),
    }
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
