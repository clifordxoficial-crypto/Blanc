"""Find the white product-image rectangles inside the catalog page grids.

The catalog draws each product on white inside a light-gray rounded card, so
the white areas are closed connected components. Usage:

    python3 -I .references/detect_tiles.py page.pgm

Prints one line per tile: row col x y w h
"""
import sys

path = sys.argv[1]
with open(path, 'rb') as f:
    assert f.readline().strip() == b'P5'
    line = f.readline()
    while line.startswith(b'#'):
        line = f.readline()
    w, h = map(int, line.split())
    maxv = int(f.readline())
    data = f.read()

WHITE = 250
visited = bytearray(w * h)


def white(x, y):
    return data[y * w + x] >= WHITE


boxes = []
for y0 in range(h):
    row = y0 * w
    for x0 in range(w):
        i = row + x0
        if visited[i] or data[i] < WHITE:
            continue
        # BFS
        stack = [i]
        visited[i] = 1
        minx = maxx = x0
        miny = maxy = y0
        count = 0
        while stack:
            j = stack.pop()
            count += 1
            yy, xx = divmod(j, w)
            if xx < minx:
                minx = xx
            elif xx > maxx:
                maxx = xx
            if yy < miny:
                miny = yy
            elif yy > maxy:
                maxy = yy
            if xx > 0:
                k = j - 1
                if not visited[k] and data[k] >= WHITE:
                    visited[k] = 1
                    stack.append(k)
            if xx < w - 1:
                k = j + 1
                if not visited[k] and data[k] >= WHITE:
                    visited[k] = 1
                    stack.append(k)
            if yy > 0:
                k = j - w
                if not visited[k] and data[k] >= WHITE:
                    visited[k] = 1
                    stack.append(k)
            if yy < h - 1:
                k = j + w
                if not visited[k] and data[k] >= WHITE:
                    visited[k] = 1
                    stack.append(k)
        bw = maxx - minx + 1
        bh = maxy - miny + 1
        fill = count / float(bw * bh)
        if 250 <= bw <= 800 and 150 <= bh <= 520 and fill > 0.45 and count > 50000:
            boxes.append((minx, miny, bw, bh))

# sort into grid: rows by y, cols by x
boxes.sort(key=lambda b: (b[1], b[0]))
rows = []
for b in boxes:
    for r in rows:
        if abs(r[0][1] - b[1]) < 120:
            r.append(b)
            break
    else:
        rows.append([b])
for ri, r in enumerate(rows, 1):
    for ci, b in enumerate(sorted(r), 1):
        print(ri, ci, *b)
