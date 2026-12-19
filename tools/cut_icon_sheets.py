"""Cut the owner's 3x3 gem / item icon sheets into single icons.

Usage: python3 tools/cut_icon_sheets.py <sheet number 1-7>=<picture> ...
Sheet numbers are the cards of docs/gem_item_prompts.html (1-5 gems, 6-7 items); the cell order and the data
index (#NN = order in data/build_th.json, from 1) come from prompts/gem_item_icons.md.
Writes assets/icons/gems/NN.webp or assets/icons/items/NN.webp (256 px) and keeps the sheet in assets/icons/sheets/.
"""
import re, sys
import numpy as np
from PIL import Image

MD = open('prompts/gem_item_icons.md', encoding='utf-8').read()
SECTIONS = re.split(r'\n## (\d+)\. ', MD)[1:]
CELLS = {}
for num, body in zip(SECTIONS[0::2], SECTIONS[1::2]):
    line = next(l for l in body.splitlines() if l.startswith('ช่อง'))
    CELLS[int(num)] = [int(n) for n in re.findall(r'\(#(\d+)\)', line)]
assert len(CELLS) == 7 and all(len(v) == 9 for v in CELLS.values())


def bands(dark, n):
    """Return n+1 cut lines (start of each cell and end of the last) from a dark-fraction profile."""
    size = len(dark)
    runs, i = [], 0
    while i < size:
        if dark[i] > 0.55:
            j = i
            while j < size and dark[j] > 0.55:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    # inner gutters: the dark runs closest to 1/3 and 2/3 of the size
    inner = []
    for k in range(1, n):
        want = size * k / n
        best = min((r for r in runs if size * 0.15 < (r[0] + r[1]) / 2 < size * 0.85), key=lambda r: abs((r[0] + r[1]) / 2 - want))
        inner.append(best)
    start = runs[0][1] if runs and runs[0][0] < size * 0.05 else 0
    end = runs[-1][0] if runs and runs[-1][1] > size * 0.95 else size
    cuts = [(start, inner[0][0])]
    for a, b in zip(inner, inner[1:]):
        cuts.append((a[1], b[0]))
    cuts.append((inner[-1][1], end))
    return cuts


def cut(sheet_no, path, out_px=256, inset=4):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.int32)
    dark = (a.sum(axis=2) < 90)
    cols = bands(dark.mean(axis=0), 3)
    rows = bands(dark.mean(axis=1), 3)
    kind = 'gems' if sheet_no <= 5 else 'items'
    names = []
    for r, (y0, y1) in enumerate(rows):
        for c, (x0, x1) in enumerate(cols):
            idx = CELLS[sheet_no][r * 3 + c]
            box = (x0 + inset, y0 + inset, x1 - inset, y1 - inset)
            w, h = box[2] - box[0], box[3] - box[1]
            s = min(w, h)  # square crop around the cell centre
            cx, cy = box[0] + w / 2, box[1] + h / 2
            sq = (round(cx - s / 2), round(cy - s / 2), round(cx + s / 2), round(cy + s / 2))
            tile = im.crop(sq).resize((out_px, out_px), Image.LANCZOS)
            fn = f'assets/icons/{kind}/{idx:02d}.webp'
            tile.save(fn, 'WEBP', quality=84, method=6)
            names.append(fn)
    im.save(f'assets/icons/sheets/{kind}_sheet{sheet_no}.webp', 'WEBP', quality=90, method=6)
    return cols, rows, names


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        no, path = arg.split('=', 1)
        cols, rows, names = cut(int(no), path)
        print(f'sheet {no}: cols {cols} rows {rows} -> {len(names)} icons')
