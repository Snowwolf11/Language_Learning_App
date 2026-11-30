"""Lernfortschritt eines Profils (Format und Speicherort: siehe storage.py)."""

import json
import datetime as dt
from pathlib import Path

from . import content, storage

DATA_DIR = storage.user_data_dir()
DATA_FILE = DATA_DIR / "progress.json"      # Altformat (vor den Profilen) – wird zu Profil p1 migriert

MASTERED = 80        # ab so viel Prozent gilt ein Thema als gemeistert
XP_CORRECT = 10
XP_ALMOST = 5        # richtig, aber Akzent vergessen
XP_PERFECT_BONUS = 20


def _today():
    return dt.date.today().isoformat()


def _default():
    return {
        "topics": {},          # id -> {best, attempts, read, last}
        "xp": 0,
        "answered": 0,
        "correct": 0,
        "mistakes": [],        # Übungs-IDs
        "streak": {"count": 0, "last_day": None},
        "history": {},         # "YYYY-MM-DD" -> xp
        "games": {},           # "spiel:modus:kategorie" -> {best, plays, last}
        "vocab": {},           # spanisches Wort -> {box, due, right, wrong}
        "vocab_lessons": {},   # Lektions-ID -> bestes Ergebnis in %
        "favorites": [],       # spanische Wörter
        "game_items": {},      # "spiel|aufgabe" -> {"c": richtig gesamt, "w": falsch gesamt, "last": bool}
        "topic_stats": {},     # Lektion -> {"a": beantwortet, "c": richtig}
        "topic_reviews": {},   # Lektion -> {"stage": 0–4, "due": Datum} (Auffrischen gemeisterter Lektionen)
        "daily": {},           # Tagesplan: {"date", "steps": [{"key", "arg", "n"}], "done": [key], "bonus"}
        "goal_days": [],       # Tage, an denen der Tagesplan geschafft wurde
        "listening": {"heard": 0, "correct": 0, "ok": []},   # ok = richtig verstandene Sätze
        "palabra": {},         # Datum -> {"guesses": [...], "done", "won", "hint"}
        "memory": {},          # "größe:thema" -> {"best": Züge, "time": Sek., "plays": n}
    }


class Progress:
    def __init__(self, path=DATA_FILE):
        self.path = Path(path)
        self.load()

    # ---- Persistenz ------------------------------------------------------
    def load(self):
        """Lädt die Profildatei, bringt sie aufs aktuelle Format und wählt den Spanischkurs."""
        upgraded = False
        try:
            with open(self.path, encoding="utf-8") as f:
                raw = json.load(f)
            self.file = storage.upgrade(raw, self.path)
            upgraded = self.file is not raw
        except FileNotFoundError:
            self.file = storage.new_file()
        except ValueError:                      # beschädigte Datei: sichern, dann neu beginnen
            storage.backup(self.path, "beschaedigt")
            self.file = storage.new_file()
        self.file.setdefault("settings", {})
        courses = self.file.setdefault("courses", {})
        base = _default()
        base.update(courses.get(storage.COURSE) or {})   # neue Felder bekommen Standardwerte
        courses[storage.COURSE] = base
        self.data = base
        # Aufgaben, die es nicht mehr gibt, aus den Fehlern entfernen
        self.data["mistakes"] = [m for m in self.data["mistakes"] if m in content.EXERCISE_BY_ID]
        self._schedule_existing_reviews()
        if upgraded:
            self.save()

    def save(self):
        self.file["schema"] = max(self.file.get("schema", storage.SCHEMA), storage.SCHEMA)
        storage.write_json(self.path, self.file)

    def reset(self):
        """Setzt nur den Fortschritt dieses Kurses zurück; Einstellungen und andere Kurse bleiben."""
        self.data = _default()
        self.file["courses"][storage.COURSE] = self.data
        self.save()

    # ---- Einstellungen (gelten für das ganze Profil) --------------------
    def setting(self, key, default=None):
        return self.file.setdefault("settings", {}).get(key, default)

    def set_setting(self, key, value):
        self.file.setdefault("settings", {})[key] = value
        self.save()

    # ---- Themen ----------------------------------------------------------
    def topic(self, topic_id):
        return self.data["topics"].get(topic_id, {})

    def best(self, topic_id):
        return self.topic(topic_id).get("best")

    def is_mastered(self, topic_id):
        b = self.best(topic_id)
        return b is not None and b >= MASTERED

    def mark_read(self, topic_id):
        t = self.data["topics"].setdefault(topic_id, {})
        if not t.get("read"):
            t["read"] = True
            self.save()

    def status(self, topic_id):
        """'new' | 'read' | 'practiced' | 'mastered'"""
        t = self.topic(topic_id)
        if self.is_mastered(topic_id):
            return "mastered"
        if t.get("best") is not None:
            return "practiced"
        if t.get("read"):
            return "read"
        return "new"

    def mastered_count(self, level=None):
        topics = content.TOPICS if level is None else content.topics_for_level(level)
        return sum(1 for t in topics if self.is_mastered(t["id"]))

    def suggested_topic(self):
        for t in content.TOPICS:
            if not self.is_mastered(t["id"]):
                return t
        return None

    # ---- Antworten & Sitzungen ------------------------------------------
    def record_answer(self, ex_id, correct):
        ex = content.EXERCISE_BY_ID.get(ex_id)
        if ex:
            st = self.data.setdefault("topic_stats", {}).setdefault(ex["topic"], {"a": 0, "c": 0})
            st["a"] += 1
            st["c"] += 1 if correct else 0
        self.data["answered"] += 1
        mistakes = self.data["mistakes"]
        if correct:
            self.data["correct"] += 1
            if ex_id in mistakes:
                mistakes.remove(ex_id)
        elif ex_id not in mistakes:
            mistakes.append(ex_id)

    def finish_session(self, topic_id, percent, xp):
        if topic_id:
            t = self.data["topics"].setdefault(topic_id, {})
            t["attempts"] = t.get("attempts", 0) + 1
            t["best"] = max(t.get("best") or 0, percent)
            t["last"] = _today()
            t["read"] = True
            if percent >= MASTERED and topic_id not in self.data["topic_reviews"]:
                self._schedule_review(topic_id, 0)
        self.data["xp"] += xp
        today = _today()
        self.data["history"][today] = self.data["history"].get(today, 0) + xp
        self._bump_streak()
        self.save()

    def _bump_streak(self):
        s = self.data["streak"]
        today = dt.date.today()
        last = s.get("last_day")
        if last == today.isoformat():
            return
        if last == (today - dt.timedelta(days=1)).isoformat():
            s["count"] += 1
        else:
            s["count"] = 1
        s["last_day"] = today.isoformat()

    # ---- Auffrischen gemeisterter Lektionen (Spaced Repetition) ---------
    REVIEW_INTERVALS = [3, 7, 21, 60, 120]   # Tage je Stufe

    def _schedule_review(self, topic_id, stage, days=None):
        days = self.REVIEW_INTERVALS[stage] if days is None else days
        due = (dt.date.today() + dt.timedelta(days=days)).isoformat()
        self.data.setdefault("topic_reviews", {})[topic_id] = {"stage": stage, "due": due}

    def _schedule_existing_reviews(self):
        """Ältere, schon gemeisterte Lektionen bekommen gestaffelte Termine (nicht alle am selben Tag)."""
        rev = self.data.setdefault("topic_reviews", {})
        missing = [t["id"] for t in content.TOPICS if self.is_mastered(t["id"]) and t["id"] not in rev]
        for i, tid in enumerate(missing):
            self._schedule_review(tid, 0, days=1 + i % 7)

    def review_topic(self, topic_id, percent):
        """Ergebnis einer Auffrisch-Runde: gut → längere Pause, schlecht → bald wieder."""
        cur = self.data.setdefault("topic_reviews", {}).get(topic_id, {"stage": 0})
        if percent >= MASTERED:
            self._schedule_review(topic_id, min(cur["stage"] + 1, len(self.REVIEW_INTERVALS) - 1))
        else:
            self._schedule_review(topic_id, 0, days=1)

    def topics_due(self):
        today = _today()
        rev = self.data.setdefault("topic_reviews", {})
        due = [(r["due"], tid) for tid, r in rev.items() if r["due"] <= today and tid in content.TOPIC_BY_ID]
        return [tid for _, tid in sorted(due)]

    def topic_accuracy(self, topic_id):
        st = self.data.setdefault("topic_stats", {}).get(topic_id)
        return (round(100 * st["c"] / st["a"]), st["a"]) if st and st["a"] else (None, 0)

    # ---- Tagesplan -------------------------------------------------------
    DAILY_BONUS = 20

    def daily(self):
        d = self.data.setdefault("daily", {})
        return d if d.get("date") == _today() else None

    def set_daily(self, steps):
        self.data["daily"] = {"date": _today(), "steps": steps, "done": [], "bonus": False}
        self.save()

    def mark_daily(self, key, arg=None):
        """Einen Schritt des heutigen Plans abhaken. Gibt True zurück, wenn damit der Plan komplett ist."""
        d = self.daily()
        if not d:
            return False
        for s in d["steps"]:
            if s["key"] == key and (arg is None or s.get("arg") in (None, arg)) and key not in d["done"]:
                d["done"].append(key)
        if not d["bonus"] and all(s["key"] in d["done"] for s in d["steps"]):
            d["bonus"] = True
            days = self.data.setdefault("goal_days", [])
            if _today() not in days:
                days.append(_today())
            self.add_xp(self.DAILY_BONUS)
            return True
        self.save()
        return False

    # ---- Hörtraining -----------------------------------------------------
    def record_listening(self, sentence, correct):
        st = self.data.setdefault("listening", {"heard": 0, "correct": 0, "ok": []})
        st["heard"] += 1
        if correct:
            st["correct"] += 1
            if sentence not in st["ok"]:
                st["ok"].append(sentence)

    # ---- Spiele ----------------------------------------------------------
    def game_best(self, key):
        return self.data.setdefault("games", {}).get(key, {}).get("best", 0)

    def record_game(self, key, score, xp):
        """Speichert ein Spielergebnis. Gibt (neuer_rekord, alter_rekord) zurück."""
        g = self.data.setdefault("games", {}).setdefault(key, {"best": 0, "plays": 0})
        prev = g["best"]
        g["plays"] += 1
        g["last"] = _today()
        record = score > prev
        if record:
            g["best"] = score
        if score > 0:
            self.data["xp"] += xp
            today = _today()
            self.data["history"][today] = self.data["history"].get(today, 0) + xp
            self._bump_streak()
        self.save()
        return record, prev

    # ---- Spiele: Gedächtnis über Runden hinweg ----------------------------
    # Zuletzt falsch beantwortete Aufgaben kommen deutlich öfter, richtig beantwortete
    # seltener – je öfter richtig, desto seltener (aber nie ganz ausgeschlossen).
    GAME_WEIGHT_NEW = 1.0
    GAME_WEIGHT_WRONG = 6.0
    GAME_CORRECT_DECAY = 0.5
    GAME_WEIGHT_MIN = 0.05

    def game_item_record(self, game, item_key, correct):
        items = self.data.setdefault("game_items", {})
        st = items.setdefault(f"{game}|{item_key}", {"c": 0, "w": 0, "last": None})
        st["c" if correct else "w"] += 1
        st["last"] = bool(correct)

    def game_item_weight(self, game, item_key, wrong_weight=None):
        st = self.data.setdefault("game_items", {}).get(f"{game}|{item_key}")
        if not st or st["last"] is None:
            return self.GAME_WEIGHT_NEW
        if not st["last"]:
            return wrong_weight or self.GAME_WEIGHT_WRONG
        return max(self.GAME_WEIGHT_MIN, self.GAME_CORRECT_DECAY ** st["c"])

    # ---- Wortschatz (Spaced Repetition, Leitner-System) --------------------
    # Box 1–5; nach richtiger Wiederholung eine Box höher. Abstände in Tagen:
    VOCAB_INTERVALS = {1: 1, 2: 3, 3: 7, 4: 21, 5: 60}
    VOCAB_KNOWN_BOX = 4

    def vocab_state(self, es):
        return self.data.setdefault("vocab", {}).get(es)

    def vocab_status(self, es):
        """'new' | 'learning' | 'known'"""
        st = self.vocab_state(es)
        if not st:
            return "new"
        return "known" if st["box"] >= self.VOCAB_KNOWN_BOX else "learning"

    def vocab_learned(self, words=None):
        v = self.data.setdefault("vocab", {})
        if words is None:
            return len(v)
        return sum(1 for w in words if w["es"] in v)

    def vocab_known(self, words=None):
        v = self.data.setdefault("vocab", {})
        if words is None:
            return sum(1 for s in v.values() if s["box"] >= self.VOCAB_KNOWN_BOX)
        return sum(1 for w in words if v.get(w["es"], {}).get("box", 0) >= self.VOCAB_KNOWN_BOX)

    def vocab_due(self):
        today = _today()
        return [es for es, s in self.data.setdefault("vocab", {}).items() if s["due"] <= today]

    def vocab_answer(self, es, correct, review=False):
        """Ergebnis für ein Wort eintragen (Lektionstest oder Wiederholung)."""
        v = self.data.setdefault("vocab", {})
        st = v.get(es)
        today = dt.date.today()
        if st is None:
            st = {"box": 1, "due": today.isoformat(), "right": 0, "wrong": 0}
            v[es] = st
            if correct:
                st["due"] = (today + dt.timedelta(days=1)).isoformat()
        elif review or correct is False:
            if correct:
                st["box"] = min(5, st["box"] + 1)
            else:
                st["box"] = 1
            st["due"] = (today + dt.timedelta(days=self.VOCAB_INTERVALS[st["box"]] if correct else 1)).isoformat()
        st["right" if correct else "wrong"] += 1

    def lesson_best(self, lesson_id):
        return self.data.setdefault("vocab_lessons", {}).get(lesson_id)

    def finish_vocab_lesson(self, lesson_id, percent, xp):
        les = self.data.setdefault("vocab_lessons", {})
        les[lesson_id] = max(les.get(lesson_id) or 0, percent)
        self.add_xp(xp)
        if percent >= 80:
            self.mark_daily("vocab_lesson", lesson_id)

    def add_xp(self, xp):
        if xp > 0:
            self.data["xp"] += xp
            today = _today()
            self.data["history"][today] = self.data["history"].get(today, 0) + xp
            self._bump_streak()
        self.save()

    def is_favorite(self, es):
        return es in self.data.setdefault("favorites", [])

    def toggle_favorite(self, es):
        fav = self.data.setdefault("favorites", [])
        if es in fav:
            fav.remove(es)
        else:
            fav.append(es)
        self.save()
        return es in fav

    @property
    def favorites(self):
        return list(self.data.setdefault("favorites", []))

    # ---- Statistik -------------------------------------------------------
    @property
    def streak(self):
        s = self.data["streak"]
        last = s.get("last_day")
        today = dt.date.today()
        if last in (today.isoformat(), (today - dt.timedelta(days=1)).isoformat()):
            return s["count"]
        return 0

    @property
    def xp(self):
        return self.data["xp"]

    @property
    def accuracy(self):
        a = self.data["answered"]
        return round(100 * self.data["correct"] / a) if a else None

    @property
    def mistakes(self):
        return list(self.data["mistakes"])

    def week(self):
        """Liste von (Wochentag-Kürzel, xp, ist_heute) für die letzten 7 Tage."""
        names = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
        today = dt.date.today()
        out = []
        for i in range(6, -1, -1):
            d = today - dt.timedelta(days=i)
            out.append((names[d.weekday()], self.data["history"].get(d.isoformat(), 0), i == 0))
        return out
