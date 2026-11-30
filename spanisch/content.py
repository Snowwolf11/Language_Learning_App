"""Grammatik-Inhalte: Lektionen (Erklärungen auf Deutsch) und Übungen.

Jede Lektion ist ein dict mit:
    id, level, title, subtitle, icon, html, exercises

Übungen werden mit den Helfern ``mc`` (Multiple Choice) und ``gap``
(Lückentext) erzeugt.
"""

ACCENT = "#D9542B"
MUTED = "#8A7F78"

PERSONS = [
    "yo",
    "tú",
    "él / ella / usted",
    "nosotros/-as",
    "vosotros/-as",
    "ellos / ellas / ustedes",
]


# --------------------------------------------------------------------------
# HTML-Helfer
# --------------------------------------------------------------------------

def hl(text):
    """Hebt einen Textteil farbig hervor."""
    return f"<span style='color:{ACCENT}; font-weight:700'>{text}</span>"


def _form(f):
    """'habl|o' → habl + hervorgehobene Endung; mehrere Formen pro Zelle möglich ('el libr|o, el perr|o')."""
    import re
    return re.sub(r"\|([^\s,;]+)", lambda m: hl(m.group(1)), f)


def table(head, rows):
    h = ("<table width='100%' cellspacing='0' cellpadding='9' "
         "style='border-collapse:collapse; border:1px solid #EADFD3; margin:6px 0 14px 0'>")
    h += "<tr>" + "".join(
        f"<th align='left' bgcolor='#F6ECE2' style='color:#6B4B3A; border:1px solid #EADFD3'>{c}</th>"
        for c in head) + "</tr>"
    for i, row in enumerate(rows):
        bg = "#FFFFFF" if i % 2 == 0 else "#FCF8F4"
        h += f"<tr bgcolor='{bg}'>" + "".join(
            f"<td style='border:1px solid #EADFD3'>{_form(c)}</td>" for c in row) + "</tr>"
    return h + "</table>"


def conj(verbs, persons=PERSONS):
    """Konjugationstabelle. verbs = [(infinitiv, [6 Formen]), ...]
    Ein '|' in einer Form trennt Stamm und (hervorgehobene) Endung."""
    head = ["Person"] + [f"<i>{v[0]}</i>" for v in verbs]
    rows = []
    for i, p in enumerate(persons):
        rows.append([f"<span style='color:{MUTED}'>{p}</span>"] + [v[1][i] for v in verbs])
    return table(head, rows)


_BOX = {
    "tip": ("#FFF6E0", "#A86A00", "💡"),
    "warn": ("#FDECEA", "#B83A26", "⚠️"),
    "de": ("#EAF2FB", "#2B5C99", "🔁"),
    "memo": ("#ECF7F0", "#23774F", "🧠"),
}


def box(kind, title, body):
    bg, fg, icon = _BOX[kind]
    return (f"<table width='100%' cellpadding='14' cellspacing='0' bgcolor='{bg}' "
            f"style='margin:10px 0 14px 0'><tr><td>"
            f"<p style='margin:0 0 6px 0; color:{fg}; font-weight:700; font-size:15px'>{icon}&nbsp; {title}</p>"
            f"<div style='margin:0'>{body}</div></td></tr></table>")


def examples(pairs):
    h = "<table width='100%' cellspacing='0' cellpadding='5' style='margin:4px 0 12px 0'>"
    for es, de in pairs:
        h += (f"<tr><td width='50%' style='color:#2B2321'><b>{_form(es)}</b></td>"
              f"<td style='color:{MUTED}'><i>{de}</i></td></tr>")
    return h + "</table>"


def h2(text):
    return f"<h2>{text}</h2>"


def p(text):
    return f"<p>{text}</p>"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# --------------------------------------------------------------------------
# Übungs-Helfer
# --------------------------------------------------------------------------

def mc(q, options, answer, explain, de=None):
    assert answer in options, (q, answer)
    return {"type": "mc", "q": q, "options": list(options), "answer": answer,
            "explain": explain, "de": de}


def gap(q, answers, explain, de=None):
    if isinstance(answers, str):
        answers = [answers]
    return {"type": "gap", "q": q, "answer": list(answers), "explain": explain, "de": de}


NO_ART = "– (kein Artikel)"

# --------------------------------------------------------------------------
# Lektionen
# --------------------------------------------------------------------------

TOPICS = []


def topic(**kw):
    TOPICS.append(kw)


# ---------------------------------------------------------------- A1 ------

topic(
    id="artikel", level="A1", icon="📰",
    title="Artikel & Geschlecht",
    subtitle="el, la, un, una – und warum der Tisch weiblich ist",
    html=(
        p("Im Spanischen gibt es nur <b>zwei Geschlechter</b>: männlich und weiblich. "
          "Ein Neutrum wie im Deutschen (<i>das</i>) gibt es nicht.")
        + h2("Bestimmter & unbestimmter Artikel")
        + table(["", "männlich", "weiblich"], [
            ["Singular (bestimmt)", hl("el") + " libro", hl("la") + " casa"],
            ["Plural (bestimmt)", hl("los") + " libros", hl("las") + " casas"],
            ["Singular (unbestimmt)", hl("un") + " libro", hl("una") + " casa"],
            ["Plural (unbestimmt)", hl("unos") + " libros", hl("unas") + " casas"],
        ])
        + h2("Woran erkenne ich das Geschlecht?")
        + table(["Endung", "meist", "Beispiele"], [
            ["-o", "männlich", "el libr|o, el perr|o"],
            ["-a", "weiblich", "la cas|a, la mes|a"],
            ["-ción, -sión", "weiblich", "la can|ción, la televi|sión"],
            ["-dad, -tad, -tud", "weiblich", "la ciu|dad, la liber|tad"],
            ["-aje, -or", "männlich", "el vi|aje, el am|or"],
            ["-ma (griechisch)", "männlich", "el proble|ma, el te|ma, el idio|ma"],
        ])
        + box("warn", "Wichtige Ausnahmen",
              "<b>el</b> día, <b>el</b> mapa, <b>el</b> problema – aber <b>la</b> mano, "
              "<b>la</b> foto, <b>la</b> moto, <b>la</b> radio.<br>"
              "Weibliche Wörter mit betontem <b>a-</b> am Anfang nehmen im Singular "
              "<b>el</b>: <i>el agua fría</i>, <i>el águila</i> – sie bleiben aber weiblich "
              "(<i>las aguas</i>).")
        + h2("Verschmelzung")
        + p("<b>a + el = " + hl("al") + "</b> &nbsp;·&nbsp; <b>de + el = " + hl("del") + "</b>")
        + examples([("Voy " + hl("al") + " cine.", "Ich gehe ins Kino."),
                    ("La casa " + hl("del") + " profesor.", "Das Haus des Lehrers.")])
        + box("de", "Deutsch vs. Spanisch",
              "Das Geschlecht stimmt oft <b>nicht</b> überein: <i>der</i> Tisch → <b>la</b> mesa, "
              "<i>die</i> Sonne → <b>el</b> sol, <i>das</i> Mädchen → <b>la</b> chica. "
              "Lerne jedes Nomen immer <b>mit Artikel</b>!<br><br>"
              "Für Dinge im Allgemeinen steht im Spanischen der Artikel: "
              "<i>Me gusta <b>el</b> café</i> (Ich mag Kaffee). "
              "Bei Berufen nach <i>ser</i> fällt er weg – wie im Deutschen: <i>Soy profesor.</i>")
    ),
    exercises=[
        mc("___ problema es grave.", ["El", "La"], "El",
           "Wörter auf <b>-ma</b> griechischen Ursprungs sind meist männlich: <i>el problema, el tema</i>."),
        mc("___ canción es muy bonita.", ["El", "La"], "La",
           "Wörter auf <b>-ción</b> sind immer weiblich."),
        mc("Me duele ___ mano.", ["el", "la"], "la",
           "<i>la mano</i> ist eine wichtige Ausnahme: endet auf -o, ist aber weiblich."),
        gap("Voy ___ cine con mis amigos. (a + el)", "al",
            "<b>a + el</b> verschmilzt immer zu <b>al</b>."),
        gap("Es la casa ___ profesor. (de + el)", "del",
            "<b>de + el</b> verschmilzt zu <b>del</b>."),
        mc("___ agua está muy fría.", ["El", "La"], "El",
           "<i>agua</i> ist weiblich, beginnt aber mit betontem <b>a-</b>, darum <b>el agua</b> "
           "(aber: agua <b>fría</b>)."),
        mc("Ich mag Kaffee. → Me gusta ___ café.", ["el", "un", NO_ART], "el",
           "Für Dinge im Allgemeinen benutzt das Spanische den bestimmten Artikel: <i>Me gusta el café.</i>"),
        mc("___ ciudad es muy grande.", ["El", "La"], "La",
           "Wörter auf <b>-dad</b> sind weiblich: <i>la ciudad, la universidad</i>."),
        mc("Ich bin Ärztin. → Soy ___ médica.", [NO_ART, "una", "la"], NO_ART,
           "Bei Berufen nach <i>ser</i> steht kein Artikel: <i>Soy médica.</i>"),
        mc("___ viaje fue muy largo.", ["El", "La"], "El",
           "Wörter auf <b>-aje</b> sind männlich: <i>el viaje, el garaje</i>."),
        gap("Tengo ___ hermana y dos hermanos. (unbestimmter Artikel)", "una",
            "<i>hermana</i> ist weiblich → unbestimmter Artikel <b>una</b>."),
    ],
)

topic(
    id="adjektive", level="A1", icon="🎨",
    title="Plural & Adjektive",
    subtitle="Mehrzahl bilden und Adjektive richtig anpassen",
    html=(
        h2("Plural der Nomen")
        + table(["Regel", "Singular", "Plural"], [
            ["Vokal → <b>+s</b>", "la casa", "las casa|s"],
            ["Konsonant → <b>+es</b>", "la ciudad, el árbol", "las ciudad|es, los árbol|es"],
            ["-z → <b>-ces</b>", "el lápiz, la luz", "los lápi|ces, las lu|ces"],
            ["Akzent fällt weg", "la canción", "las cancion|es"],
            ["Akzent kommt dazu", "el joven", "los jóven|es"],
        ])
        + h2("Adjektive passen sich an")
        + p("Adjektive richten sich in <b>Geschlecht</b> und <b>Zahl</b> nach dem Nomen – "
            "und stehen normalerweise <b>hinter</b> dem Nomen.")
        + table(["", "männlich", "weiblich"], [
            ["Singular", "el chico alt|o", "la chica alt|a"],
            ["Plural", "los chicos alt|os", "las chicas alt|as"],
        ])
        + p("Adjektive auf <b>-e</b> oder Konsonant ändern nur die Zahl: "
            "<i>verde → verdes, fácil → fáciles</i>. "
            "Ausnahme: Nationalitäten bekommen ein -a: <i>alemán → alemana, español → española</i>.")
        + h2("Verkürzte Formen vor dem Nomen")
        + examples([
            ("un " + hl("buen") + " día", "ein guter Tag (bueno → buen)"),
            ("un " + hl("mal") + " momento", "ein schlechter Moment (malo → mal)"),
            ("un " + hl("gran") + " hombre", "ein großartiger Mann"),
            ("un hombre " + hl("grande"), "ein großer (hochgewachsener) Mann"),
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen steht das Adjektiv <b>vor</b> dem Nomen (<i>ein rotes Auto</i>), "
              "im Spanischen meist <b>dahinter</b>: <i>un coche rojo</i>.<br><br>"
              "Und: Auch nach <i>ser/estar</i> wird angepasst – im Deutschen nicht! "
              "<i>Die Häuser sind rot</i> → <i>Las casas son <b>rojas</b>.</i>")
    ),
    exercises=[
        gap("la ciudad → las ___", "ciudades",
            "Endet das Wort auf Konsonant, hängt man <b>-es</b> an."),
        gap("el lápiz → los ___", "lápices",
            "<b>-z</b> wird im Plural zu <b>-ces</b>."),
        gap("la canción → las ___", "canciones",
            "Konsonant → <b>-es</b>; der Akzent fällt weg, weil die Betonung jetzt regelmäßig ist."),
        mc("Las casas son ___.", ["rojo", "roja", "rojos", "rojas"], "rojas",
           "<i>casas</i> ist weiblich und Plural → <b>rojas</b>. Anders als im Deutschen wird auch nach "
           "<i>ser</i> angepasst."),
        mc("Ich habe ein rotes Auto.",
           ["Tengo un rojo coche.", "Tengo un coche rojo.", "Tengo una coche roja."],
           "Tengo un coche rojo.",
           "Das Adjektiv steht im Spanischen normalerweise <b>hinter</b> dem Nomen; <i>coche</i> ist männlich."),
        mc("Hoy es un ___ día.", ["bueno", "buen", "buena"], "buen",
           "Vor einem männlichen Nomen im Singular wird <b>bueno</b> zu <b>buen</b>."),
        gap("Las chicas son muy ___. (simpático)", "simpáticas",
            "weiblich + Plural → <b>simpáticas</b>."),
        mc("Mis amigas son ___. (alemán)", ["alemanes", "alemanas", "alemán"], "alemanas",
           "Nationalitäten bekommen eine weibliche Form: <i>alemán → alemana → alemanas</i>."),
        mc("Was bedeutet „un gran hombre“?",
           ["ein großartiger Mann", "ein großer (hochgewachsener) Mann", "ein alter Mann"],
           "ein großartiger Mann",
           "<b>gran</b> vor dem Nomen = großartig, bedeutend. <i>un hombre grande</i> = ein großer Mann."),
        gap("Los ejercicios son ___. (fácil)", "fáciles",
            "Adjektive auf Konsonant ändern nur die Zahl: <b>fácil → fáciles</b>."),
    ],
)

topic(
    id="presente", level="A1", icon="🗣️",
    title="Präsens: regelmäßige Verben",
    subtitle="hablar, comer, vivir – die drei Verbgruppen",
    html=(
        p("Spanische Verben enden im Infinitiv auf <b>-ar</b>, <b>-er</b> oder <b>-ir</b>. "
          "Man nimmt die Endung ab und hängt die Personalendung an den Stamm.")
        + conj([
            ("hablar (sprechen)", ["habl|o", "habl|as", "habl|a", "habl|amos", "habl|áis", "habl|an"]),
            ("comer (essen)", ["com|o", "com|es", "com|e", "com|emos", "com|éis", "com|en"]),
            ("vivir (leben)", ["viv|o", "viv|es", "viv|e", "viv|imos", "viv|ís", "viv|en"]),
        ])
        + box("memo", "Merkhilfe",
              "<b>-er</b> und <b>-ir</b> unterscheiden sich nur bei <i>nosotros</i> und <i>vosotros</i>: "
              "com<b>emos</b>/com<b>éis</b> – viv<b>imos</b>/viv<b>ís</b>.")
        + h2("Usted & ustedes")
        + p("<b>usted</b> ist das höfliche <i>Sie</i> (Singular), <b>ustedes</b> der Plural. "
            "Sie werden wie die 3. Person konjugiert: <i>¿Usted habla alemán?</i> "
            "In Lateinamerika sagt man statt <i>vosotros</i> immer <i>ustedes</i>.")
        + box("de", "Deutsch vs. Spanisch",
              "Das Subjektpronomen fällt meistens weg, weil die Endung die Person schon zeigt: "
              "<i>Ich spreche Spanisch</i> → <b>Hablo español.</b> "
              "<i>Yo hablo</i> sagt man nur zur Betonung oder Gegenüberstellung.<br><br>"
              "Wie im Deutschen kann das Präsens auch für die nahe Zukunft stehen: "
              "<i>Mañana trabajo.</i> – Morgen arbeite ich.")
    ),
    exercises=[
        gap("Yo ___ alemán y español. (hablar)", "hablo", "yo → Endung <b>-o</b>: <b>hablo</b>."),
        gap("¿Tú ___ en Madrid? (vivir)", "vives", "tú bei -ir-Verben → <b>-es</b>: <b>vives</b>."),
        gap("Nosotros ___ a las dos. (comer)", "comemos", "nosotros bei -er → <b>-emos</b>."),
        gap("Ellos ___ mucho. (trabajar)", "trabajan", "ellos bei -ar → <b>-an</b>."),
        gap("Vosotros ___ agua. (beber)", "bebéis", "vosotros bei -er → <b>-éis</b> (mit Akzent)."),
        gap("Usted ___ una carta. (escribir)", "escribe",
            "<i>usted</i> wird wie die 3. Person Singular konjugiert: <b>escribe</b>."),
        mc("Wie sagt man höflich „Sie sprechen“ (eine Person)?",
           ["usted habla", "usted hablas", "ustedes hablan"], "usted habla",
           "<i>usted</i> + 3. Person Singular. <i>ustedes hablan</i> wäre Plural."),
        mc("Wir wohnen in Berlin.",
           ["Vivimos en Berlín.", "Nosotros vivemos en Berlín.", "Vivamos en Berlín."],
           "Vivimos en Berlín.",
           "-ir-Verben haben bei <i>nosotros</i> die Endung <b>-imos</b>. Das Pronomen fällt meist weg."),
        gap("Mi hermana ___ español en la universidad. (aprender)", "aprende",
            "3. Person Singular bei -er → <b>-e</b>: <b>aprende</b>."),
        gap("Ana y yo ___ juntos. (estudiar)", "estudiamos",
            "<i>Ana y yo</i> = wir → <b>estudiamos</b>."),
    ],
)

topic(
    id="ser_estar", level="A1", icon="⚖️",
    title="Ser oder estar?",
    subtitle="Zwei Verben für „sein“ – der Klassiker",
    html=(
        p("Das Deutsche hat nur <i>sein</i>, das Spanische zwei Verben: <b>ser</b> und <b>estar</b>.")
        + conj([
            ("ser", ["soy", "eres", "es", "somos", "sois", "son"]),
            ("estar", ["estoy", "estás", "está", "estamos", "estáis", "están"]),
        ])
        + h2("Wann ser?")
        + p("Für das, was jemand oder etwas <b>ist</b>: Identität und Wesen.")
        + ul(["Name, Beruf, Herkunft: <i>Soy Ana. Es profesora. Somos de Alemania.</i>",
              "Charakter & Aussehen: <i>Es simpático. Es alta.</i>",
              "Uhrzeit & Datum: <i>Son las tres. Hoy es lunes.</i>",
              "Material, Besitz: <i>La mesa es de madera. Es mi coche.</i>",
              "Ort einer <b>Veranstaltung</b>: <i>La fiesta es en mi casa.</i>"])
        + h2("Wann estar?")
        + p("Für das, <b>wie</b> oder <b>wo</b> jemand oder etwas ist: Ort und Zustand.")
        + ul(["Ort & Lage: <i>Madrid está en España. ¿Dónde estás?</i>",
              "Zustände & Gefühle: <i>Estoy cansado. Está enfadada.</i>",
              "Verlaufsform: <i>Estoy comiendo.</i> (Ich esse gerade.)",
              "Geschmack & Eindruck: <i>La sopa está rica.</i>"])
        + box("memo", "Merkhilfe",
              "<b>ser</b> = Wesen (was etwas ist) &nbsp;·&nbsp; <b>estar</b> = Zustand & Ort (wie/wo es gerade ist).<br>"
              "„Wie du dich fühlst und wo du bist, das immer mit <b>estar</b> ist.“")
        + h2("Bedeutungsunterschiede")
        + table(["Adjektiv", "mit ser", "mit estar"], [
            ["aburrido", "langweilig", "gelangweilt"],
            ["listo", "klug", "bereit, fertig"],
            ["rico", "reich", "lecker"],
            ["malo", "schlecht, böse", "krank"],
        ])
    ),
    exercises=[
        mc("Madrid ___ en España.", ["es", "está"], "está", "Ort und Lage → <b>estar</b>."),
        mc("Yo ___ alemán.", ["soy", "estoy"], "soy", "Nationalität/Herkunft → <b>ser</b>."),
        mc("Hoy ___ muy cansada.", ["soy", "estoy"], "estoy", "Vorübergehender Zustand → <b>estar</b>."),
        mc("___ las tres de la tarde.", ["Son", "Están"], "Son", "Uhrzeit → <b>ser</b>."),
        mc("Mi padre ___ médico.", ["es", "está"], "es", "Beruf → <b>ser</b>."),
        mc("¡Mmm! La sopa ___ muy rica. (lecker)", ["es", "está"], "está",
           "<b>estar rico</b> = lecker; <i>ser rico</i> = reich."),
        mc("La fiesta ___ en casa de Juan.", ["es", "está"], "es",
           "Ort einer <b>Veranstaltung</b> → <b>ser</b> (eine Ausnahme der Ortsregel)."),
        mc("Mi abuelo ___ muy rico, tiene tres casas.", ["es", "está"], "es",
           "<b>ser rico</b> = reich sein (Eigenschaft)."),
        mc("¿Dónde ___ mis llaves?", ["son", "están"], "están", "Wo etwas ist → <b>estar</b>."),
        gap("Nosotros ___ aprendiendo español. (estar)", "estamos",
            "Verlaufsform: <b>estar</b> + Gerundium → <b>estamos</b> aprendiendo."),
        mc("Das Buch ist langweilig. → Este libro ___ aburrido.", ["es", "está"], "es",
           "<b>ser aburrido</b> = langweilig (Eigenschaft); <i>estar aburrido</i> = gelangweilt sein."),
    ],
)

topic(
    id="hay_estar", level="A1", icon="📍",
    title="Hay oder estar?",
    subtitle="„Es gibt“ oder „ist/befindet sich“",
    html=(
        p("<b>hay</b> (von <i>haber</i>) bedeutet <i>es gibt / da ist / da sind</i>. "
          "Es ist <b>unveränderlich</b> – egal ob Singular oder Plural.")
        + examples([("En mi calle " + hl("hay") + " un bar.", "In meiner Straße gibt es eine Bar."),
                    (hl("Hay") + " muchos turistas.", "Es gibt viele Touristen.")])
        + h2("Die Faustregel")
        + table(["hay + …", "estar + …"], [
            ["un / una / unos / unas", "el / la / los / las"],
            ["Zahlen: dos, tres …", "mi, tu, su … (Possessiv)"],
            ["mucho, poco, algún …", "Eigennamen: Juan, Madrid"],
            ["Nomen ohne Artikel: <i>hay leche</i>", ""],
        ])
        + p("Mit <b>hay</b> fragst du, <b>ob</b> es etwas gibt. Mit <b>estar</b> fragst du, "
            "<b>wo</b> sich etwas Bestimmtes befindet.")
        + examples([("¿" + hl("Hay") + " un banco por aquí?", "Gibt es hier eine Bank?"),
                    ("¿Dónde " + hl("está") + " el banco?", "Wo ist die Bank?")])
        + box("warn", "Typischer Fehler",
              "<s>Hay el supermercado</s> ✗ → <b>El supermercado está</b> al lado. "
              "Nach <i>hay</i> steht nie der bestimmte Artikel.")
    ),
    exercises=[
        mc("En mi calle ___ un supermercado.", ["hay", "está"], "hay",
           "unbestimmter Artikel <i>un</i> → <b>hay</b>."),
        mc("El supermercado ___ al lado del banco.", ["hay", "está"], "está",
           "bestimmter Artikel <i>el</i> → <b>estar</b>."),
        mc("___ muchos turistas en verano.", ["Hay", "Están"], "Hay",
           "<i>muchos</i> + Nomen → <b>hay</b>. hay bleibt auch im Plural gleich."),
        mc("¿Dónde ___ los servicios?", ["hay", "están"], "están",
           "Bestimmte Sache (<i>los</i>) + wo? → <b>están</b>."),
        mc("¿___ un banco por aquí?", ["Hay", "Está"], "Hay", "Ob es etwas gibt → <b>hay</b>."),
        mc("Mi hermano ___ en casa.", ["hay", "está"], "está", "Possessiv (<i>mi</i>) → <b>estar</b>."),
        mc("En la mesa ___ dos vasos.", ["hay", "están"], "hay", "Zahl + Nomen → <b>hay</b>."),
        mc("No ___ leche en la nevera.", ["hay", "está"], "hay", "Nomen ohne Artikel → <b>hay</b>."),
    ],
)

topic(
    id="irregular", level="A1", icon="🔀",
    title="Präsens: unregelmäßige Verben",
    subtitle="Stammwechsel, yo-Formen und echte Sonderfälle",
    html=(
        h2("Stammwechselnde Verben")
        + p("Bei vielen Verben ändert sich der Stammvokal – aber <b>nicht</b> bei <i>nosotros</i> "
            "und <i>vosotros</i>. (Die betroffenen Formen ergeben in der Tabelle die Form eines Stiefels: "
            "„Stiefel-Verben“.)")
        + conj([
            ("querer (e→ie)", ["qu<b style='color:#D9542B'>ie</b>ro",
                               "qu<b style='color:#D9542B'>ie</b>res", "qu<b style='color:#D9542B'>ie</b>re",
                               "queremos", "queréis", "qu<b style='color:#D9542B'>ie</b>ren"]),
            ("poder (o→ue)", ["p<b style='color:#D9542B'>ue</b>do", "p<b style='color:#D9542B'>ue</b>des",
                              "p<b style='color:#D9542B'>ue</b>de", "podemos", "podéis",
                              "p<b style='color:#D9542B'>ue</b>den"]),
            ("pedir (e→i)", ["p<b style='color:#D9542B'>i</b>do", "p<b style='color:#D9542B'>i</b>des",
                             "p<b style='color:#D9542B'>i</b>de", "pedimos", "pedís",
                             "p<b style='color:#D9542B'>i</b>den"]),
        ])
        + p("Genauso: <b>e→ie</b> pensar, empezar, preferir, entender · <b>o→ue</b> dormir, volver, "
            "encontrar · <b>u→ue</b> jugar · <b>e→i</b> servir, repetir, vestirse")
        + h2("Unregelmäßig nur in der yo-Form")
        + table(["Infinitiv", "yo", "Infinitiv", "yo"], [
            ["hacer", "ha|go", "saber", "s|é"],
            ["poner", "pon|go", "conocer", "cono|zco"],
            ["salir", "sal|go", "ver", "ve|o"],
            ["traer", "trai|go", "dar", "d|oy"],
        ])
        + h2("Ganz unregelmäßig")
        + conj([
            ("tener", ["tengo", "tienes", "tiene", "tenemos", "tenéis", "tienen"]),
            ("ir", ["voy", "vas", "va", "vamos", "vais", "van"]),
            ("venir", ["vengo", "vienes", "viene", "venimos", "venís", "vienen"]),
            ("decir", ["digo", "dices", "dice", "decimos", "decís", "dicen"]),
        ])
        + box("tip", "Tipp",
              "Diese Verben gehören zu den häufigsten überhaupt. Lerne sie laut und in kleinen "
              "Sätzen: <i>Tengo hambre. Voy a casa. ¿Puedes ayudarme?</i>")
    ),
    exercises=[
        gap("Yo ___ dos gatos. (tener)", "tengo", "<i>tener</i> ist unregelmäßig: <b>tengo</b>."),
        gap("¿___ ayudarme, por favor? (poder, tú)", "puedes", "o→ue: <b>puedes</b>."),
        gap("Nosotros ___ ir a la playa. (querer)", "queremos",
            "Bei <i>nosotros</i> gibt es <b>keinen</b> Stammwechsel: <b>queremos</b>."),
        gap("Ella ___ ocho horas. (dormir)", "duerme", "o→ue: <b>duerme</b>."),
        gap("Yo no ___ la respuesta. (saber)", "sé",
            "yo-Form von <i>saber</i>: <b>sé</b> – mit Akzent (ohne Akzent ist <i>se</i> ein Pronomen)."),
        gap("¿Adónde ___ vosotros? (ir)", "vais", "<i>ir</i>: voy, vas, va, vamos, <b>vais</b>, van."),
        gap("Yo ___ los deberes por la tarde. (hacer)", "hago", "yo-Form von <i>hacer</i>: <b>hago</b>."),
        gap("Los niños ___ al fútbol. (jugar)", "juegan", "<i>jugar</i> hat den Wechsel u→ue: <b>juegan</b>."),
        gap("El camarero ___ la comida. (servir)", "sirve", "e→i: <b>sirve</b>."),
        gap("Yo ___ de casa a las ocho. (salir)", "salgo", "yo-Form von <i>salir</i>: <b>salgo</b>."),
        mc("Wir können morgen kommen. → Mañana ___ venir.", ["podemos", "puedemos", "pueden"], "podemos",
           "Bei <i>nosotros</i> kein Stammwechsel: <b>podemos</b>."),
    ],
)

topic(
    id="gustar", level="A1", icon="❤️",
    title="Gustar & Co.",
    subtitle="„Mir gefällt“ – Verben mit umgedrehter Logik",
    html=(
        p("<b>gustar</b> funktioniert wie das deutsche <i>gefallen</i>: Das, was gefällt, ist das Subjekt. "
          "Die Person steht als indirektes Objekt davor.")
        + table(["Pronomen", "+ Singular / Infinitiv", "+ Plural"], [
            ["(a mí) <b>me</b>", "me gust|a el café", "me gust|an los gatos"],
            ["(a ti) <b>te</b>", "te gust|a bailar", "te gust|an las películas"],
            ["(a él/ella/usted) <b>le</b>", "le gust|a la música", "le gust|an los libros"],
            ["(a nosotros) <b>nos</b>", "nos gust|a viajar", "nos gust|an los perros"],
            ["(a vosotros) <b>os</b>", "os gust|a el cine", "os gust|an las fiestas"],
            ["(a ellos/ellas/ustedes) <b>les</b>", "les gust|a leer", "les gust|an las flores"],
        ])
        + box("memo", "Merkhilfe",
              "Frag dich: <b>Was</b> gefällt? Ist es eins (oder ein Verb) → <b>gusta</b>. Sind es mehrere → <b>gustan</b>.<br>"
              "Auch mehrere Infinitive bleiben Singular: <i>Me gusta leer y cocinar.</i>")
        + h2("Betonung & Klarheit")
        + p("Mit <b>a + Person</b> kann man betonen oder klarstellen, wer gemeint ist: "
            "<i>A mí me gusta, pero <b>a Juan</b> no le gusta.</i>")
        + examples([("A mí también.", "Mir auch. (Zustimmung zu etwas Positivem)"),
                    ("A mí tampoco.", "Mir auch nicht. (Zustimmung zu etwas Negativem)")])
        + h2("Verben, die genauso funktionieren")
        + examples([("Me " + hl("encanta") + " la playa.", "Ich liebe den Strand."),
                    ("Nos " + hl("interesa") + " el arte.", "Uns interessiert Kunst."),
                    ("Me " + hl("duele") + " la cabeza.", "Mir tut der Kopf weh."),
                    ("¿Qué te " + hl("parece") + "?", "Was hältst du davon?")])
        + box("de", "Deutsch vs. Spanisch",
              "Übersetze <i>Ich mag …</i> nicht wörtlich! Denk an <i>Mir gefällt …</i> – "
              "dann passt die Struktur genau.")
    ),
    exercises=[
        mc("Me ___ el chocolate.", ["gusta", "gustan"], "gusta", "<i>el chocolate</i> ist Singular → <b>gusta</b>."),
        mc("Me ___ los perros.", ["gusta", "gustan"], "gustan", "<i>los perros</i> ist Plural → <b>gustan</b>."),
        mc("A Pedro ___ gusta bailar.", ["le", "lo", "se"], "le",
           "Indirektes Objekt für eine 3. Person → <b>le</b>."),
        mc("¿A vosotros ___ gusta el cine?", ["os", "nos", "les"], "os", "a vosotros → <b>os</b>."),
        mc("Me ___ cocinar y leer.", ["gusta", "gustan"], "gusta",
           "Infinitive zählen als Singular, auch mehrere → <b>gusta</b>."),
        gap("Nos ___ las vacaciones. (encantar)", "encantan",
            "<i>las vacaciones</i> ist Plural → <b>encantan</b>."),
        mc("Mir tut der Kopf weh.",
           ["Me duele la cabeza.", "Me duelo la cabeza.", "Tengo dolor la cabeza."],
           "Me duele la cabeza.",
           "<i>doler</i> funktioniert wie <i>gustar</i>: <b>me duele</b> + das, was wehtut."),
        mc("A mí no me gusta el café. – A mí ___.", ["también", "tampoco"], "tampoco",
           "Zustimmung zu einer verneinten Aussage → <b>tampoco</b> (mir auch nicht)."),
        mc("A mis padres ___ gusta viajar.", ["les", "le", "los"], "les",
           "a mis padres = ihnen (Plural) → <b>les</b>."),
        gap("¿Te ___ la política? (interesar)", "interesa", "<i>la política</i> ist Singular → <b>interesa</b>."),
    ],
)

# ---------------------------------------------------------------- A2 ------

topic(
    id="reflexiv", level="A2", icon="🪞",
    title="Reflexive Verben",
    subtitle="levantarse, llamarse, ducharse …",
    html=(
        p("Reflexive Verben erkennst du am <b>-se</b> im Infinitiv. Das Pronomen passt sich der Person an.")
        + conj([("levantarse (aufstehen)", [hl("me") + " levanto", hl("te") + " levantas",
                                            hl("se") + " levanta", hl("nos") + " levantamos",
                                            hl("os") + " levantáis", hl("se") + " levantan"])])
        + h2("Wo steht das Pronomen?")
        + ul(["<b>vor</b> dem konjugierten Verb: <i>Me ducho.</i>",
              "<b>angehängt</b> an Infinitiv oder Gerundium: <i>Voy a duchar<b>me</b>. Estoy duchándo<b>me</b>.</i>",
              "Bei Infinitiv/Gerundium geht auch davor: <i><b>Me</b> voy a duchar.</i>"])
        + h2("Spanisch reflexiv – Deutsch nicht (und umgekehrt)")
        + examples([("llamarse", "heißen"), ("quedarse", "bleiben"), ("irse", "weggehen"),
                    ("dormirse", "einschlafen"), ("acordarse de", "sich erinnern an"),
                    ("alegrarse de", "sich freuen über")])
        + box("de", "Deutsch vs. Spanisch",
              "Bei Körperteilen benutzt das Spanische <b>kein Possessivpronomen</b>: "
              "<i>Ich wasche mir die Hände</i> → <b>Me lavo las manos</b> (nicht <s>mis manos</s>).")
    ),
    exercises=[
        gap("Yo ___ levanto a las siete.", "me", "yo → <b>me</b>."),
        gap("¿Cómo ___ llamas?", "te", "tú → <b>te</b>: ¿Cómo te llamas?"),
        gap("Nosotros ___ duchamos por la mañana.", "nos", "nosotros → <b>nos</b>."),
        mc("Ich wasche mir die Hände.",
           ["Me lavo las manos.", "Me lavo mis manos.", "Lavo mis manos."], "Me lavo las manos.",
           "Bei Körperteilen: Reflexivpronomen + <b>bestimmter Artikel</b>, kein Possessiv."),
        mc("Ellos ___ acuestan tarde.", ["se", "les", "los"], "se", "ellos → <b>se</b>."),
        gap("Mañana voy a ___ temprano. (levantarse, yo)", "levantarme",
            "Am Infinitiv wird das Pronomen angehängt: <b>levantarme</b>."),
        gap("Mi hermana ___ muy rápido. (vestirse)", "se viste",
            "<i>vestirse</i> hat e→i: <b>se viste</b>."),
        mc("Ich erinnere mich an dich.",
           ["Me acuerdo de ti.", "Me recuerdo de ti.", "Acuerdo de ti."], "Me acuerdo de ti.",
           "<b>acordarse de</b> = sich erinnern an (o→ue). Alternativ ohne -se: <i>Te recuerdo.</i>"),
        mc("Ich schlafe ein.", ["Me duermo.", "Duermo.", "Me dormo."], "Me duermo.",
           "<b>dormirse</b> = einschlafen; <i>dormir</i> = schlafen."),
    ],
)

topic(
    id="objekt", level="A2", icon="🎯",
    title="Objektpronomen",
    subtitle="lo, la, le, se lo – wer bekommt was?",
    html=(
        table(["Person", "direkt (wen/was?)", "indirekt (wem?)"], [
            ["yo", "me", "me"], ["tú", "te", "te"],
            ["él / ella / usted", hl("lo") + " / " + hl("la"), hl("le")],
            ["nosotros", "nos", "nos"], ["vosotros", "os", "os"],
            ["ellos / ellas / ustedes", hl("los") + " / " + hl("las"), hl("les")],
        ])
        + examples([("¿Ves a María? – Sí, " + hl("la") + " veo.", "Siehst du Maria? – Ja, ich sehe sie."),
                    ("Escribo a Juan. → " + hl("Le") + " escribo.", "Ich schreibe ihm.")])
        + h2("Stellung")
        + ul(["<b>vor</b> dem konjugierten Verb: <i>Lo tengo.</i>",
              "<b>angehängt</b> an Infinitiv, Gerundium und bejahten Imperativ: "
              "<i>Voy a comprar<b>lo</b>. ¡Cómpra<b>lo</b>!</i>"])
        + h2("Zwei Pronomen zusammen")
        + p("Reihenfolge: <b>indirekt vor direkt</b>. Und: <b>le/les + lo/la/los/las → se</b>.")
        + examples([("Te " + hl("lo") + " doy.", "Ich gebe es dir."),
                    (hl("Se lo") + " doy. (le + lo)", "Ich gebe es ihm/ihr/Ihnen."),
                    ("¡Dá" + hl("melo") + "!", "Gib es mir!")])
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen steht das Pronomen hinter dem Verb (<i>Ich sehe <b>sie</b></i>), "
              "im Spanischen davor: <b>La</b> veo. Ein typischer Anfängerfehler ist <s>Veo la</s>.")
        + box("tip", "Gut zu wissen",
              "In Spanien hört man oft <i>le</i> statt <i>lo</i> für männliche Personen "
              "(<i>Le veo</i> = Ich sehe ihn). Das nennt man <b>leísmo</b> und ist dort akzeptiert.")
    ),
    exercises=[
        mc("¿Ves a María? – Sí, ___ veo.", ["la", "le", "lo"], "la",
           "Direktes Objekt, weiblich → <b>la</b>."),
        mc("¿Tienes el libro? – Sí, ___ tengo.", ["lo", "la", "le"], "lo",
           "Direktes Objekt, männlich (<i>el libro</i>) → <b>lo</b>."),
        mc("Escribo a mis padres. → ___ escribo.", ["Les", "Los", "Las"], "Les",
           "<i>escribir a alguien</i> = jemandem schreiben → indirekt, Plural → <b>les</b>."),
        mc("Ich gebe es ihm.", ["Se lo doy.", "Le lo doy.", "Lo le doy."], "Se lo doy.",
           "<b>le + lo → se lo</b>. Indirekt vor direkt."),
        gap("¿Compras las manzanas? – Sí, ___ compro.", "las",
            "Direkt, weiblich Plural → <b>las</b>."),
        mc("Voy a llamar a Juan. → Voy a ___.", ["llamarlo", "lo llamar", "llamar le"], "llamarlo",
           "Am Infinitiv wird das Pronomen angehängt: <b>llamarlo</b> (oder: <i>Lo voy a llamar</i>)."),
        mc("¿Me das el bolígrafo? – Sí, ___ doy.", ["te lo", "se lo", "lo te"], "te lo",
           "Ich gebe ihn <b>dir</b>: indirekt (<i>te</i>) vor direkt (<i>lo</i>)."),
        gap("Digo la verdad a Ana. → ___ digo la verdad.", "le",
            "a Ana = ihr (indirekt) → <b>le</b>."),
        mc("Gib es mir! (das Buch)", ["¡Dámelo!", "¡Me lo da!", "¡Dame lo!"], "¡Dámelo!",
           "Beim bejahten Imperativ werden die Pronomen angehängt und zusammengeschrieben: <b>dámelo</b>."),
    ],
)

topic(
    id="perfecto", level="A2", icon="✅",
    title="Pretérito perfecto",
    subtitle="he hablado – was du heute schon gemacht hast",
    html=(
        p("Das Perfekt wird mit <b>haber</b> + <b>Partizip</b> gebildet.")
        + conj([("haber", ["he", "has", "ha", "hemos", "habéis", "han"])])
        + table(["Verbgruppe", "Partizip", "Beispiel"], [
            ["-ar", "-ado", "habl|ado"],
            ["-er / -ir", "-ido", "com|ido, viv|ido"],
        ])
        + h2("Unregelmäßige Partizipien")
        + table(["Infinitiv", "Partizip", "Infinitiv", "Partizip"], [
            ["hacer", "hecho", "escribir", "escrito"],
            ["decir", "dicho", "abrir", "abierto"],
            ["ver", "visto", "romper", "roto"],
            ["poner", "puesto", "morir", "muerto"],
            ["volver", "vuelto", "descubrir", "descubierto"],
        ])
        + h2("Wann benutzt man es?")
        + p("In Spanien für Handlungen in einem Zeitraum, der <b>noch nicht abgeschlossen</b> ist, "
            "oder ohne konkreten Zeitpunkt:")
        + examples([("Hoy " + hl("he trabajado") + " mucho.", "Heute habe ich viel gearbeitet."),
                    ("Esta semana " + hl("hemos ido") + " al cine.", "Diese Woche waren wir im Kino."),
                    ("¿" + hl("Has estado") + " alguna vez en México?", "Warst du schon mal in Mexiko?"),
                    ("Todavía no " + hl("he comido") + ".", "Ich habe noch nicht gegessen.")])
        + p("Signalwörter: <i>hoy, esta mañana, esta semana, este año, ya, todavía no, alguna vez, nunca</i>")
        + box("de", "Deutsch vs. Spanisch",
              "Im Spanischen gibt es <b>nur haber</b> – kein „sein“ wie bei <i>ich <b>bin</b> gegangen</i> "
              "→ <b>he</b> ido. Das Partizip ist unveränderlich und wird nie von <i>haber</i> getrennt.")
        + box("tip", "Lateinamerika",
              "In weiten Teilen Lateinamerikas benutzt man stattdessen oft das <i>Indefinido</i>: "
              "<i>Hoy trabajé mucho.</i>")
    ),
    exercises=[
        gap("Hoy ___ mucho. (yo, trabajar)", "he trabajado", "haber + Partizip: <b>he trabajado</b>."),
        gap("¿___ la película? (tú, ver)", "has visto", "Partizip von <i>ver</i> ist unregelmäßig: <b>visto</b>."),
        mc("Ich bin heute nach Madrid gefahren.",
           ["Hoy he ido a Madrid.", "Hoy soy ido a Madrid.", "Hoy estoy ido a Madrid."],
           "Hoy he ido a Madrid.", "Im Spanischen immer <b>haber</b>, nie <i>ser/estar</i>."),
        gap("Nosotros ya ___ los deberes. (hacer)", "hemos hecho",
            "Partizip von <i>hacer</i>: <b>hecho</b>."),
        gap("Ella ha ___ una carta. (escribir)", "escrito",
            "Partizip von <i>escribir</i>: <b>escrito</b>."),
        mc("¿Alguna vez ___ en México?", ["has estado", "estás", "eres estado"], "has estado",
           "<i>alguna vez</i> (jemals) → Perfekt: <b>has estado</b>."),
        gap("Todavía no ___. (ellos, volver)", "han vuelto",
            "Partizip von <i>volver</i>: <b>vuelto</b>."),
        mc("Wer hat die Tür geöffnet?",
           ["¿Quién ha abierto la puerta?", "¿Quién ha abrido la puerta?", "¿Quién es abierto la puerta?"],
           "¿Quién ha abierto la puerta?", "Partizip von <i>abrir</i>: <b>abierto</b>."),
        gap("Esta semana ___ en casa. (vosotros, comer)", "habéis comido",
            "vosotros → <b>habéis</b> + comido."),
    ],
)

topic(
    id="futuro", level="A2", icon="🚀",
    title="Zukunft: ir a & Futuro",
    subtitle="voy a viajar · viajaré",
    html=(
        h2("1. ir a + Infinitiv")
        + p("Für <b>Pläne</b> und das, was gleich passiert – sehr häufig in der gesprochenen Sprache.")
        + examples([("Mañana " + hl("voy a") + " visitar a mi abuela.", "Morgen besuche ich meine Oma."),
                    ("Mira las nubes, " + hl("va a") + " llover.", "Schau die Wolken an, gleich regnet es.")])
        + h2("2. Futuro simple")
        + p("Endungen direkt an den <b>Infinitiv</b> – für alle drei Gruppen gleich!")
        + conj([("hablar", ["hablar|é", "hablar|ás", "hablar|á", "hablar|emos", "hablar|éis", "hablar|án"]),
                ("vivir", ["vivir|é", "vivir|ás", "vivir|á", "vivir|emos", "vivir|éis", "vivir|án"])])
        + h2("Unregelmäßige Stämme")
        + table(["Infinitiv", "Stamm", "Infinitiv", "Stamm"], [
            ["tener", "tendr|é", "hacer", "har|é"],
            ["poder", "podr|é", "decir", "dir|é"],
            ["salir", "saldr|é", "saber", "sabr|é"],
            ["venir", "vendr|é", "querer", "querr|é"],
            ["poner", "pondr|é", "haber", "habr|á"],
        ])
        + p("Das Futuro steht für <b>Vorhersagen, Versprechen</b> und <b>Vermutungen</b>:")
        + examples([("Te " + hl("llamaré") + ".", "Ich werde dich anrufen. (Versprechen)"),
                    ("¿Dónde está Juan? – " + hl("Estará") + " en casa.", "Er wird wohl zu Hause sein.")])
        + box("de", "Deutsch vs. Spanisch",
              "Die Vermutung funktioniert genau wie im Deutschen mit „wird wohl“: "
              "<i>Serán las diez</i> – Es wird wohl zehn Uhr sein.")
    ),
    exercises=[
        gap("Mañana ___ visitar a mi abuela. (yo, ir a)", "voy a", "ir a + Infinitiv: <b>voy a</b> visitar."),
        gap("El año que viene ___ a Perú. (nosotros, viajar – Futuro)", "viajaremos",
            "Infinitiv + <b>-emos</b>: viajaremos."),
        gap("Mañana ___ más tiempo. (yo, tener – Futuro)", "tendré", "unregelmäßiger Stamm <b>tendr-</b>: tendré."),
        gap("¿Qué ___ el sábado? (tú, hacer – Futuro)", "harás", "unregelmäßiger Stamm <b>har-</b>: harás."),
        mc("¿Dónde está Juan? – No sé, ___ en casa.", ["estará", "está a", "va estar"], "estará",
           "Vermutung → Futuro: <b>estará</b> (er wird wohl … sein)."),
        mc("Mira las nubes, ___ llover.", ["va a", "va", "vas a"], "va a",
           "Etwas passiert gleich → <b>ir a</b> + Infinitiv: va a llover."),
        gap("Ellos ___ la verdad. (decir – Futuro)", "dirán", "unregelmäßiger Stamm <b>dir-</b>: dirán."),
        gap("Vosotros ___ venir también. (poder – Futuro)", "podréis", "Stamm <b>podr-</b> + éis: podréis."),
        mc("Ich werde dich anrufen. (Versprechen)", ["Te llamaré.", "Te llamará.", "Te llamo será."],
           "Te llamaré.", "yo im Futuro: Infinitiv + <b>-é</b>."),
    ],
)

topic(
    id="indefinido", level="A2", icon="📅",
    title="Pretérito indefinido",
    subtitle="ayer hablé – abgeschlossene Vergangenheit",
    html=(
        p("Das Indefinido beschreibt <b>abgeschlossene Handlungen</b> in einem <b>abgeschlossenen Zeitraum</b>.")
        + conj([
            ("hablar", ["habl|é", "habl|aste", "habl|ó", "habl|amos", "habl|asteis", "habl|aron"]),
            ("comer", ["com|í", "com|iste", "com|ió", "com|imos", "com|isteis", "com|ieron"]),
            ("vivir", ["viv|í", "viv|iste", "viv|ió", "viv|imos", "viv|isteis", "viv|ieron"]),
        ])
        + box("warn", "Achtung Akzent!",
              "<i>hablo</i> = ich spreche &nbsp;·&nbsp; <i>habló</i> = er/sie sprach. "
              "Der Akzent verändert die Bedeutung!")
        + h2("Wichtige unregelmäßige Verben")
        + conj([
            ("ser / ir", ["fui", "fuiste", "fue", "fuimos", "fuisteis", "fueron"]),
            ("tener", ["tuve", "tuviste", "tuvo", "tuvimos", "tuvisteis", "tuvieron"]),
            ("estar", ["estuve", "estuviste", "estuvo", "estuvimos", "estuvisteis", "estuvieron"]),
            ("hacer", ["hice", "hiciste", "hizo", "hicimos", "hicisteis", "hicieron"]),
        ])
        + p("Ebenso: poder → <i>pude</i>, poner → <i>puse</i>, venir → <i>vine</i>, querer → <i>quise</i>, "
            "decir → <i>dije</i>, dar → <i>di</i>. Diese Formen haben <b>keine Akzente</b>.")
        + h2("Schreibänderungen & Stammwechsel")
        + ul(["yo-Form: llegar → <b>llegué</b>, buscar → <b>busqué</b>, empezar → <b>empecé</b>",
              "-ir-Verben mit Stammwechsel ändern sich in der 3. Person: pedir → <b>pidió, pidieron</b>; "
              "dormir → <b>durmió</b>; morir → <b>murió</b>"])
        + p("Signalwörter: <i>ayer, anoche, el año pasado, la semana pasada, en 2010, hace dos días</i>")
        + box("de", "Deutsch vs. Spanisch",
              "Im Deutschen sagt man im Alltag „Ich <b>habe</b> gestern … gegessen“ (Perfekt). "
              "Im Spanischen steht bei <i>ayer</i> aber das Indefinido: <b>Ayer comí</b> paella.")
    ),
    exercises=[
        gap("Ayer ___ con mi jefe. (yo, hablar)", "hablé", "yo bei -ar: <b>-é</b> → hablé."),
        gap("El año pasado ___ a Chile. (nosotros, viajar)", "viajamos",
            "nosotros im Indefinido: <b>viajamos</b> (wie im Präsens!)."),
        gap("¿Qué ___ ayer? (tú, comer)", "comiste", "tú bei -er: <b>-iste</b> → comiste."),
        gap("Ella ___ un libro en 2015. (escribir)", "escribió", "3. Person bei -ir: <b>-ió</b>."),
        gap("Ayer ___ al cine. (yo, ir)", "fui", "<i>ir</i> und <i>ser</i> haben dieselbe Form: <b>fui</b>."),
        gap("¿Dónde ___ anoche? (tú, estar)", "estuviste", "unregelmäßig: <b>estuviste</b>."),
        gap("Él no ___ nada. (hacer)", "hizo", "3. Person von <i>hacer</i>: <b>hizo</b> (mit z)."),
        gap("Ayer ___ tarde al trabajo. (yo, llegar)", "llegué",
            "Damit der Laut gleich bleibt: <b>g → gu</b> vor é → llegué."),
        gap("Ellos ___ mucha suerte. (tener)", "tuvieron", "unregelmäßig: <b>tuvieron</b>."),
        mc("Mi abuelo ___ en 1990.", ["murió", "morió", "muere"], "murió",
           "<i>morir</i> hat in der 3. Person den Stammwechsel o→u: <b>murió</b>."),
    ],
)

topic(
    id="imperfecto", level="A2", icon="🕰️",
    title="Pretérito imperfecto",
    subtitle="Früher war alles … – Gewohnheiten & Beschreibungen",
    html=(
        p("Das Imperfecto beschreibt die Vergangenheit als <b>Hintergrund</b>: wie etwas war und was man "
          "früher <b>regelmäßig</b> getan hat.")
        + conj([
            ("hablar", ["habl|aba", "habl|abas", "habl|aba", "habl|ábamos", "habl|abais", "habl|aban"]),
            ("comer / vivir", ["com|ía", "com|ías", "com|ía", "com|íamos", "com|íais", "com|ían"]),
        ])
        + h2("Nur drei unregelmäßige Verben!")
        + conj([
            ("ser", ["era", "eras", "era", "éramos", "erais", "eran"]),
            ("ir", ["iba", "ibas", "iba", "íbamos", "ibais", "iban"]),
            ("ver", ["veía", "veías", "veía", "veíamos", "veíais", "veían"]),
        ])
        + h2("Wann benutzt man es?")
        + ul(["<b>Gewohnheiten</b>: <i>De niño jugaba al fútbol cada día.</i>",
              "<b>Beschreibungen</b> (Wetter, Uhrzeit, Alter, Aussehen): <i>Hacía sol. Eran las ocho. Tenía diez años.</i>",
              "<b>Laufende Handlungen</b>: <i>Mientras cocinaba, escuchaba música.</i>"])
        + p("Signalwörter: <i>antes, de niño, siempre, cada día, normalmente, a menudo, mientras</i>")
        + box("de", "Deutsch vs. Spanisch",
              "Denk an „<b>früher</b> habe ich immer …“ oder „<b>pflegte</b> zu …“ – das ist fast immer Imperfecto: "
              "<i>Antes fumaba</i> = Früher habe ich geraucht.")
    ),
    exercises=[
        gap("De niño ___ en el parque. (yo, jugar)", "jugaba", "Gewohnheit früher → <b>jugaba</b>."),
        gap("Antes nosotros ___ en Hamburgo. (vivir)", "vivíamos", "-ir, nosotros: <b>vivíamos</b> (mit Akzent)."),
        gap("Mi abuela ___ muy simpática. (ser)", "era", "<i>ser</i> ist unregelmäßig: <b>era</b>."),
        gap("Cada verano ___ a la playa. (ellos, ir)", "iban", "<i>ir</i> ist unregelmäßig: <b>iban</b>."),
        gap("Aquel día ___ mucho calor. (hacer)", "hacía", "Wetterbeschreibung → <b>hacía</b>."),
        gap("Cuando eras pequeño, ¿___ mucha tele? (tú, ver)", "veías", "<i>ver</i>: <b>veías</b>."),
        gap("___ las diez de la noche. (ser)", "eran", "Uhrzeit in der Vergangenheit → <b>eran</b>."),
        mc("Früher habe ich geraucht.", ["Antes fumaba.", "Antes fumé.", "Antes he fumado."], "Antes fumaba.",
           "Gewohnheit in der Vergangenheit → Imperfecto: <b>fumaba</b>."),
        gap("Vosotros ___ mucho chocolate. (comer)", "comíais", "-er, vosotros: <b>comíais</b>."),
    ],
)

# ---------------------------------------------------------------- B1 ------

topic(
    id="indef_imperf", level="B1", icon="🎭",
    title="Indefinido vs. Imperfecto",
    subtitle="Bühnenbild oder Handlung?",
    html=(
        p("Das Deutsche hat für beides das Präteritum („ich las“). Im Spanischen musst du dich entscheiden.")
        + box("memo", "Das Theater-Bild",
              "<b>Imperfecto</b> = das <b>Bühnenbild</b>: Wie war die Situation? Was lief gerade?<br>"
              "<b>Indefinido</b> = die <b>Handlung</b>: Was ist passiert? Was hat die Geschichte vorangebracht?")
        + table(["Imperfecto", "Indefinido"], [
            ["Beschreibung, Hintergrund", "einzelnes, abgeschlossenes Ereignis"],
            ["Gewohnheit (immer, jeden Tag)", "bestimmte Anzahl / Dauer (tres veces, dos horas)"],
            ["laufende Handlung (mientras)", "neue Handlung, die dazwischenkommt (de repente)"],
            ["<i>Hacía sol y paseaba …</i>", "<i>… cuando vi a Marta.</i>"],
        ])
        + examples([(hl("Leía") + " un libro cuando " + hl("sonó") + " el teléfono.",
                     "Ich las ein Buch, als das Telefon klingelte."),
                    ("Todos los días " + hl("iba") + " a la playa.", "Jeden Tag ging ich an den Strand."),
                    ("Ayer " + hl("fui") + " a la playa.", "Gestern ging ich an den Strand.")])
        + h2("Verben mit Bedeutungswechsel")
        + table(["Verb", "Imperfecto", "Indefinido"], [
            ["conocer", "conocía = kannte", "conocí = lernte kennen"],
            ["saber", "sabía = wusste", "supe = erfuhr"],
            ["querer", "quería = wollte", "quise = versuchte · <i>no quise</i> = weigerte mich"],
            ["poder", "podía = konnte (grundsätzlich)", "pude = schaffte es"],
        ])
    ),
    exercises=[
        mc("Cuando ___ niño, vivía en Colonia.", ["era", "fui"], "era", "Beschreibung/Hintergrund → <b>era</b>."),
        mc("Ayer ___ a Marta en el supermercado.", ["veía", "vi"], "vi", "Einmaliges Ereignis (ayer) → <b>vi</b>."),
        mc("Mientras yo ___, sonó el teléfono.", ["cocinaba", "cociné"], "cocinaba",
           "Laufende Handlung (<i>mientras</i>) → <b>cocinaba</b>."),
        mc("Estaba en la ducha cuando ___ el timbre.", ["sonaba", "sonó"], "sonó",
           "Neue Handlung, die dazwischenkommt → <b>sonó</b>."),
        mc("Ayer ___ a mi novia en una fiesta. (lernte kennen)", ["conocí", "conocía"], "conocí",
           "<b>conocí</b> = ich lernte kennen; <i>conocía</i> = ich kannte."),
        mc("Todos los días ___ en bici al trabajo.", ["fui", "iba"], "iba", "Gewohnheit → <b>iba</b>."),
        mc("El sábado pasado ___ al fútbol tres horas.", ["jugamos", "jugábamos"], "jugamos",
           "Abgeschlossen, mit Dauer (tres horas) → <b>jugamos</b>."),
        mc("___ mucho frío y nevaba.", ["Hizo", "Hacía"], "Hacía", "Wetterbeschreibung → <b>hacía</b>."),
        mc("De repente ___ a llover.", ["empezó", "empezaba"], "empezó",
           "<i>de repente</i> (plötzlich) → neues Ereignis → <b>empezó</b>."),
        mc("Yo no ___ que tenías hermanos. (wusste)", ["sabía", "supe"], "sabía",
           "<b>sabía</b> = wusste; <i>supe</i> = erfuhr."),
    ],
)

topic(
    id="por_para", level="B1", icon="🧭",
    title="Por oder para?",
    subtitle="Zwei kleine Wörter, viele Bedeutungen",
    html=(
        p("Beide werden oft mit <i>für</i> übersetzt – aber die Logik ist verschieden.")
        + box("memo", "Grundidee",
              "<b>para</b> → zeigt nach <b>vorne</b>, auf ein <b>Ziel</b> (wofür? wohin? für wen? bis wann?)<br>"
              "<b>por</b> → zeigt nach <b>hinten</b>, auf den <b>Grund</b> oder den <b>Weg</b> (warum? wodurch? wo entlang?)")
        + h2("para")
        + table(["Bedeutung", "Beispiel"], [
            ["Zweck – um zu", "Estudio " + hl("para") + " trabajar en México."],
            ["Empfänger – für jemanden", "Este regalo es " + hl("para") + " ti."],
            ["Richtung / Ziel", "El tren sale " + hl("para") + " Sevilla."],
            ["Frist – bis", "Lo necesito " + hl("para") + " el lunes."],
            ["Meinung", hl("Para") + " mí, es la mejor película."],
        ])
        + h2("por")
        + table(["Bedeutung", "Beispiel"], [
            ["Grund – wegen", "No salimos " + hl("por") + " la lluvia."],
            ["Dank", "Gracias " + hl("por") + " tu ayuda."],
            ["Weg – durch, entlang", "Paseamos " + hl("por") + " el parque."],
            ["Preis / Tausch", "Lo compré " + hl("por") + " 15 euros."],
            ["Mittel", "Hablamos " + hl("por") + " teléfono."],
            ["Häufigkeit – pro", "Tres veces " + hl("por") + " semana."],
            ["Tageszeit", hl("por") + " la mañana, " + hl("por") + " la noche"],
            ["Urheber im Passiv", "Escrito " + hl("por") + " Cervantes."],
        ])
    ),
    exercises=[
        mc("Este regalo es ___ ti.", ["por", "para"], "para", "Empfänger → <b>para</b>."),
        mc("Gracias ___ tu ayuda.", ["por", "para"], "por", "Dank → immer <b>gracias por</b>."),
        mc("Estudio español ___ trabajar en México.", ["por", "para"], "para", "Zweck (um zu) → <b>para</b>."),
        mc("Paseamos ___ el parque.", ["por", "para"], "por", "Durch/entlang → <b>por</b>."),
        mc("Compré el libro ___ 15 euros.", ["por", "para"], "por", "Preis → <b>por</b>."),
        mc("Necesito el informe ___ el viernes.", ["por", "para"], "para", "Frist → <b>para</b>."),
        mc("Hablamos ___ teléfono.", ["por", "para"], "por", "Mittel → <b>por</b>."),
        mc("Voy al gimnasio tres veces ___ semana.", ["por", "para"], "por", "Häufigkeit (pro) → <b>por</b>."),
        mc("El tren sale ___ Sevilla.", ["por", "para"], "para", "Ziel/Richtung → <b>para</b>."),
        mc("No salimos ___ la lluvia.", ["por", "para"], "por", "Grund (wegen) → <b>por</b>."),
        mc("___ mí, es la mejor película.", ["Por", "Para"], "Para", "Meinung → <b>para mí</b>."),
    ],
)

topic(
    id="imperativ", level="B1", icon="📣",
    title="Imperativ",
    subtitle="¡Habla! ¡No hables! – Aufforderungen",
    html=(
        h2("Bejahter Imperativ")
        + table(["Person", "hablar", "comer", "escribir"], [
            ["tú", "habl|a", "com|e", "escrib|e"],
            ["usted", "habl|e", "com|a", "escrib|a"],
            ["vosotros", "habl|ad", "com|ed", "escrib|id"],
            ["ustedes", "habl|en", "com|an", "escrib|an"],
        ])
        + box("memo", "Merkhilfe",
              "<b>tú</b> = 3. Person Präsens (<i>él habla → ¡habla!</i>)<br>"
              "<b>vosotros</b> = Infinitiv, -r wird zu <b>-d</b> (<i>hablar → ¡hablad!</i>)<br>"
              "<b>usted/ustedes</b> = „Vokaltausch“ (Subjuntivo): -ar → -e, -er/-ir → -a")
        + h2("Unregelmäßig bei tú")
        + table(["Infinitiv", "tú", "Infinitiv", "tú"], [
            ["tener", "ten", "hacer", "haz"],
            ["venir", "ven", "decir", "di"],
            ["poner", "pon", "ir", "ve"],
            ["salir", "sal", "ser", "sé"],
        ])
        + h2("Verneinter Imperativ")
        + p("<b>no + Subjuntivo</b> für alle Personen:")
        + table(["Person", "hablar", "comer"], [
            ["tú", "no habl|es", "no com|as"],
            ["usted", "no habl|e", "no com|a"],
            ["vosotros", "no habl|éis", "no com|áis"],
            ["ustedes", "no habl|en", "no com|an"],
        ])
        + h2("Pronomen")
        + p("Bejaht: <b>angehängt</b> (oft mit Akzent) · verneint: <b>davor</b>.")
        + examples([("¡Siénta" + hl("te") + "!", "Setz dich!"),
                    ("¡Díme" + hl("lo") + "!", "Sag es mir!"),
                    ("¡No " + hl("me lo") + " digas!", "Sag es mir nicht!")])
    ),
    exercises=[
        gap("¡___ más despacio, por favor! (hablar, tú)", "habla", "tú-Imperativ = 3. Person Präsens: <b>habla</b>."),
        gap("¡___ aquí! (venir, tú)", "ven", "unregelmäßig: <b>ven</b>."),
        gap("¡___ los deberes! (hacer, tú)", "haz", "unregelmäßig: <b>haz</b>."),
        gap("¡No ___ tan alto! (hablar, tú)", "hables", "verneint → Subjuntivo: <b>no hables</b>."),
        gap("¡___ usted, por favor! (pasar)", "pase", "usted → Vokaltausch: <b>pase</b>."),
        mc("Setz dich! (tú)", ["¡Siéntate!", "¡Siéntete!", "¡Te sienta!"], "¡Siéntate!",
           "<i>sentarse</i>: siénta + te → <b>siéntate</b>."),
        mc("Sag es mir nicht!", ["¡No me lo digas!", "¡No dímelo!", "¡No me lo dices!"], "¡No me lo digas!",
           "Verneint: Pronomen <b>vor</b> das Verb, Verb im Subjuntivo."),
        gap("¡___ la verdura! (comer, vosotros)", "comed", "vosotros: -r → <b>-d</b>: comed."),
        gap("¡___ cuidado! (tener, tú)", "ten", "unregelmäßig: <b>ten</b>."),
        gap("¡No ___ tanto! (comer, vosotros)", "comáis", "verneint, vosotros → <b>no comáis</b>."),
    ],
)

topic(
    id="subjuntivo", level="B1", icon="🌈",
    title="Subjuntivo presente",
    subtitle="Wünsche, Gefühle, Zweifel: quiero que vengas",
    html=(
        p("Der Subjuntivo ist ein <b>Modus</b>: Er drückt keine Fakten aus, sondern Wünsche, Gefühle, "
          "Bewertungen und Zweifel.")
        + h2("Bildung: der Vokaltausch")
        + p("yo-Form Präsens nehmen, <b>-o</b> streichen, „falschen“ Vokal anhängen: "
            "<b>-ar → -e</b>, <b>-er/-ir → -a</b>.")
        + conj([
            ("hablar", ["habl|e", "habl|es", "habl|e", "habl|emos", "habl|éis", "habl|en"]),
            ("comer", ["com|a", "com|as", "com|a", "com|amos", "com|áis", "com|an"]),
            ("tener (tengo)", ["teng|a", "teng|as", "teng|a", "teng|amos", "teng|áis", "teng|an"]),
        ])
        + p("Ganz unregelmäßig: ser → <b>sea</b>, ir → <b>vaya</b>, estar → <b>esté</b>, "
            "saber → <b>sepa</b>, haber → <b>haya</b>, dar → <b>dé</b>")
        + h2("Wann? – Auslöser")
        + table(["Auslöser", "Beispiel"], [
            ["Wunsch: querer que, esperar que", "Quiero que " + hl("vengas") + "."],
            ["Gefühl: me alegra que, me molesta que", "Me alegra que " + hl("estés") + " aquí."],
            ["Bewertung: es importante/necesario que", "Es importante que " + hl("estudies") + "."],
            ["Zweifel: no creo que, dudo que", "No creo que " + hl("tenga") + " razón."],
            ["ojalá (hoffentlich)", "Ojalá " + hl("haga") + " sol."],
            ["Zweck: para que", "Te lo explico para que lo " + hl("entiendas") + "."],
            ["cuando + Zukunft", "Cuando " + hl("llegues") + ", llámame."],
        ])
        + box("warn", "Wichtig: Subjektwechsel",
              "Gleiches Subjekt → Infinitiv: <i>Quiero <b>ir</b>.</i> (Ich will gehen.)<br>"
              "Anderes Subjekt → <b>que</b> + Subjuntivo: <i>Quiero que <b>vayas</b>.</i> (Ich will, dass du gehst.)")
        + box("de", "Deutsch vs. Spanisch",
              "<i>creo que</i> (ich glaube) steht mit Indikativ: <i>Creo que <b>tiene</b> razón.</i> "
              "Erst die Verneinung bringt Zweifel – und damit Subjuntivo: <i>No creo que <b>tenga</b> razón.</i>")
    ),
    exercises=[
        gap("Quiero que tú ___ a mi fiesta. (venir)", "vengas", "Wunsch + anderes Subjekt → <b>vengas</b> (von vengo)."),
        gap("Espero que mañana ___ buen tiempo. (hacer)", "haga", "esperar que + Subjuntivo → <b>haga</b> (von hago)."),
        mc("Es importante que ___ mucho.", ["estudies", "estudias"], "estudies",
           "Bewertung (es importante que) → Subjuntivo: <b>estudies</b>."),
        mc("Creo que ella ___ razón.", ["tiene", "tenga"], "tiene",
           "<i>creo que</i> drückt Überzeugung aus → Indikativ: <b>tiene</b>."),
        mc("No creo que ella ___ razón.", ["tiene", "tenga"], "tenga",
           "Verneinter Glaube = Zweifel → Subjuntivo: <b>tenga</b>."),
        gap("¡Ojalá ___ verdad! (ser)", "sea", "Nach <i>ojalá</i> immer Subjuntivo; <i>ser</i> → <b>sea</b>."),
        mc("Ich will ins Kino gehen.", ["Quiero ir al cine.", "Quiero que vaya al cine."], "Quiero ir al cine.",
           "Gleiches Subjekt (ich will – ich gehe) → Infinitiv."),
        gap("Cuando ___ a casa, llámame. (llegar, tú)", "llegues",
            "<i>cuando</i> + Zukunft → Subjuntivo: <b>llegues</b> (g → gu vor e)."),
        gap("Te lo explico para que lo ___. (entender, tú)", "entiendas",
            "<i>para que</i> → Subjuntivo: <b>entiendas</b> (von entiendo)."),
        mc("Me alegra que ___ aquí.", ["estás", "estés"], "estés",
           "Gefühl (me alegra que) → Subjuntivo: <b>estés</b>."),
    ],
)

topic(
    id="condicional", level="B1", icon="☁️",
    title="Condicional",
    subtitle="Ich würde … – höflich, hypothetisch, ratend",
    html=(
        p("Wie das Futuro: Endungen direkt an den <b>Infinitiv</b> – es sind dieselben Endungen wie beim "
          "Imperfecto von -er/-ir-Verben.")
        + conj([("hablar", ["hablar|ía", "hablar|ías", "hablar|ía", "hablar|íamos", "hablar|íais", "hablar|ían"])])
        + p("Die unregelmäßigen Stämme sind <b>dieselben wie im Futuro</b>: tendr<b>ía</b>, podr<b>ía</b>, "
            "har<b>ía</b>, dir<b>ía</b>, saldr<b>ía</b>, vendr<b>ía</b>, querr<b>ía</b>, sabr<b>ía</b>, pondr<b>ía</b>, habr<b>ía</b>")
        + h2("Wann?")
        + table(["Funktion", "Beispiel"], [
            ["Höflichkeit", "Me " + hl("gustaría") + " un café. ¿" + hl("Podrías") + " ayudarme?"],
            ["Ratschlag", "Yo que tú, " + hl("hablaría") + " con ella. " + hl("Deberías") + " dormir más."],
            ["Hypothese", "Con más dinero, " + hl("viajaría") + " por el mundo."],
            ["Vermutung (Vergangenheit)", hl("Serían") + " las diez cuando llegó."],
        ])
        + box("de", "Deutsch vs. Spanisch",
              "Der Condicional entspricht meist dem deutschen <b>„würde“</b> bzw. Konjunktiv II: "
              "<i>Ich hätte gern …</i> → <i>Me gustaría …</i>, <i>Du solltest …</i> → <i>Deberías …</i>")
    ),
    exercises=[
        gap("Me ___ un café, por favor. (gustar)", "gustaría", "Höflichkeit: <b>me gustaría</b>."),
        gap("¿___ abrir la ventana? (poder, tú)", "podrías", "Stamm <b>podr-</b> + ías → podrías."),
        gap("Yo que tú, ___ con ella. (hablar)", "hablaría", "Ratschlag: <b>hablaría</b>."),
        gap("Nosotros ___ un viaje, pero no tenemos dinero. (hacer)", "haríamos", "Stamm <b>har-</b> + íamos."),
        gap("Ellos ___, pero están enfermos. (venir)", "vendrían", "Stamm <b>vendr-</b> + ían."),
        mc("Du solltest mehr schlafen.", ["Deberías dormir más.", "Debes a dormir más.", "Deberás dormir más."],
           "Deberías dormir más.", "Ratschlag → Condicional: <b>deberías</b>."),
        gap("¿Qué ___ vosotros en esta situación? (decir)", "diríais", "Stamm <b>dir-</b> + íais."),
        gap("Yo no ___ qué hacer. (saber)", "sabría", "Stamm <b>sabr-</b> + ía."),
    ],
)


# --------------------------------------------------------------------------
# Indizes
# --------------------------------------------------------------------------

LEVELS = [
    ("A1", "Anfänger", "#2E9E6A"),
    ("A2", "Grundlagen", "#E0A019"),
    ("B1", "Fortgeschritten", "#D9542B"),
    ("B2", "Selbstständig", "#9B3B6E"),
]
LEVEL_COLOR = {code: color for code, _, color in LEVELS}

from .content_b2 import B2_TOPICS  # noqa: E402

TOPICS.extend(B2_TOPICS)

from .content_new import NEW_TOPICS, AFTER  # noqa: E402

for _t in NEW_TOPICS:
    _pos = [t["id"] for t in TOPICS].index(AFTER[_t["id"]])
    TOPICS.insert(_pos + 1, _t)

from .translations import DE  # noqa: E402
from . import extra_a1, extra_a2, extra_b1  # noqa: E402

from .more import MORE  # noqa: E402

for _extra in (extra_a1.EXTRA, extra_a2.EXTRA, extra_b1.EXTRA, MORE):
    for _tid, _list in _extra.items():
        _t = [t for t in TOPICS if t["id"] == _tid][0]
        _seen = {e["q"] for e in _t["exercises"]}
        for _e in _list:            # neue wortgleiche Aufgaben nicht doppelt aufnehmen
            if _extra is not MORE or _e["q"] not in _seen:
                _t["exercises"].append(_e)
                _seen.add(_e["q"])

TOPIC_BY_ID = {}
EXERCISE_BY_ID = {}

LEGACY_ID = {}   # alte, positionsabhängige IDs („ser_estar-17“) → stabile IDs (für die Datenmigration)


def stable_id(topic_id, q, taken=()):
    """Dauerhafte Aufgaben-ID aus Lektion + Aufgabentext – unabhängig von der Reihenfolge."""
    import hashlib
    salt = 0
    while True:
        h = hashlib.sha1(f"{topic_id}|{q}|{salt}".encode("utf-8")).hexdigest()[:8]
        if f"{topic_id}:{h}" not in taken:
            return f"{topic_id}:{h}"
        salt += 1


for _t in TOPICS:
    TOPIC_BY_ID[_t["id"]] = _t
    for _i, _ex in enumerate(_t["exercises"]):
        _ex["id"] = stable_id(_t["id"], _ex["q"], EXERCISE_BY_ID)
        LEGACY_ID[f"{_t['id']}-{_i}"] = _ex["id"]
        _ex["topic"] = _t["id"]
        _ex["de"] = _ex.get("de") or DE.get(_ex["q"])
        EXERCISE_BY_ID[_ex["id"]] = _ex


def topics_for_level(level):
    return [t for t in TOPICS if t["level"] == level]


def next_topic(topic_id):
    ids = [t["id"] for t in TOPICS]
    i = ids.index(topic_id)
    return TOPICS[i + 1] if i + 1 < len(TOPICS) else None
