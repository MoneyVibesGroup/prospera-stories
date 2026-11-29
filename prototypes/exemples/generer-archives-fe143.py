#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-143 + FE-151 : les données de l'écran « Archives du client » (Ets Kossi Distribution).

Produit le JSON de #arcData du prototype. Rien n'est inventé côté écran : les champs, les états et les natures
sont ceux de document-service (STORY-1087, 1088, 1119-1125, ged-cabinet-2026.3.json). Les montants et les dates
des factures de 2026 sont RELUS dans #facData du prototype (une seule valeur par montant) ; le script s'arrête si
une identité n'est pas tenue (pièces = lots + pièces déposées ; pièces = boîtes + pièces sans papier).

FE-151 (29/11) : la mémoire de classement (STORY-1100, document-service ged 1.3.0) est ENGENDRÉE des pièces contrôlées du
fonds, pas écrite à la main : une mémoire par émetteur et par étage (fonds, cabinet), le dernier choix remplace l'ancien ;
le NIF relu de #facData (mémoire des écritures) sert de clé quand il est connu. Le script rejoue la reconnaissance du
serveur (le NIF ou le nom retenu se lit dans le texte lu ; un nom de moins de 4 lettres n'est jamais reconnu) et
s'arrête si une pièce « à classer » n'est pas reconnue comme prévu, si une mémoire ne se rattache à aucune pièce, ou si
la facture comptabilisée n'est pas au brouillard de #facData.

Usage : python generer-archives-fe143.py [chemin du prototype]  → JSON sur la sortie standard
"""
import io
import json
import re
import sys
import unicodedata

AUJ = '2026-11-29'


def lire_fac_tout(chemin):
    t = io.open(chemin, encoding='utf-8', newline='').read()
    m = re.search(r'<script type="application/json" id="facData">(.*?)</script>', t, re.S)
    return json.loads(m.group(1))


def normaliser(s):
    """Comme le serveur : sans accents, casse, ponctuation ni espace."""
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]', '', s)


def construire(chemin):
    fd = lire_fac_tout(chemin)
    fac = {b['ref']: b for b in fd['brouillards']}
    # les NIF déjà connus du prototype (mémoire des écritures, FE-150) : nom normalisé -> (NIF, nom)
    connus = {}
    for niveau in ('dossier', 'cabinet'):
        for m in fd['memoire']['ecritures'][niveau]:
            if m.get('cle', '').startswith('NIF '):
                connus[normaliser(m['nom'])] = (m['cle'][4:], m['nom'])
    autres_ecr = {m['ref']: m for niveau in ('dossier', 'cabinet') for m in fd['memoire']['ecritures'][niveau]}

    def de_fac(ref):
        b = fac[ref]
        assert b['debit'] == b['credit']
        return b['date'], b['debit']

    # --- le référentiel servi (ged-cabinet-2026.3.json) : seules les natures utilisées ---------------------------
    N = [
        ('FACTURE_ACHAT', "Facture d'achat", 'ANNUEL', 'ACHATS', False, 10, 'FIN_EXERCICE'),
        ('FACTURE_VENTE', 'Facture de vente', 'ANNUEL', 'VENTES', False, 10, 'FIN_EXERCICE'),
        ('RELEVE_BANCAIRE', 'Relevé bancaire', 'ANNUEL', 'TRESORERIE', False, 10, 'FIN_EXERCICE'),
        ('BULLETIN_PAIE', 'Bulletin de paie', 'ANNUEL', 'SOCIAL', True, 10, 'FIN_EXERCICE'),
        ('DECLARATION_FISCALE', 'Déclaration fiscale', 'ANNUEL', 'FISCAL', False, 10, 'FIN_EXERCICE'),
        ('LIASSE', 'Liasse', 'ANNUEL', 'ETATS', False, 10, 'FIN_EXERCICE'),
        ('STATUTS', 'Statuts', 'PERMANENT', 'JURIDIQUE', False, 10, 'FIN_MISSION'),
        ('EXTRAIT_RCCM', 'Extrait RCCM', 'PERMANENT', 'JURIDIQUE', False, 10, 'FIN_MISSION'),
        ('CARTE_NIF_CFE', 'Carte NIF ou CFE', 'PERMANENT', 'JURIDIQUE', False, 10, 'FIN_MISSION'),
    ]
    natures = [dict(code=c, libelle=l, rubrique=r, sousRubrique=s, sensible=se, ans=a, pointDeDepart=p)
               for (c, l, r, s, se, a, p) in N]

    # --- les boîtes (une réception = des boîtes ; la cote se pose ensuite) ----------------------------------------
    def cote(tab, b):
        return dict(local='L1', travee='T1', tablette=tab, boite=b, rang='R1')

    boites = [
        dict(boiteId='bx1', receptionNumero='REC-2026-00004', rang=1, libelle='2019 : achats et statuts',
             periode=['2019-01-01', '2019-12-31'], etat='BON', cote=cote('TAB1', 'B1'), presence='EN_PLACE'),
        dict(boiteId='bx2', receptionNumero='REC-2026-00004', rang=2, libelle='2020 : achats et relevés',
             periode=['2020-01-01', '2020-12-31'], etat='BON', cote=cote('TAB1', 'B2'), presence='EN_PLACE'),
        dict(boiteId='bx3', receptionNumero='REC-2026-00004', rang=3, libelle='2021 : achats et relevés',
             periode=['2021-01-01', '2021-12-31'], etat='ABIME', observation='Coin écrasé, pièces lisibles',
             cote=cote('TAB1', 'B3'), presence='EN_PLACE'),
        dict(boiteId='bx4', receptionNumero='REC-2026-00004', rang=4, libelle='2022 et 2023 : achats',
             periode=['2022-01-01', '2023-12-31'], etat='BON', cote=cote('TAB1', 'B4'), presence='EN_PLACE'),
        dict(boiteId='bx5', receptionNumero='REC-2026-00004', rang=5, libelle='2024 : achats et ventes',
             periode=['2024-01-01', '2024-12-31'], etat='BON', cote=cote('TAB2', 'B1'), presence='EN_PLACE'),
        dict(boiteId='bx6', receptionNumero='REC-2026-00004', rang=6, libelle='2025 : achats, paie et courrier',
             periode=['2025-01-01', '2025-12-31'], etat='BON', cote=cote('TAB2', 'B2'), presence='EN_PLACE'),
        dict(boiteId='bx7', receptionNumero='REC-2026-00005', rang=1, libelle='Courrier divers',
             periode=['2025-01-01', '2026-11-25'], etat='INCOMPLET', observation='Il manque la couverture',
             cote=None, presence='EN_PLACE'),
    ]
    receptions = [
        dict(numero='REC-2026-00004', remisPar='Komlan Kossi', remisLe='2026-10-12',
             periode=['2019-01-01', '2025-12-31'], boiteIds=['bx1', 'bx2', 'bx3', 'bx4', 'bx5', 'bx6']),
        dict(numero='REC-2026-00005', remisPar='Komlan Kossi', remisLe='2026-11-25',
             periode=['2025-01-01', '2026-11-25'], boiteIds=['bx7']),
    ]

    # --- les pièces : (id, nature, exercice, date, tiers, référence, montant TTC, lot, boîte, texte lu) -----------
    P = []

    def p(nature, ex, date, tiers, ref, montant, lot, boite, texte, controle='CONTROLEE', indexee=True, **kw):
        n = len(P) + 1
        d = dict(pieceId='pc%02d' % n, nature=nature, exercice=ex, date=date, tiers=tiers, reference=ref,
                 montant=montant, lotId=lot, boiteId=boite, texteLu=texte, controle=controle, indexee=indexee)
        d.update(kw)
        P.append(d)

    L11, L14, L15 = 'lt11', 'lt14', 'lt15'
    fa = 'FACTURE_ACHAT'
    p(fa, 2019, '2019-06-14', 'CEET', 'FA-0007', 71980, L11, 'bx1', 'CEET facture électricité Lomé juin 2019')
    p(fa, 2019, '2019-09-05', 'TOGOCOM', 'T-0102', 17700, L11, 'bx1', 'TOGOCOM facture téléphone septembre 2019')
    p(fa, 2020, '2020-02-11', 'CEET', 'FA-0031', 82600, L11, 'bx2', 'CEET facture électricité Lomé février 2020')
    p('RELEVE_BANCAIRE', 2020, '2020-03-31', 'UTB', 'RB-2020-03', None, L11, 'bx2', 'UTB relevé de compte mars 2020')
    p(fa, 2020, '2020-07-20', 'SODIGAZ', 'SG-2210', 47200, L11, 'bx2', 'SODIGAZ facture gaz juillet 2020')
    p(fa, 2021, '2021-05-08', 'CEET', 'FA-0058', 88500, L11, 'bx3', 'CEET facture électricité Lomé mai 2021')
    p('RELEVE_BANCAIRE', 2021, '2021-06-30', 'UTB', 'RB-2021-06', None, L11, 'bx3', 'UTB relevé de compte juin 2021')
    p(fa, 2021, '2021-10-12', 'TOGOCOM', 'T-0188', 23600, L11, 'bx3', 'TOGOCOM facture téléphone octobre 2021')
    p(fa, 2022, '2022-03-09', 'CEET', 'FA-0084', 90100, L11, 'bx4', 'CEET facture électricité Lomé mars 2022')
    p(fa, 2022, '2022-11-02', 'SODIGAZ', 'SG-3305', 53100, L11, 'bx4', 'SODIGAZ facture gaz novembre 2022')
    p(fa, 2023, '2023-04-17', 'CEET', 'FA-0102', 96760, L11, 'bx4', 'CEET facture électricité Lomé avril 2023')
    p('RELEVE_BANCAIRE', 2023, '2023-12-31', 'UTB', 'RB-2023-12', None, L11, 'bx4', 'UTB relevé de compte décembre 2023')
    p(fa, 2024, '2024-01-23', 'CEET', 'FA-0118', 101270, L11, 'bx5', 'CEET facture électricité Lomé janvier 2024')
    p('FACTURE_VENTE', 2024, '2024-05-15', 'Mairie de Kara', 'FV-0210', 1180000, L11, 'bx5',
      'Mairie de Kara facture de vente fournitures mai 2024')
    p(fa, 2024, '2024-08-21', 'TOGOCOM', 'T-0301', 27140, L11, 'bx5', 'TOGOCOM facture téléphone août 2024')
    p('RELEVE_BANCAIRE', 2024, '2024-12-31', 'UTB', 'RB-2024-12', None, L11, 'bx5', 'UTB relevé de compte décembre 2024')
    p(fa, 2025, '2025-02-10', 'CEET', 'FA-0127', 106200, L11, 'bx6', 'CEET facture électricité Lomé février 2025')
    p(fa, 2025, '2025-06-18', 'SODIGAZ', 'SG-4100', 56640, L11, 'bx6', 'SODIGAZ facture gaz juin 2025')
    p('BULLETIN_PAIE', 2025, '2025-03-31', 'Employé n° 1', 'BP-2025-03-01', None, L11, 'bx6', 'bulletin de paie mars 2025')
    p('BULLETIN_PAIE', 2025, '2025-03-31', 'Employé n° 2', 'BP-2025-03-02', None, L11, 'bx6', 'bulletin de paie mars 2025')
    p('DECLARATION_FISCALE', 2025, '2026-01-15', 'DGI', 'TVA-2025-12', None, L11, 'bx6', 'DGI déclaration de TVA décembre 2025')
    # le courant : 2026, relu de #facData (une seule valeur par montant)
    d1, m1 = de_fac('FA-0139')
    d2, m2 = de_fac('FA-0142')
    p(fa, 2026, d1, 'CEET', 'FA-0139', m1, L14, None, 'CEET facture électricité Lomé février 2026', controle='EN_CONTROLE')
    p(fa, 2026, d2, 'CEET', 'FA-0142', m2, L14, None, 'CEET facture électricité Lomé mars 2026', controle='EN_CONTROLE')
    p('RELEVE_BANCAIRE', 2026, '2026-02-28', 'UTB', 'RB-2026-02', None, L14, None, 'UTB relevé de compte février 2026',
      controle='EN_CONTROLE')
    # à classer : la machine a lu, rien n'est encore gardé
    d3, m3 = de_fac('SG-5498')
    d4, m4 = de_fac('SG-5521')
    for ref, dd, mm in (('SG-5498', d3, m3), ('SG-5521', d4, m4)):
        p(fa, 2026, None, None, None, None, L15, None, 'SODIGAZ facture gaz ' + ref, controle='EN_CONTROLE', indexee=False,
          lu=dict(nature=fa, exercice=2026, date=dd, tiers='SODIGAZ', reference=ref, montant=mm))
    # les pièces déjà déposées ailleurs, reprises sans lot ni papier
    p('STATUTS', None, '2019-03-02', 'Ets Kossi Distribution', 'STATUTS-2019', None, None, None,
      'statuts Ets Kossi Distribution Lomé gérant Komlan Kossi')
    p('EXTRAIT_RCCM', None, '2019-03-20', 'Ets Kossi Distribution', 'TG-LOM-2019-A-1204', None, None, None,
      'extrait du registre du commerce TG-LOM-2019-A-1204')
    p('CARTE_NIF_CFE', None, '2019-03-25', 'Ets Kossi Distribution', '1000745307', None, None, None,
      'carte NIF 1000745307 Ets Kossi Distribution')
    p('LIASSE', 2025, '2025-12-31', 'Ets Kossi Distribution', 'LIASSE-2025', None, None, None,
      'liasse 2025 bilan compte de résultat Ets Kossi Distribution')

    # --- FE-151 : le courrier à classer qui s'ajoute, et la facture venue de la comptabilité -------------------------
    t418 = [x for x in fd['pieces'] if x.get('num') == 'T-0418'][0]
    p(fa, 2026, None, None, None, None, L15, None, 'TOGOCOM facture téléphone avril 2026', controle='EN_CONTROLE',
      indexee=False, lu=dict(nature=fa, exercice=2026, date=t418['date'], tiers='TOGOCOM', reference='T-0418',
                             montant=t418['ttc']))
    b3 = fac['LOY-03']
    assert b3['statut'] in ('BROUILLARD', 'VALIDEE') and b3['debit'] == b3['credit'], 'LOY-03 : pas une écriture tenue'
    e3 = autres_ecr['LOY-03']
    # une facture inscrite au brouillard rejoint le fonds : pré-indexée, À CONTRÔLER, jamais versée sans le geste
    p(fa, 2026, b3['date'], 'M. AMEGAN', 'LOY-03', b3['debit'], None, None, 'M. AMEGAN loyer mars 2026',
      controle='EN_CONTROLE',
      compta=dict(ecritureId='ecr-' + b3['id'], numero=b3['num'], statut=b3['statut'], libelle=b3['libelle'],
                  inscritePar=e3['par'], inscriteLe=e3['le']))

    # --- les lots (états de document-service : EN_ATTENTE … ARCHIVE, ANOMALIE) ------------------------------------
    lots = [
        dict(lotId=L11, reference='LOT-2026-00011', origine='Reprise du papier 2019 à 2025', flux='REPRISE',
             documentsAnnonces=21, pagesAnnoncees=48, etat='ARCHIVE', creeLe='2026-10-13'),
        dict(lotId=L14, reference='LOT-2026-00014', origine='Courrier de février et mars 2026', flux='COURANT',
             documentsAnnonces=3, pagesAnnoncees=5, etat='CONTROLE_QUALITE', creeLe='2026-11-18'),
        dict(lotId=L15, reference='LOT-2026-00015', origine='Courrier du 16/11', flux='COURANT',
             documentsAnnonces=3, pagesAnnoncees=3, etat='INDEXATION', creeLe='2026-11-26'),
        dict(lotId='lt16', reference='LOT-2026-00016', origine='Boîtes reçues le 25/11, à numériser', flux='COURANT',
             documentsAnnonces=40, pagesAnnoncees=220, etat='EN_ATTENTE', creeLe='2026-11-27'),
    ]

    # --- le versement : un bordereau (rang 0) couvre tout ce qui est contrôlé au 15/10 -------------------------------
    deja = [x['pieceId'] for x in P if x['lotId'] == L11 or (x['lotId'] is None and 'compta' not in x)]
    bordereaux = [dict(rang=0, numero='ARC-2026-KOSSI-00001', verseLe='2026-10-15', versePar='Awa Diallo',
                       pieceIds=deja, scelle=True, scelleLe='2026-10-15')]
    for x in P:
        x['bordereau'] = 0 if x['pieceId'] in deja else None

    # --- les sorties : une boîte entière en retard, une pièce dehors -------------------------------------------------
    sorties = [
        dict(sortieId='so1', boiteId='bx2', pieceId=None, motif='Contrôle fiscal : justificatifs 2020',
             emprunteur='Kofi Santos', retourPrevuLe='2026-11-20', sortiLe='2026-11-10', sortiPar='Awa Diallo', rentreLe=None),
        dict(sortieId='so2', boiteId='bx1', pieceId='pc02', motif='Litige sur la facture de septembre 2019',
             emprunteur='Kofi Santos', retourPrevuLe='2026-12-02', sortiLe='2026-11-25', sortiPar='Awa Diallo', rentreLe=None),
    ]
    boites[1]['presence'] = 'SORTIE'

    autres = [
        dict(dossier='Agro-export Kpalimé (exemple)', fonds='ARC-2026-AGRO-00001', nature='FACTURE_ACHAT', exercice=2024,
             date='2024-09-10', tiers='CEET', reference='FA-0412', montant=142700, cote='L2 / T1 / TAB1 / B4 / R2'),
        dict(dossier='Boutique Adjo (exemple)', fonds='ARC-2026-ADJO-00001', nature='FACTURE_ACHAT', exercice=2023,
             date='2023-03-02', tiers='CEET', reference='FA-0066', montant=35400, cote='L2 / T3 / TAB1 / B1 / R1'),
    ]

    # --- FE-151 : la mémoire de classement (engendrée des pièces CONTRÔLÉES du circuit du cabinet, lot LOT-2026-00011) ------
    FONDS_NUM = 'ARC-2026-KOSSI-00001'
    LE, PAR = '2026-10-14', 'Awa Diallo'
    boite_de = {b['boiteId']: b for b in boites}

    def cote_txt(c):
        return ' / '.join([c['local'], c['travee'], c['tablette'], c['boite'], c['rang']])

    dernier = {}
    for x in sorted([y for y in P if y['lotId'] == L11], key=lambda y: (y['date'], y['pieceId'])):
        dernier[normaliser(x['tiers'])] = x          # le dernier choix remplace l'ancien

    def entree(mid, etage, x, par, le):
        nif = connus.get(normaliser(x['tiers']), (None,))[0]
        b = boite_de.get(x['boiteId'])
        e = dict(memoireId=mid, etage=etage, emetteur=('nif:' + nif) if nif else 'nom:' + normaliser(x['tiers']),
                 nature=x['nature'], tiers=x['tiers'], pieceRef=x['pieceId'], choisiLe=le, choisiPar=par)
        if etage == 'FONDS':
            e['fondsNumero'] = FONDS_NUM
        if nif:
            e['nifTiers'] = nif
        if b and b['cote']:
            e['boiteId'] = b['boiteId']
            e['cote'] = cote_txt(b['cote'])
        return e

    m_fonds, m_cab = [], []
    for i, (cle, x) in enumerate(dernier.items(), 1):
        m_fonds.append(entree('mf%d' % i, 'FONDS', x, PAR, LE))
        if cle != 'togocom':
            m_cab.append(entree('mc%d' % i, 'CABINET', x, PAR, LE))
    # TOGOCOM : le fonds a OUBLIÉ son classement (24/11) ; le cabinet garde celui d'un autre client (le plus récent)
    togo_f = [m for m in m_fonds if m['tiers'] == 'TOGOCOM'][0]
    togo_f['oubliee'] = dict(le='2026-11-24', par='Awa Diallo')
    c2 = autres_ecr['T-0391']
    assert c2['nom'] == 'TOGOCOM' and c2['par'] == 'Fatou Adjovi'
    m_cab.append(dict(memoireId='mc90', etage='CABINET', emetteur='nif:' + connus['togocom'][0], nature='FACTURE_ACHAT',
                      tiers='TOGOCOM', nifTiers=connus['togocom'][0], boiteId='bx-autre-client', cote='L2 / T1 / TAB1 / B4 / R2',
                      pieceRef='ext-T-0391', choisiLe='2026-11-18', choisiPar=c2['par']))
    c3 = autres_ecr['E-2601']
    m_cab.append(dict(memoireId='mc91', etage='CABINET', emetteur='nif:' + connus[normaliser(c3['nom'])][0],
                      nature='FACTURE_ACHAT', tiers=c3['nom'], nifTiers=connus[normaliser(c3['nom'])][0],
                      pieceRef='ext-E-2601', choisiLe='2026-11-09', choisiPar=c3['par']))
    oublis = [dict(memoireId=togo_f['memoireId'], acte='MEMOIRE_OUBLIEE', le='2026-11-24', par='Awa Diallo', etage='FONDS',
                   fondsNumero=FONDS_NUM, nature=togo_f['nature'], tiers=togo_f['tiers'])]

    ids = {x['pieceId']: x for x in P}
    for m in m_fonds:
        x = ids[m['pieceRef']]
        assert x['lotId'] == L11 and x['nature'] == m['nature'] and x['tiers'] == m['tiers'], 'mémoire ≠ pièce : ' + m['memoireId']
        assert m['choisiLe'] >= [l for l in lots if l['lotId'] == L11][0]['creeLe'], 'mémoire plus ancienne que son lot'
        assert ('cote' in m) == bool(boite_de.get(x['boiteId'], {}).get('cote')), 'cote de mémoire ≠ cote de la boîte'
    cles = [(m['etage'], m.get('fondsNumero'), m['emetteur']) for m in m_fonds + m_cab]
    assert len(cles) == len(set(cles)), 'deux mémoires pour le même émetteur et le même étage'

    def reconnu(m, texte):
        tx, nif, nom = normaliser(texte), normaliser(m.get('nifTiers', '')), normaliser(m['tiers'])
        return bool(nif and nif in tx) or (len(nom) >= 4 and nom in tx)      # un nom de moins de 4 lettres : jamais

    def suggerer(x, fonds, cab):
        for etage, liste in (('FONDS', [m for m in fonds if not m.get('oubliee')]), ('CABINET', cab)):
            for m in liste:
                if reconnu(m, x['texteLu']):
                    return etage, m
        return None

    attendu = {'SG-5498': ('FONDS', 'SODIGAZ'), 'SG-5521': ('FONDS', 'SODIGAZ'), 'T-0418': ('CABINET', 'TOGOCOM')}
    for x in P:
        if not x['indexee']:
            r = suggerer(x, m_fonds, m_cab)
            assert r and (r[0], r[1]['tiers']) == attendu[x['lu']['reference']], 'suggestion inattendue : ' + x['lu']['reference']
    assert not reconnu([m for m in m_fonds if m['tiers'] == 'UTB'][0], 'UTB relevé de compte'), 'UTB (3 lettres) ne se reconnaît pas'

    # le même client suivi par UN AUTRE cabinet (AC-3) : son fonds, son courrier, SA mémoire ; rien de celle du cabinet A
    sg = [x for x in P if not x['indexee'] and x['lu']['reference'] == 'SG-5498'][0]
    m_b = [dict(memoireId='mb1', etage='CABINET', emetteur='nif:' + connus['togocom'][0], nature='FACTURE_ACHAT', tiers='TOGOCOM',
                nifTiers=connus['togocom'][0], pieceRef='ext-B-T-0102', choisiLe='2026-11-05', choisiPar='Edem Lawson')]
    assert suggerer(sg, [], m_b) is None, 'le cabinet B ne doit rien reconnaître de SODIGAZ'
    autre = dict(
        cabinet='Cabinet Lawson et Associés (exemple)', fondsNumero='ARC-2026-KOSSI-00007', ouvertLe='2026-10-20',
        ouvertPar='Edem Lawson', lot=dict(lotId='ltB1', reference='LOT-2026-00003', origine='Courrier du 16/11', flux='COURANT',
                                           documentsAnnonces=1, pagesAnnoncees=1, etat='INDEXATION', creeLe='2026-11-26'),
        piece=dict(pieceId='pcB1', nature=fa, exercice=2026, date=None, tiers=None, reference=None, montant=None, lotId='ltB1',
                   boiteId=None, texteLu=sg['texteLu'], controle='EN_CONTROLE', indexee=False, bordereau=None, lu=dict(sg['lu'])),
        memoires=m_b)

    d = dict(
        auj=AUJ,
        dossier=dict(nom='Ets Kossi Distribution', nif='1000745307', gerant='Komlan Kossi'),
        fonds=dict(numero='ARC-2026-KOSSI-00001', code='KOSSI', periode=['2019-01-01', '2026-12-31'], etat='OUVERT',
                   ouvertLe='2026-10-12', ouvertPar='Awa Diallo', fermeture=None,
                   naturesAttendues=[x['code'] for x in natures]),
        referentiel=dict(version='2026.3', source='AUDCIF art. 24, livres et pièces justificatives, 10 ans (à confirmer : Q-SC-3)'),
        natures=natures, receptions=receptions, boites=boites, lots=lots, pieces=P, bordereaux=bordereaux,
        sorties=sorties, recolements=[], restitutions=[], autres=autres,
        verification=dict(le='2026-11-02', pieces=len(deja), ecarts=0),
        quota=dict(volumeOctets=431292416, quotaOctets=21474836480, source='SERVICE', depasse=False),
        memoire=dict(fonds=m_fonds, cabinet=m_cab, oublis=oublis), autreCabinet=autre,
        pieceDeposees=[], tolerance=0, cles=dict(lotSuivant=17, receptionSuivante=6, restitutionSuivante=1),
    )

    # --- les identités métier ------------------------------------------------------------------------------------
    n = len(P)
    par_lot = sum(len([x for x in P if x['lotId'] == l['lotId']]) for l in lots)
    sans_lot = len([x for x in P if x['lotId'] is None])
    assert n == par_lot + sans_lot, 'pièces ≠ lots + déposées'
    par_boite = sum(len([x for x in P if x['boiteId'] == b['boiteId']]) for b in boites)
    sans_papier = len([x for x in P if x['boiteId'] is None])
    assert n == par_boite + sans_papier, 'pièces ≠ boîtes + sans papier'
    return d


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else 'prototypes/prospera-prototype.html'
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
