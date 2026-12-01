"""Alltagssituationen: wichtige Sätze, ein Beispieldialog und Übungen je Situation."""

import random

from . import data_1, data_2

LEVEL_ORDER = ["A1", "A2", "B1"]


def _parse(raw):
    out, cur = [], None
    for n, line in enumerate(raw.strip().splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        if line.startswith("## "):
            sid, emoji, title, level, desc = [x.strip() for x in line[3:].split("|")]
            cur = {"id": sid, "emoji": emoji, "title": title, "level": level, "desc": desc,
                   "phrases": [], "dialog": []}
            out.append(cur)
            continue
        parts = [x.strip() for x in line.split("|")]
        if parts[0] == "P":
            es, de = parts[1], parts[2]
            note = parts[3] if len(parts) > 3 else ""
            cur["phrases"].append({"es": es, "de": de, "note": note})
        elif parts[0] == "D":
            cur["dialog"].append({"who": parts[1], "es": parts[2], "de": parts[3]})
        else:
            raise ValueError(f"Situation, Zeile {n}: {line[:50]}")
    return out


SITUATIONS = _parse(data_1.RAW) + _parse(data_2.RAW)
SITUATIONS.sort(key=lambda s: LEVEL_ORDER.index(s["level"]))
BY_ID = {s["id"]: s for s in SITUATIONS}
MASTERED = 80
ROUND = 10


def build_round(sit, can_listen=True, rng=random):
    """Eine gemischte Übungsrunde: Sätze in beide Richtungen, Dialog fortsetzen, Hören."""
    phrases = sit["phrases"]
    qs = []

    def mc_phrase(p, direction):
        src, dst = ("es", "de") if direction == "es_de" else ("de", "es")
        others = [o[dst] for o in phrases if o is not p and o[dst] != p[dst]]
        opts = [p[dst]] + rng.sample(others, 3)
        rng.shuffle(opts)
        prompt = {"es_de": "Was bedeutet das?", "de_es": "Wie sagst du das auf Spanisch?"}[direction]
        return {"kind": direction, "prompt": prompt, "text": p[src], "options": opts, "answer": p[dst],
                "speak": p["es"], "explain": p.get("note", "")}

    picks = rng.sample(phrases, min(6, len(phrases)))
    for i, p in enumerate(picks):
        qs.append(mc_phrase(p, "es_de" if i % 2 == 0 else "de_es"))
    lines = sit["dialog"]
    idx = rng.sample(range(1, len(lines)), min(3, len(lines) - 1))
    for i in idx:
        prev, ans = lines[i - 1], lines[i]
        others = [l["es"] for j, l in enumerate(lines) if j not in (i, i - 1) and l["es"] != ans["es"]]
        opts = [ans["es"]] + rng.sample(others, min(3, len(others)))
        rng.shuffle(opts)
        qs.append({"kind": "dialog", "prompt": "Wie geht das Gespräch weiter?",
                   "text": f"{prev['who']}: „{prev['es']}“", "options": opts, "answer": ans["es"],
                   "speak": ans["es"], "explain": f"{ans['who']} antwortet: „{ans['es']}“ – {ans['de']}",
                   "context_de": prev["de"]})
    rest = [p for p in phrases if p not in picks]
    if rest:
        p = rng.choice(rest)
        if can_listen:
            q = mc_phrase(p, "es_de")
            q.update(kind="listen", prompt="Hör zu – was bedeutet das?", text="")
            qs.append(q)
        else:
            qs.append(mc_phrase(p, "de_es"))
    rng.shuffle(qs)
    return qs[:ROUND]
