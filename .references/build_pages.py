import json
from pathlib import Path
from urllib.parse import quote
import html as html_lib

s = Path('index.html').read_text()
h = s[:s.index('<main')]
if 'ENV_SUPABASE_ANON_KEY' not in h:
    key_marker = '<meta charset="UTF-8" />'
    s = s.replace(key_marker, key_marker + '\n' + "<script>window.ENV_SUPABASE_URL = 'https://yxylsiihvdcujdlsoufc.supabase.co'; window.ENV_SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl4eWxzaWlodmRjdWpkbHNvdWZjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU3MTU5OTEsImV4cCI6MjExMTI5MTk5MX0.GjsIX0aVq1Qmfv7uTe_RXchBxcQfoEkPgXaEjuflAmc';</script>\n", 1)
h = s[:s.index('</head>') + 7]
import re as _re
h = _re.sub(r'\n<link rel="canonical"[^>]*>', '', h)
h = _re.sub(r'\n<meta property="og:url"[^>]*>', '', h)
h = _re.sub(r'\n<meta property="og:image"[^>]*>', '', h)
h = _re.sub(r'\n<meta property="og:image:width"[^>]*>', '', h)
h = _re.sub(r'\n<meta property="og:image:height"[^>]*>', '', h)
h = _re.sub(r'\n<meta name="twitter:card"[^>]*>', '', h)
h = _re.sub(r'\n<link rel="icon"[^>]*>', '', h)
h = _re.sub(r'\n<link rel="apple-touch-icon"[^>]*>', '', h)
header = s[s.index('<header class="site-header">'):s.index('<main')]
header = header.replace('<a href="index.html" class="active" aria-current="page">Início</a>', '<a href="index.html" class="active">Início</a>')
header = header.replace('<a href="index.html" class="active" aria-current="page">Início</a>', '<a href="index.html" class="active">Início</a>')
footer = s[s.index('<footer class="site-footer">'):s.rindex('<script>')]
script = s[s.rindex('<script>'):s.index('</body>')]

extra = Path('.references/pages-base.css').read_text()

h = h.replace('</style>', extra + '\n</style>')

ORIG_TITLE = "<title>Blanc'IE | Mobiliário, Inclusão e Soluções Educacionais em todo o Brasil</title>"
ORIG_DESC = '<meta name="description" content="Blanc Inovações Educacionais: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos esportivos, robótica e Real Touch. Do projeto à entrega, em todo o Brasil." />'
ORIG_OG_TITLE = ORIG_TITLE.replace('<title>', '<meta property="og:title" content="').replace('</title>', '" />')
ORIG_OG_DESC = ORIG_DESC.replace('name="description"', 'property="og:description"')

CONFIG = "<script>window.ENV_SUPABASE_URL = 'https://yxylsiihvdcujdlsoufc.supabase.co'; window.ENV_SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl4eWxzaWlodmRjdWpkbHNvdWZjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU3MTU5OTEsImV4cCI6MjExMTI5MTk5MX0.GjsIX0aVq1Qmfv7uTe_RXchBxcQfoEkPgXaEjuflAmc';</script>"

def page(title, desc, active, body):
    hh = h.replace(ORIG_TITLE, '<title>' + title + '</title>').replace(ORIG_DESC, '<meta name="description" content="' + desc + '" />')
    hh = hh.replace(ORIG_OG_TITLE, '<meta property="og:title" content="' + title + '" />').replace(ORIG_OG_DESC, '<meta property="og:description" content="' + desc + '" />')
    url = 'https://www.oficialblanc.com.br/' + active
    og_img = 'https://www.oficialblanc.com.br/images/og-blanc.webp'
    hh = hh.replace('</head>', '<meta property="og:url" content="' + url + '" />\n<meta property="og:image" content="' + og_img + '" />\n<meta property="og:image:width" content="1200" />\n<meta property="og:image:height" content="630" />\n<meta name="twitter:card" content="summary_large_image" />\n<link rel="canonical" href="' + url + '" />\n<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png" />\n<link rel="icon" type="image/png" sizes="512x512" href="images/favicon-512.png" />\n<link rel="apple-touch-icon" href="images/apple-touch-icon.png" />\n</head>', 1)
    if 'ENV_SUPABASE_ANON_KEY' not in hh:
        hh = hh.replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n' + CONFIG, 1)
    hh_header = header
    for href in ['index.html', 'sobre.html', 'produtos.html', 'catalogos.html', 'solucoes.html', 'contato.html']:
        hh_header = hh_header.replace('<a href="' + href + '" class="active" aria-current="page">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" class="active">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" aria-current="page">', '<a href="' + href + '">')
    hh_header = hh_header.replace('<a href="' + active + '">', '<a href="' + active + '" class="active" aria-current="page">', 1)
    return hh + hh_header + body.replace('<main>', '<main id="conteudo">', 1) + '\n</main>\n\n' + footer + script + '</body>\n</html>\n'

arrow = '<svg class="svg-i" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
check = '<svg class="svg-i" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></svg>'

sobre_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Inovação educacional com presença, escuta e propósito.</h1><p class="lead">A Blanc Inovações Educacionais — Blanc'IE — transforma espaços de aprendizagem, inclusão e convivência. Somos parceiros de escolas e instituições em todo o Brasil, do primeiro desenho à entrega final.</p><div class="crumbs"><a href="index.html">Início</a> / Sobre</div></div></section>
<section class="section"><div class="wrap split">
  <div class="reveal"><h2>Um braço da indústria dentro da escola</h2><p class="lead">Atuamos como extensão da própria indústria na grande maioria das nossas linhas. Essa proximidade nos permite unir duas coisas que raramente caminham juntas: preço direto de fábrica e atendimento verdadeiramente consultivo.</p><p class="lead">Cada projeto começa pela escuta. Entendemos o espaço, o público e a proposta pedagógica antes de indicar qualquer produto. O resultado é um ambiente que funciona no dia a dia — seguro, acessível e durável.</p><ul class="feature-list"><li>''' + check + '''<span><strong>Escola pública e privada:</strong> soluções para diferentes realidades orçamentárias e pedagógicas.</span></li><li>''' + check + '''<span><strong>Poder público:</strong> atendimento a prefeituras e secretarias de educação com especificação técnica.</span></li><li>''' + check + '''<span><strong>Inclusão:</strong> produtos e projetos para APAEs, neurodivergência e acessibilidade.</span></li></ul></div>
  <div class="image-card image-card--full reveal"><img src="images/hero-sala-inclusiva-hd.webp" alt="Crianças desenhando em mesa modular colorida Blanc'IE" loading="lazy" width="1086" height="920" /></div>
</div>
<div class="wrap stats-grid">
  <div class="stat-box reveal"><strong>8</strong><span>linhas de produtos e soluções integradas</span></div>
  <div class="stat-box reveal"><strong>BR</strong><span>atendimento consultivo em todo o Brasil</span></div>
  <div class="stat-box reveal"><strong>100%</strong><span>do projeto ao acompanhamento final</span></div>
</div>
</section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><h2>O que nos guia todos os dias</h2></div></div>
<div class="solutions-grid">
  <div class="solution-card reveal"><div class="solution-body"><h3>Acessibilidade de verdade</h3><p>Não tratamos inclusão como acessório. Do tampo tátil em Braille à comunicação por olhar, buscamos autonomia para cada estudante.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Qualidade que permanece</h3><p>Produtos pensados para o uso intensivo da rotina escolar: resistência, segurança e manutenção simples.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Relação de confiança</h3><p>Acompanhamos gestores e educadores antes, durante e depois da entrega. Cada espaço é um relacionamento de longo prazo.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Preço com transparência</h3><p>Como braço extensor da indústria, entregamos valor direto de fábrica sem abrir mão do suporte técnico.</p></div></div>
</div></div></section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><h2>Como uma parceria Blanc'IE acontece</h2></div><p class="lead">O processo é simples e transparente. Você participa das decisões e recebe suporte técnico em cada etapa.</p></div>
<div class="steps">
<div class="step reveal"><h3>1. Conversa inicial</h3><p>Conte o que a instituição precisa, o público atendido e o prazo desejado.</p></div>
<div class="step reveal"><h3>2. Visita e diagnóstico</h3><p>Analisamos o espaço e as rotinas para indicar configurações realmente adequadas.</p></div>
<div class="step reveal"><h3>3. Proposta e aprovação</h3><p>Você recebe os produtos, as opções de especificação e os valores para decidir com segurança.</p></div>
<div class="step reveal"><h3>4. Entrega e acompanhamento</h3><p>Acompanhamos a implantação e seguimos disponíveis para ajustes e próximas fases.</p></div>
</div></div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Conheça as soluções que preparamos para a sua instituição</h2><p>Veja o catálogo completo ou converse com a nossa equipe sobre o seu projeto.</p></div><a class="btn btn-light" href="contato.html">Falar com a Blanc'IE ''' + arrow + '''</a></div></section>
'''
Path('sobre.html').write_text(page("Sobre a Blanc'IE | Inovações Educacionais em todo o Brasil", 'Conheça a Blanc Inovações Educacionais, que transforma espaços de aprendizagem e inclusão em escolas, prefeituras e APAEs em todo o Brasil.', 'sobre.html', sobre_body))

items = [
 ('mobiliario', 'MOBILIÁRIO', 'Mobiliário Escolar, Corporativo e Inclusivo', 'images/mobiliario-sala-leitura.webp', 'Mesas e cadeiras para salas de aula, refeitórios e bibliotecas, conjuntos do professor, armários, estantes e soluções completas de organização. Também desenvolvemos o conjunto sensorial com tampo tátil que traz o alfabeto completo e os números de 0 a 9 em alto relevo e em Braille, permitindo o aprendizado pelo toque.', ['Conjuntos escolares', 'Refeitórios e bibliotecas', 'Armários e estantes', 'Tampo tátil e Braille']),
 ('sensorial', 'INCLUSÃO', 'Salas Sensoriais — Método Snoezelen', 'images/sala-sensorial-snoezelen.webp', 'Projetos completos voltados para inclusão, neurodivergência e regulação sensorial. Planejamos cada elemento do ambiente para acolher, estimular e acalmar, respeitando o ritmo e as necessidades de cada estudante.', ['Projeto completo', 'Estimulação multisensorial', 'Regulação sensorial', 'Acessibilidade e segurança']),
 ('assistiva', 'ACESSIBILIDADE', 'Tecnologia Assistiva e Comunicação Alternativa', 'images/tecnologia-assistiva.webp', 'Soluções de acessibilidade e comunicação por movimentos da cabeça, gestos faciais e olhar. Contamos ainda com aplicativos de comunicação alternativa e atividades adaptadas para inclusão e aprendizagem.', ['Comunicação por olhar', 'Gestos faciais e cabeça', 'Apps de comunicação alternativa', 'Atividades adaptadas']),
 ('playgrounds', 'RECREAÇÃO', 'Playgrounds, Recreação e Áreas Externas', 'images/playground-modular.webp', 'Linha completa para crianças a partir de 2 anos, com playgrounds modulares que permitem ao cliente comprar um modelo inicial e expandir a estrutura ao longo do tempo. Também oferecemos casinhas, bancos de jardim e diversos itens recreativos.', ['Playgrounds modulares', 'Expansão por etapas', 'Casinhas e bancos', 'Áreas externas']),
 ('pedagogicos', 'PEDAGÓGICO', 'Materiais Escolares e Apoio Pedagógico', 'images/materiais-escolares.webp', 'Agendas, diários, fichários, cadernos ecológicos, brinquedoteca e recursos para contação de histórias. Personalização para a identidade de cada instituição.', ['Agendas e diários', 'Fichários docentes', 'Brinquedoteca', 'Recursos de contação de histórias']),
 ('pisos', 'ESPORTE', 'Pisos Esportivos e Emborrachados', 'images/pisos-esportivos.webp', 'Pisos modulares para quadras e pisos de absorção de impacto para playgrounds. Uma base segura para o esporte, a recreação e o brincar com tranquilidade.', ['Pisos modulares para quadras', 'Absorção de impacto', 'Áreas de playground', 'Instalação acompanhada']),
 ('robotica', 'TECH & BRINCAR', 'Brinquedos Pedagógicos e Robótica', 'images/robotica-brinquedos.webp', 'Jogos, brinquedos educativos em madeira e kits Modelix que unem brincar, experimentar e aprender — da educação infantil ao ensino médio.', ['Jogos e brinquedos em madeira', 'Kits Modelix', 'AVA Modelix', 'Aprendizagem pela prática']),
 ('real-touch', 'INTERATIVIDADE', 'Real Touch', 'images/real-touch.webp', 'Dispositivo que transforma a projeção em qualquer superfície, como parede ou chão, e também a própria TV em um ambiente interativo sensível ao toque — sem depender da compra de uma tela interativa pronta.', ['Projeção interativa', 'Parede e chão', 'TV sensível ao toque', 'Sem tela interativa dedicada']),
]

nav = ''.join('<a href="#' + i[0] + '">' + i[2].split(' — ')[0][:32] + '</a>' for i in items)
CAT_BY_KEY = {
    'mobiliario': 'mobiliario',
    'sensorial': 'sala-sensorial',
    'assistiva': 'colibri',
    'playgrounds': 'playgrounds',
    'pedagogicos': 'ecostore',
    'pisos': 'pisos',
    'robotica': 'robotica',
    'real-touch': 'real-touch',
}
FULL_FIT_KEYS = {'playgrounds'}
cat_parts = []
for i in items:
    chips = ' '.join('<span class="chip">' + c + '</span>' for c in i[5])
    catalogo = CAT_BY_KEY.get(i[0], '')
    catalogo_link = ('<a class="btn btn-primary" href="catalogos.html#catalogo-' + catalogo + '">Ver ficha no catálogo</a> ' if catalogo else '')
    full_cls = ' catalog-thumb--full' if i[0] in FULL_FIT_KEYS else ''
    img_h = '800' if i[0] in FULL_FIT_KEYS else '1200'
    thumb_img_w, thumb_img_h = '1200', img_h
    thumb_alt = i[2]
    if i[0] == 'mobiliario':
        thumb_img_w, thumb_img_h = '1412', '1114'
        thumb_alt = 'Sala de aula com mesas e cadeiras verdes e estantes de livros'
    cat_parts.append(
        '<article class="catalog-item reveal" id="' + i[0] + '">'
        '<div class="catalog-thumb' + full_cls + '"><img src="' + i[3] + '" alt="' + thumb_alt + '" loading="lazy" width="' + thumb_img_w + '" height="' + thumb_img_h + '" /></div>'
        '<div class="catalog-copy"><span class="product-index">' + i[1] + '</span>'
        '<h2>' + i[2] + '</h2><p>' + i[4] + '</p>'
        '<div class="chip-row">' + chips + '</div>'
        '<a class="product-link" href="contato.html">Solicitar informações sobre esta linha ' + arrow + '</a>'
        '<div class="catalogo-links" style="margin-top:1rem;display:flex;gap:.5rem;flex-wrap:wrap">' + catalogo_link + '</div></div></article>'
    )
cat = ''.join(cat_parts)


def esc(value):
    return html_lib.escape(str(value), quote=True)

# ---- Catálogo interativo de Mobiliário Escolar (DMX) ----
mob_products = json.loads(Path('.references/mobiliario-products.json').read_text())
mob_cats = []
for p in mob_products:
    if p['cat'] not in mob_cats:
        mob_cats.append(p['cat'])
mob_cards = []
for idx, p in enumerate(mob_products):
    sizes = ('<span class="mob-sizes">' + esc(p['sizes']) + '</span>') if p['sizes'] else ''
    mob_cards.append(
        '<article class="mob-card reveal" data-cat="' + esc(p['cat']) + '" data-name="' + esc(p['name'].lower()) + ' ' + esc(p['desc'].lower()) + '">'
        '<button class="mob-photo" type="button" data-zoom="' + str(idx) + '" aria-label="Ampliar ' + esc(p['name']) + '">'
        '<img src="' + p['img'] + '" alt="' + esc(p['name']) + '" loading="lazy" width="848" height="848" />'
        '</button>'
        '<div class="mob-info"><span class="mob-cat">' + esc(p['cat']) + '</span>'
        '<h3>' + esc(p['name']) + '</h3>'
        '<p>' + esc(p['desc']) + '</p>' + sizes +
        '<div class="mob-actions"><a class="product-link" href="contato.html">Solicitar orçamento ' + arrow + '</a></div>'
        '</div></article>'
    )
mob_filters = '<button class="mob-filter" type="button" data-cat="todos" aria-pressed="true">Todos <span>' + str(len(mob_products)) + '</span></button>' + ''.join(
    '<button class="mob-filter" type="button" data-cat="' + esc(c) + '" aria-pressed="false">' + esc(c) + ' <span>' + str(sum(1 for p in mob_products if p['cat'] == c)) + '</span></button>'
    for c in mob_cats
)
mob_zoom_data = json.dumps(mob_products, ensure_ascii=False).replace('</', '<\\\\/')

mobiliario_interativo = '''
<section class="section mob-section" id="catalogo-mobiliario">
<div class="wrap">
<div class="mob-head">
<div><span class="product-index">CATÁLOGO INTERATIVO · DMX MÓVEIS</span>
<h2>Mobiliário Escolar, peça por peça.</h2>
<p class="lead">Explore a linha completa DMX: filtre por categoria, amplie cada peça e solicite o orçamento do que a sua escola precisa.</p></div>
<label class="mob-search-label" for="mobSearch">Busque por produto
<input id="mobSearch" type="search" class="mob-search" placeholder="Ex.: pentágono, refeitório, armário…" /></label>
</div>
<div class="mob-filters" id="mobFilters">''' + mob_filters + '''</div>
<p class="mob-count" id="mobCount" aria-live="polite">''' + str(len(mob_products)) + ''' produtos</p>
<div class="mob-grid" id="mobGrid">''' + ''.join(mob_cards) + '''</div>
<p class="mob-empty" id="mobEmpty" hidden>Nenhum produto encontrado para essa busca. Limpe o filtro ou fale com a nossa equipe.</p>
<div class="mob-cta"><p><strong>Não achou o que procura?</strong> Trabalhamos com a linha completa DMX e especificamos o projeto sob medida.</p><a class="btn btn-primary" href="contato.html">Falar com um especialista ''' + arrow + '''</a></div>
</div>
</section>
<div class="mob-lightbox" id="mobLightbox" role="dialog" aria-modal="true" aria-label="Visualização ampliada do produto" hidden>
<button class="mob-lightbox-close" type="button" aria-label="Fechar">×</button>
<button class="mob-lightbox-nav mob-lightbox-prev" type="button" aria-label="Produto anterior">‹</button>
<img id="mobLightboxImg" src="" alt="" />
<button class="mob-lightbox-nav mob-lightbox-next" type="button" aria-label="Próximo produto">›</button>
<div class="mob-lightbox-caption"><strong id="mobLightboxName"></strong><span id="mobLightboxDesc"></span></div>
</div>
'''

mobiliario_css = '''
  .mob-section { background: var(--soft); }
  .mob-head { display: flex; flex-wrap: wrap; gap: 1.5rem; align-items: end; justify-content: space-between; margin-bottom: 1.6rem; }
  .mob-head h2 { margin-top: .4rem; }
  .mob-head .lead { max-width: 560px; margin-top: .8rem; }
  .mob-search-label { display: grid; gap: .4rem; font-size: .8rem; font-weight: 700; color: var(--muted-strong); min-width: min(320px, 100%); }
  .mob-search { padding: .85rem 1.05rem; border: 1px solid var(--border-soft); border-radius: 12px; font: inherit; font-size: .92rem; background: #fff; }
  .mob-search:focus { outline: none; border-color: var(--laranja-texto); box-shadow: 0 0 0 3px rgba(232,96,12,.12); }
  .mob-filters { display: flex; flex-wrap: wrap; gap: .5rem; margin-bottom: .8rem; }
  .mob-filter { border: 1px solid var(--border-soft); background: #fff; border-radius: 999px; padding: .5rem .95rem; font: inherit; font-size: .82rem; font-weight: 600; color: var(--muted-strong); cursor: pointer; transition: all .2s; }
  .mob-filter span { opacity: .6; font-weight: 500; margin-left: .25rem; }
  .mob-filter:hover { border-color: var(--laranja); color: var(--laranja-texto); }
  .mob-filter[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: #fff; }
  .mob-filter[aria-pressed="true"] span { opacity: .8; }
  .mob-count { font-size: .82rem; color: var(--muted-strong); margin: 0 0 1.2rem; }
  .mob-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.1rem; }
  .mob-card { background: #fff; border: 1px solid var(--line); border-radius: 18px; overflow: hidden; display: flex; flex-direction: column; transition: transform .25s, box-shadow .25s; }
  .mob-card:hover { transform: translateY(-4px); box-shadow: 0 16px 38px rgba(0,0,0,.09); }
  .mob-card[data-hidden="true"] { display: none; }
  .mob-photo { display: block; width: 100%; border: 0; padding: 0; background: #fff; cursor: zoom-in; overflow: hidden; aspect-ratio: 1; }
  .mob-photo img { width: 100%; height: 100%; object-fit: contain; transition: transform .45s; }
  .mob-card:hover .mob-photo img { transform: scale(1.05); }
  .mob-info { padding: 1.05rem 1.15rem 1.2rem; display: flex; flex-direction: column; gap: .45rem; flex: 1; }
  .mob-cat { font-family: 'Geist', sans-serif; font-size: .68rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--laranja-texto); }
  .mob-info h3 { font-size: 1.02rem; margin: 0; }
  .mob-info p { font-size: .84rem; color: var(--muted); line-height: 1.55; margin: 0; flex: 1; }
  .mob-sizes { font-size: .74rem; color: var(--muted-strong); background: var(--soft); border-radius: 8px; padding: .35rem .6rem; align-self: flex-start; }
  .mob-actions { margin-top: .5rem; }
  .mob-empty { text-align: center; color: var(--muted); padding: 2.5rem 1rem; font-size: .95rem; }
  .mob-cta { margin-top: 2.2rem; background: var(--ink); color: #fff; border-radius: 20px; padding: 1.6rem 1.8rem; display: flex; flex-wrap: wrap; gap: 1rem; align-items: center; justify-content: space-between; }
  .mob-cta p { margin: 0; font-size: .95rem; }
  .mob-lightbox { position: fixed; inset: 0; z-index: 90; background: rgba(15,20,35,.92); display: flex; align-items: center; justify-content: center; padding: 2rem; }
  .mob-lightbox[hidden] { display: none; }
  .mob-lightbox img { max-width: min(78vw, 900px); max-height: 78vh; object-fit: contain; background: #fff; border-radius: 14px; padding: 1.2rem; }
  .mob-lightbox-close { position: absolute; top: 1.2rem; right: 1.4rem; background: rgba(255,255,255,.12); color: #fff; border: 0; border-radius: 50%; width: 44px; height: 44px; font-size: 1.5rem; cursor: pointer; }
  .mob-lightbox-close:hover { background: rgba(255,255,255,.25); }
  .mob-lightbox-nav { position: absolute; top: 50%; transform: translateY(-50%); background: rgba(255,255,255,.12); color: #fff; border: 0; border-radius: 50%; width: 48px; height: 48px; font-size: 1.8rem; cursor: pointer; line-height: 1; }
  .mob-lightbox-nav:hover { background: rgba(255,255,255,.25); }
  .mob-lightbox-prev { left: 1.4rem; }
  .mob-lightbox-next { right: 1.4rem; }
  .mob-lightbox-caption { position: absolute; bottom: 1.4rem; left: 50%; transform: translateX(-50%); background: rgba(255,255,255,.95); border-radius: 12px; padding: .7rem 1.2rem; text-align: center; max-width: min(90vw, 560px); }
  .mob-lightbox-caption strong { display: block; font-size: .95rem; }
  .mob-lightbox-caption span { font-size: .8rem; color: var(--muted); }
  @media (max-width: 1080px) { .mob-grid { grid-template-columns: repeat(3, 1fr); } }
  @media (max-width: 760px) { .mob-grid { grid-template-columns: repeat(2, 1fr); } .mob-lightbox img { max-width: 86vw; } .mob-lightbox-nav { width: 40px; height: 40px; } }
  @media (max-width: 480px) { .mob-grid { grid-template-columns: 1fr; } }
'''

mobiliario_js = '''
<script>
(function () {
  var grid = document.getElementById('mobGrid');
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.mob-card'));
  var search = document.getElementById('mobSearch');
  var count = document.getElementById('mobCount');
  var empty = document.getElementById('mobEmpty');
  var activeCat = 'todos';
  function normalize(v) { return String(v).toLowerCase().normalize('NFD').replace(/[\\\\u0300-\\\\u036f]/g, ''); }
  function apply() {
    var term = search ? normalize(search.value.trim()) : '';
    var visible = 0;
    cards.forEach(function (card) {
      var okCat = activeCat === 'todos' || card.dataset.cat === activeCat;
      var okTerm = !term || normalize(card.dataset.name).indexOf(term) !== -1;
      var show = okCat && okTerm;
      card.dataset.hidden = String(!show);
      if (show) visible += 1;
    });
    if (count) count.textContent = visible + (visible === 1 ? ' produto' : ' produtos');
    if (empty) empty.hidden = visible !== 0;
  }
  document.querySelectorAll('.mob-filter').forEach(function (btn) {
    btn.addEventListener('click', function () {
      activeCat = btn.dataset.cat;
      document.querySelectorAll('.mob-filter').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      apply();
    });
  });
  if (search) search.addEventListener('input', apply);

  var products = ''' + mob_zoom_data + ''';
  var lb = document.getElementById('mobLightbox');
  var lbImg = document.getElementById('mobLightboxImg');
  var lbName = document.getElementById('mobLightboxName');
  var lbDesc = document.getElementById('mobLightboxDesc');
  var current = 0;
  var visibleIdx = function () { return cards.map(function (c, i) { return c.dataset.hidden === 'true' ? -1 : i; }).filter(function (i) { return i >= 0; }); };
  function show(idx) {
    current = idx;
    var p = products[idx];
    lbImg.src = p.img;
    lbImg.alt = p.name;
    lbName.textContent = p.name;
    lbDesc.textContent = p.desc + (p.sizes ? ' · ' + p.sizes : '');
  }
  function open(idx) { show(idx); lb.hidden = false; document.body.style.overflow = 'hidden'; }
  function close() { lb.hidden = true; document.body.style.overflow = ''; }
  function step(dir) {
    var vis = visibleIdx();
    if (!vis.length) return;
    var pos = vis.indexOf(current);
    var next = vis[(pos + dir + vis.length) % vis.length];
    show(next);
  }
  grid.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-zoom]');
    if (btn) open(parseInt(btn.dataset.zoom, 10));
  });
  lb.addEventListener('click', function (e) {
    if (e.target === lb || e.target.classList.contains('mob-lightbox-close')) close();
    else if (e.target.classList.contains('mob-lightbox-prev')) step(-1);
    else if (e.target.classList.contains('mob-lightbox-next')) step(1);
  });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') step(-1);
    else if (e.key === 'ArrowRight') step(1);
  });
})();
</script>
'''

produtos_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Oito linhas para equipar cada ambiente de aprendizagem.</h1><p class="lead">Esta página resume as famílias de soluções. Para nomes de produtos, marcas e fichas técnicas, acesse as <a href="catalogos.html">fichas dos catálogos</a>.</p><div class="crumbs"><a href="index.html">Início</a> / Produtos</div></div></section>
<section class="section"><div class="wrap catalog-layout">
<aside class="catalog-aside"><h2>Navegue pelo catálogo</h2><nav aria-label="Linhas de produto">''' + nav + '''</nav><a class="btn btn-primary" href="contato.html">Solicitar orçamento ''' + arrow + '''</a><a class="btn btn-outline" style="margin-top:.7rem;width:100%" href="catalogos.html">Ver catálogos ''' + arrow + '''</a></aside>
<div>''' + cat + '''</div>
</div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Precisa de uma especificação personalizada?</h2><p>Nossa equipe técnica ajuda a combinar linhas e definir a configuração ideal para o seu espaço.</p></div><a class="btn btn-light" href="contato.html">Falar com um especialista ''' + arrow + '''</a></div></section>
'''
produtos_body = produtos_body.replace('<section class="cta-band">', mobiliario_interativo + '<section class="cta-band">')
produtos_body = produtos_body + mobiliario_js
extra = extra + mobiliario_css

produtos_html = page("Catálogo de Produtos | Blanc'IE", "Catálogo completo Blanc'IE: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos, robótica e Real Touch.", 'produtos.html', produtos_body)
produtos_html = produtos_html.replace('</style>', mobiliario_css + '\n</style>', 1)
Path('produtos.html').write_text(produtos_html)

sols = [
 ('Sala de aula inclusiva', 'images/mobiliario-inclusivo.webp', 'Mobiliário ergonômico, conjuntos sensoriais com Braille e recursos de comunicação alternativa para garantir participação de todos.', ['Mesas e cadeiras adaptáveis', 'Tampo tátil em alto relevo e Braille', 'Tecnologia assistiva', 'Organização e estantes']),
 ('Sala sensorial e acolhimento', 'images/sala-sensorial-snoezelen.webp', 'Ambientes Snoezelen completos para regulação sensorial, com projeto, elementos e instalação acompanhada.', ['Método Snoezelen', 'Estimulação visual, tátil e auditiva', 'Segurança e acolhimento', 'Projeto sob medida']),
 ('Áreas externas e recreação', 'images/playground-modular.webp', 'Playgrounds modulares que crescem com o tempo, pisos de absorção de impacto e mobiliário de jardim.', ['Playgrounds a partir de 2 anos', 'Expansão modular', 'Bancos e casinhas', 'Pisos emborrachados']),
 ('Quadras e esporte', 'images/pisos-esportivos.webp', 'Pisos modulares e emborrachados para quadras seguras, com durabilidade para uso escolar intensivo.', ['Pisos modulares', 'Alta absorção de impacto', 'Demarcações esportivas', 'Suporte na especificação']),
 ('Laboratório de tecnologia e robótica', 'images/robotica-brinquedos.webp', 'Kits de robótica, brinquedos pedagógicos em madeira e equipamentos que transformam a teoria em experiência.', ['Robótica educativa', 'Brinquedos em madeira', 'Atividades adaptadas', 'Real Touch interativo']),
 ('Gestão pedagógica e rotina docente', 'images/materiais-escolares.webp', 'Materiais personalizados que organizam a rotina de professores e estudantes com identidade da escola.', ['Agendas e diários', 'Fichários docentes', 'Cadernos ecológicos', 'Recursos lúdicos']),
]
solparts = []
for so in sols:
    lis = ''.join('<li>' + x + '</li>' for x in so[3])
    full_cls = ' solution-card--full' if so[0] == 'Áreas externas e recreação' else ''
    img_h = '800' if so[0] == 'Áreas externas e recreação' else '1200'
    solparts.append(
        '<article class="solution-card' + full_cls + ' reveal"><img src="' + so[1] + '" alt="' + so[0] + '" loading="lazy" width="1200" height="' + img_h + '" />'
        '<div class="solution-body"><h3>' + so[0] + '</h3><p>' + so[2] + '</p><ul>' + lis + '</ul>'
        '<a class="product-link" style="margin-top:1.2rem" href="contato.html">Planejar este ambiente ' + arrow + '</a></div></article>'
    )
solcards = ''.join(solparts)

solucoes_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Do projeto à entrega: o espaço inteiro pensado como uma experiência.</h1><p class="lead">Mais do que fornecer produtos, combinamos linhas, atendimento técnico e especificação para que cada ambiente cumpra seu papel pedagógico.</p><div class="crumbs"><a href="index.html">Início</a> / Soluções</div></div></section>
<section class="section"><div class="wrap"><div class="head-row reveal"><div><h2>Escolha o desafio. Nós ajudamos a desenhar a resposta.</h2></div><p class="lead">Cada solução pode ser adaptada à realidade da instituição, ao público atendido e ao investimento disponível.</p></div><div class="solutions-grid">''' + solcards + '''</div></div></section>
<section class="section process"><div class="wrap split"><div class="reveal"><h2>Um projeto integrado, com um único interlocutor</h2><p class="lead">Você não precisa coordenar diversos fornecedores. A Blanc'IE acompanha diagnóstico, especificação, fabricação, entrega e implantação em cada uma das soluções.</p><ul class="feature-list"><li>''' + check + '''<span>Diagnóstico do espaço e das necessidades reais da equipe pedagógica.</span></li><li>''' + check + '''<span>Combinação de produtos das nossas oito linhas conforme o objetivo do ambiente.</span></li><li>''' + check + '''<span>Preço direto de fábrica na maior parte das linhas, com transparência desde o início.</span></li><li>''' + check + '''<span>Acompanhamento técnico na entrega e nas etapas seguintes.</span></li></ul></div><div class="image-card reveal"><img src="images/sala-sensorial-snoezelen.webp" alt="Sala sensorial Snoezelen implantada pela Blanc'IE" loading="lazy" /></div></div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Tem um espaço para transformar?</h2><p>Conte sua ideia. Devolvemos uma proposta consultiva com as melhores opções para a sua instituição.</p></div><a class="btn btn-light" href="contato.html">Iniciar um projeto ''' + arrow + '''</a></div></section>
'''
Path('solucoes.html').write_text(page("Soluções por Ambiente | Blanc'IE", "Soluções Blanc'IE para salas de aula inclusivas, salas sensoriais, áreas externas, quadras, robótica e rotina pedagógica, do projeto à entrega.", 'solucoes.html', solucoes_body))

contato_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Vamos conversar sobre o seu projeto?</h1><p class="lead">Preencha o formulário com os detalhes da sua necessidade. Nossa equipe entra em contato para entender o espaço, indicar soluções e preparar uma proposta.</p><div class="crumbs"><a href="index.html">Início</a> / Contato</div></div></section>
<section class="section"><div class="wrap contact-grid">
<div class="contact-info reveal"><h2>Uma conversa é o primeiro passo</h2><p class="lead">Atendemos escolas públicas e privadas, prefeituras, secretarias de educação, APAEs e instituições em todo o Brasil. Quanto mais contexto você nos der, mais precisa será a nossa proposta.</p>
<div class="contact-points">
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M4 5h16v14H4zM4 7l8 6 8-6"/></svg></div><div><strong>Orçamentos e especificações</strong><span>Envie a lista de itens, medidas do espaço e prazo desejado. Retornamos com uma proposta consultiva.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg></div><div><strong>Atendimento em todo o Brasil</strong><span>Planejamento, entrega e acompanhamento para instituições de todas as regiões do país.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M12 3l8 4v6c0 5-3.4 7.6-8 9-4.6-1.4-8-4-8-9V7zM9 12l2 2 4-4"/></svg></div><div><strong>Preço direto de fábrica</strong><span>Na maior parte das linhas, você compra sem intermediários e conta com suporte técnico da nossa equipe.</span></div></div>
</div>
<p style="margin-top:2rem"><a class="btn btn-outline" href="catalogos.html">Ver catálogo antes de solicitar ''' + arrow + '''</a></p>
</div>
<div class="form-card reveal"><h3>Solicite uma proposta</h3><p>Preencha todos os campos abaixo para gerar o seu pedido em PDF.</p>
<form id="quoteForm" novalidate>
<div class="field-row"><div class="field"><label for="nome">Nome completo *</label><input id="nome" name="nome" type="text" autocomplete="name" placeholder="Como podemos te chamar?" required /><span class="field-error" id="erro-nome" role="alert">Informe seu nome.</span></div><div class="field"><label for="instituicao">Instituição *</label><input id="instituicao" name="instituicao" type="text" autocomplete="organization" placeholder="Escola, prefeitura, APAE..." required /><span class="field-error" id="erro-instituicao" role="alert">Informe a instituição.</span></div></div>
<div class="field-row"><div class="field"><label for="email">E-mail *</label><input id="email" name="email" type="email" autocomplete="email" placeholder="voce@instituicao.com.br" required /><span class="field-error" id="erro-email" role="alert">Informe um e-mail válido.</span></div><div class="field"><label for="telefone">Telefone *</label><input id="telefone" name="telefone" type="tel" autocomplete="tel" placeholder="(00) 00000-0000" required /><span class="field-error" id="erro-telefone" role="alert">Informe um telefone para contato.</span></div></div>
<div class="field"><label for="cnpj">CNPJ *</label><input id="cnpj" name="cnpj" type="text" inputmode="numeric" autocomplete="off" placeholder="00.000.000/0000-00" maxlength="18" required /><span class="field-error" id="erro-cnpj" role="alert">Informe um CNPJ válido.</span></div>
<div class="field"><label for="interesse">O que você precisa? *</label><select id="interesse" name="interesse" required><option value="">Selecione uma opção</option><option>Mobiliário escolar, corporativo e inclusivo</option><option>Sala sensorial Snoezelen</option><option>Tecnologia assistiva e comunicação alternativa</option><option>Playgrounds e áreas externas</option><option>Materiais e recursos pedagógicos</option><option>Pisos esportivos e emborrachados</option><option>Brinquedos pedagógicos e robótica</option><option>Real Touch</option><option>Projeto completo / múltiplas linhas</option><option>Catálogo específico / produto identificado</option></select><span class="field-error" id="erro-interesse" role="alert">Selecione uma opção.</span></div>
<div class="field"><label for="mensagem">Conte mais sobre o projeto *</label><textarea id="mensagem" name="mensagem" placeholder="Quantidade de alunos, tamanho do espaço, prazo e demais informações..." required></textarea><span class="field-error" id="erro-mensagem" role="alert">Descreva um pouco sobre o projeto.</span></div>
<button class="btn btn-primary" type="submit">Enviar solicitação ''' + arrow + '''</button>

</form>
<div class="form-success" id="formSuccess" role="status" aria-live="polite"><strong>Solicitação registrada!</strong><br />Obrigado pelo contato. Nossa equipe retornará em breve para conversar sobre o seu projeto.</div>
</div>
</div></section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><h2>O que vale registrar na sua mensagem</h2></div><p class="lead">Alguns detalhes aceleram o diagnóstico e deixam a proposta mais próxima do que a sua instituição realmente precisa.</p></div>
<div class="path-grid">
<div class="path-card reveal"><span class="product-index">ESPAÇO</span><h3>Onde será implantado</h3><p>Informe o tipo de ambiente, a área disponível e se já existe mobiliário a manter ou substituir.</p></div>
<div class="path-card reveal"><span class="product-index">PÚBLICO</span><h3>Quem vai utilizar</h3><p>Descreva a faixa etária, a quantidade de estudantes e eventuais necessidades de acessibilidade.</p></div>
<div class="path-card reveal"><span class="product-index">PRAZO</span><h3>Quando precisa estar pronto</h3><p>Compartilhe a data desejada e se a entrega será feita por etapas. Você também pode consultar o catálogo antes.</p></div>
</div></div></section>
'''
# --- Biblioteca de catálogos (PDFs canônicos) ---
lib_catalogs = [

('Mobiliário Escolar — DMX', 'Conjuntos reguláveis, híbridos, pentágono, refeitórios, estantes, armários e poltronas para diferentes faixas etárias.', 'Catalogo_Blanc_01_Mobiliario_Escolar.pdf', ['DMX Móveis Escolares', 'Conjuntos escolares', 'Armários e estantes'], 'images/catalogos/mobiliario.webp'),
('Eco Mobili / EcoClean', 'Linha de limpeza e conservação de mobiliário: spray, refil e galão, com embalagens recicláveis.', 'Catalogo_Eco_Mobili_Blanc_sem_valores.pdf', ['Biodegradável', 'Sem enxágue', 'Marca própria Blanc'], 'images/catalogos/ecoclean.webp'),
('Colibri Interfaces', 'Mouse de cabeça, comunicador por olhar, aplicativo de CAA e escrita por webcam para inclusão e comunicação alternativa.', 'Catalogo-Colibri-Blanc.pdf', ['Colibri', 'Conversia', 'Expressia', 'Conversia Link'], 'images/catalogos/colibri.webp'),
('Playgrounds e Brinquedos — Freso', 'Playgrounds modulares, casinhas, túneis, balanços e brinquedos recreativos para áreas externas.', 'Catalogo_Blanc_02_Playgrounds_e_Brinquedos.pdf', ['Freso', 'Mini Mundo', 'Dinoplay', 'Gira-Gira'], 'images/catalogos/playgrounds.webp'),
('Sala Multissensorial','Sala branca, sala negra, coluna de bolhas, fibras ópticas, piso interativo e formação da equipe.', 'Catalogo_Blanc_-_Sala_Multissensorial_2026..pdf', ['Mundo dos Sentidos', 'Snoezelen', 'Formação com certificado'], 'images/catalogos/sala-sensorial.webp'),
('Tecnologia Interativa — Real Touch', 'RT-10 e kits com projetor e notebook: a projeção vira touch sem trocar a infraestrutura.', 'Catalogo_Blanc_06_Tecnologia_Interativa.pdf', ['RT-10', 'Projeção touch', 'Canetas e acessórios'], 'images/catalogos/real-touch.webp'),
('ClifordX', 'Recursos interativos e de tecnologia educacional para complementar ambientes de aprendizagem.', 'Catalogo_Blanc_ClifordX.pdf', ['ClifordX', 'Tecnologia educacional'], 'images/catalogos/clifordx.webp'),
('Eco Store','Materiais personalizados: diários, agendas, bolsas, mochilas, necessaires e fantoches.', 'Catalogo_2027_-_EcoStore.pdf', ['Diário do professor', 'Agendas', 'Bolsas e mochilas', 'Fantoches'], 'images/catalogos/ecostore.webp'),
('Apoio Pedagógico — Grupo Mozzer', 'Brinquedos educativos em madeira e MDF para brinquedoteca, com linha inclusiva, jogos de tabuleiro, construção, quebra-cabeças e esportes recreativos.', 'Catalogo_Apoio_Pedagogico_Grupo_Mozzer__2_.pdf', ['Grupo Mozzer', 'Linha inclusiva', 'MDF 15 mm', 'Produto certificado INMETRO'], 'images/catalogos/mozzer.webp'),
('Pisos Modulares — Sport Bras', 'Indoor, Outdoor e piso para playground com absorção de impacto, travas antifurto e montagem ágil em 48 horas.', 'Catalogo_Blanc_Pisos_Modulares_2026.pdf', ['Sport Bras', 'Indoor Premium', 'Outdoor Premium', 'Antiderrapante'], 'images/catalogos/pisos.webp'),
('Robótica Educacional — Modelix', 'Kits, aulas, software e formação de professores do Infantil ao Ensino Médio, com Modelix System e AVA Modelix.', 'Catalogo_Robotica_Modelix_-_Blanc.pdf', ['MODELIX ROBOTICS', 'Modelix System', 'AVA Modelix', 'Fabricante 100% nacional'], 'images/catalogos/robotica.webp'),
]

extra_script = ''
contato_html = page("Contato e Orçamento | Blanc'IE", "Solicite um orçamento à Blanc Inovações Educacionais para mobiliário escolar, salas sensoriais, tecnologia assistiva e projetos completos em todo o Brasil.", 'contato.html', contato_body)
FORM_TAGS = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script><script src="quote-form.js"></script>'
contato_html = contato_html.replace('<script>\n  const menuBtn', FORM_TAGS + '<script>\n  const menuBtn')
Path('contato.html').write_text(contato_html)

catalog_keys = ['mobiliario', 'ecoclean', 'colibri', 'playgrounds', 'sala-sensorial', 'real-touch', 'clifordx', 'ecostore', 'mozzer', 'pisos', 'robotica']
catalog_families = ['Mobiliário', 'Conservação', 'Inclusão', 'Recreação', 'Inclusão', 'Tecnologia', 'Tecnologia', 'Papelaria', 'Pedagogia', 'Esporte', 'Robótica']
catalog_photos = {
    'mobiliario': 'images/vitrine-mobiliario-escolar.webp',
    'ecoclean': 'images/vitrine-ecoclean.webp',
    'colibri': 'images/vitrine-colibri-assistiva.webp',
    'playgrounds': 'images/vitrine-playgrounds.webp',
    'sala-sensorial': 'images/vitrine-sala-sensorial.webp',
    'real-touch': 'images/vitrine-real-touch.webp',
    'clifordx': 'images/vitrine-clifordx.webp',
    'ecostore': 'images/vitrine-ecostore.webp',
    'mozzer': 'images/vitrine-mozzer.webp',
    'pisos': 'images/pisos-esportivos.webp',
    'robotica': 'images/vitrine-robotica.webp',
}
detail_photos = {'mobiliario': 'images/mobiliario-dmx-produtos.webp', 'playgrounds': 'images/playgrounds-freso-linha.webp'}
detail_alts = {'mobiliario': 'Linha completa de mobiliário escolar DMX', 'playgrounds': 'Linha completa de playgrounds e brinquedos Freso'}
detail_sizes = {'mobiliario': ('1254', '1254'), 'playgrounds': ('1080', '1080')}
catalog_data = {}
for part in ('a', 'b', 'c'):
    source = Path('.references/catalog-' + part + '.json')
    if source.exists():
        catalog_data.update(json.loads(source.read_text()))

gallery_manifest = None
gallery_source = Path('.references/playgrounds-gallery.json')
if gallery_source.exists():
    gallery_manifest = json.loads(gallery_source.read_text())

PG_LIGHTBOX = (
    '<div class="pg-lightbox" data-pg-lightbox hidden>'
    '<div class="pg-lightbox__backdrop" data-pg-close></div>'
    '<figure class="pg-lightbox__figure" role="dialog" aria-modal="true" aria-label="Foto ampliada do produto">'
    '<button class="pg-lightbox__close" type="button" data-pg-close aria-label="Fechar">&#215;</button>'
    '<div class="pg-lightbox__media"><img data-pg-lb-img src="" alt="" /></div>'
    '<button class="pg-lightbox__nav pg-lightbox__nav--prev" type="button" data-pg-prev aria-label="Modelo anterior">&#8249;</button>'
    '<button class="pg-lightbox__nav pg-lightbox__nav--next" type="button" data-pg-next aria-label="Próximo modelo">&#8250;</button>'
    '<figcaption><span class="pg-lightbox__group" data-pg-lb-group></span>'
    '<strong class="pg-lightbox__name" data-pg-lb-name></strong>'
    '<span class="pg-lightbox__count" data-pg-lb-count></span></figcaption>'
    '</figure></div>'
)


def build_gallery_html(manifest):
    tabs = []
    panels = []
    total = 0
    for index, group in enumerate(manifest['groups']):
        key = group['key']
        name = group['name']
        items = group['items']
        total += len(items)
        active = ' is-active' if index == 0 else ''
        tabs.append(
            '<button class="pg-tab' + active + '" id="pg-tab-' + key + '" type="button" role="tab"'
            ' aria-selected="' + ('true' if index == 0 else 'false') + '"'
            ' aria-controls="pg-panel-' + key + '" data-pg-tab="' + key + '">'
            + esc(name) + '<small>' + str(len(items)) + '</small></button>')
        cards = []
        for item in items:
            cards.append(
                '<button class="pg-card" type="button" data-pg-open'
                ' data-name="' + esc(item['name']) + '" data-img="' + item['img'] + '"'
                ' data-group="' + esc(name) + '">'
                '<span class="pg-card__media"><img src="' + item['img'] + '" alt="' + esc(item['name'])
                + '" loading="lazy" width="' + str(item.get('w', 640)) + '" height="' + str(item.get('h', 600)) + '" /></span>'
                '<span class="pg-card__name">' + esc(item['name']) + '</span></button>')
        panels.append(
            '<div class="pg-panel' + active + '" id="pg-panel-' + key + '" role="tabpanel"'
            ' aria-labelledby="pg-tab-' + key + '" data-pg-panel="' + key + '">'
            '<div class="pg-grid">' + ''.join(cards) + '</div></div>')
    html = ('<div class="pg-gallery" data-pg-gallery><div class="pg-tabs" role="tablist"'
            ' aria-label="Categorias de brinquedos">' + ''.join(tabs) + '</div>'
            '<p class="pg-hint">Escolha uma categoria e toque em um modelo para ver a foto ampliada.</p>'
            '<div class="pg-panels">' + ''.join(panels) + '</div></div>' + PG_LIGHTBOX)
    return html, total

def norm(value):
    return ' '.join(str(value).split()).casefold()

def contact_url(key, title):
    return 'contato.html?catalogo=' + quote(title, safe='')

lib_cards = []
for index, (title, desc, pdf, tags, cover) in enumerate(lib_catalogs):
    key = catalog_keys[index]
    data = catalog_data.get(key, {})
    family = catalog_families[index]
    sections = [s for s in data.get('sections', []) if 'orçamento' not in str(s.get('name', '')).casefold()]
    previews = []
    seen = set()
    for section in sections:
        for item in section.get('items', []):
            label = str(item).strip()
            marker = norm(label)
            if not label or '@' in label or marker in seen:
                continue
            seen.add(marker)
            previews.append(label)
        if len(previews) >= 4:
            break
    terms = [title, desc, family] + tags + [data.get('headline', '')]
    for section in sections:
        terms.append(section.get('name', ''))
        terms.extend(str(i) for i in section.get('items', []) if '@' not in str(i))
    lib_cards.append(
        '<article class="showcase-card reveal" data-hidden="false" data-catalog="' + key + '" data-family="' + esc(family) + '" data-search="' + esc(' '.join(terms).casefold()) + '">'
        '<button class="showcase-visual" type="button" data-open="' + key + '" aria-label="Ver detalhes de ' + esc(title) + '">'
        '<span class="showcase-photo' + (' showcase-photo--full' if key == 'playgrounds' else '') + '"><img src="' + catalog_photos[key] + '" alt="Aplicação da linha ' + esc(title) + '" loading="lazy" width="' + ("1200" if catalog_photos[key].endswith("pisos-esportivos.webp") else "1024") + '" height="' + ("576" if catalog_photos[key].endswith("vitrine-playgrounds.webp") else "1024") + '" /></span>'
        '<span class="showcase-family">' + esc(family) + '</span></button>'
        '<div class="showcase-body"><span class="product-index">CATÁLOGO COMERCIAL</span>'
        '<h2 class="showcase-title">' + esc(title) + '</h2>'
        '<p class="showcase-desc">' + esc(data.get('headline') or desc) + '</p>'
        '<ul class="showcase-highlights">' + ''.join('<li>' + esc(item) + '</li>' for item in previews[:3]) + '</ul>'
        '<div class="chip-row">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in tags[:3]) + '</div>'
        '<div class="showcase-actions"><button class="product-link" type="button" data-open="' + key + '">Ver detalhes ' + arrow + '</button>'
        '<a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento</a></div>'
        '</div></article>')

detail_parts = []
for index, (title, desc, pdf, tags, cover) in enumerate(lib_catalogs):
    key = catalog_keys[index]
    data = catalog_data.get(key, {})
    section_parts = []
    total_items = 0
    seen_items = set()
    for section in data.get('sections', []):
        name = str(section.get('name', '')).strip()
        if 'orçamento' in name.casefold():
            continue
        items = []
        for item in section.get('items', []):
            label = str(item).strip()
            marker = norm(label)
            if not label or '@' in label or marker in seen_items:
                continue
            seen_items.add(marker)
            items.append(label)
        if not items:
            continue
        total_items += len(items)
        tag_html = ' '.join('<span>' + esc(item) + '</span>' for item in items)
        section_parts.append('<div class="detail-section"><h3>' + esc(name) + '</h3><div class="item-tags">' + tag_html + '</div></div>')
    gallery_html, gallery_total = ('', 0)
    if key == 'playgrounds' and gallery_manifest:
        gallery_html, gallery_total = build_gallery_html(gallery_manifest)
    metrics_groups = len(gallery_manifest['groups']) if gallery_html else len(section_parts)
    metrics_items = gallery_total if gallery_html else total_items
    note_text = ('Fotos e nomes direto do catálogo Freso. Toque em um modelo para ampliar e conhecer cada brinquedo.'
                 if gallery_html else
                 'A relação abaixo é um recorte do conteúdo original. A equipe Blanc’IE envia o catálogo completo e especifica os itens conforme o seu projeto.')
    body_sections = gallery_html if gallery_html else '<div class="detail-sections">' + ''.join(section_parts) + '</div>'
    detail_parts.append(
        '<section class="section catalog-detail" id="catalogo-' + key + '" data-detail="' + key + '"><div class="wrap">'
        '<div class="crumbs"><a href="catalogos.html">Catálogos</a> / ' + esc(title) + '</div>'
        '<div class="detail-hero' + (' detail-hero--wide' if key == 'playgrounds' else '') + '"><div class="detail-cover"><img src="' + detail_photos.get(key, catalog_photos[key]) + '" alt="' + (detail_alts.get(key) or ('Aplicação da linha ' + esc(title))) + '" loading="lazy" width="' + detail_sizes.get(key, ("1200" if catalog_photos[key].endswith("pisos-esportivos.webp") else "1024", "1024"))[0] + '" height="' + detail_sizes.get(key, ("1024", "1024"))[1] + '" /></div>'
        '<div class="detail-body"><h2>' + esc(title) + '</h2>'
        '<p>' + esc(data.get('headline') or desc) + '</p>'
        '<div class="detail-metrics"><div><strong>' + str(metrics_groups) + '</strong><span>grupos de solução</span></div><div><strong>' + str(metrics_items) + '</strong><span>itens catalogados</span></div><div><strong>' + esc(catalog_families[index]) + '</strong><span>família principal</span></div></div>'
        '<div class="chip-row">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in tags) + '</div>'
        '<p class="detail-note">' + esc(note_text) + '</p>'
        '<div class="detail-actions"><a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento ' + arrow + '</a>'
        ''
        '<button class="product-link" type="button" data-close>Voltar aos catálogos</button></div>'
        '</div></div>'
        + body_sections +
        '<div class="detail-foot"><p><strong>Quer o catálogo na mão?</strong> Receba a publicação completa e uma especificação alinhada ao seu espaço.</p>'
        '<div class="detail-actions"><a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento</a>'
        '</div></div>'
        '</div></section>')

showcase_css = """
  .catalog-hero { background: var(--black); color: #fff; border-bottom: 1px solid rgba(255,255,255,.12); overflow: hidden; }
  .catalog-hero-inner { padding: clamp(3.5rem, 7vw, 6rem) 1.25rem clamp(3rem, 6vw, 5rem); display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
  .catalog-hero h1 { font-size: clamp(2.4rem, 4.8vw, 4.1rem); }
  .catalog-hero .title-blue { color: #7BA9FF; }
  .catalog-hero .lead { color: #C5CAD8; margin-top: 1.3rem; max-width: 620px; }
  .catalog-hero .crumbs { color: #B7C0D4; }
  .catalog-hero .crumbs a:hover { color: #FFD67A; }
  .hero-stack { position: relative; width: 100%; max-width: 440px; aspect-ratio: 1/1; margin-inline: auto; }
  .hero-stack::before { content: ''; position: absolute; inset: 4% 2% 8% 12%; border: 1px solid rgba(255,255,255,.14); border-radius: 26px; transform: rotate(5deg); }
  .hero-stack::after { content: ''; position: absolute; inset: 8% 10% 4% 4%; border: 1px solid rgba(255,200,69,.55); border-radius: 26px; transform: rotate(-4deg); }
  .hero-sheet { position: absolute; inset: 0 16% 4% 16%; border-radius: 18px; overflow: hidden; background: #fff; box-shadow: 0 30px 70px rgba(0,0,0,.5); transform: rotate(1deg); }
  .hero-sheet img { width: 100%; height: 100%; object-fit: contain; }
  .hero-badge { position: absolute; right: -1rem; bottom: 1.2rem; z-index: 2; border-radius: 14px; background: var(--laranja-texto); color: #fff; padding: .9rem 1.1rem; box-shadow: 0 18px 36px rgba(0,0,0,.35); }
  .hero-badge strong { display: block; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.65rem; letter-spacing: -.05em; line-height: 1; }
  .hero-badge span { font-size: .72rem; font-weight: 600; }
  .showcase-layout { display: grid; grid-template-columns: 220px 1fr; gap: clamp(1.8rem, 4vw, 3.5rem); align-items: start; }
  .showcase-aside { position: sticky; top: 100px; }
  .showcase-aside h2 { font-family: 'Geist', sans-serif; font-size: .8rem; text-transform: uppercase; letter-spacing: .12em; color: var(--muted-strong); margin-bottom: .9rem; }
  .showcase-aside nav { display: grid; gap: .15rem; }
  .showcase-aside button { display: flex; align-items: center; justify-content: space-between; width: 100%; border: 0; border-radius: 9px; padding: .65rem .8rem; background: transparent; color: var(--muted-strong); font: inherit; font-size: .85rem; font-weight: 600; text-align: left; cursor: pointer; }
  .showcase-aside button:hover { background: var(--soft); color: var(--ink); }
  .showcase-aside button[aria-pressed='true'] { background: var(--laranja-texto); color: #fff; }
  .showcase-aside button span { font-size: .72rem; opacity: .75; }
  .showcase-main { min-width: 0; }
  .showcase-toolbar { display: flex; flex-wrap: wrap; gap: .65rem; align-items: center; justify-content: space-between; margin-bottom: .4rem; }
  .showcase-search-label { font-size: .78rem; font-weight: 700; color: var(--muted-strong); }
  .showcase-search { flex: 1 1 320px; min-width: 240px; padding: .95rem 1.1rem; border: 1px solid var(--border-soft); border-radius: 12px; font: inherit; font-size: .92rem; color: var(--ink); background: #fff; }
  .showcase-search:focus { outline: none; border-color: var(--laranja-texto); box-shadow: 0 0 0 3px rgba(232,96,12,.12); }
  .showcase-count { font-size: .86rem; color: var(--muted-strong); }
  .showcase-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.6rem; }
  .showcase-card { border: 1px solid var(--line); border-radius: 22px; background: #fff; overflow: hidden; display: flex; flex-direction: column; min-width: 0; transition: transform .25s, box-shadow .25s, border-color .25s; }
  .showcase-card:hover { transform: translateY(-4px); border-color: rgba(232,96,12,.35); box-shadow: 0 20px 48px rgba(0,0,0,.10); }
  .showcase-card[data-hidden='true'] { display: none; }
  .showcase-visual { position: relative; display: block; width: 100%; aspect-ratio: 16/9; border: 0; padding: 0; background: var(--soft); overflow: hidden; cursor: pointer; text-align: left; }
  .showcase-photo { position: absolute; inset: 0; display: block; overflow: hidden; }
  .showcase-photo::after { content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,26,46,.08), rgba(18,26,46,.24)); }
  .showcase-photo img { width: 100%; height: 100%; object-fit: cover; transition: transform .6s; }
  .showcase-card:hover .showcase-photo img { transform: scale(1.04); }
  .showcase-family { position: absolute; left: 1rem; bottom: 1rem; z-index: 2; background: #fff; color: var(--ink); border-radius: 999px; padding: .38rem .8rem; font-size: .72rem; font-weight: 750; letter-spacing: .03em; }
  .showcase-body { padding: 1.4rem 1.45rem 1.5rem; display: flex; flex-direction: column; gap: .75rem; flex: 1; }
  .showcase-title { font-size: 1.28rem; margin: 0; }
  .showcase-desc { font-size: .88rem; color: var(--muted); line-height: 1.6; margin: 0; flex: 1; }
  .showcase-highlights { list-style: none; padding: 0; margin: .1rem 0 0; display: grid; gap: .45rem; }
  .showcase-highlights li { position: relative; padding-left: 1rem; font-size: .8rem; color: var(--muted-strong); line-height: 1.45; }
  .showcase-highlights li::before { content: ''; position: absolute; left: 0; top: .55rem; width: 5px; height: 5px; border-radius: 50%; background: var(--laranja-texto); }
  .showcase-body .chip-row { display: flex; flex-wrap: wrap; gap: .4rem; margin: 0; }
  .showcase-body .chip { display: inline-block; font-size: .75rem; line-height: 1.3; padding: .32rem .6rem; border: 1px solid var(--border-soft); background: var(--soft); border-radius: 8px; color: var(--muted-strong); }
  .showcase-actions { display: flex; align-items: center; justify-content: space-between; gap: .7rem; flex-wrap: wrap; margin-top: .35rem; }
  .showcase-actions .product-link { border: 0; background: none; padding: 0; }
  .showcase-actions .btn { font-size: .77rem; padding: .65rem .95rem; }
  .showcase-empty { display: none; border: 1px dashed var(--border-soft); border-radius: 18px; padding: 2.2rem; text-align: center; background: #fff; }
  .showcase-empty.show { display: block; }
  .showcase-empty p { color: var(--muted-strong); margin: 0; }
  .showcase-guidance { margin-top: 3rem; padding: 2rem; border-radius: 22px; background: var(--soft); border: 1px solid var(--line); }
  .showcase-guidance h2 { font-size: clamp(1.6rem, 3vw, 2.3rem); }
  .showcase-guidance > p { color: var(--muted); max-width: 760px; margin: 1rem 0 1.8rem; }
  .guidance-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
  .guidance-card { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 1.5rem; }
  .guidance-card .product-index { margin-bottom: .7rem; }
  .guidance-card h3 { font-size: 1.05rem; }
  .guidance-card p { font-size: .86rem; color: var(--muted); line-height: 1.6; margin: .7rem 0 0; }
  .catalog-detail { display: none; }
  .catalog-detail.open, .catalog-detail:target { display: block; }
  .detail-hero { background: var(--soft); border: 1px solid var(--line); border-radius: 24px; padding: clamp(1.5rem, 3vw, 2.5rem); display: grid; grid-template-columns: 260px 1fr; gap: clamp(1.5rem, 4vw, 3rem); align-items: center; }
  .detail-cover { border-radius: 16px; overflow: hidden; aspect-ratio: 1/1; box-shadow: 0 18px 40px rgba(0,0,0,.15); background: #fff; display: grid; place-items: center; }
  .detail-cover img { width: 100%; height: 100%; object-fit: cover; }
  .detail-hero.detail-hero--wide { grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); }
  .detail-cover.detail-cover--full { aspect-ratio: 16/9; }
  .detail-cover.detail-cover--full img { object-fit: contain; }
  .detail-body h2 { font-size: clamp(1.8rem, 3.2vw, 2.6rem); margin: .5rem 0 0; }
  .detail-body > p { font-size: .93rem; color: var(--muted); max-width: 760px; line-height: 1.65; margin: .9rem 0 1.2rem; }
  .detail-metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; margin: 1rem 0 1.4rem; }
  .detail-metrics > div { background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 1rem; }
  .detail-metrics strong { display: block; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.3rem; color: var(--laranja-texto); letter-spacing: -.04em; }
  .detail-metrics span { display: block; font-size: .72rem; color: var(--muted-strong); margin-top: .25rem; }
  .detail-note { font-size: .84rem !important; font-style: italic; }
  .detail-actions { display: flex; flex-wrap: wrap; gap: .7rem; margin-top: 1.4rem; }
  .detail-actions .btn { font-size: .84rem; padding: .75rem 1.2rem; }
  .detail-sections { margin-top: 2.2rem; display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.1rem; }
  .detail-section { border: 1px solid var(--line); border-radius: 14px; background: #fff; padding: 1.3rem 1.4rem; }
  .detail-section h3::before { content: ''; display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: var(--laranja-texto); margin-right: .55rem; vertical-align: middle; }
  .detail-section h3 { font-size: 1.08rem; margin-bottom: .9rem; }
    .item-tags { display: flex; flex-wrap: wrap; gap: .45rem; }
  .item-tags span { font-size: .76rem; padding: .45rem .7rem; border: 1px solid var(--border-soft); background: var(--soft); border-radius: 8px; line-height: 1.35; }
  .detail-foot { margin-top: 2rem; border-radius: 20px; background: var(--ink); color: #fff; padding: 1.6rem 1.8rem; display: flex; align-items: center; justify-content: space-between; gap: 1.5rem; flex-wrap: wrap; }
  .detail-foot p { margin: 0; max-width: 560px; font-size: .94rem; line-height: 1.6; }
  .detail-foot .btn-outline { border-color: rgba(255,255,255,.4); color: #fff; background: transparent; }
  .detail-foot .detail-actions { margin-top: 0; }
  .pg-gallery { margin-top: 2.4rem; }
  .pg-tabs { display: flex; gap: .3rem; overflow-x: auto; padding: .35rem; background: var(--soft); border: 1px solid var(--line); border-radius: 14px; scrollbar-width: thin; -webkit-overflow-scrolling: touch; }
  .pg-tab { flex: 0 0 auto; display: inline-flex; align-items: center; gap: .5rem; border: 0; background: transparent; color: var(--muted-strong); font: inherit; font-weight: 700; font-size: .9rem; padding: .72rem 1rem; border-radius: 10px; cursor: pointer; white-space: nowrap; transition: background .2s, color .2s, box-shadow .2s; }
  .pg-tab small { font-size: .7rem; font-weight: 750; padding: .12rem .45rem; border-radius: 999px; background: rgba(0,0,0,.07); color: inherit; }
  .pg-tab:hover { background: #fff; color: var(--ink); }
  .pg-tab.is-active { background: var(--ink); color: #fff; box-shadow: 0 10px 22px rgba(0,0,0,.18); }
  .pg-tab.is-active small { background: var(--laranja-texto); color: #fff; }
  .pg-hint { font-size: .82rem; color: var(--muted); margin: 1.1rem 0 1.2rem; }
  .pg-panel { display: none; }
  .pg-panel.is-active { display: block; }
  .pg-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .9rem; }
  .pg-card { display: flex; flex-direction: column; min-width: 0; border: 1px solid var(--line); border-radius: 16px; background: #fff; padding: 0; overflow: hidden; text-align: left; font: inherit; color: inherit; cursor: pointer; transition: transform .25s, box-shadow .25s, border-color .25s; }
  .pg-card:hover { transform: translateY(-3px); border-color: rgba(232,96,12,.4); box-shadow: 0 18px 34px rgba(0,0,0,.1); }
  .pg-card:focus-visible { outline: 3px solid rgba(232,96,12,.45); outline-offset: 2px; }
  .pg-card__media { display: grid; place-items: center; aspect-ratio: 1 / 1; background: #fff; padding: .45rem; border-bottom: 1px solid var(--border-soft); }
  .pg-card__media img { width: 100%; height: 100%; object-fit: contain; }
  .pg-card__name { display: block; padding: .72rem .8rem .82rem; font-size: .8rem; font-weight: 700; line-height: 1.35; color: var(--ink); }
  .pg-lightbox { position: fixed; inset: 0; z-index: 120; display: grid; place-items: center; padding: clamp(.75rem, 3vw, 2rem); }
  .pg-lightbox[hidden] { display: none; }
  .pg-lightbox__backdrop { position: absolute; inset: 0; background: rgba(10,10,12,.86); }
  .pg-lightbox__figure { position: relative; z-index: 1; width: min(660px, 100%); max-height: calc(100vh - 1.5rem); display: flex; flex-direction: column; margin: 0; background: #fff; border-radius: 20px; overflow: hidden; box-shadow: 0 40px 90px rgba(0,0,0,.5); }
  .pg-lightbox__media { flex: 1; min-height: 0; display: grid; place-items: center; background: #fff; padding: clamp(.8rem, 2.4vw, 1.5rem); }
  .pg-lightbox__media img { max-width: 100%; max-height: min(60vh, 480px); object-fit: contain; }
  .pg-lightbox figcaption { display: flex; flex-wrap: wrap; align-items: baseline; gap: .25rem .7rem; padding: 1rem 1.35rem 1.2rem; border-top: 1px solid var(--border-soft); }
  .pg-lightbox__group { width: 100%; font-size: .68rem; font-weight: 750; letter-spacing: .11em; text-transform: uppercase; color: var(--laranja-texto); }
  .pg-lightbox__name { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.22rem; letter-spacing: -.02em; }
  .pg-lightbox__count { margin-left: auto; font-size: .78rem; color: var(--muted); }
  .pg-lightbox__close { position: absolute; top: .7rem; right: .7rem; z-index: 3; width: 38px; height: 38px; border-radius: 50%; border: 0; background: rgba(0,0,0,.07); color: var(--ink); font-size: 1.4rem; line-height: 1; display: grid; place-items: center; cursor: pointer; }
  .pg-lightbox__close:hover { background: var(--laranja-texto); color: #fff; }
  .pg-lightbox__nav { position: absolute; top: 42%; z-index: 3; width: 42px; height: 42px; border-radius: 50%; border: 0; background: rgba(255,255,255,.94); color: var(--ink); font-size: 1.7rem; line-height: 1; display: grid; place-items: center; cursor: pointer; box-shadow: 0 10px 22px rgba(0,0,0,.18); transition: background .2s, color .2s; }
  .pg-lightbox__nav:hover { background: var(--laranja-texto); color: #fff; }
  .pg-lightbox__nav--prev { left: .7rem; }
  .pg-lightbox__nav--next { right: .7rem; }
  @media (max-width: 1100px) { .pg-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (max-width: 760px) {
    .pg-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .7rem; }
    .pg-tab { font-size: .82rem; padding: .62rem .85rem; }
    .pg-card__name { font-size: .76rem; padding: .62rem .65rem .7rem; }
    .pg-lightbox__figure { border-radius: 16px; }
    .pg-lightbox__media img { max-height: 50vh; }
    .pg-lightbox figcaption { padding: .85rem 1.1rem 1rem; }
    .pg-lightbox__name { font-size: 1.05rem; }
    .pg-lightbox__nav { width: 36px; height: 36px; font-size: 1.4rem; top: 38%; }
  }
  .site-header a:focus-visible, .site-header button:focus-visible, .btn:focus-visible, .product-card:focus-visible, .showcase-visual:focus-visible, .showcase-aside button:focus-visible, .field input:focus-visible, .field select:focus-visible, .field textarea:focus-visible { outline: 3px solid rgba(255,200,69,.55); outline-offset: 3px; }
  @media (max-width: 960px) {
    .catalog-hero-inner { grid-template-columns: 1fr; }
    .showcase-layout, .detail-hero, .detail-hero.detail-hero--wide { grid-template-columns: 1fr; }
    .showcase-aside { position: static; }
    .showcase-aside nav { display: flex; flex-wrap: wrap; }
    .showcase-aside button { width: auto; }
  }
  @media (max-width: 760px) {
    .showcase-grid, .guidance-grid, .detail-sections { grid-template-columns: 1fr; }
    .detail-metrics { grid-template-columns: 1fr; }
  }
  @media (max-width: 480px) {
    .showcase-visual { grid-template-columns: 1fr; }
    .showcase-photo { min-height: 0; }
    .showcase-photo { aspect-ratio: 16/9; }
    .showcase-body { padding: 1.1rem 1.15rem 1.25rem; }
    .showcase-body h3 { font-size: 1.15rem; }
  }
"""

lib_body = """
<main>
<section class="catalog-hero" id="catalogLibrary"><div class="wrap catalog-hero-inner"><div><h1>Escolha o catálogo. <span class="title-blue">Nós revelamos o caminho.</span></h1><p class="lead">Onze publicações técnicas organizadas para você entender cada linha antes de pedir o PDF. Explore por família, descubra os produtos e preencha o formulário para gerar seu pedido em PDF.</p><div class="crumbs"><a href="index.html">Início</a> / Catálogos</div></div><div class="hero-stack"><div class="hero-sheet"><img src="images/catalogos/catalogo-interativo.webp" alt="Capa do Catálogo Interativo Blanc'IE 2026" /></div><div class="hero-badge"><strong>11</strong><span>publicações para explorar</span></div></div></div></section>
<section class="section"><div class="wrap"><div class="showcase-layout">
<aside class="showcase-aside" aria-label="Filtros dos catálogos"><h2>Famílias</h2><nav id="showcaseNav"></nav></aside>
<div class="showcase-main">
<div class="showcase-toolbar"><label class="showcase-search-label" for="showcaseSearch">Busque por linha, produto ou marca</label><span class="showcase-count" id="showcaseCount" aria-live="polite">11 catálogos</span></div>
<input class="showcase-search" id="showcaseSearch" type="search" placeholder="Ex.: Braille, Colibri, Modelix, playground..." autocomplete="off" />
<div class="showcase-grid" id="showcaseGrid">""" + ''.join(lib_cards) + """</div>
<div class="showcase-empty" id="showcaseEmpty"><p>Nenhum catálogo corresponde a essa busca. Tente outro termo ou selecione “Todas”.</p></div>
<div class="showcase-guidance"><h2>Como funciona na prática</h2><p>Você não precisa baixar todos os PDFs para entender o que fazemos. Cada ficha resume a publicação, mostra os grupos de produtos e oferece dois caminhos diretos para receber o material completo e a especificação certa para a sua instituição.</p><div class="guidance-grid"><div class="guidance-card reveal"><h3>Filtre e compare</h3><p>Escolha uma família ou busque pelo nome do produto. As capas e fotos mostram onde cada linha se aplica.</p></div><div class="guidance-card reveal"><h3>Abra a ficha</h3><p>Veja os grupos de solução, os itens catalogados e a linguagem original de cada publicação.</p></div><div class="guidance-card reveal"><h3>Peça o catálogo</h3><p>Preencha o formulário para gerar seu pedido em PDF. Nossa equipe envia o catálogo e ajuda na especificação.</p></div></div></div>
</div></div></section>
""" + ''.join(detail_parts) + """
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Não encontrou o que procurava?</h2><p>Descreva o ambiente e o objetivo. A Blanc’IE cruza as linhas certas e monta uma proposta consultiva para o seu projeto.</p></div><a class="btn btn-light" href="contato.html">Falar com a Blanc’IE """ + arrow + """</a></div></section>
"""
lib_html = page("Catálogos | Blanc'IE — Explore por linha e solicite o PDF", "Explore os 11 catálogos Blanc'IE por linha e produto. Veja fichas completas e solicite o PDF pelo formulário.", 'catalogos.html', lib_body)
lib_html = lib_html.replace('</style>', '\n' + showcase_css + '\n</style>', 1)
lib_script = """
<script>
  const showcaseSearch = document.getElementById('showcaseSearch');
  const showcaseCards = Array.from(document.querySelectorAll('#showcaseGrid .showcase-card'));
  const showcaseCount = document.getElementById('showcaseCount');
  const showcaseEmpty = document.getElementById('showcaseEmpty');
  const showcaseNav = document.getElementById('showcaseNav');
  const detailViews = Array.from(document.querySelectorAll('[data-detail]'));
  const normalizeText = function(value) { return String(value).trim().toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); };
  const families = ['Todas'].concat(Array.from(new Set(showcaseCards.map(function(card) { return card.dataset.family; }))));
  let activeFilter = 'Todas';
  families.forEach(function(label) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = label;
    const count = label === 'Todas' ? showcaseCards.length : showcaseCards.filter(function(card) { return card.dataset.family === label; }).length;
    const countSpan = document.createElement('span');
    countSpan.textContent = String(count);
    button.appendChild(countSpan);
    button.setAttribute('aria-pressed', String(label === activeFilter));
    button.addEventListener('click', function() {
      activeFilter = label;
      Array.from(showcaseNav.children).forEach(function(child) { child.setAttribute('aria-pressed', String(child === button)); });
      detailViews.forEach(function(view) { view.classList.remove('open'); });
      if (window.location.hash.indexOf('#catalogo-') === 0) history.replaceState(null, '', '#catalogLibrary');
      applyFilters();
    });
    showcaseNav.appendChild(button);
  });
  function applyFilters() {
    const term = normalizeText(showcaseSearch.value);
    let visible = 0;
    showcaseCards.forEach(function(card) {
      const matchesFilter = activeFilter === 'Todas' || card.dataset.family === activeFilter;
      const match = matchesFilter && (!term || normalizeText(card.dataset.search).includes(term));
      card.dataset.hidden = String(!match);
      if (match) visible += 1;
    });
    showcaseCount.textContent = visible + (visible === 1 ? ' catálogo' : ' catálogos');
    showcaseEmpty.classList.toggle('show', visible === 0);
  }
  showcaseSearch.addEventListener('input', applyFilters);
  function openCatalog(key) {
    window.location.hash = 'catalogo-' + key;
    detailViews.forEach(function(view) { view.classList.toggle('open', view.dataset.detail === key); });
    const section = document.querySelector('[data-detail="' + key + '"]');
    if (section && !matchMedia('(prefers-reduced-motion: reduce)').matches) section.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function closeCatalog() {
    window.location.hash = 'catalogLibrary';
    detailViews.forEach(function(view) { view.classList.remove('open'); });
    const library = document.getElementById('catalogLibrary');
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) library.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  if (window.location.hash.indexOf('#catalogo-') === 0) {
    const initialDetail = window.location.hash.replace('#catalogo-', '');
    detailViews.forEach(function(view) { view.classList.toggle('open', view.dataset.detail === initialDetail); });
  }
  document.addEventListener('click', function(event) {
    const opener = event.target.closest('[data-open]');
    if (opener) { event.preventDefault(); openCatalog(opener.dataset.open); return; }
    const closer = event.target.closest('[data-close]');
    if (closer) { event.preventDefault(); closeCatalog(); }
  });
  (function() {
    const gallery = document.querySelector('[data-pg-gallery]');
    const lightbox = document.querySelector('[data-pg-lightbox]');
    if (!gallery || !lightbox) return;
    const tabs = Array.from(gallery.querySelectorAll('[data-pg-tab]'));
    const panels = Array.from(gallery.querySelectorAll('[data-pg-panel]'));
    const lbImg = lightbox.querySelector('[data-pg-lb-img]');
    const lbName = lightbox.querySelector('[data-pg-lb-name]');
    const lbGroup = lightbox.querySelector('[data-pg-lb-group]');
    const lbCount = lightbox.querySelector('[data-pg-lb-count]');
    let currentCards = [];
    let currentIndex = 0;
    let lastFocus = null;
    let closeTimer = null;

    function activePanel() { return gallery.querySelector('.pg-panel.is-active'); }
    function refreshCards() { currentCards = Array.from(activePanel().querySelectorAll('[data-pg-open]')); }

    function activateTab(key, focusTab) {
      tabs.forEach(function(tab) {
        const on = tab.dataset.pgTab === key;
        tab.classList.toggle('is-active', on);
        tab.setAttribute('aria-selected', String(on));
        tab.tabIndex = on ? 0 : -1;
        if (on && focusTab) tab.focus();
      });
      panels.forEach(function(panel) { panel.classList.toggle('is-active', panel.dataset.pgPanel === key); });
      refreshCards();
    }

    tabs.forEach(function(tab, index) {
      tab.addEventListener('click', function() { activateTab(tab.dataset.pgTab, false); });
      tab.addEventListener('keydown', function(event) {
        if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
        event.preventDefault();
        const next = (index + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
        activateTab(tabs[next].dataset.pgTab, true);
      });
    });

    function render() {
      const card = currentCards[currentIndex];
      if (!card) return;
      lbImg.src = card.dataset.img;
      lbImg.alt = card.dataset.name;
      lbName.textContent = card.dataset.name;
      lbGroup.textContent = card.dataset.group;
      lbCount.textContent = (currentIndex + 1) + ' / ' + currentCards.length;
    }

    function openLightbox(card) {
      refreshCards();
      currentIndex = currentCards.indexOf(card);
      lastFocus = card;
      render();
      clearTimeout(closeTimer);
      lightbox.hidden = false;
      document.documentElement.style.overflow = 'hidden';
      lightbox.querySelector('.pg-lightbox__close').focus();
    }

    function closeLightbox() {
      lightbox.hidden = true;
      document.documentElement.style.overflow = '';
      if (lastFocus) lastFocus.focus();
    }

    function step(dir) {
      if (!currentCards.length) return;
      currentIndex = (currentIndex + dir + currentCards.length) % currentCards.length;
      render();
    }

    gallery.addEventListener('click', function(event) {
      const card = event.target.closest('[data-pg-open]');
      if (card && gallery.contains(card)) { event.preventDefault(); openLightbox(card); return; }
      if (event.target.classList.contains('pg-lightbox__backdrop')) { closeLightbox(); return; }
      const action = event.target.closest('[data-pg-close], [data-pg-prev], [data-pg-next]');
      if (!action) return;
      if (action.hasAttribute('data-pg-close')) { closeLightbox(); return; }
      step(action.hasAttribute('data-pg-next') ? 1 : -1);
    });

    document.addEventListener('keydown', function(event) {
      if (lightbox.hidden) return;
      if (event.key === 'Escape') { event.preventDefault(); closeLightbox(); }
      else if (event.key === 'ArrowRight') { event.preventDefault(); step(1); }
      else if (event.key === 'ArrowLeft') { event.preventDefault(); step(-1); }
    });

    tabs.forEach(function(tab) { tab.tabIndex = tab.classList.contains('is-active') ? 0 : -1; });
    refreshCards();
  })();
</script>
"""
lib_html = lib_html.replace('<script>\n  const menuBtn', lib_script + '<script>\n  const menuBtn', 1)
Path('catalogos.html').write_text(lib_html)

print('pages written')
