"""Farben und Qt-Stylesheet."""

C = {
    "bg": "#FBF7F2",
    "card": "#FFFFFF",
    "border": "#EFE6DC",
    "text": "#2B2321",
    "muted": "#8A7F78",
    "accent": "#D9542B",
    "accent_hover": "#E5663D",
    "accent_dark": "#B94522",
    "saffron": "#F2B33D",
    "soft": "#FFF4EC",
    "ok": "#2E9E6A",
    "ok_bg": "#E7F6EE",
    "bad": "#D64545",
    "bad_bg": "#FDECEA",
    "warn": "#C98A12",
    "warn_bg": "#FFF5DD",
}

QSS = f"""
* {{
    color: {C['text']};
    font-size: 14px;
}}
QMainWindow, #Page, #PageInner {{
    background: {C['bg']};
}}
QToolTip {{
    background: {C['text']}; color: white; border: none; padding: 6px 8px; border-radius: 6px;
}}

/* ---------- Sidebar ---------- */
#Sidebar {{
    background: qlineargradient(x1:0, y1:0, x2:0.4, y2:1, stop:0 #D24E29, stop:1 #A9361F);
}}
#Sidebar QLabel {{ color: white; background: transparent; }}
#Logo {{ font-size: 22px; font-weight: 800; }}
#LogoSub {{ color: rgba(255,255,255,0.75); font-size: 12px; }}
#NavButton {{
    text-align: left; padding: 8px 16px; border-radius: 12px; border: none;
    color: rgba(255,255,255,0.86); background: transparent; font-size: 15px;
}}
#NavButton:hover {{ background: rgba(255,255,255,0.13); }}
#NavButton:checked {{ background: rgba(255,255,255,0.24); color: white; font-weight: 700; }}
#NavButton[tour="true"] {{ background: rgba(255,255,255,0.32); border: 2px solid white; color: white; font-weight: 800; }}
QPushButton#SideGear {{
    border-radius: 14px; border: 1px solid rgba(255,255,255,0.28); background: rgba(255,255,255,0.10);
    font-size: 18px; padding: 8px 12px; color: white;
}}
QPushButton#SideGear:hover {{ background: rgba(255,255,255,0.20); }}
QPushButton#SideGear:checked, QPushButton#SideGear[tour="true"] {{ background: rgba(255,255,255,0.32); border: 2px solid white; }}
#SideStat {{
    background: rgba(255,255,255,0.14); border-radius: 14px;
}}
#SideStatValue {{ font-size: 18px; font-weight: 800; }}
QPushButton#SideProfile {{
    text-align: left; padding: 10px 14px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.28);
    color: white; background: rgba(255,255,255,0.10); font-size: 15px; font-weight: 700;
}}
QPushButton#SideUpdate {{
    text-align: left; padding: 9px 14px; border-radius: 12px; border: none;
    background: {C['saffron']}; color: #4A2A00; font-weight: 800;
}}
QPushButton#SideUpdate:hover {{ background: #F6C562; }}
QPushButton#SideProfile:hover {{ background: rgba(255,255,255,0.20); }}
QPushButton#SideProfile[current="true"] {{ background: rgba(255,255,255,0.26); border-color: white; }}
#SideStatLabel {{ color: rgba(255,255,255,0.78); font-size: 12px; }}

/* ---------- Typo ---------- */
#H1 {{ font-size: 30px; font-weight: 800; }}
#H2 {{ font-size: 20px; font-weight: 800; }}
#H3 {{ font-size: 16px; font-weight: 700; }}
#Muted {{ color: {C['muted']}; }}
#Small {{ color: {C['muted']}; font-size: 12px; }}
#BigNumber {{ font-size: 26px; font-weight: 800; }}
#Emoji {{ font-size: 26px; }}

/* ---------- Cards ---------- */
#Card, #TopicCard {{
    background: {C['card']}; border: 1px solid {C['border']}; border-radius: 18px;
}}
#TopicCard:hover {{ border: 1px solid {C['accent']}; background: #FFFCFA; }}
#HeroCard {{
    border-radius: 20px; border: none;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #FFF1E6, stop:1 #FFE3CF);
}}
#Badge {{
    border-radius: 9px; padding: 3px 9px; font-size: 12px; font-weight: 800; color: white;
}}
#Chip {{
    border-radius: 9px; padding: 3px 9px; font-size: 12px; font-weight: 700;
}}

/* ---------- Buttons ---------- */
QPushButton {{ font-size: 14px; }}
QPushButton#Primary {{
    background: {C['accent']}; color: white; border: none; border-radius: 12px;
    padding: 12px 24px; font-size: 15px; font-weight: 700;
}}
QPushButton#Primary:hover {{ background: {C['accent_hover']}; }}
QPushButton#Primary:pressed {{ background: {C['accent_dark']}; }}
QPushButton#Primary:disabled {{ background: #EBCDC1; color: white; }}
QPushButton#Secondary {{
    background: white; color: {C['accent']}; border: 2px solid #F2D6C9; border-radius: 12px;
    padding: 10px 20px; font-size: 15px; font-weight: 700;
}}
QPushButton#Secondary:hover {{ border-color: {C['accent']}; background: {C['soft']}; }}
QPushButton#Secondary:disabled {{ color: #D9C4BA; border-color: #F3E7E0; }}
QPushButton#Ghost {{
    background: transparent; color: {C['muted']}; border: none; padding: 8px 10px;
    font-size: 14px; font-weight: 600; text-align: left;
}}
QPushButton#Ghost:hover {{ color: {C['accent']}; }}
QPushButton#Danger {{
    background: transparent; color: {C['bad']}; border: 1px solid #F2C9C9; border-radius: 10px;
    padding: 8px 14px; font-weight: 600;
}}
QPushButton#Danger:hover {{ background: {C['bad_bg']}; }}

QPushButton#Option {{
    background: white; border: 2px solid #EADFD3; border-radius: 14px;
    padding: 15px 18px; text-align: left; font-size: 17px;
}}
QPushButton#Option:hover {{ border-color: {C['accent']}; background: #FFF8F4; }}
QPushButton#Option[state="correct"] {{
    background: {C['ok_bg']}; border-color: {C['ok']}; color: #1C6A45; font-weight: 700;
}}
QPushButton#Option[state="wrong"] {{
    background: {C['bad_bg']}; border-color: {C['bad']}; color: #A12F2F;
}}
QPushButton#Option[state="dim"] {{ color: #B9AEA7; border-color: #F1EAE3; }}

QPushButton#Toggle {{
    background: white; border: 1px solid #EADFD3; border-radius: 14px;
    padding: 6px 14px; font-size: 13px; font-weight: 600; color: {C['muted']};
}}
QPushButton#Toggle:hover {{ border-color: #9DBDE3; color: #2B5C99; }}
QPushButton#Toggle:checked {{ background: #EAF2FB; border-color: #9DBDE3; color: #2B5C99; }}
#Translation {{
    background: #EAF2FB; color: #2B5C99; border-radius: 12px; padding: 10px 14px;
    font-size: 16px; font-style: italic;
}}
#TranslationSmall {{ color: #2B5C99; font-style: italic; }}

QPushButton#Key {{
    background: #F6EEE6; border: none; border-radius: 9px; min-width: 38px; min-height: 34px;
    font-size: 16px; font-weight: 600; color: #6B4B3A;
}}
QPushButton#Key:hover {{ background: #F0DFD1; }}
QPushButton#Key:pressed {{ background: #E8CDB9; }}

/* ---------- Inputs ---------- */
QLineEdit#Answer {{
    border: 2px solid #EADFD3; border-radius: 14px; padding: 12px 16px; font-size: 19px;
    background: white; selection-background-color: {C['accent']};
}}
QLineEdit#Answer:focus {{ border-color: {C['accent']}; }}
QLineEdit#Answer[state="correct"] {{ border-color: {C['ok']}; background: {C['ok_bg']}; }}
QLineEdit#Answer[state="wrong"] {{ border-color: {C['bad']}; background: {C['bad_bg']}; }}
QLineEdit#Answer[state="almost"] {{ border-color: {C['warn']}; background: {C['warn_bg']}; }}

/* ---------- Feedback ---------- */
#Feedback {{ border-radius: 16px; }}
#Feedback[kind="ok"] {{ background: {C['ok_bg']}; }}
#Feedback[kind="bad"] {{ background: {C['bad_bg']}; }}
#Feedback[kind="almost"] {{ background: {C['warn_bg']}; }}
#FeedbackTitle {{ font-size: 17px; font-weight: 800; }}

/* ---------- Progress ---------- */
QProgressBar {{
    background: #F1E8DF; border: none; border-radius: 5px; max-height: 10px; min-height: 10px;
    text-align: center; color: transparent;
}}
QProgressBar::chunk {{ background: {C['accent']}; border-radius: 5px; }}
QProgressBar[mastered="true"]::chunk {{ background: {C['ok']}; }}
QProgressBar#Thin {{ max-height: 6px; min-height: 6px; border-radius: 3px; }}
QProgressBar#Thin::chunk {{ border-radius: 3px; }}

/* ---------- Scroll ---------- */
QScrollArea {{ border: none; background: transparent; }}
QScrollArea > QWidget > QWidget {{ background: transparent; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 4px 2px; }}
QScrollBar::handle:vertical {{ background: #E3D6CA; border-radius: 3px; min-height: 40px; }}
QScrollBar::handle:vertical:hover {{ background: #D2BFAF; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}

QTextBrowser {{ border: none; background: transparent; }}

/* ---------- Wortschatz ---------- */
QPushButton#IconBtn {{
    background: transparent; border: none; font-size: 18px; padding: 2px 6px; border-radius: 8px;
}}
QPushButton#IconBtn:hover {{ background: #F6EEE6; }}
#Flashcard {{
    background: white; border: 1px solid {C['border']}; border-radius: 26px;
    border-bottom: 5px solid #EADBCD;
}}
QLineEdit#Search {{
    border: 2px solid #EADFD3; border-radius: 14px; padding: 11px 16px; font-size: 17px; background: white;
}}
QLineEdit#Search:focus {{ border-color: {C['accent']}; }}
QComboBox {{
    background: white; border: 1px solid #EADFD3; border-radius: 10px; padding: 7px 12px; min-width: 120px;
}}
QComboBox:hover {{ border-color: {C['accent']}; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox QAbstractItemView {{
    background: white; border: 1px solid #EADFD3; selection-background-color: {C['soft']};
    selection-color: {C['text']}; outline: none;
}}
QListWidget#RefList {{ border: none; background: transparent; outline: none; }}
QListWidget#RefList::item {{ padding: 6px 10px; border-radius: 8px; }}
QListWidget#RefList::item:hover {{ background: #FBF4EE; }}
QListWidget#RefList::item:selected {{ background: {C['soft']}; color: {C['text']}; }}
QListWidget#DictList {{
    background: white; border: 1px solid {C['border']}; border-radius: 16px; padding: 6px; font-size: 15px;
    outline: none;
}}
QListWidget#DictList::item {{ padding: 8px 10px; border-radius: 8px; }}
QListWidget#DictList::item:hover {{ background: #FBF4EE; }}
QListWidget#DictList::item:selected {{ background: {C['soft']}; color: {C['text']}; }}

/* ---------- Spiele ---------- */
#Feedback[kind="none"] {{ background: transparent; }}
#GameScore {{ font-size: 46px; font-weight: 900; color: {C['text']}; }}
#GameTimer {{
    font-size: 24px; font-weight: 800; min-width: 92px; qproperty-alignment: AlignCenter;
    background: white; border: 1px solid {C['border']}; border-radius: 12px; padding: 4px 12px;
}}
#GameTimer[warn="true"] {{ color: white; background: {C['bad']}; border-color: {C['bad']}; }}
#Hearts {{ font-size: 20px; }}
#Countdown {{ font-size: 140px; font-weight: 900; color: {C['accent']}; }}
QPushButton#BigChoice {{
    background: white; border: 2px solid #EADFD3; border-radius: 20px;
}}
QPushButton#BigChoice:hover {{ border-color: {C['accent']}; background: #FFF8F4; }}
QPushButton#BigChoice[state="correct"] {{ background: {C['ok_bg']}; border: 3px solid {C['ok']}; }}
QPushButton#BigChoice[state="wrong"] {{ background: {C['bad_bg']}; border: 3px solid {C['bad']}; }}
#ChoiceWord {{ font-size: 32px; font-weight: 800; background: transparent; }}
#ChoiceCaption {{ font-size: 13px; color: {C['muted']}; background: transparent; }}
#AnswerZone {{ background: white; border: 2px dashed #E3D3C4; border-radius: 18px; }}
#AnswerZone[state="correct"] {{ border: 2px solid {C['ok']}; background: {C['ok_bg']}; }}
#AnswerZone[state="wrong"] {{ border: 2px solid {C['bad']}; background: {C['bad_bg']}; }}
QPushButton#Tile {{
    background: white; border: 2px solid #E8D8C9; border-bottom-width: 4px; border-radius: 12px;
}}
QPushButton#Tile:hover {{ border-color: {C['accent']}; }}
QPushButton#Tile[placed="true"] {{ background: #FFF4EC; border-color: #F0C3AE; }}
#TileWord {{ font-size: 20px; font-weight: 700; background: transparent; }}
#TileNum {{ font-size: 11px; font-weight: 700; color: #B9A598; background: transparent; }}
QPushButton#ModeCard {{
    background: white; border: 2px solid #EADFD3; border-radius: 14px; padding: 12px 14px;
    text-align: left; font-size: 13px; color: {C['muted']};
}}
QPushButton#ModeCard:hover {{ border-color: {C['accent']}; }}
QPushButton#ModeCard:checked {{ border-color: {C['accent']}; background: {C['soft']}; color: {C['text']}; }}
QPushButton#ChipBtn {{
    background: #F6EEE6; border: none; border-radius: 15px; padding: 7px 14px; font-size: 13px;
    font-weight: 600; color: #6B4B3A;
}}
QPushButton#ChipBtn:hover {{ background: #F0DFD1; }}
QPushButton#ChipBtn:checked {{ background: {C['accent']}; color: white; }}
#RecordBig {{ font-size: 18px; font-weight: 800; color: {C['warn']}; padding: 6px; }}
#RecordBox {{ background: #FBF6F0; border-radius: 12px; }}
#ProfileCard {{ background: {C['card']}; border: 1px solid {C['border']}; border-radius: 18px; }}
#ProfileCard:hover {{ border: 1px solid {C['accent']}; background: #FFFCFA; }}
#ProfileCard[active="true"] {{ border: 2px solid {C['accent']}; background: {C['soft']}; }}
#NewProfileCard {{ border: 2px dashed #E3D3C4; border-radius: 18px; background: transparent; }}
#NewProfileCard:hover {{ border-color: {C['accent']}; background: {C['soft']}; }}
#NewProfilePlus {{ font-size: 44px; font-weight: 300; color: {C['accent']}; }}
#AvatarBig {{ font-size: 44px; }}
#AvatarHuge {{ font-size: 64px; }}
#ActiveChip {{
    background: {C['accent']}; color: white; border-radius: 10px; padding: 4px 10px;
    font-size: 12px; font-weight: 800;
}}
QPushButton#GhostDanger {{ background: transparent; border: none; color: {C['muted']}; padding: 6px 8px; }}
QPushButton#GhostDanger:hover {{ color: {C['bad']}; }}
QLineEdit#NameInput {{
    font-size: 20px; padding: 12px 16px; border: 2px solid {C['border']}; border-radius: 14px;
    background: white;
}}
QLineEdit#NameInput:focus {{ border-color: {C['accent']}; }}
#FieldError {{ color: {C['bad']}; font-weight: 600; }}
QPushButton#Avatar {{
    font-size: 28px; min-width: 54px; min-height: 54px; border-radius: 14px;
    border: 2px solid transparent; background: #F6EEE6;
}}
QPushButton#Avatar:hover {{ background: #F0DFD1; }}
QPushButton#Avatar:checked {{ border-color: {C['accent']}; background: white; }}
#DailyCount {{ color: {C['accent']}; font-weight: 800; }}
#DailyIcon {{ font-size: 22px; }}
#DailyTitle {{ font-size: 15px; font-weight: 700; }}
#DailyTitleDone {{ font-size: 15px; font-weight: 600; color: {C['muted']}; text-decoration: line-through; }}
#DailyDone {{
    background: {C['ok_bg']}; color: {C['ok']}; border-radius: 12px; padding: 10px 14px;
    font-size: 15px; font-weight: 800;
}}
QPushButton#BigListen {{
    background: {C['accent']}; color: white; border: none; border-radius: 30px; padding: 16px 34px;
    font-size: 20px; font-weight: 800;
}}
QPushButton#BigListen:hover {{ background: {C['accent_hover']}; }}
#ListenFeedback {{ background: #FBF6F0; border-radius: 12px; padding: 14px; font-size: 15px; }}
#PTile {{
    border: 2px solid #E6DAD0; border-radius: 10px; background: white;
    font-size: 26px; font-weight: 900; color: {C['text']};
}}
#PTile[state="filled"] {{ border-color: #B7ABA2; }}
#PTile[state="correct"] {{ background: {C['ok']}; border-color: {C['ok']}; color: white; }}
#PTile[state="present"] {{ background: {C['saffron']}; border-color: {C['saffron']}; color: white; }}
#PTile[state="absent"] {{ background: #B7ABA2; border-color: #B7ABA2; color: white; }}
QPushButton#PKey {{
    background: #EFE5DC; border: none; border-radius: 8px; font-size: 15px; font-weight: 800; color: {C['text']};
}}
QPushButton#PKey:hover {{ background: #E5D6C9; }}
QPushButton#PKey[state="correct"] {{ background: {C['ok']}; color: white; }}
QPushButton#PKey[state="present"] {{ background: {C['saffron']}; color: white; }}
QPushButton#PKey[state="absent"] {{ background: #CFC5BD; color: white; }}
#PMsg {{ color: {C['accent_dark']}; font-weight: 700; }}
#PHint {{ font-size: 18px; font-weight: 800; color: {C['accent']}; }}
#PDist {{ background: #CFC5BD; color: white; border-radius: 4px; padding: 2px 6px; font-weight: 800; }}
#PDist[today="true"] {{ background: {C['ok']}; }}
QPushButton#MemCard {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 {C['accent']}, stop:1 {C['accent_dark']});
    color: white; border: none; border-radius: 14px; font-size: 22px; font-weight: 800; padding: 8px;
}}
QPushButton#MemCard:hover {{ background: {C['accent_hover']}; }}
QPushButton#MemCard[state="up"][side="es"] {{
    background: #EAF2FB; color: #2B5C99; border: 2px solid #2B5C99; font-size: 16px;
}}
QPushButton#MemCard[state="up"][side="de"] {{
    background: #FFF4EC; color: #8A4A2A; border: 2px solid {C['accent']}; font-size: 16px;
}}
QPushButton#MemCard[state="matched"] {{
    background: {C['ok_bg']}; color: {C['ok']}; border: 2px solid {C['ok']}; font-size: 15px;
}}
#Toast {{
    background: {C['text']}; color: white; border-radius: 14px; padding: 12px 16px; font-size: 14px;
}}
#Toast[kind="success"] {{ background: #1F7A50; }}
#TourOverlay {{ background: rgba(30, 20, 15, 0.55); }}
#TourCard {{ background: {C['card']}; border-radius: 22px; }}
#TourText {{ font-size: 16px; color: {C['text']}; line-height: 140%; }}
#Question {{ font-size: 22px; font-weight: 700; }}
#QuestionBig {{ font-size: 24px; font-weight: 800; }}
#PhraseRow[odd="true"] {{ background: #FCF8F4; border-radius: 10px; }}
#PhraseEs {{ font-size: 17px; }}
#Bubble {{ border-radius: 16px; }}
#Bubble[side="left"] {{ background: #F1ECE6; }}
#Bubble[side="right"] {{ background: {C['soft']}; border: 1px solid #F3D9C8; }}
#BubbleWho {{ font-size: 12px; font-weight: 800; color: {C['accent_dark']}; }}
#BubbleEs {{ font-size: 17px; }}
QPushButton#IconBtnSmall {{ border: none; background: transparent; font-size: 15px; padding: 0 4px; }}
#InfoWord {{ font-size: 26px; font-weight: 900; color: {C['accent']}; }}
QPushButton#QOption {{
    text-align: left; padding: 10px 14px; border-radius: 12px; border: 1px solid {C['border']};
    background: white; font-size: 15px;
}}
QPushButton#QOption:hover {{ border-color: {C['accent']}; }}
QPushButton#QOption:checked {{ border: 2px solid {C['accent']}; background: {C['soft']}; }}
QPushButton#QOption[state="correct"] {{ border: 2px solid {C['ok']}; background: {C['ok_bg']}; color: {C['text']}; }}
QPushButton#QOption[state="wrong"] {{ border: 2px solid {C['bad']}; background: {C['bad_bg']}; color: {C['text']}; }}
QPushButton#QOption[state="dim"] {{ color: #B9AEA7; }}
#WeekDots {{ color: {C['accent']}; font-size: 18px; letter-spacing: 3px; }}
#Achievement {{ border-radius: 12px; background: #F6F1EC; }}
#Achievement[got="true"] {{ background: {C['ok_bg']}; }}
#AchIcon {{ font-size: 26px; }}
#SoonCard {{ border: 2px dashed #E3D3C4; border-radius: 18px; background: transparent; }}
#ResultScore {{ font-size: 96px; font-weight: 900; color: {C['accent']}; }}
#RecordBanner {{
    font-size: 20px; font-weight: 800; color: #7A4B00; border-radius: 14px; padding: 10px;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #FFE7A8, stop:1 #FFD27A);
}}
QMessageBox QLabel {{ font-size: 14px; }}
"""

LESSON_CSS = f"""
body {{ color: {C['text']}; font-size: 15px; }}
h2 {{ color: {C['text']}; font-size: 19px; font-weight: 800; margin-top: 18px; margin-bottom: 6px; }}
p {{ margin-top: 4px; margin-bottom: 8px; line-height: 145%; }}
li {{ margin-bottom: 4px; }}
th {{ font-size: 13px; }}
td {{ font-size: 15px; }}
"""


def scaled(css, factor):
    """Alle Schriftgrößen (px) in einem Stylesheet skalieren – für die Einstellung „Textgröße“."""
    import re
    if abs(factor - 1.0) < 0.01:
        return css
    return re.sub(r"font-size:\s*(\d+)px", lambda m: f"font-size: {round(int(m.group(1)) * factor)}px", css)


TEXT_SCALES = [("normal", "Normal", 1.0), ("large", "Groß", 1.15), ("xlarge", "Sehr groß", 1.3)]

