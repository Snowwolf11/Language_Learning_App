"""Zusätzliche Blitz-Sätze für Themen, die sonst zu wenige Paare hätten.

Format: (Kategorie, Satz, links, rechts, Lösung, Erklärung, Deutsch)
"""

G, S, H = "gustar", "subjuntivo", "hay_estar"
IND, SUB = "Tatsache/Gewissheit → Indikativ.", "→ Subjuntivo."

EXTRA = [
    # gusta · gustan (und Verben wie gustar)
    (G, "Me ___ el verano.", "gusta", "gustan", "gusta", "<i>el verano</i> ist Singular.", "Ich mag den Sommer."),
    (G, "Me ___ las fresas.", "gusta", "gustan", "gustan", "<i>las fresas</i> ist Plural.", "Ich mag Erdbeeren."),
    (G, "¿Te ___ bailar?", "gusta", "gustan", "gusta", "Infinitiv → Singular.", "Tanzt du gern?"),
    (G, "A Juan le ___ los videojuegos.", "gusta", "gustan", "gustan", "Plural → gustan.", "Juan mag Videospiele."),
    (G, "No nos ___ el ruido.", "gusta", "gustan", "gusta", "Singular → gusta.", "Wir mögen keinen Lärm."),
    (G, "¿Os ___ las películas de acción?", "gusta", "gustan", "gustan", "Plural → gustan.", "Mögt ihr Actionfilme?"),
    (G, "A mis padres les ___ viajar y leer.", "gusta", "gustan", "gusta",
     "Auch mehrere Infinitive → Singular.", "Meine Eltern reisen und lesen gern."),
    (G, "Me ___ mucho tus ojos.", "gusta", "gustan", "gustan", "Plural → gustan.", "Mir gefallen deine Augen sehr."),
    (G, "A ella le ___ el chocolate negro.", "gusta", "gustan", "gusta", "Singular → gusta.", "Sie mag dunkle Schokolade."),
    (G, "¿A usted le ___ los gatos?", "gusta", "gustan", "gustan", "Plural → gustan.", "Mögen Sie Katzen?"),
    (G, "No me ___ madrugar.", "gusta", "gustan", "gusta", "Infinitiv → Singular.", "Ich stehe nicht gern früh auf."),
    (G, "Nos ___ las montañas.", "gusta", "gustan", "gustan", "Plural → gustan.", "Wir mögen die Berge."),
    (G, "A los niños les ___ el helado.", "gusta", "gustan", "gusta",
     "Was gefällt? <i>el helado</i> (Singular) – nicht die Kinder!", "Die Kinder mögen Eis."),
    (G, "Me ___ esta canción.", "gusta", "gustan", "gusta", "Singular → gusta.", "Mir gefällt dieses Lied."),
    (G, "¿Qué deportes te ___?", "gusta", "gustan", "gustan", "<i>deportes</i> ist Plural.", "Welche Sportarten magst du?"),
    (G, "A mi hermano le ___ los coches rápidos.", "gusta", "gustan", "gustan", "Plural → gustan.",
     "Mein Bruder mag schnelle Autos."),
    (G, "Me ___ la playa. (encantar)", "encanta", "encantan", "encanta", "Singular → encanta.", "Ich liebe den Strand."),
    (G, "Nos ___ los perros. (encantar)", "encanta", "encantan", "encantan", "Plural → encantan.", "Wir lieben Hunde."),
    (G, "Me ___ las piernas. (doler)", "duele", "duelen", "duelen", "Plural → duelen.", "Mir tun die Beine weh."),
    (G, "¿Te ___ el estómago? (doler)", "duele", "duelen", "duele", "Singular → duele.", "Tut dir der Bauch weh?"),
    (G, "Me ___ los idiomas. (interesar)", "interesa", "interesan", "interesan", "Plural → interesan.",
     "Mich interessieren Sprachen."),
    (G, "A ella le ___ la historia. (interesar)", "interesa", "interesan", "interesa", "Singular → interesa.",
     "Sie interessiert sich für Geschichte."),

    # Indikativ · Subjuntivo
    (S, "Sé que ___ razón.", "tienes", "tengas", "tienes", "<i>saber que</i> = Gewissheit " + IND,
     "Ich weiß, dass du recht hast."),
    (S, "Espero que ___ pronto.", "vienes", "vengas", "vengas", "Hoffnung (<i>esperar que</i>) " + SUB,
     "Ich hoffe, dass du bald kommst."),
    (S, "Creo que Juan ___ en casa.", "está", "esté", "está", "<i>creo que</i> bejaht → Indikativ.",
     "Ich glaube, dass Juan zu Hause ist."),
    (S, "No creo que Juan ___ en casa.", "está", "esté", "esté", "Verneinte Meinung = Zweifel " + SUB,
     "Ich glaube nicht, dass Juan zu Hause ist."),
    (S, "Es obvio que ___ cansado.", "estás", "estés", "estás", "<i>es obvio que</i> = Tatsache " + IND,
     "Es ist offensichtlich, dass du müde bist."),
    (S, "Es posible que ___ cansado.", "estás", "estés", "estés", "Möglichkeit " + SUB,
     "Es ist möglich, dass du müde bist."),
    (S, "¡Ojalá ___ sol mañana!", "hace", "haga", "haga", "Nach <i>ojalá</i> immer Subjuntivo.",
     "Hoffentlich scheint morgen die Sonne!"),
    (S, "Dice que ___ hambre.", "tiene", "tenga", "tiene", "Wiedergabe einer Aussage " + IND, "Er sagt, dass er Hunger hat."),
    (S, "Te pido que me ___.", "ayudas", "ayudes", "ayudes", "Bitte (<i>pedir que</i>) " + SUB,
     "Ich bitte dich, mir zu helfen."),
    (S, "Me parece que ___ una buena película.", "es", "sea", "es", "<i>me parece que</i> bejaht → Indikativ.",
     "Ich finde, das ist ein guter Film."),
    (S, "Dudo que ___ una buena película.", "es", "sea", "sea", "Zweifel " + SUB,
     "Ich bezweifle, dass das ein guter Film ist."),
    (S, "Siempre que ___ a Madrid, como churros.", "voy", "vaya", "voy",
     "Gewohnheit (immer wenn) → Indikativ.", "Immer wenn ich nach Madrid fahre, esse ich Churros."),
    (S, "Prefiero que ___ en tren.", "vamos", "vayamos", "vayamos", "Wunsch/Vorliebe " + SUB,
     "Mir ist lieber, dass wir mit dem Zug fahren."),
    (S, "Está claro que ___ razón.", "tienes", "tengas", "tienes", "<i>está claro que</i> = Tatsache " + IND,
     "Es ist klar, dass du recht hast."),
    (S, "Necesito que me ___ la verdad.", "dices", "digas", "digas", "Bedürfnis/Forderung " + SUB,
     "Ich muss wissen, dass du mir die Wahrheit sagst."),
    (S, "Antes de que ___, llámame.", "sales", "salgas", "salgas", "Nach <i>antes de que</i> immer Subjuntivo.",
     "Bevor du gehst, ruf mich an."),
    (S, "Cuando ___ a casa, siempre me ducho.", "llego", "llegue", "llego", "<i>cuando</i> + Gewohnheit → Indikativ.",
     "Wenn ich nach Hause komme, dusche ich immer."),
    (S, "Cuando ___ a casa, te llamaré.", "llego", "llegue", "llegue", "<i>cuando</i> + Zukunft " + SUB,
     "Wenn ich nach Hause komme, rufe ich dich an."),
    (S, "Es necesario que ___ más agua.", "bebes", "bebas", "bebas", "Notwendigkeit " + SUB,
     "Es ist nötig, dass du mehr Wasser trinkst."),
    (S, "Estoy seguro de que todo ___ bien.", "sale", "salga", "sale", "Gewissheit → Indikativ.",
     "Ich bin sicher, dass alles gut ausgeht."),
    (S, "No estoy seguro de que todo ___ bien.", "sale", "salga", "salga", "Unsicherheit " + SUB,
     "Ich bin nicht sicher, dass alles gut ausgeht."),
    (S, "Me alegra que ___ mejor.", "estás", "estés", "estés", "Gefühl " + SUB, "Es freut mich, dass es dir besser geht."),
    (S, "Veo que ___ mejor.", "estás", "estés", "estás", "Wahrnehmung (<i>ver que</i>) → Indikativ.",
     "Ich sehe, dass es dir besser geht."),
    (S, "Busco a alguien que ___ alemán.", "habla", "hable", "hable", "Gesuchte, unbekannte Person " + SUB,
     "Ich suche jemanden, der Deutsch spricht."),
    (S, "Conozco a alguien que ___ alemán.", "habla", "hable", "habla", "Bekannte, reale Person → Indikativ.",
     "Ich kenne jemanden, der Deutsch spricht."),

    # hay · estar
    (H, "¿___ un restaurante cerca?", "Hay", "Está", "Hay", "Ob es etwas gibt → hay.",
     "Gibt es ein Restaurant in der Nähe?"),
    (H, "El restaurante ___ cerca.", "hay", "está", "está", "Bestimmter Artikel → estar.", "Das Restaurant ist in der Nähe."),
    (H, "¿Dónde ___ Pedro?", "hay", "está", "está", "Eigenname → estar.", "Wo ist Pedro?"),
    (H, "No ___ nadie en casa.", "hay", "está", "hay", "<i>nadie</i> → hay.", "Niemand ist zu Hause."),
    (H, "Mi móvil ___ en el coche.", "hay", "está", "está", "Possessiv → estar.", "Mein Handy ist im Auto."),
    (H, "___ un problema con el ordenador.", "Hay", "Está", "Hay", "<i>un</i> → hay.", "Es gibt ein Problem mit dem Computer."),
    (H, "En el centro ___ muchas tiendas.", "hay", "están", "hay", "<i>muchas</i> → hay.", "Im Zentrum gibt es viele Läden."),
    (H, "Las tiendas ___ en el centro.", "hay", "están", "están", "Bestimmter Artikel → estar.", "Die Läden sind im Zentrum."),
    (H, "¿___ algo para comer?", "Hay", "Está", "Hay", "<i>algo</i> → hay.", "Gibt es etwas zu essen?"),
    (H, "La llave ___ en la puerta.", "hay", "está", "está", "Bestimmter Artikel → estar.", "Der Schlüssel steckt in der Tür."),
]


def stable_id(q):
    import hashlib
    return "blitz:" + hashlib.sha1(q.encode("utf-8")).hexdigest()[:8]


LEGACY_ID = {f"blitz-{i}": stable_id(e[1]) for i, e in enumerate(EXTRA)}


def items():
    out = []
    for i, (cat, q, left, right, ans, explain, de) in enumerate(EXTRA):
        assert ans in (left, right), q
        ex = {"id": stable_id(q), "type": "mc", "q": q, "options": [left, right], "answer": ans,
              "explain": explain, "de": de}
        out.append({"ex": ex, "cat": cat, "left": left, "right": right})
    return out
