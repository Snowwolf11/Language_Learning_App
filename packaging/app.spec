# PyInstaller-Rezept: baut aus dem Quellcode ein eigenständiges Programm (Python ist dann eingebaut).
#   macOS:   dist/Hola Spanisch.app
#   Windows: dist/Hola Spanisch/Hola Spanisch.exe
# Aufruf (im Projektordner):  pyinstaller packaging/app.spec --noconfirm

import re
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules

ROOT = Path(SPECPATH).parent
NAME = "Hola Spanisch"
VERSION = re.search(r'VERSION = "([^"]+)"', (ROOT / "spanisch" / "version.py").read_text()).group(1)
ICON = str(ROOT / "packaging" / "icon.png")   # PyInstaller wandelt das PNG (mit Pillow) in .icns/.ico um

a = Analysis(
    [str(ROOT / "main.py")],
    pathex=[str(ROOT)],
    hiddenimports=collect_submodules("spanisch"),      # Übungsdateien werden dynamisch geladen
    excludes=["tkinter", "PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets", "PySide6.QtQuick",
              "PySide6.QtQml", "PySide6.Qt3DCore", "PySide6.QtMultimedia", "PySide6.QtPdf",
              "PySide6.QtCharts", "PySide6.QtDataVisualization", "PySide6.QtBluetooth"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name=NAME, console=False, icon=ICON,
          version=None)
coll = COLLECT(exe, a.binaries, a.datas, name=NAME)

if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name=f"{NAME}.app",
        icon=ICON,
        bundle_identifier="io.github.snowwolf11.languagelearningapp",
        info_plist={
            "CFBundleDisplayName": NAME,
            "CFBundleShortVersionString": VERSION,
            "CFBundleVersion": VERSION,
            "NSHighResolutionCapable": True,
            "LSApplicationCategoryType": "public.app-category.education",
        },
    )
