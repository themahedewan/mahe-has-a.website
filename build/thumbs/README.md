# build/thumbs/

Source images for the project cards: full-size originals that
`build/site.py` turns into the optimized stills in `img/` and the hover
pixel mosaics.

Most were downloaded from the old Framer site and keep their Framer file
names; each card in `site.py` names its file in the `P` list. A file named
after the card instead (like `cbs-news-2026-midterm-elections.jpg`) is
referenced with a `local:` path. To add a card, drop its image here and point
the card's tuple at it.
