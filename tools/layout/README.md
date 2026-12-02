# Book layout (account 9)

Turns chapter files into a print PDF: 7 x 10 in, full color, HTML + CSS printed by Chromium (Playwright).

```
node tools/layout/build.js books/book-1/ch01.md            # -> out/book-1-sample.pdf (trim size)
node tools/layout/build.js books/book-1/ch*.md --out out/book-1.pdf --print   # + 0.125 in bleed for the printer
```

- `book.css`: the design. Fonts (all SIL Open Font License, files in `fonts/`): Literata (English), Noto Serif Hebrew (Hebrew with nekudos), Alfa Slab One (titles), Patrick Hand (notebook handwriting). English size per grade: Book 1 15 pt down to 12 pt in Books 5-7.
- Pictures: finished files are in `art/pics/<order-id>.png` (or jpg/webp; `art/pictures/` also works). The cover is `ca-bN-cover`. Until a file is there, a labelled placeholder is drawn.
- `pictures.json`: per picture settings, such as a letter the designer sets in (pictures never contain letters).
- Picture 1 of a chapter is the opener (a two-page spread if its line says "spread"). A picture whose line starts "Last page" goes at the end of the story, or at the big-letter reveal if it carries that letter.
- Each chapter: opener, story, then a back page with Kivi's Keeper Notebook (meanings upside down), the audio QR space, and the Code Corner.
