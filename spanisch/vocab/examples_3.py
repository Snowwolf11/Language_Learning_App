"""Beispielsätze Stufe 3.  Format: Wort || spanischer Satz || deutsche Übersetzung"""

RAW = """
la empresa || Trabajo en una empresa pequeña. || Ich arbeite in einem kleinen Unternehmen.
el jefe || Mi jefe está de vacaciones. || Mein Chef ist im Urlaub.
el sueldo || El sueldo no es muy alto. || Das Gehalt ist nicht sehr hoch.
la reunión || Tengo una reunión a las diez. || Ich habe um zehn eine Besprechung.
el ordenador || Mi ordenador es muy lento. || Mein Computer ist sehr langsam.
la pantalla || La pantalla está rota. || Der Bildschirm ist kaputt.
el correo electrónico || Te mando un correo electrónico. || Ich schicke dir eine E-Mail.
la carta || He recibido una carta del banco. || Ich habe einen Brief von der Bank bekommen.
el periódico || Leo el periódico cada mañana. || Ich lese jeden Morgen die Zeitung.
la noticia || ¡Qué buena noticia! || Was für eine gute Nachricht!
el precio || El precio es demasiado alto. || Der Preis ist zu hoch.
la cuenta || La cuenta, por favor. || Die Rechnung, bitte.
el billete || Un billete de ida y vuelta, por favor. || Eine Hin- und Rückfahrkarte, bitte.
la maleta || Mi maleta pesa mucho. || Mein Koffer ist sehr schwer.
el paraguas || Coge el paraguas, va a llover. || Nimm den Regenschirm mit, es wird regnen.
las gafas || No veo nada sin gafas. || Ohne Brille sehe ich nichts.
el reloj || Mi reloj no funciona. || Meine Uhr funktioniert nicht.
el cuchillo || El cuchillo no corta. || Das Messer schneidet nicht.
el tenedor || Falta un tenedor. || Es fehlt eine Gabel.
la cuchara || La sopa se come con cuchara. || Suppe isst man mit dem Löffel.
el plato || Lava los platos, por favor. || Spül bitte die Teller.
el vaso || Un vaso de agua, por favor. || Ein Glas Wasser, bitte.
la botella || Compramos una botella de vino. || Wir kaufen eine Flasche Wein.
la nevera || La leche está en la nevera. || Die Milch ist im Kühlschrank.
el suelo || El vaso está en el suelo. || Das Glas liegt auf dem Boden.
la pared || Hay un cuadro en la pared. || An der Wand hängt ein Bild.
el techo || El techo es muy alto. || Die Decke ist sehr hoch.
la escalera || Sube por la escalera. || Geh die Treppe hoch.
el jardín || Cenamos en el jardín. || Wir essen im Garten zu Abend.
el vecino || Mi vecino es muy ruidoso. || Mein Nachbar ist sehr laut.
el abuelo || Mi abuelo tiene noventa años. || Mein Großvater ist neunzig Jahre alt.
el tío || Mi tío vive en Argentina. || Mein Onkel wohnt in Argentinien.
el primo || Mi primo viene a cenar. || Mein Cousin kommt zum Abendessen.
la boda || La boda es en junio. || Die Hochzeit ist im Juni.
el cumpleaños || ¡Feliz cumpleaños! || Alles Gute zum Geburtstag!
el regalo || Gracias por el regalo. || Danke für das Geschenk.
la fiesta || La fiesta es en mi casa. || Die Party ist bei mir zu Hause.
la canción || Me encanta esta canción. || Ich liebe dieses Lied.
la película || La película dura dos horas. || Der Film dauert zwei Stunden.
el cuadro || Este cuadro es de Goya. || Dieses Gemälde ist von Goya.
el idioma || Hablo tres idiomas. || Ich spreche drei Sprachen.
la isla || Mallorca es una isla preciosa. || Mallorca ist eine wunderschöne Insel.
el bosque || Paseamos por el bosque. || Wir gehen im Wald spazieren.
el lago || Nadamos en el lago. || Wir schwimmen im See.
el cielo || El cielo está despejado. || Der Himmel ist klar.
la luna || Hoy hay luna llena. || Heute ist Vollmond.
la estrella || Se ven muchas estrellas. || Man sieht viele Sterne.
el viento || Hace mucho viento. || Es ist sehr windig.
la nube || No hay ni una nube. || Es gibt keine einzige Wolke.
olvidar || He olvidado las llaves. || Ich habe die Schlüssel vergessen.
recordar || No recuerdo su nombre. || Ich erinnere mich nicht an seinen Namen.
elegir || Elige un color. || Wähle eine Farbe.
decidir || Todavía no he decidido. || Ich habe mich noch nicht entschieden.
cambiar || Quiero cambiar de trabajo. || Ich will den Job wechseln.
mostrar || Te muestro las fotos. || Ich zeige dir die Fotos.
prestar || ¿Me prestas tu bici? || Leihst du mir dein Fahrrad?
devolver || Te devuelvo el libro mañana. || Ich gebe dir das Buch morgen zurück.
pagar || Pago yo. || Ich bezahle.
vender || Vendemos la casa. || Wir verkaufen das Haus.
ganar || ¿Quién ha ganado? || Wer hat gewonnen?
perder || He perdido mi móvil. || Ich habe mein Handy verloren.
romper || El niño rompió el vaso. || Das Kind hat das Glas zerbrochen.
arreglar || ¿Puedes arreglar la bici? || Kannst du das Fahrrad reparieren?
limpiar || Limpio la casa los sábados. || Samstags putze ich das Haus.
lavar || Tengo que lavar el coche. || Ich muss das Auto waschen.
preparar || Preparo la cena. || Ich bereite das Abendessen zu.
probar || ¿Quieres probar la paella? || Möchtest du die Paella probieren?
intentar || Voy a intentarlo otra vez. || Ich versuche es noch einmal.
conseguir || ¡Lo hemos conseguido! || Wir haben es geschafft!
creer || No te creo. || Ich glaube dir nicht.
sentir || Lo siento mucho. || Es tut mir sehr leid.
mentir || No me mientas. || Lüg mich nicht an.
reír || Nos reímos mucho. || Wir haben viel gelacht.
llorar || El bebé llora. || Das Baby weint.
tranquilo || Es un barrio muy tranquilo. || Es ist ein sehr ruhiges Viertel.
ruidoso || El bar es demasiado ruidoso. || Die Bar ist zu laut.
peligroso || Es peligroso nadar aquí. || Es ist gefährlich, hier zu schwimmen.
seguro || ¿Estás seguro? || Bist du sicher?
ocupado || Estoy muy ocupado hoy. || Ich bin heute sehr beschäftigt.
libre || ¿Está libre esta silla? || Ist dieser Stuhl frei?
listo || ¿Estás listo? || Bist du fertig?
aburrido || La película es aburrida. || Der Film ist langweilig.
divertido || Fue una noche muy divertida. || Es war ein sehr lustiger Abend.
simpático || Tu novio es muy simpático. || Dein Freund ist sehr nett.
amable || Es usted muy amable. || Sie sind sehr freundlich.
tímido || Es un niño muy tímido. || Er ist ein sehr schüchternes Kind.
orgulloso || Estoy orgulloso de ti. || Ich bin stolz auf dich.
nervioso || Estoy nervioso por el examen. || Ich bin wegen der Prüfung nervös.
enfadado || ¿Estás enfadado conmigo? || Bist du sauer auf mich?
preocupado || Estoy preocupado por mi madre. || Ich mache mir Sorgen um meine Mutter.
mojado || Tengo los pies mojados. || Ich habe nasse Füße.
seco || El clima es muy seco. || Das Klima ist sehr trocken.
oscuro || La habitación es muy oscura. || Das Zimmer ist sehr dunkel.
claro || ¡Claro que sí! || Na klar!
a menudo || Voy a menudo al cine. || Ich gehe oft ins Kino.
a veces || A veces cocino yo. || Manchmal koche ich.
casi || Son casi las diez. || Es ist fast zehn.
quizás || Quizás vaya mañana. || Vielleicht gehe ich morgen.
juntos || Vamos juntos. || Wir gehen zusammen.
solo || Vivo solo. || Ich wohne allein.
otra vez || ¡Otra vez llegas tarde! || Du kommst schon wieder zu spät!
enseguida || Vuelvo enseguida. || Ich bin gleich zurück.
por fin || ¡Por fin es viernes! || Endlich ist Freitag!
despacio || Habla más despacio, por favor. || Sprich bitte langsamer.
la almohada || Esta almohada es muy blanda. || Dieses Kissen ist sehr weich.
la manta || ¿Me das otra manta? || Gibst du mir noch eine Decke?
la sábana || Cambio las sábanas cada semana. || Ich wechsle die Bettlaken jede Woche.
el cajón || Las tijeras están en el cajón. || Die Schere ist in der Schublade.
la estantería || Los libros están en la estantería. || Die Bücher stehen im Regal.
la alfombra || El perro duerme en la alfombra. || Der Hund schläft auf dem Teppich.
la cortina || Cierra las cortinas. || Zieh die Vorhänge zu.
el grifo || El grifo gotea. || Der Wasserhahn tropft.
el fregadero || Los platos están en el fregadero. || Die Teller stehen in der Spüle.
el horno || La pizza está en el horno. || Die Pizza ist im Ofen.
el microondas || Calienta la leche en el microondas. || Wärm die Milch in der Mikrowelle auf.
la lavadora || La lavadora no funciona. || Die Waschmaschine funktioniert nicht.
la sartén || Pon aceite en la sartén. || Gib Öl in die Pfanne.
la olla || La sopa está en la olla. || Die Suppe ist im Topf.
la taza || Una taza de té, por favor. || Eine Tasse Tee, bitte.
el enchufe || ¿Dónde hay un enchufe? || Wo ist eine Steckdose?
la bombilla || Hay que cambiar la bombilla. || Man muss die Glühbirne wechseln.
el cubo || Pon la basura en el cubo. || Wirf den Müll in den Eimer.
la escoba || ¿Dónde está la escoba? || Wo ist der Besen?
las tijeras || ¿Me pasas las tijeras? || Reichst du mir die Schere?
la aguja || Necesito aguja e hilo. || Ich brauche Nadel und Faden.
el hilo || El hilo es demasiado corto. || Der Faden ist zu kurz.
el botón || Se me ha caído un botón. || Mir ist ein Knopf abgegangen.
la cremallera || La cremallera está rota. || Der Reißverschluss ist kaputt.
el bolsillo || Tengo las llaves en el bolsillo. || Ich habe die Schlüssel in der Tasche.
la mochila || Llevo la comida en la mochila. || Ich habe das Essen im Rucksack.
el monedero || He perdido el monedero. || Ich habe mein Portemonnaie verloren.
la tarjeta || ¿Puedo pagar con tarjeta? || Kann ich mit Karte zahlen?
el pasaporte || No olvides el pasaporte. || Vergiss den Reisepass nicht.
el carné de conducir || Todavía no tengo carné de conducir. || Ich habe noch keinen Führerschein.
la frontera || Cruzamos la frontera con Francia. || Wir überqueren die Grenze nach Frankreich.
la aduana || Pasamos por la aduana. || Wir gehen durch den Zoll.
el equipaje || ¿Cuánto equipaje lleva? || Wie viel Gepäck haben Sie?
la reserva || Tengo una reserva a nombre de Müller. || Ich habe eine Reservierung auf den Namen Müller.
el vuelo || El vuelo sale con retraso. || Der Flug hat Verspätung.
el asiento || ¿Está ocupado este asiento? || Ist dieser Platz besetzt?
el horario || ¿Cuál es el horario de la tienda? || Was sind die Öffnungszeiten des Ladens?
la salida || La salida está a la izquierda. || Der Ausgang ist links.
la entrada || Te espero en la entrada. || Ich warte am Eingang auf dich.
la llegada || La hora de llegada es a las seis. || Die Ankunftszeit ist sechs Uhr.
el mapa || Mira en el mapa. || Schau auf der Karte nach.
la gasolina || Tenemos que poner gasolina. || Wir müssen tanken.
la rueda || Hemos pinchado una rueda. || Wir haben einen Platten.
el camión || El camión es muy grande. || Der Lastwagen ist sehr groß.
la moto || Voy en moto al trabajo. || Ich fahre mit dem Motorrad zur Arbeit.
la costa || Pasamos el verano en la costa. || Wir verbringen den Sommer an der Küste.
el turista || Hay muchos turistas en verano. || Im Sommer gibt es viele Touristen.
el recuerdo || Te traigo un recuerdo de Perú. || Ich bringe dir ein Souvenir aus Peru mit.
la excursión || Mañana hacemos una excursión. || Morgen machen wir einen Ausflug.
el paisaje || ¡Qué paisaje tan bonito! || Was für eine schöne Landschaft!
el empleo || Busco empleo. || Ich suche eine Stelle.
la entrevista || Mañana tengo una entrevista de trabajo. || Morgen habe ich ein Vorstellungsgespräch.
el currículum || Envíe su currículum por correo. || Schicken Sie Ihren Lebenslauf per E-Mail.
la experiencia || Tengo experiencia en ventas. || Ich habe Erfahrung im Verkauf.
el proyecto || Es un proyecto muy interesante. || Das ist ein sehr interessantes Projekt.
el informe || Tengo que terminar el informe. || Ich muss den Bericht fertig machen.
el descanso || Hacemos un descanso. || Wir machen eine Pause.
la impresora || La impresora no tiene papel. || Der Drucker hat kein Papier.
el teclado || El teclado es español. || Die Tastatur ist spanisch.
la contraseña || He olvidado la contraseña. || Ich habe das Passwort vergessen.
el archivo || Te envío el archivo. || Ich schicke dir die Datei.
la página || Abrid el libro en la página diez. || Schlagt das Buch auf Seite zehn auf.
el mensaje || Te dejo un mensaje. || Ich hinterlasse dir eine Nachricht.
la llamada || Tengo una llamada perdida. || Ich habe einen verpassten Anruf.
la pastilla || Toma una pastilla para el dolor. || Nimm eine Tablette gegen die Schmerzen.
la fiebre || El niño tiene fiebre. || Das Kind hat Fieber.
la tos || Tengo mucha tos. || Ich habe starken Husten.
el resfriado || Tengo un resfriado. || Ich bin erkältet.
la gripe || Estoy en cama con gripe. || Ich liege mit Grippe im Bett.
el dentista || Tengo cita con el dentista. || Ich habe einen Termin beim Zahnarzt.
la ambulancia || ¡Llamen a una ambulancia! || Rufen Sie einen Krankenwagen!
el seguro || ¿Tiene seguro médico? || Haben Sie eine Krankenversicherung?
el accidente || Ha habido un accidente. || Es hat einen Unfall gegeben.
el cariño || Te quiero con cariño. || Ich hab dich lieb.
el beso || Un beso, ¡hasta mañana! || Ein Kuss, bis morgen!
el abrazo || Te mando un abrazo. || Ich umarme dich (Grußformel).
la sonrisa || Tiene una sonrisa preciosa. || Sie hat ein wunderschönes Lächeln.
el humor || Hoy estoy de buen humor. || Heute bin ich gut gelaunt.
la sorpresa || ¡Qué sorpresa! || Was für eine Überraschung!
la suerte || ¡Buena suerte! || Viel Glück!
la broma || Es solo una broma. || Das ist nur ein Scherz.
el chiste || Cuéntame un chiste. || Erzähl mir einen Witz.
la pareja || Son una pareja muy simpática. || Sie sind ein sehr nettes Paar.
el matrimonio || Llevan veinte años de matrimonio. || Sie sind seit zwanzig Jahren verheiratet.
el divorcio || Sus padres están en pleno divorcio. || Seine Eltern lassen sich gerade scheiden.
la infancia || Tuve una infancia feliz. || Ich hatte eine glückliche Kindheit.
la juventud || En mi juventud viajé mucho. || In meiner Jugend bin ich viel gereist.
la vejez || Quiero una vejez tranquila. || Ich wünsche mir ein ruhiges Alter.
la muerte || La muerte de su padre fue muy triste. || Der Tod seines Vaters war sehr traurig.
el nacimiento || Celebramos el nacimiento de su hija. || Wir feiern die Geburt ihrer Tochter.
la novia || Te presento a mi novia. || Ich stelle dir meine Freundin vor.
el sobrino || Mi sobrino tiene tres años. || Mein Neffe ist drei Jahre alt.
la sobrina || Mi sobrina estudia en Madrid. || Meine Nichte studiert in Madrid.
los suegros || Comemos con mis suegros. || Wir essen bei meinen Schwiegereltern.
el cuñado || Mi cuñado es muy gracioso. || Mein Schwager ist sehr witzig.
el arte || Me interesa el arte moderno. || Ich interessiere mich für moderne Kunst.
el teatro || Vamos al teatro el sábado. || Wir gehen am Samstag ins Theater.
el concierto || El concierto empieza a las nueve. || Das Konzert beginnt um neun.
la exposición || Hay una exposición de Picasso. || Es gibt eine Picasso-Ausstellung.
el escritor || Es mi escritor favorito. || Er ist mein Lieblingsschriftsteller.
el pintor || Velázquez es un pintor famoso. || Velázquez ist ein berühmter Maler.
la novela || Estoy leyendo una novela. || Ich lese gerade einen Roman.
el poema || Escribe poemas de amor. || Er schreibt Liebesgedichte.
la obra || Es una obra de teatro muy famosa. || Das ist ein sehr berühmtes Theaterstück.
el personaje || Mi personaje favorito es Don Quijote. || Meine Lieblingsfigur ist Don Quijote.
el actor || El actor es muy bueno. || Der Schauspieler ist sehr gut.
la cultura || Me encanta la cultura española. || Ich liebe die spanische Kultur.
la tradición || Es una tradición muy antigua. || Das ist eine sehr alte Tradition.
la religión || No hablamos de religión. || Wir reden nicht über Religion.
la política || No me interesa la política. || Politik interessiert mich nicht.
el rey || El rey visita la ciudad. || Der König besucht die Stadt.
la reina || La reina vive en el palacio. || Die Königin wohnt im Palast.
el siglo || El edificio es del siglo XIX. || Das Gebäude stammt aus dem 19. Jahrhundert.
el pasado || Eso es el pasado. || Das ist Vergangenheit.
el futuro || ¿Qué planes tienes para el futuro? || Welche Pläne hast du für die Zukunft?
el presente || Vive el presente. || Lebe im Hier und Jetzt.
la selva || En la selva hay muchos animales. || Im Dschungel gibt es viele Tiere.
la granja || Mis tíos tienen una granja. || Meine Tante und mein Onkel haben einen Bauernhof.
la serpiente || ¡Cuidado, una serpiente! || Vorsicht, eine Schlange!
el insecto || Hay muchos insectos en verano. || Im Sommer gibt es viele Insekten.
la mosca || Hay una mosca en la sopa. || In der Suppe ist eine Fliege.
el mosquito || Me ha picado un mosquito. || Mich hat eine Mücke gestochen.
la araña || Tengo miedo de las arañas. || Ich habe Angst vor Spinnen.
la mariposa || Una mariposa vuela en el jardín. || Ein Schmetterling fliegt im Garten.
el tiburón || En esta playa no hay tiburones. || An diesem Strand gibt es keine Haie.
la ballena || Vimos una ballena desde el barco. || Wir haben vom Schiff aus einen Wal gesehen.
el lobo || El lobo vive en el bosque. || Der Wolf lebt im Wald.
el zorro || El zorro es muy listo. || Der Fuchs ist sehr schlau.
el águila || El águila vuela muy alto. || Der Adler fliegt sehr hoch.
la rama || El pájaro está en una rama. || Der Vogel sitzt auf einem Ast.
la raíz || Las raíces del árbol son profundas. || Die Wurzeln des Baumes sind tief.
la semilla || Plantamos las semillas en primavera. || Wir säen die Samen im Frühling.
el clima || El clima de Canarias es suave. || Das Klima auf den Kanaren ist mild.
la temperatura || La temperatura baja por la noche. || Nachts sinkt die Temperatur.
reservar || Quiero reservar una mesa para dos. || Ich möchte einen Tisch für zwei reservieren.
aterrizar || El avión aterriza a las tres. || Das Flugzeug landet um drei.
despegar || El avión despega con retraso. || Das Flugzeug startet mit Verspätung.
perderse || Me he perdido en el centro. || Ich habe mich im Zentrum verlaufen.
pedir || ¿Qué vas a pedir? || Was bestellst du?
ofrecer || Te ofrezco un café. || Ich biete dir einen Kaffee an.
servir || ¿Para qué sirve esto? || Wofür ist das gut?
cobrar || ¿Me cobra, por favor? || Kann ich bitte zahlen?
gastar || Gasto mucho en ropa. || Ich gebe viel für Kleidung aus.
guardar || Guarda el documento. || Speichere das Dokument.
borrar || He borrado las fotos sin querer. || Ich habe die Fotos aus Versehen gelöscht.
imprimir || ¿Puedes imprimir los billetes? || Kannst du die Tickets ausdrucken?
descargar || Descarga la aplicación. || Lade die App herunter.
llenar || Llena el vaso de agua. || Füll das Glas mit Wasser.
vaciar || Vacía el lavavajillas, por favor. || Räum bitte die Spülmaschine aus.
calentar || Calienta la sopa. || Wärm die Suppe auf.
hervir || El agua está hirviendo. || Das Wasser kocht.
freír || Frío las patatas. || Ich frittiere die Kartoffeln.
cortar || Corta el pan, por favor. || Schneid bitte das Brot.
pelar || Pela las patatas. || Schäl die Kartoffeln.
mezclar || Mezcla la harina con los huevos. || Misch das Mehl mit den Eiern.
cuidar || Cuido a mis sobrinos. || Ich passe auf meine Nichten und Neffen auf.
nacer || Nací en 1995. || Ich bin 1995 geboren.
morir || Su abuelo murió el año pasado. || Sein Großvater ist letztes Jahr gestorben.
casarse || Nos casamos en mayo. || Wir heiraten im Mai.
enamorarse || Se enamoró de una chica española. || Er hat sich in eine Spanierin verliebt.
besar || La madre besa al niño. || Die Mutter küsst das Kind.
abrazar || Me abrazó muy fuerte. || Sie hat mich ganz fest umarmt.
sonreír || Sonríe en la foto. || Lächle auf dem Foto.
gritar || No grites, por favor. || Schrei bitte nicht.
callarse || ¡Cállate un momento! || Sei mal kurz still!
tener prisa || Lo siento, tengo prisa. || Tut mir leid, ich habe es eilig.
tener razón || Tienes toda la razón. || Du hast völlig recht.
tener hambre || ¿Tienes hambre? || Hast du Hunger?
tener sed || Tengo mucha sed. || Ich habe großen Durst.
hacer falta || No hace falta. || Das ist nicht nötig.
cómodo || Este sofá es muy cómodo. || Dieses Sofa ist sehr bequem.
incómodo || La silla es incómoda. || Der Stuhl ist unbequem.
útil || Esta aplicación es muy útil. || Diese App ist sehr nützlich.
suficiente || No tenemos suficiente tiempo. || Wir haben nicht genug Zeit.
entero || Se comió la pizza entera. || Er hat die ganze Pizza gegessen.
roto || El ascensor está roto. || Der Aufzug ist kaputt.
tibio || El café está tibio. || Der Kaffee ist lauwarm.
húmedo || El aire es muy húmedo. || Die Luft ist sehr feucht.
soleado || Mañana será un día soleado. || Morgen wird ein sonniger Tag.
nublado || Hoy está nublado. || Heute ist es bewölkt.
silencioso || La biblioteca es muy silenciosa. || Die Bibliothek ist sehr still.
sabio || Mi abuela es una mujer sabia. || Meine Oma ist eine weise Frau.
curioso || Los niños son muy curiosos. || Kinder sind sehr neugierig.
educado || Es un chico muy educado. || Er ist ein sehr höflicher Junge.
sincero || Voy a ser sincero contigo. || Ich werde ehrlich zu dir sein.
casado || ¿Estás casado? || Bist du verheiratet?
soltero || Mi hermano está soltero. || Mein Bruder ist ledig.
vivo || El pez todavía está vivo. || Der Fisch lebt noch.
muerto || La planta está muerta. || Die Pflanze ist eingegangen.
conocido || Es un actor muy conocido. || Er ist ein sehr bekannter Schauspieler.
desconocido || Es un pueblo desconocido. || Es ist ein unbekanntes Dorf.
típico || La paella es un plato típico. || Paella ist ein typisches Gericht.
especial || Hoy es un día especial. || Heute ist ein besonderer Tag.
parecido || Somos muy parecidos. || Wir sind uns sehr ähnlich.
por ejemplo || Me gustan las frutas, por ejemplo las fresas. || Ich mag Obst, zum Beispiel Erdbeeren.
de nuevo || Inténtalo de nuevo. || Versuch es noch einmal.
al final || Al final todo salió bien. || Am Ende ging alles gut.
todavía no || Todavía no he terminado. || Ich bin noch nicht fertig.
ya no || Ya no vivo en Madrid. || Ich wohne nicht mehr in Madrid.
de vez en cuando || De vez en cuando como carne. || Ab und zu esse ich Fleisch.
a tiempo || Llegamos a tiempo. || Wir sind rechtzeitig angekommen.
a pie || Voy al trabajo a pie. || Ich gehe zu Fuß zur Arbeit.
en casa || Hoy ceno en casa. || Heute esse ich zu Hause.
por la mañana || Por la mañana voy al gimnasio. || Morgens gehe ich ins Fitnessstudio.
por la noche || Por la noche leo un poco. || Abends lese ich ein bisschen.
en punto || Llego a las ocho en punto. || Ich komme um Punkt acht.
seguramente || Seguramente llueve mañana. || Morgen regnet es sicherlich.
por supuesto || ¡Por supuesto que sí! || Selbstverständlich!
de acuerdo || Estoy de acuerdo contigo. || Ich bin mit dir einverstanden.
vale || Vale, nos vemos a las seis. || Okay, wir sehen uns um sechs.
la calefacción || Pon la calefacción, hace frío. || Mach die Heizung an, es ist kalt.
el aire acondicionado || El aire acondicionado no funciona. || Die Klimaanlage funktioniert nicht.
el contenedor || El vidrio va al contenedor verde. || Glas kommt in den grünen Container.
el peatón || Los peatones tienen prioridad. || Fußgänger haben Vorrang.
el paso de peatones || Cruza por el paso de peatones. || Geh über den Zebrastreifen.
la rotonda || En la rotonda, gire a la derecha. || Biegen Sie im Kreisverkehr rechts ab.
el aparcamiento || No encuentro aparcamiento. || Ich finde keinen Parkplatz.
el garaje || El coche está en el garaje. || Das Auto steht in der Garage.
el taller || Llevo el coche al taller. || Ich bringe das Auto in die Werkstatt.
el mecánico || El mecánico arregla el coche. || Der Mechaniker repariert das Auto.
el fontanero || Hay que llamar al fontanero. || Man muss den Klempner rufen.
el electricista || El electricista viene mañana. || Der Elektriker kommt morgen.
el peluquero || Mi peluquero es muy bueno. || Mein Friseur ist sehr gut.
el carnicero || El carnicero corta la carne. || Der Metzger schneidet das Fleisch.
el panadero || El panadero empieza a las cuatro. || Der Bäcker fängt um vier an.
el cartero || El cartero trae un paquete. || Der Briefträger bringt ein Paket.
el bombero || Los bomberos apagan el fuego. || Die Feuerwehrleute löschen das Feuer.
el piloto || El piloto habla por el altavoz. || Der Pilot spricht über den Lautsprecher.
el arquitecto || El arquitecto diseña la casa. || Der Architekt entwirft das Haus.
el científico || El científico trabaja en un laboratorio. || Der Wissenschaftler arbeitet in einem Labor.
el pijama || Todavía estoy en pijama. || Ich bin noch im Schlafanzug.
las zapatillas || Necesito unas zapatillas para correr. || Ich brauche Laufschuhe.
las botas || En invierno llevo botas. || Im Winter trage ich Stiefel.
aparcar || ¿Dónde puedo aparcar? || Wo kann ich parken?
arrancar || El coche no arranca. || Das Auto springt nicht an.
frenar || ¡Frena! || Bremsen!
chocar || Dos coches han chocado. || Zwei Autos sind zusammengestoßen.
repostar || Tenemos que repostar. || Wir müssen tanken.
alojarse || Nos alojamos en un hotel del centro. || Wir übernachten in einem Hotel im Zentrum.
probarse || ¿Me lo puedo probar? || Kann ich es anprobieren?
quedar bien || Ese color te queda muy bien. || Diese Farbe steht dir sehr gut.
dormido || El niño está dormido. || Das Kind schläft.
despierto || ¿Estás despierto? || Bist du wach?
atento || Estad atentos, por favor. || Passt bitte auf.
distraído || Hoy estoy muy distraído. || Ich bin heute sehr abgelenkt.
por cierto || Por cierto, ¿qué tal tu madre? || Übrigens, wie geht's deiner Mutter?
a lo largo de || Caminamos a lo largo del río. || Wir spazieren am Fluss entlang.
alrededor de || Hay árboles alrededor de la casa. || Um das Haus herum stehen Bäume.
de momento || De momento estoy bien. || Im Moment geht es mir gut.
"""
