# Core Hebrew word list: summary

Files in this folder:
- `counts.csv`: every lemma in Tanach (9,255 rows, Hebrew and Aramaic) with its count, part of speech from the morphology tags, dictionary form with nekudos, root where the lexicon gives one, and a short lexicon gloss. Divine Names and titles are replaced by "[Divine Name / title - omitted]".
- `core.csv`: the 1,000-word teaching list (levels 1-7).
- `summary.md`: this file.

## Method

**Data.** The Open Scriptures Hebrew Bible (OSHB, `morphhb` npm package): the Westminster Leningrad Codex, with a lemma on every word (augmented Strong's numbers, e.g. `1254 a`) and a morphology code on every word. The dictionary forms and roots come from the OSHB companion lexicon index (`LexicalIndex.xml`, based on BDB, from github.com/openscriptures/HebrewLexicon, CC BY 4.0). `HebrewStrong.xml` was used as a fallback. The scripts are in `../scripts/` (`count.py`, `count2.py`, `join.py`, `mkcounts.py`, `build.py`, `write.py`). The hand-written choices are in `data_*.py` and `level1.py`.

**Counting.** A script read all 39 books. Each word was split at the `/` marks into its parts (prefixes and the main word). Each main-word lemma was counted once per time it appears. The counts use the written text (ketiv); qere readings in the notes were skipped. The Hebrew main words total 294,825.
- Prefixes (ו, ה, ב, ל, מ, כ, ש, question הֲ) were counted from the lemma prefix letters. The ל and ב counts include standalone forms such as לוֹ and בּוֹ.
- Pronoun endings were counted from the morphology suffix codes (for example Sp3ms is ־וֹ).
- Plural endings were counted from the noun codes (masculine plural, feminine plural).
- The "and he did" vav (וַיּ־) was counted from the wayyiqtol verb code.
- Part of speech is the most common morphology tag for that lemma.
- A few lemmas split by OSHB were joined: הָלַךְ (1980 + 3212), lion (738 a + b), small (6996 a + b), good (2896 a + b), bad (7451 a + b).
- Two-part words were counted as lemma sequences: לָמָּה (ל + 4100), כַּמָּה, לִפְנֵי, לָכֵן, לְאַט, כַּדּוּר. הַרְבֵּה is counted as the infinitive form of 7235. הוּא and הִיא were split by the gender of lemma 1931.

**Building the list.**
1. The 300 most frequent common nouns.
2. The 200 most frequent verb roots.
3. 77 function words (including 12 pronouns and 4 two-part words).
4. 21 prefix and suffix rows.
5. 81 everyday words. Most of these are in Tanach, but too rare to make the frequency lists; 19 are modern only.
6. 58 basic adjectives and numbers.

That makes the core: 751 rows. Then 249 extended rows bring the list to 1,000: the next most frequent nouns (120), verbs (73), adjectives and numbers (56). For the extended nouns and verbs, frequency was weighted toward concrete, story-friendly words (count × a factor for concrete or abstract). Seven useful words were added by hand: love, miracle, hope, enough, mercy, test, lead.

**Forms.**
- Nouns use the lexicon's dictionary form. Cantillation, meteg and the stress mark were removed. Qamatz katan (ׇ) became a plain qamatz.
- A few forms were fixed by hand: פָּנִים, מַיִם, מָטָר, אָרוֹן, אַשְׁרֵי, תּוֹעֵבָה, אוֹיֵב, עָוֹן.
- Verbs are written by hand as the 3rd person masculine singular past, in the binyan Tanach mostly uses (e.g. דִּבֵּר, צִוָּה, הִכָּה, נִלְחַם, הִשְׁתַּחֲוָה). The binyan and other common forms are in `notes`.
- Hollow verbs are written as the past form (בָּא, קָם, שָׂם, מֵת).
- Stative verbs keep the Tanach tsere form (יָרֵא, שָׂנֵא, טָהֵר). The modern form is in `notes` where it differs.
- Numbers use the form that goes with masculine nouns (שְׁלֹשָׁה). The other form is in `notes`.

**Levels.**
- **Level 1** was chosen by hand, in teaching order: 105 concrete nouns, 15 everyday words, 10 verbs (אמר, הלך, ראה, בוא, נתן, ישב, יצא, אכל, לקח, מלך), 7 adjectives and numbers, and 13 function words and prefixes (ו, ה, ב, ל, לֹא, מָה, מִי, זֶה, אֲנִי, הוּא, שָׁם, יֵשׁ, ־ִי).
- **Levels 2-7** were filled by a script, with a quota for each kind of word in each level:
  - All function words and prefixes are in levels 1-3.
  - Verbs grow from 35 in level 2 to 50-55 in levels 4-6.
  - Nouns are ranked by count × a concreteness factor, so abstract and Temple words come later.
  - When a verb is placed, nouns of the same root move up into that level (מֶלֶךְ / מָלַךְ, כָּתַב / מִכְתָּב).
  - Within each level, the kinds of word are mixed evenly and same-root words sit side by side.

**Excluded.**
- Divine Names and titles: Strong's 3068, 3069, 430, 410, 433, 426 (Aramaic), 136, 7706, 3050, 6635 b (the title use) and 5945 b (the title use). Also 5002 (almost always in a phrase with a Divine Name).
- Idolatry words: 1544, 1116, 1168, 6456, 6459, 4541, 4676, 8251.
- Crude or unsuitable words: 6172, 2181, 5003, 6370, 5631, 1330, 2029, 6174.
- Unclear senses: 2342 a, 2691 b.
- Proper names of people and places. יִשְׂרָאֵל was kept as a people/land word.

## Counts per level

| Level | adjective | everyday | function | noun | number | prefix | suffix | verb | total | cumulative |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 15 | 8 | 105 | 3 | 4 | 1 | 10 | 150 | 150 |
| 2 | 5 | 12 | 23 | 51 | 10 | 4 | 10 | 35 | 150 | 300 |
| 3 | 12 | 10 | 46 | 40 | 0 | 1 | 1 | 40 | 150 | 450 |
| 4 | 15 | 12 | 0 | 73 | 0 | 0 | 0 | 50 | 150 | 600 |
| 5 | 12 | 10 | 0 | 75 | 3 | 0 | 0 | 50 | 150 | 750 |
| 6 | 17 | 8 | 0 | 67 | 3 | 0 | 0 | 55 | 150 | 900 |
| 7 | 28 | 14 | 0 | 23 | 2 | 0 | 0 | 33 | 100 | 1000 |
| all | 93 | 81 | 77 | 434 | 21 | 9 | 12 | 273 | 1000 | |

Modern_ok = yes on 964 rows. Picturable = yes on 467 rows.

## Top 30 nouns (common nouns, Divine Names left out)

1. כֹּל all 5412 (tagged as a noun; listed as a function word)
2. בֵּן son 4929
3. מֶלֶךְ king 2522
4. אֶרֶץ land 2504
5. יוֹם day 2303
6. אִישׁ man 2184
7. פָּנִים face 2127
8. בַּיִת house 2051
9. עַם people 1837
10. יָד hand 1617
11. דָּבָר word, thing 1442
12. אָב father 1213
13. עִיר city 1093
14. שָׁנָה year 877
15. עַיִן eye 865
16. שֵׁם name 864
17. עֶבֶד servant 800
18. אִשָּׁה woman 781
19. נֶפֶשׁ soul 754
20. כֹּהֵן kohen 750
21. דֶּרֶךְ road 706
22. אָח brother 630
23. רֹאשׁ head 596
24. לֵב heart 594
25. בַּת daughter 587
26. מַיִם water 579
27. גּוֹי nation 559
28. אָדָם person 552
29. הַר mountain 547
30. קוֹל voice 505

## Top 30 verb roots

1. אָמַר say 5308
2. הָיָה be 3561
3. עָשָׂה do 2626
4. בָּא (בוא) come 2569
5. נָתַן give 2011
6. הָלַךְ go 1548
7. רָאָה see 1305
8. שָׁמַע hear 1159
9. דִּבֵּר speak 1142
10. יָשַׁב sit 1082
11. יָצָא go out 1068
12. שָׁב (שוב) return 1056
13. לָקַח take 966
14. יָדַע know 945
15. עָלָה go up 889
16. שָׁלַח send 847
17. מֵת (מות) die 836
18. אָכַל eat 812
19. קָרָא call 735
20. נָשָׂא carry 651
21. קָם (קום) get up 627
22. שָׂם (שים) put 581
23. עָבַר pass 546
24. עָמַד stand 524
25. הִכָּה (נכה) hit 501
26. יָלַד give birth 497
27. צִוָּה command 493
28. שָׁמַר guard 468
29. מָצָא find 455
30. נָפַל fall 434

(The Divine Name, Strong's 3068, would rank 2nd overall at 6,521. It is left out.)

## Doubts and things to check

- **Not pure frequency.** Level 1 needed 14 nouns ranked below 300 (dog, dove, ring, crown, ark, and others), so the core holds 314 nouns. The extended rows lean toward concrete words. Everyday words, adjectives and numbers were chosen by hand.
- **Function words: 77, not 60.** The count includes pronouns and four two-part words. The prefix and suffix rows number 21, including the וַיּ־ "and he did" vav and the plural endings ־ִים / ־וֹת.
- **Homographs appear twice on purpose:** אַף (nose / also), עַד (until / forever), רָעָה (evil / to shepherd), and מָלֵא, יָרֵא, טָמֵא (verb / adjective).
- **Roots for nouns** come from BDB's etymology. They are kept only when they link two or more words in the list. A few are scholarly rather than what a rebbe would teach (e.g. מִשְׁפָּחָה / שִׁפְחָה share שפח; נְחֹשֶׁת / נחש). Several doubtful roots were blanked by hand (אֵשׁ, אָב, עֵת, דְּבוֹרָה, and others).
- **Picturable = no** for every woman or girl word (picture rules: boys and men only), for angels and keruvim, and for abstract words.
- **modern_ok** is my judgment. Words marked "no" or given a modern note include עֶבֶד (modern: slave), פָּקַד (modern: command), אֶל, אֵת (with), and the Temple and korban terms.
- **No Tanach count for 19 modern words:** בְּבַקָּשָׁה, עַכְשָׁו, בְּסֵדֶר, קְצָת, כִּתָּה, עִבְרִית, יָרֹק, כָּחֹל, מַפָּה, מַצְפֵּן, פַּנָּס, שָׁעוֹן, גֶּשֶׁר, רַכֶּבֶת, מְכוֹנִית, מָטוֹס, טֶלֶפוֹן, תִּיק, and מוֹרֶה (in Tanach only as a form of הוֹרָה).
- **Kodesh words** (korbanos, Mishkan, tumah/taharah) are kept because Chumash needs them. They should be reviewed by a rebbe. The verb glosses for the Temple service are plain ("slaughter (an offering)", "burn incense").
- **Gloss sense:** a few glosses pick one sense of a word with two: נָצַח (piel נִצַּח, "lead; win"), גִּיל (written as the root form, since Tanach has only future forms), כִּבֵּד (honor; the qal means "be heavy").
- **Two counting choices:** counts.csv keeps OSHB's split lemmas (e.g. 1004 a/b, 5892 a/b). Aramaic lemmas are in counts.csv but none are used in core.csv.
