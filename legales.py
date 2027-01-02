"""Textos de soporte y privacidad registrados en App Store y Google Play.

No se borra ni se recorta nada de aquí sin revisar antes las fichas de las tiendas:
comprobar.py falla si una página pierde una frase que ya estaba publicada.
Cada entrada: (nombre, (privacidad es, en), soporte es, soporte en).
"""
MAIL = "info@dcgeeks.net"
FECHA = ("28 de diciembre de 2026", "December 28, 2026")
FECHAS = {"the-magic-world": ("30 de diciembre de 2026", "December 30, 2026")}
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

# LOOPAZO 1.0.0 no usa la red (API.enabled es falso). La política publicada describe funciones en línea:
# se conserva y se aclara antes a qué se aplica.
LOOPAZO_ACLARACION = (
    ("Versión 1.0.0: sin conexión", "Aclaración añadida el 2 de enero de 2027. La versión 1.0.0 no se conecta a internet: no crea cuentas, no envía datos y guarda tu avance y tus pistas solo en tu dispositivo. Lo que sigue sobre la cuenta anónima, las clasificaciones, los retos y las pistas de la comunidad describe funciones en línea que esa versión no incluye."),
    ("Version 1.0.0: offline", "Note added on January 2, 2027. Version 1.0.0 does not connect to the internet: it creates no accounts, sends no data, and keeps your progress and tracks only on your device. What follows about the anonymous account, leaderboards, challenges and community tracks describes online features that this version does not include."))

# Tablunko: textos de Buildtopia/Docs/web/tablunko (la app enlaza a tablunko/privacidad/).
TABLUNKO_PRIVACIDAD = (
[('En pocas palabras', ['Tablunko es un juego para niños y familias. No recoge ni envía datos personales, ni de niños ni de adultos.']),
 ('Vigencia y responsable', ['Vigente desde el 2 de enero de 2027. Tablunko es un juego de DC GEEKS para iPhone, iPad y Android.']),
 ('Datos que recogemos',
  ['Ninguno. El juego no pide nombre, edad, correo, fotos, contactos ni ubicación, y no usa la cámara ni el micrófono. No tiene cuentas, chat, anuncios, compras, estadísticas de uso ni herramientas de seguimiento de terceros, y no lee '
   'identificadores publicitarios.']),
 ('Datos que se quedan en el dispositivo',
  ['El juego funciona sin conexión y guarda en el dispositivo los mundos construidos, el avance, los perfiles (numerados, sin nombre), los ajustes y un registro técnico de errores. No los recibimos ni podemos verlos.',
   'El motor del juego (Unity) guarda además en el dispositivo un número aleatorio de instalación y otro de sesión. No contienen datos personales, el juego no los envía y se borran al desinstalarlo.',
   'Si un adulto tiene activada la copia de seguridad del dispositivo, por ejemplo la de iCloud o la de Google, esa copia puede incluir estos datos. La gestiona el proveedor del servicio según su propia política.']),
 ('Cómo borrarlos', ['En «Adultos» se puede borrar cada mundo o restablecer el perfil. Al desinstalar el juego se borra del dispositivo todo lo que guardó. Las copias de seguridad se borran desde los ajustes de Apple o de Google.']),
 ('Enlaces y control parental',
  ['El único enlace que sale del juego es el de esta política. Está en «Ajustes», detrás de una pregunta para adultos. Esta página es un sitio web: su proveedor de alojamiento puede registrar datos técnicos de la visita, como la dirección '
   'IP, según su propia política. Nosotros no usamos cookies ni estadísticas en ella.']),
 ('Apple y Google', ['Las tiendas tratan los datos de la descarga según sus políticas y pueden darnos cifras agregadas o informes de fallos si el dueño del dispositivo aceptó compartirlos. Esos informes no nos dicen quién es la persona.']),
 ('Niños', ['Como no recogemos datos personales de niños, no hay nada que consultar, corregir o borrar en nuestros sistemas. Si tienes dudas sobre la privacidad de tu hijo en el juego, escríbenos.']),
 ('Cambios', ['Si una versión futura cambia algo de lo anterior, actualizaremos esta página y su fecha antes de publicarla.']),
 ('Contacto', ['Si nos escribes, usamos tu correo solo para responderte.'])],
[('In short', ['Tablunko is a game for children and families. It does not collect or send personal data, from children or from adults.']),
 ('Effective date and who we are', ['Effective 2 January 2027. Tablunko is a game by DC GEEKS for iPhone, iPad and Android.']),
 ('Data we collect',
  ['None. The game does not ask for a name, age, email address, photos, contacts or location, and it does not use the camera or the microphone. It has no accounts, chat, ads, purchases, usage analytics or third-party tracking tools, and '
   'it does not read advertising identifiers.']),
 ('Data that stays on the device',
  ['The game works offline. It stores on the device the worlds that were built, the progress, the profiles (numbered, without names), the settings and a technical error log. We do not receive them and cannot see them.',
   'The game engine (Unity) also stores a random installation number and a random session number on the device. They contain no personal data, the game does not send them, and they are deleted when it is uninstalled.',
   'If an adult has turned on the backup of the device, such as iCloud or Google backup, that copy may include this data. It is handled by the provider of that service under its own policy.']),
 ('How to delete it', ['In “Adults” you can delete each world or reset the profile. Uninstalling the game deletes everything it stored on the device. Backups are deleted from the settings of Apple or Google.']),
 ('Links and parental gate',
  ['The only link that leaves the game is the one to this policy. It is in “Settings”, behind a question for adults. This page is a website: its hosting provider may log technical data about the visit, such as the IP address, under its '
   'own policy. We do not use cookies or analytics on it.']),
 ('Apple and Google', ['The stores handle download data under their own policies. They may give us aggregated figures, or crash reports if the owner of the device agreed to share them. Those reports do not tell us who the person is.']),
 ('Children', ['Because we do not collect personal data from children, there is nothing to review, correct or delete in our systems. If you have questions about your child’s privacy in the game, write to us.']),
 ('Changes', ['If a future version changes any of this, we will update this page and its date before releasing it.']),
 ('Contact', ['If you write to us, we use your address only to reply.'])])
TABLUNKO_SOPORTE = (
 [("¿No sabes qué hacer?","Toca el botón con el signo de interrogación: una mano muestra el siguiente paso."),("¿Quieres todas las piezas?","En «Ajustes», cambia el nivel de ayuda a «Inventor»."),("¿Quieres borrar un mundo?","En «Adultos», responde la pregunta y elige el mundo. No se puede recuperar.")],
 [("Not sure what to do?","Tap the button with the question mark: a hand shows the next step."),("Want all the pieces?","In “Settings”, change the help level to “Inventor”."),("Want to delete a world?","In “Adults”, answer the question and choose the world. It cannot be recovered.")])
