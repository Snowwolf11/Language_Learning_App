"""Gemeinsame Grundlage aller Speed-Spiele (Rush-Prinzip).

Ein Spiel liefert eine ``GameDef`` (Name, Regeln, Kategorien) und eine
Unterklasse von ``RushGame`` (die eigentliche Spielfläche).

Regeln für alle Spiele:
- Punkte = richtige Antworten
- 3 Fehler beenden das Spiel
- Modus „3 Minuten“ (Zeitlimit) oder „Überleben“ (ohne Zeitlimit)
- Gedächtnis über Runden: Aufgaben, die zuletzt falsch waren, kommen öfter;
  oft richtig beantwortete seltener (siehe ``RushGame.draw``).
"""

import random

from PySide6.QtCore import Qt, QTimer, QElapsedTimer, Signal, QRect, QSize, QPoint, QRectF
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QStackedLayout, QLayout, QSizePolicy, QFrame,
)

from ..theme import C
from ..widgets import label, button

MODES = [
    ("timed", "⏱", "3 Minuten", "Möglichst viele Punkte in 3 Min."),
    ("survival", "♾", "Überleben", "Ohne Zeitlimit – bis zum 3. Fehler"),
]
MODE_NAME = {k: n for k, _, n, _ in MODES}
MODE_ICON = {k: i for k, i, _, _ in MODES}
TIME_LIMIT = 180
STRIKES = 3
XP_PER_POINT = 3


class GameDef:
    key = ""
    # Wie viel wahrscheinlicher eine zuletzt falsch beantwortete Aufgabe gezogen wird
    # (größerer Aufgaben-Pool → größerer Faktor, damit man es auch merkt).
    wrong_weight = 6.0
    title = ""
    icon = ""
    tagline = ""
    rules = []
    categories = [("mix", "Gemischt")]
    widget = None   # Unterklasse von RushGame

    @classmethod
    def score_key(cls, mode, category):
        return f"{cls.key}:{mode}:{category}"


# --------------------------------------------------------------------------
# Kleine Bausteine
# --------------------------------------------------------------------------

class HistoryBar(QWidget):
    """Reihe kleiner Kästchen: grün = richtig, rot = falsch (wie bei Puzzle Rush)."""

    def __init__(self):
        super().__init__()
        self.items = []
        self.setFixedHeight(16)

    def set_items(self, items):
        self.items = items
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        size, gap = 12, 5
        max_n = max(1, (self.width() + gap) // (size + gap))
        items = self.items[-max_n:]
        x = (self.width() - len(items) * (size + gap) + gap) / 2
        for ok in items:
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(C["ok"] if ok else C["bad"]))
            p.drawRoundedRect(QRectF(x, 2, size, size), 3, 3)
            x += size + gap


class FlowLayout(QLayout):
    """Layout, das Elemente wie Text umbricht (für Wort-Kacheln)."""

    def __init__(self, parent=None, spacing=10, center=True):
        super().__init__(parent)
        self._items = []
        self._spacing = spacing
        self._center = center
        self.setContentsMargins(0, 0, 0, 0)

    def addItem(self, item):
        self._items.append(item)

    def count(self):
        return len(self._items)

    def itemAt(self, i):
        return self._items[i] if 0 <= i < len(self._items) else None

    def takeAt(self, i):
        return self._items.pop(i) if 0 <= i < len(self._items) else None

    def expandingDirections(self):
        return Qt.Orientations(0)

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, w):
        return self._do_layout(QRect(0, 0, w, 0), True)

    def setGeometry(self, rect):
        super().setGeometry(rect)
        self._do_layout(rect, False)

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        s = QSize()
        for it in self._items:
            s = s.expandedTo(it.minimumSize())
        return s

    def _do_layout(self, rect, test):
        lines, line, line_w, line_h = [], [], 0, 0
        for it in self._items:
            hint = it.sizeHint()
            needed = hint.width() + (self._spacing if line else 0)
            if line and line_w + needed > rect.width():
                lines.append((line, line_w, line_h))
                line, line_w, line_h = [], 0, 0
                needed = hint.width()
            line.append(it)
            line_w += needed
            line_h = max(line_h, hint.height())
        if line:
            lines.append((line, line_w, line_h))
        y = rect.y()
        for items, w, h in lines:
            x = rect.x() + ((rect.width() - w) // 2 if self._center else 0)
            for it in items:
                hint = it.sizeHint()
                if not test:
                    it.setGeometry(QRect(QPoint(x, y + (h - hint.height()) // 2), hint))
                x += hint.width() + self._spacing
            y += h + self._spacing
        return max(0, y - rect.y() - self._spacing)


# --------------------------------------------------------------------------
# Spielfläche
# --------------------------------------------------------------------------

class RushGame(QWidget):
    finished = Signal(dict)
    uses_translation = True   # 🇩🇪-Knopf anzeigen?

    def __init__(self, app, gamedef):
        super().__init__()
        self.app = app
        self.gamedef = gamedef
        self.setObjectName("Page")
        self.setFocusPolicy(Qt.StrongFocus)
        self.mode = "timed"
        self.category = "mix"
        self.playing = False
        self.over = True
        self._gen = 0

        root = QVBoxLayout(self)
        root.setContentsMargins(36, 22, 36, 22)
        root.setSpacing(10)

        top = QHBoxLayout()
        top.setSpacing(18)
        top.addWidget(button("✕  Beenden", "Ghost", self.end_game))
        self.mode_label = label("", "Small")
        top.addWidget(self.mode_label)
        top.addStretch()
        self.hearts = label("", "Hearts")
        top.addWidget(self.hearts)
        self.timer_label = label("", "GameTimer")
        top.addWidget(self.timer_label)
        self.translate_btn = button("🇩🇪", "Toggle", self._toggle_translation)
        self.translate_btn.setCheckable(True)
        self.translate_btn.setToolTip("Übersetzung ein-/ausblenden")
        top.addWidget(self.translate_btn)
        root.addLayout(top)

        score_row = QHBoxLayout()
        score_row.addStretch()
        box = QVBoxLayout()
        box.setSpacing(0)
        self.score_label = label("0", "GameScore")
        self.score_label.setAlignment(Qt.AlignCenter)
        box.addWidget(self.score_label)
        self.streak_label = label("", "Small")
        self.streak_label.setAlignment(Qt.AlignCenter)
        box.addWidget(self.streak_label)
        score_row.addLayout(box)
        score_row.addStretch()
        root.addLayout(score_row)

        self.history = HistoryBar()
        root.addWidget(self.history)

        # Countdown / Spielfläche
        holder = QWidget()
        self.stack = QStackedLayout(holder)
        self.countdown = label("3", "Countdown")
        self.countdown.setAlignment(Qt.AlignCenter)
        self.stack.addWidget(self.countdown)
        center = QWidget()
        ch = QHBoxLayout(center)
        ch.setContentsMargins(0, 0, 0, 0)
        ch.addStretch(1)
        col = QWidget()
        col.setMaximumWidth(820)
        col.setMinimumWidth(540)
        col.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.area = QVBoxLayout(col)
        self.area.setContentsMargins(0, 16, 0, 0)
        self.area.setSpacing(14)
        ch.addWidget(col, 8)
        ch.addStretch(1)
        self.stack.addWidget(center)
        root.addWidget(holder, 1)

        self.hint = label("", "Small")
        self.hint.setAlignment(Qt.AlignCenter)
        root.addWidget(self.hint)

        self.build_ui(self.area)

        self.clock = QElapsedTimer()
        self.ticker = QTimer(self)
        self.ticker.setInterval(100)
        self.ticker.timeout.connect(self._tick)

    # ---- für Unterklassen ------------------------------------------------
    def build_ui(self, layout):
        raise NotImplementedError

    def reset(self):
        """Wird vor jedem Spiel aufgerufen."""

    def next_question(self):
        raise NotImplementedError

    def on_key(self, event):
        return False

    def update_translation(self, show):
        pass

    # ---- Ablauf ----------------------------------------------------------
    def start(self, mode, category):
        self._gen += 1
        self.mode, self.category = mode, category
        self.score = 0
        self.strikes = 0
        self.streak = 0
        self.best_streak = 0
        self.answered = 0
        self.results = []
        self.mistakes = []
        self.qnum = 0
        self.qkey = None
        self.over = False
        self.playing = False
        cat_name = dict(self.gamedef.categories).get(category, "")
        self.mode_label.setText(f"{self.gamedef.icon} {self.gamedef.title} · {MODE_ICON[mode]} {MODE_NAME[mode]}"
                                + (f" · {cat_name}" if len(self.gamedef.categories) > 1 else ""))
        self.translate_btn.setChecked(bool(self.app.progress.setting("show_translation", False)))
        self.translate_btn.setVisible(self.uses_translation)
        self._update_status()
        self.timer_label.setText("3:00" if mode == "timed" else "♾")
        self.timer_label.setProperty("warn", "false")
        self.reset()
        self.stack.setCurrentIndex(0)
        self.setFocus()
        self._count(3, self._gen)

    def _count(self, n, gen):
        if gen != self._gen or self.over:
            return
        if n == 0:
            self.stack.setCurrentIndex(1)
            self.playing = True
            self.clock.start()
            self.ticker.start()
            self.next_question()
            return
        self.countdown.setText(str(n))
        QTimer.singleShot(650, lambda: self._count(n - 1, gen))

    def remaining(self):
        if not self.playing:
            return TIME_LIMIT
        return max(0.0, TIME_LIMIT - self.clock.elapsed() / 1000)

    def _tick(self):
        if self.mode == "timed":
            r = self.remaining()
            m, s = divmod(int(r + 0.999), 60)
            self.timer_label.setText(f"{m}:{s:02d}")
            warn = "true" if r <= 20 else "false"
            if self.timer_label.property("warn") != warn:
                self.timer_label.setProperty("warn", warn)
                self.timer_label.style().unpolish(self.timer_label)
                self.timer_label.style().polish(self.timer_label)
            if r <= 0:
                self.end_game()
        else:
            secs = int(self.clock.elapsed() / 1000)
            self.timer_label.setText(f"♾ {secs // 60}:{secs % 60:02d}")

    # ---- Aufgaben-Auswahl mit Gedächtnis -----------------------------------
    def item_weight(self, item_key):
        return self.app.progress.game_item_weight(self.gamedef.key, item_key, self.gamedef.wrong_weight)

    def draw(self, items, key, base=None):
        """Zieht ein Element gewichtet nach früheren Antworten.

        key(item) liefert die dauerhafte Aufgaben-ID, base(item) optional ein
        Grundgewicht (z. B. für die Schwierigkeit). Setzt self.qkey, damit
        register() das Ergebnis der Aufgabe speichert.
        """
        weights = [self.item_weight(key(it)) * (base(it) if base else 1.0) for it in items]
        item = random.choices(items, weights)[0]
        self.qkey = key(item)
        return item

    def register(self, ok, mistake=None):
        """Wertet eine Antwort. mistake = dict(prompt, yours, correct, extra)."""
        if self.qkey is not None:
            self.app.progress.game_item_record(self.gamedef.key, self.qkey, ok)
            self.qkey = None
        from .. import sounds
        sounds.play(self.app, "ok" if ok else "bad")
        self.answered += 1
        self.results.append(ok)
        if ok:
            self.score += 1
            self.streak += 1
            self.best_streak = max(self.best_streak, self.streak)
        else:
            self.strikes += 1
            self.streak = 0
            if mistake:
                self.mistakes.append(mistake)
        self._update_status()

    def _update_status(self):
        self.score_label.setText(str(self.score))
        self.hearts.setText("❤️" * (STRIKES - self.strikes) + "🤍" * self.strikes)
        self.streak_label.setText(f"🔥 {self.streak} in Folge" if self.streak >= 3 else "Punkte")
        self.history.set_items(self.results)

    def advance_after(self, ms):
        gen = self._gen
        QTimer.singleShot(ms, lambda: self._advance(gen))

    def _advance(self, gen):
        if gen != self._gen or self.over:
            return
        if self.strikes >= STRIKES:
            self.end_game()
            return
        self.qnum += 1
        self.next_question()

    def end_game(self):
        if self.over:
            return
        self.over = True
        self.playing = False
        self.ticker.stop()
        self._gen += 1
        duration = self.clock.elapsed() / 1000 if self.clock.isValid() else 0
        self.finished.emit({
            "game": self.gamedef, "mode": self.mode, "category": self.category,
            "score": self.score, "answered": self.answered, "wrong": self.strikes,
            "best_streak": self.best_streak, "mistakes": self.mistakes, "duration": duration,
        })

    def abort(self):
        """Spiel ohne Wertung abbrechen (z. B. beim Seitenwechsel)."""
        self.over = True
        self.playing = False
        self.ticker.stop()
        self._gen += 1

    # ---- Übersetzung -----------------------------------------------------
    def _toggle_translation(self):
        self.app.progress.set_setting("show_translation", self.translate_btn.isChecked())
        self.update_translation(self.translate_btn.isChecked())
        self.setFocus()

    def show_translation(self):
        return self.translate_btn.isChecked()

    # ---- Tastatur --------------------------------------------------------
    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape:
            self.end_game()
            return
        if self.playing and self.on_key(e):
            return
        super().keyPressEvent(e)


def flash_state(widget, state):
    widget.setProperty("state", state)
    widget.style().unpolish(widget)
    widget.style().polish(widget)
    widget.update()


def chip(text, color):
    lbl = QLabel(text)
    lbl.setObjectName("Chip")
    lbl.setStyleSheet(f"background:{color}; color:white;")
    lbl.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
    return lbl


class FeedbackLine(QFrame):
    """Kurzes farbiges Feedback unter der Aufgabe."""

    def __init__(self):
        super().__init__()
        self.setObjectName("Feedback")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 12, 18, 12)
        self.text = label("", wrap=True, rich=True)
        self.text.setStyleSheet("font-size: 15px;")
        lay.addWidget(self.text)
        self.setMinimumHeight(56)
        self.clear()

    def show_msg(self, kind, html):
        self.setProperty("kind", kind)
        self.style().unpolish(self)
        self.style().polish(self)
        self.text.setText(html)
        self.setVisible(True)

    def clear(self):
        self.setProperty("kind", "none")
        self.style().unpolish(self)
        self.style().polish(self)
        self.text.setText("")
