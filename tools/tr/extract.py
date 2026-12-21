"""Extract every tappable English word on the final-exam slides, with its box on the slide image.
Words come from the slide file's own text layer when there is one (exact), and OCR (tesseract) reads
the words inside pictures, plus everything on decks that exist only as images.
Output: out/<deck>.json = {"slides": [{"w": [[x0,y0,x1,y1, token, unit], ...], "u": ["unit text", ...]}]}
coordinates are 0..1000 of the slide image width/height; unit = index of the sentence/bullet the word belongs to."""
import json, re, subprocess, sys, os, html
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

SITE = '/home/claude/mktestwebsite/site'
SRC = '/home/claude/tr/src'
OUT = '/home/claude/tr/out'
FINAL = [2, 3, 6, 7, 9, 14]

def load(f, p):
    return json.loads(open(f, encoding='utf8').read()[len(p):].rstrip().rstrip(';'))

D = load(SITE + '/data.js', 'window.MKT_DATA = ')
S = load(SITE + '/sultan.js', 'window.MKT_SULTAN = ')
decks = []
for c in D['chapters']:
    if c['id'] in FINAL:
        pdf = {7: SRC + '/p7.pdf', 9: SRC + '/p9.pdf'}.get(c['id'])
        decks.append(('p%d' % c['id'], [s['img'] for s in c['slides']], pdf))
for c in S['decks']:
    if c['id'] in FINAL:
        decks.append(('ds%d' % c['id'], [s['img'] for s in c['slides']], SRC + '/ds%d.pdf' % c['id']))

def layer(pdf):
    """pdftotext -bbox-layout -> per page: list of (x0,y0,x1,y1,word,blockid) normalised 0..1"""
    x = subprocess.run(['pdftotext', '-bbox-layout', pdf, '-'], capture_output=True, text=True).stdout
    pages = []
    for pg in re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', x, re.S):
        W, H, body = float(pg[0]), float(pg[1]), pg[2]
        words, b = [], 0
        for blk in re.findall(r'<block [^>]*>(.*?)</block>', body, re.S):
            for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', blk):
                t = html.unescape(m.group(5))
                words.append((float(m.group(1)) / W, float(m.group(2)) / H, float(m.group(3)) / W, float(m.group(4)) / H, t, b))
            b += 1
        pages.append(words)
    return pages

def ocr(img):
    """tesseract on the slide image at 2x -> list of (x0,y0,x1,y1,word,parid,conf) normalised"""
    im = Image.open(img).convert('L')
    W, H = im.size
    big = im.resize((W * 2, H * 2), Image.LANCZOS)
    tmp = '/tmp/ocr_%d.png' % (abs(hash(img)) % 10**9)
    big.save(tmp)
    r = subprocess.run(['tesseract', tmp, 'stdout', '--psm', '11', 'tsv'], capture_output=True, text=True).stdout
    r3 = subprocess.run(['tesseract', tmp, 'stdout', '--psm', '3', 'tsv'], capture_output=True, text=True).stdout
    os.remove(tmp)
    out = []
    # psm 3 keeps paragraphs (good units); psm 11 finds scattered words psm 3 misses
    seen = []
    for which, tsv in (('3', r3), ('11', r)):
        for ln in tsv.splitlines()[1:]:
            p = ln.split('\t')
            if len(p) < 12 or not p[11].strip():
                continue
            conf = float(p[10])
            x, y, w, h = map(int, p[6:10])
            box = (x / (2 * W), y / (2 * H), (x + w) / (2 * W), (y + h) / (2 * H))
            if which == '11' and any(ov(box, s) > .3 for s in seen):
                continue
            pid = (which, p[2], p[3]) if which == '3' else ('11', p[2], p[4])
            out.append((*box, p[11].strip(), pid, conf))
            seen.append(box)
    return out

def ov(a, b):
    iw = min(a[2], b[2]) - max(a[0], b[0]); ih = min(a[3], b[3]) - max(a[1], b[1])
    if iw <= 0 or ih <= 0: return 0
    return iw * ih / max(1e-9, (a[2] - a[0]) * (a[3] - a[1]))

def build(deck):
    name, imgs, pdf = deck
    pages = layer(pdf) if pdf else None
    if pages: assert len(pages) == len(imgs), (name, len(pages), len(imgs))
    slides = []
    for k, img in enumerate(imgs):
        words, units, umap = [], [], {}
        def unit(key):
            if key not in umap: umap[key] = len(units); units.append([])
            return umap[key]
        tl = pages[k] if pages else []
        for (x0, y0, x1, y1, t, b) in tl:
            if not re.search(r'[A-Za-z]', t):
                units[unit(('t', b))].append(t) if ('t', b) in umap else None
                continue
            u = unit(('t', b)); units[u].append(t)
            words.append([x0, y0, x1, y1, t, u])
        tlboxes = [w[:4] for w in tl]
        for (x0, y0, x1, y1, t, pid, conf) in ocr(SITE + '/' + img):
            box = (x0, y0, x1, y1)
            if any(ov(box, b) > .3 or ov(b, box) > .3 for b in tlboxes):
                continue
            if conf < (60 if pages else 55) or not re.search(r'[A-Za-z]{2}', t):
                continue
            u = unit(('o',) + pid); units[u].append(t)
            words.append([x0, y0, x1, y1, t, u, 'o'])
        slides.append({'w': [[round(v * 1000) for v in w[:4]] + w[4:] for w in words],
                       'u': [re.sub(r'\s+', ' ', ' '.join(u)).strip() for u in units]})
    json.dump({'slides': slides}, open(f'{OUT}/{name}.json', 'w'), ensure_ascii=False)
    return name, len(slides), sum(len(s['w']) for s in slides), sum(1 for s in slides for w in s['w'] if len(w) > 6)

with ThreadPoolExecutor(2) as ex:
    for r in ex.map(build, decks):
        print(*r, flush=True)
