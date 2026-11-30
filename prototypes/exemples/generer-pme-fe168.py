#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-168 : l'espace de la PME sur son téléphone, côté dirigeant (données de #pmeData du prototype).

Le script LIT, dans le prototype :
  - #avcData (FE-167) : le dirigeant (Komlan Kossi, accès actif), la demande D1 et ses lignes, la pièce reçue non rangée, les fils ;
  - #tfData (FE-166) : la durée du second code (30 s), le nombre d'essais, la durée de blocage.
Il FABRIQUE : la clé et la feuille de dix codes de secours de démonstration du dirigeant (seules les empreintes SHA-256 sont rangées dans
l'état ; les codes en clair ne servent qu'au bouton « Remplir pour moi » de la démonstration), les « prises de vue » de démonstration (une
facture illisible reprise nette, un bordereau de versement, une dépense qui n'a pas de ligne, un PDF, un fichier trop lourd, un fichier
d'un type refusé, une pièce déjà envoyée), les limites de taille et de type, et les empreintes des pièces déjà connues.
Il s'arrête si :
  - la feuille n'a pas dix codes distincts de la forme XXXX-XXXX, ou une empreinte n'est pas le SHA-256 du code sans tiret ;
  - le dirigeant n'a pas un accès actif, ou la demande D1 n'a pas deux lignes reçues sur quatre, ou la pièce non rangée a changé ;
  - une prise de vue cite une ligne absente de la demande, ou a une taille qui ne tient pas dans son texte ;
  - la prise « trop lourde » ne dépasse pas la limite, ou « type refusé » est dans les types acceptés, ou le doublon n'a pas
    l'empreinte d'une pièce déjà connue, ou une autre prise de vue a l'empreinte d'une pièce connue ;
  - une empreinte n'est pas le SHA-256 de « nom|octets ».
Aucune donnée de contribuable n'est lue ; clés, codes et fichiers sont FACTICES.

Usage : python -I generer-pme-fe168.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import hashlib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ALPHA = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
MAX_OCTETS = 10 * 1024 * 1024
TYPES = ['image/jpeg', 'image/png', 'image/heic', 'application/pdf']


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def lire_json(texte, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, texte, re.S)
    assert m, 'le prototype ne contient pas #%s' % ident
    return json.loads(m.group(1))


def taille_texte(o):
    if o >= 1048576:
        return ('%.1f' % (o / 1048576.0)).replace('.', ',') + ' Mo'
    return '%d Ko' % round(o / 1024.0)


def emp(nom, octets):
    return sha('%s|%d' % (nom, octets))


def codes_secours(graine):
    r, k = [], 0
    while len(r) < 10:
        h = hashlib.sha256(('%s:%d' % (graine, k)).encode()).digest()
        k += 1
        c = ''.join(ALPHA[b % 32] for b in h[:8])
        c = c[:4] + '-' + c[4:]
        if c not in r:
            r.append(c)
    return r


def construire(chemin):
    with open(chemin, encoding='utf-8', newline='') as f:
        t = f.read()
    avc, tf = lire_json(t, 'avcData'), lire_json(t, 'tfData')

    dirigeants = [a for a in avc['acces'] if a['role'] == 'CLIENT_DIRIGEANT' and a['statut'] == 'active']
    assert len(dirigeants) == 1 and dirigeants[0]['perso'] == 'komlan', 'le dirigeant doit avoir un accès actif'
    d1 = avc['demandes'][0]
    assert d1['id'] == 'D1' and len(d1['lignes']) == 4 and sum(1 for l in d1['lignes'] if l['recue']) == 2, 'la demande D1 a changé'
    assert len(avc['tray']) == 1 and avc['tray'][0]['fichier'] == 'IMG_0611.jpg', 'la pièce reçue non rangée a changé'
    src_ligne = dict((l['src'], l['id']) for l in d1['lignes'])
    assert tf['pas'] == 30 and tf['essaisMax'] >= 3, 'le second code de FE-166 a changé'

    # la feuille de secours et la clé du dirigeant (factices)
    codes = codes_secours('FE-168-KOMLAN-DEMO')
    assert len(set(codes)) == 10 and all(re.match(r'^[A-Z2-9]{4}-[A-Z2-9]{4}$', c) for c in codes), 'dix codes distincts XXXX-XXXX attendus'
    secours = [{'emp': sha(c.replace('-', '')), 'utilise': False} for c in codes]

    # les pièces déjà connues du cabinet (empreintes)
    connues = []
    for l in d1['lignes']:
        if l['recue']:
            connues.append({'nom': l['recue']['fichier'], 'octets': 1250000 + 1000 * len(connues), 'le': l['recue']['le']})
    connues.append({'nom': avc['tray'][0]['fichier'], 'octets': 1468006, 'le': avc['tray'][0]['le']})
    assert taille_texte(connues[-1]['octets']) == avc['tray'][0]['taille'], 'la taille de la pièce non rangée ne correspond plus'
    for c in connues:
        c['emp'] = emp(c['nom'], c['octets'])

    # les prises de vue de démonstration
    prises = [
        {'id': 'facture', 'nom': 'IMG_0612.jpg', 'octets': 1782579, 'mime': 'image/jpeg', 'src': 'IMG_0537', 'lu': 'la facture IMG_0537, bien à plat'},
        {'id': 'bordereau', 'nom': 'IMG_0613.jpg', 'octets': 1153434, 'mime': 'image/jpeg', 'src': 'V-0812', 'lu': 'un bordereau de versement de 35 000 F, le 12/08'},
        {'id': 'autre', 'nom': 'IMG_0614.jpg', 'octets': 1362395, 'mime': 'image/jpeg', 'src': None, 'lu': 'un reçu de 380 000 F, le 14/08'},
        {'id': 'pdf', 'nom': 'Facture-Sodigaz-novembre.pdf', 'octets': 314572, 'mime': 'application/pdf', 'src': None, 'lu': 'une facture Sodigaz de novembre'},
        {'id': 'lourde', 'nom': 'IMG_0615.heic', 'octets': 12 * 1048576 + 300000, 'mime': 'image/heic', 'src': None, 'lu': ''},
        {'id': 'refuse', 'nom': 'Liste-des-prix.docx', 'octets': 48000, 'mime': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'src': None, 'lu': ''},
        {'id': 'doublon', 'nom': avc['tray'][0]['fichier'], 'octets': 1468006, 'mime': 'image/jpeg', 'src': None, 'lu': 'la photo envoyée hier'},
    ]
    connues_emp = set(c['emp'] for c in connues)
    for p in prises:
        p['taille'] = taille_texte(p['octets'])
        p['emp'] = emp(p['nom'], p['octets'])
        assert p['src'] is None or p['src'] in src_ligne, 'une prise de vue cite une ligne absente de la demande : %s' % p['src']
        assert p['id'] == 'doublon' or p['emp'] not in connues_emp, 'seul le doublon peut avoir l\'empreinte d\'une pièce connue'
    P = dict((p['id'], p) for p in prises)
    assert P['lourde']['octets'] > MAX_OCTETS and all(p['octets'] <= MAX_OCTETS for p in prises if p['id'] != 'lourde'), 'seule la prise « trop lourde » dépasse la limite'
    assert P['refuse']['mime'] not in TYPES and all(p['mime'] in TYPES for p in prises if p['id'] != 'refuse'), 'seul le fichier « type refusé » sort des types acceptés'
    assert P['doublon']['emp'] in connues_emp, 'le doublon doit avoir l\'empreinte d\'une pièce connue'
    assert len(set(p['emp'] for p in prises if p['id'] != 'doublon')) == len(prises) - 1, 'les empreintes de démonstration doivent être distinctes'

    return {
        'auj': avc['auj'], 'dossier': avc['dossier']['nom'], 'cabinet': avc['cabinet'], 'prenom': 'Komlan',
        'secret': 'KOMLANDEMOFACTICE2', 'pas': tf['pas'], 'essaisMax': tf['essaisMax'], 'blocageMinutes': tf['blocageMinutes'],
        'secours': secours, 'secoursDemo': codes, 'maxOctets': MAX_OCTETS, 'types': TYPES, 'extensions': ['.jpg', '.jpeg', '.png', '.heic', '.pdf'],
        'connues': connues, 'prises': prises, 'ordreDemo': ['facture', 'bordereau', 'autre', 'pdf'],
        'attendu': {'lignesOuvertes': 2, 'lignes': 4, 'filsVisibles': 2},
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
