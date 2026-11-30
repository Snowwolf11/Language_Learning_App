"""Kompaktes Textformat für Übungen (eine Übung pro Zeile).

    ## topic_id                          → folgende Zeilen gehören zu dieser Lektion
    G | Frage mit ___ | Antwort ; Alternative | Erklärung | Übersetzung
    M | Frage | *richtig ; falsch ; falsch | Erklärung | Übersetzung

- Bei G (Lückentext) trennt " ; " gleichwertige richtige Antworten.
  Ein „~“ am Ende einer Antwort ergänzt automatisch die -se-Form des
  Subjuntivo imperfecto (hablara~ → hablara ; hablase).
- Bei M (Auswahl) ist die richtige Option mit „*“ markiert; die Optionen
  werden im Quiz ohnehin gemischt.
- Zeilen, die mit „#“ beginnen, sind Kommentare.
"""

import re


def se_form(ans):
    """hablara → hablase, hubiéramos ido → hubiésemos ido, se fueran → se fuesen."""
    words = ans.split()
    for i, w in enumerate(words):
        if len(w) > 4 and re.search(r"ra(s|mos|is|n)?$", w):
            k = w.rfind("ra")
            return " ".join(words[:i] + [w[:k] + "se" + w[k + 2:]] + words[i + 1:])
    raise ValueError(f"keine -ra-Form in {ans!r}")


def parse(raw, source="?"):
    out = {}
    cur = None
    for n, line in enumerate(raw.splitlines(), 1):
        line = line.strip()
        if line.startswith("## "):
            cur = line[3:].strip()
            out.setdefault(cur, [])
            continue
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(" | ")]
        where = f"{source}:{n}"
        if cur is None:
            raise ValueError(f"{where}: Übung ohne '## topic'")
        if parts[0] == "G" and len(parts) == 5:
            _, q, ans, expl, de = parts
            answers = []
            for a in (x.strip() for x in ans.split(" ; ")):
                if a.endswith("~"):
                    answers += [a[:-1], se_form(a[:-1])]
                else:
                    answers.append(a)
            if "___" not in q:
                raise ValueError(f"{where}: Lückentext ohne ___")
            out[cur].append({"type": "gap", "q": q, "answer": answers, "explain": expl, "de": de})
        elif parts[0] == "M" and len(parts) == 5:
            _, q, opts, expl, de = parts
            options = [o.strip() for o in opts.split(" ; ")]
            right = [o[1:] for o in options if o.startswith("*")]
            if len(right) != 1 or not 2 <= len(options) <= 4:
                raise ValueError(f"{where}: genau eine *-Option und 2–4 Optionen nötig")
            options = [o.lstrip("*") for o in options]
            out[cur].append({"type": "mc", "q": q, "options": options, "answer": right[0],
                             "explain": expl, "de": de})
        else:
            raise ValueError(f"{where}: unbekanntes Format: {line[:60]}")
    return out
