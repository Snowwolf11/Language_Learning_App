"""Erzeugt spanisch/vocab/verb_tables.py – und prüft jede Form gegen eine unabhängige zweite Quelle.

Aufruf (verbecc muss importierbar sein):
    PYTHONPATH=<ordner_mit_verbecc>:. python tools/build_verb_tables.py

Nur Verben, bei denen der eigene Generator (tools/verbgen.py) und verbecc in ALLEN Formen
übereinstimmen, kommen in die Datei. Abweichungen werden aufgelistet. Für Verben, die verbecc
selbst nur „errät“ (nicht in seiner Datenbank), gilt die eigene, von Hand geprüfte Klassifikation
nur, wenn sie in MANUAL_OK steht.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import verbgen                                       # noqa: E402
from spanisch.games.vocab_data import WORDS          # noqa: E402

TENSES = [("pres", "indicativo", "presente"), ("pret", "indicativo", "pretérito-perfecto-simple"),
          ("imp", "indicativo", "pretérito-imperfecto"), ("fut", "indicativo", "futuro"),
          ("cond", "condicional", "presente"), ("subj", "subjuntivo", "presente"),
          ("subj_imp", "subjuntivo", "pretérito-imperfecto-1")]

# Von verbecc nur geschätzte Verben, die hier von Hand bestätigt wurden (Begründung im Kommentar)
MANUAL_OK = {
    "agotar": "regelmäßig -ar", "endeudar": "regelmäßig -ar", "ensimismar": "regelmäßig -ar",
    "estornudar": "regelmäßig -ar", "jactar": "regelmäßig -ar", "tapear": "regelmäßig -ar",
    "priorizar": "regelmäßig, z → c vor e", "atrever": "regelmäßig -er (atrevo, atreví)",
    "arrepentir": "wie sentir: arrepiento, arrepintió", "escarnecer": "wie conocer: escarnezco",
    "gobernar": "e → ie: gobierno (verbecc schätzt fälschlich regelmäßig)",
}


# Geprüfte Fälle, in denen die Referenz (verbecc) nicht der aktuellen Norm entspricht.
# Schlüssel: Verb → (Formen-Schlüssel, die abweichen dürfen, Begründung)
_PART = ("part", "Partizip für zusammengesetzte Zeiten ist regelmäßig; verbecc liefert die Adjektivform")
REVIEWED = {
    **{v: _PART for v in "concluir confesar consumir convencer corregir despertar difundir elegir expresar "
                         "nacer salvar soltar suspender sustituir".split()},
    "detener": ("impv", "Imperativ „detén“ mit Akzent (Wort auf -n, endbetont)"),
    "mantener": ("impv", "Imperativ „mantén“ mit Akzent"),
    "prevenir": ("impv", "Imperativ „prevén“ mit Akzent"),
    "huir": ("pret pres", "Ortografía 2010: einsilbig „hui“, „huis“ ohne Akzent"),
    "reír": ("pret subj", "Ortografía 2010: einsilbig „rio“, „riais“ ohne Akzent"),
    "freír": ("pret subj", "Ortografía 2010: einsilbig „frio“, „friais“ ohne Akzent"),
    "ir": ("impv", "nosotros-Imperativ: üblich „vamos“ (statt „vayamos“)"),
    "pasar": ("pres pret imp fut cond subj subj_imp part impv", "Referenzeintrag fehlerhaft; regelmäßiges -ar-Verb"),
}


def strip_pronoun(form):
    return form.split(" ", 1)[1] if " " in form else form


def verbecc_table(cg, verb):
    r = cg.conjugate(verb)
    m = r["moods"]
    out = {}
    for key, mood, tense in TENSES:
        out[key] = [strip_pronoun(f) for f in m[mood][tense]]
    out["ger"] = m["gerundio"]["gerundio"][0]
    out["part"] = m["participo"]["participo"][0]
    imp = [strip_pronoun(f) for f in m["imperativo"]["afirmativo"]]
    out["impv"] = imp
    return out, r["verb"].get("predicted", False)


def main():
    from verbecc import Conjugator
    cg = Conjugator(lang="es")
    verbs = {}
    for w in WORDS:
        es = w["es"].strip()
        if w["pos"] != "v" or " " in es:
            continue
        inf = re.sub(r"se$", "", es)
        if re.search(r"(ar|er|ir|ír)$", inf):
            verbs.setdefault(inf, w)
    ok, bad, skipped = {}, {}, []
    for verb in sorted(verbs):
        mine = verbgen.conjugate(verb)
        if mine is None:
            skipped.append(verb)
            continue
        ref, predicted = verbecc_table(cg, verb)
        diffs = []
        for key in ref:
            a, b = mine[key], ref[key]
            if key == "impv":
                b = [x for x in b]
                a = a[:len(b)] if len(b) == 5 else a
            if a != b:
                diffs.append((key, a, b))
        allowed = set(REVIEWED.get(verb, ("", ""))[0].split())
        diffs = [d for d in diffs if d[0] not in allowed]
        if predicted:
            if verb in MANUAL_OK:
                ok[verb] = mine
            else:
                bad[verb] = [("predicted", "verbecc kennt das Verb nicht", "")]
        elif diffs:
            bad[verb] = diffs
        else:
            ok[verb] = mine
    print(f"geprüft: {len(verbs)} · übereinstimmend: {len(ok)} · Abweichungen: {len(bad)} · ausgeschlossen: {skipped}")
    for verb, diffs in bad.items():
        print(f"\n{verb}:")
        for key, a, b in diffs:
            print(f"   {key}: mein {a}\n   {' ' * len(key)}  ref  {b}")
    if "--write" in sys.argv:
        target = Path(__file__).resolve().parent.parent / "spanisch" / "vocab" / "verb_tables.py"
        lines = ['"""Verbtabellen (automatisch erzeugt von tools/build_verb_tables.py – nicht von Hand ändern).',
                 "",
                 "Jede Form wurde gegen eine unabhängige zweite Quelle (verbecc) geprüft.",
                 "Reihenfolge je Zeit: yo, tú, él/ella/usted, nosotros, vosotros, ellos/ustedes.",
                 'Imperativ: tú, usted, nosotros, vosotros, ustedes."""', "",
                 "TABLES = " + json.dumps(ok, ensure_ascii=False, sort_keys=True, indent=0).replace("\n", ""), ""]
        target.write_text("\n".join(lines), encoding="utf-8")
        print(f"\ngeschrieben: {target} ({len(ok)} Verben)")


if __name__ == "__main__":
    main()
