"""Convertit l'Excel « Saison Réunion 2027 » en saison/donnees.js pour l'application.

Usage : python3 saison/outils/excel_vers_donnees.py chemin/vers/Saison_Reunion_2027.xlsx
L'Excel reste la référence : on modifie l'Excel, on relance ce script, on pousse.
"""
import sys, json, datetime as dt, hashlib, pathlib
import openpyxl

SRC = sys.argv[1]
OUT = pathlib.Path(__file__).resolve().parents[1] / 'donnees.js'

# Coordonnées approximatives (lon, lat) des lieux principaux, par date de ligne : (samedi, dimanche).
# Elles servent seulement à placer les repères sur la carte ; le bouton « Y aller » utilise les liens de l'Excel.
P = {
    'aigrettes': (55.245, -21.06), 'bellemene': (55.285, -21.02), 'portstgilles': (55.222, -21.054), 'aquarium': (55.2215, -21.0515),
    'stella': (55.312, -21.199), 'souffleur': (55.275, -21.205), 'hermitage': (55.222, -21.081), 'bassinboeuf': (55.585, -20.935),
    'houssaye': (55.235, -21.012), 'grandetang': (55.65, -21.1), 'biberon': (55.63, -21.12), 'laves': (55.792, -21.205),
    'marelongue': (55.75, -21.362), 'scout': (55.33, -20.97), 'iletbourse': (55.42, -21.0), 'bellecombe': (55.689, -21.218),
    'langevin': (55.645, -21.345), 'niagara': (55.604, -20.925), 'colosse': (55.655, -20.958), 'portstleu': (55.287, -21.168),
    'stpierre': (55.478, -21.340), 'mazeniene': (55.474, -21.337), 'takamaka': (55.615, -21.095), 'grandcoude': (55.64, -21.29),
    'stdenis': (55.449, -20.881), 'wood': (55.262, -21.112), 'ptesel': (55.272, -21.208), 'marchestpaul': (55.270, -21.007),
    'rochesnoires': (55.219, -21.05), 'hellbourg': (55.52, -21.065), 'grandechaloupe': (55.381, -20.898), 'lazaret': (55.384, -20.896),
    'dimitile': (55.47, -21.215), 'entredeux': (55.47, -21.25), 'tunnels': (55.78, -21.30), 'frontstpierre': (55.478, -21.345),
    'rochemerv': (55.482, -21.12), 'chapelle': (55.462, -21.137), 'maido': (55.383, -21.071), 'pitoneau': (55.665, -21.195),
    'commerson': (55.635, -21.23), 'colboeufs': (55.47, -21.04), 'plainepalmistes': (55.627, -21.137), 'canalorangers': (55.33, -21.02),
    'fleurorangers': (55.3932, -21.0423), 'lebloc': (55.483, -21.125), 'thermes': (55.474, -21.128), 'fenetre': (55.405, -21.182),
    'gouffre': (55.325, -21.283), 'ravineblanche': (55.465, -21.335), 'grandeanse': (55.545, -21.372), 'plainecafres': (55.56, -21.2),
    'remparts': (55.66, -21.30), 'manapany': (55.587, -21.377), 'canyonlangevin': (55.64, -21.33), 'frontstgilles': (55.2225, -21.056),
    'plagestleu': (55.286, -21.172), 'boisrouge': (55.66, -20.935), 'louisianne': (55.645, -20.975), 'pierrefonds': (55.425, -21.320),
    'brule': (55.47, -20.93), 'museum': (55.452, -20.889), 'pontest': (55.78, -21.097),
}
C = {
    '2026-12-12': ('bellemene' and 'plainecafres', 'gouffre'),
    '2026-12-19': ('aigrettes', 'bellemene'), '2026-12-21': ('portstgilles', 'aquarium'), '2026-12-23': ('stella', 'souffleur'),
    '2026-12-24': ('hermitage', 'bassinboeuf'), '2026-12-25': ('grandetang', 'biberon'), '2026-12-26': ('laves', 'marelongue'),
    '2026-12-29': ('scout', 'iletbourse'), '2026-12-31': ('houssaye', 'hermitage'), '2027-01-02': ('bellecombe', 'langevin'),
    '2027-01-09': ('niagara', 'colosse'), '2027-01-16': ('portstleu', 'hermitage'), '2027-01-23': ('stpierre', 'mazeniene'),
    '2027-01-30': ('takamaka', 'houssaye'), '2027-02-06': ('grandcoude', 'stdenis'), '2027-02-13': ('wood', 'ptesel'),
    '2027-02-20': ('marchestpaul', 'rochesnoires'), '2027-02-27': ('hellbourg', 'stdenis'), '2027-03-06': ('grandechaloupe', 'lazaret'),
    '2027-03-13': ('dimitile', 'entredeux'), '2027-03-20': ('tunnels', 'frontstpierre'), '2027-03-27': ('rochemerv', 'chapelle'),
    '2027-04-03': ('maido', 'souffleur'), '2027-04-10': ('pitoneau', 'commerson'), '2027-04-17': ('colboeufs', 'plainepalmistes'),
    '2027-04-24': ('canalorangers', 'fleurorangers'), '2027-05-01': ('lebloc', 'thermes'), '2027-05-06': (None, None),
    '2027-05-22': ('niagara', 'bassinboeuf'), '2027-05-29': ('fenetre', 'gouffre'), '2027-06-05': ('ravineblanche', 'grandeanse'),
    '2027-06-12': ('bellecombe', 'plainecafres'), '2027-06-19': ('remparts', 'manapany'), '2027-06-26': ('canyonlangevin', 'frontstgilles'),
    '2027-07-03': ('portstgilles', 'plagestleu'), '2027-07-10': ('boisrouge', 'louisianne'), '2027-07-17': ('bellecombe', 'langevin'),
    '2027-07-24': ('pierrefonds', 'hermitage'), '2027-07-31': ('brule', 'museum'), '2027-08-07': ('maido', 'houssaye'),
    '2027-08-14': ('pontest', 'maido'), '2027-08-21': (None, 'hermitage'), '2027-08-28': ('hermitage', 'grandetang'),
}
P['grandbassin'] = (55.541, -21.199)
C['2026-12-12'] = ('grandbassin', 'gouffre')

wb = openpyxl.load_workbook(SRC, data_only=True)


def txt(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return v
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def link(cell):
    if cell.value is None:
        return None
    return {'nom': str(cell.value).replace('📍', '').strip(), 'url': cell.hyperlink.target if cell.hyperlink else None}


ws = wb['Saison']
sem = []
for r in range(5, ws.max_row + 1):
    d = ws.cell(r, 1).value
    if not isinstance(d, dt.datetime):
        continue
    key = d.date().isoformat()
    cs, cd = C.get(key, (None, None))
    sem.append({
        'date': key,
        'sam': txt(ws.cell(r, 2).value), 'samB': txt(ws.cell(r, 3).value),
        'dim': txt(ws.cell(r, 4).value), 'dimB': txt(ws.cell(r, 5).value),
        'ou': txt(ws.cell(r, 6).value), 'depart': txt(ws.cell(r, 7).value),
        'carteSam': link(ws.cell(r, 8)), 'carteDim': link(ws.cell(r, 9)),
        'budget': txt(ws.cell(r, 10).value), 'notes': txt(ws.cell(r, 12).value),
        'ptSam': P[cs] if cs else None, 'ptDim': P[cd] if cd else None,
        'photo': {
            'serie': txt(ws.cell(r, 13).value), 'statut': txt(ws.cell(r, 14).value), 'cours': txt(ws.cell(r, 15).value),
            'defi': txt(ws.cell(r, 16).value), 'lumiere': txt(ws.cell(r, 17).value), 'materiel': txt(ws.cell(r, 18).value),
            'progres': txt(ws.cell(r, 19).value), 'rapporter': txt(ws.cell(r, 20).value),
        },
    })


def table(name, ncols, linkcol):
    s = wb[name]
    head = [s.cell(1, c).value for c in range(1, ncols + 1)]
    out = []
    for r in range(2, s.max_row + 1):
        vals = [s.cell(r, c) for c in range(1, ncols + 1)]
        if not any(v.value for v in vals):
            continue
        row = {head[i]: txt(vals[i].value) for i in range(ncols) if i != linkcol - 1}
        lc = vals[linkcol - 1]
        row['url'] = lc.hyperlink.target if lc.hyperlink else None
        out.append(row)
    return out


maurice = []
m = wb['Maurice']
for r in range(2, m.max_row + 1):
    d = m.cell(r, 1).value
    if isinstance(d, dt.datetime):
        maurice.append({'date': d.date().isoformat(), 'prog': txt(m.cell(r, 2).value), 'planB': txt(m.cell(r, 3).value),
                        'ou': txt(m.cell(r, 4).value), 'budget': txt(m.cell(r, 5).value), 'notes': txt(m.cell(r, 7).value),
                        'defi': txt(m.cell(r, 8).value)})

data = {'semaines': sem, 'soirees': table('Soirées', 6, 4), 'adresses': table("Carnet d'adresses", 7, 7), 'maurice': maurice}
blob = json.dumps(data, ensure_ascii=False, default=str)
ver = hashlib.sha1(blob.encode()).hexdigest()[:8]
data['version'] = ver
data['maj'] = dt.date.today().isoformat()
OUT.write_text('window.SAISON=' + json.dumps(data, ensure_ascii=False, default=str) + ';\n', encoding='utf-8')
print('ok', len(sem), 'semaines,', len(data['soirees']), 'soirées,', len(data['adresses']), 'adresses, version', ver)
