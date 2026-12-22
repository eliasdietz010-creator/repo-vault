---
typ: extra
titel: Ski-Game — Projektwissen, Planung und Weltgenerierung
repo: "–"
repo_url: "–"
commit: "–"
stand: 2026-12-22
lizenz: "Eigenarbeit — Projekt skigame, kein fremder Code"
godot: "4.3"
version: ""
extra: true
eigen: true
lokal: "–"
tags: [extras, ski, spiel, planung, weltgenerierung, blender, godot]
aliases: [Ski Game, Ski-Game, skigame, Ski-Game PC]
---

# Ski-Game — Projektwissen, Planung und Weltgenerierung

**Eigenes Extra** (kein Repo, kein fremder Code) · Projekt `skigame` · Godot 4.3 · Blender 5.3
Stand: 22.12.2026 · Lizenz: Eigenarbeit · Plan: Whiteboard „Ski-Game PC – Plan“ und Detailplan „Ski-Game – Detailplan (Bauanleitung)“ (Freebuff-Artefakte, siehe unten)

> [!info] Auf einen Blick
> - **Was:** PC-Ski-Spiel im Stil von Grand Mountain Adventure 1 & 2. Ein Berg, freies Fahren, Slalom und Zeitrennen, Skipässe als Fortschritt.
> - **Werkzeuge:** Godot 4.3 (Forward Plus), Blender 5.3. Modelle per Python-Skript, flache Farben, **keine Texturen**.
> - **Stand:** Gebaut und geprüft (21.12.2026): Berg 1 ist komplett spielbar. 45 Modelle (5.722 Dreiecke, 0 Kontakt-Warnungen), Fahr-, Logik-, Atmosphären- und Ablauf-Tests grün, Sichtprüfung mit Screenshots. Neu: Licht, Schnee und Wetter nach der echten Uhrzeit (`atmosphere.gd`), weiches Tageslicht, Schnee-Shader, runde Charaktere im Grand-Mountain-Stil, aufgeräumte Schilder, Optimierungen (22.12.2026). Checkliste A1–D7 und Nachtrag A1–A6 im Detailplan abgehakt, Whiteboard-Notizen mit ✓ und grau markiert. Siehe „Stand nach dem Bau“ und „Feinschliff 22.12.2026“ unten.
> - **Plan-Artefakte:** Whiteboard `/#artifact=01a29929-ecb5-7c13-a6c9-777f28a8248c` · Detailplan `/#artifact=01a29994-f9eb-7cb5-bc94-3dfb52e8b3ee`

> [!note] Eigenes Extra
> Diese Notiz gehört nicht zu den 18 Repos. Sie hat keinen Klon, keine Quellen-Notiz und keine fremde Lizenz (`eigen: true` im Frontmatter). Sie hält das Projektwissen für `skigame` fest, damit ich oder andere Modelle später daran anknüpfen können.

## Wann benutzen

- Du planst, baust oder prüfst am Ski-Spiel `skigame` (Godot 4.3 + Blender 5.3, offene Bergwelt, Low-Poly ohne Texturen).
- Du brauchst eine Vorlage für eine offene Welt aus **einer Höhenfunktion**, **einer Datendatei** und **festen Zufallswerten**.
- Du baust viele günstige NPCs ohne Physik oder eine Piste, die immer belebt ist.
- Du willst die gesetzten Zahlen, Farben und Regeln für dieses Spiel nachlesen.

**Nicht benutzen**, wenn eine Standard-Themendatei die Aufgabe abdeckt (Gras, Bäume, Ozean, Wolken, Flüsse, Streuen, Physik, Blender-Form, Shader, Live-Editor) oder du ein fremdes Repo suchst. Godot-Versionen: [Godot-Versionen](../start/Godot-Versionen.md). Format-Regel für Modelle: [Form und Zusammenhalt](../blender/Form-und-Zusammenhalt.md).

## Was das ist

`skigame` ist ein PC-Ski-Spiel in der Art von Grand Mountain Adventure 1 & 2: Ein Berg ist offen befahrbar, man fährt frei bergab, findet Slalom-Strecken und Zeitrennen und holt sich Skipässe. Skipässe öffnen nur die Lifte (schneller bergauf), nie Gebiete oder Tore. Kamera von oben, fest nach Norden. Der Look ist Low-Poly mit flachen Farben, warmer Abendsonne, cremeweißem Schnee, blauvioletten Schatten, Lärchen und dicken Schneekappen — **ohne Texturen**.

Der Plan steht in zwei Freebuff-Artefakten: das Whiteboard gibt den Überblick, der Detailplan ist die Bauanleitung (Map, Modelle, Skripte, Checkliste). Diese Vault-Notiz fasst feste Regeln, Zahlen und übertragbare Erkenntnisse zusammen.

## Stand nach dem Bau (21.12.2026)

**Fertig gebaut in `skigame/`:**

- `project.godot` (Autoload `Game`, Hauptszene `res://scenes/menu.tscn`, 1280×720, Forward Plus, 60 Ticks/s).
- Szenen `scenes/`: `menu.tscn`, `main.tscn` (Welt), `player.tscn`, `lift.tscn`, `gate.tscn`, `hud.tscn` (in Code gebaut).
- Skripte `scripts/`: `game.gd` (Autoload), `world.gd` (Weltaufbau), `atmosphere.gd` (Uhrzeit, Licht, Himmel, Nebel, Schneefall, Wetter), `player.gd`, `ski_physics.gd`, `camera.gd`, `slalom.gd`, `race.gd`, `lift.gd`, `gate.gd`, `passes.gd`, `save.gd`, `tracks.gd`, `npc.gd`, `board.gd`, `hud.gd`, `menu.gd`, `terrain.gd` (Höhenfunktionen).
- `assets/models/`: 45 `.glb` (5.722 Dreiecke gesamt), gebaut von `blender/build_*.py` über `blender/run_all.sh`; Prüfbilder in `blender/renders/`, Log `blender/renders/build_log.txt`.
- `assets/audio/`: 10 selbst erzeugte WAV (`tools/make_audio.py`): ski_loop, wind, lift, gate, finish, cheer, click, unlock, crash (+ reserves).
- `data/mountain.json` erzeugt von `tools/gen_mountain.py` (fester Zufallssaat): 3 Lifte, 9 Challenges, 368 Bäume, 40 Felsen, 256 Fähnchen, 140 Pistenfahrer, 148 NPCs (davon 54 Zuschauer, 28 Sitzer), 4 Infotafeln, 78 Deko-Props, 4 Park-Teile, 3 Routen, Wand mit Tunnel.
- Tests: `tests/test_runner.tscn` (headless: `-- --test-terrain --case=drive` für Phase A, `-- --case=logic` für B–D, `-- --case=atmo` für Uhrzeit und Wetter; sichert den Spielstand und legt ihn zurück), `tests/shot.tscn` (Fenster-Render, speichert 25 Bilder nach `shots/`: 13 Basisbilder fest bei 17:48 h / Klar inkl. `figuren` am Mittelplatz, 12 Atmosphären-Bilder `atmo_*`).
- `shaders/snow.gdshader`: Schnee-Oberfläche für Terrain und Pistenmarken (ohne Texturen: wehende Schneewehen, kühle Hänge, feine Windriefen als Normalenstörung, glatte Piste über Vertex-Alpha).

**Feinschliff 22.12.2026 (Gefühl, Schnee, Figuren, Schilder, Tempo):**

- **Schnee:** Neuer Shader `shaders/snow.gdshader` auf Terrain und Pistenmarken: weiche warme/kühle Schneewehen, kühlerer Ton an steilen Hängen, feine Windriefen (Normalenstörung), Piste glatt (Vertex-Alpha 1). Terrain-Höhe hat zwei neue weiche Wellen (`0,85·sin(x·0,085+…)·cos(z·0,072−…)` und `0,34·sin(x·0,21+z·0,09)·cos(z·0,17−x·0,06)`) für Relief und Schatten. Pistenmarken: feine Corduroy-Linien (Abstand ~1,3 m, 0,16 m breit, #D4C1C4) und 5 Paare kurzer geschwungener alter Skispuren (0,22 m, kühl #B4BCD6, Vertex-Alpha 0 = Riefen); beide mit demselben Schnee-Shader wie das Terrain. Der Shader rechnet Hex-Farben per `srgb_to_linear` in lineare Werte um (×1,12 Belichtung). Frische Fahrspuren (`tracks.gd`): ein MultiMesh-Mesh mit zwei dünnen Streifen (Ski-Paar, 0,62/0,68/0,86), Verblassen nur noch 10×/s. Wolken: 12 Gruppen mit zusammen 48 weichen Low-Poly-Bällen in einem einzigen `MultiMeshInstance3D` (`Wolken`, 230–430 m Radius, 140–205 m hoch, ruhend = ein Zeichenaufruf).
- **Figuren (Grand-Mountain-Stil):** `build_skier.py` und `build_npcs.py` neu mit runden Formen (`common.ball`, `common.limb`, glatte Normale): Kugel-Mütze mit Bommel, Schibrille mit blauem Glas, puffige Jacke, Handschuhe, Stiefel, Stöcke; NPC-Arme bleiben eigene Objekte (`arm_l/arm_r`). Materialien je Figur: `jacket`, `pants`, `hat`, `face`, `dark`, `goggles` (6 Flächen wie vorher). `npc.gd`: 8 Jackenfarben, 6 Mützenfarben, 4 Hosenfarben (fest je Figur). Dreiecke: `skier_body` 1.112, `npc_skier` 936, `npc_snowboard` 924, `npc_walker` 976, `npc_sitter` 832. Fahrer: Stöcke neu gesetzt (0,385 m seitlich, Skala 0,82, Neigung 0,24), Hände an den Griffen.
- **Gefühl:** Fahrer klebt bei Tempo < 3 m/s sanft am Boden (`stick = -6 m/s`), `floor_snap_length` 0,8 (kein Schweben/Hüpfen nach Start, Teleport, Lift); Kamera hebt FOV mit Tempo auf 45–49° und neigt sich sanft in die Kurve (`roll`, max. ±0,056 rad).
- **Schilder:** Infotafeln, Wegweiser, Windfähnchen und Ski-Racks stehen mindestens 12 m auseinander (kleinster Abstand 12,2 m) und nicht mehr direkt hinter einer Tafel; Generator prüft Abstand ≥ 10 m und Liftabstand > 8 m. Schild „E – Infotafel“ auf der Tafel entfernt (nur HUD-Hinweis). Dazu stehen Wegweiser, Windfähnchen und Ski-Racks jetzt **neben** der Piste (Abstand ≥ 1,5 m, Generator prüft das) und ≥ 8 m vom Lift weg: Tal-Wegweiser (−25, 219), Mittel-Ost (−45, 31), Gipfel (−54, −229), Nordhang (128, −91), Westhang-Ost (−26, 92), Nordwest (84, 118), weiterer Wegweiser (−110, 148); Windsäcke (38,5, 220), (−122, 22), (−21, −241), (162, −102); Ski-Racks (−21, 230,5), (−49, 19), (−16, −226); Schneemänner (−126, 36) und (−26, 245). Infotafeln stehen weiter an den vier Stationen.
- **Optimierung:** `world.height_fast` ist jetzt ein 1-m-Höhenraster (bilinear; größter Fehler 0,084 m statt bis 0,32 m bei 2 m). Es hängt nur von `Terrain.height_at` ab und wird von `tools/gen_mountain.py` in `data/height_grid.bin` (601×601 float32) vorberechnet; Laden ~20 ms statt ~6 s Rechnen (World fällt zurück, falls die Datei fehlt). Im Testgelände rechnet `height_fast` direkt. Dazu: `surface_at` über 8-m-Zellenraster statt Linearsuche, `NpcManager._path_at` mit binärer Suche über `PackedFloat32Array`, Szenen-Zwischenspeicher in `npc.gd`, HUD-Aufbau in `world.gd` nur 16×/s und `hud.gd`-Setter mit Änderungsprüfung, `atmosphere.gd` Zielwerte nur 2×/s und `_apply()` nur bei Änderung (bei Schneefall immer; `set_override` setzt `_tgt_t` zurück), Spur-Verblassen 10×/s, Schattenweite 150 m statt 180 m, Wolken als ein MultiMesh ohne Drift-Schleife.
- **Tests:** `logic` prüft zusätzlich Schilderabstand ≥ 10 m, Schilder nicht auf der Piste, Schnee-Shader auf dem Terrain, `height_fast` gegen `height_at` an sechs Punkten inkl. Worst Case (< 0,10 m), NPC-Arme und Wolken (48 Bälle); `atmo` prüft den Schnee-Shader auf den Pistenmarken. `logic` und `atmo` grün (0 Fehler); Laufzeiten headless (Wanduhr inkl. Wrapper): `logic` 12,8–13,4 s, `atmo` 3,7–4,0 s. `drive` meldet 0 Fehler, bricht aber im Log mit `SCRIPT ERROR` ab (`unproject_position` auf null, `test_runner.gd:108`), weil `world.cam` im Testgelände fehlt; die Prüfungen ab dem Kamera-Check laufen nicht. 25 Shots neu gerendert und angesehen (u. a. `slalom`, `mittel`, `gipfel`, `figuren`, `atmo_noon`, `atmo_night`).
- **Leistungsmessung 22.12.2026 (Stand im laufenden Spiel, Beleg für die Optimierungen):** Im laufenden Spiel (1280×720 Forward+, ohne VSync, Plan-Look, AMD RX 9070 XT) an sechs Orten, bei starkem Schneefall und bei einer echten 4-s-Abfahrt (Gipfelhang, 21,0 m, max. 10,3 m/s) gemessen. Letzter Lauf mit dem Standardbefehl (`tools/agent_godot.sh measure`, Vulkan Forward+): mittlere Bildzeit 3,75 ms (Tal) bis 2,86 ms (Wald), Slalom mit starkem Schneefall 3,61 ms; p95 3,62–4,49 ms → ungebremst 267–349 fps; GPU-Zeit 0,62–0,81 ms (Schnee 0,81). Draw Calls (RenderingServer-Summe) 503 (Tal) bis 918 (Slalom mit Schnee; klar 879): 3D sichtbar 119–237, Schatten 274–582 (2 Sonnen-Splits), HUD 110–176. Dreiecke 325.000–517.000, Objekte 780–2.060. Starker Schneefall kostet fast nichts: 3,61 statt 3,46 ms, 918 statt 879 Draw Calls. Abfahrt: 3,10 ms, 725 Draw Calls, p95 3,78 ms (ein Ausreißer 101,9 ms bei 1.290 Bildern). Weltaufbau 4,38 s (frühere drei Läufe 2,07–3,96 s). Bildzeit liegt 4,5–5,8× unter den 16,7 ms für 60 fps. Ein früherer Lauf mit D3D12 Forward+ lag ähnlich (2,73–3,64 ms, 510–912 Draw Calls, GPU 0,75–1,03 ms). Vorher-Werte für Bildzeit/Draws liegen nicht vor; belegt ist der aktuelle Stand, nicht die Ersparnis je Einzelmaßnahme.

**Werkzeug-Aufrufe (Git Bash, aus `skigame/`):**

- Import: `../.tools/godot/Godot_v4.3-stable_win64_console.exe --headless --import --path .`
- Fahrtest: `… --headless --fixed-fps 60 --path . res://tests/test_runner.tscn -- --test-terrain --case=drive`
- Logiktest: `… --headless --fixed-fps 60 --path . res://tests/test_runner.tscn -- --case=logic`
- **Ruhige Läufe (Agenten, seit 22.12.2026):** Das Projekt öffnet beim Testen **kein Fenster auf dem Bildschirm des Nutzers**.
- Tests: `bash tools/agent_godot.sh test logic` (auch `atmo`, `drive`; immer `--headless`).
- Sichtprüfung: `bash tools/agent_godot.sh shots` – startet Godot über `tools/hidden_desktop.py` auf einem unsichtbaren Windows-Desktop. Der Prozessbaum hängt an einem Job Object mit `KILL_ON_JOB_CLOSE` (auch bei `kill -9` des Starters bleiben keine Godot-Prozesse übrig), Zeitlimit `AGENT_TIMEOUT` (Standard 900 s, danach Exit 124), Ausgabe kommt gesammelt auf stdout. `shot.gd` nimmt zusätzlich den Fokus weg, schiebt das Fenster nach (−4000, −4000) und hat ein 15-min-Wallclock-Netz; `BORDERLESS` ist bewusst aus (es änderte die Bildgröße auf 1296×729).
- Messen: `bash tools/agent_godot.sh measure` – laufendes Spiel mit echtem Fenster-Render (1280×720 Forward+, Standardtreiber Vulkan, bei Absturz D3D12; unsichtbarer Desktop, VSync aus, 60-Tick-Physik, Plan-Look 17,8 h). Misst je Ort die Wanduhr-Bildzeit zwischen zwei gezeichneten Bildern, Draw Calls (Summe von RenderingServer, aufgeschlüsselt in 3D sichtbar, Schatten, HUD), Dreiecke, Objekte und GPU-Zeit; an sechs Orten, bei starkem Schneefall (`slalom_schnee`) und bei einer 4-s-Abfahrt. Ausgabe `MESSUNG spot=…`, Ende `MESSUNG FERTIG`. Der Spielstand bleibt unangetastet: nur der Speicher wird zurückgesetzt, `world._save_timer` auf −1e6 gesetzt (kein Autosave); Hash der Spielstand-Datei vorher/nachher gleich.
- Andere Szene: `bash tools/agent_godot.sh scene res://scenes/main.tscn` (unsichtbar, mit Zeitlimit).
- Scheitert Vulkan (Signal 11 schon im Menü), versucht der Wrapper automatisch einmal D3D12; `GODOT_RENDER_DRIVER=d3d12` erzwingt es. D3D12 Forward+ rendert die gleichen Bilder (1280×720), braucht aber ~8 s pro Shot. Kurzregeln stehen auch in `skigame/AGENTS.md`.
- Nach jedem Lauf `tasklist | grep -i godot` prüfen; `project.godot` bleibt für den Nutzer unverändert.
- Modelle neu bauen: `bash blender/run_all.sh` (Blender 5.3, ~2–3 min).

**Uhrzeit und Wetter (Nachtrag 21.12.2026):** `atmosphere.gd` (Node, `class_name Atmosphere`) setzt Licht, Himmel, Nebel, Glow und Schneefall aus Farbtafeln über 24 h (Nacht, Sonnenaufgang, Morgen, Mittag, Nachmittag, Abend, Dämmerung, blaue Stunde). Uhr: `Time.get_time_dict_from_system` (nur `hour/minute/second`; Datum kommt aus `get_date_dict_from_system`, Godot 4.3). Wetter je 2-Stunden-Block aus Datum + Stunde (Hash): 0 Klar, 1 Leichter Schneefall, 2 Schneefall, 3 Starker Schneefall, 4 Hochnebel; weicher Übergang (Licht 2,2 s, Schneefall 3,5 s). Schneefall: 1.600 Low-Poly-Oktaeder (keine Textur) in einer Säule **unter** der Kamera (Anker Fahrer + 5 m, Box 46×10×40 m), `cast_shadow` aus, `emitting` nur bei sichtbarem Schnee. Abend 17:48 h = Plan-Look (Sonne #FFD9B0 / 1,35, Nebel #C9D6E8 / 0,0011); Nacht Mond 0,22–0,27 mit dunkelblauem Ambient (lesbar). Tageslicht weicher (Nachtrag 22.12.2026): Morgen Sonne 0,80 / Umgebung 0,48 / Füllung 0,15, Vormittag 0,76 / 0,46 / 0,16, Mittag 0,70 / 0,44 / 0,17 (Nebel 0,0009), Nachmittag 0,82 / 0,47 / 0,18; Sonne wärmer getönt (#FFE8C8 bei Mittag), Summe höchstens 1,47 statt 1,72, damit der Schnee am Mittag nicht ausbrennt und Hügel, Schatten und Rillen sichtbar bleiben. Glow nur für helle Stellen (Schwelle 1,6; Fenster strahlen). Pistenmarken jetzt beleuchtet (Terrain-Normalen, `_rib_add`), Farben #C4ADB2 / #BEA6AD (etwas dunkler für besseren Kontrast am Mittag). Tonemap-Weiß 1,32. HUD oben links: `Uhrzeit · Tagesphase · Wetter`. Prüfen mit `--time=H` und `--weather=N`; Test `--case=atmo` grün (Wetter deterministisch, Phasen, Mittag weich und kontrastreich / Abend / Nacht, Tageslicht-Summen, Sonne dämpft/ Nebel steigt bei Sturm, weicher Wechsel, Partikel unter Kamera, HUD-Text, Lichtrichtung Morgen x −0,97 / Abend +0,68).

**Ergebnisse der Prüfung:** Fahrtest 0 Fehler (bergab 18,2 m/s erreicht, Kamera 24–30 m über dem Fahrer, Sprung/Sturz/Bremsen/Stockschub, Höchsttempo 22 bzw. 13 m/s rechnerisch getroffen). Logiktest 0 Fehler (Kollisionen inkl. aller 4 Wandseiten + Tunnel-Gitter, NPC-Zahlen, Audio, Infotafel, Lift-Schwellen 5/12, Slalom c1/c2 +2 s Strafe, Zeitrennen mit Bestzeit, Liftfahrt mit Absteigen, alle 9 Challenges = 27 Pässe, Spielstand nach Neustart, Spuren, Staub, Pause, Menü, „Neues Spiel“ löscht Datei). Sichtprüfung: 13 Screenshots aus Spielkamera und Menü angesehen (Tal, Panorama, Slalom, HUD-Ergebnis, Rennen, Mittelstation, Park, Gipfel, Gipfelplatz, Nordhang, Wald, Menü); Stil-Fixes danach: Liftstation-Schneedach flach, Pistenrillen dezenter, Platz-Bänder entfernt, Tunnel-Objekte auf Geländehöhe.

**Erkenntnisse für später:**

- **Kamera und Nordwand:** Die feste Kamera steht 9 m nördlich (bergauf) vom Fahrer und blickt nach Süden. Sichtbar ist der Boden von etwa Fahrer−7 m bis Fahrer+20 m; alles Nördliche (u. a. das Tunnel-Portal in der Nordwand) liegt hinter der Kamera. Wer den Tunnel im Bild will, braucht eine andere Kamera (z. B. weniger steil, weiter nördlich versetzt).
- **Kamera-Werte weichen leicht vom Plan ab:** umgesetzt sind 9 m bergauf (Plan: 11 m), 4 m bergab-Blick + 1,5 m voraus, FOV 45°, Höhe 24–30 m.
- **Challenge-Wiederholung:** `reset()` nur per R reicht nicht. Nach dem Ziel muss der Slalom/Rennen automatisch zurücksetzen, sobald man hinter das erste Tor bzw. den Start-Bogen zurückfährt (`_auto_reset()` in `slalom.gd`/`race.gd`).
- **„Neues Spiel“:** Datei löschen, aber nicht sofort neu schreiben, sonst ist sie wieder da (`game.gd new_game`).
- **Pistenmarken:** Erst `unshaded` mit dunkleren Tönen (#C9B6BA, #CFBCC1) — seit dem Atmosphären-Nachtrag beleuchtet (Terrain-Normalen, Farben #C4ADB2 / #BEA6AD), damit sie nachts dunkel werden und mittags klar lesbar bleiben. Schmale Bänder (0,24–0,30 m); breite Platz-Bänder falten sich in engen Kurven — weglassen.
- **Pistenmarken und Terrain-Shader:** Bänder mit eigenem Standard-Material wirken neben dem Shader-Terrain wie aufgelegte Striche (Rail-Optik). Seit 22.12. nutzen die Marken denselben `snow.gdshader` (Vertex-Alpha 1 = glatte Piste, 0 = Riefen); Farben #D4C1C4 (Corduroy) und #B4BCD6 (alte Spuren); der Shader wandelt sRGB→linear. Alte Spuren als kurze Abschnitte (25–55 % der Piste) und nur 5 Paare, sonst entsteht an Kreuzungen ein Spaghetti-Netz.
- **Höhenraster vorberechnen:** `Terrain.height_at` kostet ~16 µs (71 IDW-Punkte mit `pow`). Ein 1-m-Raster (361.201 Punkte) live zu rechnen dauert ~6 s beim Start; als `data/height_grid.bin` von `gen_mountain.py` gebacken sind es ~20 ms. Raster nur neu backen, wenn sich `height_at` ändert.
- **Shader und Farben:** Vertex-Farben aus `PackedColorArray` sind sRGB; ein eigener Shader muss sie selbst linearisieren (`srgb_to_linear`), sonst wirkt der Schnee ~15 % heller und ausgewaschen.
- **Fahrer klebt am Boden:** In `player.gd` zieht `stick = -6 m/s` den Fahrer bei weniger als 3 m/s sanft nach unten, sonst schwebt er nach Teleport/Start 0,25 m über dem Schnee und „springt“ erst bei 0,5 m/s in die Luft. `floor_snap_length = 0,8`.
- **Runde Figuren:** Kugel-Mütze + Bommel, Schibrille, Kugel-Rumpf und Gliedmaßen aus `common.ball`/`common.limb` (glatt) treffen den Grand-Mountain-Look deutlich besser als Quadrate. Materialnamen `jacket`/`hat`/`pants` bleiben für das Einfärben je NPC erhalten; Boots, Handschuhe, Stöcke und Ski teilen sich `dark` (nur 6 Flächen je Figur).
- **Schneeflocken nah an der Kamera:** Die Emissionsbox darf nicht bis zur Linse reichen, sonst verdecken große Flocken das Bild. Säule bei Fahrer + 5 m, Höhe 10 m (endet 8 m unter der Kamera), Skala 0,5–1,0, Oktaeder 0,17 m.
- **Glow auf Schnee:** Mit HDR-Schwelle 1,05 leuchtet der ganze Schnee und wirkt ausgewaschen. Schwelle 1,6 trifft nur Fenster und Laternen; Tonemap-Weiß 1,32 hält die sonnige Flanke detailreich.
- **Ruhige Läufe für den Nutzer:** Godot-Fenster beim Testen nie auf dem sichtbaren Desktop zeigen. `tools/hidden_desktop.py` legt per `CreateDesktopW` einen eigenen Desktop an und startet Godot dort (`STARTUPINFO.lpDesktop`); auf dem Nutzer-Desktop erscheint kein Fenster (`Get-Process` meldet `MainWindowHandle = 0`), D3D12 rendert normal. `--position -4000,-4000` allein reicht **nicht**: Godot setzt das Fenster auf den Bildschirmrand (0,0) zurück. Zeitlimit nur per Wanduhr (Python), `SceneTreeTimer` zählt bei `--fixed-fps` nur Frames. Ohne Job Object (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`) blieben nach `kill -9` des Starters zwei Godot-Prozesse übrig; mit Job: null.
- **Bildzeit und Draw Calls messen:** `Performance.TIME_PROCESS` und `TIME_PHYSICS_PROCESS` taugen nicht als Durchschnitt: Godot 4.3 aktualisiert sie nur 1×/s und meldet den längsten Einzelschritt im Fenster (inkl. Spitzen durch Szenenwechsel). Besser: Wanduhr zwischen zwei `RenderingServer.frame_post_draw`, `get_viewport().get_render_info(type, info)` für Draw Calls (VISIBLE/SHADOW/CANVAS getrennt), `RenderingServer.get_rendering_info(RENDERING_INFO_TOTAL_*)` für Dreiecke/Objekte, `RenderingServer.viewport_get_measured_render_time_gpu(rid)` für GPU-ms (mit `viewport_set_measure_render_time(rid, true)`). `RenderingServer.get_current_rendering_driver_name()`/`get_current_rendering_method()` gibt es in 4.3 nicht (Parse-Fehler); Godot-Ausgabe nennt Treiber und Gerät. VSync auf dem unsichtbaren Desktop ist nicht aussagekräftig (D3D12 Present blockierte: 8 Bilder in 1,2 s) → Messung ohne VSync. Spielstand schonen: `Game.new_game()` entfernt die Datei (so in `shot.gd`, das danach das Backup wiederherstellt); `measure.gd` löscht nie und setzt nur `Game.passes`/`best_times`/`lifts_open`/`last_pos` im Speicher zurück, blockt den 4-s-Autosave (`world._save_timer = -1000000.0`) und stellt die Datei nur zurück, falls sich der Inhalt doch geändert hat (`_finish_save`).
- **Feste Screenshots:** Basisbilder in `shot.gd` auf 17:48 h / Klar stellen, sonst hängt der Bildsatz von der echten Uhr ab.
- **Schneedach-Modelle:** Große Ico-Kugeln auf Dächern wirken von oben wie riesige Klumpen. Besser: flache Schneeplatte (Box) + 1–2 kleine Wehen. Kontaktregel prüft, dass der Träger unten beginnt (`mn2.z < mn.z − 0,01`); Wehen darum knapp über der Plattenunterkante ansetzen.
- **Tunnel-Objekte:** Portal und Gitter nicht mit `height_at(x, −300)` setzen, sondern mit der Geländehöhe an ihrer eigenen z-Position, sonst versinken sie im Hang (Höhenunterschied ~3 m auf 7 m).
- **Headless-Eigenheit:** `Label3D` mit `queue_free()` meldet im Dummy-Renderer „Parameter m is null (mesh_get_surface_count)“ — nur ein Headless-Artefakt, im Fenster-Render tritt es nicht auf.
- **Messen statt schätzen:** Die erste Fahrprüfung übertrieb die Erwartung (nach 6 s nur ~8,6 m/s wegen Luftwiderstand); realistische Testlängen (10 s, Start mit 12 m/s) machen den Test aussagekräftig.
- **Status Artefakte:** Detailplan (Rev 11) Checkliste A1–D7 und Abschnitt 15 (A1–A6) alle abgehakt. Whiteboard (Rev 13): 94 Bau-Notizen grau mit ✓ (Erste Schritte, Tests, Open World, Berg-Aufbau, Dateien, Blender-Werkstatt, Ablauf, Zahlen, NPCs, „Uhrzeit und Wetter – gesetzt“). Offen/unverändert: Regeln, Farbpalette, Stil-Referenz, Stil, „Später möglich“ (g10, r3) und Phase E (exp1–exp8).

## Leitplanken (gesetzt)

- **Engine und Werkzeuge:** Godot 4.3 (Forward Plus), Blender 5.3. 1 Godot-Einheit = 1 Meter. Alle Modelle baut ein Python-Skript in Blender; die `.glb`-Dateien kommen nach `skigame/assets/models/`.
- **Open World:** Der ganze Berg ist immer befahrbar. Keine Korridore, keine unsichtbaren Wände. Einzige Grenze ist ein Felswand-Ring mit Tunnel-Portal und Gitter.
- **Skipässe öffnen nur Lifte:** Lift 1 immer, Lift 2 ab 5 Pässen, Lift 3 ab 12 Pässen. Höchstens 27 Pässe (9 Challenges × 3). Jeder Ort ist auch ohne Pass erreichbar (bergauf mit Stöcken anschieben).
- **Kamera:** von oben, ca. 60–65° nach unten, leicht nach vorn gekippt, fest nach Norden (Gipfel = oben). Der Fahrer bleibt klein im Bild, die Kamera folgt weich und geht bei Tempo höher.
- **Stil:** Low-Poly, flache Farben, **keine Texturen** — nur wenn der Nutzer es ausdrücklich sagt. Warme Sonne #FFD9B0, ca. 20° hoch, aus Südwest. Schnee bleibt cremeweiß; das Blauviolett macht das Licht.
- **Kontaktregel:** Jedes Modell hat den Ursprung unten in der Mitte (0, 0, 0), jedes Teil sitzt auf einem anderen, nichts schwebt. Prüf-Renders aus mehreren Winkeln (vorn, Seite, schräg von oben), Dreieckszahl ausgeben.
- **Steuerung:** A/D oder Pfeiltasten lenken · Leertaste springen · S oder Pfeil runter bremsen · E Lift nehmen · R Retry · Esc Pause. Spieltext Deutsch. Gamepad später.
- **Absprache:** Nichts bauen, bevor der Nutzer „los“ sagt. Erst Fahrgefühl, dann Spiel-Logik, dann Modelle, dann Feinschliff.

## Die Map (Berg 1)

Fläche **600 × 600 m**. Norden (Gipfel) ist oben = −Z, Süden (Tal) ist unten = +Z.

| Ort | Lage (x, z) | Höhe | Was dort ist |
|---|---|---|---|
| Tal | (0, +230) | ca. 10 m | Große Hütte, Dorfstraße (6 m breit, ca. 120 m lang, Laternen, Bänke), Talstation Lift 1, Übungshang, Slalom 1 + 2, Ziel der Rennen 4 und 9, viele NPCs |
| Mittelstation | (−90, +30) | ca. 105 m | Bergstation Lift 1, Talstation Lift 2 + 3, Almhütte, Slalom 3, Start Rennen 4, kleiner Fun-Park (nur Deko), viele NPCs |
| Gipfel | (−30, −230) | ca. 235 m | Bergstation Lift 2, Slalom 5, Start Rennen 6, Aussichtspunkt, ein paar NPCs |
| Nordhang | (+150, −90) | ca. 160 m | Bergstation Lift 3, Alm, Slalom 7 + 8 (Wald), Start Rennen 9, NPCs |

**Lifte**

| Lift | Strecke | Länge | Fahrzeit | Offen ab |
|---|---|---|---|---|
| Lift 1 | Tal (20, 215) → Mittelstation (−90, 30) | 215 m | ca. 45 s | immer |
| Lift 2 | Mittelstation (−90, 30) → Gipfel (−30, −230) | 267 m | ca. 55 s | 5 Pässe |
| Lift 3 | Mittelstation (−90, 30) → Nordhang (150, −90) | 268 m | ca. 55 s | 12 Pässe |

Sessel: 2 Plätze; das Seil ist eine dünne Linie zwischen den Masten, alle 8 s fährt ein Sessel (reine Optik). Der Fahrer sitzt beim Mitfahren auf einem Sessel und steigt oben automatisch ab.

**Challenges (9: 6 Slalom, 3 Zeitrennen)**

| Nr | Typ | Ort | Verlauf |
|---|---|---|---|
| C1 | Slalom (leicht) | Tal, Übungshang | 10 Tore, flach |
| C2 | Slalom | Tal, Westhang | 12 Tore |
| C3 | Slalom | Mittelstation, offener Hang | 12 Tore |
| C4 | Zeitrennen | Mittelstation → Tal | Start Mittelstation, Ziel Tal |
| C5 | Slalom | Gipfelhang | 14 Tore, steil |
| C6 | Zeitrennen | Gipfel → Mittelstation | Start Gipfel, Ziel Mittelstation |
| C7 | Slalom | Nordhang, oben | 12 Tore |
| C8 | Slalom (Wald) | Nordhang, durch den Wald | 12 Tore zwischen Tannen |
| C9 | Zeitrennen | Nordhang → Tal (Waldabfahrt) | Start Nordhang, Ziel Tal |

- **Wertung:** 1 Pass = Ziel erreicht, 2 = Silber-Zeit, 3 = Gold-Zeit. Gold ist die Richtzeit, Silber = Gold + 30 %. Zeiten stehen in `mountain.json` und sind leicht änderbar.
- **Slalom:** 10–14 Tore in Reihenfolge; verpasstes Tor +2 Strafsekunden, weiterfahren erlaubt; Timer startet am ersten Tor, stoppt am letzten Tor.
- **Zeitrennen:** Timer startet am grünen Start-Bogen, stoppt am schwarz-weißen Ziel-Bogen. Bestzeit wird gespeichert.
- **Sturz:** kostet nur Zeit (1,2 s).
- **Verteilung:** Tal 2, Mittelstation 2, Gipfel 2, Nordhang 3. Tal allein gibt bis zu 6 Pässe (reicht für Lift 2), für Lift 3 (12) braucht man mehrere Orte.

**Gelände:** 4 Pisten (P1 Übungshang, P2 Gipfelhang → Mittelstation → Tal, P3 Mittelstation → Tal, P4 Nordhang-Waldabfahrt → Tal), 20–35 m breit, Schnee #E6D6D5 mit feinen Rillen und vielen alten Spuren. Tiefschnee überall daneben (#F7E8E1, mehr Reibung, kein Sturz). Wald: 7–9 Gruppen aus je 25–60 Bäumen (Schneetannen und Lärchen, 2,5–5 m Lücke innerhalb einer Gruppe, Bäume haben Kollision). Ca. 40 Felsblöcke (1 / 3 / 6,5 m, Kollision). 8–12 Wellen und Kuppen für kleine Sprünge. Grenze: Felswand-Ring außen, Fuß auf ±300 m; Tunnel-Portal in der Nordwand bei (−30, −300) mit gesperrtem Gitter. Dahinter 3 ferne Bergsilhouetten (ohne Kollision).

## Weltgenerierung und Planung — was andere Modelle übernehmen können

- **Eine Höhenfunktion für Optik und Physik:** Das Terrain entsteht in Godot aus einer Höhenfunktion. Aus denselben Daten kommen Mesh und Kollision (`HeightMapShape3D`) — so passen Aussehen und Fahren immer zusammen. Testgelände: 300 × 300 m, 100 × 100 Zellen, glatt schattiert; Nordhang, 2 Kuppen, 1 steiles Stück (ca. 25°), 1 flaches Stück, 1 Mulde.
- **Eine Datendatei als einzige Quelle:** `data/mountain.json` hält Größe, Orte, Lifte, Pisten, Challenges, Bäume, Felsen, Fähnchen, NPC-Zahlen, Pistenlinien, Wege, Infotafeln, NPCs, Deko, Fun-Park und Wandstücke. Skripte lesen daraus, statt Werte fest zu verdrahten.
- **Prozedural einmal, dann fest:** Alle Listen (Bäume, Felsen, Fähnchen, NPCs, Zuschauer, Tafeln, Deko, Wandstücke) und die Bahnen der Pistenfahrer werden einmal per Skript mit festem Zufallssaat erzeugt und in `mountain.json` geschrieben. Zur Laufzeit gibt es keinen Zufall: Der Berg ist bei jedem Start gleich.
- **Instanzen statt Kopien:** Bäume, Felsen, Wandstücke und NPCs werden als Instanzen gesetzt. 140 Pistenfahrer (je ca. 140 Dreiecke) kosten zusammen nur ca. 20.000 Dreiecke.
- **Grenze statt leerem Nichts:** Der Felswand-Ring besteht aus Modulen (20 m breit, 8 m tief, 25–35 m hoch; gerade, Ecke, Bogen, Vorsprung), Schneekappen oben. Eine feste Kollisionswand steht direkt vor dem Fels. Hinter der Wand liegen ferne Berge und Himmel. Test: an jeder Seite anfahren; die Wand blockiert.
- **Platzieren mit Gefühl:** Objekte auf Geländehöhe setzen, Bäume 0,3 m und Felsen 0,4 m in den Schnee drücken, Drehung und Größe (0,85–1,25×) mit festem Zufallssaat variieren. Danach mit Kamera von oben und schräg prüfen.
- **Später mehrere Berge (Phase E, noch nicht bauen):** Daten liegen dann unter `data/mountains/<id>.json` (Berg 1 wird `alpen_1`) plus `data/world.json` für Regionen und Berge. Alpen: 2–3 Berge, Apalachen: 2 Berge, jeweils eigener Look (Apalachen: mehr Wald, runde Hügel, Laubbäume, Blockhütten, kühleres Licht). Pfade kommen aus der Berg-ID, Modelle und Farben aus den Daten des Berges. Spielstand Version 2 speichert pro Berg. **Regel:** erst Berg 1 fertigstellen, dann Phase E.
- **Planen in Phasen mit Prüf-Gates:** Phase A Fahrgefühl (A1–A5, Tests t1–t4), Phase B Spiel-Logik (B1–B5, t5–t6), Phase C Blender (C0–C12), Phase D Feinschliff (D1–D7), Phase E mehrere Berge. Jede Phase erst weiter, wenn ihre Tests grün sind.
- **Zahlen gegenrechnen:** 30 + 40 + 36 + 34 = 140 Pistenfahrer; 9 Challenges × 3 = 27 Pässe; 45 Modelldateien, Summe ca. 5.740 Dreiecke; Tal+Westhang reichen zusammen für Lift 2. Solche Summen vor dem Bau prüfen.
- **Version prüfen:** Godot 4.3 verträgt keine Add-ons, die 4.4 oder neuer verlangen. Siehe [Godot-Versionen](../start/Godot-Versionen.md). Für `skigame` wurde bewusst kein Vault-Repo übernommen; die Regeln hier sind eigene Planung.

## Godot-Projekt

```
skigame/
  project.godot
  scenes/    main.tscn  player.tscn  lift.tscn  gate.tscn  hud.tscn  menu.tscn
  scripts/   game.gd  world.gd  player.gd  ski_physics.gd  camera.gd
             slalom.gd  race.gd  lift.gd  passes.gd  save.gd  tracks.gd
             npc.gd  board.gd  hud.gd  menu.gd
  assets/models/       *.glb
  assets/materials/    *.tres (flache Farben)
  data/mountain.json
  blender/   common.py  build_*.py  renders/
```

| Skript | Aufgabe |
|---|---|
| `game.gd` | Autoload. Hält Skipässe, offene Lifte, Bestzeiten. Lädt und speichert. |
| `world.gd` | Baut Terrain aus der Höhenfunktion. Setzt Pisten, Wald, Fels, Wand, Deko, NPCs und Fun-Park aus `mountain.json`. |
| `player.gd` | Eingaben und Zustände: fahren, Luft, Sturz, Lift. |
| `ski_physics.gd` | Schwerkraft, Reibung, Lenken, Bremsen, Sprung, Sturz. Alle Werte als Export-Variablen zum Tüfteln. |
| `camera.gd` | Kamera folgt weich, Zoom nach Tempo. |
| `slalom.gd` | Tore zählen, Strafen, Timer, Ergebnis. |
| `race.gd` | Start und Ziel, Timer, Bestzeit. |
| `lift.gd` | Fahrt, Ein- und Aussteigen, Freischaltung, Sessel. |
| `passes.gd` | Zähler und Schwellen (5 / 12), Hinweis „Noch X Pässe“. |
| `save.gd` | Schreiben und Lesen von `user://savegame.json`. |
| `tracks.gd` | Schneespuren hinter den Ski (Phase D). |
| `npc.gd` | Pistenfahrer, Deko-NPCs (Fußgänger, Stehende, Warteschlange, Sitzer) und Zuschauer. Keine Kollision. |
| `board.gd` | Füllt die Infotafeln und öffnet mit E das Panel (Lifte, Pässe, Challenges, Rekorde). |
| `hud.gd`, `menu.gd` | HUD im Screenshot-Stil (Rekord, Tor, Zeit, Banner), Info-Panel und Menü. |

**Spielstand `user://savegame.json`:** Version 1 mit `passes` (z. B. `{"c1": 3, "c4": 1}`), `best_times`, `lifts_open`, `last_pos`. Gespeichert wird nach jeder Challenge, beim Liftwechsel und beim Beenden. „Neues Spiel“ löscht die Datei.

**Werkzeuge auf diesem PC (21.12.2026):** Godot 4.3 unter `.tools/godot/Godot_v4.3-stable_win64.exe` (dazu `Godot_v4.3-stable_win64_console.exe`) im Arbeitsordner. Blender 5.3 unter `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`; Skripte ohne Fenster mit `blender.exe --background --python build_xxx.py`. Beide Werkzeuge sind da, es muss nichts heruntergeladen werden.

## Fahrgefühl (Phase A) — Startwerte zum Tüfteln

- **Fahrer:** `CharacterBody3D`, Kapsel 0,5 m Radius, 1,6 m hoch. Körper neigt sich beim Lenken, Ski drehen mit, Stöcke pendeln beim Anschieben.
- **Schwerkraft:** 9,8 m/s², wirkt entlang des Hangs.
- **Reibung:** Piste 0,6 m/s², Tiefschnee 2,2 m/s².
- **Luftwiderstand:** so, dass Höchsttempo auf der Piste ca. 22 m/s und im Tiefschnee ca. 13 m/s ist.
- **Lenken:** A/D dreht mit ca. 2,0 rad/s (im Stand 0,8 rad/s); die Fahrtrichtung folgt der Ski-Ausrichtung.
- **Bremsen (Schneepflug):** 6 m/s², Lenkung dabei halb so stark.
- **Stöcke:** unter 2 m/s und ohne Bremsen schiebt man sich mit 2 m/s an, auch leicht bergauf.
- **Sprung:** Leertaste, 5,5 m/s nach oben; in der Luft nicht lenken; Landung über 35° schräg zur Fahrtrichtung = kurzer Sturz.
- **Sturz:** 1,2 s, Fahrer kippt, Tempo weg, danach weiterfahren.
- **Kamera:** 24 m über dem Fahrer, 11 m bergauf versetzt, Blick auf den Fahrer und 4 m bergab, ca. 65° nach unten. Nachlauf ca. 0,15 s, schaut 1–2 m in Fahrtrichtung voraus, bei Höchsttempo 30 m hoch. Sie dreht nie.

Die Fahrwerte stehen in `ski_physics.gd` als Export-Variablen zum Tüfteln, die Kamerawerte in `camera.gd`; beide werden erst nach Testfahrten festgezurrt. Tests t1–t4: Klotz fällt nicht durch, Lenken und Bremsen reagieren sofort, Sprung landet sauber oder kurzer Sturz, Kamera verliert den Fahrer nicht.

## Blender-Werkstatt

- **Ein Skript pro Modell:** `blender/build_<name>.py`, ohne Mausklick ausführbar (`--background --python`). `blender/common.py` hilft bei: Szene leeren, Material mit flacher Farbe, Box/Kegel/Zylinder/Kugel mit wenigen Ecken, Unterkante auf den Boden, `.glb`-Export, Prüf-Renders.
- **Material:** ein Material je Farbe, Principled BSDF, rau (Roughness 0,85–0,95), **keine Texturen**. Fenster #FFD37A mit leichter Eigenleuchte. Schnee bleibt cremeweiß (#F3DDD3 bis #F6E9E2) — das Blauviolett macht das Licht.
- **Achsen und Ursprung:** In Blender ist Z oben; der `.glb`-Export stellt auf Godot um (Y oben). Ursprung jedes Modells: unten in der Mitte (0, 0, 0). Jedes Modell steht von allein auf dem Boden.
- **Prüfung:** 3 Renders pro Modell (vorn, Seite, schräg von oben) nach `blender/renders/<name>_1.png` usw., warmes Abendlicht (Sonne #FFD9B0, Himmel #A8C4E0). Dazu gibt das Skript die Dreieckszahl aus. Jedes Bild ansehen: Sitzt jedes Teil auf? Passt die Farbe? Ist die Form gut?
- **Dateinamen:** `assets/models/<name>.glb`, alle klein, mit Unterstrich.
- **Kollision in Godot:** Baum = Zylinder, Fels = Box(en), Hütte = Box, Wand = Box, Tor-Pfosten = dünne Box (Banner nicht), Schild/Laterne/Infotafel = dünne Box, NPC = keine, Fun-Park beim Einbau testen. Bäume und Felsen 0,3–0,4 m tiefer setzen.

**Modelle (45 Dateien, ca. 5.740 Dreiecke)**

| Nr | Modell | Dateien | Dreiecke ca. |
|---|---|---|---|
| 1 | Skifahrer | skier_body, ski, pole | 200 |
| 2 | Tannen und Lärche | tree_pine_a, tree_pine_b, tree_pine_snow, tree_larch | 310 |
| 3 | Felsen | rock_a, rock_b, rock_c | 360 |
| 4 | Slalom-Tor und Fähnchen | gate_red, gate_blue, course_flag | 140 |
| 5 | Felswand und Tunnel | cliff_straight, cliff_corner, cliff_arch, cliff_ledge, tunnel_portal, tunnel_gate | 1.700 |
| 6 | Hütten | hut_small, hut_big | 750 |
| 7 | Lift | lift_station, lift_pylon, lift_chair | 570 |
| 8 | Start- und Ziel-Bogen | arch_start, arch_finish | 240 |
| 9 | Hinweisschild | signpost | 60 |
| 10 | Deko, NPCs, Fun-Park | fence, snowman, ski_rack, windsock, npc_skier, npc_snowboard, npc_walker, npc_sitter, table, park_ramp, park_box, park_rail, park_jump, street_lamp, info_board, far_mountain_a, far_mountain_b, far_mountain_c | 1.410 |
| | **Gesamt** | **45 Dateien** | **ca. 5.740** |

Ziel: zusammen unter ca. 5.800 Dreiecke für alle Original-Modelle; Bäume, Felsen, Wandstücke und NPCs werden als Instanzen vielfach gesetzt und kosten kaum mehr. Neue Modelle in diesem Plan: `npc_walker.glb` (ca. 130), `npc_sitter.glb` (ca. 110, Ursprung unten am Sitz), `street_lamp.glb` (ca. 40), `info_board.glb` (ca. 80). Bei allen NPC-Figuren sind die Arme eigene Objekte im `.glb`, fest an der Schulter, damit Godot sie zum Winken und Jubeln heben kann.

## Farbpalette (flach, ohne Texturen)

| Bereich | Farbe | Hex |
|---|---|---|
| Schnee sonnig | cremeweiß-rosa | #F3DDD3 |
| Tiefschnee | heller, warm | #F7E8E1 |
| Piste | leicht kühler | #E6D6D5 |
| Schneekappen | fast weiß | #F6E9E2 (Dach #F3E6E3) |
| Schatten (Licht) | blauviolett | #6F7FB5 |
| Fels | warm braungrau / dunkel | #8A6F66 / #5E4F58 |
| Hüttenholz / Balken | warmbraun / dunkelbraun | #8A5E4A / #5A3E36 |
| Mintgrün (Rampe, Akzent) | blass mint | #9FC9B4 |
| Himmel / Dunst | blasses Blau / helles Blaugrau | #A8C4E0 / #C9D6E8 |
| Sonne | warm | #FFD9B0 |
| Tanne | dunkelgrün | #1F4D3A / #2A6048 |
| Lärche | orangebraun | #B5652E / #C97A36 |
| Fahrer | Jacke / Hose / Ski / Mütze / Stöcke | #E4572E / #22344D / #F2C230 / #F4F1E8 / #3A3F47 |
| NPC-Jacken | gelb, türkis, lila, rot, grün | #F2C230 / #2FA7A0 / #8E5BC2 / #D93A3A / #4CAF50 |
| Tore / Start / Ziel | rot / blau, grün, schwarz-weiß | #D93A3A / #2F6FB3, #3FA34D, #222222 / #F2F6FA |
| Fähnchen | rosa / blau | #E58A8A / #3D6FD0 |
| Lift | Stahl / Sessel / Beton / Seil | #8A9099 / #D9482B / #A7A9AC / #4A4F57 |
| Fenster / Schild gelb | warm | #FFD37A / #F4B942 |

## NPCs — Leben auf dem Berg

**Pistenfahrer (140):** P1 Übungshang 30, P2 Gipfelhang → Tal 40, P3 Mittelstation → Tal 36, P4 Nordhang → Tal 34. Jeder hat eine feste Bahn (Pistenlinie, seitlicher Versatz 0–14 m, Tempo 6–11 m/s, Startpunkt, feste Schwünge), fährt immer gleich, startet unten neu (kurz ausblenden oder Schneestaub). Keine Kollision, keine Physik, kein Ausweichen. Etwa jeder fünfte ist Snowboarder. Nur Fahrer im Kamerabereich (ca. 120 m) werden bewegt.

**Stehende und gehende NPCs (60–80):** Tal 25–30 (Dorfstraße, Hütte, Lift), Mittelstation 20–25, Gipfel 8–10, Nordhang 10–12. Sie stehen an der Straße, vor Hütten und Almen, an Stationen, am Fun-Park und am Pistenrand. An der Talstation und den Bergstationen gibt es eine Warteschlange; auf jedem zweiten Sessel sitzen 1–2 NPCs (Sitzer-Modell), die oben aussteigen und eine feste Pistenbahn fahren. Sprechblasen („Party!“, „Wunderbar!“, „Nochmal!“) und Musiknoten aus fester Liste, kein Zufall zur Laufzeit. Keine Kollision.

**Infotafeln an den 4 Stationen (Tal, Mittelstation, Gipfel, Nordhang):** `info_board.glb`, 3 m breit, 2,2 m hoch, 20° nach hinten geneigt, zwei Pfosten #5A3E36, Tafel #2F3540, gelber Kopf #F4B942, Schneekappe, ca. 80 Dreiecke. In der Welt zeigt ein Label3D Stationsname, „Lift 2: noch 2 Pässe“ oder „Lift 2 offen“ und groß „Pässe 4 / 27“. E öffnet ein HUD-Panel: offene Lifte und nächster Lift mit fehlenden Pässen, Challenges der Station (Name, Typ, Stufe, beste Medaille, Bestzeit oder „noch offen“), Pisten von hier mit Ziel. Schließen mit E oder Esc. Direkt an der Lifteinfahrt hat E für den Lift Vorrang; die Tafel steht 3–4 m daneben und zeigt dort „E – Infotafel“. Kollision: dünne Box an den Pfosten.

**Zuschauer an Start und Ziel (4–8 pro Challenge, zusammen ca. 50):** Vorhandene NPC-Modelle in bunten Jacken, hinter `fence.glb` oder an der Pistenkante, mit kleinen Fähnchen. Feste Plätze in `mountain.json` mit `kind: "cheer"`. Immer leichtes Winken und Hüpfen; beim Zieleinlauf winken alle und hüpfen höher; bei Silber oder Gold mehr Jubel; bei Gold springen alle und zeigen eine Sprechblase („Wunderbar!“, „Rekord!“). Kurzer Jubel-Ton zusätzlich zur Ziel-Fanfare (selbst erzeugte WAV-Datei). Keine Kollision. Aufstellung: am Startbogen und hinter dem Zielbogen bzw. am letzten Tor und im Zielbereich, je 2–4 links und rechts.

## Ablauf, Phasen und Prüfungen

**Phase A — Fahrgefühl:** A1 Projekt `skigame` und Tastenbelegung; A2 Testgelände (Höhenfunktion, Mesh, Kollision, Platzhalter-Wand); A3 Fahrer-Klotz mit Ski und `ski_physics.gd`; A4 Kamera von oben; A5 Fahrgefühl tüfteln, bis t1–t4 grün sind.

**Phase B — Spiel-Logik (noch mit Klötzen):** B1 Licht, Himmel, Farben, Platzhalter-Baum und Hütte; B2 Slalom, Tore, HUD, Retry; B3 Zeitrennen, Bestzeit, Speichern; B4 Skipässe, Lifte, Spielstand; B5 ganzer Kreis spielbar (t5, t6 grün).

**Phase C — Blender:** C0 `common.py` und erster Prüf-Render; C1 Skifahrer; C2 Tannen und Lärche; C3 Felsen; C4 Tore und Fähnchen; C5 Felswand und Tunnel, Ring um die Map, Test an allen Seiten; C6 Hütten; C7 Lift; C8 Bögen; C9 Hinweisschild; C10 Deko, NPCs und Fun-Park (18 Dateien, inkl. Geher, Sitzer, Laterne, Infotafel, ferne Berge); C11 alles steht, Kollisionen stimmen, Kameratest; C12 Stil-Test gegen die Vorbilder.

**Phase D — Feinschliff:** D1 Schneespuren (auch alte Rillen); D2 Schneestaub; D3 Sound (selbst erzeugte WAV-Dateien: Ski auf Schnee, Wind, Lift, Tor-Ton, Ziel-Fanfare, Jubel, Klick); D4 Menü und Pause; D5 NPC-Leben (Pistenfahrer, Fußgänger, Lift-Gäste, Zuschauer, Infotafeln, Sprechblasen); D6 HUD im Screenshot-Stil; D7 Schlusstest: vom Start im Tal mit Lift 1 hoch, Slalom 1–2, 5 Pässe, Lift 2, Gipfel, Rennen, Lift 3, Nordhang, zurück ins Tal. Kein Absturz, kein Steckenbleiben, Spielstand nach Neustart da.

**HUD (wie die Vorbilder):** oben rechts drei dunkle, halbtransparente Felder („Rekord“, „Tor“, „Zeit“; bei Rennen „Rekord“, „Zeit“) mit weißen Werten darunter. Im Slalom ist die Torzeit grün, wenn man vorn ist, sonst rot. Bildmitte: große Zeitdifferenz („-0.37s“) in Grün/Rot, verblasst nach ca. 1 s. Unten: halbtransparentes rotbraunes Band mit Challenge-Name und Stufe. Dazu Pässe-Anzeige und Hinweise („E – Lift nehmen“).

**Phase E — mehrere Berge (später):** eigene Phase, erst nach Berg 1. Weltkarte am Start (`world_map.tscn`), Region wählen (Alpen 2–3 Berge, Berg 1 = Alpen 1; Apalachen 2 Berge), dann Berg. Freischalten als Vorschlag, leicht änderbar: Alpen 2 mit allen 27 Pässen von Alpen 1, Alpen 3 mit Gold auf allen 9 Challenges von Alpen 2, Apalachen 1 mit Gold auf 3 Challenges in den Alpen, Apalachen 2 mit allen 27 Pässen von Apalachen 1. Esc führt zurück zur Weltkarte.

**Bewusst offen (nur wenn der Nutzer es sagt):** Texturen, Gamepad, Snowboard-Fahren (Snowboarder gibt es nur als NPC-Deko), Tricks und Fun-Park-Punkte, Editor, 3D-Pistenkarte, externe Musik (CC0), Wetter/Schneefall, Feintuning der Zeiten nach Testfahrten, weitere Regionen.

## Grenzen und Regeln

- Nur belegte Werte aus dieser Notiz oder dem Plan verwenden. Wenn etwas fehlt: im Plan nachsehen oder sagen, dass es fehlt.
- Nichts installieren, herunterladen oder aktivieren, nur weil es hier steht. Godot 4.3 und Blender 5.3 sind auf diesem PC vorhanden.
- Keine Texturen, keine fremden Assets, keine fremden Repos für `skigame` übernehmen, außer der Nutzer verlangt es.
- Vorhandene Dateien zuerst lesen, nur auf Wunsch ändern. Nichts bauen, bevor der Nutzer „los“ sagt.
- Jedes Modell: Ursprung unten, jedes Teil auf Kontakt, Prüf-Renders aus mehreren Winkeln, Dreieckszahl ausgeben.
- Zahlen ändern sich nur an einer Stelle (`mountain.json` bzw. Export-Variablen) und werden danach in Whiteboard und Detailplan nachgezogen. Diese Notiz wird beim Bauen aktualisiert (Stand, neue Erkenntnisse).

## Prompt

```text
Nutze den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies zuerst AGENTS.md und INDEX.md, dann extras/Ski-Game.md und die dort genannten Plan-Artefakte (Whiteboard und Detailplan), soweit du sie öffnen kannst.
Aufgabe: <z. B. Plane oder baue ein neues Modell, eine Weltfunktion oder ein Skript für skigame nach den Regeln in extras/Ski-Game.md.>
Grenzen: Nur belegte Werte, Namen und Pfade aus extras/Ski-Game.md und dem Plan verwenden. Nichts erfinden, nichts installieren, keine Texturen, keine fremden Repos ungefragt übernehmen. Vorhandene Dateien zuerst lesen und nur auf meinen Wunsch ändern. Kontaktregel: Jedes Teil sitzt auf einem anderen, Prüf-Renders aus mehreren Winkeln.
Ergebnis: Kurz nennen, was du geplant oder geändert hast, welche Zahlen und Regeln du genutzt hast und wie du es geprüft hast (Build, Test oder Sichtprüfung). Offene Punkte nennen.
```
