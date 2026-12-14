"""Turn the StatCan extracts into data.json for the page."""
import json, re, os, statistics as st
os.chdir(os.path.join(os.path.dirname(__file__), '..'))

def parse(path):
    out, cur = {}, None
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if re.fullmatch(r'[A-Z]+\d*', line):
            cur = line; out[cur] = {}; continue
        y, vals = line.split(':')
        v = [None if x == '-' else float(x) for x in vals.split()]
        assert len(v) == 12, (cur, y, len(v))
        out[cur][int(y)] = v
    return out

old = parse('data/raw_old.txt'); new = parse('data/raw_new.txt')

START, END = (2000, 1), (2026, 11)
def months():
    y, m = START
    while (y, m) <= END:
        yield y, m
        m += 1
        if m == 13: y, m = y + 1, 1
MONTHS = list(months())

def series(oldkey, newkey, scale=1.0, cut=2017):
    s = []
    for y, m in MONTHS:
        v = None
        if y < cut and oldkey:
            v = old[oldkey].get(y, [None]*12)[m-1]
            if v is not None: v = round(v * scale, 3)
        elif y >= cut and newkey:
            v = new[newkey].get(y, [None]*12)[m-1]
        s.append(v)
    return s

P = [
 # id, name, size, old, new, scale, note
 ('milk','Milk','1 litre','S14','S13',1,'2000–2016: partly skimmed milk, 1 L. From 2017: milk, 1 L (StatCan\'s newer table).'),
 ('eggs','Eggs','1 dozen','S18','S20',1,''),
 ('bread','White bread','675 g loaf','S19','S56',1,'Before 2017 StatCan listed this as "Bread, 675 grams".'),
 ('butter','Butter','454 g','S15','S17',1,''),
 ('beef','Ground beef','per kg','S6','S4',1,''),
 ('chicken','Whole chicken','per kg','S9','S7',1,'Before 2017: "Chicken, 1 kilogram".'),
 ('bananas','Bananas','per kg','S25','S24',1,''),
 ('apples','Apples','per kg','S24','S21',1,'Apples swing every fall with the harvest.'),
 ('potatoes','Potatoes','4.54 kg bag','S35','S30',1,'Seasonal: new crop each fall pulls the price down.'),
 ('sugar','White sugar','2 kg','S41','S60',1,''),
 ('coffee','Ground coffee','340 g','S42','S63',340/300,'Before 2017 StatCan priced a 300 g size; we scaled those prices to 340 g so the line is comparable.'),
 ('flour','Flour','2.5 kg','S22','S59',1,''),
 ('pasta','Pasta','500 g','S21','S57',1,'Before 2017: macaroni, 500 g.'),
 ('pb','Peanut butter','1 kg','S48','S68',2,'Before 2017 StatCan priced a 500 g jar; we doubled it to match today\'s 1 kg jar.'),
 ('soup','Canned soup','284 mL','S46','S72',1,''),
 ('bacon','Bacon','500 g','S10','S10',1,''),
 ('toothpaste','Toothpaste','100 mL','S58','S76',1,''),
]
products = []
for pid, name, size, o, n, sc, note in P:
    pub = series(o, n, sc)                      # as published (old table before 2017)
    old17 = st.mean(x*sc for x in old[o][2017])
    new17 = st.mean(new[n][2017])
    link = new17 / old17                        # level gap between the two surveys in 2017
    s = [round(v*link, 3) if (v is not None and ym[0] < 2017) else v
         for v, ym in zip(pub, MONTHS)]
    pub_old = [v for v, ym in zip(pub, MONTHS) if ym[0] < 2017]
    products.append(dict(id=pid, name=name, size=size, note=note, s=s,
                         link=round(link, 4), pub=pub_old))

gas = []
for y, m in MONTHS:
    v = new['GAS'].get(y, [None]*12)[m-1]
    gas.append(round(v/100, 3) if v is not None else None)
products.append(dict(id='gas', name='Gasoline', size='per litre',
    note='Regular unleaded, self-serve, Canada average. StatCan\'s national average starts in 2006.', s=gas))

cpi = [new['CPI'].get(y, [None]*12)[m-1] for y, m in MONTHS]

# CPI components (18-10-0004-01): Nov 2025, Nov 2026, and the 12 months of 2000
comp_raw = {
 'All items': ('S2', 165.4, 169.3, [93.5,94.1,94.8,94.5,94.9,95.5,95.8,95.7,96.1,96.3,96.6,96.7]),
 'Groceries (food from stores)': ('S4', 197.4, 200.3, [91.7,91.4,91.9,92.1,93.0,93.8,94.4,93.9,92.8,92.5,93.6,95.2]),
 'Restaurants': ('S75', 203.7, 209.4, [93.1,93.2,93.4,93.6,93.6,93.9,94.0,94.4,94.5,94.6,94.7,94.9]),
 'Beef': ('S7', 310.2, 326.1, [78.9,80.7,81.1,83.4,83.6,84.3,85.3,85.8,85.9,85.0,84.7,86.9]),
 'Fresh fruit': ('S40', 163.7, 172.3, [85.4,83.4,81.2,81.5,84.5,88.0,90.1,89.0,85.2,84.2,86.5,92.2]),
 'Fresh vegetables': ('S50', 192.1, 197.9, [84.9,78.7,81.6,83.3,88.7,92.1,93.7,86.3,77.0,76.8,83.1,97.1]),
 'Coffee': ('S66', 214.6, 212.2, [109.0,110.5,110.4,108.9,109.6,109.2,108.7,108.8,107.4,107.3,106.1,106.9]),
 'Shelter': ('S79', 189.6, 192.3, [93.7,94.4,94.5,94.5,94.7,95.0,95.5,95.7,96.3,97.2,97.7,98.1]),
 'Rent': ('S81', 166.4, 168.7, [96.0,96.1,96.2,96.3,96.4,96.5,96.6,96.7,96.8,96.9,97.1,97.2]),
 'Mortgage interest': ('S85', 183.8, 184.0, [97.2,97.7,98.2,98.7,99.2,99.8,100.4,100.9,101.3,101.8,102.2,102.6]),
 'Electricity': ('S92', 174.9, 180.9, [90.9,90.9,90.9,91.0,91.0,91.0,91.0,91.3,91.9,91.9,92.0,92.0]),
 'Natural gas': ('S94', 126.7, 129.8, [85.1,84.2,84.5,82.8,85.0,88.7,95.8,96.1,96.1,106.5,112.4,113.0]),
 'Gasoline': ('S184', 203.0, 225.6, [93.3,96.2,104.7,98.8,100.7,107.1,106.7,103.0,109.1,108.3,109.2,104.8]),
 'Car insurance': ('S189', 234.6, 244.6, [88.5,88.5,88.6,88.7,88.3,88.3,88.3,88.3,88.3,89.6,89.6,89.5]),
 'New & used vehicles': ('S180', 130.5, 132.5, [101.6,101.6,101.6,100.6,100.7,100.8,98.4,98.4,98.4,98.4,102.9,102.9]),
 'Clothing & footwear': ('S139', 95.0, 97.6, [99.2,100.2,101.2,100.0,99.5,99.5,99.5,100.2,102.1,102.3,100.3,100.0]),
 'Health & personal care': ('S201', 156.1, 158.7, [96.1,96.2,96.1,96.5,97.0,96.9,97.0,97.4,97.3,97.7,97.8,97.7]),
 'Tuition': ('S249', 197.9, 202.6, [92.2,92.2,92.2,92.2,92.2,92.2,92.2,92.2,95.1,95.1,95.1,95.1]),
 'Child care': ('S102', 120.2, 116.4, [103.2,100.6,100.6,101.2,101.2,101.2,101.2,101.2,98.4,98.3,98.3,98.3]),
 'Alcohol, tobacco & cannabis': ('S256', 201.1, 204.8, [77.8,78.0,78.2,78.4,78.9,79.2,79.3,79.3,79.6,79.4,79.8,80.1]),
 'Cell phone plans': ('S368', 50.7, 48.5, None),
}
components = []
for name, (code, a, b, y2000) in comp_raw.items():
    d = dict(name=name, yoy=round((b/a-1)*100, 1))
    if y2000:
        d['since2000'] = round((b/st.mean(y2000)-1)*100, 0)
    components.append(d)

wages = {2000:16.66,2001:17.22,2002:17.66,2003:18.05,2004:18.50,2005:19.09,2006:20.16,2007:20.99,
 2008:21.85,2009:22.63,2010:23.09,2011:23.60,2012:24.21,2013:24.75,2014:25.18,2015:25.87,2016:26.40,
 2017:26.81,2018:27.56,2019:28.32,2020:30.04,2021:30.69,2022:31.97,2023:33.56,2024:35.20,2025:36.40}

data = dict(start='2000-01', months=len(MONTHS), products=products, cpi=cpi,
            components=components, wages=wages,
            latest=dict(cpi='2026-11', prices='2026-10', gas='2026-11'))
json.dump(data, open('data/data.json','w'), separators=(',',':'))

# --- quick checks printed for review
def ann(s, y):
    v = [x for (yy, m), x in zip(MONTHS, s) if yy == y and x is not None]
    return round(st.mean(v), 2) if v else None
for p in products:
    a0 = ann(p['s'], 2000) or ann(p['s'], 2006)
    last = [x for x in p['s'] if x is not None][-1]
    print(f"{p['id']:11s} link={p.get('link')} 2000avg={a0}  2016={ann(p['s'],2016)}  2017={ann(p['s'],2017)}  2025={ann(p['s'],2025)}  latest={last}  chg={round((last/a0-1)*100) if a0 else None}%")
print('CPI Nov26/Nov25', round((169.3/165.4-1)*100,2), ' Oct26/Oct25', round((170.4/165.3-1)*100,2))
print('CPI since Jan2000', round((169.3/93.5-1)*100,1), ' since Jan2021', round((169.3/138.2-1)*100,1))
for c in components: print(c)
print(len(json.dumps(data)), 'bytes')
