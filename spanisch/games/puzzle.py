"""🧩 Satz-Baumeister: Wörter in die richtige Reihenfolge bringen."""

import random

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QWidget, QFrame

from ..theme import C
from ..widgets import label, button
from .base import GameDef, RushGame, FlowLayout, FeedbackLine, flash_state
from .sentences import ITEMS


class Tile(QPushButton):
    def __init__(self, word, number=None):
        super().__init__()
        self.word = word
        self.setObjectName("Tile")
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.NoFocus)
        h = QHBoxLayout(self)
        h.setContentsMargins(14, 8, 14, 8)
        h.setSpacing(7)
        self.num = QLabel("" if number is None else str(number))
        self.num.setObjectName("TileNum")
        self.text = QLabel(word)
        self.text.setObjectName("TileWord")
        for w in (self.num, self.text):
            w.setAttribute(Qt.WA_TransparentForMouseEvents)
            h.addWidget(w)
        self.num.setVisible(number is not None)

    def set_number(self, n):
        self.num.setText("" if n is None else str(n))
        self.num.setVisible(n is not None)

    def sizeHint(self):
        return self.layout().sizeHint()


class PuzzleGame(RushGame):
    def build_ui(self, lay):
        self.prompt = label("", wrap=True)
        self.prompt.setAlignment(Qt.AlignCenter)
        self.prompt.setStyleSheet("font-size: 27px; font-weight: 800;")
        self.prompt.setMinimumHeight(48)
        lay.addWidget(self.prompt)
        sub = label("Bau den Satz auf Spanisch:", "Small")
        sub.setAlignment(Qt.AlignCenter)
        lay.addWidget(sub)

        self.answer_frame = QFrame()
        self.answer_frame.setObjectName("AnswerZone")
        self.answer_frame.setMinimumHeight(86)
        az = QVBoxLayout(self.answer_frame)
        az.setContentsMargins(14, 14, 14, 14)
        self.answer_box = QWidget()
        self.answer_flow = FlowLayout(self.answer_box, spacing=10)
        az.addWidget(self.answer_box)
        lay.addWidget(self.answer_frame)

        self.bank_box = QWidget()
        self.bank_box.setMinimumHeight(70)
        self.bank_flow = FlowLayout(self.bank_box, spacing=10)
        lay.addWidget(self.bank_box)

        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(button("↩  Zurück (⌫)", "Secondary", self.undo))
        row.addWidget(button("Überspringen (kostet ein Leben)", "Ghost", self.skip))
        row.addStretch()
        lay.addLayout(row)
        self.feedback = FeedbackLine()
        lay.addWidget(self.feedback)
        lay.addStretch()

    def reset(self):
        self.used = set()
        self.hint.setText("Klick die Wörter in der richtigen Reihenfolge an – oder drück ihre Zahl (1–9)   ·   "
                          "⌫ = letztes Wort zurück   ·   Esc = beenden")
        self.prompt.setText("")
        self._clear(self.answer_flow)
        self._clear(self.bank_flow)
        self.feedback.clear()

    @staticmethod
    def _clear(flow):
        while flow.count():
            w = flow.takeAt(0).widget()
            if w:
                w.setParent(None)
                w.deleteLater()

    def _max_len(self):
        n = self.qnum
        return 3 if n < 4 else 4 if n < 10 else 5 if n < 18 else 6 if n < 28 else 99

    def next_question(self):
        limit = self._max_len()
        items = [i for i, it in enumerate(ITEMS) if len(it["tokens"]) <= limit]
        fresh = [i for i in items if i not in self.used] or items
        idx = self.draw(fresh, lambda i: ITEMS[i]["display"])
        self.used.add(idx)
        self.item = ITEMS[idx]
        self.locked = False
        self.prompt.setText(self.item["de"])
        self._clear(self.answer_flow)
        self._clear(self.bank_flow)
        words = list(self.item["tokens"])
        for _ in range(10):
            random.shuffle(words)
            if " ".join(words).lower() not in self.item["solutions"]:
                break
        self.bank = []
        for w in words:
            t = Tile(w)
            t.clicked.connect(lambda _=False, tile=t: self.pick(tile))
            self.bank.append(t)
            self.bank_flow.addWidget(t)
        self.placed = []
        self._renumber()
        flash_state(self.answer_frame, "")
        self.feedback.clear()
        self.update_translation(self.show_translation())
        self.setFocus()

    def _renumber(self):
        for i, t in enumerate(self.bank):
            t.set_number(i + 1 if i < 9 else None)
        for t in self.placed:
            t.set_number(None)
        self.bank_box.updateGeometry()
        self.answer_box.updateGeometry()

    def update_translation(self, show):
        pass  # Die Aufgabe ist bereits auf Deutsch.

    # ---- Interaktion -----------------------------------------------------
    def pick(self, tile):
        if not self.playing or self.locked:
            return
        if tile in self.bank:
            self.bank.remove(tile)
            self.bank_flow.removeWidget(tile)
            self.placed.append(tile)
            self.answer_flow.addWidget(tile)
            tile.setProperty("placed", "true")
        elif tile in self.placed:
            self.placed.remove(tile)
            self.answer_flow.removeWidget(tile)
            self.bank.append(tile)
            self.bank_flow.addWidget(tile)
            tile.setProperty("placed", "false")
        flash_state(tile, "")
        self._renumber()
        self.answer_flow.invalidate()
        self.bank_flow.invalidate()
        if not self.bank:
            self.check()

    def undo(self):
        if self.placed and not self.locked:
            self.pick(self.placed[-1])
        self.setFocus()

    def skip(self):
        if not self.playing or self.locked:
            return
        self.locked = True
        self._fail("")
        self.setFocus()

    def check(self):
        self.locked = True
        built = " ".join(t.word for t in self.placed)
        if built.lower() in self.item["solutions"]:
            flash_state(self.answer_frame, "correct")
            self.register(True)
            self.feedback.show_msg("ok", f"✓ {self.item['display']}")
            self.advance_after(650)
        else:
            self._fail(built)

    def _fail(self, built):
        flash_state(self.answer_frame, "wrong")
        self.register(False, {"prompt": self.item["de"], "yours": built or "(übersprungen)",
                              "correct": self.item["display"], "extra": ""})
        self.feedback.show_msg("bad", f"Richtig: <b>{self.item['display']}</b>")
        self.advance_after(2200)

    def on_key(self, e):
        k = e.key()
        if Qt.Key_1 <= k <= Qt.Key_9:
            i = k - Qt.Key_1
            if i < len(self.bank):
                self.pick(self.bank[i])
            return True
        if k == Qt.Key_Backspace:
            self.undo()
            return True
        return False


class Puzzle(GameDef):
    key = "puzzle"
    title = "Satz-Baumeister"
    icon = "🧩"
    tagline = "Die Wörter sind durcheinander – bau den Satz richtig zusammen."
    rules = [
        "Oben steht ein deutscher Satz, darunter die spanischen Wörter in falscher Reihenfolge.",
        "Klick die Wörter in der richtigen Reihenfolge an – oder drück die <b>Zahl</b> auf der Kachel.",
        "Vertippt? Klick ein gesetztes Wort an oder drück <b>⌫</b>, um es zurückzulegen.",
        "Trainiert genau das, was Deutschsprachigen schwerfällt: die Stellung von Pronomen "
        "(<i>se lo doy</i>), Verneinung und Reflexivpronomen.",
        "Die Sätze werden länger, je weiter du kommst. Nach <b>3 Fehlern</b> ist Schluss.",
    ]
    widget = PuzzleGame
