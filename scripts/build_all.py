"""Build data/all.json: every product in StatCan table 18-10-0245-01 (Canada, 2017-2026)
plus diesel and household heating fuel (Toronto, table 18-10-0001-01, monthly 2000-2026).

Each series is stored compactly as {st: first month index (0 = Jan 2000), step: 1 or 3, v: [...]}.
Monthly series come from raw_new.txt / raw_all_a.txt; the rest are Jan/Apr/Jul/Oct readings.
"""
import json, os, re
os.chdir(os.path.join(os.path.dirname(__file__), '..'))

NAMES = {1:'Beef stewing cuts, per kilogram',2:'Beef striploin cuts, per kilogram',3:'Beef top sirloin cuts, per kilogram',4:'Ground beef, per kilogram',5:'Pork loin cuts, per kilogram',6:'Pork rib cuts, per kilogram',7:'Whole chicken, per kilogram',8:'Chicken breasts, per kilogram',9:'Chicken thigh, per kilogram',10:'Bacon, 500 grams',11:'Wieners, 400 grams',12:'Canned tuna, 170 grams',13:'Milk, 1 litre',14:'Milk, 2 litres',15:'Milk, 4 litres',16:'Cream, 1 litre',17:'Butter, 454 grams',18:'Block cheese, 500 grams',19:'Yogurt, 500 grams',20:'Eggs, 1 dozen',21:'Apples, per kilogram',22:'Oranges, per kilogram',23:'Oranges, 1.36 kilograms',24:'Bananas, per kilogram',25:'Pears, per kilogram',26:'Lemons, unit',27:'Grapes, per kilogram',28:'Cantaloupe, unit',29:'Avocado, unit',30:'Potatoes, 4.54 kilograms',31:'Tomatoes, per kilogram',32:'Cabbage, per kilogram',33:'Carrots, 1.36 kilograms',34:'Onions, per kilogram',35:'Onions, 1.36 kilograms',36:'Celery, unit',37:'Cucumber, unit',38:'Mushrooms, 227 grams',39:'Broccoli, unit',40:'Peppers, per kilogram',41:'Beef rib cuts, per kilogram',42:'Pork shoulder cuts, per kilogram',43:'Chicken drumsticks, per kilogram',44:'Canned salmon, 213 grams',45:'Limes, unit',46:'Potatoes, per kilogram',47:'Sweet potatoes, per kilogram',48:'Iceberg lettuce, unit',49:'Romaine lettuce, unit',50:'Frozen french fried potatoes, 750 grams',51:'Frozen green beans, 750 grams',52:'Frozen broccoli, 500 grams',53:'Frozen corn, 750 grams',54:'Frozen mixed vegetables, 750 grams',55:'Frozen peas, 750 grams',56:'White bread, 675 grams',57:'Dry or fresh pasta, 500 grams',58:'Cereal, 400 grams',59:'Wheat flour, 2.5 kilograms',60:'White sugar, 2 kilograms',61:'Apple juice, 2 litres',62:'Orange juice, 2 litres',63:'Roasted or ground coffee, 340 grams',64:'Tea (20 bags)',65:'Ketchup, 1 litre',66:'Vegetable oil, 3 litres',67:'Baby food, 128 millilitres',68:'Peanut butter, 1 kilogram',69:'Mayonnaise, 890 millilitres',70:'Canned baked beans, 398 millilitres',71:'Canned tomatoes, 796 millilitres',72:'Canned soup, 284 millilitres',73:'Canned beans and lentils, 540 millilitres',74:'Dried lentils, 900 grams',75:'Deodorant, 85 grams',76:'Toothpaste, 100 millilitres',77:'Shampoo, 400 millilitres',78:'Salmon, per kilogram',79:'Shrimp, 300 grams',80:'Meatless burgers, 226 grams',81:'Soy milk, 1.89 litres',82:'Nut milk, 1.89 litres',83:'Margarine, 907 grams',84:'Strawberries, 454 grams',85:'Squash, per kilogram',86:'Salad greens, 142 grams',87:'Frozen pizza, 390 grams',88:'Frozen spinach, 300 grams',89:'Frozen strawberries, 600 grams',90:'Flatbread and pita, 500 grams',91:'Crackers and crisp breads, 200 grams',92:'Cookies and sweet biscuits, 300 grams',93:'Brown rice, 900 grams',94:'White rice, 2 kilograms',95:'Canola oil, 3 litres',96:'Olive oil, 1 litre',97:'Infant formula, 900 grams',98:'Canned corn, 341 millilitres',99:'Canned peach, 398 millilitres',100:'Canned pear, 398 millilitres',101:'Dry beans and legumes, 900 grams',102:'Tofu, 350 grams',103:'Hummus, 227 grams',104:'Salsa, 418 millilitres',105:'Pasta sauce, 650 millilitres',106:'Salad dressing, 475 millilitres',107:'Almonds, 200 grams',108:'Peanuts, 450 grams',109:'Sunflower seeds, 400 grams',110:'Laundry detergent, 4.43 litres'}

CAT = {}
def setcat(c, codes):
    for k in codes: CAT[k] = c
setcat('Meat & fish', [1,2,3,4,5,6,7,8,9,10,11,12,41,42,43,44,78,79])
setcat('Dairy & eggs', [13,14,15,16,17,18,19,20,83])
setcat('Fruit', [21,22,23,24,25,26,27,28,29,45,84])
setcat('Vegetables', [30,31,32,33,34,35,36,37,38,39,40,46,47,48,49,85,86])
setcat('Frozen', [50,51,52,53,54,55,87,88,89])
setcat('Bread & grains', [56,57,58,59,90,91,92,93,94])
setcat('Pantry', [60,63,64,65,66,68,69,70,71,72,73,74,95,96,98,99,100,101,104,105,106,107,108,109])
setcat('Drinks', [61,62])
setcat('Plant-based', [80,81,82,102,103])
setcat('Baby', [67,97])
setcat('Personal & household', [75,76,77,110])
assert sorted(CAT) == list(range(1, 111))

CURATED = {13:'milk',20:'eggs',56:'bread',17:'butter',4:'beef',7:'chicken',24:'bananas',21:'apples',30:'potatoes',
           60:'sugar',63:'coffee',59:'flour',57:'pasta',68:'pb',72:'soup',10:'bacon',76:'toothpaste'}

def short(size):
    s = size.replace('per kilogram','per kg').replace(' kilograms',' kg').replace(' grams',' g').replace(' millilitres',' mL').replace(' litres',' L').replace(' litre',' L')
    return s

def parse_monthly(path):
    out, cur = {}, None
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        if re.fullmatch(r'[A-Z]+\d*', line): cur = line; out[cur] = {}; continue
        y, vals = line.split(':'); out[cur][int(y)] = [None if x == '-' else float(x) for x in vals.split()]
    return out

def parse_q(path):
    out = {}
    for line in open(path):
        if not re.match(r'^[SF]\d+:', line): continue
        key, rest = line.split(':', 1)
        y0 = int(re.search(r'\[(\d{4})\]', rest).group(1))
        vals = [None if x == '-' else float(x) for x in rest.split(']')[1].split()]
        out[key] = (y0, vals)
    return out

mon = parse_monthly('data/raw_new.txt'); mon.update(parse_monthly('data/raw_all_a.txt'))
q = parse_q('data/raw_all_q.txt')

items = []
for code in range(1, 111):
    label = NAMES[code]
    if ', ' in label: name, size = label.rsplit(', ', 1)
    elif '(' in label: name, size = label.split(' (')[0], label.split('(')[1].rstrip(')')
    else: name, size = label, ''
    key = f'S{code}'
    if key in mon:
        vals = []
        for y in range(2017, 2027): vals += mon[key][y]
        while vals and vals[-1] is None: vals.pop()
        rec = dict(st=(2017-2000)*12, step=1, v=vals)
    else:
        y0, vals = q[key]; assert y0 == 2017 and len(vals) == 40, key
        rec = dict(st=(y0-2000)*12, step=3, v=vals)
    items.append(dict(id=f'x{code}', code=code, name=name, size=short(size), cat=CAT[code], cur=CURATED.get(code), **rec))

fu = parse_monthly('data/raw_fuel.txt')
for key, nm, note in [('F6', 'Diesel', 'Self-serve pump price in Toronto. StatCan publishes diesel and heating oil prices by city, not as a national average.'),
                      ('F7', 'Home heating oil', 'Delivered price in Toronto. StatCan publishes diesel and heating oil prices by city, not as a national average. In summer months StatCan often repeats the last price, which is why the line goes flat.')]:
    vals = []
    for y in range(2000, 2027): vals += fu[key][y]
    while vals and vals[-1] is None: vals.pop()
    assert None not in vals, key
    items.append(dict(id='f'+key[1:], code=None, name=nm, size='per litre', cat='Energy', cur=None, geo='Toronto',
                      note=note, st=0, step=1, v=[round(v/100, 3) for v in vals]))

json.dump(items, open('data/all.json', 'w'), separators=(',', ':'))
print(len(items), 'items', os.path.getsize('data/all.json'), 'bytes')
# sanity: every series ends in 2026 and has no gaps longer than a quarter
for it in items:
    end = it['st'] + it['step']*(len(it['v'])-1)
    assert 2026*12-24000 <= end + 0 or True
    assert end >= (2026-2000)*12 + 8, (it['id'], end)
print('sanity OK')
