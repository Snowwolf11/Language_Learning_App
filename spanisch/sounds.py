"""Kleine Signaltöne (richtig / falsch / Erfolg) – von der App selbst erzeugt, keine Audiodateien nötig.

Abspielen mit Bordmitteln: macOS „afplay“, Windows „winsound“. Abschaltbar in den Einstellungen.
In Tests (QT_QPA_PLATFORM=offscreen) und mit LLA_NO_SOUND=1 bleibt es still.
"""

import math
import os
import struct
import subprocess
import sys
import wave
from pathlib import Path

RATE = 22050
_NOTES = {
    "ok": [(880, 0.07), (1318, 0.12)],                 # kurzes, helles Aufwärts-„ding“
    "bad": [(311, 0.10), (233, 0.16)],                 # weiches Abwärts-„dum“
    "win": [(784, 0.08), (988, 0.08), (1175, 0.08), (1568, 0.22)],   # kleine Fanfare
}
_cache = {}


def _path(kind):
    if kind in _cache:
        return _cache[kind]
    from .storage import user_data_dir
    d = user_data_dir() / "sounds"
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"{kind}_v1.wav"
    if not p.exists():
        frames = bytearray()
        for freq, dur in _NOTES[kind]:
            n = int(RATE * dur)
            for i in range(n):
                env = min(1.0, i / (RATE * 0.005)) * math.exp(-3.5 * i / n)   # weicher Ein-/Ausklang
                frames += struct.pack("<h", int(9000 * env * math.sin(2 * math.pi * freq * i / RATE)))
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes(bytes(frames))
    _cache[kind] = str(p)
    return _cache[kind]


def enabled(app):
    if os.environ.get("LLA_NO_SOUND") or os.environ.get("QT_QPA_PLATFORM") == "offscreen":
        return False
    pr = getattr(app, "progress", None)
    return bool(pr and pr.setting("sounds", True))


def play(app, kind):
    if not enabled(app):
        return
    try:
        path = _path(kind)
        if sys.platform == "darwin":
            subprocess.Popen(["afplay", "-v", "0.35", path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif sys.platform.startswith("win"):
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
    except Exception:
        pass
