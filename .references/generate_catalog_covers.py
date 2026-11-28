import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'images' / 'catalogos'
WORK = ROOT / '.pdf-research' / 'revisao' / 'cover-build'
WORK.mkdir(parents=True, exist_ok=True)

catalogs = {}
for part in ('a', 'b', 'c'):
    path = ROOT / '.references' / ('catalog-' + part + '.json')
    if path.exists():
        catalogs.update(json.loads(path.read_text()))

FALLBACK = {
    'interativo': 'Blanc Inovações Educacionais',
    'completo': 'Blanc Inovações Educacionais',
    'resumido': 'Blanc Inovações Educacionais',
    'mobiliario': 'DMX Móveis Escolares',
    'ecoclean': 'Linha de limpeza',
    'playgrounds': 'Freso Playgrounds',
    'sala-sensorial': 'Mundo dos Sentidos',
    'real-touch': 'Real Touch',
    'clifordx': 'Tecnologia e gestão',
    'ecostore': 'Materiais personalizados',
    'colibri': 'Tecnologia assistiva',
    'mozzer': 'Grupo Mozzer',
    'pisos': 'Sport Bras',
    'robotica': 'Modelix Robotics',
}

CURATION = {
    'interativo': {
        'photo': 'images/hero-sala-inclusiva.webp',
        'lead': 'POR AMBIENTE',
        'line': 'GUIA INTERATIVO',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Ensino fundamental e médio', 'Creche e pré-escola', 'Inclusão', 'Tecnologia e educação', 'Recreação e comunidade'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'completo': {
        'photo': 'images/mobiliario-inclusivo.webp',
        'lead': 'TODO O PORTFÓLIO',
        'line': 'CATÁLOGO GERAL',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Mobiliário escolar', 'Estruturas e espaços', 'Inclusão', 'Recreação', 'Tecnologia assistiva'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'resumido': {
        'photo': 'images/materiais-escolares.webp',
        'lead': 'VISÃO ESSENCIAL',
        'line': 'CATÁLOGO RESUMIDO',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Mobiliário escolar', 'Salas sensoriais', 'Tecnologia assistiva', 'Playgrounds', 'Materiais escolares'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'mobiliario': {
        'photo': 'images/mobiliario-inclusivo.webp',
        'lead': 'CONJUNTOS ERGONÔMICOS',
        'line': 'MOBILIÁRIO ESCOLAR',
        'edition': 'DMX · 2026',
        'highlights': ['Conjuntos e carteiras', 'Mesas e poltronas', 'Acessórios e organização', 'Editora e pedagogia'],
        'palette': ('#EF3B42', '#2563C4', '#FFC845'),
    },
    'ecoclean': {
        'photo': '.pdf-research/revisao/cover-ecoclean.png',
        'crop': '900x1150+160+40',
        'lead': 'LIMPEZA INTELIGENTE',
        'line': 'ECO MOBILI / ECOCLEAN',
        'edition': 'MARCA PRÓPRIA BLANC',
        'highlights': ['Linha de produtos', 'Kits e reposição', 'Modo de uso'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'colibri': {
        'photo': 'images/tecnologia-assistiva.webp',
        'lead': 'COMUNICAÇÃO ALTERNATIVA',
        'line': 'COLIBRI',
        'edition': 'TECNOLOGIA ASSISTIVA',
        'highlights': ['A linha completa', 'Colibri — acesso digital', 'Conversia — comunicação alternativa', 'Expressia — fala e aprendizagem', 'Conversia Link — escrita com os olhos'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'playgrounds': {
        'photo': 'images/playground-modular.webp',
        'lead': 'RECRIAÇÃO EM ESCALA',
        'line': 'PLAYGROUNDS E BRINQUEDOS',
        'edition': 'FRESO · 2026',
        'highlights': ['Playgrounds', 'Playgrounds premium', 'Casinhas e chalés', 'Balanços', 'Escorregadores e gangorras'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'sala-sensorial': {
        'photo': 'images/sala-sensorial-snoezelen.webp',
        'lead': 'ESTIMULAÇÃO SENSORIAL',
        'line': 'SALA MULTISSENSORIAL',
        'edition': 'SNOEZELEN · 2026',
        'highlights': ['Sala branca e sala negra', 'Equipamentos visuais', 'Equipamentos táteis', 'Interação e tecnologia', 'Luz e som'],
        'palette': ('#EF3B42', '#2563C4', '#FFC845'),
    },
    'real-touch': {
        'photo': 'images/tecnologia-assistiva.webp',
        'lead': 'PROJEÇÃO QUE TOCA',
        'line': 'REAL TOUCH',
        'edition': 'TECNOLOGIA INTERATIVA',
        'highlights': ['Real Touch RT-10', 'Como funciona', 'Kits Real Touch', 'Projetor inteligente', 'Aplicações'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'clifordx': {
        'photo': 'images/tecnologia-assistiva.webp',
        'lead': 'TECNOLOGIA PARA ESCOLAS',
        'line': 'CLIFORDX',
        'edition': 'GESTÃO E COMUNICAÇÃO',
        'highlights': ['Gestão da escola', 'Atendimento às famílias', 'Marketing para matrículas', 'Segurança escolar', 'Imagem e conteúdo'],
        'palette': ('#FFC845', '#2563C4', '#EF3B42'),
    },
    'ecostore': {
        'photo': 'images/materiais-escolares.webp',
        'lead': 'IDENTIDADE NO COTIDIANO',
        'line': 'ECO STORE',
        'edition': 'CATÁLOGO 2027',
        'highlights': ['Planejamento pedagógico', 'Higiene bucal', 'Estojos', 'Bolsas e mochilas', 'Recursos pedagógicos'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'mozzer': {
        'photo': '.pdf-research/revisao/cover-mozzer.png',
        'crop': '1500x1500+900+500',
        'lead': 'APRENDIZADO EM MADEIRA',
        'line': 'APOIO PEDAGÓGICO',
        'edition': 'GRUPO MOZZER',
        'highlights': ['Mapas e painéis', 'Alfabetização e matemática'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'pisos': {
        'photo': 'images/pisos-esportivos.webp',
        'lead': 'DESEMPENHO E SEGURANÇA',
        'line': 'PISOS MODULARES',
        'edition': 'SPORT BRAS · 2026',
        'highlights': ['Indoor ou Outdoor', 'Piso para playground', 'Quadras com piso modular', 'Travas antifurto'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'robotica': {
        'photo': 'images/robotica-brinquedos.webp',
        'lead': 'DO INFANTIL AO ENSINO MÉDIO',
        'line': 'ROBÓTICA EDUCACIONAL',
        'edition': 'MODELIX ROBOTICS',
        'highlights': ['Trilha de robótica', 'Kits de robótica', 'Software de programação', 'Formação e suporte'],
        'palette': ('#EF3B42', '#2563C4', '#FFC845'),
    },
}

FILES = {
    'interativo': 'catalogo-interativo.webp',
    'completo': 'catalogo-completo.webp',
    'resumido': 'catalogo-resumido.webp',
    'mobiliario': 'mobiliario.webp',
    'ecoclean': 'ecoclean.webp',
    'colibri': 'colibri.webp',
    'playgrounds': 'playgrounds.webp',
    'sala-sensorial': 'sala-sensorial.webp',
    'real-touch': 'real-touch.webp',
    'clifordx': 'clifordx.webp',
    'ecostore': 'ecostore.webp',
    'mozzer': 'mozzer.webp',
    'pisos': 'pisos.webp',
    'robotica': 'robotica.webp',
}

W, H = 900, 1273
FONT = 'DejaVu-Sans-Bold'
FONT_REG = 'DejaVu-Sans'


def run(*args):
    subprocess.run(['convert', *map(str, args)], check=True, capture_output=True)


def wrapped(text, limit):
    words, lines, current = text.split(), [], ''
    for word in words:
        candidate = (current + ' ' + word).strip()
        if len(candidate) > limit and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def text_width(text, size, font=FONT):
    result = subprocess.run([
        'convert', '-font', font, '-pointsize', str(size),
        'label:' + text, '-format', '%w', 'info:',
    ], check=True, capture_output=True, text=True)
    return int(result.stdout.strip())


def fit_size(text, max_width, start, minimum, font=FONT):
    size = start
    while size > minimum and text_width(text, size, font) > max_width:
        size -= 1
    return size


def format_pages(pages):
    labels = [str(page) for page in pages]
    if not labels:
        return 'CATÁLOGO'
    if len(labels) > 2 and labels[0].isdigit() and labels[-1].isdigit():
        return labels[0] + '-' + labels[-1]
    return ', '.join(labels[:3])


def index_entries(key, limit=3):
    info = catalogs.get(key, {})
    entries, seen = [], set()
    for section in info.get('sections', []):
        label = str(section.get('name', '')).strip()
        marker = label.casefold()
        if not label or 'orçamento' in marker or marker in seen:
            continue
        pages = section.get('pages') or ([section['page']] if section.get('page') else [])
        seen.add(marker)
        entries.append((label, format_pages(pages)))
        if len(entries) == limit:
            return entries
    for section in info.get('sections', []):
        pages = section.get('pages') or ([section['page']] if section.get('page') else [])
        ref = format_pages(pages)
        for item in section.get('items', []):
            label = str(item).strip()
            marker = label.casefold()
            if not label or '@' in label or marker in seen:
                continue
            seen.add(marker)
            entries.append((label, ref))
            if len(entries) == limit:
                return entries
    return entries


def content_entries(key, config, limit=6):
    info = catalogs.get(key, {})
    entries, seen = [], set()
    candidates = list(config['highlights'])
    for section in info.get('sections', []):
        candidates.append(section.get('name', ''))
    for section in info.get('sections', []):
        candidates.extend(section.get('items', []))
    for candidate in candidates:
        label = str(candidate).strip()
        marker = label.casefold()
        if not label or '@' in label or marker in seen:
            continue
        seen.add(marker)
        entries.append(label)
        if len(entries) == limit:
            break
    return entries


def annotate(canvas, text, y, size, color, font=FONT, x=68, tracking=0):
    temp = WORK / 'text-layer.png'
    subprocess.run([
        'convert', '-size', f'{W}x{H}', 'xc:none', '-font', font,
        '-pointsize', str(size), '-fill', color, '-gravity', 'northwest',
        '-annotate', f'+{x}+{y}', text.replace('%', '\\%'), temp,
    ], check=True, capture_output=True)
    run(canvas, temp, '-composite', canvas)


def draw(canvas, *args):
    run(canvas, *args, canvas)


def cover(key, config):
    accent = config['palette'][0]
    canvas = WORK / (key + '-base.png')
    photo = ROOT / config['photo']

    dim = max(W, H) * 2
    run(photo, '-resize', f'{dim}x{dim}^', '-gravity', 'center', '-extent', f'{dim}x{dim}', WORK / (key + '-square.png'))
    run('-size', f'{W}x{H}', 'gradient:#FFFFFF-#F7F8FC', WORK / (key + '-paper.png'))
    run(WORK / (key + '-paper.png'), canvas)
    run(canvas, WORK / (key + '-square.png'), '-gravity', 'north',
        '-geometry', f'{W}x500+0+0', '-composite', canvas)
    run(canvas, '-fill', accent, '-draw', 'rectangle 0,500 900,509', canvas)

    run(canvas, '-fill', 'white', '-draw', 'roundrectangle 62,48 370,92 10,10', canvas)
    for letter, color, offset in [('B', '#EF3B42', 78), ('L', '#159C8B', 120), ('A', '#2563C4', 162), ('N', '#FFC845', 204), ('C', '#F58250', 246)]:
        annotate(canvas, letter, 57, 23, color, FONT, offset)
    annotate(canvas, 'Inovações Educacionais', 82, 12, '#16203A', FONT_REG, 228)

    title = (FALLBACK.get(key) or catalogs[key].get('title', '')).upper()
    title_size = fit_size(title, 760, 50, 31)
    annotate(canvas, title, 558, title_size, '#16203A', FONT, 68)

    y = 558 + title_size + 20
    run(canvas, '-fill', accent, '-draw', f'rectangle 68,{y} 190,{y + 5}', canvas)
    y += 27
    annotate(canvas, config['line'].upper(), y, 22, '#16203A', FONT, 68)
    y += 34
    annotate(canvas, config['lead'], y, 16, '#4B556B', FONT_REG, 68)
    y += 38

    entries = content_entries(key, config)
    entry_size = fit_size(max(entries, key=len), 660, 17, 12, FONT_REG)
    row_height = entry_size + 25
    for item in entries:
        label = item.upper() if len(item) < 34 else item
        run(canvas, '-fill', '#FFFFFF', '-stroke', '#E2E6F0', '-strokewidth', '1',
            '-draw', f'roundrectangle 68,{y - 12} 832,{y + row_height - 22} 9,9', canvas)
        run(canvas, '-fill', accent, '-draw',
            f'circle 96,{y + row_height // 2 - 16} 103,{y + row_height // 2 - 16}', canvas)
        annotate(canvas, label, y - 3, entry_size, '#16203A', FONT_REG, 126)
        y += row_height

    strip_top = max(y + 15, 946)
    run(canvas, '-fill', '#F7F8FC', '-draw', f'rectangle 68,{strip_top} 832,{H - 86}', canvas)
    annotate(canvas, 'ÍNDICE DO CATÁLOGO', strip_top + 14, 14, '#6B7285', FONT, 84)

    for index, (label, ref) in enumerate(index_entries(key, 3)):
        row_top = strip_top + 42 + index * 52
        run(canvas, '-fill', '#FFFFFF', '-stroke', '#E2E6F0', '-strokewidth', '1',
            '-draw', f'roundrectangle 68,{row_top} 832,{row_top + 44} 8,8', canvas)
        run(canvas, '-fill', accent, '-draw',
            f'roundrectangle 82,{row_top + 11} 108,{row_top + 33} 5,5', canvas)
        annotate(canvas, str(index + 1).zfill(2), row_top + 16, 12, '#FFFFFF', FONT, 87)
        label_size = fit_size(label.upper(), 560, 17, 11, FONT_REG)
        annotate(canvas, label.upper(), row_top + 15, label_size, '#16203A', FONT_REG, 124)
        page_label = 'PÁG. ' + ref
        page_size = fit_size(page_label, 80, 12, 9)
        run(canvas, '-fill', accent, '-draw',
            f'roundrectangle 716,{row_top + 9} 820,{row_top + 35} 6,6', canvas)
        annotate(canvas, page_label, row_top + 16, page_size, '#FFFFFF', FONT, 724)

    run(canvas, '-fill', '#121A2E', '-draw', f'rectangle 0,{H - 64} {W},{H}', canvas)
    annotate(canvas, config['edition'], H - 46, 16, '#FFFFFF', FONT, 68)
    annotate(canvas, 'blanc.com.br', H - 46, 14, '#FFD67A', FONT_REG, 730)

    target = OUT / FILES[key]
    run(canvas, '-resize', f'{W}x{H}', '-strip', '-quality', '88', target)
    print(target.name, target.stat().st_size)


for key, config in CURATION.items():
    cover(key, config)
