# Entwickler-Dokumentation

Technische Infos für alle, die an der App mitarbeiten. (Die Anleitung für Lernende steht in der [README](README.md).)

## Aus dem Quellcode starten

```bash
pip install -r requirements.txt
python3 main.py
```
Auf dem Mac geht auch ein Doppelklick auf `Spanisch starten.command`.

## Neue Version veröffentlichen

1. Versionsnummer in `spanisch/version.py` erhöhen (z. B. `1.0.1`).
2. Committen und pushen.
3. Tag setzen und pushen:
   ```bash
   git tag v1.0.1
   git push origin v1.0.1
   ```
4. GitHub Actions (`.github/workflows/release.yml`) baut die Mac- und Windows-Version, testet, ob sie starten,
   und veröffentlicht sie als Release. Die App zeigt allen ein „✨ Neue Version“ in der Seitenleiste.

Probe-Build ohne Release: auf GitHub unter *Actions → Build & Release → Run workflow*.

## Daten & Kompatibilität

- Profile und Fortschritt liegen **außerhalb** des Programms (siehe `spanisch/storage.py`):
  macOS `~/Library/Application Support/LanguageLearningApp/`, Windows `%APPDATA%\LanguageLearningApp\`.
  `profiles.json` = Liste der Profile, `profiles/<id>.json` = Fortschritt, `backups/` = Sicherungen vor Migrationen.
- Profildateien haben ein `schema`. **Änderst du das Datenformat**, erhöhe `storage.SCHEMA` und schreibe eine
  Migration in `storage.MIGRATIONS` – alte Dateien werden beim Laden automatisch umgewandelt (mit Sicherung).
- Neue Felder brauchen keine Migration: fehlende Felder bekommen in `progress._default()` ihren Standardwert.
- **Aufgaben-IDs** werden aus Lektion + Aufgabentext gebildet (`ser_estar:3f9a1c2b`). Aufgaben dürfen also
  umsortiert und ergänzt werden; ändert sich der Text einer Aufgabe, verliert sie nur ihren Eintrag im Fehlertraining.
- Fortschritt liegt pro Kurs unter `courses.<kurs>` (Spanisch = `es`). Eine neue Sprache bekommt einen eigenen
  Schlüssel – Profile und vorhandener Fortschritt bleiben unberührt.
- Umgebungsvariablen: `LLA_DATA_DIR` (anderer Datenordner, z. B. für Tests), `LLA_NO_UPDATE_CHECK=1`,
  `LLA_SELFTEST=1` (startet, meldet die geladenen Inhalte und beendet sich – nutzt der Build-Test).

## Funktionen

- **35 Lektionen** (A1–A2–B1–B2) mit **über 2.400 Übungen** – die wichtigsten Themen haben am meisten
  - A1: Artikel, Plural & Adjektive, Possessiv & Demonstrativ, Präsens, Fragen stellen, Zahlen/Uhrzeit/Datum, ser/estar, hay/estar, unregelmäßige Verben, gustar
  - A2: Reflexive Verben, Verlaufsform, Präpositionen & persönliches a, Objektpronomen, jemand/niemand, Vergleiche, Perfecto, Futuro, Indefinido, Imperfecto
  - B1: Indefinido vs. Imperfecto, Verbalperiphrasen, por/para, Relativsätze, Imperativ, Subjuntivo, Condicional
  - B2: Plusquamperfekt & Vermutungen, Subjuntivo imperfecto, Subjuntivo perfecto, si-Sätze, Indikativ oder Subjuntivo?, Indirekte Rede, Passiv & se, „werden“
- **Heute lernen**: Tagesplan auf der Startseite (fällige Vokabeln, Fehler, Auffrischen, neue Lektion, neue Wörter, Hörtraining); +20 XP, wenn alles geschafft ist
- **Auffrischen**: gemeisterte Lektionen kommen nach 3 / 7 / 21 / 60 / 120 Tagen kurz wieder (Spaced Repetition für Grammatik)
- **🎧 Hörtraining**: 1.600 Sätze (Stufe 1–5) als Diktat oder Verständnisfrage, normal und langsam (Systemstimme von macOS bzw. Windows)
- **📊 Statistik**: Aktivitätskalender, XP pro Tag, Schwachstellen, Wortschatz-Boxen, Spiele-Rekorde
- Konjugationstabellen, Beispiele und Kästen „Deutsch vs. Spanisch“ zu typischen Fehlern
- Übungsrunden à 12 Aufgaben (eigene Fehler zuerst): Multiple Choice und Lückentexte, mit Akzent-Tasten (á é í ó ú ñ ü ¿ ¡)
- Button **🇩🇪 Übersetzung** in jeder Aufgabe (bleibt gespeichert); bei deutschen Aufgaben gibt es Vokabelhilfe
- Sofortiges Feedback mit Erklärung; fehlt nur ein Akzent, gibt es „Fast richtig“
- **Fortschritt**: XP, Tagesserie, gemeisterte Themen (ab 80 %), Wochenübersicht
- **Profile**: mehrere Lernende auf einem Rechner – nur Name und Bild, kein Passwort. Jedes Profil hat eigenen
  Fortschritt, eigene Rekorde und Wörter. Wechseln, anlegen, bearbeiten und löschen über den Profil-Knopf unten
  in der Seitenleiste. „Fortschritt zurücksetzen“ betrifft nur das aktive Profil.
- **Fehlertraining**: falsche Antworten werden gesammelt und gezielt wiederholt
- **Gemischtes Quiz** pro Niveau
- **📖 Wortschatz**: 3.003 Wörter in 10 Stufen und 200 Themen-Lektionen
  - Karteikarten (Artikel farbig: blau = männlich, rot = weiblich) mit Aussprache (Systemstimme)
  - Lektionstest: erst Multiple Choice, dann selbst schreiben – ab 80 % gelernt
  - Wiederholung mit Spaced Repetition (nach 1, 3, 7, 21, 60 Tagen)
  - Wörterbuch: Suche in beide Richtungen, Filter, ⭐ Meine Wörter, Konjugationstabellen
  - Beispielsätze für die Stufen 1–5 (1.619 Sätze mit Übersetzung)
- **🎮 Spiele** (Rush-Prinzip: Punkte = richtige Antworten, 3 Fehler = Ende, Rekorde je Modus):
  - ⚡ **Blitz-Duell** – zwei Formen, eine richtig (ser/estar, por/para, Indefinido/Imperfecto, Subjuntivo …), Tasten ← / →
  - 🏃 **Konjugations-Sprint** – Verb + Person + Zeit → Form tippen (63 Verben, 7 Zeiten)
  - 🧩 **Satz-Baumeister** – Wörter in die richtige Reihenfolge bringen (Pronomen, Verneinung …)
  - 🔤 **Vokabel-Jagd** – 3.000 Wörter & Redewendungen (Stufe 1–10), 5 Antworten, beide Richtungen; je weiter, desto schwerer
  - Modi: ⏱ 3 Minuten oder ♾ Überleben
  - 🟩 **Palabra del día** – jeden Tag ein Wort mit 5 Buchstaben erraten (600 Lösungswörter, Tipp-Funktion, Übungsrunden)
  - 🃏 **Memory** – Paare aus Spanisch und Deutsch, 6/8/10 Paare, vier Schwierigkeiten inkl. „Meine Wörter“
  - 🧠 Gedächtnis über Runden: zuletzt falsch beantwortete Aufgaben kommen deutlich öfter
    (Faktor 6, im Sprint 15, in der Vokabel-Jagd 25), richtig beantwortete seltener –
    je öfter richtig, desto seltener (halbiert pro richtiger Antwort, nie ganz ausgeschlossen)

- **🧭 Einstufungstest** (spanisch/placement.py): Grammatik je Niveau 5 Fragen (≥ 4 = bestanden, < 3 = Abbruch),
  dann Wortschatz-Stufen; markiert Lektionen als gemeistert (`placed`) und setzt `vocab_start`
- **💬 Alltag** (spanisch/situations/): 20 Situationen, Format in `data_*.py` (`## id | Emoji | Titel | Niveau | Beschreibung`,
  `P | es | de`, `D | Sprecher | es | de`)
- **📰 Lesen** (spanisch/reading/): 18 Texte (`texts_a.py`, `texts_b.py`), Glossare in `gloss_extra.py`;
  `reading.unresolved(text)` muss für jeden Text leer sein (jedes Wort hat eine Erklärung)
- **🔎 Nachschlagen** (spanisch/grammar_ref.py): alle Grammatik-Abschnitte mit Volltextsuche
- **📋 Verbtabellen** (spanisch/vocab/verb_tables.py, 617 Verben): **automatisch erzeugt** von
  `tools/build_verb_tables.py` – eigener Regelgenerator (`tools/verbgen.py`) wird Form für Form mit der
  unabhängigen Bibliothek *verbecc* verglichen; nur übereinstimmende bzw. einzeln geprüfte Verben
  (`REVIEWED`, `MANUAL_OK`) kommen in die Datei. verbecc wird nur zum Erzeugen gebraucht, nicht in der App:
  `pip install --target /tmp/vbc verbecc && PYTHONPATH=/tmp/vbc:. python tools/build_verb_tables.py --write`
- **⚙️ Einstellungen** (settings_page.py), **Tour** (tour.py), **Erfolge** (achievements.py), Töne (sounds.py)

### Tastatur
`1`–`4` Antwort wählen · `Enter` prüfen / weiter · `T` Übersetzung ein/aus · `Esc` Übung beenden

## Struktur

```
main.py                  Startpunkt
spanisch/content.py      Lektionen & Grundübungen
spanisch/extra_a1/a2/b1.py  weitere Übungen je Niveau (hier neue Übungen ergänzen)
spanisch/content_b2.py   B2-Lektionen mit Übungen (inkl. Übersetzungen)
spanisch/content_new.py  weitere Lektionen (werden zwischen die bestehenden einsortiert)
spanisch/more/           Zusatzübungen im Kompaktformat, eine Datei pro Lektion (Format: spanisch/exdsl.py)
spanisch/storage.py      Speicherort, Datenformat (schema), Migrationen, Sicherungen
spanisch/progress.py     Fortschritt eines Profils
spanisch/profiles.py     Profilverwaltung, Export/Import
spanisch/version.py      Versionsnummer · spanisch/updates.py: Update-Hinweis
packaging/               Build-Rezept (PyInstaller), Windows-Installer, Icon, Release-Text
spanisch/profile_pages.py  Seiten „Wer lernt gerade?“ und Profil anlegen/bearbeiten
spanisch/daily.py        Tagesplan „Heute lernen“
spanisch/placement.py    Einstufungstest · spanisch/settings_page.py, tour.py, achievements.py, sounds.py
spanisch/situations/     Alltagssituationen · spanisch/reading/: Lesetexte · spanisch/grammar_ref.py: Nachschlagen
tools/                   Erzeugung & Prüfung der Verbtabellen (nicht Teil der App)
spanisch/listening.py    Hörtraining
spanisch/stats.py        Statistik-Seite
spanisch/games/extra_pages.py  Palabra del día & Memory (Wortlisten: games/palabra_words.py)
spanisch/views.py        Seiten: Start, Lektionen, Quiz, Ergebnis, Training
spanisch/widgets.py      UI-Bausteine (Karten, Diagramme, Badges)
spanisch/theme.py        Farben & Stylesheet
spanisch/vocab/          Wortschatz: Lektionen, Karteikarten, Wiederholung, Wörterbuch
                         (topics.py = Themen, examples_*.py = Beispielsätze)
spanisch/games/          Spiele (neues Spiel: GameDef + RushGame schreiben, in games/__init__.py eintragen;
                         Wortschatz: games/vocab_data.py + vocab_more_*.py)
```

Neue Übungen am einfachsten als Zeile in der passenden Datei unter `spanisch/more/`, z. B.
`G | Yo ___ en Madrid. (vivir) | vivo | Erklärung | Übersetzung` oder `M | Frage | *richtig ; falsch | Erklärung | Übersetzung`.
