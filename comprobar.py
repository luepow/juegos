"""Revisa el sitio generado. Uso: python3 comprobar.py

- Las páginas publicadas en la referencia (c7fc576) siguen en su dirección y no pierden ninguna frase.
- Enlaces y archivos internos existen, las anclas también; no hay scripts ni recursos de terceros.
- Imágenes con alt y medidas, un solo h1, niveles de título sin saltos, contraste de colores.
"""
import html.parser, pathlib, re, subprocess, sys
import contenido as C
R = pathlib.Path(__file__).parent; REF = "c7fc576"; fallos = []
EXTERNOS = {u for j in C.JUEGOS.values() for u in (j.get("tienda"), j.get("soporte_oficial"), j.get("privacidad_oficial")) if u}
VACIAS = {"img", "link", "meta", "br", "path", "rect", "circle", "use"}

class P(html.parser.HTMLParser):
    def __init__(s, t): super().__init__(); s.txt = []; s.tags = []; s.ids = []; s.mudo = 0; s.feed(t)
    def handle_starttag(s, t, a):
        a = dict(a); s.tags.append((t, a)); s.mudo += t in ("style", "title")
        if a.get("id"): s.ids.append(a["id"])
    def handle_endtag(s, t): s.mudo -= t in ("style", "title")
    def handle_data(s, d):
        if not s.mudo and d.strip(): s.txt.append(" ".join(d.split()))

def git(*a): return subprocess.run(["git", "-C", str(R), *a], capture_output=True, text=True, check=True).stdout
paginas = {p.relative_to(R).as_posix(): P(p.read_text()) for p in R.rglob("*.html") if ".git" not in p.parts}
for f in git("ls-tree", "-r", "--name-only", REF).split():
    if not f.endswith(".html") or f == "index.html": continue
    if f not in paginas: fallos.append(f"desapareció {f}"); continue
    hay = " ".join(paginas[f].txt)
    for frase in P(git("show", f"{REF}:{f}")).txt:
        if frase not in hay: fallos.append(f"{f}: falta «{frase[:80]}»")
for f, p in paginas.items():
    hs = [int(t[1]) for t, _ in p.tags if re.fullmatch("h[1-6]", t)]
    if hs.count(1) != 1: fallos.append(f"{f}: {hs.count(1)} h1")
    if any(b > a + 1 for a, b in zip(hs, hs[1:])): fallos.append(f"{f}: salto de títulos {hs}")
    if len(p.ids) != len(set(p.ids)): fallos.append(f"{f}: id repetido")
    for t, a in p.tags:
        if t in ("script", "iframe", "form") or "style" in a: fallos.append(f"{f}: {t} {a}")
        if t == "img" and not ({"alt", "width", "height"} <= a.keys()): fallos.append(f"{f}: img sin alt o medidas {a.get('src')}")
        us = [a[k] for k in ("href", "src") if a.get(k)] + [x.split()[0] for x in a.get("srcset", "").split(", ") if x]
        for u in us:
            if u.startswith("mailto:") or t == "link" and a.get("rel") in ("canonical", "alternate"): continue
            if u.startswith("http"):
                if t != "a" or u not in EXTERNOS: fallos.append(f"{f}: externo {u}")
                continue
            ru, _, an = u.partition("#"); ru = ru.partition("?")[0]
            d = R / ru.removeprefix("/juegos/") if ru.startswith("/juegos/") else (R / f).parent / ru if ru else R / f
            d = d.resolve()
            if d.is_dir(): d /= "index.html"
            if not d.exists(): fallos.append(f"{f}: no existe {u}"); continue
            if an and d.suffix == ".html" and an not in paginas[d.relative_to(R.resolve()).as_posix()].ids: fallos.append(f"{f}: ancla {u}")

def lum(h):
    v = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
css = (R / "estilo.css").read_text()
for n, c, t in re.findall(r"\.g-([\w-]+)\{--c:(#\w{6});--t:(#\w{3,6})\}", css):
    t = t if len(t) == 7 else "#" + "".join(x * 2 for x in t[1:]); a, b = sorted((lum(c), lum(t))); r = (b + .05) / (a + .05)
    if r < 4.5: fallos.append(f"contraste {n} {r:.2f}")
if re.search(r"url\(\s*['\"]?(https?:)?//|@import", css): fallos.append("estilo.css carga recursos externos")
print(len(paginas), "páginas;", len(fallos), "fallos"); print("\n".join(fallos)); sys.exit(bool(fallos))
