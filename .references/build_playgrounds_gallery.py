"""Crop every product photo from the Freso playground catalog pages.

Product names come from the PDF text layer (decoded through each font's
ToUnicode CMap by extract_pdf_text.py); the photos are the white tiles inside
the 3x3 grids, located by detect_tiles.py. Output: images/playgrounds/*.webp
plus .references/playgrounds-gallery.json consumed by build_pages.py.
"""
import json
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
OUT = ROOT / 'images' / 'playgrounds'
OUT.mkdir(parents=True, exist_ok=True)
RENDER = Path('/tmp/pg600')
SCALE = 3  # 200dpi boxes -> 600dpi renders

# Page -> product names in catalog (row-major) order.
PAGES = {
    3: ['Castelo Spring', 'Aqua Spring', 'Blue Spring com Telhadinho', 'Blue Spring',
        'Casa da Árvore Dinoplay com Balanço Bebê', 'Dinoplay', 'Dinoplay Tubo',
        'Baby Dinoplay', 'Play Infinity'],
    4: ['Play Infinity com Tubo', 'Play Infinity Plus', 'Play Arcade Júnior',
        'Play Arcade Tower', 'Play Arcade', 'Baby Play com Balanço Bebê',
        'Baby Play Plus Duplo', 'Mini Play com Escalada', 'Mini Play Fly'],
    5: ['Mini Play Petit', 'Petit Play Standard', 'Petit Play com Balanço',
        'Petit Play Plus', 'Playground Adventure Frog com Escorregador',
        'Aquarius Petit com Telhadinho', 'Aquarius', 'Aquarius Top',
        'Aquarius Top Petit'],
    6: ['Multiplay com Escalada', 'Multiplay Fly', 'Multiplay Top', 'Multiplay Petit',
        'Royal Play', 'Royal Play House', 'Royal Play Top', 'Royal Play Fly',
        'Premium Prata'],
    7: ['Premium Ouro', 'Supremo', 'Supremo Plus 2 Tubos', 'Polaris', 'Calypso',
        'Casa da Árvore Ecoplay com Balanço', 'Centro de Atividade Duplo Prata',
        'Torre do Castelo com Balanço', 'Torre do Castelo'],
    8: ['Vila Medieval', 'Splendor', 'Global Play', 'Casinha Dino', 'Chalé Infinity',
        'Casinha sem Cerquinha', 'Casinha com Cerquinha', 'Casinha Petit Standard',
        'Casinha Petit com Banco e Mesinha'],
    9: ['Casinha de Campo com Cerquinha', 'Casinha de Campo com Kit Fly',
        'Casinha de Campo Standard', 'Casinha Recanto', 'Chalé Floresta',
        'Chalé Royale Gold sem Cerquinha', 'Chalé Royale Silver', 'Gran Chalé'],
    10: ['Balanço Bebê', 'Balanço Jet Colorido', 'Balanço Criança com Suporte',
         'Balanço Lado a Lado', 'Balanço Bebê com Suporte', 'Balanço Jet Duplo',
         'Balanço Viking 4 Lugares'],
    11: ['Escorregador Reto Gummy', 'Escorregador Reto Lollypop', 'Escorregador Reto',
         'Escorregador Curvo', 'Cavalo Marinho Baby Dream', 'Cavalo Marinho Gangorra',
         'Gangorra Peixinho Individual', 'Gangorra Patinho Individual',
         'Gangorra Patinho Dupla'],
    12: ['Gangorra 3 Lugares', 'Gangorra Camelinho', 'Gangorra Viking',
         'Gira 3 Lugares', 'Gira Freso', 'Piscina de Bolinha Compet',
         'Piscina de Bolinha King 2,0 x 2,0', 'Túnel Lúdico Freso'],
}

# Tiles the detector skips because the product covers most of the white area.
MANUAL_TILES = {
    (8, 2, 2): (620, 1073, 414, 392),
    (9, 3, 1): (133, 1494, 411, 394),
}

# page -> group key (page 8 splits: rows 1 and 2-3)
GROUPS = [
    ('playgrounds', 'Playgrounds', [(3, None), (4, None), (5, None)]),
    ('premium', 'Playgrounds premium', [(6, None), (7, None), (8, 'playgrounds')]),
    ('casinhas', 'Casinhas e chalés', [(8, 'casinhas'), (9, None)]),
    ('balancos', 'Balanços', [(10, None)]),
    ('escorregadores', 'Escorregadores e gangorras', [(11, None), (12, 'giras')]),
]


def slugify(name):
    text = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    out = []
    for ch in text.lower():
        if ch.isalnum():
            out.append(ch)
        elif out and out[-1] != '-':
            out.append('-')
    return ''.join(out).strip('-')


def detect(page):
    pgm = '/tmp/pg200/p%d.pgm' % page
    out = subprocess.run(['python3', '-I', str(ROOT / '.references/detect_tiles.py'), pgm],
                         capture_output=True, text=True, check=True).stdout
    boxes = {}
    for line in out.splitlines():
        parts = line.split()
        if len(parts) != 6:
            continue
        row, _col, x, y, w, h = map(int, parts)
        col = 1 + int(round((x - 133) / 487.0))
        boxes[(row, col)] = (x, y, w, h)
    for (p, row, col), box in MANUAL_TILES.items():
        if p == page:
            boxes[(row, col)] = box
    return boxes


def main():
    items = {}
    manifest = {'groups': []}
    for page in PAGES:
        names = PAGES[page]
        boxes = detect(page)
        ordered = [boxes[k] for k in sorted(boxes)]
        if len(ordered) != len(names):
            raise SystemExit('page %d: %d tiles for %d names -> %s'
                             % (page, len(ordered), len(names), sorted(boxes)))
        for name, (x, y, w, h) in zip(names, ordered):
            slug = slugify(name)
            dest = OUT / (slug + '.webp')
            # Flood-fill the tile's rounded gray border from the corner with
            # white so the card photo has no frame artifact when enlarged.
            subprocess.run([
                'convert', str(RENDER / ('p%d.png' % (page - 2))),
                '-crop', '%dx%d+%d+%d' % (w * SCALE, h * SCALE, x * SCALE, y * SCALE),
                '+repage', '-fuzz', '7%', '-fill', 'white', '-draw', 'color 0,0 floodfill',
                '-resize', '900x', '-modulate', '100,108,100', '-brightness-contrast', '0x4',
                '-unsharp', '0x0.75+0.6+0.01', '-strip', '-quality', '84', str(dest)], check=True)
            dims = subprocess.run(['identify', '-format', '%w %h', str(dest)],
                                  capture_output=True, text=True, check=True).stdout.split()
            items[name] = {'name': name, 'img': 'images/playgrounds/' + slug + '.webp',
                           'page': page, 'w': int(dims[0]), 'h': int(dims[1])}
        print('page %d: %d products' % (page, len(names)))

    for key, label, sources in GROUPS:
        group_items = []
        for page, subset in sources:
            page_names = PAGES[page]
            if subset == 'playgrounds':
                chosen = page_names[:3]
            elif subset == 'casinhas':
                chosen = page_names[3:]
            elif subset == 'giras':
                chosen = page_names[:5]
            else:
                chosen = page_names
            for name in chosen:
                group_items.append(items[name])
        manifest['groups'].append({'key': key, 'name': label, 'items': group_items})
        print('%s: %d itens' % (label, len(group_items)))

    target = ROOT / '.references/playgrounds-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('manifest ->', target)


if __name__ == '__main__':
    main()
