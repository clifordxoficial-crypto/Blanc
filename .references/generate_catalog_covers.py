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
        'photo': 'images/hero-sala-inclusiva-hd.webp',
        'lead': 'POR AMBIENTE',
        'line': 'GUIA INTERATIVO',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Ensino fundamental e médio', 'Creche e pré-escola', 'Inclusão', 'Tecnologia e educação', 'Recreação e comunidade'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'completo': {
        'photo': 'images/catalogos/produtos/mobiliario.webp',
        'lead': 'TODO O PORTFÓLIO',
        'line': 'CATÁLOGO GERAL',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Mobiliário escolar', 'Estruturas e espaços', 'Inclusão', 'Recreação', 'Tecnologia assistiva'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'resumido': {
        'photo': 'images/catalogos/produtos/playgrounds.webp',
        'lead': 'VISÃO ESSENCIAL',
        'line': 'CATÁLOGO RESUMIDO',
        'edition': 'EDIÇÃO 2026',
        'highlights': ['Mobiliário escolar', 'Salas sensoriais', 'Tecnologia assistiva', 'Playgrounds', 'Materiais escolares'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'mobiliario': {
        'photo': 'images/catalogos/produtos/mobiliario.webp',
        'lead': 'CONJUNTOS ERGONÔMICOS',
        'line': 'MOBILIÁRIO ESCOLAR',
        'edition': 'DMX · 2026',
        'highlights': ['Conjuntos e carteiras', 'Mesas e poltronas', 'Acessórios e organização', 'Editora e pedagogia'],
        'palette': ('#EF3B42', '#2563C4', '#FFC845'),
    },
    'ecoclean': {
        'photo': 'images/catalogos/produtos/ecoclean.webp',
        'lead': 'LIMPEZA INTELIGENTE',
        'line': 'ECO MOBILI / ECOCLEAN',
        'edition': 'MARCA PRÓPRIA BLANC',
        'highlights': ['Linha de produtos', 'Kits e reposição', 'Modo de uso'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'colibri': {
        'photo': 'images/catalogos/produtos/colibri.webp',
        'lead': 'COMUNICAÇÃO ALTERNATIVA',
        'line': 'COLIBRI',
        'edition': 'TECNOLOGIA ASSISTIVA',
        'highlights': ['A linha completa', 'Colibri — acesso digital', 'Conversia — comunicação alternativa', 'Expressia — fala e aprendizagem', 'Conversia Link — escrita com os olhos'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'playgrounds': {
        'photo': 'images/catalogos/produtos/playgrounds.webp',
        'lead': 'RECRIAÇÃO EM ESCALA',
        'line': 'PLAYGROUNDS E BRINQUEDOS',
        'edition': 'FRESO · 2026',
        'highlights': ['Playgrounds', 'Playgrounds premium', 'Casinhas e chalés', 'Balanços', 'Escorregadores e gangorras'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'sala-sensorial': {
        'photo': 'images/catalogos/produtos/sala-sensorial.webp',
        'lead': 'ESTIMULAÇÃO SENSORIAL',
        'line': 'SALA MULTISSENSORIAL',
        'edition': 'SNOEZELEN · 2026',
        'highlights': ['Sala branca e sala negra', 'Equipamentos visuais', 'Equipamentos táteis', 'Interação e tecnologia', 'Luz e som'],
        'palette': ('#EF3B42', '#2563C4', '#FFC845'),
    },
    'real-touch': {
        'photo': 'images/catalogos/produtos/real-touch.webp',
        'lead': 'PROJEÇÃO QUE TOCA',
        'line': 'REAL TOUCH',
        'edition': 'TECNOLOGIA INTERATIVA',
        'highlights': ['Real Touch RT-10', 'Como funciona', 'Kits Real Touch', 'Projetor inteligente', 'Aplicações'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'clifordx': {
        'photo': 'images/catalogos/produtos/clifordx.webp',
        'lead': 'TECNOLOGIA PARA ESCOLAS',
        'line': 'CLIFORDX',
        'edition': 'GESTÃO E COMUNICAÇÃO',
        'highlights': ['Gestão da escola', 'Atendimento às famílias', 'Marketing para matrículas', 'Segurança escolar', 'Imagem e conteúdo'],
        'palette': ('#FFC845', '#2563C4', '#EF3B42'),
    },
    'ecostore': {
        'photo': 'images/catalogos/produtos/ecostore.webp',
        'lead': 'IDENTIDADE NO COTIDIANO',
        'line': 'ECO STORE',
        'edition': 'CATÁLOGO 2027',
        'highlights': ['Planejamento pedagógico', 'Higiene bucal', 'Estojos', 'Bolsas e mochilas', 'Recursos pedagógicos'],
        'palette': ('#EF3B42', '#FFC845', '#2563C4'),
    },
    'mozzer': {
        'photo': 'images/catalogos/produtos/mozzer.webp',
        'lead': 'APRENDIZADO EM MADEIRA',
        'line': 'APOIO PEDAGÓGICO',
        'edition': 'GRUPO MOZZER',
        'highlights': ['Mapas e painéis', 'Alfabetização e matemática'],
        'palette': ('#FFC845', '#F58250', '#2563C4'),
    },
    'pisos': {
        'photo': 'images/catalogos/produtos/pisos.webp',
        'lead': 'DESEMPENHO E SEGURANÇA',
        'line': 'PISOS MODULARES',
        'edition': 'SPORT BRAS · 2026',
        'highlights': ['Indoor ou Outdoor', 'Piso para playground', 'Quadras com piso modular', 'Travas antifurto'],
        'palette': ('#2563C4', '#EF3B42', '#FFC845'),
    },
    'robotica': {
        'photo': 'images/catalogos/produtos/robotica.webp',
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

COVER_TITLES = {
    'interativo': ('GUIA', 'INTERATIVO'),
    'completo': ('CATÁLOGO', 'GERAL'),
    'resumido': ('VISÃO', 'ESSENCIAL'),
    'mobiliario': ('MOBILIÁRIO', 'ESCOLAR'),
    'ecoclean': ('ECOCLEAN', 'LIMPEZA'),
    'colibri': ('COLIBRI', 'ASSISTIVA'),
    'playgrounds': ('PLAYGROUNDS', ''),
    'sala-sensorial': ('SALA', 'SENSORIAL'),
    'real-touch': ('REAL', 'TOUCH'),
    'clifordx': ('CLIFORDX', 'GESTÃO'),
    'ecostore': ('ECO', 'STORE'),
    'mozzer': ('GRUPO', 'MOZZER'),
    'pisos': ('PISOS', 'MODULARES'),
    'robotica': ('ROBÓTICA', 'EDUCACIONAL'),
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
    logo = ROOT / 'images' / 'logo-blanc-trimmed-clean.png'

    run('-size', f'{W}x{H}', 'xc:#FFFFFF', canvas)

    crop = config.get('crop')
    if crop:
        run(photo, '-crop', crop, '+repage', '-resize', f'{W}x620^', '-gravity', 'center',
            '-extent', f'{W}x620', WORK / (key + '-crop.png'))
    else:
        run(photo, '-resize', f'{W}x620^', '-gravity', 'center', '-extent', f'{W}x620',
            WORK / (key + '-crop.png'))
    run(canvas, WORK / (key + '-crop.png'), '-gravity', 'north',
        '-geometry', '+0+0', '-composite', canvas)
    run(canvas, '-fill', '#FFFFFF', '-draw', 'roundrectangle 44,32 284,110 12,12', canvas)
    logo_width = 216
    logo_resized = WORK / (key + '-logo.png')
    run(logo, '-resize', f'{logo_width}x', '-strip', logo_resized)
    run(canvas, logo_resized, '-gravity', 'northwest', '-geometry', '+58+41', '-composite', canvas)

    run(canvas, '-fill', accent, '-draw', 'rectangle 0,620 900,628', canvas)
    run(canvas, '-fill', '#FFFFFF', '-draw', 'rectangle 0,628 900,1273', canvas)

    title1, title2 = COVER_TITLES[key]
    title_size = fit_size(title1, 780, 68, 48)
    annotate(canvas, title1, 658, title_size, '#16203A', FONT, 60)
    y = 658 + title_size + 4
    if title2:
        size2 = fit_size(title2, 780, 68, 48)
        annotate(canvas, title2, y, size2, accent, FONT, 60)
        y += size2 + 24
    else:
        y += 18

    run(canvas, '-fill', accent, '-draw', f'roundrectangle 60,{y} 168,{y + 6} 3,3', canvas)
    y += 30
    annotate(canvas, config['lead'], y, 18, '#4B556B', FONT, 60)
    y += 36

    entries = content_entries(key, config, 4)
    entry_size = fit_size(max(entries, key=len), 530, 18, 13, FONT_REG)
    for item in entries:
        label = item.upper() if len(item) < 32 else item
        label = label[:44] + ('…' if len(label) > 44 else '')
        run(canvas, '-fill', '#F7F8FC', '-draw',
            f'roundrectangle 60,{y} 840,{y + 42} 8,8', canvas)
        run(canvas, '-fill', accent, '-draw',
            f'circle 84,{y + 21} 90,{y + 21}', canvas)
        annotate(canvas, label, y + 12, entry_size, '#16203A', FONT_REG, 110)
        y += 50

    strip_top = max(y + 12, 950)
    run(canvas, '-fill', '#F1F3F8', '-draw', f'rectangle 60,{strip_top} 840,{H - 48}', canvas)
    annotate(canvas, config['line'].upper(), strip_top + 12, 14, '#6B7285', FONT, 76)

    refs = index_entries(key, 3)
    if refs:
        col_width = 252
        for index, (label, ref) in enumerate(refs):
            x = 78 + index * col_width
            annotate(canvas, str(index + 1).zfill(2), strip_top + 40, 14, accent, FONT, x)
            compact = label.upper()[:20] + ('…' if len(label) > 20 else '')
            annotate(canvas, compact, strip_top + 60, 12, '#16203A', FONT_REG, x)
            annotate(canvas, 'PÁG. ' + ref, strip_top + 79, 11, '#6B7285', FONT_REG, x)

    run(canvas, '-fill', '#121A2E', '-draw', f'rectangle 0,{H - 36} {W},{H}', canvas)
    annotate(canvas, 'BLANC\'IE · INOVAÇÕES EDUCACIONAIS', H - 26, 12, '#FFFFFF', FONT_REG, 60)
    annotate(canvas, 'blanc.com.br', H - 26, 12, '#FFD67A', FONT_REG, 738)

    target = OUT / FILES[key]
    run(canvas, '-resize', f'{W}x{H}', '-strip', '-quality', '90', target)
    print(target.name, target.stat().st_size)


for key, config in CURATION.items():
    cover(key, config)
