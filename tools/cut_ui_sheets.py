"""Cut the owner's UI art (cards of prompts/ui_art.md, docs/ui_prompts.html) into game pieces under assets/ui/.

Usage: python3 tools/cut_ui_sheets.py u1=<picture> u2=<picture> ... b7=<picture> c1=<picture> ...
Sheets on flat magenta are keyed (background = key colour connected to the border, soft edge, despill, as tools/key_piece.py),
split by their grid (or by connected pieces for b7), cropped to each piece and saved as webp with alpha.
Backgrounds (b2-b6) are saved whole. The sheet itself is kept in assets/ui/sheets/<card>.webp.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

# card: (folder, columns, rows, names, longest side in px)  -- names in reading order, left to right, top to bottom
GRID = {
    'u1': ('menu', 3, 3, 'heroes team bag guide mail options shop missions summon', 192),
    'u2': ('cur', 3, 3, 'coin crystal ticket gemdust exp_s exp_m exp_l breakstone chest', 160),
    'u3': ('el', 3, 3, 'fire wind poison earth thunder ice water light dark', 128),
    'u4': ('line', 3, 3, 'wound relay break crown guard squad energy teampt defend', 160),
    'u5': ('kit', 3, 3, 'dia round btn_gold btn_white card corner plaque pin lock', 512),
    'b1': ('lobby', 2, 2, 'shop missions summon gate', 480),
    'c1': ('status', 3, 3, 'wound numb stun broke antcrown stripes stance attack bigmove', 128),
    'c2': ('key', 4, 3, 'fang_KL fang_KR ult_KL ult_KR aid_KL aid_KR rock_KL rock_KR hunt_KL hunt_KR poison_KL poison_KR', 160),
    'c3': ('role', 3, 3, 'carry sub support healer tank basic skill ult talent', 160),
}
KIT_SIZE = {'dia': 256, 'round': 256, 'card': 256, 'corner': 256, 'pin': 160, 'lock': 160}  # the rest of u5 at 512
BLOB_CARDS = {'u5'}  # u5 has buttons wider than a cell
BG = {'b2': 'map', 'b3': 'summon', 'b4': 'hero', 'b5': 'team', 'b6': 'store'}
RESULT = (['wing_l', 'wing_r'], ['star', 'star_empty', 'crown', 'ribbon', 'lose_flag'])
RESULT_SIZE = {'wing_l': 900, 'wing_r': 900, 'ribbon': 640, 'lose_flag': 320}  # stars and crown 192


def key(im):
    """RGBA float arrays (0-255) with the border-connected key colour removed."""
    edge = np.concatenate([im[:3].reshape(-1, 3), im[-3:].reshape(-1, 3), im[:, :3].reshape(-1, 3), im[:, -3:].reshape(-1, 3)])
    C = np.median(edge, 0)
    d = np.sqrt(((im - C) ** 2).sum(2))
    a = np.clip((d - 35) / 70, 0, 1)
    lab, _ = nd.label(d < 120)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, border[border > 0])
    near = nd.binary_dilation(bg, iterations=3)
    a = np.where(near, a, np.clip((d - 20) / 25, 0, 1))
    a3 = a[..., None]
    F = np.clip(np.where(a3 > 0.01, (im - (1 - a3) * C) / np.maximum(a3, 0.01), 0), 0, 255)
    soft = a < 0.98
    if C[1] > 200:  # green key
        ex = np.clip(F[..., 1] - np.maximum(F[..., 0], F[..., 2]), 0, None); F[..., 1] -= ex * soft
    else:           # magenta key
        ex = np.clip(np.minimum(F[..., 0], F[..., 2]) - F[..., 1], 0, None); F[..., 0] -= ex * soft; F[..., 2] -= ex * soft
    return F, a


def blobs(a, grow=4, min_area=30):
    """Connected pieces of the keyed picture: (x0, y0, x1, y1, area, cx, cy). Small bits (sparkles) are kept as their own blobs."""
    lab, _ = nd.label(nd.binary_dilation(a > 0.1, iterations=grow))
    out = []
    for i, sl in enumerate(nd.find_objects(lab), 1):
        m = (lab[sl] == i) & (a[sl] > 0.1)
        area = int(m.sum())
        if area < min_area:
            continue
        ys, xs = np.nonzero(m)
        out.append((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop, area, sl[1].start + xs.mean(), sl[0].start + ys.mean()))
    return out


def gap_line(profile, nominal, cell):
    """The emptiest line within 20% of a cell around the nominal cut (profile = covered pixels per line)."""
    lo, hi = int(nominal - cell * 0.2), int(nominal + cell * 0.2)
    seg = profile[lo:hi]
    best = np.flatnonzero(seg == seg.min())
    return lo + int(best[len(best) // 2])


def union(bs):
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))


def save_piece(F, a, box, out, size, pad=6):
    x0, y0, x1, y1 = box
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(a.shape[1], x1 + pad), min(a.shape[0], y1 + pad)
    rgba = np.dstack([F[y0:y1, x0:x1], a[y0:y1, x0:x1] * 255]).astype(np.uint8)
    I = Image.fromarray(rgba, 'RGBA')
    s = min(1.0, size / max(I.size))
    if s < 1:
        I = I.resize((max(1, round(I.width * s)), max(1, round(I.height * s))), Image.LANCZOS)
    I.save(out, 'WEBP', quality=88, method=6)
    return I.size


def cut_grid(card, path):
    """Each connected piece goes to the grid cell that holds its centre, so a wide button may cross a cell line."""
    folder, cols, rows, names, size = GRID[card]
    names = names.split()
    im = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    F, a = key(im)
    H, W = a.shape
    os.makedirs(f'assets/ui/{folder}', exist_ok=True)
    cells = {}
    if card in BLOB_CARDS:  # pieces wider than a cell: each connected piece goes to the cell that holds its centre
        for b in blobs(a, grow=1):
            c, r = min(cols - 1, int(b[5] / W * cols)), min(rows - 1, int(b[6] / H * rows))
            cells.setdefault(r * cols + c, []).append(b)
    else:                   # pieces sit in their cells but may nearly touch: cut where the gap between them is widest
        xs_cut = [0] + [gap_line((a > 0.3).sum(0), W * c / cols, W / cols) for c in range(1, cols)] + [W]
        ys_cut = [0] + [gap_line((a > 0.3).sum(1), H * r / rows, H / rows) for r in range(1, rows)] + [H]
        for i in range(cols * rows):
            c, r = i % cols, i // cols
            x0, y0, x1, y1 = xs_cut[c], ys_cut[r], xs_cut[c + 1], ys_cut[r + 1]
            ys, xs = np.nonzero(a[y0:y1, x0:x1] > 0.04)
            if len(xs):
                cells[i] = [(x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1)]
    missing = [names[i] for i in range(len(names)) if i not in cells]
    if missing:
        raise SystemExit(f'{card}: nothing found for {missing}')
    out = []
    for i, n in enumerate(names):
        sz = KIT_SIZE.get(n, size) if card == 'u5' else size
        out.append((n, save_piece(F, a, union(cells[i]), f'assets/ui/{folder}/{n}.webp', sz)))
    return out


def cut_result(path):
    """b7: two wings in the top half, five pieces in a row below; small bits join the nearest big piece."""
    im = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    F, a = key(im)
    H, W = a.shape
    bs = blobs(a, grow=3)
    big = [b for b in bs if b[4] > 3000]
    small = [b for b in bs if b[4] <= 3000]
    groups = {i: [b] for i, b in enumerate(big)}
    for b in small:
        j = min(range(len(big)), key=lambda k: (big[k][5] - b[5]) ** 2 + (big[k][6] - b[6]) ** 2)
        groups[j].append(b)
    top = sorted([i for i, b in enumerate(big) if b[6] < H * 0.55], key=lambda i: big[i][5])
    bot = sorted([i for i, b in enumerate(big) if b[6] >= H * 0.55], key=lambda i: big[i][5])
    if len(top) != 2 or len(bot) != 5:
        raise SystemExit(f'b7: expected 2 wings and 5 pieces, found {len(top)} and {len(bot)}')
    os.makedirs('assets/ui/result', exist_ok=True)
    out = []
    for names, ids in zip(RESULT, (top, bot)):
        for nm, i in zip(names, ids):
            out.append((nm, save_piece(F, a, union(groups[i]), f'assets/ui/result/{nm}.webp', RESULT_SIZE.get(nm, 192), pad=4)))
    return out


def hollow(src, out):
    """card_frame: the card frame with its flat navy centre made clear (flood from the middle), so it can sit over a face."""
    I = Image.open(src).convert('RGBA'); A = np.asarray(I).astype(np.float32)
    h, w = A.shape[:2]; c = A[h // 2, w // 2, :3]
    d = np.sqrt(((A[..., :3] - c) ** 2).sum(2))
    lab, _ = nd.label(d < 42)
    inner = lab == lab[h // 2, w // 2]
    soft = nd.binary_dilation(inner, iterations=2) & ~inner
    al = A[..., 3].copy(); al[inner] = 0; al[soft] *= 0.5
    A[..., 3] = al
    Image.fromarray(A.astype(np.uint8), 'RGBA').save(out, 'WEBP', quality=88, method=6)


if __name__ == '__main__':
    os.makedirs('assets/ui/sheets', exist_ok=True); os.makedirs('assets/ui/bg', exist_ok=True)
    for arg in sys.argv[1:]:
        card, path = arg.split('=', 1)
        src = Image.open(path).convert('RGB')
        if card in BG:
            src.save(f'assets/ui/bg/{BG[card]}.webp', 'WEBP', quality=80, method=6)
            print(card, 'background', src.size, '->', f'assets/ui/bg/{BG[card]}.webp')
            continue
        src.save(f'assets/ui/sheets/{card}.webp', 'WEBP', quality=90, method=6)
        res = cut_result(path) if card == 'b7' else cut_grid(card, path)
        if card == 'u5':
            hollow('assets/ui/kit/card.webp', 'assets/ui/kit/card_frame.webp')
            Image.open('assets/ui/kit/corner.webp').transpose(Image.FLIP_LEFT_RIGHT).save('assets/ui/kit/corner_r.webp', 'WEBP', quality=88, method=6)
        print(card, ', '.join(f'{n} {w}x{h}' for n, (w, h) in res))
