---
typ: start
titel: PROMPTS — fertige Prompts für jede KI
tags: [start, prompt]
---

# PROMPTS — fertige Prompts

Diese Sammlung macht den Vault in jedem KI-Chat nutzbar — mit und ohne Dateizugriff. Jeder Prompt folgt demselben Muster: **Lesen → Aufgabe → Grenzen → Prüfen → Melden**.

- [AGENTS.md](AGENTS.md) — verbindliche Regeln
- [INDEX.md](INDEX.md) — Wege-Tabelle Aufgabe → Datei
- **Regeln für alle Projekte:** [start/Regeln/00-Uebersicht.md](start/Regeln/00-Uebersicht.md) — Denkweise, Fehlersuche, Spielgefühl, Optik und Leistung; dazu der [Firnlicht-Bauprompt](start/Regeln/Firnlicht-Bauprompt.md).

## 1. Universeller Start-Prompt

Für jede Aufgabe. In Chats mit Dateizugriff einfügen und „Meine Aufgabe“ ausfüllen. In Chats ohne Dateizugriff vorher `AGENTS.md`, `INDEX.md` und die passende Themendatei in den Chat kopieren.

```text
Du arbeitest mit dem Repo-Vault unter D:\Freebuff Vault\Repo-Vault.

1. Lies AGENTS.md (Regeln) und INDEX.md (Wege-Tabelle).
2. Suche die Zeile für meine Aufgabe und lies die genannte Themendatei vollständig.
3. Nutze nur Werte, Pfade und Versionen aus dem Vault oder aus repos/. Erfinde nichts.
4. Installiere oder ändere nichts, was ich nicht verlangt habe. Extras in extras/ nur, wenn sie genau passen.
5. Prüfe dein Ergebnis (Build, Test oder Sichtprüfung).
6. Antworte kurz: Gemacht, Quelle (Repo, Dateipfad, Lizenz), Geprüft, Offen.

Meine Aufgabe: <hier eintragen>
Zielprojekt: <Ordner, Godot-Version, falls bekannt>
```

## 2. Bausteine für eigene Prompts

| Baustein | Gute Formulierung | Warum |
|---|---|---|
| Einstieg | „Nutze den Repo-Vault unter `D:\Freebuff Vault\Repo-Vault`. Lies AGENTS.md, INDEX.md und dann `<Datei>`.“ | Die KI liest Regeln und Route, bevor sie arbeitet. |
| Aufgabe | Ein Satz, ein Ziel: „Setze … um“ oder „Prüfe, ob …“ | Mehrere Ziele auf einmal verwässern das Ergebnis. |
| Ziel | „In meinem Godot-4.3-Projekt unter `…`“ | Die KI prüft die Version und ändert die richtige Datei. |
| Grenzen | „Nur belegte Werte. Nichts installieren. Vorhandene Dateien zuerst lesen.“ | Verhindert erfundene Werte und ungefragte Änderungen. |
| Prüfung | „Prüfe mit Build/Test/Sichtprüfung und sag, was du nicht prüfen konntest.“ | Fertig ist nur, was geprüft wurde. |
| Ergebnis | „Nenne Gemacht, Quelle (Repo, Dateipfad, Lizenz), Geprüft, Offen.“ | Einheitliches, prüfbares Format. |

## 3. Themen-Prompts

Jeder Prompt steht im Abschnitt **Prompt** der jeweiligen Themendatei. Einfach öffnen, kopieren, „Aufgabe“ anpassen.

### Weltgenerierung
| Thema | Prompt in | Repo |
|---|---|---|
| Gras, Wind, Tile-LOD | [world/Gras.md → Prompt](world/Gras.md#prompt) | GodotGrass |
| Bäume, Presets, GLB-Export | [world/Baeume.md → Prompt](world/Baeume.md#prompt) | Cosmo Tree Gen |
| Ozean, Schaum, Gischt | [world/Ozean.md → Prompt](world/Ozean.md#prompt) | GodotOceanWaves |
| Wolken, Himmel | [world/Wolken.md → Prompt](world/Wolken.md#prompt) | Sunshine Clouds 2 |
| Flüsse, Flowmap, Schaum | [world/Fluesse.md → Prompt](world/Fluesse.md#prompt) | Waterways |
| Pflanzen streuen | [world/Streuen.md → Prompt](world/Streuen.md#prompt) | Spatial Gardener |
| Physik, Flüssigkeiten | [world/Physik.md → Prompt](world/Physik.md#prompt) | Godot Rapier |

### Blender, Shader, Godot
| Thema | Prompt in | Repo / Regel |
|---|---|---|
| Blender-Form, Material, Kontakt | [blender/Form-und-Zusammenhalt.md → Prompt](blender/Form-und-Zusammenhalt.md#prompt) | Projektregel |
| 95 Blender-Skills | [blender/Skill-Paket.md → Prompt](blender/Skill-Paket.md#prompt) | blender-skills |
| KI live in Blender | [blender/MifBlender.md → Prompt](blender/MifBlender.md#prompt) | MifBlender |
| Shader und Materialstudien | [shaders/GLSL-Studien.md → Prompt](shaders/GLSL-Studien.md#prompt) | glsl-studies |
| KI live im Godot-Editor | [godot/Live-Editor.md → Prompt](godot/Live-Editor.md#prompt) | Godot AI |

### Extras (nur bei passender Aufgabe)
| Thema | Prompt in | Repo |
|---|---|---|
| C++-Engine, Rendering-Vorlage | [extras/WickedEngine.md → Prompt](extras/WickedEngine.md#prompt) | WickedEngine |
| C++-Physik, Jolt-Verhalten | [extras/JoltPhysics.md → Prompt](extras/JoltPhysics.md#prompt) | Jolt Physics |
| Prozedurale PBR-Texturen | [extras/Material-Maker.md → Prompt](extras/Material-Maker.md#prompt) | Material Maker |
| Navmesh und Wegfindung | [extras/Recast-Navigation.md → Prompt](extras/Recast-Navigation.md#prompt) | Recast Navigation |
| C++-Skelettanimation | [extras/ozz-animation.md → Prompt](extras/ozz-animation.md#prompt) | ozz-animation |
| Großes Terrain in Godot 4.5+ | [extras/Terrain3D.md → Prompt](extras/Terrain3D.md#prompt) | Terrain3D |
| Partikel-Editor und Runtime | [extras/Effekseer.md → Prompt](extras/Effekseer.md#prompt) | Effekseer |
| Ski-Spiel planen und bauen, Weltgenerierung | [extras/Ski-Game.md → Prompt](extras/Ski-Game.md#prompt) | Eigenes Extra (kein Repo) |

## 4. Prompt: Extras prüfen (wenn der Standardweg nicht reicht)

```text
Nutze den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies AGENTS.md und INDEX.md. Prüfe zuerst, ob eine Standard-Themendatei (world/, blender/, shaders/, godot/) meine Aufgabe abdeckt.
Nur wenn keine passt oder ein Extra klar besser geeignet ist: Lies die passende Datei in extras/ und antworte mit einer kurzen Begründung, warum das Extra sinnvoll ist — und was es kostet (Installation, Godot-Version, Aufwand).
Nichts installieren. Keine Extras aufdrängen. Quelle (Repo, Dateipfad, Lizenz) nennen.

Meine Aufgabe: <hier eintragen>
```

## 5. Prompt: Vault erweitern oder pflegen

```text
Du pflegst den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies AGENTS.md, INDEX.md und start/Pflege.md. Halte dich an die Vorlage start/Vorlagen/Thema.md.

Aufgabe: <neues Thema / neues Repo / veraltete Angabe korrigieren>
Repo: <GitHub-URL, Commit, Lizenz>
Zielordner: <world/ | blender/ | shaders/ | godot/ | extras/>

Pflicht:
- Themendatei mit Frontmatter, Quelle, Grenzen und Abschnitt "Prompt" schreiben.
- Quellen-Notiz in quellen/ anlegen oder aktualisieren; quellen/00-Repo-Liste.md und quellen/COMMITS.txt nachziehen.
- Eigenes Extra ohne Repo: eigen: true setzen, repo, repo_url, commit und lokal auf "–", keine Quellen-Notiz anlegen (Ablauf in start/Pflege.md).
- Zeile in INDEX.md ergänzen; HOME.md und llms.txt nur, wenn ein neues Thema dazukommt.
- Nichts erfinden: Werte nur aus dem Repo. Am Ende alle Links prüfen.
```

## 6. Kurzer System-Prompt für Chats ohne Dateizugriff

Für Tools mit Feld „Custom Instructions“ oder „System Prompt“. Danach `AGENTS.md`, `INDEX.md` und die passende Themendatei in den Chat einfügen.

```text
Du arbeitest mit dem Repo-Vault (Wissensbasis für Godot, Blender, Shader, MCP). Regeln: (1) Nur Werte, Pfade und Versionen aus dem bereitgestellten Vault oder Repo nutzen, nichts erfinden. (2) Nichts installieren oder ändern, was nicht verlangt wurde. (3) Godot-Versionen beachten (Brandung = Godot 4.3). (4) Bei Übernahme Quelle nennen: Repo, Dateipfad, Lizenz. (5) Am Ende kurz: Gemacht, Quelle, Geprüft, Offen. (6) Wenn der Vault die Aufgabe nicht abdeckt, sag es.
```

## 7. Welche Datei für welche KI?

| KI / Werkzeug | Wird automatisch gelesen | Alternativ |
|---|---|---|
| Codex, Freebuff, Cursor, Windsurf, Cline, Copilot Coding Agent | `AGENTS.md` | Start-Prompt (Abschnitt 1) |
| Claude Code | `CLAUDE.md` (lädt `AGENTS.md`), `SKILL.md` | Start-Prompt |
| Gemini CLI | `GEMINI.md` (lädt `AGENTS.md`) | Start-Prompt |
| GitHub Copilot Chat | `.github/copilot-instructions.md` | Start-Prompt |
| Cursor | `.cursor/rules/repo-vault.mdc` | Start-Prompt |
| Claude / ChatGPT / andere Chats | nichts | `AGENTS.md` + `INDEX.md` + Themendatei einfügen, Abschnitt 6 davor |
| Skill-Systeme | `SKILL.md` | Start-Prompt |

## 8. Was ein guter Prompt enthält

1. **Kontext:** Wo liegt der Vault, welche Dateien soll die KI lesen?
2. **Ein Auftrag:** ein Satz, ein Ziel. Keine Sammelaufträge.
3. **Zielprojekt:** Pfad und Version (besonders Godot 4.3 vs. 4.6+).
4. **Grenzen:** nichts erfinden, nichts installieren, bestehende Dateien zuerst lesen.
5. **Prüfung:** welcher Check das Ergebnis belegt.
6. **Ausgabe:** kurz und einheitlich (Gemacht, Quelle, Geprüft, Offen).

## 9. Universelle Regeln und großer Bau-Prompt

Diese Regeln gelten für jedes Projekt. Sie stehen in `start/Regeln/` und lassen sich einzeln oder zusammen in einen Prompt schreiben.

| Thema | Datei | Wofür |
|---|---|---|
| Denkweise und Arbeitsweise | [Denkweise](start/Regeln/Denkweise.md) | Planen, unterscheiden, was geprüft und was vermutet ist, klein bauen, ehrlich testen und berichten. |
| Fehlersuche | [Fehlersuche](start/Regeln/Fehlersuche.md) | Fehler reproduzieren, Ursachen ordnen, typische 3D-Ursachen, Zeichenhilfe F3. |
| Spielgefühl | [Spielgefühl](start/Regeln/Spielgefuehl.md) | Eingabe in 0,1 s beantworten, Steuerung, Rückmeldung, Lernkurve, Werte abstimmen. |
| Optik und Leistung | [Optik und Leistung](start/Regeln/Optik-und-Leistung.md) | Bildaufbau, Schnee und Licht, 16,6-ms-Budget, Qualitätsstufen. |
| Firnlicht-Bauprompt | [Firnlicht-Bauprompt](start/Regeln/Firnlicht-Bauprompt.md) | Vollständiger Bau-Prompt aus einem anderen Spielprojekt als Vorlage für eigene Spiele. |
| Kopiervorlage für alle Regeln | [Übersicht → Prompt](start/Regeln/00-Uebersicht.md#prompt) | Ein Prompt, der die Regeln und bei Bedarf die Bau-Vorlage lädt. |
