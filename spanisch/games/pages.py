"""Seiten für den Spiele-Bereich: Übersicht, Start-/Regelseite, Ergebnis."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QStackedWidget, QPushButton, QButtonGroup,
    QScrollArea, QFrame,
)

from ..theme import C
from ..views import Page
from ..widgets import Card, StatCard, label, button, clear_layout
from . import GAMES
from .base import MODES, MODE_NAME, MODE_ICON, STRIKES, XP_PER_POINT


# --------------------------------------------------------------------------
# Übersicht
# --------------------------------------------------------------------------

class GamesView(Page):
    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        self.body.addWidget(label("Spiele", "H1"))
        self.body.addWidget(label("Lernen, ohne dass es sich nach Lernen anfühlt.", "Muted", wrap=True))

        self.body.addWidget(label("🧩  In Ruhe knobeln", "H2"))
        calm = QHBoxLayout()
        calm.setSpacing(18)
        calm.addWidget(self._palabra_card(pr), 1)
        calm.addWidget(self._memory_card(pr), 1)
        self.body.addLayout(calm)

        self.body.addSpacing(8)
        self.body.addWidget(label("⚡  Speed-Spiele", "H2"))
        self.body.addWidget(label("Schnell, schneller, ¡rapidísimo! Knack deinen Rekord – jeder Punkt bringt 3 XP.",
                                  "Muted", wrap=True))
        grid = QGridLayout()
        grid.setSpacing(18)
        for i, g in enumerate(GAMES):
            grid.addWidget(self._card(g, pr), i // 2, i % 2)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        self.body.addLayout(grid)
        self.body.addStretch()

    def _palabra_card(self, pr):
        import datetime as dt
        from .extra_pages import palabra_stats
        card = Card(padding=26, spacing=8)
        top = QHBoxLayout()
        icon = label("🟩")
        icon.setStyleSheet("font-size: 44px;")
        top.addWidget(icon)
        top.addStretch()
        today = pr.data.get("palabra", {}).get(dt.date.today().isoformat(), {})
        if today.get("done"):
            chip = label("✓ Heute gelöst" if today.get("won") else "Heute gespielt", "ActiveChip")
            top.addWidget(chip, 0, Qt.AlignTop)
        card.lay.addLayout(top)
        card.lay.addWidget(label("Palabra del día", "H2"))
        card.lay.addWidget(label("Jeden Tag ein neues spanisches Wort mit 5 Buchstaben – sechs Versuche. "
                                 "Danach: Übersetzung, Beispielsatz und Übungsrunden.", "Muted", wrap=True))
        card.lay.addStretch()
        s = palabra_stats(pr)
        card.lay.addWidget(label(f"🔥 Serie {s['streak']}  ·  {s['won']} gelöst", "Small"))
        card.lay.addWidget(button("Heute spielen  →" if not today.get("done") else "Ansehen  →", "Primary",
                                  lambda: self.app.open_extra_game("palabra")), 0, Qt.AlignLeft)
        card.setMinimumHeight(260)
        return card

    def _memory_card(self, pr):
        card = Card(padding=26, spacing=8)
        icon = label("🃏")
        icon.setStyleSheet("font-size: 44px;")
        card.lay.addWidget(icon)
        card.lay.addWidget(label("Memory", "H2"))
        card.lay.addWidget(label("Finde die Paare aus spanischem Wort und Übersetzung – drei Größen, vier "
                                 "Schwierigkeiten, auch mit deinen eigenen Wörtern.", "Muted", wrap=True))
        card.lay.addStretch()
        mem = pr.data.get("memory", {})
        best = min((r["best"] for r in mem.values() if r.get("best")), default=None)
        card.lay.addWidget(label(f"🏆 Bester Lauf: {best} Züge" if best else "Noch nicht gespielt", "Small"))
        card.lay.addWidget(button("Spielen  →", "Primary", lambda: self.app.open_extra_game("memory")),
                           0, Qt.AlignLeft)
        card.setMinimumHeight(260)
        return card

    def _card(self, g, pr):
        card = Card(padding=26, spacing=8)
        top = QHBoxLayout()
        icon = label(g.icon)
        icon.setStyleSheet("font-size: 44px;")
        top.addWidget(icon)
        top.addStretch()
        card.lay.addLayout(top)
        card.lay.addWidget(label(g.title, "H2"))
        card.lay.addWidget(label(g.tagline, "Muted", wrap=True))
        card.lay.addStretch()
        rec = QHBoxLayout()
        rec.setSpacing(10)
        for mode, icon_, name, _ in MODES:
            best = pr.game_best(g.score_key(mode, "mix"))
            box = QFrame()
            box.setObjectName("RecordBox")
            bl = QVBoxLayout(box)
            bl.setContentsMargins(14, 8, 14, 8)
            bl.setSpacing(0)
            bl.addWidget(label(f"{icon_} {name}", "Small"))
            bl.addWidget(label(f"🏆 {best}" if best else "–", "H3"))
            rec.addWidget(box)
        rec.addStretch()
        card.lay.addLayout(rec)
        card.lay.addSpacing(6)
        card.lay.addWidget(button("Spielen  →", "Primary", lambda _=False, k=g.key: self.app.open_game(k)),
                           0, Qt.AlignLeft)
        card.setMinimumHeight(290)
        return card

    def _soon(self):
        card = QFrame()
        card.setObjectName("SoonCard")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(26, 26, 26, 26)
        lay.addStretch()
        t = label("🎲", "Emoji")
        t.setAlignment(Qt.AlignCenter)
        lay.addWidget(t)
        a = label("Weitere Spiele folgen", "H3")
        a.setAlignment(Qt.AlignCenter)
        lay.addWidget(a)
        b = label("z. B. Artikel-Regen, Memory, El Toro …", "Small")
        b.setAlignment(Qt.AlignCenter)
        lay.addWidget(b)
        lay.addStretch()
        return card


# --------------------------------------------------------------------------
# Ein Spiel: Start → Spielen → Ergebnis
# --------------------------------------------------------------------------

class GameHost(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.game = None
        self.mode = "timed"
        self.category = "mix"
        self.widgets = {}
        self.setFocusPolicy(Qt.StrongFocus)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        self.stack = QStackedWidget()
        lay.addWidget(self.stack)
        self.intro = Page(app)
        self.result = Page(app)
        self.stack.addWidget(self.intro)
        self.stack.addWidget(self.result)

    # ---- Öffnen ----------------------------------------------------------
    def open(self, key):
        g = next(x for x in GAMES if x.key == key)
        if self.game is not g:
            self.game = g
            self.category = "mix"
        self.show_intro()

    def play_widget(self):
        w = self.widgets.get(self.game.key)
        if w is None:
            w = self.game.widget(self.app, self.game)
            w.finished.connect(self.show_result)
            self.widgets[self.game.key] = w
        return w

    # ---- Startseite ------------------------------------------------------
    def show_intro(self):
        g = self.game
        body = self.intro.body
        clear_layout(body)
        body.addWidget(button("←  Alle Spiele", "Ghost", lambda: self.app.go("games")), 0, Qt.AlignLeft)
        head = QHBoxLayout()
        head.setSpacing(16)
        icon = label(g.icon)
        icon.setStyleSheet("font-size: 54px;")
        head.addWidget(icon)
        t = QVBoxLayout()
        t.setSpacing(2)
        t.addWidget(label(g.title, "H1"))
        t.addWidget(label(g.tagline, "Muted", wrap=True))
        head.addLayout(t, 1)
        body.addLayout(head)

        row = QHBoxLayout()
        row.setSpacing(18)
        rules = Card(padding=24)
        rules.setMinimumWidth(360)
        rules.lay.addWidget(label("So geht's", "H2"))
        for r in g.rules:
            rules.lay.addWidget(label(f"•&nbsp; {r}", wrap=True, rich=True))
        rules.lay.addStretch()
        rules.lay.addWidget(label("🧠&nbsp; Das Spiel merkt sich deine Antworten: Was du zuletzt falsch hattest, "
                                  "kommt bald wieder – was du oft richtig hast, immer seltener.",
                                  "Small", wrap=True, rich=True))

        setup = Card(padding=24, spacing=10)
        setup.lay.addWidget(label("Modus", "H3"))
        modes = QHBoxLayout()
        modes.setSpacing(10)
        self.mode_group = QButtonGroup(self)
        for key, icon_, name, desc in MODES:
            b = QPushButton(f"{icon_}  {name}\n{desc}")
            b.setObjectName("ModeCard")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.setChecked(key == self.mode)
            b.clicked.connect(lambda _=False, k=key: self._set_mode(k))
            self.mode_group.addButton(b)
            modes.addWidget(b)
        setup.lay.addLayout(modes)

        if len(g.categories) > 1:
            setup.lay.addSpacing(6)
            setup.lay.addWidget(label("Thema", "H3"))
            cat_box = QWidget()
            flow = QGridLayout(cat_box)
            flow.setContentsMargins(0, 0, 0, 0)
            flow.setSpacing(8)
            self.cat_group = QButtonGroup(self)
            for key, name in g.categories:
                b = QPushButton(name)
                b.setObjectName("ChipBtn")
                b.setMinimumHeight(36)
                b.setCheckable(True)
                b.setCursor(Qt.PointingHandCursor)
                b.setFocusPolicy(Qt.NoFocus)
                b.setChecked(key == self.category)
                b.clicked.connect(lambda _=False, k=key: self._set_cat(k))
                self.cat_group.addButton(b)
                i = len(self.cat_group.buttons()) - 1
                flow.addWidget(b, i // 3, i % 3)
            rows = (len(g.categories) + 2) // 3
            flow.setVerticalSpacing(10)
            cat_box.setMinimumHeight(rows * 36 + (rows - 1) * 10)
            setup.lay.addWidget(cat_box)

        setup.lay.addStretch()
        self.record_label = label("", "RecordBig")
        self.record_label.setAlignment(Qt.AlignCenter)
        setup.lay.addWidget(self.record_label)
        start = button("Los geht's!   (Enter)", "Primary", self.start)
        start.setMinimumHeight(52)
        setup.lay.addWidget(start)
        row.addWidget(setup, 6)
        row.addWidget(rules, 4)
        body.addLayout(row)
        body.addStretch()
        self._update_record()
        self.stack.setCurrentWidget(self.intro)
        self.setFocus()

    def _set_mode(self, k):
        self.mode = k
        self._update_record()

    def _set_cat(self, k):
        self.category = k
        self._update_record()

    def _update_record(self):
        best = self.app.progress.game_best(self.game.score_key(self.mode, self.category))
        self.record_label.setText(f"🏆 Dein Rekord: {best}" if best else "Noch kein Rekord – leg los!")

    # ---- Spiel -----------------------------------------------------------
    def start(self):
        w = self.play_widget()
        # Nur das aktive Spiel im Stapel halten (verhindert Layout-Wechselwirkungen)
        for other in self.widgets.values():
            if other is not w and self.stack.indexOf(other) >= 0:
                self.stack.removeWidget(other)
        if self.stack.indexOf(w) < 0:
            self.stack.addWidget(w)
        self.stack.setCurrentWidget(w)
        w.start(self.mode, self.category)

    def abort(self):
        for w in self.widgets.values():
            if not w.over:
                w.abort()

    # ---- Ergebnis --------------------------------------------------------
    def show_result(self, r):
        g = r["game"]
        pr = self.app.progress
        xp = r["score"] * XP_PER_POINT
        record, prev = pr.record_game(g.score_key(r["mode"], r["category"]), r["score"], xp)
        self.app.refresh_sidebar()

        body = self.result.body
        clear_layout(body)
        wrap = QHBoxLayout()
        wrap.addStretch(1)
        colw = QWidget()
        colw.setMaximumWidth(760)
        col = QVBoxLayout(colw)
        col.setSpacing(14)
        wrap.addWidget(colw, 5)
        wrap.addStretch(1)
        body.addLayout(wrap)

        cat_name = dict(g.categories).get(r["category"], "")
        sub = f"{g.icon} {g.title} · {MODE_ICON[r['mode']]} {MODE_NAME[r['mode']]}"
        if len(g.categories) > 1:
            sub += f" · {cat_name}"
        s = label(sub, "Muted")
        s.setAlignment(Qt.AlignCenter)
        col.addWidget(s)

        if record and r["score"] > 0:
            banner = label("🏆  ¡Nuevo récord!  Neuer Rekord!", "RecordBanner")
            banner.setAlignment(Qt.AlignCenter)
            col.addWidget(banner)
        score = label(str(r["score"]), "ResultScore")
        score.setAlignment(Qt.AlignCenter)
        col.addWidget(score)
        if record and prev:
            msg = f"Vorher: {prev} – du hast dich um {r['score'] - prev} verbessert!"
        elif record:
            msg = "Dein erster Rekord. Jetzt heißt es: schlagen!"
        elif r["score"] == prev:
            msg = f"Genau dein Rekord ({prev}) – fast!"
        else:
            msg = f"Rekord: {prev} – noch {prev - r['score'] + 1} bis zum neuen Rekord."
        m = label(msg, "Muted")
        m.setAlignment(Qt.AlignCenter)
        col.addWidget(m)

        stats = QHBoxLayout()
        stats.setSpacing(12)
        stats.addWidget(StatCard("✅", r["score"], "richtig"))
        stats.addWidget(StatCard("❌", f"{r['wrong']} / {STRIKES}", "Fehler"))
        stats.addWidget(StatCard("🔥", r["best_streak"], "beste Serie"))
        stats.addWidget(StatCard("⭐", f"+{xp}", "XP"))
        col.addLayout(stats)

        btns = QHBoxLayout()
        btns.setSpacing(10)
        btns.addStretch()
        btns.addWidget(button("Alle Spiele", "Ghost", lambda: self.app.go("games")))
        btns.addWidget(button("Einstellungen ändern", "Secondary", self.show_intro))
        again = button("Nochmal!   (Enter)", "Primary", self.start)
        btns.addWidget(again)
        btns.addStretch()
        col.addLayout(btns)

        if r["mistakes"]:
            col.addSpacing(6)
            col.addWidget(label("Deine Fehler", "H2"))
            for mk in r["mistakes"]:
                c = Card(padding=16, spacing=4, with_shadow=False)
                c.lay.addWidget(label(mk["prompt"], "H3", wrap=True, rich=True))
                c.lay.addWidget(label(
                    f"Deine Antwort: <span style='color:{C['bad']}'>{mk['yours']}</span>"
                    f" &nbsp;·&nbsp; Richtig: <b style='color:{C['ok']}'>{mk['correct']}</b>",
                    "Muted", wrap=True, rich=True))
                if mk.get("extra"):
                    c.lay.addWidget(label(mk["extra"], "Small", wrap=True, rich=True))
                col.addWidget(c)
        body.addStretch()
        self.stack.setCurrentWidget(self.result)
        self.setFocus()

    # ---- Tastatur --------------------------------------------------------
    def keyPressEvent(self, e):
        cur = self.stack.currentWidget()
        if e.key() in (Qt.Key_Return, Qt.Key_Enter) and cur in (self.intro, self.result):
            self.start()
            return
        if e.key() == Qt.Key_Escape and cur in (self.intro, self.result):
            self.app.go("games")
            return
        super().keyPressEvent(e)

    def hideEvent(self, e):
        self.abort()
        super().hideEvent(e)
