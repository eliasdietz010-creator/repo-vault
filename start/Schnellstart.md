---
typ: start
titel: Schnellstart
tags: [start]
---

# Schnellstart

Der Repo-Vault ist ein Ordner mit Anleitungen, Regeln und 18 geklonten Repos. Er funktioniert als Obsidian-Vault und als Wissensbasis für jede KI.

- **Lokal:** `D:\Freebuff Vault\Repo-Vault`
- **GitHub:** https://github.com/eliasdietz010-creator/repo-vault
- **Startseite:** [HOME.md](../HOME.md) · **Wege-Tabelle:** [INDEX.md](../INDEX.md)

## Als Mensch (Obsidian)

1. Obsidian öffnen. Der Vault `Repo-Vault` ist in der Vault-Auswahl eingetragen (unten links auf das Vault-Symbol klicken).
2. Startseite [HOME.md](../HOME.md) öffnen. Links springen zu den Themen.
3. Die Karte [Vault-Karte.canvas](Vault-Karte.canvas) zeigt alle Bereiche auf einen Blick.
4. Jede Themendatei hat oben Metadaten (Repo, Lizenz, Godot-Version) und unten einen fertigen **Prompt**.

## Als KI-Agent

1. [AGENTS.md](../AGENTS.md) lesen — Regeln.
2. [INDEX.md](../INDEX.md) lesen — Aufgabe suchen.
3. Themendatei lesen, dann im Zielprojekt arbeiten.
4. Prompt zum Starten: [PROMPTS.md](../PROMPTS.md), Abschnitt 1.

## In einem Chat ohne Dateizugriff

1. Prompt aus [PROMPTS.md](../PROMPTS.md) Abschnitt 1 kopieren.
2. Inhalt von `AGENTS.md` und `INDEX.md` in den Chat einfügen.
3. Die passende Themendatei hinterher einfügen (bei Bedarf die genannte Repo-Datei).
4. Aufgabe ausfüllen und senden. Kurzer System-Prompt: [PROMPTS.md](../PROMPTS.md), Abschnitt 6.

## Wo liegt was?

| Ich will … | Datei |
|---|---|
| Gras, Bäume, Meer, Wolken, Flüsse, Streuen, Physik | [world/00-Uebersicht.md](../world/00-Uebersicht.md) |
| Blender-Modelle bauen (Kontakt-Regel) | [blender/Form-und-Zusammenhalt.md](../blender/Form-und-Zusammenhalt.md) |
| 95 Blender-Skills | [blender/Skill-Paket.md](../blender/Skill-Paket.md) |
| KI in Blender oder Godot steuern | [blender/MifBlender.md](../blender/MifBlender.md) · [godot/Live-Editor.md](../godot/Live-Editor.md) |
| Shader- und Materialideen | [shaders/GLSL-Studien.md](../shaders/GLSL-Studien.md) |
| Optionale Extras (C++-Engine, Terrain, Partikel …) | [extras/00-Uebersicht.md](../extras/00-Uebersicht.md) |
| Ski-Spiel skigame: Plan, Regeln, Weltgenerierung | [extras/Ski-Game.md](../extras/Ski-Game.md) |
| Regeln für alle Projekte (Denkweise, Fehlersuche, Spielgefühl, Optik, Leistung) | [start/Regeln/00-Uebersicht.md](Regeln/00-Uebersicht.md) |
| Großer Bau-Prompt als Vorlage (Firnlicht) | [start/Regeln/Firnlicht-Bauprompt.md](Regeln/Firnlicht-Bauprompt.md) |
| Nachschlagen, welches Repo welchen Commit hat | [quellen/00-Repo-Liste.md](../quellen/00-Repo-Liste.md) |
| Ein neues Thema aufnehmen | [start/Pflege.md](Pflege.md) |

## Was ist wo gespeichert?

- **Notizen, Regeln, Prompts, Obsidian-Konfiguration** — in diesem Ordner und auf GitHub.
- **Quellcode der 18 Repos** — nur lokal unter `repos/<Name>/`. Nicht auf GitHub (fremder Code, mehrere GB).
- **Sicherung der alten Vault-Fassung (20.12.2026)** — `D:\Freebuff Vault\.backup-Repo-Vault-2026-12-20` (nur Notizen, ohne Klone).

## Prüfen, ob alles stimmt

```bash
python start/pruefen.py
```

Das Skript prüft Frontmatter, relative Links, den Abschnitt `Prompt` in jeder Themendatei, die Quellen-Notizen, die JSON-Dateien von Obsidian und die Vault-Karte.
