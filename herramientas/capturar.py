"""Capturas del sitio para revisarlo. Uso: python3 herramientas/capturar.py <carpeta> [ruta:ancho ...]   (Playwright)
Con --portada regenera img/portada-es.jpg y img/portada-en.jpg, la imagen al compartir."""
import functools, http.server, pathlib, sys, threading
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent

class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p): return super().translate_path(p.removeprefix("/juegos") or "/")
    def log_message(self, *a): pass

class S(http.server.ThreadingHTTPServer): request_queue_size = 128

def servir():
    s = S(("127.0.0.1", 0), functools.partial(H, directory=str(R)))
    threading.Thread(target=s.serve_forever, daemon=True).start(); return f"http://127.0.0.1:{s.server_port}/juegos/"

if __name__ == "__main__":
    base = servir()
    with sync_playwright() as p:
        b = p.chromium.launch()
        if sys.argv[1] == "--portada":
            for l, u in (("es", ""), ("en", "en/")):
                g = b.new_page(viewport={"width": 1200, "height": 630}, bypass_csp=True); g.goto(base + u, wait_until="networkidle"); g.wait_for_timeout(1300)
                g.add_style_tag(path=str(R / "herramientas/portada.css"))
                g.screenshot(path=str(R / f"img/portada-{l}.jpg"), type="jpeg", quality=82)
        else:
            d = pathlib.Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
            for par in sys.argv[2:] or [":1440", ":390"]:
                u, a = par.rsplit(":", 1); a = int(a)
                g = b.new_page(viewport={"width": a, "height": 900 if a > 760 else 844}); err = []
                g.on("console", lambda m: err.append(m.text) if m.type == "error" else None); g.on("requestfailed", lambda q: err.append(q.url))
                g.goto(base + u, wait_until="networkidle"); g.wait_for_timeout(1300)
                n = (u.strip("/").replace("/", "_") or "inicio") + f"-{a}"
                g.screenshot(path=str(d / f"{n}-vista.png"))
                alto = g.evaluate("document.documentElement.scrollHeight")
                for y in range(0, alto, 700): g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})"); g.wait_for_timeout(60)
                g.evaluate("scrollTo({top:0,behavior:'instant'})"); g.wait_for_timeout(200)
                g.screenshot(path=str(d / f"{n}.png"), full_page=True)
                print(n, "alto", alto, "desborde", g.evaluate("document.documentElement.scrollWidth-innerWidth"), err)
        b.close()
