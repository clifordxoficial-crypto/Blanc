(function () {
  const form = document.getElementById('quickQuoteForm');
  if (!form) return;
  const status = document.getElementById('qqStatus');
  const success = document.getElementById('quickQuoteSuccess');
  const submitButton = form.querySelector('button[type="submit"]');
  const WHATSAPP_NUMBER = '5541999347879';
  const QUOTE_LIST_KEY = 'blancQuoteList';

  const fields = ['qq-nome', 'qq-instituicao', 'qq-email', 'qq-interesse', 'qq-mensagem'];

  function readList() {
    try {
      if (window.blancQuoteList && typeof window.blancQuoteList.all === 'function') return window.blancQuoteList.all();
      const raw = JSON.parse(window.localStorage.getItem(QUOTE_LIST_KEY) || '[]');
      return Array.isArray(raw) ? raw.filter(function (it) { return it && it.n; }) : [];
    } catch (err) { return []; }
  }

  function clearList() {
    try {
      if (window.blancQuoteList && typeof window.blancQuoteList.clear === 'function') { window.blancQuoteList.clear(); return; }
      window.localStorage.removeItem(QUOTE_LIST_KEY);
    } catch (err) {}
  }

  function listHintEl() {
    let el = document.getElementById('qqListHint');
    if (el) return el;
    const sub = document.querySelector('.quick-quote__card > p');
    if (!sub) return null;
    el = document.createElement('div');
    el.id = 'qqListHint';
    el.className = 'ql-inline-hint';
    el.hidden = true;
    const text = document.createElement('span');
    text.id = 'qqListHintText';
    el.appendChild(text);
    const view = document.createElement('button');
    view.type = 'button';
    view.className = 'ql-linkbtn';
    view.textContent = 'Ver lista';
    view.addEventListener('click', function () {
      if (window.blancQuoteList) window.blancQuoteList.open();
    });
    el.appendChild(view);
    sub.after(el);
    return el;
  }

  function updateListHint() {
    const list = readList();
    const el = listHintEl();
    if (!el) return;
    if (!list.length) { el.hidden = true; return; }
    el.hidden = false;
    const text = el.querySelector('#qqListHintText');
    if (text) {
      text.textContent = 'Sua lista de orçamento tem ' + list.length +
        (list.length === 1 ? ' item selecionado' : ' itens selecionados') +
        '. Todos serão incluídos neste pedido.';
    }
    const interest = document.getElementById('qq-interesse');
    if (interest && !interest.value) {
      const opt = Array.from(interest.options).find(function (o) { return o.text.indexOf('Projeto completo') === 0; });
      if (opt) interest.value = opt.value || opt.text;
    }
  }

  updateListHint();
  document.addEventListener('blanc-quote-change', updateListHint);

  function validate() {
    let firstInvalid = null;
    fields.forEach(function (id) {
      const el = document.getElementById(id);
      if (!el) return;
      let ok = el.value.trim().length > 0;
      if (ok && el.type === 'email') ok = /.+@.+\..+/.test(el.value.trim());
      el.setAttribute('aria-invalid', String(!ok));
      if (!ok && !firstInvalid) firstInvalid = el;
    });
    if (firstInvalid) {
      if (status) status.textContent = 'Confira os campos obrigatórios para continuar.';
      firstInvalid.focus();
      return false;
    }
    if (status) status.textContent = '';
    return true;
  }

  function saveLead(data) {
    try {
      const base = window.ENV_SUPABASE_URL;
      const key = window.ENV_SUPABASE_ANON_KEY;
      if (!base || !key || !window.fetch) return Promise.resolve(false);
      return fetch(base + '/rest/v1/orcamentos', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'apikey': key,
          'Authorization': 'Bearer ' + key,
          'Prefer': 'return=minimal'
        },
        body: JSON.stringify({
          nome: data.nome,
          instituicao: data.instituicao,
          email: data.email,
          telefone: data.telefone || null,
          interesse: data.interesse,
          mensagem: data.mensagem
        })
      }).then(function (response) { return response.ok; }).catch(function () { return false; });
    } catch (err) { return Promise.resolve(false); }
  }

  fields.forEach(function (id) {
    const el = document.getElementById(id);
    if (!el) return;
    el.addEventListener('input', function () {
      if (el.getAttribute('aria-invalid') === 'true') el.setAttribute('aria-invalid', 'false');
    });
  });

  form.addEventListener('submit', async function (event) {
    event.preventDefault();
    if (!validate()) return;
    const data = {
      nome: document.getElementById('qq-nome').value.trim(),
      instituicao: document.getElementById('qq-instituicao').value.trim(),
      email: document.getElementById('qq-email').value.trim(),
      telefone: document.getElementById('qq-telefone') ? document.getElementById('qq-telefone').value.trim() : '',
      interesse: document.getElementById('qq-interesse').value,
      mensagem: document.getElementById('qq-mensagem').value.trim(),
      itens: readList()
    };
    const itemLines = data.itens.map(function (it, i) {
      return (i + 1) + '. ' + it.n + (it.t ? ' (' + it.t + ')' : '');
    });
    const mensagemCompleta = data.itens.length
      ? data.mensagem + '\n\nItens selecionados:\n' + itemLines.join('\n')
      : data.mensagem;
    const lines = [
      "*PEDIDO DE ORÇAMENTO - BLANC'IE*",
      '',
      '*Nome:* ' + data.nome,
      '*Instituição:* ' + data.instituicao,
      '*E-mail:* ' + data.email
    ];
    if (data.telefone) lines.push('*Telefone:* ' + data.telefone);
    lines.push('*O que precisa:* ' + data.interesse);
    if (data.itens.length) {
      lines.push('', '*Itens selecionados (' + data.itens.length + '):*');
      itemLines.forEach(function (line) { lines.push(line); });
    }
    lines.push('', '*Sobre o projeto:*', data.mensagem, '', "Enviado pelo site Blanc'IE");
    const waUrl = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));

    const savePromise = saveLead(Object.assign({}, data, { mensagem: mensagemCompleta }));
    if (submitButton) { submitButton.disabled = true; submitButton.textContent = 'Preparando...'; }

    const saved = await Promise.race([
      savePromise,
      new Promise(function (resolve) { setTimeout(function () { resolve(false); }, 3500); })
    ]);

    form.style.display = 'none';
    clearList();
    if (success) {
      success.innerHTML =
        '<p><strong>' + (saved ? 'Solicitação registrada!' : 'Seu pedido está pronto!') + '</strong><br />' +
        (saved
          ? 'Obrigado pelo contato. Envie seu pedido pelo WhatsApp com a mensagem já pronta — nossa equipe responde em seguida.'
          : 'Envie seu pedido pelo WhatsApp com a mensagem já pronta — nossa equipe responde em seguida.') + '</p>' +
        '<a class="btn btn-primary" id="qqSendWa" href="' + waUrl.replace(/&/g, '&amp;').replace(/"/g, '&quot;') + '" target="_blank" rel="noopener">Enviar pelo WhatsApp</a>';
      success.classList.add('show');
      success.scrollIntoView({ behavior: 'smooth', block: 'center' });
      const sendLink = document.getElementById('qqSendWa');
      if (sendLink) sendLink.focus({ preventScroll: true });
    }
  });
})();
