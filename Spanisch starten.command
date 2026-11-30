#!/bin/bash
# Doppelklick im Finder startet die App.
cd "$(dirname "$0")"
PY=python3
[ -x "$HOME/opt/anaconda3/bin/python3" ] && PY="$HOME/opt/anaconda3/bin/python3"
if ! "$PY" -c "import PySide6" 2>/dev/null; then
  echo "PySide6 wird installiert ..."
  "$PY" -m pip install -r requirements.txt
fi
"$PY" main.py
