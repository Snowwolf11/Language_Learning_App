"""Zusatzübungen im Kompaktformat (siehe ``spanisch/exdsl.py``).

Jede Datei enthält RAW mit Abschnitten „## topic_id“. Neue Dateien hier in
FILES eintragen.
"""

import importlib

from ..exdsl import parse

FILES = [
    "a1_artikel", "a1_adjektive", "a1_posesivos", "a1_presente", "a1_fragen", "a1_zahlen",
    "a1_ser_estar", "a1_hay_estar", "a1_irregular", "a1_gustar",
    "a2_reflexiv", "a2_gerundio", "a2_praeposiciones", "a2_objekt", "a2_indefinidos", "a2_vergleich",
    "a2_perfecto", "a2_futuro", "a2_indefinido", "a2_imperfecto",
    "b1_indef_imperf", "b1_perifrasis", "b1_por_para", "b1_relativ",
    "b1_imperativ", "b1_subjuntivo", "b1_condicional",
    "b2_pluscuamperfecto", "b2_subj_imperfecto", "b2_subj_perfecto", "b2_si_saetze", "b2_ind_subj",
    "b2_indirekte_rede", "b2_passiv_se", "b2_verbos_cambio",
    "topup",
]

MORE = {}
for _name in FILES:
    _mod = importlib.import_module(f".{_name}", __name__)
    for _tid, _items in parse(_mod.RAW, _name).items():
        MORE.setdefault(_tid, []).extend(_items)
