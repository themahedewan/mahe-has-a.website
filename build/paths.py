"""Shared locations for the build scripts, so they run from anywhere.

    build/        these scripts, their inputs (ff.css, ys.css, thumbs/)
    build/out/    in-between files: the resume HTML and freshly printed PDFs
                  (not tracked in git; site.py copies the PDFs into the site)
    ../           the website itself (this repo's root), published by GitHub Pages

Importing this also switches into build/, so the scripts can open their
inputs by plain name (open('ff.css'), 'thumbs/...') wherever they're run from.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))   # .../repo/build
SITE = os.path.dirname(HERE)                        # .../repo (the website)
OUT_DIR = os.path.join(HERE, 'out')                 # resume HTML + PDFs before they're copied in

os.makedirs(OUT_DIR, exist_ok=True)
os.chdir(HERE)
