"""⚡ Blitz-Duell: Zwei Formen – eine ist richtig. Mit ← / → entscheiden."""

import random
import re

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QPushButton, QLabel

from .. import content
from ..theme import C
from ..widgets import label
from .base import GameDef, RushGame, flash_state, chip, FeedbackLine

CATS = [
    # key, Anzeige, linkes Etikett, rechtes Etikett, Stufe
    ("ser_estar", "ser · estar", "ser", "estar", 1),
    ("hay_estar", "hay · estar", "hay", "estar", 1),
    ("gustar", "gusta · gustan", "Singular", "Plural", 1),
    ("por_para", "por · para", "por", "para", 2),
    ("indef_imperf", "Indefinido · Imperfecto", "Indefinido", "Imperfecto", 3),
    ("subjuntivo", "Indikativ · Subjuntivo", "Indikativ", "Subjuntivo", 3),
]
CAT_INFO = {c[0]: c for c in CATS}

_IMPERF = re.compile(r"(aba|abas|ábamos|abais|aban|ía|ías|íamos|íais|ían)$")
_IMPERF_IRR = {"era", "eras", "éramos", "erais", "eran", "iba", "ibas", "íbamos", "ibais", "iban"}


def _is_imperf(option):
    w = option.lower().split()[-1]
    return bool(_IMPERF.search(w)) or w in _IMPERF_IRR


def _sides(cat, ex):
    """Gibt (links, rechts) zurück oder None, wenn die Aufgabe nicht passt."""
    if ex["type"] != "mc":
        return None
    opts = ex["options"]
    if len(opts) != 2 or any("." in o or len(o.split()) > 2 for o in opts):
        return None
    a, b = opts
    low = [o.lower() for o in opts]
    if cat == "ser_estar":
        if low[0].startswith("est") == low[1].startswith("est"):
            return None
        return (b, a) if low[0].startswith("est") else (a, b)
    if cat == "hay_estar":
        return (a, b) if low[0] == "hay" else (b, a)
    if cat == "gustar":
        if set(low) != {"gusta", "gustan"}:
            return None
        return (a, b) if low[0] == "gusta" else (b, a)
    if cat == "por_para":
        return (a, b) if low[0] == "por" else (b, a)
    if cat == "indef_imperf":
        if _is_imperf(a) == _is_imperf(b):
            return None
        return (b, a) if _is_imperf(a) else (a, b)
    if cat == "subjuntivo":
        ans, other = ex["answer"], (b if ex["answer"] == a else a)
        if "Indikativ" in ex["explain"]:
            return ans, other
        if "Subjuntivo" in ex["explain"]:
            return other, ans
    return None


def build_pool():
    pool = {}
    for cat, *_ in CATS:
        items = []
        topic_id = "gustar" if cat == "gustar" else cat
        for ex in content.TOPIC_BY_ID[topic_id]["exercises"]:
            s = _sides(cat, ex)
            if s:
                items.append({"ex": ex, "cat": cat, "left": s[0], "right": s[1]})
        pool[cat] = items
    from .blitz_extra import items as extra_items
    for it in extra_items():
        pool[it["cat"]].append(it)
    return pool


class BlitzGame(RushGame):
    def build_ui(self, lay):
        self.pool = build_pool()
        top = QHBoxLayout()
        top.addStretch()
        self.chip_holder = QHBoxLayout()
        top.addLayout(self.chip_holder)
        top.addStretch()
        lay.addLayout(top)

        self.sentence = label("", wrap=True, rich=True)
        self.sentence.setAlignment(Qt.AlignCenter)
        self.sentence.setStyleSheet("font-size: 30px; font-weight: 800;")
        self.sentence.setMinimumHeight(90)
        lay.addWidget(self.sentence)
        self.translation = label("", "Translation", wrap=True)
        self.translation.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.translation)

        row = QHBoxLayout()
        row.setSpacing(18)
        self.btn_left = self._choice("←", lambda: self.choose("left"))
        self.btn_right = self._choice("→", lambda: self.choose("right"))
        row.addWidget(self.btn_left[0])
        row.addWidget(self.btn_right[0])
        lay.addSpacing(8)
        lay.addLayout(row)
        self.feedback = FeedbackLine()
        lay.addWidget(self.feedback)
        lay.addStretch()

    def _choice(self, arrow, slot):
        b = QPushButton()
        b.setObjectName("BigChoice")
        b.setCursor(Qt.PointingHandCursor)
        b.setFocusPolicy(Qt.NoFocus)
        b.setMinimumHeight(118)
        b.clicked.connect(slot)
        v = QVBoxLayout(b)
        v.setContentsMargins(10, 12, 10, 10)
        v.setSpacing(2)
        word = QLabel()
        word.setObjectName("ChoiceWord")
        word.setAlignment(Qt.AlignCenter)
        cap = QLabel()
        cap.setObjectName("ChoiceCaption")
        cap.setAlignment(Qt.AlignCenter)
        for w in (word, cap):
            w.setAttribute(Qt.WA_TransparentForMouseEvents)
            v.addWidget(w)
        return b, word, cap, arrow

    def reset(self):
        self.used = set()
        self.hint.setText("Tasten:  ←  oder  A  = links   ·   →  oder  L  = rechts   ·   Esc = beenden")
        self.sentence.setText("")
        self.feedback.clear()
        self.translation.hide()

    def _allowed(self):
        if self.category != "mix":
            return [self.category]
        if self.qnum < 8:
            return ["ser_estar", "hay_estar", "gustar"]
        if self.qnum < 18:
            return ["ser_estar", "hay_estar", "gustar", "por_para"]
        if self.qnum < 30:
            return [c[0] for c in CATS]
        return ["ser_estar", "por_para", "indef_imperf", "subjuntivo"]

    def next_question(self):
        items = [it for c in self._allowed() for it in self.pool[c]]
        fresh = [it for it in items if it["ex"]["id"] not in self.used]
        if not fresh:
            self.used -= {it["ex"]["id"] for it in items}
            fresh = items
        self.item = self.draw(fresh, lambda it: it["ex"]["id"])
        self.used.add(self.item["ex"]["id"])
        self.locked = False
        it = self.item
        _, _, left_cap, right_cap, _ = CAT_INFO[it["cat"]]
        while self.chip_holder.count():
            w = self.chip_holder.takeAt(0).widget()
            w.setParent(None)
        self.chip_holder.addWidget(chip(CAT_INFO[it["cat"]][1], content.LEVEL_COLOR[content.TOPIC_BY_ID[
            "gustar" if it["cat"] == "gustar" else it["cat"]]["level"]]))
        self.sentence.setText(self._render(None))
        for (b, word, cap, arrow), text, caption in ((self.btn_left, it["left"], left_cap),
                                                      (self.btn_right, it["right"], right_cap)):
            word.setText(text)
            cap.setText(f"{arrow}  {caption}" if arrow == "←" else f"{caption}  {arrow}")
            flash_state(b, "")
        self.feedback.clear()
        self.update_translation(self.show_translation())
        self.setFocus()

    def _render(self, filled, ok=True):
        q = self.item["ex"]["q"]
        if filled is None:
            return q.replace("___", f"<span style='color:{C['accent']}'>＿＿＿</span>")
        color = C["ok"] if ok else C["bad"]
        return q.replace("___", f"<span style='color:{color}'><u>{filled}</u></span>")

    def update_translation(self, show):
        de = getattr(self, "item", None) and self.item["ex"].get("de")
        self.translation.setText(("📖  " if de and "=" in de else "🇩🇪  ") + (de or ""))
        self.translation.setVisible(bool(show and de and self.playing))

    def choose(self, side):
        if not self.playing or self.locked:
            return
        self.locked = True
        it, ex = self.item, self.item["ex"]
        picked = it[side]
        ok = picked == ex["answer"]
        right_side = "left" if it["left"] == ex["answer"] else "right"
        btn = {"left": self.btn_left[0], "right": self.btn_right[0]}
        flash_state(btn[right_side], "correct")
        if not ok:
            flash_state(btn[side], "wrong")
        self.sentence.setText(self._render(ex["answer"], True))
        if not ex["id"].startswith("blitz-"):
            self.app.progress.record_answer(ex["id"], ok)   # Fehler → Fehlertraining
        self.register(ok, None if ok else {
            "prompt": self._render(ex["answer"], True), "yours": picked, "correct": ex["answer"],
            "extra": ex["explain"]})
        if ok:
            self.advance_after(280)
        else:
            self.feedback.show_msg("bad", f"<b>{ex['answer']}</b> – {ex['explain']}")
            self.advance_after(1700)

    def on_key(self, e):
        k = e.key()
        if k in (Qt.Key_Left, Qt.Key_A, Qt.Key_1):
            self.choose("left")
            return True
        if k in (Qt.Key_Right, Qt.Key_L, Qt.Key_2):
            self.choose("right")
            return True
        return False


class Blitz(GameDef):
    key = "blitz"
    title = "Blitz-Duell"
    icon = "⚡\ufe0f"
    tagline = "Zwei Formen, eine ist richtig – entscheide blitzschnell."
    rules = [
        "Ein Satz mit Lücke erscheint – darunter zwei Möglichkeiten.",
        "Drücke <b>←</b> (oder A) für links, <b>→</b> (oder L) für rechts.",
        "Jede richtige Antwort = 1 Punkt. Nach <b>3 Fehlern</b> ist Schluss.",
        "Im Modus <i>Gemischt</i> wird es immer schwerer: von ser/estar bis zum Subjuntivo.",
        "Deine Fehler landen automatisch im Fehlertraining.",
    ]
    categories = [("mix", "Gemischt")] + [(c[0], c[1]) for c in CATS]
    widget = BlitzGame
