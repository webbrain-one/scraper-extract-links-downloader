"""
Script para extraer links HTTP/HTTPS de multiples archivos HTML
Procesa todos los archivos .html de un directorio
Genera un archivo .txt con links para cada HTML
"""

import re
import os
from pathlib import Path

def extract_links(input_file, output_file):
    """Extrae links de un archivo HTML y los guarda en un archivo TXT"""
    # Captura cualquier href (rutas relativas o absolutas)
    pattern = re.compile(r'href=["\']([^"\']+)["\']', re.IGNORECASE)

    links_found = []

    try:
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                matches = pattern.findall(line)
                for link in matches:
                    clean_link = link.strip()
                    clean_link = re.sub(r'[<>"\'].*$', '', clean_link)
                    if clean_link:
                        links_found.append(clean_link)
    except Exception as e:
        print(f"  Error leyendo {input_file}: {e}")
        return 0

    # Eliminar duplicados manteniendo el orden
    seen = set()
    unique_links = []
    for link in links_found:
        if link not in seen:
            seen.add(link)
            unique_links.append(link)

    # Guardar los links
    with open(output_file, 'w', encoding='utf-8') as f:
        for link in unique_links:
            f.write(link + '\n')

    return len(unique_links)

def process_directory(input_dir, output_dir):
    """Procesa todos los archivos HTML de un directorio"""
    input_path = Path(input_dir)
    output_path = Path(output_dir)

    # Crear directorio de salida si no existe
    output_path.mkdir(parents=True, exist_ok=True)

    # Buscar todos los archivos HTML
    html_files = list(input_path.glob('*.html')) + list(input_path.glob('*.htm'))

    total_files = len(html_files)
    print(f"Archivos HTML encontrados: {total_files}")
    print(f"Directorio entrada: {input_dir}")
    print(f"Directorio salida: {output_dir}")
    print("-" * 50)

    processed = 0
    total_links = 0

    for html_file in html_files:
        # Crear nombre del archivo de salida (cambiar extension a .txt)
        output_file = output_path / (html_file.stem + '.txt')

        links_count = extract_links(html_file, output_file)
        total_links += links_count
        processed += 1

        # Mostrar progreso cada 100 archivos
        if processed % 100 == 0 or processed == total_files:
            print(f"Procesados: {processed}/{total_files} archivos...")

    print("-" * 50)
    print(f"Proceso completado!")
    print(f"Archivos procesados: {processed}")
    print(f"Total de links extraidos: {total_links}")

if __name__ == "__main__":
    input_dir = r"C:\contenido\html"
    output_dir = r"C:\contenido\links"

    process_directory(input_dir, output_dir)
