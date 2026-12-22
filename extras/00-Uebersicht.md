---
typ: uebersicht
titel: Extras — optionale Zusatz-Repos und eigenes Extra
tags: [extras, uebersicht]
aliases: [Extras]
---

# Extras — optionale Zusatz-Repos und eigenes Extra

Sieben zusätzliche Repos liegen als Quellcode unter `repos/`. Sie sind **kein Standard**: Der normale Weg läuft über die Themen in `world/`, `blender/`, `shaders/` und `godot/`. Dazu kommt ein eigenes Extra ohne Repo: [Ski-Game](Ski-Game.md) — Projektwissen für das Ski-Spiel `skigame`.

## Regeln

- Ein Extra nur lesen und nennen, wenn die Aufgabe genau dazu passt.
- Kein Extra in Brandung oder ein anderes Projekt einbauen, ohne dass der Nutzer es verlangt.
- Kein Extra als Lösung aufdrängen, wenn der Standardweg (Godot-Bordmittel, Rapier, Blender, GLSL-Studien) schon reicht.
- Nichts installieren, nur weil ein Repo hier steht.
- Erst prüfen, ob der Standardweg reicht — der Prompt unten hilft dabei.

## Übersicht

| Repo | Thema | Datei | Wirklich sinnvoll, wenn … | Nicht nötig, wenn … |
|---|---|---|---|---|
| turanszkij/WickedEngine | C++-3D-Engine mit modernem Renderer | [WickedEngine](WickedEngine.md) | du eine Rendering-Technik oder Engine-Architektur in C++ als Vorlage brauchst | du in Godot arbeitest |
| jrouwe/JoltPhysics | C++-Physikbibliothek (5.7.0) | [Jolt Physics](JoltPhysics.md) | du Physik in C++ brauchst oder Godot-Jolt-Verhalten verstehen willst | Godot-Physik oder Rapier reicht |
| RodZill4/material-maker | Prozedurale Texturen und Materialien (1.8) | [Material Maker](Material-Maker.md) | du PBR-Texturen am Node-Graphen bauen und exportieren willst | eine einfache Textur direkt in Blender oder Godot entsteht |
| recastnavigation/recastnavigation | Navmesh und Wegfindung (C++, Zlib) | [Recast Navigation](Recast-Navigation.md) | du Navmesh außerhalb von Godot brauchst oder Recast verstehen willst | Godots eingebaute Navigation reicht |
| guillaumeblanc/ozz-animation | C++-Skelettanimation (0.17.0) | [ozz-animation](ozz-animation.md) | du Animations-Playback, Blending oder Root Motion in C++ brauchst | Godots AnimationTree und Skeleton3D genutzt werden |
| TokisanGames/Terrain3D | Terrain-Add-on für Godot 4 (Release 1.1.0) | [Terrain3D](Terrain3D.md) | ein Godot-4.5+-Projekt ein großes bemaltes Terrain braucht | Brandung (Godot 4.3) oder kleine handgebaute Flächen |
| effekseer/Effekseer | Partikel-Editor und Runtime | [Effekseer](Effekseer.md) | Effekte in Effekseer gebaut oder ein Partikel-Editor gebraucht wird | Godots GPUParticles3D reicht |

## Eigenes Extra (ohne Repo)

Ein eigenes Extra ist eine Wissensnotiz zum eigenen Projekt statt eines fremden Repos. Es liegt in `extras/`, hat keinen Klon und keine Quellen-Notiz (`eigen: true` im Frontmatter).

| Extra | Thema | Datei | Wirklich sinnvoll, wenn … | Nicht nötig, wenn … |
|---|---|---|---|---|
| skigame | Ski-Spiel für PC: Plan, Regeln, Weltgenerierung, Blender-Werkstatt | [Ski-Game](Ski-Game.md) | du am Ski-Spiel `skigame` planst oder baust oder eine Vorlage für eine offene Bergwelt mit Low-Poly ohne Texturen brauchst | du eine allgemeine Godot-, Blender- oder Shader-Aufgabe hast, die eine Standard-Themendatei abdeckt |

## Godot-Versionen der Extras

- **Terrain3D:** Godot 4.5–4.8+ (Release 1.1.0) — **nicht** Brandung 4.3.
- **Effekseer-Plugin für Godot 4:** eigenes Repo, Mindestversion hängt von der Plugin-Version ab (Plugin 1.80.2: Godot 4.6+).
- **Jolt:** in Godot 4.4 experimentell, ab 4.6 Standard für neue 3D-Projekte; Brandung 4.3 hat kein eingebautes Jolt.
- **Material Maker:** eigenständige App auf Godot 4.7, kein Add-on.
- **WickedEngine, Recast, ozz:** C++-Bibliotheken, keine Godot-Add-ons.
- **Ski-Game (eigenes Extra):** eigenes Projekt, Godot 4.3 und Blender 5.3 — kein Repo und kein Add-on.

Übersicht aller Versionen: [Godot-Versionen](../start/Godot-Versionen.md).

## Prompt

```text
Nutze den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies zuerst AGENTS.md und INDEX.md, dann extras/00-Uebersicht.md. Prüfe, ob eine Standard-Themendatei (world/, blender/, shaders/, godot/) meine Aufgabe abdeckt.
Nur wenn keine passt oder ein Extra klar besser geeignet ist: Lies die passende Datei in extras/ und antworte mit einer kurzen Begründung, warum das Extra sinnvoll ist — und was es kostet (Installation, Godot-Version, Aufwand). Sonst nimm den Standardweg.
Nichts installieren. Keine Extras aufdrängen. Quelle (Repo, Dateipfad, Lizenz) nennen.

Meine Aufgabe: <hier eintragen>
```
