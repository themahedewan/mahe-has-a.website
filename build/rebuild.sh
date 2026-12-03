#!/bin/sh
# Rebuild everything, in order: resumes -> PDFs -> website -> about page.
# Run from anywhere:  sh build/rebuild.sh   then review with git diff, commit, push.
set -e
cd "$(dirname "$0")"
python3 build.py      >/dev/null   # full resume HTML (feeds the CV and the resume tab)
python3 one.py                     # one-page resume HTML
python3 pdfs.py                    # both PDFs, via headless Chromium
python3 site.py       >/dev/null   # index.html, resume/index.html, card stills, PDFs copied in
python3 mahespace.py  >/dev/null   # the /about page (MaheSpace)
python3 mahe_id.py    >/dev/null   # hidden /bc-id page (My Mahe ID)
echo "Rebuilt. Next: git diff, then commit and push."
