import fs from 'node:fs';
import path from 'node:path';
import * as pdfjs from 'pdfjs-dist/legacy/build/pdf.mjs';

const root = '/opt/dgvibe-data/projects/site-como-catalogo-kam9';
const files = process.argv.slice(2);
for (const name of files) {
  const data = new Uint8Array(fs.readFileSync(path.join(root, name)));
  const doc = await pdfjs.getDocument({ data, useSystemFonts: true, isEvalSupported: false }).promise;
  const out = [];
  for (let p = 1; p <= doc.numPages; p++) {
    const page = await doc.getPage(p);
    const tc = await page.getTextContent({ normalizeWhitespace: true });
    const lines = [];
    let lastY = null;
    let buf = '';
    for (const it of tc.items) {
      if (!('str' in it) || !it.str.trim()) continue;
      const y = Math.round(it.transform[5]);
      if (lastY !== null && Math.abs(y - lastY) > 3) {
        if (buf.trim()) lines.push(buf.trim());
        buf = '';
      }
      buf += it.str;
      lastY = y;
    }
    if (buf.trim()) lines.push(buf.trim());
    out.push(`===== PAGE ${p} =====\n${lines.join('\n')}`);
  }
  const dest = path.join(root, '.pdf-research', name.replace(/\.pdf$/i, '') + '.txt');
  fs.writeFileSync(dest, out.join('\n\n'));
  console.log(name, 'pages:', doc.numPages, '->', path.basename(dest));
}
