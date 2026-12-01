"""Kurze Einführung beim ersten Start (jederzeit überspringbar, in den Einstellungen wiederholbar)."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QWidget

from .widgets import label, button

SLIDES = [
    ("👋", "¡Bienvenido!", "Schön, dass du da bist! Diese kurze Tour zeigt dir in einer Minute, wie die App "
     "funktioniert. Du kannst sie jederzeit überspringen.", None),
    ("☀️", "Heute lernen", "Auf der <b>Startseite</b> wartet jeden Tag ein kurzer Lernplan: Vokabeln wiederholen, "
     "eine neue Lektion, ein bisschen Hören. Klick einfach auf <b>„Tagesplan starten“</b> – die App sagt dir, "
     "was als Nächstes dran ist.", "home"),
    ("📚", "Lektionen & Nachschlagen", "In den <b>Lektionen</b> wird die Grammatik auf Deutsch erklärt, danach übst "
     "du sie. Unter <b>Nachschlagen</b> findest du jede Regel schnell wieder – mit Suche.", "lessons"),
    ("💬", "Wörter, Alltag & Lesen", "Im <b>Wortschatz</b> lernst du Wörter mit Karteikarten, die genau dann wiederkommen, "
     "wenn du sie fast vergessen hast. <b>Alltag</b> bringt dir Sätze für echte Situationen bei, und "
     "<b>Lesen</b> hat kleine Geschichten, bei denen du jedes Wort anklicken kannst.", "situations"),
    ("🎮", "Spiele & Statistik", "Lust auf etwas Spielerisches? Unter <b>Spiele</b> gibt es jeden Tag ein neues "
     "Worträtsel (<i>Palabra del día</i>), Memory und schnelle Rekordspiele. Unter <b>Statistik</b> siehst du "
     "deine Fortschritte und Erfolge.", "games"),
    ("⚙️", "Einstellungen & Profil", "Unten links findest du dein <b>Profil</b> und die <b>Einstellungen</b> – "
     "dort kannst du z. B. die Schrift größer machen oder die Stimme langsamer stellen. ¡Vamos!", "settings"),
]


class TourOverlay(QWidget):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.setObjectName("TourOverlay")
        self.setAttribute(Qt.WA_StyledBackground, True)
        lay = QVBoxLayout(self)
        lay.addStretch()
        row = QHBoxLayout()
        row.addStretch()
        self.card = QFrame()
        self.card.setObjectName("TourCard")
        self.card.setFixedWidth(520)
        cl = QVBoxLayout(self.card)
        cl.setContentsMargins(32, 28, 32, 24)
        cl.setSpacing(10)
        self.icon = label("", "AvatarHuge")
        self.icon.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.icon)
        self.title = label("", "H1")
        self.title.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.title)
        self.text = label("", "TourText", wrap=True, rich=True)
        self.text.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.text)
        self.dots = label("", "Small")
        self.dots.setAlignment(Qt.AlignCenter)
        cl.addWidget(self.dots)
        btns = QHBoxLayout()
        self.skip = button("Überspringen", "Ghost", self.finish)
        btns.addWidget(self.skip)
        btns.addStretch()
        self.back = button("Zurück", "Secondary", lambda: self.show_slide(self.i - 1))
        btns.addWidget(self.back)
        self.next = button("Weiter  →", "Primary", lambda: self.show_slide(self.i + 1))
        btns.addWidget(self.next)
        cl.addLayout(btns)
        row.addWidget(self.card)
        row.addStretch()
        lay.addLayout(row)
        lay.addStretch()
        self.hide()

    def start(self):
        self.setGeometry(self.app.rect())
        self.raise_()
        self.show()
        self.show_slide(0)
        self.setFocus()

    def show_slide(self, i):
        if i >= len(SLIDES):
            self.finish()
            return
        self.i = max(0, i)
        icon, title, text, nav = SLIDES[self.i]
        self.icon.setText(icon)
        self.title.setText(title)
        self.text.setText(text)
        self.dots.setText("  ".join("●" if k == self.i else "○" for k in range(len(SLIDES))))
        self.back.setVisible(self.i > 0)
        self.next.setText("Los geht's!" if self.i == len(SLIDES) - 1 else "Weiter  →")
        self.app.highlight_nav(nav)

    def finish(self):
        self.hide()
        self.app.highlight_nav(None)
        if self.app.progress:
            self.app.progress.set_setting("tour_done", True)

    def resizeEvent(self, e):
        super().resizeEvent(e)

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Escape:
            self.finish()
        elif e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Right):
            self.show_slide(self.i + 1)
        elif e.key() == Qt.Key_Left:
            self.show_slide(self.i - 1)
        else:
            super().keyPressEvent(e)
