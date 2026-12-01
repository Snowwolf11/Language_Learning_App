"""Einstufungstest (ca. 5 Minuten): Grammatik-Niveau und Wortschatz-Stufe schätzen.

Ablauf
- Grammatik: je Niveau (A1 → B2) 5 Auswahlfragen aus verschiedenen Lektionen.
  Ein Niveau gilt mit mind. 4 von 5 als bestanden; bei weniger als 3 richtigen endet der Grammatikteil.
- Wortschatz: 8 Wörter der Stufen 1 bis 8 (Spanisch → Deutsch, 4 Antworten).
  Nach zwei Fehlern in Folge ist Schluss.
- Jede Frage hat „Weiß ich nicht“ – raten ist nicht nötig.

Ergebnis „übernehmen“: Lektionen der bestandenen Niveaus zählen als gemeistert (werden aber beim
Auffrischen bald abgefragt), der Wortschatz startet auf der empfohlenen Stufe.
"""

import datetime as dt
import random

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from . import content
from .progress import MASTERED
from .theme import C
from .views import Page, render_question
from .widgets import Card, LevelBadge, label, button, clear_layout, progress_bar, repolish

PER_LEVEL = 5
PASS = 4
STOP_BELOW = 3
VOCAB_LEVELS = list(range(1, 9))


def _grammar_questions(level, rng):
    """Eine Frage je Lektion (Auswahlaufgaben mit 2–4 Optionen), zufällig aus 5 Lektionen des Niveaus."""
    topics = content.topics_for_level(level)
    rng.shuffle(topics)
    out = []
    for t in topics:
        pool = [e for e in t["exercises"] if e["type"] == "mc" and "___" in e["q"] and 2 <= len(e["options"]) <= 4
                and content.NO_ART not in e["options"]]
        if pool:
            out.append(rng.choice(pool))
        if len(out) == PER_LEVEL:
            break
    return out


def _vocab_question(level, rng):
    from .games.vocab import BY_LEVEL, distractors
    words = [w for w in BY_LEVEL[level] if len(w["es"].split()) <= 2]
    w = rng.choice(words)
    opts = [w] + distractors(w, 3)
    rng.shuffle(opts)
    return {"word": w, "options": [o["de"] for o in opts], "answer": w["de"]}


class PlacementView(Page):
    def __init__(self, app):
        super().__init__(app)
        self.stack = QStackedWidget()
        self.body.addWidget(self.stack)
        self.intro = QWidget()
        self.quiz = QWidget()
        self.result = QWidget()
        for w in (self.intro, self.quiz, self.result):
            self.stack.addWidget(w)
        self._build_intro()
        self._build_quiz()
        self.res_lay = QVBoxLayout(self.result)
        self.res_lay.setContentsMargins(0, 0, 0, 0)
        self.res_lay.setSpacing(14)
        self.setFocusPolicy(Qt.StrongFocus)
        self.after = None

    # ---- Einstieg --------------------------------------------------------
    def _build_intro(self):
        lay = QVBoxLayout(self.intro)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addStretch(1)
        row = QHBoxLayout()
        row.addStretch()
        card = Card(padding=36, spacing=12)
        card.setFixedWidth(640)
        icon = label("🧭", "AvatarHuge")
        icon.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(icon)
        self.i_title = label("Wie gut ist dein Spanisch schon?", "H1")
        self.i_title.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(self.i_title)
        txt = label("Mit dem <b>Einstufungstest</b> (ca. 5 Minuten) findet die App heraus, wo du stehst – "
                    "dann musst du nicht bei null anfangen, wenn du schon etwas Spanisch kannst.<br><br>"
                    "Weißt du eine Antwort nicht, drück einfach <b>„Weiß ich nicht“</b>. Raten bringt nichts – "
                    "es geht nur darum, den richtigen Startpunkt zu finden.", "Muted", wrap=True, rich=True)
        txt.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(txt)
        card.lay.addSpacing(10)
        btns = QHBoxLayout()
        self.zero_btn = button("Ich fange bei null an", "Secondary", self._skip)
        btns.addWidget(self.zero_btn)
        btns.addStretch()
        btns.addWidget(button("Test starten  →", "Primary", self.start))
        card.lay.addLayout(btns)
        row.addWidget(card)
        row.addStretch()
        lay.addLayout(row)
        lay.addStretch(2)

    def open(self, after=None):
        """after: Funktion, die nach Test/Überspringen aufgerufen wird (z. B. Startseite + Tour)."""
        self.after = after
        prev = self.app.progress.data.get("placement")
        self.zero_btn.setText("Abbrechen" if prev else "Ich fange bei null an")
        self.stack.setCurrentWidget(self.intro)

    def _skip(self):
        pr = self.app.progress
        if not pr.data.get("placement"):
            pr.data["placement"] = {"date": dt.date.today().isoformat(), "skipped": True}
            pr.save()
        self._done()

    def _done(self):
        if self.after:
            f, self.after = self.after, None
            f()
        else:
            self.app.go("home")

    # ---- Test ------------------------------------------------------------
    def _build_quiz(self):
        lay = QVBoxLayout(self.quiz)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(14)
        top = QHBoxLayout()
        top.addWidget(label("🧭 Einstufungstest", "H2"))
        top.addStretch()
        self.part = label("", "Muted")
        top.addWidget(self.part)
        lay.addLayout(top)
        self.bar_holder = QVBoxLayout()
        lay.addLayout(self.bar_holder)
        card = Card(padding=30, spacing=12)
        self.q_label = label("", "Question", wrap=True, rich=True)
        card.lay.addWidget(self.q_label)
        self.q_de = label("", "Translation", wrap=True)
        card.lay.addWidget(self.q_de)
        card.lay.addSpacing(6)
        self.opts = QVBoxLayout()
        self.opts.setSpacing(8)
        card.lay.addLayout(self.opts)
        card.lay.addSpacing(6)
        row = QHBoxLayout()
        row.addWidget(label("Tasten 1–4 · 0 = weiß ich nicht", "Small"))
        row.addStretch()
        row.addWidget(button("🤷  Weiß ich nicht", "Secondary", lambda: self._answer(None)))
        card.lay.addLayout(row)
        lay.addWidget(card)
        lay.addStretch()

    def start(self):
        self.rng = random.Random()
        self.levels = [c for c, _, _ in content.LEVELS]
        self.level_i = 0
        self.g_scores = {}
        self.vocab_i = 0
        self.v_results = []
        self.phase = "grammar"
        self.queue = _grammar_questions(self.levels[0], self.rng)
        self.q_i = 0
        self.answered = 0
        self.stack.setCurrentWidget(self.quiz)
        self._show()

    def _total_estimate(self):
        return len(self.levels) * PER_LEVEL + len(VOCAB_LEVELS)

    def _show(self):
        clear_layout(self.bar_holder)
        self.bar_holder.addWidget(progress_bar(100 * self.answered / self._total_estimate(), thin=True))
        clear_layout(self.opts)
        self.opt_btns = []
        if self.phase == "grammar":
            ex = self.queue[self.q_i]
            lvl = self.levels[self.level_i]
            self.part.setText(f"Teil 1 · Grammatik · Niveau {lvl} · Frage {self.q_i + 1}/{PER_LEVEL}")
            self.q_label.setText(render_question(ex))
            self.q_de.setText(f"🇩🇪 {ex['de']}" if ex.get("de") else "")
            self.q_de.setVisible(bool(ex.get("de")))
            options = list(ex["options"])
            self.rng.shuffle(options)
        else:
            q = self.queue[0]
            self.part.setText(f"Teil 2 · Wortschatz · Wort {self.vocab_i + 1}/{len(VOCAB_LEVELS)}")
            self.q_label.setText(f"Was bedeutet <b>{q['word']['es']}</b>?")
            self.q_de.hide()
            options = q["options"]
        for i, o in enumerate(options):
            b = button(f"{i + 1}    {o}".replace("&", "&&"), "Option", lambda _=False, o=o: self._answer(o))
            self.opts.addWidget(b)
            self.opt_btns.append((b, o))
        self.setFocus()

    def keyPressEvent(self, e):
        if self.stack.currentWidget() is self.quiz:
            if e.key() == Qt.Key_0:
                self._answer(None)
                return
            if Qt.Key_1 <= e.key() <= Qt.Key_4:
                i = e.key() - Qt.Key_1
                if i < len(self.opt_btns):
                    self._answer(self.opt_btns[i][1])
                return
        super().keyPressEvent(e)

    def _answer(self, choice):
        self.answered += 1
        if self.phase == "grammar":
            ex = self.queue[self.q_i]
            lvl = self.levels[self.level_i]
            self.g_scores.setdefault(lvl, 0)
            if choice == ex["answer"]:
                self.g_scores[lvl] += 1
            self.q_i += 1
            if self.q_i >= len(self.queue):
                score = self.g_scores[lvl]
                self.level_i += 1
                if score < STOP_BELOW or self.level_i >= len(self.levels):
                    self.answered += (len(self.levels) - self.level_i) * PER_LEVEL   # Fortschrittsbalken springt
                    self._start_vocab()
                    return
                self.queue = _grammar_questions(self.levels[self.level_i], self.rng)
                self.q_i = 0
        else:
            q = self.queue[0]
            self.v_results.append((VOCAB_LEVELS[self.vocab_i], choice == q["answer"]))
            self.vocab_i += 1
            two_wrong = len(self.v_results) >= 2 and not self.v_results[-1][1] and not self.v_results[-2][1]
            if self.vocab_i >= len(VOCAB_LEVELS) or two_wrong:
                self._finish()
                return
            self.queue = [_vocab_question(VOCAB_LEVELS[self.vocab_i], self.rng)]
        self._show()

    def _start_vocab(self):
        self.phase = "vocab"
        self.vocab_i = 0
        self.queue = [_vocab_question(VOCAB_LEVELS[0], self.rng)]
        self._show()

    # ---- Ergebnis --------------------------------------------------------
    def _levels_passed(self):
        passed = []
        for lvl in self.levels:
            if self.g_scores.get(lvl, 0) >= PASS:
                passed.append(lvl)
            else:
                break
        return passed

    def _vocab_stage(self):
        """Empfohlene Start-Stufe: eine über der höchsten sicher gewussten (Lücken zählen nicht)."""
        known = 0
        for lvl, ok in self.v_results:
            if ok:
                known = lvl
            else:
                break
        return max(1, min(10, known + 1 if known else 1))

    def _finish(self):
        passed = self._levels_passed()
        stage = self._vocab_stage()
        self.outcome = {"date": dt.date.today().isoformat(), "passed": passed, "scores": dict(self.g_scores),
                        "vocab_stage": stage}
        clear_layout(self.res_lay)
        head = label("Dein Ergebnis 🧭", "H1")
        self.res_lay.addWidget(head)
        if passed:
            nxt = next((c for c in self.levels if c not in passed), None)
            msg = (f"Du beherrschst die Grundlagen bis <b>{passed[-1]}</b>. "
                   + (f"Weiter geht's mit <b>{nxt}</b>." if nxt else "Du hast alle Niveaus bestanden – ¡enhorabuena!"))
        else:
            msg = "Am besten startest du ganz vorne bei <b>A1</b> – dort lernst du alles Schritt für Schritt."
        self.res_lay.addWidget(label(msg, "Muted", wrap=True, rich=True))
        card = Card(padding=24, spacing=10)
        card.lay.addWidget(label("Grammatik", "H2"))
        for lvl in self.levels:
            r = QHBoxLayout()
            r.addWidget(LevelBadge(lvl))
            sc = self.g_scores.get(lvl)
            r.addWidget(progress_bar(100 * (sc or 0) / PER_LEVEL, mastered=lvl in passed, thin=True), 1)
            r.addWidget(label("✓ bestanden" if lvl in passed else (f"{sc}/{PER_LEVEL}" if sc is not None
                                                                   else "nicht getestet"), "Small"))
            card.lay.addLayout(r)
        card.lay.addSpacing(6)
        card.lay.addWidget(label("Wortschatz", "H2"))
        known = sum(ok for _, ok in self.v_results)
        card.lay.addWidget(label(f"{known} von {len(self.v_results)} Wörtern gewusst · empfohlene Start-Stufe: "
                                 f"<b>Stufe {stage}</b>", rich=True))
        self.res_lay.addWidget(card)
        n_topics = sum(len(content.topics_for_level(l)) for l in passed)
        info = (f"„Übernehmen“ markiert die {n_topics} Lektionen bis {passed[-1]} als gemeistert. Keine Sorge: "
                "Sie kommen in den nächsten Tagen kurz zum Auffrischen – so siehst du, ob wirklich alles sitzt."
                if passed else "„Übernehmen“ setzt deinen Wortschatz auf die empfohlene Stufe.")
        self.res_lay.addWidget(label(info, "Small", wrap=True))
        btns = QHBoxLayout()
        btns.addWidget(button("Nicht übernehmen", "Secondary", self._done))
        btns.addStretch()
        btns.addWidget(button("Übernehmen  →", "Primary", self._apply))
        self.res_lay.addLayout(btns)
        self.res_lay.addStretch()
        self.stack.setCurrentWidget(self.result)

    def _apply(self):
        apply_placement(self.app.progress, self.outcome)
        self.app.progress.data.pop("daily", None)        # Tagesplan mit neuem Startpunkt neu berechnen
        self.app.progress.save()
        self._done()


def apply_placement(pr, outcome):
    pr.data["placement"] = outcome
    today = dt.date.today().isoformat()
    for lvl in outcome["passed"]:
        for t in content.topics_for_level(lvl):
            st = pr.data["topics"].setdefault(t["id"], {})
            if (st.get("best") or 0) < MASTERED:
                st.update({"best": MASTERED, "read": True, "placed": True, "last": today})
    pr.data["topic_reviews"] = {k: v for k, v in pr.data.get("topic_reviews", {}).items()}
    pr._schedule_existing_reviews()
    pr.data["vocab_start"] = outcome["vocab_stage"]
