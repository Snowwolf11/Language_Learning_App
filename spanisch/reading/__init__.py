"""Lesetexte: Texte nach Niveau, Wort-für-Wort-Erklärung per Klick und Verständnisfragen."""

import re
import unicodedata

from . import texts_a, texts_b

LEVEL_ORDER = ["A1", "A2", "B1", "B2"]
MASTERED = 80

# Kleine Funktionswörter, die im Wörterbuch nicht als eigene Einträge stehen
FUNCTION_WORDS = {
    "el": "der (Artikel, männlich)", "la": "die (Artikel, weiblich) · sie/es (Objekt)", "los": "die (Plural, männlich) · sie (Objekt)",
    "las": "die (Plural, weiblich) · sie (Objekt)", "un": "ein", "una": "eine", "unos": "einige", "unas": "einige",
    "y": "und", "e": "und (vor i-/hi-)", "o": "oder", "u": "oder (vor o-/ho-)", "pero": "aber", "ni": "noch, weder … noch",
    "de": "von, aus", "del": "vom, des (de + el)", "a": "zu, nach, an", "al": "zum, zur (a + el)", "en": "in, an, auf",
    "con": "mit", "sin": "ohne", "por": "für, durch, wegen", "para": "für, um zu", "que": "dass, der/die/das (Relativ)",
    "qué": "was, welche(r)", "se": "sich · man", "me": "mir, mich", "te": "dir, dich", "le": "ihm, ihr, Ihnen",
    "les": "ihnen", "lo": "es, ihn", "nos": "uns", "os": "euch", "mi": "mein(e)", "mis": "meine", "tu": "dein(e)",
    "tus": "deine", "su": "sein(e), ihr(e)", "sus": "seine, ihre", "yo": "ich", "tú": "du", "él": "er", "ella": "sie",
    "nosotros": "wir", "ellos": "sie (Plural)", "usted": "Sie", "ustedes": "Sie (Plural)", "no": "nicht, nein",
    "sí": "ja", "si": "wenn, ob", "muy": "sehr", "más": "mehr", "menos": "weniger", "también": "auch",
    "como": "wie, da", "cómo": "wie?", "cuando": "wenn, als", "cuándo": "wann?", "donde": "wo", "dónde": "wo?",
    "este": "dieser", "esta": "diese", "estos": "diese", "estas": "diese", "ese": "jener, dieser", "esa": "jene, diese",
    "eso": "das", "esto": "das (hier)", "aquel": "jener", "aquella": "jene", "todo": "alles, ganz", "toda": "ganze",
    "todos": "alle", "todas": "alle", "mucho": "viel", "mucha": "viel", "muchos": "viele", "muchas": "viele",
    "poco": "wenig", "otro": "ein anderer", "otra": "eine andere", "otros": "andere", "otras": "andere",
    "ya": "schon", "aquí": "hier", "allí": "dort", "hoy": "heute", "solo": "nur", "sobre": "über, auf",
    "entre": "zwischen, unter", "hasta": "bis", "desde": "seit, von … aus", "durante": "während", "tan": "so",
    "algunos": "einige", "algunas": "einige", "alguien": "jemand", "nada": "nichts", "nunca": "nie", "siempre": "immer",
    "quien": "wer, der", "quienes": "die (Personen)", "cuál": "welche(r)?", "porque": "weil", "pues": "also, nun",
    "así": "so", "ellas": "sie (weiblich, Plural)", "ha": "hat (haber)", "han": "haben (haber)", "he": "habe (haber)",
    "hemos": "haben (wir, haber)", "uno": "eins, einer", "dos": "zwei", "tres": "drei", "cien": "hundert",
    "mil": "tausend", "veinte": "zwanzig", "cada": "jede(r)", "mismo": "derselbe", "misma": "dieselbe",
    "unos": "einige", "le": "ihm, ihr", "lejos": "weit", "cerca": "nah", "luego": "dann, später",
}


def fold(s):
    """Akzente weg – aber ñ bleibt ñ (sonst würde „unas“ zu „uñas“)."""
    s = s.lower().replace("ñ", "\0")
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn").replace("\0", "ñ")


def _parse(raw):
    out, cur = [], None
    for line in raw.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("## "):
            rid, level, emoji, title, title_de, desc = [x.strip() for x in line[3:].split("|")]
            cur = {"id": rid, "level": level, "emoji": emoji, "title": title, "title_de": title_de, "desc": desc,
                   "paras": [], "gloss": {}, "questions": []}
            out.append(cur)
            continue
        kind, rest = line.split("|", 1)
        kind = kind.strip()
        if kind == "T":
            es, de = rest.split("||")
            cur["paras"].append({"es": es.strip(), "de": de.strip()})
        elif kind == "G":
            form, expl = [x.strip() for x in rest.split("|", 1)]
            cur["gloss"][form.lower()] = expl
        elif kind == "Q":
            parts = [x.strip() for x in rest.split("|")]
            q, opts = parts[0], [o.strip() for o in parts[1].split(" ; ")]
            right = [o[1:] for o in opts if o.startswith("*")]
            assert len(right) == 1, q
            cur["questions"].append({"q": q, "options": [o.lstrip("*") for o in opts], "answer": right[0],
                                     "explain": parts[2] if len(parts) > 2 else ""})
        else:
            raise ValueError(line[:60])
    return out


TEXTS = _parse(texts_a.RAW) + _parse(texts_b.RAW)

from .gloss_extra import COMMON as _COMMON, TEXT as _TEXT_GLOSS  # noqa: E402

FUNCTION_WORDS.update(_COMMON)
for _t in TEXTS:
    for _form, _expl in _TEXT_GLOSS.get(_t["id"], {}).items():
        _t["gloss"].setdefault(_form.lower(), _expl)
BY_ID = {t["id"]: t for t in TEXTS}
TOKEN = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")


# ---------------------------------------------------------------------------
# Nachschlagen eines Wortes
# ---------------------------------------------------------------------------

_DICT = None
_FORMS = None


def _dict_index():
    global _DICT
    if _DICT is None:
        from ..vocab import model as vm
        _DICT = {}
        for e in vm.ENTRIES:
            word = vm.split_article(e["es"])[1]
            if " " in word:
                continue
            for key in (word.lower(), fold(word)):
                _DICT.setdefault(key, e)
    return _DICT


def _form_index():
    """Alle Verbformen aus dem Konjugationsmodul → (Infinitiv, Zeit, Person)."""
    global _FORMS
    if _FORMS is None:
        from ..games import conjugation as cj
        _FORMS = {}
        persons = ["yo", "tú", "él/ella/usted", "nosotros", "vosotros", "ellos/ustedes"]
        for v in cj.MEANING:
            for tense, tname, _ in cj.TENSES:
                for i, form in enumerate(cj.conjugate(v, tense)):
                    last = form.split()[-1].lower()
                    _FORMS.setdefault(last, (v, tname, persons[i]))
        # zusätzlich alle geprüften Verbtabellen (über 600 Verben)
        from ..vocab.verb_tables import TABLES
        from ..vocab.pages import TENSE_NAMES
        for v, t in TABLES.items():
            for key, tname in TENSE_NAMES.items():
                for i, form in enumerate(t[key]):
                    _FORMS.setdefault(form.lower(), (v, tname, persons[i]))
            for form, p in zip(t["impv"], ["tú", "usted", "nosotros", "vosotros", "ustedes"]):
                _FORMS.setdefault(form.lower(), (v, "Imperativ", p))
            _FORMS.setdefault(t["ger"], (v, "Gerundio", "–"))
            _FORMS.setdefault(t["part"], (v, "Participio", "–"))
    return _FORMS


def _verb_meaning(v):
    from ..vocab import model as vm
    e = vm.ENTRY_BY_ES.get(v) or vm.ENTRY_BY_ES.get(v + "se")
    return e["de"] if e else ""


def lookup(token, text=None):
    """Erklärung zu einem Wort: dict(word, info, entry) oder None."""
    from ..games import conjugation as cj
    w = token.lower()
    if text is not None:
        g = text["gloss"].get(w) or text["gloss"].get(fold(w))
        if g:
            return {"word": token, "info": g, "entry": None}
    if w in FUNCTION_WORDS:
        return {"word": token, "info": FUNCTION_WORDS[w], "entry": None}
    d = _dict_index()
    e = d.get(w) or d.get(fold(w))
    if e is not None:
        return {"word": token, "info": e["de"], "entry": e}
    for cut, add, kind in (("es", "", "pl"), ("s", "", "pl"), ("as", "o", "fpl"), ("a", "o", "f"), ("os", "o", "pl")):
        if w.endswith(cut) and len(w) > len(cut) + 2:
            e = d.get(w[: -len(cut)] + add) or d.get(fold(w[: -len(cut)] + add))
            if e:
                if e["pos"] != "n":                       # Adjektive: Bedeutung bleibt gleich
                    return {"word": token, "info": e["de"], "entry": e}
                what = {"pl": "Plural von", "f": "weibliche Form von", "fpl": "weibliche Pluralform von"}[kind]
                return {"word": token, "info": f"{what} {e['es']} ({e['de']})", "entry": e}
    f = _form_index().get(w)
    if f:
        v, tname, person = f
        mean = cj.MEANING.get(v) or _verb_meaning(v)
        where = tname if person == "–" else f"{tname}, {person}"
        return {"word": token, "info": f"{mean} – Form von {v} ({where})".lstrip(" –"), "entry": None}
    return None


def unresolved(text):
    """Wörter eines Textes, für die es keine Erklärung gibt (für die Qualitätskontrolle)."""
    miss = set()
    for p in text["paras"]:
        for tok in TOKEN.findall(p["es"]):
            if not lookup(tok, text) and not tok[0].isupper():
                miss.add(tok)
    return sorted(miss)
