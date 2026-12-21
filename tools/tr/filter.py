import json, glob, re, collections, sys
sys.path.insert(0, '/home/claude/tr'); from norm import key
from spellchecker import SpellChecker
from wordfreq import zipf_frequency as zf
SP = SpellChecker()
ALLOW = set('cognitions experiencers strivers claritas alrajhi cr-v tempur-pedic avtovaz buyagain giftcards customerservice riyad'.split())
SITE = '/home/claude/mktestwebsite/site'
L = lambda f, p: json.loads(open(f, encoding='utf8').read()[len(p):].rstrip().rstrip(';'))
D = L(SITE + '/data.js', 'window.MKT_DATA = '); S = L(SITE + '/sultan.js', 'window.MKT_SULTAN = ')
vocab = set()
for c in D['chapters'] + S['decks']:
    for s in c['slides']:
        for t in (s.get('text') or '').split():
            if key(t): vocab.add(key(t))
decks = {f.split('/')[-1][:-5]: json.load(open(f)) for f in sorted(glob.glob('out/*.json'))}
for d in decks.values():
    for s in d['slides']:
        for w in s['w']:
            if len(w) == 6 and key(w[4]): vocab.add(key(w[4]))
def real(k):
    parts = [p for p in re.split(r"[-/']", k) if p]
    return parts and all(len(p) >= 2 and (p in SP or zf(p, 'en') >= 2.5) for p in parts) and len(k) >= 3
keys = collections.Counter(); units = collections.Counter(); dropped = collections.Counter()
final = {}
for name, d in decks.items():
    out = []
    for s in d['slides']:
        keep = []
        ws = []
        for w in s['w']:   # split joined tokens (action—it, ar/en, a_ad) into words with proportional boxes
            parts = [x for x in re.split(r'([—–_/…]+)', w[4])]
            if len(parts) == 1: ws.append(w); continue
            n = len(w[4]); x = w[0]; wd = w[2] - w[0]
            for pt in parts:
                x2 = x + wd * len(pt) / n
                if not re.fullmatch(r'[—–_/…]+', pt) and pt: ws.append([round(x), w[1], round(x2), w[3], pt, w[5]] + w[6:])
                x = x2
        for w in ws:
            k = key(w[4])
            if not k: continue
            if len(w) > 6 and not (k in vocab or real(k) or k in ALLOW):
                dropped[k] += 1; continue
            keep.append(w[:6])
        # rebuild sentence units from kept words, in reading order of each unit
        umap, utext = {}, []
        for w in keep:
            if w[5] not in umap: umap[w[5]] = len(utext); utext.append([])
            utext[umap[w[5]]].append(w[4]); w[5] = umap[w[5]]
        utext = [re.sub(r'\s+', ' ', ' '.join(u)).strip() for u in utext]
        for w in keep: keys[key(w[4])] += 1
        for u in utext: units[u] += 1
        out.append({'w': keep, 'u': utext})
    final[name] = out
json.dump(final, open('final_words.json', 'w'), ensure_ascii=False)
json.dump(sorted(keys, key=lambda k: (-keys[k], k)), open('keys.json', 'w'), ensure_ascii=False)
json.dump(sorted(units), open('units.json', 'w'), ensure_ascii=False)
print('word boxes', sum(keys.values()), 'unique words', len(keys), 'unique sentences', len(units), 'sentence chars', sum(len(u) for u in units), 'dropped', len(dropped), sum(dropped.values()))
print('dropped sample:', ' '.join(list(dropped)[:80]))
