"""Crop every product photo from the DMX school-furniture catalog pages.

Same pipeline as the playground gallery: white tiles inside the light-gray
cards are detected on 200dpi PGM renders and cropped from 600dpi PNG renders,
then flood-filled white to remove the rounded card border, downscaled, and given
a mild saturation/contrast/sharpness lift. The product names
come from the PDF text layer (extract_pdf_text.py). Output: images/mobiliario/*
plus .references/mobiliario-gallery.json.
"""
import json
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
OUT = ROOT / 'images' / 'mobiliario'
OUT.mkdir(parents=True, exist_ok=True)
RENDER = Path('/tmp/dmx600')
SCALE = 3  # 200dpi boxes -> 600dpi renders

PAGES = {
    3: ['Conjunto Sensorial', 'Conjunto DMX com Porta-livros', 'Conjunto DMX Regulável',
        'Conjunto DMX Híbrido', 'Conjunto Estudantil Híbrido', 'Conjunto Estudantil Plus'],
    4: ['Conjunto Estudantil Empilhável', 'Conjunto DMX Pentágono',
        'Conjunto Pentágono Híbrido', 'Círculo Pentágono Fixo',
        'Poltrona Monobloco', 'Poltrona Monobloco 4 Pés'],
    5: ['Identificação do Aluno', 'Porta-livros em Resina ou Metálico',
        'Porta-objetos em Resina', 'Porta-objetos Metálico',
        'Conjunto Refeitório Slim', 'Conjunto Refeitório Slim Empilhável'],
    6: ['Conjunto Refeitório com Bancos', 'Babyfood — Mesa de Alimentação',
        'Estante Chest', 'Estante Chest Plus', 'Estante Smart', 'Baú Modular'],
    7: ['Armário Elgo Alto', 'Armário Elgo Médio', 'Armário One', 'Armário Baixo',
        'Conjunto Professor', 'Conjunto Mesa Dupla'],
    8: ['Estante Library', 'Cadeira HiguiA', 'Cadeira DMX Corporativo',
        'Mesa Modular', 'Mesa de Reunião'],
}

# Tiles the detector misses because the photo bleeds to the card edge.
MANUAL_TILES = {
    # page: (x, y, w, h) appended before sorting row-major
    8: [(143, 1627, 635, 287)],
}

# Footer/watermark white blobs sit below every product grid.
MAX_TILE_Y = 2000

GROUPS = [
    ('conjuntos', 'Conjuntos escolares', PAGES[3] + PAGES[4]),
    ('acessorios', 'Acessórios', PAGES[5][:4]),
    ('refeitorio', 'Refeitório', PAGES[5][4:] + PAGES[6][:2]),
    ('estantes', 'Estantes e armários', PAGES[6][2:] + PAGES[7][:4]),
    ('professores', 'Professores e biblioteca', PAGES[7][4:] + PAGES[8][:2]),
    ('corporativo', 'Corporativo', PAGES[8][2:]),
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
    pgm = '/tmp/dmx200/p%d.pgm' % page
    out = subprocess.run(['python3', '-I', str(ROOT / '.references/detect_tiles.py'), pgm],
                         capture_output=True, text=True, check=True).stdout
    boxes = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) != 6:
            continue
        _row, _col, x, y, w, h = map(int, parts)
        if y > MAX_TILE_Y:
            continue
        boxes.append((x, y, w, h))
    boxes.extend(MANUAL_TILES.get(page, []))
    boxes.sort(key=lambda b: (b[1], b[0]))
    return boxes


def main():
    items = {}
    for page, names in PAGES.items():
        boxes = detect(page)
        if len(boxes) != len(names):
            raise SystemExit('page %d: %d tiles for %d names -> %s'
                             % (page, len(boxes), len(names), boxes))
        for name, (x, y, w, h) in zip(names, boxes):
            slug = slugify(name)
            dest = OUT / (slug + '.webp')
            subprocess.run([
                'convert', str(RENDER / ('p%d.png' % (page - 2))),
                '-crop', '%dx%d+%d+%d' % (w * SCALE, h * SCALE, x * SCALE, y * SCALE),
                '+repage', '-fuzz', '7%', '-fill', 'white', '-draw', 'color 0,0 floodfill',
                '-resize', '1200x', '-modulate', '100,108,100', '-brightness-contrast', '0x4',
                '-unsharp', '0x0.75+0.6+0.01', '-strip', '-quality', '84', str(dest)], check=True)
            dims = subprocess.run(['identify', '-format', '%w %h', str(dest)],
                                  capture_output=True, text=True, check=True).stdout.split()
            items[name] = {'name': name, 'img': 'images/mobiliario/' + slug + '.webp',
                           'page': page, 'w': int(dims[0]), 'h': int(dims[1])}
        print('page %d: %d products' % (page, len(names)))

    manifest = {'groups': []}
    for key, label, names in GROUPS:
        group_items = [items[name] for name in names]
        manifest['groups'].append({'key': key, 'name': label, 'items': group_items})
        print('%s: %d itens' % (label, len(group_items)))

    if sum(len(g['items']) for g in manifest['groups']) != sum(len(v) for v in PAGES.values()):
        raise SystemExit('group coverage mismatch')

    target = ROOT / '.references/mobiliario-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('manifest ->', target)


if __name__ == '__main__':
    main()
