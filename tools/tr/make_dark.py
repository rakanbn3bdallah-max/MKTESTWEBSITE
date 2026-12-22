# Builds dark-mode copies of every reader slide into site/dk/<same path>.
# Text and flat backgrounds: lightness inverted in Lab (hue kept), so white -> dark gray, dark text -> light.
# Photos / pictures: detected by texture and mid-tones, kept as they are (slightly dimmed).
# Slides that are already dark: copied as they are.
import json, os, sys, cv2, numpy as np
S = 'site/'
ix = json.load(open(S + 'tr/index.json'))
imgs = [s['img'] for d in ix for s in json.load(open(S + f'tr/{d["id"]}.json'))['slides']]
only = sys.argv[1:]
stats = {'keep': 0, 'conv': 0}
for p in imgs:
    if only and p not in only: continue
    src = cv2.imread(S + p); h, w = src.shape[:2]
    lab = cv2.cvtColor(src, cv2.COLOR_BGR2LAB)
    L = lab[:, :, 0].astype(np.float32)
    dst_path = S + 'dk/' + p; os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    # photo mask: local texture + mid-tones, on a small grid
    sc = 4; sm = cv2.resize(L, (w // sc, h // sc), interpolation=cv2.INTER_AREA)
    mean = cv2.blur(sm, (7, 7)); sq = cv2.blur(sm * sm, (7, 7)); std = np.sqrt(np.maximum(sq - mean * mean, 0))
    mid = ((sm > 45) & (sm < 210)).astype(np.float32); midf = cv2.blur(mid, (9, 9))
    m = ((std > 12) & (midf > 0.45)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab_cc, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        x, y, bw, bh, area = st[i]
        if area > (w // sc) * (h // sc) * 0.015 and bw > 20 and bh > 20:
            keep[y:y + bh, x:x + bw] = 1               # whole bounding box: pictures are rectangles
    mask = cv2.resize(keep.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    # only areas whose background is light get inverted (dark slides and dark panels stay as they are)
    bg = cv2.resize(cv2.medianBlur(sm.astype(np.uint8), 15).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    light = np.clip((bg - 120) / 50, 0, 1)
    if light.mean() < 0.02: stats['keep'] += 1
    mask = np.maximum(cv2.GaussianBlur(mask, (0, 0), 3), 1 - cv2.GaussianBlur(light, (0, 0), 4))[:, :, None]
    inv = lab.copy(); inv[:, :, 0] = np.clip(232 - 0.82 * L, 0, 255).astype(np.uint8)
    inv = cv2.cvtColor(inv, cv2.COLOR_LAB2BGR).astype(np.float32)
    photo = src.astype(np.float32) * np.where(cv2.GaussianBlur(mask[:, :, 0], (0, 0), 1) > 0, 1, 1)[:, :, None]
    photo = np.where(np.repeat(cv2.resize(keep.astype(np.float32), (w, h))[:, :, None] > .5, 3, 2), photo * .85, photo)
    out = (inv * (1 - mask) + photo * mask).astype(np.uint8)
    cv2.imwrite(dst_path, out, [cv2.IMWRITE_JPEG_QUALITY, 82]); stats['conv'] += 1
print(stats)
