import sys, json, re
from pptx import Presentation
from pptx.util import Emu
from pptx.enum.shapes import MSO_SHAPE_TYPE
p = Presentation(sys.argv[1]); W, H = p.slide_width, p.slide_height
out = []
def walk(shapes, off=(0,0)):
    for sh in shapes:
        yield sh
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)
for i, s in enumerate(p.slides, 1):
    texts, links = [], []
    for sh in walk(s.shapes):
        box = None
        try:
            if sh.left is not None and sh.width:
                box = [round(sh.left / W, 4), round(sh.top / H, 4), round(sh.width / W, 4), round(sh.height / H, 4)]
        except Exception: pass
        try:
            ca = sh.click_action
            if ca and ca.hyperlink and ca.hyperlink.address:
                links.append({'url': ca.hyperlink.address, 'box': box, 'kind': 'shape', 'label': (sh.name or '')})
        except Exception: pass
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                t = para.text.replace('\x0b', ' ').replace('\v', ' ').strip()
                if t: texts.append(t)
                for r in para.runs:
                    if r.hyperlink and r.hyperlink.address:
                        links.append({'url': r.hyperlink.address, 'box': box, 'kind': 'text', 'label': r.text.strip()})
        if getattr(sh, 'has_table', False) and sh.has_table:
            for row in sh.table.rows:
                texts.append(' | '.join(c.text.strip() for c in row.cells))
    # dedupe links by url+box
    seen, L = set(), []
    for l in links:
        k = (l['url'], str(l['box']))
        if k not in seen: seen.add(k); L.append(l)
    # media (embedded video/audio)
    media = sorted(set(r.target_ref for r in s.part.rels.values() if 'media' in r.reltype or 'video' in r.reltype))
    out.append({'n': i, 'lines': texts, 'links': L, 'media': media})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(sys.argv[1], len(out), 'slides', sum(len(x['links']) for x in out), 'links', sum(1 for x in out if x['media']), 'slides w/ media')
