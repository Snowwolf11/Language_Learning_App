"""Update-Hinweis: fragt beim Start einmal bei GitHub nach der neuesten Version.

Es wird nichts automatisch heruntergeladen oder installiert – die App zeigt nur einen
Hinweis mit Link zur Download-Seite. Ohne Internet passiert einfach nichts.
Abschalten (z. B. für Tests): Umgebungsvariable LLA_NO_UPDATE_CHECK=1.
"""

import json
import os

from PySide6.QtCore import QObject, QUrl, Signal
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest

from .version import API_LATEST, VERSION, is_newer


class UpdateChecker(QObject):
    found = Signal(str, str)        # (neue Version, Link zur Download-Seite)
    uptodate = Signal()             # keine neuere Version (nur für die manuelle Suche interessant)
    failed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.net = QNetworkAccessManager(self)

    def start(self, force=False):
        if os.environ.get("QT_QPA_PLATFORM") == "offscreen" or (os.environ.get("LLA_NO_UPDATE_CHECK") and not force):
            return
        req = QNetworkRequest(QUrl(API_LATEST))
        req.setRawHeader(b"Accept", b"application/vnd.github+json")
        req.setRawHeader(b"User-Agent", f"LanguageLearningApp/{VERSION}".encode())
        req.setTransferTimeout(8000)
        reply = self.net.get(req)
        reply.finished.connect(lambda: self._done(reply))

    def _done(self, reply):
        try:
            if reply.error() != QNetworkReply.NoError:
                self.failed.emit()
                return
            info = json.loads(bytes(reply.readAll()).decode("utf-8"))
            tag = info.get("tag_name") or ""
            if tag and is_newer(tag) and not info.get("draft") and not info.get("prerelease"):
                self.found.emit(tag.lstrip("vV"), info.get("html_url") or "")
            else:
                self.uptodate.emit()
        except Exception:
            self.failed.emit()       # Update-Hinweis ist nie wichtig genug für eine Fehlermeldung
        finally:
            reply.deleteLater()
