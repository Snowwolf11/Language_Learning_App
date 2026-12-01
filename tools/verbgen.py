"""Regelbasierter Konjugations-Generator für die Verbtabellen.

Baut für jedes Verb des Wortschatzes eine vollständige Tabelle. Die Klassifikation
(Stammwechsel, Akzentverben, Unregelmäßige) ist hier von Hand festgelegt. Das Ergebnis
wird in tools/build_verb_tables.py Form für Form mit einer unabhängigen zweiten Quelle
(verbecc) verglichen; nur übereinstimmende Verben kommen in die App.
"""

import re

PERSONS = 6
END = {
    "ar": {"pres": ["o", "as", "a", "amos", "áis", "an"], "pret": ["é", "aste", "ó", "amos", "asteis", "aron"],
           "imp": ["aba", "abas", "aba", "ábamos", "abais", "aban"], "subj": ["e", "es", "e", "emos", "éis", "en"]},
    "er": {"pres": ["o", "es", "e", "emos", "éis", "en"], "pret": ["í", "iste", "ió", "imos", "isteis", "ieron"],
           "imp": ["ía", "ías", "ía", "íamos", "íais", "ían"], "subj": ["a", "as", "a", "amos", "áis", "an"]},
    "ir": {"pres": ["o", "es", "e", "imos", "ís", "en"], "pret": ["í", "iste", "ió", "imos", "isteis", "ieron"],
           "imp": ["ía", "ías", "ía", "íamos", "íais", "ían"], "subj": ["a", "as", "a", "amos", "áis", "an"]},
}
FUT = ["é", "ás", "á", "emos", "éis", "án"]
COND = ["ía", "ías", "ía", "íamos", "íais", "ían"]
STRESSED = (0, 1, 2, 5)          # Personen mit betontem Stamm im Präsens/Subjuntivo

# ---- Klassifikation --------------------------------------------------------
IE = set("""apretar calentar cerrar confesar desconcertar despertar empezar enmendar fregar gobernar negar
pensar recomendar regar remendar sembrar sentar sosegar tropezar defender encender entender perder""".split())
UE = set("""acordar acostar aprobar colgar comprobar consolar contar costar demostrar denostar encontrar esforzar
mostrar probar recordar renovar soltar sonar soñar doler morder resolver volver devolver envolver""".split())
IE_I = set("advertir arrepentir hervir invertir mentir preferir sentir sugerir transferir zaherir".split())
E_I = set("colegir competir corregir despedir elegir impedir medir pedir rendir repetir servir vestir seguir conseguir".split())
UE_U = {"dormir", "morir"}
ACC_I = set("ampliar confiar desconfiar enviar esquiar extraviar vaciar".split())     # envío
ACC_U = set("evaluar insinuar".split())                                                 # evalúo
EXCLUDE = {"soler", "preterir"}          # defektive Verben: keine vollständige Tabelle

PARTICIPLES = {"abrir": "abierto", "escribir": "escrito", "describir": "descrito", "romper": "roto",
               "volver": "vuelto", "devolver": "devuelto", "envolver": "envuelto", "resolver": "resuelto",
               "morir": "muerto", "imprimir": "impreso", "decir": "dicho", "hacer": "hecho",
               "poner": "puesto", "oponer": "opuesto", "ver": "visto", "freír": "frito"}

# Ganz oder teilweise unregelmäßige Verben: Präsens, Indefinido-Stamm (stark), Futur-Stamm, Imperativ tú …
IRR = {
    "ser": {"pres": "soy eres es somos sois son", "pret": "fui fuiste fue fuimos fuisteis fueron",
            "imp": "era eras era éramos erais eran", "subj": "sea seas sea seamos seáis sean", "tu": "sé",
            "ger": "siendo", "part": "sido"},
    "ir": {"pres": "voy vas va vamos vais van", "pret": "fui fuiste fue fuimos fuisteis fueron",
           "imp": "iba ibas iba íbamos ibais iban", "subj": "vaya vayas vaya vayamos vayáis vayan", "tu": "ve",
           "ger": "yendo", "part": "ido", "nos": "vamos"},
    "estar": {"pres": "estoy estás está estamos estáis están", "pret_stem": "estuv",
              "subj": "esté estés esté estemos estéis estén", "tu": "está"},
    "dar": {"pres": "doy das da damos dais dan", "pret": "di diste dio dimos disteis dieron",
            "subj": "dé des dé demos deis den"},
    "ver": {"pres": "veo ves ve vemos veis ven", "pret": "vi viste vio vimos visteis vieron",
            "imp": "veía veías veía veíamos veíais veían", "subj": "vea veas vea veamos veáis vean"},
    "saber": {"pres": "sé sabes sabe sabemos sabéis saben", "pret_stem": "sup", "fut": "sabr",
              "subj": "sepa sepas sepa sepamos sepáis sepan"},
    "tener": {"pres": "tengo tienes tiene tenemos tenéis tienen", "pret_stem": "tuv", "fut": "tendr", "tu": "ten"},
    "venir": {"pres": "vengo vienes viene venimos venís vienen", "pret_stem": "vin", "fut": "vendr", "tu": "ven",
              "ger": "viniendo"},
    "poner": {"pres": "pongo pones pone ponemos ponéis ponen", "pret_stem": "pus", "fut": "pondr", "tu": "pon"},
    "hacer": {"pres": "hago haces hace hacemos hacéis hacen", "pret": "hice hiciste hizo hicimos hicisteis hicieron",
              "fut": "har", "tu": "haz"},
    "decir": {"pres": "digo dices dice decimos decís dicen", "pret_stem": "dij", "fut": "dir", "tu": "di",
              "ger": "diciendo"},
    "querer": {"pres": "quiero quieres quiere queremos queréis quieren", "pret_stem": "quis", "fut": "querr",
               "subj": "quiera quieras quiera queramos queráis quieran"},
    "poder": {"pres": "puedo puedes puede podemos podéis pueden", "pret_stem": "pud", "fut": "podr",
              "ger": "pudiendo", "subj": "pueda puedas pueda podamos podáis puedan"},
    "salir": {"pres": "salgo sales sale salimos salís salen", "fut": "saldr", "tu": "sal"},
    "traer": {"pres": "traigo traes trae traemos traéis traen", "pret_stem": "traj"},
    "andar": {"pret_stem": "anduv"},
    "oír": {"pres": "oigo oyes oye oímos oís oyen"},
    "oler": {"pres": "huelo hueles huele olemos oléis huelen", "subj": "huela huelas huela olamos oláis huelan"},
    "reír": {"pres": "río ríes ríe reímos reís ríen", "subj": "ría rías ría riamos riais rían",
             "pret": "reí reíste rio reímos reísteis rieron", "ger": "riendo", "part": "reído"},
    "freír": {"pres": "frío fríes fríe freímos freís fríen", "subj": "fría frías fría friamos friais frían",
              "pret": "freí freíste frio freímos freísteis frieron", "ger": "friendo"},
    "huir": {"pret": "hui huiste huyó huimos huisteis huyeron",
             "pres": "huyo huyes huye huimos huis huyen",                # einsilbig: „huis“ ohne Akzent
             "subj": "huya huyas huya huyamos huyáis huyan"},
}
IRR["sonreír"] = {k: (" ".join("son" + w for w in v.split()) if isinstance(v, str) and " " in v else
                      ("son" + v if k in ("ger", "part") else v)) for k, v in IRR["reír"].items()}
# Zweisilbig → Akzent bleibt (nur einsilbige Formen wie „rio“, „riais“ verlieren ihn seit 2010)
IRR["sonreír"]["pret"] = "sonreí sonreíste sonrió sonreímos sonreísteis sonrieron"
IRR["sonreír"]["subj"] = "sonría sonrías sonría sonriamos sonriáis sonrían"
COMPOUNDS = {"mantener": ("man", "tener"), "detener": ("de", "tener"), "oponer": ("o", "poner"),
             "prevenir": ("pre", "venir")}
ACCENT_MONO = {"ten": "tén", "pon": "pón", "ven": "vén"}       # mantén, opón, prevén


def _w(s):
    return s.split() if isinstance(s, str) else list(s)


def _ortho(stem, ending, verb):
    """Rechtschreibregeln am Übergang Stamm|Endung."""
    e0 = ending[:1]
    soft = e0 in ("e", "é")
    hard = e0 in ("a", "o", "á", "ó")
    if soft:
        if stem.endswith("c") and verb.endswith("car"):
            stem = stem[:-1] + "qu"
        elif stem.endswith("g") and verb.endswith("gar"):
            stem = stem[:-1] + "gu"
        elif stem.endswith("z") and verb.endswith("zar"):
            stem = stem[:-1] + "c"
        elif stem.endswith("gu") and verb.endswith("guar"):
            stem = stem[:-2] + "gü"
    if hard:
        if verb.endswith(("ger", "gir")) and stem.endswith("g"):
            stem = stem[:-1] + "j"
        elif verb.endswith("guir") and stem.endswith("gu"):
            stem = stem[:-2] + "g"
        elif verb.endswith(("cer", "cir")) and stem.endswith("c"):
            stem = stem[:-1] + ("zc" if stem[-2:-1] in "aeiouáéíóú" else "z")
    return stem + ending


def _change(stem, kind):
    """Stammvokal ändern (letztes e/o/u im Stamm)."""
    pairs = {"ie": ("e", "ie"), "ue": ("o", "ue"), "i": ("e", "i"), "u": ("o", "u"), "jue": ("u", "ue")}
    a, b = pairs[kind]
    i = stem.rfind(a)
    if kind == "ue" and stem.startswith("o") and i == 0:            # oler → huelo (nicht hier genutzt)
        return "hue" + stem[1:]
    return stem[:i] + b + stem[i + 1:]


def _accent_last(stem, vowel):
    i = stem.rfind(vowel)
    return stem[:i] + {"i": "í", "u": "ú"}[vowel] + stem[i + 1:]


def conjugate(verb):
    """Vollständige Tabelle als dict oder None (wenn bewusst ausgeschlossen)."""
    if verb in EXCLUDE:
        return None
    if verb in COMPOUNDS:
        pre, base = COMPOUNDS[verb]
        t = conjugate(base)
        out = {k: ([pre + f for f in v] if isinstance(v, list) else pre + v) for k, v in t.items()}
        out["impv"][0] = pre + ACCENT_MONO.get(t["impv"][0], t["impv"][0])
        return out
    irr = IRR.get(verb, {})
    inf = verb
    plain = inf.replace("í", "i")
    group = plain[-2:]
    stem = plain[:-2]
    end = END[group]
    vowel_stem = stem[-1:] in "aeo" and group in ("er", "ir")     # leer, creer, caer, oír
    uir = plain.endswith("uir") and not plain.endswith("guir")

    def stem_for(tense, p):
        s = stem
        if tense in ("pres", "subj"):
            if verb in IE or verb in IE_I:
                if p in STRESSED:
                    s = _change(s, "ie")
                elif tense == "subj" and verb in IE_I:
                    s = _change(s, "i")
            elif verb in UE or verb in UE_U:
                if p in STRESSED:
                    s = _change(s, "ue")
                elif tense == "subj" and verb in UE_U:
                    s = _change(s, "u")
            elif verb in E_I:
                if p in STRESSED or tense == "subj":
                    s = _change(s, "i")
            elif verb == "jugar" and p in STRESSED:
                s = _change(s, "jue")
            elif verb in ACC_I and p in STRESSED:
                s = _accent_last(s, "i")
            elif verb in ACC_U and p in STRESSED:
                s = _accent_last(s, "u")
            elif verb == "reunir" and p in STRESSED:
                s = "reún"
            elif verb == "prohibir" and p in STRESSED:
                s = "prohíb"
        if tense == "pret" and p in (2, 5) and (verb in IE_I or verb in E_I):
            s = _change(s, "i")
        if tense == "pret" and p in (2, 5) and verb in UE_U:
            s = _change(s, "u")
        return s

    t = {}
    # Präsens
    if "pres" in irr:
        t["pres"] = _w(irr["pres"])
    else:
        t["pres"] = []
        for p in range(PERSONS):
            e = end["pres"][p]
            s = stem_for("pres", p)
            if uir and p in STRESSED:
                s = s + "y"
            t["pres"].append(_ortho(s, e, plain))
    # Indefinido
    if "pret" in irr:
        t["pret"] = _w(irr["pret"])
    elif "pret_stem" in irr:
        ps = irr["pret_stem"]
        ends = ["e", "iste", "o", "imos", "isteis", "eron" if ps.endswith("j") else "ieron"]
        t["pret"] = [ps + e for e in ends]
    elif plain.endswith("ducir"):
        ps = stem[:-1] + "j"
        t["pret"] = [ps + e for e in ["e", "iste", "o", "imos", "isteis", "eron"]]
    else:
        t["pret"] = []
        for p in range(PERSONS):
            e = end["pret"][p]
            s = stem_for("pret", p)
            if (vowel_stem or uir) and p in (2, 5):
                e = e.replace("ió", "yó").replace("ieron", "yeron")
            if vowel_stem and p in (1, 3, 4):
                e = e.replace("i", "í", 1)
            t["pret"].append(_ortho(s, e, plain))
    # Imperfecto
    t["imp"] = _w(irr["imp"]) if "imp" in irr else [stem + e for e in end["imp"]]
    # Futur & Konditional
    fs = irr.get("fut", plain)                       # oír → oiré, freír → freiré (ohne Akzent)
    t["fut"] = [fs + e for e in FUT]
    t["cond"] = [fs + e for e in COND]
    # Subjuntivo presente
    if "subj" in irr:
        t["subj"] = _w(irr["subj"])
    elif "pres" in irr:                     # vom yo-Stamm: tengo → tenga
        ys = t["pres"][0][:-1]
        se = END["ar" if group == "ar" else "er"]["subj"]
        t["subj"] = [ys + e for e in se]
    else:
        t["subj"] = []
        for p in range(PERSONS):
            s = stem_for("subj", p)
            if uir:
                s = s + "y"
            subj_s = _ortho(s, "a" if group != "ar" else "e", plain)[:-1]
            t["subj"].append(subj_s + end["subj"][p])
    # Subjuntivo imperfecto (aus Indefinido 3. Plural)
    base = t["pret"][5][:-3]
    acc = base[:-1] + {"a": "á", "e": "é"}.get(base[-1], base[-1])
    t["subj_imp"] = [base + "ra", base + "ras", base + "ra", acc + "ramos", base + "rais", base + "ran"]
    # Gerundio & Partizip
    if "ger" in irr:
        t["ger"] = irr["ger"]
    elif group == "ar":
        t["ger"] = stem + "ando"
    else:
        gs = stem
        if verb in IE_I or verb in E_I:
            gs = _change(gs, "i")
        elif verb in UE_U:
            gs = _change(gs, "u")
        t["ger"] = _ortho(gs, "yendo" if (vowel_stem or uir) else "iendo", plain)
    if verb in PARTICIPLES:
        t["part"] = PARTICIPLES[verb]
    elif "part" in irr:
        t["part"] = irr["part"]
    else:
        t["part"] = stem + ("ado" if group == "ar" else ("ído" if vowel_stem else "ido"))
    # Imperativ (bejaht): tú, usted, nosotros, vosotros, ustedes
    tu = irr.get("tu", t["pres"][2])
    if verb == "ir":
        vos = "id"
    elif verb.endswith("ír"):                     # oíd, reíd, freíd (Akzent wegen Hiat)
        vos = verb[:-1] + "d"
    else:
        vos = plain[:-1] + "d"
    t["impv"] = [tu, t["subj"][2], irr.get("nos", t["subj"][3]), vos, t["subj"][5]]
    return t
