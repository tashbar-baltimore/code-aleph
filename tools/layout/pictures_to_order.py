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
    (r"\bZeidy\b(?!'s)|Zeidy's (warm |old )*hands", 'Zeidy'), (r"\bAbba\b(?!'s)|Abba's (hand|face)", 'Abba'),
    (r'Gray Coat|gray coat|\bGrell\b|jagged white scar|scarred hand', 'The Gray Coat'), (r'\bThorne\b|silver-haired|silver hair|short silver beard', 'Mr. Thorne'),
    (r'\bPike\b', 'Mr. Pike'), (r'\bRebbe\b', 'Rebbe'), (r'Dod Eitan|bandaged (right )?hand', 'Dod Eitan'),
    (r'\bYair\b', 'Yair'), (r'Yosef Chai', 'Yosef Chai'), (r'Reb Shmuel|bookbinder', 'Reb Shmuel'),
    (r'\bYechiel\b', 'Yechiel'), (r'Saba Saadia', 'Saba Saadia'),
    (r'\bElisha\b|silver whistle', 'Elisha'), (r'Saba Benny', 'Saba Benny'),
]
# Per book: people who are only in that book, or words that mean someone only there.
WHO_BOOK = {
    2: [(r'\bAri\b|bar mitzvah boy', 'Ari'), (r'\bBenny\b|white sneakers|guide|camera bag|friendly young man', 'Benny the guide'),
        (r'glasses on a string|leather apron|Reb Shmuel', 'Reb Shmuel'),
        (r'Mordechai|thin boy in a cap', 'Young Mordechai'), (r'Sephardi|turban|wooden stick|Yosef Chai', 'Yosef Chai'), (r'rope over his shoulder|coil of rope|small Yair', 'Yair'),
        (r'old man in a black hat|one with a carved cane', 'Zeidy'), (r'baseball cap', 'Benny the guide'),
        (r'army-green jacket', 'Dod Eitan'), (r'four (small |wet |soaked )?boys', 'Yair')],
    3: [(r'binoculars', 'Yechiel'), (r'Yemenite head covering|shash|striped robe|very old Yemenite man', 'Saba Saadia'),
        (r'\bMori\b|old teacher', 'Mori Zecharia'), (r'(?<!Saba )Saadia|boy of 14|thin boy of 14', 'Young Saadia'),
        (r'huge, one thin|bald man', 'The bald man')],
    5: [(r'Tzuriel|red-haired boy|red hair|left arm resting on a pillow|arm cast', 'Tzuriel'),
        (r'Nissim|falafel|white mustache|copper pot', 'Nissim'),
        (r'old man with (a white face|short white hair)|Binyamin(?! kneels)|white crew-cut|in the last bed|old man in (the )?bed|thin old man in bed|one in the bed|old man in the bed', 'Binyamin'),
        (r'Yonatan', 'Yonatan'), (r'old man with a cane|very old man with a cane|old man with a white beard|carved (wooden )?cane', 'Zeidy'),
        (r'bearded man|man with a short beard|beside his father', 'Dod Eitan'), (r'on crutches|foot on a pillow', 'Noam'),
        (r'neat white hair', 'Mr. Thorne'), (r'pale jagged scar|long pale scar|pale scar', 'The Gray Coat')],
    4: [(r'old man with a white beard|white-bearded', 'Zeidy'), (r'whistle|sunburned boy', 'Elisha'), (r'Saba Benny|gray-bearded fisherman|old fisherman|fisherman with', 'Saba Benny'),
        (r'\bAmos\b|big bald (man|policeman)', 'Amos'), (r'\bGadi\b|red beard|red-bearded', 'Gadi'),
        (r'\bMoti\b|short policeman|policeman at the wheel', 'Moti'),
        (r'boy (in|with) (a|an|his) (life (vest|jacket)|yellow (cap|helmet))|boy with wavy brown hair', 'Kivi'),
        (r'dark curly-haired boy', 'Noam'), (r'boy with glasses', 'Shimmy'),
        (r'tired man with a bandaged hand|tired man sitting|tired man.s wrists|man sitting on the floor of a bare room', 'Dod Eitan'),
        (r'round glasses|\bShaul\b', 'Shaul'), (r'Benny, 12|thin boy holding a small book|thin boy beside him|thin boy on the floor|\bBenny\b(?! Peretz)', 'Young Benny')],
    6: [(r'bearded shepherd|\bshepherd\b', 'Reb Yechezkel'), (r'fox-fur hat', 'The Gatekeeper'), (r'sheepskin vest|\bYona\b', 'Yona'),
        (r'well-dressed (older |old )?man|older man in a (long |dark )*coat|man on a gray horse|tall rider|silver ring', 'Mr. Thorne'),
        (r'(big|tall|very tall) (gaunt )?man in a long gray coat', 'The Gray Coat'),
        (r'old man with (a |a long )?white beard', 'Zeidy'), (r'cast on (his|the) leg|leg up on a chair', 'Dod Eitan')],
    7: [(r'dark-haired boy|\bEzra\b', 'Ezra'), (r'man in a (white|dark) suit and hat|man in a white suit', 'The dealer'),
        (r'very tall (pale )?man in a (dusty )?gray suit|tall man in a gray suit', 'Mr. Thorne'),
        (r'big man (in a long gray coat )?with (red hands|white cloth)|man in a long gray coat', 'The Gray Coat'),
        (r'man with a short (dark )?beard|\bfather with a short beard', 'Dod Eitan'), (r'police officer|police captain', 'Captain Adel'),
        (r'old man with (a )?(ring of )?keys', 'Mr. Levi'), (r'old man with a white beard', 'Zeidy'),
        (r'taller barefoot boy|tall barefoot boy', 'Nissim (1896)'), (r'\bYosef\b', 'Yosef (1896)')],
}
_ov = ROOT / 'art' / 'orders' / 'cast-overrides.json'
OVERRIDES = json.loads(_ov.read_text()) if _ov.exists() else {}
SEASON = {5: 'It is late spring in Yerushalayim (Iyar and Sivan): light clothes, a light jacket at night.', 3: 'It is spring (Pesach) in Israel: light clothes, a light jacket at night or in the mountains.', 6: 'It is late autumn in the high snowy mountains of Azerbaijan: cold wet air, first snow, heavy wool coats, flat wool caps.', 7: 'It is Chanukah time (winter): Cairo has mild sunny days and cool nights, light jackets, no heavy coats; Baltimore and Yerushalayim have cold nights and coats. No mosque, minaret, crescent or any other religion\'s building or symbol anywhere in view.', 4: 'It is summer in Israel: light summer clothes (white shirts, no coats or scarves) unless the picture says otherwise.'}
FLASHBACK = re.compile(r'\b(19[0-9]{2})\b')


def already_ordered():
    done = set()
    for f in (ROOT / 'art' / 'orders').glob('*.json'):
        for p in json.loads(f.read_text()).get('pictures', []):
            if p.get('line'):
                done.add(p['line'])
    return done


def chapters(book):
    pics = ROOT / 'books' / f'book-{book}' / 'PICTURES.md'
    if not pics.exists():  # no PICTURES.md: read each chapter's own "## Pictures" section
        for f in sorted((ROOT / 'books' / f'book-{book}').glob('ch[0-9]*.md'), key=lambda f: int(re.sub(r'\D', '', f.stem))):
            m = re.search(r'^## Pictures\n(.*?)(?=^## |\Z)', f.read_text(), re.S | re.M)
            if m:
                yield int(re.sub(r'\D', '', f.stem)), re.findall(r'^\d+\.\s+(.*)$', m.group(1), re.M)
        return
    text = pics.read_text()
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
    desc = re.sub(r'^(two-page spread|big picture|small picture|small|close|last page|small, last page)\s*[:,]\s*', '', text, flags=re.I)
    desc = re.sub(r'\s*\(Ordered:.*?\)\.?', '', desc).strip()
    desc = desc[0].upper() + desc[1:]
    old = FLASHBACK.search(text)
    past = (book == 6 and ch in (27, 33, 38)) or (book == 7 and (ch in (30, 35) or (ch == 29 and k == 2))) or (old and int(old.group(1)) < 2000) or (book == 5 and (ch in (5, 10, 15, 20, 25, 33, 38) or re.match(r'flashback', text, re.I))) or (book == 3 and ch in (3, 9, 13, 17, 23, 27, 31, 37)) or (book == 4 and ch in (3, 8, 13, 18, 23, 28, 33, 37) and k > 0) or (book == 2 and re.search(r'Mordechai|boy of eleven', text))
    cast = []
    for pat, name in WHO:
        if re.search(pat, text) and name not in cast:
            cast.append(name)
    if book == 4 and re.search(r"(fisherman's|old man's) scarred hand|scarred hands", text):
        cast = [c for c in cast if c != 'The Gray Coat']
    for pat, name in WHO_BOOK.get(book, []):
        if re.search(pat, text) and name not in cast:
            cast.append(name)
    if re.search(r'\b(three|the|four|two) (small |wet |soaked |dusty )?boys\b', text) and not past:
        fourth = {4: 'Elisha', 5: 'Tzuriel', 3: 'Yechiel', 2: 'Yair', 6: 'Yona', 7: 'Ezra'}.get(book)
        for n in (('Kivi', 'Noam', 'Shimmy', fourth) if fourth and 'four' in text else ('Kivi', 'Noam', 'Shimmy')):
            if n not in cast:
                cast.insert(0, n)
    if past and book == 2:
        if re.search(r'old man with a (long )?(gray|white) beard|old bookbinder', text):
            cast = [c for c in cast if c != 'Zeidy'] + (['Reb Shmuel'] if 'Reb Shmuel' not in cast else [])
        if re.search(r'boy of eleven|thin boy in a cap', text) and 'Young Mordechai' not in cast:
            cast.append('Young Mordechai')
    if past:  # a flashback: today's cast is not in it
        cast = [c for c in cast if c not in ('Kivi', 'Noam', 'Shimmy', 'Zeidy', 'Abba', 'Dod Eitan', 'Elisha', 'Yair', 'Benny the guide',
                                             'Saba Benny', 'Amos', 'Gadi', 'Moti')]
        if book == 4 and re.search(r'thin boy|\bboy\b', text) and 'Young Benny' not in cast:
            cast.append('Young Benny')
        if book == 3:
            cast = [c for c in cast if c not in ('Saba Saadia', 'Yechiel', 'Mr. Thorne')]
        if book == 5:
            cast = ['Young Binyamin' if c == 'Binyamin' else c for c in cast if c not in ('Tzuriel', 'Mr. Thorne')]
            cast = [c for c in cast if c not in ('Zeidy', 'Dod Eitan', 'Noam', 'Nissim', 'The Gray Coat')]
            if re.search(r'young soldier|young paratrooper|Binyamin|the soldier', text) and 'Young Binyamin' not in cast:
                cast.append('Young Binyamin')
            if re.search(r'small bent old man|the old man', text) and 'Reb Shmuel' not in cast:
                cast.append('Reb Shmuel')
            if re.search(r'young man with (curly hair|the copper pot)|big mustache|copper pot', text) and 'Young Nissim' not in cast:
                cast.append('Young Nissim')
            if re.search(r'old bookbinder|Reb Shmuel', text) and 'Reb Shmuel' not in cast:
                cast.append('Reb Shmuel')
        if book == 2:
            cast = ['Young Yosef Chai' if c == 'Yosef Chai' else c for c in cast]
            if re.search(r'two (barefoot |dusty )?boys|boys watching|boys of 1948', text, re.I):
                cast += [c for c in ('Young Mordechai', 'Young Yosef Chai') if c not in cast]
    if not past and book == 4:
        cast = [c for c in cast if c not in ('Shaul', 'Young Benny')]
    over = OVERRIDES.get(f'b{book}-ch{ch}-{k}')
    if over is not None:
        cast = over
    ages = []
    kn, nn, sn = {6: (12, 13, 12), 7: (13, 14, 13)}.get(book, (7 + book, 8 + book, 7 + book))  # Books 6-7: ages as in their outlines
    if 'Kivi' in cast: ages.append(f'Kivi is {kn}')
    if 'Noam' in cast: ages.append(f'Noam is {nn}')
    if 'Shimmy' in cast: ages.append(f'Shimmy is {sn}')
    if ages and book > 1:
        desc = f'Book {book}: {", ".join(ages)}. ' + desc
    if book in SEASON and not past and cast:
        desc += ' ' + SEASON[book]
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
