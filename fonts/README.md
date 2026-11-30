# fonts/

Young Serif, the accent serif for a few playful phrases on the site
("pretty cool guy", "and lots more!", "Hiring Me", and others).

- `young-serif-latin-400-normal.woff2`, `young-serif-latin-ext-400-normal.woff2`:
  the font (one regular weight), split by character set so browsers only
  download what a page uses
- `YoungSerif-OFL.txt`: its license (SIL Open Font License), which has to
  travel with the font files

From @fontsource/young-serif 5.3.0. The main font, Schibsted Grotesk, is
embedded directly in the pages instead (see `build/ff.css`), and the PDFs
embed their own copy of Young Serif (`build/ys.css`).
