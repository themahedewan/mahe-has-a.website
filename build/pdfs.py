"""Prints the two resume PDFs from the HTML that build.py and one.py write.

Why a headless browser: the resume is designed in HTML/CSS (same fonts and
styles as the website), so the most faithful way to get a PDF is to let
Chromium print it, exactly as "Print > Save as PDF" would.

  Mahe_Dewan_Resume.html         -> Mahe_Dewan_CV.pdf            (US Legal, 2 pages)
  Mahe_Dewan_Resume_Letter.html  -> Mahe_Dewan_Resume_Letter.pdf (US Letter, 1 page)

Both HTML files set their own @page size; prefer_css_page_size makes the
printer honor it instead of the format given here.

Run order for a full rebuild:  build.py -> one.py -> pdfs.py -> site.py
(site.py then copies these PDFs into the website folder.)
"""
from playwright.sync_api import sync_playwright
from paths import OUT_DIR

O = OUT_DIR + '/'   # build/out/: where build.py / one.py write their HTML, and where the PDFs go

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()

    # Full CV. The short wait lets the embedded fonts finish loading before printing.
    pg.goto('file://' + O + 'Mahe_Dewan_Resume.html'); pg.wait_for_timeout(400)
    # "Earlier experience" is a collapsed <details> on screen; the CV prints it open.
    pg.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
    pg.pdf(path=O + 'Mahe_Dewan_CV.pdf', format='Legal', prefer_css_page_size=True)

    # One-page resume
    pg.goto('file://' + O + 'Mahe_Dewan_Resume_Letter.html'); pg.wait_for_timeout(400)
    pg.pdf(path=O + 'Mahe_Dewan_Resume_Letter.pdf', format='Letter', prefer_css_page_size=True)

    b.close()
