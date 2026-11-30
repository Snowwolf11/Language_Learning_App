RAW = """
## indef_imperf
M | Cuando ___ niño, vivía en Málaga. | *era ; fui | Lebensphase, Hintergrund → <b>era</b>. | Als ich ein Kind war, wohnte ich in Málaga.
M | Ayer ___ a mi profesora en el metro. | *vi ; veía | Einmaliges Ereignis → <b>vi</b>. | Gestern habe ich meine Lehrerin in der U-Bahn gesehen.
M | Mientras ___ la cena, sonó el teléfono. | *preparaba ; preparé | Laufende Handlung, die unterbrochen wird → <b>preparaba</b>. | Während ich das Abendessen machte, klingelte das Telefon.
M | Mientras preparaba la cena, ___ el teléfono. | *sonó ; sonaba | Das unterbrechende Ereignis → <b>sonó</b>. | Während ich das Abendessen machte, klingelte das Telefon.
M | ___ un día precioso: hacía sol y no había nubes. | *Era ; Fue | Beschreibung, Bühnenbild → <b>era</b>. | Es war ein wunderschöner Tag: Die Sonne schien, und es gab keine Wolken.
M | De repente ___ a llover. | *empezó ; empezaba | <i>de repente</i> = plötzliches Ereignis → <b>empezó</b>. | Plötzlich fing es an zu regnen.
M | Todos los días ___ en bici al colegio. | *iba ; fui | Gewohnheit → <b>iba</b>. | Jeden Tag fuhr ich mit dem Rad zur Schule.
M | Un día ___ en bici al colegio y me caí. | *fui ; iba | Konkreter Tag, Teil der Handlungskette → <b>fui</b>. | Eines Tages fuhr ich mit dem Rad zur Schule und fiel hin.
M | ___ tres años en Lima. | *Viví ; Vivía | Abgeschlossene, gezählte Dauer → <b>viví</b>. | Ich habe drei Jahre in Lima gelebt.
M | Cuando ___ en Lima, comía mucho ceviche. | *vivía ; viví | Lebensphase als Rahmen → <b>vivía</b>. | Als ich in Lima wohnte, aß ich viel Ceviche.
M | El concierto ___ dos horas. | *duró ; duraba | Abgeschlossene Dauer → <b>duró</b>. | Das Konzert dauerte zwei Stunden.
M | ___ las ocho cuando llegué. | *Eran ; Fueron | Uhrzeit als Hintergrund → <b>eran</b>. | Es war acht Uhr, als ich ankam.
M | Cuando ___ a casa, mis hijos dormían. | *llegué ; llegaba | Ereignis vor dem Hintergrund → <b>llegué</b>. | Als ich nach Hause kam, schliefen meine Kinder.
M | Cuando llegué a casa, mis hijos ___. | *dormían ; durmieron | Was gerade im Gange war → <b>dormían</b>. | Als ich nach Hause kam, schliefen meine Kinder.
M | El ladrón ___ por la ventana. | *entró ; entraba | Handlung in der Erzählung → <b>entró</b>. | Der Dieb stieg durchs Fenster ein.
M | La puerta ___ abierta cuando llegamos. | *estaba ; estuvo | Zustand beim Ankommen → <b>estaba</b>. | Die Tür war offen, als wir ankamen.
M | Ayer ___ todo el día en casa. | *estuve ; estaba | Abgeschlossener Zeitraum (todo el día) → <b>estuve</b>. | Gestern war ich den ganzen Tag zu Hause.
M | Antes ___ más, ahora menos. | *viajaba ; viajé | <i>antes</i> = früher (Gewohnheit) → <b>viajaba</b>. | Früher reiste ich mehr, jetzt weniger.
M | En 2019 ___ a Japón. | *viajé ; viajaba | Einmalig, Jahreszahl → <b>viajé</b>. | 2019 bin ich nach Japan gereist.
M | Mi abuelo ___ muy alto y tenía barba. | *era ; fue | Beschreibung einer Person → <b>era</b>. | Mein Großvater war sehr groß und hatte einen Bart.
M | ¿Qué ___ cuando te llamé? | *hacías ; hiciste | Was lief gerade, als …? → <b>hacías</b>. | Was hast du gemacht, als ich dich anrief?
M | ¿Qué ___ ayer por la tarde? | *hiciste ; hacías | Was hast du (insgesamt) gemacht? → <b>hiciste</b>. | Was hast du gestern Nachmittag gemacht?
M | No ___ porque estaba enfermo. | *vine ; venía | Einmalige Handlung (nicht kommen) → <b>vine</b>; Grund im Hintergrund → <i>estaba</i>. | Ich bin nicht gekommen, weil ich krank war.
M | No vine porque ___ enfermo. | *estaba ; estuve | Zustand als Grund (Hintergrund) → <b>estaba</b>. | Ich bin nicht gekommen, weil ich krank war.
M | ___ (conocer) a mi mujer en una fiesta. | *Conocí ; Conocía | conocer im Indefinido = <b>kennenlernen</b>. | Ich habe meine Frau auf einer Party kennengelernt.
M | Ya ___ (conocer) a Pedro cuando empezó a trabajar aquí. | *conocía ; conocí | conocer im Imperfecto = <b>kennen</b> (Zustand). | Ich kannte Pedro schon, als er hier anfing.
M | Ayer ___ (saber) que estás embarazada. | *supe ; sabía | saber im Indefinido = <b>erfahren</b>. | Gestern habe ich erfahren, dass du schwanger bist.
M | No ___ (saber) que tenías hermanos. | *sabía ; supe | saber im Imperfecto = <b>wissen</b>. | Ich wusste nicht, dass du Geschwister hast.
M | ___ (querer) llamarte, pero no tenía batería. | *Quería ; Quise | Absicht (wollte) → <b>quería</b>. | Ich wollte dich anrufen, aber der Akku war leer.
M | No ___ (querer) venir. (Er hat sich geweigert.) | *quiso ; quería | querer verneint im Indefinido = <b>sich weigern</b>. | Er weigerte sich zu kommen.
M | ___ (poder) abrir la puerta. (Es ist mir gelungen.) | *Pude ; Podía | poder im Indefinido = <b>es schaffen</b>. | Ich habe es geschafft, die Tür zu öffnen.
M | Cuando era joven ___ (poder) correr diez kilómetros. | *podía ; pude | Fähigkeit damals → <b>podía</b>. | Als ich jung war, konnte ich zehn Kilometer laufen.
M | ___ (tener) un accidente el lunes. | *Tuve ; Tenía | Einmaliges Ereignis → <b>tuve</b>. | Am Montag hatte ich einen Unfall.
M | ___ (tener) un perro que se llamaba Max. | *Tenía ; Tuve | Beschreibung, Besitz über längere Zeit → <b>tenía</b>. | Ich hatte einen Hund, der Max hieß.
M | Siempre que ___ a mi abuela, me daba chocolate. | *visitaba ; visité | Wiederholung (siempre que) → <b>visitaba</b>. | Immer wenn ich meine Oma besuchte, gab sie mir Schokolade.
M | Estaba leyendo cuando ___ la luz. | *se fue ; se iba | Unterbrechendes Ereignis → <b>se fue</b> (der Strom fiel aus). | Ich las gerade, als der Strom ausfiel.
M | El sol ___ y los pájaros cantaban. | *brillaba ; brilló | Beschreibung, Szenerie → <b>brillaba</b>. | Die Sonne schien und die Vögel sangen.
M | Primero ___, luego me vestí y salí. | *me duché ; me duchaba | Handlungskette → <b>me duché</b>. | Zuerst duschte ich, dann zog ich mich an und ging.
M | Hace dos años ___ a Madrid. | *me mudé ; me mudaba | <i>hace dos años</i> = Zeitpunkt → <b>me mudé</b>. | Vor zwei Jahren bin ich nach Madrid gezogen.
M | Cuando ___ estudiante, compartía piso. | *era ; fui | Lebensphase → <b>era</b>. | Als ich Student war, wohnte ich in einer WG.
M | Fui estudiante durante cinco años. Esa frase está ___. | *bien ; mal | Mit abgeschlossener Dauer (<i>durante cinco años</i>) ist <b>fui</b> richtig. | Ich war fünf Jahre lang Student.
G | Cuando ___ pequeña, mi familia vivía en Bilbao. (ser) | era | Lebensphase → <b>era</b>. | Als ich klein war, wohnte meine Familie in Bilbao.
G | De repente ___ un ruido. (oír, nosotros) | oímos | Plötzliches Ereignis → <b>oímos</b>. | Plötzlich hörten wir ein Geräusch.
G | El restaurante ___ lleno, así que nos fuimos. (estar) | estaba | Zustand als Hintergrund → <b>estaba</b>. | Das Restaurant war voll, also gingen wir.
G | Cuando era niño, siempre ___ a las nueve. (acostarse, yo) | me acostaba | Gewohnheit → <b>me acostaba</b>. | Als Kind ging ich immer um neun ins Bett.
G | Anoche ___ a las doce. (acostarse, yo) | me acosté | Einmalig → <b>me acosté</b>. | Gestern Abend bin ich um zwölf ins Bett gegangen.
G | ___ las cinco de la tarde cuando ocurrió el accidente. (ser) | Eran | Uhrzeit → <b>eran</b>. | Es war fünf Uhr nachmittags, als der Unfall passierte.
G | Mientras nosotros ___, ellos jugaban a las cartas. (charlar) | charlábamos | Zwei parallele Hintergründe → beide Imperfecto: <b>charlábamos</b>. | Während wir plauderten, spielten sie Karten.
G | El año pasado ___ (yo) la carrera. (terminar) | terminé | Abschluss eines Ereignisses → <b>terminé</b>. | Letztes Jahr habe ich mein Studium abgeschlossen.
G | El niño ___ porque tenía hambre. (llorar) | lloraba | Zustand/Hintergrund mit Grund → <b>lloraba</b>. | Das Kind weinte, weil es Hunger hatte.
G | La película ___ muy aburrida, así que me dormí. (ser) | era ; fue | Bewertung des ganzen Films: <b>fue</b>; als Hintergrund für das Einschlafen: <b>era</b>. Beides geht. | Der Film war sehr langweilig, also schlief ich ein.
M | Ich ging gerade aus dem Haus, als es zu regnen begann. | *Salía de casa cuando empezó a llover. ; Salí de casa cuando empezaba a llover. ; Salía de casa cuando empezaba a llover. | Laufend (<i>salía</i>) + Ereignis (<i>empezó</i>). | salir = hinausgehen
M | Früher wohnten wir in Madrid; 2015 zogen wir um. | *Antes vivíamos en Madrid; en 2015 nos mudamos. ; Antes vivimos en Madrid; en 2015 nos mudábamos. | Früher (Zustand) → Imperfecto, Jahr (Ereignis) → Indefinido. | mudarse = umziehen
M | Es war spät und ich war müde. | *Era tarde y estaba cansado. ; Fue tarde y estuve cansado. | Beschreibung → beides Imperfecto. | tarde = spät
M | Er rief an, als ich duschte. | *Llamó cuando me duchaba. ; Llamaba cuando me duché. | Ereignis (<i>llamó</i>) + Hintergrund (<i>me duchaba</i>). | ducharse = duschen
M | Gestern war ich im Kino. | *Ayer fui al cine. ; Ayer iba al cine. | Abgeschlossen, einmalig → <b>fui</b>. | el cine = das Kino
M | Wir waren zwei Wochen in Italien. | *Estuvimos dos semanas en Italia. ; Estábamos dos semanas en Italia. | Abgeschlossene Dauer → <b>estuvimos</b>. | Italia = Italien
M | Als Kind hatte ich keine Angst vor Hunden. | *De niño no tenía miedo a los perros. ; De niño no tuve miedo a los perros. | Zustand in der Kindheit → <b>tenía</b>. | el miedo = die Angst
M | Plötzlich verstand ich alles. | *De repente lo entendí todo. ; De repente lo entendía todo. | Plötzlicher Moment → <b>entendí</b>. | entender = verstehen
M | ¿Por qué no ___ ayer? – Porque tenía que trabajar. | *viniste ; venías | Frage nach einer einmaligen Handlung → <b>viniste</b>. | Warum bist du gestern nicht gekommen? – Weil ich arbeiten musste.
M | Se ___ el pie jugando al fútbol. | *rompió ; rompía | Ereignis → <b>rompió</b>; Hintergrund: <i>jugando</i>. | Er brach sich beim Fußballspielen den Fuß.
M | Mi primer coche ___ rojo. | *era ; fue | Beschreibung → <b>era</b>. | Mein erstes Auto war rot.
M | La reunión ___ un desastre. | *fue ; era | Bewertung eines abgeschlossenen Ereignisses → <b>fue</b>. | Die Besprechung war ein Desaster.
M | Cuando vivía en Berlín, ___ al teatro cada semana. | *iba ; fui | Wiederholung → <b>iba</b>. | Als ich in Berlin wohnte, ging ich jede Woche ins Theater.
M | Cuando vivía en Berlín, ___ al teatro una vez. | *fui ; iba | Einmalig → <b>fui</b>. | Als ich in Berlin wohnte, ging ich einmal ins Theater.
M | Te llamé porque ___ hablar contigo. | *necesitaba ; necesité | Grund, Bedürfnis (Zustand) → <b>necesitaba</b>. | Ich habe dich angerufen, weil ich mit dir reden musste.
M | Nos ___ en una cafetería. (encontrarse) | *encontramos ; encontrábamos | Ereignis → <b>encontramos</b>. | Wir trafen uns in einem Café.
"""
