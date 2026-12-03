# mahe-has-a.website — build scripts

This folder lives inside the site repo, so every change to the scripts and
every rebuilt page is tracked in git together.

These scripts generate Mahe Dewan's resume PDFs and the website at
**mahe-has-a.website** (GitHub Pages, repo `themahedewan/mahe-has-a.website`).
The published pages are generated, so lasting changes go in these scripts,
not in the HTML.

## Full rebuild

```
sh build/rebuild.sh
```

which runs, in order:

```
python3 build.py      # full resume  -> out/Mahe_Dewan_Resume.html
python3 one.py        # 1-page resume -> out/Mahe_Dewan_Resume_Letter.html
python3 pdfs.py       # both HTML files -> out/Mahe_Dewan_CV.pdf (Legal, 2 pp) + out/Mahe_Dewan_Resume_Letter.pdf (Letter, 1 p)
python3 site.py       # the website: index.html, resume/index.html, img/<card>.webp, copies the PDFs in
python3 mahespace.py  # the about page: about/index.html
python3 mahe_id.py    # hidden page: bc-id/index.html
```

Then update the "Latest update" line at the top of the repo's main
`README.md`, review with `git diff`, commit, and push; GitHub Pages publishes within
a minute or two.

Needs Python 3 with Pillow and Playwright (`pip install pillow playwright`,
then `playwright install chromium`).

## What's where

| File | What it does |
|---|---|
| `build.py` | Full resume content and styles. Feeds the website's resume tab **and** the CV PDF, so they can't drift apart. |
| `one.py` | Condensed one-page resume. The website's summary paragraph is read from here, so keep its summary identical to `build.py`'s. |
| `pdfs.py` | Prints both resumes to PDF with headless Chromium (Playwright). |
| `site.py` | Builds the website: projects (`P`), dates for filter sorting (`DATES`), reviews, company card colors, plus all the site's CSS and JavaScript as commented sections. |
| `img2html.py` | Turns a still into a pure-HTML pixel mosaic, used for the hover "pixel pulse" on the project cards. |
| `mahe_id.py` | Hidden /bc-id page: "My Mahe ID", a parody phone ID card (mobile). |
| `paths.py` | Where things live: `build/`, `build/out/`, and the site root. Every script imports it. |
| `rebuild.sh` | Runs the whole chain in order. |
| `mahespace.py` | The about page (/about): a 2006-style "MaheSpace" profile with the draggable IM chat window. |
| `ff.css` | Schibsted Grotesk 400–700 as embedded `@font-face` CSS (@fontsource 5.3.0, SIL OFL). |
| `ys.css` | Young Serif (OFL) embedded for the PDFs, plus the rules that set the accent phrases in it. |
| `thumbs/` | Source stills for the project cards. |

Files the site uses but no script makes (logo, icons, `img/hand.svg`,
`fonts/`, `CNAME`, `.nojekyll`) live directly in the site repo.

## Common edits

- **Change a project's link:** edit its tuple in `P` in `site.py` (`'link'` = read, `'yt'` = watch in the pop-up player).
- **Add a project:** add a tuple to `P`, a still to `thumbs/`, and a month to `DATES`.
- **Resume wording:** `build.py` (full resume and CV) and `one.py` (one-page resume); rerun the whole chain.
- **Bring the reel tab back:** set `SHOW_REEL = True` in `site.py`.

## Paths

All paths are relative to this folder (see `paths.py`), so the scripts work
wherever the repo is cloned. In-between files go to `build/out/`, which git
ignores; the published PDFs are the copies in the site root.

The `build/` folder is published along with the site (the repo serves every
file), which is fine: it only holds what the site already shows.
