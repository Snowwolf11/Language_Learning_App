"""Antwortprüfung (Groß-/Kleinschreibung, Satzzeichen, Akzente)."""

import re
import unicodedata


def _normalize(s):
    s = s.strip().lower()
    s = re.sub(r"[¡!¿?.,;:]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def _strip_accents(s):
    return "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")


def check_answer(user, answers):
    """'correct' | 'almost' (nur Akzent falsch) | 'wrong'"""
    u = _normalize(user)
    norm = [_normalize(a) for a in answers]
    if u in norm:
        return "correct"
    if _strip_accents(u) in [_strip_accents(a) for a in norm]:
        return "almost"
    return "wrong"
