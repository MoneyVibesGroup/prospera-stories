#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-166 : la double authentification (données de #tfData du prototype).

Le script FABRIQUE, sans rien lire d'autre que lui-même :
  - les cinq membres du cabinet de démonstration (les mêmes que la page « Utilisateurs du cabinet » du prototype) ;
  - pour chaque membre qui a déjà la double authentification, un secret de DÉMONSTRATION (jamais un vrai secret) et sa
    feuille de dix codes de secours, dont les EMPREINTES SHA-256 seules sont rangées côté « serveur » ;
  - un secret de démonstration par membre pour une activation future ;
  - un motif de QR code FACTICE (25 x 25, trois repères) ;
  - des vecteurs de test pour la fonction de second code de la maquette (SHA-256 de « secret:fenêtre », six chiffres) ;
  - la piste initiale.
Il s'arrête si :
  - une feuille de secours n'a pas dix codes distincts de la forme XXXX-XXXX (alphabet sans 0, O, 1, I) ;
  - une empreinte n'est pas le SHA-256 de son code (sans tiret, en majuscules) ;
  - le nombre de codes restants d'un membre n'est pas dix moins les codes utilisés ;
  - un membre « activé » n'a pas de secret ou de feuille, ou un membre « non activé » en a une ;
  - un secret contient une lettre hors de l'alphabet base32 ;
  - les trois repères du motif de QR code ne sont pas à leur place ;
  - la piste cite un membre inconnu ou n'est pas dans l'ordre du temps ;
  - les compteurs (membres actifs, activés, à activer) ne sont pas les sommes des lignes.
Aucun secret, aucun code ni aucune adresse ne vient d'un vrai compte.

Usage : python -I generer-secu-fe166.py  -> JSON sur la sortie standard
"""
import hashlib
import json
import re
import sys

AUJ = '2026-11-30'
ALPHA_SECOURS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
BASE32 = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ234567')
RE_CODE = re.compile(r'^[A-HJ-NP-Z2-9]{4}-[A-HJ-NP-Z2-9]{4}$')


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def code_second(secret, fenetre):
    """Même fonction que la maquette : six chiffres tirés du SHA-256 de « secret:fenêtre » (PAS le vrai TOTP)."""
    return '%06d' % (int(sha('%s:%d' % (secret, fenetre))[:8], 16) % 1000000)


def feuille(graine):
    """Dix codes distincts, déterministes (démonstration)."""
    codes, i = [], 0
    while len(codes) < 10:
        h = sha('secours:%s:%d' % (graine, i))
        i += 1
        c = ''.join(ALPHA_SECOURS[int(h[k * 2:k * 2 + 2], 16) % 32] for k in range(8))
        c = c[:4] + '-' + c[4:]
        if c not in codes:
            codes.append(c)
    return codes


def secret_demo(graine):
    h = sha('secret:' + graine)
    s = ''.join('ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'[int(h[k * 2:k * 2 + 2], 16) % 32] for k in range(16))
    return s


def motif_qr():
    n = 25
    g = [[0] * n for _ in range(n)]
    h = sha('qr-demo')
    k = 0
    for y in range(n):
        for x in range(n):
            g[y][x] = int(h[k % 64], 16) % 2 if (k // 64) % 2 == 0 else int(sha(h + str(k))[0], 16) % 2
            k += 1

    def repere(ox, oy):
        for y in range(-1, 8):
            for x in range(-1, 8):
                xx, yy = ox + x, oy + y
                if 0 <= xx < n and 0 <= yy < n:
                    if x in (-1, 7) or y in (-1, 7):
                        g[yy][xx] = 0
                    elif x in (0, 6) or y in (0, 6):
                        g[yy][xx] = 1
                    elif 2 <= x <= 4 and 2 <= y <= 4:
                        g[yy][xx] = 1
                    else:
                        g[yy][xx] = 0
    repere(0, 0)
    repere(n - 7, 0)
    repere(0, n - 7)
    return [''.join(str(c) for c in r) for r in g]


def verifier_motif(q):
    n = 25
    assert len(q) == n and all(len(r) == n for r in q), 'motif de QR code : taille'
    for ox, oy in ((0, 0), (n - 7, 0), (0, n - 7)):
        for y in range(7):
            for x in range(7):
                v = q[oy + y][ox + x]
                bord = x in (0, 6) or y in (0, 6)
                centre = 2 <= x <= 4 and 2 <= y <= 4
                attendu = '1' if (bord or centre) else '0'
                assert v == attendu, 'motif de QR code : repère mal posé en (%d,%d)' % (ox, oy)


def construire():
    membres_src = [
        # id, nom, courriel, rôle, statut, couleur, activé depuis, codes de secours utilisés (indices)
        ('awa', 'Awa Diallo', 'awa.diallo@cabinet-diallo.tg', 'admin', 'active', '#1d4ed8', '2026-11-02', [0, 1]),
        ('kofi', 'Kofi Santos', 'kofi.santos@cabinet-diallo.tg', 'user', 'active', '#3f6212', None, []),
        ('mariam', 'Mariam Bello', 'mariam.bello@cabinet-diallo.tg', 'user', 'invited', '#7c2d12', None, []),
        ('emmanuel', 'Emmanuel Koffi', 'e.koffi@cabinet-diallo.tg', 'admin', 'active', '#155e75', '2026-11-05', []),
        ('fatou', 'Fatou Adjovi', 'fatou.adjovi@cabinet-diallo.tg', 'user', 'suspended', '#6b21a8', None, []),
    ]
    membres, feuilles = [], {}
    for (mid, nom, mail, role, statut, couleur, depuis, utilises) in membres_src:
        m = {'id': mid, 'nom': nom, 'courriel': mail, 'role': role, 'statut': statut, 'couleur': couleur,
             'ini': ''.join(p[0] for p in nom.split()[:2]).upper(),
             'actif': depuis is not None, 'depuis': depuis,
             'secret': secret_demo('actif:' + mid) if depuis else None,
             'secretNouveau': secret_demo('nouveau:' + mid),
             'secours': []}
        if depuis:
            codes = feuille(mid)
            feuilles[mid] = codes
            m['secours'] = [{'emp': sha(c.replace('-', '').upper()), 'utilise': i in utilises} for i, c in enumerate(codes)]
        membres.append(m)

    piste = [
        {'id': 'p1', 'le': '2026-11-02T09:14', 'par': 'awa', 'action': 'ACTIVEE', 'cible': 'awa', 'motif': None},
        {'id': 'p2', 'le': '2026-11-05T16:40', 'par': 'emmanuel', 'action': 'ACTIVEE', 'cible': 'emmanuel', 'motif': None},
        {'id': 'p3', 'le': '2026-11-12T11:02', 'par': 'awa', 'action': 'REGLE', 'cible': None, 'motif': None, 'regle': 'associes'},
    ]

    # ── les arrêts ──
    ids = [m['id'] for m in membres]
    assert len(set(ids)) == len(ids), 'deux membres ont le même identifiant'
    for m in membres:
        if m['actif']:
            assert m['secret'] and m['id'] in feuilles, 'membre activé sans secret ni feuille : ' + m['id']
            codes = feuilles[m['id']]
            assert len(codes) == 10 and len(set(codes)) == 10, 'dix codes distincts attendus : ' + m['id']
            for c, s in zip(codes, m['secours']):
                assert RE_CODE.match(c), 'forme de code de secours : ' + c
                assert s['emp'] == sha(c.replace('-', '').upper()), 'empreinte : ' + c
        else:
            assert not m['secret'] and not m['secours'], 'membre non activé avec un secret : ' + m['id']
        for s in (m['secret'], m['secretNouveau']):
            assert s is None or set(s) <= BASE32, 'secret hors base32 : ' + m['id']
    q = motif_qr()
    verifier_motif(q)
    dernier = ''
    for p in piste:
        assert p['par'] in ids and (p['cible'] is None or p['cible'] in ids), 'piste : membre inconnu'
        assert p['le'] >= dernier, 'piste : pas dans l\'ordre du temps'
        dernier = p['le']
    actifs = [m for m in membres if m['statut'] == 'active']
    actives = [m for m in actifs if m['actif']]
    assert len(actifs) == 3 and len(actives) == 2, 'compteurs de départ : 2 activés sur 3 membres actifs'
    assert sum(1 for m in membres if m['actif']) == sum(1 for m in membres if m['secours']), 'activés et feuilles'
    for m in membres:
        if m['actif']:
            restants = sum(1 for s in m['secours'] if not s['utilise'])
            utilises = sum(1 for s in m['secours'] if s['utilise'])
            assert restants == 10 - utilises, 'codes restants : ' + m['id']

    vecteurs = []
    for secret, fen in ((membres[0]['secret'], 56789012), (membres[0]['secret'], 56789013), (membres[3]['secret'], 56789012)):
        vecteurs.append({'secret': secret, 'fenetre': fen, 'code': code_second(secret, fen)})
    assert len({v['code'] for v in vecteurs}) == 3, 'vecteurs de test confondus'

    return {
        'auj': AUJ, 'pas': 30, 'regle': 'associes', 'essaisMax': 5, 'blocageMinutes': 15,
        'membres': membres, 'piste': piste, 'qr': q, 'vecteurs': vecteurs,
        'feuillesDemo': feuilles,
        'motifs': ['Téléphone perdu', 'Téléphone changé', 'Départ du collaborateur', 'Autre'],
    }


if __name__ == '__main__':
    sys.stdout.buffer.write(json.dumps(construire(), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
