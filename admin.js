(function () {
  const SUPABASE_URL = 'https://yxylsiihvdcujdlsoufc.supabase.co';
  const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl4eWxzaWlodmRjdWpkbHNvdWZjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU3MTU5OTEsImV4cCI6MjExMTI5MTk5MX0.GjsIX0aVq1Qmfv7uTe_RXchBxcQfoEkPgXaEjuflAmc';
  const SESSION_KEY = 'blancAdminSession';
  const STATUS_LABELS = { novo: 'Novo', em_atendimento: 'Em atendimento', concluido: 'Concluído' };
  const STATUS_ORDER = ['novo', 'em_atendimento', 'concluido'];

  const $ = function (id) { return document.getElementById(id); };
  const loginView = $('loginView');
  const appView = $('appView');
  const loginForm = $('loginForm');
  const loginEmail = $('loginEmail');
  const loginPassword = $('loginPassword');
  const loginError = $('loginError');
  const loginSubmit = $('loginSubmit');
  const ordersList = $('ordersList');
  const resultCount = $('resultCount');
  const clearFilters = $('clearFilters');
  const searchInput = $('searchInput');
  const updatedStamp = $('updatedStamp');
  const userBtn = $('userBtn');
  const userPop = $('userPop');
  const orderDrawer = $('orderDrawer');
  const drawerDate = $('drawerDate');
  const drawerTitle = $('drawerTitle');
  const drawerOrg = $('drawerOrg');
  const drawerBody = $('drawerBody');
  const drawerFoot = $('drawerFoot');
  const pwModal = $('pwModal');
  const pwForm = $('pwForm');
  const pwNew = $('pwNew');
  const pwConfirm = $('pwConfirm');
  const pwError = $('pwError');
  const pwSubmit = $('pwSubmit');
  const toastEl = $('toast');

  let session = null;
  let orders = [];
  let viewState = 'loading';
  let filterStatus = 'todos';
  let query = '';
  let activeOrderId = null;
  let drawerTrigger = null;
  let toastTimer = null;

  function normalize(value) {
    return String(value == null ? '' : value).toLocaleLowerCase('pt-BR').normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '');
  }

  function normalizeStatus(value) {
    return STATUS_LABELS[value] ? value : 'novo';
  }

  function readSession() {
    try {
      const raw = JSON.parse(sessionStorage.getItem(SESSION_KEY) || 'null');
      if (raw && raw.access_token && raw.user && raw.user.role === 'admin') return raw;
      return null;
    } catch (err) { return null; }
  }

  function saveSession(value) {
    session = value;
    try {
      if (value) sessionStorage.setItem(SESSION_KEY, JSON.stringify(value));
      else sessionStorage.removeItem(SESSION_KEY);
    } catch (err) {}
  }

  function normalizeSession(data, prev) {
    const user = data.user || (prev && prev.user) || null;
    return {
      access_token: data.access_token || (prev && prev.access_token) || '',
      refresh_token: data.refresh_token || (prev && prev.refresh_token) || '',
      expires_at: Date.now() + (Number(data.expires_in) || 3600) * 1000,
      user: user ? {
        id: user.id || '',
        email: user.email || '',
        role: (user.app_metadata && user.app_metadata.role) || ''
      } : null
    };
  }

  async function refreshSession() {
    if (!session || !session.refresh_token) return false;
    try {
      const res = await fetch(SUPABASE_URL + '/auth/v1/token?grant_type=refresh_token', {
        method: 'POST',
        headers: { apikey: SUPABASE_ANON_KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ refresh_token: session.refresh_token })
      });
      if (!res.ok) return false;
      const data = await res.json();
      const next = normalizeSession(data, session);
      if (!next.access_token || !next.user || next.user.role !== 'admin') return false;
      saveSession(next);
      return true;
    } catch (err) { return false; }
  }

  async function apiFetch(path, options) {
    if (!session) { const err = new Error('session-expired'); err.sessionExpired = true; throw err; }
    if (session.expires_at && Date.now() > session.expires_at - 60000) {
      const renewed = await refreshSession();
      if (!renewed) { const err = new Error('session-expired'); err.sessionExpired = true; throw err; }
    }
    const opts = options || {};
    const run = function () {
      const headers = Object.assign({}, opts.headers || {}, {
        apikey: SUPABASE_ANON_KEY,
        Authorization: 'Bearer ' + session.access_token
      });
      return fetch(SUPABASE_URL + path, Object.assign({}, opts, { headers: headers }));
    };
    let res = await run();
    if (res.status === 401) {
      const renewed = await refreshSession();
      if (renewed) res = await run();
      else { const err = new Error('session-expired'); err.sessionExpired = true; throw err; }
    }
    return res;
  }

  function showToast(message, isError) {
    toastEl.textContent = message;
    toastEl.classList.toggle('toast--error', !!isError);
    toastEl.hidden = false;
    if (toastTimer) window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () { toastEl.hidden = true; }, 2800);
  }

  function showLogin(message) {
    closeDrawer(true);
    closeModal();
    orderDrawer.hidden = true;
    appView.hidden = true;
    loginView.hidden = false;
    loginPassword.value = '';
    if (message) {
      loginError.textContent = message;
      loginError.classList.add('show');
    } else {
      loginError.classList.remove('show');
    }
    window.setTimeout(function () { loginEmail.focus(); }, 30);
  }

  function sessionLost() {
    saveSession(null);
    orders = [];
    activeOrderId = null;
    showLogin('Sua sessão expirou. Entre novamente para continuar.');
  }

  function enterApp() {
    loginView.hidden = true;
    appView.hidden = false;
    loginError.classList.remove('show');
    const email = (session && session.user && session.user.email) || '';
    $('userEmail').textContent = email;
    $('userPopEmail').textContent = email;
    $('userAvatar').textContent = (email.charAt(0) || 'B').toUpperCase();
    filterStatus = 'todos';
    query = '';
    searchInput.value = '';
    loadOrders();
  }

  // Data
  async function loadOrders() {
    viewState = 'loading';
    renderOrders();
    try {
      const res = await apiFetch('/rest/v1/orcamentos?select=*&order=created_at.desc&limit=1000', {
        headers: { Accept: 'application/json' }
      });
      if (res.status === 401 || res.status === 403) { sessionLost(); return; }
      if (!res.ok) throw new Error('http-' + res.status);
      const data = await res.json();
      orders = (Array.isArray(data) ? data : []).map(function (o) {
        return Object.assign({}, o, { status: normalizeStatus(o.status) });
      });
      viewState = 'ready';
      updatedStamp.hidden = false;
      updatedStamp.textContent = 'Atualizado às ' + new Date().toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' });
      renderAll();
      if (activeOrderId) {
        if (orders.some(function (o) { return o.id === activeOrderId; })) renderDrawer();
        else closeDrawer();
      }
    } catch (err) {
      if (err && err.sessionExpired) { sessionLost(); return; }
      viewState = 'error';
      renderOrders();
    }
  }

  async function changeStatus(id, status) {
    status = normalizeStatus(status);
    const order = orders.find(function (o) { return o.id === id; });
    if (!order || order.status === status) return;
    const prev = order.status;
    order.status = status;
    renderStats();
    renderOrders();
    renderDrawerStatus();
    try {
      const res = await apiFetch('/rest/v1/orcamentos?id=eq.' + encodeURIComponent(id), {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify({ status: status, updated_at: new Date().toISOString() })
      });
      if (res.status === 401 || res.status === 403) { order.status = prev; sessionLost(); return; }
      if (!res.ok) throw new Error('http-' + res.status);
      showToast('Status atualizado para ' + STATUS_LABELS[status] + '.');
    } catch (err) {
      if (err && err.sessionExpired) { order.status = prev; sessionLost(); return; }
      order.status = prev;
      renderStats();
      renderOrders();
      renderDrawerStatus();
      showToast('Não foi possível atualizar o status. Tente novamente.', true);
    }
  }

  // Formatting helpers
  function formatDate(iso) {
    const d = new Date(iso);
    if (isNaN(d.getTime())) return 'Data não informada';
    return d.toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });
  }

  function isValidEmail(email) {
    return /.+@.+\..+/.test(String(email || '').trim());
  }

  function phoneDigits(raw) {
    let d = String(raw || '').replace(/\D/g, '');
    if (d.length === 10 || d.length === 11) d = '55' + d;
    return d.length >= 12 ? d : '';
  }

  function waHref(order) {
    const digits = phoneDigits(order.telefone);
    if (!digits) return '';
    const first = String(order.nome || '').trim().split(/\s+/)[0] || '';
    const text = 'Olá' + (first ? ', ' + first : '') + '! Aqui é da equipe Blanc\'IE. Recebemos seu pedido de orçamento e já estamos analisando. Podemos conversar?';
    return 'https://wa.me/' + digits + '?text=' + encodeURIComponent(text);
  }

  function mailHref(order) {
    if (!isValidEmail(order.email)) return '';
    const subject = 'Seu pedido de orçamento — Blanc\'IE';
    const first = String(order.nome || '').trim().split(/\s+/)[0] || '';
    const body = 'Olá' + (first ? ', ' + first : '') + '! Aqui é da equipe Blanc\'IE. Recebemos seu pedido de orçamento e já estamos analisando.';
    return 'mailto:' + String(order.email).trim() + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  }

  function parseOrderMessage(mensagem) {
    const text = String(mensagem == null ? '' : mensagem);
    const marker = 'Itens selecionados:';
    const idx = text.lastIndexOf(marker);
    if (idx === -1) return { project: text.trim(), items: [] };
    let before = text.slice(0, idx);
    if (before.slice(-2) === '\n\n') before = before.slice(0, -2);
    else if (before.slice(-1) === '\n') before = before.slice(0, -1);
    const block = text.slice(idx + marker.length).trim();
    const items = block.split('\n').map(function (line) {
      return line.replace(/^\s*\d+\.\s*/, '').trim();
    }).filter(Boolean);
    return { project: before.trim(), items: items };
  }

  function filteredOrders() {
    const tokens = normalize(query).split(/\s+/).filter(Boolean);
    return orders.filter(function (o) {
      if (filterStatus !== 'todos' && o.status !== filterStatus) return false;
      if (!tokens.length) return true;
      const hay = normalize([
        o.nome, o.instituicao, o.cnpj, o.email, o.telefone, o.interesse,
        o.catalogo, o.mensagem, STATUS_LABELS[o.status]
      ].join(' '));
      return tokens.every(function (t) { return hay.indexOf(t) !== -1; });
    });
  }

  // Rendering
  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function renderAll() {
    renderStats();
    renderOrders();
  }

  function renderStats() {
    const counts = { todos: orders.length, novo: 0, em_atendimento: 0, concluido: 0 };
    orders.forEach(function (o) { counts[normalizeStatus(o.status)] += 1; });
    $('statTodos').textContent = String(counts.todos);
    $('statNovo').textContent = String(counts.novo);
    $('statEmAtendimento').textContent = String(counts.em_atendimento);
    $('statConcluido').textContent = String(counts.concluido);
    document.querySelectorAll('.stat').forEach(function (btn) {
      const on = btn.dataset.status === filterStatus;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', String(on));
    });
  }

  function stateBlock(iconSvg, title, text, buttonLabel, onButton) {
    const box = el('div', 'state');
    if (iconSvg) {
      const ico = el('div');
      ico.innerHTML = iconSvg;
      box.appendChild(ico.firstChild);
    }
    box.appendChild(el('strong', null, title));
    box.appendChild(el('span', null, text));
    if (buttonLabel && onButton) {
      const btn = el('button', 'btn btn-outline btn-sm', buttonLabel);
      btn.type = 'button';
      btn.addEventListener('click', onButton);
      box.appendChild(btn);
    }
    return box;
  }

  function renderOrders() {
    ordersList.replaceChildren();

    if (viewState === 'loading') {
      const box = el('div', 'state');
      const spin = el('div', 'spinner');
      spin.setAttribute('aria-hidden', 'true');
      box.appendChild(spin);
      box.appendChild(el('strong', null, 'Carregando pedidos...'));
      box.appendChild(el('span', null, 'Buscando as solicitações mais recentes.'));
      ordersList.appendChild(box);
      resultCount.hidden = true;
      clearFilters.hidden = true;
      return;
    }

    if (viewState === 'error') {
      ordersList.appendChild(stateBlock(
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5"/><path d="M12 16h.01"/></svg>',
        'Não foi possível carregar os pedidos',
        'Verifique sua conexão e tente novamente em instantes.',
        'Tentar novamente',
        loadOrders
      ));
      ordersList.firstChild.classList.add('state--error');
      resultCount.hidden = true;
      clearFilters.hidden = true;
      return;
    }

    const list = filteredOrders();
    clearFilters.hidden = !(filterStatus !== 'todos' || query.trim());
    resultCount.hidden = false;
    resultCount.textContent = list.length === 0
      ? 'Nenhum pedido encontrado'
      : list.length + (list.length === 1 ? ' pedido encontrado' : ' pedidos encontrados');

    if (!list.length) {
      if (!orders.length) {
        ordersList.appendChild(stateBlock(
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v14H4z"/><path d="M4 13h5l1 2h4l1-2h5"/></svg>',
          'Nenhum pedido recebido ainda',
          'As solicitações enviadas pelos formulários do site aparecerão aqui.',
          'Atualizar',
          loadOrders
        ));
      } else {
        ordersList.appendChild(stateBlock(
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
          'Nenhum pedido encontrado',
          'Ajuste a busca ou o filtro de status para encontrar o que procura.',
          'Limpar filtros',
          resetFilters
        ));
      }
      return;
    }

    const frag = document.createDocumentFragment();
    list.forEach(function (order) { frag.appendChild(buildOrderCard(order)); });
    ordersList.appendChild(frag);
  }

  function buildOrderCard(order) {
    const parsed = parseOrderMessage(order.mensagem);
    const card = el('article', 'order');

    const main = el('div', 'order__main');
    const name = el('h3', 'order__name');
    const nameBtn = el('button', null, order.nome || 'Sem nome');
    nameBtn.type = 'button';
    nameBtn.setAttribute('aria-label', 'Ver detalhes do pedido de ' + (order.nome || 'sem nome'));
    nameBtn.addEventListener('click', function () { openDrawer(order.id, nameBtn); });
    name.appendChild(nameBtn);
    main.appendChild(name);

    const orgParts = [];
    if (order.instituicao) orgParts.push(order.instituicao);
    if (order.cnpj) orgParts.push('CNPJ ' + order.cnpj);
    main.appendChild(el('p', 'order__org', orgParts.length ? orgParts.join(' · ') : 'Instituição não informada'));
    main.appendChild(el('p', 'order__meta', 'Recebido em ' + formatDate(order.created_at)));
    card.appendChild(main);

    const mid = el('div', 'order__mid');
    const tags = el('div', 'order__tags');
    if (order.interesse) tags.appendChild(el('span', 'tag tag--orange', order.interesse));
    if (order.catalogo) tags.appendChild(el('span', 'tag', order.catalogo));
    if (parsed.items.length) tags.appendChild(el('span', 'tag', parsed.items.length + (parsed.items.length === 1 ? ' item na lista' : ' itens na lista')));
    if (tags.childNodes.length) mid.appendChild(tags);
    if (parsed.project) mid.appendChild(el('p', 'order__msg', parsed.project));

    const contact = el('div', 'order__contact');
    if (isValidEmail(order.email)) {
      const mail = el('a', null, order.email);
      mail.href = 'mailto:' + String(order.email).trim();
      contact.appendChild(mail);
    } else if (order.email) {
      contact.appendChild(el('span', null, order.email));
    }
    if (order.telefone) {
      const tel = el('a', null, order.telefone);
      const digits = String(order.telefone).replace(/[^\d+]/g, '');
      if (digits.replace(/\D/g, '').length >= 8) tel.href = 'tel:' + digits;
      contact.appendChild(tel);
    }
    if (contact.childNodes.length) mid.appendChild(contact);
    card.appendChild(mid);

    const side = el('div', 'order__side');
    const select = el('select', 'status-select status--' + order.status);
    select.setAttribute('aria-label', 'Status do pedido de ' + (order.nome || 'sem nome'));
    STATUS_ORDER.forEach(function (value) {
      const opt = el('option', null, STATUS_LABELS[value]);
      opt.value = value;
      opt.selected = order.status === value;
      select.appendChild(opt);
    });
    select.addEventListener('change', function () { changeStatus(order.id, select.value); });
    side.appendChild(select);

    const detailsBtn = el('button', 'btn btn-outline btn-sm', 'Ver detalhes');
    detailsBtn.type = 'button';
    detailsBtn.addEventListener('click', function () { openDrawer(order.id, detailsBtn); });
    side.appendChild(detailsBtn);

    const wa = waHref(order);
    if (wa) {
      const waBtn = el('a', 'btn btn-outline btn-sm', 'WhatsApp');
      waBtn.href = wa;
      waBtn.target = '_blank';
      waBtn.rel = 'noopener';
      side.appendChild(waBtn);
    }
    card.appendChild(side);

    return card;
  }

  // Drawer
  function renderDrawer() {
    const order = orders.find(function (o) { return o.id === activeOrderId; });
    if (!order) return;
    const parsed = parseOrderMessage(order.mensagem);

    drawerDate.textContent = 'Recebido em ' + formatDate(order.created_at);
    drawerTitle.textContent = order.nome || 'Sem nome';
    const orgParts = [];
    if (order.instituicao) orgParts.push(order.instituicao);
    if (order.cnpj) orgParts.push('CNPJ ' + order.cnpj);
    drawerOrg.textContent = orgParts.join(' · ') || 'Instituição não informada';

    drawerBody.replaceChildren();

    const statusSection = el('section', 'drawer__section');
    statusSection.appendChild(el('h3', null, 'Status do atendimento'));
    const seg = el('div', 'seg');
    seg.setAttribute('role', 'group');
    seg.setAttribute('aria-label', 'Status do atendimento');
    STATUS_ORDER.forEach(function (value) {
      const btn = el('button', order.status === value ? 'is-active' : '', STATUS_LABELS[value]);
      btn.type = 'button';
      btn.dataset.status = value;
      btn.setAttribute('aria-pressed', String(order.status === value));
      btn.addEventListener('click', function () { changeStatus(order.id, value); });
      seg.appendChild(btn);
    });
    statusSection.appendChild(seg);
    drawerBody.appendChild(statusSection);

    const requestSection = el('section', 'drawer__section');
    requestSection.appendChild(el('h3', null, 'Pedido'));
    const kv = el('dl', 'kv');
    if (order.interesse) {
      kv.appendChild(el('dt', null, 'Interesse'));
      kv.appendChild(el('dd', null, order.interesse));
    }
    if (order.catalogo) {
      kv.appendChild(el('dt', null, 'Catálogo'));
      kv.appendChild(el('dd', null, order.catalogo));
    }
    kv.appendChild(el('dt', null, 'Itens da lista'));
    kv.appendChild(el('dd', null, parsed.items.length ? parsed.items.length + (parsed.items.length === 1 ? ' item selecionado' : ' itens selecionados') : 'Nenhum item de lista'));
    requestSection.appendChild(kv);
    if (parsed.items.length) {
      const box = el('div', 'items-box');
      box.style.marginTop = '.65rem';
      const ol = el('ol');
      parsed.items.forEach(function (item) { ol.appendChild(el('li', null, item)); });
      box.appendChild(ol);
      requestSection.appendChild(box);
    }
    const projectTitle = el('h3', null, 'Sobre o projeto');
    projectTitle.style.marginTop = '1rem';
    requestSection.appendChild(projectTitle);
    requestSection.appendChild(el('p', 'msg-box', parsed.project || 'Sem descrição informada.'));
    drawerBody.appendChild(requestSection);

    const contactSection = el('section', 'drawer__section');
    contactSection.appendChild(el('h3', null, 'Contato'));
    const contactKv = el('dl', 'kv');
    contactKv.appendChild(el('dt', null, 'E-mail'));
    const emailDd = el('dd');
    if (isValidEmail(order.email)) {
      const a = el('a', null, order.email);
      a.href = 'mailto:' + String(order.email).trim();
      emailDd.appendChild(a);
    } else emailDd.textContent = order.email || 'Não informado';
    contactKv.appendChild(emailDd);
    contactKv.appendChild(el('dt', null, 'Telefone'));
    contactKv.appendChild(el('dd', null, order.telefone || 'Não informado'));
    if (order.cnpj) {
      contactKv.appendChild(el('dt', null, 'CNPJ'));
      contactKv.appendChild(el('dd', null, order.cnpj));
    }
    contactSection.appendChild(contactKv);
    drawerBody.appendChild(contactSection);

    drawerFoot.replaceChildren();
    const wa = waHref(order);
    const mail = mailHref(order);
    if (wa) {
      const waBtn = el('a', 'btn btn-primary', 'Responder no WhatsApp');
      waBtn.href = wa;
      waBtn.target = '_blank';
      waBtn.rel = 'noopener';
      drawerFoot.appendChild(waBtn);
    }
    if (mail) {
      const mailBtn = el('a', wa ? 'btn btn-outline' : 'btn btn-primary', wa ? 'Enviar e-mail' : 'Responder por e-mail');
      mailBtn.href = mail;
      drawerFoot.appendChild(mailBtn);
    }
    if (!wa && !mail) {
      drawerFoot.appendChild(el('span', null, 'Sem canais de contato cadastrados.'));
    }
  }

  function renderDrawerStatus() {
    if (orderDrawer.hidden || !activeOrderId) return;
    const order = orders.find(function (o) { return o.id === activeOrderId; });
    if (!order) return;
    drawerBody.querySelectorAll('.seg button').forEach(function (btn) {
      const on = btn.dataset.status === order.status;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', String(on));
    });
  }

  function openDrawer(id, trigger) {
    activeOrderId = id;
    drawerTrigger = trigger || document.activeElement;
    renderDrawer();
    orderDrawer.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    const closeBtn = orderDrawer.querySelector('.drawer__close');
    if (closeBtn) closeBtn.focus();
  }

  function closeDrawer(silent) {
    if (orderDrawer.hidden) return;
    orderDrawer.hidden = true;
    activeOrderId = null;
    if (!pwModal || pwModal.hidden) document.documentElement.style.overflow = '';
    if (!silent && drawerTrigger && document.contains(drawerTrigger) && typeof drawerTrigger.focus === 'function') {
      drawerTrigger.focus();
    }
    drawerTrigger = null;
  }

  // Modal / user menu
  function openModal() {
    pwForm.reset();
    pwError.classList.remove('show');
    pwModal.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    window.setTimeout(function () { pwNew.focus(); }, 30);
  }

  function closeModal() {
    if (pwModal.hidden) return;
    pwModal.hidden = true;
    if (orderDrawer.hidden) document.documentElement.style.overflow = '';
  }

  function closeUserPop() {
    userPop.hidden = true;
    userBtn.setAttribute('aria-expanded', 'false');
  }

  function resetFilters() {
    filterStatus = 'todos';
    query = '';
    searchInput.value = '';
    renderAll();
  }

  // Events
  loginForm.addEventListener('submit', async function (event) {
    event.preventDefault();
    loginError.classList.remove('show');
    const email = loginEmail.value.trim();
    const password = loginPassword.value;
    if (!email || !password) {
      loginError.textContent = 'Informe e-mail e senha para continuar.';
      loginError.classList.add('show');
      return;
    }
    loginSubmit.disabled = true;
    loginSubmit.textContent = 'Entrando...';
    try {
      const res = await fetch(SUPABASE_URL + '/auth/v1/token?grant_type=password', {
        method: 'POST',
        headers: { apikey: SUPABASE_ANON_KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email, password: password })
      });
      if (!res.ok) {
        let detail = '';
        try { const body = await res.json(); detail = body.error_description || body.msg || body.error || ''; } catch (err) {}
        loginError.textContent = (res.status === 400 || res.status === 401)
          ? 'E-mail ou senha incorretos.'
          : (detail || 'Não foi possível entrar agora. Tente novamente.');
        loginError.classList.add('show');
        return;
      }
      const data = await res.json();
      const next = normalizeSession(data);
      if (!next.access_token || !next.user) {
        loginError.textContent = 'Não foi possível concluir o acesso. Tente novamente.';
        loginError.classList.add('show');
        return;
      }
      if (next.user.role !== 'admin') {
        loginError.textContent = 'Esta conta não tem permissão para acessar o painel.';
        loginError.classList.add('show');
        return;
      }
      saveSession(next);
      loginPassword.value = '';
      enterApp();
    } catch (err) {
      loginError.textContent = 'Não foi possível conectar ao servidor. Verifique sua conexão e tente novamente.';
      loginError.classList.add('show');
    } finally {
      loginSubmit.disabled = false;
      loginSubmit.textContent = 'Entrar no painel';
    }
  });

  document.querySelectorAll('.stat').forEach(function (btn) {
    btn.addEventListener('click', function () {
      filterStatus = btn.dataset.status || 'todos';
      renderAll();
    });
  });

  searchInput.addEventListener('input', function () {
    query = searchInput.value;
    renderOrders();
  });

  clearFilters.addEventListener('click', resetFilters);
  $('refreshBtn').addEventListener('click', loadOrders);
  $('exportBtn').addEventListener('click', exportCsv);

  userBtn.addEventListener('click', function (event) {
    event.stopPropagation();
    const open = userPop.hidden;
    userPop.hidden = !open;
    userBtn.setAttribute('aria-expanded', String(open));
  });

  document.addEventListener('click', function (event) {
    if (!userPop.hidden && !event.target.closest('.user-menu')) closeUserPop();
  });

  $('changePwBtn').addEventListener('click', function () {
    closeUserPop();
    openModal();
  });

  $('logoutBtn').addEventListener('click', function () {
    closeUserPop();
    try {
      if (session && session.access_token && window.fetch) {
        fetch(SUPABASE_URL + '/auth/v1/logout', {
          method: 'POST',
          headers: { apikey: SUPABASE_ANON_KEY, Authorization: 'Bearer ' + session.access_token },
          keepalive: true
        }).catch(function () {});
      }
    } catch (err) {}
    saveSession(null);
    orders = [];
    viewState = 'loading';
    showLogin('');
  });

  pwModal.addEventListener('click', function (event) {
    if (event.target.closest('[data-pw-close]')) closeModal();
  });

  pwForm.addEventListener('submit', async function (event) {
    event.preventDefault();
    pwError.classList.remove('show');
    const next = pwNew.value;
    const confirm = pwConfirm.value;
    if (next.length < 8) {
      pwError.textContent = 'A nova senha precisa ter pelo menos 8 caracteres.';
      pwError.classList.add('show');
      return;
    }
    if (next !== confirm) {
      pwError.textContent = 'As duas senhas não são iguais.';
      pwError.classList.add('show');
      return;
    }
    pwSubmit.disabled = true;
    pwSubmit.textContent = 'Salvando...';
    try {
      const res = await apiFetch('/auth/v1/user', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ password: next })
      });
      if (res.status === 401 || res.status === 403) { closeModal(); sessionLost(); return; }
      if (!res.ok) {
        pwError.textContent = 'Não foi possível alterar a senha. Tente novamente.';
        pwError.classList.add('show');
        return;
      }
      closeModal();
      pwForm.reset();
      showToast('Senha atualizada com sucesso.');
    } catch (err) {
      if (err && err.sessionExpired) { closeModal(); sessionLost(); return; }
      pwError.textContent = 'Não foi possível conectar. Verifique sua conexão e tente novamente.';
      pwError.classList.add('show');
    } finally {
      pwSubmit.disabled = false;
      pwSubmit.textContent = 'Salvar nova senha';
    }
  });

  orderDrawer.addEventListener('click', function (event) {
    if (event.target.closest('[data-drawer-close]')) closeDrawer();
  });

  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape') return;
    if (!pwModal.hidden) { closeModal(); return; }
    if (!userPop.hidden) { closeUserPop(); userBtn.focus(); return; }
    if (!orderDrawer.hidden) { closeDrawer(); return; }
    if (!appView.hidden) closeDrawer();
  });

  function exportCsv() {
    const rows = filteredOrders();
    if (!rows.length) {
      showToast('Não há pedidos para exportar.', true);
      return;
    }
    const headers = ['Data', 'Nome', 'Instituição', 'CNPJ', 'E-mail', 'Telefone', 'Interesse', 'Catálogo', 'Status', 'Mensagem'];
    const cell = function (v) { return '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"'; };
    const lines = [headers.map(cell).join(';')];
    rows.forEach(function (o) {
      lines.push([
        formatDate(o.created_at), o.nome, o.instituicao, o.cnpj, o.email, o.telefone,
        o.interesse, o.catalogo, STATUS_LABELS[normalizeStatus(o.status)], o.mensagem
      ].map(cell).join(';'));
    });
    const blob = new Blob(['\uFEFF' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'pedidos-blanc-ie-' + new Date().toISOString().slice(0, 10) + '.csv';
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    showToast(rows.length + (rows.length === 1 ? ' pedido exportado.' : ' pedidos exportados.'));
  }

  // Boot
  session = readSession();
  if (session) enterApp();
  else showLogin('');
})();
