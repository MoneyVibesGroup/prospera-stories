#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-173 : le temps passé du cabinet (données de #tpsData du prototype).

Ce que le script LIT (jamais recopié) : les missions, leurs clients, leurs responsables et leur état dans #misData (FE-144) ; les
membres du cabinet et leur rôle dans #tfData (FE-166). Ce qu'il FABRIQUE : le budget d'heures de chaque mission (FE-144 ne le porte pas :
il est rangé ici, par identifiant de mission, en attendant que la mission le porte), le temps repris d'avant le 2 novembre (par mission et par
membre), les saisies détaillées des semaines du 2 novembre au 30 novembre 2026 (chrono, saisie, habitude), les habitudes de chaque membre et
l'état de chaque semaine (ouverte, envoyée par le collaborateur, verrouillée par l'associé).

Il s'ARRÊTE si : une mission du temps n'est pas une mission de FE-144 ou ne porte pas son client ; un membre cité n'existe pas ou une semaine
verrouillée n'a pas été validée par un associé (rôle « admin ») ; une saisie dépasse 24 h dans une journée, tombe après le 30/11 ou un week-end ;
le temps d'un membre ne se retrouve pas à l'identique par jour, par mission et par semaine ; une mission non signée porte du temps ; les deux
alertes de la démonstration ne tiennent plus (Pharmacie du Golfe doit dépasser son budget, Ets Kossi doit être entre 80 et 100 % du sien).
Aucune donnée de contribuable ; collaborateurs et clients sont ceux du prototype (fictifs).

Usage : python -I generer-temps-fe173.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-30'          # lundi
DEBUT = '2026-11-02'        # premier lundi du temps détaillé ; avant : « temps repris »
JOURNEE_MAX = 24 * 60


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def plus(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()


def lundi(iso):
    d = date.fromisoformat(iso)
    return (d - timedelta(days=d.weekday())).isoformat()


# budget d'heures de chaque mission, en minutes (FE-144 ne le porte pas)
BUDGET = {'M-KOSSI': 140 * 60, 'M-GOLFE': 60 * 60, 'M-MUTUELLE': 30 * 60, 'M-TOGBLE': 40 * 60}
# temps repris : tout ce qui précède le 2 novembre, verrouillé, par mission et par membre (minutes)
ANTERIEUR = [
    ('M-KOSSI', 'kofi', 40 * 60), ('M-KOSSI', 'awa', 6 * 60 + 30), ('M-KOSSI', 'emmanuel', 5 * 60), ('M-KOSSI', 'fatou', 6 * 60 + 30),
    ('M-GOLFE', 'fatou', 20 * 60), ('M-GOLFE', 'kofi', 6 * 60), ('M-GOLFE', 'awa', 5 * 60), ('M-GOLFE', 'emmanuel', 5 * 60),
]
# les habitudes (tâches qui reviennent) : jour 1 = lundi … 5 = vendredi
HABITUDES = [
    ('H-KOFI-1', 'kofi', 1, 'M-KOSSI', 120, 'Saisie des pièces de la semaine'),
    ('H-KOFI-3', 'kofi', 3, 'M-KOSSI', 90, 'Rapprochement de la banque'),
    ('H-KOFI-5', 'kofi', 5, 'INTERNE', 60, 'Point d’équipe'),
    ('H-AWA-1', 'awa', 1, 'INTERNE', 60, 'Point d’équipe'),
    ('H-AWA-2', 'awa', 2, 'M-KOSSI', 60, 'Revue du dossier'),
    ('H-AWA-4', 'awa', 4, 'M-GOLFE', 90, 'Suivi fiscal'),
    ('H-EMM-2', 'emmanuel', 2, 'M-KOSSI', 120, 'Contrôle des écritures'),
    ('H-EMM-5', 'emmanuel', 5, 'INTERNE', 60, 'Point d’équipe'),
]
# modèle d'une semaine détaillée : (membre, jour 1..5, mission, minutes, source, note)
MODELE = [
    ('kofi', 1, 'M-KOSSI', 120, 'HABITUDE', 'Saisie des pièces de la semaine'),
    ('kofi', 2, 'M-KOSSI', 180, 'CHRONO', ''),
    ('kofi', 3, 'M-KOSSI', 90, 'HABITUDE', 'Rapprochement de la banque'),
    ('kofi', 3, 'M-GOLFE', 60, 'SAISIE', 'Pièces du trimestre'),
    ('kofi', 4, 'M-KOSSI', 150, 'CHRONO', ''),
    ('kofi', 5, 'INTERNE', 60, 'HABITUDE', 'Point d’équipe'),
    ('awa', 1, 'INTERNE', 60, 'HABITUDE', 'Point d’équipe'),
    ('awa', 2, 'M-KOSSI', 60, 'HABITUDE', 'Revue du dossier'),
    ('awa', 3, 'M-GOLFE', 120, 'SAISIE', 'Lettre à la banque'),
    ('awa', 4, 'M-GOLFE', 90, 'HABITUDE', 'Suivi fiscal'),
    ('awa', 5, 'M-KOSSI', 45, 'CHRONO', ''),
    ('emmanuel', 2, 'M-KOSSI', 120, 'HABITUDE', 'Contrôle des écritures'),
    ('emmanuel', 4, 'M-GOLFE', 150, 'SAISIE', 'Déclaration du trimestre'),
    ('emmanuel', 5, 'INTERNE', 60, 'HABITUDE', 'Point d’équipe'),
]


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    MIS, TF = json_de(H, 'misData'), json_de(H, 'tfData')
    membres = {m['id']: m for m in TF['membres']}
    clients = {c['id']: c for c in MIS['clients']}
    missions = []
    for m in MIS['missions']:
        assert m['client'] in clients, 'client de la mission ' + m['id']
        assert m['id'] in BUDGET, 'pas de budget pour ' + m['id']
        missions.append({'id': m['id'], 'client': m['client'], 'clientNom': clients[m['client']]['nom'], 'etat': m['courante']['etat'],
                         'effet': m['effet'], 'responsable': m['responsable'], 'budgetMin': BUDGET[m['id']]})
    assert len(missions) == len(BUDGET), 'une mission de FE-144 sans budget, ou un budget sans mission'
    ids = {m['id']: m for m in missions}
    signees = {m['id'] for m in missions if m['etat'] in ('SIGNEE', 'TERMINEE')}
    ok_mission = lambda i: i == 'INTERNE' or i in signees

    for mi, mem, mn in ANTERIEUR:
        assert mi in signees and mem in membres and mn > 0, ('temps repris', mi, mem)
    for hid, mem, j, mi, mn, lib in HABITUDES:
        assert mem in membres and 1 <= j <= 5 and ok_mission(mi) and 0 < mn <= JOURNEE_MAX, hid

    # --- les semaines détaillées ---------------------------------------------------------------------------------
    lundis = []
    d = DEBUT
    while d <= lundi(AUJ):
        lundis.append(d)
        d = plus(d, 7)
    assert lundis == ['2026-11-02', '2026-11-09', '2026-11-16', '2026-11-23', '2026-11-30']
    entrees, n = [], 0
    for w, lu in enumerate(lundis):
        for mem, j, mi, mn, src, note in MODELE:
            jour = plus(lu, j - 1)
            if jour > AUJ:
                continue
            if lu == '2026-11-30' and mem == 'awa' and j > 1:
                continue
            if lu == '2026-11-30' and mem == 'emmanuel':
                continue
            if lu == '2026-11-23' and mem == 'awa' and j in (4, 5):
                continue        # la semaine d'Awa n'est pas finie de saisir : les habitudes du jeudi manquent (démonstration de « Tout reprendre »)
            mn2 = mn + 15 * ((w + j) % 3) if src != 'HABITUDE' else mn
            n += 1
            e = {'id': 'T%03d' % n, 'membre': mem, 'date': jour, 'mission': mi, 'min': mn2, 'src': src, 'note': note}
            if src == 'HABITUDE':
                e['habitude'] = next(h[0] for h in HABITUDES if h[1] == mem and h[2] == j and h[3] == mi)
            entrees.append(e)
    # état des semaines : tout est verrouillé jusqu'au 22/11 ; au 23/11 Kofi et Emmanuel ont envoyé la leur, Awa pas ; la semaine du 30/11 est ouverte
    semaines = []
    for lu in lundis[:3]:
        for mem in ('awa', 'kofi', 'emmanuel'):
            semaines.append({'membre': mem, 'sem': lu, 'statut': 'VERROUILLEE', 'soumisLe': plus(lu, 4), 'validePar': 'awa' if mem != 'awa' else 'emmanuel', 'valideLe': plus(lu, 8)})
    semaines.append({'membre': 'kofi', 'sem': '2026-11-23', 'statut': 'SOUMISE', 'soumisLe': '2026-11-27', 'validePar': None, 'valideLe': None})
    semaines.append({'membre': 'emmanuel', 'sem': '2026-11-23', 'statut': 'SOUMISE', 'soumisLe': '2026-11-28', 'validePar': None, 'valideLe': None})

    # --- identités --------------------------------------------------------------------------------------------------
    for e in entrees:
        assert e['membre'] in membres and ok_mission(e['mission']), e
        assert 0 < e['min'] <= JOURNEE_MAX and e['date'] <= AUJ and date.fromisoformat(e['date']).weekday() < 5, e
    for mem in membres:
        for lu in lundis:
            L = [e for e in entrees if e['membre'] == mem and lundi(e['date']) == lu]
            par_jour, par_mis = {}, {}
            for e in L:
                par_jour[e['date']] = par_jour.get(e['date'], 0) + e['min']
                par_mis[e['mission']] = par_mis.get(e['mission'], 0) + e['min']
            tot = sum(e['min'] for e in L)
            assert sum(par_jour.values()) == tot == sum(par_mis.values()), ('par jour / par mission', mem, lu)
            assert all(v <= JOURNEE_MAX for v in par_jour.values())
    for s in semaines:
        assert s['membre'] in membres
        if s['statut'] == 'VERROUILLEE':
            assert membres[s['validePar']]['role'] == 'admin', 'une semaine verrouillée doit l\'être par un associé'
            assert s['soumisLe'] <= s['valideLe'] <= AUJ
    assert len({(s['membre'], s['sem']) for s in semaines}) == len(semaines), 'deux états pour une même semaine'
    cles = [(e['habitude'], lundi(e['date'])) for e in entrees if e.get('habitude')]
    assert len(cles) == len(set(cles)), 'une habitude prise deux fois dans une semaine'

    def conso(mi):
        return sum(m for a, _, m in ANTERIEUR if a == mi) + sum(e['min'] for e in entrees if e['mission'] == mi)
    assert conso('M-GOLFE') > BUDGET['M-GOLFE'], 'Pharmacie du Golfe doit dépasser son budget (alerte de la démonstration)'
    assert 0.8 * BUDGET['M-KOSSI'] <= conso('M-KOSSI') <= BUDGET['M-KOSSI'], 'Ets Kossi doit être entre 80 et 100 % de son budget'
    for mi in ids:
        if mi not in signees:
            assert conso(mi) == 0, 'une mission non signée porte du temps : ' + mi

    return {
        'auj': AUJ, 'debut': DEBUT, 'journeeMax': JOURNEE_MAX, 'seuilAlerte': 80,
        'interne': {'id': 'INTERNE', 'libelle': 'Vie du cabinet (hors client)'},
        'membres': [{'id': m['id'], 'nom': m['nom'], 'role': m['role'], 'statut': m['statut'], 'ini': m['ini']} for m in TF['membres']],
        'missions': missions, 'anterieur': [{'mission': a, 'membre': b, 'min': c} for a, b, c in ANTERIEUR],
        'habitudes': [{'id': a, 'membre': b, 'jour': c, 'mission': d_, 'min': e_, 'lib': f} for a, b, c, d_, e_, f in HABITUDES],
        'entrees': entrees, 'semaines': semaines,
    }


if __name__ == '__main__':
    out = json.dumps(main(), ensure_ascii=False, separators=(',', ':'))
    try:
        sys.stdout.buffer.write(out.encode('utf-8'))
    except AttributeError:
        sys.stdout.write(out)
