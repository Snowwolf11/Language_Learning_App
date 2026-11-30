"""🏃 Konjugations-Sprint: Verb + Person + Zeit → richtige Form tippen."""

import random

from PySide6.QtCore import Qt, QEvent, QTimer
from PySide6.QtWidgets import QHBoxLayout, QLineEdit

from ..textcheck import check_answer
from ..widgets import label, button
from . import conjugation as cj
from .base import GameDef, RushGame, chip, FeedbackLine, flash_state

TENSE_COLOR = {
    "presente": "#2E9E6A", "perfecto": "#3A7BC8", "imperfecto": "#8A5CC8", "futuro": "#0E9AA7",
    "indefinido": "#E0A019", "condicional": "#C0517A", "subjuntivo": "#D9542B",
}
ACCENT_KEYS = ["á", "é", "í", "ó", "ú", "ñ"]

ALL_VERBS = list(cj.REGULAR) + list(cj.STEM) + list(cj.IRREGULAR)


class SprintGame(RushGame):
    def build_ui(self, lay):
        chips = QHBoxLayout()
        chips.addStretch()
        self.chip_holder = QHBoxLayout()
        self.chip_holder.setSpacing(8)
        chips.addLayout(self.chip_holder)
        chips.addStretch()
        lay.addLayout(chips)

        self.prompt = label("", rich=True)
        self.prompt.setAlignment(Qt.AlignCenter)
        self.prompt.setStyleSheet("font-size: 34px; font-weight: 800;")
        lay.addWidget(self.prompt)
        self.translation = label("", "Translation")
        self.translation.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.translation)

        self.entry = QLineEdit()
        self.entry.setObjectName("Answer")
        self.entry.setAlignment(Qt.AlignCenter)
        self.entry.setPlaceholderText("Form eintippen und Enter …")
        self.entry.installEventFilter(self)
        lay.addSpacing(6)
        lay.addWidget(self.entry)

        keys = QHBoxLayout()
        keys.setSpacing(6)
        keys.addStretch()
        for ch in ACCENT_KEYS:
            keys.addWidget(button(ch, "Key", lambda _=False, c=ch: self._insert(c)))
        keys.addStretch()
        lay.addLayout(keys)
        self.feedback = FeedbackLine()
        lay.addWidget(self.feedback)
        lay.addStretch()

    def _insert(self, ch):
        self.entry.insert(ch)
        self.entry.setFocus()

    def reset(self):
        self.recent = []
        self.hint.setText("Enter = prüfen   ·   Akzente über die Tasten oder ⌥-Taste   ·   "
                          "Nur Akzent falsch zählt als richtig (aber merk ihn dir!)   ·   Esc = beenden")
        self.prompt.setText("")
        self.entry.clear()
        self.feedback.clear()
        self.translation.hide()

    # ---- Aufgaben-Auswahl ------------------------------------------------
    def _tenses(self):
        if self.category != "mix":
            return [self.category]
        n = self.qnum
        if n < 12:
            return ["presente"]
        if n < 22:
            return ["presente", "perfecto", "futuro", "imperfecto"]
        if n < 34:
            return ["presente", "perfecto", "futuro", "imperfecto", "indefinido", "condicional"]
        return [t for t, _, _ in cj.TENSES]

    def _verbs(self):
        n = self.qnum
        if n < 5:
            kinds = ["regular"]
        elif n < 12:
            kinds = ["regular", "stem", "irregular"]
        else:
            kinds = ["regular", "stem", "irregular", "irregular"]  # unregelmäßige doppelt gewichtet
        kind = random.choice(kinds)
        return [v for v in ALL_VERBS if cj.verb_kind(v) == kind]

    def next_question(self):
        verbs = [v for v in self._verbs() if v not in self.recent] or self._verbs()
        tenses = self._tenses()
        # Gewicht je Verb/Zeit gleich verteilt (wie bisher), Gedächtnis pro Verb·Zeit·Person
        cands = [(v, t, p) for v in verbs for t in tenses for p in range(6)]
        verb, tense, person = self.draw(cands, lambda q: f"{q[0]}|{q[1]}|{q[2]}")
        self.recent = (self.recent + [verb])[-6:]
        self.q = (verb, tense, person)
        self.answer = cj.form(verb, tense, person)
        pronoun = random.choice(cj.PERSON_LABELS[person])

        while self.chip_holder.count():
            self.chip_holder.takeAt(0).widget().setParent(None)
        self.chip_holder.addWidget(chip(cj.TENSE_NAME[tense], TENSE_COLOR[tense]))
        self.prompt.setText(f"<span style='color:#8A7F78; font-weight:600'>{pronoun}</span>"
                            f"&nbsp;&nbsp;·&nbsp;&nbsp;{verb}")
        self.pronoun = pronoun
        self.entry.clear()
        self.entry.setEnabled(True)
        flash_state(self.entry, "")
        self.feedback.clear()
        self.locked = False
        self.update_translation(self.show_translation())
        QTimer.singleShot(0, self.entry.setFocus)

    def update_translation(self, show):
        if not hasattr(self, "q"):
            self.translation.hide()
            return
        self.translation.setText(f"📖  {self.q[0]} = {cj.MEANING[self.q[0]]}")
        self.translation.setVisible(bool(show and self.playing))

    # ---- Prüfen ----------------------------------------------------------
    def eventFilter(self, obj, event):
        if obj is self.entry and event.type() == QEvent.KeyPress:
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                self.submit()
                return True
            if event.key() == Qt.Key_Escape:
                self.end_game()
                return True
        return super().eventFilter(obj, event)

    def submit(self):
        if not self.playing or self.locked or not self.entry.text().strip():
            return
        self.locked = True
        verb, tense, person = self.q
        user = self.entry.text().strip()
        res = check_answer(user, [self.answer])
        self.entry.setEnabled(False)
        flash_state(self.entry, res)
        table = " · ".join(f"<b><u>{f}</u></b>" if i == person else f
                           for i, f in enumerate(cj.conjugate(verb, tense)))
        ok = res != "wrong"
        self.register(ok, None if ok else {
            "prompt": f"{self.pronoun} · {verb} · {cj.TENSE_NAME[tense]}",
            "yours": user, "correct": self.answer, "extra": table})
        if res == "correct":
            self.advance_after(260)
        elif res == "almost":
            self.feedback.show_msg("almost", f"Fast! Mit Akzent: <b>{self.answer}</b>")
            self.advance_after(1100)
        else:
            self.feedback.show_msg("bad", f"Richtig: <b>{self.answer}</b><br>"
                                          f"<span style='font-size:14px'>{table}</span>")
            self.advance_after(2300)


class Sprint(GameDef):
    key = "sprint"
    wrong_weight = 15.0
    title = "Konjugations-Sprint"
    icon = "🏃"
    tagline = "Verb, Person, Zeit – tipp die richtige Form, so schnell du kannst."
    rules = [
        "Du siehst Person, Verb und Zeit, z. B. <i>nosotros · tener · Indefinido</i>.",
        "Tipp die Form (<b>tuvimos</b>) und drücke <b>Enter</b>.",
        "Fehlt nur ein Akzent, zählt es als richtig – du bekommst aber einen Hinweis.",
        "Nach <b>3 Fehlern</b> ist Schluss. Bei Fehlern siehst du die ganze Konjugation.",
        "Im Modus <i>Gemischt</i> kommen nach und nach alle 7 Zeiten dazu – "
        "über 60 Verben, inkl. der wichtigsten unregelmäßigen.",
    ]
    categories = [("mix", "Gemischt")] + [(t, n) for t, n, _ in cj.TENSES]
    widget = SprintGame
