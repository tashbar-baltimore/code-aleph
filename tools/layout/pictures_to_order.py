#!/usr/bin/env python3
"""Turn a book's PICTURES.md lines into an order spec (art/orders/ORDER-NN.json).

    python3 tools/layout/pictures_to_order.py --book 1 --chapters 11-20 --number 04 [--also b1-ch7-3,...]
    python3 tools/layout/make_order.py art/orders/ORDER-04.json

Each picture gets the standard id ca-bN-chC-K (K = the line's number in that chapter's list), which
tools/layout/build.js finds on its own. Lines already marked "(Ordered: ...)" or already in an
earlier order are skipped. Shape: a spread is 16:9, a close-up 1:1, a small picture 3:2, a page 2:3.
"""
import argparse, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Who is in a line: words that name him -> cast name in art/STYLE.md.
WHO = [
    (r'\bKivi\b|red scarf|yellow cap', 'Kivi'), (r'\bNoam\b', 'Noam'), (r'\bShimmy\b', 'Shimmy'),
    (r"\bZeidy\b(?!'s)|Zeidy's (warm |old )*hands|white beard", 'Zeidy'), (r"\bAbba\b(?!'s)|Abba's (hand|face)", 'Abba'),
    (r'Gray Coat|gray coat|\bGrell\b|jagged white scar|scarred hand', 'The Gray Coat'), (r'\bThorne\b|silver-haired', 'Mr. Thorne'),
    (r'\bPike\b', 'Mr. Pike'), (r'\bRebbe\b', 'Rebbe'), (r'Dod Eitan|bandaged (right )?hand', 'Dod Eitan'),
    (r'\bYair\b', 'Yair'), (r'Yosef Chai', 'Yosef Chai'), (r'Reb Shmuel|bookbinder', 'Reb Shmuel'),
    (r'\bYechiel\b', 'Yechiel'), (r'Saba Saadia', 'Saba Saadia'),
    (r'\bElisha\b|silver whistle', 'Elisha'), (r'Saba Benny|gray-bearded fisherman|old fisherman', 'Saba Benny'),
]
FLASHBACK = re.compile(r'\b(19[0-9]{2})\b')


def already_ordered():
    done = set()
    for f in (ROOT / 'art' / 'orders').glob('*.json'):
        for p in json.loads(f.read_text()).get('pictures', []):
            if p.get('line'):
                done.add(p['line'])
    return done


def chapters(book):
    text = (ROOT / 'books' / f'book-{book}' / 'PICTURES.md').read_text()
    for m in re.finditer(r'^## Chapter (\d+)[^\n]*\n(.*?)(?=^## |\Z)', text, re.S | re.M):
        lines = re.findall(r'^\d+\.\s+(.*)$', m.group(2), re.M)
        yield int(m.group(1)), lines


def picture(book, ch, k, text):
    spread = re.match(r'two-page spread', text, re.I)
    close = re.search(r'\bclose(-up)?\b', text[:40], re.I)
    small = re.match(r'(small|close)', text, re.I) or close
    last = re.match(r'(small,\s*)?last page', text, re.I)
    if spread:
        shape, where = '16:9', f'Ch {ch} opener, two-page spread (keep faces away from the center)'
    elif k == 1 and not small:
        shape, where = '2:3', f'Ch {ch} opener, full page'
    elif close:
        shape, where = '1:1', f'Ch {ch}, small'
    elif small:
        shape, where = '3:2', f'Ch {ch}, small'
    else:
        shape, where = '3:2', f'Ch {ch}, half page'
    if last:
        where += ', last page'
    desc = re.sub(r'^(two-page spread|small picture|small|close|last page|small, last page)\s*[:,]\s*', '', text, flags=re.I)
    desc = re.sub(r'\s*\(Ordered:.*?\)\.?', '', desc).strip()
    desc = desc[0].upper() + desc[1:]
    cast = []
    for pat, name in WHO:
        if re.search(pat, text) and name not in cast:
            cast.append(name)
    if re.search(r'\b(three|the) boys\b|three soaked boys', text):
        for n in ('Kivi', 'Noam', 'Shimmy'):
            if n not in cast:
                cast.insert(0, n)
    old = FLASHBACK.search(text)
    if old and int(old.group(1)) < 2000:  # a flashback: today's cast is not in it
        cast = [c for c in cast if c not in ('Kivi', 'Noam', 'Shimmy', 'Zeidy', 'Abba', 'Dod Eitan', 'Elisha')]
    ages = []
    if 'Kivi' in cast: ages.append(f'Kivi is {7 + book}')
    if 'Noam' in cast: ages.append(f'Noam is {8 + book}')
    if 'Shimmy' in cast: ages.append(f'Shimmy is {7 + book}')
    if ages and book > 1:
        desc = f'Book {book}: {", ".join(ages)}. ' + desc
    return {'file': f'ca-b{book}-ch{ch}-{k}', 'line': f'b{book}-ch{ch}-{k}', 'where': where,
            'shape': shape, 'cast': cast, 'desc': desc}


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--book', type=int, required=True)
    a.add_argument('--chapters', required=True, help='e.g. 11-20')
    a.add_argument('--number', required=True)
    a.add_argument('--also', default='', help='extra lines from earlier chapters, e.g. b1-ch7-3,b1-ch6-2')
    a.add_argument('--title', default='')
    args = a.parse_args()
    lo, hi = map(int, args.chapters.split('-'))
    done = already_ordered()
    extra = set(filter(None, args.also.split(',')))
    pics = []
    for ch, lines in chapters(args.book):
        for k, text in enumerate(lines, 1):
            key = f'b{args.book}-ch{ch}-{k}'
            if key in done or '(Ordered:' in text:
                continue
            if lo <= ch <= hi or key in extra:
                pics.append(picture(args.book, ch, k, text))
    title = args.title or f'Book {args.book}, Chapters {lo}-{hi}'
    spec = {'number': args.number, 'title': title,
            'note': f'Made with tools/layout/pictures_to_order.py from books/book-{args.book}/PICTURES.md (the written chapters).',
            'pictures': pics}
    out = ROOT / 'art' / 'orders' / f'ORDER-{args.number}.json'
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=1))
    print(f'wrote {out.relative_to(ROOT)} ({len(pics)} pictures)')


if __name__ == '__main__':
    main()
