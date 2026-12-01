"""Seiten des Wortschatz-Bereichs: Übersicht, Stufe, Lektion, Karteikarten,
Test, Wiederholung und Wörterbuch."""

import random

from PySide6.QtCore import Qt, QEvent, QTimer
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLineEdit, QComboBox, QListWidget,
    QListWidgetItem, QFrame, QStackedWidget, QTextBrowser, QSizePolicy, QPushButton,
)

from ..games import conjugation as cj
from ..games.vocab import distractors as vocab_distractors
from ..textcheck import check_answer
from ..theme import C
from ..views import Page
from ..widgets import (
    Card, ClickableCard, StatusChip, ProgressRing, label, button, clear_layout, progress_bar, repolish,
)
from . import model as m
from .topics import TOPIC_INFO

ACCENT_KEYS = ["á", "é", "í", "ó", "ú", "ñ", "ü"]
XP_PER_WORD = 2


# --------------------------------------------------------------------------
# Kleine Helfer
# --------------------------------------------------------------------------

def level_chip(level):
    lbl = label(f"Stufe {level}", "Chip")
    lbl.setStyleSheet(f"background:{m.LEVEL_COLORS[level - 1]}; color:white;")
    lbl.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
    return lbl


def speak_button(text_fn):
    b = button("🔊", "IconBtn", lambda: m.speak(text_fn()))
    b.setToolTip("Aussprechen (Taste S)")
    b.setVisible(m.can_speak())
    return b


def fav_button(app, es):
    b = button("", "IconBtn")
    b.setToolTip("Zu „Meine Wörter“ hinzufügen")

    def refresh():
        b.setText("⭐" if app.progress.is_favorite(es) else "☆")

    def toggle():
        app.progress.toggle_favorite(es)
        refresh()

    b.clicked.connect(toggle)
    refresh()
    return b


STATUS_DOT = {"new": ("○", "#C9BBAF", "Neu"), "learning": ("◐", "#E0A019", "Am Lernen"),
              "known": ("●", "#2E9E6A", "Gelernt")}


def status_dot(app, es):
    sym, color, text = STATUS_DOT[app.progress.vocab_status(es)]
    lbl = label(sym)
    lbl.setStyleSheet(f"color:{color}; font-size:18px;")
    lbl.setToolTip(text)
    return lbl


def lesson_status(app, les):
    best = app.progress.lesson_best(les["id"])
    if best is not None and best >= 80:
        return "mastered"
    if best is not None or app.progress.vocab_learned(les["words"]):
        return "practiced"
    return "new"


def example_html(entry, small=False):
    ex = m.example(entry)
    if not ex:
        return ""
    fs = "14px" if small else "16px"
    return (f"<span style='font-size:{fs}'>„{ex[0]}“</span><br>"
            f"<span style='color:{C['muted']}; font-size:{fs}'><i>{ex[1]}</i></span>")


# --------------------------------------------------------------------------
# Übersicht
# --------------------------------------------------------------------------

class VocabHome(Page):
    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        total = len(m.ENTRIES)
        self.body.addWidget(label("Wortschatz", "H1"))
        total_txt = f"{total:,}".replace(",", ".")
        self.body.addWidget(label(f"{total_txt} Wörter in 10 Stufen und {len(m.LESSONS)} Lektionen – nach Themen "
                                  "geordnet, mit Aussprache und Wiederholung im richtigen Moment.",
                                  "Muted", wrap=True))
        row = QHBoxLayout()
        row.setSpacing(16)

        due = len(pr.vocab_due())
        rev = Card(padding=24)
        rev.lay.addWidget(label("🔁  Wiederholen", "H2"))
        n = label(str(due), "BigNumber")
        rev.lay.addWidget(n)
        rev.lay.addWidget(label("Wörter sind heute fällig" if due != 1 else "Wort ist heute fällig", "Muted"))
        rev.lay.addWidget(label("Gelernte Wörter kommen nach 1, 3, 7, 21 und 60 Tagen wieder – "
                                "genau dann, wenn du sie fast vergessen hättest.", "Small", wrap=True))
        rev.lay.addStretch()
        b = button(f"Jetzt wiederholen ({due})" if due else "Nichts fällig – super!", "Primary",
                   self.app.start_vocab_review)
        b.setEnabled(due > 0)
        rev.lay.addWidget(b)
        row.addWidget(rev, 1)

        stats = Card(padding=24)
        stats.lay.addWidget(label("📊  Dein Wortschatz", "H2"))
        learned, known = pr.vocab_learned(), pr.vocab_known()
        stats.lay.addWidget(label(f"{learned}", "BigNumber"))
        stats.lay.addWidget(label(f"von {total} Wörtern gelernt", "Muted"))
        stats.lay.addWidget(progress_bar(100 * learned / total))
        stats.lay.addWidget(label(f"Davon sicher im Langzeitgedächtnis: {known}", "Small", wrap=True))
        stats.lay.addStretch()
        row.addWidget(stats, 1)

        dic = Card(padding=24)
        dic.lay.addWidget(label("📕  Wörterbuch", "H2"))
        dic.lay.addWidget(label("Suche in beide Richtungen, Filter nach Stufe, Thema und Wortart, "
                                "Konjugationstabellen für Verben.", "Muted", wrap=True))
        dic.lay.addStretch()
        dic.lay.addWidget(button("Wörterbuch öffnen", "Secondary", lambda: self.app.open_dictionary()))
        dic.lay.addWidget(button(f"⭐  Meine Wörter ({len(pr.favorites)})", "Ghost",
                                 lambda: self.app.open_dictionary(favorites=True)))
        row.addWidget(dic, 1)
        self.body.addLayout(row)

        levels = Card(padding=24, spacing=10)
        levels.lay.addWidget(label("Stufen", "H2"))
        suggested = None
        for lv in range(1, 11):
            lessons = m.LESSONS_BY_LEVEL[lv]
            words = [w for les in lessons for w in les["words"]]
            done = sum(1 for les in lessons if lesson_status(self.app, les) == "mastered")
            learned_lv = pr.vocab_learned(words)
            if suggested is None and done < len(lessons):
                suggested = lv
            line = QHBoxLayout()
            line.setSpacing(14)
            line.addWidget(level_chip(lv))
            box = QVBoxLayout()
            box.setSpacing(2)
            box.addWidget(label(m.LEVEL_NAMES[lv], "H3"))
            box.addWidget(label(f"{done} / {len(lessons)} Lektionen · {learned_lv} / {len(words)} Wörter", "Small"))
            line.addLayout(box, 2)
            line.addWidget(progress_bar(100 * learned_lv / len(words), mastered=done == len(lessons)), 3)
            kind = "Primary" if lv == suggested else "Secondary"
            line.addWidget(button("Weiter  →" if lv == suggested else "Öffnen", kind,
                                  lambda _=False, l=lv: self.app.open_vocab_level(l)))
            levels.lay.addLayout(line)
        self.body.addWidget(levels)
        self.body.addStretch()


# --------------------------------------------------------------------------
# Eine Stufe
# --------------------------------------------------------------------------

class VocabLevelView(Page):
    COLS = 3

    def show_level(self, level):
        self.level = level
        clear_layout(self.body)
        self.body.addWidget(button("←  Wortschatz", "Ghost", lambda: self.app.go("vocab")), 0, Qt.AlignLeft)
        head = QHBoxLayout()
        head.setSpacing(12)
        head.addWidget(level_chip(level))
        head.addWidget(label(m.LEVEL_NAMES[level], "H1"))
        head.addStretch()
        self.body.addLayout(head)
        lessons = m.LESSONS_BY_LEVEL[level]
        words = sum(len(les["words"]) for les in lessons)
        self.body.addWidget(label(f"{len(lessons)} Lektionen · {words} Wörter. Ab 80 % im Test gilt eine Lektion "
                                  "als gelernt.", "Muted"))
        grid = QGridLayout()
        grid.setSpacing(16)
        for i, les in enumerate(lessons):
            grid.addWidget(self._card(les), i // self.COLS, i % self.COLS)
        for c in range(self.COLS):
            grid.setColumnStretch(c, 1)
        self.body.addLayout(grid)
        self.body.addStretch()

    def _card(self, les):
        pr = self.app.progress
        card = ClickableCard(padding=18, spacing=6)
        card.setMinimumHeight(150)
        top = QHBoxLayout()
        top.addWidget(label(les["emoji"], "Emoji"))
        top.addStretch()
        top.addWidget(StatusChip(lesson_status(self.app, les)))
        card.lay.addLayout(top)
        card.lay.addWidget(label(les["title"], "H3", wrap=True))
        card.lay.addWidget(label(f"{len(les['words'])} Wörter · " +
                                 ", ".join(m.split_article(w["es"])[1] for w in les["words"][:3]) + " …",
                                 "Small", wrap=True))
        card.lay.addStretch()
        learned = pr.vocab_learned(les["words"])
        card.lay.addWidget(progress_bar(100 * learned / len(les["words"]),
                                        mastered=lesson_status(self.app, les) == "mastered", thin=True))
        best = pr.lesson_best(les["id"])
        card.lay.addWidget(label(f"Bester Test: {best} %" if best is not None else "Noch nicht getestet", "Small"))
        card.clicked.connect(lambda lid=les["id"]: self.app.open_vocab_lesson(lid))
        return card


# --------------------------------------------------------------------------
# Eine Lektion (Wortliste)
# --------------------------------------------------------------------------

class VocabLessonView(Page):
    def show_lesson(self, lesson_id):
        les = m.LESSON_BY_ID[lesson_id]
        self.lesson = les
        clear_layout(self.body)
        self.body.addWidget(button(f"←  Stufe {les['level']} · {m.LEVEL_NAMES[les['level']]}", "Ghost",
                                   lambda: self.app.open_vocab_level(les["level"])), 0, Qt.AlignLeft)
        head = QHBoxLayout()
        head.setSpacing(14)
        icon = label(les["emoji"])
        icon.setStyleSheet("font-size: 40px;")
        head.addWidget(icon)
        t = QVBoxLayout()
        t.setSpacing(2)
        t.addWidget(label(les["title"], "H1"))
        best = self.app.progress.lesson_best(les["id"])
        t.addWidget(label(f"Stufe {les['level']} · {len(les['words'])} Wörter"
                          + (f" · bester Test {best} %" if best is not None else ""), "Muted"))
        head.addLayout(t, 1)
        head.addWidget(button("🃏  Karteikarten", "Secondary", lambda: self.app.start_flashcards(les["id"])))
        head.addWidget(button("✍️  Test starten", "Primary", lambda: self.app.start_vocab_test(les["id"])))
        self.body.addLayout(head)

        tip = label("So lernst du am besten: erst die Karteikarten durchgehen, dann den Test machen. "
                    "Ab 80 % gilt die Lektion als gelernt und die Wörter kommen in deine Wiederholung. "
                    f"Artikel: <span style='color:{m.MASC_COLOR}'><b>blau = männlich</b></span>, "
                    f"<span style='color:{m.FEM_COLOR}'><b>rot = weiblich</b></span>.",
                    "Small", wrap=True, rich=True)
        self.body.addWidget(tip)

        card = Card(padding=20, spacing=0)
        grid = QGridLayout()
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(4)
        r = 0
        for i, w in enumerate(les["words"]):
            if i:
                line = QFrame()
                line.setFixedHeight(1)
                line.setStyleSheet(f"background:{C['border']};")
                grid.addWidget(line, r, 0, 1, 6)
                r += 1
            grid.addWidget(speak_button(lambda e=w: e["es"]), r, 0)
            es = label(m.es_html(w, size=17), rich=True)
            grid.addWidget(es, r, 1)
            grid.addWidget(label(w["de"]), r, 2)
            ex = example_html(w, small=True)
            if ex:
                grid.addWidget(label(ex, wrap=True, rich=True), r + 1, 1, 1, 2)
            grid.addWidget(status_dot(self.app, w["es"]), r, 4)
            grid.addWidget(fav_button(self.app, w["es"]), r, 5)
            r += 2 if ex else 1
        grid.setColumnStretch(1, 2)
        grid.setColumnStretch(2, 2)
        card.lay.addLayout(grid)
        self.body.addWidget(card)

        nxt = m.next_lesson(les["id"])
        if nxt:
            row = QHBoxLayout()
            row.addStretch()
            row.addWidget(button(f"Nächste Lektion: {nxt['emoji']} {nxt['title']} (Stufe {nxt['level']})  →", "Ghost",
                                 lambda: self.app.open_vocab_lesson(nxt["id"])))
            self.body.addLayout(row)
        self.body.addStretch()


# --------------------------------------------------------------------------
# Karteikarten
# --------------------------------------------------------------------------

class FlashcardView(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        self.setFocusPolicy(Qt.StrongFocus)
        root = QVBoxLayout(self)
        root.setContentsMargins(36, 22, 36, 24)
        top = QHBoxLayout()
        top.addWidget(button("✕  Schließen", "Ghost", self._close))
        self.title = label("", "Muted")
        top.addWidget(self.title)
        top.addStretch()
        self.reverse = button("Deutsch zuerst", "Toggle", self._toggle_reverse)
        self.reverse.setCheckable(True)
        top.addWidget(self.reverse)
        self.counter = label("", "H3")
        top.addWidget(self.counter)
        root.addLayout(top)
        self.bar = progress_bar(0, thin=True)
        root.addWidget(self.bar)
        root.addStretch(1)

        center = QHBoxLayout()
        center.addStretch(1)
        self.card = QFrame()
        self.card.setObjectName("Flashcard")
        self.card.setMinimumSize(640, 380)
        self.card.setCursor(Qt.PointingHandCursor)
        cl = QVBoxLayout(self.card)
        cl.setContentsMargins(40, 30, 40, 30)
        cl.setSpacing(10)
        chips = QHBoxLayout()
        self.chip_holder = QHBoxLayout()
        chips.addLayout(self.chip_holder)
        chips.addStretch()
        self.speak = speak_button(lambda: self.word["es"])
        chips.addWidget(self.speak)
        cl.addLayout(chips)
        cl.addStretch()
        self.front = label("", wrap=True, rich=True)
        self.front.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.front)
        self.note = label("", "Small")
        self.note.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.note)
        self.divider = QFrame()
        self.divider.setFixedHeight(1)
        self.divider.setStyleSheet(f"background:{C['border']};")
        cl.addWidget(self.divider)
        self.back = label("", wrap=True, rich=True)
        self.back.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.back)
        self.example = label("", wrap=True, rich=True)
        self.example.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.example)
        self.hint_card = label("Klicken oder Leertaste zum Umdrehen", "Small")
        self.hint_card.setAlignment(Qt.AlignCenter)
        cl.addStretch()
        cl.addWidget(self.hint_card)
        self.card.mousePressEvent = lambda e: self.flip()
        center.addWidget(self.card, 4)
        center.addStretch(1)
        root.addLayout(center)
        root.addStretch(1)

        nav = QHBoxLayout()
        nav.addStretch()
        nav.addWidget(button("←  Zurück", "Secondary", self.prev))
        nav.addWidget(button("Umdrehen", "Secondary", self.flip))
        self.next_btn = button("Weiter  →", "Primary", self.next)
        self.next_btn.setMinimumWidth(170)
        nav.addWidget(self.next_btn)
        nav.addStretch()
        root.addLayout(nav)
        hint = label("Tasten: Leertaste = umdrehen · ← → = blättern · S = anhören · Esc = schließen", "Small")
        hint.setAlignment(Qt.AlignCenter)
        root.addWidget(hint)

    def start(self, lesson_id):
        self.lesson = m.LESSON_BY_ID[lesson_id]
        self.words = list(self.lesson["words"])
        random.shuffle(self.words)
        self.idx = 0
        self.title.setText(f"{self.lesson['emoji']} {self.lesson['title']} · Stufe {self.lesson['level']}")
        self._show()
        self.setFocus()

    def _toggle_reverse(self):
        self._show()
        self.setFocus()

    def _show(self, flipped=False):
        self.flipped = flipped
        w = self.words[self.idx]
        self.word = w
        n = len(self.words)
        self.counter.setText(f"{self.idx + 1} / {n}")
        self.bar.setValue(int(100 * (self.idx + 1) / n))
        while self.chip_holder.count():
            self.chip_holder.takeAt(0).widget().setParent(None)
        name, emoji = TOPIC_INFO.get(w["topic"], ("", ""))
        self.chip_holder.addWidget(level_chip(w["level"]))
        es = m.es_html(w, size=40)
        de = f"<span style='font-size:30px; font-weight:800'>{w['de']}</span>"
        rev = self.reverse.isChecked()
        self.front.setText(de if rev else es)
        self.back.setText(es if rev else de)
        self.note.setText(m.gender_note(w))
        self.note.setVisible(bool(m.gender_note(w)) and (flipped or not rev))
        self.example.setText(example_html(w))
        for wd in (self.divider, self.back, self.example):
            wd.setVisible(flipped)
        self.example.setVisible(flipped and bool(m.example(w)))
        self.hint_card.setVisible(not flipped)
        last = self.idx == n - 1
        self.next_btn.setText("Zum Test  ✍️" if last and flipped else "Weiter  →")

    def flip(self):
        self._show(not self.flipped)
        if self.flipped and self.reverse.isChecked():
            m.speak(self.word["es"])

    def next(self):
        if self.idx < len(self.words) - 1:
            self.idx += 1
            self._show()
        elif self.flipped:
            self.app.start_vocab_test(self.lesson["id"])
        else:
            self.flip()

    def prev(self):
        if self.idx > 0:
            self.idx -= 1
            self._show()

    def _close(self):
        self.app.open_vocab_lesson(self.lesson["id"])

    def keyPressEvent(self, e):
        k = e.key()
        if k == Qt.Key_Space:
            self.flip()
        elif k in (Qt.Key_Right, Qt.Key_Return, Qt.Key_Enter):
            self.next()
        elif k == Qt.Key_Left:
            self.prev()
        elif k == Qt.Key_S:
            m.speak(self.word["es"])
        elif k == Qt.Key_Escape:
            self._close()
        else:
            super().keyPressEvent(e)


# --------------------------------------------------------------------------
# Lektionstest
# --------------------------------------------------------------------------

def check_spanish(user, entry):
    """Prüft eine getippte spanische Antwort.
    Gibt (ergebnis, hinweis) zurück; ergebnis in 'correct' | 'almost' | 'wrong'."""
    art, rest = m.split_article(entry["es"])
    res = check_answer(user, [entry["es"]])
    if res != "wrong":
        return res, ""
    if art:
        res = check_answer(user, [rest])
        if res != "wrong":
            return res, f"Richtig – mit Artikel: <b>{entry['es']}</b>"
        u_art, u_rest = m.split_article(user.strip().lower())
        if u_art and check_answer(u_rest, [rest]) != "wrong":
            return "wrong", f"Falscher Artikel! Richtig: <b>{entry['es']}</b> ({m.gender_note(entry)})"
    return "wrong", ""


class VocabTestView(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        self.setFocusPolicy(Qt.StrongFocus)
        self.stack = QStackedWidget(self)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(self.stack)
        self.quiz = QWidget()
        self.result = Page(app)
        self.stack.addWidget(self.quiz)
        self.stack.addWidget(self.result)
        self._build_quiz()

    def _build_quiz(self):
        root = QVBoxLayout(self.quiz)
        root.setContentsMargins(36, 22, 36, 24)
        top = QHBoxLayout()
        top.setSpacing(16)
        top.addWidget(button("✕  Beenden", "Ghost", self._quit))
        self.bar = progress_bar(0)
        top.addWidget(self.bar, 1)
        self.counter = label("", "Muted")
        top.addWidget(self.counter)
        root.addLayout(top)

        center = QHBoxLayout()
        center.addStretch(1)
        colw = QWidget()
        colw.setMaximumWidth(760)
        colw.setMinimumWidth(520)
        col = QVBoxLayout(colw)
        col.setContentsMargins(0, 30, 0, 0)
        col.setSpacing(14)
        center.addWidget(colw, 6)
        center.addStretch(1)
        root.addLayout(center, 1)

        self.phase = label("", "Small")
        col.addWidget(self.phase)
        prow = QHBoxLayout()
        self.prompt = label("", wrap=True, rich=True)
        prow.addWidget(self.prompt, 1)
        self.speak = speak_button(lambda: self.cur["es"])
        prow.addWidget(self.speak)
        col.addLayout(prow)

        self.opt_box = QWidget()
        self.opts = QVBoxLayout(self.opt_box)
        self.opts.setContentsMargins(0, 0, 0, 0)
        self.opts.setSpacing(10)
        col.addWidget(self.opt_box)

        self.gap_box = QWidget()
        g = QVBoxLayout(self.gap_box)
        g.setContentsMargins(0, 0, 0, 0)
        self.entry = QLineEdit()
        self.entry.setObjectName("Answer")
        self.entry.setPlaceholderText("Auf Spanisch – bei Nomen mit Artikel (el / la) …")
        self.entry.installEventFilter(self)
        g.addWidget(self.entry)
        keys = QHBoxLayout()
        keys.setSpacing(6)
        for ch in ACCENT_KEYS:
            keys.addWidget(button(ch, "Key", lambda _=False, c=ch: (self.entry.insert(c), self.entry.setFocus())))
        keys.addStretch()
        self.dunno = button("Weiß ich nicht", "Ghost", lambda: self._resolve("wrong", "", ""))
        keys.addWidget(self.dunno)
        g.addLayout(keys)
        col.addWidget(self.gap_box)

        self.feedback = QFrame()
        self.feedback.setObjectName("Feedback")
        fb = QVBoxLayout(self.feedback)
        fb.setContentsMargins(20, 14, 20, 14)
        self.fb_title = label("", "FeedbackTitle")
        self.fb_text = label("", wrap=True, rich=True)
        fb.addWidget(self.fb_title)
        fb.addWidget(self.fb_text)
        col.addWidget(self.feedback)
        col.addStretch()

        bottom = QHBoxLayout()
        self.hint = label("", "Small")
        bottom.addWidget(self.hint)
        bottom.addStretch()
        self.action = button("Prüfen", "Primary", self._action)
        self.action.setMinimumWidth(170)
        bottom.addWidget(self.action)
        root.addLayout(bottom)

    # ---- Ablauf ----------------------------------------------------------
    def start(self, lesson_id):
        self.lesson = m.LESSON_BY_ID[lesson_id]
        words = list(self.lesson["words"])
        part1 = [("mc", w, random.choice(["es_de", "de_es"])) for w in words]
        part2 = [("type", w, "de_es") for w in words]
        random.shuffle(part1)
        random.shuffle(part2)
        self.questions = part1 + part2
        self.wrong = set()
        self.correct_count = 0
        self.mistakes = []
        self.idx = 0
        self.stack.setCurrentWidget(self.quiz)
        self._show()

    def _show(self):
        kind, w, direction = self.questions[self.idx]
        self.cur = w
        self.answered = False
        n = len(self.questions)
        self.bar.setValue(int(100 * self.idx / n))
        self.counter.setText(f"{self.idx + 1} / {n}")
        half = len(self.questions) // 2
        self.phase.setText("TEIL 1 · RICHTIGE ÜBERSETZUNG WÄHLEN" if self.idx < half
                           else "TEIL 2 · AUF SPANISCH SCHREIBEN")
        self.feedback.hide()
        if kind == "mc":
            src_html = m.es_html(w, size=34) if direction == "es_de" else \
                f"<span style='font-size:34px; font-weight:800'>{w['de']}</span>"
            self.prompt.setText(src_html)
            self.speak.setVisible(m.can_speak() and direction == "es_de")
            self.gap_box.hide()
            self.opt_box.show()
            clear_layout(self.opts)
            choices = [w] + vocab_distractors(w, 3)
            random.shuffle(choices)
            self.choices = choices
            self.option_buttons = []
            for i, c in enumerate(choices):
                text = c["de"] if direction == "es_de" else c["es"]
                b = button(f"{i + 1}    {text}".replace("&", "&&"), "Option", lambda _=False, i=i: self._choose(i))
                b.setProperty("state", "")
                self.opts.addWidget(b)
                self.option_buttons.append(b)
            self.action.hide()
            self.hint.setText("Tasten 1–4 zum Auswählen")
            if direction == "es_de":
                m.speak(w["es"])
            self.setFocus()
        else:
            self.prompt.setText(f"<span style='font-size:34px; font-weight:800'>{w['de']}</span>")
            self.speak.setVisible(False)
            self.opt_box.hide()
            self.gap_box.show()
            self.entry.clear()
            self.entry.setEnabled(True)
            self.entry.setProperty("state", "")
            repolish(self.entry)
            self.dunno.show()
            self.action.setText("Prüfen")
            self.action.show()
            self.hint.setText("Enter = prüfen · Nomen mit Artikel schreiben (el / la)")
            QTimer.singleShot(0, self.entry.setFocus)

    def _choose(self, i):
        if self.answered:
            return
        kind, w, direction = self.questions[self.idx]
        right = self.choices.index(w)
        for j, b in enumerate(self.option_buttons):
            b.setProperty("state", "correct" if j == right else ("wrong" if j == i else "dim"))
            repolish(b)
        yours = self.choices[i]["de" if direction == "es_de" else "es"]
        self._resolve("correct" if i == right else "wrong", "", yours)

    def _check(self):
        if self.answered or not self.entry.text().strip():
            return
        res, note = check_spanish(self.entry.text(), self.cur)
        self.entry.setProperty("state", res)
        repolish(self.entry)
        self._resolve(res, note, self.entry.text().strip())

    def _resolve(self, res, note, yours):
        if self.answered:
            return
        self.answered = True
        kind, w, direction = self.questions[self.idx]
        ok = res != "wrong"
        from .. import sounds
        sounds.play(self.app, "ok" if ok else "bad")
        if ok:
            self.correct_count += 1
        else:
            self.wrong.add(w["es"])
            self.mistakes.append((w, yours))
        if kind == "type":
            self.entry.setEnabled(False)
            self.dunno.hide()
        answer = m.es_html(w, size=17) if (kind == "type" or direction == "de_es") else w["de"]
        if res == "correct":
            title, kind_fb, color = "¡Correcto!  ✓", "ok", C["ok"]
            text = note or f"{m.es_html(w)} = {w['de']}"
        elif res == "almost":
            title, kind_fb, color = "Fast – achte auf die Akzente!", "almost", C["warn"]
            text = f"Richtig geschrieben: {m.es_html(w)}"
        else:
            title, kind_fb, color = "Leider falsch", "bad", C["bad"]
            text = note or f"Richtig: {answer}"
        ex = example_html(w, small=True)
        if ex:
            text += "<br><br>" + ex
        self.fb_title.setText(title)
        self.fb_title.setStyleSheet(f"color:{color};")
        self.fb_text.setText(text)
        self.feedback.setProperty("kind", kind_fb)
        repolish(self.feedback)
        self.feedback.show()
        if kind == "type":
            m.speak(w["es"])
        last = self.idx == len(self.questions) - 1
        self.action.setText("Ergebnis  →" if last else "Weiter  →")
        self.action.show()
        self.hint.setText("Enter = weiter")
        self.setFocus()

    def _action(self):
        if self.answered:
            self._next()
        else:
            self._check()

    def _next(self):
        if self.idx + 1 < len(self.questions):
            self.idx += 1
            self._show()
        else:
            self._finish()

    def eventFilter(self, obj, e):
        if obj is self.entry and e.type() == QEvent.KeyPress and e.key() in (Qt.Key_Return, Qt.Key_Enter):
            self._action()
            return True
        return super().eventFilter(obj, e)

    def keyPressEvent(self, e):
        k = e.key()
        if k in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space) and self.stack.currentWidget() is self.quiz:
            if self.answered:
                self._next()
            return
        if (self.stack.currentWidget() is self.quiz and not self.answered and Qt.Key_1 <= k <= Qt.Key_4
                and self.questions[self.idx][0] == "mc"):
            i = k - Qt.Key_1
            if i < len(self.option_buttons):
                self._choose(i)
            return
        if k == Qt.Key_Escape:
            self._quit()
            return
        super().keyPressEvent(e)

    def _quit(self):
        self.app.open_vocab_lesson(self.lesson["id"])

    # ---- Ergebnis --------------------------------------------------------
    def _finish(self):
        pr = self.app.progress
        n = len(self.questions)
        percent = round(100 * self.correct_count / n)
        for w in self.lesson["words"]:
            pr.vocab_answer(w["es"], w["es"] not in self.wrong)
        xp = self.correct_count * XP_PER_WORD
        pr.finish_vocab_lesson(self.lesson["id"], percent, xp)
        self.app.refresh_sidebar()

        body = self.result.body
        clear_layout(body)
        wrap = QHBoxLayout()
        wrap.addStretch(1)
        colw = QWidget()
        colw.setMaximumWidth(720)
        col = QVBoxLayout(colw)
        col.setSpacing(14)
        wrap.addWidget(colw, 4)
        wrap.addStretch(1)
        body.addLayout(wrap)
        passed = percent >= 80
        ring = ProgressRing(percent, size=170, color=C["ok"] if passed else C["accent"])
        col.addWidget(ring, 0, Qt.AlignHCenter)
        t = label("¡Lección aprendida! 🎉" if passed else "¡Casi! Noch einmal üben 💪", "H1")
        t.setAlignment(Qt.AlignCenter)
        col.addWidget(t)
        msg = (f"{len(self.lesson['words'])} Wörter sind jetzt in deiner Wiederholung – sie kommen "
               "automatisch wieder, wenn sie fällig sind." if passed else
               "Ab 80 % gilt die Lektion als gelernt. Geh die Karteikarten noch einmal durch und versuch es erneut.")
        s = label(msg + f"  +{xp} XP", "Muted", wrap=True)
        s.setAlignment(Qt.AlignCenter)
        col.addWidget(s)
        btns = QHBoxLayout()
        btns.addStretch()
        lid = self.lesson["id"]
        btns.addWidget(button("🃏  Karteikarten", "Secondary", lambda: self.app.start_flashcards(lid)))
        btns.addWidget(button("Nochmal testen", "Secondary", lambda: self.app.start_vocab_test(lid)))
        nxt = m.next_lesson(lid)
        if passed and nxt:
            btns.addWidget(button(f"Nächste Lektion  →", "Primary", lambda: self.app.open_vocab_lesson(nxt["id"])))
        else:
            btns.addWidget(button("Zur Lektion", "Primary", lambda: self.app.open_vocab_lesson(lid)))
        btns.addStretch()
        col.addLayout(btns)
        if self.mistakes:
            col.addWidget(label("Diese Wörter solltest du dir noch einmal ansehen", "H2"))
            seen = set()
            for w, yours in self.mistakes:
                if w["es"] in seen:
                    continue
                seen.add(w["es"])
                c = Card(padding=14, spacing=2, with_shadow=False)
                row = QHBoxLayout()
                row.addWidget(label(f"{m.es_html(w, size=17)} &nbsp;=&nbsp; {w['de']}", rich=True), 1)
                row.addWidget(speak_button(lambda e=w: e["es"]))
                c.lay.addLayout(row)
                if yours:
                    c.lay.addWidget(label(f"Deine Antwort: <span style='color:{C['bad']}'>{yours}</span>",
                                          "Small", rich=True))
                col.addWidget(c)
        body.addStretch()
        self.stack.setCurrentWidget(self.result)


# --------------------------------------------------------------------------
# Wiederholung (Spaced Repetition)
# --------------------------------------------------------------------------

class ReviewView(QWidget):
    MAX = 50

    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        self.setFocusPolicy(Qt.StrongFocus)
        root = QVBoxLayout(self)
        root.setContentsMargins(36, 22, 36, 24)
        top = QHBoxLayout()
        top.addWidget(button("✕  Beenden", "Ghost", self._end))
        self.bar = progress_bar(0)
        top.addWidget(self.bar, 1)
        self.counter = label("", "Muted")
        top.addWidget(self.counter)
        root.addLayout(top)
        root.addStretch(1)

        center = QHBoxLayout()
        center.addStretch(1)
        self.card = QFrame()
        self.card.setObjectName("Flashcard")
        self.card.setMinimumSize(640, 360)
        cl = QVBoxLayout(self.card)
        cl.setContentsMargins(40, 30, 40, 30)
        cl.setSpacing(10)
        chips = QHBoxLayout()
        self.chip_holder = QHBoxLayout()
        chips.addLayout(self.chip_holder)
        chips.addStretch()
        self.speak = speak_button(lambda: self.word["es"])
        chips.addWidget(self.speak)
        cl.addLayout(chips)
        cl.addStretch()
        self.front = label("", wrap=True, rich=True)
        self.front.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.front)
        self.back = label("", wrap=True, rich=True)
        self.back.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.back)
        self.example = label("", wrap=True, rich=True)
        self.example.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.example)
        cl.addStretch()
        center.addWidget(self.card, 4)
        center.addStretch(1)
        root.addLayout(center)
        root.addStretch(1)

        nav = QHBoxLayout()
        nav.addStretch()
        self.reveal_btn = button("Aufdecken  (Leertaste)", "Primary", self.reveal)
        self.reveal_btn.setMinimumWidth(240)
        nav.addWidget(self.reveal_btn)
        self.no_btn = button("✗  Nicht gewusst  (1)", "Danger", lambda: self.rate(False))
        self.yes_btn = button("✓  Gewusst  (2)", "Primary", lambda: self.rate(True))
        self.no_btn.setMinimumWidth(220)
        self.yes_btn.setMinimumWidth(220)
        nav.addWidget(self.no_btn)
        nav.addWidget(self.yes_btn)
        nav.addStretch()
        root.addLayout(nav)
        self.hint = label("Sei ehrlich zu dir: „Gewusst“ nur, wenn es dir wirklich sofort eingefallen ist.", "Small")
        self.hint.setAlignment(Qt.AlignCenter)
        root.addWidget(self.hint)

    def start(self):
        due = self.app.progress.vocab_due()
        random.shuffle(due)
        self.queue = [m.ENTRY_BY_ES[es] for es in due[:self.MAX] if es in m.ENTRY_BY_ES]
        self.total = len(self.queue)
        self.failed = set()
        self.known = 0
        self.done = 0
        if not self.queue:
            self.app.go("vocab")
            return
        self._show()

    def _show(self):
        w = self.queue[0]
        self.word = w
        self.revealed = False
        self.direction = random.choice(["es_de", "de_es"])
        self.counter.setText(f"noch {len(self.queue)}")
        self.bar.setValue(int(100 * self.done / max(1, self.total)))
        while self.chip_holder.count():
            self.chip_holder.takeAt(0).widget().setParent(None)
        self.chip_holder.addWidget(level_chip(w["level"]))
        if self.direction == "es_de":
            self.front.setText(m.es_html(w, size=40))
            m.speak(w["es"])
        else:
            self.front.setText(f"<span style='font-size:32px; font-weight:800'>{w['de']}</span>")
        self.speak.setVisible(m.can_speak() and self.direction == "es_de")
        self.back.hide()
        self.example.hide()
        self.reveal_btn.show()
        self.no_btn.hide()
        self.yes_btn.hide()
        self.setFocus()

    def reveal(self):
        if self.revealed:
            return
        self.revealed = True
        w = self.word
        if self.direction == "es_de":
            self.back.setText(f"<span style='font-size:28px; font-weight:800'>{w['de']}</span>")
        else:
            self.back.setText(m.es_html(w, size=34) +
                              (f"<br><span style='color:{C['muted']}; font-size:13px'>{m.gender_note(w)}</span>"
                               if m.gender_note(w) else ""))
            m.speak(w["es"])
        self.back.show()
        self.example.setText(example_html(w))
        self.example.setVisible(bool(m.example(w)))
        self.speak.setVisible(m.can_speak())
        self.reveal_btn.hide()
        self.no_btn.show()
        self.yes_btn.show()

    def rate(self, knew):
        if not self.revealed:
            return
        w = self.queue.pop(0)
        if w["es"] not in self.failed:
            self.app.progress.vocab_answer(w["es"], knew, review=True)
            self.done += 1
            if knew:
                self.known += 1
        if not knew and w["es"] not in self.failed:
            self.failed.add(w["es"])
            self.queue.append(w)  # am Ende der Runde noch einmal
        if self.queue:
            self._show()
        else:
            self._end()

    def _end(self):
        xp = self.known * XP_PER_WORD
        self.app.progress.add_xp(xp)
        self.app.refresh_sidebar()
        self.app.show_review_summary(self.done, self.known, xp)

    def keyPressEvent(self, e):
        k = e.key()
        if k in (Qt.Key_Space, Qt.Key_Return, Qt.Key_Enter) and not self.revealed:
            self.reveal()
        elif k == Qt.Key_1 and self.revealed:
            self.rate(False)
        elif k == Qt.Key_2 and self.revealed:
            self.rate(True)
        elif k == Qt.Key_S:
            m.speak(self.word["es"])
        elif k == Qt.Key_Escape:
            self._end()
        else:
            super().keyPressEvent(e)


class ReviewSummary(Page):
    def show_summary(self, done, known, xp):
        clear_layout(self.body)
        wrap = QHBoxLayout()
        wrap.addStretch(1)
        colw = QWidget()
        colw.setMaximumWidth(620)
        col = QVBoxLayout(colw)
        col.setSpacing(14)
        wrap.addWidget(colw, 3)
        wrap.addStretch(1)
        self.body.addSpacing(40)
        self.body.addLayout(wrap)
        pct = round(100 * known / done) if done else 0
        col.addWidget(ProgressRing(pct, size=160, color=C["ok"] if pct >= 80 else C["accent"]), 0, Qt.AlignHCenter)
        t = label("¡Repaso terminado!", "H1")
        t.setAlignment(Qt.AlignCenter)
        col.addWidget(t)
        due = len(self.app.progress.vocab_due())
        s = label(f"{done} Wörter wiederholt, davon {known} gewusst.  +{xp} XP\n"
                  + (f"Es sind noch {due} Wörter fällig." if due else "Für heute ist alles wiederholt. ¡Hasta mañana!"),
                  "Muted", wrap=True)
        s.setAlignment(Qt.AlignCenter)
        col.addWidget(s)
        btns = QHBoxLayout()
        btns.addStretch()
        if due:
            btns.addWidget(button("Weiter wiederholen", "Secondary", self.app.start_vocab_review))
        btns.addWidget(button("Zum Wortschatz", "Primary", lambda: self.app.go("vocab")))
        btns.addStretch()
        col.addLayout(btns)
        from ..views import daily_extras
        daily_extras(self.app, col)
        self.body.addStretch()


# --------------------------------------------------------------------------
# Wörterbuch
# --------------------------------------------------------------------------

POS_FILTER = [("", "Alle Wortarten"), ("n", "Nomen"), ("v", "Verben"), ("a", "Adjektive"), ("x", "Ausdrücke")]
STATUS_FILTER = [("", "Jeder Lernstand"), ("new", "Neu"), ("learning", "Am Lernen"), ("known", "Gelernt")]


class DictionaryView(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setObjectName("Page")
        root = QVBoxLayout(self)
        root.setContentsMargins(40, 28, 40, 28)
        root.setSpacing(14)
        head = QHBoxLayout()
        head.addWidget(button("←  Wortschatz", "Ghost", lambda: self.app.go("vocab")))
        head.addStretch()
        root.addLayout(head)
        root.addWidget(label("Wörterbuch", "H1"))

        self.search = QLineEdit()
        self.search.setObjectName("Search")
        self.search.setPlaceholderText("🔍  Suchen – Spanisch oder Deutsch, Akzente egal (z. B. „arbol“ oder „Baum“)")
        self.search.textChanged.connect(lambda: self.timer.start())
        root.addWidget(self.search)

        filters = QHBoxLayout()
        filters.setSpacing(10)
        self.f_level = QComboBox()
        self.f_level.addItem("Alle Stufen", 0)
        for lv in range(1, 11):
            self.f_level.addItem(f"Stufe {lv} · {m.LEVEL_NAMES[lv]}", lv)
        self.f_pos = QComboBox()
        for k, n in POS_FILTER:
            self.f_pos.addItem(n, k)
        self.f_topic = QComboBox()
        self.f_topic.addItem("Alle Themen", "")
        for k, (n, e) in TOPIC_INFO.items():
            self.f_topic.addItem(f"{e}  {n}", k)
        self.f_status = QComboBox()
        for k, n in STATUS_FILTER:
            self.f_status.addItem(n, k)
        for cb in (self.f_level, self.f_pos, self.f_topic, self.f_status):
            cb.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
            cb.setMinimumContentsLength(10)
            cb.setMaximumWidth(260)
            cb.view().setMinimumWidth(320)
            longest = max(cb.fontMetrics().horizontalAdvance(cb.itemText(i)) for i in range(cb.count()))
            cb.setMinimumWidth(min(longest, 150) + 56)
            cb.currentIndexChanged.connect(self.refilter)
            filters.addWidget(cb)
        self.f_fav = button("⭐  Nur Meine Wörter", "Toggle", self.refilter)
        self.f_fav.setCheckable(True)
        filters.addWidget(self.f_fav)
        filters.addStretch()
        self.count = label("", "Muted")
        filters.addWidget(self.count)
        root.addLayout(filters)

        body = QHBoxLayout()
        body.setSpacing(18)
        self.list = QListWidget()
        self.list.setObjectName("DictList")
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.currentItemChanged.connect(self._select)
        body.addWidget(self.list, 5)

        self.detail = Card(padding=26, spacing=10, with_shadow=False)
        self.detail.setMinimumWidth(420)
        body.addWidget(self.detail, 6)
        root.addLayout(body, 1)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(120)
        self.timer.timeout.connect(self.refilter)

    def open(self, favorites=False, word=None):
        self.f_fav.setChecked(favorites)
        if word:
            self.search.setText(m.split_article(word)[1])
        self.refilter()
        if word:
            for i in range(self.list.count()):
                if self.list.item(i).data(Qt.UserRole) == word:
                    self.list.setCurrentRow(i)
                    break
        self.search.setFocus()

    def refilter(self):
        q = m.fold(self.search.text().strip())
        lv = self.f_level.currentData()
        pos = self.f_pos.currentData()
        topic = self.f_topic.currentData()
        status = self.f_status.currentData()
        favs = set(self.app.progress.favorites) if self.f_fav.isChecked() else None
        pr = self.app.progress
        res = []
        form_hits = _verbs_for_form(q) if len(q) >= 3 else set()
        for w in m.ENTRIES:
            if lv and w["level"] != lv:
                continue
            if pos and w["pos"] != pos:
                continue
            if topic and w["topic"] != topic:
                continue
            if favs is not None and w["es"] not in favs:
                continue
            if status and pr.vocab_status(w["es"]) != status:
                continue
            if q and q not in w["search"] and w["es"] not in form_hits:
                continue
            res.append(w)
        if q:
            def rank(w):
                es = w["search_es"]
                de = m.fold(w["de"])
                if es == q:
                    return 0
                if w["es"] in form_hits:      # konjugierte Form gesucht → Infinitiv weit oben
                    return 1
                if es.startswith(q) or any(p.strip().startswith(q) for p in de.replace("der ", "").replace(
                        "die ", "").replace("das ", "").split(",")):
                    return 1
                return 2
            res.sort(key=lambda w: (rank(w), w["level"], w["search_es"]))
        else:
            res.sort(key=lambda w: (w["level"], w["search_es"]))
        current = self.list.currentItem().data(Qt.UserRole) if self.list.currentItem() else None
        self.list.blockSignals(True)
        self.list.clear()
        sel = 0
        for i, w in enumerate(res):
            it = QListWidgetItem(f"{w['es']}   —   {w['de']}")
            it.setData(Qt.UserRole, w["es"])
            it.setToolTip(f"Stufe {w['level']}")
            self.list.addItem(it)
            if w["es"] == current:
                sel = i
        self.list.blockSignals(False)
        self.count.setText(f"{len(res)} Treffer")
        if res:
            self.list.setCurrentRow(sel)
            self._select(self.list.currentItem())
        else:
            self._show_empty()

    def _show_empty(self):
        clear_layout(self.detail.lay)
        e = label("Keine Treffer. Versuch es mit einem anderen Wort oder weniger Filtern.", "Muted", wrap=True)
        self.detail.lay.addWidget(e)
        self.detail.lay.addStretch()

    def _select(self, item, _prev=None):
        if item is None:
            return
        w = m.ENTRY_BY_ES[item.data(Qt.UserRole)]
        lay = self.detail.lay
        clear_layout(lay)
        chips = QHBoxLayout()
        chips.setSpacing(8)
        chips.addWidget(level_chip(w["level"]))
        name, emoji = TOPIC_INFO.get(w["topic"], ("", ""))
        tc = label(f"{emoji} {name}", "Chip")
        tc.setStyleSheet("background:#F6EEE6; color:#6B4B3A;")
        tc.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        chips.addWidget(tc)
        chips.addStretch()
        chips.addWidget(speak_button(lambda: w["es"]))
        chips.addWidget(fav_button(self.app, w["es"]))
        lay.addLayout(chips)
        lay.addWidget(label(m.es_html(w, size=36), rich=True, wrap=True))
        note = m.gender_note(w)
        pos_name = {"n": "Nomen", "v": "Verb", "a": "Adjektiv", "x": "Ausdruck"}[w["pos"]]
        lay.addWidget(label(pos_name + (f" · {note}" if note else ""), "Small"))
        lay.addWidget(label(w["de"], "H2", wrap=True))
        ex = example_html(w)
        if ex:
            lay.addWidget(label(ex, wrap=True, rich=True))
        st = self.app.progress.vocab_state(w["es"])
        if st:
            status = "Gelernt ✓" if st["box"] >= self.app.progress.VOCAB_KNOWN_BOX else "Am Lernen"
            lay.addWidget(label(f"{status} · Box {st['box']} von 5 · nächste Wiederholung: "
                                f"{st['due'][8:10]}.{st['due'][5:7]}.", "Small"))
        else:
            lay.addWidget(label("Noch nicht gelernt", "Small"))
        lid = m.LESSON_OF_WORD.get(w["es"])
        if lid:
            les = m.LESSON_BY_ID[lid]
            lay.addWidget(button(f"📚  Zur Lektion: {les['emoji']} {les['title']} (Stufe {les['level']})", "Secondary",
                                 lambda: self.app.open_vocab_lesson(lid)), 0, Qt.AlignLeft)
        html = self._conj_html(w["es"]) if w["pos"] == "v" else ""
        if html:
            lay.addWidget(label("Konjugation", "H3"))
            tb = QTextBrowser()
            tb.setHtml(html)
            tb.setMinimumHeight(330)
            lay.addWidget(tb, 1)
        else:
            lay.addStretch()

    @staticmethod
    def _conj_html(verb):
        """Vollständige Verbtabelle (geprüfte Daten aus verb_tables) – leer, wenn das Verb fehlt."""
        return conj_table_html(verb)


_FOLDED_FORMS = None


def _verbs_for_form(q):
    """Wörterbuch-Einträge (Infinitive), zu denen die gesuchte konjugierte Form gehört."""
    global _FOLDED_FORMS
    if _FOLDED_FORMS is None:
        from ..reading import _form_index
        _FOLDED_FORMS = {}
        for form, (v, _, _) in _form_index().items():
            _FOLDED_FORMS.setdefault(m.fold(form), set()).update({v, v + "se"})
        # mehrdeutige Formen (z. B. „fue“ → ser/ir) vollständig erfassen
        from .verb_tables import TABLES
        for v, t in TABLES.items():
            for key, forms in t.items():
                for f in (forms if isinstance(forms, list) else [forms]):
                    _FOLDED_FORMS.setdefault(m.fold(f), set()).update({v, v + "se"})
    return _FOLDED_FORMS.get(q, set())


PERSONS = ["yo", "tú", "él, ella, Ud.", "nosotros", "vosotros", "ellos, Uds."]
REFL = ["me", "te", "se", "nos", "os", "se"]
TENSE_NAMES = {"pres": "Presente", "pret": "Indefinido", "imp": "Imperfecto", "fut": "Futuro",
               "cond": "Condicional", "subj": "Subjuntivo", "subj_imp": "Subj. imperfecto"}


def conj_table_html(verb):
    from .verb_tables import TABLES
    refl = verb.endswith("se") and verb[:-2] in TABLES
    base = verb[:-2] if refl else verb
    t = TABLES.get(base)
    if not t:
        return ""
    head_bg, alt = "#F6EEE6", "#FCF8F4"

    def grid(keys):
        head = "".join(f"<th align='left' style='color:#6B4B3A'>{TENSE_NAMES[k]}</th>" for k in keys)
        rows = ""
        for i, p in enumerate(PERSONS):
            pre = REFL[i] + " " if refl else ""
            cells = "".join(f"<td style='white-space:nowrap'>{pre}{t[k][i]}</td>" for k in keys)
            rows += (f"<tr bgcolor='{alt if i % 2 else '#FFFFFF'}'>"
                     f"<td width='22%' style='color:{C['muted']}; white-space:nowrap'>{p}</td>{cells}</tr>")
        return (f"<table width='100%' cellspacing='0' cellpadding='6' style='font-size:14px'>"
                f"<tr bgcolor='{head_bg}'><th></th>{head}</tr>{rows}</table>")

    impv = t["impv"]
    if refl:   # bejahter Imperativ: Pronomen angehängt – nur als Hinweis, keine automatisch gebildeten Formen
        impv_txt = (" · ".join(impv) + f"<br><span style='color:{C['muted']}'>Bei reflexiven Verben wird das "
                    "Pronomen angehängt, z. B. ¡Levántate! · ¡Siéntese! · ¡Vámonos!</span>")
    else:
        impv_txt = " · ".join(f"{f} <span style='color:{C['muted']}'>({p})</span>"
                              for f, p in zip(impv, ["tú", "usted", "nosotros", "vosotros", "ustedes"]))
    note = (f"<p style='color:{C['muted']}; font-size:12px'>Reflexives Verb: Formen von <b>{base}</b> "
            "mit me/te/se/nos/os/se.</p>" if refl else "")
    return (note + "<p><b>Indicativo</b></p>" + grid(["pres", "pret", "imp"])
            + "<p><b>Futuro & Condicional</b></p>" + grid(["fut", "cond"])
            + "<p><b>Subjuntivo</b></p>" + grid(["subj", "subj_imp"])
            + "<p><b>Imperativ</b> &nbsp;" + impv_txt + "</p>"
            + f"<p><b>Gerundio</b> &nbsp;{t['ger']} &nbsp;&nbsp; <b>Participio</b> &nbsp;{t['part']}</p>")
