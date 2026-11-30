"""Wo und in welchem Format Profile und Fortschritt gespeichert werden.

Grundsätze (damit Updates den Fortschritt nie zerstören):

* Die Daten liegen **außerhalb** des Programmordners im üblichen Ordner für
  Benutzerdaten – ein Update ersetzt nur das Programm, nie die Daten.
      macOS:   ~/Library/Application Support/LanguageLearningApp/
      Windows: %APPDATA%\\LanguageLearningApp\\
      Linux:   ~/.local/share/LanguageLearningApp/
  (Für Tests lässt sich der Ordner mit der Umgebungsvariable LLA_DATA_DIR umlenken.)

* Jede Profildatei trägt eine Formatversion („schema“). Ältere Dateien werden beim
  Laden Schritt für Schritt auf das aktuelle Format gebracht; vorher wird eine
  Sicherungskopie in ``backups/`` angelegt. Unbekannte Felder bleiben erhalten.

* Aufbau ab Schema 2 – vorbereitet für mehrere Sprachen/Kurse:
      {"schema": 2, "settings": {...}, "courses": {"es": {...Fortschritt...}}}
"""

import datetime as dt
import json
import os
import shutil
import sys
from pathlib import Path

APP_DIR_NAME = "LanguageLearningApp"
SCHEMA = 2
COURSE = "es"          # der Spanischkurs; weitere Sprachen bekommen eigene Schlüssel


def user_data_dir():
    override = os.environ.get("LLA_DATA_DIR")
    if override:
        return Path(override)
    if sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    elif sys.platform.startswith("win"):
        base = Path(os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming")
    else:
        base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    return base / APP_DIR_NAME


# Früherer Speicherort im Programmordner (nur in der Entwicklerversion vorhanden)
LEGACY_DIR = Path(__file__).resolve().parent.parent / "data"


def adopt_legacy_data(target):
    """Einmalig: Daten aus dem alten Ordner ``data/`` in den neuen Ort kopieren (Original bleibt liegen)."""
    target = Path(target)
    if target.resolve() == LEGACY_DIR.resolve() or not LEGACY_DIR.is_dir():
        return False
    if (target / "profiles.json").exists() or (target / "progress.json").exists():
        return False
    if not any(LEGACY_DIR.iterdir()):
        return False
    target.mkdir(parents=True, exist_ok=True)
    for item in LEGACY_DIR.iterdir():
        dest = target / item.name
        if item.is_dir():
            shutil.copytree(item, dest, dirs_exist_ok=True)
        else:
            shutil.copy2(item, dest)
    return True


def backup(path, tag):
    """Kopie einer Datei nach ``backups/`` (neben dem Datenordner) – vor jeder Migration."""
    path = Path(path)
    if not path.exists():
        return None
    root = path.parent.parent if path.parent.name == "profiles" else path.parent
    bdir = root / "backups"
    bdir.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    dest = bdir / f"{path.stem}_{stamp}_{tag}{path.suffix}"
    shutil.copy2(path, dest)
    return dest


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(path)


# ---------------------------------------------------------------------------
# Migrationen: MIGRATIONS[n] bringt eine Datei von Schema n auf Schema n+1
# ---------------------------------------------------------------------------

def _v1_to_v2(old):
    """Schema 1 (flacher Spanisch-Fortschritt, Aufgaben-IDs nach Position) → Schema 2."""
    from . import content
    from .games import blitz_extra
    course = dict(old)
    settings = course.pop("settings", {}) or {}
    course.pop("schema", None)
    course["mistakes"] = [content.LEGACY_ID.get(m, m) for m in course.get("mistakes", [])]
    items = {}
    for key, val in (course.get("game_items") or {}).items():
        game, _, item = key.partition("|")
        if game == "blitz":
            item = blitz_extra.LEGACY_ID.get(item) or content.LEGACY_ID.get(item, item)
        items[f"{game}|{item}"] = val
    course["game_items"] = items
    return {"schema": 2, "settings": settings, "courses": {COURSE: course}}


MIGRATIONS = {1: _v1_to_v2}


def upgrade(raw, path=None):
    """Bringt eine geladene Datei auf das aktuelle Schema (mit Sicherung vorher)."""
    version = raw.get("schema", 1) if isinstance(raw, dict) else 1
    if version >= SCHEMA:
        return raw                      # aktuell – oder von einer neueren App-Version: nicht anfassen
    if path is not None:
        backup(path, f"schema{version}")
    while version < SCHEMA:
        raw = MIGRATIONS[version](raw)
        version += 1
    return raw


def new_file():
    return {"schema": SCHEMA, "settings": {"show_translation": False}, "courses": {}}
