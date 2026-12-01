"""Einstellungen (gelten je Profil): Textgröße, Aussprache, Tagesplan, Wochenziel, Töne, Hilfe, Info."""

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QButtonGroup, QCheckBox, QHBoxLayout, QPushButton, QVBoxLayout

from . import storage
from .theme import TEXT_SCALES
from .version import VERSION
from .views import Page
from .vocab import model as vm
from .widgets import Card, label, button, clear_layout

SPEECH_RATES = [(130, "Langsam"), (165, "Normal"), (195, "Schnell")]
PLAN_SIZES = [("short", "Kurz", "ca. 10 Minuten"), ("normal", "Normal", "ca. 20 Minuten"),
              ("long", "Intensiv", "ca. 35 Minuten")]
WEEK_GOALS = [3, 4, 5, 6, 7]


class SettingsView(Page):
    def refresh(self):
        clear_layout(self.body)
        pr = self.app.progress
        prof = self.app.profiles.active
        self.body.addWidget(label("Einstellungen", "H1"))
        self.body.addWidget(label(f"Diese Einstellungen gelten für das Profil „{prof['name']}“." if prof else "",
                                  "Muted"))

        c = self._card("🔠  Darstellung", "Textgröße – ändert sich sofort.")
        self._chips(c, [(k, n) for k, n, _ in TEXT_SCALES], pr.setting("text_scale", "normal"),
                    lambda k: (pr.set_setting("text_scale", k), self.app.apply_text_scale(), self.refresh()))
        if vm.can_speak():
            c = self._card("🔊  Aussprache", "Wie schnell soll die Stimme sprechen?")
            row = self._chips(c, [(r, n) for r, n in SPEECH_RATES], pr.setting("speech_rate", 165),
                              lambda r: (pr.set_setting("speech_rate", r), self.app.apply_speech_rate(),
                                         vm.speak("Hola, ¿qué tal? Encantado de conocerte.")))
            row.addWidget(button("▶ Testen", "Ghost", lambda: vm.speak("Hola, ¿qué tal? Encantado de conocerte.")))
        c = self._card("☀️  Lernen", "Wie umfangreich soll der Tagesplan auf der Startseite sein? "
                                     "(gilt ab dem nächsten Tag)")
        self._chips(c, [(k, f"{n} · {d}") for k, n, d in PLAN_SIZES], pr.setting("plan_size", "normal"),
                    lambda k: pr.set_setting("plan_size", k))
        c.lay.addSpacing(6)
        c.lay.addWidget(label("Wochenziel: an wie vielen Tagen pro Woche möchtest du lernen?", "Muted"))
        self._chips(c, [(g, f"{g} Tage") for g in WEEK_GOALS], pr.setting("week_goal", 5),
                    lambda g: pr.set_setting("week_goal", g))
        c.lay.addSpacing(6)
        snd = QCheckBox("Töne bei richtigen und falschen Antworten")
        snd.setChecked(bool(pr.setting("sounds", True)))
        snd.toggled.connect(lambda on: (pr.set_setting("sounds", on),
                                        on and __import__("spanisch.sounds", fromlist=["x"]).play(self.app, "ok")))
        c.lay.addWidget(snd)

        c = self._card("🧭  Hilfe", "")
        row = QHBoxLayout()
        row.addWidget(button("Einführung noch einmal ansehen", "Secondary", self.app.start_tour))
        row.addWidget(button("Einstufungstest machen", "Secondary", lambda: self.app.open_placement()))
        row.addStretch()
        c.lay.addLayout(row)

        c = self._card("ℹ️  Über die App", "")
        c.lay.addWidget(label(f"Version {VERSION}", "H3"))
        c.lay.addWidget(label(f"Deine Daten liegen hier: {storage.user_data_dir()}", "Small", wrap=True))
        row = QHBoxLayout()
        row.addWidget(button("📁 Datenordner öffnen", "Ghost",
                             lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(storage.user_data_dir())))))
        row.addWidget(button("🔄 Nach Updates suchen", "Ghost", self.app.check_updates_now))
        row.addStretch()
        c.lay.addLayout(row)
        self.body.addStretch()

    def _card(self, title, sub):
        c = Card(padding=24, spacing=8)
        c.lay.addWidget(label(title, "H2"))
        if sub:
            c.lay.addWidget(label(sub, "Muted", wrap=True))
        self.body.addWidget(c)
        return c

    def _chips(self, card, items, current, on_pick):
        row = QHBoxLayout()
        row.setSpacing(8)
        group = QButtonGroup(self)
        for key, text in items:
            b = QPushButton(text)
            b.setObjectName("ChipBtn")
            b.setCheckable(True)
            b.setChecked(key == current)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.clicked.connect(lambda _=False, k=key: on_pick(k))
            group.addButton(b)
            row.addWidget(b)
        row.addStretch()
        card.lay.addLayout(row)
        return row
