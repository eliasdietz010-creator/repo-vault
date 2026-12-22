---
typ: start
titel: Optik und Leistung
tags: [start, regeln, optik, leistung, performance]
aliases: [Optik und Leistung, Performance-Regeln]
---

# Optik und Leistung

Universelle Regel für alle Projekte · Teil der [Regeln für alle Projekte](00-Uebersicht.md).

## Bildaufbau

- Figur hebt sich immer vom Schnee ab (Akzentfarbe, Schatten).
- Drei Ebenen: Vordergrund mit Details, Mitte mit Orientierungspunkten, Ferne blass im Dunst.
- Große Formen zuerst, Details danach. Vor jedem neuen Effekt ein Screenshot vorher und nachher.

## Schnee und Licht

- Nie reines Weiß: helle Seiten warm, Schatten bläulich.
- Flache Abendsonne, lange Schatten, damit Bodenwellen lesbar sind.
- Spuren und Spritzer sind wichtiger als teure Spiegelungen.

## Leistung

Budget pro Frame 16,6 ms: Physik 3, Animation 2, Rendern 9, Rest Reserve.

Erst messen, dann optimieren. Reihenfolge: Draw Calls senken (Instancing), Schattenreichweite kürzen, Detailstufen, Partikel begrenzen, Auflösung dynamisch anpassen.

Nach 10 Minuten Spielen Speicher prüfen; er darf nicht stetig wachsen.

## Qualitätsstufen

Niedrig, Mittel, Hoch: ändern Schatten, Partikelzahl, Sichtweite und Auflösung, nie die Spielregeln.

---

Zurück zur [Übersicht](00-Uebersicht.md) · [Denkweise](Denkweise.md) · [Fehlersuche](Fehlersuche.md) · [Spielgefühl](Spielgefuehl.md) · [Firnlicht-Bauprompt](Firnlicht-Bauprompt.md)
