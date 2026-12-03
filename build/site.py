"""Builds the website, mahe-has-a.website (GitHub Pages, repo
themahedewan/mahe-has-a.website).

Writes into the repo root (one level up from build/):
  index.html          the site: "work" tab (hero, reviews ticker, project
                      cards) and "resume" tab, plus a hidden "reel" tab
  resume/index.html   the same page served at /resume/, so the resume has
                      its own shareable address
  img/<slug>.webp     one optimized still per project card
  Mahe_Dewan_Resume.pdf, Mahe_Dewan_CV.pdf   copied from build/out/

Full rebuild, in order:  build.py -> one.py -> pdfs.py -> site.py
then commit and push the repo. (The about page, /about, has its own
script, mahespace.py; the nav's "about" tab links to it.)

The output is meant to be readable by a person: markup is indented, CSS and
JavaScript are split into commented sections, and bulky generated data
(fonts, mosaic pixels) is parked in clearly labelled blocks at the end so it
doesn't bury the code. Files the site uses but this script doesn't make
(logo images, icons, fonts/, hand.svg, CNAME) live in the repo as-is.
"""
import re, glob, os, html as H
from paths import SITE, OUT_DIR   # also switches into build/ so inputs open by name
from img2html import mosaic, BASE_CSS

OUT = os.path.join(SITE, 'index.html')
e = H.escape

# ---------------------------------------------------------------- inputs ----
# The two PDFs are published as files next to the page, so the buttons can open
# them in a new tab (browsers won't open embedded data: PDFs that way).
# The one-page resume is renamed to Mahe_Dewan_Resume.pdf on the site.
import shutil
for src, dst in (('Mahe_Dewan_Resume_Letter.pdf', 'Mahe_Dewan_Resume.pdf'), ('Mahe_Dewan_CV.pdf', 'Mahe_Dewan_CV.pdf')):
    shutil.copyfile(os.path.join(OUT_DIR, src), os.path.join(SITE, dst))
# The hero's summary paragraph is the resume's, read from one.py so they always match
SUMMARY = re.search(r'<p class="summary">(.*?)</p>', open('one.py').read()).group(1)
# Schibsted Grotesk as embedded @font-face CSS (see build.py); goes in the GENERATED DATA block
FONTS = open('ff.css').read().strip()

# Resume tab content + styles come from the standalone resume build (build.py),
# reshaped slightly to live inside this page:
#   - its @font-face rules are dropped (this page embeds the fonts once),
#   - its print rules are cut (this page has its own, at the end of SITE_CSS),
#   - its <h1>/<header> become <p>/<div> (this page has one h1, in the hero),
#   - its little print script is dropped (the site script does the same job).
r = open(os.path.join(OUT_DIR, 'Mahe_Dewan_Resume.html'), encoding='utf-8').read()
rcss = r[r.find('<style>') + 7:r.find('</style>')]
rcss = re.sub(r'@font-face\{[^}]*\}\n?', '', rcss)
rcss = rcss[:rcss.find('@page')]                    # the site has its own print rules
rcss = rcss.replace('header.top', '.top')          # header becomes a div inside the tab
rmain = r[r.find('<main class="page">') + len('<main class="page">'):r.find('</main>')]
rmain = (rmain.replace('<h1 class="name">', '<p class="name">').replace('</span></h1>', '</span></p>', 1)
              .replace('<header class="top">', '<div class="top">', 1).replace('</header>', '</div>', 1))
rmain = re.sub(r'<script>.*?</script>', '', rmain, flags=re.S)

# Company card gradients: two colors each, plus the text color that stays
# readable on both (checked for contrast). The last value adds a soft dark
# scrim behind the text where neither white nor black works on both colors.
CO_COLORS = {
    'astucemedia': ('#262728', '#212f44', '#fff', False),
    'disguise':    ('#ff6df0', '#6bffdc', '#0b0b0b', False),
    'silver':      ('#ac2f3e', '#b792d6', '#fff', True),
    'lucid':       ('#3b85cd', '#9e917e', '#0b0b0b', False),
}
# Where each company card lands on the resume (the role's id from build.py)
JOB_ID = {'astucemedia': 'job-astucemedia', 'lucid': 'job-lucid', 'disguise': 'job-disguise', 'silver': 'job-silver-spoon'}   # resume anchors
SHOW_REEL = False  # the reel tab is hidden for now; set True to bring it back
# Filter group for each company (first word of the company name, lowercased)
GROUP = {'silver': 'silver', 'lucid': 'lucid', 'astucemedia': 'astucemedia', 'disguise': 'disguise'}
FOCUS = {'nikon-studio-extreme': (0.5, 0.0)}       # crop focus for stills (x, y), 0..1; default is center

# The reviews ticker: (quote, who said it). Shuffled on every visit.
REVIEWS = [
 ("Oh Mahe? Yeah, I love that guy!", "former employers, current friends"),
 ("He made a huge difference in this project, not just in the work, but also on site vibes", "2026 project manager"),
 ("I honestly didn't feel scared to ask him stupid questions and that empowered me", "2023 intern"),
 ("Mahe's who I need to talk to the client to explain why something DIDN'T work. I get to explain why it did", "2023 supervisor"),
 ("Dang, I'm gonna miss him", "2025 coworker"),
 ("Well of course, the unreal help was essential, but he has an artistic eye and that helped save a lot of headache", "2025 creative director"),
 ("Is he still wearing Hawaiian shirts on set?", "2022 gaffer"),
 ("Thankfully, he wasn't scared to run camera when needed and that helped us out in some tight spots", "2024 booth presenter"),
]

# Month each project aired or launched (YYYY-MM). Used to order a company's
# projects newest-first when its filter is selected. Several are estimates.
DATES = {
 'CBS News · 2026 Midterm Elections': '2026-11',
 'Nikon Studio Extreme': '2025-01',
 'Intuit Dome LA Clippers Scoreboard': '2024-08',
 'TUDN Copa América + Paris Olympics': '2024-07',
 'Portland Trail Blazers': '2023-10',
 'DAZN Virtual Set': '2023-04',
 'TUDN World Cup': '2022-12',
 'NBC Midterms': '2022-11',
 'Netflix · Iron Chef': '2022-06',
 'CBS · March Madness': '2022-03',
 'Alter Ego': '2021-09',
 'Oregon x Halo': '2021-10',
 "Zaxby's · XR": '2021-06',
 'Woodkid · Reactor': '2021-03',
 'CBS · Super Bowl LV': '2021-02',
 'Joji · 777': '2020-11',
 'Planters · Baby Nut': '2020-02',
}

# The work grid, in the order it shows under "all". One tuple per card:
#   (title, company, roles, media type, media id/url, image, badge)
#   roles       "·"-separated; shown as the small gray tag line
#   media type  'yt' / 'vimeo' -> "watch": plays in the lightbox (id = video id)
#               'link'         -> "read": opens the article in a new tab
#               'company'      -> a gradient summary card that jumps to that role
#                                 on the resume (the 5th field is its subtitle)
#   image       a file in thumbs/ (originally downloaded from the old Framer
#               site), or 'local:path' for any other file
#   badge       optional label in the card's top-left corner
P = [
 ('CBS News · 2026 Midterm Elections', 'Astucemedia', 'Unreal Engine and Pixotope virtual environments and AR graphics · election maps, race boards, seating charts, and data visualizations · Trackmen camera tracking · on-site installation and live production support', 'link', 'https://www.newscaststudio.com/2026/11/05/cbs-news-2026-election-coverage-roundup/', 'local:thumbs/cbs-news-2026-midterm-elections.jpg', ''),
 ('Astucemedia', 'Astucemedia', 'Unreal Engine and Pixotope virtual environments and AR graphics · election maps, race boards, and data visualizations · on-site installation, rehearsals, and live support in New York City', 'company', 'Virtual Production Lead (contract) · 2026–present', '', ''),
 ('Lucid', 'Lucid', 'Pipeline standards for multi-layered Unreal scenes over SMPTE 2110 · CI/CD with Python tools triggered by Perforce · Claude agents for IT automation and Blueprint documentation · artist training', 'company', 'Pipeline Technical Director (contract) · 2025–2026', '', ''),
 ('Nikon Studio Extreme', 'disguise', 'CES 2025 activation · robot-controlled tracked camera · Unreal environment with AR weather graphics · DMX fans · binaural audio', 'yt', 'CjhQe-LAKFY', 'pniE5ZbvBZNvcRuaJk3Pp5c8KA.jpg', ''),
 ('Intuit Dome LA Clippers Scoreboard', 'disguise', 'Data-driven, operator-run real-time scoreboard · multiple API and data streams · Unreal across 26 machines on two simultaneous 40k+ canvases', 'yt', 'yzO8jngs4qo', 'yZBNpWnreYi3zVuJgucTRDTA.jpg', ''),
 ('TUDN Copa América + Paris Olympics', 'disguise', 'Full virtual studio · three scanned and modeled stadiums · two twin-city locations in Paris', 'link', 'https://www.disguise.one/en/insights/news/disguise-powered-tudns-groundbreaking-virtual-coverage-copa-america-and-paris', 'AM0xJeKa2BsA6jmXw2WkKRP6Rt4.png', ''),
 ('Portland Trail Blazers', 'disguise', 'Real-time custom stats API into Unreal · tracking and AR · full graphics package', 'link', 'https://www.disguise.one/en/insights/news/trail-blazers-become-first-nba-team-broadcast-augmented-reality-graphics-handheld', 'V7X1tMOMSqlAW9qUnwJzE5hFp8.webp', ''),
 ('NBC Midterms', 'disguise', 'vizRT translation · Unreal look dev · onsite development and design · responsive graphics system', 'link', 'https://www.disguise.one/en/insights/news/disguise-creates-ar-version-of-washington-dc-for-msnbc-s-us-midterm-election-broadcast/', 'a60jOKcfc9t9lo7OQUwiPf1ufg.jpg', 'News Emmy · named recipient'),
 ('TUDN World Cup', 'disguise', 'MetaHuman development · data-to-Sequencer pipeline · render pipeline', 'link', 'https://www.disguise.one/en/insights/whitepaper/using-metahumans-large-scale-sports-production', 'A7gOIdM2lqyNkUCc11cTvy7e4A.jpg', ''),
 ('DAZN Virtual Set', 'disguise', 'Unreal look dev · optimization · remote control development · graphics design · proprietary tech liaison', 'link', 'https://www.broadcastnow.co.uk/tech-innovation/nab-2023-disguise-moves-into-live-sport-graphics-with-dazn-and-motogp/5181204.article', 'szQPomZ6XvHYAPbm5lt3459MiMg.jpg', ''),
 ('disguise', 'disguise', 'Led six artists alongside developers on real-time virtual studios, virtual production sets, and broadcast graphics · News Emmy for NBC Midterms · Unreal automation with REST, WebSockets, OSC, and SQL · generative AI R&D', 'company', 'Lead Unreal Technical Artist · 2022–2025', '', ''),
 ('Netflix · Iron Chef', 'Silver Spoon', 'Pixotope, nDisplay, and Unreal development · on-set AR and XR operator · DMX liaison', 'link', 'https://www.sportsvideo.org/2022/06/13/silver-spoon-elevates-netflixs-iron-chef-revival-with-groundbreaking-technology/', 'qMgLmcnyed3I1j6hzZBoF6Ez3g4.jpg', ''),
 ('Alter Ego', 'Silver Spoon', 'Pixotope development · animation and mocap editing · face mocap tech · on-set fixer', 'link', 'https://www.pixotope.com/case-studies/alter-ego', 'XP9Nij5KwkkFtiuhB6XfR6CA.jpg', ''),
 ('CBS · March Madness', 'Silver Spoon', 'Mocap TD · Unreal and Pixotope development · tracking setup · operator', 'link', 'https://brobible.com/sports/article/charles-barkley-viral-griddy-march-madness/', 'jr8beCTxCNk8Y7x8VActWHFXW4.jpg', 'Emmy-winning broadcast'),
 ('CBS · Super Bowl LV', 'Silver Spoon', 'Niagara FX · graphics development and design · Pixotope development · game-day operator', 'yt', 'QHL0nHV23Fk', '7LZwcv0ntPqgcKZRSORQgywlME.jpg', 'Emmy-winning broadcast'),
 ('Oregon x Halo', 'Silver Spoon', 'Unreal automation · Pixotope development · FX and particle design · camera tracking supervisor', 'link', 'https://www.learfield.com/2021/12/oregon-brought-out-the-halo-infinite-augmented-reality-at-their-football-game/', 'VoCuuLBxzYDYf2NEI0lvgblUPiA.png', ''),
 ("Zaxby's · XR", 'Silver Spoon', 'DMX-to-Unreal lead · lighting and look dev · XR support', 'link', 'https://www.adweek.com/brand-marketing/this-zaxbys-spot-shows-just-how-much-extended-reality-is-changing-the-commercial-game/', 'A9cWSSLyBLb2GK5KJ0QJOdc9MQ.png', ''),
 ('Joji · 777', 'Silver Spoon', 'Mocap TD · live previs supervisor', 'link', 'https://pompandclout.com/process/joji-777-case-study/', 'PfuN2hRD91dI0IxAGInCFF6hI.png', ''),
 ('Woodkid · Reactor', 'Silver Spoon', 'Mocap TD · live previs supervisor', 'yt', 'q1RnoheRuDg', 'xWZNvhXpWrIdGtbgN9wOocSruAo.png', ''),
 ('Planters · Baby Nut', 'Silver Spoon', 'Lead developer and designer · automated talent controls · event operator', 'yt', '46-jqUQnhr8', '9bONZRfmnDiPlJteagDsUvejFs.png', ''),
 ('Silver Spoon', 'Silver Spoon', 'Grew from specialist to client-facing senior/lead · AR and virtual production for film, episodic, broadcast, and live events · mocap TD on Vicon Shogun · Stype and NCam tracking, DMX, and LED walls · mentored five interns, three hired full-time', 'company', 'Virtual Production Technical Director · 2019–2022', '', ''),
]

# ---------------------------------------------------------------- helpers ---
def fmt_css(src, ind='  ', base=0):
    """Expand compact CSS into one declaration per line, keeping /* comments */.

    The CSS in this script is written one rule per line to keep it scannable
    here; the published page gets it expanded and indented so it reads like
    hand-written CSS. Long selector lists are split one per line.
    """
    out, depth, buf, i = [], base, '', 0
    pad = lambda d: ind * d
    def split_sel(s):
        s = ' '.join(s.split())
        if len(s) < 72: return [s]
        parts, cur, lvl = [], '', 0
        for ch in s:
            lvl += ch in '([' ; lvl -= ch in ')]'
            if ch == ',' and lvl == 0: parts.append(cur.strip() + ','); cur = ''
            else: cur += ch
        return parts + [cur.strip()]
    decl = lambda d: re.sub(r'^([-\w]+)\s*:\s*', r'\1: ', ' '.join(d.split()))
    while i < len(src):
        if src.startswith('/*', i):
            j = src.index('*/', i) + 2
            if depth == base and out and out[-1] != '': out.append('')
            out.append(pad(depth) + src[i:j].strip()); i = j; buf = ''; continue
        ch = src[i]
        if ch == '{':
            sel = split_sel(buf)
            for s in sel[:-1]: out.append(pad(depth) + s)
            out.append(pad(depth) + sel[-1] + ' {'); depth += 1; buf = ''
        elif ch == ';':
            if buf.strip(): out.append(pad(depth) + decl(buf) + ';')
            buf = ''
        elif ch == '}':
            if buf.strip(): out.append(pad(depth) + decl(buf) + ';')
            depth -= 1; out.append(pad(depth) + '}'); buf = ''
        else:
            buf += ch
        i += 1
    return '\n'.join(out)

def indent(block, n):
    """Indent every non-blank line of block by n spaces (to nest it in the page)."""
    p = ' ' * n
    return '\n'.join((p + l if l.strip() else '') for l in block.strip('\n').split('\n'))

# 'Netflix · Iron Chef' -> 'netflix-iron-chef' (file names, ids)
def slugify(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

MOSAIC_CSS = []       # one palette rule-set per mosaic layer
FX_TEMPLATES = []     # one <template> per card holding its two mosaic layers

SITE_DIR = SITE   # the repo root, i.e. the published website

def save_still(path, slug):
    """Save a card's still as img/<slug>.webp, at most 1024px, small enough to load fast."""
    from PIL import Image
    os.makedirs(f'{SITE_DIR}/img', exist_ok=True)
    im = Image.open(path).convert('RGB')
    im.thumbnail((1024, 1024), Image.LANCZOS)
    im.save(f'{SITE_DIR}/img/{slug}.webp', 'WEBP', quality=82, method=6)

# ---------------------------------------------------------------- cards -----
def card(p):
    """HTML for one card in the work grid (see P above for the fields).

    Every card carries data-group (for the company filters); project cards
    also carry data-date (to sort newest first when filtered) and, when a
    local still exists, data-fx pointing at their pixel-pulse <template>.
    """
    t, co, roles, mt, mid, img, badge = p
    date = DATES.get(t, '')
    grp = GROUP.get(co.split(' ')[0].lower(), 'disguise')
    tags = ' · '.join(e(x.strip()) for x in roles.split('·'))
    slug = slugify(t)

    if mt == 'company':
        return f'''<!-- {e(t)}: company summary card -->
<article class="card co-card" data-group="{grp}" data-company>
  <a class="card-media" href="/resume/#{JOB_ID[grp]}" data-go="resume" data-job="{JOB_ID[grp]}" aria-label="{e(t)} on the resume">
    <span class="co-panel{' shade' if CO_COLORS[grp][3] else ''}" aria-hidden="true" style="--c1:{CO_COLORS[grp][0]};--c2:{CO_COLORS[grp][1]};--fg:{CO_COLORS[grp][2]}">
      <span class="co-name">{e(t)}</span>
      <span class="co-role">{e(mid)}</span>
    </span>
    <span class="cta">resume <img class="hand" src="img/hand.svg" alt="" width="17" height="22"></span>
  </a>
  <div class="card-body">
    <h3>{e(t)}</h3>
    <p class="card-co">{e(mid)}</p>
    <p class="tags">{tags}</p>
  </div>
</article>'''

    # Opening tag with one attribute per line, so long URLs stay readable
    if mt == 'link':
        tag, attrs = 'a', [f'href="{e(mid)}"', 'target="_blank" rel="noopener"', f'aria-label="Read about {e(t)} (opens in a new tab)"']
        close_, cta = '</a>', 'read <img class="hand" src="img/hand.svg" alt="" width="17" height="22">'
    else:
        tag, attrs = 'button', ['type="button"', f'data-type="{mt}" data-id="{e(mid)}"', f'data-title="{e(t)}"', f'aria-label="Play {e(t)}"']
        close_, cta = '</button>', 'watch <img class="hand" src="img/hand.svg" alt="" width="17" height="22">'

    fx, fy = FOCUS.get(slug, (0.5, 0.5))
    pos = '' if (fx, fy) == (0.5, 0.5) else f' style="object-position:{fx*100:g}% {fy*100:g}%"'
    # Stills are saved as optimized files next to the page (img/), so the site
    # doesn't depend on Framer or any other host for its images.
    srcfile = img[6:] if img.startswith('local:') else os.path.join('thumbs', img)
    src_attr = f'src="img/{slug}.webp" width="1024" height="640"'
    save_still(srcfile, slug)
    still = f'<img {src_attr} alt="" loading="lazy" decoding="async"{pos} onerror="this.remove()">'

    # Pixel-pulse layers: built from the local copy of the still, stored in a
    # <template> at the end of the page and only cloned into the card when it's
    # first animated. Fine = 64 cells across / 48 colors, coarse = 24 / 32.
    local = [f for f in glob.glob('thumbs/*')
             if os.path.basename(f) == img or os.path.splitext(os.path.basename(f))[0] == slug]
    fx_attr = ''
    if local:
        layers = []
        for lvl, cols, ncol in (('f', 64, 48), ('c', 24, 32)):
            mcss, mhtml = mosaic(local[0], f'x{lvl}-{slug}', cols=cols, colors=ncol, focus=(fx, fy))
            MOSAIC_CSS.append(mcss)
            layers.append(mhtml.replace('<div class="mosaic"', f'<span class="mosaic fx-{lvl}" aria-hidden="true"')
                               .replace(' role="img"', '').replace('</div>', '</span>'))
        FX_TEMPLATES.append(f'<template id="fx-{slug}">{"".join(layers)}</template>')
        fx_attr = f' data-fx="{slug}"'

    badge_html = f'\n    <span class="badge">{e(badge)}</span>' if badge else ''
    return f'''<!-- {e(t)} -->
<article class="card" data-group="{grp}" data-date="{date}">
  <{tag} class="card-media"
     {(chr(10) + '     ').join(attrs + ([fx_attr.strip()] if fx_attr else []))}>
    {still}
    <span class="poster" aria-hidden="true">{e(co)}</span>
    <span class="cta">{cta}</span>{badge_html}
  {close_}
  <div class="card-body">
    <h3>{e(t)}</h3>
    <p class="card-co">@ {e(co)}</p>
    <p class="tags">{tags}</p>
  </div>
</article>'''

cards = '\n\n'.join(card(p) for p in P)

# Every quote ends with punctuation: add a period unless it already ends in . ! or ?
# Straight apostrophes become curly ones (’) in the published list.
REVIEWS = [(q if q[-1] in '.!?' else q + '.', c) for q, c in REVIEWS]
reviews = '\n'.join(
    f'<li><q>{e(q.replace(chr(39), "’"), quote=False)}</q><cite>— {e(c)}</cite></li>' for q, c in REVIEWS)


# ---------------------------------------------------------------- CSS -------
SITE_CSS = r'''
/* ==========================================================================
   SITE STYLES
   Buttons, tabs, and labels use rounded rectangles (8px corners; 6px for the
   small labels on cards) rather than pills.
   Colors, type, and base element styles (--ink, --mute, --line, ...) are
   defined in the RESUME STYLES block above, so both tabs share one palette.
   ========================================================================== */

/* ---- Scroll background (work tab) --------------------------------------- */
/* An animated gradient (after Manuel Pinto's "Pure CSS Gradient Background
   Animation", slowed to a 25s loop) that fades in slowly behind the content
   once the header and summary have scrolled out of view on the work tab.
   Two masks are combined (intersected): one feathers it out toward the top
   of the screen so the color rises from the bottom, the other feathers the
   left and right edges a little beyond the card column (reaching out an extra
   35% of the screen width on each side) so the color sits mostly behind the
   cards. On phones (single column) there's no side feather,
   only the top one. Scrolling back up to the summary fades it all away.
   Browsers with WebGL get the shader version (see "Background shader" in the
   script), where noise makes both feathered edges billow. Without WebGL, this
   CSS version is used: the gradient is painted once on a 4x-size layer that
   slides with transform (cheap for the GPU), only while it's showing. */
.bg-fx{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none;opacity:0;transition:opacity .9s ease;--fade-top:linear-gradient(to bottom,transparent 15%,rgba(0,0,0,.35) 50%,#000 90%);--fade-sides:linear-gradient(to right,transparent max(0px,calc(15% - 760px)),#000 max(3%,calc(15% - 540px)),#000 min(97%,calc(85% + 540px)),transparent min(100%,calc(85% + 760px)));-webkit-mask-image:var(--fade-top),var(--fade-sides);-webkit-mask-composite:source-in;mask-image:var(--fade-top),var(--fade-sides);mask-composite:intersect}
.bg-fx.on{opacity:1;transition:opacity 2.4s ease}
.bg-fx-inner{position:absolute;top:0;left:0;width:400%;height:400%;background:linear-gradient(-45deg,#ee7752,#e73c7e,#23a6d5,#23d5ab);will-change:transform;animation:bg-drift 25s ease infinite paused}
.bg-fx.on .bg-fx-inner{animation-play-state:running}
/* When the WebGL shader is running (.gl), it draws the gradient and both
   feathers itself, so the CSS gradient layer and mask are switched off. */
.bg-fx.gl{-webkit-mask-image:none;mask-image:none}
.bg-fx.gl .bg-fx-inner{display:none}
.bg-gl{position:absolute;inset:0;width:100%;height:100%;display:block}
@keyframes bg-drift{0%{transform:translate(0,-37.5%)}50%{transform:translate(-75%,-37.5%)}100%{transform:translate(0,-37.5%)}}
body.bg-on .site-foot,body.bg-on .site-foot a{color:var(--ink)}
body.bg-on .more-work p{color:var(--ink)}
body.bg-on .card-co{color:rgba(0,0,0,.6)}
body.bg-on .tags{color:#222}
.card-co,.tags,.site-foot,.site-foot a,.more-work p{transition:color .9s ease}

/* ---- Accent serif ------------------------------------------------------ */
/* Young Serif (SIL Open Font License, served from /fonts/ next to the page)
   sets a few playful phrases apart from the Schibsted Grotesk text. It has a
   single regular weight, so it's never bolded. */
@font-face{font-family:"Young Serif";font-style:normal;font-weight:400;font-display:swap;src:url(fonts/young-serif-latin-ext-400-normal.woff2) format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Young Serif";font-style:normal;font-weight:400;font-display:swap;src:url(fonts/young-serif-latin-400-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
.serif,.rotor .w.serif,#resume .contact .loc,#resume .role .lt,#resume .foot p{font-family:"Young Serif",Georgia,serif;font-weight:400;letter-spacing:0}

/* ---- Navigation + tabs ------------------------------------------------- */
/* Sticky, translucent bar: logo + name on the left, tabs on the right. The
   tab buttons swap which <section> is shown; the active tab is bold and underlined. */
.site-nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.site-nav .in{max-width:1180px;margin:0 auto;padding:20px 32px;display:flex;align-items:center;gap:20px;transition:padding .35s ease}
.site-nav .mark{font-weight:600;font-size:21px;transition:font-size .35s ease,gap .35s ease;text-decoration:none;margin-right:auto;letter-spacing:-.01em;display:inline-flex;align-items:center;gap:10px}
.logo{display:block;flex:none}
/* The name beside the logo stays hidden while the page's own big name is on
   screen, and fades in once that has scrolled up under the nav (script adds
   .show-name). The reel tab has no big name, so only the logo shows there. */
.mark-name{opacity:0;transform:translateY(4px);transition:opacity .35s ease,transform .35s ease}
.site-nav.show-name .mark-name{opacity:1;transform:none}
/* On the work tab the hero already shows the big color logo, so the nav logo
   also stays hidden until the hero scrolls away, then fades in with the name.
   Other tabs keep the nav logo visible. */
.site-nav .logo-swap{transition:opacity .35s ease,transform .35s ease}
body[data-tab="work"] .site-nav:not(.show-name) .logo-swap{opacity:0;transform:translateY(4px)}
.mark-name{white-space:nowrap}
/* Logo swap: the color and grayscale logos are stacked in .logo-swap.
   Opening the resume tab cross-fades to the grayscale one; leaving it
   cross-fades back. Both load up front so the first fade is never blank. */
.logo-swap{position:relative;display:block;flex:none}
.logo-swap .logo{width:100%;height:100%;transition:opacity .45s ease}
.logo-swap .logo-mono{position:absolute;inset:0;opacity:0}
body[data-tab="resume"] .logo-swap .logo-color{opacity:0}
body[data-tab="resume"] .logo-swap .logo-mono{opacity:1}
.site-nav .logo-swap{width:44px;height:44px;margin:-4px 0}
.site-nav .logo-swap,.site-nav .tab{transition:opacity .35s ease,transform .35s ease,width .35s ease,height .35s ease,font-size .35s ease,padding .35s ease}
.tabs{display:flex;gap:4px}
.tabs .tablist{display:contents}   /* the tab buttons sit in the same row as the about link */
a.tab{text-decoration:none}
a.tab:hover{color:var(--ink)}
.tab{appearance:none;border:0;background:none;font:inherit;font-size:19px;font-weight:400;color:var(--mute);padding:8px 15px;border-radius:8px;cursor:pointer}
.tab:hover{color:var(--ink)}
/* Active tab: bold and underlined, in full black. A hidden bold copy of each
   label (::after, from data-label) reserves the bold width, so switching tabs
   doesn't nudge the others sideways. */
.tab{display:inline-flex;flex-direction:column;align-items:center}
.tab::after{content:attr(data-label);height:0;overflow:hidden;visibility:hidden;font-weight:700;pointer-events:none}
.tab[aria-selected="true"]{color:var(--ink);font-weight:700;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
/* Keyboard focus: a blue outline on everything clickable (mouse clicks don't show it) */
.tab:focus-visible,.card-media:focus-visible,.filters button:focus-visible,.btn:focus-visible,.lb-close:focus-visible,.ticker-tag:focus-visible{outline:2px solid var(--link);outline-offset:3px}
/* The bar starts a size up at the top of the page and settles to its
   compact size once you scroll away (script toggles .compact). */
.site-nav.compact .in{padding-top:12px;padding-bottom:12px}
.site-nav.compact .mark{font-size:17px}
.site-nav.compact .logo-swap{width:34px;height:34px}
.site-nav.compact .tab{font-size:16px;padding:6px 12px}
/* Anything marked hidden stays hidden, whatever its display style */
[hidden]{display:none!important}

/* ---- Tab cross-fade ------------------------------------------------------ */
/* With View Transitions, the page content blends from the old tab to the new
   one; the nav is its own group so it doesn't fade. .tab-fade-in is the
   fallback for browsers without View Transitions. */
.site-nav{view-transition-name:site-nav}
::view-transition-old(root),::view-transition-new(root){animation-duration:.4s;animation-timing-function:ease}
::view-transition-group(site-nav){animation:none}
.tab-fade-in{animation:tab-fade-in .4s ease both}
@keyframes tab-fade-in{from{opacity:0}}

/* ---- Work tab: hero ---------------------------------------------------- */
/* Name + rotating role on the left, summary on the right; stacks on small screens.
   The name scales with the window (clamp) between 56px and 124px. */
.work{max-width:1180px;margin:0 auto;padding:48px 32px 72px}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:end}
.hero h1{margin:0;font-weight:600;font-size:clamp(56px,9vw,124px);line-height:.88;letter-spacing:-.02em}
.hero h1 .last{display:block;font-size:.81em}
/* First name: alternates between the color logo and the word "mahe" on every
   other change of the rotating title below, with the same fade-and-drop. The slot
   keeps the logo's height either way, so nothing below it moves; the text
   sits at the bottom, just above "dewan". Screen readers hear "mahe dewan"
   once (from .sr-only); the alternating slot is hidden from them. */
.name-swap{position:relative;display:block;height:2.42em;margin:0 0 .04em -.1em}
.name-swap>*{position:absolute;left:0;bottom:0;transition:opacity .35s,transform .35s}
.hero-logo{display:block;width:auto;height:100%}
.name-text{left:.1em;font-size:.81em;line-height:.88;bottom:.02em}
.name-swap.out>*{opacity:0;transform:translateY(6px)}
.name-swap[data-show="logo"] .name-text,.name-swap[data-show="text"] .hero-logo{visibility:hidden;opacity:0}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* Rotating title under the name; .out is the fade-and-drop between titles */
.rotor{margin:18px 0 0;font-size:clamp(20px,2.4vw,28px);font-weight:400;line-height:1.2;min-height:1.2em}
.rotor .w{display:inline-block;transition:opacity .35s,transform .35s}
.rotor .w.out{opacity:0;transform:translateY(6px)}
.hero .about{margin:0;max-width:34em;font-size:17px;line-height:1.8;color:#333;justify-self:end}

/* ---- Reel -------------------------------------------------------------- */
/* Hidden for now (SHOW_REEL in site.py). Reel tab: a regular YouTube player (visitors press play, with sound,
   controls, and fullscreen), centered on a dark stage that fills the area
   below the nav. The player is as large as fits without cropping: limited by
   the width on narrow screens and by the height on wide ones. --nav-h is
   measured by script. */
.reel-tab{--pad:clamp(16px,3vw,40px);display:flex;align-items:center;justify-content:center;box-sizing:border-box;height:calc(100svh - var(--nav-h,60px));padding:var(--pad);background:#000}
/* Opening /resume/ directly: hide the work tab before it renders (set in <head>) */
html[data-tab0] #work{display:none}
.reel-poster{all:unset;box-sizing:border-box;position:relative;display:block;cursor:pointer;border-radius:6px;overflow:hidden;background:#111;aspect-ratio:16/9;width:min(100%,calc((100svh - var(--nav-h,60px) - 2 * var(--pad)) * 16 / 9))}
.reel-poster img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.92;transition:opacity .3s,transform .5s cubic-bezier(.2,.7,.2,1)}
.reel-poster:hover img{opacity:1;transform:scale(1.02)}
.reel-play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:inline-flex;align-items:center;gap:10px;background:#fff;color:#000;font-size:16px;font-weight:600;padding:12px 22px 12px 18px;border-radius:8px;box-shadow:0 8px 30px rgba(0,0,0,.35);transition:transform .2s}
.reel-play::before{content:"";width:0;height:0;border-style:solid;border-width:8px 0 8px 13px;border-color:transparent transparent transparent #000}
.reel-poster:hover .reel-play{transform:translate(-50%,-50%) scale(1.05)}
.reel-poster:focus-visible{outline:2px solid var(--link);outline-offset:4px}
.reel-tab iframe{display:block;border:0;border-radius:6px;aspect-ratio:16/9;height:auto;width:min(100%,calc((100svh - var(--nav-h,60px) - 2 * var(--pad)) * 16 / 9))}
body[data-tab="reel"] .site-foot{display:none}


/* ---- Reviews ticker ---------------------------------------------------- */
/* The track holds two identical lists side by side. Script slides the track
   left and wraps after one list's width, so the loop is seamless. The mask on
   .ticker-win fades text out at both ends. */
/* Bar: black "reviews" button on the left, scrolling quotes beside it */
.ticker{display:flex;align-items:center;gap:18px;margin:64px 0 0;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.ticker-tag{flex:none;appearance:none;border:0;cursor:pointer;font:inherit;background:var(--ink);color:var(--bg);font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;padding:5px 10px;border-radius:3px;display:inline-flex;gap:8px;align-items:center}
.ticker-tag .chev{display:inline-block;font-weight:400;transition:transform .25s}
.ticker-win{flex:1;min-width:0;overflow:hidden;touch-action:pan-y;-webkit-mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)}
.ticker-track{display:flex;width:max-content;will-change:transform}
.ticker-set{display:flex;list-style:none;margin:0;padding:0}
.ticker-set li{display:flex;align-items:baseline;gap:12px;white-space:nowrap;padding-right:56px}
/* A small star between quotes */
.ticker-set li::after{content:"✦";font-size:13px;color:var(--mute);margin-left:44px}
.ticker q{quotes:"“" "”";font-size:clamp(20px,2.3vw,28px);font-weight:500;letter-spacing:-.01em}
.ticker cite{font-style:normal;font-size:13px;color:var(--mute)}

/* Expanded state: clicking "reviews" turns the ticker into a static list.
   The duplicate (aria-hidden) copy is hidden and items fade in one by one. */
.ticker.open{flex-wrap:wrap;align-items:flex-start;row-gap:22px}
.ticker.open .ticker-tag .chev{transform:rotate(45deg)}
.ticker.open .ticker-win{flex-basis:100%;-webkit-mask-image:none;mask-image:none}
.ticker.open .ticker-track{width:auto;transform:none!important}
.ticker.open .ticker-set[aria-hidden]{display:none}
.ticker.open .ticker-set{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 48px;width:100%}
.ticker.open .ticker-set li{flex-direction:column;gap:6px;white-space:normal;padding:0;animation:review-in .4s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i,0) * 45ms)}
.ticker.open .ticker-set li::after{content:none}
.ticker.open q{font-size:clamp(19px,2vw,24px);line-height:1.25}
@keyframes review-in{from{opacity:0;transform:translateY(8px)}}
/* Expand/collapse animation (driven by script): contents fade out, the box's
   height glides to its new size, then the new contents fade in. */
.ticker-win,.ticker .mplus-box{transition:opacity .18s ease}
.ticker.fading .ticker-win,.ticker.fading .mplus-box{opacity:0}
.ticker.resizing{transition:height .5s cubic-bezier(.2,.7,.2,1)}
.ticker:not(.open).resizing .ticker-win{animation:tab-fade-in .4s ease .1s both}

/* ---- Mahee (reviews paywall joke) -------------------------------------- */
/* A streaming-service style upsell at the end of the expanded reviews, and the
   pop-up its Subscribe button opens. The second "e" in "Mahee" uses the
   background gradient colors. */
.mplus b{font-weight:700;background:linear-gradient(90deg,#ee7752,#e73c7e,#23a6d5,#23d5ab);-webkit-background-clip:text;background-clip:text;color:transparent}
/* The banner only appears once the reviews are expanded */
.mplus-box{display:none}
.ticker.open .mplus-box{display:flex;flex-basis:100%;align-items:center;justify-content:space-between;gap:16px 24px;flex-wrap:wrap;padding:20px 22px;margin-top:6px;background:#0b0b0b;color:#fff;border-radius:8px;animation:review-in .4s cubic-bezier(.2,.7,.2,1) .35s both}
.mplus-box p{margin:0;font-size:clamp(16px,1.8vw,19px);font-weight:500}
.mplus-box .mplus{font-weight:700}
.mplus-btn{appearance:none;border:0;cursor:pointer;font:inherit;font-size:15px;font-weight:600;background:#fff;color:#000;padding:9px 18px;border-radius:8px}
.mplus-btn:hover{opacity:.88}
/* The pop-up itself */
dialog.mplus-dialog{border:0;border-radius:14px;padding:44px 40px 36px;max-width:min(520px,92vw);text-align:center;color:var(--ink);background:var(--bg);box-shadow:0 30px 80px rgba(0,0,0,.35)}
dialog.mplus-dialog[open]{animation:mplus-in .35s cubic-bezier(.2,.7,.2,1)}
dialog.mplus-dialog::backdrop{background:rgba(0,0,0,.6);backdrop-filter:blur(3px)}
@keyframes mplus-in{from{opacity:0;transform:translateY(10px) scale(.97)}}
.mplus-kicker{margin:0 0 6px;font-size:15px;font-weight:700;letter-spacing:.02em}
.mplus-dialog h2{margin:0;font-weight:600;font-size:clamp(28px,5vw,40px);line-height:1.05;letter-spacing:-.01em;text-wrap:balance}
.mplus-sub{margin:14px auto 0;max-width:24em;color:#555;font-size:15px}
.mplus-actions{display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:wrap;margin-top:22px}
.mplus-actions .btn{margin-top:0}
.mplus-alt{font-size:15px}
.mplus-x{position:absolute;top:10px;right:12px;appearance:none;border:0;background:none;font:inherit;font-size:26px;line-height:1;color:#888;cursor:pointer;padding:4px 8px}
.mplus-x:hover{color:var(--ink)}
.mplus-btn:focus-visible,.mplus-x:focus-visible,.mplus-alt:focus-visible{outline:2px solid var(--link);outline-offset:3px}

/* ---- Work grid + filters ----------------------------------------------- */
/* "work" heading with the company filter buttons beside it, then a three-column
   grid of cards (two columns on tablets, one on phones; see Responsive). */
.proj-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin:72px 0 22px;flex-wrap:wrap}
.proj-head h2{margin:0;font-weight:600;font-size:clamp(30px,4.5vw,44px);line-height:1}
.filters{display:flex;gap:6px;flex-wrap:wrap}
.filters button{appearance:none;font:inherit;font-size:14px;border:1px solid var(--line);background:none;color:var(--ink);padding:5px 12px;border-radius:8px;cursor:pointer}
.filters button[aria-pressed="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px 24px}

/* ---- Cards ------------------------------------------------------------- */
/* .card-media is the clickable 16:10 frame. Layers, bottom to top:
   striped .poster (placeholder if the still fails) -> <img> still ->
   mosaic layers (pixel pulse) -> badge / call-to-action pill.
   content-visibility skips rendering cards that are far off screen. */
.card{content-visibility:auto;contain-intrinsic-block-size:auto 380px}
.card-media{all:unset;box-sizing:border-box;position:relative;display:block;width:100%;aspect-ratio:16/10;background:#f2f2f2;border-radius:6px;overflow:hidden;cursor:pointer}
.card-media img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.card-media .poster{position:absolute;inset:0;display:flex;align-items:flex-end;padding:14px;font-size:13px;color:#aaa;background:repeating-linear-gradient(135deg,#f3f3f3 0 14px,#ededed 14px 28px)}
.card-media .cta{position:absolute;right:10px;bottom:10px;z-index:2;background:var(--bg);color:var(--ink);font-size:13px;font-weight:500;padding:4px 10px;border-radius:6px;opacity:0;transform:translateY(4px);transition:opacity .2s,transform .2s}
.card-media .badge{position:absolute;left:10px;top:10px;z-index:2;background:var(--ink);color:var(--bg);font-size:12px;font-weight:500;padding:3px 9px;border-radius:6px}
.card-media:hover .cta,.card-media:focus-visible .cta{opacity:1;transform:none}
/* The pixel pointing hand (img/hand.svg) after "read", "watch", and "resume".
   It's an <img> inside the card, so it first undoes the card-photo rules above
   (absolute, full-size, zoom on hover), then sits inline after the word.
   image-rendering:pixelated keeps its pixel edges crisp at any size.
   While the card is hovered (or focused from the keyboard) it jiggles. */
.card-media .cta .hand{position:static;inset:auto;object-fit:fill;opacity:1;transform:none;display:inline-block;width:auto;height:1.35em;margin:-.3em 0 -.25em 3px;vertical-align:-.05em;transform-origin:40% 80%;image-rendering:pixelated}
.card:hover .cta .hand,.card-media:focus-visible .cta .hand{animation:jiggle .9s ease-in-out infinite}
@keyframes jiggle{0%,100%{transform:translateX(0) rotate(0)}20%{transform:translateX(2px) rotate(-8deg)}40%{transform:translateX(-1px) rotate(6deg)}60%{transform:translateX(2px) rotate(-4deg)}80%{transform:translateX(0) rotate(2deg)}}
.card .card-media:hover .cta .hand{transform:none;z-index:auto}
@media (prefers-reduced-motion:reduce){.card:hover .cta .hand{animation:none}}
/* Text under the frame: title, company, and the gray tag line */
.card-body h3{margin:12px 0 0;font-weight:600;font-size:18px;line-height:1.2}
.card-co{margin:2px 0 0;color:var(--mute);font-size:14px}
.tags{margin:8px 0 0;font-size:13px;line-height:1.5;color:#555}

/* ---- Pixel pulse ------------------------------------------------------- */
/* Each card's two mosaic layers (fine 64x40, coarse 24x15) are plain HTML grids
   cloned from a <template>. Script animates only their opacity; .on adds the
   slight zoom that eases in on hover and back out on leave. */
.card-media .mosaic{z-index:1;opacity:0;transition:transform .5s cubic-bezier(.2,.7,.2,1);will-change:opacity}
.card-media.on img,.card-media.on .mosaic,.card-media.on .co-panel{transform:scale(1.035)}

/* ---- Company summary cards --------------------------------------------- */
/* Instead of a photo, a slow two-color gradient with the company name and
   role. Clicking one opens the resume at that role (see highlightJob). */
.co-panel{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:18px 18px 16px;background:linear-gradient(-45deg,var(--c1),var(--c2),var(--c1),var(--c2));background-size:400% 400%;animation:co-drift 16s ease infinite;color:var(--fg);transition:transform .5s cubic-bezier(.2,.7,.2,1)}
/* Each company card drifts slowly between its two colors (set inline as
   --c1/--c2, with --fg as the readable text color). .shade lays a soft dark
   scrim along the bottom, behind the text, for color pairs where neither white
   nor black text reads well on both. */
@keyframes co-drift{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.co-panel.shade::before{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.42),rgba(0,0,0,0) 65%);pointer-events:none}
.co-panel>span{position:relative}
.co-name{font-weight:600;font-size:clamp(30px,3.4vw,44px);line-height:.95;letter-spacing:-.02em}
.co-role{font-size:13px;color:var(--fg);opacity:.78}
/* Filtered view: the company card spans the whole row. The gradient panel
   takes two thirds and the text sits beside it; on phones it stacks as usual. */
.card.wide{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:0 28px;align-items:end}
.card.wide .card-media{aspect-ratio:21/9}
.card.wide .co-name{font-size:clamp(40px,6vw,76px)}
.card.wide .card-body h3{margin-top:0}
.card.wide .tags{font-size:14px}

/* ---- Closing CTA + footer ---------------------------------------------- */
/* Two columns under the grid: "and lots more!" (links to the resume) and
   "Want More Mahe?" (opens the Mahee pop-up). Then the footer: logo,
   links, email, copyright. */
.more-work{margin:72px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:24px;border-top:1px solid var(--line);padding-top:28px}
.more-work h2{margin:0;font-weight:600;font-size:clamp(26px,3.6vw,36px);line-height:1.05}
.more-work p{margin:8px 0 0;max-width:28em;color:#333}
.btn{display:inline-block;appearance:none;border:0;cursor:pointer;font:inherit;margin-top:16px;background:var(--ink);color:var(--bg);text-decoration:none;padding:10px 18px;border-radius:8px;font-weight:500}
.btn:hover{color:var(--bg);opacity:.85}
.site-foot{max-width:1180px;margin:0 auto;padding:22px 32px 40px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 22px;font-size:14px;color:var(--mute)}
.site-foot a{color:var(--mute)}
.site-foot a:hover{color:var(--ink)}
.site-foot .c{margin-left:auto}
.site-foot .logo-swap{width:28px;height:28px;margin-right:4px}
.site-foot{align-items:center}

/* ---- Resume tab: role highlight + download buttons ---------------------- */
/* Resume role highlight: arriving from a company card tints that role with the
   company's color (--hl, set by script). The box-shadow spread extends the
   tint around the text without moving the layout; it fades in quickly and
   out slowly when .flash is removed after three seconds. */
#resume .job{border-radius:10px;transition:background-color 1.2s ease,box-shadow 1.2s ease;scroll-margin-top:90px}
#resume .job.flash{--hl-mix:color-mix(in srgb,var(--hl,#e73c7e) 13%,transparent);background-color:var(--hl-mix);box-shadow:0 0 0 16px var(--hl-mix);transition-duration:.35s}
/* The two PDF buttons above the resume: "resume 1 page (PDF)" (filled) and
   "CV full (PDF)" (outlined), right-aligned */
.resume-tools{max-width:980px;margin:0 auto;padding:20px 32px 0;display:flex;justify-content:flex-end;flex-wrap:wrap;gap:8px}
.resume-tools a{font-size:14px;border:1px solid var(--ink);padding:6px 14px;border-radius:8px;text-decoration:none;color:var(--ink);display:inline-flex;gap:8px;align-items:baseline}
.resume-tools a.pri{background:var(--ink);color:var(--bg)}
.resume-tools a:hover{opacity:.8;color:inherit}
.resume-tools a.pri:hover{color:var(--bg)}
.resume-tools small{font-size:12px;opacity:.65}
.resume-tools a:focus-visible{outline:2px solid var(--link);outline-offset:3px}

/* ---- Video lightbox ---------------------------------------------------- */
/* A native <dialog>. The player iframe is injected on open and removed on
   close, so nothing keeps playing in the background. */
dialog.lb{border:0;padding:0;background:transparent;max-width:min(1100px,94vw);width:100%;overflow:visible}
dialog.lb::backdrop{background:rgba(0,0,0,.86)}
.lb-frame{position:relative;aspect-ratio:16/9;background:#000;border-radius:6px;overflow:hidden}
/* .v = a vertical video (the Nikon one) */
.lb-frame.v{aspect-ratio:9/16;max-height:86vh;width:auto;margin:0 auto}
.lb-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.lb-bar{display:flex;justify-content:space-between;align-items:center;margin-top:10px;color:#fff;font-size:15px}
.lb-close{appearance:none;border:1px solid rgba(255,255,255,.4);background:none;color:#fff;font:inherit;font-size:14px;padding:4px 12px;border-radius:8px;cursor:pointer}

/* ---- Responsive -------------------------------------------------------- */
/* Touch screens: no hover, so the card buttons are always visible.
   Tablets (<=900px): two-column grid, hero stacks.
   Narrow phones (<=400px): the name beside the nav logo is hidden so the
   three tabs (work, resume, about) fit.
   Phones (<=600px): single column, tighter padding, and the hero and nav
   both a size up (the nav still shrinks to compact on scroll). */
@media (hover:none){.card-media .cta{opacity:1;transform:none}}
@media (max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.hero{grid-template-columns:1fr;gap:24px}.hero .about{justify-self:start}}
@media (max-width:400px){.site-nav .in{gap:10px}.mark-name{display:none}}
@media (max-width:600px){
/* Phones: the whole hero (logo, last name, role line, summary) is 20% larger. */
.hero h1{font-size:67px}.rotor{font-size:24px}.hero .about{font-size:20px}.card.wide{grid-template-columns:1fr}.card.wide .card-media{aspect-ratio:16/10}.card.wide .card-body h3{margin-top:12px}.site-nav .mark{gap:8px;font-size:18px}.site-nav .logo-swap{width:36px;height:36px}.tabs{gap:0}.tab{padding:7px 8px;font-size:17px}.site-nav.compact .mark{font-size:15px}.site-nav.compact .logo-swap{width:30px;height:30px}.site-nav.compact .tab{padding:6px 10px;font-size:15px}.bg-fx{--fade-sides:linear-gradient(#000,#000)}.site-nav .in,.work,.site-foot,.resume-tools{padding-left:16px;padding-right:16px}.work{padding-top:28px}.grid{grid-template-columns:1fr;gap:28px}.more-work{grid-template-columns:1fr}.ticker{gap:12px}.ticker-tag{font-size:11px;padding:4px 8px}.ticker.open .ticker-set{grid-template-columns:1fr}.site-foot .c{margin-left:0}}

/* ---- Reduced motion ---------------------------------------------------- */
/* No sliding ticker (reviews show as a wrapped list), no transitions. The
   pixel pulse and intro are skipped in script. */
@media (prefers-reduced-motion:reduce){*{transition:none!important}.co-panel{animation:none}dialog.mplus-dialog[open],.ticker.open .mplus-box{animation:none}.bg-fx-inner{animation:none;transform:translate(-37.5%,-37.5%)}.ticker-set[aria-hidden]{display:none}.ticker-set{flex-wrap:wrap;row-gap:10px}.ticker-set li{white-space:normal}.ticker-win{-webkit-mask-image:none;mask-image:none}.ticker.open .ticker-set li{animation:none}}

/* ---- Print ------------------------------------------------------------- */
/* Printing from any tab prints just the resume (the full CV, on US Legal paper),
   with earlier experience open. */
@page{size:Legal;margin:.5in}
@media print{.site-nav,.work,.reel-tab,.site-foot,.resume-tools,dialog{display:none!important}#resume{display:block!important}body{font-size:9pt;line-height:1.3}.page{max-width:none;padding:0}a{text-decoration:none;color:var(--ink)}.name{font-size:38pt}.role{font-size:18pt}.contact{font-size:9.5pt}h2.sec{margin:13pt 0 6pt;font-size:14pt;padding-top:0}.job{margin-bottom:7pt}.job h3{font-size:10pt}.dates{font-size:9pt}.job ul{margin-top:3pt}.job li{margin-bottom:1.5pt;padding-left:12pt}.more summary .hint{display:none}.more summary::before{content:none}.more summary{padding:8pt 0 6pt;font-size:11pt}.more{border:0}details.more::details-content{content-visibility:visible;display:block}.skrow{grid-template-columns:110pt 1fr;margin-bottom:2.5pt;gap:0 12pt}.foot{margin-top:12pt;font-size:9pt}}
'''

RESUME_CSS_HEAD = '''/* ==========================================================================
   RESUME STYLES (shared tokens + resume tab)
   Generated from the standalone resume build so the website resume, the CV,
   and this tab stay identical. :root holds the palette used site-wide.
   ========================================================================== */'''

MOSAIC_HEAD = '''/* Pixel-pulse palettes (generated by img2html.py).
   Each mosaic layer has its own small palette: ".c3" is one color, and every
   cell in that layer's grid uses one of these classes. One line per layer. */'''

# ---------------------------------------------------------------- JS --------
JS = r'''
/* ============================================================================
   SITE SCRIPT
   Runs as a module, so it waits for the whole page (including the embedded
   data at the bottom) to be parsed before it starts.
   ============================================================================ */

const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const canHover = matchMedia('(hover: hover)').matches;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));


/* ---- Tabs + pages -------------------------------------------------------------
   Each tab has its own address: work is "/", the resume is "/resume/" (a real
   page on the server too, so it loads directly and can be shared). Switching
   tabs adds a history entry, so the browser's Back and Forward buttons move
   between them and return to where you'd scrolled. Old "#resume" links still
   work. Arrow keys move between tabs. The active tab is mirrored on
   <body data-tab> for tab-specific styling. */
const tabs = [...document.querySelectorAll('.tab[data-tab]')];   // "about" is a plain link to its own page, not a tab
const panels = {
  work: document.getElementById('work'),
  reel: document.getElementById('t-reel') && document.getElementById('reel'),   // only when the reel tab is shown
  resume: document.getElementById('resume'),
};
const PATHS = { work: '/', resume: '/resume/', reel: '/#reel' };
const TITLES = { work: 'Mahe Dewan — Technical Artist & Virtual Production', resume: 'Mahe Dewan — Resume', reel: 'Mahe Dewan — Reel' };
const tabFromLocation = () => {
  if (location.pathname.startsWith('/resume')) return 'resume';
  const hashTab = location.hash.slice(1);
  return panels[hashTab] ? hashTab : 'work';
};
history.scrollRestoration = 'manual';    // scroll positions are restored per tab below

// Reel: the tab shows a lightweight still frame with a play button. YouTube's
// player (over a megabyte of scripts) only loads when someone presses play,
// and then starts playing right away. If it's playing when they switch tabs,
// it's paused through the YouTube iframe API.
const reelFrame = document.querySelector('#reel iframe');
const reelPoster = document.querySelector('#reel .reel-poster');
reelPoster.addEventListener('click', () => {
  reelFrame.src = reelFrame.dataset.src;
  reelFrame.hidden = false;
  reelPoster.remove();
  reelFrame.focus();
});
function setReelPlaying(on) {
  if (on || !reelFrame.src) return;
  reelFrame.contentWindow.postMessage(JSON.stringify({ event: 'command', func: 'pauseVideo', args: '' }), '*');
}

// The reel fills the viewport below the sticky nav, so keep its height in a CSS variable
const nav = document.querySelector('.site-nav');
const setNavHeight = () => document.documentElement.style.setProperty('--nav-h', nav.offsetHeight + 'px');
setNavHeight();
addEventListener('resize', setNavHeight);

function applyTab(name, updateUrl, scrollTo = 0, path = PATHS[name]) {
  if (!panels[name]) name = 'work';
  const leavingY = scrollY;   // read before the current tab is hidden (the page gets shorter)
  delete document.documentElement.dataset.tab0;   // pre-render hint from <head> is no longer needed
  tabs.forEach((t) => {
    const on = t.dataset.tab === name;
    t.setAttribute('aria-selected', on);
    t.tabIndex = on ? 0 : -1;
  });
  Object.entries(panels).forEach(([key, panel]) => panel && (panel.hidden = key !== name));
  document.getElementById('resume-tools').hidden = name !== 'resume';
  document.body.dataset.tab = name;
  setReelPlaying(name === 'reel');
  document.title = TITLES[name];
  if (updateUrl) {
    history.replaceState({ ...history.state, y: leavingY }, '');       // remember where we were
    history.pushState({ tab: name, y: 0 }, '', path);
  }
  window.scrollTo({ top: scrollTo, behavior: 'instant' });
  // Far-down cards are only measured once shown (content-visibility), so the
  // page can be briefly shorter than before and cut a restored scroll short.
  // Re-apply it after the next layouts.
  if (scrollTo > 0) {
    const again = () => { if (Math.abs(scrollY - scrollTo) > 2) window.scrollTo({ top: scrollTo, behavior: 'instant' }); };
    requestAnimationFrame(() => requestAnimationFrame(again));
    setTimeout(again, 150);
  }
}

// Switching tabs cross-fades the old tab into the new one. Browsers with the
// View Transitions API snapshot the page before and after and blend the two;
// others fade the new tab in. The nav is its own transition group, so it stays
// put while the content beneath it fades. Skipped with reduced motion.
function showTab(name, updateUrl, scrollTo = 0, path) {
  if (!panels[name]) name = 'work';
  if (name === document.body.dataset.tab || reduceMotion) return applyTab(name, updateUrl, scrollTo, path);
  if (document.startViewTransition) {
    document.startViewTransition(() => applyTab(name, updateUrl, scrollTo, path));
  } else {
    applyTab(name, updateUrl, scrollTo, path);
    panels[name].classList.remove('tab-fade-in');
    void panels[name].offsetWidth;            // restart the animation
    panels[name].classList.add('tab-fade-in');
  }
}

tabs.forEach((t, i) => {
  t.addEventListener('click', () => showTab(t.dataset.tab, true));
  t.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
    next.focus();
    next.click();
  });
});
document.querySelectorAll('[data-go]').forEach((a) =>
  a.addEventListener('click', (e) => {
    e.preventDefault();
    if (!a.dataset.job) return showTab(a.dataset.go, true);
    // Company cards: land on that role in the resume (its own address, e.g.
    // /resume/#job-disguise) and highlight it once the cross-fade is done
    const color = getComputedStyle(a.querySelector('.co-panel')).getPropertyValue('--c1');
    showTab('resume', true, 0, PATHS.resume + '#' + a.dataset.job);
    setTimeout(() => highlightJob(a.dataset.job, color), reduceMotion ? 0 : 450);
  }));

// Scroll a resume role into view below the nav and give it a soft tint (the
// company's card color) that fades away after three seconds.
function highlightJob(id, color) {
  const job = document.getElementById(id);
  if (!job) return;
  if (color) job.style.setProperty('--hl', color.trim());
  const top = job.getBoundingClientRect().top + scrollY - nav.offsetHeight - 28;
  window.scrollTo({ top, behavior: reduceMotion ? 'instant' : 'smooth' });
  job.classList.add('flash');
  clearTimeout(job.flashTimer);
  job.flashTimer = setTimeout(() => job.classList.remove('flash'), 3000);
}
// First load: open the tab for this address, and tidy an old "#resume" link to "/resume/"
{
  const first = tabFromLocation();
  history.replaceState({ tab: first, y: 0 }, '', location.hash === '#resume' ? PATHS.resume : location.href);
  applyTab(first, false);
  // A shared link like /resume/#job-disguise opens on that role, highlighted
  if (first === 'resume' && location.hash.startsWith('#job-')) {
    const card = document.querySelector(`[data-job="${location.hash.slice(1)}"] .co-panel`);
    setTimeout(() => highlightJob(location.hash.slice(1), card && getComputedStyle(card).getPropertyValue('--c1')), 300);
  }
}
// Back / Forward: switch to that entry's tab and its scroll position
addEventListener('popstate', (e) => showTab(tabFromLocation(), false, (e.state && e.state.y) || 0));


/* ---- Nav size ---------------------------------------------------------------
   Big at the very top, compact once scrolled. Two thresholds (on past 24px,
   off under 8px) so the bar's own height change can't make it flicker. */
{
  let compact = null;
  const size = () => {
    const y = scrollY, next = compact ? y > 8 : y > 24;
    if (next !== compact) { compact = next; nav.classList.toggle('compact', next); }
  };
  addEventListener('scroll', size, { passive: true });
  addEventListener('popstate', () => requestAnimationFrame(size));
  size();
}

/* ---- Name in the nav -------------------------------------------------------
   Watches the big name at the top of the work tab and the resume tab. While
   the active tab's big name is visible (below the nav), the small one in the
   nav is hidden; once it scrolls out of view, the nav name fades in. */
{
  const bigNames = { work: document.querySelector('#work .hero h1'), resume: document.querySelector('#resume .name') };
  const onScreen = new Map();
  const update = () => {
    const big = bigNames[document.body.dataset.tab];
    nav.classList.toggle('show-name', !!big && onScreen.get(big) === false);
  };
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => onScreen.set(e.target, e.isIntersecting));
    update();
  }, { rootMargin: `-${nav.offsetHeight}px 0px 0px 0px` });
  Object.values(bigNames).forEach((el) => el && io.observe(el));
  new MutationObserver(update).observe(document.body, { attributes: true, attributeFilter: ['data-tab'] });
}


/* ---- Rotating role line + first name -----------------------------------------
   Fades the word out, swaps it, fades it back in. Screen readers get all three
   from the aria-label instead. On every other title change, the first name
   switches between the word "mahe" (shown first) and the logo. With reduced
   motion nothing rotates: the first title and the word "mahe" stay. */
const roles = ['technical artist', 'virtual production specialist', 'pretty cool guy'];
const roleEl = document.querySelector('.rotor .w');
let roleIndex = 0;
if (roleEl && !reduceMotion) {
  const nameSwap = document.querySelector('.hero .name-swap');   // logo <-> "mahe", every other beat
  let beat = 0;
  setInterval(() => {
    const swapName = ++beat % 2 === 0;
    roleEl.classList.add('out');
    if (swapName) nameSwap.classList.add('out');
    setTimeout(() => {
      roleIndex = (roleIndex + 1) % roles.length;
      roleEl.textContent = roles[roleIndex];
      roleEl.classList.toggle('serif', roles[roleIndex] === 'pretty cool guy');   // the joke title gets the accent serif
      roleEl.classList.remove('out');
      if (!swapName) return;
      nameSwap.dataset.show = nameSwap.dataset.show === 'logo' ? 'text' : 'logo';
      nameSwap.classList.remove('out');
    }, 350);
  }, 2600);
}


/* ---- Work filters -----------------------------------------------------------
   Each card has data-group (astucemedia / lucid / disguise / silver).
   "all" shows every card in the hand-picked order from the page. Picking a
   company shows only its cards: the company's summary card first, spanning
   the full width (.wide), then its projects newest first (data-date, YYYY-MM).
   The change cross-fades like the tabs do. */
const filterButtons = [...document.querySelectorAll('.filters button')];
const grid = document.querySelector('.grid');
const allCards = [...grid.querySelectorAll('.card')];   // original order, kept for "all"

function applyFilter(group) {
  filterButtons.forEach((b) => b.setAttribute('aria-pressed', b.dataset.f === group));
  let order = allCards;
  if (group !== 'all') {
    const mine = allCards.filter((c) => c.dataset.group === group);
    const company = mine.filter((c) => c.hasAttribute('data-company'));
    const projects = mine.filter((c) => !c.hasAttribute('data-company'))
      .sort((a, b) => (b.dataset.date || '').localeCompare(a.dataset.date || ''));
    order = [...company, ...projects];
  }
  allCards.forEach((c) => {
    c.hidden = group !== 'all' && c.dataset.group !== group;
    c.classList.toggle('wide', group !== 'all' && c.hasAttribute('data-company'));
  });
  order.forEach((c) => grid.appendChild(c));
}

filterButtons.forEach((btn) => btn.addEventListener('click', () => {
  if (btn.getAttribute('aria-pressed') === 'true') return;
  if (document.startViewTransition && !reduceMotion) document.startViewTransition(() => applyFilter(btn.dataset.f));
  else applyFilter(btn.dataset.f);
}));


/* ---- Video lightbox ---------------------------------------------------------
   Video cards are buttons carrying data-type (yt / vimeo) and data-id. The
   player is created on open and destroyed on close; focus returns to the card. */
const lightbox = document.getElementById('lb');
const lbFrame = lightbox.querySelector('.lb-frame');
const lbTitle = lightbox.querySelector('.lb-title');
let lbOpener = null;

const playerUrl = (type, id) => type === 'vimeo'
  ? `https://player.vimeo.com/video/${id}?autoplay=1&title=0&byline=0&portrait=0`
  : `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;

document.querySelectorAll('button.card-media').forEach((btn) => btn.addEventListener('click', () => {
  lbOpener = btn;
  lbFrame.classList.toggle('v', btn.dataset.id === 'CjhQe-LAKFY');   // the Nikon video is vertical
  lbFrame.innerHTML = `<iframe src="${playerUrl(btn.dataset.type, btn.dataset.id)}" title="${btn.dataset.title}"
    allow="autoplay; fullscreen; picture-in-picture; encrypted-media"
    referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
  lbTitle.textContent = btn.dataset.title;
  lightbox.showModal ? lightbox.showModal() : lightbox.setAttribute('open', '');
  // Keep focus on our close button: if it lands in the player iframe, that
  // frame swallows Escape and the dialog can't be dismissed from the keyboard.
  lightbox.querySelector('.lb-close').focus();
}));

function closeLightbox() {
  lbFrame.innerHTML = '';
  lightbox.close ? lightbox.close() : lightbox.removeAttribute('open');
  lbOpener && lbOpener.focus();
}
lightbox.querySelector('.lb-close').addEventListener('click', closeLightbox);
lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
lightbox.addEventListener('cancel', (e) => { e.preventDefault(); closeLightbox(); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && lightbox.open) closeLightbox(); });
// YouTube/Vimeo players grab focus once they load. If that happens while the
// pointer isn't over the player, take focus back so Escape still closes.
let pointerInPlayer = false;
lbFrame.addEventListener('pointerenter', () => (pointerInPlayer = true));
lbFrame.addEventListener('pointerleave', () => (pointerInPlayer = false));
addEventListener('blur', () => {
  if (lightbox.open && !pointerInPlayer) setTimeout(() => lightbox.querySelector('.lb-close').focus(), 0);
});


/* ---- Pixel pulse + intro ----------------------------------------------------
   Timeline (0 -> 1): still -> fine mosaic -> coarse -> fine -> still.
   Only two elements per card are animated (the fine and coarse layers'
   opacity), using hard cuts so it reads as a digital step, not a crossfade.
   Hover plays it forward with a slight zoom; leaving plays it in reverse.
   Interrupting mid-way just flips direction from the current frame.

   Intro: on page open every card is parked at the halfway point (coarse
   mosaic showing), then cards resolve top to bottom, one after another. */
const PULSE_MS = 520;
const INTRO_GAP_MS = 200;

// Build hard-cut keyframes from [time, opacity] pairs
const cuts = (steps) => {
  const frames = [{ opacity: 0, offset: 0 }];
  let v = 0;
  for (const [t, o] of steps) {
    frames.push({ opacity: v, offset: t }, { opacity: o, offset: Math.min(1, t + 1e-4) });
    v = o;
  }
  frames.push({ opacity: v, offset: 1 });
  return frames;
};
const PULSE = {
  f: cuts([[0.10, 1], [0.32, 0], [0.68, 1], [0.90, 0]]),   // fine layer
  c: cuts([[0.32, 1], [0.68, 0]]),                         // coarse layer
};

const introQueue = [];
const introCards = [];   // cards waiting to be parked at the coarse mosaic

document.querySelectorAll('.card-media').forEach((media) => {
  const template = media.dataset.fx && document.getElementById('fx-' + media.dataset.fx);
  let anims = null;

  // Clone this card's mosaic layers out of its <template> the first time they're needed
  const build = () => {
    if (anims || !template || reduceMotion) return anims;
    media.prepend(template.content.cloneNode(true));
    anims = ['f', 'c'].map((layer) =>
      media.querySelector('.fx-' + layer).animate(PULSE[layer], { duration: PULSE_MS, fill: 'both' }));
    return anims;
  };

  const enter = () => {
    media.classList.add('on');
    media.dataset.intro = 'done';
    if (!build()) return;
    anims.forEach((a) => { a.playbackRate = 1; a.play(); });
  };
  const leave = () => {
    media.classList.remove('on');
    if (anims) anims.forEach((a) => { a.playbackRate = -1; a.play(); });
  };

  if (canHover) {
    media.addEventListener('mouseenter', enter);
    media.addEventListener('mouseleave', leave);
  }
  media.addEventListener('focus', () => { if (media.matches(':focus-visible')) enter(); });
  media.addEventListener('blur', leave);

  // Park at the coarse mosaic until it's this card's turn in the intro.
  // (Done when the work tab is first shown; see startIntro below.)
  introCards.push(() => {
    if (media.dataset.intro === 'done' || !build()) return;
    anims.forEach((a) => { a.pause(); a.currentTime = PULSE_MS / 2; });
    media.dataset.intro = 'wait';
    introQueue.push({
      media,
      resolve(instant) {
        media.dataset.intro = 'done';
        anims.forEach((a) => { a.playbackRate = 1; if (instant) a.currentTime = PULSE_MS; a.play(); });
        return anims[0].finished;
      },
    });
  });
});

// The intro (and building ~33k mosaic cells) only happens once the work tab is
// actually on screen, so opening the site straight to the reel or resume
// doesn't pay for it.
let introStarted = false;
async function startIntro() {
  if (introStarted || document.body.dataset.tab !== 'work') return;
  introStarted = true;
  introCards.forEach((park) => park());
  await wait(400);
  for (const item of introQueue) {
    if (item.media.dataset.intro !== 'wait') continue;                       // already hovered
    if (item.media.closest('.card').hidden) { item.resolve(true); continue; } // filtered out
    await item.resolve(false).catch(() => {});
    await wait(INTRO_GAP_MS);
  }
}
startIntro();
new MutationObserver(startIntro).observe(document.body, { attributes: true, attributeFilter: ['data-tab'] });


/* ---- Reviews ticker ---------------------------------------------------------
   - Shuffled on every load, then copied into the second (looping) list.
   - Moves at a steady speed driven by requestAnimationFrame, wrapping after
     one list's width so the loop is seamless.
   - Pauses on hover/focus. Horizontal trackpad scroll, Shift+wheel, or a
     sideways swipe moves it by hand; vertical scrolling still scrolls the page.
   - Clicking "reviews" expands it into a full list, which stays open until
     "reviews" is clicked again. */
const ticker = document.querySelector('.ticker');
const track = ticker.querySelector('.ticker-track');
const toggle = ticker.querySelector('.ticker-tag');
const [mainList, loopList] = track.querySelectorAll('.ticker-set');

const items = [...mainList.children];
for (let i = items.length - 1; i > 0; i--) {
  const j = Math.floor(Math.random() * (i + 1));
  [items[i], items[j]] = [items[j], items[i]];
}
items.forEach((li, i) => { li.style.setProperty('--i', i); mainList.appendChild(li); });
loopList.innerHTML = mainList.innerHTML;

const SPEED_PX_PER_S = 60.5;
let offset = 0, lastFrame = 0, held = false, open = false;
let loopWidth = track.scrollWidth / 2;
const measure = () => { loopWidth = track.scrollWidth / 2; };
document.fonts && document.fonts.ready.then(measure);
addEventListener('resize', measure);

if (!reduceMotion) {
  const frame = (now) => {
    const dt = lastFrame ? Math.min(0.1, (now - lastFrame) / 1000) : 0;
    lastFrame = now;
    if (!held && !open) offset += SPEED_PX_PER_S * dt;
    if (loopWidth > 0) { offset %= loopWidth; if (offset < 0) offset += loopWidth; }
    track.style.transform = `translate3d(${-offset}px, 0, 0)`;
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}

ticker.addEventListener('mouseenter', () => (held = true));
ticker.addEventListener('mouseleave', () => (held = false));
ticker.addEventListener('focusin', () => (held = true));
ticker.addEventListener('focusout', () => (held = false));

// Horizontal wheel / trackpad
ticker.addEventListener('wheel', (e) => {
  if (open || reduceMotion) return;
  const dx = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : (e.shiftKey ? e.deltaY : 0);
  if (!dx) return;
  e.preventDefault();
  offset += dx * (e.deltaMode === 1 ? 16 : 1);   // deltaMode 1 = lines, not pixels
}, { passive: false });

// Touch: lock to sideways or vertical after the first few pixels of a swipe
let touchX = null, touchY = null, touchAxis = null;
ticker.addEventListener('touchstart', (e) => {
  const p = e.touches[0];
  touchX = p.clientX; touchY = p.clientY; touchAxis = null; held = true;
}, { passive: true });
ticker.addEventListener('touchmove', (e) => {
  if (touchX === null || open || reduceMotion) return;
  const p = e.touches[0], dx = touchX - p.clientX, dy = touchY - p.clientY;
  if (touchAxis === null && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) touchAxis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
  if (touchAxis === 'x') { e.preventDefault(); offset += dx; touchX = p.clientX; touchY = p.clientY; }
}, { passive: false });
ticker.addEventListener('touchend', () => { touchX = null; held = false; }, { passive: true });

// Expand / collapse, animated in three beats:
//   1. the current contents fade out (.fading),
//   2. the layout switches and the box's height glides from old to new,
//   3. the new contents fade in (list items stagger in one by one).
// With reduced motion it switches instantly.
let animating = false;
function applyOpen(next) {
  open = next;
  ticker.classList.toggle('open', open);
  toggle.setAttribute('aria-expanded', open);
}
async function setOpen(next, animate = true) {
  if (next === open || animating) return;
  const heightBefore = ticker.offsetHeight;

  if (!animate || reduceMotion) {
    applyOpen(next);
    // Collapsing while the list is above the viewport would make the page jump;
    // shift the scroll position by the height that just disappeared.
    if (!open && ticker.getBoundingClientRect().bottom < 0) {
      window.scrollBy({ top: -(heightBefore - ticker.offsetHeight), behavior: 'instant' });
    }
    return;
  }

  animating = true;
  ticker.classList.add('fading');
  await wait(180);
  applyOpen(next);
  const heightAfter = ticker.offsetHeight;
  ticker.style.height = heightBefore + 'px';
  ticker.style.overflow = 'hidden';
  void ticker.offsetHeight;                       // lock in the starting height
  ticker.classList.add('resizing');
  ticker.classList.remove('fading');
  ticker.style.height = heightAfter + 'px';
  await wait(520);
  ticker.classList.remove('resizing');
  ticker.style.height = ticker.style.overflow = '';
  animating = false;
}
toggle.addEventListener('click', () => setOpen(!open));

// Mahee: every Subscribe button (reviews banner, closing section) opens the
// (very exclusive) pop-up
const mplus = document.getElementById('mplus');
document.querySelectorAll('[data-mplus]').forEach((b) => b.addEventListener('click', () => mplus.showModal()));
mplus.querySelector('[data-close]').addEventListener('click', () => mplus.close());
mplus.addEventListener('click', (e) => { if (e.target === mplus) mplus.close(); });   // backdrop
mplus.querySelector('[data-go]').addEventListener('click', () => mplus.close());
// The expanded list stays open until the visitor closes it with "reviews".


/* ---- Scroll background ------------------------------------------------------
   On the work tab, the gradient turns on (fading in slowly) as soon as the
   header and summary (.hero) have scrolled up out of view under the nav, the
   same point on every screen size. Scrolling back up until any of the summary
   shows again, or leaving the tab, fades it out. */
const bgFx = document.querySelector('.bg-fx');
const bgShader = createBackgroundShader(bgFx);   // null if WebGL isn't available
{
  const hero = document.querySelector('#work .hero');
  let heroGone = false, stopTimer = 0;
  const set = (on) => {
    if (on === bgFx.classList.contains('on')) return;
    bgFx.classList.toggle('on', on);
    document.body.classList.toggle('bg-on', on);
    if (!bgShader) return;
    clearTimeout(stopTimer);
    if (on) bgShader.start();
    else stopTimer = setTimeout(bgShader.stop, 1000);   // keep drawing through the fade-out
  };
  const update = () => set(document.body.dataset.tab === 'work' && heroGone);
  new IntersectionObserver(([entry]) => {
    // Gone = not visible below the nav AND above the viewport (not just a hidden tab)
    heroGone = !entry.isIntersecting && entry.boundingClientRect.bottom <= nav.offsetHeight;
    update();
  }, { rootMargin: `-${nav.offsetHeight}px 0px 0px 0px` }).observe(hero);
  new MutationObserver(update).observe(document.body, { attributes: true, attributeFilter: ['data-tab'] });
}

/* ---- Background shader --------------------------------------------------------
   Draws the background with WebGL so its soft edges can move. Per pixel:
   - Color: the same -45deg orange > pink > blue > teal gradient as the CSS
     version, seen through a window that drifts across a 4x-wide copy of it on
     a 25s ease-in-out loop.
   - Alpha: the top feather (clear at the top 15%, full by 90% down) times the
     side feather (desktop only). The sides now reach the screen edges, so
     their soft edge comes entirely from the noise pushing it inward.
     Both feathers are pushed around by slow, large-scale noise, strongly
     enough that the edges billow deep into the screen, and a third noise layer
     opens soft gaps that drift through the middle. All of it moves slowly.
   Renders at half resolution (it's all soft shapes) and only while showing.
   With reduced motion, it draws one still frame. */
function createBackgroundShader(host) {
  const canvas = document.createElement('canvas');
  const gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
  if (!gl) return null;

  const vertexSrc = `attribute vec2 p; void main(){ gl_Position = vec4(p, 0.0, 1.0); }`;
  const fragmentSrc = `
    precision mediump float;
    uniform vec2  uRes;     // canvas size in device pixels
    uniform vec2  uCss;     // viewport size in CSS pixels
    uniform float uTime;    // seconds
    uniform float uDrift;   // 0..1, position of the drifting color window
    uniform float uSides;   // 1 = feather the sides (desktop), 0 = don't (phones)

    float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    float noise(vec2 p){
      vec2 i = floor(p), f = fract(p), u = f * f * (3.0 - 2.0 * f);
      return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x),
                 mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x), u.y);
    }
    float fbm(vec2 p){ float v = 0.0, a = 0.5; for (int i = 0; i < 3; i++){ v += a * noise(p); p = p * 2.03 + 17.1; a *= 0.5; } return v / 0.875; }
    float ramp(float x, float a, float b){ return clamp((x - a) / max(b - a, 1e-3), 0.0, 1.0); }
    vec3 colors(float t){
      vec3 c1 = vec3(0.933, 0.467, 0.322), c2 = vec3(0.906, 0.235, 0.494),
           c3 = vec3(0.137, 0.651, 0.835), c4 = vec3(0.137, 0.835, 0.671);
      t = clamp(t, 0.0, 1.0) * 3.0;
      return t < 1.0 ? mix(c1, c2, t) : t < 2.0 ? mix(c2, c3, t - 1.0) : mix(c3, c4, t - 2.0);
    }
    void main(){
      vec2 uv = vec2(gl_FragCoord.x / uRes.x, 1.0 - gl_FragCoord.y / uRes.y);   // 0..1, y down

      // Color window drifting across a 4x copy of the gradient
      vec2 big = vec2((uv.x + uDrift * 3.0) / 4.0, (uv.y + 1.5) / 4.0);
      vec3 col = colors(((1.0 - big.x) + (1.0 - big.y)) * 0.5);

      // Large, slow noise (blobs about half the screen across), two independent layers
      vec2 q = uv * vec2(uCss.x / uCss.y, 1.0) * 1.4;
      float n1 = fbm(q + vec2(uTime * 0.020, uTime * 0.013)) - 0.5;
      float n2 = fbm(q * 0.9 + vec2(41.3 - uTime * 0.017, 7.7 + uTime * 0.011)) - 0.5;

      // Top feather, its edge displaced by noise
      float y = uv.y + n1 * 0.72;
      float top = y < 0.5 ? 0.35 * ramp(y, 0.15, 0.5) : 0.35 + 0.65 * ramp(y, 0.5, 0.9);

      // Side feather (desktop), same stops as the CSS version, displaced by noise
      float x = uv.x * uCss.x + n2 * 0.50 * uCss.x;
      float W = uCss.x;
      // Soft band sits just past the screen edges: full color reaches the sides,
      // and the noise pulls a feathered (never hard) edge inward.
      float l0 = -0.18 * W, l1 = -0.03 * W, r1 = 1.03 * W, r0 = 1.18 * W;
      float sides = mix(1.0, ramp(x, l0, l1) * (1.0 - ramp(x, r1, r0)), uSides);

      // Slow noise also opens soft gaps that drift through the middle
      float n3 = fbm(q * 0.75 + vec2(-uTime * 0.012, 23.4 + uTime * 0.016));
      float holes = mix(1.0, smoothstep(0.30, 0.62, n3), 1.0);

      float a = top * sides * holes;
      gl_FragColor = vec4(col * a, a);
    }`;

  const compile = (type, src) => {
    const sh = gl.createShader(type); gl.shaderSource(sh, src); gl.compileShader(sh);
    return gl.getShaderParameter(sh, gl.COMPILE_STATUS) ? sh : null;
  };
  const vs = compile(gl.VERTEX_SHADER, vertexSrc), fs = compile(gl.FRAGMENT_SHADER, fragmentSrc);
  if (!vs || !fs) return null;
  const prog = gl.createProgram();
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null;
  gl.useProgram(prog);

  // One triangle that covers the screen
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'p');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const u = Object.fromEntries(['uRes', 'uCss', 'uTime', 'uDrift', 'uSides'].map((n) => [n, gl.getUniformLocation(prog, n)]));

  canvas.className = 'bg-gl';
  host.prepend(canvas);
  host.classList.add('gl');              // switches off the CSS gradient + mask

  const SCALE = 0.5, LOOP_S = 25, NOISE_SPEED = 1.1;   // noise runs 10% faster than real time
  const easeInOut = (t) => t * t * (3 - 2 * t);
  const resize = () => {
    canvas.width = Math.max(1, Math.round(innerWidth * SCALE));
    canvas.height = Math.max(1, Math.round(innerHeight * SCALE));
    gl.viewport(0, 0, canvas.width, canvas.height);
  };
  const draw = (seconds) => {
    const phase = (seconds % LOOP_S) / LOOP_S;   // out to the far side and back, like the CSS keyframes
    const drift = phase < 0.5 ? easeInOut(phase * 2) : 1 - easeInOut((phase - 0.5) * 2);
    gl.uniform2f(u.uRes, canvas.width, canvas.height);
    gl.uniform2f(u.uCss, innerWidth, innerHeight);
    gl.uniform1f(u.uTime, seconds * NOISE_SPEED);
    gl.uniform1f(u.uDrift, drift);
    gl.uniform1f(u.uSides, innerWidth > 600 ? 1 : 0);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };

  let raf = 0;
  const loop = (now) => { draw(now / 1000); raf = requestAnimationFrame(loop); };
  addEventListener('resize', () => { resize(); if (!raf) draw(performance.now() / 1000); });
  resize();
  return {
    start() {
      if (reduceMotion) { draw(0); return; }
      if (!raf) raf = requestAnimationFrame(loop);
    },
    stop() { cancelAnimationFrame(raf); raf = 0; },
  };
}


/* ---- Print ------------------------------------------------------------------
   Make sure the collapsed "earlier experience" section prints expanded. */
addEventListener('beforeprint', () => document.querySelectorAll('details').forEach((d) => {
  d.dataset.wasOpen = d.open; d.open = true;
}));
addEventListener('afterprint', () => document.querySelectorAll('details').forEach((d) => {
  d.open = d.dataset.wasOpen === 'true';
}));
'''

# ---------------------------------------------------------------- page ------
# One line per mosaic layer's palette (a space between rules keeps it readable)
mosaic_css = '\n'.join(re.sub(r'\}(?=#)', '} ', c) for c in MOSAIC_CSS)

page = f'''<!DOCTYPE html>
<!--
  Mahe Dewan · work + resume
  ==========================
  One page plus its img/ folder (project stills, logo, icons, link-preview
  image), the two resume PDFs, favicon.ico, and site.webmanifest.
  Everything else, fonts included, is inside this file.

  How this file is organized
    <head>   meta tags, then three <style> blocks:
               1. Resume styles: shared colors/type + the resume tab
               2. Site styles: everything else, in commented sections
               3. Generated data: embedded font files and pixel-pulse palettes
    <body>   background layer · nav · work tab (hero, reviews, work grid) · reel tab · resume tab · footer ·
             video lightbox · site script · generated data (mosaic templates)

  Editing by hand
    Text, links, cards, and reviews are plain markup and safe to edit here.
    To add a card, copy an existing <article class="card"> and change it;
    leave out data-fx and it simply won't have the pixel pulse.
    The GENERATED DATA blocks (fonts, mosaic palettes/templates) are
    machine-made; regenerate them rather than editing.

  This file is generated by site.py; edits made here directly are lost the
  next time it's rebuilt, so make lasting changes in the script.
-->
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- YouTube refuses to play embeds (error 153) unless the page sends a referrer -->
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <!-- Opening /resume/ (or an old #resume / #reel link) directly: mark it before
       anything renders, so the work tab and its images never load in the background. -->
  <script>if (location.pathname.startsWith('/resume') || /^#({'reel|resume' if SHOW_REEL else 'resume'})$/.test(location.hash)) document.documentElement.dataset.tab0 = location.pathname.startsWith('/resume') ? 'resume' : location.hash.slice(1);</script>
  <!-- The same page is served at "/" and "/resume/"; every relative link resolves from the site root -->
  <base href="/">
  <title>Mahe Dewan — Technical Artist &amp; Virtual Production</title>
  <meta name="description" content="Work and resume of Mahe Dewan, Emmy Award-winning technical artist and virtual production specialist working in Unreal Engine.">
  <meta property="og:title" content="Mahe Dewan — Technical Artist &amp; Virtual Production">
  <meta property="og:image" content="https://mahe-has-a.website/img/og-logo.jpg">
  <meta property="og:url" content="https://mahe-has-a.website/">
  <!-- Icons: browser tab, iOS home screen, Android home screen -->
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="img/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
  <link rel="manifest" href="site.webmanifest">
  <meta name="twitter:card" content="summary_large_image">

  <style>
{indent(RESUME_CSS_HEAD, 4)}

{fmt_css(rcss, base=2)}
  </style>

  <style>
{fmt_css(SITE_CSS, base=2)}

{fmt_css(BASE_CSS.replace('.mosaic{', '/* Mosaic grid: --cols x --rows cells; a cell with --s spans that many columns (run of one color) */.mosaic{'), base=2)}
  </style>

  <!-- ======================================================================
       GENERATED DATA (no need to read past this point in <head>)
       Schibsted Grotesk, embedded as base64 so the page needs no font host,
       followed by the pixel-pulse color palettes.
       ====================================================================== -->
  <style>
{FONTS}
{MOSAIC_HEAD}
{mosaic_css}
  </style>
</head>

<body>

  <!-- Animated gradient that fades in as you scroll down the work tab (see
       "Scroll background" in the styles and script) -->
  <div class="bg-fx" aria-hidden="true"><div class="bg-fx-inner"></div></div>

  <!-- ======================================================================
       NAVIGATION
       ====================================================================== -->
  <nav class="site-nav" aria-label="Site">
    <div class="in">
      <a class="mark" href="/" data-go="work"><span class="logo-swap"><img class="logo logo-color" src="img/logo.webp" alt="" width="34" height="34"><img class="logo logo-mono" src="img/logo-mono.webp" alt="" width="34" height="34"></span><span class="mark-name">mahe dewan</span></a>
      <!-- work / resume switch in place; "about" is a separate page (/about/) -->
      <div class="tabs">
      <div class="tablist" role="tablist" aria-label="Sections">
        <button class="tab" role="tab" id="t-work" data-tab="work" aria-controls="work" aria-selected="true" data-label="work">work</button>
{'        <button class="tab" role="tab" id="t-reel" data-tab="reel" aria-controls="reel" aria-selected="false" tabindex="-1" data-label="reel">reel</button>' + chr(10) if SHOW_REEL else ''}        <button class="tab" role="tab" id="t-resume" data-tab="resume" aria-controls="resume" aria-selected="false" tabindex="-1" data-label="resume">resume</button>
      </div>
        <a class="tab" href="/about/" data-label="about">about</a>
      </div>
    </div>
  </nav>

  <main>

    <!-- ====================================================================
         WORK TAB (default)
         ==================================================================== -->
    <section id="work" class="work" role="tabpanel" aria-labelledby="t-work">

      <!-- Hero: name and rotating role, summary (same copy as the resume) -->
      <div class="hero">
        <div>
          <h1><span class="name-swap" data-show="text" aria-hidden="true"><img class="hero-logo" src="img/logo-hero.webp" alt="" width="640" height="640" fetchpriority="high"><span class="name-text">mahe</span></span><span class="sr-only">mahe </span><span class="last">dewan</span></h1>
          <p class="rotor" aria-label="technical artist, virtual production specialist, pretty cool guy"><span class="w" aria-hidden="true">technical artist</span></p>
        </div>
        <p class="about">{SUMMARY}</p>
      </div>

      <!-- Reviews ticker. The second list is a copy (filled in by script) so the
           loop is seamless; "reviews" toggles the expanded list view. -->
      <section class="ticker" aria-label="Reviews">
        <button type="button" class="ticker-tag" aria-expanded="false" aria-controls="reviews-list">reviews <span class="chev" aria-hidden="true">+</span></button>
        <div class="ticker-win">
          <div class="ticker-track">
            <ul class="ticker-set" id="reviews-list">
{indent(reviews, 14)}
            </ul>
            <ul class="ticker-set" aria-hidden="true"></ul>
          </div>
        </div>
        <!-- Mahee "paywall" (a joke): only shown in the expanded list -->
        <div class="mplus-box">
          <p>Want to get the full details on the reviewers? Subscribe to <span class="mplus">Mahe<b>e</b></span></p>
          <button type="button" class="mplus-btn" data-mplus>Subscribe</button>
        </div>
      </section>

      <!-- Work grid: heading, company filters, then one <article> per card.
           Cards with data-fx have a pixel-pulse template at the end of the page. -->
      <div class="proj-head">
        <h2>work</h2>
        <div class="filters" role="group" aria-label="Filter work">
          <button type="button" data-f="all" aria-pressed="true">all</button>
          <button type="button" data-f="astucemedia" aria-pressed="false">astucemedia</button>
          <button type="button" data-f="lucid" aria-pressed="false">lucid</button>
          <button type="button" data-f="disguise" aria-pressed="false">disguise</button>
          <button type="button" data-f="silver" aria-pressed="false">silver spoon</button>
        </div>
      </div>

      <div class="grid">

{indent(cards, 8)}

      </div>

      <!-- Closing call to action -->
      <div class="more-work">
        <div>
          <h2 class="serif">and lots more!</h2>
          <p>Reach out for stories from sets, LED walls, VR escapades, and other cool things.</p>
          <p>Or take a look at my <a href="/resume/" data-go="resume">expanded resume</a>.</p>
        </div>
        <div>
          <h2>Want More Mahe?</h2>
          <button type="button" class="btn" data-mplus>Subscribe to <span class="mplus">Mahe<b>e</b></span></button>
        </div>
      </div>
    </section>

    <!-- ====================================================================
         REEL TAB
         A still frame with a play button, centered on a dark stage. Pressing it
         swaps in the YouTube player (URL in data-src) and starts the reel;
         enablejsapi lets the script pause it when you switch tabs.
         ==================================================================== -->
    <section id="reel" class="reel-tab" role="tabpanel" aria-labelledby="t-reel" hidden>
      <button type="button" class="reel-poster" aria-label="Play Mahe Dewan's reel">
        <img src="https://i.ytimg.com/vi/9_QFtA0gWY0/maxresdefault.jpg" alt="" loading="lazy" decoding="async"
             onerror="if (!this.dataset.fb) {{ this.dataset.fb = 1; this.src = 'https://i.ytimg.com/vi/9_QFtA0gWY0/hqdefault.jpg'; }}">
        <span class="reel-play" aria-hidden="true">play reel</span>
      </button>
      <iframe hidden data-src="https://www.youtube-nocookie.com/embed/9_QFtA0gWY0?autoplay=1&amp;rel=0&amp;playsinline=1&amp;iv_load_policy=3&amp;enablejsapi=1"
              title="Mahe Dewan reel" allow="autoplay; accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen"
              referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    </section>

    <!-- ====================================================================
         RESUME TAB
         The buttons open the PDFs (files next to this page) in a new tab, where
         visitors view, save, or share them with their browser's own controls.
         The resume itself is generated from the same source as the CV.
         ==================================================================== -->
    <div class="resume-tools" id="resume-tools" hidden>
      <a class="pri" href="Mahe_Dewan_Resume.pdf" target="_blank" rel="noopener">resume <small>1 page (PDF)</small></a>
      <a href="Mahe_Dewan_CV.pdf" target="_blank" rel="noopener">CV <small>full (PDF)</small></a>
    </div>

    <section id="resume" class="page" role="tabpanel" aria-labelledby="t-resume" hidden>
{indent(rmain, 6)}
    </section>

  </main>

  <!-- ======================================================================
       FOOTER
       ====================================================================== -->
  <footer class="site-foot">
    <span class="logo-swap" role="img" aria-label="Mahe Dewan logo">
      <img class="logo logo-color" src="img/logo.webp" alt="" width="28" height="28" loading="lazy">
      <img class="logo logo-mono" src="img/logo-mono.webp" alt="" width="28" height="28" loading="lazy">
    </span>
    <a href="https://www.linkedin.com/in/mahedewan/" target="_blank" rel="noopener">linkedin</a>
    <a href="https://instagr.am/mahedewan" target="_blank" rel="noopener">instagram</a>
    <a href="mailto:mahedewan@gmail.com">mahedewan@gmail.com</a>
    <span class="c">© 2026 Mahe Dewan</span>
  </footer>

  <!-- Mahee pop-up, opened by both Subscribe buttons (expanded reviews and
       "Want More Mahe?") -->
  <dialog class="mplus-dialog" id="mplus" aria-labelledby="mplus-title">
    <button type="button" class="mplus-x" data-close aria-label="Close">×</button>
    <p class="mplus-kicker"><span class="mplus">Mahe<b>e</b></span></p>
    <h2 id="mplus-title">Get <span class="mplus">Mahe<b>e</b></span> By <span class="serif">Hiring Me</span>!</h2>
    <p class="mplus-sub">Includes expanded access to the reviewers, <span style="white-space:nowrap">up-and-coming</span> work, and <span class="serif">a gateway to the guy himself</span>.</p>
    <div class="mplus-actions">
      <a class="btn" href="mailto:mahedewan@gmail.com?subject=Mahee">email me</a>
      <a class="mplus-alt" href="/resume/" data-go="resume">see the resume</a>
    </div>
  </dialog>

  <!-- Video lightbox (filled in by script when a video card is clicked) -->
  <dialog class="lb" id="lb" aria-label="Video player">
    <div class="lb-frame"></div>
    <div class="lb-bar"><span class="lb-title"></span><button type="button" class="lb-close" autofocus>close</button></div>
  </dialog>

  <script type="module">
{indent(JS, 4)}
  </script>

  <!-- ======================================================================
       GENERATED DATA (no need to read past this point)
       Pixel-pulse templates: one per card, each holding a fine (64 wide)
       and coarse (24 wide) mosaic made of plain <i> cells.
       ====================================================================== -->
{indent(chr(10).join(FX_TEMPLATES), 2)}

</body>
</html>
'''

open(OUT, 'w', encoding='utf-8').write(page)   # the site at /

# The resume gets its own address: the same page, served at /resume/, with its
# own title and link-preview details. Script opens the resume tab from the path.
resume_page = (page
  .replace('<title>Mahe Dewan — Technical Artist &amp; Virtual Production</title>', '<title>Mahe Dewan — Resume</title>', 1)
  .replace('<meta property="og:title" content="Mahe Dewan — Technical Artist &amp; Virtual Production">', '<meta property="og:title" content="Mahe Dewan — Resume">', 1)
  .replace('<meta property="og:url" content="https://mahe-has-a.website/">', '<meta property="og:url" content="https://mahe-has-a.website/resume/">', 1))
assert resume_page != page
os.makedirs(os.path.dirname(OUT) + '/resume', exist_ok=True)
open(os.path.dirname(OUT) + '/resume/index.html', 'w', encoding='utf-8').write(resume_page)
print(len(page))
