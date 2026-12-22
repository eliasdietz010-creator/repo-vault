---
typ: start
titel: Pflege
tags: [start, pflege]
---

# Pflege

So bleibt der Vault aktuell und einheitlich — egal ob Mensch oder KI ergänzt.

## Prüfen

```bash
python start/pruefen.py
```

Das Skript prüft: Pflichtdateien, Frontmatter, relative Links, Abschnitt `Prompt` in jeder Themendatei, Verweise von `INDEX.md` auf alle Themen, Quellen-Notizen, Obsidian-JSON und die Vault-Karte. Exit-Code 0 = alles in Ordnung.

## Neues Thema aufnehmen

1. **Klonen:** Repo flach nach `repos/<Name>/` legen (Commit festhalten: `git -C repos/<Name> log -1 --format="%h %cs"`).
2. **Themendatei:** Datei im passenden Ordner anlegen — `world/`, `blender/`, `shaders/`, `godot/` oder `extras/`. Vorlage: [Vorlagen/Thema.md](Vorlagen/Thema.md). Dateiname ohne Umlaute und ohne Leerzeichen (z. B. `Baeume.md`), Überschrift mit Umlauten.
3. **Quellen-Notiz:** `quellen/<Name>.md` anlegen (Aufbau wie bei den anderen), Zeile in [quellen/00-Repo-Liste.md](../quellen/00-Repo-Liste.md), Zeile in `quellen/COMMITS.txt`.
4. **INDEX.md:** Zeile in der richtigen Tabelle ergänzen (Standard oder Extras).
5. **HOME.md und llms.txt:** nur bei einem wirklich neuen Thema ergänzen.
6. **Link in der Übersicht:** In `world/00-Uebersicht.md`, `blender/00-Uebersicht.md` oder `extras/00-Uebersicht.md` verlinken.
7. **Prüfen:** `python start/pruefen.py`.
8. **Git:** committen und pushen (nur Notizen; `repos/` ist ignoriert).

## Frontmatter-Schema

Jede Notiz in `start/` (außer Vorlagen), `world/`, `blender/`, `shaders/`, `godot/`, `extras/` und `quellen/` beginnt mit YAML-Frontmatter:

```yaml
---
typ: thema            # start | thema | extra | uebersicht | quelle
titel: Kurzer Titel
repo: Besitzer/Name   # nur bei thema, extra, quelle
repo_url: https://github.com/Besitzer/Name
commit: "3785bec"     # immer in Anführungszeichen
stand: 2024-08-15     # YYYY-MM-DD
lizenz: MIT
godot: "4.3"          # Godot-Version oder "–" / "Blender 3.6–5.3"
version: 1.0.0        # optional: Add-on-/Tool-Version
extra: false          # true bei Extras
eigen: false          # true nur bei eigenem Extra ohne Repo; dann repo, repo_url, commit, lokal = "–"
lokal: repos/Name     # Klon-Pfad; "–" wenn nicht geklont
thema: world/Gras.md  # nur bei quelle: Pfad zur Themendatei
tags: [welt, gras, godot]
aliases: [Gras, Grasfeld]
---
```

Regeln:

- `tags` und `aliases` sind Obsidian-Standardfelder. Tags klein, ohne Leerzeichen.
- Commits und Versionen immer als String in Anführungszeichen (sonst macht YAML eine Zahl daraus).
- `typ` steuert die Darstellung in Obsidian (Eigenschaften) und die Prüfung.

## Aufbau einer Themendatei

1. **Frontmatter**
2. **Kopf:** Titel, Repo-Link, Lizenz, Stand, lokaler Pfad
3. **Auf einen Blick** (Callout in Obsidian): Version, Godot-Version, Klon, Quelle
4. **Wann benutzen / Wann nicht**
5. **Was es ist**, **Dateien**, **Arbeiten damit**, **Grenzen**
6. **Regeln** (Quelle, Lizenz, nichts installieren)
7. **Prompt** — Kopiervorlage mit dem Muster: Vault lesen → Aufgabe → Grenzen → Ergebnis

Links immer relativ als Markdown-Link schreiben (`[Gras](../world/Gras.md)`), nicht als Wikilink — so funktionieren sie in Obsidian **und** auf GitHub.

## Eigenes Extra ohne Repo

Ein eigenes Extra ist eine Wissensnotiz zum eigenen Projekt, kein fremdes Repo. Es hat weder Klon noch Quellen-Notiz.

1. **Themendatei:** Datei in `extras/` anlegen, z. B. `extras/Ski-Game.md`. Frontmatter mit `typ: extra`, `extra: true`, `eigen: true`, `stand`, `lizenz` (z. B. „Eigenarbeit“), `godot`, `lokal: "–"`; `repo`, `repo_url` und `commit` stehen als `"–"` darin.
2. **Inhalt:** Was das Projekt ist, gesetzte Regeln und Zahlen, was andere Modelle übernehmen können, Grenzen, Quellen (z. B. Freebuff-Artefakte) und ein Abschnitt „Prompt“ mit Kopiervorlage.
3. **Verlinken:** Zeile in [INDEX.md](../INDEX.md) (Tabelle Extras), Eintrag in [extras/00-Uebersicht.md](../extras/00-Uebersicht.md), Link in [HOME.md](../HOME.md), [llms.txt](../llms.txt) und [PROMPTS.md](../PROMPTS.md). Bei Bedarf Node in [Vault-Karte.canvas](Vault-Karte.canvas).
4. **Prüfen:** `python start/pruefen.py`. Bei `eigen: true` überspringt das Skript die Quellen- und Klon-Prüfung.

## Neues Repo ohne neues Thema

1. Klonen, Quellen-Notiz `quellen/<Name>.md` anlegen, Zeile in `00-Repo-Liste.md` und `COMMITS.txt`.
2. In der passenden Themendatei unter „Dateien“ oder „Weitere Quellen“ verlinken.
3. Keine neue Zeile in `INDEX.md`, wenn das Thema schon abgedeckt ist.

## Neues KI-Werkzeug anbinden

- `AGENTS.md` bleibt die einzige Regelquelle. Neue Werkzeuge bekommen nur eine kurze Verweisdatei (wie `CLAUDE.md`, `.cursor/rules/`), die auf `AGENTS.md` und `INDEX.md` zeigt.
- In `README.md` und `PROMPTS.md` (Abschnitt 7) eintragen.

## Veraltete Angaben korrigieren

- Immer gegen den echten Code im Klon prüfen, nicht gegen das Gedächtnis.
- Datum (`stand`) und Commit in der Themendatei, der Quellen-Notiz und der Repo-Liste angleichen.
- Widerspruch zwischen Vault und Repo: Repo gewinnt.

## Obsidian

- Der Vault ist in Obsidian als `Repo-Vault` eingetragen. Öffnen über das Vault-Symbol unten links oder über `obsidian://open?vault=Repo-Vault`.
- Startseite: `HOME.md`. Lesezeichen: Startseite, INDEX, PROMPTS, Vault-Karte.
- Vorlage für neue Notizen: `start/Vorlagen/Thema.md` (Kern-Plugin „Vorlagen“ ist aktiv).
- `.obsidian/workspace.json` ist persönlich und wird nicht zu Git hochgeladen. Alles andere in `.obsidian/` gehört ins Repo.
- Kern-Plugins: Datei-Explorer, Suche, Graph, Backlinks, Canvas, Lesezeichen, Vorlagen, Gliederung.
- **Community-Plugin Galaxy View** (eigenes Canvas-Plugin für diesen Vault, Plugin-ID `galaxy-view`, Version 1.0.0): liegt lokal unter `.obsidian/plugins/galaxy-view/` und ist in `.obsidian/community-plugins.json` aktiviert. Öffnen über das Orbit-Symbol in der linken Leiste oder den Befehl „Galaxy View öffnen“. Die Plugin-Dateien sind in `.gitignore` und nicht auf GitHub.
  - **Ansicht:** leuchtende Spiralgalaxie mit 8 beschrifteten Clustern: START (Gold; Wurzel, `start/`, Vault-Karte), BLENDER (Orange), SHADER (Violett), GODOT (Blau), EXTRAS (Pink), WELT (Grün), QUELLEN (Cyan) und REPOS (helles Außenband, 406 Notizen). Mit REPOS zeigt das HUD 470 Notizen, ohne REPOS 64 Notizen in 7 Clustern.
  - **Farben:** Die 7 Ordner-Cluster nutzen dieselbe Palette wie die Farbgruppen in `.obsidian/graph.json`; REPOS ist hellblau.
  - **Bedienung:** Cluster-Label anklicken zoomt heran und öffnet die Notizliste. Stern anklicken öffnet die Notiz in einem wiederverwendeten Tab. Über einem Stern zeigt der Tooltip Titel, Dateityp, Cluster und Pfad; seine Verbindungen leuchten als Linien auf. Ziehen mit der **linken** Maustaste dreht die Galaxie in 3D: waagerecht um die Mitte, senkrecht bis zur vollen 180°-Drehung auf die Rückseite. Ziehen mit der **rechten** Maustaste (oder Mitteltaste) verschiebt die ganze Karte, das Mausrad zoomt auf den Punkt unter dem Zeiger. Jeder Stern, Staub, jede Wolke und jedes Label liegt in 3D mit Tiefe; die Galaxie ist eine dicke Scheibe mit Perspektive (vorne größer und heller, hinten kleiner und dunkler). Beim Zoomen erscheint am nächsten Stern ein Auswahl-Ring; daneben öffnet sich eine Vorschau-Karte mit Dateityp (Textdatei/Markdown oder Canvas), Titel, Textauszug der Notiz, Cluster und Pfad; bei Clustern die Notizliste, sonst die Zoomstufe. Die Karte hält Abstand zu HUD und Bedienhinweis. Sie bleibt 2,8 Sekunden lesbar und verschwindet beim nächsten Klick. Doppelklick, `Esc` oder `Pos1` setzen Zoom, Verschiebung und Drehung zurück.
  - **Einstellungen:** REPOS ein- oder ausblenden, Rotation an/aus, Rotationstempo (Regler) und Bedienhinweis. Sie liegen in `.obsidian/plugins/galaxy-view/data.json` (nicht auf GitHub).

## Git und GitHub

- Remote: `origin` → https://github.com/eliasdietz010-creator/repo-vault (Branch `main`).
- `repos/` ist in `.gitignore` und wird nie gepusht.
- Nach Änderungen: `git add -A`, `git commit -m "…"`, `git push`.
- Auf GitHub liegen nur die Notizen, Regeln, Prompts, `.obsidian/` und Quellen-Notizen.
