#!/usr/bin/env python3
"""Copies the list of known mistakes from the Character Fixes extension into char_explorer.html.

Usage: python3 tools/update_known_fixes.py path/to/fg-pf2e-character-fixes/fixes/known.json
"""
import json, pathlib, sys

BEGIN, END = '// KNOWN_FIXES_BEGIN', '// KNOWN_FIXES_END'
if len(sys.argv) != 2:
    sys.exit(__doc__)
fixes = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
page = pathlib.Path(__file__).resolve().parent.parent / 'char_explorer.html'
html = page.read_text(encoding='utf-8')
if html.count(BEGIN) != 1 or html.count(END) != 1:
    sys.exit('markers not found in char_explorer.html')
head, rest = html.split(BEGIN)
tail = rest.split(END)[1]
rows = ',\n'.join('  ' + json.dumps(f, ensure_ascii=False).replace('</', '<\\/') for f in fixes)
page.write_text(f'{head}{BEGIN}\nconst KNOWN_FIXES = [\n{rows},\n];\n{END}{tail}', encoding='utf-8')
print(f'{len(fixes)} known mistakes written')
