---
typ: start
titel: Repo-Vault — Startseite
tags: [start, uebersicht]
---

# Repo-Vault

> [!tip] Schnellstart
> - **KI-Agent:** [AGENTS.md](AGENTS.md) lesen, dann [INDEX.md](INDEX.md).
> - **Prompt kopieren:** [PROMPTS.md](PROMPTS.md).
> - **Karte ansehen:** [Vault-Karte.canvas](start/Vault-Karte.canvas).
> - **Erster Tag:** [Schnellstart](start/Schnellstart.md).

> [!tip] Regeln für alle Projekte
> - **Vier Regeln:** [Denkweise](start/Regeln/Denkweise.md) · [Fehlersuche](start/Regeln/Fehlersuche.md) · [Spielgefühl](start/Regeln/Spielgefuehl.md) · [Optik und Leistung](start/Regeln/Optik-und-Leistung.md)
> - **Bau-Prompt als Vorlage:** [Firnlicht-Bauprompt](start/Regeln/Firnlicht-Bauprompt.md) — vollständiger Bau-Prompt aus einem anderen Spielprojekt, übertragbar auf eigene Projekte.
> - **Übersicht:** [Regeln für alle Projekte](start/Regeln/00-Uebersicht.md)

Gemeinsame Wissensbasis für Godot-Welten, Blender, Shader und Live-Editoren. 18 Repos: 11 Standard, 7 optionale Extras. Dazu ein eigenes Extra ohne Repo: Ski-Game.

## Themen

### Weltgenerierung
| Thema | Repo | Godot | Notiz |
|---|---|---|---|
| Gras, Wind, Tile-LOD | GodotGrass | 4.3 | [Gras](world/Gras.md) |
| Bäume, Presets, GLB-Export | Cosmo Tree Gen | 4.6+ | [Bäume](world/Baeume.md) |
| FFT-Ozean, Schaum, Gischt | GodotOceanWaves | 4.3 | [Ozean](world/Ozean.md) |
| Volumetrische Wolken | Sunshine Clouds 2 | 4.4+ | [Wolken](world/Wolken.md) |
| Flüsse, Flowmap, Schaum | Waterways | 4.x | [Flüsse](world/Fluesse.md) |
| Pflanzen mit dem Pinsel streuen | Spatial Gardener | 4.2+ | [Streuen](world/Streuen.md) |
| Physik, Flüssigkeiten, Determinismus | Rapier | 4.4–4.7 API | [Physik](world/Physik.md) |

Übersicht und Reihenfolge: [Weltgenerierung](world/00-Uebersicht.md)

### Blender, Shader, Godot
| Thema | Notiz |
|---|---|
| Form und Zusammenhalt (Projektregel „jedes Teil auf Kontakt“) | [Form und Zusammenhalt](blender/Form-und-Zusammenhalt.md) |
| 95 Blender-Skills, Produktionsstandards | [Skill-Paket](blender/Skill-Paket.md) |
| KI live in Blender (MCP) | [MifBlender](blender/MifBlender.md) |
| Shader- und Materialstudien (1.000 Studien) | [GLSL-Studien](shaders/GLSL-Studien.md) |
| KI live im Godot-Editor (MCP) | [Live-Editor](godot/Live-Editor.md) |

### Extras (optional)
Nur nutzen, wenn die Aufgabe genau dazu passt: [Extras-Übersicht](extras/00-Uebersicht.md)

[WickedEngine](extras/WickedEngine.md) · [Jolt Physics](extras/JoltPhysics.md) · [Material Maker](extras/Material-Maker.md) · [Recast Navigation](extras/Recast-Navigation.md) · [ozz-animation](extras/ozz-animation.md) · [Terrain3D](extras/Terrain3D.md) · [Effekseer](extras/Effekseer.md)

Eigenes Extra (kein Repo): [Ski-Game](extras/Ski-Game.md) — Projektwissen, Regeln und Weltgenerierung für das Ski-Spiel `skigame`.

## Arbeiten

1. **Regeln:** [AGENTS.md](AGENTS.md).
2. **Weg finden:** [INDEX.md](INDEX.md).
3. **Themendatei lesen** und beim Bauen nur belegte Werte nutzen.
4. **Prompt:** unten in jeder Themendatei oder in [PROMPTS.md](PROMPTS.md).
5. **Quelle nennen:** Repo, Dateipfad, Lizenz.

## Nachschlagen und Pflegen

- [Arbeitsweise](start/Arbeitsweise.md) — wie eine Aufgabe sicher abläuft
- [Godot-Versionen](start/Godot-Versionen.md) — welches Repo mit welcher Godot-Version läuft
- [Quellen und Lizenzen](start/Quellen-und-Lizenzen.md) — was bei Übernahme zu nennen ist
- [Pflege](start/Pflege.md) — neues Thema oder Repo aufnehmen
- [Repo-Liste](quellen/00-Repo-Liste.md) — alle 18 Repos mit Commit, Lizenz, Klon-Pfad
- [Vorlage für neue Themen](start/Vorlagen/Thema.md)
