import fs from 'node:fs';
import path from 'node:path';
import * as pdfjs from 'pdfjs-dist/legacy/build/pdf.mjs';

const pdfPath = process.argv[2];
const outDir = process.argv[3];
fs.mkdirSync(outDir, { recursive: true });
const data = new Uint8Array(fs.readFileSync(pdfPath));
const doc = await pdfjs.getDocument({ data, useSystemFonts: true, isEvalSupported: false }).promise;
const OPS = pdfjs.OPS;

const startPage = Number(process.argv[4] || 1);
const endPage = Number(process.argv[5] || doc.numPages);
for (let p = startPage; p <= Math.min(endPage, doc.numPages); p++) {
  const page = await doc.getPage(p);
  const opList = await page.getOperatorList();
  const ids = new Set();
  for (let i = 0; i < opList.fnArray.length; i++) {
    if (opList.fnArray[i] === OPS.paintImageXObject) ids.add(opList.argsArray[i][0]);
  }
  let n = 0;
  for (const id of ids) {
    const img = await new Promise((resolve) => {
      const timer = setTimeout(() => resolve(null), 4000);
      try { page.objs.get(id, (value) => { clearTimeout(timer); resolve(value); }); }
      catch { clearTimeout(timer); resolve(null); }
    });
    if (!img || !img.data || !img.width || !img.height) continue;
    const { width, height, kind, data: d } = img;
    const base = path.join(outDir, `p${p}-${n}-${width}x${height}-k${kind}`);
    if (kind === 2) {
      fs.writeFileSync(base + '.ppm', Buffer.concat([Buffer.from(`P6\n${width} ${height}\n255\n`), Buffer.from(d)]));
    } else if (kind === 1) {
      fs.writeFileSync(base + '.pgm', Buffer.concat([Buffer.from(`P5\n${width} ${height}\n255\n`), Buffer.from(d)]));
    } else if (kind === 3) {
      fs.writeFileSync(base + '.rgba', Buffer.from(d));
    }
    console.log('page', p, id, width + 'x' + height, 'kind', kind);
    n++;
  }
}
