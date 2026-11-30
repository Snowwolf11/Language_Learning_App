"""Wiederverwendbare UI-Bausteine."""

from PySide6.QtCore import Qt, Signal, QRectF, QSize
from PySide6.QtGui import QColor, QPainter, QPen, QFont
from PySide6.QtWidgets import (
    QFrame, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGraphicsDropShadowEffect,
    QPushButton, QProgressBar, QSizePolicy,
)

from .theme import C
from . import content


def shadow(widget, blur=28, dy=6, alpha=22):
    eff = QGraphicsDropShadowEffect(widget)
    eff.setBlurRadius(blur)
    eff.setOffset(0, dy)
    eff.setColor(QColor(120, 70, 40, alpha))
    widget.setGraphicsEffect(eff)
    return widget


def label(text="", name=None, wrap=False, rich=False):
    lbl = QLabel(text)
    if name:
        lbl.setObjectName(name)
    if wrap:
        lbl.setWordWrap(True)
    if rich:
        lbl.setTextFormat(Qt.RichText)
    return lbl


def button(text, name="Primary", slot=None, focus=False):
    b = QPushButton(text)
    b.setObjectName(name)
    b.setCursor(Qt.PointingHandCursor)
    if not focus:
        b.setFocusPolicy(Qt.NoFocus)
    if slot:
        b.clicked.connect(slot)
    return b


def repolish(w):
    w.style().unpolish(w)
    w.style().polish(w)
    w.update()


def clear_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        w = item.widget()
        if w is not None:
            w.setParent(None)
            w.deleteLater()
        elif item.layout() is not None:
            clear_layout(item.layout())


class Card(QFrame):
    def __init__(self, name="Card", padding=22, spacing=12, with_shadow=True):
        super().__init__()
        self.setObjectName(name)
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(padding, padding, padding, padding)
        self.lay.setSpacing(spacing)
        if with_shadow:
            shadow(self)


class ClickableCard(Card):
    clicked = Signal()

    def __init__(self, **kw):
        super().__init__(name="TopicCard", **kw)
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_Hover, True)

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and self.rect().contains(e.position().toPoint()):
            self.clicked.emit()
        super().mouseReleaseEvent(e)


class LevelBadge(QLabel):
    def __init__(self, level):
        super().__init__(level)
        self.setObjectName("Badge")
        self.setStyleSheet(f"background:{content.LEVEL_COLOR[level]};")
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)


STATUS_STYLE = {
    "new": ("Neu", "#F3ECE6", "#8A7F78"),
    "read": ("Gelesen", "#EAF2FB", "#2B5C99"),
    "practiced": ("Geübt", "#FFF3DA", "#A86A00"),
    "mastered": ("Gemeistert ✓", "#E7F6EE", "#23774F"),
}


class StatusChip(QLabel):
    def __init__(self, status):
        text, bg, fg = STATUS_STYLE[status]
        super().__init__(text)
        self.setObjectName("Chip")
        self.setStyleSheet(f"background:{bg}; color:{fg};")
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)


def progress_bar(value, mastered=False, thin=False):
    bar = QProgressBar()
    if thin:
        bar.setObjectName("Thin")
    bar.setRange(0, 100)
    bar.setValue(int(value or 0))
    bar.setTextVisible(False)
    bar.setProperty("mastered", "true" if mastered else "false")
    return bar


class ProgressRing(QWidget):
    """Kreisdiagramm für Prozentwerte."""

    def __init__(self, percent=0, size=170, width=14, color=None):
        super().__init__()
        self.percent = percent
        self.size_ = size
        self.width_ = width
        self.color = QColor(color or C["accent"])
        self.setFixedSize(size, size)

    def set_percent(self, percent, color=None):
        self.percent = percent
        if color:
            self.color = QColor(color)
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        m = self.width_ / 2 + 2
        rect = QRectF(m, m, self.size_ - 2 * m, self.size_ - 2 * m)
        pen = QPen(QColor("#F1E8DF"), self.width_, Qt.SolidLine, Qt.RoundCap)
        p.setPen(pen)
        p.drawArc(rect, 0, 360 * 16)
        pen.setColor(self.color)
        p.setPen(pen)
        p.drawArc(rect, 90 * 16, int(-360 * 16 * self.percent / 100))
        p.setPen(QColor(C["text"]))
        f = QFont(self.font())
        f.setPixelSize(int(self.size_ * 0.24))
        f.setBold(True)
        p.setFont(f)
        p.drawText(self.rect(), Qt.AlignCenter, f"{int(round(self.percent))} %")


class WeekChart(QWidget):
    """Kleines Balkendiagramm: XP der letzten 7 Tage."""

    def __init__(self, data=None):
        super().__init__()
        self.data = data or []
        self.setMinimumHeight(150)

    def set_data(self, data):
        self.data = data
        self.update()

    def sizeHint(self):
        return QSize(320, 160)

    def paintEvent(self, _):
        if not self.data:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        label_h, value_h = 22, 18
        chart_h = h - label_h - value_h
        n = len(self.data)
        slot = w / n
        bar_w = min(34.0, slot * 0.56)
        top = max([x for _, x, _ in self.data] + [50])
        small = QFont(self.font())
        small.setPixelSize(12)
        p.setFont(small)
        for i, (name, xp, today) in enumerate(self.data):
            cx = slot * i + slot / 2
            bh = max(6.0, chart_h * xp / top) if xp else 6.0
            rect = QRectF(cx - bar_w / 2, value_h + chart_h - bh, bar_w, bh)
            color = QColor(C["accent"] if today else ("#F0B79F" if xp else "#F1E8DF"))
            p.setPen(Qt.NoPen)
            p.setBrush(color)
            p.drawRoundedRect(rect, 7, 7)
            p.setPen(QColor(C["text"] if today else C["muted"]))
            p.drawText(QRectF(cx - slot / 2, h - label_h, slot, label_h), Qt.AlignCenter, name)
            if xp:
                p.setPen(QColor(C["muted"]))
                p.drawText(QRectF(cx - slot / 2, rect.top() - value_h, slot, value_h),
                           Qt.AlignCenter, str(xp))


class StatCard(Card):
    def __init__(self, emoji, value, caption):
        super().__init__(padding=18, spacing=4)
        top = QHBoxLayout()
        e = label(emoji, "Emoji")
        top.addWidget(e)
        top.addStretch()
        self.lay.addLayout(top)
        self.value = label(str(value), "BigNumber")
        self.lay.addWidget(self.value)
        self.lay.addWidget(label(caption, "Muted"))


def hline():
    f = QFrame()
    f.setFixedHeight(1)
    f.setStyleSheet(f"background:{C['border']};")
    return f
