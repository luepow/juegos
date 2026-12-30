"""Genera las páginas de soporte y privacidad de los juegos. Uso: python3 gen.py"""
import html, pathlib
MAIL="info@dcgeeks.net"; FECHA=("28 de diciembre de 2026","December 28, 2026"); FECHAS={"the-magic-world":("30 de diciembre de 2026","December 30, 2026")}
LOCAL=lambda n:( # es, en
 [("Datos que recogemos",f"Ninguno. {n} no recoge, envía ni comparte datos personales. No tiene cuentas, anuncios, compras, chat ni herramientas de seguimiento."),
  ("Datos guardados en el dispositivo","El avance y los ajustes se guardan solo en tu dispositivo. Se borran al desinstalar el juego.")],
 [("Data we collect",f"None. {n} does not collect, send or share personal data. It has no accounts, ads, purchases, chat or tracking tools."),
  ("Data kept on the device","Progress and settings are stored only on your device. They are deleted when you uninstall the game.")])
def con(n,es,en):
    a,b=LOCAL(n); return a+es,b+en
J={
"gasjump":("GasJump",con("GasJump",
  [("Game Center","Si has iniciado sesión en Game Center, el juego puede enviar tu mejor puntaje a la clasificación. Ese servicio lo opera Apple con su propia política de privacidad. Nosotros no recibimos esos datos.")],
  [("Game Center","If you are signed in to Game Center, the game may send your best score to the leaderboard. Apple runs that service under its own privacy policy. We do not receive that data.")]),
  [("¿Cómo se juega?","Toca para saltar. Cada salto gasta gas: come para recargarlo."),("Perdí mi avance","El avance vive en el dispositivo. Si desinstalas el juego, no se puede recuperar.")],
  [("How do I play?","Tap to jump. Every jump uses gas: eat to refill it."),("I lost my progress","Progress lives on the device. It cannot be recovered after uninstalling.")]),
"mundos-aventura":("Mundos Aventura",LOCAL("Mundos Aventura"),
  [("¿Cómo cambio la dificultad?","En Ajustes → Para papás → Modo de juego: Pequeñitos, Explorador o Aventurero. Comparten el mismo avance."),("¿Necesita internet?","No. Se juega sin conexión.")],
  [("How do I change the difficulty?","In Settings, open the parents section and choose the game mode. All modes share the same progress."),("Does it need internet?","No. It plays offline.")]),
"lumibop":("Lumibop",LOCAL("Lumibop"),
  [("¿Cómo se juega?","Envía los Lumis de la cinta a los nidos. Tres iguales se fusionan en uno más grande."),("¿Necesita internet?","No. Se juega sin conexión.")],
  [("How do I play?","Send Lumis from the belt to the nests. Three of a kind merge into a bigger one."),("Does it need internet?","No. It plays offline.")]),
"loopazo":("LOOPAZO",(
  [("Datos que recogemos","No pedimos nombre, correo, contactos ni ubicación. Para las clasificaciones y las pistas compartidas se crea una cuenta anónima con un identificador al azar. Con ella guardamos tu alias (hecho con palabras predefinidas), tus tiempos y repeticiones fantasma, las pistas que publicas, tus «me gusta», reportes y bloqueos."),
   ("Para qué los usamos","Solo para que el juego funcione: clasificaciones, retos y pistas de la comunidad. No hay anuncios ni seguimiento, y no vendemos datos."),
   ("Qué ven los demás","Tu alias, tus tiempos, tu fantasma y las pistas que publicas. No hay chat ni texto libre."),
   ("Fotos","Solo si guardas un vídeo de tu repetición. El juego puede añadirlo a Fotos, pero no ve las que ya tienes."),
   ("Borrar tus datos","En el juego: Ajustes → Borrar mis datos. Elimina tu cuenta anónima, tus tiempos y tus pistas.")],
  [("Data we collect","We never ask for your name, email, contacts or location. Leaderboards and shared tracks use an anonymous account with a random identifier. It stores your alias (built from preset words), times, ghost replays, the tracks you publish, likes, reports and blocks."),
   ("How we use it","Only to make the game work: leaderboards, challenges and community tracks. There are no ads and no tracking, and we do not sell data."),
   ("What others can see","Your alias, times, ghost and published tracks. There is no chat and no free text."),
   ("Photos","Only if you save a replay video. The game can add it to Photos, but cannot see the ones you already have."),
   ("Deleting your data","In the game: Settings → Delete my data. It removes your anonymous account, times and tracks.")]),
  [("¿Cómo se conduce?","Desliza para girar. Mantén y suelta en la zona dorada para el turbo."),("¿Cómo reporto una pista?","En Comunidad, abre el menú de la pista y elige Reportar pista o Bloquear creador.")],
  [("How do I drive?","Slide to steer. Hold and release in the gold zone for a boost."),("How do I report a track?","In Community, open the track menu and choose Report track or Block creator.")]),
"the-magic-world":("The Magic World",(
  [("Datos que recogemos","Ninguno. The Magic World no recoge, envía ni comparte datos personales. No tiene cuentas, anuncios, compras, chat ni herramientas de seguimiento."),
   ("Datos guardados en el dispositivo","Los personajes, con el nombre que les pongas, las casas y los ajustes se guardan en tu dispositivo. Nosotros no podemos verlos. Se borran al desinstalar el juego."),
   ("Copias de seguridad","Si haces copias de tu iPhone o iPad, la partida puede quedar incluida en ellas. Esas copias las gestionas tú con Apple.")],
  [("Data we collect","None. The Magic World does not collect, send or share personal data. It has no accounts, ads, purchases, chat or tracking tools."),
   ("Data kept on the device","Characters, with any names you give them, houses and settings are stored on your device. We cannot see them. They are deleted when you uninstall the game."),
   ("Backups","If you back up your iPhone or iPad, the saved game may be included. You manage those backups with Apple.")]),
  [("¿Cómo se juega?","Crea personajes, construye casas y decora sus habitaciones. Dales de comer, báñalos, acuéstalos y juega con ellos."),("¿Necesita internet?","No. Se juega sin conexión.")],
  [("How do I play?","Create characters, build houses and decorate their rooms. Feed them, wash them, put them to bed and play with them."),("Does it need internet?","No. It plays offline.")]),
}
CSS="body{font:17px/1.6 system-ui,sans-serif;max-width:42rem;margin:3rem auto;padding:0 1.2rem;color:#1d1d28;background:#fff}h1{line-height:1.2}h2{font-size:1.15rem;margin-top:1.8rem}a{color:#0b57c2}section+section{border-top:1px solid #ddd;margin-top:3rem;padding-top:1rem}@media(prefers-color-scheme:dark){body{background:#14141c;color:#ececf4}a{color:#8ab8ff}section+section{border-color:#333}}"
def page(t,body): return f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(t)}</title><style>{CSS}</style></head><body>{body}</body></html>\n'
def sec(lang,h,items,foot): return f'<section lang="{lang}"><h1>{html.escape(h)}</h1>'+"".join(f"<h2>{html.escape(a)}</h2><p>{html.escape(b)}</p>" for a,b in items)+foot+"</section>"
C=lambda es:f'<h2>{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>'
root=pathlib.Path(__file__).parent; links=""
for slug,(n,(pes,pen),ses,sen) in J.items():
    fes,fen=FECHAS.get(slug,FECHA)
    d=root/slug; (d/"privacidad").mkdir(parents=True,exist_ok=True)
    (d/"privacidad/index.html").write_text(page(f"Privacidad · {n}",sec("es",f"Política de privacidad de {n}",[("Vigencia",f"Desde el {fes}.")]+pes,C(1))+sec("en",f"{n} Privacy Policy",[("Effective date",fen+".")]+pen,C(0))))
    pv='<p><a href="privacidad/">Política de privacidad / Privacy policy</a></p>'
    (d/"index.html").write_text(page(f"Soporte · {n}",sec("es",f"Soporte de {n}",ses,C(1)+pv)+sec("en",f"{n} Support",sen,C(0))))
    links+=f'<li><a href="{slug}/">{html.escape(n)}</a></li>'
(root/"index.html").write_text(page("Juegos",f"<h1>Juegos</h1><p>Soporte y privacidad / Support and privacy</p><ul>{links}</ul>"))
