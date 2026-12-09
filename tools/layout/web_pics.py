#!/usr/bin/env python3
"""Make small web copies of the finished pictures for the Tashbar app reader.

art/pics/<id>.png (print size, several MB) -> art/web/<id>.jpg (1400 px wide at most, about 200 KB).
Run after adding pictures to art/pics/:  python3 tools/layout/web_pics.py
The app's student reader (tashbar-app tools/student-aleph.js) uses art/web/ first, art/pics/ if no copy.
"""
import os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC, OUT = os.path.join(ROOT, 'art', 'pics'), os.path.join(ROOT, 'art', 'web')
os.makedirs(OUT, exist_ok=True)
made = 0
for f in sorted(os.listdir(SRC)):
    name, ext = os.path.splitext(f)
    if ext.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
        continue
    dest = os.path.join(OUT, name + '.jpg')
    if os.path.exists(dest) and os.path.getmtime(dest) >= os.path.getmtime(os.path.join(SRC, f)):
        continue
    im = Image.open(os.path.join(SRC, f)).convert('RGB')
    w = 900 if 'cover' in name else 1400
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(dest, 'JPEG', quality=82, optimize=True, progressive=True)
    made += 1
print(f'web copies made: {made}; in art/web: {len(os.listdir(OUT))}')
