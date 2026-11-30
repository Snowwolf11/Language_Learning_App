"""Zusätzliche Lektionen, die zwischen die bestehenden einsortiert werden.

AFTER gibt an, hinter welcher Lektion eine neue Lektion steht. Die Übungen
kommen (wie die Zusatzübungen aller Lektionen) aus ``spanisch/more/``.
"""

from .content import p, h2, hl, table, conj, box, examples, ul

NEW_TOPICS = []
AFTER = {}


def _add(after, **kw):
    kw.setdefault("exercises", [])
    NEW_TOPICS.append(kw)
    AFTER[kw["id"]] = after


# ==========================================================================
# A1 · Possessiv & Demonstrativ
# ==========================================================================

_add(
    "adjektive",
    id="posesivos", level="A1", icon="👜",
    title="Possessiv & Demonstrativ",
    subtitle="mi, tu, su · este, ese, aquel",
    html=(
        p("Mit Possessivbegleitern sagst du, <b>wem</b> etwas gehört; mit Demonstrativbegleitern zeigst du, "
          "<b>welches</b> Ding du meinst.")
        + h2("Possessivbegleiter (vor dem Nomen)")
        + table(["Person", "Singular", "Plural", "Beispiel"], [
            ["yo", "mi", "mis", hl("mi") + " casa, " + hl("mis") + " amigos"],
            ["tú", "tu", "tus", hl("tu") + " coche, " + hl("tus") + " llaves"],
            ["él / ella / usted", "su", "sus", hl("su") + " perro, " + hl("sus") + " hijos"],
            ["nosotros/-as", "nuestro/-a", "nuestros/-as", hl("nuestra") + " ciudad"],
            ["vosotros/-as", "vuestro/-a", "vuestros/-as", hl("vuestros") + " padres"],
            ["ellos / ellas / ustedes", "su", "sus", hl("su") + " casa"],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen hängt <i>sein/ihr</i> vom <b>Besitzer</b> ab. Im Spanischen richtet sich der "
              "Begleiter nur nach dem <b>Besessenen</b>: <i>su casa</i> = sein / ihr / Ihr Haus. "
              "Nur <i>nuestro</i> und <i>vuestro</i> haben auch eine weibliche Form: <i>nuestr<b>a</b> casa</i>.")
        + box("warn", "Kein Artikel davor",
              "✗ <i>la mi casa</i> &nbsp; ✓ <i>mi casa</i>. Und bei Körperteilen nimmt man den Artikel statt "
              "des Possessivs: <i>Me duele <b>la</b> cabeza.</i> (Mir tut <b>mein</b> Kopf weh.)")
        + h2("Betonte Formen (nach dem Nomen oder allein)")
        + p("<b>mío, tuyo, suyo, nuestro, vuestro, suyo</b> – passen sich in Geschlecht und Zahl an:")
        + examples([
            ("Este libro es " + hl("mío") + ".", "Dieses Buch gehört mir."),
            ("Es una amiga " + hl("mía") + ".", "Sie ist eine Freundin von mir."),
            ("Tu coche es rojo; " + hl("el mío") + " es azul.", "Dein Auto ist rot, meins ist blau."),
        ])
        + h2("Demonstrativbegleiter: este, ese, aquel")
        + table(["", "männlich", "weiblich", "Plural", "Wo?"], [
            ["hier (bei mir)", "este", "esta", "estos / estas", hl("Este") + " café está frío."],
            ["da (bei dir)", "ese", "esa", "esos / esas", "¿Me das " + hl("esa") + " taza?"],
            ["dort (weit weg)", "aquel", "aquella", "aquellos / aquellas", hl("Aquella") + " montaña es muy alta."],
        ])
        + p("Ohne Nomen, für eine unbekannte Sache oder einen ganzen Gedanken: "
            "<b>esto, eso, aquello</b> (immer ohne Akzent): <i>¿Qué es " + hl("esto") + "?</i> – "
            "<i>" + hl("Eso") + " es verdad.</i>")
        + box("tip", "Eselsbrücke",
              "Die drei Stufen entsprechen <b>aquí – ahí – allí</b> (hier – da – dort): "
              "<i>este</i> aquí, <i>ese</i> ahí, <i>aquel</i> allí. Zeitlich genauso: <i>esta semana</i> "
              "(diese Woche), <i>aquel verano</i> (jener Sommer damals).")
    ),
)

# ==========================================================================
# A1 · Fragen stellen
# ==========================================================================

_add(
    "presente",
    id="fragen", level="A1", icon="❓",
    title="Fragen stellen",
    subtitle="qué, cuál, dónde, cuánto … – mit Akzent und ¿?",
    html=(
        p("Fragen erkennst du an den Zeichen <b>¿ … ?</b> – das umgedrehte Zeichen steht am <b>Anfang</b>. "
          "Ja/Nein-Fragen brauchen keine Umstellung, nur die Satzmelodie: <i>¿Tienes tiempo?</i>")
        + h2("Die Fragewörter")
        + table(["Spanisch", "Deutsch", "Beispiel"], [
            ["qué", "was / welche(r)", "¿" + hl("Qué") + " quieres? · ¿" + hl("Qué") + " libro lees?"],
            ["quién / quiénes", "wer", "¿" + hl("Quién") + " es? · ¿" + hl("Quiénes") + " vienen?"],
            ["cuál / cuáles", "welche(r) / was", "¿" + hl("Cuál") + " es tu número?"],
            ["dónde · adónde · de dónde", "wo · wohin · woher", "¿" + hl("De dónde") + " eres?"],
            ["cuándo", "wann", "¿" + hl("Cuándo") + " llegas?"],
            ["cómo", "wie", "¿" + hl("Cómo") + " te llamas?"],
            ["cuánto / -a / -os / -as", "wie viel(e)", "¿" + hl("Cuántos") + " años tienes?"],
            ["por qué", "warum", "¿" + hl("Por qué") + " no vienes? – " + hl("Porque") + " estoy cansado."],
        ])
        + box("warn", "Immer mit Akzent",
              "Fragewörter tragen immer einen Akzent – auch in indirekten Fragen: <i>No sé <b>dónde</b> vive.</i> "
              "Ohne Akzent sind es andere Wörter: <i>donde</i> (wo – Relativ), <i>que</i> (dass), "
              "<i>porque</i> (weil).")
        + h2("qué oder cuál?")
        + ul([
            "<b>qué + Nomen</b>: <i>¿Qué color te gusta?</i> (Welche Farbe …?)",
            "<b>cuál + ser</b>, wenn man aus Möglichkeiten auswählt: <i>¿Cuál es tu dirección?</i>",
            "<b>qué + ser</b> fragt nach einer Definition: <i>¿Qué es un „gazpacho“?</i>",
        ])
        + box("de", "Deutsch vs. Spanisch",
              "„<i>Was</i> ist deine Telefonnummer?“ heißt <b>¿Cuál</b> es tu número de teléfono? – "
              "<i>¿Qué es tu número?</i> würde fragen, was eine Telefonnummer überhaupt ist.")
        + h2("Präposition nach vorn")
        + p("Präpositionen stehen <b>vor</b> dem Fragewort, nie am Satzende:")
        + examples([
            ("¿" + hl("Con quién") + " vives?", "Mit wem wohnst du?"),
            ("¿" + hl("De qué") + " habláis?", "Worüber redet ihr?"),
            ("¿" + hl("Para qué") + " sirve esto?", "Wofür ist das gut?"),
        ])
    ),
)

# ==========================================================================
# A2 · Verlaufsform
# ==========================================================================

_add(
    "reflexiv",
    id="gerundio", level="A2", icon="⏳",
    title="Verlaufsform: estar + Gerundio",
    subtitle="estoy hablando – was gerade passiert",
    html=(
        p("Mit <b>estar + Gerundio</b> sagst du, dass etwas <b>gerade jetzt</b> passiert oder nur "
          "vorübergehend gilt. Das Deutsche sagt dafür <i>gerade</i> oder <i>am … sein</i>.")
        + h2("Bildung des Gerundio")
        + table(["Gruppe", "Endung", "Beispiel"], [
            ["-ar", "-ando", "habl" + hl("ando")],
            ["-er / -ir", "-iendo", "com" + hl("iendo") + ", viv" + hl("iendo")],
        ])
        + conj([("estar + hablar", ["est|oy hablando", "est|ás hablando", "est|á hablando",
                                    "est|amos hablando", "est|áis hablando", "est|án hablando"])])
        + h2("Unregelmäßige Formen")
        + table(["Regel", "Beispiele"], [
            ["Vokal + -iendo → <b>-yendo</b>", "leer → le" + hl("yendo") + ", oír → o" + hl("yendo")
             + ", ir → " + hl("yendo") + ", construir → constru" + hl("yendo")],
            ["e → i (wie im Indefinido)", "pedir → p" + hl("i") + "diendo, decir → d" + hl("i") + "ciendo, "
             "venir → v" + hl("i") + "niendo, sentir → s" + hl("i") + "ntiendo"],
            ["o → u", "dormir → d" + hl("u") + "rmiendo, morir → m" + hl("u") + "riendo, poder → p" + hl("u") + "diendo"],
        ])
        + h2("Pronomen: vorne oder angehängt")
        + examples([
            (hl("Me") + " estoy duchando.", "Ich dusche gerade."),
            ("Estoy duchándo" + hl("me") + ".", "(gleich – angehängt, mit Akzent!)"),
        ])
        + box("de", "Deutsch vs. Spanisch",
              "„Ich lese gerade“ → <i>Estoy leyendo.</i> Aber für Gewohnheiten reicht das Präsens: "
              "<i>Leo mucho.</i> (Ich lese viel.)")
        + box("warn", "Nicht für Pläne",
              "Anders als im Englischen (<i>I'm leaving tomorrow</i>) steht für Zukunftspläne das Präsens "
              "oder <i>ir a</i>: <i>Mañana <b>salgo</b> / <b>voy a salir</b>.</i> – nicht <i>*estoy saliendo mañana</i>.")
    ),
)

# ==========================================================================
# A2 · Unbestimmte Wörter & Verneinung
# ==========================================================================

_add(
    "objekt",
    id="indefinidos", level="A2", icon="🫥",
    title="Jemand, niemand, etwas, nichts",
    subtitle="alguien, nadie, algo, nada – und die doppelte Verneinung",
    html=(
        p("Zu jedem „positiven“ Wort gibt es ein verneintes Gegenstück:")
        + table(["positiv", "negativ", "Beispiel"], [
            ["algo (etwas)", "nada (nichts)", "¿Quieres " + hl("algo") + "? – No, no quiero " + hl("nada") + "."],
            ["alguien (jemand)", "nadie (niemand)", "¿Hay " + hl("alguien") + "? – No, no hay " + hl("nadie") + "."],
            ["algún / alguna (irgendein)", "ningún / ninguna (kein)", "¿Tienes " + hl("alguna") + " pregunta? – No, " + hl("ninguna") + "."],
            ["siempre (immer)", "nunca / jamás (nie)", "Siempre llega tarde. · " + hl("Nunca") + " llega a tiempo."],
            ["también (auch)", "tampoco (auch nicht)", "Yo " + hl("también") + ". · Yo " + hl("tampoco") + "."],
        ])
        + h2("Die doppelte Verneinung")
        + p("Steht das negative Wort <b>hinter</b> dem Verb, braucht der Satz zusätzlich <b>no</b> davor:")
        + examples([
            (hl("No") + " veo " + hl("nada") + ".", "Ich sehe nichts."),
            (hl("No") + " ha venido " + hl("nadie") + ".", "Niemand ist gekommen."),
            (hl("No") + " voy " + hl("nunca") + " al gimnasio.", "Ich gehe nie ins Fitnessstudio."),
        ])
        + p("Steht es <b>vor</b> dem Verb, fällt <i>no</i> weg: <i>" + hl("Nadie") + " ha venido. "
            + hl("Nunca") + " voy al gimnasio.</i>")
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen ist „Ich sehe nicht nichts“ falsch – im Spanischen ist <i>No veo nada</i> "
              "die einzig richtige Form. Zwei Verneinungen heben sich hier <b>nicht</b> auf.")
        + h2("algún / ningún")
        + p("Vor männlichen Nomen im Singular fällt das <b>-o</b> weg: <i>" + hl("algún") + " día, " + hl("ningún")
            + " problema</i>. <i>ninguno</i> steht fast nur im Singular: <i>No tengo ningún amigo aquí.</i>")
        + box("tip", "Noch zwei nützliche Paare",
              "<b>ya</b> (schon) ↔ <b>todavía no</b> (noch nicht) · <b>todavía</b> (noch) ↔ <b>ya no</b> (nicht mehr): "
              "<i>Ya no vivo aquí.</i> (Ich wohne nicht mehr hier.)")
    ),
)

# ==========================================================================
# A2 · Vergleiche
# ==========================================================================

_add(
    "indefinidos",
    id="vergleich", level="A2", icon="📏",
    title="Vergleiche & Superlativ",
    subtitle="más … que, tan … como, el mejor, -ísimo",
    html=(
        h2("Vergleichen")
        + table(["Bedeutung", "Struktur", "Beispiel"], [
            ["mehr … als", "<b>más</b> + Adj. + <b>que</b>", "Ana es " + hl("más") + " alta " + hl("que") + " yo."],
            ["weniger … als", "<b>menos</b> + Adj. + <b>que</b>", "Es " + hl("menos") + " caro " + hl("que") + " el otro."],
            ["so … wie", "<b>tan</b> + Adj. + <b>como</b>", "Es " + hl("tan") + " alto " + hl("como") + " su padre."],
            ["so viel(e) … wie", "<b>tanto/-a/-os/-as</b> + Nomen + <b>como</b>", "Tengo " + hl("tantos") + " libros " + hl("como") + " tú."],
            ["so viel wie (Verb)", "Verb + <b>tanto como</b>", "Trabajo " + hl("tanto como") + " tú."],
        ])
        + h2("Unregelmäßige Formen")
        + table(["Grundform", "Komparativ", "Beispiel"], [
            ["bueno / bien", hl("mejor"), "Tu idea es " + hl("mejor") + " que la mía."],
            ["malo / mal", hl("peor"), "Hoy me siento " + hl("peor") + "."],
            ["grande (Alter)", hl("mayor"), "Mi hermano " + hl("mayor") + " vive en Lima."],
            ["pequeño (Alter)", hl("menor"), "Soy dos años " + hl("menor") + " que ella."],
        ])
        + p("Für die <b>Größe</b> sagt man meist <i>más grande / más pequeño</i>: <i>Mi casa es más grande.</i>")
        + h2("Superlativ")
        + p("Artikel + <b>más</b> + Adjektiv + <b>de</b>: <i>Es " + hl("el") + " edificio " + hl("más alto de")
            + " la ciudad.</i> – <i>Es " + hl("la mejor") + " paella " + hl("del") + " mundo.</i>")
        + p("<b>-ísimo</b> = „sehr, extrem“: guap<b>ísimo</b>, car<b>ísimo</b>, buen<b>ísimo</b>, "
            "ri<b>quísimo</b> (c → qu), lar<b>guísimo</b> (g → gu), fac<b>ilísimo</b>.")
        + box("de", "Deutsch vs. Spanisch",
              "„<b>als</b>“ heißt <b>que</b>, „<b>wie</b>“ heißt <b>como</b> – und „der Beste <b>in</b> der Klasse“ "
              "heißt <i>el mejor <b>de</b> la clase</i>.")
        + box("warn", "Mit Zahlen: más de",
              "Vor Zahlen steht <b>de</b> statt <i>que</i>: <i>Hay " + hl("más de") + " cien personas.</i>")
    ),
)

# ==========================================================================
# B1 · Verbalperiphrasen
# ==========================================================================

_add(
    "indef_imperf",
    id="perifrasis", level="B1", icon="🔗",
    title="Verbalperiphrasen",
    subtitle="acabar de, volver a, dejar de, seguir + Gerundio, llevar …",
    html=(
        p("Spanisch kombiniert gern ein konjugiertes Hilfsverb mit Infinitiv oder Gerundio. So drückst du "
          "Dinge aus, für die das Deutsche Adverbien wie <i>gerade, wieder, immer noch</i> braucht.")
        + h2("+ Infinitiv")
        + table(["Periphrase", "Bedeutung", "Beispiel"], [
            ["acabar de", "gerade eben", hl("Acabo de") + " llegar. <i>(Ich bin gerade angekommen.)</i>"],
            ["volver a", "wieder, noch einmal", hl("Volvió a") + " llamar. <i>(Er rief wieder an.)</i>"],
            ["dejar de", "aufhören", hl("Dejé de") + " fumar. <i>(Ich habe aufgehört zu rauchen.)</i>"],
            ["empezar a / ponerse a", "anfangen zu", hl("Empezó a") + " llover."],
            ["soler", "normalerweise, pflegen zu", hl("Suelo") + " cenar a las nueve."],
            ["estar a punto de", "kurz davor sein", hl("Está a punto de") + " salir el tren."],
            ["tener que / hay que", "müssen / man muss", hl("Hay que") + " reservar."],
            ["deber", "sollen, müssen (moralisch)", hl("Debes") + " descansar."],
        ])
        + h2("+ Gerundio")
        + table(["Periphrase", "Bedeutung", "Beispiel"], [
            ["seguir", "immer noch, weiterhin", hl("Sigo") + " viviendo en Bonn."],
            ["llevar + Zeit", "seit (… schon)", hl("Llevo") + " dos años estudiando español."],
            ["ir", "allmählich", "Poco a poco " + hl("voy") + " entendiendo."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "„<b>seit</b>“ mit Präsens: <i>Ich lerne seit zwei Jahren Spanisch</i> → "
              "<i>" + hl("Llevo") + " dos años " + hl("aprendiendo") + "</i> oder <i>Aprendo español "
              + hl("desde hace") + " dos años.</i> – „<b>wieder</b>“ ist meist <i>volver a</i>, "
              "„<b>gerade eben</b>“ ist <i>acabar de</i>.")
        + box("warn", "soler nur im Präsens & Imperfecto",
              "<i>Suelo</i> (ich pflege …), <i>solía</i> (ich pflegte …). Ein Futur oder Indefinido von "
              "<i>soler</i> gibt es praktisch nicht.")
        + box("tip", "Verneint",
              "<i>No <b>vuelvas a</b> hacerlo.</i> = Mach das nie wieder. · "
              "<i>Ya no</i> + Verb = nicht mehr: <i>Ya no fumo.</i>")
    ),
)

# ==========================================================================
# B1 · Relativsätze
# ==========================================================================

_add(
    "por_para",
    id="relativ", level="B1", icon="🪢",
    title="Relativsätze",
    subtitle="que, quien, lo que, donde, el que, cuyo",
    html=(
        p("Relativsätze beschreiben ein Nomen genauer: <i>das Buch, <b>das</b> ich lese</i>. "
          "Im Spanischen ist das Standardwort dafür <b>que</b> – für Personen und Sachen.")
        + table(["Pronomen", "Verwendung", "Beispiel"], [
            ["que", "Standard (Person & Sache)", "El libro " + hl("que") + " leo. · La chica " + hl("que") + " vive aquí."],
            ["el / la / los / las que", "nach Präpositionen", "La amiga " + hl("con la que") + " viajé."],
            ["quien / quienes", "Personen nach Präpositionen", "El chico " + hl("con quien") + " hablé."],
            ["lo que", "„was“, „das, was“", hl("Lo que") + " dices es verdad."],
            ["donde", "Orte („wo“, „in dem“)", "La ciudad " + hl("donde") + " nací."],
            ["cuyo / -a / -os / -as", "dessen, deren", "El autor " + hl("cuya") + " novela leí."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Wie im Deutschen steht die Präposition <b>vor</b> dem Relativpronomen: "
              "<i>das Haus, <b>in dem</b> ich wohne</i> → <i>la casa <b>en la que</b> vivo</i> (oder <i>donde vivo</i>). "
              "Der Artikel richtet sich nach dem Bezugswort: <i>el amigo <b>del que</b> te hablé</i>.")
        + h2("lo que – wenn sich „was“ auf einen ganzen Satz bezieht")
        + examples([
            ("Llegó tarde, " + hl("lo que") + " me molestó.", "Er kam zu spät, was mich ärgerte."),
            ("Haz " + hl("lo que") + " quieras.", "Mach, was du willst."),
        ])
        + box("warn", "que kann nicht wegfallen",
              "Anders als im Englischen (<i>the book I read</i>) muss <i>que</i> immer stehen: "
              "<i>el libro <b>que</b> leí</i>.")
        + h2("cuyo – passt sich dem Besessenen an")
        + p("Wie das deutsche <i>dessen/deren</i>, aber in Geschlecht und Zahl nach dem <b>folgenden</b> Nomen: "
            "<i>la mujer " + hl("cuyos") + " hijos conozco</i> (die Frau, deren Kinder ich kenne). "
            "<i>cuyo</i> ist eher schriftlich.")
    ),
)

# ==========================================================================
# A1 · Zahlen, Uhrzeit & Datum
# ==========================================================================

_add(
    "fragen",
    id="zahlen", level="A1", icon="🔢",
    title="Zahlen, Uhrzeit & Datum",
    subtitle="veintiuno, las dos y media, el 3 de mayo",
    html=(
        h2("0 bis 29: einzelne Wörter")
        + table(["", "", "", ""], [
            ["0 cero", "1 uno", "2 dos", "3 tres"],
            ["4 cuatro", "5 cinco", "6 seis", "7 siete"],
            ["8 ocho", "9 nueve", "10 diez", "11 once"],
            ["12 doce", "13 trece", "14 catorce", "15 quince"],
            ["16 diecis" + hl("é") + "is", "17 diecisiete", "18 dieciocho", "19 diecinueve"],
            ["20 veinte", "21 veintiuno", "22 veintid" + hl("ó") + "s", "26 veintis" + hl("é") + "is"],
        ])
        + p("Ab 31 mit <b>y</b>: treinta " + hl("y") + " uno, cuarenta " + hl("y") + " cinco, noventa "
            + hl("y") + " nueve. Zehner: treinta, cuarenta, cincuenta, sesenta, setenta, ochenta, noventa.")
        + h2("Ab 100")
        + table(["Zahl", "Spanisch", "Achtung"], [
            ["100", hl("cien"), "genau 100: <i>cien euros</i>"],
            ["101–199", hl("ciento") + " uno …", "<i>ciento veinte</i> (nie „cien veinte“)"],
            ["200, 300 …", "doscientos, trescientos", "passen sich an: dosci" + hl("entas") + " personas"],
            ["500 · 700 · 900", hl("quinientos · setecientos · novecientos"), "unregelmäßig"],
            ["1 000 · 2 000", hl("mil · dos mil"), "nie „un mil“, nie „dos miles“"],
            ["1 000 000", hl("un millón de"), "<i>un millón <b>de</b> habitantes</i>"],
        ])
        + box("warn", "uno vor Nomen",
              "<i>uno</i> wird vor männlichen Nomen zu <b>un</b>, vor weiblichen zu <b>una</b>: "
              "<i>veinti<b>ún</b> años, veinti<b>una</b> personas, treinta y <b>un</b> días</i>.")
        + h2("Die Uhrzeit")
        + table(["Uhr", "Spanisch"], [
            ["1:00", "Es " + hl("la") + " una."],
            ["2:00", "Son " + hl("las") + " dos (en punto)."],
            ["2:15", "Son las dos " + hl("y cuarto") + "."],
            ["2:30", "Son las dos " + hl("y media") + "."],
            ["2:45", "Son las tres " + hl("menos cuarto") + "."],
            ["2:50", "Son las tres " + hl("menos diez") + "."],
            ["um 8 Uhr", hl("a las") + " ocho"],
        ])
        + box("de", "Deutsch vs. Spanisch: „halb drei“",
              "Deutsch zählt zur <b>nächsten</b> Stunde hin: „halb drei“ = 2:30. Spanisch zählt von der "
              "<b>letzten</b>: <i>las <b>dos</b> y media</i>. Und „einundzwanzig“ heißt Zehner zuerst: "
              "<i>veinti<b>uno</b></i>.")
        + h2("Das Datum")
        + p("Tag mit Grundzahl, Monat klein, mit <b>de</b>: <i>el 3 " + hl("de") + " mayo " + hl("de") + " 2025</i>. "
            "Für den Ersten auch <i>el primero de mayo</i>. Jahre werden wie Zahlen gelesen: "
            "<i>1998 = mil novecientos noventa y ocho</i>, <i>2025 = dos mil veinticinco</i>.")
        + box("tip", "Ohne Präposition",
              "<i>am Montag</i> = <b>el lunes</b> · <i>am 5. Mai</i> = <b>el 5 de mayo</b> · "
              "<i>im Mai</i> = <b>en mayo</b> · <i>im Jahr 2020</i> = <b>en 2020</b>")
    ),
)

# ==========================================================================
# A2 · Präpositionen & persönliches a
# ==========================================================================

_add(
    "gerundio",
    id="praeposiciones", level="A2", icon="🧷",
    title="Präpositionen & persönliches a",
    subtitle="a, en, de, con · veo a María · pensar en",
    html=(
        p("Präpositionen lassen sich selten 1:1 übersetzen. Lerne sie mit ihrer typischen Verwendung.")
        + table(["Präposition", "Verwendung", "Beispiel"], [
            ["a", "Richtung, Uhrzeit, Ziel einer Handlung", "Voy " + hl("a") + " Madrid " + hl("a") + " las tres."],
            ["en", "Ort (in, auf, an), Verkehrsmittel, Monat/Jahr", "Estoy " + hl("en") + " casa. Voy " + hl("en") + " tren."],
            ["de", "Herkunft, Besitz, Material, Inhalt", "Soy " + hl("de") + " Bonn. Un vaso " + hl("de") + " agua."],
            ["con / sin", "mit / ohne", "Café " + hl("con") + " leche, " + hl("sin") + " azúcar."],
            ["desde … hasta", "von … bis (Ort, Zeit)", hl("Desde") + " las 9 " + hl("hasta") + " las 5."],
            ["entre", "zwischen", hl("Entre") + " tú y yo."],
            ["sobre", "auf, über (Thema)", "Un libro " + hl("sobre") + " Cuba."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "<i>mit dem Auto</i> = <b>en</b> coche · <i>auf dem Tisch</i> = <b>en</b> la mesa · "
              "<i>um 8 Uhr</i> = <b>a</b> las 8 · <i>am Montag</i> = <b>el</b> lunes (ohne Präposition) · "
              "<i>vor zwei Jahren</i> = <b>hace</b> dos años")
        + h2("Das persönliche a")
        + p("Ist das direkte Objekt eine <b>bestimmte Person</b> (oder ein geliebtes Haustier), steht davor "
            + hl("a") + " – ohne Entsprechung im Deutschen:")
        + examples([
            ("Veo " + hl("a") + " María.", "Ich sehe María."),
            ("Llamo " + hl("a") + " mi madre.", "Ich rufe meine Mutter an."),
            ("Busco " + hl("a") + " mi hermano. – Busco un piso.", "Person mit a, Sache ohne"),
        ])
        + box("warn", "Kein a bei …",
              "<b>tener</b> und <b>hay</b>: <i>Tengo dos hermanos. Hay muchos turistas.</i> – und bei unbestimmten "
              "Personen: <i>Busco un camarero</i> (irgendeinen).")
        + h2("Verben mit fester Präposition")
        + table(["Verb", "Bedeutung"], [
            ["pensar " + hl("en"), "denken an"],
            ["soñar " + hl("con"), "träumen von"],
            ["casarse " + hl("con"), "heiraten (wen)"],
            ["enamorarse " + hl("de"), "sich verlieben in"],
            ["depender " + hl("de") + " · acordarse " + hl("de"), "abhängen von · sich erinnern an"],
            ["aprender " + hl("a") + " · empezar " + hl("a") + " · ayudar " + hl("a"), "+ Infinitiv"],
            ["tener ganas " + hl("de") + " · tratar " + hl("de"), "Lust haben auf · versuchen zu"],
            ["confiar " + hl("en") + " · consistir " + hl("en"), "vertrauen · bestehen aus"],
        ])
        + box("tip", "Verschmelzung",
              "Nur <b>a + el = al</b> und <b>de + el = del</b>: <i>Voy al cine. Vengo del trabajo.</i>")
    ),
)

# ==========================================================================
# B2 · Subjuntivo perfecto
# ==========================================================================

_add(
    "subj_imperfecto",
    id="subj_perfecto", level="B2", icon="🏁",
    title="Subjuntivo perfecto",
    subtitle="Me alegro de que hayas venido",
    html=(
        p("Der Subjuntivo perfecto verbindet einen Auslöser im <b>Präsens</b> mit einer Handlung, die schon "
          "<b>abgeschlossen</b> ist – oder in der Zukunft abgeschlossen sein wird.")
        + h2("Bildung: haya + Partizip")
        + conj([("haber (Subj.) + venido", ["hay|a", "hay|as", "hay|a", "hay|amos", "hay|áis", "hay|an"])])
        + h2("Wann?")
        + table(["Verwendung", "Beispiel"], [
            ["Gefühl über etwas Geschehenes", "Me alegro de que " + hl("hayas venido") + "."],
            ["Zweifel an etwas Geschehenem", "No creo que lo " + hl("haya hecho") + " él."],
            ["Hoffnung über Unbekanntes in der Vergangenheit", "Espero que " + hl("hayáis llegado") + " bien."],
            ["ojalá + unbekannter Ausgang", "Ojalá " + hl("haya aprobado") + "."],
            ["Zukunft, dann abgeschlossen", "Cuando " + hl("hayas terminado") + ", llámame."],
        ])
        + h2("Die drei Subjuntivos im Vergleich")
        + table(["Zeitbezug", "Form", "Beispiel"], [
            ["gleichzeitig / später", "Subj. presente", "No creo que " + hl("venga") + ". <i>(dass er kommt)</i>"],
            ["vorher (Hauptsatz Präsens)", "Subj. perfecto", "No creo que " + hl("haya venido") + ". <i>(dass er gekommen ist)</i>"],
            ["Hauptsatz Vergangenheit", "Subj. imperfecto", "No creía que " + hl("viniera") + ". <i>(dass er kommen würde)</i>"],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Wo das Deutsche „dass du gekommen <b>bist</b>“ sagt, steht nach einem Subjuntivo-Auslöser "
              "<b>haya</b> + Partizip: <i>Me alegra que hayas venido.</i> Ohne Auslöser bleibt es Perfecto: "
              "<i>Sé que has venido.</i>")
        + box("warn", "Nicht verwechseln",
              "<i>haya</i> (Subjuntivo von haber) ≠ <i>halla</i> (er findet) ≠ <i>allá</i> (dort).")
    ),
)
