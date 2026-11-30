"""Mini-Spiele. Neues Spiel hinzufügen: GameDef + RushGame-Unterklasse
schreiben und hier in GAMES eintragen – der Spiele-Tab zeigt es automatisch."""

from .blitz import Blitz
from .sprint import Sprint
from .puzzle import Puzzle
from .vocab import Vocab

GAMES = [Blitz, Sprint, Puzzle, Vocab]
GAME_BY_KEY = {g.key: g for g in GAMES}
