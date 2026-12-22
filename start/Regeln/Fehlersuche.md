---
typ: start
titel: Fehlersuche
tags: [start, regeln, fehlersuche, debuggen]
aliases: [Fehlersuche, Debugging]
---

# Fehlersuche

Universelle Regel für alle Projekte · Teil der [Regeln für alle Projekte](00-Uebersicht.md).

## Ablauf

1. Fehler reproduzieren. Schreibe die genauen Schritte auf.
2. Fehlermeldung vollständig lesen, inklusive Datei und Zeile.
3. Erwartung und Wirklichkeit in je einem Satz notieren.
4. Höchstens drei mögliche Ursachen nennen, nach Wahrscheinlichkeit ordnen.
5. Für die erste eine Messung planen (Log, Zeichenhilfe, Test), die sie widerlegen kann.
6. Ursache beheben, nicht das Symptom. Kein leeres try/catch, keine Zufallsverzögerung.
7. Denselben Ablauf erneut ausführen und danach prüfen, ob Nachbarfunktionen noch gehen.

## Typische Ursachen in 3D-Spielen

- Figur zittert: Physik und Rendern nicht interpoliert, oder Kamera wird vor der Figur aktualisiert.
- Figur fällt durch den Boden: Zeitschritt zu groß, Höhenabfrage passt nicht zum sichtbaren Mesh.
- Tempo hängt von der Bildrate ab: delta time fehlt.
- Spiel wird langsam: neue Vektoren in jedem Frame, Listener oder Geometrien werden nie freigegeben (dispose).
- Schatten flackern: Schattenbias und Größe der Schattenkamera falsch.
- Gelenke verdrehen sich: Euler-Winkel statt Quaternionen.
- Eingabe klemmt: Fokusverlust nicht behandelt, beim blur alle Tasten lösen.

## Zeichenhilfen

Taste F3 zeigt Bildrate, Draw Calls, Tempo, Zustand der Figur, Geländenormale, Kollisionsformen und Zeitlupe.

---

Zurück zur [Übersicht](00-Uebersicht.md) · [Denkweise](Denkweise.md) · [Spielgefühl](Spielgefuehl.md) · [Optik und Leistung](Optik-und-Leistung.md) · [Firnlicht-Bauprompt](Firnlicht-Bauprompt.md)
