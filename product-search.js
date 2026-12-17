(function () {
  const input = document.getElementById('homeProductSearch');
  const resultsBox = document.getElementById('homeProductResults');
  const statusBox = document.getElementById('homeProductStatus');
  const emptyBox = document.getElementById('homeProductEmpty');
  const chipsBox = document.getElementById('homeProductChips');
  if (!input || !resultsBox || !statusBox || !emptyBox) return;

  const products = Array.isArray(window.BLANC_PRODUCTS) ? window.BLANC_PRODUCTS : [];
  const LIMIT = 12;

  const CATALOG_META = {
    mobiliario: { family: 'Mobiliário', keywords: 'mobiliário escolar mesas cadeiras conjuntos refeitório estantes armários braille tampo tátil professores corporativo' },
    ecoclean: { family: 'Conservação', keywords: 'eco mobili limpeza conservação higienização carteiras mesas spray refil galão biodegradável' },
    colibri: { family: 'Inclusão', keywords: 'tecnologia assistiva colibri conversia expressia acesso digital comunicação alternativa olhar piscada mouse de cabeça' },
    playgrounds: { family: 'Recreação', keywords: 'playground parquinho brinquedos casinha balanço escorregador gira-gira gangorra freso área externa' },
    'sala-sensorial': { family: 'Inclusão', keywords: 'sala sensorial multissensorial snoezelen relaxamento regulação coluna de bolhas fibras ópticas piscina de bolinhas' },
    'real-touch': { family: 'Tecnologia', keywords: 'real touch projeção interativa lousa digital caneta projetor notebook' },
    clifordx: { family: 'Tecnologia', keywords: 'clifordx sistema gestão erp crm whatsapp inteligência artificial marketing segurança câmeras drone vídeo' },
    ecostore: { family: 'Papelaria', keywords: 'eco store papelaria personalizados agenda diário bolsas mochilas necessaires estojos brindes' },
    mozzer: { family: 'Pedagogia', keywords: 'mozzer apoio pedagógico brinquedos educativos madeira mdf jogos tabuleiro quebra-cabeça brinquedoteca' },
    pisos: { family: 'Esporte', keywords: 'pisos modulares quadra esportiva emborrachado playground sport bras indoor outdoor' },
    robotica: { family: 'Robótica', keywords: 'robótica modelix kits programação software infantil fundamental ensino médio' }
  };

  function normalizeText(value) {
    return String(value || '').trim().toLocaleLowerCase('pt-BR').normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ');
  }

  const index = products.map(function (p, order) {
    const meta = CATALOG_META[p.c] || { family: '', keywords: '' };
    return {
      p: p,
      order: order,
      name: normalizeText(p.n),
      haystack: normalizeText([p.n, p.g, p.t, p.c, meta.family, meta.keywords].join(' '))
    };
  });

  function createCard(entry) {
    const p = entry.p;
    const meta = CATALOG_META[p.c] || { family: '' };
    const a = document.createElement('a');
    a.className = 'ps-card';
    a.href = 'catalogos.html?catalogo=' + encodeURIComponent(p.c) + '&item=' + encodeURIComponent(p.n);

    const media = document.createElement('span');
    media.className = 'ps-card__media';
    const img = document.createElement('img');
    img.src = p.i;
    img.alt = '';
    img.loading = 'lazy';
    img.width = 64;
    img.height = 64;
    media.appendChild(img);

    const body = document.createElement('span');
    body.className = 'ps-card__body';
    const cat = document.createElement('span');
    cat.className = 'ps-card__cat';
    cat.textContent = (meta.family ? meta.family + ' · ' : '') + p.g;
    const name = document.createElement('strong');
    name.className = 'ps-card__name';
    name.textContent = p.n;
    const cta = document.createElement('span');
    cta.className = 'ps-card__cta';
    cta.textContent = 'Ver ficha no catálogo →';
    body.appendChild(cat);
    body.appendChild(name);
    body.appendChild(cta);

    a.appendChild(media);
    a.appendChild(body);
    return a;
  }

  function search(rawQuery) {
    const tokens = normalizeText(rawQuery).split(' ').filter(Boolean);
    if (!tokens.length) return [];
    const phrase = tokens.join(' ');
    const found = [];
    index.forEach(function (entry) {
      for (let i = 0; i < tokens.length; i++) {
        if (entry.haystack.indexOf(tokens[i]) === -1) return;
      }
      let score = 10;
      if (entry.name === phrase) score = 100;
      else if (entry.name.indexOf(phrase) === 0) score = 60;
      else if (entry.name.indexOf(phrase) !== -1) score = 40;
      found.push({ entry: entry, score: score });
    });
    found.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      if (a.entry.name.length !== b.entry.name.length) return a.entry.name.length - b.entry.name.length;
      return a.entry.order - b.entry.order;
    });
    return found.map(function (f) { return f.entry; });
  }

  const total = products.length;
  const catalogs = Object.keys(products.reduce(function (acc, p) { acc[p.c] = true; return acc; }, {})).length;
  const defaultStatus = total + ' produtos catalogados em ' + catalogs + ' catálogos. Digite ao menos 2 letras para buscar.';

  function run() {
    const raw = input.value.trim();
    const term = normalizeText(raw);
    resultsBox.innerHTML = '';
    if (term.length < 2) {
      resultsBox.hidden = true;
      emptyBox.hidden = true;
      statusBox.textContent = defaultStatus;
      return;
    }
    const matches = search(term);
    if (!matches.length) {
      resultsBox.hidden = true;
      emptyBox.hidden = false;
      statusBox.textContent = 'Nenhum produto encontrado para “' + raw + '”.';
      return;
    }
    emptyBox.hidden = true;
    const shown = matches.slice(0, LIMIT);
    shown.forEach(function (entry) { resultsBox.appendChild(createCard(entry)); });
    resultsBox.hidden = false;
    if (matches.length > shown.length) {
      statusBox.textContent = 'Mostrando ' + shown.length + ' de ' + matches.length + ' resultados para “' + raw + '”. Refine a busca para ver outros produtos.';
    } else {
      statusBox.textContent = matches.length + (matches.length === 1 ? ' resultado para “' : ' resultados para “') + raw + '”.';
    }
  }

  let timer = null;
  input.addEventListener('input', function () {
    if (timer) clearTimeout(timer);
    timer = setTimeout(run, 80);
  });

  const suggestions = ['Braille', 'Coluna de bolhas', 'Playground', 'Modelix', 'Real Touch', 'Piso modular', 'Eco Mobili', 'Colibri', 'Mesa', 'Jogos de tabuleiro'];
  if (chipsBox) {
    suggestions.forEach(function (label) {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = label;
      button.addEventListener('click', function () {
        input.value = label;
        run();
        input.focus();
      });
      chipsBox.appendChild(button);
    });
  }

  statusBox.textContent = defaultStatus;
})();
