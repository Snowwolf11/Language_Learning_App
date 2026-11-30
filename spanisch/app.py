"""Hauptfenster mit Seitenleiste und Navigation."""

import os
import random
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon, QPixmap, QPainter, QColor
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget, QButtonGroup,
    QFrame,
)

from . import content, daily
from .progress import Progress
from .profiles import ProfileStore
from .profile_pages import ProfilesView, ProfileEditor
from .listening import ListeningView
from .stats import StatsView
from .grammar_ref import GrammarReference
from .games.extra_pages import PalabraView, MemoryView
from .updates import UpdateChecker
from .version import VERSION, RELEASES_URL
from .theme import QSS, C
from .views import DashboardView, LessonsView, LessonView, QuizView, ResultView, TrainingView
from .games.pages import GamesView, GameHost
from .vocab.pages import (VocabHome, VocabLevelView, VocabLessonView, FlashcardView, VocabTestView,
                          ReviewView, ReviewSummary, DictionaryView)
from .widgets import label, button

QUIZ_LEN = 12
# Seiten ohne eigenen Menüpunkt → welcher Menüpunkt soll markiert sein?
NAV_OF = {"palabra": "games", "memory": "games", "game": "games", "listening": "training"}


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.profiles = ProfileStore()
        cur = self.profiles.current
        self.progress = Progress(self.profiles.path(cur)) if cur else None
        self.setWindowTitle("¡Hola! – Spanische Grammatik")
        self.resize(1220, 820)
        self.setMinimumSize(1020, 700)

        root = QWidget()
        lay = QHBoxLayout(root)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        self.sidebar = self._sidebar()
        lay.addWidget(self.sidebar)

        self.stack = QStackedWidget()
        self.pages = {
            "home": DashboardView(self),
            "lessons": LessonsView(self),
            "lesson": LessonView(self),
            "quiz": QuizView(self),
            "result": ResultView(self),
            "training": TrainingView(self),
            "games": GamesView(self),
            "game": GameHost(self),
            "vocab": VocabHome(self),
            "vocab_level": VocabLevelView(self),
            "vocab_lesson": VocabLessonView(self),
            "flashcards": FlashcardView(self),
            "vocab_test": VocabTestView(self),
            "vocab_review": ReviewView(self),
            "review_summary": ReviewSummary(self),
            "dictionary": DictionaryView(self),
            "listening": ListeningView(self),
            "stats": StatsView(self),
            "grammar": GrammarReference(self),
            "palabra": PalabraView(self),
            "memory": MemoryView(self),
            "profiles": ProfilesView(self),
            "profile_edit": ProfileEditor(self),
        }
        for p in self.pages.values():
            self.stack.addWidget(p)
        lay.addWidget(self.stack, 1)
        self.setCentralWidget(root)
        from PySide6.QtGui import QKeySequence, QShortcut
        QShortcut(QKeySequence.Find, self, activated=self.open_reference)   # ⌘F / Strg+F
        self.updater = UpdateChecker(self)
        self.updater.found.connect(self._update_found)
        self.updater.start()
        if self.profiles.needs_name:
            # Erster Start (kein Profil) oder alter Fortschritt ohne Namen
            self._open_editor("migrate" if self.profiles.active else "welcome", self.profiles.current)
        else:
            self.go("home")

    def closeEvent(self, event):
        # Auch Antworten aus einer nicht beendeten Übung sichern
        if self.progress:
            self.progress.save()
        super().closeEvent(event)

    # ---- Profile ---------------------------------------------------------
    def switch_profile(self, pid, go="home"):
        """Wechselt das aktive Profil (speichert vorher das alte)."""
        if self.progress and self.profiles.get(self.profiles.current):
            self.progress.save()
        self.profiles.set_current(pid)
        self.progress = Progress(self.profiles.path(pid))
        self.sidebar.show()
        self.go(go)

    def new_profile(self):
        self._open_editor("new")

    def edit_profile(self, pid):
        self._open_editor("edit", pid)

    def delete_profile(self, pid):
        was_active = pid == self.profiles.current
        if was_active:
            self.progress = None      # nicht mehr speichern – die Datei wird gelöscht
        self.profiles.delete(pid)
        if not self.profiles.profiles:
            self.progress = None
            self._open_editor("welcome")
        elif was_active:
            self.switch_profile(self.profiles.current, go="profiles")
        else:
            self.go("profiles")

    def _open_editor(self, mode, pid=None):
        # Ohne Profil gibt es nichts zu navigieren → Seitenleiste ausblenden
        self.sidebar.setVisible(mode in ("new", "edit"))
        self.pages["profile_edit"].open(mode, pid)
        self.stack.setCurrentWidget(self.pages["profile_edit"])
        self._set_nav(None)

    # ---- Seitenleiste ----------------------------------------------------
    def _sidebar(self):
        side = QFrame()
        side.setObjectName("Sidebar")
        side.setFixedWidth(236)
        v = QVBoxLayout(side)
        v.setContentsMargins(18, 30, 18, 22)
        v.setSpacing(6)
        v.addWidget(label("¡Hola!", "Logo"))
        v.addWidget(label("Spanische Grammatik\nfür Deutschsprachige", "LogoSub"))
        v.addSpacing(26)

        self.nav = {}
        group = QButtonGroup(self)
        group.setExclusive(True)
        self.nav_group = group
        for key, text in [("home", "🏠   Start"), ("lessons", "📚   Lektionen"), ("grammar", "🔎   Nachschlagen"),
                          ("vocab", "📖   Wortschatz"),
                          ("training", "🎯   Training"),
                          ("games", "🎮   Spiele"), ("stats", "📊   Statistik")]:
            b = button(text, "NavButton", lambda _=False, k=key: self.go(k))
            b.setCheckable(True)
            group.addButton(b)
            self.nav[key] = b
            v.addWidget(b)
        v.addStretch()

        self.update_btn = button("✨  Update verfügbar", "SideUpdate", self._open_update)
        self.update_btn.hide()
        v.addWidget(self.update_btn)
        v.addSpacing(4)
        self.side_profile = button("", "SideProfile", lambda: self.go("profiles"))
        self.side_profile.setToolTip("Profil wechseln, anlegen oder bearbeiten")
        v.addWidget(self.side_profile)
        v.addSpacing(8)

        stat = QFrame()
        stat.setObjectName("SideStat")
        s = QHBoxLayout(stat)
        s.setContentsMargins(14, 12, 14, 12)
        s.setSpacing(10)
        self.side_streak = label("", "SideStatValue")
        self.side_xp = label("", "SideStatValue")
        for val, cap in [(self.side_streak, "Serie"), (self.side_xp, "XP")]:
            box = QVBoxLayout()
            box.setSpacing(0)
            box.addWidget(val)
            box.addWidget(label(cap, "SideStatLabel"))
            s.addLayout(box)
        v.addWidget(stat)
        v.addSpacing(6)
        ver = label(f"Version {VERSION}", "LogoSub")
        v.addWidget(ver)
        return side

    # ---- Update-Hinweis --------------------------------------------------
    def _update_found(self, version, url):
        self.update_url = url or RELEASES_URL
        self.update_btn.setText(f"✨  Neue Version {version}")
        self.update_btn.setToolTip("Eine neue Version ist da – klicken, um die Download-Seite zu öffnen. "
                                   "Dein Fortschritt bleibt beim Update erhalten.")
        self.update_btn.show()

    def _open_update(self):
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        QDesktopServices.openUrl(QUrl(getattr(self, "update_url", RELEASES_URL)))

    def refresh_sidebar(self):
        if not self.progress:
            return
        p = self.profiles.active
        name = (p["name"] if p else "") or "Profil"
        self.side_profile.setText(f"{p['avatar'] if p else '🙂'}   {name.replace('&', '&&')}")
        self.side_streak.setText(f"🔥 {self.progress.streak}")
        self.side_xp.setText(f"⭐️ {self.progress.xp}")

    def _set_nav(self, key):
        b = self.nav.get(key)
        if b:
            b.setChecked(True)
        else:                       # Seite ohne Menüpunkt (z. B. Profile): nichts markieren
            self.nav_group.setExclusive(False)
            for nb in self.nav.values():
                nb.setChecked(False)
            self.nav_group.setExclusive(True)
        if hasattr(self, "side_profile"):
            self.side_profile.setProperty("current", "true" if key == "profiles" else "false")
            self.side_profile.style().unpolish(self.side_profile)
            self.side_profile.style().polish(self.side_profile)

    # ---- Navigation ------------------------------------------------------
    def go(self, name):
        page = self.pages[name]
        page.refresh() if hasattr(page, "refresh") else None
        self.stack.setCurrentWidget(page)
        self._set_nav(NAV_OF.get(name, name))
        self.refresh_sidebar()

    def open_reference(self):
        if not self.progress or self.sidebar.isHidden():
            return                          # noch kein Profil (Willkommensseite)
        self.go("grammar")
        self.pages["grammar"].focus_search()

    def open_extra_game(self, key):
        self.go(key)

    def open_listening(self, daily_n=None):
        """Hörtraining öffnen; aus dem Tagesplan direkt mit passender Stufe starten."""
        self.go("listening")
        if daily_n:
            learned = len(self.progress.data.get("vocab", {}))
            level = "easy" if learned < 250 else ("mid" if learned < 700 else "all")
            self.pages["listening"].start(n=daily_n, level=level, mode="mix")

    def open_lesson(self, topic_id):
        self.pages["lesson"].show_topic(topic_id)
        self.stack.setCurrentWidget(self.pages["lesson"])
        self._set_nav("lessons")

    def _start_quiz(self, exercises, mode, topic_id=None, title="", nav="lessons"):
        if not exercises:
            return
        q = self.pages["quiz"]
        q.start(exercises, mode, topic_id, title)
        self.stack.setCurrentWidget(q)
        self._set_nav(nav)
        q.setFocus()

    def start_topic_quiz(self, topic_id):
        """Eine Runde mit QUIZ_LEN Aufgaben: zuerst eigene Fehler, dann zufällige neue."""
        pool = content.TOPIC_BY_ID[topic_id]["exercises"]
        mistakes = set(self.progress.mistakes)
        wrong = [e for e in pool if e["id"] in mistakes]
        rest = [e for e in pool if e["id"] not in mistakes]
        random.shuffle(wrong)
        random.shuffle(rest)
        ex = wrong[:QUIZ_LEN // 2]
        ex += rest[:QUIZ_LEN - len(ex)]
        random.shuffle(ex)
        self._start_quiz(ex, "topic", topic_id)

    def start_review(self):
        ids = self.progress.mistakes
        random.shuffle(ids)
        ex = [content.EXERCISE_BY_ID[i] for i in ids[:QUIZ_LEN]]
        self._start_quiz(ex, "review", title="Fehlertraining", nav="training")

    def start_mixed(self, level):
        topics = content.TOPICS if level is None else content.topics_for_level(level)
        pool = [e for t in topics for e in t["exercises"]]
        ex = random.sample(pool, min(QUIZ_LEN, len(pool)))
        self._start_quiz(ex, "mixed", title=f"Gemischt {level or 'A1–B2'}", nav="training")

    def start_refresh(self, topic_ids):
        """Auffrisch-Runde: je Lektion einige Aufgaben, eigene Fehler bevorzugt."""
        mistakes = set(self.progress.mistakes)
        ex = []
        for tid in topic_ids:
            pool = content.TOPIC_BY_ID[tid]["exercises"]
            wrong = [e for e in pool if e["id"] in mistakes]
            rest = [e for e in pool if e["id"] not in mistakes]
            random.shuffle(wrong)
            random.shuffle(rest)
            ex += (wrong[:2] + rest)[:daily.REFRESH_PER_TOPIC]
        random.shuffle(ex)
        self._start_quiz(ex, "refresh", title="Auffrischen", nav="home")

    # ---- Tagesplan -------------------------------------------------------
    def ensure_daily(self):
        if self.progress.daily() is None:
            from .vocab import model as vm
            self.progress.set_daily(daily.build_plan(self.progress, can_listen=vm.can_speak()))
        daily.sync(self.progress)
        return self.progress.daily()

    def daily_pending(self):
        d = self.progress.daily() if self.progress else None
        return bool(d) and not d["bonus"]

    def _daily_done(self, key, arg=None):
        if self.progress.mark_daily(key, arg):
            self.daily_celebrate = True

    def pop_celebration(self):
        c = getattr(self, "daily_celebrate", False)
        self.daily_celebrate = False
        return c

    def continue_daily(self):
        """Startet den nächsten offenen Schritt des Tagesplans (oder zeigt die Startseite)."""
        d = self.ensure_daily()
        step = next((s for s in d["steps"] if s["key"] not in d["done"]), None)
        if step is None:
            self.go("home")
            return
        self.start_daily_step(step)

    def start_daily_step(self, step):
        k, arg = step["key"], step.get("arg")
        if k == "vocab":
            self.start_vocab_review()
        elif k == "mistakes":
            self.start_review()
        elif k == "refresh":
            due = [t for t in arg if t in self.progress.topics_due()] or arg
            self.start_refresh(due)
        elif k == "new":
            self.open_lesson(arg)
        elif k == "vocab_lesson":
            self.open_vocab_lesson(arg)
        elif k == "listen":
            self.open_listening(daily_n=step.get("n"))

    def show_results(self, results, percent, xp, mode, topic_id):
        if mode == "review":
            self._daily_done("mistakes")
        elif mode == "refresh":
            by_topic = {}
            for ex, r, _ in results:
                by_topic.setdefault(ex["topic"], []).append(r != "wrong")
            for tid, oks in by_topic.items():
                self.progress.review_topic(tid, round(100 * sum(oks) / len(oks)))
            self.progress.save()
            self._daily_done("refresh")
        elif mode == "topic":
            self._daily_done("new", topic_id)
        self.pages["result"].show_results(results, percent, xp, mode, topic_id)
        self.stack.setCurrentWidget(self.pages["result"])
        self.refresh_sidebar()

    # ---- Wortschatz -------------------------------------------------------
    def _show_page(self, name, nav="vocab"):
        self.stack.setCurrentWidget(self.pages[name])
        self._set_nav(nav)
        self.refresh_sidebar()

    def open_vocab_level(self, level):
        self.pages["vocab_level"].show_level(level)
        self._show_page("vocab_level")

    def open_vocab_lesson(self, lesson_id):
        self.pages["vocab_lesson"].show_lesson(lesson_id)
        self._show_page("vocab_lesson")

    def start_flashcards(self, lesson_id):
        self._show_page("flashcards")
        self.pages["flashcards"].start(lesson_id)

    def start_vocab_test(self, lesson_id):
        self._show_page("vocab_test")
        self.pages["vocab_test"].start(lesson_id)

    def start_vocab_review(self):
        self._show_page("vocab_review")
        self.pages["vocab_review"].start()

    def show_review_summary(self, done, known, xp):
        self._daily_done("vocab")
        self.pages["review_summary"].show_summary(done, known, xp)
        self._show_page("review_summary")

    def open_dictionary(self, favorites=False, word=None):
        self._show_page("dictionary")
        self.pages["dictionary"].open(favorites, word)

    def open_game(self, key):
        host = self.pages["game"]
        self.stack.setCurrentWidget(host)
        host.open(key)
        self._set_nav("games")

    def go_back_from_quiz(self, mode, topic_id):
        if mode == "topic" and topic_id:
            self.open_lesson(topic_id)
        elif mode == "refresh":
            self.go("home")
        else:
            self.go("training")


def _app_icon():
    pm = QPixmap(256, 256)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setBrush(QColor(C["accent"]))
    p.setPen(Qt.NoPen)
    p.drawRoundedRect(8, 8, 240, 240, 56, 56)
    p.setBrush(QColor(C["saffron"]))
    p.drawRoundedRect(8, 92, 240, 72, 0, 0)
    f = QFont()
    f.setPixelSize(120)
    f.setBold(True)
    p.setFont(f)
    p.setPen(QColor("white"))
    p.drawText(pm.rect(), Qt.AlignCenter, "¡H!")
    p.end()
    return QIcon(pm)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Spanische Grammatik")
    app.setWindowIcon(_app_icon())
    font = app.font()          # Systemschrift (macOS: San Francisco)
    font.setPixelSize(14)
    app.setFont(font)
    app.setStyleSheet(QSS)
    w = MainWindow()
    w.show()
    if os.environ.get("LLA_SELFTEST"):
        # Für Build-Tests: App startet, meldet die geladenen Inhalte und beendet sich wieder.
        from PySide6.QtCore import QTimer
        from .games.palabra_words import ANSWERS
        from .vocab import model as vm

        def _report():
            msg = (f"SELFTEST OK – {len(content.TOPICS)} Lektionen, {len(content.EXERCISE_BY_ID)} Übungen, "
                   f"{len(vm.ENTRIES)} Wörter, {len(ANSWERS)} Palabra-Wörter")
            target = os.environ["LLA_SELFTEST"]
            if target.endswith(".txt"):            # Windows-Programme ohne Konsole: Ergebnis in eine Datei
                with open(target, "w", encoding="utf-8") as f:
                    f.write(msg)
            else:
                print(msg, flush=True)
            app.quit()
        QTimer.singleShot(1500, _report)
    sys.exit(app.exec())
