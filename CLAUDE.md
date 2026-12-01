# Code Aleph: read this first (every account)

Code Aleph is a 7-book illustrated adventure series, one book per grade (2-8), that teaches Hebrew through stories so gripping a boy cannot stop reading. It is printed and sold by Tashbar Baltimore. Leads: Rabbi Meir Khaver (Head of School) and Mrs. Tendler (3rd grade teacher). Neither is technical: short, plain updates; ask only real decisions.

**This repository is private. It is a book to be sold. Never copy its text anywhere public** (not the public tashbar-app repo, not an issue, not a public page).

## Goal, in the HoS's words
"The goal is fluent Hebrew so that they can learn sevaros, they can learn Torah." Stories "of the most extremely high interest and suspense, where there's suspense literally every line ... the kid wants nothing more, just to keep on reading."

## Where things are
- `bible/STORY-BIBLE.md` — the saga, cast, the 7 books, Book 1 chapter map, writing rules. **Binding.**
- `words/core.csv` — the word list (about 1,000 words from Tanach). Column `level` = the book that teaches it (1-7). A book may use only words with level <= its number.
- `books/book-N/` — one folder per book: `OUTLINE.md` (40 chapters), `ch01.md` ... `ch40.md`, `PICTURES.md`.
- `art/` — picture orders and finished pictures. `teacher/` — teacher guide and tests. `tools/` — the checker.
- `BOARD.md` — who does what, and where each book stands. Update your row when you finish something.
- `PROMPTS.md` — the starting message for each account.

## How we work (fast)
1. Each account works only in its own folder, so nobody clashes. Commit small and often, straight to `main`: `git pull --rebase` then `git push`. No pull requests, no waiting.
2. A chapter is done when `python3 tools/check.py books/book-N/chNN.md` passes (once account 10 has built it) and you have re-read it as a boy: would he turn the page?
3. Update your row in `BOARD.md` when you finish an outline, every 5 chapters, and at the end.

## Chapter file format
```
---
book: 1
chapter: 1
title: Lights Out
new_words: [שֶׁלֶג, אוֹר]
review_words: []
---
(the chapter text)

## Kivi's Keeper Notebook
| Hebrew | Meaning (printed upside down) |
| --- | --- |
| שֶׁלֶג | snow |

## Code corner
(a short puzzle or question that makes him recall words; answer in a later chapter)

## Pictures
1. (one line per picture: what it shows, which moment)
```

## Never
- Write the Divine Name, in any language or form. "Hashem" in English, ה׳ in Hebrew.
- Change a word of Tanach or Chazal, or make up anything about a real Gadol.
- Real student names or data.
- Pictures that break the school picture rules: boys and men only, modest, kosher food, no words or letters inside the picture, no other religions' symbols.
