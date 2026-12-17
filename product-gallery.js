(function () {
  const lightbox = document.querySelector('[data-pg-lightbox]');
  if (!lightbox) return;
  const galleries = [];

  const lbImg = lightbox.querySelector('[data-pg-lb-img]');
  const lbName = lightbox.querySelector('[data-pg-lb-name]');
  const lbGroup = lightbox.querySelector('[data-pg-lb-group]');
  const lbCount = lightbox.querySelector('[data-pg-lb-count]');
  const lbDesc = lightbox.querySelector('[data-pg-lb-desc]');
  const lbTag = lightbox.querySelector('[data-pg-lb-tag]');
  const lbAppWrap = lightbox.querySelector('[data-pg-lb-appwrap]');
  const lbApp = lightbox.querySelector('[data-pg-lb-app]');
  const lbSpecs = lightbox.querySelector('[data-pg-lb-specs]');
  const lbQuote = lightbox.querySelector('[data-pg-lb-quote]');
  const lbWa = lightbox.querySelector('[data-pg-lb-wa]');
  const lbInfo = lightbox.querySelector('.pg-lightbox__info');
  const WHATSAPP_NUMBER = '5541999347879';

  let currentCards = [];
  let currentIndex = 0;
  let lastFocus = null;

  function normalizeText(value) {
    return String(value || '').trim().toLocaleLowerCase('pt-BR').normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ');
  }

  function setupGallery(gallery) {
    if (gallery._pgSetup) return;
    gallery._pgSetup = true;
    galleries.push(gallery);
    const tabs = Array.from(gallery.querySelectorAll('[data-pg-tab]'));
    const panels = Array.from(gallery.querySelectorAll('[data-pg-panel]'));

    function activateTab(key, focusTab) {
      tabs.forEach(function (tab) {
        const on = tab.dataset.pgTab === key;
        tab.classList.toggle('is-active', on);
        tab.setAttribute('aria-selected', String(on));
        tab.tabIndex = on ? 0 : -1;
        if (on && focusTab) tab.focus();
      });
      panels.forEach(function (panel) { panel.classList.toggle('is-active', panel.dataset.pgPanel === key); });
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener('click', function () { activateTab(tab.dataset.pgTab, false); });
      tab.addEventListener('keydown', function (event) {
        if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
        event.preventDefault();
        const next = (index + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
        activateTab(tabs[next].dataset.pgTab, true);
      });
      tab.tabIndex = tab.classList.contains('is-active') ? 0 : -1;
    });

    gallery._pgReveal = function (card) {
      const panel = card.closest('[data-pg-panel]');
      if (!panel) return;
      if (tabs.length) {
        const tab = tabs.find(function (t) { return t.dataset.pgTab === panel.dataset.pgPanel; });
        if (tab) activateTab(tab.dataset.pgTab, false);
      } else {
        panels.forEach(function (p) { p.classList.toggle('is-active', p === panel); });
      }
    };
  }

  window.blancSetupGalleries = function () {
    document.querySelectorAll('[data-pg-gallery]').forEach(setupGallery);
  };
  window.blancSetupGalleries();

  function refreshCards(card) {
    const panel = card.closest('[data-pg-gallery]').querySelector('.pg-panel.is-active');
    currentCards = Array.from(panel.querySelectorAll('[data-pg-open]'));
  }

  function fillInfo(card, gallery) {
    const cat = gallery.dataset.pgCat || '';
    const catInfo = (window.BLANC_PRODUCT_INFO || {})[cat] || {};
    const item = (catInfo.items || {})[normalizeText(card.dataset.name)] || null;
    const groupDesc = (catInfo.groups || {})[card.dataset.gkey || ''] || '';
    const desc = (item && item.desc) || groupDesc || gallery.dataset.pgHeadline || '';
    const tag = item && item.tag && normalizeText(item.tag) !== normalizeText(card.dataset.group) ? item.tag : '';
    const app = item && item.app ? item.app : '';
    const specs = item && Array.isArray(item.specs) ? item.specs : [];

    if (lbDesc) {
      lbDesc.textContent = desc;
      lbDesc.hidden = !desc;
    }
    if (lbTag) {
      lbTag.textContent = tag;
      lbTag.hidden = !tag;
    }
    if (lbAppWrap && lbApp) {
      lbApp.textContent = app;
      lbAppWrap.hidden = !app;
    }
    if (lbSpecs) {
      lbSpecs.innerHTML = '';
      specs.forEach(function (pair) {
        const dt = document.createElement('dt');
        dt.textContent = pair[0];
        const dd = document.createElement('dd');
        dd.textContent = pair[1];
        lbSpecs.appendChild(dt);
        lbSpecs.appendChild(dd);
      });
      lbSpecs.hidden = specs.length === 0;
    }

    const title = gallery.dataset.pgTitle || '';
    const name = card.dataset.name || '';
    if (lbQuote) {
      lbQuote.href = 'contato.html?catalogo=' + encodeURIComponent(title) + '&item=' + encodeURIComponent(name);
    }
    if (lbWa) {
      const message = 'Olá! Tenho interesse no produto: ' + name + (title ? ' (' + title + ')' : '') + '. Podem me enviar mais informações?';
      lbWa.href = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(message);
    }
  }

  function render() {
    const card = currentCards[currentIndex];
    if (!card) return;
    const gallery = card.closest('[data-pg-gallery]');
    lbImg.src = card.dataset.img;
    lbImg.alt = card.dataset.name;
    lbName.textContent = card.dataset.name;
    lbGroup.textContent = card.dataset.group || '';
    lbCount.textContent = (currentIndex + 1) + ' / ' + currentCards.length;
    fillInfo(card, gallery);
    if (lbInfo) lbInfo.scrollTop = 0;
  }

  function openLightbox(card) {
    const gallery = card.closest('[data-pg-gallery]');
    if (gallery && gallery._pgReveal) gallery._pgReveal(card);
    refreshCards(card);
    currentIndex = currentCards.indexOf(card);
    lastFocus = card;
    render();
    lightbox.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    lightbox.querySelector('.pg-lightbox__close').focus();
  }

  function closeLightbox() {
    lightbox.hidden = true;
    document.documentElement.style.overflow = '';
    if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
  }

  function step(dir) {
    if (!currentCards.length) return;
    currentIndex = (currentIndex + dir + currentCards.length) % currentCards.length;
    render();
  }

  document.addEventListener('click', function (event) {
    const card = event.target.closest('[data-pg-open]');
    if (card) { event.preventDefault(); openLightbox(card); return; }
    const action = event.target.closest('[data-pg-close], [data-pg-prev], [data-pg-next]');
    if (!action) return;
    event.preventDefault();
    if (action.hasAttribute('data-pg-close')) { closeLightbox(); return; }
    step(action.hasAttribute('data-pg-next') ? 1 : -1);
  });

  document.addEventListener('keydown', function (event) {
    if (lightbox.hidden) return;
    if (event.key === 'Escape') { event.preventDefault(); closeLightbox(); }
    else if (event.key === 'ArrowRight') { event.preventDefault(); step(1); }
    else if (event.key === 'ArrowLeft') { event.preventDefault(); step(-1); }
  });

  window.blancOpenProduct = function (cat, itemName) {
    const target = normalizeText(itemName);
    if (!target) return false;
    window.blancSetupGalleries();
    const gallery = galleries.find(function (g) { return g.dataset.pgCat === cat; }) || galleries[0];
    if (!gallery) return false;
    const cards = Array.from(gallery.querySelectorAll('[data-pg-open]'));
    let card = cards.find(function (c) { return normalizeText(c.dataset.name) === target; });
    if (!card) {
      card = cards.find(function (c) {
        const name = normalizeText(c.dataset.name);
        return name.indexOf(target) !== -1 || (name.length > 3 && target.indexOf(name) !== -1);
      });
    }
    if (!card) return false;
    if (gallery._pgReveal) gallery._pgReveal(card);
    openLightbox(card);
    return true;
  };

  if (!document.querySelector('[data-detail]')) {
    const itemParam = new URLSearchParams(window.location.search).get('item');
    if (itemParam) {
      window.setTimeout(function () {
        window.blancOpenProduct(galleries[0].dataset.pgCat, itemParam);
      }, 60);
    }
  }
})();
