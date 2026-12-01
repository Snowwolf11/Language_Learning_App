"""Ruhige Spiele ohne Zeitdruck: „Palabra del día“ (Wortraten) und Memory (Paare finden)."""

import datetime as dt
import random
import re
from collections import Counter

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QButtonGroup, QGridLayout, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QVBoxLayout, QWidget,
)

from ..theme import C
from ..views import Page
from ..widgets import Card, StatCard, label, button, clear_layout, repolish
from ..vocab import model as vm
from .palabra_words import ANSWERS, VALID, LENGTH, norm
from .vocab_data import WORDS

TRIES = 6
EPOCH = dt.date(2026, 1, 1)
WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September",
          "Oktober", "November", "Dezember"]


def word_of_day(day=None):
    day = day or dt.date.today()
    return ANSWERS[(day - EPOCH).days % len(ANSWERS)]


def score(guess, answer):
    """Für jeden Buchstaben: 'correct' (richtige Stelle), 'present' (kommt vor), 'absent'."""
    res = ["absent"] * LENGTH
    rest = Counter()
    for i, (g, a) in enumerate(zip(guess, answer)):
        if g == a:
            res[i] = "correct"
        else:
            rest[a] += 1
    for i, g in enumerate(guess):
        if res[i] != "correct" and rest[g] > 0:
            res[i] = "present"
            rest[g] -= 1
    return res


def palabra_stats(pr):
    days = pr.data.setdefault("palabra", {})
    done = {d: s for d, s in days.items() if s.get("done")}
    won = {d: s for d, s in done.items() if s.get("won")}
    dist = Counter(len(s["guesses"]) for s in won.values())
    # Serien: aufeinanderfolgende gewonnene Tage
    best = cur = run = 0
    prev = None
    for d in sorted(won):
        day = dt.date.fromisoformat(d)
        run = run + 1 if prev and (day - prev).days == 1 else 1
        best = max(best, run)
        prev = day
    if prev and (dt.date.today() - prev).days <= 1:
        cur = run
    return {"played": len(done), "won": len(won), "streak": cur, "best": best, "dist": dist}


def _date_de(day):
    return f"{WEEKDAYS[day.weekday()]}, {day.day}. {MONTHS[day.month - 1]}"


# ==========================================================================
# Palabra del día
# ==========================================================================

class PalabraView(Page):
    KEYS = ["qwertyuiop", "asdfghjklñ", "⏎zxcvbnm⌫"]

    def __init__(self, app):
        super().__init__(app)
        self.setFocusPolicy(Qt.StrongFocus)
        self.practice = False
        top = QHBoxLayout()
        top.addWidget(button("←  Alle Spiele", "Ghost", lambda: self.app.go("games")))
        top.addStretch()
        self.mode_btn = button("", "Secondary", self._toggle_practice)
        top.addWidget(self.mode_btn)
        self.body.addLayout(top)

        main = QHBoxLayout()
        main.setSpacing(36)
        left = QVBoxLayout()
        left.setSpacing(10)
        self.title = label("", "H1")
        self.title.setAlignment(Qt.AlignCenter)
        left.addWidget(self.title)
        self.subtitle = label("", "Muted")
        self.subtitle.setAlignment(Qt.AlignCenter)
        left.addWidget(self.subtitle)
        grid = QGridLayout()
        grid.setSpacing(7)
        self.tiles = []
        for r in range(TRIES):
            row = []
            for c in range(LENGTH):
                t = QLabel("")
                t.setObjectName("PTile")
                t.setAlignment(Qt.AlignCenter)
                t.setFixedSize(60, 60)
                grid.addWidget(t, r, c)
                row.append(t)
            self.tiles.append(row)
        gw = QWidget()
        gw.setLayout(grid)
        left.addWidget(gw, 0, Qt.AlignHCenter)
        self.msg = label("", "PMsg")
        self.msg.setAlignment(Qt.AlignCenter)
        self.msg.setMinimumHeight(26)
        left.addWidget(self.msg)
        self.key_btns = {}
        for row_keys in self.KEYS:
            row = QHBoxLayout()
            row.setSpacing(6)
            row.addStretch()
            for k in row_keys:
                b = QPushButton({"⏎": "Enter", "⌫": "⌫"}.get(k, k.upper()))
                b.setObjectName("PKey")
                b.setFocusPolicy(Qt.NoFocus)
                b.setCursor(Qt.PointingHandCursor)
                b.setFixedSize(78 if k in "⏎⌫" else 44, 52)
                b.clicked.connect(lambda _=False, k=k: self._key(k))
                row.addWidget(b)
                self.key_btns[k] = b
            row.addStretch()
            left.addLayout(row)
        main.addLayout(left, 3)

        self.side = QVBoxLayout()
        self.side.setSpacing(14)
        side_w = QWidget()
        side_w.setLayout(self.side)
        side_w.setMinimumWidth(340)
        side_w.setMaximumWidth(420)
        main.addWidget(side_w, 2, Qt.AlignTop)
        self.body.addLayout(main)
        self.body.addStretch()

    # ---- Zustand ---------------------------------------------------------
    def _state(self):
        if self.practice:
            return self.p_state
        day = dt.date.today().isoformat()
        return self.app.progress.data.setdefault("palabra", {}).setdefault(
            day, {"guesses": [], "done": False, "won": False, "hint": False})

    def refresh(self):
        if self.practice:
            self._render()
            return
        self.answer = word_of_day()
        self.current = ""
        self._render()
        self.setFocus()

    def _toggle_practice(self):
        self.practice = not self.practice
        if self.practice:
            self._new_practice()
        else:
            self.refresh()
        self.setFocus()

    def _new_practice(self):
        today = word_of_day()
        self.answer = random.choice([a for a in ANSWERS if a is not today])
        self.p_state = {"guesses": [], "done": False, "won": False, "hint": False}
        self.current = ""
        self._render()
        self.setFocus()

    # ---- Darstellung -----------------------------------------------------
    def _render(self):
        st = self._state()
        today = dt.date.today()
        if self.practice:
            self.title.setText("🔁 Übungsrunde")
            self.subtitle.setText("Zufälliges Wort – zählt nicht für die Statistik")
            self.mode_btn.setText("📅  Zurück zum Tageswort")
        else:
            self.title.setText("🟩 Palabra del día")
            self.subtitle.setText(f"{_date_de(today)} · ein neues Wort jeden Tag – für alle Profile dasselbe")
            self.mode_btn.setText("🔁  Übungsrunde (beliebig oft)")
        states = {}
        for r in range(TRIES):
            if r < len(st["guesses"]):
                g = st["guesses"][r]
                res = score(g, self.answer["word"])
                for c in range(LENGTH):
                    self._tile(r, c, g[c], res[c])
                    rank = {"absent": 0, "present": 1, "correct": 2}
                    if rank[res[c]] > rank.get(states.get(g[c]), -1):
                        states[g[c]] = res[c]
            elif r == len(st["guesses"]) and not st["done"]:
                for c in range(LENGTH):
                    self._tile(r, c, self.current[c] if c < len(self.current) else "",
                               "filled" if c < len(self.current) else "")
            else:
                for c in range(LENGTH):
                    self._tile(r, c, "", "")
        for k, b in self.key_btns.items():
            b.setProperty("state", states.get(k, ""))
            repolish(b)
        self._render_side(st)

    def _tile(self, r, c, ch, state):
        t = self.tiles[r][c]
        t.setText(ch.upper())
        t.setProperty("state", state)
        repolish(t)

    def _render_side(self, st):
        clear_layout(self.side)
        if not st["done"]:
            card = Card(padding=22, spacing=8)
            card.lay.addWidget(label("So geht's", "H2"))
            for txt in ("Errate das spanische Wort mit <b>5 Buchstaben</b> in <b>6 Versuchen</b>.",
                        f"<span style='background:{C['ok']}; color:white; padding:2px 6px'>&nbsp;A&nbsp;</span>"
                        "&nbsp; richtiger Buchstabe an der richtigen Stelle",
                        f"<span style='background:{C['saffron']}; color:white; padding:2px 6px'>&nbsp;A&nbsp;</span>"
                        "&nbsp; kommt vor, aber an anderer Stelle",
                        "<span style='background:#B7ABA2; color:white; padding:2px 6px'>&nbsp;A&nbsp;</span>"
                        "&nbsp; kommt nicht vor",
                        "Akzente zählen nicht (<i>árbol</i> = ARBOL), <b>Ñ</b> ist ein eigener Buchstabe."):
                card.lay.addWidget(label(txt, wrap=True, rich=True))
            self.side.addWidget(card)
            if len(st["guesses"]) >= 2:
                hint = Card(padding=18, spacing=6)
                if st["hint"]:
                    hint.lay.addWidget(label("💡 Bedeutung", "H3"))
                    hint.lay.addWidget(label(self.answer["de"], "PHint", wrap=True))
                else:
                    hint.lay.addWidget(label("Feststecken?", "H3"))
                    hint.lay.addWidget(label("Lass dir die deutsche Bedeutung zeigen – dafür gibt es nur die "
                                             "halben XP.", "Small", wrap=True))
                    hint.lay.addWidget(button("💡 Tipp anzeigen", "Secondary", self._hint), 0, Qt.AlignLeft)
                self.side.addWidget(hint)
            return
        a = self.answer
        res = Card(padding=22, spacing=8)
        n = len(st["guesses"])
        res.lay.addWidget(label(("¡Genial! 🎉" if n <= 3 else "¡Bien hecho! 👏") if st["won"]
                                else "¡Qué pena! 😅", "H2"))
        res.lay.addWidget(label(f"Gelöst im {n}. Versuch." if st["won"] else "Diesmal nicht – das Wort war:",
                                "Muted"))
        entry = vm.ENTRY_BY_ES.get(a["es_full"])
        word_html = vm.es_html(entry, size=30) if entry else f"<span style='font-size:30px; font-weight:800'>{a['display']}</span>"
        row = QHBoxLayout()
        row.addWidget(label(word_html, rich=True))
        row.addStretch()
        if vm.can_speak():
            row.addWidget(button("🔊", "IconBtn", lambda: vm.speak(a["es_full"])))
        res.lay.addLayout(row)
        res.lay.addWidget(label(f"🇩🇪 {a['de']}", "H3", wrap=True))
        ex = vm.example(entry) if entry else None
        if ex:
            res.lay.addWidget(label(f"<i>{ex[0]}</i><br><span style='color:{C['muted']}'>{ex[1]}</span>",
                                    wrap=True, rich=True))
        if entry:
            res.lay.addWidget(button("📖 Im Wörterbuch ansehen", "Ghost",
                                     lambda: self.app.open_dictionary(word=a["es_full"])), 0, Qt.AlignLeft)
        if self.practice:
            res.lay.addWidget(button("Nächstes Übungswort  →", "Primary", self._new_practice), 0, Qt.AlignLeft)
        else:
            share = button("📋  Ergebnis teilen", "Primary", self._share)
            share.setToolTip("Kopiert dein Ergebnis (ohne das Wort zu verraten) – z. B. für die Familien-WhatsApp")
            res.lay.addWidget(share, 0, Qt.AlignLeft)
        self.side.addWidget(res)
        if not self.practice:
            s = palabra_stats(self.app.progress)
            card = Card(padding=22, spacing=8)
            card.lay.addWidget(label("Deine Statistik", "H2"))
            nums = QHBoxLayout()
            for v, cap in ((s["played"], "gespielt"),
                           (f"{round(100 * s['won'] / s['played'])} %" if s["played"] else "–", "gewonnen"),
                           (s["streak"], "Serie"), (s["best"], "beste Serie")):
                box = QVBoxLayout()
                box.setSpacing(0)
                box.addWidget(label(str(v), "H2"), 0, Qt.AlignHCenter)
                box.addWidget(label(cap, "Small"), 0, Qt.AlignHCenter)
                nums.addLayout(box)
            card.lay.addLayout(nums)
            card.lay.addSpacing(4)
            mx = max(s["dist"].values(), default=1)
            for i in range(1, TRIES + 1):
                r = QHBoxLayout()
                r.addWidget(label(str(i), "Small"))
                bar = QLabel(str(s["dist"].get(i, 0)))
                bar.setObjectName("PDist")
                bar.setProperty("today", "true" if st["won"] and i == len(st["guesses"]) else "false")
                bar.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                bar.setFixedWidth(28 + int(220 * s["dist"].get(i, 0) / mx))
                r.addWidget(bar)
                r.addStretch()
                card.lay.addLayout(r)
            now = dt.datetime.now()
            left = (dt.datetime.combine(now.date() + dt.timedelta(days=1), dt.time()) - now).seconds
            card.lay.addWidget(label(f"Nächstes Wort in {left // 3600} Std. {left % 3600 // 60} Min.", "Small"))
            self.side.addWidget(card)

    # ---- Eingabe ---------------------------------------------------------
    def keyPressEvent(self, e):
        if e.key() in (Qt.Key_Return, Qt.Key_Enter):
            self._key("⏎")
        elif e.key() == Qt.Key_Backspace:
            self._key("⌫")
        elif e.key() == Qt.Key_Escape:
            self.app.go("games")
        else:
            ch = norm(e.text()) if e.text() else ""
            if len(ch) == 1 and re.fullmatch(r"[a-zñ]", ch):
                self._key(ch)
            else:
                super().keyPressEvent(e)

    def _key(self, k):
        st = self._state()
        if st["done"]:
            return
        self.msg.setText("")
        if k == "⌫":
            self.current = self.current[:-1]
        elif k == "⏎":
            self._submit()
            return
        elif len(self.current) < LENGTH:
            self.current += k
        self._render()

    def _submit(self):
        st = self._state()
        g = self.current
        if len(g) < LENGTH:
            self.msg.setText("Zu kurz – das Wort hat 5 Buchstaben.")
            return
        if g not in VALID:
            self.msg.setText(f"„{g.upper()}“ kenne ich nicht – versuch ein anderes Wort.")
            return
        st["guesses"].append(g)
        self.current = ""
        if g == self.answer["word"] or len(st["guesses"]) == TRIES:
            st["done"] = True
            st["won"] = g == self.answer["word"]
            from .. import sounds
            if st["won"]:
                xp = 3 if self.practice else 10 + (TRIES - len(st["guesses"])) * 3
                if st["hint"]:
                    xp //= 2
                self.app.progress.add_xp(xp)
                self.msg.setText(f"+{xp} XP")
                sounds.play(self.app, "win")
                if not self.practice and len(st["guesses"]) <= 2:
                    from ..achievements import set_flag
                    set_flag(self.app.progress, "palabra_2")
            else:
                sounds.play(self.app, "bad")
            vm.speak(self.answer["es_full"])
        if not self.practice:
            self.app.progress.save()
        self.app.refresh_sidebar()
        self._render()
        if st["done"]:
            self.app.check_achievements()

    def share_text(self):
        st = self._state()
        day = dt.date.today()
        squares = {"correct": "🟩", "present": "🟨", "absent": "⬜"}
        rows = ["".join(squares[r] for r in score(g, self.answer["word"])) for g in st["guesses"]]
        tries = f"{len(st['guesses'])}/{TRIES}" if st["won"] else f"X/{TRIES}"
        nr = (day - EPOCH).days + 1
        return (f"Palabra del día #{nr} · {day.day}.{day.month}.{day.year} · {tries}{' 💡' if st['hint'] else ''}\n"
                + "\n".join(rows) + "\n¡Hola! Spanisch")

    def _share(self):
        from PySide6.QtGui import QGuiApplication
        QGuiApplication.clipboard().setText(self.share_text())
        self.app.toast("📋 Ergebnis kopiert – jetzt z. B. in WhatsApp einfügen (Einfügen / ⌘V bzw. Strg+V).")

    def _hint(self):
        self._state()["hint"] = True
        if not self.practice:
            self.app.progress.save()
        self._render()
        self.setFocus()


# ==========================================================================
# Memory
# ==========================================================================

SIZES = [(6, "6 Paare", 4), (8, "8 Paare", 4), (10, "10 Paare", 5)]          # Paare, Name, Spalten
THEMES = [("easy", "Leicht", (1, 2)), ("mid", "Mittel", (3, 5)), ("hard", "Schwer", (6, 10)),
          ("mine", "⭐ Meine Wörter", None)]


def _short_de(de):
    return re.sub(r"\s*\(.*?\)", "", de).split(",")[0].strip()


def _memory_pool(level_range):
    out, seen_es, seen_de = [], set(), set()
    for e in WORDS:
        if level_range and not level_range[0] <= e["level"] <= level_range[1]:
            continue
        de = _short_de(e["de"])
        if len(e["es"]) > 18 or len(de) > 20 or norm(e["es"]) == norm(de):
            continue
        if e["es"] in seen_es or de.lower() in seen_de:
            continue
        seen_es.add(e["es"])
        seen_de.add(de.lower())
        out.append({"es": e["es"], "de": de})
    return out


POOLS = {k: _memory_pool(r) for k, _, r in THEMES if r}


class MemoryView(Page):
    def __init__(self, app):
        super().__init__(app)
        self.size, self.theme = 8, "easy"
        self.stack_setup = QWidget()
        self.stack_game = QWidget()
        self.body.addWidget(self.stack_setup)
        self.body.addWidget(self.stack_game)
        self.body.addStretch()
        self._build_setup()
        g = QVBoxLayout(self.stack_game)
        g.setContentsMargins(0, 0, 0, 0)
        g.setSpacing(14)
        top = QHBoxLayout()
        top.addWidget(button("←  Einstellungen", "Ghost", self._to_setup))
        top.addStretch()
        self.status = label("", "H3")
        top.addWidget(self.status)
        g.addLayout(top)
        self.grid = QGridLayout()
        self.grid.setHorizontalSpacing(14)
        self.grid.setVerticalSpacing(14)
        g.addLayout(self.grid)
        self.after = QVBoxLayout()
        self.after.setSpacing(12)
        g.addLayout(self.after)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)

    def _build_setup(self):
        lay = QVBoxLayout(self.stack_setup)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(16)
        lay.addWidget(button("←  Alle Spiele", "Ghost", lambda: self.app.go("games")), 0, Qt.AlignLeft)
        lay.addWidget(label("🃏 Memory", "H1"))
        lay.addWidget(label("Finde die Paare: Jedes spanische Wort hat seine deutsche Übersetzung irgendwo auf dem "
                            "Tisch. Ganz ohne Zeitdruck – aber mit Rekord für die wenigsten Züge.", "Muted", wrap=True))
        card = Card(padding=26, spacing=12)
        card.lay.addWidget(label("Größe", "H3"))
        self.size_btns = self._chips(card.lay, [(n, name) for n, name, _ in SIZES], "size")
        card.lay.addWidget(label("Wörter", "H3"))
        self.theme_btns = self._chips(card.lay, [(k, n + (f" · Stufe {r[0]}–{r[1]}" if r else ""))
                                                 for k, n, r in THEMES], "theme")
        self.mine_info = label("", "Small", wrap=True)
        card.lay.addWidget(self.mine_info)
        card.lay.addSpacing(8)
        card.lay.addWidget(button("Mischen & los  →", "Primary", self.start), 0, Qt.AlignLeft)
        lay.addWidget(card)
        self.records = label("", "Small", wrap=True, rich=True)
        lay.addWidget(self.records)

    def _chips(self, lay, items, attr):
        row = QHBoxLayout()
        row.setSpacing(8)
        group = QButtonGroup(self)
        btns = {}
        for key, text in items:
            b = QPushButton(text)
            b.setObjectName("ChipBtn")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.clicked.connect(lambda _=False, k=key: (setattr(self, attr, k), self._update_setup()))
            group.addButton(b)
            row.addWidget(b)
            btns[key] = b
        row.addStretch()
        lay.addLayout(row)
        return btns

    def _mine(self):
        pr = self.app.progress
        keys = set(pr.data.get("vocab", {})) | set(pr.favorites)
        pool = _memory_pool(None)
        return [p for p in pool if p["es"] in keys]

    def _update_setup(self):
        self.size_btns[self.size].setChecked(True)
        self.theme_btns[self.theme].setChecked(True)
        mine = len(self._mine())
        self.mine_info.setText(f"Meine Wörter: {mine} gelernte oder gemerkte Wörter"
                               + ("" if mine >= self.size else f" – für {self.size} Paare werden noch Wörter "
                                  "aus dem Grundwortschatz dazugemischt."))
        self.mine_info.setVisible(self.theme == "mine")
        rec = self.app.progress.data.setdefault("memory", {})
        parts = []
        for n, name, _ in SIZES:
            r = rec.get(f"{n}:{self.theme}")
            if r:
                parts.append(f"{name}: <b>{r['best']} Züge</b> ({r['time'] // 60}:{r['time'] % 60:02d})")
        self.records.setText("🏆 Rekorde für diese Wörter – " + " · ".join(parts) if parts else "")

    def refresh(self):
        self._to_setup()

    def _to_setup(self):
        self.timer.stop()
        self.stack_game.hide()
        self.stack_setup.show()
        self._update_setup()

    def start(self):
        if self.theme == "mine":
            pool = self._mine()
            if len(pool) < self.size:
                extra = [p for p in POOLS["easy"] if p["es"] not in {q["es"] for q in pool}]
                pool = pool + random.sample(extra, self.size - len(pool))
        else:
            pool = POOLS[self.theme]
        self.pairs = random.sample(pool, self.size)
        cards = [(i, "es", p["es"]) for i, p in enumerate(self.pairs)] + \
                [(i, "de", p["de"]) for i, p in enumerate(self.pairs)]
        random.shuffle(cards)
        clear_layout(self.grid)
        clear_layout(self.after)
        cols = dict((n, c) for n, _, c in SIZES)[self.size]
        self.cards = []
        for k, (pid, side, text) in enumerate(cards):
            b = QPushButton("")
            b.setObjectName("MemCard")
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.setFixedHeight(104)
            b.setAttribute(Qt.WA_LayoutUsesWidgetRect)   # macOS: keine versteckten Button-Ränder im Raster
            b.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            b.setProperty("side", side)
            b.pair, b.side, b.word = pid, side, text
            b.clicked.connect(lambda _=False, b=b: self._flip(b))
            self.grid.addWidget(b, k // cols, k % cols)
            self.cards.append(b)
            self._face(b, "down")
        self.open, self.moves, self.found, self.secs, self.busy = [], 0, 0, 0, False
        self.stack_setup.hide()
        self.stack_game.show()
        self._status()
        self.timer.start(1000)

    def _face(self, b, state):
        b.state = state
        flag = "🇪🇸" if b.side == "es" else "🇩🇪"
        b.setText("¿ ?" if state == "down" else f"{flag}\n{b.word}".replace("&", "&&"))
        b.setProperty("state", state)
        repolish(b)

    def _flip(self, b):
        if self.busy or b.state != "down":
            return
        self._face(b, "up")
        if b.side == "es":
            vm.speak(b.word)
        self.open.append(b)
        if len(self.open) < 2:
            return
        self.moves += 1
        a, c = self.open
        self.open = []
        from .. import sounds
        if a.pair == c.pair:
            sounds.play(self.app, "ok")
            self._face(a, "matched")
            self._face(c, "matched")
            self.found += 1
            if self.found == self.size:
                self._finish()
        else:
            self.busy = True
            QTimer.singleShot(950, lambda: self._close(a, c))
        self._status()

    def _close(self, a, c):
        self._face(a, "down")
        self._face(c, "down")
        self.busy = False

    def _tick(self):
        self.secs += 1
        self._status()

    def _status(self):
        self.status.setText(f"Paare {self.found}/{self.size}   ·   Züge {self.moves}   ·   "
                            f"⏱ {self.secs // 60}:{self.secs % 60:02d}")

    def _finish(self):
        self.timer.stop()
        pr = self.app.progress
        rec = pr.data.setdefault("memory", {}).setdefault(f"{self.size}:{self.theme}",
                                                         {"best": None, "time": None, "plays": 0})
        record = rec["best"] is None or self.moves < rec["best"]
        rec["plays"] += 1
        if record:
            rec["best"], rec["time"] = self.moves, self.secs
        xp = 2 * self.size + (5 if record else 0)
        pr.add_xp(xp)
        self.app.refresh_sidebar()
        card = Card(padding=22, spacing=8)
        perfect = self.moves == self.size
        if perfect:
            from ..achievements import set_flag
            set_flag(pr, "memory_perfect")
        card.lay.addWidget(label("¡Perfecto! Kein einziger Fehlgriff 🤯" if perfect else
                                 ("🏆 ¡Nuevo récord!" if record else "¡Hecho! 🎉"), "H2"))
        card.lay.addWidget(label(f"{self.moves} Züge in {self.secs // 60}:{self.secs % 60:02d} · +{xp} XP"
                                 + ("" if record else f" · Rekord: {rec['best']} Züge"), "Muted"))
        pairs = QGridLayout()
        pairs.setHorizontalSpacing(24)
        for i, p in enumerate(self.pairs):
            pairs.addWidget(label(f"<b>{p['es']}</b> = {p['de']}", rich=True), i // 2, i % 2)
        card.lay.addLayout(pairs)
        row = QHBoxLayout()
        row.addWidget(button("Nochmal  →", "Primary", self.start))
        row.addWidget(button("Andere Einstellungen", "Secondary", self._to_setup))
        row.addWidget(button("Zu den Spielen", "Secondary", lambda: self.app.go("games")))
        row.addStretch()
        card.lay.addLayout(row)
        self.after.addWidget(card)
        self.app.check_achievements()

    def hideEvent(self, e):
        self.timer.stop()
        super().hideEvent(e)
