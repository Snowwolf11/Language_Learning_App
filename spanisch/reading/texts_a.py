"""Lesetexte A1 und A2.

Format:
  ## id | Niveau | Emoji | spanischer Titel | deutscher Titel | kurze Beschreibung
  T | spanischer Absatz || deutsche Übersetzung
  G | Wortform | Erklärung                         (Glossar für Formen, die nicht im Wörterbuch stehen)
  Q | Frage | *richtig ; falsch ; falsch ; falsch | Erklärung (optional)
"""

RAW = """
## laura | A1 | 👩 | Me llamo Laura | Ich heiße Laura | Eine junge Frau aus Valencia stellt sich und ihre Familie vor.
T | Hola, me llamo Laura y tengo veinticinco años. Soy de Valencia, una ciudad grande en el este de España. Vivo en un piso pequeño cerca de la playa. || Hallo, ich heiße Laura und bin fünfundzwanzig Jahre alt. Ich komme aus Valencia, einer großen Stadt im Osten Spaniens. Ich wohne in einer kleinen Wohnung in der Nähe des Strandes.
T | Soy enfermera y trabajo en un hospital. Mi trabajo es difícil, pero me gusta mucho. || Ich bin Krankenschwester und arbeite in einem Krankenhaus. Meine Arbeit ist schwer, aber sie gefällt mir sehr.
T | Mi familia no es muy grande. Mis padres se llaman Antonio y Rosa. Tengo un hermano, Javier. Él es estudiante y vive en Madrid. También tengo un gato, Pipo. Es negro y muy simpático. || Meine Familie ist nicht sehr groß. Meine Eltern heißen Antonio und Rosa. Ich habe einen Bruder, Javier. Er ist Student und wohnt in Madrid. Ich habe auch einen Kater, Pipo. Er ist schwarz und sehr lieb.
T | En mi tiempo libre, me gusta nadar y leer. Los domingos como con mis padres. || In meiner Freizeit schwimme ich gern und lese. Sonntags esse ich mit meinen Eltern.
G | llamo | me llamo = ich heiße (llamarse)
G | tengo | ich habe (tener)
G | soy | ich bin (ser)
G | vivo | ich wohne (vivir)
G | trabajo | ich arbeite (trabajar) / die Arbeit
G | gusta | gefällt (gustar)
G | llaman | se llaman = sie heißen (llamarse)
G | vive | er/sie wohnt (vivir)
G | es | er/sie/es ist (ser)
G | como | ich esse (comer) / wie
G | nadar | schwimmen
G | leer | lesen
G | domingos | los domingos = sonntags
G | padres | die Eltern
Q | Wie alt ist Laura? | *25 Jahre ; 20 Jahre ; 35 Jahre ; 52 Jahre | „Tengo veinticinco años“ = Ich bin 25.
Q | Wo wohnt Laura? | *In einer kleinen Wohnung nahe am Strand ; In einem großen Haus in Madrid ; Bei ihren Eltern ; In einem Krankenhaus | „Vivo en un piso pequeño cerca de la playa.“
Q | Was ist Laura von Beruf? | *Krankenschwester ; Studentin ; Lehrerin ; Ärztin | „Soy enfermera.“
Q | Wer ist Javier? | *Ihr Bruder ; Ihr Vater ; Ihr Freund ; Ihre Katze | „Tengo un hermano, Javier.“
Q | Was macht Laura sonntags? | *Sie isst mit ihren Eltern. ; Sie arbeitet im Krankenhaus. ; Sie fährt nach Madrid. ; Sie geht schwimmen. | „Los domingos como con mis padres.“

## dia | A1 | ⏰ | Un día normal | Ein ganz normaler Tag | Der Tagesablauf von Daniel – vom Aufstehen bis zum Schlafengehen.
T | Daniel se levanta todos los días a las siete. Primero se ducha y después desayuna un café con leche y una tostada con tomate. || Daniel steht jeden Tag um sieben Uhr auf. Zuerst duscht er, und danach frühstückt er einen Milchkaffee und einen Toast mit Tomate.
T | A las ocho sale de casa y va al trabajo en autobús. Trabaja en una oficina en el centro de la ciudad. A las dos come con sus compañeros en un restaurante. || Um acht verlässt er das Haus und fährt mit dem Bus zur Arbeit. Er arbeitet in einem Büro im Stadtzentrum. Um zwei isst er mit seinen Kollegen in einem Restaurant.
T | Por la tarde, termina a las seis. Después va al gimnasio o pasea con su perro por el parque. || Am Nachmittag hört er um sechs auf. Danach geht er ins Fitnessstudio oder geht mit seinem Hund im Park spazieren.
T | En España se cena tarde: Daniel cena a las nueve y media. Luego ve una serie en la tele y se acuesta a las once y media. || In Spanien isst man spät zu Abend: Daniel isst um halb zehn. Danach schaut er eine Serie im Fernsehen und geht um halb zwölf ins Bett.
G | levanta | se levanta = er steht auf (levantarse)
G | ducha | se ducha = er duscht (ducharse)
G | desayuna | er frühstückt (desayunar)
G | tostada | der Toast
G | sale | er geht hinaus (salir)
G | va | er geht / fährt (ir)
G | trabaja | er arbeitet (trabajar)
G | come | er isst (comer)
G | compañeros | die Kollegen
G | termina | er hört auf (terminar)
G | pasea | er geht spazieren (pasear)
G | cena | se cena = man isst zu Abend · cena = er isst zu Abend (cenar)
G | ve | er sieht (ver)
G | acuesta | se acuesta = er geht ins Bett (acostarse)
Q | Um wie viel Uhr steht Daniel auf? | *Um sieben ; Um acht ; Um sechs ; Um halb acht | „Se levanta a las siete.“
Q | Wie fährt Daniel zur Arbeit? | *Mit dem Bus ; Mit dem Auto ; Mit dem Fahrrad ; Zu Fuß | „Va al trabajo en autobús.“
Q | Wo isst Daniel zu Mittag? | *In einem Restaurant mit Kollegen ; Zu Hause ; Im Büro ; Im Park | „Come con sus compañeros en un restaurante.“
Q | Was macht Daniel nach der Arbeit? | *Er geht ins Fitnessstudio oder mit dem Hund spazieren. ; Er schaut sofort fern. ; Er geht einkaufen. ; Er arbeitet weiter. | „Va al gimnasio o pasea con su perro.“
Q | Wann isst Daniel zu Abend? | *Um halb zehn ; Um sechs ; Um acht ; Um halb zwölf | „Cena a las nueve y media.“

## mercado | A1 | 🍅 | En el mercado | Auf dem Markt | Carmen kauft auf dem Markt ein – ein kurzer Dialog.
T | Es sábado por la mañana. Carmen va al mercado del barrio. Hay mucha gente y muchos puestos con fruta, verdura, pescado y carne. || Es ist Samstagmorgen. Carmen geht auf den Markt in ihrem Viertel. Es gibt viele Leute und viele Stände mit Obst, Gemüse, Fisch und Fleisch.
T | —Buenos días. ¿A cuánto están las naranjas? —A dos euros el kilo. —Pues deme dos kilos, por favor. ¿Y las fresas? —Las fresas están muy buenas hoy: tres euros la caja. —Vale, una caja también. || „Guten Morgen. Was kosten die Orangen?“ – „Zwei Euro das Kilo.“ – „Dann geben Sie mir bitte zwei Kilo. Und die Erdbeeren?“ – „Die Erdbeeren sind heute sehr gut: drei Euro die Schale.“ – „Gut, auch eine Schale.“
T | —¿Algo más? —No, nada más. ¿Cuánto es? —Son siete euros. —Aquí tiene. ¡Gracias y hasta el sábado! || „Sonst noch etwas?“ – „Nein, das ist alles. Was macht das?“ – „Das macht sieben Euro.“ – „Bitte schön. Danke und bis Samstag!“
T | Carmen compra en el mercado todas las semanas. Los productos son frescos y los vendedores son muy amables. || Carmen kauft jede Woche auf dem Markt ein. Die Produkte sind frisch, und die Verkäufer sind sehr freundlich.
G | va | sie geht (ir)
G | hay | es gibt
G | puestos | die Stände
G | están | (sie) sind – hier: kosten (¿A cuánto están …?)
G | deme | geben Sie mir (dar, Imperativ usted)
G | caja | die Kiste, hier: die Schale
G | vale | okay, gut
G | algo | etwas
G | son | (sie) sind / das macht
G | tiene | aquí tiene = bitte schön (tener)
G | compra | sie kauft (ein) (comprar)
G | vendedores | die Verkäufer
Q | Wann geht Carmen auf den Markt? | *Am Samstagmorgen ; Am Sonntagabend ; Jeden Tag ; Am Freitag | „Es sábado por la mañana.“
Q | Wie viel kosten die Orangen? | *Zwei Euro das Kilo ; Drei Euro das Kilo ; Sieben Euro ; Ein Euro das Stück | „A dos euros el kilo.“
Q | Was kauft Carmen? | *Zwei Kilo Orangen und eine Schale Erdbeeren ; Fisch und Fleisch ; Ein Kilo Tomaten ; Nur Erdbeeren | Orangen und Erdbeeren.
Q | Wie viel bezahlt Carmen? | *Sieben Euro ; Fünf Euro ; Drei Euro ; Zehn Euro | „Son siete euros.“
Q | Warum kauft Carmen gern auf dem Markt? | *Die Produkte sind frisch und die Verkäufer freundlich. ; Es ist billiger als im Supermarkt. ; Der Markt ist neben ihrem Büro. ; Sie arbeitet dort. | „Los productos son frescos y los vendedores son muy amables.“

## ciudad | A1 | 🏛️ | Mi ciudad: Sevilla | Meine Stadt: Sevilla | Was es in Sevilla gibt und wo es liegt.
T | Sevilla está en el sur de España, en Andalucía. Es una ciudad muy bonita y antigua. Tiene más de seiscientos mil habitantes. || Sevilla liegt im Süden Spaniens, in Andalusien. Es ist eine sehr schöne und alte Stadt. Sie hat mehr als sechshunderttausend Einwohner.
T | En el centro hay una catedral enorme y una torre famosa: la Giralda. Al lado de la catedral está el Alcázar, un palacio con jardines preciosos. || Im Zentrum gibt es eine riesige Kathedrale und einen berühmten Turm: die Giralda. Neben der Kathedrale liegt der Alcázar, ein Palast mit wunderschönen Gärten.
T | El río de Sevilla se llama Guadalquivir. Por la tarde, mucha gente pasea por el río. Hay muchos bares y restaurantes con tapas muy ricas. || Der Fluss von Sevilla heißt Guadalquivir. Am Nachmittag gehen viele Leute am Fluss spazieren. Es gibt viele Bars und Restaurants mit sehr leckeren Tapas.
T | En verano hace mucho calor: a veces más de cuarenta grados. Por eso, la mejor época para visitar Sevilla es la primavera. || Im Sommer ist es sehr heiß: manchmal mehr als vierzig Grad. Deshalb ist der Frühling die beste Zeit, um Sevilla zu besuchen.
G | está | liegt / ist (estar)
G | tiene | sie hat (tener)
G | habitantes | die Einwohner
G | hay | es gibt
G | torre | der Turm
G | palacio | der Palast
G | jardines | die Gärten
G | llama | se llama = heißt (llamarse)
G | pasea | geht spazieren (pasear)
G | ricas | lecker (rico)
G | hace | hace calor = es ist heiß (hacer)
G | grados | Grad
G | época | die Zeit, Epoche
G | visitar | besuchen
Q | Wo liegt Sevilla? | *Im Süden Spaniens ; Im Norden Spaniens ; In der Mitte Spaniens ; Auf einer Insel | „Sevilla está en el sur de España.“
Q | Was ist die Giralda? | *Ein berühmter Turm ; Ein Fluss ; Ein Palast ; Ein Restaurant | „una torre famosa: la Giralda“
Q | Wie heißt der Fluss? | *Guadalquivir ; Alcázar ; Andalucía ; Giralda | „El río de Sevilla se llama Guadalquivir.“
Q | Wann ist die beste Zeit für einen Besuch? | *Im Frühling ; Im Sommer ; Im Winter ; Im August | „la mejor época para visitar Sevilla es la primavera“

## finde | A1 | 🎒 | El fin de semana | Das Wochenende | Was Pedro und seine Freunde am Wochenende gern machen – und was sie vorhaben.
T | Pedro tiene diecinueve años y es estudiante. Durante la semana estudia mucho, pero el fin de semana tiene tiempo libre. || Pedro ist neunzehn und Student. Unter der Woche lernt er viel, aber am Wochenende hat er Freizeit.
T | A Pedro le gusta mucho el deporte. Los sábados por la mañana juega al fútbol con sus amigos. Por la tarde, le gusta ir al cine o tomar algo en un bar. || Pedro mag Sport sehr. Samstagvormittags spielt er mit seinen Freunden Fußball. Nachmittags geht er gern ins Kino oder trinkt etwas in einer Bar.
T | Este fin de semana, Pedro y sus amigos van a hacer una excursión a la montaña. Van a salir el sábado muy temprano. Van a caminar, comer en el campo y dormir en una casa rural. || Dieses Wochenende machen Pedro und seine Freunde einen Ausflug in die Berge. Sie fahren am Samstag sehr früh los. Sie werden wandern, im Freien essen und in einem Landhaus übernachten.
T | A Pedro no le gusta levantarse temprano, pero esta vez no le importa. ¡Le encanta la naturaleza! || Pedro steht nicht gern früh auf, aber dieses Mal macht es ihm nichts aus. Er liebt die Natur!
G | tiene | er hat (tener)
G | estudia | er lernt / studiert (estudiar)
G | gusta | le gusta = er mag / es gefällt ihm (gustar)
G | juega | er spielt (jugar)
G | tomar | tomar algo = etwas trinken
G | van | van a + Infinitiv = sie werden … (ir a)
G | hacer | machen
G | salir | losgehen, losfahren
G | caminar | wandern, gehen
G | dormir | schlafen
G | levantarse | aufstehen
G | importa | no le importa = es macht ihm nichts aus (importar)
G | encanta | le encanta = er liebt (encantar)
G | rural | ländlich · casa rural = Landhaus, Ferienhaus
Q | Was macht Pedro samstagvormittags? | *Er spielt Fußball. ; Er lernt. ; Er geht ins Kino. ; Er schläft lange. | „Los sábados por la mañana juega al fútbol.“
Q | Was haben Pedro und seine Freunde dieses Wochenende vor? | *Einen Ausflug in die Berge ; Einen Kinoabend ; Eine Party ; Einen Strandtag | „van a hacer una excursión a la montaña“
Q | Wo übernachten sie? | *In einem Landhaus ; Im Zelt ; Im Hotel ; Zu Hause | „dormir en una casa rural“
Q | Was mag Pedro eigentlich nicht? | *Früh aufstehen ; Sport ; Die Natur ; Ins Kino gehen | „A Pedro no le gusta levantarse temprano.“

## galicia | A2 | 🌧️ | Mis vacaciones en Galicia | Mein Urlaub in Galicien | Ein Reisebericht in der Vergangenheit (Indefinido).
T | El verano pasado fui de vacaciones a Galicia, en el noroeste de España, con mi novia, Lena. Viajamos en tren desde Madrid y llegamos a Santiago de Compostela por la noche. || Letzten Sommer bin ich mit meiner Freundin Lena in den Urlaub nach Galicien gefahren, in den Nordwesten Spaniens. Wir sind mit dem Zug von Madrid aus gereist und abends in Santiago de Compostela angekommen.
T | Al día siguiente visitamos la catedral y paseamos por el casco antiguo. Comimos pulpo a la gallega en un restaurante pequeño. ¡Estaba buenísimo! || Am nächsten Tag haben wir die Kathedrale besichtigt und sind durch die Altstadt spaziert. Wir haben in einem kleinen Restaurant Pulpo a la gallega gegessen. Er war super lecker!
T | Después alquilamos un coche y fuimos a la costa. Las playas de Galicia son preciosas, pero el agua está muy fría. Lena se bañó; yo no. || Danach haben wir ein Auto gemietet und sind an die Küste gefahren. Die Strände Galiciens sind wunderschön, aber das Wasser ist sehr kalt. Lena ist baden gegangen, ich nicht.
T | El último día llovió mucho y no pudimos ir a la playa. Pero no pasó nada: entramos en un bar, tomamos un café y hablamos con unos señores muy simpáticos. Fue un viaje fantástico. || Am letzten Tag hat es viel geregnet, und wir konnten nicht an den Strand. Aber das war nicht schlimm: Wir sind in eine Bar gegangen, haben einen Kaffee getrunken und uns mit ein paar sehr netten Herren unterhalten. Es war eine fantastische Reise.
G | fui | ich ging / fuhr (ir, Indefinido)
G | viajamos | wir reisten (viajar, Indefinido)
G | llegamos | wir kamen an (llegar, Indefinido)
G | visitamos | wir besichtigten (visitar, Indefinido)
G | paseamos | wir gingen spazieren (pasear, Indefinido)
G | casco | el casco antiguo = die Altstadt
G | comimos | wir aßen (comer, Indefinido)
G | pulpo | der Krake · pulpo a la gallega = Krake auf galicische Art
G | estaba | war (estar, Imperfecto)
G | alquilamos | wir mieteten (alquilar, Indefinido)
G | fuimos | wir fuhren / gingen (ir, Indefinido)
G | bañó | se bañó = sie badete (bañarse, Indefinido)
G | llovió | es regnete (llover, Indefinido)
G | pudimos | no pudimos = wir konnten nicht (poder, Indefinido)
G | pasó | no pasó nada = es war nicht schlimm (pasar, Indefinido)
G | entramos | wir gingen hinein (entrar, Indefinido)
G | tomamos | wir tranken (tomar, Indefinido)
G | hablamos | wir sprachen (hablar, Indefinido)
G | fue | war (ser, Indefinido)
Q | Wie sind sie nach Galicien gereist? | *Mit dem Zug ; Mit dem Flugzeug ; Mit dem Auto ; Mit dem Bus | „Viajamos en tren desde Madrid.“
Q | Was haben sie in Santiago gegessen? | *Pulpo a la gallega ; Paella ; Tapas ; Tortilla | „Comimos pulpo a la gallega.“
Q | Wie ist das Wasser an der Küste? | *Sehr kalt ; Warm ; Schmutzig ; Gefährlich | „el agua está muy fría“
Q | Wer ist im Meer baden gegangen? | *Nur Lena ; Nur der Erzähler ; Beide ; Niemand | „Lena se bañó; yo no.“
Q | Was haben sie am letzten Tag gemacht? | *Sie waren in einer Bar und haben sich unterhalten. ; Sie waren am Strand. ; Sie sind nach Madrid zurückgefahren. ; Sie haben ein Auto gemietet. | „entramos en un bar, tomamos un café y hablamos …“

## pequeno | A2 | 🧒 | Cuando era pequeño | Als ich klein war | Ein Großvater erinnert sich an seine Kindheit (Imperfecto).
T | Cuando era pequeño, vivía con mis padres y mis cuatro hermanos en un pueblo de Extremadura. La casa era vieja y no tenía calefacción, pero era muy grande y tenía un patio con un limonero. || Als ich klein war, lebte ich mit meinen Eltern und meinen vier Geschwistern in einem Dorf in der Extremadura. Das Haus war alt und hatte keine Heizung, aber es war sehr groß und hatte einen Innenhof mit einem Zitronenbaum.
T | Mi padre trabajaba en el campo y mi madre cuidaba de la casa y de los animales. Teníamos gallinas, dos cerdos y un burro que se llamaba Platero, como el burro del famoso libro. || Mein Vater arbeitete auf dem Feld, und meine Mutter kümmerte sich um das Haus und die Tiere. Wir hatten Hühner, zwei Schweine und einen Esel, der Platero hieß, wie der Esel aus dem berühmten Buch.
T | No había televisión. Por las noches, mi abuela nos contaba historias y nosotros escuchábamos en silencio. Los domingos íbamos a misa y después jugábamos en la plaza con los otros niños. || Es gab keinen Fernseher. Abends erzählte uns meine Großmutter Geschichten, und wir hörten still zu. Sonntags gingen wir in die Messe und spielten danach mit den anderen Kindern auf dem Platz.
T | Éramos pobres, pero yo era feliz. Hoy mis nietos tienen móviles y ordenadores, y a veces pienso que se aburren más que yo cuando era niño. || Wir waren arm, aber ich war glücklich. Heute haben meine Enkel Handys und Computer, und manchmal denke ich, dass sie sich mehr langweilen als ich, als ich ein Kind war.
G | era | ich war / es war (ser, Imperfecto)
G | vivía | ich lebte (vivir, Imperfecto)
G | tenía | hatte (tener, Imperfecto)
G | calefacción | die Heizung
G | limonero | der Zitronenbaum
G | trabajaba | er arbeitete (trabajar, Imperfecto)
G | cuidaba | sie kümmerte sich um (cuidar, Imperfecto)
G | teníamos | wir hatten (tener, Imperfecto)
G | gallinas | die Hühner
G | cerdos | die Schweine
G | burro | der Esel
G | llamaba | se llamaba = hieß (llamarse, Imperfecto)
G | había | es gab (haber, Imperfecto)
G | contaba | sie erzählte (contar, Imperfecto)
G | escuchábamos | wir hörten zu (escuchar, Imperfecto)
G | íbamos | wir gingen (ir, Imperfecto)
G | misa | die Messe
G | jugábamos | wir spielten (jugar, Imperfecto)
G | éramos | wir waren (ser, Imperfecto)
G | nietos | die Enkel
G | aburren | se aburren = sie langweilen sich (aburrirse)
Q | Wo lebte der Erzähler als Kind? | *In einem Dorf in der Extremadura ; In Madrid ; Am Meer ; In einer Wohnung in der Stadt | „en un pueblo de Extremadura“
Q | Wer war Platero? | *Der Esel der Familie ; Sein Bruder ; Der Hund ; Ein Nachbar | „un burro que se llamaba Platero“
Q | Was machten die Kinder abends? | *Sie hörten den Geschichten der Großmutter zu. ; Sie schauten fern. ; Sie arbeiteten auf dem Feld. ; Sie gingen in die Messe. | „mi abuela nos contaba historias“
Q | Wie beschreibt der Erzähler seine Kindheit? | *Arm, aber glücklich ; Reich und langweilig ; Traurig und einsam ; Modern und bequem | „Éramos pobres, pero yo era feliz.“
Q | Was denkt er über seine Enkel? | *Dass sie sich manchmal mehr langweilen als er damals ; Dass sie zu viel arbeiten ; Dass sie ärmer sind ; Dass sie mehr Geschwister haben | „a veces pienso que se aburren más que yo“

## tortilla | A2 | 🍳 | La tortilla de patatas | Die spanische Kartoffeltortilla | Ein Rezept – und ein kleiner Streit über Zwiebeln.
T | La tortilla de patatas es uno de los platos más típicos de España. Se come en casa, en los bares y en las fiestas, fría o caliente. || Die Kartoffeltortilla ist eines der typischsten Gerichte Spaniens. Man isst sie zu Hause, in Bars und auf Festen, kalt oder warm.
T | Para cuatro personas necesitas seis huevos, cuatro patatas medianas, una cebolla, aceite de oliva y sal. || Für vier Personen brauchst du sechs Eier, vier mittelgroße Kartoffeln, eine Zwiebel, Olivenöl und Salz.
T | Primero, pela las patatas y córtalas en trozos finos. Corta también la cebolla. Fríe las patatas y la cebolla en mucho aceite, a fuego medio, unos veinte minutos. Mientras tanto, bate los huevos con un poco de sal. || Schäl zuerst die Kartoffeln und schneide sie in dünne Stücke. Schneide auch die Zwiebel. Brate Kartoffeln und Zwiebel in viel Öl bei mittlerer Hitze etwa zwanzig Minuten. In der Zwischenzeit verquirlst du die Eier mit etwas Salz.
T | Después, mezcla las patatas con los huevos y pon todo en la sartén. Cuando la tortilla está hecha por un lado, dale la vuelta con un plato. ¡Cuidado, es la parte más difícil! || Danach mischst du die Kartoffeln mit den Eiern und gibst alles in die Pfanne. Wenn die Tortilla auf einer Seite fertig ist, wendest du sie mit einem Teller. Vorsicht, das ist der schwierigste Teil!
T | Por cierto: en España hay una gran discusión. ¿Tortilla con cebolla o sin cebolla? Cada familia tiene su opinión. || Übrigens: In Spanien gibt es eine große Diskussion. Tortilla mit Zwiebeln oder ohne? Jede Familie hat ihre eigene Meinung.
G | se | se come = man isst (unpersönliches se)
G | necesitas | du brauchst (necesitar)
G | medianas | mittelgroß (mediano)
G | cebolla | die Zwiebel
G | pela | schäl! (pelar, Imperativ)
G | córtalas | schneide sie! (cortar + las)
G | corta | schneide! (cortar, Imperativ)
G | trozos | die Stücke
G | fríe | brate! (freír, Imperativ)
G | fuego | a fuego medio = bei mittlerer Hitze
G | bate | verquirle! (batir, Imperativ)
G | mezcla | mische! (mezclar, Imperativ)
G | pon | gib, stell! (poner, Imperativ)
G | sartén | die Pfanne
G | hecha | fertig (gegart) (hecho, hacer)
G | dale | dale la vuelta = wende sie (dar, Imperativ + le)
G | vuelta | dar la vuelta = umdrehen, wenden
G | cierto | por cierto = übrigens
Q | Wie viele Eier braucht man für vier Personen? | *Sechs ; Vier ; Acht ; Zwei | „seis huevos“
Q | Wie lange brät man die Kartoffeln? | *Etwa zwanzig Minuten ; Fünf Minuten ; Eine Stunde ; Zwei Minuten | „unos veinte minutos“
Q | Was ist der schwierigste Teil? | *Die Tortilla mit einem Teller zu wenden ; Die Kartoffeln zu schälen ; Die Eier zu verquirlen ; Die Zwiebel zu schneiden | „dale la vuelta con un plato … es la parte más difícil“
Q | Worüber streitet man in Spanien? | *Ob in die Tortilla Zwiebeln gehören ; Ob man sie kalt essen darf ; Welche Kartoffeln die besten sind ; Wer sie erfunden hat | „¿Tortilla con cebolla o sin cebolla?“

## mensaje | A2 | ✉️ | Un mensaje a una amiga | Eine Nachricht an eine Freundin | Sofía schreibt ihrer Freundin über ihren ersten Monat in Berlin (Perfecto & Futuro).
T | ¡Hola, Marta! ¿Qué tal estás? Perdona por no escribirte antes, pero este mes ha sido muy intenso. Como sabes, me he mudado a Berlín por trabajo. || Hallo Marta! Wie geht es dir? Entschuldige, dass ich dir nicht früher geschrieben habe, aber dieser Monat war sehr intensiv. Wie du weißt, bin ich wegen der Arbeit nach Berlin gezogen.
T | Ya he encontrado un piso: es pequeño, pero muy luminoso, y está cerca del trabajo. Mis compañeros son muy simpáticos y me han ayudado mucho. Esta semana he empezado un curso de alemán. ¡Es difícil! Los artículos me vuelven loca: der, die, das… || Ich habe schon eine Wohnung gefunden: Sie ist klein, aber sehr hell und liegt in der Nähe der Arbeit. Meine Kollegen sind sehr nett und haben mir viel geholfen. Diese Woche habe ich einen Deutschkurs angefangen. Er ist schwer! Die Artikel machen mich verrückt: der, die, das …
T | Todavía no he visitado muchos museos, pero he ido a un concierto y he probado la famosa currywurst. No está mal, pero prefiero las croquetas de mi madre. || Ich habe noch nicht viele Museen besucht, aber ich war auf einem Konzert und habe die berühmte Currywurst probiert. Nicht schlecht, aber ich mag die Kroketten meiner Mutter lieber.
T | En diciembre volveré a Madrid para Navidad. ¿Quedaremos para tomar algo? Te echo mucho de menos. ¡Un abrazo muy fuerte! Sofía || Im Dezember komme ich zu Weihnachten nach Madrid zurück. Treffen wir uns auf einen Drink? Ich vermisse dich sehr. Ganz liebe Grüße! Sofía
G | escribirte | dir schreiben (escribir + te)
G | sido | ha sido = ist gewesen / war (ser, Perfecto)
G | mudado | me he mudado = ich bin umgezogen (mudarse, Perfecto)
G | encontrado | he encontrado = ich habe gefunden (encontrar, Perfecto)
G | luminoso | hell
G | ayudado | han ayudado = haben geholfen (ayudar, Perfecto)
G | empezado | he empezado = ich habe angefangen (empezar, Perfecto)
G | vuelven | me vuelven loca = machen mich verrückt (volver)
G | visitado | he visitado = ich habe besucht (visitar, Perfecto)
G | ido | he ido = ich bin gegangen / war (ir, Perfecto)
G | probado | he probado = ich habe probiert (probar, Perfecto)
G | prefiero | ich mag lieber (preferir)
G | volveré | ich werde zurückkommen (volver, Futuro)
G | quedaremos | ¿quedaremos? = treffen wir uns? (quedar, Futuro)
G | echo | te echo de menos = ich vermisse dich (echar)
G | abrazo | die Umarmung · un abrazo = liebe Grüße
Q | Warum ist Sofía nach Berlin gezogen? | *Wegen der Arbeit ; Wegen ihres Freundes ; Zum Studieren ; Für den Urlaub | „me he mudado a Berlín por trabajo“
Q | Wie ist ihre Wohnung? | *Klein, aber hell ; Groß und dunkel ; Teuer und weit weg ; Alt und laut | „es pequeño, pero muy luminoso“
Q | Was findet Sofía am Deutschkurs schwer? | *Die Artikel ; Die Aussprache ; Die Lehrerin ; Die Zahlen | „Los artículos me vuelven loca: der, die, das…“
Q | Was isst Sofía lieber als Currywurst? | *Die Kroketten ihrer Mutter ; Pizza ; Paella ; Tortilla | „prefiero las croquetas de mi madre“
Q | Wann kommt Sofía nach Madrid? | *Im Dezember, zu Weihnachten ; Nächste Woche ; Im Sommer ; Gar nicht | „En diciembre volveré a Madrid para Navidad.“

## camino | A2 | 🥾 | El Camino de Santiago | Der Jakobsweg | Ein Infotext über den berühmtesten Pilgerweg Europas.
T | El Camino de Santiago es una ruta de peregrinación muy antigua. Desde hace más de mil años, personas de todo el mundo caminan hasta Santiago de Compostela, en Galicia, donde según la tradición está la tumba del apóstol Santiago. || Der Jakobsweg ist ein sehr alter Pilgerweg. Seit über tausend Jahren wandern Menschen aus der ganzen Welt nach Santiago de Compostela in Galicien, wo der Überlieferung nach das Grab des Apostels Jakobus liegt.
T | Hay muchos caminos diferentes. El más famoso es el Camino Francés, que empieza en los Pirineos y tiene unos ochocientos kilómetros. La mayoría de los peregrinos hace solo los últimos cien kilómetros. || Es gibt viele verschiedene Wege. Der berühmteste ist der Camino Francés, der in den Pyrenäen beginnt und etwa achthundert Kilometer lang ist. Die meisten Pilger gehen nur die letzten hundert Kilometer.
T | Los peregrinos llevan una credencial, una especie de pasaporte. En cada albergue o bar reciben un sello. Al final, con los sellos, pueden pedir la "Compostela", un certificado oficial. || Die Pilger tragen eine Credencial bei sich, eine Art Pass. In jeder Herberge oder Bar bekommen sie einen Stempel. Am Ende können sie mit den Stempeln die „Compostela“ beantragen, eine offizielle Urkunde.
T | Hoy no todos hacen el Camino por motivos religiosos. Muchos lo hacen por deporte, por la naturaleza o para pensar en su vida. Lo que todos dicen es lo mismo: es una experiencia inolvidable. || Heute gehen nicht alle aus religiösen Gründen. Viele gehen den Weg wegen des Sports, der Natur oder um über ihr Leben nachzudenken. Was alle sagen, ist dasselbe: Es ist ein unvergessliches Erlebnis.
G | peregrinación | die Pilgerfahrt
G | caminan | sie wandern (caminar)
G | según | laut, gemäß
G | tumba | das Grab
G | apóstol | der Apostel
G | empieza | beginnt (empezar)
G | mayoría | la mayoría = die meisten, die Mehrheit
G | peregrinos | die Pilger
G | llevan | sie tragen (bei sich) (llevar)
G | credencial | der Pilgerausweis
G | especie | una especie de = eine Art
G | albergue | die Herberge
G | reciben | sie bekommen (recibir)
G | sello | der Stempel
G | pueden | sie können (poder)
G | pedir | beantragen, bitten um
G | certificado | die Urkunde, Bescheinigung
G | motivos | die Gründe
G | dicen | sie sagen (decir)
G | inolvidable | unvergesslich
Q | Wohin führt der Jakobsweg? | *Nach Santiago de Compostela ; Nach Madrid ; In die Pyrenäen ; Nach Frankreich | „caminan hasta Santiago de Compostela“
Q | Wie lang ist der Camino Francés ungefähr? | *800 km ; 100 km ; 1000 km ; 80 km | „tiene unos ochocientos kilómetros“
Q | Was ist die „credencial“? | *Eine Art Pilgerpass für Stempel ; Ein Hotel ; Eine Kirche ; Eine Fahrkarte | „una especie de pasaporte“
Q | Warum gehen heute viele den Weg? | *Aus Sport, wegen der Natur oder zum Nachdenken ; Nur aus religiösen Gründen ; Weil es billig ist ; Für die Arbeit | „por deporte, por la naturaleza o para pensar en su vida“
"""
