#!/usr/bin/env python3
"""Build a picture order (art/orders/ORDER-NN.md) from its spec (ORDER-NN.json) and art/STYLE.md.

    python3 tools/layout/make_order.py art/orders/ORDER-02.json

Every prompt gets the series style, the picture rules and the cast lines of whoever is in it,
so the cast looks the same in every picture.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
style = (ROOT / 'art' / 'STYLE.md').read_text()

def section(name):
    m = re.search(rf'^## {name}\n(.*?)(?=^## |\Z)', style, re.S | re.M)
    return m.group(1).strip()

STYLE, RULES = section('Style'), section('Picture rules')
CAST, ALIAS = {}, {}
for line in section('Cast.*?').splitlines():
    m = re.match(r'- \*\*(.+?)\*\*(.*)', line)
    if m:
        name = m.group(1).split(',')[0].strip()
        CAST[name] = (m.group(1) + m.group(2)).replace('**', '').strip()
        ALIAS[name.split()[-1]] = CAST[name]  # "Mr. Thorne" -> also "Thorne"
for k, v in ALIAS.items():
    CAST.setdefault(k, v)  # a full name always wins over another person's last word
CAST['Mr. Thorne'] = next(v for k, v in CAST.items() if 'Thorne' in k)
CAST['Mr. Pike'] = next(v for k, v in CAST.items() if 'Pike' in k)

spec_file = Path(sys.argv[1]).resolve()
spec = json.loads(spec_file.read_text())
out = [f"# Order {spec['number']} · READY TO SEND\n",
       f"{spec['title']}. {len(spec['pictures'])} pictures.\n",
       spec.get('note', '') + "\n",
       "Attach the approved reference pictures named in each prompt (art/pics). Every picture comes back to account 9 to be checked against this order and the picture rules before it goes in a book.\n",
       "| # | File | Where | Shape | Status |", "| --- | --- | --- | --- | --- |"]
for i, p in enumerate(spec['pictures'], 1):
    out.append(f"| {i} | {p['file']} | {p['where']} | {p['shape']} | ordered |")
out.append("\n## Full prompts\n")
for i, p in enumerate(spec['pictures'], 1):
    refs = sorted({re.search(r'ref (ca-[a-z0-9-]+)', CAST[c]).group(1) for c in p['cast'] if 'ref ca-' in CAST[c]})
    cast = '\n'.join(f'- {CAST[c]}' for c in p['cast'])
    out.append(f"### {i}. {p['file']} ({p['shape']}, {p['where']})\n")
    if not refs:
        refs = ['ca-b1-ch1-dark-shul']  # style reference when no cast member is in the picture
    refs += [r for r in p.get('extra_refs', []) if r not in refs]  # e.g. the Book 1 cover as the layout for every cover
    out.append(f"Attach: {', '.join(r + '.png' for r in refs)}\n")
    out.append("```")
    out.append(STYLE + "\n\n" + RULES)
    if cast:
        out.append("\nWho is in it (keep their faces and looks exactly; where the picture below gives other clothes or an older age, follow the picture):\n" + cast)
    out.append(f"\nThe picture: {p['desc']}\n\nOnly the people this picture names are in it; add nobody else (a person whose things are named, like his coat or kitchen, is not there unless the picture says so).\n\nShape: {p['shape']}.")
    out.append("```\n")
dest = spec_file.with_suffix('.md')
dest.write_text('\n'.join(out))
print(f'wrote {dest.relative_to(ROOT)} ({len(spec["pictures"])} pictures)')
