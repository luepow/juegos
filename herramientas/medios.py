"""Recorta personajes y convierte capturas de las carpetas de los juegos a WebP.

Uso: python3 herramientas/medios.py [slug ...]      (Pillow y OpenCV)
Lee los proyectos hermanos de esta carpeta; no los modifica. El sitio ya lleva el resultado:
solo hace falta al cambiar capturas.
"""
import pathlib, sys
import cv2, numpy as np
from PIL import Image, ImageFilter

SITIO = pathlib.Path(__file__).resolve().parent.parent
BASE = SITIO.parent
CAP = {  # slug: (carpeta es, carpeta en, [(id, archivo es, archivo en)])
    "gasjump": ("GasJump/tienda-ios/iphone-6.9/es", "GasJump/tienda-ios/iphone-6.9/en",
        [(n, f"{n}.png", f"{n}.png") for n in ("02-pradera", "03-dulces", "04-lava", "05-jefe", "01-personajes", "06-mapa")]),
    "loopazo": ("Loopazo/tienda-ios/capturas/iphone-es", "Loopazo/tienda-ios/capturas/iphone-en",
        [("neon", "02-neon.jpg", "01-neon.jpg"), ("islas", "04-islas.jpg", "02-islands.jpg"), ("volcan", "03-volcan.jpg", "03-volcano.jpg"),
         ("loop", "01-loop.jpg", "04-loop.jpg"), ("editor", "05-editor.jpg", "05-editor.jpg"), ("garaje", "07-garaje.jpg", "07-garage.jpg")]),
    "lumibop": ("Lumibop/tienda-android/capturas/es", "Lumibop/tienda-android/capturas/en",
        [(n, f"{n}.png", f"{n}.png") for n in ("2-bosque", "3-arrecife", "4-ciudad", "5-espacio", "1-inicio", "6-album")]),
    "pipojump": ("PipoJump/tienda-android", None,
        [(n, f"telefono-{n}.png", None) for n in ("1-bosque", "2-playa", "3-nubes", "4-jefe", "5-dos-jugadores", "6-modo-colapso")]),
    "tablunko": ("Buildtopia/Docs/tienda-ios/capturas/es/iphone-6.9", "Buildtopia/Docs/tienda-ios/capturas/en/iphone-6.9",
        [(n, f"{n}.jpg", f"{n}.jpg") for n in ("5-explorar", "2-mision", "3-coche-cruzando", "4-taller", "1-inicio")]),
    "the-magic-world": ("TheMagicWorld/tienda-ios/capturas/iphone/es", "TheMagicWorld/tienda-ios/capturas/iphone/en",
        [(n, f"{n}.png", f"{n}.png") for n in ("01-pueblo", "02-cocina", "03-bano", "04-dormitorio", "05-creador", "06-cohete")]),
    # Las capturas nuevas llegan después: poner aquí la carpeta y los nombres, ejecutar
    # «medios.py mundos-aventura» y luego gen.py. Sin imágenes, la página solo muestra la franja de mundos.
    "mundos-aventura": ("TunnelAdventure/tienda-android/capturas-web", None,
        [(n, f"{n}.png", None) for n in ("01-mapa", "02-bosque", "03-dulces", "04-submarino", "05-nubes", "06-planetas")]),
}

def guardar(im, destino, ancho, q=80):
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS).save(destino, "WEBP", quality=q, method=6)

def capturas(slug):
    es, en, lista = CAP[slug]
    for idioma, carpeta in (("es", es), ("en", en)):
        if not carpeta: continue
        for id_, fes, fen in lista:
            f = BASE / carpeta / (fen or fes if idioma == "en" else fes)
            if not f.exists(): print("falta", f); continue
            im = Image.open(f).convert("RGB")
            for a in ((360, 720) if im.height > im.width else (640, 1280)):
                guardar(im, SITIO / slug / "capturas" / f"{id_}-{idioma}-{a}.webp", a, 78)

def ajustar(im, m=6):
    c = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
    im = im.crop(c); out = Image.new("RGBA", (im.width + 2*m, im.height + 2*m)); out.paste(im, (m, m)); return out

def grabcut(ruta, caja, dentro):
    """Separa una figura de un fondo liso o degradado."""
    im = Image.open(BASE / ruta).convert("RGB").crop(caja)
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    m = np.zeros(a.shape[:2], np.uint8)
    cv2.grabCut(a, m, dentro, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT)
    alfa = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    return im, alfa

def pegar(im, alfa, suavizar=1.2):
    alfa = cv2.erode(alfa, np.ones((3, 3), np.uint8)); alfa = cv2.GaussianBlur(alfa, (0, 0), suavizar)
    r = im.convert("RGBA"); r.putalpha(Image.fromarray(alfa)); return r

def relleno(ruta, caja, tol):
    """Quita el fondo liso conectado al borde."""
    im = Image.open(BASE / ruta).convert("RGB").crop(caja); a = np.array(im)[:, :, ::-1].copy()
    m = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8)
    cv2.floodFill(a, m, (2, 2), 0, (tol,)*3, (tol,)*3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    return im, 255 - m[1:-1, 1:-1]

def personajes():
    P = {}
    b = Image.open(BASE / "GasJump/www/assets/c0_1.png").convert("RGBA"); c = Image.open(BASE / "GasJump/www/assets/crest_0.png").convert("RGBA")
    l = Image.new("RGBA", (b.width, b.height + 60)); l.alpha_composite(c, (b.width//2 - 60, 0)); l.alpha_composite(b, (0, 60)); P["gasjump"] = l.resize((l.width * 2, l.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
    P["pipojump"] = Image.open(BASE / "PipoJump/web-pipojump/public/assets/characters/pipo_celebrate.png").convert("RGBA")
    P["tablunko"] = Image.open(BASE / "Buildtopia/Assets/Tablunko/Art/LaunchImage.png").convert("RGBA"); P["tablunko"] = P["tablunko"].crop((0, 0, P["tablunko"].width, round(P["tablunko"].height * .6)))
    P["mundos-aventura"] = Image.open(BASE / "TunnelAdventure/game/assets/sprites/tuny/idle_00.png").convert("RGBA")
    P["the-magic-world"] = pegar(*relleno("TheMagicWorld/tienda-ios/capturas/ipad/es/05-creador.png", (110, 430, 640, 1400), 14), .8)
    P["loopazo"] = pegar(*grabcut("Loopazo/tienda-ios/capturas/ipad-es/07-garaje.jpg", (380, 660, 1360, 1600), (60, 30, 870, 890)))
    for k, im in P.items():
        im = ajustar(im); im.thumbnail((520, 560), Image.LANCZOS); guardar(im, SITIO / "img" / f"{k}.webp", im.width, 88)

def mundos():
    """Fondos y poses de Tuny para la franja de los cinco mundos."""
    for m, cx in (("bosque", .42), ("dulces", .62), ("submarino", .5), ("nubes", .2), ("planetas", .45)):
        im = Image.open(BASE / f"TunnelAdventure/game/assets/backgrounds/{m}/lejos.png").convert("RGB")
        w = round(im.height * .95); x = max(0, min(im.width - w, round(im.width * cx - w / 2)))
        guardar(im.crop((x, 0, x + w, im.height)), SITIO / "mundos-aventura/mundos" / f"{m}.webp", 560, 78)
    for pose in ("run_02", "swim_02", "fly_01", "jump_01"):
        im = ajustar(Image.open(BASE / f"TunnelAdventure/game/assets/sprites/tuny/{pose}.png").convert("RGBA"))
        guardar(im, SITIO / "mundos-aventura/mundos" / f"tuny-{pose[:-3]}.webp", 300, 88)

ICONOS = {"gasjump": "GasJump/tienda-android/icono-512.png", "loopazo": "Loopazo/tienda-android/icono-512.png", "lumibop": "Lumibop/tienda-android/icono-512.png",
    "pipojump": "PipoJump/tienda-android/icono-512.png", "tablunko": "Buildtopia/Docs/tienda-android/icono-512.png",
    "mundos-aventura": "TunnelAdventure/game/icon_1024.png", "the-magic-world": "TheMagicWorld/tienda-android/icono-512.png"}

if __name__ == "__main__":
    pedidos = sys.argv[1:] or [s for s in CAP if s != "mundos-aventura"]
    for s in pedidos: capturas(s)
    if not sys.argv[1:]: personajes(); mundos()
    for s in ([*ICONOS] if not sys.argv[1:] else pedidos): guardar(Image.open(BASE / ICONOS[s]).convert("RGB"), SITIO / "img" / f"{s}-icono.webp", 192, 86)
