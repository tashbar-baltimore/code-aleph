#!/usr/bin/env python3
"""Make the email files for one or more picture orders.

    python3 tools/layout/order_email.py OUTDIR 08 09 10 11

Writes OUTDIR/Code-Aleph-Order-NN.txt (plain prompts) for each order, and OUTDIR/<ref>.jpg
(1600 px copies, small enough for email) of every approved reference picture the orders name.
A reference not yet in art/pics (ordered, not back yet) is named as "from order N, once made".
Prints the files to attach.
"""
import re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
refs = set()
for n in sys.argv[2:]:
    t = (ROOT / 'art' / 'orders' / f'ORDER-{n}.md').read_text()
    t = t.split('## Full prompts')[1].replace('```\n', '').replace('```', '').replace('### ', 'PICTURE ')

    def attach(m):
        names = [x.strip().removesuffix('.png') for x in m.group(1).split(',')]
        have = [x for x in names if (ROOT / 'art' / 'pics' / f'{x}.png').exists()]
        later = [x for x in names if x not in have]
        refs.update(have)
        parts = []
        if have:
            parts.append('Attach these reference pictures: ' + ', '.join(f'{x}.jpg' for x in have) + '.')
        if later:
            parts.append('Also use the reference pictures you made in orders 3 and 24: ' + ', '.join(later) + ' (once they are made and approved).')
        return ' '.join(parts)

    t = re.sub(r'Attach: (.*)', attach, t)
    (out / f'Code-Aleph-Order-{n}.txt').write_text(t.strip() + '\n')
    print(out / f'Code-Aleph-Order-{n}.txt')
for r in sorted(refs):
    im = Image.open(ROOT / 'art' / 'pics' / f'{r}.png').convert('RGB')
    im.thumbnail((1600, 1600))
    im.save(out / f'{r}.jpg', quality=85)
    print(out / f'{r}.jpg')
