"""Die einzelnen Seiten der App."""

import datetime as dt
import random
import re
import unicodedata

from PySide6.QtCore import Qt, QEvent, QTimer
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QScrollArea, QLineEdit,
    QTextBrowser, QFrame, QMessageBox, QSizePolicy,
)

from . import content
from .progress import MASTERED, XP_CORRECT, XP_ALMOST, XP_PERFECT_BONUS
from .theme import C, LESSON_CSS
from .widgets import (
    Card, ClickableCard, LevelBadge, StatusChip, StatCard, ProgressRing, WeekChart,
    label, button, repolish, clear_layout, progress_bar, hline,
)


# --------------------------------------------------------------------------
# Hilfsfunktionen für die Antwortprüfung
# --------------------------------------------------------------------------

from .textcheck import check_answer  # noqa: E402,F401


BLANK = f"<span style='color:{C['accent']}'>＿＿＿</span>"


def render_question(ex, filled=None, ok=True):
    q = ex["q"]
    if "___" in q:
        if filled is None:
            q = q.replace("___", BLANK)
        else:
            color = C["ok"] if ok else C["bad"]
            q = q.replace("___", f"<span style='color:{color}'><u>{filled}</u></span>")
    return q


# --------------------------------------------------------------------------
# Basis
# --------------------------------------------------------------------------

def daily_extras(app, col):
    """Gemeinsam für Ergebnisseiten: Glückwunsch zum geschafften Tagesplan bzw. „Weiter mit dem Tagesplan“."""
    from PySide6.QtCore import Qt as _Qt
    if app.pop_celebration():
        b = label(f"🎉  Tagesplan geschafft – +{app.progress.DAILY_BONUS} XP Bonus!", "DailyDone")
        b.setAlignment(_Qt.AlignCenter)
        col.addWidget(b)
    elif app.daily_pending():
        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(button("▶  Weiter mit dem Tagesplan", "Primary", app.continue_daily))
        row.addStretch()
        col.addLayout(row)


class Page(QWidget):
    """Seite mit scrollbarem Inhalt und einheitlichen Abständen."""

    def __init__(self, app, scroll=True, max_width=None):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        inner = QWidget()
        inner.setObjectName("PageInner")
        self.body = QVBoxLayout(inner)
        self.body.setContentsMargins(44, 36, 44, 36)
        self.body.setSpacing(18)
        if max_width:
            inner.setMaximumWidth(max_width)
        if scroll:
            sa = QScrollArea()
            sa.setWidgetResizable(True)
            sa.setFrameShape(QFrame.NoFrame)
            sa.setWidget(inner)
            outer.addWidget(sa)
        else:
            outer.addWidget(inner)

    def refresh(self):
        pass


def _greeting():
    h = dt.datetime.now().hour
    if h < 12:
        return "¡Buenos días!", "Guten Morgen"
    if h < 20:
        return "¡Buenas tardes!", "Guten Tag"
    return "¡Buenas noches!", "Guten Abend"


# --------------------------------------------------------------------------
# Startseite
# --------------------------------------------------------------------------

class DashboardView(Page):
    def __init__(self, app):
        super().__init__(app)

    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        es, de = _greeting()

        head = QVBoxLayout()
        head.setSpacing(2)
        prof = self.app.profiles.active
        name = prof["name"] if prof else ""
        head.addWidget(label(f"{es[:-1]}, {name}! 👋" if name else f"{es} 👋", "H1"))
        head.addWidget(label(f"{de}! Schön, dass du da bist – lass uns weiter Spanisch lernen.", "Muted"))
        self.body.addLayout(head)

        # Kennzahlen
        stats = QHBoxLayout()
        stats.setSpacing(16)
        acc = pr.accuracy
        stats.addWidget(StatCard("🔥", f"{pr.streak}", "Tage in Folge"))
        stats.addWidget(StatCard("⭐️", f"{pr.xp}", "Erfahrungspunkte"))
        stats.addWidget(StatCard("🏆", f"{pr.mastered_count()} / {len(content.TOPICS)}", "Themen gemeistert"))
        stats.addWidget(StatCard("🎯", f"{acc} %" if acc is not None else "–", "Trefferquote"))
        stats.addWidget(StatCard("📖", f"{pr.vocab_learned()}", "Wörter gelernt"))
        self.body.addLayout(stats)

        # Weiterlernen + Woche
        row = QHBoxLayout()
        row.setSpacing(16)
        row.addWidget(self._hero(), 3)
        week = Card()
        from .achievements import week_days, week_streak
        goal = int(pr.setting("week_goal", 5))
        done = len(week_days(pr))
        wh = QHBoxLayout()
        wh.addWidget(label("Diese Woche", "H2"))
        wh.addStretch()
        wh.addWidget(label(("✅ " if done >= goal else "") + f"Wochenziel {min(done, goal)} / {goal} Tage",
                           "DailyCount"))
        week.lay.addLayout(wh)
        streak = week_streak(pr, goal)
        week.lay.addWidget(label("●" * min(done, goal) + "○" * max(0, goal - done)
                                 + (f"   ·   {streak} Woche{'n' if streak != 1 else ''} in Folge" if streak else ""),
                                 "WeekDots"))
        week.lay.addWidget(label("Erfahrungspunkte pro Tag", "Small"))
        week.lay.addWidget(WeekChart(pr.week()), 1)
        row.addWidget(week, 2)
        self.body.addLayout(row)

        # Niveaus + Fehler
        row2 = QHBoxLayout()
        row2.setSpacing(16)
        levels = Card()
        levels.lay.addWidget(label("Dein Fortschritt", "H2"))
        for code, name, _color in content.LEVELS:
            topics = content.topics_for_level(code)
            done = pr.mastered_count(code)
            line = QHBoxLayout()
            line.setSpacing(12)
            line.addWidget(LevelBadge(code))
            line.addWidget(label(name, "H3"))
            line.addStretch()
            line.addWidget(label(f"{done} von {len(topics)} gemeistert", "Muted"))
            levels.lay.addSpacing(4)
            levels.lay.addLayout(line)
            levels.lay.addWidget(progress_bar(100 * done / len(topics), mastered=done == len(topics)))
        levels.lay.addStretch()
        row2.addWidget(levels, 3)

        review = Card()
        n = len(pr.mistakes)
        review.lay.addWidget(label("Fehlertraining", "H2"))
        if n:
            review.lay.addWidget(label(
                f"Du hast <b>{n}</b> Aufgabe{'n' if n != 1 else ''} gesammelt, bei denen du dich vertan hast. "
                "Wiederhole sie, bis sie sitzen!", "Muted", wrap=True, rich=True))
            review.lay.addStretch()
            review.lay.addWidget(button(f"🔁  {n} Fehler wiederholen", "Secondary", self.app.start_review))
        else:
            review.lay.addWidget(label(
                "Keine offenen Fehler – sehr gut! Falsche Antworten landen automatisch hier, "
                "damit du sie später gezielt üben kannst.", "Muted", wrap=True))
            review.lay.addStretch()
            review.lay.addWidget(button("🎲  Gemischtes Quiz", "Secondary", lambda: self.app.start_mixed(None)))
        due = len(pr.vocab_due())
        if due:
            review.lay.addWidget(button(f"📖  {due} Vokabeln wiederholen", "Primary", self.app.start_vocab_review))
        row2.addWidget(review, 2)
        self.body.addLayout(row2)
        self.body.addStretch()

    def _hero(self):
        """Tagesplan „Heute lernen“ – ersetzt die frühere „Weiter lernen“-Karte."""
        from . import daily
        pr = self.app.progress
        d = self.app.ensure_daily()
        steps = d["steps"]
        done = [s for s in steps if s["key"] in d["done"]]
        hero = Card(name="HeroCard", padding=24, spacing=8)
        top = QHBoxLayout()
        top.addWidget(label("HEUTE LERNEN", "Small"))
        top.addStretch()
        top.addWidget(label(f"{len(done)} / {len(steps)} erledigt", "DailyCount"))
        hero.lay.addLayout(top)
        bar = progress_bar(100 * len(done) / max(1, len(steps)), mastered=d["bonus"], thin=True)
        hero.lay.addWidget(bar)
        hero.lay.addSpacing(4)
        if not steps:
            hero.lay.addWidget(label("Für heute gibt es nichts Neues – spiel eine Runde oder mach ein "
                                     "gemischtes Quiz.", "Muted", wrap=True))
        for s in steps:
            icon, title, detail = daily.describe(s)
            ok = s["key"] in d["done"]
            row = QHBoxLayout()
            row.setSpacing(12)
            ic = label("✅" if ok else icon, "DailyIcon")
            ic.setFixedWidth(34)
            row.addWidget(ic)
            txt = QVBoxLayout()
            txt.setSpacing(0)
            t = label(title, "DailyTitleDone" if ok else "DailyTitle")
            txt.addWidget(t)
            dl = label(detail, "Small", wrap=True)
            txt.addWidget(dl)
            row.addLayout(txt, 1)
            if not ok:
                row.addWidget(button("Starten", "Secondary", lambda _=False, st=s: self.app.start_daily_step(st)))
            hero.lay.addLayout(row)
        hero.lay.addStretch()
        btns = QHBoxLayout()
        btns.setSpacing(10)
        if d["bonus"] or not steps:
            if steps:
                hero.lay.addWidget(label(f"🎉  Tagesplan geschafft – +{pr.DAILY_BONUS} XP Bonus! "
                                         "¡Hasta mañana!", "DailyDone", wrap=True))
            btns.addWidget(button("🟩 Palabra del día", "Secondary", lambda: self.app.open_extra_game("palabra")))
            btns.addWidget(button("🎮 Spiele", "Secondary", lambda: self.app.go("games")))
        else:
            nxt = next(s for s in steps if s["key"] not in d["done"])
            label_ = "Tagesplan starten" if not done else f"Weiter: {daily.describe(nxt)[1]}"
            btns.addWidget(button(f"▶  {label_}", "Primary", self.app.continue_daily))
        btns.addStretch()
        hero.lay.addLayout(btns)
        return hero


# --------------------------------------------------------------------------
# Lektionsübersicht
# --------------------------------------------------------------------------

class LessonsView(Page):
    COLS = 3

    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        top = QHBoxLayout()
        top.addWidget(label("Lektionen", "H1"))
        top.addStretch()
        top.addWidget(button("🔎  Grammatik durchsuchen", "Secondary", self.app.open_reference), 0, Qt.AlignBottom)
        self.body.addLayout(top)
        self.body.addWidget(label("Wähle ein Thema. Jede Lektion erklärt die Regel auf Deutsch – "
                                  "danach festigst du sie mit Übungen.", "Muted", wrap=True))
        for code, name, _c in content.LEVELS:
            topics = content.topics_for_level(code)
            head = QHBoxLayout()
            head.setSpacing(10)
            head.addWidget(LevelBadge(code))
            head.addWidget(label(name, "H2"))
            head.addStretch()
            head.addWidget(label(f"{pr.mastered_count(code)} / {len(topics)} gemeistert", "Muted"))
            self.body.addSpacing(10)
            self.body.addLayout(head)
            grid = QGridLayout()
            grid.setSpacing(16)
            for i, t in enumerate(topics):
                grid.addWidget(self._card(t), i // self.COLS, i % self.COLS)
            for c in range(self.COLS):
                grid.setColumnStretch(c, 1)
            self.body.addLayout(grid)
        self.body.addStretch()

    def _card(self, t):
        pr = self.app.progress
        status = pr.status(t["id"])
        card = ClickableCard(padding=18, spacing=6)
        card.setMinimumHeight(170)
        top = QHBoxLayout()
        top.addWidget(label(t["icon"], "Emoji"))
        top.addStretch()
        top.addWidget(StatusChip(status))
        card.lay.addLayout(top)
        card.lay.addWidget(label(t["title"], "H3", wrap=True))
        sub = label(t["subtitle"], "Muted", wrap=True)
        card.lay.addWidget(sub)
        card.lay.addStretch()
        best = pr.best(t["id"])
        card.lay.addWidget(progress_bar(best or 0, mastered=status == "mastered", thin=True))
        info = f"Bestes Ergebnis: {best} %" if best is not None else f"{len(t['exercises'])} Übungen"
        card.lay.addWidget(label(info, "Small"))
        card.clicked.connect(lambda tid=t["id"]: self.app.open_lesson(tid))
        return card


# --------------------------------------------------------------------------
# Einzelne Lektion
# --------------------------------------------------------------------------

class LessonView(Page):
    def __init__(self, app):
        super().__init__(app, scroll=False)
        self.topic = None
        self.body.setSpacing(14)

        self.back = button("←  Alle Lektionen", "Ghost", lambda: self.app.go("lessons"))
        self.body.addWidget(self.back, 0, Qt.AlignLeft)

        head = QHBoxLayout()
        head.setSpacing(14)
        self.icon = label("", "Emoji")
        self.icon.setStyleSheet("font-size: 40px;")
        head.addWidget(self.icon)
        titles = QVBoxLayout()
        titles.setSpacing(2)
        self.title = label("", "H1")
        self.subtitle = label("", "Muted")
        titles.addWidget(self.title)
        titles.addWidget(self.subtitle)
        head.addLayout(titles, 1)
        self.badge_holder = QHBoxLayout()
        head.addLayout(self.badge_holder)
        self.body.addLayout(head)

        card = Card(padding=10)
        self.browser = QTextBrowser()
        self.browser.setProperty("base_css", LESSON_CSS)
        self.browser.document().setDefaultStyleSheet(LESSON_CSS)
        self.browser.document().setDocumentMargin(18)
        self.browser.setOpenLinks(False)
        self.browser.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        card.lay.addWidget(self.browser)
        self.body.addWidget(card, 1)

        bottom = QHBoxLayout()
        self.info = label("", "Muted")
        bottom.addWidget(self.info)
        bottom.addStretch()
        self.start = button("Übungen starten  →", "Primary", self._start)
        bottom.addWidget(self.start)
        self.body.addLayout(bottom)

    def show_topic(self, topic_id):
        t = content.TOPIC_BY_ID[topic_id]
        self.topic = t
        self.icon.setText(t["icon"])
        self.title.setText(t["title"])
        self.subtitle.setText(t["subtitle"])
        clear_layout(self.badge_holder)
        self.badge_holder.addWidget(LevelBadge(t["level"]))
        self.browser.setHtml(t["html"])
        self.browser.verticalScrollBar().setValue(0)
        n = len(t["exercises"])
        best = self.app.progress.best(topic_id)
        per_round = min(n, 12)
        txt = f"{per_round} Aufgaben pro Runde (aus {n}) · ca. {max(2, round(per_round * 0.4))} Minuten"
        if best is not None:
            txt += f" · bestes Ergebnis {best} %"
        self.info.setText(txt)
        self.app.progress.mark_read(topic_id)

    def _start(self):
        if self.topic:
            self.app.start_topic_quiz(self.topic["id"])


# --------------------------------------------------------------------------
# Quiz
# --------------------------------------------------------------------------

ACCENT_KEYS = ["á", "é", "í", "ó", "ú", "ñ", "ü", "¿", "¡"]


class QuizView(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        self.setFocusPolicy(Qt.StrongFocus)
        self.exercises = []
        self.idx = 0
        self.answered = False
        self.results = []      # (exercise, result, user_answer)
        self.xp = 0
        self.mode = "topic"
        self.topic_id = None
        self.title = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(36, 22, 36, 24)
        root.setSpacing(0)

        # obere Leiste
        top = QHBoxLayout()
        top.setSpacing(16)
        top.addWidget(button("✕  Beenden", "Ghost", self._quit))
        self.bar = progress_bar(0)
        top.addWidget(self.bar, 1)
        self.counter = label("", "Muted")
        top.addWidget(self.counter)
        self.xp_label = label("", "H3")
        self.xp_label.setStyleSheet(f"color:{C['warn']};")
        top.addWidget(self.xp_label)
        root.addLayout(top)

        # Inhalt in einer zentrierten Spalte
        center = QHBoxLayout()
        center.addStretch(1)
        col = QWidget()
        col.setMaximumWidth(780)
        col.setMinimumWidth(520)
        col.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.col = QVBoxLayout(col)
        self.col.setContentsMargins(0, 34, 0, 0)
        self.col.setSpacing(14)
        center.addWidget(col, 6)
        center.addStretch(1)
        root.addLayout(center, 1)

        meta = QHBoxLayout()
        meta.setSpacing(10)
        self.badge_holder = QHBoxLayout()
        meta.addLayout(self.badge_holder)
        self.topic_label = label("", "Muted")
        meta.addWidget(self.topic_label)
        meta.addStretch()
        self.translate_btn = button("🇩🇪  Übersetzung", "Toggle", self._toggle_translation)
        self.translate_btn.setCheckable(True)
        self.translate_btn.setToolTip("Deutsche Übersetzung ein-/ausblenden (Taste T)")
        meta.addWidget(self.translate_btn)
        self.col.addLayout(meta)

        self.instruction = label("", "Small")
        self.col.addWidget(self.instruction)
        self.question = label("", wrap=True, rich=True)
        self.question.setStyleSheet("font-size: 25px; font-weight: 700; line-height: 130%;")
        self.question.setMinimumHeight(70)
        self.col.addWidget(self.question)
        self.translation = label("", "Translation", wrap=True)
        self.translation.hide()
        self.col.addWidget(self.translation)
        self.col.addSpacing(6)

        # Multiple Choice
        self.options_box = QWidget()
        self.options = QVBoxLayout(self.options_box)
        self.options.setContentsMargins(0, 0, 0, 0)
        self.options.setSpacing(10)
        self.col.addWidget(self.options_box)

        # Lückentext
        self.gap_box = QWidget()
        g = QVBoxLayout(self.gap_box)
        g.setContentsMargins(0, 0, 0, 0)
        g.setSpacing(10)
        self.entry = QLineEdit()
        self.entry.setObjectName("Answer")
        self.entry.setPlaceholderText("Deine Antwort …")
        self.entry.installEventFilter(self)
        self.entry.textChanged.connect(self._update_check_enabled)
        g.addWidget(self.entry)
        keys = QHBoxLayout()
        keys.setSpacing(6)
        for ch in ACCENT_KEYS:
            keys.addWidget(button(ch, "Key", lambda _=False, c=ch: self._insert(c)))
        keys.addStretch()
        self.reveal = button("Lösung zeigen", "Ghost", self._reveal)
        keys.addWidget(self.reveal)
        g.addLayout(keys)
        self.col.addWidget(self.gap_box)

        # Feedback
        self.feedback = QFrame()
        self.feedback.setObjectName("Feedback")
        fb = QVBoxLayout(self.feedback)
        fb.setContentsMargins(20, 16, 20, 16)
        fb.setSpacing(6)
        self.fb_title = label("", "FeedbackTitle")
        self.fb_text = label("", wrap=True, rich=True)
        self.fb_text.setStyleSheet("font-size: 15px;")
        fb.addWidget(self.fb_title)
        fb.addWidget(self.fb_text)
        self.col.addWidget(self.feedback)
        self.col.addStretch()

        # untere Leiste
        bottom = QHBoxLayout()
        self.hint = label("", "Small")
        bottom.addWidget(self.hint)
        bottom.addStretch()
        self.action = button("Prüfen", "Primary", self._action)
        self.action.setMinimumWidth(170)
        bottom.addWidget(self.action)
        root.addLayout(bottom)

    # ---- Start -----------------------------------------------------------
    def start(self, exercises, mode="topic", topic_id=None, title=""):
        self.exercises = list(exercises)
        self.mode = mode
        self.topic_id = topic_id
        self.title = title
        self.idx = 0
        self.results = []
        self.xp = 0
        self._show()

    def _show(self):
        ex = self.exercises[self.idx]
        n = len(self.exercises)
        self.answered = False
        self.bar.setValue(int(100 * self.idx / n))
        self.counter.setText(f"{self.idx + 1} / {n}")
        self.xp_label.setText(f"⭐️ {self.xp}")
        t = content.TOPIC_BY_ID[ex["topic"]]
        clear_layout(self.badge_holder)
        self.badge_holder.addWidget(LevelBadge(t["level"]))
        self.topic_label.setText(t["title"] if self.mode == "topic" else f"{self.title} · {t['title']}")
        self.question.setText(render_question(ex))
        self.feedback.hide()
        self.translate_btn.setChecked(bool(self.app.progress.setting("show_translation", False)))
        self._update_translation()

        if ex["type"] == "mc":
            self.instruction.setText("WÄHLE DIE RICHTIGE ANTWORT")
            self.gap_box.hide()
            self.options_box.show()
            clear_layout(self.options)
            self.option_buttons = []
            opts = [o for o in ex["options"] if o != content.NO_ART]
            random.shuffle(opts)                     # „kein Artikel“ steht immer zuletzt
            if content.NO_ART in ex["options"]:
                opts.append(content.NO_ART)
            for i, opt in enumerate(opts):
                b = button(f"{i + 1}    {opt}", "Option", lambda _=False, o=opt: self._choose(o))
                b.setProperty("value", opt)
                b.setProperty("state", "")
                self.options.addWidget(b)
                self.option_buttons.append(b)
            self.action.hide()
            self.hint.setText(f"Tipp: Tasten 1–{len(opts)} zum Auswählen")
            self.setFocus()
        else:
            self.instruction.setText("ERGÄNZE DIE LÜCKE")
            self.options_box.hide()
            self.gap_box.show()
            self.entry.clear()
            self.entry.setEnabled(True)
            self.entry.setProperty("state", "")
            repolish(self.entry)
            self.reveal.show()
            self.action.setText("Prüfen")
            self.action.show()
            self._update_check_enabled()
            self.hint.setText("Tipp: Enter zum Prüfen · Akzente über die Tasten unten")
            QTimer.singleShot(0, self.entry.setFocus)

    # ---- Übersetzung -----------------------------------------------------
    def _toggle_translation(self):
        self.app.progress.set_setting("show_translation", self.translate_btn.isChecked())
        self._update_translation()

    def _update_translation(self):
        ex = self.exercises[self.idx] if self.exercises else None
        de = ex.get("de") if ex else None
        on = self.translate_btn.isChecked()
        if on and de:
            self.translation.setText(("📖  " if "=" in de else "🇩🇪  ") + de)
            self.translation.show()
        else:
            self.translation.hide()

    # ---- Eingaben --------------------------------------------------------
    def _insert(self, ch):
        self.entry.insert(ch)
        self.entry.setFocus()

    def _update_check_enabled(self):
        if not self.answered:
            self.action.setEnabled(bool(self.entry.text().strip()))

    def eventFilter(self, obj, event):
        if obj is self.entry and event.type() == QEvent.KeyPress and event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self._action()
            return True
        return super().eventFilter(obj, event)

    def keyPressEvent(self, e):
        if not self.exercises:
            return super().keyPressEvent(e)
        if e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space):
            if self.answered:
                self._next()
            return
        ex = self.exercises[self.idx]
        if ex["type"] == "mc" and not self.answered and Qt.Key_1 <= e.key() <= Qt.Key_9:
            i = e.key() - Qt.Key_1
            if i < len(self.option_buttons):
                self._choose(self.option_buttons[i].property("value"))
            return
        if e.key() == Qt.Key_T:
            self.translate_btn.toggle()
            self._toggle_translation()
            return
        if e.key() == Qt.Key_Escape:
            self._quit()
            return
        super().keyPressEvent(e)

    def _action(self):
        if self.answered:
            self._next()
        else:
            ex = self.exercises[self.idx]
            if ex["type"] == "gap" and self.entry.text().strip():
                self._check_gap()

    # ---- Auswertung ------------------------------------------------------
    def _choose(self, value):
        if self.answered:
            return
        ex = self.exercises[self.idx]
        ok = value == ex["answer"]
        for b in self.option_buttons:
            v = b.property("value")
            if v == ex["answer"]:
                b.setProperty("state", "correct")
            elif v == value:
                b.setProperty("state", "wrong")
            else:
                b.setProperty("state", "dim")
            b.setCursor(Qt.ArrowCursor)
            repolish(b)
        self._resolve("correct" if ok else "wrong", value)

    def _check_gap(self):
        ex = self.exercises[self.idx]
        user = self.entry.text().strip()
        res = check_answer(user, ex["answer"])
        self.entry.setProperty("state", res)
        repolish(self.entry)
        self._resolve(res, user)

    def _reveal(self):
        if self.answered:
            return
        self.entry.setProperty("state", "wrong")
        repolish(self.entry)
        self._resolve("wrong", "")

    def _resolve(self, res, user):
        ex = self.exercises[self.idx]
        self.answered = True
        self.results.append((ex, res, user))
        self.app.progress.record_answer(ex["id"], res != "wrong")
        from . import sounds
        sounds.play(self.app, "bad" if res == "wrong" else "ok")
        if res == "correct":
            self.xp += XP_CORRECT
        elif res == "almost":
            self.xp += XP_ALMOST
        self.xp_label.setText(f"⭐️ {self.xp}")

        correct = ex["answer"] if ex["type"] == "mc" else ex["answer"][0]
        if ex["type"] == "gap":
            self.entry.setEnabled(False)
            self.reveal.hide()
            self.question.setText(render_question(ex, correct, True))

        if res == "correct":
            title, kind, color = random.choice(["¡Correcto!", "¡Muy bien!", "¡Perfecto!", "¡Genial!"]) + "  ✓", "ok", C["ok"]
            text = ex["explain"]
        elif res == "almost":
            title, kind, color = "Fast richtig – achte auf die Akzente!", "almost", C["warn"]
            text = f"Richtig geschrieben: <b>{correct}</b><br>{ex['explain']}"
        else:
            title, kind, color = "Leider falsch", "bad", C["bad"]
            text = f"Richtige Antwort: <b>{correct}</b><br>{ex['explain']}"
        self.fb_title.setText(title)
        self.fb_title.setStyleSheet(f"color:{color};")
        self.fb_text.setText(text)
        self.feedback.setProperty("kind", kind)
        repolish(self.feedback)
        self.feedback.show()

        last = self.idx == len(self.exercises) - 1
        self.action.setText("Ergebnis anzeigen  →" if last else "Weiter  →")
        self.action.setEnabled(True)
        self.action.show()
        self.hint.setText("Tipp: Enter für weiter")
        self.setFocus()

    def _next(self):
        if self.idx + 1 < len(self.exercises):
            self.idx += 1
            self._show()
        else:
            self._finish()

    def _finish(self):
        n = len(self.results)
        good = sum(1 for _, r, _ in self.results if r != "wrong")
        percent = round(100 * good / n) if n else 0
        if n and good == n:
            self.xp += XP_PERFECT_BONUS
            if n >= 6:
                from .achievements import set_flag
                set_flag(self.app.progress, "perfect_round")
        self.app.progress.finish_session(self.topic_id if self.mode == "topic" else None, percent, self.xp)
        self.app.show_results(self.results, percent, self.xp, self.mode, self.topic_id)

    def _quit(self):
        if self.results:
            r = QMessageBox.question(self, "Übung beenden?",
                                     "Möchtest du die Übung wirklich beenden?\n"
                                     "Deine Antworten bis hierhin werden für das Fehlertraining gespeichert.")
            if r != QMessageBox.Yes:
                return
            self.app.progress.save()
        self.exercises = []
        self.app.go_back_from_quiz(self.mode, self.topic_id)


# --------------------------------------------------------------------------
# Ergebnis
# --------------------------------------------------------------------------

class ResultView(Page):
    def __init__(self, app):
        super().__init__(app)

    def show_results(self, results, percent, xp, mode, topic_id):
        clear_layout(self.body)
        self.body.setContentsMargins(44, 40, 44, 40)

        wrap = QHBoxLayout()
        wrap.addStretch(1)
        col_w = QWidget()
        col_w.setMaximumWidth(720)
        col = QVBoxLayout(col_w)
        col.setSpacing(16)
        wrap.addWidget(col_w, 4)
        wrap.addStretch(1)
        self.body.addLayout(wrap)

        color = C["ok"] if percent >= MASTERED else (C["saffron"] if percent >= 50 else C["accent"])
        ring = ProgressRing(percent, size=180, color=color)
        col.addWidget(ring, 0, Qt.AlignHCenter)
        if percent >= 90:
            title, sub = "¡Excelente! 🎉", "Hervorragend – das sitzt!"
        elif percent >= MASTERED:
            title, sub = "¡Muy bien! 💪", "Thema gemeistert. Weiter so!"
        elif percent >= 50:
            title, sub = "¡Bien! 🙂", f"Guter Anfang. Ab {MASTERED} % gilt das Thema als gemeistert."
        else:
            title, sub = "¡Ánimo! 🌱", "Lies die Lektion noch einmal und versuch es erneut – Übung macht den Meister."
        t = label(title, "H1")
        t.setAlignment(Qt.AlignCenter)
        col.addWidget(t)
        s = label(sub, "Muted", wrap=True)
        s.setAlignment(Qt.AlignCenter)
        col.addWidget(s)

        good = sum(1 for _, r, _ in results if r != "wrong")
        stats = QHBoxLayout()
        stats.setSpacing(14)
        stats.addWidget(StatCard("✅", f"{good} / {len(results)}", "richtige Antworten"))
        stats.addWidget(StatCard("⭐️", f"+{xp}", "Erfahrungspunkte" + (" (inkl. Bonus)" if good == len(results) else "")))
        col.addLayout(stats)

        # Buttons
        btns = QHBoxLayout()
        btns.setSpacing(10)
        btns.addStretch()
        if mode == "topic":
            btns.addWidget(button("Nochmal üben", "Secondary", lambda: self.app.start_topic_quiz(topic_id)))
            btns.addWidget(button("Zur Lektion", "Secondary", lambda: self.app.open_lesson(topic_id)))
            nxt = content.next_topic(topic_id)
            if percent >= MASTERED and nxt:
                btns.addWidget(button(f"Nächstes Thema: {nxt['title']}  →", "Primary",
                                      lambda: self.app.open_lesson(nxt["id"])))
            else:
                btns.addWidget(button("Zur Übersicht", "Primary", lambda: self.app.go("home")))
        else:
            if mode == "review" and self.app.progress.mistakes:
                btns.addWidget(button("Weiter wiederholen", "Secondary", self.app.start_review))
            btns.addWidget(button("Zum Training", "Secondary", lambda: self.app.go("training")))
            btns.addWidget(button("Zur Übersicht", "Primary", lambda: self.app.go("home")))
        btns.addStretch()
        col.addLayout(btns)
        daily_extras(self.app, col)

        wrong = [(ex, r, u) for ex, r, u in results if r != "correct"]
        if wrong:
            col.addSpacing(8)
            col.addWidget(label("Das solltest du dir noch einmal ansehen", "H2"))
            for ex, r, user in wrong:
                c = Card(padding=16, spacing=4, with_shadow=False)
                correct = ex["answer"] if ex["type"] == "mc" else ex["answer"][0]
                c.lay.addWidget(label(render_question(ex, correct, True), "H3", wrap=True, rich=True))
                yours = user if user else "<i>(Lösung angezeigt)</i>"
                mark = "🟡 Akzent" if r == "almost" else "❌"
                c.lay.addWidget(label(f"{mark} &nbsp;Deine Antwort: <span style='color:{C['bad']}'>{yours}</span>"
                                      f" &nbsp;·&nbsp; Richtig: <b style='color:{C['ok']}'>{correct}</b>",
                                      "Muted", wrap=True, rich=True))
                if ex.get("de"):
                    c.lay.addWidget(label(("📖  " if "=" in ex["de"] else "🇩🇪  ") + ex["de"],
                                          "TranslationSmall", wrap=True))
                c.lay.addWidget(label(ex["explain"], "Small", wrap=True, rich=True))
                col.addWidget(c)
        self.body.addStretch()


# --------------------------------------------------------------------------
# Training
# --------------------------------------------------------------------------

class TrainingView(Page):
    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        self.body.addWidget(label("Training", "H1"))
        self.body.addWidget(label("Festige, was du gelernt hast – gezielt oder bunt gemischt.", "Muted"))

        row = QHBoxLayout()
        row.setSpacing(16)

        n = len(pr.mistakes)
        rev = Card(padding=26)
        rev.lay.addWidget(label("🔁", "Emoji"))
        rev.lay.addWidget(label("Fehlertraining", "H2"))
        rev.lay.addWidget(label("Übe gezielt die Aufgaben, bei denen du dich vertan hast. "
                                "Beantwortest du eine richtig, verschwindet sie aus der Liste.", "Muted", wrap=True))
        rev.lay.addStretch()
        cnt = label(f"{n}", "BigNumber")
        rev.lay.addWidget(cnt)
        rev.lay.addWidget(label("offene Fehler", "Small"))
        b = button(f"{min(n, 10)} Fehler wiederholen" if n else "Keine Fehler – super!", "Primary",
                   self.app.start_review)
        b.setEnabled(n > 0)
        rev.lay.addWidget(b)
        row.addWidget(rev, 1)

        mix = Card(padding=26)
        mix.lay.addWidget(label("🎲", "Emoji"))
        mix.lay.addWidget(label("Gemischtes Quiz", "H2"))
        mix.lay.addWidget(label("12 zufällige Aufgaben aus allen Themen eines Niveaus – "
                                "perfekt zum Auffrischen.", "Muted", wrap=True))
        mix.lay.addStretch()
        lv = QHBoxLayout()
        lv.setSpacing(8)
        for code, name, _c in content.LEVELS:
            lv.addWidget(button(code, "Secondary", lambda _=False, c=code: self.app.start_mixed(c)))
        mix.lay.addLayout(lv)
        mix.lay.addWidget(button("Alle Niveaus mischen", "Primary", lambda: self.app.start_mixed(None)))
        row.addWidget(mix, 1)

        place = Card(padding=26)
        place.lay.addWidget(label("🧭", "Emoji"))
        place.lay.addWidget(label("Einstufungstest", "H2"))
        pl = pr.data.get("placement") or {}
        place.lay.addWidget(label("5 Minuten: Wo stehst du gerade? Danach passt die App Tagesplan und Startpunkt an.",
                                  "Muted", wrap=True))
        place.lay.addStretch()
        place.lay.addWidget(label(("Letztes Ergebnis: " + (pl["passed"][-1] if pl.get("passed") else "Anfang (A1)")
                                   + f" · {pl.get('date', '')}") if pl and not pl.get("skipped") else "Noch nicht gemacht",
                                  "Small"))
        place.lay.addWidget(button("Test starten", "Primary", lambda: self.app.open_placement()))
        row2 = QHBoxLayout()
        row2.setSpacing(16)
        row2.addWidget(place, 1)

        lis = Card(padding=26)
        lis.lay.addWidget(label("🎧", "Emoji"))
        lis.lay.addWidget(label("Hörtraining", "H2"))
        lis.lay.addWidget(label("Spanische Sätze hören – aufschreiben (Diktat) oder die richtige Übersetzung "
                                "wählen. Auch langsam abspielbar.", "Muted", wrap=True))
        lis.lay.addStretch()
        st = pr.data.get("listening", {})
        lis.lay.addWidget(label(f"{st.get('heard', 0)}", "BigNumber"))
        lis.lay.addWidget(label("Sätze gehört", "Small"))
        lis.lay.addWidget(button("Hörtraining öffnen", "Primary", lambda: self.app.open_listening()))
        row2.addWidget(lis, 1)
        self.body.addLayout(row)
        self.body.addLayout(row2)

        # Themenübersicht kompakt
        over = Card(padding=24)
        over.lay.addWidget(label("Alle Themen auf einen Blick", "H2"))
        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(10)
        for i, t in enumerate(content.TOPICS):
            r = i
            best = pr.best(t["id"])
            grid.addWidget(LevelBadge(t["level"]), r, 0)
            title = button(f"{t['icon']}  {t['title']}".replace("&", "&&"), "Ghost", lambda _=False, tid=t["id"]: self.app.open_lesson(tid))
            title.setStyleSheet(f"color:{C['text']}; font-weight:600;")
            grid.addWidget(title, r, 1)
            grid.addWidget(progress_bar(best or 0, mastered=pr.is_mastered(t["id"]), thin=True), r, 2)
            grid.addWidget(label(f"{best} %" if best is not None else "–", "Muted"), r, 3)
            grid.addWidget(button("Üben", "Ghost", lambda _=False, tid=t["id"]: self.app.start_topic_quiz(tid)), r, 4)
        grid.setColumnStretch(2, 1)
        over.lay.addLayout(grid)
        self.body.addWidget(over)

        danger = QHBoxLayout()
        danger.addStretch()
        prof = self.app.profiles.active
        danger.addWidget(button(f"Fortschritt von {prof['name']} zurücksetzen".replace("&", "&&")
                                if prof and prof["name"] else "Fortschritt zurücksetzen", "Danger", self._reset))
        self.body.addLayout(danger)
        self.body.addStretch()

    def _reset(self):
        prof = self.app.profiles.active
        who = f"des Profils „{prof['name']}“" if prof and prof["name"] else "dieses Profils"
        r = QMessageBox.question(self, "Fortschritt zurücksetzen?",
                                 f"Alle Ergebnisse, Erfahrungspunkte, Rekorde, gelernten Wörter und Fehler {who} "
                                 "werden gelöscht. Andere Profile bleiben unberührt.\n\n"
                                 "Das kann nicht rückgängig gemacht werden.")
        if r == QMessageBox.Yes:
            self.app.progress.reset()
            self.app.refresh_sidebar()
            self.refresh()
