"""Seiten für Lesetexte: Übersicht und Lesen (Wort-Erklärung per Klick, Vorlesen, Fragen)."""

import datetime as dt
import html as _html

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup, QCheckBox, QGridLayout, QHBoxLayout, QPushButton, QTextBrowser, QVBoxLayout, QWidget,
)

from .. import content
from ..theme import C, LESSON_CSS
from ..views import Page, daily_extras
from ..vocab import model as vm
from ..widgets import Card, ClickableCard, LevelBadge, label, button, clear_layout, repolish
from . import TEXTS, BY_ID, LEVEL_ORDER, MASTERED, TOKEN, lookup

XP_PER_QUESTION = 3
XP_FINISH = 5


def reading_state(pr, rid):
    return pr.data.setdefault("readings", {}).get(rid, {})


class ReadingHome(Page):
    COLS = 3

    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        self.body.addWidget(label("Lesetexte", "H1"))
        self.body.addWidget(label("Kurze Geschichten und Texte aus Spanien und Lateinamerika – passend zu deinem "
                                  "Niveau. Fahr mit der Maus über ein Wort, um seine Bedeutung zu sehen; ein Klick "
                                  "liest es vor. Danach kannst du dein Verständnis mit ein paar Fragen testen.",
                                  "Muted", wrap=True))
        done = sum(1 for t in TEXTS if (reading_state(pr, t["id"]).get("best") or 0) >= MASTERED)
        self.body.addWidget(label(f"{done} von {len(TEXTS)} Texten gelesen und verstanden", "Small"))
        names = dict((c, n) for c, n, _ in content.LEVELS)
        for lvl in LEVEL_ORDER:
            texts = [t for t in TEXTS if t["level"] == lvl]
            head = QHBoxLayout()
            head.addWidget(LevelBadge(lvl))
            head.addWidget(label(names.get(lvl, ""), "H2"))
            head.addStretch()
            self.body.addSpacing(6)
            self.body.addLayout(head)
            grid = QGridLayout()
            grid.setSpacing(16)
            for i, t in enumerate(texts):
                grid.addWidget(self._card(t, pr), i // self.COLS, i % self.COLS)
            for c in range(self.COLS):
                grid.setColumnStretch(c, 1)
            self.body.addLayout(grid)
        self.body.addStretch()

    def _card(self, t, pr):
        st = reading_state(pr, t["id"])
        best = st.get("best")
        card = ClickableCard(padding=20, spacing=6)
        card.clicked.connect(lambda rid=t["id"]: self.app.open_reading(rid))
        top = QHBoxLayout()
        icon = label(t["emoji"])
        icon.setStyleSheet("font-size: 32px;")
        top.addWidget(icon)
        top.addStretch()
        if best is not None:
            top.addWidget(label("✓ gelesen" if best >= MASTERED else f"{best} %",
                                "ActiveChip" if best >= MASTERED else "Small"), 0, Qt.AlignTop)
        card.lay.addLayout(top)
        card.lay.addWidget(label(t["title"], "H3", wrap=True))
        card.lay.addWidget(label(t["title_de"], "Small", wrap=True))
        card.lay.addWidget(label(t["desc"], "Muted", wrap=True))
        card.lay.addStretch()
        words = sum(len(TOKEN.findall(p["es"])) for p in t["paras"])
        card.lay.addWidget(label(f"{words} Wörter · ca. {max(1, round(words / 70))} Min. · {len(t['questions'])} Fragen",
                                 "Small"))
        card.setMinimumHeight(200)
        return card


class ReadingView(Page):
    def __init__(self, app):
        super().__init__(app)
        self.text = None
        top = QHBoxLayout()
        top.addWidget(button("←  Alle Texte", "Ghost", self._back))
        top.addStretch()
        self.body.addLayout(top)
        head = QHBoxLayout()
        head.setSpacing(14)
        self.icon = label("", "Emoji")
        self.icon.setStyleSheet("font-size: 40px;")
        head.addWidget(self.icon)
        tt = QVBoxLayout()
        tt.setSpacing(2)
        self.title = label("", "H1", wrap=True)
        self.title_de = label("", "Muted")
        tt.addWidget(self.title)
        tt.addWidget(self.title_de)
        head.addLayout(tt, 1)
        self.badge = QHBoxLayout()
        head.addLayout(self.badge)
        self.body.addLayout(head)

        bar = QHBoxLayout()
        self.read_btn = button("🔊  Vorlesen", "Secondary", self._read_all)
        bar.addWidget(self.read_btn)
        self.stop_btn = button("⏹  Stopp", "Ghost", vm.stop)
        bar.addWidget(self.stop_btn)
        self.de_check = QCheckBox("Übersetzung unter jedem Absatz")
        self.de_check.toggled.connect(lambda _: self._render())
        bar.addWidget(self.de_check)
        bar.addStretch()
        self.body.addLayout(bar)

        main = QHBoxLayout()
        main.setSpacing(16)
        tcard = Card(padding=10)
        self.browser = QTextBrowser()
        css = (LESSON_CSS + f" a {{ color: {C['text']}; text-decoration: none; }} p {{ font-size: 18px; line-height: 160%; }}"
               f" .de {{ color: {C['muted']}; font-style: italic; font-size: 15px; }}")
        self.browser.setProperty("base_css", css)
        self.browser.document().setDefaultStyleSheet(css)
        self.browser.document().setDocumentMargin(16)
        self.browser.setOpenLinks(False)
        self.browser.setMinimumHeight(380)
        self.browser.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.browser.anchorClicked.connect(lambda url: self._word(url, speak=True))
        self.browser.highlighted.connect(lambda url: self._word(url, speak=False))
        tcard.lay.addWidget(self.browser)
        main.addWidget(tcard, 1)

        self.info = Card(padding=20, spacing=8)
        self.info.setFixedWidth(300)
        self.info_word = label("", "InfoWord", wrap=True)
        self.info_text = label("", wrap=True, rich=True)
        self.info_btns = QHBoxLayout()
        self.info.lay.addWidget(label("WORT-ERKLÄRUNG", "Small"))
        self.info.lay.addWidget(self.info_word)
        self.info.lay.addWidget(self.info_text)
        self.info.lay.addLayout(self.info_btns)
        self.info.lay.addStretch()
        main.addWidget(self.info, 0, Qt.AlignTop)
        self.body.addLayout(main)

        self.q_card = Card(padding=24, spacing=10)
        self.body.addWidget(self.q_card)
        self.body.addStretch()

    # ---- Anzeige ---------------------------------------------------------
    def open(self, rid):
        self.text = BY_ID[rid]
        t = self.text
        self.icon.setText(t["emoji"])
        self.title.setText(t["title"])
        self.title_de.setText(t["title_de"])
        while self.badge.count():
            self.badge.takeAt(0).widget().setParent(None)
        self.badge.addWidget(LevelBadge(t["level"]))
        can = vm.can_speak()
        self.read_btn.setVisible(can)
        self.stop_btn.setVisible(can)
        self._render()
        self._info_default()
        self._questions()
        self.app.progress.data.setdefault("readings", {}).setdefault(rid, {})["opened"] = dt.date.today().isoformat()

    def _render(self):
        self.tokens = []
        parts = []
        for p in self.text["paras"]:
            out, pos = [], 0
            for m in TOKEN.finditer(p["es"]):
                out.append(_html.escape(p["es"][pos:m.start()]))
                self.tokens.append(m.group(0))
                out.append(f"<a href='w:{len(self.tokens) - 1}'>{_html.escape(m.group(0))}</a>")
                pos = m.end()
            out.append(_html.escape(p["es"][pos:]))
            parts.append(f"<p>{''.join(out)}</p>")
            if self.de_check.isChecked():
                parts.append(f"<p class='de'>{_html.escape(p['de'])}</p>")
        bar = self.browser.verticalScrollBar().value()
        self.browser.setHtml("".join(parts))
        self.browser.verticalScrollBar().setValue(bar)

    def _info_default(self):
        self.info_word.setText("👆")
        self.info_text.setText("Fahr mit der Maus über ein Wort im Text – hier erscheint seine Bedeutung. "
                               "Ein Klick liest das Wort vor.")
        clear_layout(self.info_btns)

    def _word(self, url, speak):
        s = url.toString()
        if not s.startswith("w:"):
            return
        tok = self.tokens[int(s[2:])]
        r = lookup(tok, self.text)
        self.info_word.setText(tok)
        clear_layout(self.info_btns)
        if not r:
            self.info_text.setText(f"<span style='color:{C['muted']}'>Keine Erklärung vorhanden.</span>")
        else:
            e = r["entry"]
            extra = ""
            if e is not None and vm.split_article(e["es"])[1].lower() != tok.lower() and "Form von" not in r["info"]:
                extra = f"<br><span style='color:{C['muted']}'>Grundform: {e['es']}</span>"
            self.info_text.setText(f"<span style='font-size:16px'>{_html.escape(r['info'])}</span>{extra}")
            if vm.can_speak():
                self.info_btns.addWidget(button("🔊", "IconBtn", lambda: vm.speak(tok)))
            if e is not None:
                fav = self.app.progress.is_favorite(e["es"])
                b = button("⭐\ufe0f gemerkt" if fav else "☆ merken", "Ghost", lambda: self._fav(e["es"], tok))
                self.info_btns.addWidget(b)
                self.info_btns.addWidget(button("📖", "Ghost", lambda: self.app.open_dictionary(word=e["es"])))
            self.info_btns.addStretch()
        if speak:
            vm.speak(tok)

    def _fav(self, es, tok):
        self.app.progress.toggle_favorite(es)
        from PySide6.QtCore import QUrl
        self._word(QUrl(f"w:{self.tokens.index(tok)}"), speak=False)

    def _read_all(self):
        vm.speak_many([p["es"] for p in self.text["paras"]], rate=150)

    def _back(self):
        vm.stop()
        self.app.go("reading")

    # ---- Fragen ----------------------------------------------------------
    def _questions(self):
        clear_layout(self.q_card.lay)
        t = self.text
        self.q_card.lay.addWidget(label("❓ Fragen zum Text", "H2"))
        self.q_card.lay.addWidget(label("Beantworte die Fragen und klick dann auf „Antworten prüfen“."
                                        if t["level"] in ("A1", "A2") else
                                        "Die Fragen sind auf Spanisch – so übst du gleich weiter.", "Small"))
        self.choice = {}
        self.q_rows = []
        for qi, q in enumerate(t["questions"]):
            box = QVBoxLayout()
            box.setSpacing(6)
            box.addWidget(label(f"{qi + 1}. {q['q']}", "H3", wrap=True))
            group = QButtonGroup(self)
            group.setExclusive(True)
            btns = []
            for o in q["options"]:
                b = QPushButton(o.replace("&", "&&"))
                b.setObjectName("QOption")
                b.setCheckable(True)
                b.setCursor(Qt.PointingHandCursor)
                b.setFocusPolicy(Qt.NoFocus)
                b.clicked.connect(lambda _=False, qi=qi, o=o: self.choice.__setitem__(qi, o))
                group.addButton(b)
                box.addWidget(b)
                btns.append(b)
            expl = label("", "ListenFeedback", wrap=True, rich=True)
            expl.hide()
            box.addWidget(expl)
            self.q_rows.append((q, btns, expl, group))
            self.q_card.lay.addLayout(box)
            self.q_card.lay.addSpacing(6)
        row = QHBoxLayout()
        self.result_lbl = label("", "H3")
        row.addWidget(self.result_lbl)
        row.addStretch()
        self.check_btn = button("Antworten prüfen", "Primary", self._check)
        row.addWidget(self.check_btn)
        self.q_card.lay.addLayout(row)
        self.after_box = QVBoxLayout()
        self.q_card.lay.addLayout(self.after_box)

    def _check(self):
        if len(self.choice) < len(self.text["questions"]):
            self.result_lbl.setText(f"Noch {len(self.text['questions']) - len(self.choice)} Frage(n) offen.")
            return
        good = 0
        for qi, (q, btns, expl, group) in enumerate(self.q_rows):
            ok = self.choice[qi] == q["answer"]
            good += ok
            for b in btns:
                v = b.text().replace("&&", "&")
                b.setProperty("state", "correct" if v == q["answer"] else ("wrong" if v == self.choice[qi] else "dim"))
                b.setEnabled(False)
                repolish(b)
            head = f"<b style='color:{C['ok']}'>✓ Richtig</b>" if ok else f"<b style='color:{C['bad']}'>✗ Richtig wäre: {q['answer']}</b>"
            expl.setText(head + (f"<br>{q['explain']}" if q["explain"] else ""))
            expl.show()
        n = len(self.q_rows)
        pct = round(100 * good / n)
        pr = self.app.progress
        st = pr.data.setdefault("readings", {}).setdefault(self.text["id"], {})
        first = st.get("best") is None
        st["best"] = max(st.get("best") or 0, pct)
        st["last"] = dt.date.today().isoformat()
        xp = good * XP_PER_QUESTION + (XP_FINISH if first else 0)
        pr.add_xp(xp)
        self.app._daily_done("reading")
        self.app.refresh_sidebar()
        self.check_btn.hide()
        self.result_lbl.setText(f"{good} von {n} richtig ({pct} %) · +{xp} XP")
        daily_extras(self.app, self.after_box)
        row = QHBoxLayout()
        row.addWidget(button("Nochmal versuchen", "Secondary", self._questions))
        row.addStretch()
        nxt = self._next_text()
        if nxt:
            row.addWidget(button(f"Nächster Text: {nxt['title']}  →", "Primary", lambda: self.app.open_reading(nxt["id"])))
        self.after_box.addLayout(row)
        self.app.check_achievements()

    def _next_text(self):
        i = TEXTS.index(self.text)
        return TEXTS[i + 1] if i + 1 < len(TEXTS) else None

    def hideEvent(self, e):
        vm.stop()
        super().hideEvent(e)
