"""Alltagssituationen, Teil 2 (Format siehe data_1.py)."""

RAW = """
## emergencias | 🚨 | Notfälle & Hilfe | A2 | Um Hilfe bitten, einen Diebstahl melden, Polizei und Krankenwagen rufen.
P | ¡Socorro! | Hilfe! |
P | ¡Llame a una ambulancia! | Rufen Sie einen Krankenwagen! | Notruf in ganz Europa: 112.
P | ¡Llame a la policía! | Rufen Sie die Polizei! |
P | Es una emergencia. | Es ist ein Notfall. |
P | Ha habido un accidente. | Es hat einen Unfall gegeben. |
P | Me han robado la cartera. | Man hat mir die Brieftasche gestohlen. |
P | He perdido el pasaporte. | Ich habe meinen Pass verloren. |
P | Quiero poner una denuncia. | Ich möchte Anzeige erstatten. | Für die Versicherung braucht man meist eine Kopie der <i>denuncia</i>.
P | ¿Dónde está la comisaría? | Wo ist die Polizeiwache? |
P | ¿Dónde está el hospital más cercano? | Wo ist das nächste Krankenhaus? |
P | Necesito ayuda. | Ich brauche Hilfe. |
P | ¡Cuidado! | Vorsicht! |
P | ¡Fuego! | Feuer! |
P | No me encuentro bien. | Mir geht es nicht gut. |
P | ¿Habla alguien inglés o alemán? | Spricht jemand Englisch oder Deutsch? |
P | Tengo que llamar a mi embajada. | Ich muss meine Botschaft anrufen. |
D | Turista | Perdone, me han robado el bolso en el metro. | Entschuldigung, man hat mir in der U-Bahn die Handtasche gestohlen.
D | Policía | ¿Cuándo ha pasado? | Wann ist das passiert?
D | Turista | Hace media hora, más o menos. | Vor ungefähr einer halben Stunde.
D | Policía | ¿Qué había en el bolso? | Was war in der Handtasche?
D | Turista | El móvil, la cartera y el pasaporte. | Das Handy, die Brieftasche und der Pass.
D | Policía | Vamos a poner una denuncia. ¿Me dice su nombre? | Wir nehmen eine Anzeige auf. Sagen Sie mir Ihren Namen?
D | Turista | Sí, me llamo Julia Weber. | Ja, ich heiße Julia Weber.
D | Policía | Muy bien. Para el pasaporte, tiene que ir a su consulado. | Gut. Wegen des Passes müssen Sie zu Ihrem Konsulat.

## telefono | 📞 | Telefonieren & Termine | A2 | Anrufen, sich melden, Termine vereinbaren und verschieben.
P | ¿Diga? / ¿Sí? | Hallo? | So meldet man sich in Spanien am Telefon. In Mexiko: <i>¿Bueno?</i>
P | Hola, soy Thomas. | Hallo, hier ist Thomas. | Wörtlich: Ich bin Thomas.
P | ¿Puedo hablar con la señora López? | Kann ich mit Frau López sprechen? |
P | ¿De parte de quién? | Wer spricht da, bitte? | Wörtlich: Von wem?
P | Un momento, por favor. | Einen Moment, bitte. |
P | No está en este momento. | Sie ist gerade nicht da. |
P | ¿Quiere dejar un mensaje? | Möchten Sie eine Nachricht hinterlassen? |
P | Le llamo más tarde. | Ich rufe Sie später an. |
P | Quisiera pedir una cita. | Ich möchte einen Termin vereinbaren. |
P | ¿Le va bien el martes a las diez? | Passt es Ihnen am Dienstag um zehn? |
P | ¿Podemos cambiar la cita? | Können wir den Termin verschieben? |
P | Tengo que cancelar la cita. | Ich muss den Termin absagen. |
P | No le oigo bien. | Ich höre Sie schlecht. |
P | Se ha cortado. | Die Verbindung ist abgebrochen. |
P | ¿Me puede repetir el número? | Können Sie mir die Nummer wiederholen? |
D | Recepción | Clínica dental Sonrisa, ¿dígame? | Zahnklinik Sonrisa, was kann ich für Sie tun?
D | Paciente | Hola, buenos días. Quisiera pedir una cita. | Hallo, guten Morgen. Ich möchte einen Termin vereinbaren.
D | Recepción | ¿Es usted paciente de la clínica? | Sind Sie schon Patient bei uns?
D | Paciente | No, es la primera vez. Me duele una muela. | Nein, es ist das erste Mal. Mir tut ein Backenzahn weh.
D | Recepción | ¿Le va bien mañana a las cuatro y media? | Passt es Ihnen morgen um halb fünf?
D | Paciente | Sí, perfecto. | Ja, perfekt.
D | Recepción | ¿Me dice su nombre y un número de teléfono? | Sagen Sie mir Ihren Namen und eine Telefonnummer?
D | Paciente | Thomas Becker, seis, uno, dos, cuatro, cinco, ocho, nueve, siete, tres. | Thomas Becker, 612 458 973.

## quedar | 📅 | Sich verabreden | A2 | Vorschläge machen, zusagen, absagen und Treffpunkte ausmachen.
P | ¿Quedamos mañana? | Treffen wir uns morgen? | <i>quedar</i> = sich verabreden (sehr häufig in Spanien).
P | ¿Qué haces el sábado? | Was machst du am Samstag? |
P | ¿Te apetece ir al cine? | Hast du Lust, ins Kino zu gehen? |
P | ¿A qué hora quedamos? | Um wie viel Uhr treffen wir uns? |
P | ¿Dónde quedamos? | Wo treffen wir uns? |
P | Quedamos a las ocho en la plaza. | Wir treffen uns um acht auf dem Platz. |
P | ¡Vale! / ¡De acuerdo! | Okay! / Einverstanden! | <i>Vale</i> ist typisch für Spanien.
P | ¡Me encantaría! | Sehr gern! |
P | Lo siento, no puedo. | Tut mir leid, ich kann nicht. |
P | Ya tengo planes. | Ich habe schon etwas vor. |
P | ¿Y otro día? | Und an einem anderen Tag? |
P | Llego un poco tarde. | Ich komme ein bisschen später. |
P | Te espero en la entrada. | Ich warte am Eingang auf dich. |
P | ¿Te viene bien el viernes? | Passt dir Freitag? |
P | Mejor otro día. | Lieber an einem anderen Tag. |
D | Marta | Oye, ¿qué haces el sábado por la noche? | Sag mal, was machst du am Samstagabend?
D | Jonas | Nada especial. ¿Por qué? | Nichts Besonderes. Warum?
D | Marta | ¿Te apetece ir a un concierto? Toca un grupo de flamenco. | Hast du Lust auf ein Konzert? Eine Flamenco-Gruppe spielt.
D | Jonas | ¡Me encantaría! ¿A qué hora empieza? | Sehr gern! Wann fängt es an?
D | Marta | A las diez. ¿Quedamos antes para cenar? | Um zehn. Treffen wir uns vorher zum Abendessen?
D | Jonas | Vale. ¿Dónde quedamos? | Okay. Wo treffen wir uns?
D | Marta | En la plaza Mayor a las ocho y media. | Auf der Plaza Mayor um halb neun.
D | Jonas | Perfecto. ¡Hasta el sábado! | Perfekt. Bis Samstag!

## smalltalk | 🌤️ | Smalltalk: Wetter, Familie, Hobbys | A2 | Locker plaudern und Gemeinsamkeiten finden.
P | ¡Qué calor hace hoy! | Was ist heute für eine Hitze! |
P | Hace muy buen tiempo. | Es ist sehr schönes Wetter. |
P | Parece que va a llover. | Es sieht aus, als würde es regnen. |
P | ¿Tienes hermanos? | Hast du Geschwister? |
P | Tengo dos hijos. | Ich habe zwei Kinder. |
P | ¿Estás casado? / ¿Estás casada? | Bist du verheiratet? |
P | ¿Qué haces en tu tiempo libre? | Was machst du in deiner Freizeit? |
P | Me gusta mucho leer. | Ich lese sehr gern. |
P | Juego al fútbol los fines de semana. | Ich spiele am Wochenende Fußball. |
P | ¿Es la primera vez que vienes a España? | Bist du zum ersten Mal in Spanien? |
P | Es mi tercera vez aquí. | Ich bin zum dritten Mal hier. |
P | ¿Te gusta la ciudad? | Gefällt dir die Stadt? |
P | La comida es buenísima. | Das Essen ist super. |
P | ¿Cuánto tiempo te quedas? | Wie lange bleibst du? |
P | ¡Qué interesante! | Wie interessant! |
D | Vecino | ¡Qué calor hace hoy! | Was ist heute für eine Hitze!
D | Sara | Sí, ¡muchísimo! En Alemania ahora hace frío. | Ja, total! In Deutschland ist es jetzt kalt.
D | Vecino | ¿Es la primera vez que vienes a España? | Bist du zum ersten Mal in Spanien?
D | Sara | No, es mi tercera vez. Me encanta este país. | Nein, zum dritten Mal. Ich liebe dieses Land.
D | Vecino | ¿Y cuánto tiempo te quedas? | Und wie lange bleibst du?
D | Sara | Dos semanas. Vengo con mi marido y mis hijos. | Zwei Wochen. Ich bin mit meinem Mann und meinen Kindern hier.
D | Vecino | ¡Qué bien! Si necesitáis algo, decídmelo. | Wie schön! Wenn ihr etwas braucht, sagt es mir.
D | Sara | Muchas gracias, es usted muy amable. | Vielen Dank, Sie sind sehr freundlich.

## ropa | 👕 | Kleidung kaufen | A2 | Größen, Farben, Anprobieren, Umtauschen.
P | Estoy buscando una chaqueta. | Ich suche eine Jacke. |
P | ¿Lo tiene en otra talla? | Haben Sie das in einer anderen Größe? |
P | ¿Lo tiene en azul? | Haben Sie das in Blau? |
P | Uso la talla M. | Ich trage Größe M. |
P | Calzo un cuarenta. | Ich habe Schuhgröße 40. | Für Schuhe sagt man <i>calzar</i>.
P | ¿Me lo puedo probar? | Kann ich das anprobieren? |
P | ¿Dónde están los probadores? | Wo sind die Umkleidekabinen? |
P | Me queda grande. | Es ist mir zu groß. |
P | Me queda pequeño. | Es ist mir zu klein. |
P | Me queda bien. | Es passt mir gut. |
P | Me lo llevo. | Ich nehme es. |
P | Solo estoy mirando, gracias. | Ich schaue nur, danke. |
P | ¿Está rebajado? | Ist das reduziert? |
P | ¿Puedo cambiarlo si no me queda bien? | Kann ich es umtauschen, wenn es nicht passt? |
P | Quiero devolver estos pantalones. | Ich möchte diese Hose zurückgeben. |
D | Dependienta | Hola, ¿puedo ayudarle? | Hallo, kann ich Ihnen helfen?
D | Cliente | Sí, estoy buscando una camisa blanca. | Ja, ich suche ein weißes Hemd.
D | Dependienta | ¿Qué talla usa? | Welche Größe tragen Sie?
D | Cliente | La M, normalmente. | Normalerweise M.
D | Dependienta | Mire, tenemos estas. ¿Quiere probársela? | Schauen Sie, wir haben diese hier. Möchten Sie es anprobieren?
D | Cliente | Sí, gracias. … Me queda un poco pequeña. ¿La tiene en L? | Ja, danke. … Es ist mir etwas zu klein. Haben Sie es in L?
D | Dependienta | Sí, aquí tiene. | Ja, bitte schön.
D | Cliente | Esta me queda perfecta. Me la llevo. | Dieses passt perfekt. Ich nehme es.

## celebraciones | 🎉 | Feiern, Glückwünsche & Einladungen | A2 | Gratulieren, sich bedanken, Einladungen annehmen.
P | ¡Feliz cumpleaños! | Alles Gute zum Geburtstag! |
P | ¡Felicidades! | Herzlichen Glückwunsch! | Passt für Geburtstag, Prüfung, Hochzeit …
P | ¡Enhorabuena! | Glückwunsch! | Für eine Leistung oder gute Nachricht.
P | ¡Feliz Navidad! | Frohe Weihnachten! |
P | ¡Feliz Año Nuevo! | Frohes neues Jahr! |
P | ¡Que lo pases bien! | Viel Spaß! |
P | ¡Salud! | Prost! / Gesundheit! | Beim Anstoßen und nach dem Niesen.
P | ¡Que aproveche! | Guten Appetit! |
P | Gracias por la invitación. | Danke für die Einladung. |
P | ¿Qué llevo? | Was soll ich mitbringen? |
P | Te he traído un pequeño regalo. | Ich habe dir eine Kleinigkeit mitgebracht. |
P | ¡Qué detalle! | Wie aufmerksam! |
P | Lo he pasado genial. | Ich hatte eine tolle Zeit. |
P | ¡Mucha suerte! | Viel Glück! |
P | ¡Que te mejores! | Gute Besserung! |
D | Elena | ¡Hola! ¡Qué bien que has venido! | Hallo! Wie schön, dass du gekommen bist!
D | Tim | ¡Feliz cumpleaños, Elena! Te he traído un pequeño regalo. | Alles Gute zum Geburtstag, Elena! Ich habe dir eine Kleinigkeit mitgebracht.
D | Elena | ¡Ay, qué detalle! Muchas gracias. | Oh, wie aufmerksam! Vielen Dank.
D | Tim | ¿Cuántos años cumples? | Wie alt wirst du?
D | Elena | Treinta. ¡Pasa, pasa! ¿Qué quieres beber? | Dreißig. Komm rein! Was möchtest du trinken?
D | Tim | Una cerveza, por favor. | Ein Bier, bitte.
D | Elena | Aquí tienes. ¡Salud! | Bitte schön. Prost!
D | Tim | ¡Salud! Y que cumplas muchos más. | Prost! Und auf viele weitere Jahre.

## alojamiento | 🏠 | Wohnung & Ferienwohnung | B1 | Eine Unterkunft mieten, Schlüssel übergeben, Probleme melden.
P | Busco un piso en el centro. | Ich suche eine Wohnung im Zentrum. | In Lateinamerika: <i>departamento</i> oder <i>apartamento</i>.
P | ¿Cuánto es el alquiler al mes? | Wie hoch ist die Miete im Monat? |
P | ¿Están incluidos los gastos? | Sind die Nebenkosten inbegriffen? |
P | ¿Hay que pagar fianza? | Muss man eine Kaution zahlen? |
P | ¿Cuándo puedo verlo? | Wann kann ich sie besichtigen? |
P | ¿Está amueblado? | Ist sie möbliert? |
P | ¿Dónde recojo las llaves? | Wo hole ich die Schlüssel ab? |
P | ¿Cómo funciona la calefacción? | Wie funktioniert die Heizung? |
P | Se ha roto la lavadora. | Die Waschmaschine ist kaputt gegangen. |
P | Hay una gotera en el baño. | Es tropft im Bad (undichte Stelle). |
P | Los vecinos hacen mucho ruido. | Die Nachbarn machen viel Lärm. |
P | ¿Dónde se tira la basura? | Wo wirft man den Müll weg? | Mülltrennung: gelb = Plastik, blau = Papier, grün = Glas.
P | ¿A qué hora tenemos que dejar el piso? | Um wie viel Uhr müssen wir die Wohnung verlassen? |
P | Dejo las llaves en el buzón. | Ich lasse die Schlüssel im Briefkasten. |
P | El piso estaba muy limpio. | Die Wohnung war sehr sauber. |
D | Inquilina | Hola, le llamo por el piso del anuncio. ¿Sigue disponible? | Hallo, ich rufe wegen der Wohnung aus der Anzeige an. Ist sie noch frei?
D | Propietario | Sí, todavía está libre. | Ja, sie ist noch frei.
D | Inquilina | ¿Cuánto es el alquiler y están incluidos los gastos? | Wie hoch ist die Miete, und sind die Nebenkosten inbegriffen?
D | Propietario | Son ochocientos euros al mes; el agua está incluida, la luz no. | Achthundert Euro im Monat; Wasser ist inbegriffen, Strom nicht.
D | Inquilina | ¿Hay que pagar fianza? | Muss man eine Kaution zahlen?
D | Propietario | Sí, dos meses. ¿Quiere venir a verlo? | Ja, zwei Monatsmieten. Möchten Sie sie besichtigen?
D | Inquilina | Sí, ¿le va bien mañana por la tarde? | Ja, passt es Ihnen morgen Nachmittag?
D | Propietario | Perfecto, a las seis. | Perfekt, um sechs.

## banco | 💶 | Geld, Bank & Bezahlen | B1 | Geld abheben, Konto, Karte gesperrt, Überweisungen.
P | ¿Dónde hay un cajero? | Wo gibt es einen Geldautomaten? |
P | Quiero sacar dinero. | Ich möchte Geld abheben. |
P | El cajero se ha tragado mi tarjeta. | Der Automat hat meine Karte eingezogen. | Wörtlich: verschluckt.
P | Tengo que bloquear mi tarjeta. | Ich muss meine Karte sperren lassen. |
P | Quisiera abrir una cuenta. | Ich möchte ein Konto eröffnen. |
P | Quiero hacer una transferencia. | Ich möchte eine Überweisung machen. |
P | ¿Cuánto cobran de comisión? | Wie hoch ist die Gebühr? |
P | ¿Me puede cambiar este billete? | Können Sie mir diesen Schein wechseln? |
P | ¿Aceptan tarjeta? | Nehmen Sie Karte? |
P | Solo efectivo. | Nur bar. |
P | Pago en efectivo. | Ich zahle bar. |
P | ¿Me da el recibo, por favor? | Geben Sie mir bitte die Quittung? |
P | Creo que hay un error en la cuenta. | Ich glaube, die Rechnung stimmt nicht. |
P | ¿Puedo pagar a plazos? | Kann ich in Raten zahlen? |
P | Me han cobrado dos veces. | Mir wurde doppelt abgebucht. |
D | Cliente | Buenos días. El cajero de fuera se ha tragado mi tarjeta. | Guten Morgen. Der Automat draußen hat meine Karte eingezogen.
D | Empleado | Vaya, lo siento. ¿Es usted cliente de este banco? | Oh, das tut mir leid. Sind Sie Kunde dieser Bank?
D | Cliente | No, mi banco es alemán. | Nein, meine Bank ist eine deutsche.
D | Empleado | Entonces tiene que esperar a mañana; vaciamos el cajero por la mañana. | Dann müssen Sie bis morgen warten; wir leeren den Automaten morgens.
D | Cliente | ¿Y si no me la pueden devolver? | Und wenn Sie sie mir nicht zurückgeben können?
D | Empleado | Le recomiendo llamar a su banco y bloquearla, por si acaso. | Ich empfehle Ihnen, Ihre Bank anzurufen und sie sicherheitshalber zu sperren.
D | Cliente | De acuerdo. ¿Necesito traer algún documento? | In Ordnung. Muss ich ein Dokument mitbringen?
D | Empleado | Sí, su pasaporte. | Ja, Ihren Pass.

## problemas | 🛠️ | Reklamieren & Probleme lösen | B1 | Sich höflich beschweren, Lösungen verlangen, nachhaken.
P | Quisiera hacer una reclamación. | Ich möchte mich beschweren. |
P | Esto no funciona. | Das funktioniert nicht. |
P | Está roto. | Es ist kaputt. |
P | No es lo que he pedido. | Das ist nicht, was ich bestellt habe. |
P | La comida está fría. | Das Essen ist kalt. |
P | Llevamos una hora esperando. | Wir warten schon seit einer Stunde. |
P | ¿Me puede devolver el dinero? | Können Sie mir das Geld zurückgeben? |
P | Quiero hablar con el encargado. | Ich möchte mit dem Verantwortlichen sprechen. |
P | ¿Tienen hojas de reclamaciones? | Haben Sie Beschwerdeformulare? | In Spanien muss jedes Geschäft offizielle <i>hojas de reclamaciones</i> haben.
P | No estoy satisfecho con el servicio. | Ich bin mit dem Service nicht zufrieden. |
P | ¿Qué solución me ofrecen? | Welche Lösung bieten Sie mir an? |
P | Me prometieron que estaría listo hoy. | Man hat mir versprochen, dass es heute fertig ist. |
P | Entiendo, pero… | Ich verstehe, aber … |
P | ¿Podría comprobarlo, por favor? | Könnten Sie das bitte überprüfen? |
P | Muchas gracias por su ayuda. | Vielen Dank für Ihre Hilfe. |
D | Cliente | Perdone, pedí el pescado y me han traído carne. | Entschuldigung, ich habe den Fisch bestellt und man hat mir Fleisch gebracht.
D | Camarero | Uy, lo siento mucho. Se lo cambio enseguida. | Oh, das tut mir sehr leid. Ich tausche es Ihnen sofort um.
D | Cliente | Gracias. Es que ya llevamos casi una hora esperando. | Danke. Wir warten nämlich schon fast eine Stunde.
D | Camarero | Tiene razón, perdone. Hoy tenemos mucho trabajo en la cocina. | Sie haben recht, entschuldigen Sie. Heute haben wir in der Küche viel zu tun.
D | Cliente | Lo entiendo, pero tenemos un poco de prisa. | Ich verstehe das, aber wir haben es etwas eilig.
D | Camarero | Le traigo el pescado en cinco minutos. Y el postre corre de nuestra cuenta. | Ich bringe Ihnen den Fisch in fünf Minuten. Und der Nachtisch geht auf uns.
D | Cliente | Muy amable, muchas gracias. | Sehr freundlich, vielen Dank.

## opiniones | 💭 | Meinung sagen & diskutieren | B1 | Zustimmen, widersprechen, abwägen – höflich und klar.
P | En mi opinión… | Meiner Meinung nach … |
P | Creo que tienes razón. | Ich glaube, du hast recht. |
P | No estoy de acuerdo. | Ich bin nicht einverstanden. |
P | Estoy totalmente de acuerdo. | Ich stimme völlig zu. |
P | Depende. | Kommt darauf an. |
P | Por un lado…, por otro lado… | Einerseits …, andererseits … |
P | No creo que sea tan fácil. | Ich glaube nicht, dass es so einfach ist. | Nach <i>no creo que</i> → Subjuntivo.
P | Lo que quiero decir es que… | Was ich sagen will, ist … |
P | ¿Tú qué piensas? | Was denkst du? |
P | Tienes parte de razón, pero… | Du hast teilweise recht, aber … |
P | Es verdad, pero… | Das stimmt, aber … |
P | A mí me parece que… | Mir scheint, dass … |
P | Eso no tiene sentido. | Das ergibt keinen Sinn. |
P | Puede ser. | Kann sein. |
P | Al fin y al cabo… | Letzten Endes … |
D | Raúl | Yo creo que en las ciudades no deberían entrar coches. | Ich finde, in die Städte sollten keine Autos fahren dürfen.
D | Nina | Por un lado tienes razón, por la contaminación. | Einerseits hast du recht, wegen der Luftverschmutzung.
D | Raúl | ¿Y por otro lado? | Und andererseits?
D | Nina | Por otro lado, mucha gente necesita el coche para trabajar. | Andererseits brauchen viele Leute das Auto für die Arbeit.
D | Raúl | Ya, pero el transporte público podría mejorar mucho. | Schon, aber der öffentliche Verkehr könnte viel besser werden.
D | Nina | Es verdad. No creo que sea tan fácil, pero estoy de acuerdo en eso. | Das stimmt. Ich glaube nicht, dass es so einfach ist, aber da stimme ich zu.
D | Raúl | ¿Tú qué harías, entonces? | Was würdest du dann machen?
D | Nina | Más autobuses y más carriles bici, y después, menos coches. | Mehr Busse und mehr Radwege – und dann weniger Autos.
"""
