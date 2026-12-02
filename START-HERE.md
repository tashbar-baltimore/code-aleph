# Code Aleph: start here

Everything for Code Aleph lives in one place: the private GitHub repository
**https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph**

Every account saves its work there as it goes. If a chat runs out of room, or a person stops, the work is still in the repository, and the next chat picks it up from there. Nothing lives only inside a chat.

**Sharing (HoS 2026-12-02: "I think we can totally relax ... it'll matter more once it's in its final version ... everyone that's going to be involved should have access ... see it, proofread it, experience it").** For now the books may be shown to everyone involved: the team, editors, proofreaders and teachers read them on the Tashbar Learning Explorer reader (https://tashbar-learning-live.web.app/explore/aleph/, open to anyone with the link, not listed by search engines). The rule becomes strict again for the final, printed version: it is a book to be sold.

## Where to look

| What | Link |
| --- | --- |
| Who does what, and where each book stands | [BOARD.md](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/blob/main/BOARD.md) |
| The saga, cast, the 7 books, the writing rules | [bible/STORY-BIBLE.md](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/blob/main/bible/STORY-BIBLE.md) |
| The word list (about 1,000 words from Tanach) | [words/](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/words) |
| Book 1, The Key in the Snow (Grade 2) | [books/book-1](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-1) |
| Book 2, The Tunnel under the Old City (Grade 3) | [books/book-2](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-2) |
| Book 3, On Wings of Eagles (Grade 4) | [books/book-3](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-3) |
| Book 4, Thunder in the Night (Grade 5) | [books/book-4](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-4) |
| Book 5, Paratroopers at the Gate (Grade 6) | [books/book-5](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-5) |
| Book 6, The King Who Chose (Grade 7) | [books/book-6](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-6) |
| Book 7, The Attic in Cairo (Grade 8) | [books/book-7](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/books/book-7) |
| Pictures: orders, style, finished art | [art/](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/art) |
| Printed-book PDFs | [out/](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/out) |
| Teacher guide and tests | [teacher/](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/tree/main/teacher) |
| The checker | [tools/check.py](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/blob/main/tools/check.py) |
| The full starting instructions for each account | [PROMPTS.md](https://github.com/tashbar-baltimore/tashbar-baltimore-code-aleph/blob/main/PROMPTS.md) |

## The accounts

| # | Job | Works in |
| --- | --- | --- |
| 1 | Lead: word list, story bible, picture orders, final check | `bible/`, `words/`, `BOARD.md` |
| 2 | Book 1 writer | `books/book-1/` |
| 3 | Book 2 writer | `books/book-2/` |
| 4 | Book 3 writer | `books/book-3/` |
| 5 | Book 4 writer | `books/book-4/` |
| 6 | Book 5 writer | `books/book-5/` |
| 7 | Book 6 writer | `books/book-6/` |
| 8 | Book 7 writer | `books/book-7/` |
| 9 | Art and book design | `art/`, `tools/layout/`, `out/` |
| 10 | Checker, teacher guide, tests | `tools/check.py`, `teacher/` |

Each account works only in its own folder, so ten people can work at once without clashing.

## Giving an account to another person

1. **Give them access to the repository.** They need a free GitHub account. An owner of the `tashbar-baltimore` organization adds them: on GitHub, open the repository, then **Settings > Collaborators and teams > Add people**, and give them **Write** access.
2. **They open Claude Code with their own Claude account.** They sign in at **https://claude.ai/code**, connect GitHub when asked, and choose the repository `tashbar-baltimore/tashbar-baltimore-code-aleph`.
3. **They paste the starting message below**, with their account number in place of N.

### The starting message (the same for every account)

```
You are account N on Code Aleph, a 7-book illustrated adventure series that teaches Hebrew, for Tashbar Baltimore. The books are shared for now with everyone involved (CLAUDE.md, "Sharing"); the rule becomes strict again for the final version.

Read, in this order: CLAUDE.md, START-HERE.md, your own section in PROMPTS.md (account N), bible/STORY-BIBLE.md, and BOARD.md. Then look at your own folder.

The work did not start with you. Earlier chats already did part of your job, and all of it is saved in the repository. Do not redo finished work. Find where your row on BOARD.md and your own files leave off, and continue from there.

Work straight on main: git pull --rebase, then git push. Commit small and often, so nothing is lost if this chat ends. Update your row on BOARD.md when you finish something. Keep updates to the HoS short and plain, and ask only real decisions.

If no account number was given above, read the table of accounts in START-HERE.md and the rows on BOARD.md, then ask me which job is mine before you start.
```

### Account 1, the lead (not in PROMPTS.md)

Account 1 holds the whole series together:
- **Story bible:** keeps `bible/STORY-BIBLE.md` and decides questions between books.
- **Word list:** keeps `words/core.csv`.
- **Board:** reads BOARD.md every few hours, answers the notes left for account 1, and keeps every row current.
- **Pictures:** sends the picture orders that account 9 marks READY TO SEND.
- **Final check:** reads each finished book before it goes to print.
- **Decisions:** brings real decisions to the HoS in a few plain lines.

### When a chat gets long

Start a fresh chat in the same account and paste the same message. The new chat reads everything back from the repository. One chat per account works best. Ten jobs in one chat use up its room before the work starts.
