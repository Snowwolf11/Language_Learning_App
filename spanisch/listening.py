"""Hörtraining: Sätze hören und aufschreiben (Diktat) oder verstehen (Übersetzung wählen).

Quelle: die Beispielsätze des Wortschatzes (Stufe 1–5) mit deutscher Übersetzung.
Gesprochen wird mit der Spanisch-Stimme des Systems (macOS „say“).
"""

import difflib
import random
import re
import unicodedata

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup, QHBoxLayout, QLineEdit, QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

from .theme import C
from .vocab import model as vm
from .views import Page
from .widgets import Card, StatCard, label, button, clear_layout, repolish

ROUND = 10
SLOW_RATE = 105
XP_PER_SENTENCE = 3

MODES = [("dictation", "✍️  Diktat", "Schreib auf, was du hörst"),
         ("meaning", "💬  Verstehen", "Wähle die richtige Übersetzung"),
         ("mix", "🔀  Gemischt", "Beides abwechselnd")]
LEVELS = [("easy", "Leicht", (1, 2)), ("mid", "Mittel", (3, 4)), ("hard", "Schwer", (5, 5)),
          ("all", "Alle", (1, 5))]


def _build_pool():
    pool, seen = [], set()
    for es_word, (sent, de) in vm.EXAMPLES.items():
        e = vm.ENTRY_BY_ES.get(es_word)
        if not e or sent in seen:
            continue
        seen.add(sent)
        pool.append({"es": sent, "de": de, "level": e["level"], "word": es_word})
    return pool


POOL = _build_pool()


def _fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


def _words(s):
    return re.findall(r"[\wáéíóúüñ]+", s.lower())


def check_dictation(user, target):
    """'correct' | 'almost' (nur Akzente) | 'wrong'"""
    u, t = _words(user), _words(target)
    if u == t:
        return "correct"
    if [_fold(w) for w in u] == [_fold(w) for w in t]:
        return "almost"
    return "wrong"


def diff_html(user, target):
    """Zeigt die Lösung; Wörter, die beim Nutzer fehlten oder falsch waren, werden markiert."""
    u = [_fold(w) for w in _words(user)]
    t_words = re.findall(r"\S+", target)
    t_keys = [_fold(re.sub(r"[^\wáéíóúüñ]", "", w.lower())) for w in t_words]
    ok = set()
    sm = difflib.SequenceMatcher(a=u, b=t_keys, autojunk=False)
    for block in sm.get_matching_blocks():
        ok.update(range(block.b, block.b + block.size))
    out = []
    for i, w in enumerate(t_words):
        out.append(w if i in ok else f"<span style='color:{C['bad']}; text-decoration: underline'>{w}</span>")
    return " ".join(out)


class ListeningView(Page):
    def __init__(self, app):
        super().__init__(app)
        self.mode, self.level = "mix", "easy"
        self.stack = QStackedWidget()
        self.body.addWidget(self.stack)
        self.setup = QWidget()
        self.play = QWidget()
        self.result = QWidget()
        for w in (self.setup, self.play, self.result):
            self.stack.addWidget(w)
        self._build_setup()
        self._build_play()
        self.res_lay = QVBoxLayout(self.result)
        self.res_lay.setContentsMargins(0, 0, 0, 0)
        self.res_lay.setSpacing(16)
        self.setFocusPolicy(Qt.StrongFocus)

    # ---- Einstellungen ---------------------------------------------------
    def _build_setup(self):
        lay = QVBoxLayout(self.setup)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(16)
        lay.addWidget(label("🎧 Hörtraining", "H1"))
        lay.addWidget(label("Hör dir spanische Sätze an – so oft du willst, auch langsam. Beim Diktat schreibst du "
                            "auf, was du hörst; beim Verstehen wählst du die richtige Übersetzung. Sätze, die du "
                            "schon verstanden hast, kommen seltener.", "Muted", wrap=True))
        self.no_voice = label("", "FieldError", wrap=True)
        lay.addWidget(self.no_voice)
        card = Card(padding=26, spacing=12)
        card.lay.addWidget(label("Übungsart", "H3"))
        self.mode_btns = self._chips(card.lay, [(k, f"{n}\n{d}") for k, n, d in MODES], "mode", tall=True)
        card.lay.addSpacing(6)
        card.lay.addWidget(label("Schwierigkeit", "H3"))
        self.level_btns = self._chips(card.lay, [(k, f"{n}  ·  Stufe {a}–{b}" if a != b else f"{n}  ·  Stufe {a}")
                                                 for k, n, (a, b) in LEVELS], "level")
        card.lay.addSpacing(10)
        self.start_btn = button(f"Los geht's – {ROUND} Sätze  →", "Primary", lambda: self.start())
        card.lay.addWidget(self.start_btn)
        lay.addWidget(card)
        self.stats_lbl = label("", "Small")
        lay.addWidget(self.stats_lbl)
        lay.addStretch()

    def _chips(self, lay, items, attr, tall=False):
        row = QHBoxLayout()
        row.setSpacing(10)
        group = QButtonGroup(self)
        btns = {}
        for key, text in items:
            b = QPushButton(text)
            b.setObjectName("ModeCard" if tall else "ChipBtn")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            if tall:
                b.setMinimumHeight(64)
            b.clicked.connect(lambda _=False, k=key: setattr(self, attr, k))
            group.addButton(b)
            row.addWidget(b)
            btns[key] = b
        if not tall:
            row.addStretch()
        lay.addLayout(row)
        return btns

    def refresh(self):
        self.stack.setCurrentWidget(self.setup)
        self.mode_btns[self.mode].setChecked(True)
        self.level_btns[self.level].setChecked(True)
        can = vm.can_speak()
        self.no_voice.setText("" if can else "Für das Hörtraining braucht die App eine spanische Systemstimme "
                                             "(auf dem Mac: Systemeinstellungen → Bedienungshilfen → Gesprochene "
                                             "Inhalte → Stimme „Mónica“ laden).")
        self.no_voice.setVisible(not can)
        self.start_btn.setEnabled(can)
        st = self.app.progress.data.get("listening", {})
        if st.get("heard"):
            self.stats_lbl.setText(f"Bisher: {st['heard']} Sätze gehört, {st['correct']} richtig "
                                   f"({round(100 * st['correct'] / st['heard'])} %) · "
                                   f"{len(st.get('ok', []))} verschiedene Sätze verstanden")
        else:
            self.stats_lbl.setText(f"{len(POOL)} Sätze von Stufe 1 bis 5 stehen bereit.")

    # ---- Spielen ---------------------------------------------------------
    def _build_play(self):
        lay = QVBoxLayout(self.play)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(14)
        top = QHBoxLayout()
        top.addWidget(button("✕  Beenden", "Ghost", self._quit))
        top.addStretch()
        self.counter = label("", "Muted")
        top.addWidget(self.counter)
        lay.addLayout(top)

        card = Card(padding=30, spacing=14)
        self.task = label("", "Small")
        self.task.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(self.task)
        btns = QHBoxLayout()
        btns.addStretch()
        self.play_btn = button("🔊  Anhören", "BigListen", lambda: self._speak())
        btns.addWidget(self.play_btn)
        self.slow_btn = button("🐢  Langsam", "Secondary", lambda: self._speak(slow=True))
        btns.addWidget(self.slow_btn)
        btns.addStretch()
        card.lay.addLayout(btns)
        hint = label("Leertaste = nochmal anhören", "Small")
        hint.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(hint)

        self.entry = QLineEdit()
        self.entry.setObjectName("Answer")
        self.entry.setPlaceholderText("Schreib hier den spanischen Satz …")
        self.entry.returnPressed.connect(self._enter)
        card.lay.addWidget(self.entry)
        self.options_box = QVBoxLayout()
        self.options_box.setSpacing(8)
        card.lay.addLayout(self.options_box)

        self.feedback = label("", "ListenFeedback", wrap=True, rich=True)
        self.feedback.hide()
        card.lay.addWidget(self.feedback)
        row = QHBoxLayout()
        row.addStretch()
        self.check_btn = button("Prüfen", "Primary", self._enter)
        row.addWidget(self.check_btn)
        card.lay.addLayout(row)
        lay.addWidget(card)
        lay.addStretch()

    def start(self, n=ROUND, level=None, mode=None):
        if level:
            self.level = level
        if mode:
            self.mode = mode
        lo, hi = dict((k, r) for k, _, r in LEVELS)[self.level]
        pool = [s for s in POOL if lo <= s["level"] <= hi]
        ok = set(self.app.progress.data.get("listening", {}).get("ok", []))
        fresh = [s for s in pool if s["es"] not in ok]
        random.shuffle(fresh)
        rest = [s for s in pool if s["es"] in ok]
        random.shuffle(rest)
        self.items = (fresh + rest)[:n]
        kinds = {"dictation": ["dictation"], "meaning": ["meaning"], "mix": ["dictation", "meaning"]}[self.mode]
        self.kinds = [kinds[i % len(kinds)] for i in range(len(self.items))]
        random.shuffle(self.kinds)
        self.idx, self.results = 0, []
        self.stack.setCurrentWidget(self.play)
        self._show()

    def _show(self):
        it, kind = self.items[self.idx], self.kinds[self.idx]
        self.answered = False
        self.counter.setText(f"Satz {self.idx + 1} / {len(self.items)}  ·  Stufe {it['level']}")
        self.feedback.hide()
        self.entry.clear()
        self.entry.setProperty("state", "")
        repolish(self.entry)
        clear_layout(self.options_box)
        self.option_btns = []
        if kind == "dictation":
            self.task.setText("✍️  DIKTAT – SCHREIB AUF, WAS DU HÖRST")
            self.entry.show()
            self.entry.setEnabled(True)
            self.check_btn.setText("Prüfen")
            self.check_btn.show()
            self.entry.setFocus()
        else:
            self.task.setText("💬  WAS BEDEUTET DER SATZ?")
            self.entry.hide()
            self.check_btn.hide()
            same = [s for s in POOL if s["level"] == it["level"] and s["de"] != it["de"]]
            opts = [it["de"]] + [s["de"] for s in random.sample(same, 3)]
            random.shuffle(opts)
            for i, o in enumerate(opts):
                b = button(f"{i + 1}    {o}".replace("&", "&&"), "Option", lambda _=False, o=o: self._choose(o))
                b.setProperty("value", o)
                self.options_box.addWidget(b)
                self.option_btns.append(b)
            self.setFocus()
        self._speak()

    def _speak(self, slow=False):
        it = self.items[self.idx]
        vm.speak(it["es"], rate=SLOW_RATE if slow else None)
        if self.kinds[self.idx] == "dictation" and not self.answered:
            self.entry.setFocus()

    def _enter(self):
        if self.answered:
            self._next()
        elif self.kinds[self.idx] == "dictation" and self.entry.text().strip():
            self._check_dictation()

    def _check_dictation(self):
        it = self.items[self.idx]
        user = self.entry.text().strip()
        res = check_dictation(user, it["es"])
        self.entry.setProperty("state", res)
        repolish(self.entry)
        self.entry.setEnabled(False)
        head = {"correct": f"<b style='color:{C['ok']}'>¡Perfecto! ✓</b>",
                "almost": f"<b style='color:{C['warn']}'>Fast – nur die Akzente fehlen.</b>",
                "wrong": f"<b style='color:{C['bad']}'>Nicht ganz.</b> Rot = falsch oder fehlend."}[res]
        self._resolve(res != "wrong", user, head + f"<br><span style='font-size:18px'>{diff_html(user, it['es'])}</span>"
                      f"<br><span style='color:{C['muted']}'>🇩🇪 {it['de']}</span>")

    def _choose(self, opt):
        if self.answered:
            return
        it = self.items[self.idx]
        ok = opt == it["de"]
        for b in self.option_btns:
            v = b.property("value")
            b.setProperty("state", "correct" if v == it["de"] else ("wrong" if v == opt else "dim"))
            repolish(b)
        head = f"<b style='color:{C['ok']}'>¡Correcto! ✓</b>" if ok else f"<b style='color:{C['bad']}'>Leider falsch.</b>"
        self._resolve(ok, opt, head + f"<br><span style='font-size:18px'>🇪🇸 {it['es']}</span>")

    def _resolve(self, ok, user, html):
        it = self.items[self.idx]
        self.answered = True
        self.results.append((it, ok, user, self.kinds[self.idx]))
        self.app.progress.record_listening(it["es"], ok)
        from . import sounds
        sounds.play(self.app, "ok" if ok else "bad")
        self.feedback.setText(html)
        self.feedback.show()
        last = self.idx == len(self.items) - 1
        self.check_btn.setText("Ergebnis  →" if last else "Weiter  →")
        self.check_btn.show()
        self.setFocus()

    def _next(self):
        if self.idx + 1 < len(self.items):
            self.idx += 1
            self._show()
        else:
            self._finish()

    def keyPressEvent(self, e):
        if self.stack.currentWidget() is not self.play:
            return super().keyPressEvent(e)
        if e.key() == Qt.Key_Space and not self.entry.hasFocus():
            self._speak()
        elif e.key() in (Qt.Key_Return, Qt.Key_Enter):
            self._enter()
        elif Qt.Key_1 <= e.key() <= Qt.Key_4 and self.option_btns and not self.answered:
            i = e.key() - Qt.Key_1
            if i < len(self.option_btns):
                self._choose(self.option_btns[i].property("value"))
        elif e.key() == Qt.Key_Escape:
            self._quit()
        else:
            super().keyPressEvent(e)

    def _quit(self):
        self.app.progress.save()
        self.app.go("training")

    # ---- Ergebnis --------------------------------------------------------
    def _finish(self):
        good = sum(1 for _, ok, _, _ in self.results if ok)
        if good == len(self.results) >= 5:
            from .achievements import set_flag
            set_flag(self.app.progress, "listen_perfect")
        xp = good * XP_PER_SENTENCE
        self.app.progress.add_xp(xp)
        self.app._daily_done("listen")
        clear_layout(self.res_lay)
        t = label("¡Muy bien! 🎧" if good >= len(self.results) * 0.7 else "¡Sigue así! 🌱", "H1")
        t.setAlignment(Qt.AlignCenter)
        self.res_lay.addWidget(t)
        if self.app.pop_celebration():
            b = label(f"🎉  Tagesplan geschafft – +{self.app.progress.DAILY_BONUS} XP Bonus!", "DailyDone")
            b.setAlignment(Qt.AlignCenter)
            self.res_lay.addWidget(b)
        stats = QHBoxLayout()
        stats.addWidget(StatCard("✅", f"{good} / {len(self.results)}", "verstanden"))
        stats.addWidget(StatCard("⭐️", f"+{xp}", "Erfahrungspunkte"))
        self.res_lay.addLayout(stats)
        btns = QHBoxLayout()
        btns.addStretch()
        btns.addWidget(button("Nochmal", "Secondary", lambda: self.start()))
        btns.addWidget(button("Zum Training", "Secondary", lambda: self.app.go("training")))
        if self.app.daily_pending():
            btns.addWidget(button("Weiter mit dem Tagesplan  →", "Primary", self.app.continue_daily))
        else:
            btns.addWidget(button("Zur Übersicht", "Primary", lambda: self.app.go("home")))
        btns.addStretch()
        self.res_lay.addLayout(btns)
        wrong = [r for r in self.results if not r[1]]
        if wrong:
            self.res_lay.addWidget(label("Zum Nachhören", "H2"))
            for it, _, user, kind in wrong:
                c = Card(padding=14, spacing=4, with_shadow=False)
                row = QHBoxLayout()
                row.addWidget(label(f"<b>{it['es']}</b><br><span style='color:{C['muted']}'>{it['de']}</span>",
                                    wrap=True, rich=True), 1)
                row.addWidget(button("🔊", "IconBtn", lambda _=False, s=it["es"]: vm.speak(s)))
                c.lay.addLayout(row)
                self.res_lay.addWidget(c)
        self.res_lay.addStretch()
        self.stack.setCurrentWidget(self.result)
        self.app.check_achievements()
