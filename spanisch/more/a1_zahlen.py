RAW = """
## zahlen
G | 15 = ___ | quince | 11–15 sind eigene Wörter: once, doce, trece, catorce, <b>quince</b>. | fünfzehn
G | 16 = ___ | dieciséis | 16–19 in einem Wort; 16 mit Akzent: <b>dieciséis</b>. | sechzehn
G | 17 = ___ | diecisiete | <b>diecisiete</b>. | siebzehn
G | 21 = ___ | veintiuno | 21–29 in einem Wort: <b>veintiuno</b>. | einundzwanzig
G | 22 = ___ | veintidós | Mit Akzent: <b>veintidós</b>. | zweiundzwanzig
G | 23 = ___ | veintitrés | Mit Akzent: <b>veintitrés</b>. | dreiundzwanzig
G | 26 = ___ | veintiséis | Mit Akzent: <b>veintiséis</b>. | sechsundzwanzig
G | 30 = ___ | treinta | <b>treinta</b>. | dreißig
G | 34 = ___ | treinta y cuatro | Ab 31 mit <b>y</b>: treinta y cuatro. | vierunddreißig
G | 47 = ___ | cuarenta y siete | <b>cuarenta y siete</b>. | siebenundvierzig
G | 58 = ___ | cincuenta y ocho | <b>cincuenta y ocho</b>. | achtundfünfzig
G | 66 = ___ | sesenta y seis | <b>sesenta y seis</b>. | sechsundsechzig
G | 79 = ___ | setenta y nueve | <b>setenta y nueve</b>. | neunundsiebzig
G | 83 = ___ | ochenta y tres | <b>ochenta y tres</b>. | dreiundachtzig
G | 99 = ___ | noventa y nueve | <b>noventa y nueve</b>. | neunundneunzig
G | 100 = ___ | cien | Genau 100 = <b>cien</b>. | hundert
G | 105 = ___ | ciento cinco | Über 100 → <b>ciento</b> …: ciento cinco. | hundertfünf
G | 500 = ___ | quinientos | Unregelmäßig: <b>quinientos</b>. | fünfhundert
G | 700 = ___ | setecientos | <b>setecientos</b> (nicht <i>sietecientos</i>). | siebenhundert
G | 900 = ___ | novecientos | <b>novecientos</b> (nicht <i>nuevecientos</i>). | neunhundert
G | 1000 = ___ | mil | <b>mil</b> (ohne <i>un</i>). | tausend
G | 2000 = ___ | dos mil | <b>dos mil</b> – mil bleibt unverändert. | zweitausend
M | 200 Frauen | *doscientas mujeres ; doscientos mujeres ; dos cientas mujeres | Hunderter passen sich an: <b>doscientas</b>. | mujer = Frau
M | 300 Euro | *trescientos euros ; trescientas euros ; tres cientos euros | <i>el euro</i> → <b>trescientos</b>. | euro = Euro
M | 100 Personen | *cien personas ; ciento personas ; cientos personas | Genau 100 vor Nomen → <b>cien</b>. | persona = Person
M | 21 Jahre | *veintiún años ; veintiuno años ; veintiuna años | uno vor männlichem Nomen → <b>un</b>: veintiún. | año = Jahr
M | 31 Tage | *treinta y un días ; treinta y uno días ; treinta y una días | uno → <b>un</b> vor <i>días</i>. | día = Tag
M | 21 Personen | *veintiuna personas ; veintiún personas ; veintiuno personas | Vor weiblichem Nomen → <b>una</b>. | persona = Person
M | eine Million Einwohner | *un millón de habitantes ; un millón habitantes ; una millón de habitantes | <b>millón de</b> + Nomen. | habitante = Einwohner
M | 1.000 Menschen | *mil personas ; un mil personas ; miles personas | 1000 = <b>mil</b> ohne Artikel. | persona = Person
M | Ich bin 40 Jahre alt. | *Tengo cuarenta años. ; Soy cuarenta años. ; Tengo cuarenta años de viejo. | Alter mit <b>tener</b>. | año = Jahr
G | 1998 (Jahr) = mil novecientos ___ | noventa y ocho | Jahre wie normale Zahlen: mil novecientos <b>noventa y ocho</b>. | neunzehnhundertachtundneunzig
M | Das Jahr 2024 | *dos mil veinticuatro ; veinte veinticuatro ; dos mil y veinticuatro | Jahre ab 2000: <b>dos mil</b> + Rest, ohne <i>y</i> dazwischen. | año = Jahr
M | 3,50 € | *tres euros con cincuenta ; tres coma cincuenta euros y ; tres euros cincuenta céntimos con | Preise: <b>tres euros con cincuenta</b> (oder <i>tres cincuenta</i>). | euro = Euro
M | 1:00 Uhr | *Es la una. ; Son la una. ; Es las una. | Ein Uhr: Singular <b>es la una</b>. | Es ist ein Uhr.
M | 3:00 Uhr | *Son las tres. ; Es las tres. ; Son tres. | Ab 2 Uhr: <b>son las</b> … | Es ist drei Uhr.
M | 4:15 Uhr | *Son las cuatro y cuarto. ; Son las cuatro y quince minutos y cuarto. ; Son las cuatro menos cuarto. | Viertel nach → <b>y cuarto</b>. | Es ist Viertel nach vier.
M | 4:30 Uhr (halb fünf) | *Son las cuatro y media. ; Son las cinco y media. ; Son las cinco menos media. | Achtung: „halb fünf“ = <b>las cuatro y media</b>. | Es ist halb fünf.
M | 4:45 Uhr | *Son las cinco menos cuarto. ; Son las cuatro menos cuarto. ; Son las cuatro y tres cuartos. | Viertel vor fünf → <b>las cinco menos cuarto</b>. | Es ist Viertel vor fünf.
M | 7:50 Uhr | *Son las ocho menos diez. ; Son las siete menos diez. ; Son las siete y cincuenta menos. | Ab :35 zählt man von der nächsten Stunde zurück: <b>las ocho menos diez</b>. | Es ist zehn vor acht.
M | 12:30 Uhr | *Son las doce y media. ; Es la doce y media. ; Son las una menos media. | <b>las doce y media</b>. | Es ist halb eins.
M | 9:05 Uhr | *Son las nueve y cinco. ; Son las nueve con cinco. ; Son las cinco y nueve. | Minuten nach der Stunde: <b>y cinco</b>. | Es ist fünf nach neun.
M | 1:20 Uhr | *Es la una y veinte. ; Son las una y veinte. ; Es una y veinte. | <b>Es la una</b> + y veinte. | Es ist zwanzig nach eins.
G | La clase empieza ___ las nueve. | a | Uhrzeit eines Ereignisses: <b>a las</b>. | Der Unterricht beginnt um neun.
G | Quedamos ___ la una. | a | <b>a la una</b>. | Wir treffen uns um eins.
G | Son las diez ___ la noche. | de | <b>de la mañana / tarde / noche</b>. | Es ist zehn Uhr abends.
G | Llego a las siete ___ punto. | en | <b>en punto</b> = genau, Punkt. | Ich komme Punkt sieben an.
M | ¿___ hora es? | *Qué ; Cuál ; Cuánta | <b>¿Qué hora es?</b> | Wie spät ist es?
M | ¿A qué hora ___ el tren? | *sale ; son ; es | Ereignis + Uhrzeit: <b>¿A qué hora sale …?</b> | Um wie viel Uhr fährt der Zug ab?
M | Am Montag habe ich frei. | *El lunes tengo libre. ; En el lunes tengo libre. ; Al lunes tengo libre. | „am“ + Wochentag = <b>el</b> (ohne Präposition). | lunes = Montag
M | Montags gehe ich schwimmen. | *Los lunes voy a nadar. ; En lunes voy a nadar. ; Lunes voy a nadar. | Regelmäßig: <b>los lunes</b>. | nadar = schwimmen
M | Im Mai fahren wir nach Spanien. | *En mayo vamos a España. ; El mayo vamos a España. ; A mayo vamos a España. | Monat: <b>en mayo</b>. | mayo = Mai
M | Heute ist der 3. Mai. | *Hoy es 3 de mayo. ; Hoy es el tercero mayo. ; Hoy es mayo 3. | Datum: Grundzahl + <b>de</b> + Monat. | hoy = heute
M | Ich bin am 12. Oktober geboren. | *Nací el 12 de octubre. ; Nací en 12 de octubre. ; Nací a 12 de octubre. | Bestimmter Tag: <b>el</b> 12 de octubre. | nacer = geboren werden
M | Monatsnamen schreibt man … | *klein: enero, febrero … ; groß: Enero, Febrero … | Monate und Wochentage werden im Spanischen <b>kleingeschrieben</b>. | mes = Monat
M | Welcher Tag kommt nach dem martes? | *miércoles ; jueves ; lunes | lunes, martes, <b>miércoles</b>, jueves, viernes, sábado, domingo. | Wochentage
M | Welcher Monat kommt nach junio? | *julio ; agosto ; mayo | enero … mayo, junio, <b>julio</b>, agosto … | Monate
G | El ___ de mayo es el Día del Trabajo. (1.) | primero ; uno | Der Erste: <b>el primero de mayo</b> (in Spanien auch <i>el uno</i>). | Der 1. Mai ist der Tag der Arbeit.
G | Vivo en el ___ piso. (3.) | tercer | Ordnungszahl, verkürzt vor männlichem Nomen: <b>tercer</b>. | Ich wohne im dritten Stock.
G | Es la ___ vez que vengo. (1.) | primera | Weiblich: <b>primera</b>. | Es ist das erste Mal, dass ich komme.
G | Es el ___ capítulo. (2.) | segundo | <b>segundo</b>. | Es ist das zweite Kapitel.
M | der fünfte Stock | *el quinto piso ; el cinco piso ; el quinto de piso | Ordnungszahl 5 = <b>quinto</b>. | piso = Stock(werk)
M | Karl V. (der Fünfte) | *Carlos Quinto ; Carlos Cinco ; Carlos el Quinto de | Herrscher bis 10 mit Ordnungszahl: <b>Carlos Quinto</b> (geschrieben Carlos V). | Karl = Carlos
M | Wie viel kostet das? – 25 Euro. | *¿Cuánto cuesta? – Veinticinco euros. ; ¿Cuánto cuesta? – Veinte y cinco euros. ; ¿Cuántos cuesta? – Veinticinco euros. | 25 = <b>veinticinco</b> (ein Wort). | costar = kosten
M | Wir haben den 5. Juni. | *Estamos a 5 de junio. ; Somos a 5 de junio. ; Tenemos a 5 de junio. | Feste Wendung: <b>estamos a</b> + Datum. | junio = Juni
G | Mi número de teléfono termina en ___ (88) | ochenta y ocho | <b>ochenta y ocho</b>. | Meine Telefonnummer endet auf 88.
G | Hay ___ alumnos en la clase. (31) | treinta y un | uno → <b>un</b> vor männlichem Nomen. | In der Klasse sind 31 Schüler.
G | El viaje dura ___ horas. (12) | doce | <b>doce</b>. | Die Reise dauert zwölf Stunden.
G | Tengo ___ años. (14) | catorce | <b>catorce</b>. | Ich bin vierzehn Jahre alt.
G | La entrada cuesta ___ euros. (150) | ciento cincuenta | Über 100: <b>ciento</b> cincuenta. | Der Eintritt kostet 150 Euro.
"""
