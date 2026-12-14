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

# (name, page, image index or tuple of indices)
GROUPS = [
    ('planejamento', 'Planejamento pedagógico', [
        ('Fichário inteligente para planejamento pedagógico', 2, (3, 4, 5)),
        ('Fichário inteligente · Miolo funcional', 2, (6, 7)),
        ('Fichário inteligente · Bloco de post-its (acompanha)', 2, 8),
        ('Pasta para armazenamento de atividades pedagógicas', 3, (1, 2)),
        ('Agenda personalizada para coordenação e administrativo', 3, (3, 4)),
        ('Planejamento de aulas / planner', 4, (2, 3, 4)),
        ('Planejamento de aulas / planner · Opções de layout interno', 4, (5, 6, 7, 8, 9)),
    ]),
    ('higiene', 'Higiene bucal', [
        ('Necessaire personalizada · 15 x 21 cm', 5, (3, 4)),
        ('Kit de higiene bucal', 5, 5),
    ]),
    ('necessaires', 'Necessaires e estojos de mão', [
        ('Necessaire personalizada + toalha lavabinho', 6, (3, 4, 5)),
        ('Estojo de mão · couro ecológico', 6, (6, 7)),
        ('Estojo de mão · xadrez', 6, 8),
        ('Bolsa de ombro · couro ecológico', 6, (9, 10)),
    ]),
    ('estojos', 'Estojos', [
        ('Estojo grande · couro ecológico', 7, 2),
        ('Estojo grande · xadrez', 7, 3),
        ('Estojo canoa · couro ecológico', 7, (4, 5)),
        ('Estojo canoa · matelassê', 7, 6),
    ]),
    ('bolsas', 'Bolsas e mochilas', [
        ('Bolsa vertical · matelassê', 8, 0),
        ('Bolsa vertical · couro ecológico', 8, (1, 2)),
        ('Bolsa horizontal · couro ecológico', 9, (0, 1)),
        ('Bolsa horizontal · matelassê', 9, (2, 3)),
        ('Mochila executiva · couro ecológico', 10, (0, 1)),
        ('Mochilinha em couro ecológico', 10, (2, 3)),
    ]),
    ('frasqueiras', 'Frasqueiras e ecobags', [
        ('Ecobags personalizadas', 12, 3),
        ('Frasqueira personalizada cristal', 11, (3, 4)),
        ('Frasqueira · couro ecológico', 11, (5, 6)),
        ('Frasqueira xadrez', 11, 7),
        ('Frasqueira matelassê', 11, 8),
        ('Frasqueira grande arredondada · matelassê', 12, (4, 5)),
        ('Frasqueira grande arredondada · couro ecológico', 12, 6),
        ('Frasqueira grande arredondada · xadrez', 12, 7),
    ]),
    ('porta-pratos', 'Porta pratos e bag de mão', [
        ('Porta pratos · matelassê', 13, (4, 5)),
        ('Porta pratos · couro ecológico', 13, 6),
        ('Porta pratos · xadrez', 13, 7),
        ('Bag de mão · couro ecológico', 13, (8, 9)),
    ]),
    ('recursos', 'Recursos pedagógicos', [
        ('Jogo de fantoches grandes', 14, (7, 8, 9)),
        ('Mala lúdica para contação de histórias', 14, 10),
        ('Luvas pedagógicas', 14, (11, 12, 13)),
        ('Dedoches · animais', 14, (14, 15)),
        ('Dedoches · famílias', 14, (16, 17)),
        ('Avental pedagógico', 14, (18, 19)),
        ('Saia literária gigante', 14, 20),
    ]),
    ('alunos', 'Materiais para alunos', [
        ('Kit do aluno personalizado com o município', 15, (1, 2, 3)),
        ('Maleta em PP ecológico e cadernos em capa dura', 15, (4, 5, 6)),
        ('Cadernos em capa forte', 15, 7),
        ('Pasta ecológica completa', 16, 0),
        ('Pasta polionda em PP ecológico', 16, 1),
        ('Cadernos em capa PP ecológica', 16, (2, 3)),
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


def flatten_raw(page, idx, dest):
    raw, width, height = raw_file(page, idx)
    subprocess.run([
        'convert', '-size', '%dx%d' % (width, height), '-depth', '8',
        'rgba:' + str(raw), '-background', 'white', '-alpha', 'remove',
        '-alpha', 'off', '-bordercolor', 'white', '-border', '14',
        '-strip', str(dest)], check=True)


def main():
    manifest = {'groups': []}
    for gkey, label, entries in GROUPS:
        group_items = []
        for name, page, idx in entries:
            indices = [idx] if isinstance(idx, int) else list(idx)
            slug = slugify(name)
            dest = OUT / (slug + '.webp')
            if len(indices) == 1:
                raw, width, height = raw_file(page, indices[0])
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
            else:
                tmps = []
                for i, image_idx in enumerate(indices):
                    tmp = OUT / ('_tmp_%s_%d.png' % (slug, i))
                    flatten_raw(page, image_idx, tmp)
                    tmps.append(tmp)
                subprocess.run([
                    'convert', *[str(t) for t in tmps],
                    '-background', 'white', '-gravity', 'center', '+append',
                    '-fuzz', '2%', '-trim', '+repage',
                    '-filter', 'Lanczos', '-resize', '840x840', '-background', 'white',
                    '-gravity', 'center', '-extent', '900x900',
                    '-modulate', '100,107,100', '-brightness-contrast', '0x4',
                    '-unsharp', '0x0.6+0.5+0.01',
                    '-strip', '-quality', '86', str(dest)], check=True)
                for tmp in tmps:
                    tmp.unlink()
            group_items.append({'name': name, 'img': 'images/ecostore/' + slug + '.webp',
                                'w': 900, 'h': 900})
        manifest['groups'].append({'key': gkey, 'name': label, 'items': group_items})
        print('%s: %d itens' % (label, len(group_items)))
    target = ROOT / '.references' / 'ecostore-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('total:', sum(len(g['items']) for g in manifest['groups']), '->', target)


if __name__ == '__main__':
    main()
