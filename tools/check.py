#!/usr/bin/env python3
"""Code Aleph chapter checker.

Usage:
  python3 tools/check.py books/book-1/ch01.md [more files...]
  python3 tools/check.py --book 1        # every chapter of Book 1, plus the comeback report
  python3 tools/check.py --words other.csv books/book-1/ch01.md   # use another word list
  python3 tools/check.py --why "שׁוֹמְרִים"   # show how one Hebrew word is matched to the list

Prints plain-language problems. Exit code: 0 = passed, 1 = problems, 2 = the Divine Name was found.
PROBLEM lines must be fixed. NOTE lines are for the writer to look at; they do not fail the chapter.

Rules it follows (bible, "Hebrew"):
- A word is glossed "(meaning)" only in the book that teaches it (its level): its first 3 uses
  in that book. Words from earlier books are never glossed.
- Lines starting with "> " (exact pesukim, Rashi, Chazal) are not word-checked, gloss-checked
  or sentence-checked. They are still checked for the Divine Name.
- Names listed in books/book-N/NAMES.md are skipped.
- books/book-N/FORMS.csv (form, word on the list, gloss) is read before the checker's own lookup.
- Prefixes and endings on the list (הַ־, וַיּ־, ־וֹ, ־ִים ...) are found inside the words they are attached to.

HoS decisions, 2026-12-03:
- Hebrew names are always written in Hebrew letters. bible/NAMES.csv (hebrew, english spellings) lists them;
  an English spelling in the story text is a PROBLEM. `python3 tools/fix.py --book N` changes them for you.
- Nekudos (relaxed by the HoS the same day): Books 1-2 keep full nekudos. From Book 3 on, a word or name is printed
  without nekudos once it was first used 2 or more books earlier and has been used more than 20 times in the series.
  Counted in series order, prefixes and endings ignored (וְהַבַּיִת is a use of בַּיִת). `tools/fix.py` drops them for you.
  The Keeper Notebook, Code corner and Pictures keep their nekudos, and so do "> " lines.
- Anchor words: the most common words of Tanach that are also everyday modern Hebrew (top ANCHOR_TOP by
  tanach_count, modern_ok=yes) come back at least once in every ANCHOR_GAP chapters after they are taught
  (reported with --book N).
"""
import argparse
import csv
import functools
import glob
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_WORDS = os.path.join(ROOT, "words", "core.csv")
BOOKS_DIR = os.path.join(ROOT, "books")
NAMES_CSV = os.path.join(ROOT, "bible", "NAMES.csv")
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
# Nekudos (HoS 2026-12-03, relaxed the same day: "use your judgment"): Books 1-2 keep full nekudos.
# From Book 3 on, a word or name drops them once it was first used at least 2 books earlier
# and has been used more than UNPOINTED_AFTER times in the series.
FIRST_UNPOINTED_BOOK = 3
KNOWN_BOOKS = 2
UNPOINTED_AFTER = 20


def unpointed_due(book, first_book, n):
    return book >= FIRST_UNPOINTED_BOOK and first_book <= book - KNOWN_BOOKS and n > UNPOINTED_AFTER
ANCHOR_TOP = 150
ANCHOR_GAP = 10

# Points and cantillation, without maqaf (05BE), paseq (05C0), sof pasuq (05C3), nun hafukha (05C6).
MARKS = "֑-ׇֽֿׁׂׅׄ͏"
NIKUD = re.compile(f"[{MARKS}]")
HEB_TOKEN = re.compile(f"[א-ת][א-ת{MARKS}׳״'\"]*")
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
PREFIX_LETTERS = set("ובלמהכש")
FUTURE_PREFIXES = set("אתינ")

DAGESH, SHEVA, PATACH, KAMATZ, TSERE, HATAF_PATACH, SIN_DOT = (
    "ּ", "ְ", "ַ", "ָ", "ֵ", "ֲ", "ׂ")

# Endings the lookup may strip, and which list endings (tags, see AFFIX_TAGS) they show.
SUFFIX_TAGS = {
    "י": ["י"], "ים": ["ים"], "יים": ["ים"], "ו": ["ו"], "יו": ["ו"], "הו": ["ו"],
    "ם": ["ם"], "הם": ["ם"], "יהם": ["ם"], "ן": ["ן"], "הן": ["ן"], "יהן": ["ן"],
    "ך": ["ך?"], "יך": ["ך?"], "ות": ["ות"], "ה": ["ה?"], "יה": ["הּ"],
    "כם": ["כם"], "יכם": ["כם"], "כן": [], "יכן": [], "נו": ["נו"], "ינו": ["נו"],
    "ת": [], "תי": [], "תם": [], "תן": [],
    "ותי": ["ות", "י"], "ותיו": ["ות", "ו"], "ותיה": ["ות", "הּ"], "ותינו": ["ות", "נו"],
    "ותיהם": ["ות", "ם"], "ותיכם": ["ות", "כם"],
}
SUFFIXES = sorted(SUFFIX_TAGS, key=len, reverse=True)

SECTION_NOTEBOOK = "## Kivi's Keeper Notebook"
SECTION_CODE = "## Code corner"
SECTION_PICTURES = "## Pictures"


def norm(s):
    """Unicode NFC (so dagesh/vowel order does not matter), without the CGJ mark."""
    return unicodedata.normalize("NFC", s).replace("͏", "").strip()


def _letters_only(s):
    return re.sub(r"[^א-ת]", "", s)


def plain_key(heb):
    return _letters_only(heb).translate(FINALS)


def clusters(tok):
    """[(letter, marks)] for a pointed token."""
    out = []
    for ch in norm(tok):
        if "א" <= ch <= "ת":
            out.append([ch, ""])
        elif out:
            out[-1][1] += ch
    return out


def is_quote_line(line):
    return line.lstrip().startswith(">")


# ---------------------------------------------------------------- Divine Name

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
        plain = re.sub(r"[֑-ׇ͏]", "", line)
        if DIVINE_HEB_LOOSE.search(plain):
            hits.append((n, "the four-letter Name"))
        for tok in HEB_TOKEN.findall(line):
            tok = norm(tok)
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
            # Pointed forms that are Names (the unpointed spellings are ordinary words).
            cl = clusters(tok)
            if letters == "אדני" and KAMATZ in cl[2][1]:  # Ado-nai, not אֲדֹנִי (my master)
                hits.append((n, tok))
            if letters == "שדי" and DAGESH in cl[1][1] and SIN_DOT not in cl[0][1]:  # not שָׂדַי (my field)
                hits.append((n, tok))
            if letters == "אל" and TSERE in cl[0][1]:  # not אֶל (to)
                hits.append((n, tok))
            if letters == "יה" and DAGESH in cl[1][1] and KAMATZ in cl[0][1]:  # with mappik
                hits.append((n, tok))
    return hits


def soft_name_notes(text):
    notes = []
    for n, line in enumerate(text.splitlines(), 1):
        if re.search(r"\bG-d\b", line):
            notes.append(f"line {n}: 'G-d'. Our books write 'Hashem' in English.")
        if re.search(r"\bgods\b", line, re.I):
            notes.append(f"line {n}: 'gods'. Check this is really needed.")
        if re.search(r"(?<![א-ת])[ול]?אלק", _letters_and_spaces(line)) or "ד׳" in line:
            notes.append(f"line {n}: a substitute Name (אלקים / ד׳). Our books use ה׳ in Hebrew; check it.")
    return notes


def _letters_and_spaces(s):
    return re.sub(r"[֑-ׇ͏]", "", s)


# ---------------------------------------------------------------- the lexicon


def affix_tag(row):
    """A short tag for a prefix/suffix row on the list, e.g. 'ה' for הַ־, 'וי' for וַיּ־."""
    h = norm(row["hebrew"])
    letters = _letters_only(h)
    if row["_pos"] == "prefix":
        if letters == "ה" and HATAF_PATACH in h:
            return "p:הֲ"
        return "p:" + letters
    if letters == "ך":
        return "s:ךָ" if KAMATZ in h.split("ך")[-1] else "s:ךְ"
    if letters == "ה":
        return "s:הּ" if DAGESH in h else "s:ה"
    return "s:" + letters.translate(FINALS).replace("מ", "ם").replace("נ", "ן") if letters in ("מ", "נ") else "s:" + letters


class Lexicon:
    def __init__(self, words_path):
        self.path = words_path
        self.ok = os.path.exists(words_path)
        self.rows = []
        self.by_id = {}
        self.by_pointed = {}  # NFC pointed form -> [rows]
        self.by_plain = {}  # letters only, finals normalized -> [rows] (no affixes)
        self.verbs_by_root = {}  # root letters -> [verb rows]
        self.affix = {}  # tag -> row
        self.forms = {}  # NFC pointed form -> (list word, gloss, file)
        self.forms_plain = {}  # plain -> (list word, gloss, file)
        self.names_single = set()  # plain keys
        self.names_multi = []  # tuples of plain keys
        self.english_names = []  # (compiled regex, english, hebrew) from bible/NAMES.csv, longest first
        if self.ok:
            self._load_words()
        self._load_forms_and_names()

    def _load_words(self):
        with open(self.path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                heb = norm(row.get("hebrew") or "")
                if not heb:
                    continue
                row["hebrew"] = heb
                row["id"] = (row.get("id") or heb).strip()
                try:
                    row["_level"] = int(str(row.get("level", "")).strip())
                except ValueError:
                    row["_level"] = 99
                row["_pos"] = (row.get("pos") or "").strip().lower()
                row["_affix"] = row["_pos"] in ("prefix", "suffix")
                self.rows.append(row)
                self.by_id[row["id"]] = row
                for key in dict.fromkeys((heb.replace("־", ""), heb)):  # once per key, even when they match
                    self.by_pointed.setdefault(key, []).append(row)
                if row["_affix"]:
                    self.affix.setdefault(affix_tag(row), row)
                    continue
                self.by_plain.setdefault(plain_key(heb), []).append(row)
                if self.is_verb(row):
                    for k in {plain_key(heb), plain_key(row.get("root") or "")}:
                        if len(k) >= 2:
                            self.verbs_by_root.setdefault(k, []).append(row)

    @staticmethod
    def is_verb(row):
        p = row["_pos"]
        return "verb" in p or p == "v" or "פועל" in p

    def _load_forms_and_names(self):
        for p in sorted(glob.glob(os.path.join(BOOKS_DIR, "book-*", "FORMS.csv"))):
            with open(p, encoding="utf-8-sig", newline="") as f:
                rd = csv.reader(f)
                for rec in rd:
                    if len(rec) < 2 or not re.search("[א-ת]", rec[0]):
                        continue  # header or blank
                    form, word = norm(rec[0]), norm(rec[1])
                    gloss = rec[2].strip() if len(rec) > 2 else ""
                    val = (word, gloss, os.path.relpath(p, ROOT))
                    self.forms.setdefault(form, val)
                    self.forms_plain.setdefault(plain_key(form), val)
        if os.path.exists(NAMES_CSV):
            pairs = []
            with open(NAMES_CSV, encoding="utf-8-sig", newline="") as f:
                for rec in csv.reader(f):
                    if len(rec) < 2 or not re.search("[א-ת]", rec[0]):
                        continue
                    heb = norm(rec[0].strip())
                    toks = [plain_key(t) for t in HEB_TOKEN.findall(heb)]
                    on_list = heb in self.by_pointed  # a word on the list (יִשְׂרָאֵל) stays a word
                    if toks and not on_list:
                        if len(toks) == 1:
                            self.names_single.add(toks[0])
                        else:
                            self.names_multi.append(tuple(toks))
                    for eng in rec[1].split("|"):
                        eng = eng.strip()
                        if eng:
                            pairs.append((eng, heb))
            pairs.sort(key=lambda x: -len(x[0]))
            self.english_names = [(re.compile(r"(?<![A-Za-z])" + re.escape(e) + r"(?![A-Za-z])"), e, h) for e, h in pairs]
        for p in sorted(glob.glob(os.path.join(BOOKS_DIR, "book-*", "NAMES.md"))):
            text = open(p, encoding="utf-8").read()
            for line in text.splitlines():
                for piece in re.split(r"[,;()\[\]|:׃.]", line):
                    raw = HEB_TOKEN.findall(piece)
                    toks = [plain_key(t) for t in raw]
                    toks = [t for t in toks if t]
                    if len(toks) == 1:
                        if len(raw) == 1 and norm(raw[0]) in self.by_pointed:
                            continue  # a word on the list (יוֹנָה, dove) stays a word, as in NAMES.csv
                        self.names_single.add(toks[0])
                    elif len(toks) > 1:
                        self.names_multi.append(tuple(toks))

    # -- lookups

    def word_rows(self, s, book=None):
        """Rows for a word written in new_words / review_words / FORMS.csv."""
        s = norm(s)
        rows = self.by_pointed.get(s) or self.by_pointed.get(s.replace("־", ""))
        if not rows:
            rows = self.by_plain.get(plain_key(s)) or []
        if book is not None and rows:
            same = [r for r in rows if r["_level"] == book]
            if same:
                return same
            return [min(rows, key=lambda r: r["_level"])]
        return list(rows)

    def is_name(self, plain):
        if plain in self.names_single:
            return True
        for rest, _ in prefix_options(plain):
            if rest in self.names_single and rest != plain:
                return True
        return False

    def name_core(self, plain):
        """The name inside a token (without its prefix letters), or None."""
        if plain in self.names_single:
            return plain
        for rest, _ in prefix_options(plain):
            if rest in self.names_single and rest != plain:
                return rest
        if not self.by_plain.get(plain):
            for name in self.names_multi:  # one part of a longer name (יוֹסֵף חַי)
                if plain in name:
                    return plain
        return None

    @functools.lru_cache(maxsize=None)
    def lookup(self, token):
        """Match a token from the text. Returns (rows, affix tags, how)."""
        t = norm(token)
        rows = [r for r in self.by_pointed.get(t, []) if not r["_affix"]]
        if rows:
            return rows, (), "exact"
        if t in self.forms:
            return self.word_rows(self.forms[t][0]), (), "FORMS.csv"
        letters = _letters_only(t)  # keep final letters so endings like ־ים match
        cl = clusters(t)
        best = None
        for pre, pre_letters in prefix_options(letters):
            k = len(pre_letters)
            ptags = self._prefix_tags(cl, k, future=False)
            # FORMS.csv after a prefix: וְלִי, בְּאוֹתוֹ ...
            if k and pre.translate(FINALS) in self.forms_plain:
                cand = (k, self.word_rows(self.forms_plain[pre.translate(FINALS)][0]), ptags, "FORMS.csv")
                best = _better(best, cand)
            for suf in [""] + SUFFIXES:
                if suf and not pre.endswith(suf):
                    continue
                stem = (pre[: len(pre) - len(suf)] if suf else pre).translate(FINALS)
                if len(stem) < 2:
                    continue
                stags = self._suffix_tags(cl, suf) if suf else []
                cost = k + len(suf)
                rows = self.by_plain.get(stem)
                if rows:
                    tags = ptags + stags
                    if "ה?" in [x[2:] for x in tags]:
                        tags = [x for x in tags if x != "s:ה?"]
                        if any(r["_pos"] == "noun" for r in rows):
                            tags.append("s:ה")
                    best = _better(best, (cost, rows, tags, "list"))
                # Verb forms: present tense (שׁוֹמֵר), future (יֹאמַר), hollow verbs.
                vrows = self.verbs_by_root.get(stem) or self.verbs_by_root.get(_drop_mater(stem))
                if vrows:
                    extra = 0 if stem in self.verbs_by_root else 2
                    best = _better(best, (cost + extra, vrows, ptags + stags, "verb form"))
                if len(stem) >= 3 and stem[0] in FUTURE_PREFIXES:
                    fs = stem[1:]
                    frows = self.verbs_by_root.get(fs) or self.verbs_by_root.get(_drop_mater(fs))
                    if frows:
                        ftags = self._prefix_tags(cl, k, future=True) + stags
                        best = _better(best, (cost + 1 + (0 if fs in self.verbs_by_root else 2), frows, ftags, "verb form"))
            if best and best[0] <= k:
                break
        if best is None:
            if not re.search("[\u05B0-\u05BC\u05C1\u05C2\u05C7]", t) and plain_key(t) in self.forms_plain:
                # last try: a FORMS.csv form printed without nekudos (fix.py drops them once the word is well known)
                return self.word_rows(self.forms_plain[plain_key(t)][0]), (), "FORMS.csv"
            return [], (), None
        tags = tuple(dict.fromkeys(x for x in best[2] if not x.endswith("?")))
        return best[1], tags, best[3]

    @staticmethod
    def _prefix_tags(cl, k, future):
        tags = []
        for i in range(k):
            letter, marks = cl[i]
            if letter == "ה":
                tags.append("p:הֲ" if HATAF_PATACH in marks else "p:ה")
            elif letter == "ו" and future and i == k - 1 and PATACH in marks and len(cl) > i + 1 and cl[i + 1][0] == "י":
                tags.append("p:וי")
            else:
                tags.append("p:" + letter)
        return tags

    @staticmethod
    def _suffix_tags(cl, suf):
        tags = []
        for tg in SUFFIX_TAGS.get(suf, []):
            if tg == "ך?":
                tags.append("s:ךָ" if KAMATZ in cl[-1][1] else "s:ךְ")
            elif tg == "ה?":
                tags.append("s:הּ" if DAGESH in cl[-1][1] else "s:ה?")
            else:
                tags.append("s:" + tg)
        return tags

    def affix_rows(self, tags):
        out = []
        for tg in tags:
            r = self.affix.get(tg)
            if r:
                out.append(r)
        return out


def _better(best, cand):
    if best is None or cand[0] < best[0]:
        return cand
    return best


def _drop_mater(stem):
    """Drop a ו or י inside a short stem: שׁוֹמֵר -> שמר, בּוֹא -> בא."""
    for i in range(1, len(stem)):
        if stem[i] in "וי":
            s = stem[:i] + stem[i + 1:]
            if len(s) >= 2:
                return s
    return stem


@functools.lru_cache(maxsize=None)
def prefix_options(letters):
    """All ways to read the front of a word as prefixes, in Hebrew order: ו, ש, (ב ל כ מ), ה."""
    out = [(letters, "")]
    slots = [("ו",), ("ש",), ("ב", "ל", "כ", "מ"), ("ה",)]

    def walk(rest, taken, slot):
        for s in range(slot, len(slots)):
            if len(rest) > 2 and rest[0] in slots[s]:
                nr, nt = rest[1:], taken + rest[0]
                out.append((nr, nt))
                walk(nr, nt, s + 1)

    walk(letters, "", 0)
    out.sort(key=lambda x: len(x[1]))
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

    @functools.lru_cache(maxsize=None)
    def hebrew_uses(self, lex):
        """Hebrew words in the story text, in order, skipping '> ' quote lines and names.
        Each: (token, glossed, line number, gloss)."""
        uses = []
        for off, line in enumerate(self.body.splitlines()):
            if is_quote_line(line):
                continue
            found = [(m, norm(m.group(0)).strip("'\"")) for m in HEB_TOKEN.finditer(line)]
            skip = set()
            plains = [plain_key(t) for _, t in found]
            for name in lex.names_multi:
                n = len(name)
                for i in range(len(found) - n + 1):
                    first_ok = plains[i] == name[0] or any(r == name[0] for r, _ in prefix_options(plains[i]))
                    if first_ok and tuple(plains[i + 1:i + n]) == name[1:]:
                        skip.update(range(i, i + n))
            for i, (m, tok) in enumerate(found):
                if i in skip or lex.is_name(plains[i]):
                    continue
                after = line[m.end():]
                g = re.match(r"[\"'”’]?\s*\(([^)]*)\)", after)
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


def story_text_for_counting(body, drop_quotes=False):
    if drop_quotes:
        body = "\n".join("" if is_quote_line(l) else l for l in body.splitlines())
    t = re.sub(r"\s*\([^)]*\)", "", body)  # glosses do not count toward sentence length
    t = re.sub(r"(?m)^\s*>\s?", "", t)
    t = t.replace("*", "").replace("_", "")
    for abbr in ("Mr.", "Mrs.", "Dr.", "Rav.", "R.", "St.", "Mt."):
        t = t.replace(abbr, abbr[:-1])
    return t


WORD_RE = re.compile(f"[A-Za-z0-9א-ת][A-Za-z0-9א-ת{MARKS}'’:\\-]*")


def sentences(body):
    out = []
    for para in re.split(r"\n\s*\n", story_text_for_counting(body, drop_quotes=True)):
        para = " ".join(para.split())
        if not para:
            continue
        for s in re.split(r"(?<=[.!?…:׃])[\"'”’)]*\s+", para):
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


class Series:
    """What every chapter teaches and uses, by word id."""

    def __init__(self, lex, chapters):
        self.lex = lex
        self.chapters = chapters
        self.by_index = {c.global_index: c for c in chapters}
        self.taught_at = {}  # id -> chapter
        for c in chapters:
            for w in c.list_meta("new_words"):
                for r in lex.word_rows(w, c.book):
                    self.taught_at.setdefault(r["id"], c)
        self._used = {}

    def used_ids(self, c):
        if c.global_index not in self._used:
            ids = set()
            for tok, *_ in c.hebrew_uses(self.lex):
                if is_letter_only(tok):
                    continue
                rows, tags, _ = self.lex.lookup(tok)
                ids.update(r["id"] for r in rows)
                ids.update(r["id"] for r in self.lex.affix_rows(tags))
            self._used[c.global_index] = ids
        return self._used[c.global_index]


def strip_nikud(tok):
    return NIKUD.sub("", tok)


def story_lines(c):
    """(line number, text) of the story body, without '> ' quote lines."""
    for off, line in enumerate(c.body.splitlines()):
        if not is_quote_line(line):
            yield c.body_start_line + off, line


def pointing_uses(chapters, lex, upto=None):
    """Every Hebrew word and name in the story text of these chapters (series order), numbered by
    how many times that word has been used in the series so far.
    Yields (chapter, line number, match start, match end, token, n, due): due = print it without nekudos."""
    counts = {}
    first_book = {}
    for c in chapters:
        if upto is not None and c.global_index > upto:
            break
        for ln, line in story_lines(c):
            for m in HEB_TOKEN.finditer(line):
                tok = norm(m.group(0)).strip("'\"")
                if is_letter_only(tok):
                    continue
                plain = plain_key(tok)
                core = lex.name_core(plain)
                if core is not None:
                    key = "N:" + core
                else:
                    rows, _, _ = lex.lookup(tok)
                    rows = sorted(rows, key=lambda r: r["_level"])
                    if len(rows) > 1 and not NIKUD.search(tok):
                        # Same letters, two words (פה = פֶּה mouth / פֹּה here): printed bare, it is the
                        # well-known one, so fix.py and the checker agree and never flip-flop.
                        due_rows = [r for r in rows if unpointed_due(
                            c.book, first_book.get(r["id"], c.book), counts.get(r["id"], 0) + 1)]
                        if due_rows:
                            rows = due_rows
                    if rows:
                        seen = [r for r in rows if counts.get(r["id"])]
                        key = max(seen, key=lambda r: counts[r["id"]])["id"] if seen else rows[0]["id"]
                    else:
                        key = "P:" + plain
                counts[key] = counts.get(key, 0) + 1
                fb = first_book.setdefault(key, c.book)
                yield c, ln, m.start(), m.end(), tok, counts[key], unpointed_due(c.book, fb, counts[key])


def english_name_hits(c, lex):
    """English spellings of Hebrew names in the story text: {english: (hebrew, count, first line)}."""
    hits = {}
    for ln, line in story_lines(c):
        for rx, eng, heb in lex.english_names:
            found = rx.findall(line)
            if found:
                h = hits.setdefault(eng, [heb, 0, ln])
                h[1] += len(found)
                line = rx.sub(" ", line)  # so "Yosef" is not counted again inside "Yosef Chai"
    return hits


def where(c):
    return f"Book {c.book} Ch {c.chapter}"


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


def check_chapter(path, lex, series):
    ch = Chapter(path)
    rel = os.path.relpath(path, ROOT)
    r = Report(rel)

    # Divine Name: whole file, front matter and quote lines included.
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
    if book not in LIMITS or chap is None:
        r.problem("Front matter 'book' must be a number 1-7 and 'chapter' a number.")
        r.print()
        return r

    # Sections
    nb = ch.sections.get(SECTION_NOTEBOOK)
    if nb is None:
        r.problem(f"No '{SECTION_NOTEBOOK}' section.")
    else:
        rows = [l for l in nb.splitlines() if l.strip().startswith("|")]
        rows = [l for l in rows if not re.match(r"^\|\s*:?-", l.strip()) and "Hebrew" not in l]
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

    new_words = ch.list_meta("new_words")
    review_words = ch.list_meta("review_words")
    rng = NEW_WORDS_RANGE.get(book)
    if rng and not (rng[0] <= len(new_words) <= rng[1]):
        r.note(f"{len(new_words)} new words; the bible asks for {rng[0]}-{rng[1]} per chapter in Book {book}.")

    uses = ch.hebrew_uses(lex)

    # Hebrew names in Hebrew letters (HoS 2026-12-03).
    for eng, (heb, n, ln) in english_name_hits(ch, lex).items():
        r.problem(f"line {ln}: '{eng}' ({n}x in this chapter) is a Hebrew name: write it in Hebrew letters, {heb}. "
                  f"`python3 tools/fix.py --book {book}` does it.")

    # Nekudos (HoS 2026-12-03): see unpointed_due.
    if ch.global_index is not None and series is not None:
        bad_on, bad_off = [], []
        for c, ln, a, b, tok, n, due in pointing_uses(series.chapters, lex, upto=ch.global_index):
            if c.global_index != ch.global_index:
                continue
            has = bool(NIKUD.search(tok))
            if not due and not has:
                bad_on.append(f"'{tok}' (line {ln})")
            elif due and has:
                bad_off.append(f"'{tok}' (line {ln})")
        if bad_on:
            r.problem(f"{len(bad_on)} Hebrew words need full nekudos (Books 1-2 always; later books until a word is well known): "
                      + ", ".join(bad_on[:8]) + (" ..." if len(bad_on) > 8 else ""))
        if bad_off:
            r.problem(f"{len(bad_off)} Hebrew words are well known by now (first used 2+ books ago, {UNPOINTED_AFTER}+ uses) and are printed without nekudos: "
                      + ", ".join(bad_off[:8]) + (" ..." if len(bad_off) > 8 else "")
                      + f". `python3 tools/fix.py --book {book}` does it.")

    if not lex.ok:
        r.note(f"Word list {os.path.relpath(lex.path, ROOT)} not found: word, level, gloss and teaching checks skipped.")
        r.print()
        return r

    gi = ch.global_index
    taught_at = series.taught_at

    def taught_by_now(row):
        if row["_level"] < book:
            return True  # an earlier book teaches it
        t = taught_at.get(row["id"])
        return t is not None and t.global_index <= gi

    # Every word used: on the list, level ok, taught already.
    reported = set()
    for tok, glossed, ln, gloss in uses:
        if is_letter_only(tok):
            continue
        rows, tags, how = lex.lookup(tok)
        if not rows:
            k = plain_key(tok)
            if k not in reported:
                r.problem(f"line {ln}: '{tok}' is not on the word list (checked without prefixes and endings). "
                          f"Use a listed word, add the form to books/book-{book}/FORMS.csv, or a name to NAMES.md.")
                reported.add(k)
            continue
        key = tuple(sorted(x["id"] for x in rows))
        ok_level = [x for x in rows if x["_level"] <= book]
        if not ok_level:
            if key not in reported:
                x = rows[0]
                r.problem(f"line {ln}: '{tok}' ({x.get('english', '')}) is a level {x['_level']} word; Book {book} may use only level 1-{book}.")
                reported.add(key)
            continue
        if not any(taught_by_now(x) for x in ok_level) and (key, "t") not in reported:
            x = ok_level[0]
            t = taught_at.get(x["id"])
            later = f" It is first taught in {where(t)}." if t else " It is not in any chapter's new_words."
            r.problem(f"line {ln}: '{tok}' ({x.get('english', '')}) is used before it is taught.{later}")
            reported.add((key, "t"))
        for a in lex.affix_rows(tags):
            if a["_level"] > book and (a["id"], "l") not in reported:
                r.problem(f"line {ln}: '{tok}' uses {a['hebrew']} ({a.get('english', '')}), a level {a['_level']} ending/prefix; Book {book} may use only level 1-{book}.")
                reported.add((a["id"], "l"))
            elif not taught_by_now(a) and (a["id"], "t") not in reported:
                t = taught_at.get(a["id"])
                later = f"first taught in {where(t)}" if t else "not in any chapter's new_words"
                r.note(f"line {ln}: '{tok}' uses {a['hebrew']} ({a.get('english', '')}), {later}.")
                reported.add((a["id"], "t"))

    # new_words: on the list, first time in the series, used in this chapter.
    used_here = series.used_ids(ch)
    for w in new_words:
        wr = lex.word_rows(w, book)
        if not wr:
            r.problem(f"new word '{w}' is not on the word list.")
            continue
        x = wr[0]
        if x["_level"] > book:
            r.problem(f"new word '{w}' is level {x['_level']}; Book {book} may teach only level 1-{book}.")
        elif x["_level"] < book:
            r.note(f"new word '{w}' is a level {x['_level']} word, taught here in Book {book}. Should an earlier book teach it?")
        first = taught_at.get(x["id"])
        if first is not None and first.global_index != gi:
            r.problem(f"new word '{w}' was already taught in {where(first)}.")
        if x["id"] not in used_here:
            r.problem(f"new word '{w}' is in new_words but the checker does not find it in the chapter text.")
    for w in review_words:
        wr = lex.word_rows(w)
        if not wr:
            r.problem(f"review word '{w}' is not on the word list.")
            continue
        if not any(x["_level"] < book or (taught_at.get(x["id"]) is not None and taught_at[x["id"]].global_index < gi) for x in wr):
            r.problem(f"review word '{w}' has not been taught before this chapter.")
        if not any(x["id"] in used_here for x in wr):
            r.problem(f"review word '{w}' is in review_words but the checker does not find it in the chapter text.")

    # Glosses: a word of this book's level is glossed in its first 3 uses in the book, then never.
    # Words of earlier levels are never glossed.
    count = {}
    homograph_noted = set()
    for c in series.chapters:
        if c.book != book or c.global_index > gi:
            continue
        for tok, glossed, ln, gloss in c.hebrew_uses(lex):
            if is_letter_only(tok):
                continue
            rows, tags, how = lex.lookup(tok)
            rows = [x for x in rows if x["_level"] <= book]
            if not rows:
                continue
            here = c.global_index == gi
            this_level = [x for x in rows if x["_level"] == book]
            if not this_level:
                if here and glossed:
                    r.problem(f"line {ln}: '{tok}' ({gloss}) is a level {rows[0]['_level']} word from an earlier book; "
                              "earlier words are never glossed.")
                continue
            if len(rows) > 1 and not glossed:
                # Same spelling as another word (e.g. אַף nose / also): can't tell which, so don't count it.
                if here and tok not in homograph_noted:
                    r.note(f"line {ln}: '{tok}' is spelled like two words on the list; check its gloss by hand.")
                    homograph_noted.add(tok)
                continue
            k = this_level[0]["id"]
            count[k] = count.get(k, 0) + 1
            if not here:
                continue
            nth = count[k]
            if nth <= GLOSSED_USES and not glossed:
                r.problem(f"line {ln}: '{tok}' is use {nth} in Book {book}; uses 1-{GLOSSED_USES} need the meaning in parentheses right after it.")
            elif nth > GLOSSED_USES and glossed:
                r.problem(f"line {ln}: '{tok}' ({gloss}) is use {nth} in Book {book}; after use {GLOSSED_USES}, no meaning in parentheses.")

    r.print()
    return r


def comeback_report(book, lex, series):
    r = Report(f"Book {book} comebacks (each word returns {', '.join(map(str, COMEBACKS))} chapters after it is taught, +/-1)")
    if not lex.ok:
        r.note("Word list not found: comeback check skipped.")
        r.print()
        return r
    lo_g = (book - 1) * CHAPTERS_PER_BOOK + 1
    hi_g = book * CHAPTERS_PER_BOOK
    waiting = 0
    for wid, c in sorted(series.taught_at.items(), key=lambda kv: kv[1].global_index):
        t = c.global_index
        w = lex.by_id[wid]["hebrew"]
        for gap in COMEBACKS:
            due = t + gap
            if not (lo_g <= due <= hi_g):
                continue
            window = [g for g in (due - 1, due, due + 1) if g > t]
            written = [g for g in window if g in series.by_index]
            if any(wid in series.used_ids(series.by_index[g]) for g in written):
                continue
            if len(written) < len(window):
                waiting += 1
                continue  # part of the window is not written yet
            dch = (due - 1) % CHAPTERS_PER_BOOK + 1
            dbk = (due - 1) // CHAPTERS_PER_BOOK + 1
            r.problem(f"'{w}' (taught {where(c)}) must come back {gap} chapters later: "
                      f"Book {dbk} Ch {dch} (+/-1), but it does not.")
    if waiting:
        r.note(f"{waiting} comebacks fall in chapters not written yet; they will be checked when those chapters arrive.")
    r.print()
    return r


def anchor_rows(lex):
    rows = [x for x in lex.rows if not x["_affix"] and (x.get("modern_ok") or "").strip().lower() == "yes"]
    rows.sort(key=lambda x: -int((x.get("tanach_count") or "0").strip() or 0))
    return rows[:ANCHOR_TOP]


def anchor_report(book, lex, series):
    r = Report(f"Book {book} anchor words (the {ANCHOR_TOP} most common Tanach words used in modern Hebrew: "
               f"once taught, back at least once in every {ANCHOR_GAP} chapters)")
    if not lex.ok:
        r.print()
        return r
    lo_g = (book - 1) * CHAPTERS_PER_BOOK + 1
    hi_g = book * CHAPTERS_PER_BOOK
    for x in anchor_rows(lex):
        t = series.taught_at.get(x["id"])
        if x["_level"] > book:
            continue
        start = t.global_index if t else (lo_g - 1 if x["_level"] < book else None)
        if start is None:
            continue
        last = start
        for g in range(start + 1, hi_g + 1):
            if g not in series.by_index:
                if g < lo_g:
                    last = g  # an earlier book's chapter not written yet: do not blame this book
                    continue
                break  # stop at the first chapter of this book not written yet
            if x["id"] in series.used_ids(series.by_index[g]):
                last = g
            elif g >= lo_g and g - last >= ANCHOR_GAP:
                c = series.by_index[g]
                r.problem(f"'{x['hebrew']}' ({x.get('english', '')}) has not come back for {ANCHOR_GAP} chapters; "
                          f"use it in {where(c)} or the chapter before.")
                last = g  # report each gap once
    r.print()
    return r


def explain(lex, word):
    rows, tags, how = lex.lookup(word)
    t = norm(word)
    if lex.is_name(plain_key(t)):
        print(f"{word}: a name (NAMES.md), skipped.")
        return
    if not rows:
        print(f"{word}: not found on the list.")
        return
    for x in rows:
        print(f"{word}: {x['hebrew']} ({x.get('english', '')}), level {x['_level']}, id {x['id']}  [{how}]")
    for a in lex.affix_rows(tags):
        print(f"   with {a['hebrew']} ({a.get('english', '')}), level {a['_level']}")


def main():
    ap = argparse.ArgumentParser(description="Check Code Aleph chapters.")
    ap.add_argument("files", nargs="*", help="chapter files")
    ap.add_argument("--book", type=int, help="check every chapter of this book plus comebacks")
    ap.add_argument("--words", default=DEFAULT_WORDS, help="word list CSV (default words/core.csv)")
    ap.add_argument("--why", nargs="+", help="show how these Hebrew words are matched to the list")
    a = ap.parse_args()
    lex = Lexicon(a.words)
    if a.why:
        for w in a.why:
            explain(lex, w)
        return 0
    if not a.files and not a.book:
        ap.print_help()
        return 1
    series = Series(lex, load_all_chapters())
    files = list(a.files)
    if a.book:
        files += chapter_files(a.book)
    reports = [check_chapter(f, lex, series) for f in files]
    if a.book:
        reports.append(comeback_report(a.book, lex, series))
        reports.append(anchor_report(a.book, lex, series))
    bad = sum(1 for r in reports if r.problems or r.divine)
    print(f"\n{len(reports) - bad} passed, {bad} with problems.")
    if any(r.divine for r in reports):
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
