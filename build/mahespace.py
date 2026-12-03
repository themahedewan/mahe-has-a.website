"""Builds the about page, /about (the "about" tab on the main site).

An about-me page styled closely on a 2006 social-network profile, rebranded
"MaheSpace" (own name, own logo, tagline "a place about Mahe"; no real
brand marks). It reuses the site's real content: the summary as "About me",
recent projects as blog entries and the Top 8, and the reviews as friends'
comments. Text still to be written is lorem ipsum.

It also has a working IM chat window: drag it by the title bar,
minimize it (button or double-click), close it, and reopen it from the tab
or the "Instant Message" link. Visitors' messages get canned replies.

The header carries the site's own work / resume / about tabs, drawn as
2006-style tabs, so it works as part of the site.

Run: python3 build/mahespace.py  -> about/index.html
"""
import os, html, datetime
from paths import SITE
e = html.escape

OUT = os.path.join(SITE, 'about', 'index.html')
URL = 'http://www.mahe-has-a.website/about'   # shared by the Invite / Forward to Friend emails
EMAIL = 'mahedewan@gmail.com'
CAREER_START = 2015   # first year working professionally; "N years experience" counts from here
LINKEDIN = 'https://linkedin.com/in/mahedewan'

# ---- Content (edit here). Lorem ipsum marks text still to be written. ----
HEADLINE = '":-)"'
INTERESTS = [
 ('General', 'Unreal Engine, Virtual Production, AR Graphics, Motion Capture, Live Broadcast, LED Walls, DMX, Real-Time Anything, Teaching, Mentoring, Hawaiian Shirts'),
 ('Music', 'Lorem ipsum, dolor sit amet, consectetur, adipiscing elit, sed do eiusmod'),
 ('Movies', 'Lorem ipsum, dolor sit, amet consectetur, adipiscing, elit sed do'),
 ('Television', 'Live sports and election night (from the control room). Iron Chef (from the set).'),
 ('Books', 'Lorem ipsum dolor, sit amet, consectetur adipiscing'),
 ('Heroes', 'Lorem ipsum, dolor sit amet'),
]
DETAILS = [
 ('Status', 'Lorem ipsum'),
 ('Here for', None),              # filled in below with the strikethrough joke
 ('Hometown', 'Lorem ipsum'),
 ('Zodiac Sign', 'Lorem'),
 ('Education', 'College grad'),
 ('Occupation', 'Unreal &amp; Virtual Production Specialist'),
]
SCHOOL = ('NYU Tandon School of Engineering', 'Brooklyn, NY', '2013 to 2017', 'Degree: BS, Integrated Digital Media')
COMPANIES = [
 ('Astucemedia', 'Virtual Production Lead (contract)', '2026 to Present'),
 ('Lucid', 'Pipeline Technical Director (contract)', '2025 to 2026'),
 ('disguise', 'Lead Unreal Technical Artist', '2022 to 2025'),
 ('Silver Spoon', 'Virtual Production Technical Director', '2019 to 2022'),
]
ABOUT_ME = ('Emmy Award-winning technical artist and creative technologist with 10+ years of Unreal Engine '
            'experience across real-time 3D, virtual production, motion capture, video games, broadcast, and AR graphics. '
            'Has led teams of artists and developers, established pipelines, and show-ran live productions for '
            'clients including CBS Sports, CBS News, NBC, Netflix, and Disney. Actively mentoring and teaching emerging '
            'artists, developers, and technologists.')
WHO_TO_MEET = ('Teams building something live, real-time, and slightly impossible. Producers who need someone on site who can '
               'fix it, explain it to the client, and teach the next person how it works. Interns with “stupid” questions. '
               '(They’re usually the good ones.)')

YT, VM = 'https://www.youtube.com/watch?v=', 'https://vimeo.com/'
# Projects shown on the page: key -> (title, still in img/, link). Links match
# the cards on the work page.
PROJ = {
 'cbs26':  ('CBS News · 2026 Midterms', 'cbs-news-2026-midterm-elections', 'https://www.newscaststudio.com/2026/11/05/cbs-news-2026-election-coverage-roundup/'),
 'nikon':  ('Nikon Studio Extreme', 'nikon-studio-extreme', YT + 'CjhQe-LAKFY'),
 'intuit': ('LA Clippers Scoreboard', 'intuit-dome-la-clippers-scoreboard', YT + 'yzO8jngs4qo'),
 'tudn':   ('TUDN Copa América + Olympics', 'tudn-copa-am-rica-paris-olympics', 'https://www.disguise.one/en/insights/news/disguise-powered-tudns-groundbreaking-virtual-coverage-copa-america-and-paris'),
 'nbc':    ('NBC Midterms', 'nbc-midterms', 'https://www.disguise.one/en/insights/news/disguise-creates-ar-version-of-washington-dc-for-msnbc-s-us-midterm-election-broadcast/'),
 'iron':   ('Iron Chef', 'netflix-iron-chef', 'https://www.sportsvideo.org/2022/06/13/silver-spoon-elevates-netflixs-iron-chef-revival-with-groundbreaking-technology/'),
 'sb':     ('Super Bowl LV', 'cbs-super-bowl-lv', YT + 'QHL0nHV23Fk'),
 'joji':   ('Joji 777', 'joji-777', 'https://pompandclout.com/process/joji-777-case-study/'),
 'woodkid':('Woodkid', 'woodkid-reactor', YT + 'q1RnoheRuDg'),
}
# "Latest Blog Entry": (project key, headline in 2006 blog voice)
BLOG = [('cbs26', 'CBS News 2026 Midterms - live AR all night in NYC!'),
        ('nikon', 'Nikon Studio Extreme @ CES 2025 - robots, weather, and fans!'),
        ('intuit', 'LA Clippers Scoreboard - 26 machines, two giant canvases'),
        ('tudn', 'TUDN Copa América + Paris Olympics virtual studio'),
        ('nbc', 'NBC Midterms - we won an Emmy!! :)')]
TOP8 = ['cbs26', 'nikon', 'intuit', 'nbc', 'iron', 'sb', 'joji', 'woodkid']

# Friends' comments = the site's reviews: (quote, who said it)
COMMENTS = [
 ("Oh Mahe? Yeah, I love that guy!", "former employers, current friends"),
 ("He made a huge difference in this project, not just in the work, but also on site vibes", "2026 project manager"),
 ("I honestly didn't feel scared to ask him stupid questions and that empowered me", "2023 intern"),
 ("Mahe's who I need to talk to the client to explain why something DIDN'T work. I get to explain why it did", "2023 supervisor"),
 ("Dang, I'm gonna miss him", "2025 coworker"),
 ("Well of course, the unreal help was essential, but he has an artistic eye and that helped save a lot of headache", "2025 creative director"),
 ("Is he still wearing Hawaiian shirts on set?", "2022 gaffer"),
 ("Thankfully, he wasn't scared to run camera when needed and that helped us out in some tight spots", "2024 booth presenter"),
]

# ---- Little 16px icons for the Contacting box (drawn, not copied) ----
IC = {
 'msg':   '<rect x="1" y="4" width="14" height="9" fill="#fff" stroke="#667"/><path d="M1 4l7 5 7-5" fill="none" stroke="#667"/>',
 'fwd':   '<rect x="1" y="6" width="9" height="7" fill="#fff" stroke="#667"/><path d="M8 4h5l-2-2M13 4l-2 2" fill="none" stroke="#c33" stroke-width="1.5"/>',
 'add':   '<circle cx="6" cy="5" r="3" fill="#ccc" stroke="#667"/><path d="M1 15c0-4 2-6 5-6s5 2 5 6z" fill="#ccc" stroke="#667"/><path d="M13 7v6M10 10h6" stroke="#393" stroke-width="2"/>',
 'fav':   '<path d="M1 5h5l1 1h8v8H1z" fill="#f4d47c" stroke="#a80"/><path d="M10 2l1 2h2l-1.5 1.3.6 2L10 6.2 7.9 7.3l.6-2L7 4h2z" fill="#e33"/>',
 'im':    '<circle cx="5" cy="5" r="2.5" fill="#bbb" stroke="#667"/><path d="M1 15c0-4 1.5-6 4-6s4 2 4 6z" fill="#bbb" stroke="#667"/><circle cx="11" cy="5" r="2.5" fill="#bbb" stroke="#667"/><path d="M7 15c0-4 1.5-6 4-6s4 2 4 6z" fill="#bbb" stroke="#667"/>',
 'block': '<circle cx="8" cy="8" r="6" fill="#fff" stroke="#c22" stroke-width="2"/><path d="M4 12l8-8" stroke="#c22" stroke-width="2"/>',
 'group': '<circle cx="7" cy="7" r="5.5" fill="#7ab" stroke="#356"/><path d="M2 7h10M7 1.5c-3 3-3 8 0 11M7 1.5c3 3 3 8 0 11" fill="none" stroke="#356" stroke-width=".8"/><circle cx="12" cy="12" r="3.5" fill="#e33"/><path d="M12 10v4M10 12h4" stroke="#fff" stroke-width="1.4"/>',
 'rank':  '<path d="M5 14V4M2 7l3-3 3 3" fill="none" stroke="#e73" stroke-width="2"/><path d="M11 2v10M8 9l3 3 3-3" fill="none" stroke="#38c" stroke-width="2"/>',
}
# Small helpers: an icon by name, and a link that opens in a new tab
def ic(k): return f'<svg viewBox="0 0 16 16" aria-hidden="true">{IC[k]}</svg>'
def ext(href, text): return f'<a href="{e(href)}" target="_blank" rel="noopener">{text}</a>'

# ---- Pieces of the page, built from the content above ----
interests = ''.join(f'<tr><td class="lab">{e(k)}</td><td>{e(v)}</td></tr>' for k, v in INTERESTS)
details = ''.join(f'<tr><td class="lab">{e(k)}:</td><td>' + ('Networking, <s>Dating</s> Hiring' if v is None else v) + '</td></tr>' for k, v in DETAILS)
companies = ''.join(f'<tr><td><b>{e(c)}</b><br>{e(r)}</td><td class="yrs">{e(y)}</td></tr>' for c, r, y in COMPANIES)
blog = ''.join(f'<p>{e(t)} (<b>{ext(PROJ[k][2], "view more")}</b>)</p>' for k, t in BLOG)
top8 = ''.join(
    '<li>' + ext(PROJ[k][2], e(PROJ[k][0])) + '<br>' +
    ext(PROJ[k][2], '<img src="img/' + PROJ[k][1] + '.webp" alt="" loading="lazy">') + '</li>'
    for k in TOP8)
# Blank profile picture for every commenter (no real faces)
AVATAR = ('<svg viewBox="0 0 90 90" aria-hidden="true"><rect width="90" height="90" fill="#eee"/>'
          '<circle cx="45" cy="34" r="16" fill="#bbb"/><path d="M14 90c3-20 16-30 31-30s28 10 31 30z" fill="#bbb"/></svg>')
comments = ''.join(
    f'<tr><td class="who"><a href="/">{e(w)}</a>{AVATAR}</td><td class="txt"><b class="when"></b><p>{e(q)}</p></td></tr>'
    for q, w in COMMENTS)

# Rows for the "UNDER CONSTRUCTION" overlay: each row is UNDER_CONSTRUCTION_ repeated
# (twice the length needed, for a seamless loop)
UC_ROWS = ''.join('<div class="uc-row">' + 'UNDER_CONSTRUCTION_' * 16 + '</div>' for _ in range(16))


page = f'''<!DOCTYPE html>
<!--
  Mahe Dewan · about (MaheSpace edition)
  ======================================
  An about page styled closely on a 2006 social-network profile: fixed
  800px layout, Verdana, blue and orange boxes, a Top 8, friends' comments,
  and an IM chat window (drag by its title bar, minimize, close; reopen
  from "Instant Message" or the IM tab). Published at /about; the header
  carries the site's work / resume / about tabs.
  Generated by mahespace.py; edit the content lists there and rebuild.
-->
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=820">
  <meta name="description" content="About Mahe Dewan, Emmy Award-winning technical artist and virtual production specialist. In your extended network since 2006.">
  <meta property="og:title" content="About Mahe">
  <meta property="og:image" content="https://mahe-has-a.website/img/og-logo.jpg">
  <meta property="og:url" content="https://mahe-has-a.website/about/">
  <meta name="twitter:card" content="summary_large_image">
  <base href="/">
  <title>About Mahe</title>
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="img/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<style>
/* ---- Page ---- */
body{{margin:0;background:#e5e5e5;font-family:Verdana,Geneva,Arial,sans-serif;font-size:12px;color:#000}}
a{{color:#003399;text-decoration:none}}
a:hover{{text-decoration:underline}}
.wrap{{width:800px;margin:0 auto;background:#fff;padding-bottom:10px}}

/* ---- Header band + nav strip ---- */
.top{{background:#003399;height:78px;display:flex;align-items:center;justify-content:space-between;padding:0 12px}}
.topr{{align-self:stretch;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-end;padding-top:8px}}
.brand{{color:#fff;text-decoration:none;display:flex;align-items:center;gap:7px}}
.brand:hover{{text-decoration:none}}
.brand img{{height:38px}}
.brand b{{font:bold 28px/1 Arial,Helvetica,sans-serif;letter-spacing:-1px}}
.brand small{{display:block;font:11px Arial,sans-serif;color:#bcd;margin-top:3px;letter-spacing:0}}
.srch{{color:#fff;font-size:10px;text-align:right}}
.srch form{{display:flex;gap:4px;align-items:center;justify-content:flex-end}}
.srch input[type=text]{{font:11px Verdana,sans-serif;width:160px;padding:1px 2px;border:1px solid #7f9db9}}
.srch button{{font:11px Verdana,sans-serif;padding:0 6px}}
.srch .help{{margin-left:10px}}
.srch .help a{{color:#fff}}
/* Site tabs: glossy rounded-top tabs resting on the menu bar below */
.sitetabs{{display:flex;gap:3px}}
.sitetabs a{{display:block;padding:5px 16px 4px;font:bold 12px Arial,Helvetica,sans-serif;color:#dfe9fb;text-decoration:none;border:1px solid #6f95d6;border-bottom:0;border-radius:6px 6px 0 0;background:linear-gradient(#4f7fd0,#2552ad)}}
.sitetabs a:hover{{color:#fff;background:linear-gradient(#6a94dd,#3463bf);text-decoration:none}}
.sitetabs a[aria-current]{{color:#fff;background:#7aa7d9;border-color:#9cbfe8;text-shadow:0 1px #3d6aa8;padding-bottom:5px;margin-bottom:-1px}}
/* The light blue bar under the header: now just a strip for the tabs to rest on */
.nav{{background:linear-gradient(#7aa7d9,#5b8ccc);border-top:1px solid #9cbfe8;border-bottom:1px solid #3d6aa8;height:10px}}

/* ---- Columns ---- */
.cols{{display:flex;justify-content:space-between;padding:12px 10px 0 28px}}
.left{{width:302px}}
.right{{width:434px}}

/* Name card */
.name{{font-size:17px;font-weight:bold;margin:2px 0 8px}}
.idcard{{display:flex;gap:14px;margin:0 0 16px}}
/* Photo carousel (see the markup and script) */
.ig{{width:170px;flex:none}}
.ig-view{{width:170px;height:170px;overflow:hidden;background:#000}}
.ig-track{{display:flex;transition:transform .55s ease}}
.ig-track img{{width:170px;height:170px;flex:none;object-fit:cover;display:block}}
.ig-dots{{display:flex;justify-content:center;gap:5px;margin-top:6px}}
.ig-dots button{{appearance:none;border:0;padding:0;width:6px;height:6px;border-radius:50%;background:#c7c7c7;cursor:pointer}}
.ig-dots button[aria-selected=true]{{background:#3897f0}}
@media (prefers-reduced-motion:reduce){{.ig-track{{transition:none}}}}
.idcard .facts{{font-size:12px;line-height:1.3}}
.online{{display:flex;align-items:center;gap:3px;color:#33a333;font-size:10px;margin:14px 0}}
.online svg{{width:10px;height:14px}}
.online svg{{animation:wave 1s steps(2,start) infinite}}
@keyframes wave{{50%{{transform:translateY(-1px)}}}}

/* Blue-header boxes (left) */
.box{{border:1px solid #6699cc;margin:0 0 18px}}
.box h3{{margin:0;background:#6699cc;color:#fff;font-size:12px;font-weight:bold;padding:2px 0 2px 18px}}
.contact ul{{list-style:none;margin:0;padding:10px 6px 8px 12px;display:grid;grid-template-columns:1fr 1fr;gap:10px 4px}}
.contact li{{display:flex;align-items:center;gap:6px;font-size:11px}}
.contact svg{{width:18px;height:18px;flex:none}}
.contact button{{appearance:none;border:0;background:none;padding:0;font:inherit;color:#003399;cursor:pointer}}
.contact button:hover{{text-decoration:underline}}
table{{border-collapse:separate;border-spacing:3px;width:100%;font-size:12px}}
td{{vertical-align:top;padding:4px}}
td.lab{{background:#b1d0f0;color:#336699;font-weight:bold;width:96px}}
.tbl td:not(.lab){{background:#d5e8fb}}
.yrs{{white-space:nowrap;width:96px;color:#333}}

/* Right column */
.network a{{text-decoration:underline}}
.network{{border:2px solid #333;margin:0 0 14px;padding:24px 0;text-align:center;font-size:17px;font-weight:bold}}
.blog h3{{font-size:12px;margin:0 0 12px}}
.blog p{{margin:0 0 12px;line-height:1.35}}
.blog .all{{font-weight:bold}}
.obox{{margin:18px 0}}
.obox h3{{margin:0 0 6px;background:#ffcc99;color:#ff6600;font-size:12px;font-weight:bold;padding:2px 0 2px 12px}}
.obox .in{{padding:0 4px}}
.blurb h4{{color:#ff6600;font-size:12px;margin:8px 0 4px}}
.blurb p{{margin:0 0 12px;line-height:1.4}}
.friends .count{{margin:6px 0 10px;font-weight:bold}}
.friends .count span{{color:#ff6600}}
.top8{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px 4px;text-align:center}}
.top8 a{{font-size:11px}}
.top8 img{{width:90px;height:90px;object-fit:cover;margin-top:3px}}
.viewall{{text-align:right;font-size:11px;font-weight:bold;margin:10px 0 0}}
.cmt .count{{margin:6px 0 8px;font-weight:bold}}
.cmt table{{border-spacing:0 2px}}
.cmt td.who{{width:110px;background:#ffcc99;text-align:center;font-size:11px}}
.cmt td.who a{{display:block;margin:0 0 4px}}
.cmt td.who svg{{width:80px;height:80px}}
.cmt td.txt{{background:#f9e5d2;padding:6px 8px}}
.cmt .when{{display:block;margin:0 0 6px;font-size:11px}}
.cmt p{{margin:0;line-height:1.4}}

.foot{{text-align:center;font-size:10px;margin:24px 10px 6px;padding-top:12px;border-top:1px solid #ccc}}
.foot p{{margin:6px 0 0;color:#666}}

/* ---- "UNDER CONSTRUCTION" overlay ----
   Faint diagonal rows of repeating text over the whole page, very 2006.
   Fixed to the window (the page scrolls underneath), ignores clicks
   (pointer-events:none), and sits under the IM window so chat stays clear.
   Each row holds the phrase twice over, so sliding it by exactly half its
   width loops seamlessly; every other row drifts the other way. */
.uc{{position:fixed;inset:0;z-index:40;overflow:hidden;pointer-events:none}}
.uc-rows{{position:absolute;left:-50%;top:-50%;width:200%;height:200%;display:flex;flex-direction:column;justify-content:space-around;transform:rotate(-18deg)}}
.uc-row{{white-space:nowrap;font:400 46px/1 Arial,Helvetica,sans-serif;letter-spacing:.02em;color:rgba(255,102,0,.13);animation:uc 60s linear infinite}}
.uc-row:nth-child(even){{animation-direction:reverse;color:rgba(0,51,153,.1)}}
@keyframes uc{{to{{transform:translateX(-50%)}}}}
@media (prefers-reduced-motion:reduce){{.uc-row{{animation:none}}}}

/* ---- IM chat window (XP-style) ---- */
/* Drawn at 90% size: scaled from its top-left corner, so dragging and
   placement (which use the on-screen size) stay accurate */
.im{{position:fixed;z-index:50;transform:scale(.9);transform-origin:0 0;width:376px;font:12px Tahoma,Verdana,sans-serif;background:#fff;border:1px solid #0831d9;border-radius:7px 7px 0 0;box-shadow:2px 3px 10px rgba(0,0,0,.35)}}
.im[hidden]{{display:none}}
.im-title{{display:flex;align-items:center;gap:6px;height:28px;padding:0 4px 0 6px;border-radius:6px 6px 0 0;color:#fff;font-weight:bold;font-size:13px;
  background:linear-gradient(#3d95ff 0%,#0a62e8 12%,#0a5bdc 50%,#0750d0 88%,#0844b8 100%);cursor:move;user-select:none;touch-action:none;text-shadow:1px 1px #0a2a7a}}
.im-title .t{{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.im-title svg{{width:16px;height:16px}}
.im-btn{{appearance:none;width:22px;height:22px;border:1px solid #fff;border-radius:3px;color:#fff;font:bold 13px/1 Tahoma,sans-serif;cursor:pointer;display:grid;place-items:center;padding:0;
  background:linear-gradient(#5ca2ff,#2a6fe4)}}
.im-btn.x{{background:linear-gradient(#f08c6a,#d7471c)}}
.im-btn:hover{{filter:brightness(1.12)}}
.im-menu{{display:flex;gap:14px;align-items:center;padding:3px 8px;border-bottom:1px solid #d5dce8;font-size:12px}}
.im-menu .blk{{margin-left:auto;width:14px;height:14px}}
.im-who{{display:flex;gap:10px;padding:6px 8px 4px;position:relative}}
.im-who img{{width:54px;height:54px;object-fit:cover;object-position:50% 20%;border:2px solid #f7a35c}}
.im-who .nm{{color:#e8761c;font-weight:bold;display:flex;align-items:center;gap:5px}}
.im-who .nm i{{width:7px;height:7px;border-radius:50%;background:#3c3;display:inline-block}}
.im-who .links{{position:absolute;left:72px;bottom:6px;font-size:11px;color:#666}}
.im-who .links a{{color:#003399;margin:0 3px}}
.im-log{{height:150px;overflow-y:scroll;margin:0 6px;border:1px solid #9db3d6;padding:2px 5px;font:12px Arial,sans-serif;line-height:1.3}}
.im-log p{{margin:0}}
.im-log .me{{color:#e8761c;font-weight:bold}}
.im-log .you{{color:#1b3fbf;font-weight:bold}}
.im-tools{{display:flex;align-items:center;gap:4px;padding:5px 6px}}
.im-tools select{{font:11px Tahoma,sans-serif;height:20px}}
.im-tools .tb{{appearance:none;border:1px solid transparent;background:none;width:22px;height:20px;cursor:pointer;font:13px "Times New Roman",serif;padding:0;border-radius:2px}}
.im-tools .tb:hover{{border-color:#9db3d6;background:#eef3fb}}
.im-tools .tb[aria-pressed=true]{{border-color:#6a8cc7;background:#dce7f7}}
.im-in{{display:block;width:calc(100% - 12px);margin:0 6px;height:46px;resize:none;border:1px solid #9db3d6;font:12px Arial,sans-serif;padding:3px 5px;box-sizing:border-box}}
.im-foot{{display:flex;justify-content:flex-end;padding:6px}}
.im-send{{font:11px Tahoma,sans-serif;padding:3px 22px;border:1px solid #003c74;border-radius:3px;background:linear-gradient(#fff,#ece9d8);cursor:pointer}}
.im-send:hover{{box-shadow:inset 0 0 0 1px #f8b53c}}
.im.min .im-body{{display:none}}
.im-tab{{position:fixed;right:12px;bottom:0;z-index:49;font:bold 12px Tahoma,sans-serif;color:#fff;border:1px solid #0831d9;border-bottom:0;border-radius:6px 6px 0 0;padding:6px 12px;cursor:pointer;
  background:linear-gradient(#3d95ff,#0750d0);display:none;align-items:center;gap:6px}}
.im-tab.on{{display:flex}}
.im-tab svg{{width:14px;height:14px}}
</style>
</head>
<body>
<div class="wrap">
  <!-- ===== Header ===== -->
  <div class="top">
    <a class="brand" href="/"><img src="img/logo.webp" alt=""><b>About Mahe<small>a place about Mahe</small></b></a>
    <div class="topr">
      <div class="srch">
        <form action="https://www.google.com/search" target="_blank">
          <span>Search:</span><input type="text" name="q" value="Mahe Dewan" aria-label="Search"><button type="submit">Search</button>
          <span class="help"><a href="/" id="signout">SignOut</a></span>
        </form>
      </div>
      <!-- The main site's tabs, 2006 style: they sit on the blue menu bar, and the
           current one (about) is the same color as the bar so they join up -->
      <nav class="sitetabs" aria-label="Site">
        <a href="/">work</a><a href="/resume/">resume</a><a href="/about/" aria-current="page">about</a>
      </nav>
    </div>
  </div>
  <div class="nav" aria-hidden="true"></div>

  <div class="cols">
    <!-- ===== Left column ===== -->
    <div class="left">
      <h1 class="name">Mahe</h1>
      <div class="idcard">
        <!-- Photo carousel: square photos that slide over every 5 seconds, with
             dots underneath, like an early Instagram post. The first photo is
             repeated at the end so the loop back to it is a seamless slide. -->
        <div class="ig" id="ig">
          <div class="ig-view"><div class="ig-track" id="ig-track">
            <img src="img/about-1.webp" alt="Mahe Dewan, lit in red"><img src="img/about-2.webp" alt="Mahe in a hand-painted denim jacket" loading="lazy"><img src="img/about-3.webp" alt="Mahe crouching beside a small dog at night" loading="lazy"><img src="img/about-1.webp" alt="" aria-hidden="true">
          </div></div>
          <div class="ig-dots" role="tablist" aria-label="Photos"><button type="button" aria-label="Photo 1" aria-selected="true"></button><button type="button" aria-label="Photo 2"></button><button type="button" aria-label="Photo 3"></button></div>
        </div>
        <div class="facts">
          {HEADLINE}<br><br>
          New Media Artist<br>
          Creative Techie<br>
          Photog<br>
          <span id="years">{datetime.date.today().year - CAREER_START}</span> years experience<br>
          Brooklyn, NY
          <div class="online"><svg viewBox="0 0 10 14" aria-hidden="true"><circle cx="5" cy="2.5" r="2.2" fill="#f60"/><path d="M1 13l1.5-6H1l1-3h6l1 3H7.5L9 13H6.5L5 9l-1.5 4z" fill="#f60"/></svg>Online (probably) Now!</div>
          Last Login:<br><span id="lastlogin"></span>
        </div>
      </div>

      <div class="box contact">
        <h3>Contacting Mahe</h3>
        <ul>
          <li>{ic('msg')}<a href="mailto:{EMAIL}">Send Message</a></li>
          <li>{ic('fwd')}<a href="mailto:?subject=Check%20out%20Mahe&body={URL}">Forward to Friend</a></li>
          <li>{ic('add')}{ext(LINKEDIN, 'Add to Friends')}</li>
          <li>{ic('fav')}<a href="Mahe_Dewan_Resume.pdf" target="_blank">Add to Favorites</a></li>
          <li>{ic('im')}<button type="button" id="open-im">Instant Message</button></li>
          <li>{ic('block')}<button type="button" id="block">Block User</button></li>
          <li>{ic('group')}<a href="/resume/">Add to Group</a></li>
          <li>{ic('rank')}<a href="/">Rank User</a></li>
        </ul>
      </div>

      <div class="box"><h3>Mahe’s Interests</h3><table class="tbl">{interests}</table></div>
      <div class="box"><h3>Mahe’s Details</h3><table class="tbl">{details}</table></div>
      <div class="box"><h3>Mahe’s Schools</h3><table class="tbl"><tr><td style="background:#d5e8fb"><b>{e(SCHOOL[0])}</b><br>{e(SCHOOL[1])}<br>{e(SCHOOL[3])}</td><td class="yrs" style="background:#d5e8fb">{e(SCHOOL[2])}</td></tr></table></div>
      <div class="box"><h3>Mahe’s Companies</h3><table class="tbl comp">{companies.replace('<td', '<td style="background:#d5e8fb"')}</table></div>
    </div>

    <!-- ===== Right column ===== -->
    <div class="right">
      <div class="network">Mahe is in your extended {ext(LINKEDIN, "network")}</div>

      <div class="blog">
        <h3>Mahe’s Latest Blog Entry [<a href="/">Subscribe to this Blog</a>]</h3>
        {blog}
        <p class="all">[<a href="/">View All Blog Entries</a>]</p>
      </div>

      <div class="obox blurb">
        <h3>Mahe’s Blurbs</h3>
        <div class="in">
          <h4>About me:</h4><p>{e(ABOUT_ME)}</p>
          <h4>Who I’d like to meet:</h4><p>{e(WHO_TO_MEET)}</p>
        </div>
      </div>

      <div class="obox friends" id="music">
        <h3>Mahe’s Friend Space</h3>
        <div class="in">
          <p class="count">Mahe has <span>8</span> friends.</p>
          <ul class="top8">{top8}</ul>
          <p class="viewall">View All of Mahe’s Friends</p>
        </div>
      </div>

      <div class="obox cmt">
        <h3>Mahe’s Friends Comments</h3>
        <div class="in">
          <p class="count">Displaying <span style="color:#ff6600">{len(COMMENTS)}</span> of <span style="color:#ff6600">{len(COMMENTS)}</span> comments ( <a href="mailto:{EMAIL}?subject=From%20Your%20Website%E2%80%A6">Add Comment</a> )</p>
          <table>{comments}</table>
        </div>
      </div>
    </div>
  </div>

  <div class="foot">
    <a href="/about/">About</a> | <a href="/">Work</a> | <a href="/resume/">Resume</a> | <a href="mailto:{EMAIL}">Contact Mahe</a> | {ext(LINKEDIN, 'LinkedIn')}
    <p>© 2003-2026 About Mahe. All Rights Reserved. (Not really. It’s mahe-has-a.website.)</p>
  </div>
</div>

<!-- ===== "UNDER CONSTRUCTION" overlay (decorative, see CSS) ===== -->
<div class="uc" aria-hidden="true"><div class="uc-rows">{UC_ROWS}</div></div>

<!-- ===== IM chat window ===== -->
<section class="im" id="im" role="dialog" aria-label="IM chat with mahe">
  <div class="im-title" id="im-drag">
    <svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="5" cy="5" r="3" fill="#fff"/><path d="M0 15c0-5 2-7 5-7s5 2 5 7z" fill="#fff"/><circle cx="11" cy="5" r="3" fill="#cde"/><path d="M8 15c0-4 1-7 3-7s5 2 5 7z" fill="#cde"/></svg>
    <span class="t">mahe - IM</span>
    <button class="im-btn" id="im-min" type="button" aria-label="Minimize">_</button>
    <button class="im-btn x" id="im-close" type="button" aria-label="Close">X</button>
  </div>
  <div class="im-body">
    <div class="im-menu"><span>File</span><span>Edit</span>
      <svg class="blk" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6" fill="#fff" stroke="#d22" stroke-width="2"/><path d="M4 12l8-8" stroke="#d22" stroke-width="2"/></svg></div>
    <div class="im-who">
      <img src="img/mahe.webp" alt="">
      <span class="nm"><i></i>mahe</span>
      <span class="links"><a href="#" id="im-top">View Profile</a>| <a href="mailto:{EMAIL}">Send Mail</a>| <a href="mailto:{EMAIL}?subject=From%20Your%20Website%E2%80%A6">Comment</a></span>
    </div>
    <div class="im-log" id="im-log" aria-live="polite">
      <p><span class="me">mahe:</span> woo!</p><p><span class="you">you:</span> woo!</p>
      <p><span class="me">mahe:</span> woo!</p><p><span class="you">you:</span> woo!</p>
      <p><span class="me">mahe:</span> hey!! thx 4 stopping by my page :)</p>
      <p><span class="me">mahe:</span> say hi, or <a href="mailto:{EMAIL}">email me</a> 4 real</p>
    </div>
    <div class="im-tools">
      <select id="im-font" aria-label="Font"><option>Arial</option><option>Comic Sans MS</option><option>Times New Roman</option><option>Verdana</option><option>Courier New</option></select>
      <select id="im-size" aria-label="Size"><option>10</option><option selected>12</option><option>14</option><option>18</option></select>
      <button class="tb" id="im-b" type="button" aria-pressed="false" style="font-weight:bold">B</button>
      <button class="tb" id="im-i" type="button" aria-pressed="false" style="font-style:italic">I</button>
      <button class="tb" id="im-u" type="button" aria-pressed="false" style="text-decoration:underline">U</button>
      <button class="tb" id="im-c" type="button" aria-label="Text color" style="font-weight:bold;border-bottom:3px solid #000">A</button>
      <button class="tb" id="im-smile" type="button" aria-label="Insert smiley">☺</button>
    </div>
    <textarea class="im-in" id="im-in" aria-label="Message"></textarea>
    <div class="im-foot"><button class="im-send" id="im-send" type="button">SEND</button></div>
  </div>
</section>
<button class="im-tab" id="im-tab" type="button"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="5" cy="5" r="3" fill="#fff"/><path d="M0 15c0-5 2-7 5-7s5 2 5 7z" fill="#fff"/></svg>IM</button>

<script>
(() => {{
  // Last Login is always today, in the visitor's own local date, like he never logs off
  const d = new Date();
  // Years of experience: this year minus the year he started working professionally
  document.getElementById('years').textContent = d.getFullYear() - {CAREER_START};
  document.getElementById('lastlogin').textContent = (d.getMonth() + 1) + '/' + d.getDate() + '/' + d.getFullYear();
  // Comment dates: spread back from today so they look fresh
  document.querySelectorAll('.cmt .when').forEach((el, i) => {{
    const t = new Date(Date.now() - (i * 3 + 1) * 86400000 - i * 3600e3 * 5);
    el.textContent = t.toLocaleString('en-US', {{month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit'}});
  }});

  // ---- SignOut: just goes back where they came from (or to the work page) ----
  document.getElementById('signout').addEventListener('click', (ev) => {{
    if (history.length > 1) {{
      ev.preventDefault(); history.back();
      setTimeout(() => {{ location.href = '/'; }}, 600);   // if there was nothing to go back to
    }}
  }});

  // ---- Photo carousel: hold each photo 5s, then slide to the next ----
  {{
    const track = document.getElementById('ig-track'), dots = [...document.querySelectorAll('.ig-dots button')];
    const N = dots.length, W = 170;
    let i = 0, timer;
    const show = (n, animate = true) => {{
      i = n; track.style.transition = animate ? '' : 'none';
      track.style.transform = `translateX(${{-i * W}}px)`;
      dots.forEach((d, k) => d.setAttribute('aria-selected', k === i % N));
    }};
    // After sliding onto the repeated first photo, jump back to the real one unseen
    track.addEventListener('transitionend', () => {{ if (i === N) show(0, false); }});
    const next = () => {{
      if (i >= N) {{ show(0, false); track.offsetWidth; }}   // safety net if transitionend was missed
      show(matchMedia('(prefers-reduced-motion: reduce)').matches ? (i + 1) % N : i + 1);
    }};
    const start = () => {{ clearInterval(timer); timer = setInterval(next, 5000); }};
    dots.forEach((d, k) => d.addEventListener('click', () => {{ show(k); start(); }}));
    start();
  }}

  // ---- IM window: drag, minimize, close, reopen ----
  const im = document.getElementById('im'), bar = document.getElementById('im-drag'), tab = document.getElementById('im-tab');
  const place = (x, y) => {{
    const r = im.getBoundingClientRect(), w = r.width, h = r.height;   // on-screen (scaled) size
    x = Math.max(0, Math.min(innerWidth - w, x)); y = Math.max(0, Math.min(innerHeight - 28, y));
    im.style.left = x + 'px'; im.style.top = y + 'px';
  }};
  // Start over the right column, a little way down, like the screenshot
  const startPos = () => {{
    const wrap = document.querySelector('.wrap').getBoundingClientRect();
    place(wrap.left + 380, Math.min(250, innerHeight - im.offsetHeight - 10));
  }};
  startPos();
  let dx = 0, dy = 0, dragging = false;
  bar.addEventListener('pointerdown', (ev) => {{
    if (ev.target.closest('button')) return;
    dragging = true; bar.setPointerCapture(ev.pointerId);
    const r = im.getBoundingClientRect(); dx = ev.clientX - r.left; dy = ev.clientY - r.top;
  }});
  bar.addEventListener('pointermove', (ev) => {{ if (dragging) place(ev.clientX - dx, ev.clientY - dy); }});
  bar.addEventListener('pointerup', () => {{ dragging = false; }});
  bar.addEventListener('dblclick', (ev) => {{ if (!ev.target.closest('button')) im.classList.toggle('min'); }});
  addEventListener('resize', () => place(im.offsetLeft, im.offsetTop));

  const minBtn = document.getElementById('im-min');
  minBtn.addEventListener('click', () => {{
    im.classList.toggle('min');
    minBtn.setAttribute('aria-label', im.classList.contains('min') ? 'Restore' : 'Minimize');
    place(im.offsetLeft, im.offsetTop);
  }});
  const open = () => {{
    im.hidden = false; im.classList.remove('min'); tab.classList.remove('on');
    place(im.offsetLeft, im.offsetTop); document.getElementById('im-in').focus();
  }};
  document.getElementById('im-close').addEventListener('click', () => {{ im.hidden = true; tab.classList.add('on'); }});
  tab.addEventListener('click', open);
  document.getElementById('open-im').addEventListener('click', open);
  document.getElementById('im-top').addEventListener('click', (ev) => {{ ev.preventDefault(); scrollTo({{top: 0, behavior: 'smooth'}}); }});
  document.getElementById('block').addEventListener('click', () => {{
    open(); say('me', 'u can’t block me, i’m in ur extended network :P');
  }});

  // ---- Chat: formatting toolbar + canned replies ----
  const log = document.getElementById('im-log'), input = document.getElementById('im-in');
  const style = {{font: 'Arial', size: 12, b: false, i: false, u: false, color: '#000'}};
  const COLORS = ['#000', '#c00', '#06c', '#090', '#909', '#f60'];
  const applyInput = () => {{
    input.style.fontFamily = style.font; input.style.fontSize = style.size + 'px';
    input.style.fontWeight = style.b ? 'bold' : ''; input.style.fontStyle = style.i ? 'italic' : '';
    input.style.textDecoration = style.u ? 'underline' : ''; input.style.color = style.color;
  }};
  document.getElementById('im-font').addEventListener('change', (ev) => {{ style.font = ev.target.value; applyInput(); }});
  document.getElementById('im-size').addEventListener('change', (ev) => {{ style.size = +ev.target.value; applyInput(); }});
  ['b', 'i', 'u'].forEach((k) => {{
    const btn = document.getElementById('im-' + k);
    btn.addEventListener('click', () => {{ style[k] = !style[k]; btn.setAttribute('aria-pressed', style[k]); applyInput(); input.focus(); }});
  }});
  const cBtn = document.getElementById('im-c');
  cBtn.addEventListener('click', () => {{
    style.color = COLORS[(COLORS.indexOf(style.color) + 1) % COLORS.length];
    cBtn.style.borderBottomColor = style.color; applyInput(); input.focus();
  }});
  document.getElementById('im-smile').addEventListener('click', () => {{ input.value += ' :)'; input.focus(); }});

  function say(who, text, fmt) {{
    const p = document.createElement('p'), n = document.createElement('span'), t = document.createElement('span');
    n.className = who; n.textContent = (who === 'me' ? 'mahe' : 'you') + ':';
    t.textContent = ' ' + text;
    if (fmt) Object.assign(t.style, {{fontFamily: fmt.font, fontSize: fmt.size + 'px', fontWeight: fmt.b ? 'bold' : '', fontStyle: fmt.i ? 'italic' : '', textDecoration: fmt.u ? 'underline' : '', color: fmt.color}});
    p.append(n, t); log.append(p); log.scrollTop = log.scrollHeight;
  }}
  const REPLIES = ['woo!', 'lol', 'brb, rendering...', 'omg same', 'haha totally', 'gtg, on set. email me? mahedewan@gmail.com', ':)'];
  let r = 0;
  function send() {{
    const text = input.value.trim(); if (!text) return;
    say('you', text, {{...style}}); input.value = '';
    setTimeout(() => say('me', REPLIES[r++ % REPLIES.length]), 700 + Math.random() * 900);
  }}
  document.getElementById('im-send').addEventListener('click', send);
  input.addEventListener('keydown', (ev) => {{ if (ev.key === 'Enter' && !ev.shiftKey) {{ ev.preventDefault(); send(); }} }});
}})();
</script>
</body>
</html>
'''
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(page)
print(len(page))
