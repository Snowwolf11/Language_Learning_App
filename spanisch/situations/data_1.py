"""Alltagssituationen, Teil 1.

Format:
  ## id | Emoji | Titel | Niveau | Kurzbeschreibung
  P | spanischer Satz | deutsche Bedeutung | Hinweis (optional)
  D | Sprecher | spanische Zeile | deutsche Übersetzung
"""

RAW = """
## saludos | 👋 | Begrüßen & Verabschieden | A1 | Hallo sagen, nach dem Befinden fragen und sich höflich verabschieden.
P | ¡Hola! | Hallo! | Passt immer – zu Freunden und Fremden.
P | Buenos días. | Guten Morgen. / Guten Tag. | Bis zum Mittagessen (in Spanien ca. 14 Uhr).
P | Buenas tardes. | Guten Tag. / Guten Abend. | Vom Mittagessen bis es dunkel wird.
P | Buenas noches. | Guten Abend. / Gute Nacht. | Sowohl zur Begrüßung am Abend als auch zum Abschied.
P | ¿Qué tal? | Wie geht's? | Locker und sehr häufig – oft reicht als Antwort „bien“.
P | ¿Cómo estás? | Wie geht es dir? | Zu einer Person, die man duzt.
P | ¿Cómo está usted? | Wie geht es Ihnen? | Höflich, zu älteren oder fremden Personen.
P | Muy bien, gracias. ¿Y tú? | Sehr gut, danke. Und dir? |
P | Más o menos. | Es geht so. |
P | Adiós. | Tschüss. / Auf Wiedersehen. |
P | Hasta luego. | Bis später. / Tschüss. | Wird oft auch gesagt, wenn man sich nicht so bald wiedersieht.
P | Hasta mañana. | Bis morgen. |
P | Hasta pronto. | Bis bald. |
P | Nos vemos. | Wir sehen uns. |
P | Que tengas un buen día. | Hab einen schönen Tag. |
P | Igualmente. | Gleichfalls. |
D | Lucía | ¡Hola, Pablo! ¿Qué tal? | Hallo, Pablo! Wie geht's?
D | Pablo | Muy bien, gracias. ¿Y tú? | Sehr gut, danke. Und dir?
D | Lucía | Bien también. Oye, ¿vas a la universidad? | Auch gut. Sag mal, gehst du zur Uni?
D | Pablo | Sí, tengo clase a las diez. | Ja, ich habe um zehn Unterricht.
D | Lucía | Vale. Pues nos vemos luego. | Okay. Dann sehen wir uns später.
D | Pablo | ¡Hasta luego! Que tengas un buen día. | Bis später! Hab einen schönen Tag.
D | Lucía | ¡Igualmente! | Gleichfalls!

## presentarse | 🙋 | Sich vorstellen | A1 | Name, Herkunft, Wohnort, Beruf – und das Gegenüber kennenlernen.
P | ¿Cómo te llamas? | Wie heißt du? |
P | Me llamo Anna. | Ich heiße Anna. |
P | Soy de Alemania. | Ich komme aus Deutschland. | Österreich = Austria, die Schweiz = Suiza.
P | ¿De dónde eres? | Woher kommst du? |
P | Vivo en Múnich. | Ich wohne in München. |
P | ¿Dónde vives? | Wo wohnst du? |
P | Soy profesora. | Ich bin Lehrerin. | Berufe ohne Artikel: <i>soy médico</i>.
P | ¿A qué te dedicas? | Was machst du beruflich? |
P | Tengo treinta años. | Ich bin dreißig Jahre alt. | Alter mit <i>tener</i>!
P | Hablo un poco de español. | Ich spreche ein bisschen Spanisch. |
P | Estoy aprendiendo español. | Ich lerne gerade Spanisch. |
P | Encantado. / Encantada. | Freut mich. | Männer sagen <i>encantado</i>, Frauen <i>encantada</i>.
P | Mucho gusto. | Sehr erfreut. | Passt für alle.
P | Te presento a mi marido. | Ich stelle dir meinen Mann vor. |
P | ¿Puedes hablar más despacio, por favor? | Kannst du bitte langsamer sprechen? | Rettet jedes Gespräch!
D | Carmen | Hola, soy Carmen. ¿Cómo te llamas? | Hallo, ich bin Carmen. Wie heißt du?
D | Anna | Me llamo Anna. Encantada. | Ich heiße Anna. Freut mich.
D | Carmen | Encantada. ¿De dónde eres, Anna? | Freut mich. Woher kommst du, Anna?
D | Anna | Soy de Alemania, de Múnich. ¿Y tú? | Ich komme aus Deutschland, aus München. Und du?
D | Carmen | Yo soy de Sevilla. ¿Y qué haces aquí? | Ich bin aus Sevilla. Und was machst du hier?
D | Anna | Estoy de vacaciones y estoy aprendiendo español. | Ich bin im Urlaub und lerne gerade Spanisch.
D | Carmen | ¡Pues hablas muy bien! | Na, du sprichst sehr gut!
D | Anna | Gracias, pero solo un poco. | Danke, aber nur ein bisschen.

## cafe | ☕ | Im Café & in der Bar | A1 | Bestellen, nach dem Preis fragen und bezahlen.
P | Un café con leche, por favor. | Einen Milchkaffee, bitte. |
P | Un café solo. | Einen Espresso. | <i>Solo</i> = schwarz und klein. <i>Cortado</i> = mit einem Schuss Milch.
P | Para mí, una caña. | Für mich ein kleines Bier (vom Fass). | <i>Una caña</i> = kleines Bier, typisch in Spanien.
P | ¿Me pone un agua sin gas? | Bringen Sie mir ein stilles Wasser? | <i>¿Me pone …?</i> ist in Spanien die übliche Bestellung.
P | ¿Qué tienen para comer? | Was haben Sie zu essen? |
P | ¿Tienen bocadillos? | Haben Sie belegte Brötchen? |
P | Una ración de patatas bravas. | Eine Portion Patatas Bravas. | <i>Ración</i> = große Portion, <i>tapa</i> = kleine.
P | ¿Está libre esta mesa? | Ist dieser Tisch frei? |
P | ¿Cuánto es? | Wie viel macht das? |
P | La cuenta, por favor. | Die Rechnung, bitte. |
P | ¿Puedo pagar con tarjeta? | Kann ich mit Karte zahlen? |
P | Quédese con el cambio. | Stimmt so. | Wörtlich: Behalten Sie das Wechselgeld.
P | Otro, por favor. | Noch einen, bitte. |
P | ¿Dónde están los servicios? | Wo sind die Toiletten? | Auch: <i>¿Dónde está el baño?</i>
P | Para llevar. | Zum Mitnehmen. |
D | Camarero | ¡Buenos días! ¿Qué le pongo? | Guten Morgen! Was darf's sein?
D | Cliente | Un café con leche y un cruasán, por favor. | Einen Milchkaffee und ein Croissant, bitte.
D | Camarero | ¿Algo más? | Sonst noch etwas?
D | Cliente | No, nada más, gracias. | Nein, nichts weiter, danke.
D | Camarero | Aquí tiene. | Bitte schön.
D | Cliente | ¿Cuánto es? | Wie viel macht das?
D | Camarero | Son tres euros con cincuenta. | Das macht drei Euro fünfzig.
D | Cliente | Tome. Quédese con el cambio. | Bitte. Stimmt so.

## restaurante | 🍽️ | Im Restaurant | A1 | Einen Tisch bekommen, bestellen, Wünsche äußern und bezahlen.
P | Una mesa para dos, por favor. | Einen Tisch für zwei, bitte. |
P | Tenemos una reserva a nombre de Müller. | Wir haben eine Reservierung auf den Namen Müller. |
P | ¿Nos trae la carta, por favor? | Bringen Sie uns bitte die Speisekarte? |
P | ¿Qué nos recomienda? | Was empfehlen Sie uns? |
P | ¿Qué lleva este plato? | Was ist in diesem Gericht? |
P | De primero, una ensalada. | Als Vorspeise einen Salat. | Menú del día: <i>primero, segundo, postre</i>.
P | De segundo, el pescado. | Als Hauptgericht den Fisch. |
P | Soy vegetariano. / Soy vegetariana. | Ich bin Vegetarier(in). |
P | Soy alérgico a los frutos secos. | Ich bin allergisch gegen Nüsse. |
P | Sin picante, por favor. | Bitte nicht scharf. |
P | ¿Nos trae más pan? | Bringen Sie uns noch Brot? |
P | Estaba todo muy rico. | Es war alles sehr lecker. |
P | ¿Está incluido el servicio? | Ist die Bedienung inbegriffen? | In Spanien gibt man meist etwas Kleingeld, ca. 5–10 %.
P | Para beber, una botella de vino tinto. | Zu trinken eine Flasche Rotwein. |
P | ¿Me puede traer otro tenedor? | Können Sie mir eine andere Gabel bringen? |
P | La cuenta, por favor. ¿Pagamos por separado? | Die Rechnung, bitte. Können wir getrennt zahlen? |
D | Camarera | Buenas noches. ¿Tienen reserva? | Guten Abend. Haben Sie reserviert?
D | Cliente | No. ¿Tiene una mesa para dos? | Nein. Haben Sie einen Tisch für zwei?
D | Camarera | Sí, aquí junto a la ventana. ¿Qué desean beber? | Ja, hier am Fenster. Was möchten Sie trinken?
D | Cliente | Una botella de agua y dos copas de vino tinto. | Eine Flasche Wasser und zwei Gläser Rotwein.
D | Camarera | ¿Y para comer? | Und zu essen?
D | Cliente | ¿Qué nos recomienda? | Was empfehlen Sie uns?
D | Camarera | La paella de marisco está muy buena. | Die Meeresfrüchte-Paella ist sehr gut.
D | Cliente | Perfecto, una paella para dos, entonces. | Perfekt, dann eine Paella für zwei.

## compras | 🛒 | Einkaufen: Markt & Supermarkt | A1 | Nach Produkten fragen, Mengen angeben, Preise verstehen.
P | ¿Cuánto cuesta esto? | Wie viel kostet das? |
P | ¿Cuánto cuestan los tomates? | Wie viel kosten die Tomaten? |
P | Un kilo de naranjas, por favor. | Ein Kilo Orangen, bitte. |
P | Medio kilo de queso. | Ein halbes Kilo Käse. |
P | Cien gramos de jamón. | Hundert Gramm Schinken. |
P | Una barra de pan. | Ein Baguette / ein Brot. | Das typische lange Weißbrot.
P | ¿Tiene bolsas? | Haben Sie Tüten? |
P | ¿Dónde está la leche? | Wo ist die Milch? |
P | ¿Me da dos de esos? | Geben Sie mir zwei davon? |
P | Nada más, gracias. | Das ist alles, danke. |
P | ¿Quién es el último? | Wer ist der Letzte? | So stellt man sich am Markt an – dann weiß man, nach wem man dran ist.
P | ¿A cuánto está el kilo? | Was kostet das Kilo? | Typisch auf dem Markt.
P | Está demasiado caro. | Das ist zu teuer. |
P | ¿Está abierto el domingo? | Ist am Sonntag geöffnet? |
P | Una docena de huevos. | Ein Dutzend Eier. |
D | Cliente | ¿Quién es el último? | Wer ist der Letzte?
D | Señora | Yo. | Ich.
D | Vendedor | ¿Qué le pongo? | Was darf's sein?
D | Cliente | Un kilo de tomates y medio kilo de fresas. | Ein Kilo Tomaten und ein halbes Kilo Erdbeeren.
D | Vendedor | ¿Algo más? | Sonst noch etwas?
D | Cliente | Sí, una lechuga. ¿Cuánto es todo? | Ja, einen Kopfsalat. Wie viel macht alles?
D | Vendedor | Son seis euros con veinte. | Das macht sechs Euro zwanzig.
D | Cliente | Aquí tiene. ¡Gracias! | Bitte schön. Danke!

## camino | 🗺️ | Nach dem Weg fragen | A1 | Fragen, wo etwas ist – und die Antwort verstehen.
P | Perdone, ¿dónde está la estación? | Entschuldigung, wo ist der Bahnhof? | <i>Perdone</i> = höflich (usted), <i>perdona</i> = zu Bekannten.
P | ¿Hay un supermercado por aquí? | Gibt es hier in der Nähe einen Supermarkt? |
P | ¿Está lejos? | Ist es weit? |
P | Está cerca. | Es ist in der Nähe. |
P | Siga todo recto. | Gehen Sie geradeaus. |
P | Gire a la derecha. | Biegen Sie rechts ab. |
P | Gire a la izquierda. | Biegen Sie links ab. |
P | La primera calle a la izquierda. | Die erste Straße links. |
P | Al final de la calle. | Am Ende der Straße. |
P | Enfrente del banco. | Gegenüber der Bank. |
P | Al lado de la farmacia. | Neben der Apotheke. |
P | En la esquina. | An der Ecke. |
P | ¿Se puede ir andando? | Kann man zu Fuß gehen? |
P | Está a diez minutos a pie. | Es ist zehn Minuten zu Fuß. |
P | Me he perdido. | Ich habe mich verlaufen. |
D | Turista | Perdone, ¿sabe dónde está el museo? | Entschuldigung, wissen Sie, wo das Museum ist?
D | Señor | Sí, claro. Siga todo recto hasta la plaza. | Ja, klar. Gehen Sie geradeaus bis zum Platz.
D | Turista | ¿Y después? | Und danach?
D | Señor | En la plaza, gire a la izquierda. El museo está al final de la calle. | Am Platz biegen Sie links ab. Das Museum ist am Ende der Straße.
D | Turista | ¿Está lejos? | Ist es weit?
D | Señor | No, está a cinco minutos a pie. | Nein, es ist fünf Minuten zu Fuß.
D | Turista | Muchas gracias. | Vielen Dank.
D | Señor | De nada. | Gern geschehen.

## transporte | 🚌 | Bus, Bahn & Taxi | A2 | Fahrkarten kaufen, nach Verbindungen fragen und Taxi fahren.
P | Un billete para Valencia, por favor. | Eine Fahrkarte nach Valencia, bitte. | In Lateinamerika: <i>boleto</i>.
P | De ida y vuelta. | Hin und zurück. |
P | Solo de ida. | Nur Hinfahrt. |
P | ¿A qué hora sale el próximo tren? | Um wie viel Uhr fährt der nächste Zug? |
P | ¿De qué andén sale? | Von welchem Gleis fährt er ab? |
P | ¿Este autobús va al centro? | Fährt dieser Bus ins Zentrum? |
P | ¿Dónde tengo que bajarme? | Wo muss ich aussteigen? |
P | ¿Cuántas paradas faltan? | Wie viele Haltestellen sind es noch? |
P | Tengo que hacer transbordo. | Ich muss umsteigen. |
P | El tren lleva retraso. | Der Zug hat Verspätung. |
P | ¿Me puede llamar un taxi? | Können Sie mir ein Taxi rufen? |
P | Al aeropuerto, por favor. | Zum Flughafen, bitte. |
P | ¿Cuánto cuesta ir al centro? | Was kostet die Fahrt ins Zentrum? |
P | Pare aquí, por favor. | Halten Sie bitte hier. |
P | ¿Dónde se compra el billete? | Wo kauft man die Fahrkarte? |
D | Viajera | Buenos días. Un billete para Toledo, por favor. | Guten Morgen. Eine Fahrkarte nach Toledo, bitte.
D | Taquillero | ¿De ida y vuelta? | Hin und zurück?
D | Viajera | No, solo de ida. ¿A qué hora sale el próximo tren? | Nein, nur Hinfahrt. Wann fährt der nächste Zug?
D | Taquillero | A las once y cuarto, del andén tres. | Um Viertel nach elf, von Gleis drei.
D | Viajera | ¿Es directo? | Ist er direkt?
D | Taquillero | Sí, no tiene que hacer transbordo. Son doce euros. | Ja, Sie müssen nicht umsteigen. Das macht zwölf Euro.
D | Viajera | ¿Puedo pagar con tarjeta? | Kann ich mit Karte zahlen?
D | Taquillero | Claro. Aquí tiene su billete. ¡Buen viaje! | Natürlich. Hier ist Ihre Fahrkarte. Gute Reise!

## hotel | 🏨 | Im Hotel | A2 | Einchecken, nach Leistungen fragen und Probleme melden.
P | Tengo una reserva a nombre de Schmidt. | Ich habe eine Reservierung auf den Namen Schmidt. |
P | ¿Tienen una habitación libre? | Haben Sie ein Zimmer frei? |
P | Una habitación doble para tres noches. | Ein Doppelzimmer für drei Nächte. | Einzelzimmer = <i>habitación individual</i>.
P | ¿Está incluido el desayuno? | Ist das Frühstück inbegriffen? |
P | ¿A qué hora es el desayuno? | Um wie viel Uhr ist das Frühstück? |
P | ¿Cuál es la contraseña del wifi? | Wie ist das WLAN-Passwort? |
P | ¿A qué hora hay que dejar la habitación? | Um wie viel Uhr muss man das Zimmer verlassen? |
P | ¿Puedo dejar las maletas aquí? | Kann ich die Koffer hier lassen? |
P | El aire acondicionado no funciona. | Die Klimaanlage funktioniert nicht. |
P | No hay agua caliente. | Es gibt kein warmes Wasser. |
P | ¿Me puede despertar a las siete? | Können Sie mich um sieben wecken? |
P | La llave de la habitación, por favor. | Den Zimmerschlüssel, bitte. |
P | ¿Me puede dar otra toalla? | Können Sie mir noch ein Handtuch geben? |
P | La habitación es muy ruidosa. | Das Zimmer ist sehr laut. |
P | Quisiera pagar la cuenta. | Ich möchte die Rechnung bezahlen. |
D | Recepcionista | Buenas tardes. ¿En qué puedo ayudarle? | Guten Tag. Wie kann ich Ihnen helfen?
D | Huésped | Hola. Tengo una reserva a nombre de Schmidt. | Hallo. Ich habe eine Reservierung auf den Namen Schmidt.
D | Recepcionista | Sí, una habitación doble para tres noches. ¿Me deja su pasaporte? | Ja, ein Doppelzimmer für drei Nächte. Geben Sie mir Ihren Pass?
D | Huésped | Aquí tiene. ¿Está incluido el desayuno? | Bitte schön. Ist das Frühstück inbegriffen?
D | Recepcionista | Sí, de siete a diez y media en la primera planta. | Ja, von sieben bis halb elf im ersten Stock.
D | Huésped | Perfecto. ¿Y cuál es la contraseña del wifi? | Perfekt. Und wie ist das WLAN-Passwort?
D | Recepcionista | Está aquí, en la tarjeta. Su habitación es la 204. | Es steht hier auf der Karte. Ihr Zimmer ist die 204.
D | Huésped | Muchas gracias. | Vielen Dank.

## aeropuerto | ✈️ | Am Flughafen | A2 | Einchecken, Gepäck, Sicherheitskontrolle und Verspätungen.
P | ¿Dónde está el mostrador de facturación? | Wo ist der Check-in-Schalter? |
P | Quiero facturar esta maleta. | Ich möchte diesen Koffer aufgeben. |
P | Solo llevo equipaje de mano. | Ich habe nur Handgepäck. |
P | ¿Me da un asiento de ventanilla? | Geben Sie mir einen Fensterplatz? | Gangplatz = <i>asiento de pasillo</i>.
P | ¿De qué puerta sale el vuelo? | Von welchem Gate geht der Flug? |
P | El vuelo está retrasado. | Der Flug hat Verspätung. |
P | El vuelo ha sido cancelado. | Der Flug wurde gestrichen. |
P | ¿A qué hora empieza el embarque? | Wann beginnt das Boarding? |
P | Aquí tiene mi tarjeta de embarque. | Hier ist meine Bordkarte. |
P | No encuentro mi maleta. | Ich finde meinen Koffer nicht. |
P | Mi maleta no ha llegado. | Mein Koffer ist nicht angekommen. |
P | ¿Dónde se recoge el equipaje? | Wo holt man das Gepäck ab? |
P | ¿Tengo que quitarme los zapatos? | Muss ich die Schuhe ausziehen? |
P | Voy de vacaciones. | Ich mache Urlaub. | Antwort auf die Frage nach dem Reisegrund.
P | ¿Hay un autobús al centro? | Gibt es einen Bus ins Zentrum? |
D | Empleada | Buenos días. Su pasaporte, por favor. | Guten Morgen. Ihren Pass, bitte.
D | Pasajero | Aquí tiene. Quiero facturar esta maleta. | Bitte schön. Ich möchte diesen Koffer aufgeben.
D | Empleada | Muy bien. ¿Prefiere ventanilla o pasillo? | Sehr gut. Lieber Fenster oder Gang?
D | Pasajero | Ventanilla, por favor. | Fenster, bitte.
D | Empleada | Aquí tiene su tarjeta de embarque. Sale de la puerta B12. | Hier ist Ihre Bordkarte. Der Flug geht von Gate B12.
D | Pasajero | ¿A qué hora empieza el embarque? | Wann beginnt das Boarding?
D | Empleada | A las diez y veinte. Pero el vuelo lleva media hora de retraso. | Um zehn Uhr zwanzig. Aber der Flug hat eine halbe Stunde Verspätung.
D | Pasajero | Vale, gracias. | Okay, danke.

## medico | 🩺 | Beim Arzt & in der Apotheke | A2 | Beschwerden beschreiben, Termine machen, Medikamente besorgen.
P | Necesito un médico. | Ich brauche einen Arzt. |
P | Quisiera pedir cita con el médico. | Ich möchte einen Arzttermin vereinbaren. |
P | Me duele la cabeza. | Ich habe Kopfschmerzen. | Mit <i>doler</i> wie <i>gustar</i>: <i>me duelen los pies</i>.
P | Me duele aquí. | Es tut hier weh. |
P | Tengo fiebre. | Ich habe Fieber. |
P | Tengo tos. | Ich habe Husten. |
P | Estoy resfriado. / Estoy resfriada. | Ich bin erkältet. | Auch: <i>constipado</i> – nicht „verstopft“!
P | Me he cortado. | Ich habe mich geschnitten. |
P | Tengo náuseas. | Mir ist übel. |
P | Soy alérgico a la penicilina. | Ich bin allergisch gegen Penicillin. |
P | ¿Tiene algo para el dolor de garganta? | Haben Sie etwas gegen Halsschmerzen? |
P | ¿Necesito receta? | Brauche ich ein Rezept? |
P | ¿Cuántas veces al día tengo que tomarlo? | Wie oft am Tag muss ich es nehmen? |
P | Tómelo tres veces al día, después de las comidas. | Nehmen Sie es dreimal täglich nach dem Essen. |
P | Tengo seguro médico. | Ich bin krankenversichert. | Aus der EU: die Europäische Krankenversicherungskarte zeigen.
D | Farmacéutica | Hola, buenas. ¿Qué le pasa? | Hallo. Was fehlt Ihnen?
D | Cliente | Me duele mucho la garganta y tengo un poco de fiebre. | Mein Hals tut sehr weh und ich habe etwas Fieber.
D | Farmacéutica | ¿Desde cuándo? | Seit wann?
D | Cliente | Desde ayer. | Seit gestern.
D | Farmacéutica | Le doy estas pastillas. Tómelas cada ocho horas. | Ich gebe Ihnen diese Tabletten. Nehmen Sie sie alle acht Stunden.
D | Cliente | ¿Necesito receta? | Brauche ich ein Rezept?
D | Farmacéutica | No. Pero si mañana sigue la fiebre, vaya al médico. | Nein. Aber wenn das Fieber morgen noch da ist, gehen Sie zum Arzt.
D | Cliente | De acuerdo, muchas gracias. | In Ordnung, vielen Dank.
"""
