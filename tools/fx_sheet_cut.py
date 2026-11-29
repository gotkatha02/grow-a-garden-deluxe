#!/usr/bin/env python3
"""A spirit-creature sheet on flat green (ChatGPT, rows of frames) -> one game sheet of equal cells + its meta, monsheet2-style
(the Golden Sheep's creatures, owner 2026-11-29: SHEEP_FX4_PROMPTS_TH.md S1 Golden Ram 6 + 4 · S2 Siren 4 + 4 · S3 Colchian dragon 4 + 3).

  python -X utf8 -I tools/fx_sheet_cut.py IN.png OUT.webp rows=6,4 [h=200] [q=90] [svg=x0,y0,x1,y1] [svgsize=w,h] [fit=g|w|h]
                                          [align=c|b] [rownorm=1] [preview=PNG]

  1. green key (the same soft matte + despill as sheet_state.py / cliphero.py); pieces under 40 px go;
  2. the sheet is cut into the given rows (equal bands) and every piece goes to the nearest frame of its row (frame centres
     evenly spaced: loose wool tufts of the vanish frames stay with their frame);
  3. anchor of every frame = (alpha-weighted centre x of the frame, the row's baseline = the lowest body bottom of the row's
     frames with a solid body) — the prompts asked for one baseline per row, so frames line up without jitter;
  4. every frame is put in an equal cell round that anchor, all scaled so the tallest cell is `h` px, written as a grid
     (row r, frame i at i·cw, r·ch); rownorm=1: a later row drawn bigger / smaller on the sheet (the ram's charge row came
     ~1.3× its gallop row) is scaled about its anchors so its FIRST frame's body is as tall as row 0's median body;
  5. with svg= (the SVG piece's own body box as fractions of its box, e.g. measured in the browser from window.KTA) and
     svgsize=, prints "box" = where the SVG piece's box lies in ONE cell (fractions), so sheep_vfx.js draws a frame with the
     SVG's size / anchor / turn / mirror (the same rule as cat_vfx.js art() for window.KPIC): body boxes matched with one
     scale (fit g = geometric mean of width and height, w = width, h = height), centres together (align=b: centre x and
     the body bottoms together — creatures standing / lying on the ground).
Prints JSON meta: {cw, ch, ax, ay, rows, box}."""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd

src, out = sys.argv[1], sys.argv[2]; args = dict(a.split('=', 1) for a in sys.argv[3:])
ROWS = [int(v) for v in args['rows'].split(',')]; HT = int(args.get('h', 200)); Q = int(args.get('q', 90)); FIT = args.get('fit', 'g')
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32); Hs, Ws, _ = im.shape
bord = np.concatenate([im[:6].reshape(-1, 3), im[-6:].reshape(-1, 3), im[:, :6].reshape(-1, 3), im[:, -6:].reshape(-1, 3)]); k = np.median(bord, 0)
ex = im[..., 1] - np.maximum(im[..., 0], im[..., 2]); kx = k[1] - max(k[0], k[2])
a = np.clip(1 - (ex - 18) / (kx * .55 - 18), 0, 1)
col = np.clip((im - (1 - a[..., None]) * k) / np.maximum(a, 1e-3)[..., None], 0, 255)
col[..., 1] = np.minimum(col[..., 1], np.maximum(col[..., 0], col[..., 2]) + 6)
a[a < .08] = 0
er = nd.binary_erosion(a > .5, iterations=1); a = np.where((a > 0) & ~er, a * .75, a)
R = len(ROWS)
lab, n = nd.label(nd.binary_dilation(a > .25, iterations=2))
masks = [[np.zeros(a.shape, bool) for _ in range(c)] for c in ROWS]
for i, sl in enumerate(nd.find_objects(lab)):
    m = lab[sl] == i + 1
    if m.sum() < 40: continue
    ys, xs = np.nonzero(m); cy = ys.mean() + sl[0].start; cx = xs.mean() + sl[1].start
    r = min(R - 1, int(cy * R / Hs)); c = min(ROWS[r] - 1, int(cx * ROWS[r] / Ws))
    masks[r][c][sl] |= m
fr = []
for r in range(R):
    row = []
    for c in range(ROWS[r]):
        m = masks[r][c] & (a > 0); ys, xs = np.nonzero(m)
        w_ = a[ys, xs]; cx = float((xs * w_).sum() / w_.sum())
        sol = m & (a > .5); l2, n2 = nd.label(sol); sz = nd.sum(sol, l2, range(1, n2 + 1)) if n2 else [0]
        big = l2 == 1 + int(np.argmax(sz)) if n2 else sol
        by, bx = np.nonzero(big)
        row.append({'m': m, 'cx': cx, 'box': (xs.min(), ys.min(), xs.max(), ys.max()), 'body': (bx.min(), by.min(), bx.max(), by.max()), 'bodyA': int(big.sum())})
    amax = max(f['bodyA'] for f in row)
    base = max(f['body'][3] for f in row if f['bodyA'] > amax * .4)
    for f in row: f['ay'] = float(base)
    fr.append(row)
RN = [1.0] * R
if args.get('rownorm'):
    h0 = np.median([f['body'][3] - f['body'][1] for f in fr[0]])
    for r in range(1, R): RN[r] = h0 / max(1, fr[r][0]['body'][3] - fr[r][0]['body'][1])
for r in range(R):
    for f in fr[r]:   # extents round the anchor, in sheet px after the row factor
        q = RN[r]; f['ext'] = ((f['cx'] - f['box'][0]) * q, (f['box'][2] - f['cx']) * q, (f['ay'] - f['box'][1]) * q, (f['box'][3] - f['ay']) * q)
L = max(f['ext'][0] for row in fr for f in row) + 4; Rr = max(f['ext'][1] for row in fr for f in row) + 4
U = max(f['ext'][2] for row in fr for f in row) + 4; D = max(f['ext'][3] for row in fr for f in row) + 4
s = HT / (U + D); cw, ch = int(np.ceil((L + Rr) * s)), int(np.ceil((U + D) * s)); AX, AY = L * s, U * s
sheet = Image.new('RGBA', (cw * max(ROWS), ch * R), (0, 0, 0, 0))
rgba = np.dstack([col, a * 255]).astype(np.uint8)
for r, row in enumerate(fr):
    for c, f in enumerate(row):
        x0, y0, x1, y1 = f['box']; cut = rgba[y0:y1 + 1, x0:x1 + 1].copy(); cut[..., 3] = np.where(f['m'][y0:y1 + 1, x0:x1 + 1], cut[..., 3], 0)
        q = s * RN[r]; p = Image.fromarray(cut); p = p.resize((max(1, round(p.width * q)), max(1, round(p.height * q))), Image.LANCZOS)
        sheet.alpha_composite(p, (round(c * cw + AX - (f['cx'] - x0) * q), round(r * ch + AY - (f['ay'] - y0) * q)))
sheet.save(out, 'WEBP', quality=Q, method=6)
meta = {'cw': cw, 'ch': ch, 'ax': round(AX, 1), 'ay': round(AY, 1), 'rows': ROWS}
if any(v != 1 for v in RN): meta['rownorm'] = [round(v, 3) for v in RN]
if args.get('svg'):
    sb = [float(v) for v in args['svg'].split(',')]; aw, ah = [float(v) for v in args['svgsize'].split(',')]
    # the painted body = median body box of row 0 (cell px)
    bx0 = np.median([AX - (f['cx'] - f['body'][0]) * s for f in fr[0]]); bx1 = np.median([AX + (f['body'][2] - f['cx']) * s for f in fr[0]])
    by0 = np.median([AY - (f['ay'] - f['body'][1]) * s for f in fr[0]]); by1 = np.median([AY + (f['body'][3] - f['ay']) * s for f in fr[0]])
    sw, sh = (sb[2] - sb[0]) * aw, (sb[3] - sb[1]) * ah; pw, ph = bx1 - bx0, by1 - by0
    k_ = {'w': sw / pw, 'h': sh / ph}.get(FIT, (sw / pw * sh / ph) ** .5)          # SVG units per cell px
    cxs, cys = (sb[0] + sb[2]) / 2 * aw, (sb[1] + sb[3]) / 2 * ah; cxp, cyp = (bx0 + bx1) / 2, (by0 + by1) / 2
    X0 = (cxp - cxs / k_) / cw; Y0 = (cyp - cys / k_) / ch
    if args.get('align') == 'b': Y0 = (by1 - sb[3] * ah / k_) / ch
    meta['box'] = [round(X0, 4), round(Y0, 4), round(X0 + aw / k_ / cw, 4), round(Y0 + ah / k_ / ch, 4)]
print(json.dumps(meta))
if args.get('preview'):
    pv = Image.new('RGBA', sheet.size, (50, 56, 66, 255)); pv.alpha_composite(sheet)
    from PIL import ImageDraw
    d = ImageDraw.Draw(pv)
    for r in range(R):
        for c in range(ROWS[r]):
            x, y = c * cw + AX, r * ch + AY; d.line([(x - 6, y), (x + 6, y)], fill=(255, 0, 255)); d.line([(x, y - 6), (x, y + 6)], fill=(255, 0, 255))
            d.rectangle([c * cw, r * ch, c * cw + cw - 1, r * ch + ch - 1], outline=(90, 96, 110))
    pv.convert('RGB').save(args['preview'])
