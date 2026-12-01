"""Seiten für Alltagssituationen: Übersicht und Situation (Sätze · Dialog · Üben)."""

import datetime as dt
import random

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup, QCheckBox, QFrame, QGridLayout, QHBoxLayout, QPushButton, QStackedWidget, QVBoxLayout,
    QWidget,
)

from .. import content
from ..theme import C
from ..views import Page, daily_extras
from ..vocab import model as vm
from ..widgets import Card, ClickableCard, LevelBadge, StatCard, label, button, clear_layout, progress_bar, repolish
from . import SITUATIONS, BY_ID, MASTERED, LEVEL_ORDER, build_round

XP_PER_ANSWER = 2


def sit_state(pr, sid):
    return pr.data.setdefault("situations", {}).get(sid, {})


class SituationsHome(Page):
    COLS = 3

    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        self.body.addWidget(label("Alltagssituationen", "H1"))
        self.body.addWidget(label("Die wichtigsten Sätze für echte Situationen – im Café, beim Arzt, auf Reisen. "
                                  "Jede Situation hat Sätze zum Anhören, einen Beispieldialog und Übungen. "
                                  "Ideal auch für den allerersten Anfang.", "Muted", wrap=True))
        done = sum(1 for s in SITUATIONS if (sit_state(pr, s["id"]).get("best") or 0) >= MASTERED)
        self.body.addWidget(label(f"{done} von {len(SITUATIONS)} Situationen geschafft", "Small"))
        names = dict((c, n) for c, n, _ in content.LEVELS)
        for lvl in LEVEL_ORDER:
            sits = [s for s in SITUATIONS if s["level"] == lvl]
            head = QHBoxLayout()
            head.addWidget(LevelBadge(lvl))
            head.addWidget(label(names.get(lvl, ""), "H2"))
            head.addStretch()
            self.body.addSpacing(6)
            self.body.addLayout(head)
            grid = QGridLayout()
            grid.setSpacing(16)
            for i, s in enumerate(sits):
                grid.addWidget(self._card(s, pr), i // self.COLS, i % self.COLS)
            for c in range(self.COLS):
                grid.setColumnStretch(c, 1)
            self.body.addLayout(grid)
        self.body.addStretch()

    def _card(self, s, pr):
        st = sit_state(pr, s["id"])
        best = st.get("best")
        card = ClickableCard(padding=20, spacing=6)
        card.clicked.connect(lambda sid=s["id"]: self.app.open_situation(sid))
        top = QHBoxLayout()
        icon = label(s["emoji"])
        icon.setStyleSheet("font-size: 32px;")
        top.addWidget(icon)
        top.addStretch()
        if best is not None:
            chip = label("✓ geschafft" if best >= MASTERED else f"{best} %",
                         "ActiveChip" if best >= MASTERED else "Small")
            top.addWidget(chip, 0, Qt.AlignTop)
        card.lay.addLayout(top)
        card.lay.addWidget(label(s["title"], "H3", wrap=True))
        card.lay.addWidget(label(s["desc"], "Small", wrap=True))
        card.lay.addStretch()
        card.lay.addWidget(label(f"{len(s['phrases'])} Sätze · Dialog · Übungen", "Small"))
        card.setMinimumHeight(170)
        return card


class SituationView(Page):
    def __init__(self, app):
        super().__init__(app)
        self.sit = None
        top = QHBoxLayout()
        top.addWidget(button("←  Alle Situationen", "Ghost", lambda: self.app.go("situations")))
        top.addStretch()
        self.body.addLayout(top)
        head = QHBoxLayout()
        head.setSpacing(14)
        self.icon = label("", "Emoji")
        self.icon.setStyleSheet("font-size: 40px;")
        head.addWidget(self.icon)
        tt = QVBoxLayout()
        tt.setSpacing(2)
        self.title = label("", "H1")
        self.desc = label("", "Muted", wrap=True)
        tt.addWidget(self.title)
        tt.addWidget(self.desc)
        head.addLayout(tt, 1)
        self.badge = QHBoxLayout()
        head.addLayout(self.badge)
        self.body.addLayout(head)

        tabs = QHBoxLayout()
        tabs.setSpacing(8)
        self.tab_group = QButtonGroup(self)
        self.tab_btns = {}
        for key, text in (("phrases", "🗣️  Wichtige Sätze"), ("dialog", "💬  Dialog"), ("practice", "✍️  Üben")):
            b = QPushButton(text)
            b.setObjectName("ChipBtn")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.clicked.connect(lambda _=False, k=key: self.show_tab(k))
            self.tab_group.addButton(b)
            tabs.addWidget(b)
            self.tab_btns[key] = b
        tabs.addStretch()
        self.body.addLayout(tabs)

        self.stack = QStackedWidget()
        self.body.addWidget(self.stack)
        self.phrases_w = QWidget()
        self.dialog_w = QWidget()
        self.practice_w = QWidget()
        for w in (self.phrases_w, self.dialog_w, self.practice_w):
            self.stack.addWidget(w)
        self.ph_lay = QVBoxLayout(self.phrases_w)
        self.dl_lay = QVBoxLayout(self.dialog_w)
        self.pr_lay = QVBoxLayout(self.practice_w)
        for l in (self.ph_lay, self.dl_lay, self.pr_lay):
            l.setContentsMargins(0, 0, 0, 0)
            l.setSpacing(10)
        self.body.addStretch()
        self.setFocusPolicy(Qt.StrongFocus)
        self.show_de = False

    # ---- Öffnen ----------------------------------------------------------
    def open(self, sid, tab="phrases"):
        self.sit = BY_ID[sid]
        s = self.sit
        self.icon.setText(s["emoji"])
        self.title.setText(s["title"])
        self.desc.setText(s["desc"])
        while self.badge.count():
            self.badge.takeAt(0).widget().setParent(None)
        self.badge.addWidget(LevelBadge(s["level"]))
        self._fill_phrases()
        self._fill_dialog()
        self.show_tab(tab)

    def show_tab(self, key):
        self.tab_btns[key].setChecked(True)
        if key == "practice":
            self._practice_intro()
        self.stack.setCurrentWidget({"phrases": self.phrases_w, "dialog": self.dialog_w,
                                     "practice": self.practice_w}[key])
        self.setFocus()

    # ---- Sätze -----------------------------------------------------------
    def _fill_phrases(self):
        clear_layout(self.ph_lay)
        can = vm.can_speak()
        card = Card(padding=10, spacing=0)
        for i, p in enumerate(self.sit["phrases"]):
            row = QFrame()
            row.setObjectName("PhraseRow")
            row.setProperty("odd", "true" if i % 2 else "false")
            rl = QHBoxLayout(row)
            rl.setContentsMargins(12, 8, 12, 8)
            rl.setSpacing(12)
            if can:
                rl.addWidget(button("🔊", "IconBtn", lambda _=False, t=p["es"]: vm.speak(t)), 0, Qt.AlignTop)
            col = QVBoxLayout()
            col.setSpacing(1)
            col.addWidget(label(f"<b>{p['es']}</b>", "PhraseEs", wrap=True, rich=True))
            col.addWidget(label(p["de"], "Muted", wrap=True))
            if p["note"]:
                col.addWidget(label(f"💡 {p['note']}", "Small", wrap=True, rich=True))
            rl.addLayout(col, 1)
            card.lay.addWidget(row)
        self.ph_lay.addWidget(card)
        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(button("Weiter zum Dialog  →", "Secondary", lambda: self.show_tab("dialog")))
        self.ph_lay.addLayout(row)

    # ---- Dialog ----------------------------------------------------------
    def _fill_dialog(self):
        clear_layout(self.dl_lay)
        bar = QHBoxLayout()
        if vm.can_speak():
            bar.addWidget(button("▶  Ganzen Dialog anhören", "Secondary",
                                 lambda: vm.speak_many([l["es"] for l in self.sit["dialog"]])))
        self.de_check = QCheckBox("Übersetzung zeigen")
        self.de_check.setChecked(self.show_de)
        self.de_check.toggled.connect(self._toggle_de)
        bar.addWidget(self.de_check)
        bar.addStretch()
        self.dl_lay.addLayout(bar)
        self.bubble_de = []
        speakers = []
        for l in self.sit["dialog"]:
            if l["who"] not in speakers:
                speakers.append(l["who"])
        for l in self.sit["dialog"]:
            right = speakers.index(l["who"]) % 2 == 1
            row = QHBoxLayout()
            bubble = QFrame()
            bubble.setObjectName("Bubble")
            bubble.setProperty("side", "right" if right else "left")
            bl = QVBoxLayout(bubble)
            bl.setContentsMargins(14, 10, 14, 10)
            bl.setSpacing(2)
            top = QHBoxLayout()
            top.addWidget(label(l["who"], "BubbleWho"))
            top.addStretch()
            if vm.can_speak():
                top.addWidget(button("🔊", "IconBtnSmall", lambda _=False, t=l["es"]: vm.speak(t)))
            bl.addLayout(top)
            bl.addWidget(label(l["es"], "BubbleEs", wrap=True))
            de = label(l["de"], "Small", wrap=True)
            de.setVisible(self.show_de)
            self.bubble_de.append(de)
            bl.addWidget(de)
            bubble.setMaximumWidth(620)
            if right:
                row.addStretch()
                row.addWidget(bubble)
            else:
                row.addWidget(bubble)
                row.addStretch()
            self.dl_lay.addLayout(row)
        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(button("Jetzt üben  →", "Primary", lambda: self.show_tab("practice")))
        self.dl_lay.addLayout(row)

    def _toggle_de(self, on):
        self.show_de = on
        for d in self.bubble_de:
            d.setVisible(on)

    # ---- Üben ------------------------------------------------------------
    def _practice_intro(self):
        clear_layout(self.pr_lay)
        st = sit_state(self.app.progress, self.sit["id"])
        card = Card(padding=26, spacing=10)
        card.lay.addWidget(label("✍️  Übungsrunde", "H2"))
        card.lay.addWidget(label("10 Fragen: Sätze in beide Richtungen übersetzen, den Dialog fortsetzen und einen "
                                 f"Satz hören. Ab {MASTERED} % gilt die Situation als geschafft.", "Muted", wrap=True))
        if st.get("best") is not None:
            card.lay.addWidget(label(f"Bisher bestes Ergebnis: {st['best']} %", "Small"))
        card.lay.addWidget(button("Los geht's  →", "Primary", self.start_round), 0, Qt.AlignLeft)
        self.pr_lay.addWidget(card)

    def start_round(self):
        self.qs = build_round(self.sit, vm.can_speak(), random.Random())
        self.qi, self.good, self.wrong = 0, 0, []
        self._show_q()

    def _show_q(self):
        clear_layout(self.pr_lay)
        q = self.qs[self.qi]
        self.answered = False
        top = QHBoxLayout()
        top.addWidget(label(f"Frage {self.qi + 1} / {len(self.qs)}", "Muted"))
        top.addStretch()
        self.pr_lay.addLayout(top)
        self.pr_lay.addWidget(progress_bar(100 * self.qi / len(self.qs), thin=True))
        card = Card(padding=28, spacing=10)
        card.lay.addWidget(label(q["prompt"].upper(), "Small"))
        if q["kind"] == "listen":
            b = button("🔊  Anhören", "BigListen", lambda: vm.speak(q["speak"]))
            card.lay.addWidget(b, 0, Qt.AlignLeft)
            vm.speak(q["speak"])
        else:
            card.lay.addWidget(label(q["text"], "QuestionBig", wrap=True))
            if q["kind"] == "dialog" and q.get("context_de"):
                card.lay.addWidget(label(f"🇩🇪 {q['context_de']}", "Small", wrap=True))
        self.opt_btns = []
        for i, o in enumerate(q["options"]):
            b = button(f"{i + 1}    {o}".replace("&", "&&"), "Option", lambda _=False, o=o: self._choose(o))
            b.setProperty("value", o)
            card.lay.addWidget(b)
            self.opt_btns.append(b)
        self.fb = label("", "ListenFeedback", wrap=True, rich=True)
        self.fb.hide()
        card.lay.addWidget(self.fb)
        row = QHBoxLayout()
        row.addStretch()
        self.next_btn = button("Weiter  →", "Primary", self._next)
        self.next_btn.hide()
        row.addWidget(self.next_btn)
        card.lay.addLayout(row)
        self.pr_lay.addWidget(card)
        self.setFocus()

    def _choose(self, o):
        if self.answered:
            return
        self.answered = True
        q = self.qs[self.qi]
        ok = o == q["answer"]
        self.good += ok
        if not ok:
            self.wrong.append(q)
        from .. import sounds
        sounds.play(self.app, "ok" if ok else "bad")
        for b in self.opt_btns:
            v = b.property("value")
            b.setProperty("state", "correct" if v == q["answer"] else ("wrong" if v == o else "dim"))
            repolish(b)
        head = f"<b style='color:{C['ok']}'>¡Correcto! ✓</b>" if ok else f"<b style='color:{C['bad']}'>Leider falsch.</b>"
        extra = q.get("explain") or ""
        if q["kind"] in ("es_de", "de_es", "listen"):
            extra = f"🇪🇸 <b>{q['speak']}</b>" + (f"<br>💡 {extra}" if extra else "")
        self.fb.setText(head + (f"<br>{extra}" if extra else ""))
        self.fb.show()
        if not ok or q["kind"] != "listen":
            vm.speak(q["speak"])
        self.next_btn.setText("Ergebnis  →" if self.qi == len(self.qs) - 1 else "Weiter  →")
        self.next_btn.show()

    def _next(self):
        if self.qi + 1 < len(self.qs):
            self.qi += 1
            self._show_q()
        else:
            self._finish()

    def keyPressEvent(self, e):
        if self.stack.currentWidget() is self.practice_w and getattr(self, "opt_btns", None):
            if e.key() in (Qt.Key_Return, Qt.Key_Enter) and self.answered:
                self._next()
                return
            if Qt.Key_1 <= e.key() <= Qt.Key_4 and not self.answered:
                i = e.key() - Qt.Key_1
                if i < len(self.opt_btns):
                    self._choose(self.opt_btns[i].property("value"))
                return
        super().keyPressEvent(e)

    def _finish(self):
        pr = self.app.progress
        pct = round(100 * self.good / len(self.qs))
        st = pr.data.setdefault("situations", {}).setdefault(self.sit["id"], {"best": None, "plays": 0})
        st["best"] = max(st.get("best") or 0, pct)
        st["plays"] = st.get("plays", 0) + 1
        st["last"] = dt.date.today().isoformat()
        xp = self.good * XP_PER_ANSWER
        pr.add_xp(xp)
        self.app._daily_done("situation")
        self.app.refresh_sidebar()
        self.opt_btns = []
        clear_layout(self.pr_lay)
        card = Card(padding=26, spacing=10)
        card.lay.addWidget(label("¡Muy bien! 🎉" if pct >= MASTERED else "¡Sigue así! 🌱", "H1"))
        card.lay.addWidget(label(f"{self.good} von {len(self.qs)} richtig ({pct} %) · +{xp} XP"
                                 + (" · Situation geschafft!" if pct >= MASTERED else
                                    f" · ab {MASTERED} % gilt die Situation als geschafft"), "Muted", wrap=True))
        daily_extras(self.app, card.lay)
        if self.wrong:
            card.lay.addWidget(label("Noch einmal ansehen", "H3"))
            for q in self.wrong:
                card.lay.addWidget(label(f"• <b>{q['speak']}</b>", wrap=True, rich=True))
        row = QHBoxLayout()
        row.addWidget(button("Nochmal üben", "Secondary", self.start_round))
        row.addWidget(button("Alle Situationen", "Secondary", lambda: self.app.go("situations")))
        row.addStretch()
        nxt = self._next_situation()
        if nxt:
            row.addWidget(button(f"Nächste: {nxt['title']}  →", "Primary",
                                 lambda: self.app.open_situation(nxt["id"])))
        card.lay.addLayout(row)
        self.pr_lay.addWidget(card)
        self.app.check_achievements()

    def _next_situation(self):
        i = SITUATIONS.index(self.sit)
        return SITUATIONS[i + 1] if i + 1 < len(SITUATIONS) else None
