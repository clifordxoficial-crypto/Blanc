(function () {
  const STORAGE_KEY = 'blancQuoteList';
  const MAX_ITEMS = 30;
  const CHANGE_EVENT = 'blanc-quote-change';

  let items = [];
  let floatBtn = null;
  let drawer = null;
  let drawerList = null;
  let drawerEmpty = null;
  let drawerCount = null;
  let drawerFoot = null;
  let toastEl = null;
  let toastMsg = null;
  let toastTimer = null;
  let lastFocus = null;

  function normalize(value) {
    return String(value || '').trim().toLocaleLowerCase('pt-BR').normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ');
  }

  function keyOf(name, cat) {
    return normalize(name) + '|' + String(cat || '');
  }

  function cleanItem(raw) {
    if (!raw || typeof raw !== 'object') return null;
    const n = String(raw.n || '').trim();
    if (!n) return null;
    return {
      n: n,
      c: String(raw.c || '').trim(),
      t: String(raw.t || '').trim(),
      i: String(raw.i || '').trim()
    };
  }

  function load() {
    try {
      const raw = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || '[]');
      if (!Array.isArray(raw)) return [];
      const seen = {};
      const out = [];
      raw.forEach(function (entry) {
        const item = cleanItem(entry);
        if (!item) return;
        const key = keyOf(item.n, item.c);
        if (seen[key]) return;
        seen[key] = true;
        out.push(item);
      });
      return out.slice(0, MAX_ITEMS);
    } catch (err) { return []; }
  }

  function persist() {
    try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(items)); } catch (err) {}
  }

  function copy(item) {
    return { n: item.n, c: item.c, t: item.t, i: item.i };
  }

  function all() {
    return items.map(copy);
  }

  function indexOf(name, cat) {
    const key = keyOf(name, cat);
    for (let i = 0; i < items.length; i++) {
      if (keyOf(items[i].n, items[i].c) === key) return i;
    }
    return -1;
  }

  function has(name, cat) {
    return indexOf(name, cat) !== -1;
  }

  function changed() {
    persist();
    renderUI();
    try {
      document.dispatchEvent(new CustomEvent(CHANGE_EVENT, { detail: { items: all() } }));
    } catch (err) {}
  }

  function add(raw) {
    const item = cleanItem(raw);
    if (!item) return false;
    if (has(item.n, item.c)) return false;
    if (items.length >= MAX_ITEMS) {
      showToast('Limite de ' + MAX_ITEMS + ' itens na lista atingido.');
      return false;
    }
    items.push(item);
    changed();
    return true;
  }

  function remove(name, cat) {
    const idx = indexOf(name, cat);
    if (idx === -1) return false;
    items.splice(idx, 1);
    changed();
    return true;
  }

  function toggle(raw) {
    const item = cleanItem(raw);
    if (!item) return false;
    if (has(item.n, item.c)) {
      remove(item.n, item.c);
      return false;
    }
    return add(item);
  }

  function clear() {
    if (!items.length) return;
    items = [];
    changed();
  }

  function showToast(message) {
    if (!toastEl) return;
    if (toastMsg) toastMsg.textContent = message;
    toastEl.hidden = false;
    if (toastTimer) window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () { toastEl.hidden = true; }, 3400);
  }

  function buildToast() {
    toastEl = document.createElement('div');
    toastEl.className = 'ql-toast';
    toastEl.hidden = true;
    toastEl.setAttribute('role', 'status');
    toastEl.setAttribute('aria-live', 'polite');
    toastMsg = document.createElement('span');
    toastMsg.setAttribute('data-ql-toast-msg', '');
    const openBtn = document.createElement('button');
    openBtn.type = 'button';
    openBtn.textContent = 'Ver lista';
    openBtn.addEventListener('click', function () {
      toastEl.hidden = true;
      openDrawer();
    });
    toastEl.appendChild(toastMsg);
    toastEl.appendChild(openBtn);
    document.body.appendChild(toastEl);
  }

  function buildFloat() {
    floatBtn = document.createElement('button');
    floatBtn.type = 'button';
    floatBtn.className = 'ql-float';
    floatBtn.hidden = true;
    floatBtn.setAttribute('aria-haspopup', 'dialog');
    floatBtn.setAttribute('aria-controls', 'qlDrawer');
    floatBtn.innerHTML =
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>' +
      '<span class="ql-label">Minha lista</span>' +
      '<span class="ql-float__badge" data-ql-count>0</span>';
    floatBtn.addEventListener('click', openDrawer);
    document.body.appendChild(floatBtn);
  }

  function buildDrawer() {
    drawer = document.createElement('div');
    drawer.className = 'ql-drawer';
    drawer.id = 'qlDrawer';
    drawer.hidden = true;
    drawer.innerHTML =
      '<div class="ql-drawer__backdrop" data-ql-backdrop></div>' +
      '<aside class="ql-drawer__panel" role="dialog" aria-modal="true" aria-labelledby="qlDrawerTitle">' +
        '<div class="ql-drawer__head">' +
          '<div>' +
            '<h2 id="qlDrawerTitle">Lista de orçamento</h2>' +
            '<p data-ql-count-label></p>' +
          '</div>' +
          '<button class="ql-drawer__close" type="button" data-ql-close aria-label="Fechar lista">&#215;</button>' +
        '</div>' +
        '<ul class="ql-items" data-ql-items></ul>' +
        '<p class="ql-empty" data-ql-empty hidden>Sua lista está vazia. Abra um produto em qualquer catálogo e escolha &ldquo;Adicionar à lista&rdquo; para incluí-lo aqui.</p>' +
        '<div class="ql-drawer__foot" data-ql-foot>' +
          '<p>Você revisa seus dados e envia todos os itens de uma vez pelo formulário ou pelo WhatsApp, com a mensagem pronta.</p>' +
          '<div class="ql-drawer__actions">' +
            '<a class="btn btn-primary" data-ql-cta href="contato.html?lista=1">Solicitar orçamento</a>' +
            '<button class="ql-linkbtn" type="button" data-ql-clear>Limpar lista</button>' +
          '</div>' +
        '</div>' +
      '</aside>';
    document.body.appendChild(drawer);

    drawerList = drawer.querySelector('[data-ql-items]');
    drawerEmpty = drawer.querySelector('[data-ql-empty]');
    drawerCount = drawer.querySelector('[data-ql-count-label]');
    drawerFoot = drawer.querySelector('[data-ql-foot]');

    drawer.addEventListener('click', function (event) {
      if (event.target.closest('[data-ql-close]') || event.target.closest('[data-ql-backdrop]')) {
        closeDrawer();
        return;
      }
      if (event.target.closest('[data-ql-clear]')) {
        clear();
        return;
      }
      const rm = event.target.closest('[data-ql-remove]');
      if (rm) {
        remove(rm.getAttribute('data-ql-remove'), rm.getAttribute('data-ql-cat') || '');
        const next = drawer.querySelector('[data-ql-remove]') || drawer.querySelector('[data-ql-close]');
        if (next) next.focus();
      }
    });

    document.addEventListener('keydown', function (event) {
      if (!drawer || drawer.hidden) return;
      if (event.key === 'Escape') {
        event.preventDefault();
        event.stopPropagation();
        closeDrawer();
        return;
      }
      if (event.key === 'Tab') {
        const focusables = Array.from(drawer.querySelectorAll('button:not([hidden]), a[href]:not([hidden])'))
          .filter(function (el) { return !el.disabled && el.offsetParent !== null; });
        if (!focusables.length) return;
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
        event.stopPropagation();
        return;
      }
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') event.stopPropagation();
    }, true);
  }

  function renderDrawer() {
    if (!drawer) return;
    const count = items.length;
    if (drawerCount) {
      drawerCount.textContent = count === 0
        ? 'Nenhum item selecionado ainda'
        : count + (count === 1 ? ' item selecionado' : ' itens selecionados');
    }
    if (drawerList) {
      drawerList.innerHTML = '';
      items.forEach(function (item) {
        const li = document.createElement('li');
        li.className = 'ql-item';

        if (item.i) {
          const img = document.createElement('img');
          img.className = 'ql-item__thumb';
          img.src = item.i;
          img.alt = '';
          img.loading = 'lazy';
          img.width = 46;
          img.height = 46;
          li.appendChild(img);
        } else {
          const ph = document.createElement('span');
          ph.className = 'ql-item__thumb ql-item__thumb--empty';
          ph.setAttribute('aria-hidden', 'true');
          li.appendChild(ph);
        }

        const info = document.createElement('span');
        info.className = 'ql-item__info';
        const name = document.createElement('strong');
        name.className = 'ql-item__name';
        name.textContent = item.n;
        info.appendChild(name);
        if (item.t) {
          const cat = document.createElement('span');
          cat.className = 'ql-item__cat';
          cat.textContent = item.t;
          info.appendChild(cat);
        }
        li.appendChild(info);

        const rm = document.createElement('button');
        rm.type = 'button';
        rm.className = 'ql-item__remove';
        rm.setAttribute('data-ql-remove', item.n);
        rm.setAttribute('data-ql-cat', item.c);
        rm.setAttribute('aria-label', 'Remover ' + item.n + ' da lista');
        rm.innerHTML = '&times;';
        li.appendChild(rm);

        drawerList.appendChild(li);
      });
    }
    if (drawerEmpty) drawerEmpty.hidden = count > 0;
    if (drawerList) drawerList.hidden = count === 0;
    if (drawerFoot) drawerFoot.hidden = count === 0;
  }

  function renderUI() {
    if (floatBtn) {
      floatBtn.hidden = items.length === 0;
      const badge = floatBtn.querySelector('[data-ql-count]');
      if (badge) badge.textContent = String(items.length);
      floatBtn.setAttribute('aria-label', 'Abrir lista de orçamento' + (items.length ? ' (' + items.length + (items.length === 1 ? ' item)' : ' itens)') : ''));
    }
    renderDrawer();
  }

  function lightboxOpen() {
    const lb = document.querySelector('[data-pg-lightbox]');
    return !!(lb && !lb.hidden);
  }

  function openDrawer() {
    if (!drawer) return;
    renderDrawer();
    lastFocus = document.activeElement;
    drawer.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    const closeBtn = drawer.querySelector('[data-ql-close]');
    if (closeBtn) closeBtn.focus();
  }

  function closeDrawer() {
    if (!drawer || drawer.hidden) return;
    drawer.hidden = true;
    if (!lightboxOpen()) document.documentElement.style.overflow = '';
    if (lastFocus && document.contains(lastFocus) && typeof lastFocus.focus === 'function') {
      lastFocus.focus();
    }
  }

  function init() {
    items = load();
    buildFloat();
    buildDrawer();
    buildToast();
    renderUI();
    window.addEventListener('storage', function (event) {
      if (event.key !== STORAGE_KEY) return;
      items = load();
      renderUI();
      try {
        document.dispatchEvent(new CustomEvent(CHANGE_EVENT, { detail: { items: all() } }));
      } catch (err) {}
    });
  }

  if (document.body) init();
  else document.addEventListener('DOMContentLoaded', init);

  window.blancQuoteList = {
    key: STORAGE_KEY,
    all: all,
    has: has,
    add: add,
    remove: remove,
    toggle: toggle,
    clear: clear,
    open: openDrawer,
    close: closeDrawer,
    toast: showToast
  };
})();
