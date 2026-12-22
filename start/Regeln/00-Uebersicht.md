---
typ: uebersicht
titel: Regeln für alle Projekte — Übersicht
tags: [start, regeln, denkweise, fehlersuche, spielgefuehl, optik, leistung, prompt]
aliases: [Universelle Regeln, Bau-Regeln, Regeln für alle Projekte]
---

# Regeln für alle Projekte

Vier eigene Regeltexte und ein großer Bau-Prompt aus einem anderen Spielprojekt — **für jedes Projekt**, nicht nur für eines. Sie stehen in `start/Regeln/` neben den Themen, damit jede KI und jeder Mensch sie vor einer Bau- oder Spielaufgabe lesen kann.

> [!info] Auf einen Blick
> - **Geltung:** alle Projekte (Godot, Blender, Three.js, eigene Spiele, Prototypen).
> - **Herkunft:** eigene Regelsammlung (`01_denkweise.txt` bis `04_optik_und_leistung.txt`) und der Firnlicht-Bauprompt aus einem anderen Spielprojekt.
> - **Kein Repo, keine fremde Lizenz:** eigene Regeltexte und ein Prompt aus einem anderen Spielprojekt; kein Klon, keine Quellen-Notiz.

## Die Regeln

| Thema | Datei | Worum es geht |
|---|---|---|
| Denkweise und Arbeitsweise | [Denkweise](Denkweise.md) | Vor dem Coden klären, Wissen und Vermutung trennen, in kleinen Schritten planen, ehrlich testen und berichten. |
| Fehlersuche | [Fehlersuche](Fehlersuche.md) | Fehler reproduzieren, Ursachen ordnen, typische 3D-Ursachen, Zeichenhilfe F3. |
| Spielgefühl | [Spielgefuehl](Spielgefuehl.md) | Antwort in 0,1 s, Steuerung, Rückmeldung, Lernkurve, Werte in 20-bis-30-Prozent-Schritten abstimmen. |
| Optik und Leistung | [Optik-und-Leistung](Optik-und-Leistung.md) | Bildaufbau, Schnee und Licht, 16,6-ms-Budget pro Frame, Qualitätsstufen. |
| Firnlicht-Bauprompt | [Firnlicht-Bauprompt](Firnlicht-Bauprompt.md) | Vollständiger Bau-Prompt für ein 3D-Open-World-Skispiel (TypeScript, Three.js, Vite) — als Vorlage für eigene Projekte. |

## So nutzt du sie

1. Lies die Regeln, die zur Aufgabe passen — bei einer Bauaufgabe mindestens [Denkweise](Denkweise.md), bei einem Fehler [Fehlersuche](Fehlersuche.md).
2. In Chats mit Dateizugriff: in den Prompt schreiben „Lies `start/Regeln/<Datei>.md`“. In Chats ohne Dateizugriff: den Text der Regel in den Chat kopieren.
3. [Firnlicht-Bauprompt](Firnlicht-Bauprompt.md) ist ein Beispiel für einen vollständigen Bau-Prompt: erst Arbeitsweise und Art Direction, dann Architektur und jedes System mit Zahlen, am Ende Abnahme und Prüfplan. Für ein eigenes Projekt Struktur und Regeln übernehmen und Namen, Werte und Inhalte austauschen.

## Prompt

```text
Nutze den Repo-Vault unter D:\Freebuff Vault\Repo-Vault.
Lies zuerst AGENTS.md und INDEX.md. Für diese Aufgabe gelten die universellen Regeln in start/Regeln/:
- start/Regeln/Denkweise.md
- start/Regeln/Fehlersuche.md
- start/Regeln/Spielgefuehl.md
- start/Regeln/Optik-und-Leistung.md
Bei Bedarf als Bau-Vorlage: start/Regeln/Firnlicht-Bauprompt.md (nur Struktur und übertragbare Regeln nutzen; Projektname, Werte und Inhalte nicht blind übernehmen).
Aufgabe: <konkrete Aufgabe, ein Satz>.
Zielprojekt: <Ordner, Engine/Technik, Version, falls bekannt>.
Grenzen: Nur belegte Werte, Pfade und Versionen aus Vault und Zielprojekt verwenden. Nichts erfinden, nichts installieren. Vorhandene Dateien zuerst lesen und nur auf meinen Wunsch ändern.
Ergebnis: Kurz nennen, was du geändert hast, welche Quelle du übernommen hast und wie du es geprüft hast (Gemacht, Quelle, Geprüft, Offen).
```
