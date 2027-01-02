# Juegos

Sitio estático de los juegos, en español e inglés. GitHub Pages lo publica desde la raíz de `main`: https://luepow.github.io/juegos/

    python3 gen.py                          # genera las páginas
    python3 comprobar.py                    # textos registrados, enlaces, accesibilidad, sin terceros
    python3 herramientas/capturar.py /tmp/web :1440 :390    # capturas para revisar (Playwright)

| Archivo | Contenido |
|---|---|
| `contenido.py` | Textos de las páginas y enlaces a las tiendas |
| `legales.py` | Soporte y privacidad registrados en las tiendas |
| `gen.py`, `estilo.css` | Plantillas y diseño |
| `herramientas/medios.py` | Personajes y capturas desde las carpetas de los juegos |

Las páginas HTML son generadas: no se editan a mano.

## Reglas

- `<juego>/` y `<juego>/privacidad/` están registradas en App Store y Google Play. No se cambian ni pierden texto; por eso conservan los dos idiomas.
- PipoJump tiene registradas las páginas de `pipojump.rork.app`; aquí solo se enlazan. Tablunko abre `tablunko/privacidad/` desde la app.
- `tienda` en `contenido.py` solo se rellena con una ficha que ya sea pública: `https://itunes.apple.com/lookup?bundleId=<id>&country=us`.
- Sin scripts, rastreadores ni recursos de otros dominios. La política CSP de cada página lo impide.

## Capturas de Mundos Aventura

1. Dejar los PNG en `TunnelAdventure/tienda-android/capturas-web/`: `01-mapa`, `02-bosque`, `03-dulces`, `04-submarino`, `05-nubes` y `06-planetas`. Otra carpeta u otros nombres se cambian en `CAP` (`medios.py`) y en `alt` (`contenido.py`).
2. `python3 herramientas/medios.py mundos-aventura && python3 gen.py && python3 comprobar.py`

La galería aparece sola cuando hay imágenes.
