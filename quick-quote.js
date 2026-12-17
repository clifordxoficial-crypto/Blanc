(function () {
  const form = document.getElementById('quickQuoteForm');
  if (!form) return;
  const status = document.getElementById('qqStatus');
  const success = document.getElementById('quickQuoteSuccess');
  const submitButton = form.querySelector('button[type="submit"]');
  const WHATSAPP_NUMBER = '5541999347879';

  const fields = ['qq-nome', 'qq-instituicao', 'qq-email', 'qq-interesse', 'qq-mensagem'];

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
      mensagem: document.getElementById('qq-mensagem').value.trim()
    };
    const lines = [
      "*PEDIDO DE ORÇAMENTO - BLANC'IE*",
      '',
      '*Nome:* ' + data.nome,
      '*Instituição:* ' + data.instituicao,
      '*E-mail:* ' + data.email
    ];
    if (data.telefone) lines.push('*Telefone:* ' + data.telefone);
    lines.push('*O que precisa:* ' + data.interesse, '', '*Sobre o projeto:*', data.mensagem, '', "Enviado pelo site Blanc'IE");
    const waUrl = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));

    const savePromise = saveLead(data);
    if (submitButton) { submitButton.disabled = true; submitButton.textContent = 'Preparando...'; }

    const saved = await Promise.race([
      savePromise,
      new Promise(function (resolve) { setTimeout(function () { resolve(false); }, 3500); })
    ]);

    form.style.display = 'none';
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
