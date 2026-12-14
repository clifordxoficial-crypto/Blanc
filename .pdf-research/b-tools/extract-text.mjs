import fs from 'node:fs';
import * as pdfjs from 'pdfjs-dist/legacy/build/pdf.mjs';

const pdfPath = process.argv[2];
const outPath = process.argv[3];
const data = new Uint8Array(fs.readFileSync(pdfPath));
const doc = await pdfjs.getDocument({ data, useSystemFonts: true, isEvalSupported: false }).promise;
const out = [];
for (let p = 1; p <= doc.numPages; p++) {
  const page = await doc.getPage(p);
  const tc = await page.getTextContent();
  const items = tc.items
    .map((i) => ({ t: i.str, x: Math.round(i.transform[4]), y: Math.round(i.transform[5]), h: Math.round((i.height || 0) * 10) / 10 }))
    .filter((i) => i.t.trim());
  out.push({ page: p, items });
}
fs.writeFileSync(outPath, JSON.stringify(out, null, 1));
console.log('pages', out.length);
