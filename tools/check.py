#!/usr/bin/env python3
"""Code Aleph chapter checker.

Usage:
  python3 tools/check.py books/book-1/ch01.md [more files...]
  python3 tools/check.py --book 1        # every chapter of Book 1, plus the comeback report
  python3 tools/check.py --words other.csv books/book-1/ch01.md   # use another word list

Prints plain-language problems. Exit code: 0 = passed, 1 = problems, 2 = the Divine Name was found.
PROBLEM lines must be fixed. NOTE lines are for the writer to look at; they do not fail the chapter.
"""
import argparse
import csv
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_WORDS = os.path.join(ROOT, "words", "core.csv")
BOOKS_DIR = os.path.join(ROOT, "books")
CHAPTERS_PER_BOOK = 40

# Bible table: words per chapter and longest sentence.
LIMITS = {
    1: (800, 1000, 12),
    2: (1000, 1200, 15),
    3: (1200, 1500, 18),
    4: (1500, 1800, 20),
    5: (1800, 2200, 22),
    6: (1800, 2200, 22),
    7: (1800, 2200, 22),
}
NEW_WORDS_RANGE = {1: (2, 3), 4: (6, 8)}  # the bible only fixes these two books
COMEBACKS = (1, 3, 7, 15, 30)
GLOSSED_USES = 3
NOTEBOOK_MAX = 5

NIKUD = re.compile(r"[֑-ׇ]")  # cantillation and vowel points (keeps letters only)
HEB_LETTERS = "א-ת"
# A Hebrew token: letters with nikud, may include geresh / gershayim / quote marks inside.
HEB_TOKEN = re.compile(r"[א-ת][א-ת֑-ׇ׳״'\"]*")
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
PREFIX_LETTERS = set("ובלמהכש")
SUFFIXES = sorted(
    [
        # pronoun endings
        "י", "ך", "ו", "ה", "נו", "כם", "כן", "הם", "הן", "ם", "ן",
        "יו", "יה", "יך", "ינו", "יכם", "יכן", "יהם", "יהן",
        # plural / feminine / construct
        "ים", "ות", "ת", "יים", "ותי", "ותיו", "ותיה", "ותינו", "ותיהם",
        # past-tense verb endings
        "תי", "תם", "תן",
    ],
    key=len,
    reverse=True,
)
FUTURE_PREFIXES = set("אתינ")

SECTION_NOTEBOOK = "## Kivi's Keeper Notebook"
SECTION_CODE = "## Code corner"
SECTION_PICTURES = "## Pictures"

# ---------------------------------------------------------------- Divine Name


def _letters_only(s):
    return re.sub(r"[^א-ת]", "", NIKUD.sub("", s))


DIVINE_ENGLISH = re.compile(
    r"\b(God|god|GOD|Jehovah|Yahweh|Yahveh|YHWH|YHVH|Elohim|Eloheinu|Adonai|Adonoi|"
    r"Shaddai|Lord|LORD|Gott|Allah)\b"
)
DIVINE_HEB_LOOSE = re.compile(
    r"(?<![א-ת])י[^א-ת\n]{0,3}ה[^א-ת\n]{0,3}ו[^א-ת\n]{0,3}ה(?![א-ת])"
)
# Forms of Elokim (letters only, after stripping one-letter prefixes).
ELOKIM_FORMS = {
    "אלהים", "אלהי", "אלהינו", "אלהיך", "אלהיכם", "אלהיו", "אלהיה", "אלהיהם",
    "אלוה", "אלהה", "אלהא", "אלהך", "אלהנו",
}


def divine_name_hits(text):
    """Return a list of (line number, what was found). Any hit fails the chapter hard."""
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for m in DIVINE_ENGLISH.finditer(line):
            hits.append((n, m.group(0)))
        plain = NIKUD.sub("", line)
        if DIVINE_HEB_LOOSE.search(plain):
            hits.append((n, "the four-letter Name"))
        for tok in HEB_TOKEN.findall(line):
            letters = _letters_only(tok)
            if "יהוה" in letters:
                hits.append((n, tok))
                continue
            core = letters
            for _ in range(3):
                if core in ELOKIM_FORMS:
                    hits.append((n, tok))
                    break
                if core and core[0] in PREFIX_LETTERS:
                    core = core[1:]
                else:
                    break
            # Pointed forms that are Names (unpointed spellings are ordinary words).
            if letters == "אדני" and "ָ" in tok.split("נ")[-1]:  # kamatz under nun: Ado-nai
                hits.append((n, tok))
            if letters == "שדי" and "\u05BC" in tok and "\u05C2" not in tok:  # Shad-dai (not שָׂדַי, my field)
                hits.append((n, tok))  # Shad-dai with dagesh
            if letters == "אל" and "ֵ" in tok:  # tzere: the Name, not אֶל
                hits.append((n, tok))
            if letters == "יה" and "ּ" in tok and "ָ" in tok:  # yud-heh with mappik
                hits.append((n, tok))
    return hits


def soft_name_notes(text):
    notes = []
    for n, line in enumerate(text.splitlines(), 1):
        if re.search(r"\bG-d\b", line):
            notes.append(f"line {n}: 'G-d'. Our books write 'Hashem' in English.")
        if re.search(r"\bgods\b", line, re.I):
            notes.append(f"line {n}: 'gods'. Check this is really needed.")
        if "אלק" in _letters_only(line) or "ד׳" in line or "ד'" in line:
            notes.append(f"line {n}: a substitute Name (אלקים / ד׳). Our books use ה׳ in Hebrew; check it.")
    return notes


# ---------------------------------------------------------------- word list


class WordList:
    def __init__(self, path):
        self.path = path
        self.ok = os.path.exists(path)
        self.by_plain = {}  # letters-only (finals normalized) -> list of rows
        self.by_pointed = {}  # pointed form -> row
        if not self.ok:
            return
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                heb = (row.get("hebrew") or "").strip()
                if not heb:
                    continue
                try:
                    row["_level"] = int(str(row.get("level", "")).strip())
                except ValueError:
                    row["_level"] = 99
                row["_pos"] = (row.get("pos") or "").strip().lower()
                self.by_pointed.setdefault(heb, row)
                self.by_plain.setdefault(plain_key(heb), []).append(row)

    def lookup(self, token):
        """Find the word-list row for a token in the text. Returns (row, how) or (None, None)."""
        if token in self.by_pointed:
            return self.by_pointed[token], "exact"
        letters = _letters_only(token)
        best = None
        for stem, stripped, is_future in candidates(letters):
            rows = self.by_plain.get(stem.translate(FINALS))
            if not rows:
                continue
            if is_future:
                rows = [r for r in rows if "verb" in r["_pos"] or r["_pos"].startswith("v") or "פועל" in r["_pos"]]
                if not rows:
                    continue
            row = min(rows, key=lambda r: r["_level"])
            if best is None or stripped < best[1]:
                best = (row, stripped)
            if stripped == 0:
                break
        if best:
            return best[0], ("exact" if best[1] == 0 else "form")
        return None, None


def plain_key(heb):
    return _letters_only(heb).translate(FINALS)


def candidates(letters):
    """Yield (stem, letters stripped, used future prefix) from a token, simplest first."""
    seen = set()
    out = []
    pre_options = [(letters, 0)]
    p = letters
    k = 0
    while len(p) > 2 and p[0] in PREFIX_LETTERS and k < 3:
        p = p[1:]
        k += 1
        pre_options.append((p, k))
    for base, k in pre_options:
        bases = [(base, k, False)]
        if len(base) > 3 and base[0] in FUTURE_PREFIXES:
            bases.append((base[1:], k + 1, True))
        for b, kk, fut in bases:
            for suf in [""] + SUFFIXES:
                if suf and not b.endswith(suf):
                    continue
                stem = b[: len(b) - len(suf)] if suf else b
                if len(stem) < 2:
                    continue
                key = (stem, fut)
                if key in seen:
                    continue
                seen.add(key)
                out.append((stem, kk + len(suf), fut))
    out.sort(key=lambda x: (x[1], x[2]))
    return out


# ---------------------------------------------------------------- chapter parsing


class Chapter:
    def __init__(self, path):
        self.path = path
        self.raw = open(path, encoding="utf-8").read()
        self.meta = {}
        self.meta_ok = False
        self.body = self.raw
        self.body_start_line = 1
        self.sections = {}
        self._parse()

    def _parse(self):
        m = re.match(r"﻿?---\n(.*?)\n---\n", self.raw, re.S)
        if m:
            self.meta_ok = True
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    self.meta[k.strip()] = v.strip()
            rest = self.raw[m.end():]
            self.body_start_line = self.raw[: m.end()].count("\n") + 1
        else:
            rest = self.raw
        parts = re.split(r"(?m)^(## .*)$", rest)
        self.body = parts[0]
        for i in range(1, len(parts), 2):
            self.sections[parts[i].strip()] = parts[i + 1] if i + 1 < len(parts) else ""

    def int_meta(self, key):
        try:
            return int(self.meta.get(key, ""))
        except ValueError:
            return None

    def list_meta(self, key):
        v = self.meta.get(key, "").strip()
        if not v:
            return []
        v = v.strip("[]")
        return [w.strip().strip("'\"") for w in v.split(",") if w.strip()]

    @property
    def book(self):
        return self.int_meta("book")

    @property
    def chapter(self):
        return self.int_meta("chapter")

    @property
    def global_index(self):
        if self.book is None or self.chapter is None:
            return None
        return (self.book - 1) * CHAPTERS_PER_BOOK + self.chapter

    def hebrew_uses(self):
        """Hebrew tokens in the story text, in order: (token, glossed, line number, gloss)."""
        uses = []
        for off, line in enumerate(self.body.splitlines()):
            for m in HEB_TOKEN.finditer(line):
                tok = m.group(0).strip("'\"")
                after = line[m.end():]
                g = re.match(r"\s*\(([^)]*)\)", after)
                uses.append((tok, bool(g), self.body_start_line + off, g.group(1) if g else None))
        return uses


def is_letter_only(tok):
    """A lone letter like א (a clue), or an abbreviation like ה׳: not a vocabulary word."""
    letters = _letters_only(tok)
    if len(letters) <= 1 or "יהוה" in letters:
        return True
    if "׳" in tok or "״" in tok or "'" in tok or '"' in tok:
        return True
    return False


def story_text_for_counting(body):
    t = re.sub(r"\s*\([^)]*\)", "", body)  # glosses do not count toward sentence length
    t = t.replace("*", "").replace("_", "")
    for abbr in ("Mr.", "Mrs.", "Dr.", "Rav.", "R.", "St.", "Mt."):
        t = t.replace(abbr, abbr[:-1])
    return t


WORD_RE = re.compile(r"[A-Za-z0-9א-ת][A-Za-z0-9א-ת֑-ׇ'’:\-]*")


def sentences(body):
    out = []
    for para in re.split(r"\n\s*\n", story_text_for_counting(body)):
        para = " ".join(para.split())
        if not para:
            continue
        for s in re.split(r"(?<=[.!?…])[\"'”’)]*\s+", para):
            if s.strip():
                out.append(s.strip())
    return out


# ---------------------------------------------------------------- book loading


def chapter_files(book):
    return sorted(glob.glob(os.path.join(BOOKS_DIR, f"book-{book}", "ch[0-9][0-9].md")))


def load_all_chapters():
    chs = []
    for p in sorted(glob.glob(os.path.join(BOOKS_DIR, "book-*", "ch[0-9][0-9].md"))):
        c = Chapter(p)
        if c.global_index is not None:
            chs.append(c)
    chs.sort(key=lambda c: c.global_index)
    return chs


def lemma_key(words, tok):
    row, _ = words.lookup(tok) if words.ok else (None, None)
    if row is not None:
        return (row.get("id") or row["hebrew"]).strip(), row
    return "?" + plain_key(tok), None


# ---------------------------------------------------------------- the checks


class Report:
    def __init__(self, title):
        self.title = title
        self.problems = []
        self.notes = []
        self.divine = []

    def problem(self, s):
        self.problems.append(s)

    def note(self, s):
        self.notes.append(s)

    def print(self):
        status = "FAIL (Divine Name)" if self.divine else ("FAIL" if self.problems else "PASS")
        print(f"\n=== {self.title}: {status}")
        for s in self.divine:
            print(f"  STOP:    {s}")
        for s in self.problems:
            print(f"  PROBLEM: {s}")
        for s in self.notes:
            print(f"  NOTE:    {s}")


def check_chapter(path, words, all_chapters):
    ch = Chapter(path)
    rel = os.path.relpath(path, ROOT)
    r = Report(rel)

    # Divine Name: whole file, front matter included.
    for n, what in divine_name_hits(ch.raw):
        r.divine.append(f"line {n}: '{what}'. Never write the Divine Name. Use 'Hashem' in English, ה׳ in Hebrew.")
    for s in soft_name_notes(ch.raw):
        r.note(s)

    # Front matter
    if not ch.meta_ok:
        r.problem("No front matter. The file must start with --- book, chapter, title, new_words, review_words ---.")
    for key in ("book", "chapter", "title", "new_words", "review_words"):
        if ch.meta_ok and key not in ch.meta:
            r.problem(f"Front matter is missing '{key}'.")
    book, chap = ch.book, ch.chapter
    fm = re.search(r"book-(\d+)[/\\]ch(\d+)\.md$", path)
    if fm and book is not None and int(fm.group(1)) != book:
        r.problem(f"Front matter says book {book} but the file is in book-{fm.group(1)}.")
    if fm and chap is not None and int(fm.group(2)) != chap:
        r.problem(f"Front matter says chapter {chap} but the file is ch{fm.group(2)}.md.")
    if book not in LIMITS:
        r.problem("Front matter 'book' must be a number 1-7.")
        r.print()
        return r

    # Sections
    nb = ch.sections.get(SECTION_NOTEBOOK)
    if nb is None:
        r.problem(f"No '{SECTION_NOTEBOOK}' section.")
    else:
        rows = [l for l in nb.splitlines() if l.strip().startswith("|")]
        rows = [l for l in rows if not re.match(r"^\|\s*-", l.strip()) and "Hebrew" not in l]
        if not rows:
            r.problem("The Keeper Notebook has no words in it.")
        if len(rows) > NOTEBOOK_MAX:
            r.problem(f"The Keeper Notebook has {len(rows)} words; the most is {NOTEBOOK_MAX}.")
        for l in rows:
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cells) < 2 or not cells[1]:
                r.problem(f"Notebook row has no meaning: {l.strip()}")
    if not (ch.sections.get(SECTION_CODE) or "").strip():
        r.problem(f"No '{SECTION_CODE}' section (or it is empty).")
    pics = ch.sections.get(SECTION_PICTURES)
    if pics is None or not re.search(r"(?m)^\s*\d+\.", pics):
        r.problem(f"No '{SECTION_PICTURES}' section with numbered pictures.")
    else:
        for l in pics.splitlines():
            low = l.lower()
            if re.search(r"\b(girls?|wom[ae]n|mother|ima|sister|aunt|grandmother|bubby|lady|ladies|queen|princess)\b", low):
                r.note(f"Picture rules: boys and men only. Check: {l.strip()}")
            if re.search(r"\b(church|cross|crucifix|mosque|temple of|statue of|idol)\b", low):
                r.note(f"Picture rules: no other religions' symbols. Check: {l.strip()}")
            if re.search(r"\b(letter|letters|word|words|sign|writing|written|text|label|number)\b", low) and not re.search(r"designer|blank", low):
                r.note(f"Picture rules: no words or letters inside the picture (leave a blank shape for the designer). Check: {l.strip()}")

    # Length and sentences
    lo, hi, longest = LIMITS[book]
    n_words = len(WORD_RE.findall(story_text_for_counting(ch.body)))
    if n_words < lo or n_words > hi:
        r.problem(f"Chapter length is {n_words} words; Book {book} needs {lo}-{hi}.")
    else:
        r.note(f"Chapter length {n_words} words (Book {book}: {lo}-{hi}). Good.")
    for s in sentences(ch.body):
        n = len(WORD_RE.findall(s))
        if n > longest:
            short = s if len(s) < 90 else s[:87] + "..."
            r.problem(f"Sentence of {n} words (Book {book} limit {longest}): \"{short}\"")

    # Hebrew words
    new_words = ch.list_meta("new_words")
    review_words = ch.list_meta("review_words")
    rng = NEW_WORDS_RANGE.get(book)
    if rng and not (rng[0] <= len(new_words) <= rng[1]):
        r.note(f"{len(new_words)} new words; the bible asks for {rng[0]}-{rng[1]} per chapter in Book {book}.")

    uses = ch.hebrew_uses()
    for tok, glossed, ln, gloss in uses:
        letters = _letters_only(tok)
        if not is_letter_only(tok) and not NIKUD.search(tok):
            r.problem(f"line {ln}: '{tok}' has no nekudos. Every Hebrew word needs full nekudos.")

    if not words.ok:
        r.note(f"Word list {os.path.relpath(words.path, ROOT)} not found yet: word, level, gloss and teaching checks skipped.")
        r.print()
        return r

    # Everything in the series up to and including this chapter.
    gi = ch.global_index
    taught_at = {}  # lemma -> global chapter index where first in new_words
    for c in all_chapters:
        for w in c.list_meta("new_words"):
            k, _ = lemma_key(words, w)
            taught_at.setdefault(k, (c.global_index, c))

    def where(c):
        return f"Book {c.book} Ch {c.chapter}"

    # Every word used: in list, level ok, taught already.
    reported = set()
    for tok, glossed, ln, gloss in uses:
        if is_letter_only(tok):
            continue
        k, row = lemma_key(words, tok)
        if row is None:
            if k not in reported:
                r.problem(f"line {ln}: '{tok}' is not in the word list (checked without prefixes and endings). "
                          "Use a listed word, or ask account 1 to add it.")
                reported.add(k)
            continue
        if row["_level"] > book:
            if k not in reported:
                r.problem(f"line {ln}: '{tok}' ({row.get('english', '')}) is a level {row['_level']} word; Book {book} may use only level 1-{book}.")
                reported.add(k)
            continue
        t = taught_at.get(k)
        if (t is None or t[0] > gi) and (k, "taught") not in reported:
            later = f" It is first taught in {where(t[1])}." if t else " It is not in any chapter's new_words."
            r.problem(f"line {ln}: '{tok}' ({row.get('english', '')}) is used before it is taught.{later}")
            reported.add((k, "taught"))

    # new_words: in list, first time in the series, used in this chapter.
    used_here = {lemma_key(words, t)[0] for t, *_ in uses if not is_letter_only(t)}
    for w in new_words:
        k, row = lemma_key(words, w)
        if row is None:
            r.problem(f"new word '{w}' is not in the word list.")
            continue
        if row["_level"] > book:
            r.problem(f"new word '{w}' is level {row['_level']}; Book {book} may teach only level 1-{book}.")
        elif row["_level"] < book:
            r.note(f"new word '{w}' is a level {row['_level']} word, taught here in Book {book}. Should an earlier book teach it?")
        first = taught_at.get(k)
        if first and first[0] != gi:
            r.problem(f"new word '{w}' was already taught in {where(first[1])}.")
        if k not in used_here:
            r.problem(f"new word '{w}' is in new_words but never appears in the chapter text.")
    for w in review_words:
        k, row = lemma_key(words, w)
        if row is None:
            r.problem(f"review word '{w}' is not in the word list.")
            continue
        t = taught_at.get(k)
        if t is None or t[0] >= gi:
            r.problem(f"review word '{w}' has not been taught before this chapter.")
        if k not in used_here:
            r.problem(f"review word '{w}' is in review_words but never appears in the chapter text.")

    # Glosses: first 3 uses in the whole book glossed, later uses not.
    count = {}
    for c in all_chapters:
        if c.book != book or c.global_index > gi:
            continue
        for tok, glossed, ln, gloss in c.hebrew_uses():
            if is_letter_only(tok):
                continue
            k, row = lemma_key(words, tok)
            count[k] = count.get(k, 0) + 1
            if c.global_index != gi or row is None or row["_level"] > book:
                continue
            nth = count[k]
            if nth <= GLOSSED_USES and not glossed:
                r.problem(f"line {ln}: '{tok}' is use {nth} in Book {book}; uses 1-{GLOSSED_USES} need the meaning in parentheses right after it.")
            elif nth > GLOSSED_USES and glossed:
                r.problem(f"line {ln}: '{tok}' ({gloss}) is use {nth} in Book {book}; after use {GLOSSED_USES}, no meaning in parentheses.")

    r.print()
    return r


def comeback_report(book, words, all_chapters):
    r = Report(f"Book {book} comebacks (each word returns {', '.join(map(str, COMEBACKS))} chapters after it is taught, +/-1)")
    if not words.ok:
        r.note("Word list not found yet: comeback check skipped.")
        r.print()
        return r
    by_index = {c.global_index: c for c in all_chapters}
    used = {}
    for c in all_chapters:
        used[c.global_index] = {lemma_key(words, t)[0] for t, *_ in c.hebrew_uses() if not is_letter_only(t)}
    lo_g = (book - 1) * CHAPTERS_PER_BOOK + 1
    hi_g = book * CHAPTERS_PER_BOOK
    waiting = 0
    seen = set()
    for c in all_chapters:
        for w in c.list_meta("new_words"):
            k, row = lemma_key(words, w)
            if k in seen:
                continue
            seen.add(k)
            t = c.global_index
            for gap in COMEBACKS:
                due = t + gap
                if not (lo_g <= due <= hi_g):
                    continue
                window = [g for g in (due - 1, due, due + 1) if g > t]
                written = [g for g in window if g in by_index]
                if any(k in used[g] for g in written):
                    continue
                dch = (due - 1) % CHAPTERS_PER_BOOK + 1
                dbk = (due - 1) // CHAPTERS_PER_BOOK + 1
                if len(written) < len(window):
                    waiting += 1
                    continue  # part of the window is not written yet
                r.problem(f"'{w}' (taught Book {c.book} Ch {c.chapter}) must come back {gap} chapters later: "
                          f"Book {dbk} Ch {dch} (+/-1), but it does not.")
    if waiting:
        r.note(f"{waiting} comebacks fall in chapters not written yet; they will be checked when those chapters arrive.")
    r.print()
    return r


def main():
    ap = argparse.ArgumentParser(description="Check Code Aleph chapters.")
    ap.add_argument("files", nargs="*", help="chapter files")
    ap.add_argument("--book", type=int, help="check every chapter of this book plus comebacks")
    ap.add_argument("--words", default=DEFAULT_WORDS, help="word list CSV (default words/core.csv)")
    a = ap.parse_args()
    if not a.files and not a.book:
        ap.print_help()
        return 1
    words = WordList(a.words)
    all_ch = load_all_chapters()
    files = list(a.files)
    if a.book:
        files += chapter_files(a.book)
    reports = [check_chapter(f, words, all_ch) for f in files]
    if a.book:
        reports.append(comeback_report(a.book, words, all_ch))
    bad = sum(1 for r in reports if r.problems or r.divine)
    print(f"\n{len(reports) - bad} passed, {bad} with problems.")
    if any(r.divine for r in reports):
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
