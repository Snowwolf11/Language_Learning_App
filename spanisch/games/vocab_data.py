"""Wortschatz für die Vokabel-Jagd.

Format pro Zeile:  spanisch | deutsch | Wortart
Wortarten: n = Nomen (mit Artikel), v = Verb, a = Adjektiv, x = Sonstiges (Adverb, Ausdruck …)
„## N“ setzt die Schwierigkeitsstufe (1 = Grundwortschatz … 10 = sehr gehoben/selten).
"""

RAW = """
## 1
la casa | das Haus | n
el perro | der Hund | n
el gato | die Katze | n
el agua | das Wasser | n
el pan | das Brot | n
la leche | die Milch | n
el libro | das Buch | n
la mesa | der Tisch | n
la silla | der Stuhl | n
la puerta | die Tür | n
la ventana | das Fenster | n
el coche | das Auto | n
la calle | die Straße | n
la ciudad | die Stadt | n
el día | der Tag | n
la noche | die Nacht | n
el año | das Jahr | n
la semana | die Woche | n
el mes | der Monat | n
la hora | die Stunde | n
el hombre | der Mann | n
la mujer | die Frau | n
el niño | das Kind | n
la madre | die Mutter | n
el padre | der Vater | n
el hermano | der Bruder | n
la hermana | die Schwester | n
el amigo | der Freund | n
la escuela | die Schule | n
el trabajo | die Arbeit | n
la comida | das Essen | n
el café | der Kaffee | n
el té | der Tee | n
la manzana | der Apfel | n
el dinero | das Geld | n
el nombre | der Name | n
la familia | die Familie | n
el sol | die Sonne | n
la playa | der Strand | n
el mar | das Meer | n
ser | sein | v
tener | haben | v
hablar | sprechen | v
comer | essen | v
beber | trinken | v
vivir | wohnen, leben | v
ir | gehen | v
querer | wollen, lieben | v
hacer | machen | v
ver | sehen | v
dormir | schlafen | v
trabajar | arbeiten | v
leer | lesen | v
escribir | schreiben | v
abrir | öffnen | v
comprar | kaufen | v
venir | kommen | v
saber | wissen | v
poder | können | v
llamarse | heißen | v
grande | groß | a
pequeño | klein | a
bueno | gut | a
malo | schlecht | a
nuevo | neu | a
viejo | alt | a
bonito | schön | a
feliz | glücklich | a
caliente | heiß | a
frío | kalt | a
rojo | rot | a
azul | blau | a
verde | grün | a
blanco | weiß | a
negro | schwarz | a
barato | billig | a
caro | teuer | a
fácil | leicht, einfach | a
difícil | schwierig | a
sí | ja | x
no | nein | x
hola | hallo | x
gracias | danke | x
adiós | tschüss | x
por favor | bitte | x
hoy | heute | x
mañana | morgen | x
ayer | gestern | x
aquí | hier | x
mucho | viel | x
poco | wenig | x
siempre | immer | x
ahora | jetzt | x
muy | sehr | x
y | und | x
pero | aber | x
con | mit | x
sin | ohne | x

## 2
la cocina | die Küche | n
el baño | das Bad | n
el dormitorio | das Schlafzimmer | n
la cama | das Bett | n
la ropa | die Kleidung | n
los zapatos | die Schuhe | n
la camisa | das Hemd | n
el pantalón | die Hose | n
el vestido | das Kleid | n
la cabeza | der Kopf | n
la mano | die Hand | n
el pie | der Fuß | n
el ojo | das Auge | n
la boca | der Mund | n
el pelo | die Haare | n
el corazón | das Herz | n
el médico | der Arzt | n
el hospital | das Krankenhaus | n
la tienda | der Laden | n
el mercado | der Markt | n
el tren | der Zug | n
el avión | das Flugzeug | n
el autobús | der Bus | n
la estación | der Bahnhof | n
el aeropuerto | der Flughafen | n
el viaje | die Reise | n
las vacaciones | der Urlaub, die Ferien | n
el tiempo | das Wetter, die Zeit | n
la lluvia | der Regen | n
la nieve | der Schnee | n
el verano | der Sommer | n
el invierno | der Winter | n
la primavera | der Frühling | n
el otoño | der Herbst | n
la fruta | das Obst | n
la verdura | das Gemüse | n
el pescado | der Fisch (Essen) | n
la carne | das Fleisch | n
el queso | der Käse | n
el huevo | das Ei | n
el vino | der Wein | n
la cerveza | das Bier | n
el desayuno | das Frühstück | n
la cena | das Abendessen | n
el pueblo | das Dorf | n
el país | das Land | n
el río | der Fluss | n
la montaña | der Berg | n
el árbol | der Baum | n
la flor | die Blume | n
el pájaro | der Vogel | n
la llave | der Schlüssel | n
la pregunta | die Frage | n
la respuesta | die Antwort | n
la palabra | das Wort | n
buscar | suchen | v
encontrar | finden | v
esperar | warten, hoffen | v
ayudar | helfen | v
necesitar | brauchen | v
pensar | denken | v
entender | verstehen | v
aprender | lernen | v
enseñar | unterrichten, zeigen | v
preguntar | fragen | v
responder | antworten | v
cerrar | schließen | v
empezar | anfangen | v
terminar | beenden | v
llegar | ankommen | v
salir | hinausgehen | v
volver | zurückkommen | v
viajar | reisen | v
cocinar | kochen | v
jugar | spielen | v
cantar | singen | v
bailar | tanzen | v
nadar | schwimmen | v
correr | rennen | v
rápido | schnell | a
lento | langsam | a
largo | lang | a
corto | kurz | a
limpio | sauber | a
sucio | schmutzig | a
lleno | voll | a
vacío | leer | a
cansado | müde | a
enfermo | krank | a
contento | zufrieden | a
triste | traurig | a
joven | jung | a
guapo | hübsch | a
feo | hässlich | a
rico | reich, lecker | a
pobre | arm | a
fuerte | stark | a
débil | schwach | a
importante | wichtig | a
también | auch | x
nunca | nie | x
todavía | noch | x
ya | schon | x
tarde | spät | x
temprano | früh | x
cerca | nah | x
lejos | weit weg | x
antes | vorher | x
después | danach | x

## 3
la empresa | das Unternehmen | n
el jefe | der Chef | n
el sueldo | das Gehalt | n
la reunión | die Besprechung | n
el ordenador | der Computer | n
la pantalla | der Bildschirm | n
el correo electrónico | die E-Mail | n
la carta | der Brief | n
el periódico | die Zeitung | n
la noticia | die Nachricht | n
el precio | der Preis | n
la cuenta | die Rechnung | n
el billete | die Fahrkarte | n
la maleta | der Koffer | n
el paraguas | der Regenschirm | n
las gafas | die Brille | n
el reloj | die Uhr | n
el cuchillo | das Messer | n
el tenedor | die Gabel | n
la cuchara | der Löffel | n
el plato | der Teller | n
el vaso | das Glas | n
la botella | die Flasche | n
la nevera | der Kühlschrank | n
el suelo | der Boden | n
la pared | die Wand | n
el techo | die Decke, das Dach | n
la escalera | die Treppe | n
el jardín | der Garten | n
el vecino | der Nachbar | n
el abuelo | der Großvater | n
el tío | der Onkel | n
el primo | der Cousin | n
la boda | die Hochzeit | n
el cumpleaños | der Geburtstag | n
el regalo | das Geschenk | n
la fiesta | die Party, das Fest | n
la canción | das Lied | n
la película | der Film | n
el cuadro | das Gemälde | n
el idioma | die Sprache | n
la isla | die Insel | n
el bosque | der Wald | n
el lago | der See | n
el cielo | der Himmel | n
la luna | der Mond | n
la estrella | der Stern | n
el viento | der Wind | n
la nube | die Wolke | n
olvidar | vergessen | v
recordar | sich erinnern | v
elegir | wählen | v
decidir | entscheiden | v
cambiar | ändern, wechseln | v
mostrar | zeigen | v
prestar | leihen | v
devolver | zurückgeben | v
pagar | bezahlen | v
vender | verkaufen | v
ganar | gewinnen, verdienen | v
perder | verlieren | v
romper | zerbrechen | v
arreglar | reparieren | v
limpiar | putzen | v
lavar | waschen | v
preparar | vorbereiten | v
probar | probieren | v
intentar | versuchen | v
conseguir | erreichen, bekommen | v
creer | glauben | v
sentir | fühlen | v
mentir | lügen | v
reír | lachen | v
llorar | weinen | v
tranquilo | ruhig | a
ruidoso | laut | a
peligroso | gefährlich | a
seguro | sicher | a
ocupado | beschäftigt | a
libre | frei | a
listo | bereit, klug | a
aburrido | langweilig | a
divertido | lustig | a
simpático | nett | a
amable | freundlich | a
tímido | schüchtern | a
orgulloso | stolz | a
nervioso | nervös | a
enfadado | verärgert | a
preocupado | besorgt | a
mojado | nass | a
seco | trocken | a
oscuro | dunkel | a
claro | hell, klar | a
a menudo | oft | x
a veces | manchmal | x
casi | fast | x
quizás | vielleicht | x
juntos | zusammen | x
solo | nur, allein | x
otra vez | noch einmal | x
enseguida | sofort | x
por fin | endlich | x
despacio | langsam (Adverb) | x

## 4
la salud | die Gesundheit | n
la enfermedad | die Krankheit | n
el dolor | der Schmerz | n
la receta | das Rezept | n
el ruido | der Lärm | n
el olor | der Geruch | n
el sabor | der Geschmack | n
la costumbre | die Gewohnheit | n
la ley | das Gesetz | n
el gobierno | die Regierung | n
la guerra | der Krieg | n
la paz | der Frieden | n
el mundo | die Welt | n
la sociedad | die Gesellschaft | n
el ciudadano | der Bürger | n
el barrio | das Viertel | n
el ayuntamiento | das Rathaus | n
el puente | die Brücke | n
la fábrica | die Fabrik | n
la herramienta | das Werkzeug | n
el éxito | der Erfolg | n
el fracaso | der Misserfolg | n
la meta | das Ziel | n
el sueño | der Traum, der Schlaf | n
el miedo | die Angst | n
la alegría | die Freude | n
la tristeza | die Traurigkeit | n
la vergüenza | die Scham | n
el consejo | der Rat | n
la ayuda | die Hilfe | n
el permiso | die Erlaubnis | n
la oferta | das Angebot | n
el cliente | der Kunde | n
el alquiler | die Miete | n
el piso | die Wohnung | n
el ascensor | der Aufzug | n
la acera | der Bürgersteig | n
el semáforo | die Ampel | n
la multa | das Bußgeld | n
el mantel | die Tischdecke | n
la firma | die Unterschrift | n
el gimnasio | das Fitnessstudio | n
la tasa | die Gebühr | n
la cartera | die Brieftasche | n
el pastel | der Kuchen | n
alquilar | mieten | v
mudarse | umziehen | v
quejarse | sich beschweren | v
preocuparse | sich Sorgen machen | v
enfadarse | sich ärgern | v
alegrarse | sich freuen | v
darse cuenta | bemerken | v
aprovechar | nutzen | v
evitar | vermeiden | v
sugerir | vorschlagen | v
prometer | versprechen | v
permitir | erlauben | v
prohibir | verbieten | v
obligar | zwingen | v
mejorar | verbessern | v
empeorar | verschlechtern | v
aumentar | steigen, erhöhen | v
disminuir | verringern | v
crecer | wachsen | v
desarrollar | entwickeln | v
contar | erzählen, zählen | v
explicar | erklären | v
describir | beschreiben | v
traducir | übersetzen | v
sano | gesund | a
agradable | angenehm | a
desagradable | unangenehm | a
sencillo | einfach | a
complicado | kompliziert | a
antiguo | antik | a
moderno | modern | a
extranjero | ausländisch | a
propio | eigen | a
ajeno | fremd | a
estrecho | eng | a
profundo | tief | a
suave | weich, sanft | a
duro | hart | a
ligero | leicht (Gewicht) | a
pesado | schwer (Gewicht) | a
valiente | mutig | a
perezoso | faul | a
celoso | eifersüchtig | a
constipado | erkältet | a
en cambio | dagegen | x
sin embargo | jedoch | x
además | außerdem | x
por eso | deshalb | x
aunque | obwohl | x
mientras | während | x
sobre todo | vor allem | x
de repente | plötzlich | x
poco a poco | nach und nach | x

## 5
el desarrollo | die Entwicklung | n
el crecimiento | das Wachstum | n
la investigación | die Forschung | n
el conocimiento | das Wissen | n
la habilidad | die Fähigkeit | n
el requisito | die Voraussetzung | n
la solicitud | der Antrag, die Bewerbung | n
el plazo | die Frist | n
el contrato | der Vertrag | n
el impuesto | die Steuer | n
la deuda | die Schulden | n
el préstamo | der Kredit | n
el ahorro | die Ersparnis | n
la inversión | die Investition | n
el beneficio | der Gewinn, der Nutzen | n
la pérdida | der Verlust | n
la huelga | der Streik | n
el desempleo | die Arbeitslosigkeit | n
la jubilación | die Rente | n
el medio ambiente | die Umwelt | n
la contaminación | die Verschmutzung | n
la sequía | die Dürre | n
el incendio | der Brand | n
la tormenta | das Gewitter | n
el terremoto | das Erdbeben | n
la herida | die Wunde | n
la cita | der Termin | n
el comportamiento | das Verhalten | n
la amistad | die Freundschaft | n
el compromiso | die Verpflichtung | n
la confianza | das Vertrauen | n
la duda | der Zweifel | n
la sospecha | der Verdacht | n
la queja | die Beschwerde | n
el acuerdo | die Vereinbarung | n
el entorno | die Umgebung | n
lograr | schaffen, erreichen | v
fracasar | scheitern | v
superar | überwinden | v
aguantar | aushalten | v
soportar | ertragen | v
molestar | stören | v
convencer | überzeugen | v
exigir | fordern | v
negar | leugnen | v
reconocer | anerkennen | v
admitir | zugeben | v
rechazar | ablehnen | v
aceptar | akzeptieren | v
confiar | vertrauen | v
dudar | zweifeln | v
sospechar | vermuten | v
averiguar | herausfinden | v
comprobar | überprüfen | v
aclarar | klären | v
resumir | zusammenfassen | v
añadir | hinzufügen | v
quitar | wegnehmen | v
sustituir | ersetzen | v
disponible | verfügbar | a
capaz | fähig | a
eficaz | wirksam | a
imprescindible | unerlässlich | a
necesario | notwendig | a
obvio | offensichtlich | a
probable | wahrscheinlich | a
actual | aktuell, gegenwärtig | a
sensible | empfindlich | a
embarazada | schwanger | a
raro | seltsam | a
grave | ernst | a
justo | gerecht | a
injusto | ungerecht | a
honrado | ehrlich | a
tacaño | geizig | a
generoso | großzügig | a
terco | stur | a
en realidad | eigentlich | x
actualmente | derzeit | x
por lo tanto | daher | x
a pesar de | trotz | x
de hecho | tatsächlich | x
apenas | kaum | x
incluso | sogar | x
en cuanto | sobald | x
a lo mejor | womöglich | x
al principio | am Anfang | x

## 6
el ámbito | der Bereich | n
el enfoque | der Ansatz | n
el reto | die Herausforderung | n
la ventaja | der Vorteil | n
la desventaja | der Nachteil | n
la amenaza | die Bedrohung | n
el riesgo | das Risiko | n
el daño | der Schaden | n
la propuesta | der Vorschlag | n
el rendimiento | die Leistung | n
el rasgo | der Charakterzug | n
la certeza | die Gewissheit | n
el orgullo | der Stolz | n
la envidia | der Neid | n
la culpa | die Schuld | n
el castigo | die Strafe | n
la venganza | die Rache | n
la herencia | das Erbe | n
el testigo | der Zeuge | n
el juicio | der Prozess, das Urteil | n
el abogado | der Anwalt | n
la cárcel | das Gefängnis | n
el delito | die Straftat | n
el ladrón | der Dieb | n
la mentira | die Lüge | n
el engaño | die Täuschung | n
la encuesta | die Umfrage | n
el promedio | der Durchschnitt | n
la cifra | die Zahl, die Ziffer | n
el peso | das Gewicht | n
la escasez | der Mangel | n
la riqueza | der Reichtum | n
la pobreza | die Armut | n
el hogar | das Zuhause | n
la esquina | die Ecke | n
alcanzar | erreichen | v
abarcar | umfassen | v
asumir | übernehmen | v
destacar | hervorheben | v
señalar | hinweisen | v
fomentar | fördern | v
impedir | verhindern | v
aprobar | bestehen, genehmigen | v
suspender | durchfallen | v
amenazar | bedrohen | v
castigar | bestrafen | v
engañar | betrügen, täuschen | v
robar | stehlen | v
huir | fliehen | v
esconder | verstecken | v
agotar | erschöpfen | v
cumplir | erfüllen | v
merecer | verdienen (wert sein) | v
agradecer | danken | v
despedirse | sich verabschieden | v
parecerse | ähneln | v
atreverse | sich trauen | v
arrepentirse | bereuen | v
agotado | erschöpft | a
asombroso | erstaunlich | a
sorprendente | überraschend | a
dispuesto | bereit (willens) | a
exigente | anspruchsvoll | a
poderoso | mächtig | a
ambicioso | ehrgeizig | a
cariñoso | liebevoll | a
grosero | unhöflich | a
testarudo | dickköpfig | a
torpe | ungeschickt | a
hábil | geschickt | a
apropiado | angemessen | a
escaso | knapp | a
abundante | reichlich | a
ancho | breit | a
liso | glatt | a
en absoluto | überhaupt nicht | x
a menos que | es sei denn | x
con tal de que | vorausgesetzt, dass | x
en lugar de | anstatt | x
respecto a | bezüglich | x
a fin de cuentas | letzten Endes | x
mientras tanto | inzwischen | x
de antemano | im Voraus | x
a propósito | absichtlich, übrigens | x

## 7
la plantilla | die Belegschaft | n
el presupuesto | das Budget | n
el trámite | der Behördengang | n
la sucursal | die Filiale | n
la pauta | die Richtlinie | n
el matiz | die Nuance | n
el hallazgo | der Fund | n
la hazaña | die Heldentat | n
el auge | der Aufschwung | n
el declive | der Niedergang | n
la cosecha | die Ernte | n
el rebaño | die Herde | n
la orilla | das Ufer | n
la cumbre | der Gipfel | n
el acantilado | die Klippe | n
la llanura | die Ebene | n
el desierto | die Wüste | n
la cueva | die Höhle | n
el charco | die Pfütze | n
el relámpago | der Blitz | n
el trueno | der Donner | n
la niebla | der Nebel | n
el granizo | der Hagel | n
la ola | die Welle | n
la ardilla | das Eichhörnchen | n
el búho | die Eule | n
la hormiga | die Ameise | n
la abeja | die Biene | n
el sello | die Briefmarke, der Stempel | n
el sobre | der Umschlag | n
el buzón | der Briefkasten | n
el destornillador | der Schraubenzieher | n
el martillo | der Hammer | n
el clavo | der Nagel | n
desperdiciar | verschwenden | v
ahorrar | sparen | v
tardar | lange brauchen, dauern | v
soler | pflegen (etw. zu tun) | v
acostumbrarse | sich gewöhnen | v
enterarse | erfahren | v
madrugar | früh aufstehen | v
trasnochar | lange aufbleiben | v
aplazar | verschieben | v
adelantar | überholen, vorziehen | v
rellenar | ausfüllen | v
firmar | unterschreiben | v
estropear | kaputt machen | v
apagar | ausschalten | v
encender | einschalten | v
enchufar | einstecken | v
colgar | aufhängen, auflegen | v
regañar | schimpfen | v
mimar | verwöhnen | v
sobornar | bestechen | v
entrañable | liebenswert | a
espléndido | prächtig | a
llamativo | auffällig | a
insólito | ungewöhnlich | a
caducado | abgelaufen | a
vigente | gültig | a
sutil | subtil | a
tenaz | hartnäckig | a
ingenuo | naiv | a
astuto | schlau | a
mezquino | kleinlich | a
frágil | zerbrechlich | a
nítido | scharf (Bild) | a
borroso | verschwommen | a
inquieto | unruhig | a
sereno | gelassen | a
apacible | friedlich | a
sombrío | düster | a
de sobra | mehr als genug | x
a la larga | auf lange Sicht | x
a duras penas | mit Mühe und Not | x
de golpe | auf einmal | x
a escondidas | heimlich | x
en vano | vergeblich | x
cuanto antes | so bald wie möglich | x
ni siquiera | nicht einmal | x
acaso | etwa | x

## 8
el desdén | die Geringschätzung | n
el rencor | der Groll | n
la añoranza | die Sehnsucht | n
el anhelo | das Verlangen | n
el desengaño | die Enttäuschung | n
el agobio | die Überforderung | n
el despiste | die Zerstreutheit | n
la pereza | die Faulheit | n
la soberbia | der Hochmut | n
la codicia | die Habgier | n
el ocio | die Freizeit | n
el atasco | der Stau | n
el arcén | der Seitenstreifen | n
el peaje | die Maut | n
el andén | der Bahnsteig | n
el retraso | die Verspätung | n
la ráfaga | die Böe | n
el escalofrío | der Schauder | n
la ampolla | die Blase (Haut) | n
el moratón | der blaue Fleck | n
la cicatriz | die Narbe | n
la muñeca | das Handgelenk, die Puppe | n
el tobillo | der Knöchel | n
la rodilla | das Knie | n
el codo | der Ellenbogen | n
la ceja | die Augenbraue | n
la pestaña | die Wimper | n
el hombro | die Schulter | n
la espalda | der Rücken | n
el pulmón | die Lunge | n
el hígado | die Leber | n
añorar | vermissen | v
anhelar | ersehnen | v
despreciar | verachten | v
desconfiar | misstrauen | v
tropezar | stolpern | v
resbalar | ausrutschen | v
estornudar | niesen | v
toser | husten | v
bostezar | gähnen | v
parpadear | blinzeln | v
susurrar | flüstern | v
tartamudear | stottern | v
sollozar | schluchzen | v
refunfuñar | murren | v
regatear | feilschen | v
derrochar | verprassen | v
escatimar | geizen mit | v
fisgonear | herumschnüffeln | v
chapotear | planschen | v
cursi | kitschig | a
hortera | geschmacklos | a
cutre | schäbig | a
guay | cool | a
majo | sympathisch | a
despistado | zerstreut | a
agobiado | gestresst | a
quisquilloso | pingelig | a
rencoroso | nachtragend | a
envidioso | neidisch | a
codicioso | habgierig | a
altivo | hochmütig | a
huraño | ungesellig | a
campechano | leutselig | a
risueño | fröhlich lächelnd | a
lúgubre | trostlos | a
mustio | welk | a
de buenas a primeras | ohne Weiteres | x
a regañadientes | widerwillig | x
a trompicones | stockend | x
al tuntún | aufs Geratewohl | x
en un santiamén | im Nu | x
por los pelos | um Haaresbreite | x
a bote pronto | auf Anhieb | x

## 9
la desidia | die Nachlässigkeit | n
el ahínco | der Eifer | n
la pesadumbre | der Kummer | n
el desasosiego | die Unruhe | n
la congoja | die Beklemmung | n
el bochorno | die Schwüle | n
la penumbra | das Halbdunkel | n
el resquicio | der Spalt | n
el atisbo | der Anflug, die Spur | n
el vaivén | das Hin und Her | n
el ajetreo | die Hektik | n
el alboroto | der Krach, der Aufruhr | n
la algarabía | das Stimmengewirr | n
el sosiego | die Ruhe | n
la tregua | der Waffenstillstand | n
la impronta | die Prägung | n
el acicate | der Ansporn | n
la quimera | das Hirngespinst | n
el ardid | die List | n
el embuste | die Flunkerei | n
el desliz | der Fehltritt | n
el remanso | das stille Wasser | n
el atardecer | die Abenddämmerung | n
el amanecer | die Morgendämmerung | n
la brizna | der Halm | n
el rocío | der Tau | n
la escarcha | der Raureif | n
la ventisca | der Schneesturm | n
vislumbrar | erahnen | v
atisbar | erspähen | v
escudriñar | genau untersuchen | v
desentrañar | entschlüsseln | v
sosegar | beruhigen | v
apaciguar | besänftigen | v
amedrentar | einschüchtern | v
zarandear | durchschütteln | v
menoscabar | beeinträchtigen | v
acatar | befolgen | v
eludir | umgehen | v
soslayar | ausweichen | v
engatusar | umgarnen | v
embaucar | hereinlegen | v
apabullar | überwältigen | v
enmendar | berichtigen | v
taciturno | schweigsam | a
locuaz | gesprächig | a
pusilánime | kleinmütig | a
mordaz | bissig | a
procaz | unverschämt | a
soez | ordinär | a
ufano | selbstgefällig | a
ecuánime | ausgeglichen | a
perspicaz | scharfsinnig | a
avezado | erfahren | a
bisoño | unerfahren | a
lozano | blühend | a
exiguo | dürftig | a
baladí | belanglos | a
fútil | nutzlos | a
otrora | einst | x
asimismo | ebenso | x
empero | indessen | x
a la sazón | damals | x
sobremanera | überaus | x
de soslayo | von der Seite | x

## 10
la idiosincrasia | die Eigenart | n
el sambenito | das Schandmal | n
la entelequia | das Wunschgebilde | n
el oprobio | die Schmach | n
la ignominia | die Schande | n
la prosapia | die Abstammung | n
el abolengo | die Ahnenreihe | n
la ralea | das Pack | n
el contubernio | das Komplott | n
el galimatías | das Kauderwelsch | n
la retahíla | die Litanei | n
el vilipendio | die Verunglimpfung | n
el estropicio | das Scherbenchaos | n
la parsimonia | die Gemächlichkeit | n
la abulia | die Willenlosigkeit | n
el denuedo | die Kühnheit | n
el ocaso | der Untergang | n
el albor | der Anbruch | n
denostar | beschimpfen | v
vilipendiar | verunglimpfen (Verb) | v
zaherir | kränken | v
conculcar | (Recht) verletzen | v
obnubilar | benebeln | v
dilucidar | aufklären | v
elucubrar | grübeln | v
colegir | folgern | v
dirimir | beilegen (Streit) | v
arrostrar | trotzen | v
vituperar | schmähen | v
aquilatar | abwägen | v
procrastinar | aufschieben | v
columbrar | erblicken | v
inefable | unbeschreiblich | a
inane | nichtig | a
prístino | ursprünglich | a
conspicuo | herausragend | a
inicuo | ruchlos | a
pérfido | heimtückisch | a
abyecto | verwerflich | a
proceloso | stürmisch | a
lánguido | matt | a
prolijo | weitschweifig | a
abstruso | schwer verständlich | a
anodino | nichtssagend | a
gárrulo | geschwätzig | a
zafio | ungehobelt | a
ínclito | berühmt | a
egregio | erlaucht | a
inextricable | unentwirrbar | a
perentorio | dringend | a
antaño | ehemals | x
a la postre | letztlich | x
de consuno | einmütig | x
"""


def _parse():
    """Liest alle Wortlisten ein. Doppelte spanische Einträge: der erste gewinnt."""
    from . import vocab_more_1, vocab_more_2, vocab_more_3, vocab_more_4
    words, seen = [], set()
    for raw in (RAW, vocab_more_1.RAW, vocab_more_2.RAW, vocab_more_3.RAW, vocab_more_4.RAW):
        level = 1
        for line in raw.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            if line.startswith("##"):
                level = int(line[2:])
                continue
            es, de, pos = [p.strip() for p in line.split("|")]
            if es.lower() in seen:
                continue
            seen.add(es.lower())
            words.append({"es": es, "de": de, "pos": pos, "level": level})
    return words


WORDS = _parse()
