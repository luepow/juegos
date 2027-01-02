"""Genera el sitio estático de los juegos. Uso: python3 gen.py && python3 comprobar.py

contenido.py  textos de las páginas        legales.py  soporte y privacidad registrados en las tiendas
estilo.css    diseño                       herramientas/medios.py  imágenes
Las direcciones <juego>/ y <juego>/privacidad/ están registradas en las tiendas: no se cambian.
"""
import hashlib, html, pathlib, struct
import contenido as C, legales as L

R = pathlib.Path(__file__).parent
URL = "https://luepow.github.io/juegos/"
E = html.escape
VER = hashlib.sha1((R / "estilo.css").read_bytes()).hexdigest()[:8]
CSP = "default-src 'none'; img-src 'self'; style-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'"

MARCO = '<rect x="2" y="2" width="92" height="56" rx="12" class="marco"/>'
ICONO = {
 "toque": '<circle cx="48" cy="30" r="17" class="onda"/><circle cx="48" cy="30" r="8" class="on"/>',
 "mantener": '<circle cx="48" cy="30" r="16" class="onda"/><path d="M48 14a16 16 0 1 1-14 8" class="tr"/><circle cx="48" cy="30" r="8" class="on"/>',
 "soltar": '<circle cx="40" cy="38" r="8" class="on"/><path d="M50 29l14-13M64 16v11M64 16H53" class="tr"/>',
 "deslizar": '<circle cx="48" cy="30" r="8" class="on"/><path d="M32 30H16m7-7-7 7 7 7M64 30h16m-7-7 7 7-7 7" class="tr"/>',
 "arrastrar": '<circle cx="24" cy="38" r="8" class="on"/><path d="M36 33q14-9 24-7" class="tr pt"/><rect x="62" y="16" width="20" height="20" rx="5" class="tr"/>',
 "nido": '<path d="M20 24v16a7 7 0 0 0 14 0V24M62 24v16a7 7 0 0 0 14 0V24" class="onda"/><path d="M41 24v16a7 7 0 0 0 14 0V24M48 10v18m-5-5 5 5 5-5" class="tr"/>',
 "palanca": '<circle cx="24" cy="38" r="14" class="onda"/><circle cx="28" cy="36" r="8" class="on"/>',
 "boton": '<circle cx="74" cy="40" r="12" class="on"/>',
 "estrella": '<path d="M70 23l4.4 9 9.9 1.400-7.200 7 1.700 9.800-8.800-4.600-8.800 4.600 1.700-9.800-7.200-7 9.900-1.400z" class="on"/>',
 "flechas": '<circle cx="19" cy="41" r="10" class="on"/><circle cx="43" cy="41" r="10" class="on"/><path d="M21 37l-4 4 4 4M41 37l4 4-4 4" class="neg"/>',
 "arriba": '<circle cx="74" cy="40" r="12" class="on"/><path d="M74 46V35m-5 5 5-5 5 5" class="neg"/>',
 "freno": '<circle cx="22" cy="40" r="12" class="on"/><path d="M26 34v12l-9-6z" class="negf"/>',
}

PEREZA = ' loading="lazy"'

def medidas(ruta):
    """Ancho y alto de un WebP simple, extendido o sin pérdida."""
    b = ruta.read_bytes()[:30]; t = b[12:16]
    if t == b"VP8X": return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    if t == b"VP8L": n = struct.unpack("<I", b[21:25])[0]; return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    return tuple(v & 0x3FFF for v in struct.unpack("<HH", b[26:30]))

def personaje(slug, raiz, alt="", extra=""):
    f = R / "img" / f"{slug}.webp"
    if not f.exists(): return f'<img class="pj" src="{raiz}img/{slug}.svg" width="400" height="400" alt="{E(alt)}"{extra}>'
    w, h = medidas(f)
    return f'<img class="pj" src="{raiz}img/{slug}.webp" width="{w}" height="{h}" alt="{E(alt)}"{extra}>'

def capturas(slug, lang):
    """[(id, idioma, anchos, (w, h))] de las capturas que existen, en el orden de los textos."""
    sal = []
    for id_ in C.JUEGOS[slug][lang]["alt"]:
        for idi in (lang, "es"):
            a = sorted((R / slug / "capturas").glob(f"{id_}-{idi}-*.webp"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
            if a: sal.append((id_, idi, a, medidas(a[-1]))); break
    return sal

def img_captura(slug, lang, cap, raiz, sizes, pereza=True):
    id_, idi, a, (w, h) = cap
    b = f"{raiz}{slug}/capturas/"
    ss = ", ".join(f"{b}{p.name} {medidas(p)[0]}w" for p in a)
    return (f'<img src="{b}{a[0].name}" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(C.JUEGOS[slug][lang]["alt"][id_])}"'
            + (' loading="lazy"' if pereza else "") + ' decoding="async">')

def ruta(lang, slug=""): return ("en/" if lang == "en" else "") + (slug + "/" if slug else "")

def documento(lang, raiz, titulo, desc, cuerpo, dir_, alterna=None, clase="", og="img/portada-es.jpg"):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL}{u}">' for l, u in (alterna or {}).items())
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{E(titulo)}</title>
<meta name="description" content="{E(desc)}">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#6ee7bd">
<meta property="og:title" content="{E(titulo)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{URL}{dir_}"><meta property="og:image" content="{URL}{og}">
<link rel="canonical" href="{URL}{dir_}">{alt}
<link rel="icon" href="{raiz}img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{raiz}fuentes/BagelFatOne.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{raiz}estilo.css?v={VER}">
</head>
<body class="{clase}">
{cuerpo}
</body>
</html>
'''

def cabecera(lang, raiz, otro, portada=False):
    s = C.SITIO[lang]; ini = raiz + ruta(lang)
    marca = '<svg viewBox="0 0 32 32" width="32" height="32" aria-hidden="true"><use href="#m"/></svg>'
    return f'''<a class="salto" href="#contenido">{s["saltar"]}</a>
<svg width="0" height="0" class="oculto" aria-hidden="true"><symbol id="m" viewBox="0 0 32 32"><path d="M1 21h10v10H1z" fill="#ffc933"/><path d="M11 14h10v17H11z" fill="#2f55f0"/><path d="M21 24h10v7H21z" fill="#ff8a3d"/><circle cx="16" cy="7" r="5.500" fill="#1a1440"/></symbol></svg>
<header class="cab"><a class="marca" href="{ini}">{marca}<span>{s["juegos"]}</span></a>
<nav aria-label="{"Principal" if lang == "es" else "Main"}"><a href="{ini}#familias">{s["familias"]}</a><a href="{otro}" lang="{s["otro_l"]}" hreflang="{s["otro_l"]}">{s["otro"]}</a></nav></header>'''

def pie(lang): return f'<footer class="pie"><p>DC GEEKS · <a href="mailto:{L.MAIL}">{L.MAIL}</a></p><p>{C.SITIO[lang]["pie"]}</p></footer>'

def enlaces(slug, lang, raiz):
    j = C.JUEGOS[slug]
    return (f"{raiz}{ruta(lang, slug)}#soporte",
            j.get("privacidad_oficial") or f"{raiz}{slug}/privacidad/" + ("#en" if lang == "en" else ""))

def franja(lang, raiz):
    b = raiz + "mundos-aventura/mundos/"; out = ""
    for m, nom, hace, pose in C.JUEGOS["mundos-aventura"][lang]["mundos"]:
        w, h = medidas(R / f"mundos-aventura/mundos/{m}.webp"); tw, th = medidas(R / f"mundos-aventura/mundos/tuny-{pose}.webp")
        out += (f'<li class="m-{m}"><img class="fondo" src="{b}{m}.webp" width="{w}" height="{h}" alt="" loading="lazy"><img class="tuny" src="{b}tuny-{pose}.webp" width="{tw}" height="{th}" alt="" loading="lazy">'
                f'<span class="rotulo"><strong>{nom}</strong> <span>{hace}</span></span></li>')
    return f'<ul class="mundos">{out}</ul>'

def boton_tienda(slug, lang):
    j, s = C.JUEGOS[slug], C.SITIO[lang]
    if j["tienda"]: return f'<a class="bt" href="{j["tienda"]}" rel="noopener" aria-label="{s["tienda"]}: {j["nombre"]}">{s["tienda"]} <span aria-hidden="true">↗</span></a>'
    return ""

def portada(lang):
    s = C.SITIO[lang]; raiz = "../" if lang == "en" else ""; ini = raiz + ruta(lang)
    col = "".join(f'<li class="g-{g} a{C.JUEGOS[g]["alto"]}"><a href="{ini}{g}/">{personaje(g, raiz)}<span class="col"><strong>{C.JUEGOS[g]["nombre"]}</strong><small>{s["disponible"] if C.JUEGOS[g]["tienda"] else s["pronto"]}</small></span></a></li>' for g in C.ORDEN)
    def loseta(g, clase):
        j, t = C.JUEGOS[g], C.JUEGOS[g][lang]; caps = capturas(g, lang)
        if g == "mundos-aventura": vis = franja(lang, raiz)
        else:
            vert = caps[0][3][1] > caps[0][3][0]
            n = 3 if vert else 1
            vis = f'<div class="pant {"vert" if vert else "horiz"} n{n}">' + "".join(img_captura(g, lang, c, raiz, "(max-width:760px) 33vw, 200px" if vert else "(max-width:960px) 92vw, 52vw") for c in caps[:n]) + "</div>"
        return (f'<article class="loseta g-{g} {clase}"><div class="txt"><h3><a href="{ini}{g}/">{j["nombre"]}</a></h3><p class="gancho">{E(t["gancho"])}</p><p class="para">{E(t["edad_c"])}</p>'
                f'<p class="acc"><a class="bt{" sec" if j["tienda"] else ""}" href="{ini}{g}/">{s["ver"].format(j["nombre"])}</a>{boton_tienda(g, lang)}</p></div>{vis}</article>')
    filas = ""
    for g in C.ORDEN:
        sop, pv = enlaces(g, lang, raiz); j = C.JUEGOS[g]
        filas += (f'<tr><th scope="row"><a href="{ini}{g}/"><img src="{raiz}img/{g}-icono.webp" width="56" height="56" alt="" loading="lazy">{j["nombre"]}</a></th><td>{E(j[lang]["edad_c"])}</td>'
                  f'<td><a href="{sop}" aria-label="{s["soporte"]}: {j["nombre"]}">{s["soporte"]}</a></td><td><a href="{pv}" aria-label="{s["privacidad"]}: {j["nombre"]}">{s["privacidad"]}</a></td></tr>')
    cuerpo = f'''{cabecera(lang, raiz, "en/" if lang == "es" else "../")}
<main id="contenido">
<section class="heroe"><h1>{s["hero"]}</h1><p>{s["sub"]}</p>
<nav class="escena" aria-label="{s["elige"]}"><ul>{col}</ul></nav></section>
<section aria-labelledby="ya"><div class="tit"><h2 id="ya">{s["ya"]}</h2><p>{s["ya_p"]}</p></div>
<div class="losetas">{loseta("pipojump", "l7")}{loseta("lumibop", "l5")}</div></section>
<section aria-labelledby="camino"><div class="tit"><h2 id="camino">{s["camino"]}</h2><p>{s["camino_p"]}</p></div>
<div class="losetas">{loseta("mundos-aventura", "l12")}{loseta("gasjump", "l5")}{loseta("loopazo", "l7")}{loseta("the-magic-world", "l6")}{loseta("tablunko", "l6")}</div></section>
<section class="fam" id="familias"><div><h2>{s["fam"]}</h2>{"".join(f"<p>{p}</p>" for p in s["fam_p"])}</div>
<table><caption class="oculto">{s["tabla"]}</caption><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in s["th"])}</tr></thead><tbody>{filas}</tbody></table></section>
</main>
{pie(lang)}'''
    return documento(lang, raiz, s["titulo"], s["desc"], cuerpo, ruta(lang), {"es": "", "en": "en/", "x-default": ""}, "portada", f"img/portada-{lang}.jpg")

def faq(slug, i):
    lang = ("es", "en")[i]
    if slug == "pipojump": return C.JUEGOS[slug][lang]["faq"]
    if slug == "tablunko": return L.TABLUNKO_SOPORTE[i]
    return L.J[slug][2 + i]

def soporte(slug, i, raiz, nivel, id_):
    lang = ("es", "en")[i]; n = L.J[slug][0] if slug in L.J else C.JUEGOS[slug]["nombre"]; s = C.SITIO[lang]; a, b = f"h{nivel}", f"h{nivel + 1}"
    tit = f"Soporte de {n}" if i == 0 else f"{n} Support"
    of = C.JUEGOS[slug].get("soporte_oficial")
    extra = f'<p><a href="{of}" rel="noopener">{"Página de soporte de" if i == 0 else "Support page for"} {n}</a></p>' if of else ""
    nota = ""
    if slug == "loopazo": nota = f'<p class="nota">{"La sección Comunidad forma parte de las funciones en línea, que la versión 1.0.0 no incluye." if i == 0 else "The Community section is part of the online features, which version 1.0.0 does not include."}</p>'
    return (f'<section class="sop" id="{id_}" lang="{lang}"><{a}>{E(tit)}</{a}><div class="faq">' + "".join(f"<div><{b}>{E(q)}</{b}><p>{E(r)}</p></div>" for q, r in faq(slug, i))
            + f'</div>{nota}<{b}>{s["contacto"]}</{b}><p>{s["escribe"]} <a href="mailto:{L.MAIL}">{L.MAIL}</a>.</p>{extra}</section>')

def pagina(slug, lang):
    j, t, s = C.JUEGOS[slug], C.JUEGOS[slug][lang], C.SITIO[lang]; i = lang == "en"
    raiz = "../../" if i else "../"; ini = raiz + ruta(lang); n = j["nombre"]
    _, pv = enlaces(slug, lang, raiz); caps = capturas(slug, lang); f = s["f"]
    gal = ""
    if caps:
        vert = caps[0][3][1] > caps[0][3][0]
        gal = (f'<section class="gal" aria-labelledby="capt"><h2 id="capt">{s["capt"]}</h2><ul class="{"vert" if vert else "horiz"}" tabindex="0" aria-label="{s["mover"]}">'
               + "".join(f'<li>{img_captura(slug, lang, c, raiz, "(max-width:760px) 62vw, 300px" if vert else "(max-width:760px) 86vw, 780px", k > 0)}</li>' for k, c in enumerate(caps))
               + f'</ul><p class="nota">{E(t.get("nota", s["capt_nota"]))}</p></section>')
    mundos = f'<section class="sec-m" aria-labelledby="mun"><h2 id="mun">{t["mundos_t"]}</h2>{franja(lang, raiz)}' + ("" if caps else f'<p class="nota">{t["mundos_n"]}</p>') + "</section>" if "mundos" in t else ""
    ctl = "".join(f'<li><svg viewBox="0 0 96 60" aria-hidden="true">{MARCO}{ICONO[ic]}</svg><h3>{E(g)}</h3><p>{E(h)}</p></li>' for ic, g, h in t["controles"])
    fic = "".join(f"<div><dt>{f[k]}</dt><dd>{E(v)}</dd></div>" for k, v in (("estado", s["disponible"] if j["tienda"] else s["pronto"]), ("edad", t["edad"]), ("plat", t["plat"]), ("idioma", t["idioma"]), ("conexion", t["con"] + ".")))
    otros = "".join(f'<li class="g-{g}"><a href="{ini}{g}/">{personaje(g, raiz, extra=PEREZA)}<strong>{C.JUEGOS[g]["nombre"]}</strong></a></li>' for g in C.ORDEN if g != slug)
    # La dirección sin idioma está registrada como soporte en los dos idiomas: conserva también el inglés.
    ingles = "" if i else soporte(slug, 1, raiz, 2, "support")
    cuerpo = f'''{cabecera(lang, raiz, f"../en/{slug}/" if not i else f"../../{slug}/")}
<main id="contenido" class="g-{slug}">
<section class="jh"><div class="txt"><h1>{n}</h1><p class="lema">{E(t["lema"])}</p><p class="gancho">{E(t["gancho"])}</p>
<p class="acc">{boton_tienda(slug, lang) or f'<span class="est">{s["pronto"]}</span>'}<a class="bt sec" href="#soporte">{s["soporte"]}</a><a class="bt sec" href="{pv}">{s["privacidad"]}</a></p></div>
<div class="tarima">{personaje(slug, raiz)}</div></section>
{gal}{mundos}
<section class="que"><h2>{s["que"]}</h2><div>{"".join(f"<p>{E(p)}</p>" for p in t["que"])}</div></section>
<section class="como"><h2>{s["como"]}</h2><ul>{ctl}</ul></section>
<section class="ficha"><h2>{s["ficha"]}</h2><dl>{fic}</dl></section>
<div class="ayuda">{soporte(slug, int(i), raiz, 2, "soporte")}
<section class="priv"><h2>{s["privacidad"]}</h2><p>{E(t["pv"])}</p><p><a href="{pv}">{s["politica"]}{"" if i else " / Privacy policy"}</a></p></section>
{ingles}</div>
<section class="otros"><h2>{s["otros"]}</h2><ul>{otros}</ul></section>
</main>
{pie(lang)}'''
    return documento(lang, raiz, (f"{n}: {t['lema'][0].lower() + t['lema'][1:]} · Soporte" if not i else f"{n}: {t['lema'][0].lower() + t['lema'][1:]} · Support"), t["gancho"], cuerpo, ruta(lang, slug), {"es": slug + "/", "en": f"en/{slug}/", "x-default": slug + "/"}, "juego")

def legal(slug):
    if slug == "tablunko": n = "Tablunko"; (es, en) = L.TABLUNKO_PRIVACIDAD
    else:
        n, (pes, pen), _, _ = L.J[slug]; fes, fen = L.FECHAS.get(slug, L.FECHA)
        es = [("Vigencia", [f"Desde el {fes}."])] + [(a, [b]) for a, b in pes]; en = [("Effective date", [fen + "."])] + [(a, [b]) for a, b in pen]
        if slug == "loopazo":
            a, b = L.LOOPAZO_ACLARACION; es.insert(1, (a[0], [a[1]])); en.insert(1, (b[0], [b[1]]))
        es.append(("Contacto", [])); en.append(("Contact", []))
    def sec(items, lang, tit, h):
        correo = f'<p><a href="mailto:{L.MAIL}">{L.MAIL}</a></p>'
        return (f'<section id="{lang}" lang="{lang}"><h{h}>{E(tit)}</h{h}>' + "".join(f"<h{h+1}>{E(a)}</h{h+1}>" + (correo if a in ("Contacto", "Contact") else "") + "".join(f"<p>{E(p)}</p>" for p in ps) for a, ps in items) + "</section>")
    cuerpo = f'''{cabecera("es", "../../", "#en")}
<main id="contenido" class="legal g-{slug}"><p class="migas"><a href="../">{C.SITIO["es"]["volver"].format(n)}</a> · <a href="../../en/{slug}/" lang="en">{C.SITIO["en"]["volver"].format(n)}</a></p>
{sec(es, "es", f"Política de privacidad de {n}", 1)}
{sec(en, "en", f"{n} Privacy Policy" if slug != "tablunko" else "Tablunko privacy policy", 2)}</main>
{pie("es")}'''
    return documento("es", "../../", f"Privacidad · {n}", f"Política de privacidad de {n}. {n} privacy policy.", cuerpo, f"{slug}/privacidad/", None, "pl")

def escribir(rel, t):
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8")

def main():
    urls = []
    for lang in ("es", "en"):
        escribir(ruta(lang) + "index.html", portada(lang)); urls.append(ruta(lang))
        for g in C.ORDEN: escribir(ruta(lang, g) + "index.html", pagina(g, lang)); urls.append(ruta(lang, g))
    for g in C.ORDEN:
        if not C.JUEGOS[g].get("privacidad_oficial"): escribir(f"{g}/privacidad/index.html", legal(g)); urls.append(f"{g}/privacidad/")
    a, b = C.SITIO["es"], C.SITIO["en"]
    escribir("404.html", documento("es", "/juegos/", a["e404"], a["e404_p"], f'''{cabecera("es", "/juegos/", "/juegos/en/")}
<main id="contenido" class="e404"><h1>{a["e404"]}</h1><p>{a["e404_p"]} <a href="/juegos/">{a["inicio"]}</a></p><p lang="en">{b["e404_p"]} <a href="/juegos/en/">{b["inicio"]}</a></p>{personaje("mundos-aventura", "/juegos/")}</main>{pie("es")}''', "404.html", None, "pe"))
    escribir("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{u}</loc></url>" for u in urls) + "</urlset>\n")
    print(len(urls) + 1, "páginas")

if __name__ == "__main__": main()
