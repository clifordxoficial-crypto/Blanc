import sys

def load_ppm(path):
    data = open(path, 'rb').read()
    parts = data.split(b'\n', 3)
    w, h = map(int, parts[1].split())
    return w, h, parts[3]

def colored(r, g, b):
    mx, mn = max(r, g, b), min(r, g, b)
    return mx - mn >= 32 and mx >= 80 and not (mx > 240 and mn > 225)

def detect(path):
    w, h, raw = load_ppm(path)
    rows = []
    for y in range(h):
        base = y * w * 3
        runs = []
        x = 0
        while x < w:
            i = base + x*3
            if colored(raw[i], raw[i+1], raw[i+2]):
                x0 = x
                last = x
                cnt = 0
                gap = 0
                while x < w:
                    i = base + x*3
                    if colored(raw[i], raw[i+1], raw[i+2]):
                        last = x
                        cnt += 1
                        gap = 0
                    else:
                        gap += 1
                        if gap > 10:
                            break
                    x += 1
                length = last - x0 + 1
                if length >= 70 and cnt / length > 0.30:
                    # require relatively dense colored portion (bars are solid with text holes)
                    runs.append((x0, last))
            else:
                x += 1
        rows.append(runs)
    cur = []
    bars = []
    for y, runs in enumerate(rows):
        used = [False]*len(runs)
        nxt = []
        for b in cur:
            best = None
            for i, (a0, a1) in enumerate(runs):
                if used[i]:
                    continue
                # overlap substantially
                ov = min(b['x1'], a1) - max(b['x0'], a0)
                if ov >= 0.6 * min(b['x1']-b['x0'], a1-a0):
                    best = (i, a0, a1)
                    break
            if best:
                i, a0, a1 = best
                used[i] = True
                b['x0'] = min(b['x0'], a0)
                b['x1'] = max(b['x1'], a1)
                b['y1'] = y + 1
                b['rows'] += 1
                nxt.append(b)
            else:
                bars.append(b)
        for i, (a0, a1) in enumerate(runs):
            if not used[i]:
                nxt.append({'x0': a0, 'x1': a1, 'y0': y, 'y1': y+1, 'rows': 1})
        cur = nxt
    bars.extend(cur)
    out = []
    for b in bars:
        hh = b['y1'] - b['y0']
        ww = b['x1'] - b['x0']
        if 5 <= hh <= 24 and ww >= 80 and b['rows'] >= 4:
            # reject bars not in left/right column starts
            if b['x0'] < 60 or (220 <= b['x0'] <= 270):
                out.append((b['x0'], b['y0'], ww, hh))
    return sorted(out, key=lambda t: (t[1], t[0]))

if __name__ == '__main__':
    for path in sys.argv[1:]:
        bars = detect(path)
        print(path.split('/')[-1], [(x*4, y*4, ww*4, hh*4) for (x, y, ww, hh) in bars])
