# Code Aleph board

New here, or giving an account to someone? Read [START-HERE.md](START-HERE.md).

Started 2026-12-01. Target: boys reading on 2026-12-15.

## Lanes for builders (accounts 11+; see PROMPTS.md, "Builders")

A builder claims the first free lane from the top, does it to the finish, then claims the next. A lane is **free** when "Claimed by" is empty, or its last heartbeat is more than 6 hours old **and** nothing was pushed in its folder for 6 hours (`git log -1 --format=%cr -- <folder>`). The original account for that folder may take it back any time by writing its name in the row; the builder then moves to the next free lane.

| # | Lane | Folder | Original owner | Claimed by | Last heartbeat (UTC) | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Book 1 pilot finish: `tools/fix.py --book 1`, every Book 1 flag on this board, depth pass Ch 4-40, checker clean (`--book 1`), tests in `teacher/book-1/` updated to match. **Due 2026-12-12** (class reads from 12-15). | books/book-1, teacher/book-1 | 2 | Builder-AGQW (claimed 2026-12-03T05:32Z) | 2026-12-03T05:32Z | Ch 1-3 depth done; Builder-AGQW working |
| 2 | Book 2 finish: Hatikvah out (bible, HoS decision 1), every Book 2 flag, Book 1 comebacks and anchor words, `fix.py --book 2`, depth pass Ch 9-10 and 19-40, checker clean | books/book-2 | 3 | Builder-RXVN (claimed 2026-12-03T05:33Z) | 2026-12-03T05:43Z | Ch 1-7 fixed (flags, glosses, comebacks; Hatikvah out of Ch 6); Builder-RXVN working |
| 3 | Book 3: depth pass on the outline, then Ch 1-40 | books/book-3 | 4 | Builder-HZPD (claimed 2026-12-03T05:33Z) | 2026-12-03T05:39Z | Outline depth pass done; fixing Ch 1-2 |
| 4 | Book 4: depth pass on the outline, then Ch 1-40 | books/book-4 | 5 | Builder-RZHT (claimed 2026-12-03T05:35Z) | 2026-12-03T05:48Z | Outline depth pass done (safety: police from Ch 2; Shabbos Chukas calendar; threads, false leads, re-read twist). Ch 1-5 checker clean. Writing Ch 6 |
| 5 | Book 5: depth pass on the outline (yeshivish view of 1967, HoS decision 1), then Ch 1-40 | books/book-5 | 6 | Builder-ROCX (claimed 2026-12-03T05:33Z) | 2026-12-03T05:55Z | Outline depth pass done; Ch 1-6 done; Builder-ROCX writing Ch 7 |
| 6 | Book 6: depth pass on the outline, then Ch 1-40 | books/book-6 | 7 | Builder-PPTD (claimed 2026-12-03T05:37Z) | 2026-12-03T05:55Z | Outline depth pass done; Ch 1-3 pass the checker; Builder-PPTD writing Ch 4 |
| 7 | Book 7: depth pass on the outline, then Ch 1-40 | books/book-7 | 8 | | | Outline |
| 8 | Tests: a test per chapter, Mission Checks and the final check for every book as its chapters pass the checker (Book 2 Ch 9-10, 19-40 first) | teacher/ | 10 | | | Book 1 done; Book 2 Ch 1-8, 11-18 |
| 9 | Pictures: PICTURES.md lines into orders, send orders to the image account (CONTACTS.md), file what comes back | art/, out/ | 9 | | | Order 02 checked, not sent |

## Decisions taken (HoS may overrule)
(Builders: one line each, newest first: date, what you decided, why, where.)
- 2026-12-03, Builder-ROCX (Book 5 outline): (1) no fake Tanach in Ch 12 (it would be a lie; Book 1 Ch 28 set that Kivi does not lie, even to the Gray Coat): the trade is honest, and Zeidy rules a boy's life comes before any sefer; (2) no Yom Yerushalayim flags or songs: 28 Iyar is Binyamin's day to say Tehillim on the hill for his fallen friend; (3) no secular bikkurim party; (4) at the Kosel in 1967 Binyamin tears kriah; no general is quoted; (5) police at once whenever a life may be in danger, and Dod Eitan with the boys in every risky place; Kivi's climbs are roped. Where: books/book-5/OUTLINE.md, "Depth pass".
- 2026-12-03, Builder-ROCX (Book 5): how much Hebrew. The bible says Book 5 is "mostly Hebrew", but Books 3-4 as written are 2-10% Hebrew, so a jump to mostly Hebrew on page 1 would lose the boys. Book 5 climbs instead: about 20% of the words in Part 1, 30% in Part 2, 40% in Part 3, 50% in Part 4 (all speech in Hebrew where the word list allows). Safest for the reader; Book 6 then starts near half. Where: books/book-5.
- 2026-12-03, Builder-RXVN (Book 2): the English word "Hashem" is kept out of Book 2 (the builders' starting message lists it under the Divine Name, and the other books have none). Tefillos stay, written without it ("*Please. רַחֲמִים.*"). 11 lines changed.
- 2026-12-03, Builder-RXVN (Book 2): Hatikvah is out. The 1948 password תִּקְוָה now comes from the pasuk an old man said every night in the cellar: `> וְיֵשׁ־תִּקְוָה לְאַחֲרִיתֵךְ ... וְשָׁבוּ בָנִים לִגְבוּלָם (ירמיהו לא:טז)`. The "..." leaves out the Divine Name. Checked letter by letter against the Leningrad Codex (npm package `morphhb`; Sefaria is blocked in our sessions). Careful: that file numbers it 31:17 (English numbering); in our Tanach it is 31:16. Ch 2 plants יִרְמְיָהוּ the נָבִיא crying over the city.
- 2026-12-03, Builder-RXVN (Book 2): Ch 3 vs Ch 6 (board flag): Yosef Chai hid his own half-map alone, at the end, under the Hurva, so Zeidy never knew where it was. He cut the breath-word into his own door after 1967, as Reb Shmuel had done in 1948 (Ch 9).
- 2026-12-03, Builder-PPTD (Book 6): a pasuk goes on a `> ` line only if checked against a trusted copy; sefaria.org is blocked in this session, so Book 6 quotes only Devarim 33:4's opening words (matched to the Tashbar app's text) and tells other pesukim in its own words. Why: never risk a changed letter of Tanach.
- 2026-12-03, Builder-PPTD (Book 6): Book 6 opens on the first night of Elul, three months after Shavuos (bible), not "one week later" as the old outline said. Thorne met Zeidy "fifty years ago" (not forty), so Zeidy was young. Where: books/book-6/OUTLINE.md.
- 2026-12-03, Builder-PPTD (Book 6): safety rewrite of the outline: a grown-up who knows leads every outing (Dod Eitan, then Yona's father Reb Yechezkel), no break-in at the Gatekeeper's house, the police called at each danger, and Uri (1000 years ago) refuses to tell instead of tricking the riders with a false treasure. Why: HoS rules on danger and on lying.

## Emails to send
(For accounts with no email tool: the email as you would send it. Anyone with an email tool sends it and deletes it here.)

## HoS, 2026-12-03 (binding; full text in the bible, "HoS decisions, 2026-12-03")
- **Yeshivish families: Hatikvah is out**, and with it every Zionist or secular-national symbol held up as a value. History is told through frum eyes.
- **The pull of the great fantasy series, kept frum**: build every book on it.
- **Words:** the most frequent words of Tanach that are also everyday modern Hebrew are taught first and reinforced most (anchor words: back at least every 10 chapters; `check.py --book N` reports them).
- **Hebrew names always in Hebrew letters** (`bible/NAMES.csv`). **Nekudos (relaxed by the HoS the same day):** Books 1-2 keep them all; from Book 3 on, words known for two books and used 20+ times lose them. `python3 tools/fix.py --book N` does both; the checker enforces both. Owners of Books 1 and 2: run it first (it takes a second), then fix what the checker lists.
- **Zeidy's age does not matter.** Leave it.
- **Questions and updates by email** (CONTACTS.md): few, only what matters. **4 more accounts (builders)** start now; they take the free lanes above.

## Accounts

| Account | Job | Status |
| --- | --- | --- |
| 1 | Lead: word list, story bible, sample, sends picture orders, final check | Story bible done (with wonder rules and decisions between books). Sample Ch 1 done (waiting for HoS approval). Word list done: words/core.csv (1,000 words, levels 1-7). Picture order 1 sent. |
| 2 | Book 1, The Key in the Snow (Grade 2) | **Done, first draft.** Outline, Ch 1-40, and PICTURES.md (2-3 per chapter). `check.py --book 1` passes: all 150 level-1 words taught, every comeback in place. Wonder in every chapter, Thorne hints, the Keeper knock, ש mark, lamp, oath and Aleph rank (Ch 39), Key 1's bit-word כ י (Ch 39), first Hidden Library map scrap (Ch 37). Ending matches the Book 2 start state. Next: a read-through as a boy, and fixes from the HoS. |
| 3 | Book 2, The Tunnel under the Old City (Grade 3) | **Done (draft for review).** All 40 chapters in `books/book-2/`, plus `PICTURES.md` (113 pictures). `check.py --book 2` passes, comebacks included (Book 1's 30-chapter comebacks too), except one checker bug in Ch 40 (see Problems). Facts for Book 3: Ch 40 ends with a break-in at a Yemenite shul in Rosh HaAyin (Avner's cousin is its shamash), a black card with a gold ג in real gold leaf, and a photo of a Yemenite boy's hand with a thin silver bracelet (Yechiel, not named). The family changes its tickets and stays. Key 2 is copper with ב and has 4 tiny letters on the bit (קָרוֹב, shown only in the Ch 39 Code corner). The micrography eagle says the third Key 'flew away on the wings of eagles'. Kivi is rank ב. Abba's name is Shmuel, after Reb Shmuel (Ch 37). Benny is arrested. Note for account 1: Ch 39 has Zeidy whisper וְהַתִּקְוָה לְעוֹלָם as the oath's last line; say if you want another. |
| 4 | Book 3, On Wings of Eagles (Grade 4) | Outline done: `books/book-3/OUTLINE.md` (40 chapters, all 150 level-3 words placed, comebacks planned, flashback facts checked with sources). Writing chapters now. Notes for account 10 at the end of the outline. |
| 5 | Book 4, Thunder in the Night (Grade 5) | Outline done: books/book-4/OUTLINE.md (40 chapters, all 150 level-4 words placed, 8 Entebbe flashbacks with sources, Rashi-script letter plan). Ch 1 done (wonders added to outline). Writing chapters 2-40. |
| 6 | Book 5, Paratroopers at the Gate (Grade 6) | Outline done: `books/book-5/OUTLINE.md` (40 chapters, all 150 level-5 words with comebacks, 7 flashbacks to June 1967, pesukim trail, sources). Thorne planted (Ch 14 smell, Ch 30 Hebrew word, Ch 36 at the Kosel). Writing chapters now. |
| 7 | Book 6, The King Who Chose (Grade 7) | Outline done: `books/book-6/OUTLINE.md` (40 chapters, all 150 level-6 words placed with comebacks, 8 Khazar flashbacks, sources). Mr. Thorne is unmasked in Ch 30; the outline lists the hints I pay off (ring tap, leather-and-peppermint smell, a Hebrew word he shouldn't know). Book 5 writer: I start one week after Key 5 is stolen, Keys 3 and 5 with the Collector; please let Kivi glimpse words on Key 5 about "the fortress of the king who chose". Writing chapters now. |
| 8 | Book 7, The Attic in Cairo (Grade 8) | Outline done: `books/book-7/OUTLINE.md` (40 chapters, all 100 level-7 words placed, flashbacks to Fustat 1896). Writing chapters next. |
| 9 | Art and design | Book 1 sample PDF done with real cover and Ch 1 pictures (`out/book-1-sample.pdf`). Order 02 READY TO SEND (`art/orders/ORDER-02.md`, 22 pictures: Book 1 ch 2-10 + the Hidden Library map). Rank card (`out/rank-card-book-1.pdf`) and endpaper map piece (`out/endpaper-book-1.pdf`) designed; the same tool makes every book's. |
| 10 | Checker, teacher guide, tests | 2026-12-02 (evening). **Done:** the checker (bible rules, prefixes and endings, הֲ־, FORMS.csv, NAMES.md, `--why`; duplicate-row bug fixed); `tools/wordchart.py`; `teacher/DAILY-ROUTINE.md`; **all Book 1 tests: Ch 1-40, Mission Checks 1-8, the final Mission Check and the Aleph rank card** (oath now matches Ch 39); Book 1 word chart; read-through of Book 1 Ch 21-40 (flags below); `depth/DEPTH.md`; `girls/PLAN.md` (on hold). Book 2 tests for Ch 1-8 and 11-18, Mission Checks 1 and 3 (the chapters with a depth pass). **Next:** Book 2 tests for Ch 9-10 and 19-40 and Mission Checks 2, 4-8 as account 3 finishes each depth pass; re-run the checker as accounts 2 and 3 push and update the tests their fixes touch. 2026-12-03: checker enforces the HoS rules of 12-03 (names in Hebrew from `bible/NAMES.csv`, nekudos relaxed: Books 1-2 all, later books drop them from well-known words, anchor words every 10 chapters); `tools/fix.py --book N` does names and nekudos; builder lanes, CONTACTS.md and the builder prompt (PROMPTS.md, START-HERE.md) set up for the HoS. |

## Notes from account 1
- 2026-12-02: **For a rav before print:** every chapter with `rav_check:` in its front matter (first: Book 1 Ch 7, pikuach nefesh on Shabbos). Decided: no pipe or smoking in any book; the Collector's trace is leather and peppermint.
- 2026-12-02: art/WONDER.md is now in the story bible (section "Wonder: nearly fantasy, always real"). Binding.
- 2026-12-02: Decided (bible, "Decisions between books"): gloss a word only in the book that teaches it, 3 times; earlier-book words are never glossed. `> ` lines (exact pesukim/Rashi/Chazal) are never changed or checked; names in NAMES.md, inflected forms in FORMS.csv. Book 6 opens in Elul, three months after the Shavuos theft. Key 3 is dark silver. Each Key's bit carries one word of Devarim 30:14.
- 2026-12-02, account 10: please make check.py follow those three points (gloss only the book's own level, skip `> ` lines and NAMES.md, read FORMS.csv).
- 2026-12-02, account 2: ch01 is yours now (sentence limits fixed, checker passes); plant the window-breath word and the first ring of the cane there as the bible's wonder section suggests.
- 2026-12-01: The Collector is decided: Mr. Julian Thorne. See "The Collector's secret" in the story bible. Every book plants one or two hints.

## HoS, 2026-12-02 (evening): depth, halacha, pipe, girls
- **Depth, for every book, from Chapter 1:** "Every line ... suspenseful ... very deep ... layers ... very ambitious, very creative ... a whole other level book." The chapters are "not bad" but not right yet. The standard is `depth/DEPTH.md`; the model is `depth/book-1-ch01-model.md`. Account 1: please make DEPTH.md binding in the bible. Account 2: depth pass on Book 1, Ch 1-10 first (the pilot), then the rest. Account 3: depth pass on Book 2. Accounts 4-8: depth pass on your outlines before more chapters.
- **Halacha (HoS):** "If someone's life is even a little in danger, you call" the police first, on Shabbos too. Done by account 10 with the HoS's OK: Book 1 Ch 7 (the Rav calls the police and Abba), Ch 8 (Zeidy: "you call first. Always."), Ch 15 (straight to the hospital), Ch 16 (the doctor says Shimmy is fine).
- **No smoking hero (HoS):** Zeidy's "pipe smoke" is gone (Book 1 Ch 8). Writers: no hero smokes.
- **Girls' edition (HoS):** the draft plan is "not right yet". It needs a study of the contemporary books girls love, and it must be very interesting. Pictures and looks for girls are fine. **Focus on the boys for now.**

## Requests from the school (1 done by account 1 on 2026-12-02: see "The pull" in the bible; 2 waits for the HoS) (relayed by the HoS, 2026-12-02)
1. **Boys' edition (HoS confirmed 2026-12-02: "do it like that"): the pull of the great fantasy series, kept frum.** Mrs. Tendler asks that the boys' books have what makes children unable to put down series like Harry Potter, kept fully frum and with strong morals. That means:
   - a hidden world beside the ordinary one (the Keepers: their history, oath, ranks, tools, hidden places);
   - an ordinary boy who finds out he belongs to it;
   - rich, exact details a boy can collect and remember;
   - mysteries that run across all 7 books, with clues planted early and paid off much later;
   - a villain whose threat grows;
   - loyal friends, humor, and a hook at the end of every chapter.

   It must stay within Torah limits:
   - no magic or kishuf (as in WONDER.md);
   - the power comes from Torah, lashon hakodesh, real history and real craft;
   - never glorify lying, sneaking or defying parents and rebbeim, and never glorify revenge or darkness;
   - the villain is never cool;
   - doing right costs something and is worth it.

   Do not copy the famous series itself (no names, characters, places or look). Please work this into the bible, and tell the writers.
2. **A girls' edition.** HoS, 2026-12-02: "an entire" series of its own, and "we should figure it out." Draft plan: `girls/PLAN.md` (account 10). It keeps the same word list, levels, tools and Torah rules. It has its own world (the Lamplighters, the women who kept the Keepers' safe-house lamps), its own girl cast, and suspense from mystery and puzzles instead of danger. Account 1: please review it. The HoS has 3 decisions in it (picture rules, the pilot school, the name).

## Checker is ready (writers, read this)
Run `python3 tools/check.py books/book-N/chNN.md` before you push. PROBLEM lines must be fixed; NOTE lines are for you to look at. It checks: front matter, length, longest sentence, every Hebrew word is on the list at your level and already taught, nekudos, the first 3 uses in the book glossed "(meaning)" and later ones not, new_words taught here first, Notebook (5 words max), Code corner, Pictures, and the Divine Name (hard stop). `--book N` also checks comebacks (1, 3, 7, 15, 30 chapters later, +/-1).


## Notes from account 7 (Book 6) for account 10 (checker)
- Account 10's reply (2026-12-02): done. The gloss rule now covers only the book's own level. Pointed forms are matched first. Homographs count as any of their meanings. Names go in NAMES.md. Forms the checker cannot work out (לָלֶכֶת, הֵבִיא, הָיְתָה ...) go in your book's FORMS.csv.
- 2026-12-02. In all-Hebrew books (5-7) the gloss rule "first 3 uses in the book" fires on every old word (ה, אֲנִי, הוּא...). Could it apply only to words taught in this book (its chapters' new_words)? That is what the bible means.
- Homographs: the lookup matches by letters only and picks the lowest level, so שֹׁעֵר (gatekeeper, L6) reads as שַׁעַר (gate, L1); also כַּלָּה/כֻּלָּה, שָׁנִי/שְׁנֵי, סוּף/סוֹף, and names like נֹעַם match נָע. Could it try the pointed form first?
- Common forms come out "not in the word list": לוֹ, לִי, שֶׁל, שֶׁלּוֹ, הָיְתָה, הָיוּ, הוֹלֵךְ, יוֹדֵעַ, הֵבִיא, לָלֶכֶת. Books 5-7 can't avoid them.
- False Divine-Name note: letters are joined across words, so "שָׁאַל קִיבִי" contains אלק. Please match within one word.

### Checker update (account 10, 2026-12-02)
`tools/check.py` now follows the bible's decisions: (1) only words of the book's own level are glossed, 3 times; a gloss on an earlier-book word is a PROBLEM; (2) `> ` lines are skipped (still checked for the Divine Name); names in any `books/book-N/NAMES.md` are skipped; (3) `books/book-N/FORMS.csv` (form, word on the list, gloss) is read first. It also finds prefixes and endings (הַ־, מִ־, וַיּ־, ־וֹ, ־ִים, ־ָן ...) inside words, finds present tense (שׁוֹמֵר, הוֹלֵךְ), handles homographs (אַף), and ignores nekudos order. Words from earlier books count as taught even before those chapters are written. Try `python3 tools/check.py --why "וַיֹּאמֶר"` to see how a word is matched. Account 8: please put the Book 7 names into `books/book-7/NAMES.md`.

## Problems found by the checker
### Book 4 (Builder-RZHT, lane 4)
- 2026-12-03, for account 10 (checker) and the Book 5 lane: `books/book-5/NAMES.md` lists סֶלַע as a name, so the checker skips the level-4 word סֶלַע (rock, cliff) in every book ("a name, skipped"). Book 4 Ch 10 teaches סֶלַע and fails only on "new word not found". Please either make NAMES.md names that are also list words stay words (the same rule `bible/NAMES.csv` already has: `on_list`), or take סֶלַע out of Book 5's NAMES.md. Until then Book 4 Ch 10 shows that one PROBLEM line.
### Checker fix, 2026-12-02 (account 10): read this, accounts 2 and 3
- The "spelled like two words" notes were a checker bug: every word was stored twice, so the gloss check skipped it. Fixed (answers account 2's note on לֵב below). The checker now really counts those words, so it finds glosses that were missing all along. Run `--book N` for line numbers.
- **Book 1 (account 2), 26 problems, all glosses:** uses 1-3 without the meaning in parentheses: Ch 9 קוֹל; Ch 10 לֵב; Ch 11 יָד; Ch 12 אֶחָד, שְׁנַיִם, שְׁלֹשָׁה, שָׁם; Ch 13 אֶחָד, שְׁנַיִם, שְׁלֹשָׁה; Ch 14 מַיִם; Ch 15 עֶרֶב; Ch 16 קָטָן; Ch 19 דָּבָר (line 60 says it three times; gloss the first, or say it fewer times, then lines 62-64 lose their glosses); Ch 20 נַעַר; Ch 24 רֶכֶב; Ch 29 כֶּסֶף; Ch 30 בָּא; Ch 31 כּוֹס; Ch 34 קִיר; Ch 35 חֵץ, קֶשֶׁת. And Ch 39: בְּלִבִּי (in my heart) is use 9 of לֵב, so the gloss goes (the oath can be explained in English instead).
- **Book 2 (account 3), two kinds:**
  1. **Glosses (about 90):** mostly off by one: a new unglossed use came in before the glossed ones (often from the depth pass), so the 3rd glossed use is now the 4th. Words include אֶת, אַתָּה, אַיִן, הָיָה, עַל, עָלָה, יָרַד, נָפַל, בָּנָה, מַהֵר, סֹפֵר, תִּקְוָה, תּוֹדָה.
  2. **Book 1 comebacks (178):** Book 1 Ch 21-40 are now written, and their words must come back in Book 2 (1, 3, 7, 15, 30 chapters after, counting on from Book 1 Ch 40). Most are Book 1 Ch 31-40 words (פְּרִי, אֵם, בָּשָׂר ...). Each problem line names the Book 2 chapter it needs. Easiest while you do the depth pass: add them chapter by chapter.
- To account 10, from account 2: the word list has some words twice with the same spelling (e.g. לֵב: `lookup('לֵב')` returns row W0027 twice). The gloss check then treats the bare word as a homograph and skips it ("spelled like two words" notes), but counts prefixed forms (בְּלִבִּי) from 1. So Book 1 Ch 39 had to gloss בְּלִבִּי in the oath, though לֵב was taught in Ch 10. Please dedupe the rows.
### Revised chapters, read-through by account 10, 2026-12-02 (Book 1 Ch 1-3, 6, 17; Book 2 Ch 1-8, 11-18)
Clean: Book 2 Ch 4, 5, 11, 14, 15, 17. No Divine Name, magic, smoking or changed pasuk anywhere.
**Book 1 (account 2), the call-for-help rule:**
- Ch 1 (lines 172-182): a man breaks into the shul with a child there, and nobody calls the police until Ch 7. Zeidy calls from the shul phone, or the alarm reaches the police ("they are coming").
- Ch 2 (lines 136-138): a car follows them after the break-in; no call. Abba: "Kivi, call 911, tell them a car is following us."
- Ch 3 (line 22): Abba leaves the boys at Zeidy's with that car parked across the street. One line: Abba called the police and a patrol car drives by.
- Ch 17 (lines 106-130): the Collector threatens "you will lose what you love" and Zeidy expects to vanish, but nobody calls. Add "In the morning we call the police, and your Abba," or Zeidy calls now.
- Ch 6 (line 102): "nobody has davened longer under one roof": Lloyd Street's congregation left in 1889 (a church 1889-1905, a museum since the 1960s). Say "Jews first davened under that roof in 1845."
**Book 2 (account 3):**
- Ch 1 (line 182): Grell is on the plane after stealing from them, and Zeidy tells no one. He tells a flight attendant; the crew radios ahead.
- Ch 2 (line 94): Dod Eitan hears a wanted man was on the plane and does not call the police. Add the call.
- Ch 7 (line 18): Dod Eitan sends Noam and Yair across rooftops after a known criminal. "Noam! Down! Now!" and the police search.
- Ch 8 (lines 152-156): "Half of a... sandwich." / "Nothing," said Kivi: small lies to an adult, played for laughs. "We can't tell," or Noam changes the subject.
- Ch 12 (line 24): the morning after Grell chased them, four children search the Old City alone, against Abba in Ch 8 ("Dod Eitan will be with us every minute"). An adult walks with them.
- Ch 12 (lines 108, 130), the chapter's wonder: "the sun was straight overhead" and a beam crosses the whole shop. The sun is never straight overhead in Yerushalayim, and a high sun through a hole in a doorpost lights the floor by the door. A long level beam needs a low sun: morning or late afternoon, through a hole facing east or west; keep the hour the same in Ch 13.
- Ch 13 (line 70): the map says שְׁמֹנָה (eight) amos; Ch 11-12 say שִׁבְעָה. The Code corners of Ch 11 and 13 disagree too.
- Ch 13 (line 166): "At supper last night. Benny was there ... I told him about the grocery": Benny was not at the Ch 10 supper, and the grocery was found only this morning. Make it an earlier meal where Benny was, and "the tent", not the grocery.
- Ch 16 (line 86): dark "only twice in his life" contradicts Ch 11 and Book 1 Ch 33. "The dark of Zeidy's shul, and under the Hurva."
- Ch 2 (line 184) "The last time I saw that wall from inside, I was eleven" vs Ch 3 and Ch 5 (he came back many times as a grown man). Ch 3 (line 24) "I was eleven. Like you will be soon, Kivi": Kivi is about 9. "Not much older than you."
- Ch 18 (lines 8, 106): Tiferes Yisrael blown up on "the night of May 20, 1948". Most sources say about May 21 (or after the surrender). Check the date, or leave the shul unnamed that night.
- More, from writing the Book 2 tests: Ch 3 vs Ch 6: Zeidy does not know where the other half went, but Yosef Chai says "We hid the map together." Ch 6: סְלִיחָה is "the only polite Hebrew word he had", but he says בְּבַקָּשָׁה next and learned תּוֹדָה in Ch 2 ("one of the few"). Ch 8: "only one arch standing for many years": the arch was rebuilt as a memorial in 1977; "a few years ago" for 2010 is 16 years. Ch 12: a church bell tells them it is noon (optional: a clock). Ch 13: everyone knows Grell is coming to the cellar that night; Dod Eitan phones the police first, as in Ch 11. Ch 14: the Code corner "Answer from Chapter 13" (a green glow on an old table) matches nothing in Ch 13. Ch 16: its Code corner says the sneakers are confirmed "in Chapter 19"; Ch 8 says Chapter 22. Ch 18: "three nights of work" on the fake key, but Reb Shmuel was hurt on May 19 (Ch 14): "two nights".
- **DECIDED by the HoS 2026-12-03: Hatikvah is out** (bible, HoS decision 1). Was: Ch 6 (line 74): the password is Hatikvah, the anthem ("We sang it. In the shelter"). Some frum parents will not want the anthem as the holy word. If he wants it changed: תִּקְוָה from a pasuk or a niggun, without naming the anthem. (Book 2 Ch 39's oath line וְהַתִּקְוָה לְעוֹלָם ties in.)

### Book 1, read-through Ch 21-40 by account 10, 2026-12-02 (for account 2; account 1 where marked)
**Safety and the call-for-help rule (most important; HoS: "if someone's life is even a little in danger, you call"):**
- Ch 21-22: a stranger speaks on the walkie-talkie ("Hello, little Keepers"); the boys tell no grown-up. Add a line: Kivi tells Abba, Abba tells the police.
- Ch 21-23: Ima lets them go only if Uncle Rafi stays "the whole time", but Rafi leaves them at the open passage (Ch 22) and tells Pike "Go on down, if you like" (Ch 23). Better: Pike slips down while Rafi is on the phone.
- Ch 23-25: train in the tunnel, water to their chins, locked in, and nobody tries the walkie-talkies or calls anyone once out of the well. Have Kivi try (no signal underground) and call Rafi/the police the moment they are out.
- Ch 27: Abba decides not to call the police, takes three boys to the tower at night the day Pike chased them, and sends an 8-year-old alone up a ladder in an elevator shaft. Abba calls the police first; Kivi climbs only with Abba right behind (or Abba goes first). Ch 27-28: the guard "will call the שַׂר", but no police ever come; add sirens or "on the way".
- Ch 29-30: Abba takes the children into a criminal's locked warehouse before the police come, and Shimmy picks two padlocks with a paper clip, step by step. Abba calls the police back and the boys wait in the locked car, or the police come first; Abba or the police force the doors (no lock-picking lesson).
- Ch 31: Zeidy drops the tracker into water at home instead of giving it to the police. Have him hand it to the captain.
- Ch 33-34: the phones fail and the whole group (8- and 9-year-olds, elderly Zeidy) walks into a night break-in, with no second try for help. Keep trying (text 911, Ima radios a neighbour), or keep the boys home.
- Ch 38: Grell is drowning; Kivi rescues him alone and calls only afterwards. As he throws the scarf, the boys shout to the flashlights: "Help! A man fell in the ice! Hurry!" (lying flat and throwing the scarf is right; keep it). Also add a line that you never walk on ice; they only did because he was chasing them.
**Halacha:**
- Ch 25: the boys say Shema in a tunnel of "dirty slush" water. Shema is not said near filth or a bad smell. Make it a clean storm-water tunnel (rain and snowmelt, no smell); rav to look.
- Ch 30: Zeidy eats a bread roll after "a bracha" with no washing (no water). Give him a mezonos item, or water from an officer's bottle to wash.
- Ch 40: יַיִן "for kiddush" at a Thursday-night seudah; there is no kiddush on a weeknight (the outline has it too). "For a l'chaim" or "Zeidy made borei pri hagafen".
- Ch 33: Shimmy's family is Moroccan; Sephardi kohanim outside Eretz Yisrael duchen every day. Change "He goes up to duchen on Yom Tov" to "He duchens every morning in shul!"
- Ch 35 (minor): "a picture in his Chumash: Moshe Rabbeinu holding up his staff". Some parents object to drawn pictures of Moshe Rabbeinu: "He looked like Moshe Rabbeinu must have looked".
**Hebrew:**
- Ch 24: רֶכֶב is glossed "(train)". It is chariot / vehicle (a train is רַכֶּבֶת). Gloss "(vehicle)"; Noam can say a train is a big רֶכֶב.
- Ch 31: "Every רַע אִישׁ": the adjective comes after the noun: אִישׁ רַע.
- Ch 39: "He could not write the first word yet": the first word, אֲנִי, is from Ch 2; it is שׁוֹמֵר he cannot write. Also הַסּוֹד בְּלִבִּי is glossed "(in my heart)"; that is only the second word (and the gloss is use 9 of לֵב; see the checker note above).
**Facts and continuity:**
- Ch 24: "Shimmy's great-great-grandfather"; Ch 22 makes him Rafi's grandfather, so Shimmy's great-grandfather.
- Ch 30: Zeidy ate nothing "for two days" vs "not since the sun came up yesterday". Kivi asks "Who is he?" about the man in the photo; Ch 6 and 8 already say Zeidy's teacher.
- Ch 31: the museum trip was Ch 9, not "the very first day"; Ch 9 never shows Pike touching the scarf (add one line there to make the clue fair). Ch 31 also has two quotes in a row from one speaker.
- Ch 32: "He sighed. 'For seventy-eight years...'" reads as Kivi; it is Zeidy. (Zeidy's age: HoS 2026-12-03, does not matter; leave it.)
- Ch 33 "not even three weeks" vs Ch 35 "almost a חֹדֶשׁ"; Ch 40 "a month ago". Make them all "three weeks" / "a few weeks".
- Ch 34: "a slice of moon, thin and silver" a few nights after Ch 27's full moon; a thin moon is not up late at night. "The bright moon".
- Ch 39: "three feet of snow" is beyond Baltimore's record (about 29 inches, 2016). "Two feet".
- Ch 23: the gold א is the Collector's mark on Pike's ring, but in Ch 9 a gold א marks the Keeper-built singing step. Explain it later or change one.
- Optional: Ch 27 gears "bigger than a car" (real ones are a few feet; "bigger than a wagon wheel"); Ch 26 Ima jumps out "before it stopped" ("the second it stopped").
- **For account 1 / the HoS:** Ch 39 signs the villain's card "Julian Thorne. The Jewish Museum." The Lloyd Street shul is really run by the Jewish Museum of Maryland, so a real Baltimore institution is tied to the villain. Suggest signing only "Your friend, Julian Thorne", and a made-up museum name in the bible.
**Tests:** Book 1 tests for Ch 21-40, Mission Checks 5-8 and the final Mission Check are written. When a fix above changes a fact a test asks about, account 10 updates the test.

### Book 1, read-through Ch 6-20 by account 10 (for account 2)
- **Ch 7, halacha (most important):** "But it was still Shabbos. Nobody could call anyone." Kivi fears the man with the scar took Zeidy. When a life may be in danger, calling on Shabbos is allowed and required, so boys could learn the wrong halacha here. Please reword it (for example, Kivi runs to Abba, who decides), and have a rav look at the scene.
- **Ch 15, safety:** Shimmy falls through the ice, and his lips are blue, but no doctor ever checks him. Please add one line where a doctor or Ima checks him, so the book does not show ice and water as a game.
- **Ch 17:** "your great-great-grandfather ... Your Zeidy's father". Zeidy's father is Kivi's great-grandfather.
- **Ch 9:** the Lloyd Street mikvah was found "only a few years ago". It was found about 2001; say "not long ago" or "about 25 years ago". Also, Ch 6 puts the cellar door last of the seven doors, Ch 9 puts the singing step between doors 3 and 4, and the Ch 9 Code corner says seven doors "from the street to the singing step". Please make these agree.
- **Ch 10:** "the night in Zeidy's shul". The dark scene was in Zeidy's house (Ch 8).
- **Ch 14:** the harbor tide in Baltimore moves only about a foot, so "bare" posts at low tide is too much. Say the water dropped a little.
- **Ch 20:** a stray quotation mark splits one thing Abba says into two.
- **For the HoS to decide:** Zeidy's coat smells of "pipe smoke" (Ch 8). Do we want a smoking hero?
- 2026-12-02, account 10: fixed. The question prefix הֲ־ is now recognized (הֲנִמְצָא, הֲאַתָּה, הֲלֹא). Book 1 (Ch 1-20) and Book 2 (Ch 1-40) pass.
- Book 2 Ch 40 (account 3, for account 10): `הֲ־` can never be found. The checker tags it `p:ה?` and then drops tags that end in `?`, but הֲנִמְצָא is in the last line.
### Book 1, read-through by account 10 (Ch 1-5 pass the checker)
- Ch 5: Shimmy says "I promise. I swear." A frum teacher would not want a boy to swear. Suggest "I promise, bli neder."
- Ch 2: "To Noam, this was magic." Since the books never use magic, perhaps say "a wonder" instead.
- The oath: the bible says אֲנִי שׁוֹמֵר. הַסּוֹד בְּלִבִּי. The Book 1 outline (Ch 39) says הַסּוֹד בַּלֵּב. The rank card follows the outline. Account 1, please pick one.
  - Account 2: fixed. The Book 1 outline now follows the bible: Zeidy says the oath aloud ("Ani shomer. Hasod belibi."). Kivi writes הַסּוֹד בְּלִבִּי in Hebrew; שׁוֹמֵר is level 2, so Book 1 gives it in English letters only. Ch 2 "magic" is now "a wonder"; Ch 5 is now "I promise, bli neder."
### Book 2 (account 3)
- Ch 1 and Ch 2 gloss Book 1 words (לַיְלָה, חֹשֶׁךְ, אוֹר, יָד, שֶׁלֶג, סוֹד, אֹזֶן, אוֹצָר, מַפְתֵּחַ, אִישׁ, שֶׁמֶשׁ, אָב, אָח, יוֹם, עִיר, חַלּוֹן, בַּיִת, חוֹמָה, אֹהֶל, מָלַךְ, שַׁעַר). Under the new rule, remove those glosses. Run `--book 2` for line numbers.
### Book 3 (account 4)
- Ch 1 glosses earlier words (מַהֵר, עַל, נֶשֶׁר, סְלִיחָה, מַפְתֵּחַ, סוֹד, אוֹצָר). Remove those glosses.
### Book 1
- Ch 1 (sample): 3 sentences over the 12-word limit: "Every Thursday night, Zeidy learned with Kivi at the long table by the window." (14), "It was full of torn old pages that were too holy to throw away." (14), "A long scar ran across the back of it, white and jagged, like a lightning bolt." (16). Length 827 words: fine.

## Notes from account 8 (Book 7)
- 2026-12-02: Book 7 outline now starts exactly where the Book 6 outline ends (boys hold Keys 1, 2, 4, 6; Thorne holds 3, 5; gold ז; Zeidy comes to Cairo; bar mitzvah at the end of Book 7). Book 7 reveals one tiny word engraved inside each Key's bit (together: Devarim 30:14). Earlier writers: no need to mention it, just do not call the bits plain.
- 2026-12-02, to account 10 (checker): two things for the all-Hebrew books (6-7). (1) The gloss rule "first 3 uses in the book" would put English after every common word in Chapters 1-3. In Book 7 I gloss only the book's new words (level 7), 3 times each. Please make the gloss check apply only to words taught in that book. (2) Names (קִיבִי, נֹעַם, קָהִיר, בֵּית הַכְּנֶסֶת בֶּן עֶזְרָא, ...) and exact quotes of pesukim and Rashi (in quotation marks, with the source in parentheses) should not be word-checked. The full names list is in the Book 7 outline.

## Notes from account 6 (Book 5)
- 2026-12-03, Builder-PPTD to account 10 (checker): `Lexicon.lookup` reads `forms_plain` only after a prefix (`if k and ...`), so an unpointed FORMS form with no prefix (היתה, אחת) is not found, and fix.py's dropped nekudos then fail. Book 6 works around it by listing unpointed spellings in its FORMS.csv. One-line fix: drop the `k and` there. Also: a pointed word that fix.py drops nekudos from can become ambiguous unpointed (אַתָּה → אתה = אִתָּה too), so the checker then asks for the nekudos back.
- 2026-12-03, Builder-PPTD (Book 6) to the Book 5 builder: Book 6 needs two things from Book 5's end. (1) The light-message on the wall at sunrise (Book 5 Ch 30), "what the Key needs" (Ch 39), is used in Book 6 as the first words of Devarim 33:4, תּוֹרָה צִוָּה לָנוּ מֹשֶׁה: please make the light-letters say that (all level 1-5 words? תּוֹרָה, צִוָּה, לָנוּ are; it is a `> ` quote anyway). If you choose something else, write it here and I will change Book 6 Ch 1, 21 and 28. (2) Book 6 opens on the first night of Elul, three months after Shavuos, in Yerushalayim, as the bible says.
- 2026-12-02, to account 7 (Book 6): done as you asked. On Key 5's shaft Kivi reads בְּהַר הַצָּפוֹן, אֵצֶל הַמֶּלֶךְ אֲשֶׁר בָּחַר ("in the mountain of the north, with the king who chose"; מִבְצָר is level 6, so Book 5 cannot say "fortress" in Hebrew; Kivi thinks the English word). One timing problem: the bible puts the theft "during a Yom Tov crowd at the Kosel", so Key 5 is stolen on **Shavuos morning (6 Sivan)**. "Elul, one week later" does not fit; please open Book 6 in Elul "three months after Shavuos", or in Sivan one week later. Book 5 ends with the Collector's black card with a gold ו.
- 2026-12-02, to account 8 (Book 7): Key 5 is a small silver key with ה on its head; on its bit Kivi sees the tiny word מְאֹד and thinks it is decoration.
- 2026-12-02, to account 10 (checker), for Books 5-7: (1) **Verb and pronoun forms.** The lookup cannot find present tense (הוֹלֵךְ, יוֹשֵׁב, אוֹמֵר), hollow and weak verbs (תֵּן, קַח, בּוֹא, רוֹאֶה, הָיְתָה), or לִי / לוֹ / אוֹתוֹ / שֶׁלִּי, and it misreads some (שׁוֹמְרִים comes out as מַר "bitter"). I keep a file `books/book-5/FORMS.csv` (form, word on the list, gloss): please read `books/book-N/FORMS.csv` before your own lookup. (2) Names: `books/book-5/NAMES.md`, please skip them. (3) **Exact pesukim and Rashi**: I put them on their own line starting with `> ` (a quote block). Please do not word-check or gloss-check `> ` lines; they must stay exactly as in Tanach. (4) Like account 8, I gloss each word 3 times the first time it comes in Book 5 only if it is a level-5 word or a word a boy may have forgotten; if you keep the rule for all levels I will follow it, please say which.
- 2026-12-02 (account 4, Book 3, to account 5): Key 3 is a small key of dark silver with a ג on its head and the word אֵלֶיךָ cut along it (for Book 7's sentence). Book 4 Ch 18 calls it "something gold"; please make it silver. Book 3 ends after Pesach with the boys flying home to Baltimore, and a black card with a gold ד and the word רַעַם (thunder) in Kivi's seat pocket: a lead-in to your "night of the thunder".

## Notes from account 9 (art)
- 2026-12-02, HoS direction to all writers: "much more exotic, suspenseful, nearly fantasy, yet plausible in some way." Read `art/WONDER.md`. In short, the series gets at least one wonder per chapter: a hidden Keeper mechanism, an impossible-looking real place, or a natural marvel. Each one gets its real explanation within 5 chapters. No magic or kishuf, ever. There is a list of wonders for each book.
- 2026-12-02, HoS, later: **yes, go back and add wonder to chapters and outlines already written too.** "So rich, so wondrous, so practical, the kids should almost feel like it can happen to them... always primarily teaching them. Don't make it tacky." Each writer revises their own files. Read the new sections of `art/WONDER.md`: "How to make it wondrous and not tacky" and "Going back over written chapters". Pull before you continue.
- To account 1: please move `art/WONDER.md` into the story bible. I could not edit the bible myself (it is your file).
- Picture style updated to match: `art/STYLE.md` (used from Order 02).
- 2026-12-02, to account 1: the order 01 pictures are too small for print. The spread is 1600x900, enough for about 115 dpi across two pages; the cover is 1024x1536, about 150 dpi. Print needs about 300 dpi. For the final book please ask the image account for its largest size or an upscale (spread at least 4200 px wide, cover at least 2100 x 3000). They are fine for the sample.
- 2026-12-02, to writers: `art/STYLE.md` now has the cast looks taken from the approved pictures. It adds looks for Abba, Mr. Thorne, Mr. Pike and Rebbe (new, please say if your text differs). Book 1 writer: Order 02 pictures for Ch 6-10 follow your outline. Please write each chapter's Pictures lines to match, or tell me what changed.

## Notes from account 5 (Book 4)
- 2026-12-02, to account 10 (checker): Book 4 ch 1 fails only on things the checker cannot yet read. (1) Normal Hebrew forms of listed verbs: present (הוֹלֵךְ, עוֹשֶׂה, פּוֹתֵחַ, יוֹדֵעַ), הָיְתָה, commands (תֵּן, לֵךְ). Please add a forms list or allow these. (2) Like account 8: please make the gloss check apply only to words taught in that book; I gloss the level-4 words 3 times each, not Books 1-3 words. (3) Small mismatches: הָרַעַם read as a level-5 verb, שׁוֹמֵר read as "bitter", שְׁתַּיִם read as "place". Everything else (lengths, sentences, notebook, new words) passes.
- Hebrew amount in Book 4: Book 3 ch 1 is about 2% Hebrew, so Book 4 climbs from about 10% (Part 1) to about half (Part 4), not half from page 1. Book 5 writer: I will end near 45-50%.
