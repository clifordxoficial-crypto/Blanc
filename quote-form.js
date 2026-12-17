const quoteForm = document.getElementById("quoteForm");
if (quoteForm) {
  const requiredFields = ["nome", "instituicao", "cnpj", "email", "telefone", "interesse", "mensagem"];
  const WHATSAPP_NUMBER = "5541999347879";
  const QUOTE_LIST_KEY = "blancQuoteList";

  function readQuoteList() {
    try {
      if (window.blancQuoteList && typeof window.blancQuoteList.all === "function") return window.blancQuoteList.all();
      const raw = JSON.parse(window.localStorage.getItem(QUOTE_LIST_KEY) || "[]");
      return Array.isArray(raw) ? raw.filter(function (it) { return it && it.n; }) : [];
    } catch (err) { return []; }
  }

  function clearQuoteList() {
    try {
      if (window.blancQuoteList && typeof window.blancQuoteList.clear === "function") { window.blancQuoteList.clear(); return; }
      window.localStorage.removeItem(QUOTE_LIST_KEY);
    } catch (err) {}
  }

  function validarCNPJ(value) {
    const digits = String(value).replace(/\D/g, "");
    if (digits.length !== 14 || /^(\d)\1{13}$/.test(digits)) return false;
    let sum = 0, pos = 5;
    for (let i = 0; i < 12; i++) { sum += parseInt(digits[i], 10) * pos--; if (pos < 2) pos = 9; }
    if (parseInt(digits[12], 10) !== (sum % 11 < 2 ? 0 : 11 - (sum % 11))) return false;
    sum = 0; pos = 6;
    for (let i = 0; i < 13; i++) { sum += parseInt(digits[i], 10) * pos--; if (pos < 2) pos = 9; }
    return parseInt(digits[13], 10) === (sum % 11 < 2 ? 0 : 11 - (sum % 11));
  }

  function maskCNPJ(value) {
    const d = String(value).replace(/\D/g, "").slice(0, 14);
    let out = d.slice(0, 2);
    if (d.length > 2) out += "." + d.slice(2, 5);
    if (d.length > 5) out += "." + d.slice(5, 8);
    if (d.length > 8) out += "/" + d.slice(8, 12);
    if (d.length > 12) out += "-" + d.slice(12);
    return out;
  }

  function validateField(field) {
    const error = document.getElementById("erro-" + field.id);
    let valid = field.checkValidity() && field.value.trim().length > 0;
    if (valid && field.type === "email") valid = /.+@.+\..+/.test(field.value.trim());
    if (valid && field.id === "cnpj") valid = validarCNPJ(field.value);
    field.setAttribute("aria-invalid", String(!valid));
    if (error) error.classList.toggle("show", !valid);
    return valid;
  }

  requiredFields.forEach(function (id) {
    const field = document.getElementById(id);
    if (!field) return;
    field.addEventListener("blur", function () { validateField(field); });
    field.addEventListener("input", function () {
      if (field.getAttribute("aria-invalid") === "true") validateField(field);
    });
  });

  const cnpjField = document.getElementById("cnpj");
  if (cnpjField) {
    cnpjField.addEventListener("input", function () {
      const raw = cnpjField.value;
      const pos = cnpjField.selectionStart == null ? raw.length : cnpjField.selectionStart;
      const digitsBefore = raw.slice(0, pos).replace(/\D/g, "").length;
      const masked = maskCNPJ(raw);
      cnpjField.value = masked;
      let caret = 0, seen = 0;
      while (caret < masked.length && seen < digitsBefore) {
        if (/\d/.test(masked[caret])) seen += 1;
        caret += 1;
      }
      try { cnpjField.setSelectionRange(caret, caret); } catch (err) {}
      if (cnpjField.getAttribute("aria-invalid") === "true") validateField(cnpjField);
    });
  }

  const searchParams = new URLSearchParams(window.location.search);
  const catalogoParam = searchParams.get("catalogo");
  const itemParam = searchParams.get("item");
  if (catalogoParam || itemParam) {
    const interesseField = document.getElementById("interesse");
    if (interesseField) {
      const opt = Array.from(interesseField.options).find(function (o) { return o.text.indexOf("Catálogo específico") === 0; });
      if (opt) interesseField.value = opt.value || opt.text;
    }
    const msgField = document.getElementById("mensagem");
    if (msgField && !msgField.value) {
      let intro = "";
      if (itemParam) intro += "Tenho interesse no produto: " + itemParam + "\n";
      if (catalogoParam) intro += "Catálogo: " + catalogoParam + "\n";
      msgField.value = intro + "\n";
    }
    const card = document.querySelector(".form-card > p");
    if (card && !document.getElementById("catalogoHint")) {
      const hint = document.createElement("p");
      hint.id = "catalogoHint";
      hint.style.cssText = "background:#FFF7EC;border:1px solid #F5D9A8;border-radius:10px;padding:.7rem .9rem;font-size:.84rem;color:#7A4A12;margin:0 0 1.1rem";
      hint.textContent = itemParam
        ? "Você está solicitando informações sobre o produto: " + itemParam + (catalogoParam ? " — catálogo " + catalogoParam : "")
        : "Você está solicitando o catálogo: " + catalogoParam;
      card.after(hint);
    }
  }

  function listHintEl() {
    let el = document.getElementById("listHint");
    if (el) return el;
    const card = document.querySelector(".form-card > p");
    if (!card) return null;
    el = document.createElement("div");
    el.id = "listHint";
    el.className = "ql-inline-hint";
    el.hidden = true;
    const text = document.createElement("span");
    text.id = "listHintText";
    el.appendChild(text);
    const view = document.createElement("button");
    view.type = "button";
    view.className = "ql-linkbtn";
    view.textContent = "Ver lista";
    view.addEventListener("click", function () {
      if (window.blancQuoteList) window.blancQuoteList.open();
    });
    el.appendChild(view);
    const anchor = document.getElementById("catalogoHint");
    if (anchor) anchor.after(el); else card.after(el);
    return el;
  }

  function prefillListInterest() {
    if (catalogoParam || itemParam) return;
    if (!readQuoteList().length) return;
    const field = document.getElementById("interesse");
    if (!field || field.value) return;
    const opt = Array.from(field.options).find(function (o) { return o.text.indexOf("Projeto completo") === 0; });
    if (opt) field.value = opt.value || opt.text;
  }

  function updateListHint() {
    const list = readQuoteList();
    const el = listHintEl();
    if (!el) return;
    if (!list.length) { el.hidden = true; return; }
    el.hidden = false;
    const text = el.querySelector("#listHintText");
    if (text) {
      text.textContent = "Sua lista de orçamento tem " + list.length +
        (list.length === 1 ? " item selecionado" : " itens selecionados") +
        ". Todos serão incluídos neste pedido.";
    }
  }

  prefillListInterest();
  updateListHint();
  document.addEventListener("blanc-quote-change", function () {
    prefillListInterest();
    updateListHint();
  });

  const submitButton = quoteForm.querySelector('button[type="submit"]');

  function escHtml(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .split("\n").join("<br />");
  }

  function escAttr(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/"/g, "&quot;")
      .replace(/</g, "&lt;");
  }

  function latin(value) {
    return String(value == null ? "" : value)
      .replace(/[—–]/g, "-")
      .replace(/[‘’]/g, "'")
      .replace(/[“”]/g, '"')
      .replace(/[•]/g, "-");
  }

  function downloadPdf(data) {
    try {
      if (!window.jspdf || !window.jspdf.jsPDF) return false;
      const doc = new window.jspdf.jsPDF({ unit: "mm", format: "a4" });
      doc.setFillColor(0, 0, 0);
      doc.rect(0, 0, 210, 34, "F");
      doc.setTextColor(255, 255, 255);
      doc.setFont("helvetica", "bold");
      doc.setFontSize(16);
      doc.text("PEDIDO DE ORÇAMENTO", 14, 15);
      doc.setFont("helvetica", "normal");
      doc.setFontSize(11);
      doc.text(latin("Blanc'IE — Inovações Educacionais"), 14, 23);
      doc.setFontSize(9);
      doc.setTextColor(210, 210, 210);
      doc.text("Gerado pelo site em " + new Date().toLocaleString("pt-BR"), 14, 29);
      doc.setTextColor(30, 30, 30);
      doc.setFontSize(11);
      let y = 46;
      const rows = [
        ["Nome", data.nome],
        ["Instituição", data.instituicao],
        ["CNPJ", data.cnpj],
        ["E-mail", data.email],
        ["Telefone", data.telefone],
        ["O que você precisa", data.interesse]
      ];
      if (data.catalogo) rows.push(["Catálogo", data.catalogo]);
      if (data.item) rows.push(["Item de interesse", data.item]);
      if (data.itens && data.itens.length) {
        rows.push(["Itens selecionados (" + data.itens.length + ")", data.itens.map(function (it, i) {
          return (i + 1) + ". " + it.n + (it.t ? " - " + it.t : "");
        }).join("\n")]);
      }
      rows.push(["Sobre o projeto", data.mensagem]);
      rows.forEach(function (row) {
        doc.setFont("helvetica", "bold");
        doc.text(latin(row[0]), 14, y);
        doc.setFont("helvetica", "normal");
        const wrapped = doc.splitTextToSize(latin(row[1] || "-"), 182);
        doc.text(wrapped, 14, y + 6);
        y = y + 6 + wrapped.length * 6 + 4;
      });
      doc.setFontSize(9);
      doc.setTextColor(120, 120, 120);
      doc.text("Este pedido foi gerado pelo site da Blanc'IE.", 14, 285);
      doc.save("pedido-blanc-ie.pdf");
      return true;
    } catch (err) { return false; }
  }

  function fallbackPrint(data) {
    const w = window.open("", "_blank");
    if (!w) return;
    const rows = [
      ["Nome", data.nome],
      ["Instituição", data.instituicao],
      ["CNPJ", data.cnpj],
      ["E-mail", data.email],
      ["Telefone", data.telefone],
      ["O que você precisa", data.interesse]
    ];
    if (data.catalogo) rows.push(["Catálogo", data.catalogo]);
    if (data.item) rows.push(["Item de interesse", data.item]);
    if (data.itens && data.itens.length) {
      rows.push(["Itens selecionados (" + data.itens.length + ")", data.itens.map(function (it, i) {
        return (i + 1) + ". " + it.n + (it.t ? " - " + it.t : "");
      }).join("\n")]);
    }
    rows.push(["Sobre o projeto", data.mensagem]);
    w.document.write("<html><head><title>Pedido de Orçamento - Blanc'IE</title></head><body style=\"font-family:Arial,sans-serif;padding:32px\"><h1>Pedido de Orçamento — Blanc'IE</h1><p>Gerado em " + escHtml(new Date().toLocaleString("pt-BR")) + "</p><hr />" + rows.map(function (r) { return "<p><strong>" + escHtml(r[0]) + ":</strong><br />" + escHtml(r[1]) + "</p>"; }).join("") + "</body></html>");
    w.document.close();
    w.focus();
    w.print();
  }

  function saveLead(data) {
    try {
      const key = window.ENV_SUPABASE_ANON_KEY;
      if (!key || !window.fetch) return Promise.resolve(false);
      return fetch("https://yxylsiihvdcujdlsoufc.supabase.co/rest/v1/orcamentos", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "apikey": key,
          "Authorization": "Bearer " + key,
          "Prefer": "return=minimal"
        },
        body: JSON.stringify({
          nome: data.nome,
          instituicao: data.instituicao,
          cnpj: data.cnpj,
          email: data.email,
          telefone: data.telefone,
          interesse: data.interesse,
          mensagem: data.mensagem,
          catalogo: data.catalogo || null
        })
      }).then(function (response) { return response.ok; }).catch(function () { return false; });
    } catch (error) { return Promise.resolve(false); }
  }

  quoteForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const valid = requiredFields.map(function (id) { return validateField(document.getElementById(id)); }).every(Boolean);
    if (!valid) return;

    const data = {
      nome: document.getElementById("nome").value.trim(),
      instituicao: document.getElementById("instituicao").value.trim(),
      cnpj: document.getElementById("cnpj").value.trim(),
      email: document.getElementById("email").value.trim(),
      telefone: document.getElementById("telefone").value.trim(),
      interesse: document.getElementById("interesse").value,
      mensagem: document.getElementById("mensagem").value.trim(),
      catalogo: catalogoParam || "",
      item: itemParam || "",
      itens: readQuoteList()
    };

    const itemLines = data.itens.map(function (it, i) {
      return (i + 1) + ". " + it.n + (it.t ? " (" + it.t + ")" : "");
    });
    const mensagemCompleta = data.itens.length
      ? data.mensagem + "\n\nItens selecionados:\n" + itemLines.join("\n")
      : data.mensagem;

    const lines = [
      "*PEDIDO DE ORÇAMENTO - BLANC'IE*",
      "",
      "*Nome:* " + data.nome,
      "*Instituição:* " + data.instituicao,
      "*CNPJ:* " + data.cnpj,
      "*E-mail:* " + data.email,
      "*Telefone:* " + data.telefone,
      "*O que você precisa:* " + data.interesse
    ];
    if (data.catalogo) lines.push("*Catálogo:* " + data.catalogo);
    if (data.item) lines.push("*Item de interesse:* " + data.item);
    if (data.itens.length) {
      lines.push("", "*Itens selecionados (" + data.itens.length + "):*");
      itemLines.forEach(function (line) { lines.push(line); });
    }
    lines.push("", "*Sobre o projeto:*", data.mensagem, "", "Enviado pelo site Blanc'IE");
    const waUrl = "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));

    const savePromise = saveLead(Object.assign({}, data, { mensagem: mensagemCompleta }));

    submitButton.disabled = true;
    submitButton.innerHTML = "Preparando pedido...";
    if (!downloadPdf(data)) fallbackPrint(data);

    const saved = await Promise.race([
      savePromise,
      new Promise(function (resolve) { setTimeout(function () { resolve(false); }, 4000); })
    ]);

    quoteForm.style.display = "none";
    clearQuoteList();
    const success = document.getElementById("formSuccess");
    const message = saved
      ? "<strong>Solicitação registrada com sucesso!</strong><br />Baixe o PDF do seu pedido e envie pelo WhatsApp com a mensagem pronta para agilizar o atendimento. Nossa equipe retornará em breve."
      : "<strong>Seu pedido está pronto!</strong><br />Baixe o PDF do seu pedido e envie pelo WhatsApp para concluir o envio. Nossa equipe retornará em breve.";
    success.innerHTML = message +
      '<div style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.9rem">' +
      '<a class="btn btn-primary" id="waSend" href="' + escAttr(waUrl) + '" target="_blank" rel="noopener">Enviar pelo WhatsApp</a>' +
      '<button class="btn btn-outline" type="button" id="pdfAgain">Baixar PDF novamente</button>' +
      '</div>';
    success.classList.add("show");
    const sendLink = document.getElementById("waSend");
    if (sendLink) sendLink.focus({ preventScroll: true });
    document.getElementById("pdfAgain").addEventListener("click", function () {
      if (!downloadPdf(data)) fallbackPrint(data);
    });
  });
}
