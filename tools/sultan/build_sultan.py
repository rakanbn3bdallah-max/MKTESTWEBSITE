import json, zipfile, re, shutil, os, sys
from lxml import etree
SRC = '/home/claude/work/src'; SITE = '/home/claude/mktestwebsite/site'
TITLES = {1: 'What Is Marketing?', 2: 'Market Segmentation and Strategic Targeting', 3: 'Consumer Motivation and Personality',
          4: 'Consumer Perception and Positioning', 5: 'Consumer Learning', 6: 'Consumer Attitude Formation and Change',
          7: 'Consumer Persuasion', 9: 'Reference Groups and Opinion Leaders', 14: 'Consumer Decision-Making and Diffusion of Innovations'}
P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'; R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
def hidden(f):
    z = zipfile.ZipFile(f); pres = etree.fromstring(z.read('ppt/presentation.xml'))
    rm = {r.get('Id'): r.get('Target') for r in etree.fromstring(z.read('ppt/_rels/presentation.xml.rels'))}
    return {i for i, s in enumerate(pres.find(P + 'sldIdLst'), 1) if b'show="0"' in z.read('ppt/' + rm[s.get(R + 'id')])[:600]}
def yt(u):
    m = re.search(r'(?:youtube\.com/(?:embed/|watch\?v=)|youtu\.be/)([\w-]{11})', u); return m.group(1) if m else None
decks = []
for cid in sorted(TITLES):
    f = f'{SRC}/ch{cid}.pptx'; hid = hidden(f)
    txt = json.load(open(f'{SRC}/ch{cid}.json')); lk = json.load(open(f'{SRC}/ch{cid}.links.json'))
    visible = [n for n in range(1, len(txt) + 1) if n not in hid]
    os.makedirs(f'{SITE}/sultan/ch{cid}', exist_ok=True)
    for old in os.listdir(f'{SITE}/sultan/ch{cid}'): os.remove(f'{SITE}/sultan/ch{cid}/{old}')
    slides = []
    imgs = sorted(os.listdir(f'{SRC}/img/ch{cid}'))
    assert len(imgs) == len(visible), (cid, len(imgs), len(visible))
    for k, n in enumerate(visible, 1):
        shutil.copy(f'{SRC}/img/ch{cid}/{imgs[k-1]}', f'{SITE}/sultan/ch{cid}/{k:02d}.jpg')
        lines = [re.sub(r'\s+', ' ', l).strip() for l in txt[n-1]['lines']]
        lines = [l for l in lines if l and not re.fullmatch(r'\d{1,3}', l)]  # drop slide-number placeholders
        title = next((l for l in lines if len(l) > 3 and not re.fullmatch(r'[\d\s·./|-]+', l)), f'Slide {k}')
        links = []
        for l in lk[n-1]['links']:
            y = yt(l['url'])
            d = {'url': f'https://www.youtube.com/watch?v={y}' if y else l['url'], 'kind': 'video' if y else 'link', 'box': l['box']}
            if y: d['yt'] = y
            t = (l.get('text') or '').strip()
            if t and l['kind'] == 'link' and len(t) < 70 and not re.fullmatch(r'click here', t, re.I): d['label'] = t
            links.append(d)
        s = {'img': f'sultan/ch{cid}/{k:02d}.jpg', 'title': title[:140], 'text': ' '.join(lines)}
        merged = {}
        for d in links:  # one clickable area per address: union of its boxes
            m = merged.get(d['url'])
            if not m: merged[d['url']] = d; continue
            if m['box'] and d['box']:
                a, b = m['box'], d['box']; x0, y0 = min(a[0], b[0]), min(a[1], b[1])
                x1, y1 = max(a[0] + a[2], b[0] + b[2]), max(a[1] + a[3], b[1] + b[3])
                m['box'] = [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
            if 'label' in d and 'label' not in m: m['label'] = d['label']
        links = list(merged.values())
        if links: s['links'] = links
        slides.append(s)
    decks.append({'id': cid, 'title': TITLES[cid], 'slides': slides})
open(f'{SITE}/sultan.js', 'w', encoding='utf8').write('window.MKT_SULTAN = ' + json.dumps({'decks': decks}, ensure_ascii=False, separators=(',', ':')) + ';\n')
for d in decks:
    print(d['id'], len(d['slides']), 'slides', sum(len(s.get('links', [])) for s in d['slides']), 'links', d['slides'][1]['title'][:50])
