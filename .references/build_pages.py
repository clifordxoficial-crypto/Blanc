import json
from pathlib import Path
from urllib.parse import quote
import html as html_lib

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

extra = Path('.references/pages-base.css').read_text()

h = h.replace('</style>', extra + '\n</style>')

ORIG_TITLE = "<title>Blanc'IE | Mobiliário, Inclusão e Soluções Educacionais em todo o Brasil</title>"
ORIG_DESC = '<meta name="description" content="Blanc Inovações Educacionais: mobiliário escolar e inclusivo, salas sensoriais, tecnologia assistiva, playgrounds, materiais pedagógicos, pisos esportivos, robótica e Real Touch. Do projeto à entrega, em todo o Brasil." />'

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
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Inovação educacional com presença, escuta e propósito.</h1><p class="lead">A Blanc Inovações Educacionais — Blanc'IE — transforma espaços de aprendizagem, inclusão e convivência. Somos parceiros de escolas e instituições em todo o Brasil, do primeiro desenho à entrega final.</p><div class="crumbs"><a href="index.html">Início</a> / Sobre</div></div></section>
<section class="section"><div class="wrap split">
  <div class="reveal"><h2>Um braço da indústria dentro da escola</h2><p class="lead">Atuamos como extensão da própria indústria na grande maioria das nossas linhas. Essa proximidade nos permite unir duas coisas que raramente caminham juntas: preço direto de fábrica e atendimento verdadeiramente consultivo.</p><p class="lead">Cada projeto começa pela escuta. Entendemos o espaço, o público e a proposta pedagógica antes de indicar qualquer produto. O resultado é um ambiente que funciona no dia a dia — seguro, acessível e durável.</p><ul class="feature-list"><li>''' + check + '''<span><strong>Escola pública e privada:</strong> soluções para diferentes realidades orçamentárias e pedagógicas.</span></li><li>''' + check + '''<span><strong>Poder público:</strong> atendimento a prefeituras e secretarias de educação com especificação técnica.</span></li><li>''' + check + '''<span><strong>Inclusão:</strong> produtos e projetos para APAEs, neurodivergência e acessibilidade.</span></li></ul></div>
  <div class="image-card reveal"><img src="images/hero-sala-inclusiva-hd.webp" alt="Ambiente escolar inclusivo projetado pela Blanc'IE" loading="lazy" /></div>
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
<section class="page-hero"><div class="wrap page-hero-inner"><h1>Oito linhas para equipar cada ambiente de aprendizagem.</h1><p class="lead">Esta página resume as famílias de soluções. Para nomes de produtos, marcas e fichas técnicas, acesse as <a href="catalogos.html">fichas dos catálogos</a>.</p><div class="crumbs"><a href="index.html">Início</a> / Produtos</div></div></section>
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
<div class="field"><label for="interesse">O que você precisa? *</label><select id="interesse" name="interesse" required><option value="">Selecione uma opção</option><option>Mobiliário escolar, corporativo e inclusivo</option><option>Sala sensorial Snoezelen</option><option>Tecnologia assistiva e comunicação alternativa</option><option>Playgrounds e áreas externas</option><option>Materiais e recursos pedagógicos</option><option>Pisos esportivos e emborrachados</option><option>Brinquedos pedagógicos e robótica</option><option>Real Touch</option><option>Projeto completo / múltiplas linhas</option><option>Catálogo específico / produto identificado</option></select><span class="field-error" id="erro-interesse" role="alert">Selecione uma opção.</span></div>
<div class="field"><label for="mensagem">Conte mais sobre o projeto *</label><textarea id="mensagem" name="mensagem" placeholder="Quantidade de alunos, tamanho do espaço, prazo e demais informações..." required></textarea><span class="field-error" id="erro-mensagem" role="alert">Descreva um pouco sobre o projeto.</span></div>
<button class="btn btn-primary" type="submit">Enviar solicitação ''' + arrow + '''</button>

</form>
<div class="form-success" id="formSuccess" role="status" aria-live="polite"><strong>Solicitação registrada!</strong><br />Obrigado pelo contato. Nossa equipe retornará em breve para conversar sobre o seu projeto.</div>
</div>
</div></section>
<section class="section process"><div class="wrap"><div class="head-row reveal"><div><h2>O que vale registrar na sua mensagem</h2></div><p class="lead">Alguns detalhes aceleram o diagnóstico e deixam a proposta mais próxima do que a sua instituição realmente precisa.</p></div>
<div class="path-grid">
<div class="path-card reveal"><span class="product-index">01 — ESPAÇO</span><h3>Onde será implantado</h3><p>Informe o tipo de ambiente, a área disponível e se já existe mobiliário a manter ou substituir.</p></div>
<div class="path-card reveal"><span class="product-index">02 — PÚBLICO</span><h3>Quem vai utilizar</h3><p>Descreva a faixa etária, a quantidade de estudantes e eventuais necessidades de acessibilidade.</p></div>
<div class="path-card reveal"><span class="product-index">03 — PRAZO</span><h3>Quando precisa estar pronto</h3><p>Compartilhe a data desejada e se a entrega será feita por etapas. Você também pode consultar o catálogo antes.</p></div>
</div></div></section>
'''
# --- Biblioteca de catálogos (PDFs canônicos) ---
lib_catalogs = [
('Catálogo Interativo 2026', 'Visão navegável por segmento e ambiente: CEI, escola, colégio, faculdade, prefeituras, APAEs, igrejas e condomínios, com nomes de produtos de todas as linhas.', 'Blanc_Catalogo_Interativo_2026.pdf.pdf', ['Catálogo-mestre', '12 ambientes', 'Produtos por segmento', 'Referência canônica'], 'images/catalogos/catalogo-interativo.webp'),
('Catálogo Completo 2026', 'Índice das dez linhas Blanc com as publicações técnicas de cada família.', 'Cat_logo_Blanc_-_Completo_-_2026.pdf', ['10 linhas', 'Índice de publicações', 'Visão geral'], 'images/catalogos/catalogo-completo.webp'),
('Catálogo Resumido 2026', 'Seleção compacta das linhas e orientação para receber o catálogo completo.', 'Cat_logo_Blanc_-_Resumido_-_2026.pdf', ['Visão compacta', 'Solicitação do completo'], 'images/catalogos/catalogo-resumido.webp'),
('Mobiliário Escolar — DMX', 'Conjuntos reguláveis, híbridos, pentágono, refeitórios, estantes, armários e poltronas para diferentes faixas etárias.', 'Catalogo_Blanc_01_Mobiliario_Escolar.pdf', ['DMX Móveis Escolares', 'Conjuntos escolares', 'Armários e estantes'], 'images/catalogos/mobiliario.webp'),
('Eco Mobili / EcoClean', 'Linha de limpeza e conservação de mobiliário: spray, refil e galão, com embalagens recicláveis.', 'Catalogo_Eco_Mobili_Blanc_sem_valores.pdf', ['Biodegradável', 'Sem enxágue', 'Marca própria Blanc'], 'images/catalogos/ecoclean.webp'),
('Colibri Interfaces', 'Mouse de cabeça, comunicador por olhar, aplicativo de CAA e escrita por webcam para inclusão e comunicação alternativa.', 'Catalogo-Colibri-Blanc.pdf', ['Colibri', 'Conversia', 'Expressia', 'Conversia Link'], 'images/catalogos/colibri.webp'),
('Playgrounds e Brinquedos — Freso', 'Playgrounds modulares, casinhas, túneis, balanços e brinquedos recreativos para áreas externas.', 'Catalogo_Blanc_02_Playgrounds_e_Brinquedos.pdf', ['Freso', 'Mini Mundo', 'Dinoplay', 'Gira-Gira'], 'images/catalogos/playgrounds.webp'),
('Sala Multissensorial 2026', 'Sala branca, sala negra, coluna de bolhas, fibras ópticas, piso interativo e formação da equipe.', 'Catalogo_Blanc_-_Sala_Multissensorial_2026..pdf', ['Mundo dos Sentidos', 'Snoezelen', 'Formação com certificado'], 'images/catalogos/sala-sensorial.webp'),
('Tecnologia Interativa — Real Touch', 'RT-10 e kits com projetor e notebook: a projeção vira touch sem trocar a infraestrutura.', 'Catalogo_Blanc_06_Tecnologia_Interativa.pdf', ['RT-10', 'Projeção touch', 'Canetas e acessórios'], 'images/catalogos/real-touch.webp'),
('ClifordX', 'Recursos interativos e de tecnologia educacional para complementar ambientes de aprendizagem.', 'Catalogo_Blanc_ClifordX.pdf', ['ClifordX', 'Tecnologia educacional'], 'images/catalogos/clifordx.webp'),
('Eco Store 2027', 'Materiais personalizados: diários, agendas, bolsas, mochilas, necessaires e fantoches.', 'Catalogo_2027_-_EcoStore.pdf', ['Diário do professor', 'Agendas', 'Bolsas e mochilas', 'Fantoches'], 'images/catalogos/ecostore.webp'),
('Apoio Pedagógico — Grupo Mozzer', 'Brinquedos educativos em madeira e MDF para brinquedoteca, com linha inclusiva, jogos de tabuleiro, construção, quebra-cabeças e esportes recreativos.', 'Catalogo_Apoio_Pedagogico_Grupo_Mozzer__2_.pdf', ['Grupo Mozzer', 'Linha inclusiva', 'MDF 15 mm', 'Produto certificado INMETRO'], 'images/catalogos/mozzer.webp'),
('Pisos Modulares — Sport Bras', 'Indoor, Outdoor e piso para playground com absorção de impacto, travas antifurto e montagem ágil em 48 horas.', 'Catalogo_Blanc_Pisos_Modulares_2026.pdf', ['Sport Bras', 'Indoor Premium', 'Outdoor Premium', 'Antiderrapante'], 'images/catalogos/pisos.webp'),
('Robótica Educacional — Modelix', 'Kits, aulas, software e formação de professores do Infantil ao Ensino Médio, com Modelix System e AVA Modelix.', 'Catalogo_Robotica_Modelix_-_Blanc.pdf', ['MODELIX ROBOTICS', 'Modelix System', 'AVA Modelix', 'Fabricante 100% nacional'], 'images/catalogos/robotica.webp'),
]

extra_script = '''
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script>
  const quoteForm = document.getElementById('quoteForm');
  const requiredFields = ['nome', 'instituicao', 'email', 'telefone', 'interesse', 'mensagem'];
  function validateField(field) {
    const error = document.getElementById('erro-' + field.id);
    let valid = field.checkValidity() && field.value.trim().length > 0;
    if (valid && field.type === 'email') valid = /.+@.+\\..+/.test(field.value.trim());
    field.setAttribute('aria-invalid', String(!valid));
    if (error) error.classList.toggle('show', !valid);
    return valid;
  }
  requiredFields.forEach(function(id) {
    const field = document.getElementById(id);
    field.addEventListener('blur', function() { validateField(field); });
    field.addEventListener('input', function() { if (field.getAttribute('aria-invalid') === 'true') validateField(field); });
  });
if (catalogoParam) {
      const interesseField = document.getElementById('interesse');
      const opt = Array.from(interesseField.options).find(function(o) { return o.text.indexOf('Catálogo específico') === 0; });
      if (opt) interesseField.value = opt.value || opt.text;
      const msgField = document.getElementById('mensagem');
      if (msgField && !msgField.value) msgField.value = 'Tenho interesse no catálogo: ' + catalogoParam + '

';
      const card = document.querySelector('.form-card > p');
      if (card && !document.getElementById('catalogoHint')) {
        const hint = document.createElement('p');
        hint.id = 'catalogoHint';
        hint.style.cssText = 'background:#FFF7EC;border:1px solid #F5D9A8;border-radius:10px;padding:.7rem .9rem;font-size:.84rem;color:#7A4A12;margin:0 0 1.1rem';
        hint.textContent = 'Você está solicitando o catálogo: ' + catalogoParam;
        card.after(hint);
      }
    }
  const submitButton = quoteForm.querySelector('button[type="submit"]');
  const submitLabel = submitButton.innerHTML;
  quoteForm.addEventListener('submit', async function(e) {
    e.preventDefault();
    const valid = requiredFields.map(function(id) { return validateField(document.getElementById(id)); }).every(Boolean);
    if (!valid) return;

    const nome = document.getElementById('nome').value.trim();
    const instituicao = document.getElementById('instituicao').value.trim();
    const email = document.getElementById('email').value.trim();
    const telefone = document.getElementById('telefone').value.trim();
    const interesse = document.getElementById('interesse').value;
    const mensagem = document.getElementById('mensagem').value.trim();
    const catalogoParam = new URLSearchParams(window.location.search).get('catalogo');
    const lines = [
      '*PEDIDO DE ORCAMENTO — BLANC’IE*',
      '',
      '*Nome:* ' + nome,
      '*Instituicao:* ' + (instituicao || '—'),
      '*E-mail:* ' + email,
      '*Telefone / WhatsApp:* ' + (telefone || '—'),
      '*O que voce precisa:* ' + interesse
    ];
    if (catalogoParam) lines.push('*Catalogo:* ' + catalogoParam);
    lines.push('', '*Sobre o projeto:*', mensagem, '', 'Enviado pelo site Blanc’IE');
    const waUrl = 'https://wa.me/5541999347879?text=' + encodeURIComponent(lines.join('\n'));

    try {
      fetch('https://yxylsiihvdcujdlsoufc.supabase.co/rest/v1/orcamentos', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'apikey': window.ENV_SUPABASE_ANON_KEY,
          'Authorization': 'Bearer ' + window.ENV_SUPABASE_ANON_KEY,
          'Prefer': 'return=minimal'
        },
        body: JSON.stringify({ nome: nome, instituicao: instituicao, email: email, telefone: telefone, interesse: interesse, mensagem: mensagem, catalogo: catalogoParam || null })
      }).catch(function() {});
    } catch (error) {}

    function pdfRow(doc, label, value, y) {
      doc.setFont('helvetica', 'bold');
      doc.text(label, 14, y);
      doc.setFont('helvetica', 'normal');
      const wrapped = doc.splitTextToSize(String(value || '—'), 182);
      doc.text(wrapped, 14, y + 6);
      return y + 6 + wrapped.length * 6 + 4;
    }
    function downloadPdf() {
      try {
        const doc = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' });
        doc.setFillColor(18, 26, 46);
        doc.rect(0, 0, 210, 34, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(16);
        doc.text('PEDIDO DE ORCAMENTO', 14, 15);
        doc.setFont('helvetica', 'normal');
        doc.setFontSize(11);
        doc.text("Blanc'IE - Inovacoes Educacionais", 14, 23);
        doc.setFontSize(9);
        doc.setTextColor(200, 205, 220);
        doc.text('Gerado pelo site em ' + new Date().toLocaleString('pt-BR'), 14, 29);
        doc.setTextColor(30, 30, 30);
        doc.setFontSize(11);
        let y = 46;
        y = pdfRow(doc, 'Nome', nome, y);
        y = pdfRow(doc, 'Instituicao', instituicao, y);
        y = pdfRow(doc, 'E-mail', email, y);
        y = pdfRow(doc, 'Telefone / WhatsApp', telefone, y);
        y = pdfRow(doc, 'O que voce precisa', interesse, y);
        if (catalogoParam) y = pdfRow(doc, 'Catalogo', catalogoParam, y);
        y = pdfRow(doc, 'Sobre o projeto', mensagem, y);
        doc.setFontSize(9);
        doc.setTextColor(120, 120, 120);
        doc.text('Este pedido foi gerado pelo site da Blanc\'IE e enviado para atendimento.', 14, 285);
        doc.save('pedido-blanc-ie.pdf');
        return true;
      } catch (err) { return false; }
    }
    function fallbackPrint() {
      const w = window.open('', '_blank');
      if (!w) return;
      const rows = [['Nome', nome], ['Instituicao', instituicao], ['E-mail', email], ['Telefone / WhatsApp', telefone], ['O que voce precisa', interesse]];
      if (catalogoParam) rows.push(['Catalogo', catalogoParam]);
      rows.push(['Sobre o projeto', mensagem]);
      w.document.write('<html><head><title>Pedido de Orcamento - Blanc\'IE</title></head><body style="font-family:Arial,sans-serif;padding:32px"><h1>Pedido de Orcamento — Blanc\'IE</h1><p>Gerado em ' + new Date().toLocaleString('pt-BR') + '</p><hr />' + rows.map(function(r) { return '<p><strong>' + r[0] + ':</strong><br />' + String(r[1]).replace(/</g, '&lt;').replace(/\n/g, '<br />') + '</p>'; }).join('') + '<script>window.print()<\\/script></body></html>');
      w.document.close();
    }

    submitButton.disabled = true;
    submitButton.innerHTML = 'Gerando PDF...';
    if (!downloadPdf()) fallbackPrint();
    window.open(waUrl, '_blank', 'noopener');
    quoteForm.style.display = 'none';
    const success = document.getElementById('formSuccess');
    success.innerHTML = '<strong>Pedido enviado com sucesso!</strong><br />O PDF do seu pedido foi baixado. Nossa equipe retornara em breve.<br /><button class="btn btn-outline" type="button" id="pdfAgain" style="margin-top:.9rem">Baixar PDF novamente</button>';
    success.classList.add('show');
    document.getElementById('pdfAgain').addEventListener('click', downloadPdf);
  });
</script>
'''
contato_html = page("Contato e Orçamento | Blanc'IE", "Solicite um orçamento à Blanc Inovações Educacionais para mobiliário escolar, salas sensoriais, tecnologia assistiva e projetos completos em todo o Brasil.", 'contato.html', contato_body)
contato_html = contato_html.replace('<script>\n  const menuBtn', extra_script + '<script>\n  const menuBtn')
Path('contato.html').write_text(contato_html)

catalog_keys = ['interativo', 'completo', 'resumido', 'mobiliario', 'ecoclean', 'colibri', 'playgrounds', 'sala-sensorial', 'real-touch', 'clifordx', 'ecostore', 'mozzer', 'pisos', 'robotica']
catalog_families = ['Visão geral', 'Visão geral', 'Visão geral', 'Mobiliário', 'Conservação', 'Inclusão', 'Recreação', 'Inclusão', 'Tecnologia', 'Tecnologia', 'Papelaria', 'Pedagogia', 'Esporte', 'Robótica']
catalog_photos = {
    'interativo': 'images/vitrine-interativo.jpg',
    'completo': 'images/hero-sala-inclusiva-hd.webp',
    'resumido': 'images/vitrine-resumido.jpg',
    'mobiliario': 'images/vitrine-mobiliario-escolar.jpg',
    'ecoclean': 'images/vitrine-ecoclean.jpg',
    'colibri': 'images/vitrine-colibri-assistiva.jpg',
    'playgrounds': 'images/vitrine-playgrounds.jpg',
    'sala-sensorial': 'images/vitrine-sala-sensorial.jpg',
    'real-touch': 'images/vitrine-real-touch.jpg',
    'clifordx': 'images/vitrine-clifordx.jpg',
    'ecostore': 'images/vitrine-ecostore.jpg',
    'mozzer': 'images/vitrine-mozzer.jpg',
    'pisos': 'images/pisos-esportivos.webp',
    'robotica': 'images/vitrine-robotica.jpg',
}
catalog_data = {}
for part in ('a', 'b', 'c'):
    source = Path('.references/catalog-' + part + '.json')
    if source.exists():
        catalog_data.update(json.loads(source.read_text()))

def esc(value):
    return html_lib.escape(str(value), quote=True)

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
        '<span class="showcase-photo"><img src="' + catalog_photos[key] + '" alt="Aplicação da linha ' + esc(title) + '" loading="lazy" /></span>'
        '<span class="showcase-cover"><img src="' + cover + '" alt="Capa do catálogo ' + esc(title) + '" loading="lazy" /></span>'
        '<span class="showcase-family">' + esc(family) + '</span></button>'
        '<div class="showcase-body"><span class="product-index">CATÁLOGO COMERCIAL</span>'
        '<h2 class="showcase-title">' + esc(title) + '</h2>'
        '<p class="showcase-desc">' + esc(data.get('headline') or desc) + '</p>'
        '<ul class="showcase-highlights">' + ''.join('<li>' + esc(item) + '</li>' for item in previews[:3]) + '</ul>'
        '<div class="chip-row">' + ''.join('<span class="chip">' + esc(t) + '</span>' for t in tags[:3]) + '</div>'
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
        pages = section.get('pages') or ([section['page']] if section.get('page') else [])
        page_ref = ' <span class="page-ref">pág. ' + esc(', '.join(str(page) for page in pages)) + '</span>' if pages else ''
        section_parts.append('<div class="detail-section"><h3>' + esc(name) + page_ref + '</h3><div class="item-tags">' + ''.join('<span>' + esc(item) + '</span>' for item in items) + '</div></div>')
    detail_parts.append(
        '<section class="section catalog-detail" id="catalogo-' + key + '" data-detail="' + key + '"><div class="wrap">'
        '<div class="crumbs"><a href="catalogos.html">Catálogos</a> / ' + esc(title) + '</div>'
        '<div class="detail-hero"><div class="detail-cover"><img src="' + cover + '" alt="Capa do catálogo ' + esc(title) + '" loading="lazy" /></div>'
        '<div class="detail-body"><span class="product-index">FICHA DO CATÁLOGO</span><h2>' + esc(title) + '</h2>'
        '<p>' + esc(data.get('headline') or desc) + '</p>'
        '<div class="detail-metrics"><div><strong>' + str(len(section_parts)) + '</strong><span>grupos de solução</span></div><div><strong>' + str(total_items) + '</strong><span>itens catalogados</span></div><div><strong>' + esc(catalog_families[index]) + '</strong><span>família principal</span></div></div>'
        '<div class="chip-row">' + ''.join('<span class="chip">' + esc(t) + '</span>' for t in tags) + '</div>'
        '<p class="detail-note">A relação abaixo é um recorte do conteúdo original. A equipe Blanc’IE envia o catálogo completo e especifica os itens conforme o seu projeto.</p>'
        '<div class="detail-actions"><a class="btn btn-primary" href="' + contact_url(key, title) + '">Solicitar orçamento ' + arrow + '</a>'
        ''
        '<button class="product-link" type="button" data-close>Voltar aos catálogos</button></div>'
        '</div></div>'
        '<div class="detail-sections">' + ''.join(section_parts) + '</div>'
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
  .showcase-visual { position: relative; display: grid; grid-template-columns: 1fr 38%; width: 100%; min-height: 260px; border: 0; padding: 0; background: var(--soft); overflow: hidden; cursor: pointer; text-align: left; }
  .showcase-photo { position: relative; display: block; height: 100%; min-height: 260px; overflow: hidden; }
  .showcase-photo::after { content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,26,46,.08), rgba(18,26,46,.24)); }
  .showcase-photo img { width: 100%; height: 100%; object-fit: cover; transition: transform .6s; }
  .showcase-card:hover .showcase-photo img { transform: scale(1.04); }
  .showcase-cover { position: relative; display: grid; place-items: center; height: 100%; min-height: 260px; padding: 1rem .9rem; background: linear-gradient(145deg, #121A2E, #243257); overflow: hidden; }
  .showcase-cover::before { content: ''; position: absolute; width: 260px; height: 260px; border-radius: 50%; border: 1px solid rgba(255,255,255,.12); right: -110px; top: -70px; }
  .showcase-cover img { position: relative; z-index: 1; width: 100%; max-width: 160px; height: 100%; max-height: 224px; object-fit: contain; border-radius: 8px; box-shadow: 0 16px 32px rgba(0,0,0,.36); transition: transform .4s; }
  .showcase-card:hover .showcase-cover img { transform: translateY(-4px) rotate(-1deg); }
  .showcase-family { position: absolute; left: 1rem; bottom: 1rem; z-index: 2; background: #fff; color: var(--ink); border-radius: 999px; padding: .38rem .8rem; font-size: .67rem; font-weight: 750; letter-spacing: .03em; }
  .showcase-body { padding: 1.4rem 1.45rem 1.5rem; display: flex; flex-direction: column; gap: .75rem; flex: 1; }
  .showcase-title { font-size: 1.28rem; margin: 0; }
  .showcase-desc { font-size: .88rem; color: var(--muted); line-height: 1.6; margin: 0; flex: 1; }
  .showcase-highlights { list-style: none; padding: 0; margin: .1rem 0 0; display: grid; gap: .45rem; }
  .showcase-highlights li { position: relative; padding-left: 1rem; font-size: .8rem; color: var(--muted-strong); line-height: 1.45; }
  .showcase-highlights li::before { content: ''; position: absolute; left: 0; top: .55rem; width: 5px; height: 5px; border-radius: 50%; background: var(--laranja-texto); }
  .showcase-body .chip-row { margin: 0; }
  .showcase-body .chip { font-size: .68rem; }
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
  .detail-cover { border-radius: 16px; overflow: hidden; aspect-ratio: 1.414/2; box-shadow: 0 18px 40px rgba(0,0,0,.15); background: #fff; display: grid; place-items: center; }
  .detail-cover img { width: 100%; height: 100%; object-fit: contain; }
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
  .detail-section .page-ref { font-family: 'Geist', sans-serif; font-size: .72rem; color: var(--laranja-texto); letter-spacing: .08em; margin-left: .6rem; }
  .item-tags { display: flex; flex-wrap: wrap; gap: .45rem; }
  .item-tags span { font-size: .76rem; padding: .45rem .7rem; border: 1px solid var(--border-soft); background: var(--soft); border-radius: 8px; line-height: 1.35; }
  .detail-foot { margin-top: 2rem; border-radius: 20px; background: var(--ink); color: #fff; padding: 1.6rem 1.8rem; display: flex; align-items: center; justify-content: space-between; gap: 1.5rem; flex-wrap: wrap; }
  .detail-foot p { margin: 0; max-width: 560px; font-size: .94rem; line-height: 1.6; }
  .detail-foot .btn-outline { border-color: rgba(255,255,255,.4); color: #fff; background: transparent; }
  .detail-foot .detail-actions { margin-top: 0; }
  .site-header a:focus-visible, .site-header button:focus-visible, .btn:focus-visible, .product-card:focus-visible, .showcase-visual:focus-visible, .showcase-aside button:focus-visible, .field input:focus-visible, .field select:focus-visible, .field textarea:focus-visible { outline: 3px solid rgba(255,200,69,.55); outline-offset: 3px; }
  @media (max-width: 960px) {
    .showcase-layout, .detail-hero { grid-template-columns: 1fr; }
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
    .showcase-photo, .showcase-cover { min-height: 0; }
    .showcase-photo { aspect-ratio: 16/9; }
    .showcase-cover { aspect-ratio: 4/3; padding: 1.25rem; }
    .showcase-cover img { max-width: 130px; max-height: 170px; }
  }
"""

lib_body = """
<main>
<section class="catalog-hero" id="catalogLibrary"><div class="wrap catalog-hero-inner"><div><h1>Escolha o catálogo. <span class="title-blue">Nós revelamos o caminho.</span></h1><p class="lead">Quatorze publicações técnicas organizadas para você entender cada linha antes de pedir o PDF. Explore por família, descubra os produtos e preencha o formulário para gerar seu pedido em PDF.</p><div class="crumbs"><a href="index.html">Início</a> / Catálogos</div></div><div class="hero-stack"><div class="hero-sheet"><img src="images/catalogos/catalogo-interativo.webp" alt="Capa do Catálogo Interativo Blanc'IE 2026" /></div><div class="hero-badge"><strong>14</strong><span>publicações para explorar</span></div></div></div></section>
<section class="section"><div class="wrap"><div class="showcase-layout">
<aside class="showcase-aside" aria-label="Filtros dos catálogos"><h2>Famílias</h2><nav id="showcaseNav"></nav></aside>
<div class="showcase-main">
<div class="showcase-toolbar"><label class="showcase-search-label" for="showcaseSearch">Busque por linha, produto ou marca</label><span class="showcase-count" id="showcaseCount" aria-live="polite">14 catálogos</span></div>
<input class="showcase-search" id="showcaseSearch" type="search" placeholder="Ex.: Braille, Colibri, Modelix, playground..." autocomplete="off" />
<div class="showcase-grid" id="showcaseGrid">""" + ''.join(lib_cards) + """</div>
<div class="showcase-empty" id="showcaseEmpty"><p>Nenhum catálogo corresponde a essa busca. Tente outro termo ou selecione “Todas”.</p></div>
<div class="showcase-guidance"><h2>Como funciona na prática</h2><p>Você não precisa baixar todos os PDFs para entender o que fazemos. Cada ficha resume a publicação, mostra os grupos de produtos e oferece dois caminhos diretos para receber o material completo e a especificação certa para a sua instituição.</p><div class="guidance-grid"><div class="guidance-card reveal"><span class="product-index">01 — EXPLORE</span><h3>Filtre e compare</h3><p>Escolha uma família ou busque pelo nome do produto. As capas e fotos mostram onde cada linha se aplica.</p></div><div class="guidance-card reveal"><span class="product-index">02 — ENTENDA</span><h3>Abra a ficha</h3><p>Veja os grupos de solução, os itens catalogados e a linguagem original de cada publicação.</p></div><div class="guidance-card reveal"><span class="product-index">03 — CONVERSE</span><h3>Peça o catálogo</h3><p>Preencha o formulário para gerar seu pedido em PDF. Nossa equipe envia o catálogo e ajuda na especificação.</p></div></div></div>
</div></div></section>
""" + ''.join(detail_parts) + """
<section class="cta-band"><div class="wrap cta-inner"><div><h2>Não encontrou o que procurava?</h2><p>Descreva o ambiente e o objetivo. A Blanc’IE cruza as linhas certas e monta uma proposta consultiva para o seu projeto.</p></div><a class="btn btn-light" href="contato.html">Falar com a Blanc’IE """ + arrow + """</a></div></section>
"""
lib_html = page("Catálogos | Blanc'IE — Explore por linha e solicite o PDF", "Explore os 14 catálogos Blanc'IE por linha e produto. Veja fichas completas e solicite o PDF pelo formulário.", 'catalogos.html', lib_body)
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
</script>
"""
lib_html = lib_html.replace('<script>\n  const menuBtn', lib_script + '<script>\n  const menuBtn', 1)
Path('catalogos.html').write_text(lib_html)

print('pages written')
