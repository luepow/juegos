"""Textos de las páginas de los juegos, en español e inglés. Los legales y de soporte están en legales.py.

tienda: solo enlaces a fichas comprobadas como públicas (buscar por bundle en itunes.apple.com/lookup).
controles: (icono, gesto, qué hace). Iconos en gen.py.
"""
ORDEN = ["gasjump", "mundos-aventura", "pipojump", "loopazo", "the-magic-world", "lumibop", "tablunko"]

SITIO = {
 "es": dict(
  titulo="Juegos de DC GEEKS", desc="Siete juegos para iPhone, iPad y Android, sin anuncios ni compras. Conoce a sus personajes, mira cómo se juegan y encuentra ayuda.",
  hero="¿A qué jugamos hoy?", sub="Siete juegos sin anuncios y sin compras. Dos ya están en App Store y cinco vienen en camino.", elige="Elige un personaje",
  saltar="Saltar al contenido", juegos="Juegos", familias="Para familias", ayuda="Ayuda", inicio="Todos los juegos",
  ya="Ya puedes jugarlos", ya_p="En App Store, gratis, para iPhone y iPad.", camino="Vienen en camino", camino_p="Todavía no están en ninguna tienda, pero ya se dejan ver.",
  ver="Conocer {}", tienda="Ver en App Store", pronto="En preparación", disponible="En App Store",
  fam="Para quien presta el teléfono", fam_p=["Ninguno de estos juegos tiene anuncios, compras ni chat. Todos se pueden jugar sin conexión.", "Casi todo se queda en el dispositivo. Hay dos excepciones: PipoJump envía un alias inventado y la puntuación a su ranking, y GasJump manda tu mejor puntaje a Game Center si has iniciado sesión en ese servicio de Apple."],
  tabla="Edad, soporte y privacidad de cada juego", th=["Juego", "Para quién", "Soporte", "Privacidad"], soporte="Soporte", privacidad="Privacidad", politica="Política de privacidad",
  que="Qué es", como="Cómo se juega", ficha="Ficha", capt="Así se ve", capt_nota="Capturas del juego.", mover="Desliza para ver más capturas",
  f=dict(edad="Edad", plat="Plataformas", idioma="Idiomas", conexion="Conexión", estado="Estado"), contacto="Contacto", escribe="¿Otra duda? Escríbenos a", otros="Otros juegos", pv_corto="Lee la política completa",
  pie="Este sitio no usa cookies, estadísticas ni recursos de terceros. El alojamiento (GitHub Pages) puede registrar datos técnicos de la visita.", otro="English", otro_l="en", volver="Volver a {}",
  e404="Aquí no hay plataforma", e404_p="La página que buscas no existe o cambió de sitio.", tienda_nota="Abre la ficha en App Store"),
 "en": dict(
  titulo="Games by DC GEEKS", desc="Seven games for iPhone, iPad and Android with no ads and no purchases. Meet the characters, see how each one plays and find help.",
  hero="What shall we play today?", sub="Seven games with no ads and no purchases. Two are on the App Store now and five are on their way.", elige="Pick a character",
  saltar="Skip to content", juegos="Games", familias="For families", ayuda="Help", inicio="All games",
  ya="Ready to play", ya_p="On the App Store, free, for iPhone and iPad.", camino="On their way", camino_p="Not in any store yet, but here is a first look.",
  ver="Meet {}", tienda="View on the App Store", pronto="In the works", disponible="On the App Store",
  fam="For whoever lends the phone", fam_p=["None of these games has ads, purchases or chat. All of them can be played offline.", "Almost everything stays on the device. There are two exceptions: PipoJump sends a made-up alias and the score to its ranking, and GasJump sends your best score to Game Center if you are signed in to that Apple service."],
  tabla="Age, support and privacy for each game", th=["Game", "Who it is for", "Support", "Privacy"], soporte="Support", privacidad="Privacy", politica="Privacy policy",
  que="What it is", como="How to play", ficha="Details", capt="What it looks like", capt_nota="Screens from the game.", mover="Swipe to see more screens",
  f=dict(edad="Age", plat="Platforms", idioma="Languages", conexion="Connection", estado="Status"), contacto="Contact", escribe="Another question? Write to", otros="Other games", pv_corto="Read the full policy",
  pie="This site uses no cookies, analytics or third-party resources. The host (GitHub Pages) may log technical data about the visit.", otro="Español", otro_l="es", volver="Back to {}",
  e404="No platform here", e404_p="The page you are looking for does not exist or has moved.", tienda_nota="Opens the App Store page"),
}

JUEGOS = {
"gasjump": dict(nombre="GasJump", alto=3, tienda=None, es=dict(
  lema="Salta con mucho gas", gancho="Come, recarga gas y sal disparado antes de que el chef te alcance.",
  que=["Tu personaje salta impulsado por su propio gas. Cada salto gasta un poco y la comida lo recarga, así que hay que comer bien y saltar mejor.", "Son 15 niveles repartidos en tres mundos, con un chef de resorte esperando al final de cada uno. También hay un modo infinito para superar tu récord, cinco personajes y tres dificultades."],
  controles=[("toque", "Toca", "Salta. También en el aire."), ("freno", "Botón ◀", "Frena un momento para medir el salto.")],
  edad="Humor de gases y golpes de caricatura. Clasificación por confirmar en las tiendas.", edad_c="Familias que se ríen de un buen gas", plat="iPhone y iPad con iOS 15 o posterior. Android 6 o posterior.", idioma="Español e inglés", con="Se juega sin conexión",
  pv="GasJump no recoge datos. Si has iniciado sesión en Game Center, ese servicio de Apple recibe tu mejor puntaje.",
  alt={"02-pradera":"Pepo salta sobre un hueco en la pradera, con monedas y un pastel al lado","03-dulces":"Chispa salta junto a un chef con resorte en el Mundo Dulce","04-lava":"Luna salta en el Desierto de Lava hacia una estrella","05-jefe":"Kiko se enfrenta al chef jefe, que lanza un tomate","01-personajes":"Pantalla para elegir entre cinco personajes","06-mapa":"Mapa con los tres mundos y las estrellas ganadas"}), en=dict(
  lema="Jump on your own gas", gancho="Eat, refill your gas and blast off before the chef gets you.",
  que=["Your character jumps on its own gas. Every jump burns some and food fills you up again, so eat well and jump better.", "There are 15 levels across three worlds, with a spring-loaded chef waiting at the end of each one. There is also an endless mode to beat your best score, five characters and three difficulty settings."],
  controles=[("toque", "Tap", "Jump. In mid-air too."), ("freno", "◀ button", "Brake for a moment to time the jump.")],
  edad="Fart jokes and cartoon bumps. Store rating still to be confirmed.", edad_c="Families who laugh at a good fart", plat="iPhone and iPad with iOS 15 or later. Android 6 or later.", idioma="Spanish and English", con="Plays offline",
  pv="GasJump collects no data. If you are signed in to Game Center, that Apple service receives your best score.",
  alt={"02-pradera":"Pepo jumps over a gap in the meadow, with coins and a cake nearby","03-dulces":"Chispa jumps next to a spring-loaded chef in Candy World","04-lava":"Luna jumps towards a star in the Lava Desert","05-jefe":"Kiko faces the boss chef, who throws a tomato","01-personajes":"Screen to choose one of five characters","06-mapa":"Map with the three worlds and the stars earned"})),
"mundos-aventura": dict(nombre="Mundos Aventura", alto=5, tienda=None, es=dict(
  lema="Cinco mundos y un conejo valiente", gancho="Tuny corre por el bosque, nada con los peces, vuela entre nubes y flota entre planetas.",
  que=["Acompaña a Tuny, el conejo, por 25 niveles que se abren poco a poco. El mundo avanza cuando tú caminas, y siempre puedes volver atrás por lo que se te pasó.", "Al final de cada mundo espera un guardián. En el camino hay ocho amigos por conseguir, escudo, imán, alas y estrellas para lanzar. Las voces nombran colores, números y objetos en español."],
  controles=[("palanca", "Palanca", "Camina, retrocede, trepa y se agacha."), ("boton", "Botón verde", "Salta. En el agua y el aire, da un impulso."), ("estrella", "Botón de estrella", "Lanza estrellas cuando ya las consigues.")],
  edad="Pensado para niños y niñas de 3 a 6 años, con tres modos de juego para ajustar la dificultad.", edad_c="De 3 a 6 años", plat="iPhone y iPad con iOS 15 o posterior. Android 7 o posterior.", idioma="Español", con="Se juega sin conexión",
  pv="Mundos Aventura no recoge datos. El avance se guarda solo en el dispositivo.",
  mundos=[("bosque","Bosque","Se corre y se salta","run"),("dulces","Dulces","Se rebota en gelatina","jump"),("submarino","Submarino","Se nada","swim"),("nubes","Nubes","Se vuela","fly"),("planetas","Planetas","Se flota sin gravedad","fly")],
  mundos_t="En cada mundo se juega distinto", mundos_n="Dibujos de los fondos del juego.",
  alt={"01-mapa":"Mapa de islas con los cinco mundos","02-bosque":"Tuny corre junto a un búho dormido, con gemas y manzanas sobre plataformas de hierba","03-dulces":"Tuny corre frente a una tetera gigante hacia una laguna rosada con galletas","04-submarino":"Tuny nada dentro de una burbuja sobre una ballena dormida","05-nubes":"Tuny vuela con alas hacia una fila de monedas, sobre un molinillo de colores","06-planetas":"Tuny flota junto a un platillo volador con un extraterrestre"}), en=dict(
  lema="Five worlds and one brave bunny", gancho="Tuny runs through the forest, swims with the fish, flies among clouds and floats between planets.",
  que=["Join Tuny the bunny through 25 levels that open up step by step. The world moves when you walk, and you can always go back for whatever you missed.", "A guardian waits at the end of each world. Along the way there are eight friends to find, a shield, a magnet, wings and stars to throw. The voices name colours, numbers and objects in Spanish."],
  controles=[("palanca", "Stick", "Walk, go back, climb and duck."), ("boton", "Green button", "Jump. In water and air, it gives a push."), ("estrella", "Star button", "Throw stars once you have them.")],
  edad="Made for children aged 3 to 6, with three play modes to adjust the difficulty.", edad_c="Ages 3 to 6", plat="iPhone and iPad with iOS 15 or later. Android 7 or later.", idioma="Spanish (text and voices)", con="Plays offline",
  pv="Mundos Aventura collects no data. Progress is stored only on the device.",
  mundos=[("bosque","Forest","Run and jump","run"),("dulces","Candy","Bounce on jelly","jump"),("submarino","Underwater","Swim","swim"),("nubes","Clouds","Fly","fly"),("planetas","Planets","Float in zero gravity","fly")],
  mundos_t="Every world plays differently", mundos_n="Background artwork from the game.",
  alt={"01-mapa":"Island map with the five worlds","02-bosque":"Tuny runs past a sleeping owl, with gems and apples on grassy platforms","03-dulces":"Tuny runs past a giant teapot towards a pink lagoon with cookies","04-submarino":"Tuny swims inside a bubble above a sleeping whale","05-nubes":"Tuny flies with wings towards a row of coins, above a colourful pinwheel","06-planetas":"Tuny floats beside a flying saucer with an alien"})),
"pipojump": dict(nombre="PipoJump", alto=2, tienda="https://apps.apple.com/app/id6852208628", capturas_solo_es=True,
  soporte_oficial="https://pipojump.rork.app/support", privacidad_oficial="https://pipojump.rork.app/privacy", es=dict(
  lema="Saltos en familia", gancho="Un zorro, 18 niveles y un muro que se derrumba detrás de ti.",
  que=["Pipo salta, planea y rebota por un bosque, una playa y un reino de nubes. Al final de cada mundo hay que tocar las campanas para alegrar a una nube de mal humor.", "En el Modo Colapso el suelo se desmorona y cada metro cuenta. Dos personas pueden jugar en el mismo dispositivo, cada una con sus botones."],
  controles=[("flechas", "Flechas", "Camina a los lados."), ("arriba", "Botón de salto", "Salta. Tócalo otra vez en el aire para el doble salto."), ("mantener", "Mantén el salto", "Planea para caer despacio.")],
  edad="4+ en App Store. Tres niveles de ayuda: Peque (3 a 5 años), Niño (6 a 9) y Pro (10 o más).", edad_c="Desde 3 años", plat="iPhone y iPad con iOS 18 o posterior. La versión de Android está en preparación.", idioma="Español e inglés", con="Se juega sin conexión. Solo el ranking usa internet",
  pv="PipoJump guarda en su servidor, para el ranking, un alias generado por el juego, la puntuación, el modo, la fecha y el código de familia. No pide nombres, correo ni ubicación.",
  nota="Capturas de la versión 1.2.0, que aún no está en la tienda. La que se descarga hoy puede verse distinta.",
  faq=[("¿Cómo juegan dos personas?", "Con el modo de dos jugadores: cada lado de la pantalla tiene sus propios botones."), ("¿Necesita internet?", "No para jugar. Solo el ranking y el reto familiar usan la conexión."), ("¿Cómo borro puntuaciones del ranking?", "Escríbenos desde la página de soporte de PipoJump e indica el alias del juego. No envíes datos personales de menores.")],
  alt={"4-jefe":"Pipo frente a una nube gruñona con tres campanas","2-playa":"Pipo cruza plataformas en la playa, frente a un faro","3-nubes":"Pipo vuela sobre nubes rosadas con castillos flotantes","5-dos-jugadores":"Dos personajes juegan a la vez, cada uno con sus botones","1-bosque":"Pipo salta en el bosque junto a carteles que enseñan a jugar","6-modo-colapso":"El muro de piedra avanza detrás de Pipo"}), en=dict(
  lema="A jumping game for the family", gancho="One fox, 18 levels and a wall crumbling right behind you.",
  que=["Pipo jumps, glides and bounces through a forest, a beach and a cloud kingdom. At the end of each world you ring the bells to cheer up a grumpy cloud.", "In Collapse Mode the ground falls apart and every meter counts. Two people can play on the same device, each with their own buttons."],
  controles=[("flechas", "Arrows", "Walk left and right."), ("arriba", "Jump button", "Jump. Tap it again in mid-air for a double jump."), ("mantener", "Hold jump", "Glide to come down slowly.")],
  edad="4+ on the App Store. Three help levels: Little (ages 3 to 5), Kid (6 to 9) and Pro (10 and up).", edad_c="Ages 3 and up", plat="iPhone and iPad with iOS 18 or later. The Android version is in the works.", idioma="Spanish and English", con="Plays offline. Only the ranking uses the internet",
  pv="For the ranking, PipoJump's server stores an alias made up by the game, the score, the mode, the date and the family code. It asks for no names, email or location.",
  nota="Screens from version 1.2.0 in Spanish, which is not in the store yet. The one you download today may look different.",
  faq=[("How do two people play?", "Use the two-player mode: each side of the screen has its own buttons."), ("Does it need internet?", "Not to play. Only the ranking and the family challenge use the connection."), ("How do I delete scores from the ranking?", "Write to us from the PipoJump support page and include the in-game alias. Please do not send children's personal data.")],
  alt={"4-jefe":"Pipo faces a grumpy cloud with three bells","2-playa":"Pipo crosses platforms on the beach in front of a lighthouse","3-nubes":"Pipo glides over pink clouds with floating castles","5-dos-jugadores":"Two characters play at once, each with their own buttons","1-bosque":"Pipo jumps in the forest next to signs that teach how to play","6-modo-colapso":"The stone wall advances behind Pipo"})),
"loopazo": dict(nombre="LOOPAZO", alto=4, tienda=None, es=dict(
  lema="Carreras en loops de neón", gancho="Mantén, suelta en la zona dorada y sal disparado por un loop gigante.",
  que=["Se corre con un solo dedo contra siete rivales controlados por el juego. Si llegas al loop con velocidad y sueltas a tiempo, es un LOOPAZO.", "Hay quince pistas en tres mundos: neón al atardecer, islas flotantes y un volcán de cristal. Con el editor unes rectas, loops, tirabuzones e imanes para inventar las tuyas, y al final puedes ver la repetición desde varias cámaras."],
  controles=[("mantener", "Mantén pulsado", "Carga el turbo."), ("soltar", "Suelta en la zona dorada", "Sale disparado."), ("deslizar", "Desliza", "Gira a los lados.")],
  edad="Carreras sin violencia. Clasificación por confirmar en las tiendas.", edad_c="Quien quiera ir rápido", plat="iPhone y iPad con iOS 18 o posterior. Android 8 o posterior.", idioma="Español e inglés", con="Se juega sin conexión",
  pv="La versión 1.0.0 de LOOPAZO no se conecta a internet ni recoge datos.",
  alt={"neon":"Carrera entre rascacielos encendidos al atardecer","islas":"La cápsula acelera entre islas flotantes","volcan":"Pista sobre ríos de lava","loop":"La cápsula sube por un loop gigante","editor":"Editor para crear pistas pieza a pieza","garaje":"Garaje con cápsulas y estelas por desbloquear"}), en=dict(
  lema="One-finger neon loop racing", gancho="Hold, release in the gold zone and blast off through a giant loop.",
  que=["You race with one finger against seven rivals run by the game. Reach the loop with enough speed, release on time, and that's a LOOPAZO.", "There are fifteen tracks in three worlds: neon sunset, sky islands and a crystal volcano. In the builder you snap together straights, loops, corkscrews and magnets to invent your own, and afterwards you can watch the replay from several cameras."],
  controles=[("mantener", "Hold", "Charge the turbo."), ("soltar", "Release in the gold zone", "Blast off."), ("deslizar", "Slide", "Steer left and right.")],
  edad="Racing with no violence. Store rating still to be confirmed.", edad_c="Anyone who likes going fast", plat="iPhone and iPad with iOS 18 or later. Android 8 or later.", idioma="Spanish and English", con="Plays offline",
  pv="LOOPAZO version 1.0.0 does not connect to the internet and collects no data.",
  alt={"neon":"Race between glowing skyscrapers at sunset","islas":"The capsule speeds between floating islands","volcan":"A track above rivers of lava","loop":"The capsule climbs a giant loop","editor":"Builder for making tracks piece by piece","garaje":"Garage with capsules and trails to unlock"})),
"the-magic-world": dict(nombre="The Magic World", alto=2, tienda=None, es=dict(
  lema="Casa de muñecas y personajes", gancho="Crea una familia, decora seis casas y cuida a todos sin prisa.",
  que=["Es una casa de muñecas digital. No hay puntuación ni niveles: cada niño inventa su historia.", "Se crean hasta seis personajes, de bebé a abuelo, con su peinado, su ropa y su nombre. Cada casa tiene cocina, baño, dormitorio y cuarto de juegos para decorar. Cuando alguien tiene todo lo que necesita, hay fiesta con confeti."],
  controles=[("toque", "Toca", "Los muebles y juguetes responden."), ("arrastrar", "Arrastra", "Lleva comida, personajes y muebles a donde quieras.")],
  edad="Pensado para niños que juegan a las casitas, solos o en familia. Clasificación por confirmar en las tiendas.", edad_c="Niños y niñas que inventan historias", plat="iPhone y iPad con iOS 18 o posterior. Android 7 o posterior.", idioma="Español e inglés", con="Se juega sin conexión",
  pv="The Magic World no recoge datos. Los personajes, sus nombres y las casas se guardan solo en el dispositivo.",
  alt={"01-pueblo":"Pueblo con casas en forma de fresa, árbol y castillo","02-cocina":"La familia en la cocina con fruta, pizza y pastel","03-bano":"Una niña en la bañera con espuma y un niño en la ducha","04-dormitorio":"Dos personajes duermen mientras la familia los acompaña","05-creador":"Creador de personajes con ropa y colores","06-cohete":"Cuarto de juegos con piscina de pelotas y tobogán"}), en=dict(
  lema="Dollhouse and character maker", gancho="Create a family, decorate six houses and take care of everyone at your own pace.",
  que=["It is a digital dollhouse. There are no scores and no levels: every child makes up their own story.", "You create up to six characters, from baby to grandparent, each with their own hair, clothes and name. Every house has a kitchen, bathroom, bedroom and playroom to decorate. When someone has everything they need, it's confetti time."],
  controles=[("toque", "Tap", "Furniture and toys react."), ("arrastrar", "Drag", "Take food, characters and furniture wherever you like.")],
  edad="Made for children who like playing house, alone or with family. Store rating still to be confirmed.", edad_c="Children who make up stories", plat="iPhone and iPad with iOS 18 or later. Android 7 or later.", idioma="Spanish and English", con="Plays offline",
  pv="The Magic World collects no data. Characters, their names and the houses are stored only on the device.",
  alt={"01-pueblo":"Village with houses shaped like a strawberry, a tree and a castle","02-cocina":"The family in the kitchen with fruit, pizza and cake","03-bano":"A girl in a bubble bath and a boy in the shower","04-dormitorio":"Two characters sleep while the family keeps them company","05-creador":"Character maker with clothes and colors","06-cohete":"Playroom with a ball pit and a slide"})),
"lumibop": dict(nombre="Lumibop", alto=4, tienda="https://apps.apple.com/app/id6852256380", es=dict(
  lema="Junta tres y enciende la música", gancho="Cada fusión despierta una capa nueva de la canción.",
  que=["Los Lumis llegan por la cinta buscando amigos. Juntas tres iguales y se fusionan en uno grande; juntas tres grandes y sale un gigante. Con cada combo entran el bajo, la batería y la melodía.", "Son 40 niveles en cuatro mundos, un reto diario, un modo zen sin derrota y un álbum con 24 Lumis para coleccionar. Cada Lumi tiene su propia forma, así que no hace falta distinguir los colores."],
  controles=[("toque", "Toca un Lumi", "Lo eliges de la cinta."), ("nido", "Toca un nido", "Lo envías allí. Tres iguales se fusionan.")],
  edad="4+ en App Store.", edad_c="Desde 4 años", plat="iPhone y iPad con iOS 18 o posterior. La versión de Android está en preparación.", idioma="Español e inglés", con="Se juega sin conexión",
  pv="Lumibop no recoge datos. El avance se guarda solo en el dispositivo.",
  nota="Capturas de la versión de Android, en preparación. En iPhone y iPad el juego es el mismo.",
  alt={"2-bosque":"Nivel del Bosque Neón con Lumis en la cinta y los nidos","3-arrecife":"Nivel del Arrecife con un nido a punto de fusionar","4-ciudad":"Nivel de la Ciudad Nocturna","5-espacio":"Nivel del Espacio","1-inicio":"Pantalla de inicio con niveles, reto diario, zen y álbum","6-album":"Álbum de Lumis coleccionados"}), en=dict(
  lema="Match three and light up the music", gancho="Every merge wakes up a new layer of the song.",
  que=["Lumis ride in on the belt, looking for friends. Bring three of a kind together and they merge into a big one; merge three big ones and you get a giant. With each combo the bass, the drums and the melody join in.", "There are 40 levels in four worlds, a daily puzzle, a zen mode with no losing and an album with 24 Lumis to collect. Each Lumi has its own shape, so you never have to rely on color."],
  controles=[("toque", "Tap a Lumi", "Pick it from the belt."), ("nido", "Tap a nest", "Send it there. Three of a kind merge.")],
  edad="4+ on the App Store.", edad_c="Ages 4 and up", plat="iPhone and iPad with iOS 18 or later. The Android version is in the works.", idioma="Spanish and English", con="Plays offline",
  pv="Lumibop collects no data. Progress is stored only on the device.",
  nota="Screens from the Android version, in the works. The game is the same on iPhone and iPad.",
  alt={"2-bosque":"Neon Forest level with Lumis on the belt and in the nests","3-arrecife":"Reef level with a nest about to merge","4-ciudad":"Night City level","5-espacio":"Space level","1-inicio":"Home screen with levels, daily, zen and album","6-album":"Album of collected Lumis"})),
"tablunko": dict(nombre="Tablunko", alto=3, tienda=None, es=dict(
  lema="Imagina, construye y dale vida", gancho="Completa el puente, levanta un castillo y sal a caminar por él.",
  que=["El coche quiere llegar a la casa, pero falta una pieza. Colócala, pulsa Probar y míralo cruzar.", "Después viene lo bueno: apilar cubos, placas y techos en 3D hasta tener tu propio mundo, y recorrerlo a pie con Bobby, el robot guía, que te señala dónde están las cinco estrellas. Caben tres mundos guardados."],
  controles=[("toque", "Toca", "Coloca la pieza que elegiste."), ("palanca", "Palanca", "Camina por lo que construiste."), ("arriba", "Botón Saltar", "Sube a tus construcciones.")],
  edad="Pensado para niños de 6 a 8 años. Con la ayuda guiada, también para más pequeños.", edad_c="De 6 a 8 años", plat="iPhone, iPad y Android.", idioma="Español, inglés, portugués, francés, italiano y alemán", con="Se juega sin conexión",
  pv="Tablunko no recoge datos. Los mundos se guardan solo en el dispositivo.",
  alt={"5-explorar":"Paseo por un castillo de cubos junto a Bobby, el robot","2-mision":"Una mano muestra dónde colocar la pieza que falta en el puente","3-coche-cruzando":"El coche rojo cruza el puente terminado","4-taller":"Taller con cubos de colores para construir","1-inicio":"Pantalla de inicio con misión, construir y tres mundos"}), en=dict(
  lema="Imagine, build, bring to life", gancho="Complete the bridge, raise a castle and walk around in it.",
  que=["The car wants to reach the house, but a piece is missing. Place it, tap Try it and watch the car cross.", "Then comes the best part: stacking cubes, tiles and roofs in 3D until you have a world of your own, and walking through it with Bobby, the robot guide, who points at the five stars. You can keep three worlds."],
  controles=[("toque", "Tap", "Place the piece you picked."), ("palanca", "Stick", "Walk around what you built."), ("arriba", "Jump button", "Climb onto your buildings.")],
  edad="Made for children aged 6 to 8. With guided help, younger ones can play too.", edad_c="Ages 6 to 8", plat="iPhone, iPad and Android.", idioma="Spanish, English, Portuguese, French, Italian and German", con="Plays offline",
  pv="Tablunko collects no data. Worlds are stored only on the device.",
  alt={"5-explorar":"A walk through a castle made of cubes next to Bobby the robot","2-mision":"A hand shows where to place the missing bridge piece","3-coche-cruzando":"The red car crosses the finished bridge","4-taller":"Workshop with colored cubes to build with","1-inicio":"Home screen with mission, build and three worlds"})),
}
