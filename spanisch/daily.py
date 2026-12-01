"""Tagesplan „Heute lernen“: stellt jeden Tag eine kurze Lerneinheit zusammen.

Der Plan wird beim ersten Öffnen am Tag aus dem aktuellen Stand berechnet und
dann für den Tag festgehalten. Schritte werden automatisch abgehakt, sobald die
passende Aktivität erledigt ist – egal, von wo aus man sie startet.
"""

from . import content

MAX_VOCAB = 20          # so viele fällige Vokabeln höchstens pro Tag
MAX_REFRESH_TOPICS = 2  # so viele Lektionen werden höchstens aufgefrischt
REFRESH_PER_TOPIC = 6   # Aufgaben je aufzufrischender Lektion
LISTEN_N = 8            # Sätze im Hörtraining


def _next_vocab_lesson(pr):
    """Nächste Wortschatz-Lektion – ab der Stufe, die der Einstufungstest empfohlen hat."""
    from .vocab import model as vm
    start = pr.data.get("vocab_start", 1) or 1
    return next((les for les in vm.LESSONS if les["level"] >= start and (pr.lesson_best(les["id"]) or 0) < 80),
                None) or next((les for les in vm.LESSONS if (pr.lesson_best(les["id"]) or 0) < 80), None)


SIZES = {   # Umfang des Tagesplans (Einstellung): Vokabeln, Fehler, Auffrisch-Lektionen, Sätze im Hörtraining
    "short": {"vocab": 10, "mistakes": 6, "refresh": 1, "listen": 5},
    "normal": {"vocab": MAX_VOCAB, "mistakes": 12, "refresh": MAX_REFRESH_TOPICS, "listen": LISTEN_N},
    "long": {"vocab": 35, "mistakes": 15, "refresh": 3, "listen": 12},
}


def user_level(pr):
    """Grobe Einschätzung des aktuellen Niveaus: höchstes Niveau mit mind. der Hälfte gemeisterter Lektionen."""
    level = "A1"
    for code, _, _ in content.LEVELS:
        ts = content.topics_for_level(code)
        if sum(pr.is_mastered(t["id"]) for t in ts) * 2 >= len(ts):
            level = code
    return level


def _next_situation(pr):
    from .situations import SITUATIONS, MASTERED
    order = [c for c, _, _ in content.LEVELS]
    lvl = order.index(user_level(pr))
    todo = [s for s in SITUATIONS if (pr.data.get("situations", {}).get(s["id"], {}).get("best") or 0) < MASTERED]
    fitting = [s for s in todo if order.index(s["level"]) <= lvl + 1]
    return (fitting or todo or [None])[0]


def _next_reading(pr):
    from .reading import TEXTS, MASTERED
    order = [c for c, _, _ in content.LEVELS]
    lvl = order.index(user_level(pr))
    todo = [t for t in TEXTS if (pr.data.get("readings", {}).get(t["id"], {}).get("best") or 0) < MASTERED]
    fitting = [t for t in todo if order.index(t["level"]) <= lvl]
    return (fitting or [None])[0]


def build_plan(pr, can_listen=True, size="normal"):
    import datetime as dt
    cfg = SIZES.get(size, SIZES["normal"])
    steps = []
    due_v = len(pr.vocab_due())
    if due_v:
        steps.append({"key": "vocab", "n": min(due_v, cfg["vocab"])})
    if pr.mistakes:
        steps.append({"key": "mistakes", "n": min(len(pr.mistakes), cfg["mistakes"])})
    due_t = pr.topics_due()[:cfg["refresh"]]
    if due_t:
        steps.append({"key": "refresh", "arg": due_t, "n": REFRESH_PER_TOPIC * len(due_t)})
    t = pr.suggested_topic()
    if t:
        steps.append({"key": "new", "arg": t["id"]})
    if due_v < 10 and size != "short":     # nicht zu viel auf einmal: neue Wörter nur bei wenig Wiederholung
        les = _next_vocab_lesson(pr)
        if les:
            steps.append({"key": "vocab_lesson", "arg": les["id"]})
    # Abwechslung: Alltagssituation und Lesetext (im normalen Plan im Wechsel, intensiv beide)
    odd = dt.date.today().toordinal() % 2
    sit, text = _next_situation(pr), _next_reading(pr)
    if sit and (size == "long" or (size == "normal" and (odd or not text))):
        steps.append({"key": "situation", "arg": sit["id"]})
    if text and (size == "long" or (size == "normal" and (not odd or not sit))):
        steps.append({"key": "reading", "arg": text["id"]})
    if can_listen:
        steps.append({"key": "listen", "n": cfg["listen"]})
    return steps


def describe(step):
    """(Icon, Titel, Detailtext) für die Anzeige eines Schritts."""
    from .vocab import model as vm
    k, n, arg = step["key"], step.get("n"), step.get("arg")
    if k == "vocab":
        return "📖", "Vokabeln wiederholen", f"{n} fällige Wörter"
    if k == "mistakes":
        return "🔁", "Fehler ausbügeln", f"{n} Aufgaben aus deinem Fehlertraining"
    if k == "refresh":
        titles = " & ".join(content.TOPIC_BY_ID[t]["title"] for t in arg if t in content.TOPIC_BY_ID)
        return "🧠", "Auffrischen", f"{titles} – damit Gelerntes sitzen bleibt"
    if k == "new":
        t = content.TOPIC_BY_ID.get(arg)
        return "✨", "Neue Grammatik", f"{t['title']} ({t['level']}) – lesen und eine Runde üben" if t else ""
    if k == "vocab_lesson":
        les = vm.LESSON_BY_ID.get(arg)
        return "🆕", "Neue Wörter", (f"Stufe {les['level']} · {les['title']} – Karteikarten & Test" if les else "")
    if k == "listen":
        return "🎧", "Hörtraining", f"{n} Sätze hören und verstehen"
    if k == "situation":
        from .situations import BY_ID
        s = BY_ID.get(arg)
        return "💬", "Alltagssituation", (f"{s['title']} – Sätze, Dialog und Übungsrunde" if s else "")
    if k == "reading":
        from .reading import BY_ID as TEXTS_BY_ID
        r = TEXTS_BY_ID.get(arg)
        return "📰", "Lesetext", (f"{r['title']} ({r['level']}) – lesen und Fragen beantworten" if r else "")
    return "•", k, ""


def sync(pr):
    """Schritte abhaken, für die es nichts mehr zu tun gibt (z. B. alle Fehler schon geübt)."""
    d = pr.daily()
    if not d:
        return
    for s in d["steps"]:
        k = s["key"]
        if k in d["done"]:
            continue
        if (k == "vocab" and not pr.vocab_due()) or (k == "mistakes" and not pr.mistakes) \
                or (k == "refresh" and not set(s["arg"]) & set(pr.topics_due())) \
                or (k == "new" and pr.is_mastered(s["arg"])) \
                or (k == "vocab_lesson" and (pr.lesson_best(s["arg"]) or 0) >= 80) \
                or (k == "situation" and (pr.data.get("situations", {}).get(s["arg"], {}).get("best") or 0) >= 80) \
                or (k == "reading" and (pr.data.get("readings", {}).get(s["arg"], {}).get("best") or 0) >= 80):
            pr.mark_daily(k)
