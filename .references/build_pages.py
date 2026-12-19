import json
import unicodedata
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

def page(title, desc, active, body, og_image=None, og_size=None, extra_head='', canonical=None):
    hh = h.replace(ORIG_TITLE, '<title>' + title + '</title>').replace(ORIG_DESC, '<meta name="description" content="' + desc + '" />')
    hh = hh.replace(ORIG_OG_TITLE, '<meta property="og:title" content="' + title + '" />').replace(ORIG_OG_DESC, '<meta property="og:description" content="' + desc + '" />')
    url = 'https://www.oficialblanc.com.br/' + (canonical or active)
    og_img = 'https://www.oficialblanc.com.br/' + (og_image or 'images/og-blanc.webp')
    og_w, og_h = og_size or ('1200', '630')
    hh = hh.replace('</head>', '<meta property="og:url" content="' + url + '" />\n<meta property="og:image" content="' + og_img + '" />\n<meta property="og:image:width" content="' + og_w + '" />\n<meta property="og:image:height" content="' + og_h + '" />\n<meta name="twitter:card" content="summary_large_image" />\n<link rel="canonical" href="' + url + '" />\n<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png" />\n<link rel="icon" type="image/png" sizes="512x512" href="images/favicon-512.png" />\n<link rel="apple-touch-icon" href="images/apple-touch-icon.png" />' + extra_head + '\n</head>', 1)
    if 'ENV_SUPABASE_ANON_KEY' not in hh:
        hh = hh.replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n' + CONFIG, 1)
    hh_header = header
    for href in ['index.html', 'sobre.html', 'produtos.html', 'catalogos.html', 'solucoes.html', 'contato.html']:
        hh_header = hh_header.replace('<a href="' + href + '" class="active" aria-current="page">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" class="active">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" aria-current="page">', '<a href="' + href + '">')
    hh_header = hh_header.replace('<a href="' + active + '">', '<a href="' + active + '" class="active" aria-current="page">', 1)
    return hh + '\n<body>\n' + hh_header + body.replace('<main>', '<main id="conteudo">', 1) + '\n</main>\n\n' + footer + script + '</body>\n</html>\n'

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
<div class="solutions-grid solutions-grid--values">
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
 ('mobiliario', 'MOBILIÁRIO', 'Mobiliário Escolar, Corporativo e Inclusivo', 'images/mobiliario-escolar.webp', 'Mesas e cadeiras para salas de aula, refeitórios e bibliotecas, conjuntos do professor, armários, estantes e soluções completas de organização. Também desenvolvemos o conjunto sensorial com tampo tátil que traz o alfabeto completo e os números de 0 a 9 em alto relevo e em Braille, permitindo o aprendizado pelo toque.', ['Conjuntos escolares', 'Refeitórios e bibliotecas', 'Armários e estantes', 'Tampo tátil e Braille']),
 ('sensorial', 'INCLUSÃO', 'Salas Sensoriais — Método Snoezelen', 'images/sala-sensorial-snoezelen-wide.webp', 'Projetos completos voltados para inclusão, neurodivergência e regulação sensorial. Planejamos cada elemento do ambiente para acolher, estimular e acalmar, respeitando o ritmo e as necessidades de cada estudante.', ['Projeto completo', 'Estimulação multisensorial', 'Regulação sensorial', 'Acessibilidade e segurança']),
 ('assistiva', 'ACESSIBILIDADE', 'Tecnologia Assistiva e Comunicação Alternativa', 'images/tecnologia-assistiva.webp', 'Soluções de acessibilidade e comunicação por movimentos da cabeça, gestos faciais e olhar. Contamos ainda com aplicativos de comunicação alternativa e atividades adaptadas para inclusão e aprendizagem.', ['Comunicação por olhar', 'Gestos faciais e cabeça', 'Apps de comunicação alternativa', 'Atividades adaptadas']),
 ('playgrounds', 'RECREAÇÃO', 'Playgrounds, Recreação e Áreas Externas', 'images/playground-modular.webp', 'Linha completa para crianças a partir de 2 anos, com playgrounds modulares que permitem ao cliente comprar um modelo inicial e expandir a estrutura ao longo do tempo. Também oferecemos casinhas, bancos de jardim e diversos itens recreativos.', ['Playgrounds modulares', 'Expansão por etapas', 'Casinhas e bancos', 'Áreas externas']),
 ('pedagogicos', 'PEDAGÓGICO', 'Materiais Escolares e Apoio Pedagógico', 'images/materiais-escolares.webp', 'Agendas, diários, fichários, cadernos ecológicos, brinquedoteca e recursos para contação de histórias. Personalização para a identidade de cada instituição.', ['Agendas e diários', 'Fichários docentes', 'Brinquedoteca', 'Recursos de contação de histórias']),
 ('pisos', 'ESPORTE', 'Pisos Esportivos e Emborrachados', 'images/pisos-esportivos.webp', 'Pisos modulares para quadras e pisos de absorção de impacto para playgrounds. Uma base segura para o esporte, a recreação e o brincar com tranquilidade.', ['Pisos modulares para quadras', 'Absorção de impacto', 'Áreas de playground', 'Instalação acompanhada']),
 ('robotica', 'TECH & BRINCAR', 'Brinquedos Pedagógicos e Robótica', 'images/robotica-brinquedos.webp', 'Jogos, brinquedos educativos em madeira e kits Modelix que unem brincar, experimentar e aprender — da educação infantil ao ensino médio.', ['Jogos e brinquedos em madeira', 'Kits Modelix', 'AVA Modelix', 'Aprendizagem pela prática']),
 ('real-touch', 'INTERATIVIDADE', 'Real Touch', 'images/real-touch-interativo.webp', 'Dispositivo que transforma a projeção em qualquer superfície, como parede ou chão, e também a própria TV em um ambiente interativo sensível ao toque — sem depender da compra de uma tela interativa pronta.', ['Projeção interativa', 'Parede e chão', 'TV sensível ao toque', 'Sem tela interativa dedicada']),
]

nav = ''.join('<a href="#' + i[0] + '">' + i[2].split(' — ')[0] + '</a>' for i in items)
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
NATURAL_FIT_KEYS = set()
cat_parts = []
for i in items:
    chips = ' '.join('<span class="chip">' + c + '</span>' for c in i[5])
    catalogo = CAT_BY_KEY.get(i[0], '')
    if i[0] == 'pedagogicos':
        cat_links = [('Ver catálogo Eco Store', 'ecostore'), ('Ver catálogo Grupo Mozzer', 'mozzer')]
    elif catalogo:
        cat_links = [('Ver ficha no catálogo', catalogo)]
    else:
        cat_links = []
    catalogo_link = ''.join('<a class="btn ' + ('btn-primary' if idx == 0 else 'btn-outline') + '" href="catalogos.html#catalogo-' + key + '">' + label + '</a> ' for idx, (label, key) in enumerate(cat_links))
    full_cls = ' catalog-thumb--full' if i[0] in FULL_FIT_KEYS else ''
    natural_cls = ' catalog-thumb--natural' if i[0] in NATURAL_FIT_KEYS else ''
    img_h = '800' if i[0] in FULL_FIT_KEYS else '1200'
    thumb_img_w, thumb_img_h = '1200', img_h
    thumb_alt = i[2]
    if i[0] == 'mobiliario':
        thumb_img_w, thumb_img_h = '1600', '1200'
        thumb_alt = 'Sala de aula com conjuntos escolares azuis, mobiliário colorido e conjunto sensorial com tampo em Braille'
    if i[0] == 'sensorial':
        thumb_img_w, thumb_img_h = '1600', '1200'
        thumb_alt = 'Capa Salas Sensoriais Snoezelen: colunas de bolhas, fibras ópticas e cama de luz'
    if i[0] == 'real-touch':
        thumb_img_w, thumb_img_h = '1600', '1200'
        thumb_alt = 'Capa Real Touch: professora e aluna em atividade projetada na parede'
    if i[0] == 'pisos':
        thumb_img_w, thumb_img_h = '1600', '1200'
    if i[0] == 'playgrounds':
        thumb_img_w, thumb_img_h = '1600', '1200'
    if i[0] == 'robotica':
        thumb_img_w, thumb_img_h = '1600', '1200'
        thumb_alt = 'Capa Robótica Educacional Modelix: kits de robótica, projetos montados com as peças e formações do Infantil ao Ensino Médio'
    if i[0] == 'pedagogicos':
        thumb_img_w, thumb_img_h = '1600', '1200'
    img_style = ''
    if i[0] == 'assistiva':
        thumb_img_w, thumb_img_h = '1600', '1200'
        thumb_alt = 'Capa Tecnologia Assistiva: jovem usando óculos de rastreamento ocular com celular acoplado'
    cat_parts.append(
        '<article class="catalog-item reveal" id="' + i[0] + '">'
        '<div class="catalog-thumb' + full_cls + natural_cls + '"><img src="' + i[3] + '" alt="' + thumb_alt + '" loading="lazy" width="' + thumb_img_w + '" height="' + thumb_img_h + '"' + img_style + ' /></div>'
        '<div class="catalog-copy"><span class="product-index">' + i[1] + '</span>'
        '<h2>' + i[2] + '</h2><p>' + i[4] + '</p>'
        '<div class="chip-row">' + chips + '</div>'
        '<a class="product-link" href="contato.html">Solicitar informações sobre esta linha ' + arrow + '</a>'
        '<div class="catalogo-links" style="margin-top:1rem;display:flex;gap:.5rem;flex-wrap:wrap">' + catalogo_link + '</div></div></article>'
    )
cat = ''.join(cat_parts)


def esc(value):
    return html_lib.escape(str(value), quote=True)

produtos_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Oito linhas para equipar cada ambiente de aprendizagem.</h1><p class="lead">Esta página resume as famílias de soluções. Para nomes de produtos, marcas e fichas técnicas, acesse as <a href="catalogos.html">fichas dos catálogos</a>.</p><div class="crumbs"><a href="index.html">Início</a> / Produtos</div></div></section>
<section class="section"><div class="wrap catalog-layout">
<aside class="catalog-aside"><h2>Navegue pelo catálogo</h2><nav aria-label="Linhas de produto">''' + nav + '''</nav><a class="btn btn-primary" href="contato.html">Solicitar orçamento ''' + arrow + '''</a><a class="btn btn-outline" style="margin-top:.7rem;width:100%" href="catalogos.html">Ver catálogos ''' + arrow + '''</a></aside>
<div>''' + cat + '''</div>
</div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Precisa de uma especificação personalizada?</h2><p>Nossa equipe técnica ajuda a combinar linhas e definir a configuração ideal para o seu espaço.</p></div><a class="btn btn-light" href="contato.html">Falar com um especialista ''' + arrow + '''</a></div></section>
'''

produtos_html = page("Catálogo de Produtos | Blanc'IE", "Catálogo completo Blanc'IE: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos, robótica e Real Touch.", 'produtos.html', produtos_body)
Path('produtos.html').write_text(produtos_html)

sols = [
 ('Sala de aula inclusiva', 'images/mobiliario-escolar.webp', 'Mobiliário ergonômico, conjuntos sensoriais com Braille e recursos de comunicação alternativa para garantir participação de todos.', ['Mesas e cadeiras adaptáveis', 'Tampo tátil em alto relevo e Braille', 'Tecnologia assistiva', 'Organização e estantes']),
 ('Sala sensorial e acolhimento', 'images/sala-sensorial-snoezelen-wide.webp', 'Ambientes Snoezelen completos para regulação sensorial, com projeto, elementos e instalação acompanhada.', ['Método Snoezelen', 'Estimulação visual, tátil e auditiva', 'Segurança e acolhimento', 'Projeto sob medida']),
 ('Áreas externas e recreação', 'images/playground-modular.webp', 'Playgrounds modulares que crescem com o tempo, pisos de absorção de impacto e mobiliário de jardim.', ['Playgrounds a partir de 2 anos', 'Expansão modular', 'Bancos e casinhas', 'Pisos emborrachados']),
 ('Quadras e esporte', 'images/pisos-esportivos.webp', 'Pisos modulares e emborrachados para quadras seguras, com durabilidade para uso escolar intensivo.', ['Pisos modulares', 'Alta absorção de impacto', 'Demarcações esportivas', 'Suporte na especificação']),
 ('Laboratório de tecnologia e robótica', 'images/robotica-brinquedos.webp', 'Kits de robótica, brinquedos pedagógicos em madeira e equipamentos que transformam a teoria em experiência.', ['Robótica educativa', 'Brinquedos em madeira', 'Atividades adaptadas', 'Real Touch interativo']),
 ('Gestão pedagógica e rotina docente', 'images/materiais-escolares.webp', 'Materiais personalizados que organizam a rotina de professores e estudantes com identidade da escola.', ['Agendas e diários', 'Fichários docentes', 'Cadernos ecológicos', 'Recursos lúdicos']),
]
solparts = []
for so in sols:
    lis = ''.join('<li>' + x + '</li>' for x in so[3])
    full_cls = ' solution-card--full' if so[0] == 'Áreas externas e recreação' else ''
    cover16 = so[1].endswith(('materiais-escolares.webp', 'pisos-esportivos.webp', 'playground-modular.webp', 'sala-sensorial-snoezelen-wide.webp', 'mobiliario-escolar.webp', 'robotica-brinquedos.webp'))
    img_w = '1600' if cover16 else '1200'
    img_h = '1200' if cover16 else ('800' if so[0] == 'Áreas externas e recreação' else '1200')
    solparts.append(
        '<article class="solution-card' + full_cls + ' reveal"><img src="' + so[1] + '" alt="' + so[0] + '" loading="lazy" width="' + img_w + '" height="' + img_h + '" />'
        '<div class="solution-body"><h3>' + so[0] + '</h3><p>' + so[2] + '</p><ul>' + lis + '</ul>'
        '<a class="product-link" style="margin-top:1.2rem" href="contato.html">Planejar este ambiente ' + arrow + '</a></div></article>'
    )
solcards = ''.join(solparts)

solucoes_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Do projeto à entrega: o espaço inteiro pensado como uma experiência.</h1><p class="lead">Mais do que fornecer produtos, combinamos linhas, atendimento técnico e especificação para que cada ambiente cumpra seu papel pedagógico.</p><div class="crumbs"><a href="index.html">Início</a> / Ambientes</div></div></section>
<section class="section"><div class="wrap"><div class="head-row reveal"><div><h2>Escolha o desafio. Nós ajudamos a desenhar a resposta.</h2></div><p class="lead">Cada solução pode ser adaptada à realidade da instituição, ao público atendido e ao investimento disponível.</p></div><div class="solutions-grid">''' + solcards + '''</div></div></section>
<section class="section process"><div class="wrap split"><div class="reveal"><h2>Um projeto integrado, com um único interlocutor</h2><p class="lead">Você não precisa coordenar diversos fornecedores. A Blanc'IE acompanha diagnóstico, especificação, fabricação, entrega e implantação em cada uma das soluções.</p><ul class="feature-list"><li>''' + check + '''<span>Diagnóstico do espaço e das necessidades reais da equipe pedagógica.</span></li><li>''' + check + '''<span>Combinação de produtos das nossas oito linhas conforme o objetivo do ambiente.</span></li><li>''' + check + '''<span>Preço direto de fábrica na maior parte das linhas, com transparência desde o início.</span></li><li>''' + check + '''<span>Acompanhamento técnico na entrega e nas etapas seguintes.</span></li></ul></div><div class="image-card reveal"><img src="images/sala-sensorial-snoezelen.webp" alt="Sala sensorial Snoezelen implantada pela Blanc'IE" loading="lazy" /></div></div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Tem um espaço para transformar?</h2><p>Conte sua ideia. Devolvemos uma proposta consultiva com as melhores opções para a sua instituição.</p></div><a class="btn btn-light" href="contato.html">Iniciar um projeto ''' + arrow + '''</a></div></section>
'''
Path('solucoes.html').write_text(page("Soluções por Ambiente | Blanc'IE", "Soluções Blanc'IE para salas de aula inclusivas, salas sensoriais, áreas externas, quadras, robótica e rotina pedagógica, do projeto à entrega.", 'solucoes.html', solucoes_body))

FAQS = [
    ("Como funciona o orçamento?",
     "Cada projeto é orçado sob medida. Depois de entender o espaço, o público e o prazo, preparamos uma proposta com escopo, etapas, prazos e condições descritas com clareza. Em tecnologia e projetos maiores, o primeiro passo pode ser um diagnóstico ou um piloto."),
    ("Qual é o prazo de entrega e instalação?",
     "Depende da linha, do volume e da região da instituição. O prazo é definido na proposta, e projetos maiores podem ser implantados por etapas — começando por uma configuração inicial e ampliando depois."),
    ("O frete e a montagem estão incluídos?",
     "O frete é calculado conforme o CEP de destino e informado na proposta. Montagem, instalação e capacitação variam conforme a linha e o local, e a proposta detalha exatamente o que está incluso."),
    ("Vocês atendem instituições públicas e processos de compra?",
     "Sim. Atendemos prefeituras, secretarias de educação, escolas públicas e privadas, APAEs e outras instituições em todo o Brasil, com especificação técnica para instruir o processo de compra."),
    ("A proposta e a nota fiscal saem no CNPJ da instituição?",
     "Sim. O pedido é registrado com os dados da instituição, incluindo o CNPJ, para emissão da proposta e da documentação fiscal."),
    ("Os produtos têm garantia?",
     "Sim, conforme o fabricante de cada linha. O Real Touch tem 1 ano de garantia de fábrica e o Colibri oferece 3 anos na aquisição. O prazo de cada item é indicado na proposta."),
    ("Como funciona o treinamento da equipe?",
     "Depende da linha. As salas multissensoriais incluem capacitação da equipe em todos os projetos; os kits de robótica Modelix trazem o AVA com videoaulas e certificado, além do treinamento do professor. A proposta descreve o que está incluso."),
    ("Posso começar com uma solução menor e ampliar depois?",
     "Sim. Playgrounds modulares podem começar por um módulo e crescer com o tempo, e salas sensoriais e projetos de tecnologia podem ser implantados por etapas. A Blanc planeja a expansão junto com a instituição."),
    ("Meus dados estão seguros?",
     "Os dados informados são usados apenas para responder à solicitação e preparar a proposta. Tratamos as informações com confidencialidade e em conformidade com a LGPD."),
]
faq_html = (
    '<section class="section process faq-section" id="duvidas"><div class="wrap">'
    '<div class="head-row reveal"><div><h2>Dúvidas frequentes antes de pedir</h2></div><p class="lead">Respostas diretas sobre orçamento, prazos, entrega, garantia e suporte.</p></div>'
    '<div class="faq-grid">'
    + ''.join('<details class="faq-item reveal"><summary>' + esc(q) + '</summary><div class="faq-answer"><p>' + esc(a) + '</p></div></details>' for q, a in FAQS) +
    '</div>'
    '<div class="faq-cta reveal"><p><strong>Ainda com dúvidas?</strong> Preencha o formulário acima e nossa equipe retorna com as respostas, pelo canal que você preferir.</p>'
    '<a class="btn btn-outline" href="#quoteForm">Solicitar orçamento</a></div>'
    '</div></section>'
)
faq_schema = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
        for q, a in FAQS
    ],
}
faq_schema_tag = '\n<script type="application/ld+json">' + json.dumps(faq_schema, ensure_ascii=False).replace('</', '<\\/') + '</script>'

contato_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Vamos conversar sobre o seu projeto?</h1><p class="lead">Preencha o formulário com os detalhes da sua necessidade. Nossa equipe entra em contato para entender o espaço, indicar soluções e preparar uma proposta.</p><div class="crumbs"><a href="index.html">Início</a> / Contato</div></div></section>
<section class="section"><div class="wrap contact-grid">
<div class="contact-info reveal"><h2>Uma conversa é o primeiro passo</h2><p class="lead">Atendemos escolas públicas e privadas, prefeituras, secretarias de educação, APAEs e instituições em todo o Brasil. Quanto mais contexto você nos der, mais precisa será a nossa proposta.</p>
<div class="contact-points">
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M4 5h16v14H4zM4 7l8 6 8-6"/></svg></div><div><strong>Orçamentos e especificações</strong><span>Envie a lista de itens, medidas do espaço e prazo desejado. Retornamos com uma proposta consultiva.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg></div><div><strong>Atendimento em todo o Brasil</strong><span>Planejamento, entrega e acompanhamento para instituições de todas as regiões do país.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M12 3l8 4v6c0 5-3.4 7.6-8 9-4.6-1.4-8-4-8-9V7zM9 12l2 2 4-4"/></svg></div><div><strong>Preço direto de fábrica</strong><span>Na maior parte das linhas, você compra sem intermediários e conta com suporte técnico da nossa equipe.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a12 12 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg></div><div><strong>WhatsApp</strong><span><a href="https://wa.me/5541999347879?text=Ol%C3%A1%21%20Gostaria%20de%20falar%20com%20a%20Blanc%27IE%20sobre%20um%20projeto." target="_blank" rel="noopener">(41) 99934-7879</a> — atendimento direto com nossa equipe.</span></div></div>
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
<p class="qq-note" style="margin-top:.9rem">Ao enviar, você concorda com o uso dos seus dados para atendimento, conforme a <a href="privacidade.html">Política de Privacidade</a>.</p>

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
''' + faq_html
# --- Biblioteca de catálogos (PDFs canônicos) ---
lib_catalogs = [

('Mobiliário Escolar — DMX', 'Conjuntos reguláveis, híbridos, pentágono, refeitórios, estantes, armários e poltronas para diferentes faixas etárias.', 'Catalogo_Blanc_01_Mobiliario_Escolar.pdf', ['DMX Móveis Escolares', 'Conjuntos escolares', 'Armários e estantes'], 'images/catalogos/mobiliario.webp'),
('Eco Mobili / EcoClean', 'Linha de limpeza e conservação de mobiliário escolar: spray 500 ml, refil 500 ml, galão 5 L e kits com 3 ou 6 unidades, com fórmula biodegradável e sem enxágue.', 'Catalogo_Eco_Mobili_Blanc_sem_valores.pdf', ['Biodegradável', 'Sem enxágue', 'Marca própria Blanc'], 'images/catalogos/ecoclean.webp'),
('Colibri Interfaces', 'Mouse de cabeça, comunicador por olhar, aplicativo de CAA e escrita por webcam para inclusão e comunicação alternativa.', 'Catalogo-Colibri-Blanc.pdf', ['Colibri', 'Conversia', 'Expressia', 'Conversia Link'], 'images/catalogos/colibri.webp'),
('Playgrounds e Brinquedos — Freso', 'Playgrounds modulares, casinhas, túneis, balanços e brinquedos recreativos para áreas externas.', 'Catalogo_Blanc_02_Playgrounds_e_Brinquedos.pdf', ['Freso', 'Mini Mundo', 'Dinoplay', 'Gira-Gira'], 'images/catalogos/playgrounds.webp'),
('Sala Multissensorial','Sala branca, sala negra, coluna de bolhas, fibras ópticas, piso interativo e formação da equipe.', 'Catalogo_Blanc_-_Sala_Multissensorial_2026..pdf', ['Mundo dos Sentidos', 'Snoezelen', 'Formação com certificado'], 'images/catalogos/sala-sensorial.webp'),
('Tecnologia Interativa — Real Touch', 'RT-10 e kits com projetor e notebook: a projeção vira touch sem trocar a infraestrutura.', 'Catalogo_Blanc_06_Tecnologia_Interativa.pdf', ['RT-10', 'Projeção touch', 'Canetas e acessórios'], 'images/catalogos/real-touch.webp'),
('ClifordX', 'Sistemas de gestão, automação do WhatsApp, inteligência artificial, marketing, segurança e produção audiovisual para escolas.', 'Catalogo_Blanc_ClifordX.pdf', ['ClifordX', 'Sistemas e IA', 'WhatsApp e atendimento', 'Marketing e segurança'], 'images/catalogos/clifordx.webp'),
('Eco Store','Materiais personalizados: diários, agendas, bolsas, mochilas, necessaires e fantoches.', 'Catalogo_2027_-_EcoStore.pdf', ['Diário do professor', 'Agendas', 'Bolsas e mochilas', 'Fantoches'], 'images/catalogos/ecostore.webp'),
('Apoio Pedagógico — Grupo Mozzer', 'Brinquedos educativos em madeira e MDF para brinquedoteca, com linha inclusiva, jogos de tabuleiro, construção, quebra-cabeças e esportes recreativos.', 'Catalogo_Apoio_Pedagogico_Grupo_Mozzer__2_.pdf', ['Grupo Mozzer', 'Linha inclusiva', 'MDF 15 mm', 'Produto certificado INMETRO'], 'images/catalogos/mozzer.webp'),
('Pisos Modulares — Sport Bras', 'Indoor, Outdoor e piso para playground com absorção de impacto, travas antifurto e montagem ágil em 48 horas.', 'Catalogo_Blanc_Pisos_Modulares_2026.pdf', ['Sport Bras', 'Indoor Premium', 'Outdoor Premium', 'Antiderrapante'], 'images/catalogos/pisos.webp'),
('Robótica Educacional — Modelix', 'Kits, aulas, software e formação de professores do Infantil ao Ensino Médio, com Modelix System e AVA Modelix.', 'Catalogo_Robotica_Modelix_-_Blanc.pdf', ['MODELIX ROBOTICS', 'Modelix System', 'AVA Modelix', 'Fabricante 100% nacional'], 'images/catalogos/robotica.webp'),
]

extra_script = ''
contato_html = page("Contato e Orçamento | Blanc'IE", "Solicite um orçamento à Blanc Inovações Educacionais para mobiliário escolar, salas sensoriais, tecnologia assistiva e projetos completos em todo o Brasil.", 'contato.html', contato_body, extra_head=faq_schema_tag)
FORM_TAGS = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script><script src="quote-form.js"></script>'
contato_html = contato_html.replace('<script>\n  const menuBtn', FORM_TAGS + '<script>\n  const menuBtn')
Path('contato.html').write_text(contato_html)

privacidade_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Política de Privacidade</h1><p class="lead">Como a Blanc Inovações Educacionais trata os dados pessoais informados nos formulários e canais de atendimento do site, em conformidade com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018).</p><div class="crumbs"><a href="index.html">Início</a> / Política de Privacidade</div></div></section>
<section class="section"><div class="wrap"><div class="legal-doc reveal">
<p class="legal-meta">Última atualização: dezembro de 2026.</p>
<h2>1. Quem é o responsável pelos dados</h2>
<p>A Blanc Inovações Educacionais (Blanc'IE) é a controladora dos dados pessoais tratados neste site. Para dúvidas ou solicitações relacionadas à privacidade, fale com a nossa equipe pelo <a href="contato.html">formulário de contato</a> ou pelo WhatsApp (41) 99934-7879.</p>
<h2>2. Quais dados coletamos</h2>
<p>O site não exige cadastro nem possui área logada. Coletamos apenas os dados que você informa voluntariamente nos formulários de orçamento e contato:</p>
<ul>
<li>nome completo;</li>
<li>instituição e, no formulário completo, CNPJ;</li>
<li>e-mail e telefone;</li>
<li>linha de interesse, descrição do projeto e, quando aplicável, o catálogo ou produto de interesse.</li>
</ul>
<p>Quando você escolhe enviar o pedido pelo WhatsApp, a mensagem pronta é aberta no seu próprio aplicativo e o envio só acontece com a sua confirmação.</p>
<p>A lista de orçamento do site fica salva apenas no seu próprio navegador (armazenamento local) e só é enviada quando você conclui um pedido ou decide enviá-la pelo WhatsApp.</p>
<h2>3. Para que usamos os dados</h2>
<p>Os dados são utilizados para responder à sua solicitação, esclarecer dúvidas, elaborar propostas e dar continuidade ao atendimento. O tratamento se apoia no seu consentimento e em procedimentos preliminares à contratação (art. 7º, incisos I e V, da LGPD). Não usamos os dados para publicidade sem a sua autorização.</p>
<h2>4. Com quem compartilhamos</h2>
<p>Os dados são acessados apenas pela equipe da Blanc'IE envolvida no atendimento e por prestadores de infraestrutura que hospedam o site e mantêm os pedidos armazenados com segurança. Não vendemos nem cedemos dados pessoais a terceiros. Ao optar pelo WhatsApp, o tráfego da mensagem ocorre no aplicativo WhatsApp, sujeito às políticas do próprio serviço.</p>
<h2>5. Por quanto tempo guardamos</h2>
<p>Os pedidos são mantidos pelo tempo necessário ao atendimento e ao cumprimento de obrigações legais ou regulatórias. Encerrado esse período, os dados são eliminados ou anonimizados.</p>
<h2>6. Seus direitos</h2>
<p>Nos termos do art. 18 da LGPD, você pode solicitar a qualquer momento:</p>
<ul>
<li>confirmação da existência de tratamento dos seus dados;</li>
<li>acesso aos dados que mantemos sobre você;</li>
<li>correção de dados incompletos, inexatos ou desatualizados;</li>
<li>anonimização, bloqueio ou eliminação de dados desnecessários ou tratados em desconformidade com a lei;</li>
<li>portabilidade dos dados, observados os segredos comercial e industrial;</li>
<li>eliminação dos dados tratados com base no consentimento;</li>
<li>informação sobre as entidades com as quais os dados foram compartilhados;</li>
<li>revogação do consentimento.</li>
</ul>
<p>Para exercer seus direitos, use o <a href="contato.html">formulário de contato</a> ou o WhatsApp (41) 99934-7879. Responderemos no menor prazo possível.</p>
<h2>7. Segurança</h2>
<p>Adotamos medidas técnicas e administrativas razoáveis para proteger os dados contra acessos não autorizados, perda, alteração ou destruição. O acesso às informações é restrito às pessoas que precisam delas para atender a sua solicitação.</p>
<h2>8. Crianças e adolescentes</h2>
<p>Os formulários do site são direcionados a responsáveis e instituições de ensino. Caso dados de crianças ou adolescentes sejam enviados por seus responsáveis, serão tratados apenas para o atendimento solicitado.</p>
<h2>9. Alterações desta política</h2>
<p>Esta política pode ser atualizada para refletir mudanças no site ou na legislação. A versão vigente estará sempre nesta página, com a data da última atualização.</p>
<p style="margin-top:2rem"><a class="btn btn-primary" href="contato.html">Falar com a Blanc'IE ''' + arrow + '''</a></p>
</div></div></section>
</main>
'''
Path('privacidade.html').write_text(page("Política de Privacidade | Blanc'IE", "Saiba como a Blanc Inovações Educacionais coleta, usa e protege os dados pessoais informados nos formulários do site, conforme a LGPD.", 'privacidade.html', privacidade_body))

catalog_keys = ['mobiliario', 'ecoclean', 'colibri', 'playgrounds', 'sala-sensorial', 'real-touch', 'clifordx', 'ecostore', 'mozzer', 'pisos', 'robotica']
catalog_families = ['Mobiliário', 'Conservação', 'Inclusão', 'Recreação', 'Inclusão', 'Tecnologia', 'Tecnologia', 'Papelaria', 'Pedagogia', 'Esporte', 'Robótica']
EDITORIAL_COVERS = {
    'ecoclean': 'images/vitrine-ecoclean.webp',
    'mobiliario': 'images/mobiliario-escolar.webp',
    'colibri': 'images/tecnologia-assistiva.webp',
    'playgrounds': 'images/playground-modular.webp',
    'sala-sensorial': 'images/sala-sensorial-snoezelen-wide.webp',
    'real-touch': 'images/real-touch-interativo.webp',
    'pisos': 'images/pisos-esportivos.webp',
    'robotica': 'images/robotica-brinquedos.webp',
    'ecostore': 'images/vitrine-ecostore.webp',
    'mozzer': 'images/vitrine-mozzer.webp',
    'clifordx': 'images/vitrine-clifordx.webp',
}
catalog_photos = {
    'mobiliario': EDITORIAL_COVERS['mobiliario'],
    'ecoclean': EDITORIAL_COVERS['ecoclean'],
    'colibri': EDITORIAL_COVERS['colibri'],
    'playgrounds': EDITORIAL_COVERS['playgrounds'],
    'sala-sensorial': EDITORIAL_COVERS['sala-sensorial'],
    'real-touch': EDITORIAL_COVERS['real-touch'],
    'clifordx': EDITORIAL_COVERS['clifordx'],
    'ecostore': EDITORIAL_COVERS['ecostore'],
    'mozzer': EDITORIAL_COVERS['mozzer'],
    'pisos': EDITORIAL_COVERS['pisos'],
    'robotica': EDITORIAL_COVERS['robotica'],
}
catalog_photo_sizes = {key: ('1600', '1200') for key in EDITORIAL_COVERS}
detail_photos = {}
detail_alts = {
    'ecoclean': 'Capa Eco Mobili: frasco spray 500 ml, refil 500 ml, galão de 5 litros e kits com 3 ou 6 unidades',
    'mobiliario': 'Capa Mobiliário: sala de aula com conjuntos escolares azuis e móveis em destaque',
    'colibri': 'Capa Tecnologia Assistiva: estudante usando óculos de rastreamento ocular',
    'playgrounds': 'Capa Playgrounds: playground modular instalado em área externa',
    'sala-sensorial': 'Capa Salas Sensoriais Snoezelen: colunas de bolhas, fibras ópticas e cama de luz',
    'real-touch': 'Capa Real Touch: atividade projetada na parede com participação dos alunos',
    'pisos': 'Capa Pisos Esportivos: piso modular colorido em quadra',
    'robotica': 'Capa Robótica Educacional Modelix: kits de robótica, projetos montados com as peças e formações do Infantil ao Ensino Médio',
    'ecostore': 'Capa Eco Store: bolsas, mochilas, ecobags e agendas personalizadas com a identidade da escola',
    'mozzer': 'Capa Apoio Pedagógico Grupo Mozzer: brinquedos educativos em madeira e MDF, kit Colorir e Brincar Dinós, xilofone Little Cat, casinha Sweet Home e Super Cubo Didático',
    'clifordx': 'Capa ClifordX: sistemas de gestão, automação do WhatsApp, cobertura de eventos e vídeos com IA para escolas',
}
detail_sizes = {key: ('1600', '1200') for key in EDITORIAL_COVERS}
catalog_data = {}
for part in ('a', 'b', 'c'):
    source = Path('.references/catalog-' + part + '.json')
    if source.exists():
        catalog_data.update(json.loads(source.read_text()))

gallery_manifests = {}
for gallery_key, gallery_file in (
        ('ecoclean', '.references/ecoclean-gallery.json'),
        ('playgrounds', '.references/playgrounds-gallery.json'),
        ('mobiliario', '.references/mobiliario-gallery.json'),
        ('sala-sensorial', '.references/sensorial-gallery.json'),
        ('real-touch', '.references/real-touch-gallery.json'),
        ('colibri', '.references/colibri-gallery.json'),
        ('ecostore', '.references/ecostore-gallery.json'),
        ('mozzer', '.references/mozzer-gallery.json'),
        ('pisos', '.references/pisos-gallery.json'),
        ('robotica', '.references/robotica-gallery.json'),
        ('clifordx', '.references/clifordx-gallery.json')):
    gallery_path = Path(gallery_file)
    if gallery_path.exists():
        gallery_manifests[gallery_key] = json.loads(gallery_path.read_text())

def info_key(value):
    text = unicodedata.normalize('NFD', str(value))
    text = ''.join(ch for ch in text if unicodedata.category(ch) != 'Mn')
    return ' '.join(text.split()).casefold()

product_info_raw = json.loads(Path('.references/product-info.json').read_text())
product_info = {}
for _cat, _entry in product_info_raw.items():
    product_info[_cat] = {
        'groups': dict(_entry.get('_groups') or {}),
        'items': {info_key(_k): _v for _k, _v in (_entry.get('items') or {}).items()},
    }

def product_info_json(keys=None):
    subset = {k: product_info[k] for k in (keys or product_info.keys()) if k in product_info}
    return json.dumps(subset, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

PG_LIGHTBOX = (
    '<div class="pg-lightbox" data-pg-lightbox hidden>'
    '<div class="pg-lightbox__backdrop" data-pg-close></div>'
    '<figure class="pg-lightbox__figure" role="dialog" aria-modal="true" aria-label="Ficha do produto">'
    '<button class="pg-lightbox__close" type="button" data-pg-close aria-label="Fechar">&#215;</button>'
    '<div class="pg-lightbox__layout">'
    '<div class="pg-lightbox__visual">'
    '<div class="pg-lightbox__media"><img data-pg-lb-img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="" /></div>'
    '<button class="pg-lightbox__nav pg-lightbox__nav--prev" type="button" data-pg-prev aria-label="Modelo anterior">&#8249;</button>'
    '<button class="pg-lightbox__nav pg-lightbox__nav--next" type="button" data-pg-next aria-label="Próximo modelo">&#8250;</button>'
    '</div>'
    '<div class="pg-lightbox__info">'
    '<div class="pg-lightbox__top"><span class="pg-lightbox__group" data-pg-lb-group></span><span class="pg-lightbox__count" data-pg-lb-count></span></div>'
    '<strong class="pg-lightbox__name" data-pg-lb-name></strong>'
    '<span class="pg-lightbox__tag" data-pg-lb-tag hidden></span>'
    '<p class="pg-lightbox__desc" data-pg-lb-desc></p>'
    '<div class="pg-lightbox__app" data-pg-lb-appwrap hidden><span class="pg-lightbox__label">Ideal para</span><p data-pg-lb-app></p></div>'
    '<dl class="pg-lightbox__specs" data-pg-lb-specs hidden></dl>'
    '<div class="pg-lightbox__actions">'
    '<a class="btn btn-primary" data-pg-lb-quote href="contato.html">Solicitar orçamento</a>'
    '<button class="btn btn-outline" type="button" data-pg-add-list aria-pressed="false">Adicionar à lista</button>'
    '</div>'
    '<p class="pg-lightbox__fine">Valores, prazos e especificações são confirmados no orçamento.</p>'
    '</div>'
    '</div>'
    '</figure></div>'
)

def build_gallery_html(manifest, prefix, aria_label, wide=False, photo=False, show_tabs=True, catalog_title='', headline=''):
    tabs = []
    panels = []
    total = 0
    groups = manifest['groups']
    if not show_tabs:
        merged = []
        for group in groups:
            for item in group['items']:
                merged_item = dict(item)
                merged_item['_group'] = group['name']
                merged_item['_group_key'] = group['key']
                merged.append(merged_item)
        groups = [{'key': 'todos', 'name': 'Todos', 'items': merged}]
    for index, group in enumerate(groups):
        key = group['key']
        name = group['name']
        items = group['items']
        total += len(items)
        active = ' is-active' if index == 0 else ''
        tabs.append(
            '<button class="pg-tab' + active + '" id="pg-tab-' + prefix + '-' + key + '" type="button" role="tab"'
            ' aria-selected="' + ('true' if index == 0 else 'false') + '"'
            ' aria-controls="pg-panel-' + prefix + '-' + key + '" data-pg-tab="' + key + '">'
            + esc(name) + '<small>' + str(len(items)) + '</small></button>')
        cards = []
        for item in items:
            cards.append(
                '<button class="pg-card" type="button" data-pg-open'
                ' data-name="' + esc(item['name']) + '" data-img="' + item['img'] + '"'
                ' data-group="' + esc(item.get('_group') or name) + '"'
                ' data-gkey="' + esc(item.get('_group_key') or key) + '">'
                '<span class="pg-card__media"' + (' style="--pg-bg:url(\'' + item['img'] + '\')"' if photo and not item.get('plain') else '') + '><img src="' + item['img'] + '" alt="' + esc(item['name'])
                + '" loading="lazy" width="' + str(item.get('w', 640)) + '" height="' + str(item.get('h', 600)) + '" /></span>'
                '<span class="pg-card__name">' + esc(item['name']) + '</span></button>')
        panel_attrs = (' role="tabpanel" aria-labelledby="pg-tab-' + prefix + '-' + key + '"'
                       if show_tabs else ' role="region" aria-label="' + esc(aria_label) + '"')
        panels.append(
            '<div class="pg-panel' + active + (' pg-panel--trio' if len(items) == 3 else '') + '" id="pg-panel-' + prefix + '-' + key + '"' + panel_attrs +
            ' data-pg-panel="' + key + '">'
            '<div class="pg-grid">' + ''.join(cards) + '</div></div>')
    multiple_groups = len(groups) > 1
    compact = ' pg-gallery--compact' if (not multiple_groups and total <= 3) else ''
    tabs_html = ('<div class="pg-tabs" role="tablist" aria-label="' + esc(aria_label) + '">' + ''.join(tabs) + '</div>') if multiple_groups else ''
    hint = ('Escolha uma categoria e toque em um modelo para ver a ficha completa.'
            if multiple_groups else 'Toque em uma foto para ver a ficha completa.')
    html = ('<div class="pg-gallery' + (' pg-gallery--wide' if wide else '') + compact + (' pg-gallery--photo' if photo else '') + '" data-pg-gallery'
            ' data-pg-cat="' + esc(prefix) + '" data-pg-title="' + esc(catalog_title) + '" data-pg-headline="' + esc(headline) + '">'
            + tabs_html
            + '<p class="pg-hint">' + hint + '</p>'
            '<div class="pg-panels">' + ''.join(panels) + '</div></div>')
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
    gallery_manifest = gallery_manifests.get(key)
    if gallery_manifest:
        for group in gallery_manifest['groups']:
            terms.append(group['name'])
            terms.extend(item['name'] for item in group['items'])
        info_items = (product_info.get(key) or {}).get('items') or {}
        for entry in info_items.values():
            if entry.get('tag'):
                terms.append(entry['tag'])
    preview_keys = {norm(p) for p in previews[:3]}
    card_tags = [t for t in tags if norm(t) not in preview_keys]
    card_chips = ('<div class="chip-row">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in card_tags[:3]) + '</div>') if card_tags else ''
    photo_w, photo_h = catalog_photo_sizes.get(key, ('1024', '1024'))
    lib_cards.append(
        '<article class="showcase-card reveal" data-hidden="false" data-catalog="' + key + '" data-family="' + esc(family) + '" data-search="' + esc(' '.join(terms).casefold()) + '">'
        '<button class="showcase-visual" type="button" data-open="' + key + '" aria-label="Ver detalhes de ' + esc(title) + '">'
        '<span class="showcase-photo"><img src="' + catalog_photos[key] + '" alt="Aplicação da linha ' + esc(title) + '" loading="lazy" width="' + photo_w + '" height="' + photo_h + '" /></span>'
        '<span class="showcase-family">' + esc(family) + '</span></button>'
        '<div class="showcase-body"><span class="product-index">CATÁLOGO COMERCIAL</span>'
        '<h2 class="showcase-title"><a href="catalogo-' + key + '.html">' + esc(title) + '</a></h2>'
        '<p class="showcase-desc">' + esc(data.get('headline') or desc) + '</p>'
        '<ul class="showcase-highlights">' + ''.join('<li>' + esc(item) + '</li>' for item in previews[:3]) + '</ul>'
        + card_chips +
        '<div class="showcase-actions"><button class="product-link" type="button" data-open="' + key + '">Ver detalhes ' + arrow + '</button>'
        '<a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento</a></div>'
        '</div></article>')

detail_parts = []
catalog_pages = []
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
    gallery_manifest = gallery_manifests.get(key)
    if gallery_manifest:
        gallery_html, gallery_total = build_gallery_html(
            gallery_manifest, key,
            {'ecoclean': 'Produtos e aplicações Eco Mobili',
             'mobiliario': 'Categorias de mobiliário',
             'playgrounds': 'Categorias de brinquedos',
             'sala-sensorial': 'Categorias de soluções sensoriais',
             'real-touch': 'Categorias de Tecnologia Interativa',
             'colibri': 'Produtos de Tecnologia Assistiva',
             'ecostore': 'Produtos personalizados para a escola',
             'mozzer': 'Categorias de apoio pedagógico',
             'pisos': 'Categorias de pisos modulares',
             'robotica': 'Categorias de robótica educacional',
             'clifordx': 'Soluções de tecnologia para escolas'}[key],
            wide=(key in ('mobiliario', 'pisos')), photo=(key in ('real-touch', 'pisos')), show_tabs=(key != 'real-touch'),
            catalog_title=title, headline=data.get('headline') or desc)
    metrics_groups = len(gallery_manifest['groups']) if gallery_html else len(section_parts)
    metrics_items = gallery_total if gallery_html else total_items
    note_text = "A relação abaixo é um recorte do conteúdo original. A equipe Blanc'IE envia o catálogo completo e especifica os itens conforme o seu projeto."
    extra_html = ''
    if key == 'ecoclean':
        extra_html = (
            '<div class="detail-sections">'
            '<div class="detail-section"><h3>Destaques da linha</h3><div class="item-tags">'
            '<span>Spray 500 ml: pronto para uso, com válvula spray — disponível em kit com 6 unidades</span>'
            '<span>Smart refil 500 ml: mesmo produto, mais econômico e com menos plástico — kits com 3 ou 6 unidades</span>'
            '<span>Pro galão 5 L: ideal para uso contínuo — rende até 10 frascos de 500 ml</span>'
            '<span>Pro: reduz drasticamente o uso de plástico e tem o melhor custo-benefício da linha</span>'
            '<span>Kits com 6 unidades: economize comprando em quantidade</span>'
            '</div></div>'
            '<div class="detail-section"><h3>Modo de uso</h3><div class="item-tags">'
            '<span>1. Agite o frasco suavemente antes de usar</span>'
            '<span>2. Borrife sobre a superfície a ser limpa</span>'
            '<span>3. Passe pano úmido ou esponja macia — não precisa enxaguar</span>'
            '<span>Refil e galão: transfira o conteúdo para o frasco com válvula spray</span>'
            '</div></div>'
            '<div class="detail-section"><h3>Precauções</h3><div class="item-tags">'
            '<span>Manter fora do alcance de crianças e animais</span>'
            '<span>Guardar em local fresco, seco e protegido da luz solar</span>'
            '</div></div></div>')
    body_sections = (gallery_html + extra_html) if gallery_html else '<div class="detail-sections">' + ''.join(section_parts) + '</div>'
    actions_html = ('<div class="detail-actions"><a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento ' + arrow + '</a>'
                    '<button class="product-link" type="button" data-close>Voltar aos catálogos</button>'
                    '<a class="product-link" href="catalogo-' + key + '.html">Abrir página do catálogo</a></div>')
    if gallery_html:
        hero_html = ('<div class="detail-hero detail-hero--solo"><div class="detail-body">'
                     '<h2>' + esc(title) + '</h2>'
                     '<p>' + esc(data.get('headline') or desc) + '</p></div>'
                     + actions_html + '</div>')
        foot_html = ''
    else:
        hero_html = (
            '<div class="detail-hero"><div class="detail-cover"><img src="' + detail_photos.get(key, catalog_photos[key]) + '" alt="' + (detail_alts.get(key) or ('Aplicação da linha ' + esc(title))) + '" loading="lazy" width="' + detail_sizes.get(key, ("1200" if catalog_photos[key].endswith("pisos-esportivos.webp") else "1024", "1024"))[0] + '" height="' + detail_sizes.get(key, ("1024", "1024"))[1] + '" /></div>'
            '<div class="detail-body"><h2>' + esc(title) + '</h2>'
            '<p>' + esc(data.get('headline') or desc) + '</p>'
            '<div class="detail-metrics"><div><strong>' + str(metrics_groups) + '</strong><span>grupos de solução</span></div><div><strong>' + str(metrics_items) + '</strong><span>itens catalogados</span></div><div><strong>' + esc(catalog_families[index]) + '</strong><span>família principal</span></div></div>'
            '<div class="chip-row">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in tags) + '</div>'
            '<p class="detail-note">' + esc(note_text) + '</p>'
            + actions_html + '</div></div>')
        foot_html = ('<div class="detail-foot"><p><strong>Quer o catálogo na mão?</strong> Receba a publicação completa e uma especificação alinhada ao seu espaço.</p>'
                     '<div class="detail-actions"><a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento</a>'
                     '</div></div>')
    detail_inner = (
        '<div class="wrap">'
        '<div class="crumbs"><a href="catalogos.html">Catálogos</a> / ' + esc(title) + '</div>'
        + hero_html + body_sections + foot_html +
        '</div>')
    Path('fragment-catalogo-' + key + '.html').write_text(
        '<script type="application/json" data-pg-info>' + product_info_json([key]) + '</script>' + detail_inner)
    detail_parts.append(
        '<section class="section catalog-detail" id="catalogo-' + key + '" data-detail="' + key + '"'
        ' data-src="fragment-catalogo-' + key + '.html"></section>')
    catalog_pages.append({
        'key': key, 'title': title, 'desc': desc, 'tags': tags, 'cover': cover,
        'headline': data.get('headline') or desc, 'family': catalog_families[index],
        'data': data, 'body_sections': body_sections, 'foot_html': foot_html, 'has_gallery': bool(gallery_html),
        'metrics_groups': metrics_groups, 'metrics_items': metrics_items, 'note_text': note_text,
        'photo': detail_photos.get(key, catalog_photos[key]), 'photo_alt': detail_alts.get(key) or ('Aplicação da linha ' + title),
        'photo_size': detail_sizes.get(key, ('1600', '1200')),
    })

showcase_css = """
  .catalog-hero { background: var(--black); color: #fff; border-bottom: 1px solid rgba(255,255,255,.12); overflow: hidden; }
  .catalog-hero-inner { padding: clamp(3.5rem, 7vw, 6rem) 1.25rem clamp(3rem, 6vw, 5rem); display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
  .catalog-hero h1 { font-size: clamp(2.4rem, 4.8vw, 4.1rem); }
  .catalog-hero .title-blue { color: #FF9A4D; }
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
  .showcase-aside button { display: flex; align-items: center; justify-content: space-between; gap: .4rem; width: 100%; border: 0; border-radius: 9px; padding: .65rem .8rem; background: transparent; color: var(--muted-strong); font: inherit; font-size: .85rem; font-weight: 600; text-align: left; cursor: pointer; }
  .showcase-aside button:hover { background: var(--soft); color: var(--ink); }
  .showcase-aside button[aria-pressed='true'] { background: var(--laranja-texto); color: #fff; }
  .showcase-aside button span { font-size: .72rem; opacity: .75; }
  .showcase-main { min-width: 0; }
  .showcase-toolbar { display: flex; flex-wrap: wrap; gap: .65rem; align-items: center; justify-content: space-between; margin-bottom: .4rem; }
  .showcase-search-label { font-size: .78rem; font-weight: 700; color: var(--muted-strong); }
  .showcase-search { display: block; width: 100%; min-width: 0; padding: .95rem 1.1rem; border: 1px solid var(--border-soft); border-radius: 12px; font: inherit; font-size: .92rem; color: var(--ink); background: #fff; }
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
  .chip-row { display: flex; flex-wrap: wrap; gap: .4rem; margin: 0; }
  .chip { display: inline-block; font-size: .75rem; line-height: 1.3; padding: .32rem .6rem; border: 1px solid var(--border-soft); background: var(--soft); border-radius: 8px; color: var(--muted-strong); }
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
  .catalog-detail { display: none; scroll-margin-top: 92px; }
  .catalog-detail.open, .catalog-detail:target { display: block; }
  .detail-hero { background: var(--soft); border: 1px solid var(--line); border-radius: 24px; padding: clamp(1.5rem, 3vw, 2.5rem); display: grid; grid-template-columns: 260px 1fr; gap: clamp(1.5rem, 4vw, 3rem); align-items: center; }
  .detail-cover { border-radius: 16px; overflow: hidden; aspect-ratio: 1/1; box-shadow: 0 18px 40px rgba(0,0,0,.15); background: #fff; display: grid; place-items: center; }
  .detail-cover img { width: 100%; height: 100%; object-fit: cover; }
  .detail-hero.detail-hero--wide { grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); }
  .detail-hero--solo { grid-template-columns: minmax(0, 1fr) auto; }
  .detail-hero--solo .detail-body > p { margin-bottom: 0; }
  .detail-hero--solo .detail-actions { margin: 0; }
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
  .pg-gallery { margin-top: 2.4rem; min-width: 0; max-width: 100%; }
  .pg-tabs { display: flex; gap: .3rem; overflow-x: auto; padding: .35rem; background: var(--soft); border: 1px solid var(--line); border-radius: 14px; scrollbar-width: thin; -webkit-overflow-scrolling: touch; width: 100%; min-width: 0; max-width: 100%; }
  .pg-tab { flex: 0 0 auto; display: inline-flex; align-items: center; gap: .5rem; border: 0; background: transparent; color: var(--muted-strong); font: inherit; font-weight: 700; font-size: .9rem; padding: .72rem 1rem; border-radius: 10px; cursor: pointer; white-space: nowrap; transition: background .2s, color .2s, box-shadow .2s; }
  .pg-tab small { font-size: .7rem; font-weight: 750; padding: .12rem .45rem; border-radius: 999px; background: rgba(0,0,0,.07); color: inherit; }
  .pg-tab:hover { background: #fff; color: var(--ink); }
  .pg-tab.is-active { background: var(--ink); color: #fff; box-shadow: 0 10px 22px rgba(0,0,0,.18); }
  .pg-tab.is-active small { background: var(--laranja-texto); color: #fff; }
  .pg-hint { font-size: .82rem; color: var(--muted); margin: 1.1rem 0 1.2rem; }
  .pg-panels, .pg-panel { min-width: 0; max-width: 100%; }
  .pg-panel { display: none; }
  .pg-panel.is-active { display: block; }
  .pg-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .9rem; width: 100%; min-width: 0; max-width: 100%; }
  @media (min-width: 1101px) { .pg-gallery--compact .pg-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (min-width: 1101px) { .pg-gallery--photo .pg-panel--trio .pg-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  .pg-card { display: flex; flex-direction: column; min-width: 0; max-width: 100%; border: 1px solid var(--line); border-radius: 16px; background: #fff; padding: 0; overflow: hidden; text-align: left; font: inherit; color: inherit; cursor: pointer; transition: transform .25s, box-shadow .25s, border-color .25s; }
  .pg-card:hover { transform: translateY(-3px); border-color: rgba(232,96,12,.4); box-shadow: 0 18px 34px rgba(0,0,0,.1); }
  .pg-card:focus-visible { outline: 3px solid rgba(232,96,12,.45); outline-offset: 2px; }
  .pg-card__media { display: grid; place-items: center; aspect-ratio: 1 / 1; background: #fff; padding: .45rem; border-bottom: 1px solid var(--border-soft); width: 100%; min-width: 0; }
  .pg-card__media img { width: 100%; height: 100%; object-fit: contain; }
  .pg-gallery--photo .pg-card__media { position: relative; overflow: hidden; }
  .pg-gallery--photo .pg-card__media::before { content: ''; position: absolute; inset: -12%; background-image: var(--pg-bg); background-size: cover; background-position: center; filter: blur(26px) saturate(1.08); opacity: .3; transform: scale(1.06); }
  .pg-gallery--photo .pg-card__media img { position: relative; z-index: 1; }
  .pg-gallery--wide .pg-card__media { aspect-ratio: 16 / 10; }
  .pg-card__name { display: block; padding: .72rem .8rem .82rem; font-size: .8rem; font-weight: 700; line-height: 1.35; color: var(--ink); }
  .pg-lightbox { position: fixed; inset: 0; z-index: 120; display: grid; place-items: center; padding: clamp(.75rem, 3vw, 2rem); }
  .pg-lightbox[hidden] { display: none; }
  .pg-lightbox [hidden] { display: none !important; }
  .pg-lightbox__backdrop { position: absolute; inset: 0; background: rgba(10,10,12,.86); }
  .pg-lightbox__figure { position: relative; z-index: 1; width: min(1040px, 100%); max-height: calc(100vh - 1.5rem); margin: 0; background: #fff; border-radius: 22px; overflow: hidden; box-shadow: 0 40px 90px rgba(0,0,0,.5); display: flex; }
  .pg-lightbox__layout { display: grid; grid-template-columns: minmax(0, 1.02fr) minmax(0, .98fr); width: 100%; max-height: calc(100vh - 1.5rem); min-height: 0; }
  .pg-lightbox__visual { position: relative; display: grid; place-items: center; background: var(--soft); border-right: 1px solid var(--border-soft); padding: clamp(1rem, 2.6vw, 2rem); min-height: 0; min-width: 0; }
  .pg-lightbox__media { display: grid; place-items: center; width: 100%; height: 100%; min-height: 0; }
  .pg-lightbox__media img { max-width: 100%; max-height: min(70vh, 560px); width: auto; height: auto; object-fit: contain; border-radius: 10px; }
  .pg-lightbox__info { padding: clamp(1.3rem, 2.6vw, 2.1rem); overflow-y: auto; min-height: 0; display: flex; flex-direction: column; align-items: flex-start; gap: .65rem; }
  .pg-lightbox__top { display: flex; align-items: center; gap: .8rem; width: 100%; padding-right: 2.4rem; }
  .pg-lightbox__group { font-size: .68rem; font-weight: 750; letter-spacing: .11em; text-transform: uppercase; color: var(--laranja-texto); }
  .pg-lightbox__count { margin-left: auto; font-size: .78rem; color: var(--muted); white-space: nowrap; }
  .pg-lightbox__name { font-family: 'Plus Jakarta Sans', sans-serif; font-size: clamp(1.3rem, 2.2vw, 1.7rem); line-height: 1.18; letter-spacing: -.025em; }
  .pg-lightbox__tag { display: inline-block; font-size: .72rem; font-weight: 700; letter-spacing: .02em; color: var(--laranja-texto); background: var(--surface-tint, #FFF3E8); border: 1px solid rgba(232,96,12,.22); border-radius: 999px; padding: .28rem .7rem; }
  .pg-lightbox__desc { font-size: .9rem; line-height: 1.65; color: var(--muted-strong); margin: .15rem 0 0; }
  .pg-lightbox__app { width: 100%; background: var(--soft); border: 1px solid var(--line); border-radius: 12px; padding: .8rem .95rem; }
  .pg-lightbox__label { display: block; font-size: .66rem; font-weight: 750; letter-spacing: .11em; text-transform: uppercase; color: var(--laranja-texto); margin-bottom: .3rem; }
  .pg-lightbox__app p { font-size: .84rem; line-height: 1.55; color: var(--ink); margin: 0; }
  .pg-lightbox__specs { display: grid; grid-template-columns: auto 1fr; gap: .45rem .9rem; width: 100%; margin: .1rem 0 0; padding: .85rem 0 0; border-top: 1px solid var(--border-soft); }
  .pg-lightbox__specs dt { font-size: .74rem; font-weight: 750; color: var(--muted-strong); }
  .pg-lightbox__specs dd { font-size: .8rem; line-height: 1.45; color: var(--ink); margin: 0; }
  .pg-lightbox__actions { display: flex; flex-wrap: wrap; gap: .55rem; width: 100%; margin-top: .35rem; }
  .pg-lightbox__actions .btn { font-size: .8rem; padding: .7rem 1.05rem; }
  .pg-lightbox__fine { font-size: .72rem; line-height: 1.5; color: var(--muted); margin: 0; }
  .pg-lightbox__close { position: absolute; top: .7rem; right: .7rem; z-index: 4; width: 42px; height: 42px; border-radius: 50%; border: 1px solid rgba(10,10,10,.1); background: #fff; color: var(--ink); font-size: 1.5rem; font-weight: 700; line-height: 1; display: grid; place-items: center; cursor: pointer; box-shadow: 0 6px 18px rgba(0,0,0,.28); transition: background .2s, color .2s; }
  .pg-lightbox__close:hover, .pg-lightbox__close:focus-visible { background: var(--laranja-texto); color: #fff; border-color: transparent; }
  .pg-lightbox__nav { position: absolute; top: 50%; transform: translateY(-50%); z-index: 3; width: 42px; height: 42px; border-radius: 50%; border: 0; background: rgba(255,255,255,.94); color: var(--ink); font-size: 1.7rem; line-height: 1; display: grid; place-items: center; cursor: pointer; box-shadow: 0 10px 22px rgba(0,0,0,.18); transition: background .2s, color .2s; }
  .pg-lightbox__nav:hover { background: var(--laranja-texto); color: #fff; }
  .pg-lightbox__nav--prev { left: .7rem; }
  .pg-lightbox__nav--next { right: .7rem; }
  @media (max-width: 860px) {
    .pg-lightbox { padding: .5rem; }
    .pg-lightbox__figure { border-radius: 16px; max-height: calc(100dvh - 1rem); overflow-y: auto; display: block; }
    .pg-lightbox__layout { grid-template-columns: 1fr; max-height: none; }
    .pg-lightbox__visual { border-right: 0; border-bottom: 1px solid var(--border-soft); padding: .9rem; min-height: 220px; }
    .pg-lightbox__media img { max-height: 40vh; }
    .pg-lightbox__info { overflow: visible; padding: 1.05rem 1.1rem 1.3rem; }
    .pg-lightbox__top { padding-right: 0; }
    .pg-lightbox__nav { width: 36px; height: 36px; font-size: 1.4rem; }
  }
  @media (max-width: 1100px) { .pg-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (max-width: 760px) {
    .pg-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .7rem; }
    .pg-tab { font-size: .82rem; padding: .62rem .85rem; }
    .pg-card__name { font-size: .76rem; padding: .62rem .65rem .7rem; }
    .pg-lightbox__name { font-size: 1.2rem; }
  }
  .site-header a:focus-visible, .site-header button:focus-visible, .btn:focus-visible, .product-card:focus-visible, .showcase-visual:focus-visible, .showcase-aside button:focus-visible, .field input:focus-visible, .field select:focus-visible, .field textarea:focus-visible { outline: 3px solid rgba(255,200,69,.55); outline-offset: 3px; }
  @media (max-width: 960px) {
    .catalog-hero-inner { grid-template-columns: 1fr; }
    .showcase-layout, .detail-hero, .detail-hero.detail-hero--wide { grid-template-columns: 1fr; }
    .detail-hero--solo .detail-actions { margin-top: 1.2rem; }
    .showcase-aside { position: static; }
    .showcase-aside nav { display: flex; flex-wrap: wrap; }
    .showcase-aside button { width: auto; }
  }
  @media (max-width: 760px) {
    .showcase-grid, .guidance-grid, .detail-sections { grid-template-columns: 1fr; }
    .detail-metrics { grid-template-columns: 1fr; }
    .showcase-search { min-width: 0; font-size: 1rem; }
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
<div class="showcase-guidance"><h2>Como funciona na prática</h2><p>Você não precisa baixar todos os PDFs para entender o que fazemos. Cada ficha resume a publicação, mostra os grupos de produtos e oferece dois caminhos diretos para receber o material completo e a especificação certa para a sua instituição.</p><div class="guidance-grid"><div class="guidance-card reveal"><h3>Filtre e compare</h3><p>Escolha uma família ou busque pelo nome do produto. As capas e fotos mostram onde cada linha se aplica.</p></div><div class="guidance-card reveal"><h3>Abra a ficha</h3><p>Veja os grupos de solução, os itens catalogados e monte sua lista de orçamento com produtos de qualquer catálogo.</p></div><div class="guidance-card reveal"><h3>Peça tudo junto</h3><p>Envie sua lista pelo formulário e deixe a Blanc'IE preparar a proposta com o catálogo e a especificação certa.</p></div></div></div>
</div></div></section>
""" + ''.join(detail_parts) + PG_LIGHTBOX + """
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Não encontrou o que procurava?</h2><p>Descreva o ambiente e o objetivo. A Blanc'IE cruza as linhas certas e monta uma proposta consultiva para o seu projeto.</p></div><a class="btn btn-light" href="contato.html">Falar com a Blanc'IE """ + arrow + """</a></div></section>
"""
lib_html = page("Catálogos | Blanc'IE — Explore por linha e solicite o PDF", "Explore os 11 catálogos Blanc'IE por linha e produto. Veja fichas completas e solicite o PDF pelo formulário.", 'catalogos.html', lib_body)
lib_html = lib_html.replace(extra, '\n' + showcase_css + '\n' + extra, 1)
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
  function loadDetail(view) {
    if (!view) return Promise.resolve();
    if (view.dataset.loaded === '1') return Promise.resolve();
    if (view._loadPromise) return view._loadPromise;
    if (!view.dataset.src) { view.dataset.loaded = '1'; return Promise.resolve(); }
    view._loadPromise = fetch(view.dataset.src).then(function(res) {
      if (!res.ok) throw new Error('detail');
      return res.text();
    }).then(function(html) {
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const infoScript = doc.querySelector('script[data-pg-info]');
      if (infoScript) {
        try {
          window.BLANC_PRODUCT_INFO = window.BLANC_PRODUCT_INFO || {};
          Object.assign(window.BLANC_PRODUCT_INFO, JSON.parse(infoScript.textContent));
        } catch (err) {}
        infoScript.remove();
      }
      view.innerHTML = doc.body.innerHTML;
      view.dataset.loaded = '1';
      if (window.blancSetupGalleries) window.blancSetupGalleries();
    }).catch(function() {
      window.location.href = 'catalogo-' + view.dataset.detail + '.html' + (view.dataset.item ? '?item=' + encodeURIComponent(view.dataset.item) : '');
    });
    return view._loadPromise;
  }
  function showDetail(key) {
    detailViews.forEach(function(view) { view.classList.toggle('open', view.dataset.detail === key); });
    if (!key) return;
    const view = detailViews.find(function(v) { return v.dataset.detail === key; });
    if (view) loadDetail(view);
  }
  function openCatalog(key) {
    window.location.hash = 'catalogo-' + key;
    showDetail(key);
    const section = document.querySelector('[data-detail="' + key + '"]');
    if (section && !matchMedia('(prefers-reduced-motion: reduce)').matches) section.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function closeCatalog() {
    if (window.location.hash !== '#catalogLibrary') history.replaceState(null, '', '#catalogLibrary');
    showDetail(null);
    const library = document.getElementById('catalogLibrary');
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) library.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function syncFromHash() {
    const hash = window.location.hash || '';
    if (hash.indexOf('#catalogo-') === 0 && document.querySelector('[data-detail="' + hash.replace('#catalogo-', '') + '"]')) {
      showDetail(hash.replace('#catalogo-', ''));
      return;
    }
    if (hash.indexOf('#catalogo-') === 0) history.replaceState(null, '', '#catalogLibrary');
    showDetail(null);
  }
  syncFromHash();
  if (window.location.hash.indexOf('#catalogo-') === 0) {
    const initialKey = window.location.hash.replace('#catalogo-', '');
    const initialSection = document.querySelector('[data-detail="' + initialKey + '"]');
    if (initialSection) requestAnimationFrame(function() {
      requestAnimationFrame(function() { initialSection.scrollIntoView({ block: 'start', behavior: 'auto' }); });
    });
  }
  window.addEventListener('hashchange', syncFromHash);
  document.addEventListener('click', function(event) {
    const opener = event.target.closest('[data-open]');
    if (opener) { event.preventDefault(); openCatalog(opener.dataset.open); return; }
    const closer = event.target.closest('[data-close]');
    if (closer) { event.preventDefault(); closeCatalog(); }
  });
  (function() {
    const params = new URLSearchParams(window.location.search);
    const catalogParam = params.get('catalogo');
    const itemParam = params.get('item');
    if (!catalogParam && !itemParam) return;
    let key = catalogParam;
    if (!key || !document.querySelector('[data-detail="' + key + '"]')) {
      key = null;
      if (itemParam) {
        const target = normalizeText(itemParam);
        const map = window.BLANC_ITEM_KEY || {};
        let matched = map[target] ? target : null;
        if (!matched) {
          matched = Object.keys(map).find(function(name) {
            return name.indexOf(target) !== -1 || (name.length > 3 && target.indexOf(name) !== -1);
          }) || null;
        }
        key = matched ? map[matched] : null;
      }
    }
    if (!key) return;
    const section = document.querySelector('[data-detail="' + key + '"]');
    if (section && itemParam) section.dataset.item = itemParam;
    showDetail(key);
    history.replaceState(null, '', '#catalogo-' + key);
    loadDetail(section).then(function() {
      if (itemParam && window.blancOpenProduct) window.blancOpenProduct(key, itemParam);
      if (!section) return;
      if (itemParam) {
        const gallery = section.querySelector('.pg-gallery');
        if (gallery) { gallery.scrollIntoView({ block: 'start', behavior: 'auto' }); return; }
      }
      section.scrollIntoView({ block: 'start', behavior: 'auto' });
    });
  })();
</script>
"""
item_key_map = {}
for index, (title, desc, pdf, tags, cover) in enumerate(lib_catalogs):
    key = catalog_keys[index]
    manifest = gallery_manifests.get(key)
    if not manifest:
        continue
    for group in manifest['groups']:
        for entry in group['items']:
            item_key_map[info_key(entry['name'])] = key
lib_script = ("\n<script>window.BLANC_PRODUCT_INFO = {};window.BLANC_ITEM_KEY = " + json.dumps(item_key_map, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ";</script>\n"
              "<script src=\"product-gallery.js\"></script>\n" + lib_script)
lib_html = lib_html.replace('<script>\n  const menuBtn', lib_script + '<script>\n  const menuBtn', 1)
Path('catalogos.html').write_text(lib_html)

# --- Páginas próprias de cada catálogo (URLs indexáveis + OG por catálogo) ---
for item in catalog_pages:
    key = item['key']
    title = item['title']
    headline = item['headline']
    section_html = (
        '<div class="head-row reveal"><div><h2>' + esc(title) + '</h2><p class="lead">' + esc(headline) + '</p></div>'
        '<a class="btn btn-primary" href="contato.html?catalogo=' + quote(title, safe='') + '">Solicitar orçamento ' + arrow + '</a></div>'
        '<div class="chip-row" style="margin-top:1rem">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in item['tags']) + '</div>'
        + item['body_sections'] + item['foot_html'])
    if not item['has_gallery']:
        section_html = (
            '<div class="detail-hero" style="margin-top:1.8rem"><div class="detail-cover"><img src="' + item['photo'] + '" alt="' + esc(item['photo_alt']) + '" width="' + item['photo_size'][0] + '" height="' + item['photo_size'][1] + '" /></div>'
            '<div class="detail-body"><h2>' + esc(title) + '</h2><p>' + esc(headline) + '</p>'
            '<div class="detail-metrics"><div><strong>' + str(item['metrics_groups']) + '</strong><span>grupos de solução</span></div><div><strong>' + str(item['metrics_items']) + '</strong><span>itens catalogados</span></div><div><strong>' + esc(item['family']) + '</strong><span>família principal</span></div></div>'
            '<div class="chip-row">' + ' '.join('<span class="chip">' + esc(t) + '</span>' for t in item['tags']) + '</div>'
            '<div class="detail-actions"><a class="btn btn-primary" href="contato.html?catalogo=' + quote(title, safe='') + '">Solicitar orçamento ' + arrow + '</a></div></div></div>'
            + item['body_sections'] + item['foot_html'])
    schema = {
        '@context': 'https://schema.org',
        '@type': 'CollectionPage',
        'name': title,
        'description': item['desc'],
        'url': 'https://www.oficialblanc.com.br/catalogo-' + key + '.html',
        'isPartOf': {'@type': 'WebSite', 'name': "Blanc'IE", 'url': 'https://www.oficialblanc.com.br/'},
        'about': {'@type': 'Thing', 'name': title},
    }
    if item['data'].get('sections'):
        names = []
        for section in item['data']['sections']:
            label = str(section.get('name', '')).strip()
            if label and 'orçamento' not in label.casefold() and label not in names:
                names.append(label)
        if names:
            schema['hasPart'] = [{'@type': 'WebPageElement', 'name': n} for n in names[:12]]
    page_body = (
        '<main>'
        '<section class="page-hero"><div class="wrap page-hero-inner">'
        '<div class="crumbs" style="margin-top:0"><a href="index.html">Início</a> / <a href="catalogos.html">Catálogos</a> / ' + esc(title) + '</div>'
        '<h1>' + esc(title) + '</h1><p class="lead">' + esc(headline) + '</p>'
        '<div class="detail-actions" style="margin-top:1.5rem"><a class="btn btn-primary" href="contato.html?catalogo=' + quote(title, safe='') + '">Solicitar orçamento ' + arrow + '</a>'
        '<a class="btn btn-outline" href="catalogos.html">Ver todos os catálogos</a></div>'
        '</div></section>'
        '<section class="section"><div class="wrap">' + section_html +
        '<div class="detail-foot"><p><strong>Quer o catálogo completo?</strong> A equipe Blanc\'IE envia a publicação e especifica os itens conforme o seu projeto.</p>'
        '<div class="detail-actions"><a class="btn btn-primary" href="contato.html?catalogo=' + quote(title, safe='') + '">Solicitar orçamento</a>'
        '<a class="btn btn-outline" href="catalogos.html">Voltar aos catálogos</a></div></div>'
        '</div></section>'
        + PG_LIGHTBOX +
        '<section class="cta-band"><div class="wrap cta-inner"><div><h2>Vamos especificar o seu projeto?</h2><p>Conte o que a instituição precisa. A Blanc\'IE cruza as linhas certas e prepara uma proposta consultiva.</p></div>'
        '<a class="btn btn-light" href="contato.html">Falar com a Blanc\'IE ' + arrow + '</a></div></section>'
    )
    extra_head = ('\n<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    page_title = title + " | Catálogo Blanc'IE"
    desc_meta = (headline if len(headline) < 150 else item['desc'])
    desc_meta = desc_meta.replace('"', "'")
    cat_html = page(page_title, desc_meta, 'catalogos.html', page_body,
                    og_image=item['photo'], og_size=item['photo_size'], extra_head=extra_head,
                    canonical='catalogo-' + key + '.html')
    cat_html = cat_html.replace(extra, '\n' + showcase_css + '\n' + extra, 1)
    data_script = ('<script>window.BLANC_PRODUCT_INFO = ' + product_info_json([key]) + ';</script>\n'
                   '<script src="product-gallery.js"></script>\n')
    cat_html = cat_html.replace('<script>\n  const menuBtn', data_script + '<script>\n  const menuBtn', 1)
    Path('catalogo-' + key + '.html').write_text(cat_html)

# --- Índice de produtos para a busca global ---
search_entries = []
for index, (title, desc, pdf, tags, cover) in enumerate(lib_catalogs):
    key = catalog_keys[index]
    manifest = gallery_manifests.get(key)
    if not manifest:
        continue
    for group in manifest['groups']:
        for entry in group['items']:
            search_entries.append({'n': entry['name'], 'c': key, 't': title, 'g': group['name'], 'i': entry['img']})
Path('product-index.js').write_text('window.BLANC_PRODUCTS = ' + json.dumps(search_entries, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n')

# --- Sitemap com todas as páginas, incluindo as páginas próprias de catálogo ---
sitemap_pages = [
    ('index.html', '1.0', 'weekly'),
    ('produtos.html', '0.9', 'monthly'),
    ('catalogos.html', '0.9', 'monthly'),
    ('solucoes.html', '0.8', 'monthly'),
    ('sobre.html', '0.7', 'monthly'),
    ('contato.html', '0.8', 'monthly'),
    ('privacidade.html', '0.3', 'yearly'),
]
for key in catalog_keys:
    sitemap_pages.append(('catalogo-' + key + '.html', '0.8', 'monthly'))
sitemap_urls = ''.join(
    '  <url><loc>https://www.oficialblanc.com.br/' + name + '</loc>'
    '<changefreq>' + freq + '</changefreq><priority>' + prio + '</priority></url>\n'
    for name, prio, freq in sitemap_pages)
Path('sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sitemap_urls + '</urlset>\n')

print('pages written')
