import asyncio
from playwright.async_api import async_playwright

# CONFIGURACIÓN
URL_DESTINO = "https://"
NUMERO_DE_VENTANAS = 10

# ✅ PROXIES SIN AUTENTICACIÓN (después de autorizar tu IP)
PROXIES = [
    "http://142.111.48.253:7030",
    "http://23.95.150.145:6114",
    "http://198.23.239.134:6540",
    "http://107.172.163.27:6543",
    "http://198.105.121.200:6462",
    "http://64.137.96.74:6641",
    "http://84.247.60.125:6095",
    "http://216.10.27.159:6837",
    "http://23.26.71.145:5628",
    "http://23.27.208.120:5830",
]

async def ejecutar_instancia(pw, url, proxy_url, id_ventana):
    try:
        browser = await pw.chromium.launch(headless=False)
        
        context = await browser.new_context(
            proxy={"server": proxy_url},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            viewport={"width": 1920, "height": 1080},
            locale="es-AR"
        )

        page = await context.new_page()

        ip_proxy = proxy_url.split('//')[1].split(':')[0]
        print(f"✅ Ventana {id_ventana}: Navegando con IP {ip_proxy}...")
        
        await page.goto(url, wait_until="domcontentloaded", timeout=60000)
        
        print(f"✅ Ventana {id_ventana}: Página cargada correctamente")
        
        await asyncio.sleep(30)
        
    except Exception as e:
        print(f"❌ Error en ventana {id_ventana}: {e}")
    finally:
        await browser.close()
        print(f"🔒 Ventana {id_ventana}: Cerrada")

async def main():
    print("🚀 Iniciando navegación con múltiples IPs...")
    print(f"📊 Total de ventanas: {NUMERO_DE_VENTANAS}")
    print(f"🌐 URL destino: {URL_DESTINO}\n")
    
    async with async_playwright() as pw:
        tareas = []
        for i in range(NUMERO_DE_VENTANAS):
            proxy_actual = PROXIES[i % len(PROXIES)]
            tarea = ejecutar_instancia(pw, URL_DESTINO, proxy_actual, i + 1)
            tareas.append(tarea)
        
        await asyncio.gather(*tareas)
        
    print("\n✅ ¡Todas las ventanas completadas!")

if __name__ == "__main__":
    asyncio.run(main())