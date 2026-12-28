import json, re, os, sys, datetime
T = 'title summary bring might cost cost_note time time_note office office_detail office_note'.split()
bad = 0
def no(s, m):
    global bad; bad = 1; print(f'{s}: {m}')
nums = lambda s: sorted(re.sub(r'\D', '', x) for x in re.findall(r'\d+(?:[.,\u00a0\u202f ]\d+)*', s))
listed = [l.strip() for l in open('index.txt', encoding='utf-8') if l.strip()]
if len(listed) != len(set(listed)): no('index.txt', 'a name is listed twice')
for f in os.listdir('guides'):
    if f.endswith('.json') and f[:-5] not in listed: no(f, 'not listed in index.txt')
for s in listed:
    try: g = json.load(open(f'guides/{s}.json', encoding='utf-8'))
    except Exception as e: no(s, e); continue
    if g.get('slug') != s or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s): no(s, 'slug')
    for k in 'slug cc country region city category url checked_on'.split():
        if not isinstance(g.get(k), str): no(s, f'{k} missing')
    if not re.fullmatch('[A-Z]{2}', g.get('cc', '')): no(s, 'cc')
    if not re.match(r'https?://\S+$', g.get('url', '')): no(s, 'url')
    if g.get('confirmed') is not True: no(s, 'confirmed must be true; otherwise the draft belongs in held/')
    try: datetime.date.fromisoformat(g['checked_on'])
    except Exception: no(s, 'checked_on')
    for l in ('en', 'fr', 'es'):
        x = g.get(l, {})
        for k in T:
            v = x.get(k); li = k in ('bring', 'might')
            if not isinstance(v, list if li else str): no(s, f'{l} {k} missing'); continue
            for y in (v if li else [v]):
                if len(y) > 700 or re.search(r'[<>{}]', y) or (li and (not y.strip() or '\n' in y)): no(s, f'{l} {k} text')
            if li and len(v) != len(g['en'][k]): no(s, f'{l} {k} line count')
            if k in ('title', 'summary', 'cost', 'time', 'office') and not v.strip(): no(s, f'{l} {k} empty')
        if nums(x.get('cost', '')) != nums(g['en']['cost']): no(s, f'{l} cost numbers differ from English')
print('FIX THE ABOVE' if bad else 'OK'); sys.exit(bad)
