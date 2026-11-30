"""Wortlisten für „Palabra del día“ (5 Buchstaben, Akzente zählen nicht, ñ ist ein eigener Buchstabe).

ANSWERS  – mögliche Lösungswörter (mit Übersetzung): aus dem Wortschatz (Stufe 1–7) + EXTRA_ANSWERS
VALID    – alle Wörter, die als Rateversuch akzeptiert werden: Lösungswörter, alle Wörter des
           Wortschatzes, automatisch gebildete Plurale/Formen und Verbformen + EXTRA_VALID
"""

import random
import re
import unicodedata

from .vocab_data import WORDS
from . import conjugation as cj

LENGTH = 5

# Häufige Wörter, die (als Grundform) nicht im Wortschatz stehen: „Anzeige|Deutsch“
EXTRA_ANSWERS = """
acero|der Stahl
aldea|das Dorf
ancla|der Anker
ángel|der Engel
apodo|der Spitzname
aroma|der Duft
asado|der Braten
atlas|der Atlas
atún|der Thunfisch
autor|der Autor
avena|der Hafer
aviso|der Hinweis
ayuno|das Fasten
azúcar|der Zucker
balón|der Ball
banda|die Band, die Bande
barba|der Bart
barro|der Schlamm
bello|schön
bicho|das Krabbeltier
blusa|die Bluse
bomba|die Bombe, die Pumpe
borde|der Rand
bravo|wild, tapfer
breve|kurz
brisa|die Brise
bruja|die Hexe
caldo|die Brühe
calma|die Ruhe
calvo|kahl, glatzköpfig
canoa|das Kanu
canto|der Gesang
carro|der Wagen
casco|der Helm
cebra|das Zebra
cenar|zu Abend essen
cerro|der Hügel
cesta|der Korb
choza|die Hütte
ciego|blind
circo|der Zirkus
cisne|der Schwan
civil|zivil
clave|der Schlüssel, der Code
cobre|das Kupfer
coger|nehmen
común|gemeinsam, gewöhnlich
copia|die Kopie
coral|die Koralle
corte|der Schnitt
coste|die Kosten
crema|die Creme
cruce|die Kreuzung
cruel|grausam
cuero|das Leder
cuota|der Beitrag
curso|der Kurs
curva|die Kurve
danza|der Tanz
dardo|der Pfeil
dejar|lassen
denso|dicht
digno|würdig
diosa|die Göttin
disco|die Scheibe, die Platte
doble|doppelt
drama|das Drama
dueño|der Besitzer
durar|dauern
echar|werfen
enano|der Zwerg
época|die Epoche
falta|der Mangel, der Fehler
farol|die Laterne
fatal|schrecklich
feroz|wild, grimmig
fibra|die Faser
ficha|die Karteikarte, der Spielstein
fiera|das Raubtier
flaco|dünn, mager
flota|die Flotte
fondo|der Boden, der Hintergrund
frase|der Satz
fumar|rauchen
furia|die Wut
galgo|der Windhund
ganga|das Schnäppchen
ganso|die Gans
genio|das Genie
gesto|die Geste
globo|der Ballon
golfo|der Golf (Meeresbucht)
gorra|die Mütze
grado|der Grad
grano|das Korn
grasa|das Fett
grito|der Schrei
grupo|die Gruppe
guiar|führen
gusto|der Geschmack
haber|haben (Hilfsverb)
hacha|die Axt
harto|satt, überdrüssig
hecho|die Tatsache
herir|verletzen
héroe|der Held
himno|die Hymne
hondo|tief
hongo|der Pilz
honor|die Ehre
hucha|das Sparschwein
ideal|ideal
imán|der Magnet
jarra|der Krug
jaula|der Käfig
junta|die Versammlung
junto|zusammen
jurar|schwören
labor|die Arbeit
lanza|die Lanze
latín|Latein
lecho|das Bett, das Flussbett
lente|die Linse
letra|der Buchstabe
libra|das Pfund
líder|der Anführer
lince|der Luchs
línea|die Linie
lindo|hübsch
lista|die Liste
litro|der Liter
llama|die Flamme
llano|eben, flach
local|lokal
lucha|der Kampf
lucir|glänzen
lunar|das Muttermal
magia|die Magie
maíz|der Mais
mando|die Fernbedienung
manga|der Ärmel
mango|der Griff
manso|zahm
marco|der Rahmen
marea|die Gezeiten
mareo|der Schwindel
matar|töten
media|der Strumpf
medio|halb, das Mittel
menta|die Minze
metal|das Metall
meter|hineinstecken
milla|die Meile
mojar|nass machen
molde|die Form
momia|die Mumie
monja|die Nonne
monje|der Mönch
monte|der Berg
mover|bewegen
mueca|die Grimasse
muela|der Backenzahn
naipe|die Spielkarte
necio|dumm
noble|edel
notar|bemerken
novio|der Freund (Partner)
nuera|die Schwiegertochter
oliva|die Olive
ópera|die Oper
orden|die Ordnung, der Befehl
pacto|der Pakt
palma|die Handfläche
pasta|die Nudeln, die Paste
patio|der Innenhof
pausa|die Pause
pelea|der Streit
perla|die Perle
pesca|der Fischfang
piano|das Klavier
pieza|das Stück
pisar|treten
pista|die Spur, die Piste
pizca|die Prise
placa|die Platte, das Schild
plaga|die Plage
plano|flach, der Plan
plata|das Silber
plomo|das Blei
polvo|der Staub
poeta|der Dichter
prado|die Wiese
prisa|die Eile
prosa|die Prosa
pulga|der Floh
pulso|der Puls
punto|der Punkt
rabia|die Wut
rampa|die Rampe
rango|der Rang
razón|der Grund, die Vernunft
recto|gerade
reino|das Königreich
renta|das Einkommen
resto|der Rest
rezar|beten
ritmo|der Rhythmus
rodar|rollen, drehen (Film)
rogar|bitten
rollo|die Rolle
ronda|die Runde
ruina|die Ruine
sacar|herausnehmen
salsa|die Soße
salto|der Sprung
sanar|heilen
santo|heilig
sauce|die Weide (Baum)
secar|trocknen
senda|der Pfad
sexto|sechste(r)
sidra|der Apfelwein
signo|das Zeichen
socio|das Mitglied, der Partner
sordo|taub
sorbo|der Schluck
sudar|schwitzen
suela|die Sohle
sumar|addieren
susto|der Schreck
tabla|das Brett, die Tabelle
tacón|der Absatz (Schuh)
tanto|so viel
tarea|die Aufgabe
tecla|die Taste
temer|fürchten
temor|die Furcht
tenso|angespannt
texto|der Text
tigre|der Tiger
tinta|die Tinte
torre|der Turm
toser|husten
total|gesamt
trago|der Schluck
tramo|der Abschnitt
trapo|der Lappen
trato|der Umgang
tribu|der Stamm (Volk)
trigo|der Weizen
trono|der Thron
trozo|das Stück
truco|der Trick
tumba|das Grab
túnel|der Tunnel
untar|bestreichen
vagón|der Waggon
vapor|der Dampf
veloz|schnell
venda|der Verband
verso|der Vers
vicio|das Laster
vídeo|das Video
viuda|die Witwe
vocal|der Vokal
volar|fliegen
yegua|die Stute
yerno|der Schwiegersohn
yogur|der Joghurt
zurdo|linkshändig
"""

# Weitere gültige Rateversuche (häufige Formen ohne eigene Übersetzung)
EXTRA_VALID = """
ambos ellos ellas usted otros otras todos todas estos estas esos esas aquel cosas casas manos hijos
hijas todos unas unos cuyo cuyos cuyas tanta tantos varias varios mismas mismos ahora antes
atras quiza sobre bajos altos altas temas vinos patos lunas rosas reyes leyes peces luces voces veces
nueces paces mieles soles mares males dioses sales redes seres fines jefes trece doce treinta
cines clubs fotos menus sofas papas mamas tazas tapas cajas camas caras cosas casos citas codos coros
copas dados datos dedos fechas gatos gotas hadas hojas horas ideas islas joyas lados lagos lanas latas
lobos locos lomos mapas masas mesas minas misas modas monos muros notas nubes nudos obras olas ondas
osos palos pasos pavos pelos penas pesos pisos pipas plan planes polos pozos puros ramas ranas ratos
rayos redes ritos robos rocas ropas rutas salas sacos sedas setas sitio sopas tazas telas tipos tiros
todos tonos toros tubos uvas vacas vasos velas venas vidas vinos zonas
abrio abrir actua acuda acude adora agita ahoga ajena alaba alega alude ama amaba amado amen anda
apaga apoya apura arde asoma ataca atado atrae aviso avisa bajan baila bebe besos borra brota busca
cabe cae cayo cerro cesa choca cita clava cobra coge come cosas crea cree cruza cuida cura dame dale
debe deja dice dijo duele duda echa elige ella entra envia era eran eres esta este esto fija firma
fue fuera fumo gana gira goza gusta haga hago hara haya hecho hizo huele iba iban juega lava lee
lleva llora mata mete mira mueve nace nada nota oye paga para pasa pide piensa pone puede quiso
reza rie roba sabe sale saca sea sera sigue sirve sois somos sube suena toca toma trae usa vale
vamos veia vende viene vive vuela
"""


def norm(word):
    """Kleinbuchstaben, Akzente weg – ñ bleibt ñ."""
    w = word.lower().replace("ñ", "\0")
    w = "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn")
    return w.replace("\0", "ñ")


def _ok(w):
    return len(w) == LENGTH and re.fullmatch(r"[a-zñ]+", w) is not None


# ---- Verbformen (regelmäßig gebildet – reicht als Prüfliste für Rateversuche) --------
_END = {
    "ar": ["o", "as", "a", "amos", "áis", "an", "é", "aste", "ó", "asteis", "aron", "aba", "abas", "aban",
           "e", "es", "en", "emos", "ara", "aras", "aran", "ado", "ada", "ados", "adas", "ando", "ad"],
    "er": ["o", "es", "e", "emos", "éis", "en", "í", "iste", "ió", "isteis", "ieron", "ía", "ías", "ían",
           "a", "as", "an", "amos", "iera", "ieras", "ieran", "ido", "ida", "idos", "idas", "iendo", "ed"],
    "ir": ["o", "es", "e", "imos", "ís", "en", "í", "iste", "ió", "isteis", "ieron", "ía", "ías", "ían",
           "a", "as", "an", "amos", "iera", "ieras", "ieran", "ido", "ida", "idos", "idas", "iendo", "id"],
}
_FUT = ["é", "ás", "á", "emos", "éis", "án", "ía", "ías", "ían"]


def _verb_forms(inf):
    inf = re.sub(r"se$", "", inf)
    if len(inf) < 3 or inf[-2:] not in _END:
        return set()
    stem, kind = inf[:-2], inf[-2:]
    forms = {stem + e for e in _END[kind]} | {inf + e for e in _FUT} | {inf}
    return {norm(f) for f in forms}


def _noun_forms(w):
    out = {w}
    if w[-1] in "aeiou":
        out.add(w + "s")
    else:
        out.add(w + "es")
    if w.endswith("o"):
        out |= {w[:-1] + "a", w[:-1] + "as"}
    return out


def _build():
    vocab_answers = {}
    valid = set()
    for e in WORDS:
        es = re.sub(r"^(el|la|los|las)\s+", "", e["es"])
        tokens = re.findall(r"[a-záéíóúüñ]+", e["es"].lower())
        for t in tokens:
            valid |= {f for f in _noun_forms(norm(t))}
        if e["pos"] == "v" and " " not in es:
            valid |= _verb_forms(es)
        n = norm(es)
        if " " not in es and _ok(n) and e["level"] <= 7 and n not in vocab_answers:
            de = re.sub(r"\s*\(.*?\)", "", e["de"])
            vocab_answers[n] = {"word": n, "display": es, "de": de, "es_full": e["es"], "level": e["level"]}
    for v in cj.MEANING:
        for t, _, _ in cj.TENSES:
            for form in cj.conjugate(v, t):
                valid |= {norm(x) for x in form.split()}
    answers = dict(vocab_answers)
    for line in EXTRA_ANSWERS.strip().splitlines():
        disp, de = line.split("|")
        n = norm(disp)
        if _ok(n) and n not in answers:
            answers[n] = {"word": n, "display": disp, "de": de, "es_full": disp, "level": None}
    valid |= set(answers)
    valid |= {norm(w) for w in EXTRA_VALID.split()}
    valid = {w for w in valid if _ok(w)}
    order = sorted(answers)
    random.Random(2026).shuffle(order)       # feste Reihenfolge der Tageswörter
    return [answers[w] for w in order], valid


ANSWERS, VALID = _build()
