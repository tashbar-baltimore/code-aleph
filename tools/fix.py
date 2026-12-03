#!/usr/bin/env python3
"""Code Aleph fixer: does the two mechanical HoS rules (2026-12-03) for you.

  python3 tools/fix.py --book N            # fix every chapter of Book N in place
  python3 tools/fix.py --book N --dry-run  # only say what it would change

1. Hebrew names in Hebrew letters: every English spelling in bible/NAMES.csv in the story text
   becomes the Hebrew name (Kivi -> קִיבִי, Kivi's -> קִיבִי's). Quote lines ("> ") are not touched.
2. Nekudos: Books 1-2 keep them. From Book 3 on, a word (or name) loses them once it was first used
   2 or more books earlier and has been used more than 20 times in the series (check.unpointed_due).
   The Keeper Notebook, Code corner and Pictures are not touched.

It never adds nekudos (the checker lists the words that still need them).
Run the checker afterwards: python3 tools/check.py --book N
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402


def body_range(c):
    """Raw line numbers (1-based, inclusive) of the story body."""
    first = c.body_start_line
    return first, first + len(c.body.splitlines()) - 1


def fix_names(paths, lex, dry):
    changed = 0
    for p in paths:
        c = check.Chapter(p)
        lines = c.raw.split("\n")
        lo, hi = body_range(c)
        n = 0
        for i in range(lo - 1, min(hi, len(lines))):
            if check.is_quote_line(lines[i]):
                continue
            for rx, eng, heb in lex.english_names:
                lines[i], k = rx.subn(heb, lines[i])
                n += k
        if n:
            changed += n
            print(f"{os.path.relpath(p, check.ROOT)}: {n} names written in Hebrew")
            if not dry:
                open(p, "w", encoding="utf-8").write("\n".join(lines))
    return changed


def fix_nekudos(book, lex, dry):
    chapters = check.load_all_chapters()
    last = book * check.CHAPTERS_PER_BOOK
    edits = {}  # path -> {line number: [(start, end)]}
    for c, ln, a, b, tok, n, due in check.pointing_uses(chapters, lex, upto=last):
        if c.book != book or not due or not check.NIKUD.search(tok):
            continue
        edits.setdefault(c.path, {}).setdefault(ln, []).append((a, b))
    total = 0
    for p, by_line in sorted(edits.items()):
        raw = open(p, encoding="utf-8").read()
        lines = raw.split("\n")
        k = 0
        for ln, spans in by_line.items():
            s = lines[ln - 1]
            for a, b in sorted(spans, reverse=True):
                s = s[:a] + check.strip_nikud(s[a:b]) + s[b:]
                k += 1
            lines[ln - 1] = s
        total += k
        print(f"{os.path.relpath(p, check.ROOT)}: nekudos dropped from {k} well-known words")
        if not dry:
            open(p, "w", encoding="utf-8").write("\n".join(lines))
    return total


def main():
    ap = argparse.ArgumentParser(description="Write names in Hebrew; drop nekudos from well-known words (Book 3 on).")
    ap.add_argument("--book", type=int, required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    lex = check.Lexicon(check.DEFAULT_WORDS)
    paths = check.chapter_files(a.book)
    if not paths:
        print(f"Book {a.book} has no chapters yet.")
        return 0
    n1 = fix_names(paths, lex, a.dry_run)
    if n1 and a.dry_run:
        print("(dry run: the nekudos count below is before the names are changed)")
    n2 = fix_nekudos(a.book, lex, a.dry_run)
    print(f"\nBook {a.book}: {n1} names written in Hebrew, nekudos dropped from {n2} words."
          + (" (dry run, nothing written)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
