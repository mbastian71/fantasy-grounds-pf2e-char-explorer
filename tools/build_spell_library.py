#!/usr/bin/env python3
"""Build exports/spell_library.json from your local Fantasy Grounds PF2 modules.

A character export only holds rules text for spells in that character's own spell
lists; a staff's spells are just names in its description. This collects the spell
records from your installed modules so the explorer can show popups for those too.

The output stays in exports/, which is git-ignored: it is a copy of module content
for your own use, not something to publish. Modules are only ever read. Anything
password-protected is skipped, not worked around.

Usage: python3 tools/build_spell_library.py [path/to/FG/data/dir]
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

CONF = os.path.expanduser('~/.config/smiteworks/fantasygrounds.conf')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exports', 'spell_library.json')
RULESET = 'PFRPG2'
# Rulebook text first; Monster Core repeats many of these spells.
PRIORITY = ('player core', 'gm core')


def data_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    try:
        with open(CONF, encoding='utf-8') as f:
            for line in f:                     # this file also holds your login: read only DataDir
                if line.startswith('DataDir='):
                    return line.split('=', 1)[1].strip()
    except OSError:
        pass
    return os.path.expanduser('~/.smiteworks/fgdata')


def rank(path):
    name = os.path.basename(path).lower()
    for i, word in enumerate(PRIORITY):
        if word in name:
            return (i, name)
    return (len(PRIORITY) + ('monster core' in name), name)


def read_module(path):
    """Return the module's parsed db, or None with a reason if it can't be read."""
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            if 'definition.xml' not in names:
                return None, None
            if ET.fromstring(z.read('definition.xml')).findtext('ruleset') != RULESET:
                return None, None
            db = next((n for n in ('db.xml', 'client.xml') if n in names), None)
            if db is None:
                return None, None
            if z.getinfo(db).flag_bits & 1:
                return None, 'password-protected'
            return ET.fromstring(z.read(db)), None
    except (zipfile.BadZipFile, ET.ParseError, RuntimeError, KeyError) as e:
        return None, str(e)


def has_text(el):
    effects = el.find('effects')
    return effects is not None and ''.join(effects.itertext()).strip() != ''


def main():
    mods = os.path.join(data_dir(), 'modules')
    paths = sorted((os.path.join(mods, f) for f in os.listdir(mods) if f.lower().endswith('.mod')), key=rank)
    spells, used, skipped = {}, {}, {}
    for path in paths:
        root, why = read_module(path)
        label = os.path.basename(path)
        if why:
            skipped[label] = why
        if root is None:
            continue
        found = 0
        for el in root.iter():
            name = (el.findtext('name') or '').strip()
            if not name or not (el.findtext('traditions') or '').strip():
                continue
            if not re.fullmatch(r'\d+', (el.findtext('level') or '').strip()):
                continue
            key = re.sub(r'\s*\([^)]*\)\s*$', '', name).lower()
            # First module wins, unless it only has an empty stub of the spell.
            if key not in spells or (not spells[key]['hasText'] and has_text(el)):
                spells[key] = {'name': name, 'hasText': has_text(el), 'xml': ET.tostring(el, encoding='unicode')}
                found += 1
        if found:
            used[label] = found
    for rec in spells.values():
        del rec['hasText']
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump({'modules': used, 'spells': spells}, f, ensure_ascii=False)
    print(f'{len(spells)} spells written to {os.path.normpath(OUT)}')
    for label, n in used.items():
        print(f'  {n:4}  {label}')
    for label, why in skipped.items():
        print(f'  skipped {label}: {why}')


if __name__ == '__main__':
    main()
