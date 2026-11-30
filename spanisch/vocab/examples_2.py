"""Beispielsätze Stufe 2.  Format: Wort || spanischer Satz || deutsche Übersetzung"""

RAW = """
la cocina || La cocina es muy pequeña. || Die Küche ist sehr klein.
el baño || ¿Dónde está el baño? || Wo ist das Bad?
el dormitorio || El dormitorio tiene una ventana grande. || Das Schlafzimmer hat ein großes Fenster.
la cama || Me voy a la cama. || Ich gehe ins Bett.
la ropa || Tengo que lavar la ropa. || Ich muss die Wäsche waschen.
los zapatos || Estos zapatos son cómodos. || Diese Schuhe sind bequem.
la camisa || Lleva una camisa azul. || Er trägt ein blaues Hemd.
el pantalón || Necesito un pantalón nuevo. || Ich brauche eine neue Hose.
el vestido || ¡Qué vestido tan elegante! || Was für ein elegantes Kleid!
la cabeza || Me duele la cabeza. || Ich habe Kopfschmerzen.
la mano || Lávate las manos. || Wasch dir die Hände.
el pie || Vamos a pie. || Wir gehen zu Fuß.
el ojo || Tiene los ojos verdes. || Sie hat grüne Augen.
la boca || No hables con la boca llena. || Sprich nicht mit vollem Mund.
el pelo || Tiene el pelo largo. || Sie hat lange Haare.
el corazón || Te quiero con todo mi corazón. || Ich liebe dich von ganzem Herzen.
el médico || Tengo que ir al médico. || Ich muss zum Arzt.
el hospital || Mi abuela está en el hospital. || Meine Oma ist im Krankenhaus.
la tienda || La tienda cierra a las ocho. || Der Laden schließt um acht.
el mercado || Compramos fruta en el mercado. || Wir kaufen Obst auf dem Markt.
el tren || El tren sale a las diez. || Der Zug fährt um zehn ab.
el avión || Viajamos en avión. || Wir reisen mit dem Flugzeug.
el autobús || El autobús llega tarde. || Der Bus kommt zu spät.
la estación || ¿Dónde está la estación? || Wo ist der Bahnhof?
el aeropuerto || Te recojo en el aeropuerto. || Ich hole dich am Flughafen ab.
el viaje || ¡Buen viaje! || Gute Reise!
las vacaciones || Estoy de vacaciones. || Ich bin im Urlaub.
el tiempo || ¿Qué tiempo hace hoy? || Wie ist das Wetter heute?
la lluvia || Con esta lluvia no salgo. || Bei diesem Regen gehe ich nicht raus.
la nieve || Los niños juegan en la nieve. || Die Kinder spielen im Schnee.
el verano || En verano hace mucho calor. || Im Sommer ist es sehr heiß.
el invierno || En invierno esquiamos. || Im Winter fahren wir Ski.
la primavera || Me encanta la primavera. || Ich liebe den Frühling.
el otoño || En otoño llueve mucho. || Im Herbst regnet es viel.
la fruta || Como mucha fruta. || Ich esse viel Obst.
la verdura || La verdura es sana. || Gemüse ist gesund.
el pescado || El pescado está fresco. || Der Fisch ist frisch.
la carne || No como carne. || Ich esse kein Fleisch.
el queso || Me gusta el queso manchego. || Ich mag Manchego-Käse.
el huevo || Desayuno dos huevos. || Ich frühstücke zwei Eier.
el vino || Un vino tinto, por favor. || Einen Rotwein, bitte.
la cerveza || Tomamos una cerveza. || Wir trinken ein Bier.
el desayuno || El desayuno está listo. || Das Frühstück ist fertig.
la cena || La cena es a las nueve. || Das Abendessen ist um neun.
el pueblo || Mis abuelos viven en un pueblo. || Meine Großeltern wohnen in einem Dorf.
el país || España es un país precioso. || Spanien ist ein wunderschönes Land.
el río || El río es muy largo. || Der Fluss ist sehr lang.
la montaña || Subimos a la montaña. || Wir steigen auf den Berg.
el árbol || Hay un árbol en el jardín. || Im Garten steht ein Baum.
la flor || Te traigo flores. || Ich bringe dir Blumen.
el pájaro || El pájaro canta. || Der Vogel singt.
la llave || No encuentro la llave. || Ich finde den Schlüssel nicht.
la pregunta || Tengo una pregunta. || Ich habe eine Frage.
la respuesta || No sé la respuesta. || Ich weiß die Antwort nicht.
la palabra || ¿Qué significa esta palabra? || Was bedeutet dieses Wort?
buscar || Busco mis gafas. || Ich suche meine Brille.
encontrar || No encuentro mi móvil. || Ich finde mein Handy nicht.
esperar || Te espero aquí. || Ich warte hier auf dich.
ayudar || ¿Te puedo ayudar? || Kann ich dir helfen?
necesitar || Necesito un descanso. || Ich brauche eine Pause.
pensar || Pienso mucho en ti. || Ich denke viel an dich.
entender || No te entiendo. || Ich verstehe dich nicht.
aprender || Aprendo español en la app. || Ich lerne Spanisch mit der App.
enseñar || Mi madre me enseñó a cocinar. || Meine Mutter hat mir das Kochen beigebracht.
preguntar || Voy a preguntar al camarero. || Ich frage den Kellner.
responder || No responde al teléfono. || Er geht nicht ans Telefon.
cerrar || Cierra la puerta, por favor. || Mach bitte die Tür zu.
empezar || La película empieza a las ocho. || Der Film fängt um acht an.
terminar || ¿A qué hora terminas? || Um wie viel Uhr hast du Schluss?
llegar || El tren llega a las tres. || Der Zug kommt um drei an.
salir || Salgo de casa a las siete. || Ich gehe um sieben aus dem Haus.
volver || Vuelvo en diez minutos. || Ich komme in zehn Minuten zurück.
viajar || Me encanta viajar. || Ich reise sehr gern.
cocinar || Mi padre cocina los domingos. || Mein Vater kocht sonntags.
jugar || Los niños juegan en el parque. || Die Kinder spielen im Park.
cantar || Ella canta muy bien. || Sie singt sehr gut.
bailar || ¿Bailamos? || Tanzen wir?
nadar || Nadamos en el mar. || Wir schwimmen im Meer.
correr || Corro todas las mañanas. || Ich laufe jeden Morgen.
rápido || Habla muy rápido. || Er spricht sehr schnell.
lento || El tren es muy lento. || Der Zug ist sehr langsam.
largo || Fue un día muy largo. || Es war ein sehr langer Tag.
corto || El pelo corto te queda bien. || Kurze Haare stehen dir.
limpio || La casa está limpia. || Das Haus ist sauber.
sucio || Los platos están sucios. || Das Geschirr ist schmutzig.
lleno || El autobús está lleno. || Der Bus ist voll.
vacío || La nevera está vacía. || Der Kühlschrank ist leer.
cansado || Estoy muy cansado. || Ich bin sehr müde.
enfermo || Mi hijo está enfermo. || Mein Sohn ist krank.
contento || Estoy contento con mi trabajo. || Ich bin zufrieden mit meiner Arbeit.
triste || ¿Por qué estás triste? || Warum bist du traurig?
joven || Es muy joven para ser jefe. || Er ist sehr jung für einen Chef.
guapo || ¡Qué guapo estás hoy! || Wie gut du heute aussiehst!
feo || El edificio es bastante feo. || Das Gebäude ist ziemlich hässlich.
rico || Este pastel está muy rico. || Dieser Kuchen ist sehr lecker.
pobre || Es un país pobre. || Es ist ein armes Land.
fuerte || Mi hermano es muy fuerte. || Mein Bruder ist sehr stark.
débil || Me siento débil. || Ich fühle mich schwach.
importante || Es muy importante. || Das ist sehr wichtig.
también || Yo también quiero ir. || Ich will auch hin.
nunca || Nunca bebo café. || Ich trinke nie Kaffee.
todavía || Todavía estoy en la oficina. || Ich bin noch im Büro.
ya || Ya he comido. || Ich habe schon gegessen.
tarde || Es tarde, me voy. || Es ist spät, ich gehe.
temprano || Mañana me levanto temprano. || Morgen stehe ich früh auf.
cerca || La playa está cerca. || Der Strand ist in der Nähe.
lejos || Mi trabajo está lejos. || Meine Arbeit ist weit weg.
antes || Antes vivía en Colonia. || Früher habe ich in Köln gewohnt.
después || Después de comer, duermo la siesta. || Nach dem Essen halte ich Siesta.
el salón || Vemos la tele en el salón. || Wir sehen im Wohnzimmer fern.
el armario || La ropa está en el armario. || Die Kleidung ist im Schrank.
el sofá || El gato duerme en el sofá. || Die Katze schläft auf dem Sofa.
la lámpara || Enciende la lámpara. || Mach die Lampe an.
el espejo || Se mira en el espejo. || Sie schaut in den Spiegel.
la ducha || La ducha no funciona. || Die Dusche funktioniert nicht.
el jabón || No hay jabón en el baño. || Im Bad ist keine Seife.
la toalla || ¿Me das una toalla? || Gibst du mir ein Handtuch?
el cepillo de dientes || No olvides el cepillo de dientes. || Vergiss die Zahnbürste nicht.
la basura || ¿Puedes sacar la basura? || Kannst du den Müll rausbringen?
la planta || Riego las plantas cada día. || Ich gieße die Pflanzen jeden Tag.
el balcón || Desayunamos en el balcón. || Wir frühstücken auf dem Balkon.
la terraza || Cenamos en la terraza. || Wir essen auf der Terrasse zu Abend.
la luz || Apaga la luz, por favor. || Mach bitte das Licht aus.
el edificio || Vivo en un edificio antiguo. || Ich wohne in einem alten Gebäude.
el puerto || El barco sale del puerto. || Das Schiff läuft aus dem Hafen aus.
la farmacia || ¿Hay una farmacia cerca? || Gibt es eine Apotheke in der Nähe?
la panadería || Compro el pan en la panadería. || Ich kaufe das Brot in der Bäckerei.
el supermercado || Voy al supermercado. || Ich gehe in den Supermarkt.
la biblioteca || Estudio en la biblioteca. || Ich lerne in der Bibliothek.
la universidad || Estudia en la universidad de Sevilla. || Sie studiert an der Universität Sevilla.
la iglesia || La iglesia es del siglo XV. || Die Kirche stammt aus dem 15. Jahrhundert.
el castillo || Visitamos un castillo antiguo. || Wir besichtigen eine alte Burg.
la carretera || La carretera está cortada. || Die Straße ist gesperrt.
el camino || ¿Es este el camino correcto? || Ist das der richtige Weg?
el centro || Vivo en el centro. || Ich wohne im Zentrum.
la parada || La parada está enfrente. || Die Haltestelle ist gegenüber.
el camarero || El camarero trae la cuenta. || Der Kellner bringt die Rechnung.
el cocinero || El cocinero es italiano. || Der Koch ist Italiener.
el policía || Pregunta al policía. || Frag den Polizisten.
el conductor || El conductor del autobús es simpático. || Der Busfahrer ist nett.
el enfermero || El enfermero me da una pastilla. || Der Krankenpfleger gibt mir eine Tablette.
el ingeniero || Mi padre es ingeniero. || Mein Vater ist Ingenieur.
el vendedor || El vendedor es muy amable. || Der Verkäufer ist sehr freundlich.
el alumno || El alumno hace los deberes. || Der Schüler macht die Hausaufgaben.
el compañero || Mi compañero de trabajo es de Chile. || Mein Arbeitskollege ist aus Chile.
el marido || Su marido es médico. || Ihr Mann ist Arzt.
la esposa || Te presento a mi esposa. || Ich stelle dir meine Frau vor.
el nieto || Mi abuela tiene cinco nietos. || Meine Oma hat fünf Enkel.
la cara || Lávate la cara. || Wasch dir das Gesicht.
la nariz || Tengo la nariz roja. || Ich habe eine rote Nase.
la oreja || Me duele la oreja. || Mir tut das Ohr weh.
el diente || Me duele un diente. || Mir tut ein Zahn weh.
el brazo || Me he roto el brazo. || Ich habe mir den Arm gebrochen.
la pierna || Tiene las piernas largas. || Sie hat lange Beine.
el dedo || Me corté el dedo. || Ich habe mich in den Finger geschnitten.
el estómago || Me duele el estómago. || Ich habe Bauchschmerzen.
la sangre || Hay sangre en la camisa. || Auf dem Hemd ist Blut.
el cuello || Me duele el cuello. || Mir tut der Hals weh.
el cuerpo || El deporte es bueno para el cuerpo. || Sport ist gut für den Körper.
el almuerzo || El almuerzo es a las dos. || Das Mittagessen ist um zwei.
el jamón || Un bocadillo de jamón, por favor. || Ein Schinkenbrötchen, bitte.
la mantequilla || Pan con mantequilla. || Brot mit Butter.
el aceite || Cocino con aceite de oliva. || Ich koche mit Olivenöl.
el ajo || La sopa lleva mucho ajo. || In der Suppe ist viel Knoblauch.
la cebolla || Corta la cebolla. || Schneide die Zwiebel.
la zanahoria || Al conejo le gustan las zanahorias. || Das Kaninchen mag Karotten.
el limón || Un té con limón. || Einen Tee mit Zitrone.
la fresa || Las fresas están dulces. || Die Erdbeeren sind süß.
la uva || Comemos uvas en Nochevieja. || An Silvester essen wir Trauben.
la pera || Esta pera está madura. || Diese Birne ist reif.
la galleta || Los niños comen galletas. || Die Kinder essen Kekse.
la tarta || Hice una tarta de chocolate. || Ich habe eine Schokoladentorte gebacken.
el bocadillo || Me llevo un bocadillo. || Ich nehme ein belegtes Brötchen mit.
la harina || Necesitamos harina para el pastel. || Wir brauchen Mehl für den Kuchen.
la pimienta || Sal y pimienta, por favor. || Salz und Pfeffer, bitte.
el postre || ¿Qué hay de postre? || Was gibt es zum Nachtisch?
la bebida || ¿Qué bebida quieres? || Welches Getränk möchtest du?
la chaqueta || Ponte la chaqueta, hace frío. || Zieh die Jacke an, es ist kalt.
el abrigo || Necesito un abrigo para el invierno. || Ich brauche einen Mantel für den Winter.
la falda || Lleva una falda negra. || Sie trägt einen schwarzen Rock.
el jersey || Este jersey es de lana. || Dieser Pullover ist aus Wolle.
la camiseta || Compré una camiseta del Real Madrid. || Ich habe ein Trikot von Real Madrid gekauft.
los calcetines || Tus calcetines no son iguales. || Deine Socken passen nicht zusammen.
el sombrero || Lleva un sombrero por el sol. || Er trägt wegen der Sonne einen Hut.
la bufanda || Ponte la bufanda. || Zieh den Schal an.
los guantes || He perdido los guantes. || Ich habe die Handschuhe verloren.
el bolso || Mi bolso es negro. || Meine Handtasche ist schwarz.
la bolsa || ¿Necesita una bolsa? || Brauchen Sie eine Tüte?
el cinturón || Este cinturón es de cuero. || Dieser Gürtel ist aus Leder.
el campo || Vivimos en el campo. || Wir wohnen auf dem Land.
la hierba || La hierba está mojada. || Das Gras ist nass.
la tierra || La tierra está seca. || Die Erde ist trocken.
la piedra || El niño tira una piedra. || Das Kind wirft einen Stein.
la arena || La arena está caliente. || Der Sand ist heiß.
el fuego || Hacemos un fuego. || Wir machen ein Feuer.
el aire || Necesito aire fresco. || Ich brauche frische Luft.
el calor || ¡Qué calor hace! || Was für eine Hitze!
el pato || Hay patos en el lago. || Auf dem See sind Enten.
el cerdo || El cerdo come mucho. || Das Schwein frisst viel.
la oveja || Las ovejas están en el campo. || Die Schafe sind auf der Weide.
el ratón || El gato persigue al ratón. || Die Katze jagt die Maus.
el león || El león es el rey de los animales. || Der Löwe ist der König der Tiere.
el oso || Hay osos en los Pirineos. || In den Pyrenäen gibt es Bären.
el mono || Los monos comen plátanos. || Die Affen essen Bananen.
el conejo || Mi hija tiene un conejo. || Meine Tochter hat ein Kaninchen.
la gallina || La gallina pone huevos. || Das Huhn legt Eier.
el minuto || Espera un minuto. || Warte eine Minute.
el segundo || Un segundo, por favor. || Eine Sekunde, bitte.
el momento || En este momento no puedo. || Im Moment kann ich nicht.
la fecha || ¿Qué fecha es hoy? || Welches Datum ist heute?
el mediodía || Comemos al mediodía. || Wir essen mittags.
el examen || Mañana tengo un examen. || Morgen habe ich eine Prüfung.
la lección || Hoy estudiamos la lección cinco. || Heute lernen wir Lektion fünf.
el ejercicio || Haz el ejercicio dos. || Mach Übung zwei.
el cuaderno || Escribe en el cuaderno. || Schreib ins Heft.
el lápiz || ¿Me prestas un lápiz? || Leihst du mir einen Bleistift?
el bolígrafo || No tengo bolígrafo. || Ich habe keinen Kuli.
el papel || Necesito papel. || Ich brauche Papier.
la hoja || Escribe tu nombre en la hoja. || Schreib deinen Namen auf das Blatt.
el dibujo || ¡Qué dibujo tan bonito! || Was für eine schöne Zeichnung!
la verdad || Dime la verdad. || Sag mir die Wahrheit.
la historia || Me encanta la historia de España. || Ich liebe die Geschichte Spaniens.
el cuento || Mi madre me lee un cuento. || Meine Mutter liest mir ein Märchen vor.
la forma || La mesa tiene forma redonda. || Der Tisch hat eine runde Form.
el tamaño || ¿Qué tamaño tiene? || Welche Größe hat es?
la mitad || Come la mitad. || Iss die Hälfte.
el final || El final de la película es triste. || Das Ende des Films ist traurig.
el principio || Al principio fue difícil. || Am Anfang war es schwer.
el error || Todos cometemos errores. || Wir alle machen Fehler.
el ejemplo || ¿Me das un ejemplo? || Gibst du mir ein Beispiel?
el deporte || Hago deporte tres veces a la semana. || Ich mache dreimal pro Woche Sport.
el fútbol || Juego al fútbol los sábados. || Ich spiele samstags Fußball.
el equipo || Nuestro equipo ganó. || Unsere Mannschaft hat gewonnen.
traer || ¿Qué traigo a la fiesta? || Was bringe ich zur Party mit?
recibir || He recibido tu mensaje. || Ich habe deine Nachricht bekommen.
enviar || Te envío las fotos. || Ich schicke dir die Fotos.
contestar || Contesta a la pregunta. || Beantworte die Frage.
repetir || ¿Puede repetir, por favor? || Können Sie das bitte wiederholen?
oír || No te oigo bien. || Ich höre dich nicht gut.
ducharse || Me ducho por la mañana. || Ich dusche morgens.
vestirse || Me visto rápido. || Ich ziehe mich schnell an.
despertarse || Me despierto a las seis. || Ich wache um sechs auf.
acostarse || Me acuesto tarde. || Ich gehe spät ins Bett.
quedarse || Hoy me quedo en casa. || Heute bleibe ich zu Hause.
irse || Me voy a casa. || Ich gehe nach Hause.
parar || El autobús para aquí. || Der Bus hält hier.
seguir || Siga todo recto. || Gehen Sie geradeaus weiter.
girar || Gire a la derecha. || Biegen Sie rechts ab.
cruzar || Cruza la calle con cuidado. || Überquere die Straße vorsichtig.
conducir || Conduzco al trabajo. || Ich fahre mit dem Auto zur Arbeit.
andar || Me gusta andar por la ciudad. || Ich gehe gern durch die Stadt.
caminar || Caminamos por la playa. || Wir spazieren am Strand.
dibujar || Mi hijo dibuja muy bien. || Mein Sohn zeichnet sehr gut.
pintar || Vamos a pintar la casa. || Wir streichen das Haus.
invitar || Te invito a un café. || Ich lade dich auf einen Kaffee ein.
visitar || Visitamos a los abuelos. || Wir besuchen die Großeltern.
celebrar || Celebramos su cumpleaños. || Wir feiern seinen Geburtstag.
regalar || ¿Qué le regalas? || Was schenkst du ihm?
costar || ¿Cuánto cuesta? || Wie viel kostet das?
deber || Debes descansar. || Du solltest dich ausruhen.
alegre || Es una persona muy alegre. || Sie ist ein sehr fröhlicher Mensch.
serio || Mi jefe es muy serio. || Mein Chef ist sehr ernst.
inteligente || Es una chica muy inteligente. || Sie ist ein sehr intelligentes Mädchen.
tonto || ¡No seas tonto! || Sei nicht dumm!
loco || ¿Estás loco? || Bist du verrückt?
famoso || Es un actor famoso. || Er ist ein berühmter Schauspieler.
dulce || El postre es muy dulce. || Der Nachtisch ist sehr süß.
salado || La sopa está salada. || Die Suppe ist versalzen.
amargo || El café está amargo. || Der Kaffee ist bitter.
picante || ¿Es picante? || Ist es scharf?
fresco || El pescado está fresco. || Der Fisch ist frisch.
redondo || La mesa es redonda. || Der Tisch ist rund.
rubio || Su hijo es rubio. || Ihr Sohn ist blond.
moreno || Estás muy moreno. || Du bist ganz schön braun.
precioso || Tu casa es preciosa. || Dein Haus ist wunderschön.
perfecto || ¡Perfecto, nos vemos a las seis! || Perfekt, wir sehen uns um sechs!
posible || ¿Es posible cambiar la fecha? || Ist es möglich, das Datum zu ändern?
imposible || Es imposible llegar a tiempo. || Es ist unmöglich, pünktlich anzukommen.
distinto || Somos muy distintos. || Wir sind sehr verschieden.
igual || Me da igual. || Das ist mir egal.
cada || Voy cada día al gimnasio. || Ich gehe jeden Tag ins Fitnessstudio.
pronto || ¡Hasta pronto! || Bis bald!
bastante || Hablas bastante bien. || Du sprichst ziemlich gut.
demasiado || Comes demasiado. || Du isst zu viel.
fuera || Los niños juegan fuera. || Die Kinder spielen draußen.
dentro || Hace frío, vamos dentro. || Es ist kalt, gehen wir rein.
arriba || Mi habitación está arriba. || Mein Zimmer ist oben.
abajo || Te espero abajo. || Ich warte unten auf dich.
enfrente || La farmacia está enfrente. || Die Apotheke ist gegenüber.
durante || Durante el verano trabajo en un bar. || Im Sommer arbeite ich in einer Bar.
hasta || Trabajo hasta las seis. || Ich arbeite bis sechs.
desde || Vivo aquí desde 2018. || Ich wohne seit 2018 hier.
hacia || Vamos hacia el centro. || Wir gehen Richtung Zentrum.
según || Según el periódico, va a llover. || Laut Zeitung wird es regnen.
el hielo || Un zumo con hielo, por favor. || Einen Saft mit Eis, bitte.
el norte || Vivo en el norte de España. || Ich wohne im Norden Spaniens.
el sur || En el sur hace más calor. || Im Süden ist es wärmer.
el este || El sol sale por el este. || Die Sonne geht im Osten auf.
el oeste || El sol se pone por el oeste. || Die Sonne geht im Westen unter.
el kilómetro || El pueblo está a diez kilómetros. || Das Dorf ist zehn Kilometer entfernt.
la postal || Te mando una postal desde Cuba. || Ich schicke dir eine Postkarte aus Kuba.
el traje || Lleva traje para la boda. || Er trägt einen Anzug zur Hochzeit.
la corbata || No me gusta llevar corbata. || Ich trage nicht gern Krawatte.
a la derecha || El baño está a la derecha. || Das Bad ist rechts.
a la izquierda || Gire a la izquierda. || Biegen Sie links ab.
todo recto || Siga todo recto. || Gehen Sie geradeaus.
"""
