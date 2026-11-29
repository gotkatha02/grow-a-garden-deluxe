#!/usr/bin/env python3
"""Cut ONE painted effect picture off a WHITE or BLACK background (or tidy one that already has real transparency).

  python -X utf8 -I tools/paper_cut.py IN OUT.webp [bg=auto|white|black|alpha] [long=512] [q=90] [pad=6]
                                     [dark=95] [solid=.9] [crop=x0,y0,x1,y1] [preview=PNG]

Made for the Bastet skill-effect pictures (owner 2026-11-29, Drive folder 'Basted effect'): ChatGPT drew some of them on
plain white (and one on black) instead of the asked transparent background. A plain 'how far from white' alpha (GIMP's
colour-to-alpha) would also eat the light parts of the painting — the cream claws, the white of the Pharaoh's eye, the
sandstone obelisk — so:
  1. soft alpha = colour-to-alpha against the background colour (white: the largest (255 − c) / 255 over r g b; black:
     the largest c / 255), with a small floor for JPEG noise; the colour is un-mixed (c − (1 − a)·bg) / a, so a violet
     smoke or an orange flame that fades into the paper keeps its own colour at partial alpha;
  2. SOLID body = everything enclosed by the painting's dark outlines (luminance < dark, closed, holes filled) plus
     everything enclosed by strongly opaque paint (soft alpha > solid, holes filled) — on black only the second, grown by
     2 px so the dark outline that sits next to the black stays; the solid body is opaque (feathered 1 px);
  3. pure-background pockets inside the outline (between legs, a curled tail) are cleared again: enclosed, near-paper
     colour (alpha < .04), bigger than 150 px;
  4. bg=alpha: the picture's own alpha is kept (specks under 6/255 cleared);
  5. trimmed to the visible pixels + pad (or to crop= in source px, to cut two variants of one picture the same way),
     scaled premultiplied so the long side = long, saved as webp.
Prints JSON: out size, scale, the crop in source px, and the BODY box (the solid painted part, soft smoke / glow excluded)
and the FULL box as fractions of the output picture — code lines the painting up with the piece it replaces by these."""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd

src, out = sys.argv[1], sys.argv[2]
o = dict(a.split('=', 1) for a in sys.argv[3:])
LONG = int(o.get('long', 512)); Q = int(o.get('q', 90)); PAD = int(o.get('pad', 6))
DARK = float(o.get('dark', 95)); SOLID = float(o.get('solid', .9))
pic = Image.open(src)
has_a = pic.mode in ('RGBA', 'LA') or 'transparency' in pic.info
rgba = np.asarray(pic.convert('RGBA')).astype(np.float32)
rgb = rgba[..., :3]
H, W = rgb.shape[:2]
edge = np.concatenate([rgb[:4].reshape(-1, 3), rgb[-4:].reshape(-1, 3), rgb[:, :4].reshape(-1, 3), rgb[:, -4:].reshape(-1, 3)])
bg = o.get('bg', 'auto')
if bg == 'auto':
    if has_a and (rgba[..., 3] < 10).mean() > .2:
        bg = 'alpha'
    else:
        bg = 'white' if np.median(edge) > 128 else 'black'
if bg == 'alpha':
    a = rgba[..., 3] / 255.
    a[a < 6 / 255.] = 0
    col = rgb
    body = a > .9
else:
    if bg == 'white':
        soft = ((255. - rgb) / 255.).max(-1)
        K = 255.
    else:
        soft = (rgb / 255.).max(-1)
        K = 0.
    soft = np.clip((soft - .03) / .97, 0, 1)
    lum = rgb.mean(-1)
    cand = soft > SOLID
    if 'softhue' in o:   # a smoke colour that must stay soft (the Pharaoh's eye: violet smoke round a violet iris)
        lo, hi = [float(v) for v in o['softhue'].split(',')]
        mx_, mn_ = rgb.max(-1), rgb.min(-1)
        d_ = np.maximum(mx_ - mn_, 1e-3)
        r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        hue = np.where(mx_ == r_, (g_ - b_) / d_ % 6, np.where(mx_ == g_, (b_ - r_) / d_ + 2, (r_ - g_) / d_ + 4)) * 60
        cand &= ~((hue >= lo) & (hue <= hi) & ((mx_ - mn_) / np.maximum(mx_, 1) > .25))
    strong = nd.binary_fill_holes(cand)
    if bg == 'white':
        dk = nd.binary_closing(lum < DARK, iterations=2)
        body = nd.binary_fill_holes(dk) | strong
    else:
        body = nd.binary_dilation(strong, iterations=2)
    # paper pockets enclosed by the body (between legs, a curled tail) are background again
    paper = soft < .04
    lab, n = nd.label(paper & body)
    if n and o.get('pockets', '1') == '1':   # (with the pale rim round each pocket, so its edge stays soft)
        sz = nd.sum(np.ones_like(soft), lab, range(1, n + 1))
        pk = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 150])
        body &= ~(pk | (nd.binary_dilation(pk, iterations=4) & (soft < .6)))
    feather = np.clip(nd.gaussian_filter(body.astype(np.float32), .7) * 1.6 - .3, 0, 1)
    a = np.maximum(soft, feather)
    a[a < .02] = 0
    col = np.clip((rgb - (1 - a[..., None]) * K) / np.maximum(a, 1e-3)[..., None], 0, 255)
    col = np.where(a[..., None] > 0, col, 0)
if 'crop' in o:
    x0, y0, x1, y1 = [int(v) for v in o['crop'].split(',')]
else:
    ys, xs = np.where(a > .02)
    x0, y0, x1, y1 = max(0, xs.min() - PAD), max(0, ys.min() - PAD), min(W, xs.max() + 1 + PAD), min(H, ys.max() + 1 + PAD)
a_c, col_c, body_c = a[y0:y1, x0:x1], col[y0:y1, x0:x1], body[y0:y1, x0:x1]
h, w = a_c.shape
s = min(1., LONG / max(w, h))
ow, oh = max(1, round(w * s)), max(1, round(h * s))
pm = np.dstack([col_c * a_c[..., None], a_c * 255]).astype(np.float32)
ch = [np.asarray(Image.fromarray(pm[..., i]).resize((ow, oh), Image.LANCZOS)) for i in range(4)]
A = np.clip(ch[3], 0, 255)
C = np.dstack([np.clip(ch[i] / np.maximum(A / 255., 1e-3), 0, 255) for i in range(3)])
C = np.where(A[..., None] > .5, C, 0)
img = Image.fromarray(np.dstack([C, A]).round().astype(np.uint8), 'RGBA')
img.save(out, quality=Q, method=6)
if 'preview' in o:
    pv = Image.new('RGBA', img.size, (70, 78, 66, 255)); pv.alpha_composite(img)
    pv2 = Image.new('RGBA', img.size, (214, 196, 150, 255)); pv2.alpha_composite(img)
    cv = Image.new('RGB', (img.size[0] * 2, img.size[1])); cv.paste(pv.convert('RGB'), (0, 0)); cv.paste(pv2.convert('RGB'), (img.size[0], 0))
    cv.save(o['preview'])


def frac(m):
    ys, xs = np.where(m)
    return [round(xs.min() / w, 4), round(ys.min() / h, 4), round((xs.max() + 1) / w, 4), round((ys.max() + 1) / h, 4)]


bl, bn = nd.label(body_c)
if bn:   # the body box ignores specks (a loose rock chip, a spark)
    bs = nd.sum(body_c, bl, range(1, bn + 1))
    body_c = np.isin(bl, [i + 1 for i, v in enumerate(bs) if v > .01 * bs.max()])
print(json.dumps(dict(file=out, size=[ow, oh], scale=round(s, 5), crop=[int(x0), int(y0), int(x1), int(y1)], bg=bg,
                      body=frac(body_c) if body_c.any() else None, full=frac(a_c > .05))))
