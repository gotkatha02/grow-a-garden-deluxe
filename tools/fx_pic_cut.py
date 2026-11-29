#!/usr/bin/env python3
"""ONE painted effect picture -> a trimmed game picture (the Golden Sheep's FX pack, owner 2026-11-29: SHEEP_FX4_PROMPTS_TH.md P1-P10).

  python -X utf8 -I tools/fx_pic_cut.py IN.png OUT.webp [long=512] [q=90] [pad=6] [glow=.75] [falloff=24] [preview=PNG]

His pictures came as REAL transparent PNGs (RGBA; a viewer without transparency shows them on black). Here:
  1. alpha: the picture's own alpha. A picture without transparency (RGB on flat black) is un-mixed against black instead:
     alpha = the brightest channel, colour = pixel / alpha (light added on black) — inside the painted body (everything a flood
     of smooth dark-or-glowing pixels from the border cannot reach) alpha stays 1;
  2. restrained glow (owner: no flashy light): the see-through halo round the opaque body (alpha < .9) fades toward `glow` ×
     its alpha over `falloff` px from the body, so the body edge keeps its soft light and the far haze is weaker;
  3. trimmed to the visible pixels + pad, scaled so the long side = long (premultiplied: no dark rims), saved as webp.
Prints the output size and the BODY box (alpha >= .9, the largest pieces) as fractions of the output picture, so code can
line the painting up with the SVG piece it replaces (sheep_vfx.js SPIC boxes)."""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd

args = dict(a.split('=', 1) for a in sys.argv[3:])
src, out = sys.argv[1], sys.argv[2]
LONG = int(args.get('long', 512)); Q = int(args.get('q', 90)); PAD = int(args.get('pad', 6))
GLOWK = float(args.get('glow', .75)); FALL = float(args.get('falloff', 24))
img = Image.open(src)
rgba = np.asarray(img.convert('RGBA')).astype(np.float32)
c, a = rgba[..., :3], rgba[..., 3] / 255.0
if a.min() > .99:                                   # no transparency: un-mix against the flat black background
    edge = np.concatenate([c[:4].reshape(-1, 3), c[-4:].reshape(-1, 3), c[:, :4].reshape(-1, 3), c[:, -4:].reshape(-1, 3)])
    blk = np.median(edge, 0); c = np.clip((c - blk) / np.maximum(255 - blk, 1) * 255, 0, 255)
    m = c.max(-1) / 255.0
    L = nd.gaussian_filter(c @ np.array([.299, .587, .114], np.float32), 1.0)
    smooth = np.hypot(nd.sobel(L, 1), nd.sobel(L, 0)) / 8.0 < 6
    lab, n = nd.label(smooth); ids = np.zeros(n + 1, bool)
    ids[np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))] = True
    cnt = nd.sum((m < .035) & smooth, lab, index=np.arange(n + 1)); ids[np.asarray(cnt) >= 30] = True; ids[0] = False
    body = nd.binary_fill_holes(~ids[lab])
    a = np.where(body, 1.0, m); c = np.where(body[..., None], c, np.clip(c / np.maximum(m, 1e-3)[..., None], 0, 255))
solid = a >= .9
lab, n = nd.label(solid)
if n > 1:
    sz = nd.sum(solid, lab, range(1, n + 1)); solid = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= sz.max() * .02])
dist = nd.distance_transform_edt(~solid)
a = np.where(solid | (a >= .9), a, a * (1 - (1 - GLOWK) * np.clip(dist / FALL, 0, 1)))
a[a < 6 / 255] = 0
ys, xs = np.nonzero(a > .02)
H, W = a.shape
x0, y0, x1, y1 = max(0, xs.min() - PAD), max(0, ys.min() - PAD), min(W, xs.max() + PAD + 1), min(H, ys.max() + PAD + 1)
pm = np.dstack([c * a[..., None], a * 255])[y0:y1, x0:x1]
s = LONG / max(x1 - x0, y1 - y0); ow, oh = max(1, round((x1 - x0) * s)), max(1, round((y1 - y0) * s))
ch = [np.asarray(Image.fromarray(np.ascontiguousarray(pm[..., i]).astype(np.float32), 'F').resize((ow, oh), Image.LANCZOS)) for i in range(4)]
A = np.clip(ch[3], 0, 255); rgb = np.stack(ch[:3], -1) / np.maximum(A / 255, 1e-3)[..., None]
outim = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), A]).astype(np.uint8), 'RGBA')
outim.save(out, 'WEBP', quality=Q, method=6)
by, bx = np.nonzero(solid[y0:y1, x0:x1])
box = [round(float(bx.min()) / (x1 - x0), 4), round(float(by.min()) / (y1 - y0), 4), round(float(bx.max() + 1) / (x1 - x0), 4), round(float(by.max() + 1) / (y1 - y0), 4)]
print(json.dumps({'out': out, 'size': [ow, oh], 'body': box}))
if args.get('preview'):
    pv = Image.new('RGB', (ow * 3, oh), (0, 0, 0))
    for i, bgc in enumerate([(40, 44, 52), (90, 130, 70), (230, 225, 210)]):
        t = Image.new('RGBA', (ow, oh), bgc + (255,)); t.alpha_composite(outim); pv.paste(t.convert('RGB'), (i * ow, 0))
    pv.save(args['preview'])
