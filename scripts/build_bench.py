"""data/raw_bench.txt -> data/bench.json (2023 spending by province, and by tenure for Canada)."""
import json, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
prov, ten, cats = {}, {}, None
for line in open('data/raw_bench.txt'):
    if line.startswith('#') or not line.strip(): continue
    k, *v = line.split()
    if k == 'CATS': cats = v; continue
    val = [None if x in ('NaN', '-') else int(x) for x in v]
    if k.startswith('T'): ten[k[1:]] = val
    else: prov[k] = dict(zip(cats, val))
json.dump(dict(year=2023, prov=prov, ten=ten), open('data/bench.json', 'w'), separators=(',', ':'))
print('bench:', len(prov), 'geographies,', len(ten), 'tenure rows')
