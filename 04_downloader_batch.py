"""
Script para descargar PDFs desde multiples archivos TXT con links
Procesa todos los .txt de un directorio
"""

import os
import time
import requests
from urllib.parse import unquote
from pathlib import Path

LINKS_DIR = r"C:\contenido\links"
DOWNLOAD_DIR = r"C:\contenido\descarga"
PROGRESS_FILE = os.path.join(LINKS_DIR, "done.txt")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Cargar ya descargados
done = set()
if os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, 'r') as f:
        done = set(line.strip() for line in f)

print(f"Ya descargados: {len(done)}")

# Sesión con cookie de verificación de edad
session = requests.Session()
session.headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8,application/pdf',
    'Accept-Language': 'en-US,en;q=0.9',
}
session.cookies.set('justiceGovAgeVerified', 'true', domain='www.justice.gov', path='/')

# Buscar todos los archivos TXT con links
txt_files = sorted(Path(LINKS_DIR).glob('*.txt'))
# Excluir el archivo de progreso
txt_files = [f for f in txt_files if f.name != 'done.txt']

print(f"Archivos TXT encontrados: {len(txt_files)}")

# Recopilar todos los links de todos los archivos
all_links = []
for txt_file in txt_files:
    with open(txt_file, 'r') as f:
        links = [line.strip() for line in f if line.strip()]
        all_links.extend(links)

# Eliminar duplicados manteniendo orden
seen = set()
unique_links = []
for link in all_links:
    if link not in seen:
        seen.add(link)
        unique_links.append(link)

total = len(unique_links)
print(f"Links totales: {len(all_links)}")
print(f"Links unicos: {total}")
print(f"Pendientes: {total - len(done.intersection(unique_links))}")
print("-" * 50)

ok = 0
fail = 0
skipped = 0
counter = len(done)

for i, url in enumerate(unique_links, 1):
    if url in done:
        skipped += 1
        continue

    counter += 1
    path = unquote(url.split('/')[-1])
    name = ''.join(c if c.isalnum() or c in '.-_' else '_' for c in path)
    filename = f"{counter:05d}_{name}"
    if not filename.endswith('.pdf'):
        filename += '.pdf'

    filepath = os.path.join(DOWNLOAD_DIR, filename)

    try:
        print(f"[{i}/{total}] {name}...", end=' ', flush=True)

        resp = session.get(url, timeout=120, allow_redirects=True)
        resp.raise_for_status()

        content_type = resp.headers.get('content-type', '')
        if 'html' in content_type.lower():
            print(f"ERROR: servidor devuelve HTML")
            fail += 1
            continue

        with open(filepath, 'wb') as f:
            f.write(resp.content)

        size = len(resp.content)
        print(f"OK ({size//1024} KB)")

        with open(PROGRESS_FILE, 'a') as f:
            f.write(url + '\n')

        ok += 1

    except Exception as e:
        print(f"ERROR: {e}")
        fail += 1

    time.sleep(1)

print("-" * 50)
print(f"Terminado: {ok} OK, {fail} errores, {skipped} omitidos")
