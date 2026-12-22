#!/usr/bin/env python3
"""Prueft den Repo-Vault: Pflichtdateien, Frontmatter, Links, Prompts, Quellen, Obsidian, Canvas.

Aufruf:  python start/pruefen.py
Exit-Code 0 = alles in Ordnung, 1 = Fehler gefunden.
"""
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def exists(rel):
    return os.path.exists(os.path.join(ROOT, rel.replace('/', os.sep)))


def read(rel):
    with open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8') as f:
        return f.read()


REPOS = [
    ('GodotGrass', 'world/Gras.md'), ('GodotOceanWaves', 'world/Ozean.md'),
    ('SunshineClouds2', 'world/Wolken.md'), ('Waterways', 'world/Fluesse.md'),
    ('godot_spatial_gardener', 'world/Streuen.md'), ('godot-rapier-physics', 'world/Physik.md'),
    ('MifBlender', 'blender/MifBlender.md'), ('blender-skills', 'blender/Skill-Paket.md'),
    ('cosmo_tree_gen', 'world/Baeume.md'), ('glsl-studies', 'shaders/GLSL-Studien.md'),
    ('godot-ai', 'godot/Live-Editor.md'), ('WickedEngine', 'extras/WickedEngine.md'),
    ('JoltPhysics', 'extras/JoltPhysics.md'), ('material-maker', 'extras/Material-Maker.md'),
    ('recastnavigation', 'extras/Recast-Navigation.md'), ('ozz-animation', 'extras/ozz-animation.md'),
    ('Terrain3D', 'extras/Terrain3D.md'), ('Effekseer', 'extras/Effekseer.md'),
]

REQUIRED = [
    'README.md', 'HOME.md', 'INDEX.md', 'AGENTS.md', 'CLAUDE.md', 'GEMINI.md', 'SKILL.md',
    'PROMPTS.md', 'llms.txt', 'REPOS.md', '.gitignore', '.gitattributes',
    '.cursor/rules/repo-vault.mdc', '.github/copilot-instructions.md',
    '.windsurfrules', '.clinerules',
    'start/Schnellstart.md', 'start/Arbeitsweise.md', 'start/Godot-Versionen.md',
    'start/Quellen-und-Lizenzen.md', 'start/Pflege.md', 'start/Vorlagen/Thema.md',
    'start/Vault-Karte.canvas', 'start/pruefen.py',
    'start/Regeln/00-Uebersicht.md', 'start/Regeln/Denkweise.md', 'start/Regeln/Fehlersuche.md',
    'start/Regeln/Spielgefuehl.md', 'start/Regeln/Optik-und-Leistung.md', 'start/Regeln/Firnlicht-Bauprompt.md',
    'world/00-Uebersicht.md', 'world/Gras.md', 'world/Baeume.md', 'world/Ozean.md',
    'world/Wolken.md', 'world/Fluesse.md', 'world/Streuen.md', 'world/Physik.md',
    'blender/00-Uebersicht.md', 'blender/Form-und-Zusammenhalt.md', 'blender/Skill-Paket.md',
    'blender/MifBlender.md', 'shaders/GLSL-Studien.md', 'godot/Live-Editor.md',
    'extras/00-Uebersicht.md', 'extras/WickedEngine.md', 'extras/JoltPhysics.md',
    'extras/Material-Maker.md', 'extras/Recast-Navigation.md', 'extras/ozz-animation.md',
    'extras/Terrain3D.md', 'extras/Effekseer.md', 'extras/Ski-Game.md',
    'quellen/00-Repo-Liste.md', 'quellen/COMMITS.txt',
    '.obsidian/app.json', '.obsidian/appearance.json', '.obsidian/core-plugins.json',
    '.obsidian/graph.json', '.obsidian/templates.json', '.obsidian/bookmarks.json',
]
for name, thema in REPOS:
    REQUIRED.append('quellen/' + name + '.md')
    REQUIRED.append(thema)
for rel in REQUIRED:
    if not exists(rel):
        err('Pflichtdatei fehlt: ' + rel)

SKIP_DIRS = {'repos', '.git', '.obsidian', '.trash', '__pycache__'}
md_files = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if f.endswith('.md'):
            md_files.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, '/'))
md_files.sort()

NOTES_DIRS = ('start/', 'world/', 'blender/', 'shaders/', 'godot/', 'extras/', 'quellen/')


def parse_frontmatter(text, rel):
    if not text.startswith('---\n'):
        return None, text
    end = text.find('\n---', 4)
    if end == -1:
        err('Frontmatter nicht geschlossen: ' + rel)
        return None, text
    data = {}
    for line in text[4:end].split('\n'):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if line.startswith((' ', '\t')):
            continue
        m = re.match(r'^([A-Za-z_]+):\s*(.*)$', line)
        if m:
            data[m.group(1)] = m.group(2).strip()
        else:
            err('Frontmatter-Zeile nicht lesbar in %s: %s' % (rel, line))
    return data, text[end + 4:]


def strip_code(text):
    out, in_code = [], False
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            in_code = not in_code
            continue
        if not in_code:
            out.append(line)
    return '\n'.join(out)


def check_prompt(rel, body, required):
    if '## Prompt' not in body:
        if required:
            err('Abschnitt ## Prompt fehlt: ' + rel)
        return
    blocks = re.findall(r'```(?:text)?\n(.*?)```', body.split('## Prompt', 1)[1], re.S)
    if not blocks:
        err('Prompt-Codeblock fehlt: ' + rel)
    elif 'Repo-Vault' not in blocks[0] or len(blocks[0]) < 250:
        err('Prompt zu kurz oder ohne Vault-Bezug: ' + rel)


def git_head(name):
    repo_dir = os.path.join(ROOT, 'repos', name)
    try:
        out = subprocess.run(['git', '-C', repo_dir, 'log', '-1', '--format=%h|%cs'],
                             capture_output=True, text=True, timeout=30)
        if out.returncode == 0 and '|' in out.stdout:
            sha, date = out.stdout.strip().split('|', 1)
            return sha, date
    except Exception:
        pass
    return None


LINK_RE = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
link_targets = {}


def check_links(rel, text):
    targets = set()
    for m in LINK_RE.finditer(strip_code(text)):
        raw = m.group(1).strip()
        if raw.startswith('<') and raw.endswith('>'):
            raw = raw[1:-1]
        if raw.startswith(('http://', 'https://', 'mailto:', 'obsidian://')):
            continue
        target = unquote(raw.split('#', 1)[0]).strip()
        if not target or target.startswith('#'):
            continue
        base_dir = os.path.dirname(os.path.join(ROOT, rel.replace('/', os.sep)))
        full = os.path.normpath(os.path.join(base_dir, target.replace('/', os.sep)))
        if not (full == ROOT or full.startswith(ROOT + os.sep)):
            err('Link verlaesst den Vault in %s: %s' % (rel, raw))
            continue
        if not os.path.exists(full):
            err('Toter Link in %s: %s' % (rel, raw))
        else:
            targets.add(os.path.relpath(full, ROOT).replace(os.sep, '/'))
    link_targets[rel] = targets


topic_files, source_files = [], []
fm_by_rel = {}
for rel in md_files:
    text = read(rel)
    if not rel.startswith('start/Vorlagen/'):
        check_links(rel, text)
    if not (rel.startswith(NOTES_DIRS) and not rel.startswith('start/Vorlagen/')):
        continue
    fm, body = parse_frontmatter(text, rel)
    if fm is None:
        err('Frontmatter fehlt: ' + rel)
        continue
    fm_by_rel[rel] = fm
    for k in ('typ', 'titel', 'tags'):
        if not fm.get(k):
            err('Frontmatter-Feld %s fehlt: %s' % (k, rel))
    typ = fm.get('typ', '')
    if typ in ('thema', 'extra'):
        topic_files.append(rel)
        eigen = fm.get('eigen') == 'true'
        if eigen and typ != 'extra':
            err('eigen: true ist nur bei typ: extra erlaubt: ' + rel)
        if eigen:
            for k in ('stand', 'lizenz', 'lokal', 'godot'):
                if not fm.get(k) or fm.get(k) in ('""', "''"):
                    err('Frontmatter-Feld %s fehlt: %s' % (k, rel))
            for k in ('repo', 'repo_url', 'commit', 'lokal'):
                if fm.get(k, '').strip('"') != '\u2013':
                    err('eigenes Extra ohne Repo braucht %s: "\u2013": %s' % (k, rel))
        else:
            for k in ('repo', 'repo_url', 'commit', 'stand', 'lizenz', 'lokal'):
                if not fm.get(k) or fm.get(k) in ('""', "''"):
                    err('Frontmatter-Feld %s fehlt: %s' % (k, rel))
            if not re.match(r'^"[0-9a-f]{6,}"$', fm.get('commit', '')):
                err('commit muss in Anfuehrungszeichen stehen: ' + rel)
        if typ == 'extra' and fm.get('extra') != 'true':
            err('extra: true fehlt bei Extra-Thema: ' + rel)
        check_prompt(rel, body, True)
    elif typ == 'quelle':
        source_files.append(rel)
        for k in ('repo_url', 'thema', 'lokal'):
            if not fm.get(k):
                err('Frontmatter-Feld %s fehlt: %s' % (k, rel))
        thema = fm.get('thema', '')
        if thema and not exists(thema):
            err('Quellen-Notiz zeigt auf fehlende Themendatei: %s -> %s' % (rel, thema))
    elif typ == 'start':
        check_prompt(rel, body, False)
    elif typ != 'uebersicht':
        err('Unbekannter typ %s in %s' % (typ, rel))

for rel in topic_files:
    if rel not in link_targets.get('INDEX.md', set()):
        err('INDEX.md verlinkt Themendatei nicht: ' + rel)

liste = read('quellen/00-Repo-Liste.md') if exists('quellen/00-Repo-Liste.md') else ''
commits = read('quellen/COMMITS.txt') if exists('quellen/COMMITS.txt') else ''
for rel in source_files:
    name = os.path.basename(rel)[:-3]
    if name not in liste:
        err('Repo-Liste nennt Quelle nicht: ' + name)
    if not re.search(r'^' + re.escape(name) + r' \| [0-9a-f]{7} \|', commits, re.M):
        err('COMMITS.txt-Eintrag fehlt oder falsch: ' + name)


# --- Konsistenz: Themendatei <-> Quellen-Notiz <-> Repo-Liste <-> COMMITS.txt <-> Klon ---
def unq(value):
    return (value or '').strip().strip('"')


source_by_thema = {}
for rel in source_files:
    thema = unq(fm_by_rel[rel].get('thema'))
    if thema:
        source_by_thema[thema] = rel

for rel in topic_files:
    fm = fm_by_rel[rel]
    if fm.get('eigen') == 'true':
        continue
    repo = unq(fm.get('repo'))
    commit = unq(fm.get('commit'))
    stand = unq(fm.get('stand'))
    name = unq(fm.get('lokal')).replace('repos/', '')
    qrel = source_by_thema.get(rel)
    if not qrel:
        err('Quellen-Notiz fehlt fuer: ' + rel)
    else:
        q = fm_by_rel[qrel]
        for k in ('repo', 'repo_url', 'commit', 'stand', 'extra'):
            if unq(fm.get(k)) != unq(q.get(k)):
                err('Widerspruch %s: %s (%s) gegen %s (%s)' % (k, rel, unq(fm.get(k)), qrel, unq(q.get(k))))
        if not unq(fm.get('lizenz')).startswith(unq(q.get('lizenz')) or '?'):
            err('Widerspruch lizenz: %s gegen %s' % (rel, qrel))
    if ('`' + commit + '`') not in liste:
        err('Repo-Liste nennt Commit nicht: %s (%s)' % (name, commit))
    if ('| ' + repo + ' |') not in liste:
        err('Repo-Liste nennt Repo nicht: ' + repo)
    line = re.search(r'^' + re.escape(name) + r' \| (.*)$', commits, re.M)
    if not line:
        err('COMMITS.txt-Zeile fehlt: ' + name)
    else:
        parts = [x.strip() for x in line.group(1).split('|')]
        if len(parts) != 2 or parts[0] != commit or parts[1] != stand:
            err('COMMITS.txt weicht ab: %s (%s, erwartet %s %s)' % (name, line.group(1), commit, stand))
    if os.path.isdir(os.path.join(ROOT, 'repos')):
        head = git_head(name)
        if head is None:
            err('Klon fehlt oder ist kein Git-Repo: repos/' + name)
        elif head[0] != commit or head[1] != stand:
            err('Klon %s steht auf %s %s, Vault nennt %s %s' % (name, head[0], head[1], commit, stand))

OLD_FILES = [
    'COMMITS.txt', 'world/README.md', 'world/clouds.md', 'world/grass.md', 'world/ocean.md',
    'world/physics.md', 'world/rivers.md', 'world/scatter.md', 'world/trees.md',
    'blender/mifblender.md', 'blender/realism.md', 'blender/skills-pack.md',
    'shaders/glsl-studies.md', 'godot/live-editor.md', 'extras/README.md',
    'extras/effekseer.md', 'extras/jolt-physics.md', 'extras/material-maker.md',
    'extras/recastnavigation.md', 'extras/terrain3d.md', 'extras/wickedengine.md',
]


def exists_exact(rel):
    cur = ROOT
    for part in rel.split('/'):
        try:
            names = os.listdir(cur)
        except OSError:
            return False
        if part not in names:
            return False
        cur = os.path.join(cur, part)
    return True


for rel in OLD_FILES:
    if exists_exact(rel):
        err('Alte Datei noch vorhanden: ' + rel)
for rel in md_files:
    if 'Kein lokaler Klon' in read(rel):
        err('Veralteter Satz Kein lokaler Klon in ' + rel)
if exists('.gitignore'):
    gi = read('.gitignore')
    if 'repos/' not in gi:
        err('.gitignore ignoriert repos/ nicht')
    for old in OLD_FILES:
        if old in gi:
            err('.gitignore verweist auf alte Datei: ' + old)


def load_json(rel):
    try:
        with open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        err('JSON nicht lesbar: %s (%s)' % (rel, e))
        return None


for rel in ('.obsidian/app.json', '.obsidian/appearance.json', '.obsidian/core-plugins.json',
            '.obsidian/graph.json', '.obsidian/templates.json', '.obsidian/bookmarks.json',
            'start/Vault-Karte.canvas'):
    if exists(rel):
        load_json(rel)

if exists('start/Vault-Karte.canvas'):
    canvas = load_json('start/Vault-Karte.canvas') or {}
    ids = set()
    for node in canvas.get('nodes', []):
        nid = node.get('id')
        if not nid or nid in ids:
            err('Canvas: Node-ID fehlt oder doppelt: %r' % nid)
        ids.add(nid)
        if node.get('type') == 'file':
            f = node.get('file', '')
            if not exists(f):
                err('Canvas: Datei-Node zeigt auf fehlende Datei: ' + f)
    for edge in canvas.get('edges', []):
        for end in ('fromNode', 'toNode'):
            if edge.get(end) not in ids:
                err('Canvas: Kante zeigt auf unbekannten Node: %r' % edge.get(end))
    in_canvas = {n.get('file') for n in canvas.get('nodes', []) if n.get('type') == 'file'}
    for rel in topic_files:
        if rel not in in_canvas and rel not in link_targets.get('HOME.md', set()):
            warn('Thema weder im Canvas noch von HOME verlinkt: ' + rel)

if os.path.isdir(os.path.join(ROOT, 'repos')):
    for name, _ in REPOS:
        if not os.path.isdir(os.path.join(ROOT, 'repos', name)):
            err('Lokaler Klon fehlt: repos/' + name)
    extra_dirs = [d for d in os.listdir(os.path.join(ROOT, 'repos'))
                  if os.path.isdir(os.path.join(ROOT, 'repos', d)) and d not in {n for n, _ in REPOS}]
    if extra_dirs:
        warn('Unbekannte Ordner in repos/: ' + ', '.join(extra_dirs))

print('Geprueft: %d Markdown-Dateien, %d Themen, %d Quellen-Notizen' % (
    len(md_files), len(topic_files), len(source_files)))
print('Links insgesamt: %d' % sum(len(v) for v in link_targets.values()))
for wmsg in warnings:
    print('WARNUNG:', wmsg)
for emsg in errors:
    print('FEHLER:', emsg)
if errors:
    print('Ergebnis: %d Fehler, %d Warnungen' % (len(errors), len(warnings)))
    sys.exit(1)
print('Ergebnis: OK (%d Warnungen)' % len(warnings))
