"""Build data/bill.json: a typical Canadian household's monthly bill, repriced year by year.

Spending: Statistics Canada Survey of Household Spending, 2019, average expenditure per household
(table 11-10-0222-01). Prices: Consumer Price Index components (tables 18-10-0005-01 and 18-10-0004-01).
Each line = 2019 spending x (price index in year Y / price index in 2019).
"""
import json, os, re
os.chdir(os.path.join(os.path.dirname(__file__), '..'))

series = {}
for line in open('data/raw_bill.txt'):
    m = re.match(r'^([PN]\d+):\s*\[(\d{4})\]\s*([^|]+)\|\s*(.+)$', line.strip())
    if not m: continue
    key, y0, ann, tail = m.group(1), int(m.group(2)), m.group(3).split(), m.group(4).split()
    series[key] = dict(y0=y0, ann={y0 + i: float(v) for i, v in enumerate(ann)}, now=float(tail[-1]))

# (id, section, name, note, 2019 annual spending $, CPI series)
LINES = [
    ('groc', 'food', 'Groceries', 'Food from stores', 7536, 'P4'),
    ('rest', 'food', 'Eating out', 'Restaurants and takeout', 2775, 'P75'),
    ('rent', 'home', 'Rent', 'Average across all households, renters and owners', 4052, 'P81'),
    ('mort', 'home', 'Mortgage', 'Repriced with the mortgage interest cost index', 6350, 'P85'),
    ('ptax', 'home', 'Property tax', 'Property and school taxes', 2237, 'P87'),
    ('hins', 'home', 'Home insurance', 'Homeowners’ insurance premiums', 848, 'P88'),
    ('build', 'home', 'Repairs and building', 'Repriced with what it costs to build a house', 1051, 'P86'),
    ('furn', 'home', 'Furniture', '', 760, 'P118'),
    ('appl', 'home', 'Appliances', '', 582, 'P127'),
    ('elec', 'energy', 'Electricity', '', 1394, 'P92'),
    ('gasn', 'energy', 'Natural gas heating', '', 553, 'P94'),
    ('oil', 'energy', 'Heating oil and other fuel', '', 155, 'P95'),
    ('water', 'energy', 'Water and sewage', '', 433, 'P93'),
    ('gas', 'energy', 'Gasoline', 'Gas for all vehicles', 2422, 'P184'),
    ('car', 'move', 'Buying a vehicle', 'Purchase and leasing', 4899, 'P179'),
    ('cins', 'move', 'Car insurance', '', 1237, 'P189'),
    ('transit', 'move', 'Public transit', 'Bus, subway, commuter train', 300, 'P195'),
    ('care', 'move', 'Child care', 'Average across all households', 648, 'P102'),
    ('phone', 'move', 'Phone plans', 'Cell and landline', 1600, 'P99'),
    ('net', 'move', 'Internet', '', 728, 'P297'),
]
out = []
for id_, sec, name, note, amt, key in LINES:
    s = series[key]
    out.append(dict(id=id_, sec=sec, name=name, note=note, m19=round(amt / 12, 2), y0=s['y0'],
                    idx={y: v for y, v in s['ann'].items()}, now=s['now']))
house = {k: dict(y0=series[k]['y0'], idx=series[k]['ann'], now=series[k]['now']) for k in ('N1', 'N2', 'N3')}
bill = dict(base=2019, nowLabel='November 2026', cpi=dict(idx=series['P2']['ann'], now=series['P2']['now']), lines=out, house=house)
json.dump(bill, open('data/bill.json', 'w'), separators=(',', ':'))
tot = sum(l['m19'] for l in out)
now = sum(l['m19'] * l['now'] / l['idx'][2019] for l in out)
print(f'{len(out)} lines; 2019 bill ${tot:,.0f}/month -> now ${now:,.0f}/month ({now / tot - 1:+.1%}); CPI {series["P2"]["now"] / series["P2"]["ann"][2019] - 1:+.1%}')
