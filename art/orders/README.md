# Picture orders (lane 9)

How an order is made and sent (Builder-RZHT, 2026-12-03):

1. `python3 tools/layout/pictures_to_order.py --book N --chapters A-B --number NN` reads `books/book-N/PICTURES.md` and writes `ORDER-NN.json`. Each picture gets the id `ca-bN-chC-K` (K = the line's number in that chapter's Pictures list) and a `line` key, so `tools/layout/build.js` places it by itself when the file arrives in `art/pics/`. Lines already in an order are skipped. Hand-made orders (covers, cast references) are written as JSON directly.
2. Read every line of the JSON against the picture rules (boys and men only, modest, kosher food, no letters or words) and fix the wording there.
3. `python3 tools/layout/make_order.py art/orders/ORDER-NN.json` writes `ORDER-NN.md` with the full prompts (style + rules + cast lines from `art/STYLE.md`).
4. `python3 tools/layout/order_email.py OUTDIR NN ...` writes the plain-text prompts and 1600 px JPEG copies of the approved reference pictures. Email them (CONTACTS.md, image account). Never full-size PNGs: the email must stay under 10 MB.
5. Mark the order SENT in line 1 of its .md and on BOARD.md.
6. When pictures come back: check each against its prompt and the picture rules, then put it in `art/pics/<id>.png` and mark the row APPROVED (or REDO, with what to change).
