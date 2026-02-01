"""
Script para agregar dominio a links relativos en archivos TXT
Modifica los archivos in-place
"""

import os
from pathlib import Path

DOMAIN = "https://www.website.com"

def add_domain_to_file(file_path):
    """Agrega el dominio a cada link en el archivo"""
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    modified_lines = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith('http'):
            line = DOMAIN + line
        modified_lines.append(line)

    with open(file_path, 'w', encoding='utf-8') as f:
        for line in modified_lines:
            if line:
                f.write(line + '\n')

    return len(modified_lines)

def process_directory(input_dir):
    """Procesa todos los archivos TXT del directorio"""
    input_path = Path(input_dir)
    txt_files = list(input_path.glob('*.txt'))

    print(f"Archivos TXT encontrados: {len(txt_files)}")
    print(f"Dominio a agregar: {DOMAIN}")
    print("-" * 50)

    total_links = 0
    for i, txt_file in enumerate(txt_files, 1):
        links = add_domain_to_file(txt_file)
        total_links += links
        if i % 100 == 0 or i == len(txt_files):
            print(f"Procesados: {i}/{len(txt_files)} archivos...")

    print("-" * 50)
    print(f"Proceso completado!")
    print(f"Archivos modificados: {len(txt_files)}")
    print(f"Links actualizados: {total_links}")

if __name__ == "__main__":
    input_dir = r"C:\contenido\links"
    process_directory(input_dir)
