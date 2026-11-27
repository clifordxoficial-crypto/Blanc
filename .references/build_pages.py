from pathlib import Path
from urllib.parse import quote

s = Path('index.html').read_text()
h = s[:s.index('<main>')]
if 'ENV_SUPABASE_ANON_KEY' not in h:
    key_marker = '<meta charset="UTF-8" />'
    s = s.replace(key_marker, key_marker + '\n' + "<script>window.ENV_SUPABASE_URL = 'https://yxylsiihvdcujdlsoufc.supabase.co'; window.ENV_SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl4eWxzaWlodmRjdWpkbHNvdWZjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU3MTU5OTEsImV4cCI6MjExMTI5MTk5MX0.GjsIX0aVq1Qmfv7uTe_RXchBxcQfoEkPgXaEjuflAmc';</script>\n", 1)
h = s[:s.index('</head>') + 7]
header = s[s.index('<header class="site-header">'):s.index('<main>')]
header = header.replace('<a href="index.html" class="active" aria-current="page">Início</a>', '<a href="index.html" class="active">Início</a>')
header = header.replace('<a href="index.html" class="active" aria-current="page">Início</a>', '<a href="index.html" class="active">Início</a>')
footer = s[s.index('<footer class="site-footer">'):s.rindex('<script>')]
script = s[s.rindex('<script>'):s.index('</body>')]

extra = """
  .field input::placeholder, .field textarea::placeholder { color: var(--muted); }
  .library-layout { display: grid; grid-template-columns: 1fr; gap: 1.4rem; }
  .library-toolbar { display: flex; flex-wrap: wrap; gap: .65rem; align-items: center; justify-content: space-between; margin-bottom: .4rem; }
  .library-search { flex: 1 1 320px; min-width: 240px; padding: .95rem 1.1rem; border: 1px solid var(--border-soft); border-radius: 12px; font: inherit; font-size: .92rem; color: var(--ink); background: #fff; }
  .library-search:focus { outline: none; border-color: var(--laranja-texto); box-shadow: 0 0 0 3px rgba(232,96,12,.12); }
  .library-count { font-size: .86rem; color: var(--muted-strong); }
  .library-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.1rem; }
  .library-card { border: 1px solid var(--line); border-radius: 18px; padding: 1.45rem; background: #fff; display: flex; flex-direction: column; gap: .85rem; }
  .library-card h2 { font-size: 1.12rem; margin: 0; }
  .library-card p { font-size: .87rem; color: var(--muted-strong); line-height: 1.6; margin: 0; flex: 1; }
  .library-card .chip-row { margin: 0; }
  .library-card .chip { font-size: .71rem; }
  .library-card a { align-self: flex-start; }
  .library-card .btn { margin-top: .2rem; font-size: .78rem; padding: .55rem .85rem; }
  .library-toolbar, .library-search, .library-section-title { scroll-margin-top: 100px; }
  .library-card[data-hidden='true'] { display: none; }
  .library-empty { display: none; border: 1px dashed var(--border-soft); border-radius: 18px; padding: 2.2rem; text-align: center; background: #fff; }
  .library-empty.show { display: block; }
  .library-empty p { color: var(--muted-strong); margin: 0; }
  .library-section-title { margin: 2.5rem 0 1rem; font-size: clamp(1.5rem, 3vw, 2rem); }
  .library-intro { margin: -.4rem 0 1.4rem; max-width: 780px; font-size: .9rem; color: var(--muted-strong); line-height: 1.6; }
  .library-index article { min-width: 0; }
  .library-index p { overflow-wrap: anywhere; }
  .library-index { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.1rem; }
  .library-index article { border-top: 1px solid var(--line); padding-top: 1.2rem; }
  .library-index h3 { font-size: 1rem; margin: 0 0 .6rem; }
  .library-index p { font-size: .88rem; color: var(--muted-strong); line-height: 1.6; margin: 0; }

  .catalog-aside nav a::after { content: '↗'; font-size: .8rem; color: var(--laranja); opacity: .5; }
  .site-header a:focus-visible, .site-header button:focus-visible, .btn:focus-visible, .product-card:focus-visible, .catalog-aside a:focus-visible, .field input:focus-visible, .field select:focus-visible, .field textarea:focus-visible { outline: 3px solid rgba(232,96,12,.5); outline-offset: 3px; }
  @media (max-width: 420px) { .brand-mark { width: 37px; height: 37px; } .brand-name { font-size: 1.1rem; } .hero-cta .btn { width: 100%; } }
  @media (max-width: 420px) { .cta-inner .btn { width: 100%; } .footer-bottom { flex-direction: column; gap: .4rem; } }
  .cta-inner { padding-block: clamp(3.5rem,7vw,5rem); }
  /* inner pages */
  .page-hero { background: var(--soft); border-bottom: 1px solid var(--line); overflow: hidden; }
  .page-hero-inner { padding: clamp(3.5rem, 7vw, 6rem) 0 clamp(3rem, 6vw, 5rem); position: relative; }
  .page-hero h1 { margin-top: 1.1rem; max-width: 900px; }
  .page-hero .lead { max-width: 690px; margin-top: 1.3rem; }
  .crumbs { font-size: .8rem; color: var(--muted-strong); margin-top: 1.5rem; font-family: 'Geist', sans-serif; }
  .crumbs a:hover { color: var(--laranja); }
  .page-hero .eyebrow { max-width: 100%; }
  .split { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 5vw, 5.5rem); align-items: center; }
  .split .image-card { border-radius: 24px; overflow: hidden; box-shadow: 0 24px 60px rgba(0,0,0,.1); aspect-ratio: 4/3.4; }
  .split .image-card img { width: 100%; height: 100%; object-fit: cover; }
  .split h2 { margin-top: 1rem; }
  .split .lead { margin-top: 1.2rem; }
  .feature-list { list-style: none; padding: 0; margin: 1.8rem 0 0; display: grid; gap: .9rem; }
  .feature-list li { display: flex; gap: .85rem; align-items: flex-start; font-size: .94rem; line-height: 1.55; }
  .feature-list li svg { color: var(--laranja); margin-top: .12rem; }
  .stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-top: 3.5rem; }
  .stat-box { border: 1px solid var(--line); border-radius: 18px; padding: 1.8rem; background: #fff; }
  .stat-box strong { display: block; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 2rem; font-weight: 800; letter-spacing: -.06em; color: var(--laranja); }
  .stat-box span { font-size: .86rem; color: var(--muted); }
  .catalog-layout { display: grid; grid-template-columns: 250px 1fr; gap: 3rem; align-items: start; }
  .catalog-aside { position: sticky; top: 100px; }
  .catalog-aside h2 { font-family: 'Geist', sans-serif; font-size: .86rem; letter-spacing: .14em; text-transform: uppercase; color: var(--muted-strong); margin-bottom: 1rem; }
  .catalog-aside nav a { display: flex; align-items: center; justify-content: space-between; padding: .68rem .85rem; border-radius: 9px; font-size: .83rem; font-weight: 600; color: var(--muted-strong); transition: background .2s, color .2s; }
  .catalog-aside nav a:hover, .catalog-aside nav a:focus-visible { background: #EADFD5; color: #7A3202; }
  .catalog-aside .btn { margin-top: 1.4rem; width: 100%; }
  .catalog-item { display: grid; grid-template-columns: 320px 1fr; gap: 2rem; padding: 2.5rem 0; border-top: 1px solid var(--line); scroll-margin-top: 100px; }
  .catalog-item:first-child { border-top: 0; padding-top: 0; }
  .catalog-thumb { border-radius: 18px; overflow: hidden; aspect-ratio: 4/3; box-shadow: 0 12px 30px rgba(0,0,0,.08); }
  .catalog-thumb img { width: 100%; height: 100%; object-fit: cover; }
  .catalog-copy .product-index { display: block; margin-bottom: .7rem; }
  .catalog-copy h2 { font-size: clamp(1.6rem, 2.5vw, 2.1rem); margin-bottom: .9rem; }
  .catalog-copy p { font-size: .93rem; color: var(--muted); margin: 0 0 1.2rem; }
  .chip-row { display: flex; flex-wrap: wrap; gap: .5rem; margin-bottom: 1.4rem; }
  .chip { font-size: .74rem; font-weight: 650; background: var(--surface-tint); border-radius: 999px; padding: .45rem .8rem; color: var(--muted-strong); }
  .solutions-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.2rem; }
  .solution-card { border: 1px solid var(--line); border-radius: 22px; overflow: hidden; background: #fff; display: flex; flex-direction: column; transition: transform .3s, box-shadow .3s; }
  .solution-card:hover { transform: translateY(-4px); box-shadow: 0 18px 42px rgba(0,0,0,.08); }
  .solution-card > img { width: 100%; height: 230px; object-fit: cover; }
  .solution-body { padding: 1.7rem; flex: 1; display: flex; flex-direction: column; }
  .solution-body h3 { font-size: 1.3rem; }
  .solution-body p { font-size: .9rem; color: var(--muted); margin: .75rem 0 1.2rem; flex: 1; }
  .solution-body ul { list-style: none; padding: 0; margin: 0; display: grid; gap: .55rem; }
  .solution-body li { font-size: .85rem; display: flex; gap: .6rem; align-items: flex-start; }
  .solution-body li::before { content: ''; width: 6px; height: 6px; background: var(--laranja); border-radius: 50%; margin-top: .5rem; flex: none; }
  .contact-grid { display: grid; grid-template-columns: .9fr 1.1fr; gap: clamp(2rem, 5vw, 5rem); align-items: start; }
  .contact-info h2 { margin-top: 1rem; }
  .contact-info .lead { margin-top: 1.2rem; }
  .contact-points { margin-top: 2rem; display: grid; gap: 1rem; }
  .contact-point { display: flex; gap: 1rem; align-items: flex-start; border: 1px solid var(--line); border-radius: 15px; padding: 1.15rem; background: #fff; }
  .contact-point .audience-icon { flex: none; }
  .contact-point strong { display: block; font-family: 'Plus Jakarta Sans', sans-serif; font-size: .92rem; }
  .contact-point span { display: block; font-size: .84rem; color: var(--muted); margin-top: .25rem; line-height: 1.5; }
  .form-card { border: 1px solid var(--line); border-radius: 24px; padding: clamp(1.5rem, 3vw, 2.5rem); box-shadow: 0 20px 55px rgba(0,0,0,.07); background: #fff; }
  .form-card h3 { font-size: 1.35rem; margin-bottom: .5rem; }
  .form-card > p { font-size: .88rem; color: var(--muted); margin: 0 0 1.6rem; }
  .field { margin-bottom: 1.1rem; }
  .field label { display: block; font-size: .8rem; font-weight: 700; margin-bottom: .45rem; }
  .field input, .field select, .field textarea { width: 100%; border: 1px solid #DDD7D0; border-radius: 10px; padding: .82rem .95rem; font-size: .9rem; font-family: inherit; color: var(--ink); background: #fff; transition: border-color .2s, box-shadow .2s; outline: none; }
  .field input:focus, .field select:focus, .field textarea:focus { border-color: var(--laranja); box-shadow: 0 0 0 3px rgba(232,96,12,.1); }
  .field textarea { resize: vertical; min-height: 115px; }
  .field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
  .form-card .btn { width: 100%; margin-top: .6rem; }
  .form-note { font-size: .8rem; color: var(--muted-strong); text-align: center; margin-top: .9rem; }
  .form-success { display: none; background: #F1F8F2; border: 1px solid #CDE6D1; border-radius: 14px; padding: 1.2rem; margin-top: 1rem; font-size: .9rem; color: #256b32; }
  .form-success.show { display: block; }
  button:disabled { opacity: .65; cursor: wait; }
  .form-card form[style*="none"] + .form-success { border-radius: 14px; }
  .path-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.1rem; }
  .path-card { border: 1px solid var(--line); border-radius: 20px; background: #fff; padding: 1.7rem; }
  .path-card .product-index { display: block; margin-bottom: .7rem; }
  .path-card h3 { font-size: 1.08rem; }
  .path-card p { font-size: .88rem; color: var(--muted); margin: .7rem 0 1.1rem; line-height: 1.6; }
  .path-card a { font-size: .84rem; }
  .field input[aria-invalid="true"], .field select[aria-invalid="true"], .field textarea[aria-invalid="true"] { border-color: #C0392B; box-shadow: 0 0 0 3px rgba(192,57,43,.08); }
  .field-error { display: none; color: #C0392B; font-size: .76rem; margin-top: .35rem; }
  .field-error.show { display: block; }
  @media (max-width: 960px) {
    .catalog-layout { grid-template-columns: 1fr; }
    .catalog-aside { position: static; }
    .catalog-aside nav { display: flex; flex-wrap: wrap; gap: .35rem; }
    .catalog-aside .btn { width: auto; }
    .contact-grid { grid-template-columns: 1fr; }
  }
  @media (max-width: 760px) {
    .split, .solutions-grid, .stats-grid, .path-grid, .library-grid, .library-index { grid-template-columns: 1fr; }
    .catalog-item { grid-template-columns: 1fr; gap: 1.3rem; padding: 2rem 0; }
    .field-row { grid-template-columns: 1fr; }
  }
"""
h = h.replace('</style>', extra + '\n</style>')

ORIG_TITLE = "<title>Blanc'IE | Mobiliário, Inclusão e Soluções Educacionais no Paraná</title>"
ORIG_DESC = '<meta name="description" content="Blanc Inovações Educacionais: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos esportivos, robótica e Real Touch. Do projeto à entrega, em todo o Paraná." />'

CONFIG = "<script>window.ENV_SUPABASE_URL = 'https://yxylsiihvdcujdlsoufc.supabase.co'; window.ENV_SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl4eWxzaWlodmRjdWpkbHNvdWZjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU3MTU5OTEsImV4cCI6MjExMTI5MTk5MX0.GjsIX0aVq1Qmfv7uTe_RXchBxcQfoEkPgXaEjuflAmc';</script>"

def page(title, desc, active, body):
    hh = h.replace(ORIG_TITLE, '<title>' + title + '</title>').replace(ORIG_DESC, '<meta name="description" content="' + desc + '" />')
    if 'ENV_SUPABASE_ANON_KEY' not in hh:
        hh = hh.replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n' + CONFIG, 1)
    hh_header = header
    for href in ['index.html', 'sobre.html', 'produtos.html', 'catalogos.html', 'solucoes.html', 'contato.html']:
        hh_header = hh_header.replace('<a href="' + href + '" class="active" aria-current="page">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" class="active">', '<a href="' + href + '">')
        hh_header = hh_header.replace('<a href="' + href + '" aria-current="page">', '<a href="' + href + '">')
    hh_header = hh_header.replace('<a href="' + active + '">', '<a href="' + active + '" class="active" aria-current="page">', 1)
    return hh + hh_header + body + '\n</main>\n\n' + footer + script + '</body>\n</html>\n'

arrow = '<svg class="svg-i" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
check = '<svg class="svg-i" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></svg>'

sobre_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><span class="eyebrow">Quem somos</span><h1>Inovação educacional com presença, escuta e propósito.</h1><p class="lead">A Blanc Inovações Educacionais — Blanc'IE — transforma espaços de aprendizagem, inclusão e convivência. Somos parceiros de escolas e instituições em todo o Paraná, do primeiro desenho à entrega final.</p><div class="crumbs"><a href="index.html">Início</a> / Sobre</div></div></section>
<section class="section"><div class="wrap split">
  <div class="reveal"><span class="eyebrow">Nossa história</span><h2>Um braço da indústria dentro da escola</h2><p class="lead">Atuamos como extensão da própria indústria na grande maioria das nossas linhas. Essa proximidade nos permite unir duas coisas que raramente caminham juntas: preço direto de fábrica e atendimento verdadeiramente consultivo.</p><p class="lead">Cada projeto começa pela escuta. Entendemos o espaço, o público e a proposta pedagógica antes de indicar qualquer produto. O resultado é um ambiente que funciona no dia a dia — seguro, acessível e durável.</p><ul class="feature-list"><li>''' + check + '''<span><strong>Escola pública e privada:</strong> soluções para diferentes realidades orçamentárias e pedagógicas.</span></li><li>''' + check + '''<span><strong>Poder público:</strong> atendimento a prefeituras e secretarias de educação com especificação técnica.</span></li><li>''' + check + '''<span><strong>Inclusão:</strong> produtos e projetos para APAEs, neurodivergência e acessibilidade.</span></li></ul></div>
  <div class="image-card reveal"><img src="images/hero-sala-inclusiva.webp" alt="Ambiente escolar inclusivo projetado pela Blanc'IE" loading="lazy" /></div>
</div>
<div class="wrap stats-grid">
  <div class="stat-box reveal"><strong>8</strong><span>linhas de produtos e soluções integradas</span></div>
  <div class="stat-box reveal"><strong>PR</strong><span>atendimento em todo o estado do Paraná</span></div>
  <div class="stat-box reveal"><strong>100%</strong><span>do projeto ao acompanhamento final</span></div>
</div>
</section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><span class="eyebrow">Nosso compromisso</span><h2 style="margin-top:1rem">O que nos guia todos os dias</h2></div></div>
<div class="solutions-grid">
  <div class="solution-card reveal"><div class="solution-body"><h3>Acessibilidade de verdade</h3><p>Não tratamos inclusão como acessório. Do tampo tátil em Braille à comunicação por olhar, buscamos autonomia para cada estudante.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Qualidade que permanece</h3><p>Produtos pensados para o uso intensivo da rotina escolar: resistência, segurança e manutenção simples.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Relação de confiança</h3><p>Acompanhamos gestores e educadores antes, durante e depois da entrega. Cada espaço é um relacionamento de longo prazo.</p></div></div>
  <div class="solution-card reveal"><div class="solution-body"><h3>Preço com transparência</h3><p>Como braço extensor da indústria, entregamos valor direto de fábrica sem abrir mão do suporte técnico.</p></div></div>
</div></div></section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><span class="eyebrow">Da intenção ao resultado</span><h2 style="margin-top:1rem">Como uma parceria Blanc'IE acontece</h2></div><p class="lead">O processo é simples e transparente. Você participa das decisões e recebe suporte técnico em cada etapa.</p></div>
<div class="steps">
<div class="step reveal"><h3>1. Conversa inicial</h3><p>Conte o que a instituição precisa, o público atendido e o prazo desejado.</p></div>
<div class="step reveal"><h3>2. Visita e diagnóstico</h3><p>Analisamos o espaço e as rotinas para indicar configurações realmente adequadas.</p></div>
<div class="step reveal"><h3>3. Proposta e aprovação</h3><p>Você recebe os produtos, as opções de especificação e os valores para decidir com segurança.</p></div>
<div class="step reveal"><h3>4. Entrega e acompanhamento</h3><p>Acompanhamos a implantação e seguimos disponíveis para ajustes e próximas fases.</p></div>
</div></div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Conheça as soluções que preparamos para a sua instituição</h2><p>Veja o catálogo completo ou converse com a nossa equipe sobre o seu projeto.</p></div><a class="btn btn-light" href="contato.html">Falar com a Blanc'IE ''' + arrow + '''</a></div></section>
'''
Path('sobre.html').write_text(page("Sobre a Blanc'IE | Inovações Educacionais no Paraná", 'Conheça a Blanc Inovações Educacionais, que transforma espaços de aprendizagem e inclusão em escolas, prefeituras e APAEs no Paraná.', 'sobre.html', sobre_body))

items = [
 ('mobiliario', '01 — MOBILIÁRIO', 'Mobiliário Escolar, Corporativo e Inclusivo', 'images/mobiliario-inclusivo.webp', 'Mesas e cadeiras para salas de aula, refeitórios e bibliotecas, conjuntos do professor, armários, estantes e soluções completas de organização. Também desenvolvemos o conjunto sensorial com tampo tátil que traz o alfabeto completo e os números de 0 a 9 em alto relevo e em Braille, permitindo o aprendizado pelo toque.', ['Conjuntos escolares', 'Refeitórios e bibliotecas', 'Armários e estantes', 'Tampo tátil e Braille']),
 ('sensorial', '02 — INCLUSÃO', 'Salas Sensoriais — Método Snoezelen', 'images/sala-sensorial-snoezelen.webp', 'Projetos completos voltados para inclusão, neurodivergência e regulação sensorial. Planejamos cada elemento do ambiente para acolher, estimular e acalmar, respeitando o ritmo e as necessidades de cada estudante.', ['Projeto completo', 'Estimulação multisensorial', 'Regulação sensorial', 'Acessibilidade e segurança']),
 ('assistiva', '03 — ACESSIBILIDADE', 'Tecnologia Assistiva e Comunicação Alternativa', 'images/tecnologia-assistiva.webp', 'Soluções de acessibilidade e comunicação por movimentos da cabeça, gestos faciais e olhar. Contamos ainda com aplicativos de comunicação alternativa e atividades adaptadas para inclusão e aprendizagem.', ['Comunicação por olhar', 'Gestos faciais e cabeça', 'Apps de comunicação alternativa', 'Atividades adaptadas']),
 ('playgrounds', '04 — RECREAÇÃO', 'Playgrounds, Recreação e Áreas Externas', 'images/playground-modular.webp', 'Linha completa para crianças a partir de 2 anos, com playgrounds modulares que permitem ao cliente comprar um modelo inicial e expandir a estrutura ao longo do tempo. Também oferecemos casinhas, bancos de jardim e diversos itens recreativos.', ['Playgrounds modulares', 'Expansão por etapas', 'Casinhas e bancos', 'Áreas externas']),
 ('pedagogicos', '05 — PEDAGÓGICO', 'Materiais Escolares e Apoio Pedagógico', 'images/materiais-escolares.webp', 'Agendas, diários, fichários, cadernos ecológicos, brinquedoteca e recursos para contação de histórias. Personalização para a identidade de cada instituição.', ['Agendas e diários', 'Fichários docentes', 'Brinquedoteca', 'Recursos de contação de histórias']),
 ('pisos', '06 — ESPORTE', 'Pisos Esportivos e Emborrachados', 'images/pisos-esportivos.webp', 'Pisos modulares para quadras e pisos de absorção de impacto para playgrounds. Uma base segura para o esporte, a recreação e o brincar com tranquilidade.', ['Pisos modulares para quadras', 'Absorção de impacto', 'Áreas de playground', 'Instalação acompanhada']),
 ('robotica', '07 — TECH & BRINCAR', 'Brinquedos Pedagógicos e Robótica', 'images/robotica-brinquedos.webp', 'Jogos, brinquedos educativos em madeira e kits Modelix que unem brincar, experimentar e aprender — da educação infantil ao ensino médio.', ['Jogos e brinquedos em madeira', 'Kits Modelix', 'AVA Modelix', 'Aprendizagem pela prática']),
 ('real-touch', '08 — INTERATIVIDADE', 'Real Touch', 'images/tecnologia-assistiva.webp', 'Dispositivo que transforma a projeção em qualquer superfície, como parede ou chão, e também a própria TV em um ambiente interativo sensível ao toque — sem depender da compra de uma tela interativa pronta.', ['Projeção interativa', 'Parede e chão', 'TV sensível ao toque', 'Sem tela interativa dedicada']),
]

nav = ''.join('<a href="#' + i[0] + '">' + i[2].split(' — ')[0][:32] + '</a>' for i in items)
cat_parts = []
for i in items:
    chips = ''.join('<span class="chip">' + c + '</span>' for c in i[5])
    cat_parts.append(
        '<article class="catalog-item reveal" id="' + i[0] + '">'
        '<div class="catalog-thumb"><img src="' + i[3] + '" alt="' + i[2] + '" loading="lazy" /></div>'
        '<div class="catalog-copy"><span class="product-index">' + i[1] + '</span>'
        '<h2>' + i[2] + '</h2><p>' + i[4] + '</p>'
        '<div class="chip-row">' + chips + '</div>'
        '<a class="product-link" href="contato.html">Solicitar informações sobre esta linha ' + arrow + '</a></div></article>'
    )
cat = ''.join(cat_parts)

produtos_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><span class="eyebrow">Catálogo Blanc'IE</span><h1>Oito linhas para equipar cada ambiente de aprendizagem.</h1><p class="lead">Esta página resume as famílias de soluções. Para nomes de produtos, marcas e fichas técnicas, acesse a <a href="catalogos.html">biblioteca de catálogos</a>.</p><div class="crumbs"><a href="index.html">Início</a> / Produtos</div></div></section>
<section class="section"><div class="wrap catalog-layout">
<aside class="catalog-aside"><h2>Navegue pelo catálogo</h2><nav aria-label="Linhas de produto">''' + nav + '''</nav><a class="btn btn-primary" href="contato.html">Solicitar orçamento ''' + arrow + '''</a><a class="btn btn-outline" style="margin-top:.7rem;width:100%" href="catalogos.html">Ver catálogos ''' + arrow + '''</a></aside>
<div>''' + cat + '''</div>
</div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Precisa de uma especificação personalizada?</h2><p>Nossa equipe técnica ajuda a combinar linhas e definir a configuração ideal para o seu espaço.</p></div><a class="btn btn-light" href="contato.html">Falar com um especialista ''' + arrow + '''</a></div></section>
'''
Path('produtos.html').write_text(page("Catálogo de Produtos | Blanc'IE", "Catálogo completo Blanc'IE: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos, robótica e Real Touch.", 'produtos.html', produtos_body))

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
    solparts.append(
        '<article class="solution-card reveal"><img src="' + so[1] + '" alt="' + so[0] + '" loading="lazy" />'
        '<div class="solution-body"><h3>' + so[0] + '</h3><p>' + so[2] + '</p><ul>' + lis + '</ul>'
        '<a class="product-link" style="margin-top:1.2rem" href="contato.html">Planejar este ambiente ' + arrow + '</a></div></article>'
    )
solcards = ''.join(solparts)

solucoes_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><span class="eyebrow">Soluções por ambiente</span><h1>Do projeto à entrega: o espaço inteiro pensado como uma experiência.</h1><p class="lead">Mais do que fornecer produtos, combinamos linhas, atendimento técnico e especificação para que cada ambiente cumpra seu papel pedagógico.</p><div class="crumbs"><a href="index.html">Início</a> / Soluções</div></div></section>
<section class="section"><div class="wrap"><div class="head-row reveal"><div><span class="eyebrow">Ambientes que transformam</span><h2 style="margin-top:1rem">Escolha o desafio. Nós ajudamos a desenhar a resposta.</h2></div><p class="lead">Cada solução pode ser adaptada à realidade da instituição, ao público atendido e ao investimento disponível.</p></div><div class="solutions-grid">''' + solcards + '''</div></div></section>
<section class="section process"><div class="wrap split"><div class="reveal"><span class="eyebrow">Metodologia</span><h2>Um projeto integrado, com um único interlocutor</h2><p class="lead">Você não precisa coordenar diversos fornecedores. A Blanc'IE acompanha diagnóstico, especificação, fabricação, entrega e implantação em cada uma das soluções.</p><ul class="feature-list"><li>''' + check + '''<span>Diagnóstico do espaço e das necessidades reais da equipe pedagógica.</span></li><li>''' + check + '''<span>Combinação de produtos das nossas oito linhas conforme o objetivo do ambiente.</span></li><li>''' + check + '''<span>Preço direto de fábrica na maior parte das linhas, com transparência desde o início.</span></li><li>''' + check + '''<span>Acompanhamento técnico na entrega e nas etapas seguintes.</span></li></ul></div><div class="image-card reveal"><img src="images/sala-sensorial-snoezelen.webp" alt="Sala sensorial Snoezelen implantada pela Blanc'IE" loading="lazy" /></div></div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Tem um espaço para transformar?</h2><p>Conte sua ideia. Devolvemos uma proposta consultiva com as melhores opções para a sua instituição.</p></div><a class="btn btn-light" href="contato.html">Iniciar um projeto ''' + arrow + '''</a></div></section>
'''
Path('solucoes.html').write_text(page("Soluções por Ambiente | Blanc'IE", "Soluções Blanc'IE para salas de aula inclusivas, salas sensoriais, áreas externas, quadras, robótica e rotina pedagógica, do projeto à entrega.", 'solucoes.html', solucoes_body))

contato_body = '''
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><span class="eyebrow">Contato e orçamento</span><h1>Vamos conversar sobre o seu projeto?</h1><p class="lead">Preencha o formulário com os detalhes da sua necessidade. Nossa equipe entra em contato para entender o espaço, indicar soluções e preparar uma proposta.</p><div class="crumbs"><a href="index.html">Início</a> / Contato</div></div></section>
<section class="section"><div class="wrap contact-grid">
<div class="contact-info reveal"><span class="eyebrow">Atendimento consultivo</span><h2>Uma conversa é o primeiro passo</h2><p class="lead">Atendemos escolas públicas e privadas, prefeituras, secretarias de educação, APAEs e instituições em todo o Paraná. Quanto mais contexto você nos der, mais precisa será a nossa proposta.</p>
<div class="contact-points">
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M4 5h16v14H4zM4 7l8 6 8-6"/></svg></div><div><strong>Orçamentos e especificações</strong><span>Envie a lista de itens, medidas do espaço e prazo desejado. Retornamos com uma proposta consultiva.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg></div><div><strong>Atendimento em todo o Paraná</strong><span>Planejamento, entrega e acompanhamento para instituições de todas as regiões do estado.</span></div></div>
<div class="contact-point"><div class="audience-icon"><svg class="svg-i" viewBox="0 0 24 24"><path d="M12 3l8 4v6c0 5-3.4 7.6-8 9-4.6-1.4-8-4-8-9V7zM9 12l2 2 4-4"/></svg></div><div><strong>Preço direto de fábrica</strong><span>Na maior parte das linhas, você compra sem intermediários e conta com suporte técnico da nossa equipe.</span></div></div>
</div>
<p style="margin-top:2rem"><a class="btn btn-outline" href="produtos.html">Ver catálogo antes de solicitar ''' + arrow + '''</a></p>
</div>
<div class="form-card reveal"><h3>Solicite uma proposta</h3><p>Preencha os campos abaixo. Quanto mais detalhes, melhor poderemos ajudar.</p>
<form id="quoteForm" novalidate>
<div class="field-row"><div class="field"><label for="nome">Nome completo *</label><input id="nome" name="nome" type="text" autocomplete="name" placeholder="Como podemos te chamar?" required /><span class="field-error" id="erro-nome" role="alert">Informe seu nome.</span></div><div class="field"><label for="instituicao">Instituição</label><input id="instituicao" name="instituicao" type="text" autocomplete="organization" placeholder="Escola, prefeitura, APAE..." /></div></div>
<div class="field-row"><div class="field"><label for="email">E-mail *</label><input id="email" name="email" type="email" autocomplete="email" placeholder="voce@instituicao.com.br" required /><span class="field-error" id="erro-email" role="alert">Informe um e-mail válido.</span></div><div class="field"><label for="telefone">Telefone / WhatsApp</label><input id="telefone" name="telefone" type="tel" autocomplete="tel" placeholder="(00) 00000-0000" /></div></div>
<div class="field"><label for="interesse">O que você precisa? *</label><select id="interesse" name="interesse" required><option value="">Selecione uma opção</option><option>Mobiliário escolar, corporativo e inclusivo</option><option>Sala sensorial Snoezelen</option><option>Tecnologia assistiva e comunicação alternativa</option><option>Playgrounds e áreas externas</option><option>Materiais e recursos pedagógicos</option><option>Pisos esportivos e emborrachados</option><option>Brinquedos pedagógicos e robótica</option><option>Real Touch</option><option>Projeto completo / múltiplas linhas</option><option>Catálogo específico / produto identificado</option></select><span class="field-error" id="erro-interesse" role="alert">Selecione uma opção.</span></div>
<div class="field"><label for="mensagem">Conte mais sobre o projeto *</label><textarea id="mensagem" name="mensagem" placeholder="Quantidade de alunos, tamanho do espaço, prazo e demais informações..." required></textarea><span class="field-error" id="erro-mensagem" role="alert">Descreva um pouco sobre o projeto.</span></div>
<button class="btn btn-primary" type="submit">Enviar solicitação ''' + arrow + '''</button>
<p class="form-note">Ao enviar, você concorda em receber contato da Blanc'IE sobre esta solicitação.</p>
</form>
<div class="form-success" id="formSuccess" role="status" aria-live="polite"><strong>Solicitação registrada!</strong><br />Obrigado pelo contato. Nossa equipe retornará em breve para conversar sobre o seu projeto.</div>
</div>
</div></section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><span class="eyebrow">Antes de escrever</span><h2 style="margin-top:1rem">O que vale registrar na sua mensagem</h2></div><p class="lead">Alguns detalhes aceleram o diagnóstico e deixam a proposta mais próxima do que a sua instituição realmente precisa.</p></div>
<div class="path-grid">
<div class="path-card reveal"><span class="product-index">01 — ESPAÇO</span><h3>Onde será implantado</h3><p>Informe o tipo de ambiente, a área disponível e se já existe mobiliário a manter ou substituir.</p></div>
<div class="path-card reveal"><span class="product-index">02 — PÚBLICO</span><h3>Quem vai utilizar</h3><p>Descreva a faixa etária, a quantidade de estudantes e eventuais necessidades de acessibilidade.</p></div>
<div class="path-card reveal"><span class="product-index">03 — PRAZO</span><h3>Quando precisa estar pronto</h3><p>Compartilhe a data desejada e se a entrega será feita por etapas. Você também pode consultar o catálogo antes.</p></div>
</div></div></section>
'''
# --- Biblioteca de catálogos (PDFs canônicos) ---
lib_catalogs = [
('Catálogo Interativo 2026', 'Visão navegável por segmento e ambiente: CEI, escola, colégio, faculdade, prefeituras, APAEs, igrejas e condomínios, com nomes de produtos de todas as linhas.', 'Blanc_Catalogo_Interativo_2026.pdf.pdf', ['Catálogo-mestre', '12 ambientes', 'Produtos por segmento', 'Referência canônica']),
('Catálogo Completo 2026', 'Índice das dez linhas Blanc com as publicações técnicas de cada família.', 'Cat_logo_Blanc_-_Completo_-_2026.pdf', ['10 linhas', 'Índice de publicações', 'Visão geral']),
('Catálogo Resumido 2026', 'Seleção compacta das linhas e orientação para receber o catálogo completo.', 'Cat_logo_Blanc_-_Resumido_-_2026.pdf', ['Visão compacta', 'Solicitação do completo']),
('Mobiliário Escolar — DMX', 'Conjuntos reguláveis, híbridos, pentágono, refeitórios, estantes, armários e poltronas para diferentes faixas etárias.', 'Catalogo_Blanc_01_Mobiliario_Escolar.pdf', ['DMX Móveis Escolares', 'Conjuntos escolares', 'Armários e estantes']),
('Eco Mobili / EcoClean', 'Linha de limpeza e conservação de mobiliário: spray, refil e galão, com embalagens recicláveis.', 'Catalogo_Eco_Mobili_Blanc_sem_valores.pdf', ['Biodegradável', 'Sem enxágue', 'Marca própria Blanc']),
('Colibri Interfaces', 'Mouse de cabeça, comunicador por olhar, aplicativo de CAA e escrita por webcam para inclusão e comunicação alternativa.', 'Catalogo-Colibri-Blanc.pdf', ['Colibri', 'Conversia', 'Expressia', 'Conversia Link']),
('Playgrounds e Brinquedos — Freso', 'Playgrounds modulares, casinhas, túneis, balanços e brinquedos recreativos para áreas externas.', 'Catalogo_Blanc_02_Playgrounds_e_Brinquedos.pdf', ['Freso', 'Mini Mundo', 'Dinoplay', 'Gira-Gira']),
('Sala Multissensorial 2026', 'Sala branca, sala negra, coluna de bolhas, fibras ópticas, piso interativo e formação da equipe.', 'Catalogo_Blanc_-_Sala_Multissensorial_2026..pdf', ['Mundo dos Sentidos', 'Snoezelen', 'Formação com certificado']),
('Tecnologia Interativa — Real Touch', 'RT-10 e kits com projetor e notebook: a projeção vira touch sem trocar a infraestrutura.', 'Catalogo_Blanc_06_Tecnologia_Interativa.pdf', ['RT-10', 'Projeção touch', 'Canetas e acessórios']),
('ClifordX', 'Recursos interativos e de tecnologia educacional para complementar ambientes de aprendizagem.', 'Catalogo_Blanc_ClifordX.pdf', ['ClifordX', 'Tecnologia educacional']),
('Eco Store 2027', 'Materiais personalizados: diários, agendas, bolsas, mochilas, necessaires e fantoches.', 'Catalogo_2027_-_EcoStore.pdf', ['Diário do professor', 'Agendas', 'Bolsas e mochilas', 'Fantoches']),
('Apoio Pedagógico — Grupo Mozzer', 'Brinquedos educativos em madeira e MDF para brinquedoteca, com linha inclusiva, jogos de tabuleiro, construção, quebra-cabeças e esportes recreativos.', 'Catalogo_Apoio_Pedagogico_Grupo_Mozzer__2_.pdf', ['Grupo Mozzer', 'Linha inclusiva', 'MDF 15 mm', 'Produto certificado INMETRO']),
('Pisos Modulares — Sport Bras', 'Indoor, Outdoor e piso para playground com absorção de impacto, travas antifurto e montagem ágil em 48 horas.', 'Catalogo_Blanc_Pisos_Modulares_2026.pdf', ['Sport Bras', 'Indoor Premium', 'Outdoor Premium', 'Antiderrapante']),
('Robótica Educacional — Modelix', 'Kits, aulas, software e formação de professores do Infantil ao Ensino Médio, com Modelix System e AVA Modelix.', 'Catalogo_Robotica_Modelix_-_Blanc.pdf', ['MODELIX ROBOTICS', 'Modelix System', 'AVA Modelix', 'Fabricante 100% nacional']),
]
lib_families = [
('Mobiliário escolar e corporativo', 'Conjunto DMX Regulável, Híbrido, Pentágono e Estudantil; Poltrona Monobloco; Refeitório Slim; Babyfood; Estantes Chest, Smart e Library; Armários Elgo e One; Cadeira Higuia; Identificação do Aluno e porta-livros em resina ou metal.'),
('Inclusão e acessibilidade', 'Conjunto Sensorial com Braille; Colibri, Conversia, Expressia, Conversia Link, My Colibri e Tablet Expressia; salas Snoezelen com Coluna de Bolhas, Fibras Ópticas, Painel de Cores, Piso Interativo e formação Snoezelen Expert V2.0.'),
('Recreação e áreas externas', 'Soft Play, Mini Mundo, Mini Play Fly, Premium Prata e Ouro, Blue Spring, Playground Infinito, Multiplay com Escalada, Dinoplay, Gira-Gira, Trenzinho, Piscina de Bolinhas Compet e balanços Freso.'),
('Pisos e esporte', 'Indoor, Outdoor, Indoor Premium, Outdoor Premium e piso para playground, com 10 e 10 travas, 2 travas antifurto, antiderrapante, anti-UV, antioxidante, antiestático e absorção de impacto.'),
('Pedagogia e brinquedoteca', 'LAIKALÂNDIA B, CAVALINHO GANGORRA MONTESSORI, QC. CORES & ASSOCIAÇÕES, QC. CONTA & MONTA NÚMEROS, MEU 1° QUEBRA-CABEÇA, QC. ANIMAIS & SONS DA FAZENDA, CONSTRUTOR, RUMMI GAME, XILOFONE LITTLE CAT, XILOFONE LITTLE LION e CAR SERVICE - POSTINHO E GARAGEM.'),
('Robótica e tecnologia', 'MODELIX ROBOTICS do Infantil ao Ensino Médio: 32 aulas, Monta, Programa, Testa e cria, Modelix System com programação por blocos e AVA Modelix; Real Touch RT-10 e soluções ClifordX.'),
('Materiais personalizados', 'Eco Store: planejamento pedagógico, diários e agendas, necessaires, estojos, bolsas, mochilas, ecobags, fantoches e kits do aluno personalizados.'),
('Conservação', 'Eco Mobili Spray 500 ml, Smart e Pro — biodegradável, sem enxágue, remove riscos de caneta e usa embalagens recicláveis.'),
]

extra_script = '''
<script>
  const quoteForm = document.getElementById('quoteForm');
  const requiredFields = ['nome', 'email', 'interesse', 'mensagem'];
  function validateField(field) {
    const error = document.getElementById('erro-' + field.id);
    const valid = field.checkValidity() && field.value.trim().length > 0;
    field.setAttribute('aria-invalid', String(!valid));
    if (error) error.classList.toggle('show', !valid);
    return valid;
  }
  requiredFields.forEach(function(id) {
    const field = document.getElementById(id);
    field.addEventListener('blur', function() { validateField(field); });
    field.addEventListener('input', function() { if (field.getAttribute('aria-invalid') === 'true') validateField(field); });
  });
  const submitButton = quoteForm.querySelector('button[type="submit"]');
  const submitLabel = submitButton.innerHTML;
  quoteForm.addEventListener('submit', async function(e) {
    e.preventDefault();
    const valid = requiredFields.map(function(id) { return validateField(document.getElementById(id)); }).every(Boolean);
    if (!valid) return;

    submitButton.disabled = true;
    submitButton.innerHTML = 'Enviando...';
    document.getElementById('formSuccess').classList.remove('show');

    const payload = {
      nome: document.getElementById('nome').value.trim(),
      instituicao: document.getElementById('instituicao').value.trim() || null,
      email: document.getElementById('email').value.trim(),
      telefone: document.getElementById('telefone').value.trim() || null,
      interesse: document.getElementById('interesse').value,
      mensagem: document.getElementById('mensagem').value.trim(),
      catalogo: new URLSearchParams(window.location.search).get('catalogo') || null
    };

    try {
      const response = await fetch('https://yxylsiihvdcujdlsoufc.supabase.co/rest/v1/orcamentos', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'apikey': window.ENV_SUPABASE_ANON_KEY,
          'Authorization': 'Bearer ' + window.ENV_SUPABASE_ANON_KEY,
          'Prefer': 'return=minimal'
        },
        body: JSON.stringify(payload)
      });
      if (!response.ok) throw new Error('Falha no envio');
      quoteForm.style.display = 'none';
      document.getElementById('formSuccess').classList.add('show');
    } catch (error) {
      let notice = document.getElementById('formError');
      if (!notice) {
        notice = document.createElement('div');
        notice.id = 'formError';
        notice.className = 'form-success show';
        notice.setAttribute('role', 'status');
        notice.setAttribute('aria-live', 'polite');
        notice.style.background = '#FFF3EA';
        notice.style.borderColor = '#F3D4BC';
        notice.style.color = '#954A10';
        quoteForm.appendChild(notice);
      }
      notice.textContent = 'Não foi possível enviar agora. Tente novamente em instantes.';
      submitButton.disabled = false;
      submitButton.innerHTML = submitLabel;
    }
  });
</script>
'''
contato_html = page("Contato e Orçamento | Blanc'IE", "Solicite um orçamento à Blanc Inovações Educacionais para mobiliário escolar, salas sensoriais, tecnologia assistiva e projetos completos no Paraná.", 'contato.html', contato_body)
contato_html = contato_html.replace('<script>\n  const menuBtn', extra_script + '<script>\n  const menuBtn')
Path('contato.html').write_text(contato_html)

lib_cards = []
for title, desc, pdf, tags in lib_catalogs:
    lib_cards.append('<article class="library-card reveal" data-hidden="false" data-search="' + (title + ' ' + desc + ' ' + pdf + ' ' + ' '.join(tags)).lower() + '"><h2>' + title + '</h2><p>' + desc + '</p><div class="chip-row">' + ''.join('<span class="chip">' + t + '</span>' for t in tags) + '</div><a class="product-link" href="' + pdf + '" target="_blank" rel="noopener">Abrir PDF ' + arrow + '</a><a class="btn btn-outline" href="contato.html?catalogo=' + quote(pdf, safe='') + '">Solicitar este catálogo</a></article>')
lib_family_parts = ''.join('<article class="reveal"><h3>' + t + '</h3><p>' + d + '</p></article>' for t, d in lib_families)
lib_body = """
<main>
<section class="page-hero"><div class="wrap page-hero-inner"><span class="eyebrow">Biblioteca técnica</span><h1>Todos os catálogos, em um só lugar.</h1><p class="lead">Acesse as publicações originais por linha, marca ou produto. A busca reúne os termos usados nos PDFs para você encontrar a ficha certa sem percorrer a lista completa.</p><div class="crumbs"><a href="index.html">Início</a> / Catálogos</div></div></section>
<section class="section"><div class="wrap library-layout">
<div class="library-toolbar"><label class="library-count" for="librarySearch" style="font-weight:700">Buscar por produto, marca ou catálogo</label><span class="library-count" id="libraryCount" aria-live="polite">14 publicações</span></div>
<input class="library-search" id="librarySearch" type="search" placeholder="Ex.: Colibri, Braille, Modelix, playground..." autocomplete="off" />
<div class="library-grid" id="libraryGrid">""" + ''.join(lib_cards) + """</div>
<div class="library-empty" id="libraryEmpty"><p>Nenhuma publicação corresponde a essa busca. Tente outro produto ou linha.</p></div>
<h2 class="library-section-title">Famílias e produtos em destaque</h2><p class="library-intro">Os nomes abaixo aparecem nos PDFs e ajudam a identificar o item desejado. Para especificações, converse com a equipe Blanc'IE.</p>
<div class="library-index">""" + lib_family_parts + """</div>
</div></section>
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Precisa indicar um produto específico?</h2><p>Copie o nome do item ou do catálogo e conte o que a sua instituição precisa. Nossa equipe faz a especificação.</p></div><a class="btn btn-light" href="contato.html">Solicitar especificação """ + arrow + """</a></div></section>
"""
lib_html = page("Catálogos e PDFs | Blanc'IE", "Biblioteca com todos os catálogos Blanc'IE: mobiliário, Snoezelen, Colibri, Freso, Sport Bras, Modelix, Real Touch, Eco Store e Grupo Mozzer.", 'catalogos.html', lib_body)
lib_script = """
<script>
  const librarySearch = document.getElementById('librarySearch');
  const libraryCards = Array.from(document.querySelectorAll('#libraryGrid .library-card'));
  const libraryCount = document.getElementById('libraryCount');
  const libraryEmpty = document.getElementById('libraryEmpty');
  librarySearch.addEventListener('input', function() {
    const normalize = function(value) { return value.trim().toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    const term = normalize(librarySearch.value);
    let visible = 0;
    libraryCards.forEach(function(card) {
      const match = !term || normalize(card.dataset.search).includes(term);
      card.dataset.hidden = String(!match);
      if (match) visible += 1;
    });
    libraryCount.textContent = visible + (visible === 1 ? ' publicação' : ' publicações');
    libraryEmpty.classList.toggle('show', visible === 0);
  });
</script>
"""
lib_html = lib_html.replace('<script>\n  const menuBtn', lib_script + '<script>\n  const menuBtn', 1)
Path('catalogos.html').write_text(lib_html)

print('pages written')
