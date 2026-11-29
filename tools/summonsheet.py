"""Summon / companion sprite sheet (ChatGPT, flat green, the monster 5-row layout) -> game atlas, cut by CONNECTED PIECES.
usage: python -X utf8 -I tools/summonsheet.py IN.jpg OUT_BASE [turq=0|1]
Same output as monsheet2.py (OUT_BASE.webp: 5 rows x 5 cells idle 4 · walk 4 · attack 5 · hurt 2 · death/vanish 5, every
cell cw x ch, feet at px,py; ref = height of the first idle frame above its feet, in sheet px) + OUT_BASE_preview.png,
and prints the JSON meta.
Why not monsheet2: on the Bastet servant sheets (owner 2026-11-29) its band split cut a long khopesh / flail out of the
attack row into the hurt row (rows touch there), and its W mode cut loose bandage ends that carry no dark outline. Here:
  1. key = the same green keyer as monsheet2 (alpha from 'how much greener than red / blue', un-mixed, light despill);
     turq=1 first turns the green gems / eyes INSIDE the creature turquoise (the prompt asks for no green on it; the
     scarab's head gem came pale green) instead of letting the despill grey them;
  2. every connected piece is found; the 20 biggest are the frame bodies, sorted into rows by their feet
     line (k-means on the 5 row baselines) and by x inside a row; every smaller piece (a loose bandage, a smoke wisp,
     sand grains) joins the body whose box is nearest;
  3. frames are packed like monsheet2: body centre (alpha-weighted x) on px, the row's median feet line on py."""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as nd

src, out = sys.argv[1], sys.argv[2]
opt = dict(a.split('=') for a in sys.argv[3:])
TURQ = opt.get('turq', '0') == '1'
COUNTS = [4, 4, 5, 2, 5]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = im.shape
bd = np.concatenate([im[:6].reshape(-1, 3), im[-6:].reshape(-1, 3), im[:, :6].reshape(-1, 3), im[:, -6:].reshape(-1, 3)])
key = np.median(bd, 0)


def keyer(im):
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    ex = g - np.maximum(r, b)
    kx = key[1] - max(key[0], key[2])
    a = np.clip(1 - (ex - 25) / (kx - 25), 0, 1)
    return a


if TURQ:   # green enclosed by the body (a gem inside its gold rim, 3+ px from any pure key) -> turquoise, before keying
    a0 = keyer(im)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    pure = (g - np.maximum(r, b)) > .75 * (key[1] - max(key[0], key[2]))
    inner = nd.binary_fill_holes(a0 > .5) & ~nd.binary_dilation(pure, iterations=3)
    gr = inner & (g > np.maximum(r, b) + 6)
    im = im.copy()
    im[..., 2] = np.where(gr, np.maximum(b, g - 6), b)
a = keyer(im)
col = np.clip((im - (1 - a[..., None]) * key) / np.maximum(a, 1e-3)[..., None], 0, 255)
mx = np.maximum(col[..., 0], col[..., 2])
gr = col[..., 1] > mx + 4
lum = col.mean(-1)
col[..., 1] = np.where(gr, np.minimum(col[..., 1], mx + 4), col[..., 1])
col[gr] = col[gr] * .55 + lum[gr][:, None] * .45
a[a < .06] = 0
A = a > .12
lab, n = nd.label(A)
sz = nd.sum(A, lab, range(1, n + 1))
keep = [i + 1 for i, v in enumerate(sz) if v >= 40]
A &= np.isin(lab, keep)
a = np.where(A | (a > .3), a, 0) * nd.binary_dilation(A, iterations=2)
lab, n = nd.label(A)
sz = nd.sum(A, lab, range(1, n + 1))
objs = nd.find_objects(lab)
NB = sum(COUNTS)
# frames that touch (a cape on the head of the frame below, a flail on the next frame) are cut apart at the emptiest
# line near the even division, rows first, then columns
top = np.argsort(-sz)[:NB]
mh = float(np.median([objs[i][0].stop - objs[i][0].start for i in top]))
mw = float(np.median([objs[i][1].stop - objs[i][1].start for i in top]))
todo = list(range(1, n + 1))
while todo:
    i = todo.pop()
    s = nd.find_objects((lab == i).astype(int))
    if not s or s[0] is None:
        continue
    ys, xs = s[0]
    y0, y1, x0, x1 = ys.start, ys.stop, xs.start, xs.stop
    m = lab[y0:y1, x0:x1] == i
    if m.sum() < 2000:
        continue
    for axis, L, M in ((0, y1 - y0, mh), (1, x1 - x0, mw)):
        lim = 1.45 if axis == 0 else 1.6
        if L <= lim * M:
            continue
        k = max(2, int(round(L / M)))
        prof = m.sum(1 - axis)
        cuts = []
        for q in range(1, k):
            c = int(L * q / k)
            lo, hi = max(1, int(c - .3 * M)), min(L - 1, int(c + .3 * M))
            cuts.append(lo + int(np.argmin(prof[lo:hi])))
        print('split', i, 'axis', axis, 'at', [c + (y0 if axis == 0 else x0) for c in cuts], file=sys.stderr)
        edges = [0] + cuts + [L]
        for q in range(1, k):
            n += 1
            sl = (slice(edges[q], edges[q + 1]), slice(None)) if axis == 0 else (slice(None), slice(edges[q], edges[q + 1]))
            sub = lab[y0:y1, x0:x1][sl]
            sub[m[sl]] = n
            todo.append(n)
        todo.append(i)
        break
sz = nd.sum(lab > 0, lab, range(1, n + 1))
objs = nd.find_objects(lab, n)
order = np.argsort(-sz)
bodies = [int(i) for i in order[:NB]]
small = [int(i) for i in order[NB:] if sz[i] > 0]
print('body sizes', [int(sz[i]) for i in bodies], 'next', [int(sz[i]) for i in order[NB:NB + 4]], file=sys.stderr)


def box(i):
    s = objs[i]
    return [s[1].start, s[0].start, s[1].stop, s[0].stop]   # x0 y0 x1 y1


F = []
for i in bodies:
    x0, y0, x1, y1 = box(i)
    m = (lab[y0:y1, x0:x1] == i + 1)
    w = (a[y0:y1, x0:x1] * m).sum(0)
    cx = x0 + float((w * np.arange(len(w))).sum() / max(w.sum(), 1))
    F.append(dict(ids=[i + 1], x0=x0, y0=y0, x1=x1, y1=y1, by0=y0, by1=y1, cx=cx))
for i in small:   # loose pieces join the nearest body (box gap)
    x0, y0, x1, y1 = box(i)
    gap = lambda f: max(0, f['x0'] - x1, x0 - f['x1']) + max(0, f['y0'] - y1, y0 - f['y1'])
    f = min(F, key=gap)
    if gap(f) > 80:
        continue
    f['ids'].append(i + 1)
    f['x0'], f['y0'], f['x1'], f['y1'] = min(f['x0'], x0), min(f['y0'], y0), max(f['x1'], x1), max(f['y1'], y1)
# rows: 5 baselines (k-means on the feet line, seeded at the fifths)
feet = np.array([f['by1'] for f in F], float)
cen = np.array([H * (k + .85) / 5 for k in range(5)])
for _ in range(20):
    asg = np.argmin(np.abs(feet[:, None] - cen[None]), 1)
    cen = np.array([feet[asg == k].mean() if (asg == k).any() else cen[k] for k in range(5)])
rows = [sorted([f for f, k in zip(F, asg) if k == r], key=lambda f: f['cx']) for r in range(5)]
cnt = [len(r) for r in rows]
print('rows', cnt, file=sys.stderr)
if cnt != COUNTS:
    sys.exit('row counts %s != %s - check the sheet' % (cnt, COUNTS))
base = [float(np.median([f['by1'] for f in r])) for r in rows]
left = max(f['cx'] - f['x0'] for r in rows for f in r)
right = max(f['x1'] - f['cx'] for r in rows for f in r)
up = max(b - f['y0'] for r, b in zip(rows, base) for f in r)
down = max(max(0, f['y1'] - b) for r, b in zip(rows, base) for f in r)
cw = int(np.ceil(left + right)) + 4
ch = int(np.ceil(up + down)) + 4
px = int(np.ceil(left)) + 2
py = int(np.ceil(up)) + 2
sheet = np.zeros((ch * 5, cw * 5, 4), np.uint8)
rgba = np.dstack([col, a * 255]).clip(0, 255).astype(np.uint8)
for ri, (r, b) in enumerate(zip(rows, base)):
    for fi, f in enumerate(r):
        x0, y0, x1, y1 = f['x0'], f['y0'], f['x1'], f['y1']
        m = np.isin(lab[y0:y1, x0:x1], f['ids'])
        m = nd.binary_dilation(m, iterations=2)   # the soft rim round each piece
        piece = rgba[y0:y1, x0:x1].copy()
        piece[..., 3] = np.where(m, piece[..., 3], 0)
        X = fi * cw + int(round(px - (f['cx'] - x0)))
        Y = ri * ch + int(round(py - (b - y0)))
        sheet[Y:Y + piece.shape[0], X:X + piece.shape[1]] = np.maximum(sheet[Y:Y + piece.shape[0], X:X + piece.shape[1]], piece)
f0 = rows[0][0]
ref = int(round(base[0] - f0['by0']))
Image.fromarray(sheet).save(out + '.webp', quality=90, method=6)
Image.fromarray(sheet).save(out + '_preview.png')
print(json.dumps(dict(cw=cw, ch=ch, px=px, py=py, ref=ref, rows=cnt)))
