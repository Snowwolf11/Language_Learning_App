"""Seiten für Profile: Übersicht („Wer lernt gerade?“) und Anlegen/Bearbeiten."""

import datetime as dt

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup, QGridLayout, QHBoxLayout, QLineEdit, QMessageBox, QPushButton, QSizePolicy,
)

CARD_HEIGHT = 244

from . import content
from .profiles import AVATARS, MAX_NAME
from .views import Page
from .widgets import Card, ClickableCard, clear_layout, label, button


def _last_active(day):
    if not day:
        return "noch nicht gelernt"
    d = (dt.date.today() - dt.date.fromisoformat(day)).days
    if d <= 0:
        return "heute gelernt"
    if d == 1:
        return "gestern gelernt"
    return f"vor {d} Tagen gelernt"


def _fmt(n):
    return f"{n:,}".replace(",", ".")


# --------------------------------------------------------------------------
# Übersicht
# --------------------------------------------------------------------------

class ProfilesView(Page):
    COLS = 3

    def refresh(self):
        clear_layout(self.body)
        store = self.app.profiles
        head = QHBoxLayout()
        head.addWidget(label("Wer lernt gerade?", "H1"))
        head.addStretch()
        head.addWidget(button("⬆  Profil importieren", "Secondary", self._import), 0, Qt.AlignBottom)
        self.body.addLayout(head)
        self.body.addWidget(label("Jedes Profil hat seinen eigenen Fortschritt, eigene Rekorde und eigene "
                                  "Wörter. Klick auf ein Profil, um zu wechseln.", "Muted", wrap=True))
        grid = QGridLayout()
        grid.setSpacing(16)
        cards = [self._card(p) for p in store.profiles] + [self._new_card()]
        for i, c in enumerate(cards):
            grid.addWidget(c, i // self.COLS, i % self.COLS)
        for col in range(self.COLS):
            grid.setColumnStretch(col, 1)
            grid.setColumnMinimumWidth(col, 260)
        self.body.addLayout(grid)
        self.body.addStretch()

    def _card(self, p):
        store = self.app.profiles
        active = p["id"] == store.current
        s = store.summary(p["id"]) if not active else None
        if active:                      # aktives Profil: Live-Daten statt Datei
            pr = self.app.progress
            days = sorted(pr.data.get("history", {}))
            s = {"xp": pr.xp, "streak": pr.streak, "mastered": pr.mastered_count(),
                 "words": pr.vocab_learned(), "last": days[-1] if days else None}

        card = ClickableCard()
        card.setObjectName("ProfileCard")
        card.setProperty("active", "true" if active else "false")
        card.setFixedHeight(CARD_HEIGHT)
        card.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)    # gleich breite Spalten
        if not active:
            card.setToolTip(f"Zu „{p['name']}“ wechseln")
        card.clicked.connect(lambda pid=p["id"]: self.app.switch_profile(pid))
        top = QHBoxLayout()
        av = label(p["avatar"], "AvatarBig")
        av.setMinimumHeight(60)
        top.addWidget(av)
        top.addStretch()
        if active:
            chip = label("✓ Aktiv", "ActiveChip")
            top.addWidget(chip, 0, Qt.AlignTop)
        card.lay.addLayout(top)
        card.lay.addWidget(label(p["name"] or "Ohne Namen", "H2"))
        card.lay.addWidget(label(f"⭐️ {_fmt(s['xp'])} XP   ·   🔥 {s['streak']}   ·   "
                                 f"🏆 {s['mastered']}/{len(content.TOPICS)}   ·   📖 {_fmt(s['words'])}", "Small"))
        card.lay.addWidget(label(_last_active(s["last"]), "Small"))
        card.lay.addStretch()
        row = QHBoxLayout()
        row.setSpacing(4)
        row.addStretch()
        row.addWidget(button("✏️ Bearbeiten", "Ghost", lambda _=False, pid=p["id"]: self.app.edit_profile(pid)))
        exp = button("⬇ Export", "Ghost", lambda _=False, pid=p["id"]: self._export(pid))
        exp.setToolTip("Profil mit Fortschritt als Datei speichern – z. B. als Sicherung oder für einen neuen Computer")
        row.addWidget(exp)
        row.addWidget(button("🗑 Löschen", "GhostDanger", lambda _=False, pid=p["id"]: self._delete(pid)))
        card.lay.addLayout(row)
        return card

    def _new_card(self):
        card = ClickableCard()
        card.setObjectName("NewProfileCard")
        card.setFixedHeight(CARD_HEIGHT)
        card.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        card.clicked.connect(self.app.new_profile)
        card.lay.addStretch()
        plus = label("＋", "NewProfilePlus")
        plus.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(plus)
        cap = label("Neues Profil", "H3")
        cap.setAlignment(Qt.AlignCenter)
        card.lay.addWidget(cap)
        card.lay.addStretch()
        return card

    def _export(self, pid):
        from pathlib import Path
        from PySide6.QtWidgets import QFileDialog
        p = self.app.profiles.get(pid)
        default = str(Path.home() / f"{p['name'] or 'Profil'} – Spanisch-Fortschritt.json")
        dest, _ = QFileDialog.getSaveFileName(self, "Profil exportieren", default, "Profil-Datei (*.json)")
        if not dest:
            return
        active = self.app.progress if pid == self.app.profiles.current else None
        self.app.profiles.export(pid, dest, progress=active)
        QMessageBox.information(self, "Exportiert",
                                f"Das Profil „{p['name']}“ wurde gespeichert:\n{dest}\n\n"
                                "Auf einem anderen Computer: Profile → „Profil importieren“.")

    def _import(self):
        from pathlib import Path
        from PySide6.QtWidgets import QFileDialog
        src, _ = QFileDialog.getOpenFileName(self, "Profil importieren", str(Path.home()), "Profil-Datei (*.json)")
        if not src:
            return
        try:
            pid, name = self.app.profiles.import_file(src)
        except ValueError as e:
            QMessageBox.warning(self, "Import nicht möglich", str(e))
            return
        self.app.switch_profile(pid, go="profiles")
        QMessageBox.information(self, "Importiert", f"Das Profil „{name}“ wurde übernommen und ist jetzt aktiv.")

    def _delete(self, pid):
        store = self.app.profiles
        p = store.get(pid)
        name = p["name"] or "dieses Profil"
        r = QMessageBox.question(
            self, "Profil löschen?",
            f"Soll das Profil „{name}“ mit dem gesamten Fortschritt gelöscht werden?\n\n"
            "Das kann nicht rückgängig gemacht werden.")
        if r == QMessageBox.Yes:
            self.app.delete_profile(pid)


# --------------------------------------------------------------------------
# Anlegen / Bearbeiten
# --------------------------------------------------------------------------

class ProfileEditor(Page):
    """mode: 'welcome' (erstes Profil), 'migrate' (alter Fortschritt, Name fehlt), 'new', 'edit'."""

    def __init__(self, app):
        super().__init__(app)
        self.mode, self.pid = "new", None
        self.body.addStretch(1)
        row = QHBoxLayout()
        row.addStretch()
        card = Card(padding=36)
        card.setFixedWidth(600)
        row.addWidget(card)
        row.addStretch()
        self.body.addLayout(row)
        self.body.addStretch(2)

        lay = card.lay
        lay.setSpacing(10)
        self.preview = label(AVATARS[0], "AvatarHuge")
        self.preview.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.preview)
        self.title = label("", "H1")
        self.title.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.title)
        self.subtitle = label("", "Muted", wrap=True)
        self.subtitle.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.subtitle)
        lay.addSpacing(8)

        lay.addWidget(label("Dein Name", "H3"))
        self.name = QLineEdit()
        self.name.setObjectName("NameInput")
        self.name.setMaxLength(MAX_NAME)
        self.name.setPlaceholderText("z. B. Lena")
        self.name.returnPressed.connect(self._submit)
        self.name.textChanged.connect(lambda _: self.error.hide())
        lay.addWidget(self.name)
        self.error = label("", "FieldError")
        self.error.hide()
        lay.addWidget(self.error)

        lay.addSpacing(6)
        lay.addWidget(label("Wähle ein Bild", "H3"))
        grid = QGridLayout()
        grid.setSpacing(8)
        self.avatars = QButtonGroup(self)
        self.avatars.setExclusive(True)
        for i, a in enumerate(AVATARS):
            b = QPushButton(a)
            b.setObjectName("Avatar")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.clicked.connect(lambda _=False, a=a: self.preview.setText(a))
            self.avatars.addButton(b)
            grid.addWidget(b, i // 8, i % 8)
        lay.addLayout(grid)

        lay.addSpacing(14)
        btns = QHBoxLayout()
        self.cancel = button("Abbrechen", "Secondary", self._cancel)
        btns.addWidget(self.cancel)
        btns.addStretch()
        self.ok = button("", "Primary", self._submit)
        self.ok.setMinimumWidth(200)
        btns.addWidget(self.ok)
        lay.addLayout(btns)

    def open(self, mode, pid=None):
        self.mode, self.pid = mode, pid
        store = self.app.profiles
        p = store.get(pid) if pid else None
        texts = {
            "welcome": ("¡Bienvenido! 👋", "Schön, dass du da bist. Wie heißt du? Mit deinem Profil speichert die "
                        "App deinen eigenen Fortschritt.", "Los geht's  →"),
            "migrate": ("¡Hola! Wie heißt du?", "Die App hat jetzt Profile. Dein bisheriger Fortschritt bleibt "
                        "erhalten – gib ihm nur noch deinen Namen.", "Weiter  →"),
            "new": ("Neues Profil", "Das neue Profil startet bei null – mit eigenem Fortschritt, eigenen "
                    "Rekorden und eigenen Wörtern.", "Profil anlegen"),
            "edit": ("Profil bearbeiten", "Name und Bild kannst du jederzeit ändern – der Fortschritt bleibt.",
                     "Speichern"),
        }
        title, sub, ok = texts[mode]
        self.title.setText(title)
        self.subtitle.setText(sub)
        self.ok.setText(ok)
        self.cancel.setVisible(mode in ("new", "edit"))
        self.name.setText(p["name"] if p else "")
        used = {q["avatar"] for q in store.profiles if q is not p}
        avatar = p["avatar"] if p else next((a for a in AVATARS if a not in used), AVATARS[0])
        for b in self.avatars.buttons():
            b.setChecked(b.text() == avatar)
        self.preview.setText(avatar)
        self.error.hide()
        self.name.setFocus()

    def showEvent(self, e):
        super().showEvent(e)
        self.name.setFocus()

    def _submit(self):
        store = self.app.profiles
        name = self.name.text().strip()
        msg = store.validate(name, except_id=self.pid if self.mode in ("edit", "migrate") else None)
        if msg:
            self.error.setText(msg)
            self.error.show()
            self.name.setFocus()
            return
        checked = self.avatars.checkedButton()
        avatar = checked.text() if checked else AVATARS[0]
        if self.mode in ("edit", "migrate"):
            store.update(self.pid, name, avatar)
            if self.mode == "migrate" or self.pid == store.current:
                self.app.switch_profile(self.pid, go="home" if self.mode == "migrate" else "profiles")
            else:
                self.app.go("profiles")
        else:
            pid = store.create(name, avatar)
            self.app.after_new_profile(pid)

    def _cancel(self):
        self.app.go("profiles")

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape and self.cancel.isVisible():
            self._cancel()
        else:
            super().keyPressEvent(e)
