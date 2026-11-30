"""Kleine Konjugations-Engine für den Konjugations-Sprint.

Deckt regelmäßige Verben, Stammwechsler und die wichtigsten unregelmäßigen
Verben in 7 Zeiten ab.
"""

PERSON_LABELS = [
    ["yo"],
    ["tú"],
    ["él", "ella", "usted"],
    ["nosotros", "nosotras"],
    ["vosotros", "vosotras"],
    ["ellos", "ellas", "ustedes"],
]

TENSES = [
    # key, Anzeigename, Schwierigkeit
    ("presente", "Präsens", 1),
    ("perfecto", "Perfecto", 2),
    ("imperfecto", "Imperfecto", 2),
    ("futuro", "Futuro", 2),
    ("indefinido", "Indefinido", 3),
    ("condicional", "Condicional", 3),
    ("subjuntivo", "Subjuntivo", 4),
]
TENSE_NAME = {k: n for k, n, _ in TENSES}
TENSE_LEVEL = {k: lv for k, _, lv in TENSES}

# --------------------------------------------------------------------------
# Verblisten
# --------------------------------------------------------------------------

REGULAR = {
    "hablar": "sprechen", "trabajar": "arbeiten", "estudiar": "lernen, studieren", "comprar": "kaufen",
    "escuchar": "zuhören", "bailar": "tanzen", "cantar": "singen", "viajar": "reisen", "cocinar": "kochen",
    "tomar": "nehmen, trinken", "llamar": "rufen, anrufen", "mirar": "ansehen", "ayudar": "helfen",
    "preparar": "vorbereiten", "buscar": "suchen", "llegar": "ankommen", "pagar": "bezahlen",
    "tocar": "berühren, spielen", "comer": "essen", "beber": "trinken", "aprender": "lernen",
    "comprender": "verstehen", "vender": "verkaufen", "correr": "rennen", "leer": "lesen",
    "vivir": "leben, wohnen", "escribir": "schreiben", "abrir": "öffnen", "recibir": "bekommen",
    "decidir": "entscheiden", "subir": "hinaufgehen", "compartir": "teilen",
}

STEM = {  # Verb: (Art des Stammwechsels, Bedeutung)
    "pensar": ("ie", "denken"), "empezar": ("ie", "anfangen"), "cerrar": ("ie", "schließen"),
    "querer": ("ie", "wollen, lieben"), "entender": ("ie", "verstehen"), "preferir": ("ie", "vorziehen"),
    "sentir": ("ie", "fühlen"), "poder": ("ue", "können"), "volver": ("ue", "zurückkommen"),
    "dormir": ("ue", "schlafen"), "encontrar": ("ue", "finden"), "contar": ("ue", "erzählen, zählen"),
    "jugar": ("ue", "spielen"), "pedir": ("i", "bitten, bestellen"), "repetir": ("i", "wiederholen"),
    "servir": ("i", "servieren"),
}

IRREGULAR = {
    "ser": "sein", "estar": "sein, sich befinden", "ir": "gehen, fahren", "tener": "haben",
    "venir": "kommen", "hacer": "machen", "decir": "sagen", "poner": "legen, stellen",
    "salir": "ausgehen, losgehen", "saber": "wissen", "dar": "geben", "ver": "sehen",
    "conocer": "kennen", "traer": "bringen", "conducir": "fahren (Auto)",
}

MEANING = {**REGULAR, **{k: v[1] for k, v in STEM.items()}, **IRREGULAR}


def verb_kind(v):
    if v in IRREGULAR:
        return "irregular"
    if v in STEM:
        return "stem"
    return "regular"


# --------------------------------------------------------------------------
# Unregelmäßige Tabellen
# --------------------------------------------------------------------------

PRESENT_FULL = {
    "ser": ["soy", "eres", "es", "somos", "sois", "son"],
    "estar": ["estoy", "estás", "está", "estamos", "estáis", "están"],
    "ir": ["voy", "vas", "va", "vamos", "vais", "van"],
    "dar": ["doy", "das", "da", "damos", "dais", "dan"],
    "ver": ["veo", "ves", "ve", "vemos", "veis", "ven"],
    "tener": ["tengo", "tienes", "tiene", "tenemos", "tenéis", "tienen"],
    "venir": ["vengo", "vienes", "viene", "venimos", "venís", "vienen"],
    "decir": ["digo", "dices", "dice", "decimos", "decís", "dicen"],
}
YO_PRESENT = {"hacer": "hago", "poner": "pongo", "salir": "salgo", "traer": "traigo", "conocer": "conozco",
              "conducir": "conduzco", "saber": "sé"}
# Subjuntivo wird bei diesen Verben aus der yo-Form gebildet (alle Personen)
SUBJ_FROM_YO = {"hacer", "poner", "salir", "traer", "conocer", "conducir", "tener", "venir", "decir", "ver"}

INDEF_FULL = {
    "ser": ["fui", "fuiste", "fue", "fuimos", "fuisteis", "fueron"],
    "ir": ["fui", "fuiste", "fue", "fuimos", "fuisteis", "fueron"],
    "dar": ["di", "diste", "dio", "dimos", "disteis", "dieron"],
    "ver": ["vi", "viste", "vio", "vimos", "visteis", "vieron"],
    "leer": ["leí", "leíste", "leyó", "leímos", "leísteis", "leyeron"],
}
INDEF_STRONG = {"tener": "tuv", "estar": "estuv", "poder": "pud", "poner": "pus", "venir": "vin",
                "querer": "quis", "hacer": "hic", "decir": "dij", "traer": "traj", "saber": "sup",
                "conducir": "conduj"}

IMPERF_FULL = {
    "ser": ["era", "eras", "era", "éramos", "erais", "eran"],
    "ir": ["iba", "ibas", "iba", "íbamos", "ibais", "iban"],
    "ver": ["veía", "veías", "veía", "veíamos", "veíais", "veían"],
}

FUT_STEM = {"tener": "tendr", "poder": "podr", "salir": "saldr", "venir": "vendr", "poner": "pondr",
            "hacer": "har", "decir": "dir", "saber": "sabr", "querer": "querr"}

PARTICIPLE = {"hacer": "hecho", "decir": "dicho", "ver": "visto", "poner": "puesto", "volver": "vuelto",
              "escribir": "escrito", "abrir": "abierto", "leer": "leído", "traer": "traído"}

SUBJ_FULL = {
    "ser": ["sea", "seas", "sea", "seamos", "seáis", "sean"],
    "estar": ["esté", "estés", "esté", "estemos", "estéis", "estén"],
    "ir": ["vaya", "vayas", "vaya", "vayamos", "vayáis", "vayan"],
    "saber": ["sepa", "sepas", "sepa", "sepamos", "sepáis", "sepan"],
    "dar": ["dé", "des", "dé", "demos", "deis", "den"],
}

BOOT = (0, 1, 2, 5)


# --------------------------------------------------------------------------
# Hilfsfunktionen
# --------------------------------------------------------------------------

def _split(v):
    return v[:-2], v[-2:]


def _replace_last(s, old, new):
    i = s.rfind(old)
    return s[:i] + new + s[i + len(old):] if i >= 0 else s


def _strong_change(v, stem):
    """Stammwechsel im Präsens (betonte Silbe)."""
    kind = STEM.get(v, (None,))[0]
    if kind == "ie":
        return _replace_last(stem, "e", "ie")
    if kind == "ue":
        return stem.replace("u", "ue", 1) if v == "jugar" else _replace_last(stem, "o", "ue")
    if kind == "i":
        return _replace_last(stem, "e", "i")
    return stem


def _weak_change(v, stem):
    """Schwacher Stammwechsel der -ir-Verben (e→i, o→u)."""
    if v not in STEM or not v.endswith("ir"):
        return stem
    kind = STEM[v][0]
    if kind in ("ie", "i"):
        return _replace_last(stem, "e", "i")
    return _replace_last(stem, "o", "u")


def _before_e(stem):
    """Schreibänderung, wenn auf den Stamm ein e folgt (-car, -gar, -zar)."""
    if stem.endswith("c"):
        return stem[:-1] + "qu"
    if stem.endswith("g"):
        return stem[:-1] + "gu"
    if stem.endswith("z"):
        return stem[:-1] + "c"
    return stem


# --------------------------------------------------------------------------
# Zeiten
# --------------------------------------------------------------------------

def presente(v):
    if v in PRESENT_FULL:
        return list(PRESENT_FULL[v])
    stem, end = _split(v)
    endings = {"ar": ["o", "as", "a", "amos", "áis", "an"],
               "er": ["o", "es", "e", "emos", "éis", "en"],
               "ir": ["o", "es", "e", "imos", "ís", "en"]}[end]
    forms = []
    for i, e in enumerate(endings):
        s = _strong_change(v, stem) if i in BOOT else stem
        forms.append(s + e)
    if v in YO_PRESENT:
        forms[0] = YO_PRESENT[v]
    return forms


def indefinido(v):
    if v in INDEF_FULL:
        return list(INDEF_FULL[v])
    if v in INDEF_STRONG:
        s = INDEF_STRONG[v]
        last = "eron" if s.endswith("j") else "ieron"
        forms = [s + "e", s + "iste", s + "o", s + "imos", s + "isteis", s + last]
        if v == "hacer":
            forms[2] = "hizo"
        return forms
    stem, end = _split(v)
    if end == "ar":
        return [_before_e(stem) + "é", stem + "aste", stem + "ó", stem + "amos", stem + "asteis", stem + "aron"]
    weak = _weak_change(v, stem)
    return [stem + "í", stem + "iste", weak + "ió", stem + "imos", stem + "isteis", weak + "ieron"]


def imperfecto(v):
    if v in IMPERF_FULL:
        return list(IMPERF_FULL[v])
    stem, end = _split(v)
    if end == "ar":
        return [stem + e for e in ["aba", "abas", "aba", "ábamos", "abais", "aban"]]
    return [stem + e for e in ["ía", "ías", "ía", "íamos", "íais", "ían"]]


def futuro(v):
    s = FUT_STEM.get(v, v)
    return [s + e for e in ["é", "ás", "á", "emos", "éis", "án"]]


def condicional(v):
    s = FUT_STEM.get(v, v)
    return [s + e for e in ["ía", "ías", "ía", "íamos", "íais", "ían"]]


def participio(v):
    if v in PARTICIPLE:
        return PARTICIPLE[v]
    stem, end = _split(v)
    return stem + ("ado" if end == "ar" else "ido")


def perfecto(v):
    part = participio(v)
    return [f"{h} {part}" for h in ["he", "has", "ha", "hemos", "habéis", "han"]]


def subjuntivo(v):
    if v in SUBJ_FULL:
        return list(SUBJ_FULL[v])
    stem, end = _split(v)
    endings = (["e", "es", "e", "emos", "éis", "en"] if end == "ar"
               else ["a", "as", "a", "amos", "áis", "an"])
    if v in SUBJ_FROM_YO:
        base = presente(v)[0][:-1]
        return [base + e for e in endings]
    forms = []
    for i, e in enumerate(endings):
        s = _strong_change(v, stem) if i in BOOT else _weak_change(v, stem)
        if end == "ar":
            s = _before_e(s)
        forms.append(s + e)
    return forms


CONJUGATE = {"presente": presente, "perfecto": perfecto, "imperfecto": imperfecto, "futuro": futuro,
             "indefinido": indefinido, "condicional": condicional, "subjuntivo": subjuntivo}


def conjugate(verb, tense):
    return CONJUGATE[tense](verb)


def form(verb, tense, person):
    return conjugate(verb, tense)[person]
