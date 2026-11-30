"""🔤 Vokabel-Jagd: Wort übersetzen – 5 Möglichkeiten, steigende Schwierigkeit."""

import math
import random
import re

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from ..widgets import label, button
from .base import GameDef, RushGame, chip, FeedbackLine, flash_state
from .vocab_data import WORDS

N_OPTIONS = 5
MIN_MINE = 15
LEVEL_COLORS = ["#2E9E6A", "#3FA45E", "#6BAA45", "#A3AE2F", "#D1A51E",
                "#E59020", "#E57627", "#DA5A2C", "#C9432F", "#A8323A"]
DIRECTIONS = {"es_de": ("Spanisch", "Deutsch"), "de_es": ("Deutsch", "Spanisch")}

_ART_ES = re.compile(r"^(el|la|los|las)\s+")
_ART_DE = re.compile(r"^(der|die|das|sich)\s+")


def _keys(text, lang):
    """Bedeutungs-Schlüssel zum Erkennen von Synonymen/Doppelungen."""
    text = re.sub(r"\(.*?\)", "", text).lower()
    keys = set()
    for part in re.split(r"[,/]", text):
        part = part.strip()
        part = (_ART_ES if lang == "es" else _ART_DE).sub("", part).strip()
        if part:
            keys.add(part)
    return keys


for _w in WORDS:
    _w["k_es"] = _keys(_w["es"], "es")
    _w["k_de"] = _keys(_w["de"], "de")
BY_LEVEL = {lv: [w for w in WORDS if w["level"] == lv] for lv in range(1, 11)}


def target_level(qnum):
    """Ziel-Schwierigkeit: steigt mit jeder Frage (Stufe 10 etwa ab Frage 45)."""
    return min(10.0, 1.0 + qnum / 5.0)


def pick_level(qnum):
    """Stufe zufällig um das Ziel herum ziehen (Normalverteilung, nach oben begrenzt)."""
    t = target_level(qnum)
    levels = [lv for lv in range(1, 11) if lv <= t + 1.5]
    weights = [math.exp(-((lv - t) ** 2) / (2 * 1.3 ** 2)) for lv in levels]
    return random.choices(levels, weights)[0]


def distractors(word, n=N_OPTIONS - 1):
    def ok(c):
        return (c is not word and not (c["k_es"] & word["k_es"]) and not (c["k_de"] & word["k_de"]))

    def size(w):  # Einzelwort / kurzer Ausdruck / Redewendung
        k = len(w["es"].split())
        return 0 if k <= 2 else (1 if k <= 3 else 2)

    for spread, same_pos, same_size in ((1, True, True), (2, True, True), (4, True, True),
                                        (2, True, False), (9, False, False)):
        pool = [c for c in WORDS if abs(c["level"] - word["level"]) <= spread
                and (c["pos"] == word["pos"] or not same_pos)
                and (size(c) == size(word) or not same_size) and ok(c)]
        if len(pool) >= n:
            break
    picked = []
    random.shuffle(pool)
    for c in pool:  # auch Distraktoren untereinander dürfen nicht gleichbedeutend sein
        if all(not (c["k_es"] & p["k_es"]) and not (c["k_de"] & p["k_de"]) for p in picked):
            picked.append(c)
        if len(picked) == n:
            break
    return picked


class VocabGame(RushGame):
    uses_translation = False

    def build_ui(self, lay):
        top = QHBoxLayout()
        top.addStretch()
        self.chip_holder = QHBoxLayout()
        self.chip_holder.setSpacing(8)
        top.addLayout(self.chip_holder)
        top.addStretch()
        lay.addLayout(top)
        self.direction_label = label("", "Small")
        self.direction_label.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.direction_label)
        self.prompt = label("", wrap=True)
        self.prompt.setAlignment(Qt.AlignCenter)
        self.prompt.setStyleSheet("font-size: 40px; font-weight: 900;")
        self.prompt.setMinimumHeight(64)
        lay.addWidget(self.prompt)
        lay.addSpacing(4)
        box = QWidget()
        self.options = QVBoxLayout(box)
        self.options.setContentsMargins(0, 0, 0, 0)
        self.options.setSpacing(9)
        self.buttons = []
        for i in range(N_OPTIONS):
            b = button("", "Option", lambda _=False, i=i: self.choose(i))
            self.options.addWidget(b)
            self.buttons.append(b)
        lay.addWidget(box)
        self.feedback = FeedbackLine()
        lay.addWidget(self.feedback)
        lay.addStretch()

    def reset(self):
        self.used = set()
        self.hint.setText("Tasten 1–5 = Antwort wählen   ·   Je weiter du kommst, desto schwerer die Wörter   ·   "
                          "Esc = beenden")
        self.prompt.setText("")
        self.feedback.clear()
        self.mine = None
        if self.category == "mine":
            pr = self.app.progress
            keys = set(pr.data.get("vocab", {})) | set(pr.favorites)
            mine = [w for w in WORDS if w["es"] in keys]
            if len(mine) >= MIN_MINE:
                self.mine = mine
            else:
                self.hint.setText(f"Du hast erst {len(mine)} Wörter gelernt (mind. {MIN_MINE} nötig) – "
                                  "diese Runde nutzt den ganzen Wortschatz. Lerne Lektionen im Bereich „Wortschatz“!")

    def next_question(self):
        if self.mine:
            t = target_level(self.qnum)
            fresh = [w for w in self.mine if w["es"] not in self.used]
            if not fresh:
                self.used.clear()
                fresh = self.mine
            easy = [w for w in fresh if w["level"] <= t + 1]
            word = self.draw(easy or fresh, lambda w: w["es"])
        else:
            # Erst die Stufe ziehen (Normalverteilung um die Zielstufe), dann innerhalb
            # der Stufe gewichtet nach früheren Antworten.
            level = pick_level(self.qnum)
            pool = [w for w in BY_LEVEL[level] if w["es"] not in self.used]
            if not pool:
                pool = [w for w in WORDS if w["es"] not in self.used] or WORDS
            word = self.draw(pool, lambda w: w["es"])
        self.used.add(word["es"])
        self.word = word
        self.direction = self.category if self.category in DIRECTIONS else random.choice(["es_de", "de_es"])
        src, dst = ("es", "de") if self.direction == "es_de" else ("de", "es")
        options = [word] + distractors(word)
        random.shuffle(options)
        self.opts = options
        self.answer_idx = options.index(word)

        while self.chip_holder.count():
            self.chip_holder.takeAt(0).widget().setParent(None)
        self.chip_holder.addWidget(chip(f"Stufe {word['level']}", LEVEL_COLORS[word["level"] - 1]))
        a, b = DIRECTIONS[self.direction]
        self.direction_label.setText(f"{a.upper()}  →  {b.upper()}")
        self.prompt.setText(word[src])
        for i, btn in enumerate(self.buttons):
            if i < len(options):
                btn.setText(f"{i + 1}    {options[i][dst]}".replace("&", "&&"))
                btn.show()
            else:
                btn.hide()
            flash_state(btn, "")
        self.feedback.clear()
        self.locked = False
        self.setFocus()

    def choose(self, i):
        if not self.playing or self.locked or i >= len(self.opts):
            return
        self.locked = True
        ok = i == self.answer_idx
        for j, btn in enumerate(self.buttons):
            flash_state(btn, "correct" if j == self.answer_idx else ("wrong" if j == i else "dim"))
        w = self.word
        src, dst = ("es", "de") if self.direction == "es_de" else ("de", "es")
        self.register(ok, None if ok else {
            "prompt": f"{w[src]}  <span style='color:#8A7F78; font-size:13px'>(Stufe {w['level']})</span>",
            "yours": self.opts[i][dst], "correct": w[dst],
            "extra": f"{w['es']} = {w['de']}"})
        if ok:
            self.advance_after(300)
        else:
            self.feedback.show_msg("bad", f"<b>{w['es']}</b> = <b>{w['de']}</b>")
            self.advance_after(1500)

    def on_key(self, e):
        if Qt.Key_1 <= e.key() <= Qt.Key_5:
            self.choose(e.key() - Qt.Key_1)
            return True
        return False


class Vocab(GameDef):
    key = "vocab"
    wrong_weight = 25.0
    title = "Vokabel-Jagd"
    icon = "🔤"
    tagline = "3.000 Wörter und Redewendungen, von „casa“ bis „idiosincrasia“ – wie weit kommst du?"
    rules = [
        "Ein Wort erscheint – wähle unter <b>5 Möglichkeiten</b> die richtige Übersetzung (Tasten <b>1–5</b>).",
        "Richtung frei wählbar: Spanisch → Deutsch, Deutsch → Spanisch oder gemischt.",
        "Jedes Wort hat eine Stufe von <b>1</b> (Grundwortschatz) bis <b>10</b> (sehr gehoben). "
        "Je weiter du kommst, desto schwerer wird es – zufällig gemischt um eine steigende Zielstufe.",
        "Die falschen Antworten sind gleiche Wortart und ähnlich schwer – raten wird schwierig.",
        "Achtung, falsche Freunde: <i>constipado</i> ist nicht „verstopft“, <i>la firma</i> nicht "
        "„die Firma“ und <i>el mantel</i> nicht „der Mantel“. Nach <b>3 Fehlern</b> ist Schluss.",
    ]
    categories = [("mix", "Gemischt"), ("es_de", "Spanisch → Deutsch"), ("de_es", "Deutsch → Spanisch"),
                  ("mine", "⭐ Meine Wörter")]
    widget = VocabGame
