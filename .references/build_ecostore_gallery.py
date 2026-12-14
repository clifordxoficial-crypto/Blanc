"""Build the Eco Store personalized school-materials gallery from the PDF's
embedded transparent product cut-outs.

Sources are raw RGBA images in .pdf-research/eco-img (extracted with pdfjs).
Each cut-out is flattened on white, trimmed, fitted into a 900x900 tile with a
small margin and a mild color/sharpness lift, then saved as WebP.
Output: images/ecostore/*.webp + .references/ecostore-gallery.json.
"""
import json
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC = ROOT / '.pdf-research' / 'eco-img'
OUT = ROOT / 'images' / 'ecostore'
OUT.mkdir(parents=True, exist_ok=True)

# (name, page, image index)
GROUPS = [
    ('planejamento', 'Planejamento pedagógico', [
        ('Diário Docente 2026', 2, 3),
        ('Planejamento 2026', 2, 4),
        ('Diário do Professor 2026', 2, 5),
        ('Diário da Professora 2026', 4, 2),
        ('Aprendizado Pedagógico 2026', 3, 1),
        ('Caderno de Planejamento 2026', 4, 3),
        ('Agenda do Professor 2026', 3, 3),
        ('Agenda 2026 · Educação', 3, 4),
        ('Bloco de post-its personalizado', 2, 8),
    ]),
    ('higiene', 'Higiene bucal', [
        ('Necessaire de higiene bucal', 5, 3),
        ('Necessaire + kit bucal', 5, 4),
        ('Kit de higiene bucal', 5, 5),
    ]),
    ('necessaires', 'Necessaires e estojos de mão', [
        ('Necessaire personalizada · Amor', 6, 3),
        ('Necessaire personalizada · Cuide-se', 6, 4),
        ('Necessaire + kit bucal + toalha', 6, 5),
        ('Estojo de mão · couro ecológico', 6, 6),
        ('Estojo de mão · couro ecológico · marrom', 6, 7),
        ('Estojo de mão · xadrez', 6, 8),
        ('Bolsa de ombro · couro ecológico', 6, 9),
    ]),
    ('estojos', 'Estojos', [
        ('Estojo grande · couro ecológico', 7, 2),
        ('Estojo grande · xadrez', 7, 3),
        ('Estojo canoa · couro ecológico', 7, 4),
        ('Estojo canoa · matelassê', 7, 6),
    ]),
    ('bolsas', 'Bolsas e mochilas', [
        ('Bolsa vertical · matelassê', 8, 0),
        ('Bolsa vertical · couro ecológico', 8, 1),
        ('Bolsa horizontal · couro ecológico', 9, 0),
        ('Bolsa horizontal personalizada', 9, 2),
        ('Bolsa horizontal · matelassê', 9, 3),
        ('Mochila executiva · couro ecológico', 10, 1),
        ('Mochilinha · couro ecológico', 10, 3),
    ]),
    ('frasqueiras', 'Frasqueiras e ecobags', [
        ('Ecobag personalizada', 12, 3),
        ('Frasqueira personalizada cristal', 11, 3),
        ('Frasqueira · couro ecológico', 11, 6),
        ('Frasqueira · xadrez', 11, 7),
        ('Frasqueira · matelassê', 11, 8),
        ('Frasqueira grande arredondada · matelassê', 12, 4),
        ('Frasqueira grande arredondada · couro ecológico', 12, 6),
        ('Frasqueira grande arredondada · xadrez', 12, 7),
    ]),
    ('porta-pratos', 'Porta pratos e bag de mão', [
        ('Porta pratos · matelassê', 13, 4),
        ('Porta pratos · couro ecológico', 13, 6),
        ('Porta pratos · xadrez', 13, 7),
        ('Bag de mão · couro ecológico', 13, 9),
    ]),
    ('recursos', 'Recursos pedagógicos', [
        ('Mala lúdica para contação de histórias', 14, 10),
        ('Jogo de fantoches grandes', 14, 9),
        ('Luvas pedagógicas', 14, 12),
        ('Dedoches · animais', 14, 14),
        ('Dedoches · famílias', 14, 17),
        ('Avental pedagógico', 14, 19),
        ('Saia literária gigante', 14, 20),
    ]),
    ('alunos', 'Materiais para alunos', [
        ('Kit do aluno personalizado com o município', 15, 1),
        ('Cadernos em capa forte', 15, 7),
        ('Pasta ecológica completa', 16, 0),
        ('Pasta polionda em PP ecológico', 16, 1),
        ('Cadernos em capa PP ecológica', 16, 2),
        ('Agenda escolar', 16, 3),
    ]),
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


def raw_file(page, idx):
    matches = sorted(SRC.glob('p%d-%d-*-k3.rgba' % (page, idx)))
    if not matches:
        raise SystemExit('missing image p%d-%d' % (page, idx))
    m = re.search(r'-(\d+)x(\d+)-k3', matches[0].name)
    return matches[0], int(m.group(1)), int(m.group(2))


def main():
    manifest = {'groups': []}
    for gkey, label, entries in GROUPS:
        group_items = []
        for name, page, idx in entries:
            raw, width, height = raw_file(page, idx)
            slug = slugify(name)
            dest = OUT / (slug + '.webp')
            subprocess.run([
                'convert', '-size', '%dx%d' % (width, height), '-depth', '8',
                'rgba:' + str(raw), '-background', 'white', '-alpha', 'remove',
                '-alpha', 'off', '-bordercolor', 'white', '-border', '12',
                '-fuzz', '2%', '-trim', '+repage',
                '-filter', 'Lanczos', '-resize', '840x840', '-background', 'white',
                '-gravity', 'center', '-extent', '900x900',
                '-modulate', '100,107,100', '-brightness-contrast', '0x4',
                '-unsharp', '0x0.6+0.5+0.01',
                '-strip', '-quality', '86', str(dest)], check=True)
            group_items.append({'name': name, 'img': 'images/ecostore/' + slug + '.webp',
                                'w': 900, 'h': 900})
        manifest['groups'].append({'key': gkey, 'name': label, 'items': group_items})
        print('%s: %d itens' % (label, len(group_items)))
    target = ROOT / '.references' / 'ecostore-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('manifest ->', target)


if __name__ == '__main__':
    main()
