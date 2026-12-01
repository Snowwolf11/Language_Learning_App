"""Erfolge („Achievements“): werden aus dem gespeicherten Fortschritt berechnet.

Einige Ereignisse lassen sich nachträglich nicht erkennen (z. B. eine fehlerfreie Runde) – dafür setzt
der Code Merker in ``progress.data["flags"]`` (siehe ``set_flag``).
"""

import datetime as dt

from . import content


def set_flag(pr, name):
    pr.data.setdefault("flags", {})[name] = dt.date.today().isoformat()


def _flag(name):
    return lambda pr: name in pr.data.get("flags", {})


def _earned(pr, tid):
    """Gemeistert – und zwar selbst erarbeitet: Lektionen aus dem Einstufungstest zählen erst,
    wenn sie beim Auffrischen einmal bestätigt wurden."""
    if not pr.is_mastered(tid):
        return False
    if not pr.data.get("topics", {}).get(tid, {}).get("placed"):
        return True
    return (pr.data.get("topic_reviews", {}).get(tid, {}).get("stage") or 0) >= 1


def _mastered_level(level):
    return lambda pr: all(_earned(pr, t["id"]) for t in content.topics_for_level(level))


def _best_streak(pr):
    days = sorted(dt.date.fromisoformat(d) for d, x in pr.data.get("history", {}).items() if x > 0)
    best = run = 0
    prev = None
    for d in days:
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best = max(best, run)
        prev = d
    return max(best, pr.streak)


def _games_best(pr):
    return max((r.get("best", 0) for r in pr.data.get("games", {}).values()), default=0)


def _count(key, threshold, field="best", minimum=80):
    return lambda pr: sum(1 for v in pr.data.get(key, {}).values() if (v.get(field) or 0) >= minimum) >= threshold


def _palabra_won(n):
    return lambda pr: sum(1 for v in pr.data.get("palabra", {}).values() if v.get("won")) >= n


# (id, Emoji, Titel, Beschreibung, Bedingung)
ACHIEVEMENTS = [
    ("first_round", "🌱", "Erster Schritt", "Die erste Übungsrunde abgeschlossen",
     lambda pr: any(t.get("attempts") for t in pr.data.get("topics", {}).values())),
    ("perfect", "💯", "Fehlerfrei", "Eine Übungsrunde mit 100 % geschafft", _flag("perfect_round")),
    ("placement", "🧭", "Standort bestimmt", "Den Einstufungstest gemacht",
     lambda pr: bool(pr.data.get("placement")) and not pr.data["placement"].get("skipped")),
    ("streak3", "🔥", "Dranbleiben", "3 Tage in Folge gelernt", lambda pr: _best_streak(pr) >= 3),
    ("streak7", "🔥", "Eine ganze Woche", "7 Tage in Folge gelernt", lambda pr: _best_streak(pr) >= 7),
    ("streak30", "🏆", "Ein Monat am Stück", "30 Tage in Folge gelernt", lambda pr: _best_streak(pr) >= 30),
    ("xp100", "⭐", "Hundert", "100 XP gesammelt", lambda pr: pr.xp >= 100),
    ("xp1000", "🌟", "Tausend", "1.000 XP gesammelt", lambda pr: pr.xp >= 1000),
    ("xp10000", "💫", "Zehntausend", "10.000 XP gesammelt", lambda pr: pr.xp >= 10000),
    ("plan1", "☀️", "Tagwerk", "Den Tagesplan zum ersten Mal geschafft", lambda pr: len(pr.data.get("goal_days", [])) >= 1),
    ("plan10", "🌞", "Gewohnheit", "Den Tagesplan an 10 Tagen geschafft", lambda pr: len(pr.data.get("goal_days", [])) >= 10),
    ("week", "📅", "Wochenziel", "Das Wochenziel zum ersten Mal erreicht", _flag("week_goal")),
    ("a1", "🟢", "A1 geschafft", "Alle A1-Lektionen gemeistert", _mastered_level("A1")),
    ("a2", "🟡", "A2 geschafft", "Alle A2-Lektionen gemeistert", _mastered_level("A2")),
    ("b1", "🟠", "B1 geschafft", "Alle B1-Lektionen gemeistert", _mastered_level("B1")),
    ("b2", "🟣", "B2 geschafft", "Alle B2-Lektionen gemeistert", _mastered_level("B2")),
    ("words50", "📖", "Wortsammler", "50 Wörter gelernt", lambda pr: pr.vocab_learned() >= 50),
    ("words500", "📚", "Bücherwurm", "500 Wörter gelernt", lambda pr: pr.vocab_learned() >= 500),
    ("known100", "🧠", "Langzeitgedächtnis", "100 Wörter sicher im Langzeitgedächtnis", lambda pr: pr.vocab_known() >= 100),
    ("situation1", "💬", "Erste Gespräche", "Eine Alltagssituation geschafft", _count("situations", 1)),
    ("situation10", "🗣️", "Alltagsheld", "10 Alltagssituationen geschafft", _count("situations", 10)),
    ("reading1", "📰", "Leseratte", "Einen Text gelesen und verstanden", _count("readings", 1)),
    ("reading10", "📜", "Vielleser", "10 Texte gelesen und verstanden", _count("readings", 10)),
    ("listen100", "🎧", "Ganz Ohr", "100 Sätze im Hörtraining gehört",
     lambda pr: pr.data.get("listening", {}).get("heard", 0) >= 100),
    ("listen_perfect", "👂", "Perfektes Gehör", "Eine Hörtraining-Runde ohne Fehler", _flag("listen_perfect")),
    ("palabra1", "🟩", "Wortdetektiv", "Die erste Palabra del día gelöst", _palabra_won(1)),
    ("palabra2", "🎯", "Volltreffer", "Die Palabra del día in 2 Versuchen gelöst", _flag("palabra_2")),
    ("palabra10", "🔟", "Rätselprofi", "10 Mal die Palabra del día gelöst", _palabra_won(10)),
    ("memory_perfect", "🃏", "Elefantengedächtnis", "Memory ohne einen einzigen Fehlgriff", _flag("memory_perfect")),
    ("speed20", "⚡", "Blitzschnell", "In einem Speed-Spiel 20 Punkte erreicht", lambda pr: _games_best(pr) >= 20),
]
BY_ID = {a[0]: a for a in ACHIEVEMENTS}


def check(pr):
    """Neu freigeschaltete Erfolge eintragen und zurückgeben."""
    got = pr.data.setdefault("achievements", {})
    new = []
    for aid, emoji, title, desc, cond in ACHIEVEMENTS:
        if aid in got:
            continue
        try:
            ok = cond(pr)
        except Exception:
            ok = False
        if ok:
            got[aid] = dt.date.today().isoformat()
            new.append((aid, emoji, title, desc))
    return new


# ---------------------------------------------------------------------------
# Wochenziel
# ---------------------------------------------------------------------------

def week_days(pr, day=None):
    """Lerntage (mit XP) in der Woche (Mo–So), zu der ``day`` gehört."""
    day = day or dt.date.today()
    monday = day - dt.timedelta(days=day.weekday())
    hist = pr.data.get("history", {})
    return [monday + dt.timedelta(days=i) for i in range(7)
            if hist.get((monday + dt.timedelta(days=i)).isoformat(), 0) > 0]


def week_streak(pr, goal):
    """Wie viele Wochen in Folge das Ziel erreicht wurde (laufende Woche zählt, sobald erreicht)."""
    today = dt.date.today()
    n = 0
    week = today
    if len(week_days(pr, week)) < goal:
        week -= dt.timedelta(days=7)
    while len(week_days(pr, week)) >= goal:
        n += 1
        week -= dt.timedelta(days=7)
    return n
