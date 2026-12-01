"""Grammatik-Übersicht „Nachschlagen“: alle Lektionen als Inhaltsverzeichnis plus Volltextsuche.

Die Suche läuft über Titel, Abschnittsüberschriften und den gesamten Lektionstext (inkl. Tabellen,
Beispiele und Kästen). Akzente und Groß-/Kleinschreibung spielen keine Rolle; mehrere Wörter
müssen alle im selben Abschnitt vorkommen.
"""

import html as _html
import re
import unicodedata

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QButtonGroup, QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem, QPushButton, QTextBrowser,
    QVBoxLayout, QWidget,
)

from . import content
from .theme import C, LESSON_CSS
from .views import Page
from .widgets import Card, LevelBadge, label, button

MARK = "background-color:#FFE08A; border-radius:3px"


# ---------------------------------------------------------------------------
# Index
# ---------------------------------------------------------------------------

def _fold1(ch):
    f = "".join(c for c in unicodedata.normalize("NFD", ch.lower()) if unicodedata.category(c) != "Mn")
    return f[:1] or ch


def cfold(s):
    """Akzente weg, klein – Zeichen für Zeichen, damit Positionen im Original gleich bleiben."""
    return "".join(_fold1(c) for c in s)


def _plain(fragment):
    text = re.sub(r"<[^>]+>", " ", fragment)
    text = re.sub(r"\s+", " ", _html.unescape(text)).strip()
    text = re.sub(r"\s+([.,;:!?)»“])", r"\1", text)          # keine Leerzeichen vor Satzzeichen
    return re.sub(r"([(„«¿¡])\s+", r"\1", text)


def _sections(t):
    parts = re.split(r"(<h2>.*?</h2>)", t["html"], flags=re.S)
    out, title, buf = [], "Überblick", []

    def flush():
        frag = "".join(buf)
        text = _plain(frag)
        if text:
            out.append({"topic": t, "idx": len(out), "title": title, "html": frag, "text": text,
                        "ftext": cfold(text), "ftitle": cfold(title)})

    for part in parts:
        m = re.fullmatch(r"<h2>(.*?)</h2>", part, flags=re.S)
        if m:
            flush()
            title, buf = _plain(m.group(1)), [part]
        else:
            buf.append(part)
    flush()
    return out


SECTIONS = {t["id"]: _sections(t) for t in content.TOPICS}


def terms_of(query):
    return [w for w in re.findall(r"[\w¿¡]+", cfold(query)) if len(w) >= 2]


def search(query, level=None):
    """Treffer als Liste von (Score, Abschnitt), bestes zuerst."""
    terms = terms_of(query)
    if not terms:
        return []
    hits = []
    for t in content.TOPICS:
        if level and t["level"] != level:
            continue
        head = cfold(t["title"] + " " + t["subtitle"])
        for s in SECTIONS[t["id"]]:
            hay = head + " " + s["ftitle"] + " " + s["ftext"]
            if all(term in hay for term in terms):
                score = sum(10 * head.count(x) + 6 * s["ftitle"].count(x) + s["ftext"].count(x) for x in terms)
                hits.append((score, s))
    hits.sort(key=lambda h: (-h[0], content.TOPICS.index(h[1]["topic"]), h[1]["idx"]))
    return hits


def highlight_text(text, terms):
    """Klartext → HTML mit markierten Suchwörtern."""
    f = cfold(text)
    marks = [False] * len(text)
    for term in terms:
        start = 0
        while True:
            i = f.find(term, start)
            if i < 0:
                break
            for k in range(i, i + len(term)):
                marks[k] = True
            start = i + 1
    out, i = [], 0
    while i < len(text):
        j = i
        while j < len(text) and marks[j] == marks[i]:
            j += 1
        chunk = _html.escape(text[i:j])
        out.append(f"<span style='{MARK}'>{chunk}</span>" if marks[i] else chunk)
        i = j
    return "".join(out)


def highlight_html(fragment, terms):
    """Markiert Suchwörter nur im Text – Tags und HTML-Entitäten bleiben unangetastet."""
    if not terms:
        return fragment
    parts = re.split(r"(<[^>]+>|&[#\w]+;)", fragment)
    for k, part in enumerate(parts):
        if part and not part.startswith("<") and not part.startswith("&"):
            parts[k] = highlight_text(part, terms)
    return "".join(parts)


def snippet(s, terms, width=70):
    text, f = s["text"], s["ftext"]
    pos = min((f.find(t) for t in terms if f.find(t) >= 0), default=0)
    a = max(0, pos - width // 2)
    if a > 0:                                     # nicht mitten im Wort anfangen
        sp = text.find(" ", a, pos)
        a = sp + 1 if sp >= 0 else a
    b = min(len(text), pos + width)
    if b < len(text):
        sp = text.rfind(" ", pos, b)
        b = sp if sp > pos else b
    cut = ("… " if a > 0 else "") + text[a:b].strip() + (" …" if b < len(text) else "")
    return highlight_text(cut, terms)


# ---------------------------------------------------------------------------
# Seite
# ---------------------------------------------------------------------------

class GrammarReference(Page):
    def __init__(self, app):
        super().__init__(app, scroll=False)
        self.level = None
        self.current = None           # (topic_id, section_idx)
        self.body.setSpacing(14)

        self.body.addWidget(label("Grammatik nachschlagen", "H1"))
        self.body.addWidget(label("Alle 35 Lektionen auf einen Blick – oder such nach einem Stichwort, auf Spanisch "
                                  "oder Deutsch. Akzente musst du nicht tippen.", "Muted", wrap=True))
        bar = QHBoxLayout()
        bar.setSpacing(10)
        self.search_edit = QLineEdit()
        self.search_edit.setObjectName("Search")
        self.search_edit.setClearButtonEnabled(True)
        self.search_edit.setPlaceholderText("🔎  Suchen, z. B. „subjuntivo“, „halb drei“, „por para“, „Vergangenheit“ …")
        self.search_edit.textChanged.connect(lambda _: self.timer.start())
        self.search_edit.returnPressed.connect(self._open_first)
        bar.addWidget(self.search_edit, 1)
        group = QButtonGroup(self)
        self.level_btns = {}
        for code in [None] + [c for c, _, _ in content.LEVELS]:
            b = QPushButton(code or "Alle")
            b.setObjectName("ChipBtn")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.clicked.connect(lambda _=False, c=code: self._set_level(c))
            group.addButton(b)
            bar.addWidget(b)
            self.level_btns[code] = b
        self.level_btns[None].setChecked(True)
        self.body.addLayout(bar)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(150)
        self.timer.timeout.connect(self._fill)

        main = QHBoxLayout()
        main.setSpacing(16)
        left = Card(padding=8)
        left.setFixedWidth(390)
        self.count = label("", "Small")
        self.count.setContentsMargins(10, 6, 10, 2)
        left.lay.addWidget(self.count)
        self.list = QListWidget()
        self.list.setObjectName("RefList")
        self.list.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.setWordWrap(True)
        self.list.currentItemChanged.connect(self._picked)
        left.lay.addWidget(self.list, 1)
        main.addWidget(left)

        right = Card(padding=14)
        head = QHBoxLayout()
        head.setSpacing(10)
        self.r_icon = label("", "Emoji")
        head.addWidget(self.r_icon)
        tt = QVBoxLayout()
        tt.setSpacing(0)
        self.r_title = label("", "H2", wrap=True)
        self.r_sub = label("", "Small", wrap=True)
        tt.addWidget(self.r_title)
        tt.addWidget(self.r_sub)
        head.addLayout(tt, 1)
        self.r_badge = QHBoxLayout()
        head.addLayout(self.r_badge)
        to_les = button("📖 Lektion", "Secondary", self._to_lesson)
        to_les.setToolTip("Lektion öffnen")
        head.addWidget(to_les, 0, Qt.AlignTop)
        head.addWidget(button("▶ Üben", "Primary", self._practice), 0, Qt.AlignTop)
        right.lay.addLayout(head)
        self.browser = QTextBrowser()
        self.browser.setProperty("base_css", LESSON_CSS)
        self.browser.document().setDefaultStyleSheet(LESSON_CSS)
        self.browser.document().setDocumentMargin(10)
        self.browser.setOpenLinks(False)
        self.browser.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        right.lay.addWidget(self.browser, 1)
        main.addWidget(right, 1)
        self.body.addLayout(main, 1)

    # ---- Ablauf ----------------------------------------------------------
    def refresh(self):
        self._fill()

    def focus_search(self):
        self.search_edit.setFocus()
        self.search_edit.selectAll()

    def _set_level(self, code):
        self.level = code
        self._fill()

    def _fill(self):
        q = self.search_edit.text().strip()
        self.list.blockSignals(True)
        self.list.clear()
        first = None
        if terms_of(q):
            hits = search(q, self.level)
            topics = {s["topic"]["id"] for _, s in hits}
            self.count.setText(f"{len(hits)} Treffer in {len(topics)} Lektion{'' if len(topics) == 1 else 'en'}"
                               if hits else "")
            for _, s in hits:
                item = self._result_item(s, terms_of(q))
                first = first or item
            if not hits:
                self._message(f"Nichts gefunden für „{_html.escape(q)}“.<br><br>Tipp: Probier ein anderes Stichwort – "
                              "spanisch (z. B. <i>gustar</i>, <i>haber</i>) oder deutsch (z. B. <i>Vergangenheit</i>, "
                              "<i>Uhrzeit</i>).")
        else:
            n = sum(1 for t in content.TOPICS if not self.level or t["level"] == self.level)
            self.count.setText(f"Inhaltsverzeichnis · {n} Lektionen")
            for code, name, color in content.LEVELS:
                if self.level and code != self.level:
                    continue
                self._header_item(f"{code} · {name}", color)
                for t in content.topics_for_level(code):
                    it = self._toc_item(f"{t['icon']}  {t['title']}", (t["id"], None), bold=True)
                    first = first or it
                    for s in SECTIONS[t["id"]]:
                        if s["title"] != "Überblick":
                            self._toc_item(f"        {s['title']}", (t["id"], s["idx"]))
        self.list.blockSignals(False)
        keep = self._find_item(self.current) if not terms_of(q) else None
        target = keep or first
        if target:
            self.list.setCurrentItem(target)
            self._picked(target, None)

    # ---- Listeneinträge --------------------------------------------------
    def _header_item(self, text, color):
        from PySide6.QtCore import QSize
        it = QListWidgetItem()
        it.setFlags(Qt.NoItemFlags)
        box = QWidget()
        lay = QVBoxLayout(box)
        lay.setContentsMargins(0, 10, 0, 4)
        lab = QLabel(text)
        lab.setFixedHeight(28)
        lab.setStyleSheet(f"background:{color}; color:white; font-weight:800; font-size:13px; "
                          "border-radius:8px; padding:0 10px;")
        lay.addWidget(lab)
        it.setSizeHint(QSize(300, 56))          # inkl. Innenabstand der Listenzeile (2 × 6 px)
        self.list.addItem(it)
        self.list.setItemWidget(it, box)

    @staticmethod
    def _qcolor(c):
        from PySide6.QtGui import QColor
        return QColor(c)

    def _toc_item(self, text, ref, bold=False):
        it = QListWidgetItem(text)
        it.setData(Qt.UserRole, ref)
        if bold:
            f = it.font()
            f.setBold(True)
            it.setFont(f)
        else:
            it.setForeground(self._qcolor(C["muted"]))
        self.list.addItem(it)
        return it

    def _result_item(self, s, terms):
        t = s["topic"]
        it = QListWidgetItem()
        it.setData(Qt.UserRole, (t["id"], s["idx"]))
        w = QWidget()
        lay = QVBoxLayout(w)
        lay.setContentsMargins(10, 8, 10, 8)
        lay.setSpacing(2)
        top = label(f"<b>{t['icon']} {t['title']}</b> &nbsp;<span style='color:{content.LEVEL_COLOR[t['level']]};"
                    f"font-weight:800'>{t['level']}</span>"
                    + (f"<br><span style='color:{C['muted']}'>{_html.escape(s['title'])}</span>"
                       if s["title"] != "Überblick" else ""), rich=True, wrap=True)
        lay.addWidget(top)
        sn = label(snippet(s, terms), "Small", rich=True, wrap=True)
        lay.addWidget(sn)
        for lab in (top, sn):
            lab.setAttribute(Qt.WA_TransparentForMouseEvents)
        w.setFixedWidth(340)
        it.setSizeHint(w.sizeHint())
        self.list.addItem(it)
        self.list.setItemWidget(it, w)
        return it

    def _message(self, html):
        it = QListWidgetItem()
        it.setFlags(Qt.NoItemFlags)
        lab = QLabel(html)
        lab.setWordWrap(True)
        lab.setContentsMargins(12, 12, 12, 12)
        lab.setFixedWidth(340)
        it.setSizeHint(lab.sizeHint())
        self.list.addItem(it)
        self.list.setItemWidget(it, lab)

    def _find_item(self, ref):
        if not ref:
            return None
        for i in range(self.list.count()):
            if self.list.item(i).data(Qt.UserRole) == ref:
                return self.list.item(i)
        return None

    def _open_first(self):
        for i in range(self.list.count()):
            if self.list.item(i).data(Qt.UserRole):
                self.list.setCurrentRow(i)
                self.browser.setFocus()
                return

    # ---- Anzeige ---------------------------------------------------------
    def _picked(self, item, _prev):
        ref = item.data(Qt.UserRole) if item else None
        if not ref:
            return
        tid, sec = ref
        self.current = ref
        t = content.TOPIC_BY_ID[tid]
        self.r_icon.setText(t["icon"])
        self.r_title.setText(t["title"])
        self.r_sub.setText(t["subtitle"])
        while self.r_badge.count():
            self.r_badge.takeAt(0).widget().setParent(None)
        self.r_badge.addWidget(LevelBadge(t["level"]))
        terms = terms_of(self.search_edit.text())
        body = "".join(f"<a name='sec{s['idx']}'></a>" + highlight_html(s["html"], terms) for s in SECTIONS[tid])
        self.browser.setHtml(body)
        anchor = f"sec{sec}" if sec is not None else None
        QTimer.singleShot(0, lambda: self.browser.scrollToAnchor(anchor) if anchor
                          else self.browser.verticalScrollBar().setValue(0))

    def _to_lesson(self):
        if self.current:
            self.app.open_lesson(self.current[0])

    def _practice(self):
        if self.current:
            self.app.start_topic_quiz(self.current[0])
