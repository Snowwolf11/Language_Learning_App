"""Statistik-Seite: Aktivität, Grammatik, Wortschatz, Spiele und Hörtraining auf einen Blick."""

import datetime as dt

from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

from . import content
from .theme import C
from .views import Page
from .widgets import Card, StatCard, LevelBadge, label, button, clear_layout, progress_bar

WEEKS = 18


def _streaks(days):
    """(aktuelle Serie, längste Serie) aus einer Menge von Datums-Strings."""
    ds = sorted(dt.date.fromisoformat(d) for d in days)
    best = run = 0
    prev = None
    for d in ds:
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best = max(best, run)
        prev = d
    cur = run if prev and (dt.date.today() - prev).days <= 1 else 0
    return cur, best


class HeatMap(QWidget):
    """Aktivitätskalender: ein Kästchen pro Tag, Farbe nach XP."""

    def __init__(self, history):
        super().__init__()
        self.history = history
        self.setMinimumHeight(7 * 24 + 22)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        today = dt.date.today()
        start = today - dt.timedelta(days=today.weekday() + 7 * (WEEKS - 1))
        cell = min(24, (self.width() - 30) / WEEKS)
        gap = 3
        p.setPen(QColor(C["muted"]))
        f = p.font()
        f.setPixelSize(10)
        p.setFont(f)
        for i, name in ((0, "Mo"), (2, "Mi"), (4, "Fr"), (6, "So")):
            p.drawText(QRectF(0, i * cell, 24, cell), Qt.AlignVCenter, name)
        mx = max(self.history.values(), default=1) or 1
        p.setPen(Qt.NoPen)
        for w in range(WEEKS):
            for d in range(7):
                day = start + dt.timedelta(days=7 * w + d)
                if day > today:
                    continue
                xp = self.history.get(day.isoformat(), 0)
                if xp <= 0:
                    col = QColor("#F1E8DF")
                else:
                    t = 0.3 + 0.7 * min(1.0, xp / mx)
                    col = QColor(C["accent"])
                    col.setAlphaF(t)
                p.setBrush(col)
                p.drawRoundedRect(QRectF(28 + w * cell, d * cell, cell - gap, cell - gap), 3, 3)
            if (start + dt.timedelta(days=7 * w)).day <= 7:
                p.setPen(QColor(C["muted"]))
                p.drawText(QRectF(28 + w * cell, 7 * cell + 2, 40, 16), Qt.AlignLeft,
                           ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
                           [(start + dt.timedelta(days=7 * w)).month - 1])
                p.setPen(Qt.NoPen)
        p.end()


class BarChart(QWidget):
    """XP pro Tag der letzten 30 Tage."""

    def __init__(self, history, days=30):
        super().__init__()
        today = dt.date.today()
        self.values = [(today - dt.timedelta(days=i), history.get((today - dt.timedelta(days=i)).isoformat(), 0))
                       for i in range(days - 1, -1, -1)]
        self.setMinimumHeight(150)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        n = len(self.values)
        w = self.width() / n
        h = self.height() - 20
        mx = max((v for _, v in self.values), default=0) or 1
        f = p.font()
        f.setPixelSize(10)
        p.setFont(f)
        for i, (day, v) in enumerate(self.values):
            bh = max(3, (h - 14) * v / mx) if v else 3
            col = QColor(C["accent"] if i == n - 1 else "#EFB8A4") if v else QColor("#F1E8DF")
            p.setPen(Qt.NoPen)
            p.setBrush(col)
            p.drawRoundedRect(QRectF(i * w + 2, h - bh, w - 4, bh), 3, 3)
            if (day.weekday() == 0 and i < n - 3) or i == n - 1:
                p.setPen(QColor(C["muted"]))
                bw = 44                                        # Beschriftung innerhalb des Diagramms halten
                x = min(max(0, i * w + w / 2 - bw / 2), self.width() - bw)
                p.drawText(QRectF(x, h + 3, bw, 16), Qt.AlignHCenter, f"{day.day}.{day.month}.")
        p.end()


class StatsView(Page):
    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        prof = self.app.profiles.active
        self.body.addWidget(label("Statistik", "H1"))
        self.body.addWidget(label(f"So lernt {prof['name']} – Überblick über alles, was du bisher geschafft hast."
                                  if prof and prof["name"] else "Überblick über alles, was du bisher geschafft hast.",
                                  "Muted", wrap=True))
        hist = pr.data.get("history", {})
        active_days = {d for d, x in hist.items() if x > 0}
        cur, best = _streaks(active_days)
        acc = pr.accuracy
        row = QHBoxLayout()
        row.setSpacing(16)
        row.addWidget(StatCard("📅", f"{len(active_days)}", "Lerntage"))
        row.addWidget(StatCard("🔥", f"{best}", "längste Serie"))
        row.addWidget(StatCard("✍️", f"{pr.data.get('answered', 0)}", "Aufgaben gelöst"))
        row.addWidget(StatCard("🎯", f"{acc} %" if acc is not None else "–", "Trefferquote"))
        row.addWidget(StatCard("🏅", f"{len(pr.data.get('goal_days', []))}", "Tagespläne geschafft"))
        self.body.addLayout(row)

        # Aktivität
        act = QHBoxLayout()
        act.setSpacing(16)
        c1 = Card()
        c1.lay.addWidget(label("Aktivität", "H2"))
        c1.lay.addWidget(label(f"Die letzten {WEEKS} Wochen – je dunkler, desto mehr XP", "Small"))
        c1.lay.addWidget(HeatMap(hist))
        act.addWidget(c1, 3)
        c2 = Card()
        c2.lay.addWidget(label("XP pro Tag", "H2"))
        last30 = sum(hist.get((dt.date.today() - dt.timedelta(days=i)).isoformat(), 0) for i in range(30))
        c2.lay.addWidget(label(f"Letzte 30 Tage: {last30} XP", "Small"))
        c2.lay.addWidget(BarChart(hist), 1)
        act.addWidget(c2, 2)
        self.body.addLayout(act)

        # Grammatik + Wortschatz
        mid = QHBoxLayout()
        mid.setSpacing(16)
        mid.addWidget(self._grammar(pr), 1)
        mid.addWidget(self._vocab(pr), 1)
        self.body.addLayout(mid)
        bottom = QHBoxLayout()
        bottom.setSpacing(16)
        bottom.addWidget(self._games(pr), 1)
        bottom.addWidget(self._listening(pr), 1)
        self.body.addLayout(bottom)
        self.body.addWidget(self._achievements(pr))
        self.body.addStretch()

    # ---- Grammatik -------------------------------------------------------
    def _grammar(self, pr):
        card = Card()
        card.lay.addWidget(label("📚 Grammatik", "H2"))
        for code, name, _ in content.LEVELS:
            ts = content.topics_for_level(code)
            done = sum(pr.is_mastered(t["id"]) for t in ts)
            r = QHBoxLayout()
            r.addWidget(LevelBadge(code))
            r.addWidget(progress_bar(100 * done / len(ts), mastered=done == len(ts), thin=True), 1)
            r.addWidget(label(f"{done}/{len(ts)}", "Small"))
            card.lay.addLayout(r)
        card.lay.addSpacing(6)
        card.lay.addWidget(label("Hier hakt es noch", "H3"))
        mistakes = {}
        for m in pr.mistakes:
            ex = content.EXERCISE_BY_ID.get(m)
            if ex:
                mistakes[ex["topic"]] = mistakes.get(ex["topic"], 0) + 1
        weak = []
        for t in content.TOPICS:
            acc, n = pr.topic_accuracy(t["id"])
            if (acc is not None and n >= 8 and acc < 85) or mistakes.get(t["id"]):
                weak.append((acc if acc is not None and n >= 8 else 100, -mistakes.get(t["id"], 0), t, acc, n))
        weak.sort(key=lambda x: (x[0], x[1]))
        if not weak:
            card.lay.addWidget(label("Keine Schwachstellen gefunden – sobald dir in einer Lektion Fehler passieren, "
                                     "siehst du sie hier.", "Small", wrap=True))
        for _, _, t, acc, n in weak[:5]:
            r = QHBoxLayout()
            r.addWidget(label(f"{t['icon']}  {t['title']}"), 1)
            info = []
            if acc is not None and n >= 8:
                info.append(f"{acc} % richtig")
            if mistakes.get(t["id"]):
                info.append(f"{mistakes[t['id']]} offene Fehler")
            r.addWidget(label(" · ".join(info), "Small"))
            r.addWidget(button("Üben", "Ghost", lambda _=False, tid=t["id"]: self.app.start_topic_quiz(tid)))
            card.lay.addLayout(r)
        due = pr.topics_due()
        rev = pr.data.get("topic_reviews", {})
        upcoming = sorted((r["due"], tid) for tid, r in rev.items() if tid in content.TOPIC_BY_ID)
        if upcoming:
            nxt = [content.TOPIC_BY_ID[tid]["title"] for d, tid in upcoming[:3]]
            card.lay.addWidget(label(f"🧠 Zum Auffrischen fällig: {len(due)} · als Nächstes: " + ", ".join(nxt),
                                     "Small", wrap=True))
        card.lay.addStretch()
        return card

    # ---- Wortschatz ------------------------------------------------------
    def _vocab(self, pr):
        from .vocab import model as vm
        card = Card()
        card.lay.addWidget(label("📖 Wortschatz", "H2"))
        v = pr.data.get("vocab", {})
        boxes = {b: sum(1 for s in v.values() if s["box"] == b) for b in range(1, 6)}
        card.lay.addWidget(label(f"{len(v)} Wörter gelernt · {pr.vocab_known()} sicher im Langzeitgedächtnis · "
                                 f"{len(pr.vocab_due())} heute fällig", "Small", wrap=True))
        names = {1: "Box 1 · morgen", 2: "Box 2 · in 3 Tagen", 3: "Box 3 · in 7 Tagen",
                 4: "Box 4 · in 3 Wochen", 5: "Box 5 · in 2 Monaten"}
        mx = max(boxes.values(), default=0) or 1
        for b in range(1, 6):
            r = QHBoxLayout()
            lab = label(names[b], "Small")
            lab.setFixedWidth(150)
            r.addWidget(lab)
            r.addWidget(progress_bar(100 * boxes[b] / mx, mastered=b >= pr.VOCAB_KNOWN_BOX, thin=True), 1)
            r.addWidget(label(str(boxes[b]), "Small"))
            card.lay.addLayout(r)
        card.lay.addSpacing(6)
        card.lay.addWidget(label("Gelernt pro Stufe", "H3"))
        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        for lv in range(1, 11):
            words = [w["es"] for les in vm.LESSONS_BY_LEVEL[lv] for w in les["words"]]
            n = sum(1 for w in words if w in v)
            r, c = (lv - 1) % 5, (lv - 1) // 5
            grid.addWidget(label(f"Stufe {lv}", "Small"), r, c * 3)
            grid.addWidget(progress_bar(100 * n / max(1, len(words)), mastered=n == len(words), thin=True), r, c * 3 + 1)
            grid.addWidget(label(f"{n}/{len(words)}", "Small"), r, c * 3 + 2)
        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(4, 1)
        card.lay.addLayout(grid)
        card.lay.addStretch()
        return card

    # ---- Spiele ----------------------------------------------------------
    def _games(self, pr):
        from .games import GAMES
        from .games.extra_pages import palabra_stats, SIZES, THEMES
        card = Card()
        card.lay.addWidget(label("🎮 Spiele", "H2"))
        recs = pr.data.get("games", {})
        for g in GAMES:
            best_t = max((r.get("best", 0) for k, r in recs.items() if k.startswith(f"{g.key}:timed:")), default=0)
            best_s = max((r.get("best", 0) for k, r in recs.items() if k.startswith(f"{g.key}:survival:")), default=0)
            plays = sum(r.get("plays", 0) for k, r in recs.items() if k.startswith(f"{g.key}:"))
            r = QHBoxLayout()
            r.addWidget(label(f"{g.icon}  {g.title}"), 1)
            r.addWidget(label(f"⏱ {best_t or '–'}   ·   ♾ {best_s or '–'}   ·   {plays}× gespielt", "Small"))
            card.lay.addLayout(r)
        s = palabra_stats(pr)
        r = QHBoxLayout()
        r.addWidget(label("🟩  Palabra del día"), 1)
        r.addWidget(label(f"{s['played']} gespielt · {round(100 * s['won'] / s['played']) if s['played'] else 0} % "
                          f"gelöst · Serie {s['streak']} (beste {s['best']})", "Small"))
        card.lay.addLayout(r)
        mem = pr.data.get("memory", {})
        bests = [f"{n} Paare: {min(r['best'] for k, r in mem.items() if k.startswith(f'{n}:'))} Züge"
                 for n, _, _ in SIZES if any(k.startswith(f"{n}:") for k in mem)]
        r = QHBoxLayout()
        r.addWidget(label("🃏  Memory"), 1)
        r.addWidget(label(" · ".join(bests) if bests else "noch nicht gespielt", "Small"))
        card.lay.addLayout(r)
        card.lay.addStretch()
        return card

    def _listening(self, pr):
        card = Card()
        card.lay.addWidget(label("🎧 Hörtraining", "H2"))
        st = pr.data.get("listening", {})
        if not st.get("heard"):
            card.lay.addWidget(label("Noch keine Sätze gehört.", "Small"))
            card.lay.addWidget(button("Hörtraining starten", "Secondary", lambda: self.app.open_listening()),
                               0, Qt.AlignLeft)
        else:
            q = round(100 * st["correct"] / st["heard"])
            card.lay.addWidget(label(f"{st['heard']} Sätze gehört · {st['correct']} richtig ({q} %)", "Small"))
            card.lay.addWidget(progress_bar(q, mastered=q >= 80, thin=True))
            from .listening import POOL
            card.lay.addWidget(label(f"{len(st.get('ok', []))} von {len(POOL)} verschiedenen Sätzen verstanden",
                                     "Small"))
        card.lay.addStretch()
        return card

    def _achievements(self, pr):
        from .achievements import ACHIEVEMENTS
        card = Card()
        got = pr.data.get("achievements", {})
        card.lay.addWidget(label(f"🏅 Erfolge · {len(got)} von {len(ACHIEVEMENTS)}", "H2"))
        grid = QGridLayout()
        grid.setSpacing(10)
        cols = 3
        for i, (aid, emoji, title, desc, _) in enumerate(ACHIEVEMENTS):
            w = QWidget()
            w.setObjectName("Achievement")
            w.setProperty("got", "true" if aid in got else "false")
            w.setAttribute(Qt.WA_StyledBackground, True)
            lay = QHBoxLayout(w)
            lay.setContentsMargins(12, 8, 12, 8)
            ic = label(emoji if aid in got else "🔒", "AchIcon")
            lay.addWidget(ic)
            col = QVBoxLayout()
            col.setSpacing(0)
            col.addWidget(label(title, "H3"))
            col.addWidget(label(desc + (f" · {got[aid]}" if aid in got else ""), "Small", wrap=True))
            lay.addLayout(col, 1)
            grid.addWidget(w, i // cols, i % cols)
        for c in range(cols):
            grid.setColumnStretch(c, 1)
        card.lay.addLayout(grid)
        return card

