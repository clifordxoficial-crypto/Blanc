"""Crop every product photo from the Mundo dos Sentidos sensory-room catalog.

This catalog uses a different layout from the playground/furniture ones: four
wide cards per page, each with a portrait photo flush against the card's left
edge. The photo box is fixed across pages (x=117 y=400 w=343 h=384 at 200dpi,
450px row pitch), so no tile detection is needed. Photos are cropped from
600dpi renders, the rounded card corners are flood-filled white, then the same
mild saturation/contrast/sharpness lift used in the other galleries is applied.
Output: images/sensorial/*.webp plus .references/sensorial-gallery.json.

Renders expected in /tmp/ss200/p<N>.pgm and /tmp/ss600/p<N>.png for pages 8-11.
"""
import json
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
OUT = ROOT / 'images' / 'sensorial'
OUT.mkdir(parents=True, exist_ok=True)
RENDER = Path('/tmp/ss600')
SCALE = 3  # 200dpi boxes -> 600dpi renders

BOX_X, BOX_Y, BOX_W, BOX_H = 117, 400, 343, 384
ROW_PITCH = 450

PAGES = {
    8: ['Coluna de Bolhas', 'Painel de Bolhas', 'Fibras Ópticas', 'Céu Estrelado'],
    9: ['Tapete Sensorial', 'Piscina Terapêutica com LED', 'Pufe Cubo Iluminado',
        'Espelho Infinito'],
    10: ['Cubo Falante', 'Painel de Cores', 'Piso Interativo',
         'Display Terapêutico Interativo'],
    11: ['Nuvem de LED', 'Globo Espelhado', 'Ocean Drum', 'Pau de Chuva'],
}

GROUPS = [
    ('visuais', 'Estimulação visual', PAGES[8]),
    ('tatil', 'Estimulação tátil e corporal', PAGES[9]),
    ('interacao', 'Interação e tecnologia', PAGES[10]),
    ('luz-som', 'Luz e som', PAGES[11]),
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


def main():
    items = {}
    for page, names in PAGES.items():
        for row, name in enumerate(names):
            slug = slugify(name)
            dest = OUT / (slug + '.webp')
            y = BOX_Y + row * ROW_PITCH
            crop = '%dx%d+%d+%d' % (BOX_W * SCALE, BOX_H * SCALE,
                                    BOX_X * SCALE, y * SCALE)
            subprocess.run([
                'convert', str(RENDER / ('p%d.png' % page)),
                '-crop', crop, '+repage',
                '-fuzz', '7%', '-fill', 'white',
                '-draw', 'color 0,0 floodfill color 0,%d floodfill' % (BOX_H * SCALE - 1),
                '-resize', '900x', '-modulate', '100,108,100',
                '-brightness-contrast', '0x4', '-unsharp', '0x0.75+0.6+0.01',
                '-strip', '-quality', '84', str(dest)], check=True)
            dims = subprocess.run(['identify', '-format', '%w %h', str(dest)],
                                  capture_output=True, text=True, check=True).stdout.split()
            items[name] = {'name': name, 'img': 'images/sensorial/' + slug + '.webp',
                           'page': page, 'w': int(dims[0]), 'h': int(dims[1])}
        print('page %d: %d products' % (page, len(names)))

    manifest = {'groups': []}
    for key, label, names in GROUPS:
        group_items = [items[name] for name in names]
        manifest['groups'].append({'key': key, 'name': label, 'items': group_items})
        print('%s: %d itens' % (label, len(group_items)))

    target = ROOT / '.references/sensorial-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('manifest ->', target)


if __name__ == '__main__':
    main()
