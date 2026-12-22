# AGENTS.md — Regeln für jede KI

Dieser Ordner ist der **Repo-Vault**: eine gemeinsame Wissensbasis für Godot-Welten, Vegetation, Blender, Shader und Live-Editoren. Diese Datei gilt für jede KI und jeden Agenten (Freebuff, Codex, Claude, Gemini, Cursor, Copilot, Windsurf, Cline und andere). Werkzeugspezifische Dateien wie `CLAUDE.md`, `GEMINI.md` oder `.cursor/rules/` verweisen nur hierher.

- **Pfad:** `D:\Freebuff Vault\Repo-Vault`
- **GitHub:** https://github.com/eliasdietz010-creator/repo-vault
- **Startseite (Obsidian):** [HOME.md](HOME.md)

## In 5 Schritten arbeiten

1. **Regeln lesen** — diese Datei.
2. **Weg suchen** — [INDEX.md](INDEX.md): Zeile für die Aufgabe. Für Bau- und Spielaufgaben in allen Projekten zuerst die universellen [Regeln](start/Regeln/00-Uebersicht.md) lesen.
3. **Themendatei lesen** — vollständig, bevor du baust, installierst oder etwas behauptest.
4. **Quelle prüfen** — bei Bedarf die genannte Datei im Klon unter `repos/<Name>/` lesen.
5. **Umsetzen, prüfen, melden** — im Zielprojekt die echte Datei ändern, Ergebnis prüfen, Quelle nennen.

## Harte Regeln

- **Nichts erfinden.** Parameter, Dateinamen, Versionen und Grenzen nur aus dem Vault oder aus dem Repo. Wenn etwas fehlt: nachlesen oder sagen, dass es fehlt.
- **Vault zuerst.** Prüfe immer zuerst, ob eine Themendatei die Aufgabe abdeckt. Wenn keine Zeile in `INDEX.md` passt: sagen, dass der Vault die Aufgabe nicht abdeckt. Keine Lösung erfinden.
- **Nichts ohne Auftrag ändern.** Nichts installieren, aktivieren, in ein Spiel einbauen oder eine Engine wechseln, was der Nutzer nicht verlangt. Vorhandene Dateien im Zielprojekt zuerst lesen.
- **Extras sind optional.** Dateien in `extras/` nur lesen und nennen, wenn die Aufgabe genau dazu passt oder der Nutzer es verlangt. Nicht aufdrängen.
- **Quelle nennen.** Bei jeder Übernahme: Repo, Dateipfad, Lizenz (siehe [start/Quellen-und-Lizenzen.md](start/Quellen-und-Lizenzen.md)).
- **Versionen prüfen.** Godot-Versionen beachten: Brandung läuft auf Godot 4.3. Übersicht: [start/Godot-Versionen.md](start/Godot-Versionen.md).
- **Prüfen, nicht behaupten.** Build, Test oder Sichtprüfung. Nichts als fertig melden, was nicht geprüft ist. Wenn ein Check nicht lief, das sagen.
- **Keine Secrets.** Tokens, Schlüssel und Passwörter nie in Dateien, Commits oder Chat kopieren.
- **`repos/` ist fremder Code.** Nur lesen, nicht ändern, nicht committen. Der Ordner ist aus Git ausgenommen und liegt nicht auf GitHub.
- **Sprache:** Antworte in der Sprache des Nutzers. Kurz, direkt, aktiv.

## Ergebnisformat

Am Ende jeder Aufgabe:

- **Gemacht:** was geändert wurde, in einem Satz.
- **Quelle:** Repo, Dateipfad, Lizenz der übernommenen Teile.
- **Geprüft:** welcher Check lief und mit welchem Ergebnis; was nicht geprüft wurde.
- **Offen:** fehlende Infos oder nächste Schritte.

## Aufbau

| Ort | Inhalt |
|---|---|
| [INDEX.md](INDEX.md) | Wege-Tabelle Aufgabe → Datei |
| [PROMPTS.md](PROMPTS.md) | fertige Prompts, universell und je Thema |
| `start/` | Schnellstart, Arbeitsweise, Godot-Versionen, Quellen, Pflege, Vorlage, Vault-Karte |
| `start/Regeln/` | universelle Regeln für alle Projekte (Denkweise, Fehlersuche, Spielgefühl, Optik und Leistung) und Firnlicht-Bauprompt |
| `world/` | Gras, Bäume, Ozean, Wolken, Flüsse, Streuen, Physik |
| `blender/` | Form und Zusammenhalt, Skill-Paket, MifBlender |
| `shaders/` | GLSL-Studien |
| `godot/` | Godot-Editor live (MCP) |
| `extras/` | optionale Zusatz-Repos und eigenes Extra (Ski-Game) |
| `quellen/` | Repo-Liste, Commits, Lizenzen, Notiz je Repo |
| `repos/` | lokale Klone (nicht auf GitHub) |

## Pflege

- Neue Themen: Datei in den passenden Ordner (`world/`, `blender/`, `shaders/`, `godot/`, `extras/`), Zeile in [INDEX.md](INDEX.md), Notiz in `quellen/`, Prompt in die Datei. Vorlage: [start/Vorlagen/Thema.md](start/Vorlagen/Thema.md). Ablauf: [start/Pflege.md](start/Pflege.md).
- Eigene Extras ohne Repo: Datei in `extras/` mit `eigen: true`; sie brauchen keine Quellen-Notiz und keinen Klon. Ablauf: [start/Pflege.md](start/Pflege.md).
- Keine neuen Einzel-Skills. Der Vault ist der eine Skill; `INDEX.md` ist die Wege-Tabelle.
- Jede Themendatei hat YAML-Frontmatter, relative Markdown-Links, Quellenangabe und einen Abschnitt `## Prompt`. Eigene Extras ohne Repo (`eigen: true`) haben keine Quellen-Notiz und nennen ihre Quellen in der Datei.

## Quick rules (English)

- Read `AGENTS.md` and `INDEX.md` first, then read the matching topic note completely.
- Use only values, paths and versions that exist in the vault or in `repos/`. Never invent parameters.
- Do not install, enable or change anything the user did not ask for. Read existing files before editing.
- `extras/` is optional; use it only when the task fits exactly.
- Always cite repo, file path and license. State what you checked and what you did not check.
- If the vault does not cover the task, say so.
