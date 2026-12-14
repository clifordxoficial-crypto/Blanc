import re, subprocess, sys, json

LINE = re.compile(r'^\s*\d+:\s+(\d+)x(\d+)\+(\d+)\+(\d+)\s+[\d.,]+\s+(\d+)\s+srgb\(([\d.]+)%,([\d.]+)%,([\d.]+)%\)')

def bars_for(page_path, colors=6):
    out = subprocess.run(['convert', page_path, '-resize', '25%', '-colors', str(colors),
                          '-define', 'connected-components:verbose=true',
                          '-connected-components', '4', 'null:'],
                         capture_output=True, text=True).stdout
    bars = []
    for line in out.splitlines():
        m = LINE.match(line)
        if not m:
            continue
        w, h, x, y, area = map(int, m.groups()[:5])
        r, g, b = map(float, m.groups()[5:])
        spread = max(r, g, b) - min(r, g, b)
        if not (5 <= h <= 20 and 120 <= w <= 270 and area >= 400):
            continue
        if spread < 4 or (min(r, g, b) > 90):
            continue
        if not (14 <= x <= 40 or 236 <= x <= 268):
            continue
        bars.append({'x': x*4, 'y': y*4, 'w': w*4, 'h': h*4,
                     'color': [round(r,1), round(g,1), round(b,1)], 'area': area})
    # dedupe (same block, overlapping bbox)
    ded = []
    for b in sorted(bars, key=lambda b: (b['y'], b['x'], -b['area'])):
        if any(abs(b['x']-d['x']) < 40 and abs(b['y']-d['y']) < 24 for d in ded):
            continue
        ded.append(b)
    ded.sort(key=lambda b: (b['y'], b['x']))
    return ded

if __name__ == '__main__':
    paths = sys.argv[1:]
    allbars = {}
    for path in paths:
        key = path.split('/')[-1].replace('.jpg','')
        bars = bars_for(path)
        allbars[key] = bars
        print(key, len(bars), [(b['x'], b['y'], b['w'], b['h']) for b in bars])
    if len(paths) > 10:
        open('.pdf-research/moz-bars.json', 'w').write(json.dumps(allbars, indent=1))
