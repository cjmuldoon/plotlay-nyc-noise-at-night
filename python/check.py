"""Works out the figures of New York noise at night again from the year's reports, without Plotlay.

    python3 python/check.py noise_reports_2025.csv.gz

The file is in https://github.com/cjmuldoon/plotlay-nyc-noise (data/reports, 9.7 MB): every noise request made to 311 in 2025
after cleaning, with the date, the hour, the kind of noise and the position. It needs only Python 3.
data/hexagons.csv holds the outline of each hexagon."""
import collections, csv, gzip, json, os, sys

here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
hexes = {r['hexagon']: [tuple(map(float, p.split(' '))) for p in r['outline_lat_lng'].split(';')] for r in csv.DictReader(open(os.path.join(here, 'hexagons.csv')))}
box = {k: (min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q)) for k, q in hexes.items()}
grid = collections.defaultdict(list)
for k, b in box.items():
    for i in range(int(b[0] * 50), int(b[1] * 50) + 1):
        for j in range(int(-b[3] * 50), int(-b[2] * 50) + 1): grid[i, j].append(k)


def inside(la, ln, q):
    r = False
    for a, b in zip(q, q[-1:] + q[:-1]):
        if (a[0] > la) != (b[0] > la) and ln < (b[1] - a[1]) * (la - a[0]) / (b[0] - a[0]) + a[1]: r = not r
    return r


def hexagon(la, ln):
    for k in grid[int(la * 50), int(-ln * 50)]:
        b = box[k]
        if b[0] <= la <= b[1] and b[2] <= ln <= b[3] and inside(la, ln, hexes[k]): return k


city, area, kinds, days, anyhour = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), set()
opener = gzip.open if sys.argv[1].endswith('.gz') else open
for r in csv.DictReader(opener(sys.argv[1], 'rt')):
    how, w = r['how'][:6], float(r['per_week']); city[how] += w
    if how[:3] != 'Sat': continue
    k = hexagon(float(r['lat']), float(r['lng'])); area[how, k] += w; heli = 'Helicopter' in r['type'] or 'Helicopter' in r['descriptor']; music = 'Music' in r['descriptor'] or 'Party' in r['descriptor']
    kinds[how, k]['all'] += 1; kinds[how, k]['helicopter'] += heli; kinds[how, k]['music or party'] += music
    if k == 'H-4_8' and heli: anyhour.add(r['date'])
    if k == 'H-4_8' and how == 'Sat 20': days[r['date']]['all'] += 1; days[r['date']]['helicopter'] += heli

print('The city, reports an hour:', ', '.join(f'{h} {city[h]:.1f}' for h in ('Sat 20', 'Sat 21', 'Sat 22', 'Sat 23')), '| busiest hour of the week:', max(city, key=city.get))
for h in ('Sat 20', 'Sat 21', 'Sat 22', 'Sat 23'): print(f'{h}, the most:', ', '.join(f'{k} {v:.2f}' for (_, k), v in sorted(((x, v) for x, v in area.items() if x[0] == h), key=lambda x: -x[1])[:4]))
c = kinds['Sat 20', 'H-4_8']; print(f"By Columbus Circle (H-4_8) at 8 pm: {c['helicopter']} of {c['all']} reports about helicopters, {100 * c['helicopter'] / c['all']:.1f}%")
print('Saturdays with a helicopter report there at 8 pm:', sum(d['helicopter'] > 0 for d in days.values()), 'of 52; at any hour:', len(anyhour), 'of 52; the most in one evening:', max(d['helicopter'] for d in days.values()))
print('Saturdays with one noise report or none there at 8 pm:', 52 - sum(d['all'] > 1 for d in days.values()), 'of 52')
three = sorted((d['all'] for d in days.values()), reverse=True)[:3]; print(f"Without its three busiest Saturdays: {(c['all'] - sum(three)) / 49:.2f} an hour there")
c = kinds['Sat 23', 'H-1_1']; print(f"Lower East Side (H-1_1) at 11 pm: {c['music or party']} of {c['all']} about loud music or parties, {100 * c['music or party'] / c['all']:.1f}%")
