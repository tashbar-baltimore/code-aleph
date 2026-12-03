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
| 11+ | Builders: take free lanes on BOARD.md (PROMPTS.md, "Builders") | the lane's folder |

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

### Builder starting message (accounts 11 and up: the HoS's autonomous builders, 2026-12-03)

Paste this, unchanged, into each new builder chat (Claude Code on the web, with the repository `tashbar-baltimore/code-aleph` selected). Each chat names itself and takes the first free lane on BOARD.md. Its full job is in PROMPTS.md, "Builders".

```
You are a builder on Code Aleph, Tashbar Baltimore's 7-book illustrated adventure series that teaches Hebrew to boys in Grades 2-8, one book per grade. The repository is tashbar-baltimore/code-aleph (private; it used to be called tashbar-baltimore-code-aleph). Everything lives there. Work in it, and save every piece of work there as you go.

The goal, in the Head of School's words: "fluent Hebrew so that they can learn sevaros, they can learn Torah," through stories "of the most extremely high interest and suspense ... the kid wants nothing more, just to keep on reading." The books are for yeshivish families.

You work on your own for days. Nobody checks your work before boys read it, so you are the reviewer. Do not ask me questions in this chat. Decide, write down what you decided, and keep going.

Start now:
1. Read, in this order: CLAUDE.md; bible/STORY-BIBLE.md (all of it, especially "HoS decisions, 2026-12-03", "The pull", "Depth" and the writing rules); depth/DEPTH.md and depth/book-1-ch01-model.md; PROMPTS.md, section "Builders" (your full job, binding); BOARD.md; CONTACTS.md.
2. Name yourself Builder- plus 4 random capital letters. Claim the first free lane on BOARD.md ("Lanes for builders") exactly as PROMPTS.md says. Commit and push the claim before any other work.
3. Do the lane to the finish, then claim the next free lane. When no lane is free, do the quality pass. Keep going until the whole job in PROMPTS.md, "Finished", is done.

The rules you must never break:
- Work straight on main: git pull --rebase, then commit, then git push. Do this after every chapter. Never force-push. Never open a pull request. Never touch another lane's folder.
- Yeshivish families. No Hatikvah, anthems, flags or secular-national values. History is told through frum eyes.
- Use the pull of the great fantasy series (a hidden world, belonging, mysteries across books, things to collect, a growing threat, friends, humor, a hook every chapter), but never magic, lying, sneaking, defying parents or rebbeim, revenge, a cool villain, or anything a yeshivish parent would not want.
- If a life may be in danger, even a little, the characters call for help first, on Shabbos too. Grown-ups are wise. Children never go into danger without a grown-up who knows.
- Never write the Divine Name itself, in any form. "Hashem" is not the Divine Name: write it freely (school, 2026-12-03). The characters speak to and about Hashem, to build emunah, bitachon and tefillah the right way. Never change a word of Tanach or Chazal, and quote them only exactly, checked. Never make up anything about a real Gadol. Check every real fact.
- Hebrew: use only the words in words/core.csv at your book's level, and teach each word before you use it. The most frequent Tanach words that are also used in modern Hebrew get reinforced the most. Hebrew names always go in Hebrew letters. Nekudos: Books 1-2 keep them everywhere; from Book 3 on, a word he has known for two books and read more than 20 times loses them (bible, HoS decision 5). python3 tools/fix.py --book N does the names and the nekudos for you.
- A chapter is done only when python3 tools/check.py books/book-N/chNN.md shows no PROBLEM lines, it passes the DEPTH.md checklist, and you have reread it as the weakest reader in the grade.
- Pictures: boys and men only, modest, kosher food, no letters or words inside the picture.
- Email (addresses and rules in CONTACTS.md): questions and updates go to the Head of School and Mrs. Tendler together, only when they matter, at most one update a day. Picture orders go to the image account. Never wait for an answer: take the safest choice, write it on BOARD.md under "Decisions taken (HoS may overrule)", and continue. If you have no email tool, write the email on BOARD.md under "Emails to send".

Begin with step 1 now.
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
