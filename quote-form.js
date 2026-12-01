const quoteForm = document.getElementById("quoteForm");
if (quoteForm) {
  const requiredFields = ["nome", "instituicao", "email", "telefone", "interesse", "mensagem"];

  function validateField(field) {
    const error = document.getElementById("erro-" + field.id);
    let valid = field.checkValidity() && field.value.trim().length > 0;
    if (valid && field.type === "email") valid = /.+@.+\..+/.test(field.value.trim());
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

  const catalogoParam = new URLSearchParams(window.location.search).get("catalogo");
  if (catalogoParam) {
    const interesseField = document.getElementById("interesse");
    const opt = Array.from(interesseField.options).find(function (o) { return o.text.indexOf("Catálogo específico") === 0; });
    if (opt) interesseField.value = opt.value || opt.text;
    const msgField = document.getElementById("mensagem");
    if (msgField && !msgField.value) msgField.value = "Tenho interesse no catálogo: " + catalogoParam + "\n\n";
    const card = document.querySelector(".form-card > p");
    if (card && !document.getElementById("catalogoHint")) {
      const hint = document.createElement("p");
      hint.id = "catalogoHint";
      hint.style.cssText = "background:#FFF7EC;border:1px solid #F5D9A8;border-radius:10px;padding:.7rem .9rem;font-size:.84rem;color:#7A4A12;margin:0 0 1.1rem";
      hint.textContent = "Você está solicitando o catálogo: " + catalogoParam;
      card.after(hint);
    }
  }

  const submitButton = quoteForm.querySelector('button[type="submit"]');

  function escHtml(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .split("\n").join("<br />");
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
      doc.setFillColor(18, 26, 46);
      doc.rect(0, 0, 210, 34, "F");
      doc.setTextColor(255, 255, 255);
      doc.setFont("helvetica", "bold");
      doc.setFontSize(16);
      doc.text("PEDIDO DE ORCAMENTO", 14, 15);
      doc.setFont("helvetica", "normal");
      doc.setFontSize(11);
      doc.text("Blanc'IE - Inovacoes Educacionais", 14, 23);
      doc.setFontSize(9);
      doc.setTextColor(200, 205, 220);
      doc.text("Gerado pelo site em " + new Date().toLocaleString("pt-BR"), 14, 29);
      doc.setTextColor(30, 30, 30);
      doc.setFontSize(11);
      let y = 46;
      const rows = [
        ["Nome", data.nome],
        ["Instituicao", data.instituicao],
        ["E-mail", data.email],
        ["Telefone", data.telefone],
        ["O que voce precisa", data.interesse]
      ];
      if (data.catalogo) rows.push(["Catalogo", data.catalogo]);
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
      ["Instituicao", data.instituicao],
      ["E-mail", data.email],
      ["Telefone", data.telefone],
      ["O que voce precisa", data.interesse]
    ];
    if (data.catalogo) rows.push(["Catalogo", data.catalogo]);
    rows.push(["Sobre o projeto", data.mensagem]);
    w.document.write("<html><head><title>Pedido de Orcamento - Blanc'IE</title></head><body style=\"font-family:Arial,sans-serif;padding:32px\"><h1>Pedido de Orcamento - Blanc'IE</h1><p>Gerado em " + escHtml(new Date().toLocaleString("pt-BR")) + "</p><hr />" + rows.map(function (r) { return "<p><strong>" + escHtml(r[0]) + ":</strong><br />" + escHtml(r[1]) + "</p>"; }).join("") + "</body></html>");
    w.document.close();
    w.focus();
    w.print();
  }

  quoteForm.addEventListener("submit", function (e) {
    e.preventDefault();
    const valid = requiredFields.map(function (id) { return validateField(document.getElementById(id)); }).every(Boolean);
    if (!valid) return;

    const data = {
      nome: document.getElementById("nome").value.trim(),
      instituicao: document.getElementById("instituicao").value.trim(),
      email: document.getElementById("email").value.trim(),
      telefone: document.getElementById("telefone").value.trim(),
      interesse: document.getElementById("interesse").value,
      mensagem: document.getElementById("mensagem").value.trim(),
      catalogo: catalogoParam || ""
    };

    const lines = [
      "*PEDIDO DE ORCAMENTO - BLANC'IE*",
      "",
      "*Nome:* " + data.nome,
      "*Instituicao:* " + data.instituicao,
      "*E-mail:* " + data.email,
      "*Telefone:* " + data.telefone,
      "*O que voce precisa:* " + data.interesse
    ];
    if (data.catalogo) lines.push("*Catalogo:* " + data.catalogo);
    lines.push("", "*Sobre o projeto:*", data.mensagem, "", "Enviado pelo site Blanc'IE");
    const waUrl = "https://wa.me/5541999347879?text=" + encodeURIComponent(lines.join("\n"));

    try {
      fetch("https://yxylsiihvdcujdlsoufc.supabase.co/rest/v1/orcamentos", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "apikey": window.ENV_SUPABASE_ANON_KEY,
          "Authorization": "Bearer " + window.ENV_SUPABASE_ANON_KEY,
          "Prefer": "return=minimal"
        },
        body: JSON.stringify({
          nome: data.nome,
          instituicao: data.instituicao,
          email: data.email,
          telefone: data.telefone,
          interesse: data.interesse,
          mensagem: data.mensagem,
          catalogo: data.catalogo || null
        })
      }).catch(function () {});
    } catch (error) {}

    submitButton.disabled = true;
    submitButton.innerHTML = "Gerando PDF...";
    if (!downloadPdf(data)) fallbackPrint(data);
    window.open(waUrl, "_blank", "noopener");
    quoteForm.style.display = "none";
    const success = document.getElementById("formSuccess");
    success.innerHTML = "<strong>Pedido enviado com sucesso!</strong><br />O PDF do seu pedido foi baixado. Nossa equipe retornara em breve.<br /><button class=\"btn btn-outline\" type=\"button\" id=\"pdfAgain\" style=\"margin-top:.9rem\">Baixar PDF novamente</button>";
    success.classList.add("show");
    document.getElementById("pdfAgain").addEventListener("click", function () { downloadPdf(data); });
  });
}
