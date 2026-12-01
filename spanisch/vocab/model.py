"""Wortschatz-Modell: Einträge, Lektionen, Genus, Aussprache."""

import math
import re
import subprocess
import sys
import unicodedata

from ..games.vocab_data import WORDS
from .topics import TAG_BY_WORD, TOPIC_INFO

LESSON_SIZE = 20
MIN_GROUP = 6

LEVEL_NAMES = {
    1: "Grundwortschatz", 2: "Alltag", 3: "Alltag+", 4: "Selbstständig", 5: "Fortgeschritten",
    6: "Gehoben", 7: "Spezialwortschatz", 8: "Umgangssprache & Redewendungen",
    9: "Literarisch", 10: "Sehr gehoben",
}
LEVEL_COLORS = ["#2E9E6A", "#3FA45E", "#6BAA45", "#A3AE2F", "#D1A51E",
                "#E59020", "#E57627", "#DA5A2C", "#C9432F", "#A8323A"]

MASC_COLOR = "#2F6DB5"
FEM_COLOR = "#C8406B"

# Weibliche Nomen mit „el“ (betontes a-): Artikel täuscht!
FEM_WITH_EL = {"el agua", "el águila", "el hambre", "el aula", "el agua potable"}

_ARTICLE = re.compile(r"^(el|la|los|las)\s+(.*)$")


def split_article(es):
    m = _ARTICLE.match(es)
    return (m.group(1), m.group(2)) if m else ("", es)


def gender(entry):
    """'m', 'f' oder None."""
    if entry["pos"] != "n":
        return None
    if entry["es"] in FEM_WITH_EL:
        return "f"
    art, _ = split_article(entry["es"])
    if art in ("el", "los"):
        return "m"
    if art in ("la", "las"):
        return "f"
    return None


def es_html(entry, size=None, bold=True):
    """Spanisches Wort mit farbigem Artikel (blau = männlich, rot = weiblich)."""
    art, rest = split_article(entry["es"])
    g = gender(entry)
    weight = "font-weight:800;" if bold else ""
    fs = f"font-size:{size}px;" if size else ""
    if not art or not g:
        return f"<span style='{fs}{weight}'>{entry['es']}</span>"
    color = MASC_COLOR if g == "m" else FEM_COLOR
    return (f"<span style='{fs}{weight}'><span style='color:{color}'>{art}</span> {rest}</span>")


def gender_note(entry):
    g = gender(entry)
    if g is None:
        return ""
    if entry["es"] in FEM_WITH_EL:
        return "weiblich – Achtung: „el“ wegen des betonten a-"
    return "männlich" if g == "m" else "weiblich"


# --------------------------------------------------------------------------
# Themen & Lektionen
# --------------------------------------------------------------------------

def topic_of(entry):
    t = TAG_BY_WORD.get(entry["es"])
    if t:
        return t
    pos = entry["pos"]
    if pos == "v":
        return "verben"
    if pos == "a":
        return "adjektive"
    if pos == "x":
        return "redewendungen" if len(entry["es"].split()) >= 4 else "woerter"
    return "allgemein"


ENTRIES = WORDS
ENTRY_BY_ES = {}
for _w in ENTRIES:
    _w["topic"] = topic_of(_w)
    ENTRY_BY_ES[_w["es"]] = _w

TOPIC_ORDER = list(TOPIC_INFO)


def _chunks(words, size=LESSON_SIZE):
    n = max(1, math.ceil(len(words) / size))
    per = math.ceil(len(words) / n)
    return [words[i:i + per] for i in range(0, len(words), per)]


def _build_lessons():
    lessons = []
    for level in range(1, 11):
        words = [w for w in ENTRIES if w["level"] == level]
        groups = {}
        for w in words:
            groups.setdefault(w["topic"], []).append(w)
        leftovers = []
        level_lessons = []
        for topic in TOPIC_ORDER:
            g = groups.get(topic, [])
            if not g:
                continue
            if len(g) < MIN_GROUP:
                leftovers.extend(g)
                continue
            parts = _chunks(g)
            name, emoji = TOPIC_INFO[topic]
            for i, part in enumerate(parts):
                title = name + (f" {i + 1}" if len(parts) > 1 else "")
                level_lessons.append({"topic": topic, "title": title, "emoji": emoji, "words": part})
        if leftovers and len(leftovers) < MIN_GROUP and level_lessons:
            level_lessons[-1]["words"] = level_lessons[-1]["words"] + leftovers
        elif leftovers:
            parts = _chunks(leftovers)
            for i, part in enumerate(parts):
                level_lessons.append({"topic": "gemischt", "title": "Gemischtes" + (f" {i + 1}" if len(parts) > 1 else ""),
                                      "emoji": "🎲", "words": part})
        for i, les in enumerate(level_lessons):
            les["level"] = level
            les["id"] = f"v{level}-{i + 1:02d}-{les['topic']}"
            les["index"] = i + 1
            lessons.append(les)
    return lessons


LESSONS = _build_lessons()
LESSON_BY_ID = {les["id"]: les for les in LESSONS}
LESSONS_BY_LEVEL = {lv: [les for les in LESSONS if les["level"] == lv] for lv in range(1, 11)}
LESSON_OF_WORD = {w["es"]: les["id"] for les in LESSONS for w in les["words"]}


def next_lesson(lesson_id):
    i = LESSONS.index(LESSON_BY_ID[lesson_id])
    return LESSONS[i + 1] if i + 1 < len(LESSONS) else None


# --------------------------------------------------------------------------
# Beispielsätze
# --------------------------------------------------------------------------

def _load_examples():
    out = {}
    try:
        from . import examples_1, examples_2, examples_3, examples_4, examples_5
        mods = (examples_1, examples_2, examples_3, examples_4, examples_5)
    except ImportError:
        mods = ()
    for mod in mods:
        for line in mod.RAW.strip().splitlines():
            if "||" not in line:
                continue
            es, sent, de = [p.strip() for p in line.split("||")]
            out[es] = (sent, de)
    return out


EXAMPLES = _load_examples()


def example(entry):
    return EXAMPLES.get(entry["es"])


# --------------------------------------------------------------------------
# Suche
# --------------------------------------------------------------------------

def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


for _w in ENTRIES:
    _w["search"] = fold(_w["es"] + " | " + _w["de"])
    _w["search_es"] = fold(split_article(_w["es"])[1])


# --------------------------------------------------------------------------
# Aussprache (macOS „say“)
# --------------------------------------------------------------------------

DEFAULT_RATE = 165   # Sprechtempo (Wörter/Minute) – in den Einstellungen änderbar
_voice = None
_voice_checked = False
_proc = None
_win = None          # Windows: dauerhaft laufender PowerShell-Sprecher

_WIN_SCRIPT = r"""
[Console]::InputEncoding = [System.Text.Encoding]::UTF8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$v = $s.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Culture.Name -like 'es*' } |
     Select-Object -First 1
if ($v) { $s.SelectVoice($v.VoiceInfo.Name); [Console]::Out.WriteLine('VOICE:' + $v.VoiceInfo.Name) }
else { [Console]::Out.WriteLine('VOICE:') }
[Console]::Out.Flush()
while ($true) {
  $line = [Console]::In.ReadLine()
  if ($line -eq $null) { break }
  $parts = $line.Split([char]9, 2)
  if ($parts.Length -lt 2) { continue }
  $s.SpeakAsyncCancelAll()
  $s.Rate = [int]$parts[0]
  $null = $s.SpeakAsync($parts[1])
}
"""


def _windows_voice():
    """Startet den Sprecher (einmalig) und gibt den Namen der spanischen Stimme zurück – oder None."""
    global _win
    try:
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        _win = subprocess.Popen(
            ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", _WIN_SCRIPT],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, encoding="utf-8", creationflags=flags)
        first = _win.stdout.readline().strip()
        name = first[6:] if first.startswith("VOICE:") else ""
        return name or None
    except Exception:
        _win = None
        return None


def _mac_voice():
    try:
        out = subprocess.run(["say", "-v", "?"], capture_output=True, text=True, timeout=5).stdout
    except Exception:
        return None
    candidates = []
    for line in out.splitlines():
        m = re.match(r"^(.+?)\s{2,}(\w\w_\w\w)\s", line)
        if m and m.group(2).startswith("es_"):
            candidates.append((m.group(1).strip(), m.group(2)))
    for preferred in ("Mónica", "Monica", "Jorge", "Paulina"):
        for name, _ in candidates:
            if name == preferred:
                return name
    es_es = [n for n, loc in candidates if loc == "es_ES" and "(" not in n]
    return (es_es or [n for n, _ in candidates] or [None])[0]


def voice():
    """Name der spanischen Systemstimme oder None (dann gibt es keine Aussprache)."""
    global _voice, _voice_checked
    if not _voice_checked:
        _voice_checked = True
        if sys.platform == "darwin":
            _voice = _mac_voice()
        elif sys.platform.startswith("win"):
            _voice = _windows_voice()
    return _voice


def can_speak():
    return voice() is not None


def speak(text, rate=None):
    """Spricht einen spanischen Text (nicht blockierend). rate = Wörter pro Minute (Standard 165)."""
    global _proc
    v = voice()
    if not v:
        return
    text = re.sub(r"\(.*?\)", "", text).replace("\t", " ").replace("\n", " ").strip()
    try:
        if sys.platform.startswith("win"):
            if _win and _win.poll() is None:
                sapi = max(-10, min(10, round(((rate or DEFAULT_RATE) - 165) / 15)))
                _win.stdin.write(f"{sapi}\t{text}\n")
                _win.stdin.flush()
            return
        if _proc and _proc.poll() is None:
            _proc.terminate()
        _proc = subprocess.Popen(["say", "-v", v, "-r", str(rate or DEFAULT_RATE), text],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass


def speak_many(lines, rate=None):
    """Mehrere Sätze nacheinander mit kurzer Pause (z. B. einen Dialog)."""
    lines = [re.sub(r"\(.*?\)", "", l).strip() for l in lines if l.strip()]
    if not lines:
        return
    if sys.platform == "darwin":
        speak(" [[slnc 650]] ".join(lines), rate)
    else:
        speak("  …  ".join(lines), rate)


def stop():
    """Laufende Sprachausgabe abbrechen."""
    try:
        if sys.platform.startswith("win"):
            if _win and _win.poll() is None:
                _win.stdin.write("0\t \n")
                _win.stdin.flush()
        elif _proc and _proc.poll() is None:
            _proc.terminate()
    except Exception:
        pass
