import asyncio
import random
import os
from playwright.async_api import async_playwright

# Configuración
BASE_URL = "https://www.website.com/files?page="
OUTPUT_DIR = r"C:\ruta"
START_PAGE = 0
END_PAGE = 6633

async def extract_item_list(page):
    """Extrae el contenido de <div class='item-list'>"""
    try:
        element = await page.query_selector('div.item-list')
        if element:
            return await element.inner_html()
    except Exception as e:
        print(f"  Error extrayendo: {e}")
    return None

async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"Iniciando scraping de {END_PAGE - START_PAGE + 1} páginas...")
    print(f"Guardando en: {OUTPUT_DIR}\n")

    successful = 0
    failed = 0

    async with async_playwright() as p:
        # Lanzar navegador con opciones para parecer más humano
        browser = await p.chromium.launch(
            headless=False,  # Mostrar navegador (cambiar a True para ocultar)
        )

        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )

        page = await context.new_page()

        for page_num in range(START_PAGE, END_PAGE + 1):
            url = f"{BASE_URL}{page_num}"
            print(f"[{page_num}/{END_PAGE}] Descargando página {page_num}...", end=" ")

            try:
                # Navegar a la página
                await page.goto(url, wait_until='networkidle', timeout=60000)

                # Esperar a que cargue el contenido
                await page.wait_for_selector('div.item-list', timeout=30000)

                # Extraer contenido
                content = await extract_item_list(page)

                if content:
                    # Envolver en div.item-list para mantener estructura
                    full_content = f'<div class="item-list">\n{content}\n</div>'

                    filename = os.path.join(OUTPUT_DIR, f"page_{page_num:04d}.html")
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(full_content)
                    print(f"OK -> page_{page_num:04d}.html")
                    successful += 1
                else:
                    print("[!] No se encontró item-list")
                    failed += 1

            except Exception as e:
                print(f"[ERROR] {e}")
                failed += 1

                # Si hay muchos errores seguidos, pausar más tiempo
                if failed > 3:
                    print("  Pausando 10 segundos por errores consecutivos...")
                    await asyncio.sleep(10)

            # Pausa aleatoria entre requests (2-4 segundos)
            delay = random.uniform(2, 4)
            await asyncio.sleep(delay)

        await browser.close()

    print(f"\n{'='*50}")
    print(f"Completado: {successful} exitosas, {failed} fallidas")

if __name__ == "__main__":
    asyncio.run(main())
