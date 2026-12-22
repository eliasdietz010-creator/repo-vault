# Repo-Vault

Gemeinsame Wissensbasis für Menschen und KI-Agenten: Godot-Welten, Blender, Shader, Godot-Editor und optionale Extras. Jede Anleitung nennt Quelle, Lizenz, Stand und Grenzen.

- **GitHub:** https://github.com/eliasdietz010-creator/repo-vault
- **Lokal:** `D:\Freebuff Vault\Repo-Vault` (gleichzeitig Obsidian-Vault)
- **Stand:** 22.12.2026 · 18 Repos (11 Standard, 7 Extras) · 1 eigenes Extra (Ski-Game) · universelle Regeln + Firnlicht-Bauprompt

## In 30 Sekunden

| Wer | Einstieg |
|---|---|
| Mensch in Obsidian | Vault öffnen, Startseite ist [HOME.md](HOME.md) |
| KI-Agent | [AGENTS.md](AGENTS.md) lesen (Regeln), dann [INDEX.md](INDEX.md) (Wege-Tabelle) |
| Schnell starten | [PROMPTS.md](PROMPTS.md) — fertige Prompts zum Kopieren |
| Neues Thema anlegen | [start/Pflege.md](start/Pflege.md) |
| Regeln für alle Projekte | [start/Regeln/00-Uebersicht.md](start/Regeln/00-Uebersicht.md) — Denkweise, Fehlersuche, Spielgefühl, Optik und Leistung, Firnlicht-Bauprompt |

## Aufbau

| Ordner / Datei | Inhalt |
|---|---|
| `HOME.md` | Startseite und Karte des Vaults (Obsidian) |
| `AGENTS.md` | Verbindliche Regeln für jede KI (eine Quelle für alle Werkzeuge) |
| `INDEX.md` | Wege-Tabelle: Aufgabe → Themendatei |
| `PROMPTS.md` | Universelle Prompts und Übersicht aller Themen-Prompts |
| `CLAUDE.md`, `GEMINI.md`, `SKILL.md`, `.cursor/`, `.github/`, `.clinerules`, `.windsurfrules`, `llms.txt` | Kurze Verweise auf `AGENTS.md` und `INDEX.md` für die jeweilige KI |
| `start/` | Schnellstart, Arbeitsweise, Godot-Versionen, Quellen und Lizenzen, Pflege, Vault-Karte, Vorlage |
| `start/Regeln/` | Universelle Regeln für alle Projekte und der Firnlicht-Bauprompt als Vorlage |
| `world/` | Gras, Bäume, Ozean, Wolken, Flüsse, Streuen, Physik |
| `blender/` | Form und Zusammenhalt, 95-Skill-Paket, MifBlender |
| `shaders/` | GLSL-Studien als Vorlage |
| `godot/` | Godot-Editor live steuern (MCP) |
| `extras/` | 7 optionale Zusatz-Repos und 1 eigenes Extra (Ski-Game) — nur bei passender Aufgabe |
| `quellen/` | Repo-Liste mit Commits und Lizenzen, je Repo eine kurze Quellen-Notiz, `COMMITS.txt` |
| `repos/` | Lokale Klone der 18 Repos (nicht auf GitHub, siehe unten) |

## KI-Anbindung

`AGENTS.md` ist die einzige Regelquelle. Die übrigen Dateien sind kurze Zeiger darauf:

- **Codex, Freebuff, Cursor, Copilot (Coding Agent), Windsurf, Cline und andere:** lesen `AGENTS.md` am Projektanfang.
- **Claude Code:** liest `CLAUDE.md` (importiert `AGENTS.md`).
- **Gemini CLI:** liest `GEMINI.md`.
- **GitHub Copilot Chat:** liest `.github/copilot-instructions.md`.
- **Cursor:** liest `.cursor/rules/repo-vault.mdc` (immer aktiv).
- **Skill-Systeme:** `SKILL.md` (Frontmatter `name: repo-vault`).
- **Andere Chats ohne Dateizugriff:** Inhalt von `AGENTS.md` und `INDEX.md` einfügen oder den Start-Prompt aus `PROMPTS.md` nutzen.

## Repos unter `repos/`

Die 18 Klone sind fremder Quellcode und deshalb **nicht** Teil dieses GitHub-Repos (zusammen mehrere GB, u. a. WickedEngine). Lokal liegen sie unter `repos/<Name>/` als flache Klone (`--depth 1`). Commits, Lizenzen und Links stehen in [quellen/00-Repo-Liste.md](quellen/00-Repo-Liste.md).

Klon neu holen (Beispiel, Commit aus der Liste):

```bash
git init repos/<Name>
git -C repos/<Name> remote add origin <Repo-URL>
git -C repos/<Name> fetch --depth 1 origin <Commit>
git -C repos/<Name> checkout FETCH_HEAD
```

## Herkunft und Lizenzen

Die Themendateien sind eigene Zusammenfassungen und Anleitungen. Der Quellcode unter `repos/` und alle Zitate daraus gehören den jeweiligen Autorinnen und Autoren und stehen unter deren Lizenz (überwiegend MIT; Recast: Zlib; MifBlender: eigenes Lizenzmodell; Effekseer: mehrere Lizenzdateien). Details je Repo in `quellen/` und `extras/`.

## Regeln in einem Satz

Nichts erfinden, nichts ohne Auftrag installieren, Quelle nennen, Ergebnis prüfen, Extras nur bei Bedarf. Vollständig in [AGENTS.md](AGENTS.md).
