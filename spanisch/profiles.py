"""Profile (Konten ohne Passwort): Jeder Name hat seinen eigenen Fortschritt.

Ablage im Datenordner:
    data/profiles.json        Liste der Profile + zuletzt benutztes Profil
    data/profiles/<id>.json   Fortschritt eines Profils (Format wie progress.json)

Ein vorhandenes altes ``data/progress.json`` (aus der Zeit vor den Profilen)
wird beim ersten Start automatisch zum ersten Profil – nur der Name fehlt
noch und wird beim Start abgefragt.
"""

import datetime as dt
import json
import shutil
from pathlib import Path

from . import progress as _progress, storage

AVATARS = ["🦊", "🐻", "🐼", "🐯", "🦁", "🐸", "🐧", "🦉",
           "🐙", "🦄", "🐢", "🐬", "🐝", "🦋", "🌵", "🌻"]
MAX_NAME = 20


def _today():
    return dt.date.today().isoformat()


class ProfileStore:
    def __init__(self, data_dir=None):
        # Standard: der Ordner, in dem auch progress.json liegt (in Tests umlenkbar)
        self.dir = Path(data_dir) if data_dir else Path(_progress.DATA_FILE).parent
        if self.dir == storage.user_data_dir():
            storage.adopt_legacy_data(self.dir)        # Entwicklerversion: alten Ordner data/ übernehmen
        self.index_path = self.dir / "profiles.json"
        self.profile_dir = self.dir / "profiles"
        self.profiles = []
        self.current = None
        self.load()

    # ---- Persistenz ------------------------------------------------------
    def load(self):
        try:
            with open(self.index_path, encoding="utf-8") as f:
                data = json.load(f)
            self.profiles = data.get("profiles", [])
            self.current = data.get("current")
        except (FileNotFoundError, ValueError):
            self.profiles, self.current = [], None
            self._migrate_legacy()
        if self.current not in {p["id"] for p in self.profiles}:
            self.current = self.profiles[0]["id"] if self.profiles else None

    def save(self):
        self.dir.mkdir(parents=True, exist_ok=True)
        tmp = self.index_path.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"schema": 1, "profiles": self.profiles, "current": self.current}, f,
                      ensure_ascii=False, indent=2)
        tmp.replace(self.index_path)

    def _migrate_legacy(self):
        legacy = Path(_progress.DATA_FILE)
        if not legacy.exists():
            return
        self.profile_dir.mkdir(parents=True, exist_ok=True)
        pid = "p1"
        shutil.move(str(legacy), str(self.path(pid)))
        self.profiles = [{"id": pid, "name": "", "avatar": AVATARS[0], "created": _today()}]
        self.current = pid
        self.save()

    # ---- Abfragen --------------------------------------------------------
    def path(self, pid):
        return self.profile_dir / f"{pid}.json"

    def get(self, pid):
        return next((p for p in self.profiles if p["id"] == pid), None)

    @property
    def active(self):
        return self.get(self.current)

    @property
    def needs_name(self):
        """True, wenn es kein Profil gibt oder das aktive (übernommene) noch keinen Namen hat."""
        return self.active is None or not self.active["name"]

    def validate(self, name, except_id=None):
        """Gibt eine Fehlermeldung zurück oder None, wenn der Name passt."""
        name = name.strip()
        if not name:
            return "Bitte gib einen Namen ein."
        if len(name) > MAX_NAME:
            return f"Der Name darf höchstens {MAX_NAME} Zeichen haben."
        if any(p["name"].casefold() == name.casefold() and p["id"] != except_id for p in self.profiles):
            return f"Es gibt schon ein Profil „{name}“."
        return None

    def summary(self, pid):
        """Kennzahlen für die Profilübersicht (liest die Datei des Profils)."""
        pr = _progress.Progress(self.path(pid))
        days = sorted(pr.data.get("history", {}))
        return {"xp": pr.xp, "streak": pr.streak, "mastered": pr.mastered_count(),
                "words": pr.vocab_learned(), "last": days[-1] if days else None}

    # ---- Ändern ----------------------------------------------------------
    def create(self, name, avatar):
        nums = [int(p["id"][1:]) for p in self.profiles if p["id"][1:].isdigit()]
        pid = f"p{max(nums, default=0) + 1}"
        self.profiles.append({"id": pid, "name": name.strip(), "avatar": avatar, "created": _today()})
        self.current = pid
        self.save()
        return pid

    def update(self, pid, name, avatar):
        p = self.get(pid)
        p["name"], p["avatar"] = name.strip(), avatar
        self.save()

    def set_current(self, pid):
        self.current = pid
        self.save()

    def delete(self, pid):
        self.profiles = [p for p in self.profiles if p["id"] != pid]
        for f in (self.path(pid), self.path(pid).with_suffix(".tmp")):
            if f.exists():
                f.unlink()
        if self.current == pid:
            self.current = self.profiles[0]["id"] if self.profiles else None
        self.save()

    # ---- Exportieren / Importieren --------------------------------------
    EXPORT_FORMAT = "language-learning-app/profile"

    def export(self, pid, dest, progress=None):
        """Schreibt Profil + Fortschritt in eine einzelne Datei (z. B. für einen neuen Computer)."""
        from .version import VERSION
        p = self.get(pid)
        if progress is not None:
            progress.save()
        pr = progress or _progress.Progress(self.path(pid))
        storage.write_json(dest, {"format": self.EXPORT_FORMAT, "app_version": VERSION,
                                  "exported": dt.datetime.now().isoformat(timespec="seconds"),
                                  "profile": {k: p[k] for k in ("name", "avatar", "created")},
                                  "data": pr.file})

    def import_file(self, src):
        """Legt aus einer Exportdatei ein neues Profil an. Gibt (pid, name) zurück oder wirft ValueError."""
        try:
            with open(src, encoding="utf-8") as f:
                blob = json.load(f)
        except (OSError, ValueError):
            raise ValueError("Die Datei konnte nicht gelesen werden.")
        if not isinstance(blob, dict) or blob.get("format") != self.EXPORT_FORMAT:
            raise ValueError("Das ist keine Profil-Datei dieser App.")
        info = blob.get("profile") or {}
        name = (info.get("name") or "Importiert").strip()[:MAX_NAME]
        base, n = name, 2
        while self.validate(name):
            suffix = f" ({n})"
            name = base[:MAX_NAME - len(suffix)] + suffix
            n += 1
        data = storage.upgrade(blob.get("data") or storage.new_file())
        pid = self.create(name, info.get("avatar") or AVATARS[0])
        storage.write_json(self.path(pid), data)
        return pid, name

