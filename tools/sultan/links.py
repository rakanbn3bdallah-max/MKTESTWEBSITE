import sys, json, zipfile, re
from lxml import etree
NS = {'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
R = '{%s}' % NS['r']
z = zipfile.ZipFile(sys.argv[1])
pres = etree.fromstring(z.read('ppt/presentation.xml'))
sz = pres.find('p:sldSz', NS); W, H = int(sz.get('cx')), int(sz.get('cy'))
prels = etree.fromstring(z.read('ppt/_rels/presentation.xml.rels'))
rmap = {r.get('Id'): r.get('Target') for r in prels}
order = [rmap[s.get(R+'id')] for s in pres.find('p:sldIdLst', NS)]
out = []
for n, tgt in enumerate(order, 1):
    path = 'ppt/' + tgt
    x = etree.fromstring(z.read(path))
    relp = path.replace('slides/', 'slides/_rels/') + '.rels'
    rels = {}
    if relp in z.namelist():
        for r in etree.fromstring(z.read(relp)): rels[r.get('Id')] = (r.get('Target'), r.get('Type').rsplit('/',1)[-1], r.get('TargetMode'))
    links = []
    for el in x.iter('{%s}pic' % NS['p'], '{%s}sp' % NS['p'], '{%s}graphicFrame' % NS['p']):
        off = el.find('.//a:off', NS); ext = el.find('.//a:ext[@cx]', NS)
        box = None
        if off is not None and ext is not None:
            box = [round(int(off.get('x'))/W,4), round(int(off.get('y'))/H,4), round(int(ext.get('cx'))/W,4), round(int(ext.get('cy'))/H,4)]
        name = (el.find('.//p:cNvPr', NS).get('name') if el.find('.//p:cNvPr', NS) is not None else '')
        descr = (el.find('.//p:cNvPr', NS).get('descr') or '') if el.find('.//p:cNvPr', NS) is not None else ''
        found = []
        for h in el.iter('{%s}hlinkClick' % NS['a']):
            rid = h.get(R+'id')
            if rid and rid in rels and rels[rid][2] == 'External':
                txt = ''
                par = h.getparent().getparent() if h.getparent().tag.endswith('rPr') else None
                if par is not None: txt = ''.join(par.itertext()).strip()
                found.append((rels[rid][0], 'link', txt))
        for v in el.iter('{%s}videoFile' % NS['a']):
            rid = v.get(R+'link')
            if rid and rid in rels: found.append((rels[rid][0], 'video', ''))
        for u, kind, txt in found:
            if rels and u and not u.startswith('../'):
                links.append({'url': u, 'kind': kind, 'box': box, 'text': txt or descr[:120], 'name': name})
    seen, L = set(), []
    for l in links:
        k = (l['url'], str(l['box']))
        if k not in seen: seen.add(k); L.append(l)
    out.append({'n': n, 'links': L})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
tot = [l for s in out for l in s['links']]
print(sys.argv[1], len(out), 'slides', len(tot), 'links:', ', '.join(f"s{s['n']}:{l['kind']}" for s in out for l in s['links']))
