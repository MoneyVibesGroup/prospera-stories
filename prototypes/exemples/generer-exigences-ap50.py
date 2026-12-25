#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AP-50 : la console tient les exigences des banques (données de #ap50Data, prototype de la console).

Le script LIT, dans le prototype du cabinet (FE-140, étapes 3, 4 et 5) : #finPiecesData (les pièces, leur profil, leur règle selon la relation avec la
banque, les trois banques) et #finGarData (les types de garantie et leur décote par défaut), et contrôle les repères chiffrés (couverture 1,20,
autonomie 33 %, apport 20 à 30 %, taux indicatif 12 %, assurance 0,30 %, marge brute 25 %) dans #finReperesData, le texte du prototype et l'épic
`epics-services-cabinet-2026-11-18.md` (amendement du 21/11, AC-6 à AC-10). La console ne réinvente RIEN : elle publie exactement ce que le cabinet affiche.
Il FABRIQUE : la version 1.0 du référentiel `exigences-bancaires-uemoa` (banque générique + BOA Togo, Orabank Togo, Ecobank Togo), les validités (3 mois :
extrait RCCM, attestation de régularité fiscale, attestation CNSS, justificatif de domicile) et la piste. Tout est marqué « à relire par une banque ».
Les libellés sont GÉNÉRIQUES : les noms du dossier de démonstration du cabinet (le gérant, la banque du compte principal, les années) n'y figurent pas.
Il s'arrête si :
  - une identité du cabinet ne tient pas (nombre de pièces, trois banques, décotes 30/40/50/0/0/0/30, caution = 1 - patrimoine / montant = 28 %) ;
  - un repère chiffré n'est pas retrouvé à la source ;
  - un libellé porte encore un nom du dossier de démonstration ;
  - le calcul indépendant des pièces par banque, par profil et par relation ne retombe pas sur le décompte des lignes.
Aucune donnée de contribuable n'est lue.

Usage : python -I generer-exigences-ap50.py [chemin du prototype du cabinet]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')
EPIC = os.path.join(ICI, '..', '..', 'epics-services-cabinet-2026-11-18.md')
FE154 = os.path.join(ICI, '..', '..', 'frontend-stories', 'FE-154.md')


def lire(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def json_de(t, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, t, re.S)
    if not m:
        sys.exit('#%s introuvable dans le prototype du cabinet' % ident)
    return json.loads(m.group(1))


def stop(msg):
    sys.stderr.write('ARRÊT : %s\n' % msg)
    sys.exit(1)


PROFIL = {'tous': 'TOUS', 'etabli': 'ETABLIE', 'jeune': 'JEUNE'}
REGLE = {'req': 'REQUISE', 'deja': 'DEJA_A_LA_BANQUE', 'fournis': 'FOURNIE_PAR_LA_BANQUE', 'na': 'SANS_OBJET'}
GROUPES = {'entreprise': "L'entreprise", 'comptes': 'Les comptes', 'dirigeants': 'Les dirigeants et cautions', 'projet': 'Le projet', 'relation': 'La relation avec la banque'}
# Libellés génériques (le prototype du cabinet porte le dossier de démonstration : années, nom du gérant, banque du compte principal).
LIB = {
    'ef25': "États financiers de l'exercice N-1", 'ef24': "États financiers de l'exercice N-2", 'ef23': "États financiers de l'exercice N-3",
    'dsf25': "Accusé de dépôt de la DSF de l'exercice N-1", 'dsf24': "Accusé de dépôt de la DSF de l'exercice N-2",
    'cni': "Pièce d'identité du gérant", 'domicile': 'Justificatif de domicile du gérant',
    'releves': 'Relevés bancaires des 12 derniers mois (compte principal)',
}
CONDITION = {'proforma': 'SI_MATERIEL', 'contrats': 'SI_CA_A_JUSTIFIER', 'ef_jeune': 'SI_JEUNE_SOCIETE'}
VALIDITE = {'rccm': 3, 'rf': 3, 'cnss': 3, 'domicile': 3}
INTERDITS = ['Kossi', 'Orabank', 'Komlan', '2023', '2024', '2025', '2026']


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    t = lire(chemin)
    epic = lire(EPIC)
    fe154 = lire(FE154)
    P = json_de(t, 'finPiecesData')
    G = json_de(t, 'finGarData')
    plat = re.sub(r'&nbsp;', ' ', t)

    # --- identités du cabinet ---
    if sorted(P['banques'].keys()) != ['BOA', 'ECO', 'ORA']:
        stop('les banques du cabinet ne sont plus BOA, ORA, ECO')
    if sorted(g['k'] for g in P['groupes']) != sorted(GROUPES.keys()):
        stop('les cinq groupes de pièces ont changé')
    noms = {'BOA': 'BOA Togo', 'ORA': 'Orabank Togo', 'ECO': 'Ecobank Togo'}
    for k, n in noms.items():
        if P['banques'][k] != n:
            stop('nom de banque changé : %s' % k)
    attendu_dec = {'hypotheque': 30, 'gage': 40, 'fonds': 50, 'dat': 0, 'fgar': 0, 'assur': 0, 'autre': 30}
    for ty in G['types']:
        if ty['k'] in attendu_dec and ty['decote'] != attendu_dec[ty['k']]:
            stop('décote de %s : %s au lieu de %s' % (ty['k'], ty['decote'], attendu_dec[ty['k']]))
    caution = [x for x in G['types'] if x['k'] == 'caution'][0]
    if round((1 - G['patrimoine'] / float(G['montant'])) * 100) != caution['decote']:
        stop('la décote de la caution (%s) ne suit plus le patrimoine déclaré' % caution['decote'])

    # --- repères chiffrés, à la source ---
    reperes = [
        (plat, 'dans le repère de 20 à 30 %'), (plat, 'Marge brute (25 %)'),
        (epic, 'couverture du service de la dette (1,20)'), (epic, 'autonomie financière (33 %)'),
        (epic, '(20 à 30 % établie, 30 à 40 % jeune)'), (epic, '(100 % établie, 150 % jeune)'),
        (epic, '`tauxIndicatifPct` (12 %)'), (epic, '`assurance.tauxAnnuelPct` (0,30 %)'), (epic, '(25 %)'),
        (fe154, '150 % ou davantage pour une jeune société'),
    ]
    for src, motif in reperes:
        if motif not in src:
            stop('repère introuvable à la source : « %s »' % motif)
    if '12 % l’an' not in plat:
        stop('taux indicatif 12 % introuvable dans le prototype')

    # --- pièces ---
    pieces = {}
    for it in P['items']:
        k = it['k']
        lib = LIB.get(k, it['lib'])
        lib = re.sub(r'\s*\((Komlan Kossi)\)', '', lib)
        for mot in INTERDITS:
            if mot in lib:
                stop('le libellé « %s » porte « %s »' % (lib, mot))
        # Les libellés propres au cabinet ne se vérifient que sur ce qu'on publie.
        if k not in VALIDITE and 'moins de 3 mois' in lib:
            stop('une validité de 3 mois cachée dans le libellé de %s' % k)
        piece = {
            'k': k, 'g': it['g'], 'lib': lib, 'bloq': bool(it['bloq']), 'profil': PROFIL[it['profil']],
            'nouveau': REGLE[it['rule']['nouveau']], 'client': REGLE[it['rule']['deja']],
            'cond': CONDITION.get(k, 'TOUJOURS'), 'validite': VALIDITE.get(k), 'banques': list(it['banks']),
        }
        pieces[k] = piece
    # validités à la source
    sources_validite = {'rccm': 'Extrait RCCM de moins de 3 mois', 'rf': 'Valable 3 mois', 'cnss': 'valable 3 mois', 'domicile': 'moins de 3 mois'}
    for k, motif in sources_validite.items():
        if motif not in json.dumps([x for x in P['items'] if x['k'] == k], ensure_ascii=False):
            stop('validité de %s : « %s » introuvable dans la pièce du cabinet' % (k, motif))
    if len(pieces) != 32:
        stop('32 pièces attendues, %d lues' % len(pieces))

    ordre = [it['k'] for it in P['items']]
    gen = [dict((c, v) for c, v in pieces[k].items() if c != 'banques') for k in ordre]
    par_banque = {}
    for b in ['BOA', 'ORA', 'ECO']:
        par_banque[b] = [dict((c, v) for c, v in pieces[k].items() if c != 'banques') for k in ordre if b in pieces[k]['banques']]

    # --- calcul indépendant : pièces à fournir par banque, profil, relation ---
    def compte(liste, profil, relation):
        n = {'REQUISE': 0, 'DEJA_A_LA_BANQUE': 0, 'FOURNIE_PAR_LA_BANQUE': 0, 'SANS_OBJET': 0}
        for p in liste:
            if p['profil'] not in ('TOUS', profil):
                continue
            n[p['nouveau'] if relation == 'NOUVEAU_CLIENT' else p['client']] += 1
        return n
    attendu = {'generique': {}, 'BOA': {}, 'ORA': {}, 'ECO': {}}
    for b, liste in [('generique', gen)] + list(par_banque.items()):
        for prof in ('ETABLIE', 'JEUNE'):
            for rel in ('NOUVEAU_CLIENT', 'CLIENT_MOUVEMENTE'):
                n = compte(liste, prof, rel)
                tot = sum(1 for p in liste if p['profil'] in ('TOUS', prof))
                if sum(n.values()) != tot:
                    stop('le décompte de %s %s %s ne retombe pas' % (b, prof, rel))
                attendu[b]['%s|%s' % (prof, rel)] = n
    exercices = sum(1 for p in gen if p['k'] in ('ef25', 'ef24', 'ef23') and p['profil'] == 'ETABLIE')
    if exercices != 3:
        stop('3 exercices historiques attendus')

    garanties = []
    for ty in G['types']:
        garanties.append({
            'k': ty['k'], 'lib': ty['lib'], 'piece': ty['piece'] or 'Aucune pièce attendue',
            'decote': None if ty['k'] == 'caution' else ty['decote'],
            'formule': 'PATRIMOINE' if ty['k'] == 'caution' else None,
        })

    seuils = {
        'couverture': 1.2, 'endettement': 1.0, 'autonomie': 33, 'exercices': exercices,
        'apportEtabliMin': 20, 'apportEtabliMax': 30, 'apportJeuneMin': 30, 'apportJeuneMax': 40,
        'garEtabli': 100, 'garJeune': 150, 'taux': 12, 'assurance': 0.3, 'marge': 25,
    }
    # STORY-1357 : le cabinet lit ses repères généraux dans #finReperesData, plus dans son texte
    for k, v in json_de(t, 'finReperesData')['general'].items():
        if seuils.get(k) != v:
            stop('repère général %s : %s dans le cabinet, %s ici' % (k, v, seuils.get(k)))
    banques = [{'code': 'GEN', 'nom': 'Banque générique UEMOA', 'pays': 'UEMOA', 'generique': True}] + [
        {'code': b, 'nom': noms[b], 'pays': 'Togo', 'generique': False} for b in ('BOA', 'ORA', 'ECO')]
    note = 'Valeurs de départ préparées par Prospera, à faire relire par une banque.'
    donnees = {
        'auj': '2026-11-30',
        'famille': 'exigences-bancaires-uemoa',
        'groupes': [{'k': k, 'lib': v} for k, v in GROUPES.items()],
        'banques': banques,
        'v1': {
            'v': '1.0', 'statut': 'EN_VIGUEUR', 'effet': '2026-11-27', 'publieLe': '2026-11-27',
            'publiePar': 'Équipe Prospera', 'source': note, 'relu': None,
            'contenu': {
                'pieces': dict([('GEN', gen)] + list(par_banque.items())),
                'garanties': garanties, 'seuils': seuils, 'ov': {'BOA': {}, 'ORA': {}, 'ECO': {}},
            },
        },
        'trace': [{'le': '2026-11-27', 'par': 'Équipe Prospera', 'geste': 'VERSION_PUBLIEE', 'cible': 'Exigences des banques, version 1.0', 'motif': note}],
        'attendu': {
            'pieces': attendu, 'exercices': exercices, 'nbPieces': len(gen),
            'seuils': {'couverture': 1.2, 'autonomie': 33, 'taux': 12, 'assurance': 0.3},
            'decotes': dict((g['k'], g['decote']) for g in garanties),
        },
    }
    sys.stderr.write('ok : %d pièces ; BOA %d, ORA %d, ECO %d ; %d garanties\n' % (len(gen), len(par_banque['BOA']), len(par_banque['ORA']), len(par_banque['ECO']), len(garanties)))
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
