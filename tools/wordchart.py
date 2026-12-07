#!/usr/bin/env python3
"""Build the teacher's word chart for a book from its written chapters.

Usage: python3 tools/wordchart.py 1     # writes teacher/book-1/WORD-CHART.md
Run it again whenever new chapters land.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print(__doc__)
        return 1
    book = int(sys.argv[1])
    lex = check.Lexicon(check.DEFAULT_WORDS)
    chapters = [check.Chapter(p) for p in check.chapter_files(book)]
    lines = [
        f"# Book {book}: word chart",
        "",
        "Made by `python3 tools/wordchart.py " + str(book) + "` from the chapters written so far. Do not edit by hand; run it again.",
        "",
        "Each word comes back 1, 3, 7, 15 and 30 chapters after it is taught (chapters past 40 are in the next book).",
        "",
        "| Ch | Hebrew | Meaning | Comes back in chapters |",
        "| --- | --- | --- | --- |",
    ]
    total = 0
    for c in chapters:
        for w in c.list_meta("new_words"):
            rows = lex.word_rows(w, book) if lex.ok else []
            meaning = rows[0].get("english", "") if rows else "?"
            back = []
            for gap in check.COMEBACKS:
                n = c.chapter + gap
                if n <= check.CHAPTERS_PER_BOOK:
                    back.append(str(n))
                elif book < 7:
                    back.append(f"Book {book + 1} Ch {n - check.CHAPTERS_PER_BOOK}")
            lines.append(f"| {c.chapter} | {w} | {meaning} | {', '.join(back)} |")
            total += 1
    lines += ["", f"{total} words in {len(chapters)} chapters so far."]
    out_dir = os.path.join(check.ROOT, "teacher", f"book-{book}")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "WORD-CHART.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {os.path.relpath(path, check.ROOT)}: {total} words.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
