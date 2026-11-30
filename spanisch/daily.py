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
    from .vocab import model as vm
    return next((les for les in vm.LESSONS if (pr.lesson_best(les["id"]) or 0) < 80), None)


def build_plan(pr, can_listen=True):
    steps = []
    due_v = len(pr.vocab_due())
    if due_v:
        steps.append({"key": "vocab", "n": min(due_v, MAX_VOCAB)})
    if pr.mistakes:
        steps.append({"key": "mistakes", "n": min(len(pr.mistakes), 12)})
    due_t = pr.topics_due()[:MAX_REFRESH_TOPICS]
    if due_t:
        steps.append({"key": "refresh", "arg": due_t, "n": REFRESH_PER_TOPIC * len(due_t)})
    t = pr.suggested_topic()
    if t:
        steps.append({"key": "new", "arg": t["id"]})
    if due_v < 10:                         # nicht zu viel auf einmal: neue Wörter nur bei wenig Wiederholung
        les = _next_vocab_lesson(pr)
        if les:
            steps.append({"key": "vocab_lesson", "arg": les["id"]})
    if can_listen:
        steps.append({"key": "listen", "n": LISTEN_N})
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
                or (k == "vocab_lesson" and (pr.lesson_best(s["arg"]) or 0) >= 80):
            pr.mark_daily(k)
