---
typ: start
titel: Firnlicht-Bauprompt — Vorlage für eigene Projekte
tags: [start, regeln, prompt, vorlage, firnlicht, spiel, threejs]
aliases: [Firnlicht, Firnlicht-Bauprompt, Bauprompt Firnlicht]
---

# Firnlicht-Bauprompt — Vorlage für eigene Projekte

Herkunft: anderes Spielprojekt (Firnlicht, 3D-Open-World-Skispiel im Browser) · Technik: TypeScript, Three.js, Vite · Originaldatei: `firnlicht_prompt.txt` · Adressat laut Datei: DeepSeek V4.1 Flash
Stand: 22.12.2026 · Teil der [Regeln für alle Projekte](00-Uebersicht.md)

> [!info] Auf einen Blick
> - **Was:** ein vollständiger Bauprompt für ein eigenständiges 3D-Open-World-Skispiel. Alle Namen, Figuren, Berge, Grafiken und Klänge sind neu und selbst erzeugt; alle Modelle entstehen per Code, alle Sounds per WebAudio.
> - **Umfang:** 13 Abschnitte (0 bis 12), 9 Phasen, 64 Animationen, 50 Objekte, 6 Berge mit je 16 Herausforderungen (96), 64 Animations-Tests.
> - **Für alle Projekte:** Aufbau, Arbeitsweise und Prüfpläne sind übertragbar. Firnlicht, seine Berge und seine Zahlen sind Beispiele und gehören nicht zum Vault. Die Technik (Three.js im Browser) ist nicht an Godot oder Blender gebunden.

## Aufbau des Prompts

| Abschnitt | Inhalt |
|---|---|
| 0. So arbeitest du | Phase für Phase, vollständige Dateien, nach jeder Phase starten und Fehler beheben, Abnahmekriterien mit erfüllt/offen, auf „weiter“ warten, fertige Systeme nur bei Bedarf ändern. |
| 1. Art Direction | Holzschnitt im Abendlicht, feste Palette (8 Farben), Kamera tief hinter dem Fahrer, Sichtfeld 60 bis 78 Grad je nach Tempo, langer Schal als Erkennungszeichen. |
| 2. Architektur | Ordner `core`, `world`, `actors`, `game`, `ui`, `audio`, `data`; fester Physikschritt 1/120 s, 60 Bilder pro Sekunde, höchstens 300 Draw Calls, Instancing, drei Detailstufen, Objektpools; Eingabe frei belegbar. |
| 3. Schnee | 6 Zustände (Pulver, präpariert, Firn, Eis, Sulz, Harsch), Spuren mit 2048 × 2048-Verformungstextur, GPU-Spritzer, Glitzern, Schneefall in drei Ebenen. |
| 4. Fahrphysik | Masse 78 kg, Schwerkraft 9,81, Luftwiderstand, Kantenwinkel, Absprung, Landung, Verzeihfenster 0,12 s; Reibwert, Kantengriff und Spurtiefe je Schneezustand. |
| 5. Figur und Animationen | Skelett, prozedurale Posen, 64 Animationen mit Auslöser, Zielpose, Ablauf, Nachschwingen und Prüfung. |
| 6. Bäume und Objekte | 50 Objekte, jedes mit eigener Geometriefunktion, Zufallssaat, Schneekappe, Kollision und drei Detailstufen. |
| 7. Menschen und Lifte | Bis 150 NPC als Instanzen, Zustandsautomat, Sichtkegel 30 Grad, Lifte an festen Splines. |
| 8. Berge und Herausforderungen | 6 Berge (Rabenkar, Glockenfirn, Kupfergrat, Nebelmoos, Sturmhorn, Lichtertal), 96 Herausforderungen, Wertung Kupfer/Silber/Gold, Neustart in unter 1 s, Testfahrt-Bot für jede Strecke. |
| 9. Oberfläche, Karte, Speichern | HUD am Rand, drehbare 3D-Karte im Holzschnittstil, Menüs, Speichern in `localStorage`, Barrierefreiheit. |
| 10. Ton | Fahrgeräusch aus gefiltertem Rauschen, Wind, Lifte, Glocken, generative Musik. |
| 11. Endabnahme | 60 Bilder pro Sekunde, keine Konsolenfehler, alle Herausforderungen schaffbar, Speichern überlebt Neuladen, 30 Minuten ohne Speicherwachstum. |
| 12. Prüfplan je Animation | 64 Tests, je Animation von der Seite, von vorn und aus der Spielkamera. |

## Was auf jedes Projekt übertragbar ist

- **Arbeitsweise:** Phase für Phase, vollständige Dateien, nach jeder Phase starten und Abnahmekriterien mit erfüllt/offen prüfen.
- **Zahlen und Budgets:** alle Zahlen in `data` als JSON, fester Physikschritt 1/120 s, 60 Bilder pro Sekunde, höchstens 300 Draw Calls, Instancing, drei Detailstufen.
- **Inhalte mit Prüfplan:** jede Animation und jede Strecke einzeln prüfen; Strecken mit einem Testfahrt-Bot auf Schaffbarkeit.
- **Art Direction:** Stil, Palette und Kamerawerte vor dem Bau festlegen.
- **Schlussprüfung:** Endabnahme mit klaren, messbaren Kriterien.

## So nutzt du den Prompt

- Für ein eigenes Spiel: Struktur und Regeln übernehmen und Projektname, Stil, Berge, Objekte, Animationen und Zahlen austauschen. Nichts aus Firnlicht blind übernehmen.
- Für einen Chat ohne Dateizugriff: den vollständigen Prompt unten kopieren und die Werte anpassen.
- Der Prompt unten steht Wort für Wort wie in der Originaldatei (`firnlicht_prompt.txt`).

## Vollständiger Prompt (Original)

```text
FIRNLICHT – BAUPROMPT FÜR DEEPSEEK V4.1 FLASH

0. SO ARBEITEST DU
Du baust ein eigenständiges 3D-Open-World-Skispiel namens Firnlicht. Alle Namen, Figuren, Berge, Grafiken und Klänge sind neu und selbst erzeugt; übernimm nichts aus bestehenden Spielen.
Technik: TypeScript, Three.js, Vite, läuft im Browser. Alle Modelle entstehen per Code aus Grundkörpern und eigenen Geometrien, alle Sounds per WebAudio.
Regeln: Arbeite Phase für Phase. Lies vor jeder Phase nur Abschnitt 1, 2 und die Abschnitte der Phase. Liefere immer vollständige Dateien, keine Platzhalter. Starte nach jeder Phase das Spiel, behebe Fehler, liste die Abnahmekriterien mit erfüllt/offen und warte auf "weiter". Ändere fertige Systeme nur, wenn nötig.
Phasen: 1 Gelände und Kamera. 2 Schnee. 3 Fahrphysik. 4 Figur und Animationen. 5 Bäume und Objekte. 6 Menschen und Lifte. 7 Herausforderungen. 8 Menüs, Karte, Speichern. 9 Ton und Feinschliff.

1. ART DIRECTION
Stil wie ein lebendiger Holzschnitt im Abendlicht: Schatten als feine Schraffur im Shader, klare Silhouetten, dezente Papierkörnung. Palette: Schnee hell #F4EFE6, Schnee Schatten #6F8FA6, Himmel oben #24405A, Horizont #F2A774, Nadelgrün #1F4D47, Holz #7A4B35, Akzent #E4572E, Gold #E9B44C. Kamera: tief hinter dem Fahrer (4 bis 7 m Abstand, 1,8 m Höhe), Sichtfeld 60 bis 78 Grad je nach Tempo, weiches Nachziehen mit Federwert 8, nie durch Gelände. Jede Figur trägt einen langen wehenden Schal als Erkennungszeichen.

2. ARCHITEKTUR
Ordner: core (Loop, Zeit, Eingabe, Events), world (Terrain, Schnee, Vegetation, Objekte, Wetter), actors (Spieler, NPC, Animation, Physik), game (Herausforderungen, Wertung, Speichern), ui, audio, data (alle Zahlen als JSON).
Fester Physikschritt 1/120 s, Rendern interpoliert. Ziel: 60 Bilder pro Sekunde, höchstens 300 Draw Calls, Instancing für Wiederholtes, drei Detailstufen, Objektpools, keine Speicheranforderungen im Frame.
Eingabe: Tastatur, Gamepad, Touch; frei belegbar. A/D lenken, W Hocke, S bremsen, Leertaste Sprung (halten lädt), J/K/L/I Griffe, Q/E Drehen, R Zurücksetzen.

3. SCHNEE
Zustände: Pulver, präpariert, Firn, Eis, Sulz, Harsch. Pro Zustand Reibung, Kantengriff, Spurtiefe, Spritzmenge, Klang. Spuren: Verformungstextur 2048 x 2048 um den Spieler, Stempel je Ski, Rand leicht aufgeworfen, Verblassen bei Schneefall in 90 s. Spritzer: GPU-Partikel, Menge = Tempo mal Kantenwinkel mal Zustandsfaktor. Glitzern: blickwinkelabhängiges Rauschen, nur im Sonnenlicht. Schneefall in drei Ebenen, Wind mit Böen verschiebt Flocken, Schals und Baumspitzen.

4. FAHRPHYSIK
Masse 78 kg, Schwerkraft 9,81, Hangabtrieb entlang der Geländenormale, Luftwiderstand 0,5*1,2*cwA*v² mit cwA 0,55 stehend und 0,32 in der Hocke. Kurvenradius aus Skitaillierung 16 m mal Kosinus des Kantenwinkels. Querkraft über Grenze führt zum Rutschen. Absprung: Grundimpuls 3 m/s, voll geladen 5 m/s. Landung gut bis 20 Grad Abweichung, wackelig bis 40 Grad, darüber Sturz. Verzeihfenster für Sprung 0,12 s.

Zustand Pulver: Reibwert 0.08, Kantengriff 0.55, Spurtiefe 18 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.
Zustand präpariert: Reibwert 0.05, Kantengriff 0.8, Spurtiefe 5 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.
Zustand Firn: Reibwert 0.045, Kantengriff 0.75, Spurtiefe 4 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.
Zustand Eis: Reibwert 0.02, Kantengriff 0.35, Spurtiefe 1 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.
Zustand Sulz: Reibwert 0.11, Kantengriff 0.6, Spurtiefe 12 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.
Zustand Harsch: Reibwert 0.06, Kantengriff 0.5, Spurtiefe 9 cm, eigener Rauschklang und eigene Partikelgröße; Übergänge zwischen Zuständen über 1,5 m weich mischen.

5. FIGUR UND ANIMATIONEN
Skelett: Becken, Wirbelsäule 3, Hals, Kopf, je Arm Schulter/Ober/Unter/Hand, je Bein Ober/Unter/Fuß, Ski oder Board als eigene Knochen, Schal 8 Glieder mit Federphysik. Animationen sind prozedurale Posen mit Überblendung und Fuß-IK. Winkel in Grad, positiv bedeutet Beugung.


5.1 Animation: Grundfahrt Parallelschwung links
Auslöser: Zustandsautomat wechselt nach „Grundfahrt Parallelschwung links“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 40, Oberkörper 35 vorgeneigt, Arme 20 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.2 Animation: Parallelschwung rechts
Auslöser: Zustandsautomat wechselt nach „Parallelschwung rechts“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 50, Knie 50, Oberkörper 5 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.3 Animation: Carving links
Auslöser: Zustandsautomat wechselt nach „Carving links“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 15, Knie 105, Oberkörper 35 vorgeneigt, Arme 20 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.4 Animation: Carving rechts
Auslöser: Zustandsautomat wechselt nach „Carving rechts“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 55, Knie 110, Oberkörper 35 vorgeneigt, Arme 20 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.5 Animation: Schussfahrt
Auslöser: Zustandsautomat wechselt nach „Schussfahrt“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 40, Knie 40, Oberkörper 10 vorgeneigt, Arme 60 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.6 Animation: tiefe Hocke
Auslöser: Zustandsautomat wechselt nach „tiefe Hocke“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 35, Oberkörper 10 vorgeneigt, Arme 20 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.7 Animation: Schneepflug
Auslöser: Zustandsautomat wechselt nach „Schneepflug“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 70, Knie 70, Oberkörper 40 vorgeneigt, Arme 85 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.8 Animation: Hockey-Stopp links
Auslöser: Zustandsautomat wechselt nach „Hockey-Stopp links“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 65, Knie 55, Oberkörper 10 vorgeneigt, Arme 60 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.9 Animation: Hockey-Stopp rechts
Auslöser: Zustandsautomat wechselt nach „Hockey-Stopp rechts“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 30, Knie 30, Oberkörper 10 vorgeneigt, Arme 80 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.10 Animation: Stockschub
Auslöser: Zustandsautomat wechselt nach „Stockschub“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 40, Knie 25, Oberkörper 10 vorgeneigt, Arme 65 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.11 Animation: Schlittschuhschritt
Auslöser: Zustandsautomat wechselt nach „Schlittschuhschritt“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 15, Knie 30, Oberkörper 25 vorgeneigt, Arme 90 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.12 Animation: Seitrutschen
Auslöser: Zustandsautomat wechselt nach „Seitrutschen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 60, Knie 110, Oberkörper 40 vorgeneigt, Arme 60 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.13 Animation: Rückwärtsfahren
Auslöser: Zustandsautomat wechselt nach „Rückwärtsfahren“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 75, Oberkörper 15 vorgeneigt, Arme 30 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.14 Animation: Absprung laden
Auslöser: Zustandsautomat wechselt nach „Absprung laden“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 55, Oberkörper 35 vorgeneigt, Arme 75 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.15 Animation: Absprung
Auslöser: Zustandsautomat wechselt nach „Absprung“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 80, Oberkörper 25 vorgeneigt, Arme 35 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.16 Animation: Flugpose ruhig
Auslöser: Zustandsautomat wechselt nach „Flugpose ruhig“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 80, Oberkörper 20 vorgeneigt, Arme 35 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.17 Animation: saubere Landung
Auslöser: Zustandsautomat wechselt nach „saubere Landung“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 60, Knie 55, Oberkörper 5 vorgeneigt, Arme 90 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.18 Animation: wackelige Landung
Auslöser: Zustandsautomat wechselt nach „wackelige Landung“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 10, Knie 40, Oberkörper 35 vorgeneigt, Arme 70 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.19 Animation: harte Landung
Auslöser: Zustandsautomat wechselt nach „harte Landung“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 45, Knie 105, Oberkörper 35 vorgeneigt, Arme 75 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.20 Animation: Sturz vorwärts
Auslöser: Zustandsautomat wechselt nach „Sturz vorwärts“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 60, Knie 80, Oberkörper 5 vorgeneigt, Arme 45 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.21 Animation: Sturz rückwärts
Auslöser: Zustandsautomat wechselt nach „Sturz rückwärts“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 15, Knie 70, Oberkörper 5 vorgeneigt, Arme 30 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.22 Animation: Sturz seitlich
Auslöser: Zustandsautomat wechselt nach „Sturz seitlich“, sobald Eingabe und Physik dazu passen; Priorität hoch, unterbricht alles.
Zielpose: Hüfte 55, Knie 20, Oberkörper 10 vorgeneigt, Arme 45 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.23 Animation: Aufstehen
Auslöser: Zustandsautomat wechselt nach „Aufstehen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 75, Oberkörper 40 vorgeneigt, Arme 30 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.24 Animation: Stehen und Atmen
Auslöser: Zustandsautomat wechselt nach „Stehen und Atmen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 65, Oberkörper 10 vorgeneigt, Arme 35 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.25 Animation: Umschauen
Auslöser: Zustandsautomat wechselt nach „Umschauen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 65, Knie 45, Oberkörper 5 vorgeneigt, Arme 45 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.26 Animation: Winken
Auslöser: Zustandsautomat wechselt nach „Winken“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 70, Knie 100, Oberkörper 25 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.27 Animation: Jubeln
Auslöser: Zustandsautomat wechselt nach „Jubeln“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 55, Oberkörper 30 vorgeneigt, Arme 50 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.28 Animation: Enttäuschung
Auslöser: Zustandsautomat wechselt nach „Enttäuschung“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 65, Knie 55, Oberkörper 20 vorgeneigt, Arme 90 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.29 Animation: Lift einsteigen
Auslöser: Zustandsautomat wechselt nach „Lift einsteigen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 60, Oberkörper 20 vorgeneigt, Arme 70 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.30 Animation: Lift sitzen
Auslöser: Zustandsautomat wechselt nach „Lift sitzen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 25, Knie 35, Oberkörper 20 vorgeneigt, Arme 90 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.31 Animation: Lift aussteigen
Auslöser: Zustandsautomat wechselt nach „Lift aussteigen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 55, Knie 20, Oberkörper 40 vorgeneigt, Arme 70 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.32 Animation: Bügellift fahren
Auslöser: Zustandsautomat wechselt nach „Bügellift fahren“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 70, Knie 50, Oberkörper 40 vorgeneigt, Arme 40 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.33 Animation: Rail anfahren
Auslöser: Zustandsautomat wechselt nach „Rail anfahren“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 80, Oberkörper 10 vorgeneigt, Arme 40 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.34 Animation: Rail quer
Auslöser: Zustandsautomat wechselt nach „Rail quer“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 55, Knie 90, Oberkörper 15 vorgeneigt, Arme 90 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.35 Animation: Rail längs
Auslöser: Zustandsautomat wechselt nach „Rail längs“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 10, Knie 20, Oberkörper 10 vorgeneigt, Arme 35 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.36 Animation: Buckelpiste
Auslöser: Zustandsautomat wechselt nach „Buckelpiste“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 30, Knie 50, Oberkörper 25 vorgeneigt, Arme 50 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.37 Animation: Tiefschnee schweben
Auslöser: Zustandsautomat wechselt nach „Tiefschnee schweben“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 25, Oberkörper 30 vorgeneigt, Arme 85 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.38 Animation: Eis ausgleichen
Auslöser: Zustandsautomat wechselt nach „Eis ausgleichen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 50, Knie 100, Oberkörper 5 vorgeneigt, Arme 85 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.39 Animation: Gleitschirm starten
Auslöser: Zustandsautomat wechselt nach „Gleitschirm starten“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 40, Oberkörper 40 vorgeneigt, Arme 30 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.40 Animation: Gleitschirm lenken
Auslöser: Zustandsautomat wechselt nach „Gleitschirm lenken“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 70, Knie 35, Oberkörper 5 vorgeneigt, Arme 50 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.41 Animation: Gleitschirm landen
Auslöser: Zustandsautomat wechselt nach „Gleitschirm landen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 50, Knie 90, Oberkörper 5 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.42 Animation: Seilrutsche
Auslöser: Zustandsautomat wechselt nach „Seilrutsche“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 100, Oberkörper 40 vorgeneigt, Arme 50 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.43 Animation: Gehen mit Ski
Auslöser: Zustandsautomat wechselt nach „Gehen mit Ski“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 85, Oberkörper 10 vorgeneigt, Arme 75 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.44 Animation: Ski anschnallen
Auslöser: Zustandsautomat wechselt nach „Ski anschnallen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 40, Knie 30, Oberkörper 20 vorgeneigt, Arme 60 vom Körper abgespreizt, Seitneigung bis 30.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.45 Animation: Ski abschnallen
Auslöser: Zustandsautomat wechselt nach „Ski abschnallen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 60, Oberkörper 15 vorgeneigt, Arme 85 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.46 Animation: Board Kante vorne
Auslöser: Zustandsautomat wechselt nach „Board Kante vorne“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 55, Oberkörper 15 vorgeneigt, Arme 80 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.47 Animation: Board Kante hinten
Auslöser: Zustandsautomat wechselt nach „Board Kante hinten“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 25, Knie 75, Oberkörper 30 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.48 Animation: Board anschnallen
Auslöser: Zustandsautomat wechselt nach „Board anschnallen“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 50, Knie 90, Oberkörper 40 vorgeneigt, Arme 15 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.49 Animation: Spitzengriff
Auslöser: Zustandsautomat wechselt nach „Spitzengriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 15, Knie 55, Oberkörper 10 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.50 Animation: Endgriff
Auslöser: Zustandsautomat wechselt nach „Endgriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 30, Knie 40, Oberkörper 35 vorgeneigt, Arme 55 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.51 Animation: Außenkantengriff
Auslöser: Zustandsautomat wechselt nach „Außenkantengriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 15, Knie 60, Oberkörper 5 vorgeneigt, Arme 40 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.52 Animation: Innenkantengriff
Auslöser: Zustandsautomat wechselt nach „Innenkantengriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 60, Knie 30, Oberkörper 25 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.53 Animation: Kreuzgriff
Auslöser: Zustandsautomat wechselt nach „Kreuzgriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 15, Knie 90, Oberkörper 5 vorgeneigt, Arme 65 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.54 Animation: Doppelgriff
Auslöser: Zustandsautomat wechselt nach „Doppelgriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 10, Knie 100, Oberkörper 20 vorgeneigt, Arme 30 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.25 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.55 Animation: Schalgriff
Auslöser: Zustandsautomat wechselt nach „Schalgriff“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 25, Knie 65, Oberkörper 25 vorgeneigt, Arme 45 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.56 Animation: Sternsprung
Auslöser: Zustandsautomat wechselt nach „Sternsprung“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 20, Oberkörper 25 vorgeneigt, Arme 20 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.57 Animation: Drehung 180
Auslöser: Zustandsautomat wechselt nach „Drehung 180“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 25, Knie 90, Oberkörper 10 vorgeneigt, Arme 80 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.58 Animation: Drehung 360
Auslöser: Zustandsautomat wechselt nach „Drehung 360“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 65, Knie 50, Oberkörper 20 vorgeneigt, Arme 65 vom Körper abgespreizt, Seitneigung bis 5.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.59 Animation: Drehung 540
Auslöser: Zustandsautomat wechselt nach „Drehung 540“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 10, Knie 40, Oberkörper 5 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 25.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.6 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.60 Animation: Drehung 720
Auslöser: Zustandsautomat wechselt nach „Drehung 720“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 10, Knie 30, Oberkörper 35 vorgeneigt, Arme 60 vom Körper abgespreizt, Seitneigung bis 20.
Ablauf: Einleitung 0.12 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.15 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.61 Animation: Drehung 900
Auslöser: Zustandsautomat wechselt nach „Drehung 900“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 45, Knie 45, Oberkörper 15 vorgeneigt, Arme 55 vom Körper abgespreizt, Seitneigung bis 15.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.62 Animation: Vorwärtssalto
Auslöser: Zustandsautomat wechselt nach „Vorwärtssalto“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 35, Knie 105, Oberkörper 30 vorgeneigt, Arme 50 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.15 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.3 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.63 Animation: Rückwärtssalto
Auslöser: Zustandsautomat wechselt nach „Rückwärtssalto“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 20, Knie 20, Oberkörper 30 vorgeneigt, Arme 75 vom Körper abgespreizt, Seitneigung bis 0.
Ablauf: Einleitung 0.18 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.45 s (Zielpose erreichen und halten), Ausklang 0.2 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

5.64 Animation: Schraubensalto
Auslöser: Zustandsautomat wechselt nach „Schraubensalto“, sobald Eingabe und Physik dazu passen; Priorität normal, darf von Landung und Sturz unterbrochen werden.
Zielpose: Hüfte 25, Knie 100, Oberkörper 5 vorgeneigt, Arme 25 vom Körper abgespreizt, Seitneigung bis 10.
Ablauf: Einleitung 0.1 s (Gewicht verlagern, Blick geht voraus), Hauptteil 0.35 s (Zielpose erreichen und halten), Ausklang 0.4 s (weich zur nächsten Pose).
Nachschwingen: Hände folgen dem Körper mit 0,06 s Verzögerung, der Schal reagiert auf Fahrtwind und Drehrate, der Kopf stabilisiert zum Horizont.
Prüfung: In einer Testszene mit Zeitlupe 0,25 ansehen; Füße bleiben an der Bindung, keine Gelenke überstreckt, kein Sprung zwischen Posen.

6. BÄUME UND OBJEKTE
Jedes Objekt: eigene Geometriefunktion mit Zufallssaat, Schneekappe auf Oberseiten, Kollisionsform, drei Detailstufen.


6.1 Zirbe
Bau: Funktion erzeugt Zirbe mit etwa 6 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.2 Lärche
Bau: Funktion erzeugt Lärche mit etwa 1.2 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.3 Fichte jung
Bau: Funktion erzeugt Fichte jung mit etwa 9 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.4 Fichte alt
Bau: Funktion erzeugt Fichte alt mit etwa 6 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.5 Tanne
Bau: Funktion erzeugt Tanne mit etwa 9 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.6 Latschenbusch
Bau: Funktion erzeugt Latschenbusch mit etwa 12 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.7 tote Wurzelkiefer
Bau: Funktion erzeugt tote Wurzelkiefer mit etwa 2 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.8 Birke
Bau: Funktion erzeugt Birke mit etwa 9 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.9 Heustadel
Bau: Funktion erzeugt Heustadel mit etwa 12 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.10 Berghütte
Bau: Funktion erzeugt Berghütte mit etwa 9 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.11 Gasthaus
Bau: Funktion erzeugt Gasthaus mit etwa 6 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.12 Kapelle
Bau: Funktion erzeugt Kapelle mit etwa 12 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.13 Glockenturm
Bau: Funktion erzeugt Glockenturm mit etwa 12 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.14 Sessellift-Stütze
Bau: Funktion erzeugt Sessellift-Stütze mit etwa 1.2 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.15 Sessel
Bau: Funktion erzeugt Sessel mit etwa 9 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.16 Gondel
Bau: Funktion erzeugt Gondel mit etwa 4.5 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.17 Bügellift
Bau: Funktion erzeugt Bügellift mit etwa 1.2 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.18 Talstation
Bau: Funktion erzeugt Talstation mit etwa 9 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.19 Bergstation
Bau: Funktion erzeugt Bergstation mit etwa 3 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.20 Schneekanone
Bau: Funktion erzeugt Schneekanone mit etwa 12 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.21 Pistenraupe
Bau: Funktion erzeugt Pistenraupe mit etwa 6 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.22 Schneemobil
Bau: Funktion erzeugt Schneemobil mit etwa 1.2 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.23 Fangnetz
Bau: Funktion erzeugt Fangnetz mit etwa 12 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.24 Holzzaun
Bau: Funktion erzeugt Holzzaun mit etwa 2 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.25 Wegweiser
Bau: Funktion erzeugt Wegweiser mit etwa 9 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.26 Laterne
Bau: Funktion erzeugt Laterne mit etwa 12 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.27 Feuerschale
Bau: Funktion erzeugt Feuerschale mit etwa 4.5 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.28 Liegestuhl
Bau: Funktion erzeugt Liegestuhl mit etwa 6 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.29 Skiständer
Bau: Funktion erzeugt Skiständer mit etwa 6 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.30 Brunnen
Bau: Funktion erzeugt Brunnen mit etwa 3 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.31 Holzstoß
Bau: Funktion erzeugt Holzstoß mit etwa 6 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.32 Felsblock
Bau: Funktion erzeugt Felsblock mit etwa 4.5 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.33 Felsnadel
Bau: Funktion erzeugt Felsnadel mit etwa 3 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.34 Eisfall
Bau: Funktion erzeugt Eisfall mit etwa 9 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.35 gefrorener See
Bau: Funktion erzeugt gefrorener See mit etwa 9 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.36 Bachbrücke
Bau: Funktion erzeugt Bachbrücke mit etwa 4.5 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.37 Sprungschanze
Bau: Funktion erzeugt Sprungschanze mit etwa 12 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.38 Kicker klein
Bau: Funktion erzeugt Kicker klein mit etwa 2 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.39 Kicker groß
Bau: Funktion erzeugt Kicker groß mit etwa 4.5 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.40 Rail gerade
Bau: Funktion erzeugt Rail gerade mit etwa 4.5 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.41 Rail geknickt
Bau: Funktion erzeugt Rail geknickt mit etwa 4.5 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.42 Box
Bau: Funktion erzeugt Box mit etwa 2 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.43 Halfpipe
Bau: Funktion erzeugt Halfpipe mit etwa 6 m Leitmaß und 3 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.44 Slalomstange
Bau: Funktion erzeugt Slalomstange mit etwa 9 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.45 Torbogen
Bau: Funktion erzeugt Torbogen mit etwa 3 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 2000 Dreiecke, mittel 666, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.46 Startgatter
Bau: Funktion erzeugt Startgatter mit etwa 12 m Leitmaß und 7 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 800 Dreiecke, mittel 266, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.47 Zieltuch
Bau: Funktion erzeugt Zieltuch mit etwa 1.2 m Leitmaß und 5 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 500 Dreiecke, mittel 166, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.48 Aussichtsfernrohr
Bau: Funktion erzeugt Aussichtsfernrohr mit etwa 4.5 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.49 Lawinenverbauung
Bau: Funktion erzeugt Lawinenverbauung mit etwa 1.2 m Leitmaß und 4 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 300 Dreiecke, mittel 100, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

6.50 Wetterstation
Bau: Funktion erzeugt Wetterstation mit etwa 4.5 m Leitmaß und 6 Varianten; Proportionen um 15 Prozent zufällig, Farben nur aus der Palette.
Budget: nah höchstens 1200 Dreiecke, mittel 400, fern als flache Silhouette; gleiche Varianten per Instancing.
Schnee und Licht: Kappe dort, wo die Normale nach oben zeigt, Schraffur auf der sonnenabgewandten Seite, langer Schlagschatten.
Verhalten: Kollision mit vereinfachter Form; bei Berührung passender Klang, bewegliche Teile reagieren auf Wind.
Platzierung: nur auf geeigneter Hangneigung, mit Mindestabstand, nie in Start-, Ziel- oder Landezonen.

7. MENSCHEN UND LIFTE
Bis 150 NPC, fern als Instanzen. Verhalten als Zustandsautomat: fahren, anstehen, liften, rasten, stürzen, helfen. Ausweichen über Sichtkegel 30 Grad. Sprechblasen auf Deutsch, selbst geschrieben. Lifte befördern Spieler und NPC auf festen Splines; Einstieg automatisch, Kamera frei drehbar.


8. BERGE UND HERAUSFORDERUNGEN
Wertung: drei Stufen Kupfer, Silber, Gold. Neustart in unter 1 s. Geist der Bestzeit. Jede Strecke mit Testfahrt-Bot auf Schaffbarkeit prüfen.


Berg Rabenkar: dichter Zirbenwald, sanfte Hänge, Lernberg. Größe 1.5 x 2.0 km, Höhenunterschied 350 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 2 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 0 Medaillen.

Herausforderung 1: Rabenkar – Slalom 1
Aufbau: 450 m Strecke, 10 Tore, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 46.7 s, Silber 39.8 s, Gold 34.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 2: Rabenkar – Abfahrt 1
Aufbau: 850 m Strecke, 11 Kontrollpunkte, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 88.3 s, Silber 75.2 s, Gold 65.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 3: Rabenkar – Sprungwettbewerb 1
Aufbau: 750 m Strecke, 7 Schanzen, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 77.9 s, Silber 66.3 s, Gold 57.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 4: Rabenkar – Trickpark 1
Aufbau: 750 m Strecke, 11 Rails und Kicker, nutzbare Breite 18 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 77.9 s, Silber 66.3 s, Gold 57.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 5: Rabenkar – Verfolgung 1
Aufbau: 400 m Strecke, 12 Wegmarken, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 41.5 s, Silber 35.4 s, Gold 30.8 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 6: Rabenkar – Gleitflug 1
Aufbau: 250 m Strecke, 17 Luftringe, nutzbare Breite 16 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 26.0 s, Silber 22.1 s, Gold 19.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 7: Rabenkar – Lieferfahrt 1
Aufbau: 650 m Strecke, 10 Übergaben, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 67.5 s, Silber 57.5 s, Gold 50.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 8: Rabenkar – Freeride 1
Aufbau: 850 m Strecke, 7 Fahnen, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 88.3 s, Silber 75.2 s, Gold 65.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 9: Rabenkar – Slalom 2
Aufbau: 350 m Strecke, 15 Tore, nutzbare Breite 10 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 33.8 s, Silber 28.7 s, Gold 25.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 10: Rabenkar – Abfahrt 2
Aufbau: 650 m Strecke, 12 Kontrollpunkte, nutzbare Breite 18 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 62.7 s, Silber 53.4 s, Gold 46.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 11: Rabenkar – Sprungwettbewerb 2
Aufbau: 650 m Strecke, 6 Schanzen, nutzbare Breite 6 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 62.7 s, Silber 53.4 s, Gold 46.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 12: Rabenkar – Trickpark 2
Aufbau: 1300 m Strecke, 6 Rails und Kicker, nutzbare Breite 9 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 125.4 s, Silber 106.8 s, Gold 92.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 13: Rabenkar – Verfolgung 2
Aufbau: 450 m Strecke, 16 Wegmarken, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 43.4 s, Silber 37.0 s, Gold 32.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 14: Rabenkar – Gleitflug 2
Aufbau: 900 m Strecke, 10 Luftringe, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 86.8 s, Silber 73.9 s, Gold 64.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 15: Rabenkar – Lieferfahrt 2
Aufbau: 550 m Strecke, 11 Übergaben, nutzbare Breite 17 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 53.0 s, Silber 45.2 s, Gold 39.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 16: Rabenkar – Freeride 2
Aufbau: 900 m Strecke, 11 Fahnen, nutzbare Breite 5 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 86.8 s, Silber 73.9 s, Gold 64.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: dichter Zirbenwald, sanfte Hänge, Lernberg; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Berg Glockenfirn: Gletscher mit Spalten und Eisbrüchen. Größe 1.8 x 2.3 km, Höhenunterschied 440 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 2 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 12 Medaillen.

Herausforderung 17: Glockenfirn – Slalom 1
Aufbau: 1250 m Strecke, 18 Tore, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 120.5 s, Silber 102.7 s, Gold 89.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 18: Glockenfirn – Abfahrt 1
Aufbau: 1100 m Strecke, 14 Kontrollpunkte, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 106.1 s, Silber 90.4 s, Gold 78.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 19: Glockenfirn – Sprungwettbewerb 1
Aufbau: 350 m Strecke, 17 Schanzen, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 33.8 s, Silber 28.7 s, Gold 25.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 20: Glockenfirn – Trickpark 1
Aufbau: 900 m Strecke, 17 Rails und Kicker, nutzbare Breite 12 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 86.8 s, Silber 73.9 s, Gold 64.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 21: Glockenfirn – Verfolgung 1
Aufbau: 450 m Strecke, 15 Wegmarken, nutzbare Breite 15 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 43.4 s, Silber 37.0 s, Gold 32.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 22: Glockenfirn – Gleitflug 1
Aufbau: 1000 m Strecke, 10 Luftringe, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 96.4 s, Silber 82.1 s, Gold 71.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 23: Glockenfirn – Lieferfahrt 1
Aufbau: 450 m Strecke, 14 Übergaben, nutzbare Breite 7 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 43.4 s, Silber 37.0 s, Gold 32.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 24: Glockenfirn – Freeride 1
Aufbau: 900 m Strecke, 13 Fahnen, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 86.8 s, Silber 73.9 s, Gold 64.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 25: Glockenfirn – Slalom 2
Aufbau: 700 m Strecke, 10 Tore, nutzbare Breite 9 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 63.0 s, Silber 53.7 s, Gold 46.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 26: Glockenfirn – Abfahrt 2
Aufbau: 1250 m Strecke, 17 Kontrollpunkte, nutzbare Breite 9 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 112.5 s, Silber 95.8 s, Gold 83.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 27: Glockenfirn – Sprungwettbewerb 2
Aufbau: 1250 m Strecke, 12 Schanzen, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 112.5 s, Silber 95.8 s, Gold 83.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 28: Glockenfirn – Trickpark 2
Aufbau: 1000 m Strecke, 10 Rails und Kicker, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 90.0 s, Silber 76.7 s, Gold 66.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 29: Glockenfirn – Verfolgung 2
Aufbau: 850 m Strecke, 16 Wegmarken, nutzbare Breite 6 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 76.5 s, Silber 65.2 s, Gold 56.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 30: Glockenfirn – Gleitflug 2
Aufbau: 1250 m Strecke, 8 Luftringe, nutzbare Breite 7 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 112.5 s, Silber 95.8 s, Gold 83.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 31: Glockenfirn – Lieferfahrt 2
Aufbau: 550 m Strecke, 7 Übergaben, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 49.5 s, Silber 42.2 s, Gold 36.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 32: Glockenfirn – Freeride 2
Aufbau: 1000 m Strecke, 18 Fahnen, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 90.0 s, Silber 76.7 s, Gold 66.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Gletscher mit Spalten und Eisbrüchen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Berg Kupfergrat: schmale Grate und steile Rinnen. Größe 2.1 x 2.6 km, Höhenunterschied 530 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 3 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 24 Medaillen.

Herausforderung 33: Kupfergrat – Slalom 1
Aufbau: 950 m Strecke, 9 Tore, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 85.5 s, Silber 72.8 s, Gold 63.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 34: Kupfergrat – Abfahrt 1
Aufbau: 950 m Strecke, 18 Kontrollpunkte, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 85.5 s, Silber 72.8 s, Gold 63.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 35: Kupfergrat – Sprungwettbewerb 1
Aufbau: 1100 m Strecke, 8 Schanzen, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 99.0 s, Silber 84.3 s, Gold 73.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 36: Kupfergrat – Trickpark 1
Aufbau: 350 m Strecke, 9 Rails und Kicker, nutzbare Breite 7 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 31.5 s, Silber 26.8 s, Gold 23.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 37: Kupfergrat – Verfolgung 1
Aufbau: 1100 m Strecke, 11 Wegmarken, nutzbare Breite 6 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 99.0 s, Silber 84.3 s, Gold 73.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 38: Kupfergrat – Gleitflug 1
Aufbau: 600 m Strecke, 11 Luftringe, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 54.0 s, Silber 46.0 s, Gold 40.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 39: Kupfergrat – Lieferfahrt 1
Aufbau: 1150 m Strecke, 10 Übergaben, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 103.5 s, Silber 88.2 s, Gold 76.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 40: Kupfergrat – Freeride 1
Aufbau: 900 m Strecke, 6 Fahnen, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 81.0 s, Silber 69.0 s, Gold 60.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 41: Kupfergrat – Slalom 2
Aufbau: 1050 m Strecke, 12 Tore, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 88.6 s, Silber 75.5 s, Gold 65.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 42: Kupfergrat – Abfahrt 2
Aufbau: 650 m Strecke, 12 Kontrollpunkte, nutzbare Breite 10 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 54.8 s, Silber 46.7 s, Gold 40.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 43: Kupfergrat – Sprungwettbewerb 2
Aufbau: 300 m Strecke, 18 Schanzen, nutzbare Breite 12 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 25.3 s, Silber 21.6 s, Gold 18.8 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 44: Kupfergrat – Trickpark 2
Aufbau: 1150 m Strecke, 10 Rails und Kicker, nutzbare Breite 10 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 97.0 s, Silber 82.7 s, Gold 71.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 45: Kupfergrat – Verfolgung 2
Aufbau: 1300 m Strecke, 8 Wegmarken, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 109.7 s, Silber 93.4 s, Gold 81.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 46: Kupfergrat – Gleitflug 2
Aufbau: 1250 m Strecke, 14 Luftringe, nutzbare Breite 17 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 105.5 s, Silber 89.8 s, Gold 78.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 47: Kupfergrat – Lieferfahrt 2
Aufbau: 350 m Strecke, 9 Übergaben, nutzbare Breite 9 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 29.5 s, Silber 25.2 s, Gold 21.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 48: Kupfergrat – Freeride 2
Aufbau: 850 m Strecke, 9 Fahnen, nutzbare Breite 11 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 71.7 s, Silber 61.1 s, Gold 53.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: schmale Grate und steile Rinnen; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Berg Nebelmoos: gefrorene Seen, Stege, Nebelbänke. Größe 2.4 x 2.9 km, Höhenunterschied 620 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 3 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 36 Medaillen.

Herausforderung 49: Nebelmoos – Slalom 1
Aufbau: 950 m Strecke, 16 Tore, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 80.2 s, Silber 68.3 s, Gold 59.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 50: Nebelmoos – Abfahrt 1
Aufbau: 250 m Strecke, 10 Kontrollpunkte, nutzbare Breite 7 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 21.1 s, Silber 18.0 s, Gold 15.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 51: Nebelmoos – Sprungwettbewerb 1
Aufbau: 900 m Strecke, 6 Schanzen, nutzbare Breite 16 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 75.9 s, Silber 64.7 s, Gold 56.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 52: Nebelmoos – Trickpark 1
Aufbau: 1000 m Strecke, 18 Rails und Kicker, nutzbare Breite 14 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 84.4 s, Silber 71.9 s, Gold 62.5 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 53: Nebelmoos – Verfolgung 1
Aufbau: 250 m Strecke, 13 Wegmarken, nutzbare Breite 6 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 21.1 s, Silber 18.0 s, Gold 15.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 54: Nebelmoos – Gleitflug 1
Aufbau: 1050 m Strecke, 12 Luftringe, nutzbare Breite 18 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 88.6 s, Silber 75.5 s, Gold 65.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 55: Nebelmoos – Lieferfahrt 1
Aufbau: 950 m Strecke, 13 Übergaben, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 80.2 s, Silber 68.3 s, Gold 59.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 56: Nebelmoos – Freeride 1
Aufbau: 400 m Strecke, 18 Fahnen, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 33.8 s, Silber 28.7 s, Gold 25.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 57: Nebelmoos – Slalom 2
Aufbau: 450 m Strecke, 8 Tore, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 35.7 s, Silber 30.4 s, Gold 26.5 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 58: Nebelmoos – Abfahrt 2
Aufbau: 400 m Strecke, 16 Kontrollpunkte, nutzbare Breite 18 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 31.8 s, Silber 27.1 s, Gold 23.5 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 59: Nebelmoos – Sprungwettbewerb 2
Aufbau: 1350 m Strecke, 17 Schanzen, nutzbare Breite 15 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 107.2 s, Silber 91.3 s, Gold 79.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 60: Nebelmoos – Trickpark 2
Aufbau: 950 m Strecke, 18 Rails und Kicker, nutzbare Breite 6 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 75.4 s, Silber 64.3 s, Gold 55.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 61: Nebelmoos – Verfolgung 2
Aufbau: 300 m Strecke, 14 Wegmarken, nutzbare Breite 5 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 23.8 s, Silber 20.3 s, Gold 17.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 62: Nebelmoos – Gleitflug 2
Aufbau: 450 m Strecke, 18 Luftringe, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 35.7 s, Silber 30.4 s, Gold 26.5 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 63: Nebelmoos – Lieferfahrt 2
Aufbau: 300 m Strecke, 15 Übergaben, nutzbare Breite 15 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 23.8 s, Silber 20.3 s, Gold 17.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 64: Nebelmoos – Freeride 2
Aufbau: 700 m Strecke, 17 Fahnen, nutzbare Breite 7 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 55.6 s, Silber 47.4 s, Gold 41.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: gefrorene Seen, Stege, Nebelbänke; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Berg Sturmhorn: Sturm, Felsnadeln, große Sprünge. Größe 2.7 x 3.2 km, Höhenunterschied 710 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 4 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 48 Medaillen.

Herausforderung 65: Sturmhorn – Slalom 1
Aufbau: 650 m Strecke, 16 Tore, nutzbare Breite 13 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 51.6 s, Silber 44.0 s, Gold 38.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 66: Sturmhorn – Abfahrt 1
Aufbau: 900 m Strecke, 16 Kontrollpunkte, nutzbare Breite 16 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 71.5 s, Silber 60.9 s, Gold 52.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 67: Sturmhorn – Sprungwettbewerb 1
Aufbau: 400 m Strecke, 18 Schanzen, nutzbare Breite 6 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 31.8 s, Silber 27.1 s, Gold 23.5 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 68: Sturmhorn – Trickpark 1
Aufbau: 700 m Strecke, 7 Rails und Kicker, nutzbare Breite 13 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 55.6 s, Silber 47.4 s, Gold 41.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 69: Sturmhorn – Verfolgung 1
Aufbau: 550 m Strecke, 15 Wegmarken, nutzbare Breite 11 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 43.7 s, Silber 37.2 s, Gold 32.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 70: Sturmhorn – Gleitflug 1
Aufbau: 600 m Strecke, 10 Luftringe, nutzbare Breite 17 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 47.6 s, Silber 40.6 s, Gold 35.3 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 71: Sturmhorn – Lieferfahrt 1
Aufbau: 250 m Strecke, 15 Übergaben, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 19.9 s, Silber 16.9 s, Gold 14.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 72: Sturmhorn – Freeride 1
Aufbau: 700 m Strecke, 14 Fahnen, nutzbare Breite 12 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 55.6 s, Silber 47.4 s, Gold 41.2 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 73: Sturmhorn – Slalom 2
Aufbau: 750 m Strecke, 10 Tore, nutzbare Breite 15 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 56.2 s, Silber 47.9 s, Gold 41.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 74: Sturmhorn – Abfahrt 2
Aufbau: 1000 m Strecke, 9 Kontrollpunkte, nutzbare Breite 13 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 75.0 s, Silber 63.9 s, Gold 55.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 75: Sturmhorn – Sprungwettbewerb 2
Aufbau: 1100 m Strecke, 9 Schanzen, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 82.5 s, Silber 70.3 s, Gold 61.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 76: Sturmhorn – Trickpark 2
Aufbau: 900 m Strecke, 6 Rails und Kicker, nutzbare Breite 16 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 67.5 s, Silber 57.5 s, Gold 50.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 77: Sturmhorn – Verfolgung 2
Aufbau: 700 m Strecke, 16 Wegmarken, nutzbare Breite 5 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 52.5 s, Silber 44.7 s, Gold 38.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 78: Sturmhorn – Gleitflug 2
Aufbau: 550 m Strecke, 6 Luftringe, nutzbare Breite 12 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 41.3 s, Silber 35.1 s, Gold 30.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 79: Sturmhorn – Lieferfahrt 2
Aufbau: 1250 m Strecke, 16 Übergaben, nutzbare Breite 11 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 93.8 s, Silber 79.9 s, Gold 69.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 80: Sturmhorn – Freeride 2
Aufbau: 650 m Strecke, 7 Fahnen, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 48.8 s, Silber 41.5 s, Gold 36.1 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Sturm, Felsnadeln, große Sprünge; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Berg Lichtertal: Nachtfahrt mit Laternen und Dorf. Größe 3.0 x 3.5 km, Höhenunterschied 800 m, eigene Höhenfunktion aus Gratlinien plus Rauschen, 4 Lifte, ein Dorf oder eine Hütte als Treffpunkt. Freischaltung ab 60 Medaillen.

Herausforderung 81: Lichtertal – Slalom 1
Aufbau: 900 m Strecke, 16 Tore, nutzbare Breite 10 m, flüssige weite Bögen zum Lernen.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 67.5 s, Silber 57.5 s, Gold 50.0 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 82: Lichtertal – Abfahrt 1
Aufbau: 1000 m Strecke, 9 Kontrollpunkte, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Zeit zählt. Richtwerte: Kupfer 75.0 s, Silber 63.9 s, Gold 55.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 83: Lichtertal – Sprungwettbewerb 1
Aufbau: 750 m Strecke, 17 Schanzen, nutzbare Breite 16 m, flüssige weite Bögen zum Lernen.
Regel: Weite plus Haltung. Richtwerte: Kupfer 56.2 s, Silber 47.9 s, Gold 41.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 84: Lichtertal – Trickpark 1
Aufbau: 800 m Strecke, 12 Rails und Kicker, nutzbare Breite 15 m, flüssige weite Bögen zum Lernen.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 60.0 s, Silber 51.1 s, Gold 44.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 85: Lichtertal – Verfolgung 1
Aufbau: 550 m Strecke, 12 Wegmarken, nutzbare Breite 5 m, flüssige weite Bögen zum Lernen.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 41.3 s, Silber 35.1 s, Gold 30.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 86: Lichtertal – Gleitflug 1
Aufbau: 700 m Strecke, 18 Luftringe, nutzbare Breite 16 m, flüssige weite Bögen zum Lernen.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 52.5 s, Silber 44.7 s, Gold 38.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 87: Lichtertal – Lieferfahrt 1
Aufbau: 350 m Strecke, 14 Übergaben, nutzbare Breite 8 m, flüssige weite Bögen zum Lernen.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 26.2 s, Silber 22.4 s, Gold 19.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 88: Lichtertal – Freeride 1
Aufbau: 550 m Strecke, 13 Fahnen, nutzbare Breite 9 m, flüssige weite Bögen zum Lernen.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 41.3 s, Silber 35.1 s, Gold 30.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 89: Lichtertal – Slalom 2
Aufbau: 550 m Strecke, 18 Tore, nutzbare Breite 8 m, enge Folge mit einem riskanten Abkürzer.
Regel: Tor verpasst kostet 2 s. Richtwerte: Kupfer 39.1 s, Silber 33.3 s, Gold 28.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 90: Lichtertal – Abfahrt 2
Aufbau: 600 m Strecke, 13 Kontrollpunkte, nutzbare Breite 9 m, enge Folge mit einem riskanten Abkürzer.
Regel: Zeit zählt. Richtwerte: Kupfer 42.6 s, Silber 36.3 s, Gold 31.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 91: Lichtertal – Sprungwettbewerb 2
Aufbau: 700 m Strecke, 18 Schanzen, nutzbare Breite 6 m, enge Folge mit einem riskanten Abkürzer.
Regel: Weite plus Haltung. Richtwerte: Kupfer 49.7 s, Silber 42.4 s, Gold 36.8 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 92: Lichtertal – Trickpark 2
Aufbau: 1000 m Strecke, 15 Rails und Kicker, nutzbare Breite 14 m, enge Folge mit einem riskanten Abkürzer.
Regel: Punkte, Wiederholung zählt nur halb. Richtwerte: Kupfer 71.1 s, Silber 60.5 s, Gold 52.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 93: Lichtertal – Verfolgung 2
Aufbau: 600 m Strecke, 8 Wegmarken, nutzbare Breite 12 m, enge Folge mit einem riskanten Abkürzer.
Regel: Gegner darf nicht entkommen. Richtwerte: Kupfer 42.6 s, Silber 36.3 s, Gold 31.6 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 94: Lichtertal – Gleitflug 2
Aufbau: 1300 m Strecke, 12 Luftringe, nutzbare Breite 5 m, enge Folge mit einem riskanten Abkürzer.
Regel: Ringe plus Landegenauigkeit. Richtwerte: Kupfer 92.4 s, Silber 78.7 s, Gold 68.4 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 95: Lichtertal – Lieferfahrt 2
Aufbau: 450 m Strecke, 15 Übergaben, nutzbare Breite 11 m, enge Folge mit einem riskanten Abkürzer.
Regel: Paket darf nicht durch Stürze zerbrechen. Richtwerte: Kupfer 32.0 s, Silber 27.2 s, Gold 23.7 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

Herausforderung 96: Lichtertal – Freeride 2
Aufbau: 550 m Strecke, 6 Fahnen, nutzbare Breite 5 m, enge Folge mit einem riskanten Abkürzer.
Regel: Linie, Tempo und Sturzfreiheit. Richtwerte: Kupfer 39.1 s, Silber 33.3 s, Gold 28.9 s Referenzdauer; nach Testfahrten anpassen.
Gelände: Nachtfahrt mit Laternen und Dorf; Start gut sichtbar, erste Entscheidung nach 3 s, Ziel mit Auslauf von 30 m.
Abnahme: Bot und Mensch erreichen das Ziel, Neustart setzt alles zurück, Ergebnis wird gespeichert.

9. OBERFLÄCHE, KARTE, SPEICHERN
HUD klein am Rand: Zeit, Punkte, Bestwert, Abstand zum Geist. Karte als drehbares 3D-Modell des Berges im Holzschnittstil mit Symbolen und Schnellreise zu entdeckten Stationen. Menüs: Fahren, Karte, Rucksack (Kleidung, Schalfarben, Bretter), Medaillen, Einstellungen. Speichern in localStorage mit Versionsnummer und Fehlerbehandlung. Barrierefreiheit: Schriftgröße, Kamerawackeln aus, Farbsignale zusätzlich als Symbol.

10. TON
Fahrgeräusch aus gefiltertem Rauschen, Höhe nach Tempo und Schneezustand; Wind nach Höhe; Liftsurren; Glocken; eigene ruhige generative Musik, in Herausforderungen mit Trommelpuls.

11. ENDABNAHME
60 Bilder pro Sekunde auf Mittelklasse-Rechner, keine Konsolenfehler, alle Herausforderungen schaffbar, Speichern überlebt Neuladen, 30 Minuten Spielen ohne Speicherwachstum.
Beginne jetzt mit Phase 1.

12. PRÜFPLAN JE ANIMATION
Nach Phase 4 jede Animation einzeln abarbeiten.
Test 1, Grundfahrt Parallelschwung links: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 2, Parallelschwung rechts: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 3, Carving links: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 4, Carving rechts: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 5, Schussfahrt: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 6, tiefe Hocke: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 7, Schneepflug: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 8, Hockey-Stopp links: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 9, Hockey-Stopp rechts: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 10, Stockschub: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 11, Schlittschuhschritt: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 12, Seitrutschen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 13, Rückwärtsfahren: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 14, Absprung laden: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 15, Absprung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 16, Flugpose ruhig: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 17, saubere Landung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 18, wackelige Landung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 19, harte Landung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 20, Sturz vorwärts: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 21, Sturz rückwärts: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 22, Sturz seitlich: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 23, Aufstehen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 24, Stehen und Atmen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 25, Umschauen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 26, Winken: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 27, Jubeln: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 28, Enttäuschung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 29, Lift einsteigen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 30, Lift sitzen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 31, Lift aussteigen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 32, Bügellift fahren: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 33, Rail anfahren: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 34, Rail quer: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 35, Rail längs: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 36, Buckelpiste: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 37, Tiefschnee schweben: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 38, Eis ausgleichen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 39, Gleitschirm starten: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 40, Gleitschirm lenken: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 41, Gleitschirm landen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 42, Seilrutsche: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 43, Gehen mit Ski: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 44, Ski anschnallen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 45, Ski abschnallen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 46, Board Kante vorne: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 47, Board Kante hinten: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 48, Board anschnallen: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 49, Spitzengriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 50, Endgriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 51, Außenkantengriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 52, Innenkantengriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 53, Kreuzgriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 54, Doppelgriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 55, Schalgriff: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 56, Sternsprung: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 57, Drehung 180: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 58, Drehung 360: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 59, Drehung 540: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 60, Drehung 720: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 61, Drehung 900: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 62, Vorwärtssalto: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 63, Rückwärtssalto: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
Test 64, Schraubensalto: Von der Seite, von vorn und aus der Spielkamera ansehen. Übergang aus Schussfahrt und zurück auslösen, auf Eis und im Pulver wiederholen, danach Ergebnis mit erfüllt oder offen notieren und Fehler sofort beheben.
```

## Prompt

```text
Nutze den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies zuerst AGENTS.md, INDEX.md und start/Regeln/Firnlicht-Bauprompt.md (inklusive des vollständigen Prompts am Ende).
Nutze den Firnlicht-Bauprompt nur als Vorlage für Struktur und Arbeitsweise: Phasen, Art Direction, Architektur, Systeme mit Zahlen, Abnahme und Prüfplan. Übernimm keine Namen, Berge, Zahlen oder Inhalte aus Firnlicht, wenn sie nicht zu meinem Projekt passen.
Aufgabe: <z. B. Erstelle nach diesem Muster einen vollständigen Bauprompt für mein Spiel.>
Zielprojekt: <Engine/Technik, Umfang, Besonderheiten>.
Grenzen: Nur belegte Werte aus meinen Angaben und dem Vault verwenden. Nichts erfinden, nichts installieren. Fertige Systeme nicht ungefragt ändern. Jede Phase mit Abnahmekriterien und Prüfplan.
Ergebnis: Kurz nennen, was du erstellt hast, welche Vorlage du genutzt hast und wie du es geprüft hast (Gemacht, Quelle, Geprüft, Offen).
```
