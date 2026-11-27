import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDFS = {
    'interativo': 'Blanc_Catalogo_Interativo_2026.pdf.pdf',
    'completo': 'Cat_logo_Blanc_-_Completo_-_2026.pdf',
    'resumido': 'Cat_logo_Blanc_-_Resumido_-_2026.pdf',
    'mobiliario': 'Catalogo_Blanc_01_Mobiliario_Escolar.pdf',
    'ecoclean': 'Catalogo_Eco_Mobili_Blanc_sem_valores.pdf',
    'colibri': 'Catalogo-Colibri-Blanc.pdf',
    'playgrounds': 'Catalogo_Blanc_02_Playgrounds_e_Brinquedos.pdf',
    'sala-sensorial': 'Catalogo_Blanc_-_Sala_Multissensorial_2026..pdf',
    'real-touch': 'Catalogo_Blanc_06_Tecnologia_Interativa.pdf',
    'clifordx': 'Catalogo_Blanc_ClifordX.pdf',
    'ecostore': 'Catalogo_2027_-_EcoStore.pdf',
    'mozzer': 'Catalogo_Apoio_Pedagogico_Grupo_Mozzer__2_.pdf',
    'pisos': 'Catalogo_Blanc_Pisos_Modulares_2026.pdf',
    'robotica': 'Catalogo_Robotica_Modelix_-_Blanc.pdf',
}

catalogs = {}
for part in ('a', 'b', 'c'):
    source = ROOT / '.references' / ('catalog-' + part + '.json')
    if source.exists():
        catalogs.update(json.loads(source.read_text()))

output = ROOT / 'images' / 'catalogos' / 'paginas'
output.mkdir(parents=True, exist_ok=True)
rendered = skipped = 0

for key, info in catalogs.items():
    pdf = ROOT / PDFS[key]
    for entry in info.get('pages', []):
        page = int(entry['page'])
        target = output / (key + '-' + str(page) + '.webp')
        if target.exists():
            target.unlink()
        temp = ROOT / '.pdf-research' / ('render-' + key + '-' + str(page) + '.png')
        result = subprocess.run([
            'gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=png16m', '-r110',
            '-dFirstPage=' + str(page), '-dLastPage=' + str(page),
            '-sOutputFile=' + str(temp), str(pdf),
        ], capture_output=True)
        if result.returncode != 0 or not temp.exists() or temp.stat().st_size < 1000:
            print('skip', key, page, result.stderr.decode('utf-8', 'replace').strip()[:120])
            temp.unlink(missing_ok=True)
            skipped += 1
            continue
        subprocess.run([
            'convert', str(temp), '-resize', '360x509^', '-gravity', 'center',
            '-extent', '360x509', str(target),
        ], check=True)
        temp.unlink()
        rendered += 1

print('rendered', rendered, 'skipped', skipped)
