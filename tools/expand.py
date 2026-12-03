"""Turn a compact deck source into a data/<name>-draft01.txt file.

Usage: python3 tools/expand.py SOURCE.raw data/places-draft01.txt [EXPECTED_COUNT]
Source: "# category|kw1,kw2", then lines of "Thai=English[=description]" entries separated by ";".
A description that starts with "[kw1,kw2]" replaces the group's keywords for that card.
"""
import re
import sys
from pathlib import Path

out, seen, cat, kw, sizes = [], {}, None, '', {}
for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines():
    line = line.strip()
    if not line:
        continue
    if line.startswith('#'):
        cat, kw = line[1:].strip().split('|')
        out.append(f'# {cat}')
        continue
    for e in filter(None, (x.strip() for x in line.split(';'))):
        parts = e.split('=')
        assert len(parts) in (2, 3) and '|' not in e, e
        th, en, desc = (parts + [''])[:3]
        k = kw
        m = re.match(r'\[(.+?)\](.*)', desc)
        if m:
            k, desc = m.groups()
        if th in seen:
            print('DUP', th, '|', seen[th], '|', cat)
            continue
        seen[th] = cat
        sizes[cat] = sizes.get(cat, 0) + 1
        out.append(f'{th}|{en}|{k}|{desc.strip()}|')
print(len(seen), 'cards', sizes)
if len(sys.argv) > 3 and len(seen) != int(sys.argv[3]):
    sys.exit(f'expected {sys.argv[3]}; nothing written')
Path(sys.argv[2]).write_text('\n'.join(out) + '\n', encoding='utf-8')
