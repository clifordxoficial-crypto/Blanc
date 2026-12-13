"""Extract text from the Playgrounds PDF using each font's ToUnicode CMap.

gs txtwrite and pdftotext are unreliable here; the PDF is Type0/CID with
per-font CMaps, so we decode the content streams ourselves.

Usage: python3 -I .references/extract_pdf_text.py <page-index> [<page-index> ...]
Page index is 0-based over the /Type /Page objects in object order.
"""
import glob
import os
import re
import sys
import zlib

PDF = os.environ.get('CATALOG_PDF') or glob.glob(
    '/opt/dgvibe-data/projects/site-como-catalogo-kam9/*Playgrounds*.pdf')[0]
DATA = open(PDF, 'rb').read()

OBJS = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj(.*?)endobj', DATA, re.S):
    OBJS[int(m.group(1))] = m.group(2)


def stream(body):
    if body is None:
        return b''
    m = re.search(rb'stream\r?\n(.*?)\r?\nendstream', body, re.S)
    if not m:
        return b''
    try:
        return zlib.decompress(m.group(1))
    except Exception:
        return m.group(1)


def sub_dict(body, key):
    out = {}
    m = re.search(rb'/' + key.encode() + rb'\s*<<(.*?)>>', body, re.S)
    if not m:
        return out
    for mm in re.finditer(rb'/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R', m.group(1)):
        out[mm.group(1).decode()] = int(mm.group(2))
    return out


def uni(h):
    raw = bytes.fromhex(h)
    if len(raw) % 2:
        raw = b'\x00' + raw
    return raw.decode('utf-16-be', 'ignore')


def parse_cmap(d):
    s = d.decode('latin1')
    mp = {}
    for blk in re.findall(r'beginbfchar(.*?)endbfchar', s, re.S):
        for a, b in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            mp[int(a, 16)] = uni(b)
    for blk in re.findall(r'beginbfrange(.*?)endbfrange', s, re.S):
        for a, b, c in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi, st = int(a, 16), int(b, 16), int(c, 16)
            for i in range(lo, hi + 1):
                mp[i] = chr(st + i - lo)
    return mp


CMAPS = {}
for n, b in OBJS.items():
    d = stream(b)
    if d and b'begincmap' in d:
        CMAPS[n] = parse_cmap(d)

def page_order():
    root = None
    for n, b in OBJS.items():
        if re.search(rb'/Type\s*/Pages\b', b) and b'/Parent' not in b:
            root = n
            break
    out = []

    def walk(num):
        body = OBJS.get(num, b'')
        kids = re.search(rb'/Kids\s*\[(.*?)\]', body, re.S)
        if kids:
            for k in re.findall(rb'(\d+)\s+0\s+R', kids.group(1)):
                walk(int(k))
        elif re.search(rb'/Type\s*/Page\b', body):
            out.append(num)

    if root is not None:
        walk(root)
    if not out:
        out = [n for n, b in sorted(OBJS.items())
               if re.search(rb'/Type\s*/Page\b', b) and b'/Contents' in b]
    return out


PAGES = [(n, OBJS[n]) for n in page_order()
         if b'/Contents' in OBJS[n]]


def content_bytes(objnum):
    body = OBJS.get(objnum)
    if body is None:
        return b''
    if b'stream' in body:
        return stream(body)
    refs = re.findall(rb'(\d+)\s+0\s+R', body)
    if refs:
        return b''.join(content_bytes(int(r)) for r in refs)
    return b''


TOKEN = re.compile(
    rb'/(F\d+)\s+([\d.]+)\s+Tf'
    rb'|([-\d.]+)\s+([-\d.]+)\s+(?:Td|TD)'
    rb'|([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+Tm'
    rb'|<([0-9A-Fa-f]+)>\s*Tj'
    rb'|\[(.*?)\]\s*TJ'
    rb'|\(((?:\\.|[^)])*)\)\s*Tj', re.S)


def page_text(idx):
    _, body = PAGES[idx]
    fonts = sub_dict(body, 'Font')
    cs = content_bytes(int(re.search(rb'/Contents\s+(\d+)\s+0\s+R', body).group(1)))
    fontmap = {}
    for name, num in fonts.items():
        fb = OBJS.get(num, b'')
        mt = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', fb)
        fontmap['/' + name] = CMAPS.get(int(mt.group(1)), {}) if mt else {}

    def decode(hx):
        cm = fontmap.get(cur, {})
        return ''.join(cm.get(int(hx[i:i + 4], 16), '') for i in range(0, len(hx), 4))

    cur = None
    x = y = 0.0
    sx = sy = 0.0
    lines = []
    buf = []

    def flush():
        if buf:
            lines.append((round(sy, 1), round(sx, 1), ''.join(buf)))
            buf.clear()

    def start():
        # Coordinates belong to the text object that is about to be drawn,
        # not the one after it; capture them when the buffer opens.
        nonlocal sx, sy
        if not buf:
            sx, sy = x, y

    for t in TOKEN.findall(cs):
        if t[0]:
            cur = '/' + t[0].decode()
        elif t[2]:
            x += float(t[2])
            y += float(t[3])
            start()
        elif t[4]:
            flush()
            x, y = float(t[8]), float(t[9])
            start()
        elif t[10]:
            start()
            buf.append(decode(t[10].decode()))
        elif t[11] is not None:
            start()
            for hx in re.findall(rb'<([0-9A-Fa-f]+)>', t[11]):
                buf.append(decode(hx.decode()))
    flush()
    return [ln for ln in lines if ln[2].strip()]


if __name__ == '__main__':
    for idx in [int(a) for a in sys.argv[1:]] or range(len(PAGES)):
        print('==== page index', idx, 'obj', PAGES[idx][0])
        for yy, xx, s in page_text(idx):
            print('%8.1f %7.1f %r' % (yy, xx, s))
