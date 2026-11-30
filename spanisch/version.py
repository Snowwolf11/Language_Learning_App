"""Versionsnummer der App und Ort für Update-Hinweise."""

VERSION = "1.0.1"
REPO = "Snowwolf11/Language_Learning_App"
RELEASES_URL = f"https://github.com/{REPO}/releases/latest"
API_LATEST = f"https://api.github.com/repos/{REPO}/releases/latest"


def parse(v):
    """'v1.2.3' → (1, 2, 3); unbrauchbare Teile zählen als 0."""
    parts = []
    for p in str(v).lstrip("vV").split(".")[:3]:
        digits = "".join(ch for ch in p if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts + [0] * (3 - len(parts)))


def is_newer(remote, local=VERSION):
    return parse(remote) > parse(local)
