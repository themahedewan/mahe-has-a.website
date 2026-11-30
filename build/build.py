"""Builds the full resume as one HTML page: Mahe_Dewan_Resume.html.

That one file feeds three things:
  - the "resume" tab on the website (site.py lifts its <main> and styles),
  - the CV PDF (pdfs.py prints it on US Legal, 2 pages, "earlier experience" open),
  - a standalone page you can open in a browser.
So the website resume and the CV can never drift apart.

The one-page Letter resume is a separate, shorter build (one.py) with its own
condensed bullet text. The summary paragraph appears in both files: keep them
identical (the website takes its summary from one.py).

Writing rules used throughout the copy: real tools, titles, and numbers only
(nothing invented), Oxford commas, and "(contract)" shown only for the two
contract roles.
"""
import re, os
from paths import OUT_DIR   # also switches into build/ so the inputs open by name

# Fonts, as ready-made @font-face CSS with the font files embedded (base64),
# so the page and PDFs need no font server:
#   ff.css  Schibsted Grotesk 400/500/600/700, latin + latin-ext
#           (from @fontsource/schibsted-grotesk 5.3.0, SIL Open Font License)
#   ys.css  Young Serif 400, latin only (from @fontsource/young-serif 5.3.0, OFL),
#           plus the rules that set the accent phrases in it: "specialist",
#           "Brooklyn, NY", and the closing lines; the location is also
#           lightened a touch and the serif lightly letter-spaced.
ff=open('ff.css').read()
ys=open('ys.css').read()

# ---------------------------------------------------------------- roles -----

def job(title,co,dates,bullets,note=''):
    """One role: title @ company, dates on the right, bullets below.

    `note` (Contract, Full-time, ...) is kept in the data for reference but
    is not printed: only Astucemedia and Lucid get a "(contract)" label,
    decided by company name below.
    """
    li=''.join('<li>%s</li>\n'%b for b in bullets)
    # Only Astucemedia and Lucid show an employment label, "(contract)"
    n=' <span class="meta">(contract)</span>' if co in ('Astucemedia','Lucid') else ''
    jid='job-'+re.sub(r'[^a-z0-9]+','-',co.lower()).strip('-')   # anchor for links from the site's company cards
    return f'''<article class="job" id="{jid}">
<h3>{title} <span class="co">@ {co}</span>{n}</h3>
<p class="dates">{dates}</p>
<ul>
{li}</ul>
</article>
'''

# Recent roles: always visible, newest first.
jobs=''
jobs+=job('Virtual Production Lead','Astucemedia','Jul 2026 – Present',[
 'Lead Unreal Engine and Pixotope virtual environment and AR graphics for CBS News’ 2026 Midterm Elections coverage, including election maps, race boards, seating charts, and data visualizations.',
 'Integrate Unreal scenes into the Pixotope production workflow: rendering, compositing, scene management, broadcast output configuration, and camera tracking.',
 'Validate performance, quality, and broadcast standards through testing and optimization; support rehearsals, readiness reviews, and live production.',
 'Handle installation, integration, and production support at the client’s New York City facilities.'],'Contract')
jobs+=job('Pipeline Technical Director','Lucid','Sep 2025 – May 2026',[
 'Created standards for multi-layered real-time content scenes using multiple Unreal Engine instances and SMPTE 2110 workflows.',
 'Led QA and accelerated development of in-house open-source control software, working with a team of three.',
 'Configured CI/CD pipelines using custom Python-assisted tools triggered by Perforce; set optimization and source control standards and trained new artists.',
 'Integrated LLMs (primarily Claude) into the pipeline: AI agents for IT automation, Python scripting support, and experimental Unreal MCP tools that read Blueprints to generate documentation.'],'Contract')
jobs+=job('Lead Unreal Technical Artist','Disguise','Jun 2022 – Sep 2025',[
 'Led a team of six artists and partnered with developers to deliver real-time virtual studios, virtual production sets, and broadcast graphics.',
 'Project lead and creator of Nikon Studio Extreme at CES 2025: an AR booth (about 12,000 visitors) with real DMX lighting and a DMX-controlled fan, plus the participant teleprompter script.',
 'Technical director on the Intuit Dome LA Clippers scoreboard, from research through on-site installation.',
 'Delivered real-time graphics for NBC’s 2022 Midterm Elections coverage (about 10 million viewers), earning a News Emmy Award for technical excellence as a named recipient.',
 'Supported TUDN’s Olympics coverage with virtual sets, remote Stype setup, and video I/O validation.',
 'Built Unreal Engine automation and interactive systems on proprietary technologies, integrating REST APIs, WebSockets, OSC, SQL, and CMS databases; managed assets in Perforce and Git.',
 'Researched and prototyped generative AI workflows, including Character AI for MetaHumans; provided client-facing on-site support, often live in a hot-seat.'],'Full-time, Hybrid')
jobs+=job('Virtual Production Technical Director','Silver Spoon','Oct 2019 – Jun 2022',[
 'Led graphics development for CBS Sports’ Super Bowl LV broadcast (96 million viewers across platforms) with a team of three, then served as on-site operator and installer in Tampa.',
 'Technical director for 12+ CBS March Madness motion capture shoots on Vicon Shogun, with QA and previs in Unreal Engine and MotionBuilder; technical director on the live-preview mocap shoot for Joji’s “777” music video.',
 'Built the AR workflow, DMX lighting control, and AR crowd controls for Netflix’s <em>Iron Chef</em> in Unreal Engine with Stype tracking; supervised on set and drove performance optimization.',
 'Built AR and virtual production tools (broadcast graphics, film and episodic overlays, DMX integrations, and LED walls) with Stype and NCam tracking for live-overlay previs and VCam; operated live NFL and MLB broadcasts on-site.',
 'Grew from specialist to client-facing senior/lead; trained staff and freelancers and mentored five interns, three of whom received full-time offers. Worked directly with Lucasfilm/ILM, Netflix, HBO, 343 Studios, EA, Framestore, Method Studios, The Rockwell Group, ESPN, and Fox Sports.'])
# Earlier roles (2016-2024): full entries, but tucked inside the collapsed
# "earlier experience" section on screen. The CV prints them expanded.
older=''
older+=job('Game Design/Development Mentor','Endless Studios','Jan 2024 – Aug 2024',[
 'Mentored and managed cohorts of 4 to 9 interns ages 17 to 23 in game design and development, primarily in Unreal Engine, with additional instruction in Unity, Godot, and RPG Maker.',
 'Assisted QA sessions, supported game jam projects, and created educational and archival reference materials.'],'Part-time, Remote')
older+=job('VR Developer/Programmer','Schüco USA','Dec 2018 – Oct 2019',[
 'Led development of proprietary VR products in Unreal Engine for HTC Vive, starting as sole developer and advocating for the hires that grew the team to five.',
 'Built a turn-key virtual showroom for sales staff, deployed in New York and at European branches, and expanded with new product models over time.',
 'Built a VR quality assurance training simulation for skilled factory workers, plus window-system interactions, real-time geometry manipulation, and navigation systems.'],'Full-time')
older+=job('Lead Virtual Reality Designer','Wonder Immersive','Mar 2018 – Dec 2018',[
 'Sole developer of a VR narrative adventure about domestic violence in Unreal Engine and Maya for HTC Vive, owning all technical decisions and the environment, interactions, UX, and aesthetics.',
 'Exhibited at VR festivals in New York City and internationally in Greece.'],'Contract')
older+=job('Junior Art Director','Brigade Marketing','Oct 2017 – Oct 2018',[
 'Designed web ads, social content, Snapchat videos, and print for Universal Pictures, Disney, Fox, and Warner Bros. campaigns, including <em>Night School</em> and <em>The House with a Clock in Its Walls</em>, using the Adobe Creative Suite.'],'Contract')
older+=job('VR Programmer/Designer','Psyche Media','Jul 2016 – Oct 2017',[
 'Sole VR developer building custom boutique VR shopping experiences in Unreal Engine for HTC Vive for luxury fashion brands.'],'Full-time')

# Earliest roles (2013-2016): one line of text each, split into bullets by bl().
# Format: (title, company, dates, text with '; ' between bullet points)
early=[
 ('Virtual Reality Designer','Fish In the Hand Productions','Jun 2015 – Jun 2016','Built a Samsung Gear VR theater in Unreal Engine and Maya for the documentary <em>Utopia 1.0</em>; served as OptiTrack motion capture technician for the director’s in-headset Q&amp;A.'),
 ('VR Creator/Facilitator','DIVAS for Social Justice','Dec 2015 – Aug 2016','Taught UX and VR design, Maya, and Google SketchUp to about 50 students ages 8 to 15.'),
 ('Social Media Ambassador and Manager','New York University','Oct 2015 – Jun 2016','Managed social accounts and shot event photography (Canon 5D Mark III) published in NYU’s alumni newsletter and on Instagram.'),
 ('Asset Developer','NYU Fire Research Group','Jan 2015 – Jan 2016','Built 3D fire-dynamics simulations and rendered video assets in Unreal Engine and Maya for researchers and firefighters.'),
 ('Equipment Manager','Brooklyn Experimental Media Center, NYU Tandon','Dec 2013 – Dec 2016','Managed check-out of about 300 specialty media items for roughly 400 IDM students.'),
]
def bl(t):
    # 'a; b' -> two bullets, each capitalized and ending with a period
    parts=[x.strip() for x in t.split('; ')]
    parts=[x[0].upper()+x[1:] for x in parts]
    return ''.join('<li>%s%s</li>'%(x,'' if x.endswith('.') else '.') for x in parts)
earlyhtml=''.join(f'''<article class="job early">
<h3>{t} <span class="co">@ {c}</span></h3>
<p class="dates">{d}</p>
<ul>{bl(b)}</ul>
</article>
''' for t,c,d,b in early)

# ---------------------------------------------------------------- skills ----
# (category, comma-separated list). Shown as a two-column list on screen.
skills=[
 ('real-time &amp; engines','Unreal Engine, Blueprints, shader development, Pixotope, Disguise, RenderStream, real-time 3D'),
 ('virtual production','Virtual sets, AR graphics, LED walls, DMX, previs, VCam, SMPTE 2110, broadcast graphics, camera tracking (Stype, NCam, Trackmen)'),
 ('motion capture','Vicon Shogun, OptiTrack, MotionBuilder, MetaHuman'),
 ('pipeline &amp; tools','Perforce, Git, CI/CD, Python, Ansible, REST APIs, WebSockets, OSC, SQL, CMS, asset management'),
 ('ai','LLMs, Claude agents, Model Context Protocol (MCP), generative AI workflows, Character AI'),
 ('art &amp; capture','Maya, Adobe Creative Suite (Photoshop, Premiere, Illustrator, After Effects), Lightroom, photography'),
 ('leadership','Team leadership, client management, technical direction, mentoring, and training'),
]
sk=''.join(f'<div class="skrow"><dt>{k}</dt><dd>{v}</dd></div>\n' for k,v in skills)

# ---------------------------------------------------------------- page ------
# Plain HTML with the CSS inline. Doubled braces {{ }} are literal CSS braces
# inside this Python f-string; single braces {...} insert the pieces above.
html=f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mahe Dewan — Unreal &amp; Virtual Production Specialist — Resume</title>
<meta name="description" content="Resume for Mahe Dewan, Unreal and virtual production specialist.">
<style>
{ff}
{ys}
/* Palette, shared with the whole website (site.py reuses these styles):
   ink = text, mute = secondary gray, link = hover/focus blue, line = rules */
:root{{--ink:#000;--mute:#999;--bg:#fff;--link:#08f;--line:#e6e6e6}}
*{{box-sizing:border-box}}
/* Ligatures off: some ATS (applicant tracking) parsers misread joined letters like "fi" */
html{{-webkit-text-size-adjust:100%;font-variant-ligatures:none;font-feature-settings:"liga" 0,"clig" 0,"calt" 0}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Schibsted Grotesk",Arial,Helvetica,sans-serif;font-weight:400;font-size:15px;line-height:1.45}}
.page{{max-width:980px;margin:0 auto;padding:56px 32px 72px}}
a{{color:var(--ink);text-decoration:underline;text-underline-offset:3px}}
a:hover{{color:var(--link)}}
/* Header: big two-line name on the left, title on the right, contact links below */
header.top{{display:grid;grid-template-columns:1fr 1fr;gap:16px 24px;align-items:start;margin-bottom:12px}}
.name{{margin:0;font-weight:600;font-size:clamp(44px,9vw,84px);line-height:.95;letter-spacing:-.01em}}
.name span{{display:block}}
.role{{margin:0;text-align:right;font-weight:600;font-size:clamp(24px,4.6vw,44px);line-height:1.05}}
.role span{{display:block}}
.role .lt{{font-weight:400}}
.contact{{grid-column:1/2;margin:6px 0 0;font-size:clamp(15px,2.2vw,20px);line-height:1.5}}
.contact a{{display:block;width:fit-content}}
.contact .loc{{color:var(--mute)}}
.summary{{margin:36px 0 0;max-width:46em;font-weight:400;font-size:17px;line-height:1.5}}
/* Section headings and roles. Each role is a two-column grid: title and
   company on the left, dates on the right, bullets across the full width. */
h2.sec{{margin:52px 0 20px;font-weight:600;font-size:clamp(28px,4.5vw,36px);line-height:1;padding-top:6px}}
.job{{display:grid;grid-template-columns:1fr auto;gap:2px 24px;margin:0 0 28px;break-inside:avoid-page}}
.job h3{{margin:0;font-weight:600;font-size:18px;line-height:1.25}}
.job .co{{font-weight:400}}
.job .meta{{font-weight:400;color:var(--mute);font-size:14px}}
.dates{{margin:0;font-weight:400;font-size:16px;text-align:right;white-space:nowrap;line-height:1.3}}
.job ul{{grid-column:1/-1;list-style:none;margin:8px 0 0;padding:0;max-width:56em}}
.job li{{position:relative;padding-left:18px;margin:0 0 5px}}
/* Bullets are en dashes, drawn in gray so the text stays the focus */
.job li::before{{content:"–";position:absolute;left:0;color:var(--mute)}}
.job .one{{grid-column:1/-1;margin:6px 0 0;max-width:56em}}
/* "earlier experience": a <details> with a custom +/– marker */
.more{{margin:8px 0 0;border-top:1px solid var(--line)}}
.more summary{{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:14px;padding:18px 0 14px;font-weight:600;font-size:20px}}
.more summary::-webkit-details-marker{{display:none}}
.more summary::before{{content:"+";display:inline-block;width:14px;font-weight:400;transition:transform .2s}}
.more[open] summary::before{{content:"–"}}
.more .hint{{font-weight:400;font-size:15px;color:var(--mute)}}
.more summary:hover .lbl{{text-decoration:underline;text-underline-offset:4px}}
.more summary:focus-visible{{outline:2px solid var(--link);outline-offset:4px}}
.more-body{{padding-top:10px}}
.sub{{margin:36px 0 18px;font-weight:600;font-size:20px;color:var(--ink)}}
/* Skills: category on the left, list on the right */
dl.skills{{margin:0}}
.skrow{{display:grid;grid-template-columns:200px 1fr;gap:4px 24px;margin:0 0 10px}}
.skrow dt{{font-weight:600}}
.skrow dd{{margin:0;font-weight:400}}
.edu{{display:grid;grid-template-columns:1fr auto;gap:2px 24px}}
.edu h3{{margin:0;font-weight:600;font-size:18px}}
.edu h3 .co{{font-weight:400}}
/* Closing lines (set in Young Serif by ys.css) */
.foot{{margin:56px 0 0;text-align:center;font-weight:400;font-size:16px;line-height:1.6}}
.foot p{{margin:0}}
/* Phones: everything stacks into one column */
@media (max-width:640px){{
 .page{{padding:32px 20px 48px}}
 header.top{{grid-template-columns:1fr}}
 .role{{text-align:left}}
 .contact{{grid-column:1}}
 .job{{grid-template-columns:1fr}}
 .dates{{text-align:left;white-space:normal}}
 .skrow{{grid-template-columns:1fr}}
 .edu{{grid-template-columns:1fr}}
}}
/* Print = the CV: US Legal with half-inch margins, point sizes tuned to
   fit two pages, and earlier experience printed expanded. */
@page{{size:Legal;margin:.5in}}
@media print{{
 .more summary .hint{{display:none}}.more summary::before{{content:none}}.more summary{{padding:8pt 0 6pt;font-size:11pt}}.more{{border:0}}
 details.more::details-content{{content-visibility:visible;display:block}}
 body{{font-size:9pt;line-height:1.3}}
 .page{{max-width:none;padding:0}}
 a{{text-decoration:none;color:var(--ink)}}
 .name{{font-size:38pt}}.role{{font-size:18pt}}.contact{{font-size:9.5pt}}.contact a,.contact span{{display:inline;margin-right:10pt}}.contact .loc{{margin:0}}
 .summary{{margin-top:8pt;font-size:9.5pt}}
 h2.sec{{margin:13pt 0 6pt;font-size:14pt;padding-top:0}}
 .job{{margin-bottom:7pt}}
 .job h3{{font-size:10pt}}.dates{{font-size:9pt}}.job .meta{{font-size:8.5pt}}.job ul{{margin-top:3pt}}
 .job li{{margin-bottom:1.5pt;padding-left:12pt}}
 .sub{{margin:10pt 0 6pt;font-size:11pt}}
 .job .one{{margin-top:1pt}}
 .skrow{{grid-template-columns:110pt 1fr;margin-bottom:2.5pt;gap:0 12pt}}
 .foot{{margin-top:12pt;font-size:9pt}}
}}
</style>
</head>
<body>
<main class="page">
<!-- Header: name, title, contact -->
<header class="top">
<h1 class="name"><span>mahe</span><span>dewan</span></h1>
<p class="role"><span>unreal &amp;</span><span>virtual production</span><span class="lt">specialist</span></p>
<p class="contact">
<a href="https://mahe-has-a.website/">mahe-has-a.website</a>
<a href="mailto:mahedewan@gmail.com">mahedewan@gmail.com</a>
<a href="https://linkedin.com/in/mahedewan">linkedin.com/in/mahedewan</a>
<span class="loc">Brooklyn, NY</span>
</p>
</header>

<section>
<h2 class="sec">summary</h2>
<p class="summary" style="margin-top:0">Emmy Award-winning technical artist and creative technologist with 10+ years of Unreal Engine experience across real-time 3D, virtual production, motion capture, video games, broadcast, and AR graphics. Has led teams of artists and developers, established pipelines, and show-ran live productions for clients including CBS Sports, CBS News, NBC, Netflix, and Disney. Actively mentoring and teaching emerging artists, developers, and technologists.</p>
</section>

<section>
<h2 class="sec">experience</h2>
{jobs}
<!-- Collapsed on screen; opened for printing (see script below and pdfs.py) -->
<details class="more">
<summary><span class="lbl">earlier experience</span><span class="hint">2013 – 2024 · 10 roles</span></summary>
<div class="more-body">
{older}{earlyhtml}</div>
</details>
</section>

<section>
<h2 class="sec">skills</h2>
<dl class="skills">
{sk}</dl>
</section>

<section>
<h2 class="sec">education</h2>
<div class="edu">
<h3>NYU Tandon School of Engineering <span class="co">| BS in Integrated Digital Media</span></h3>
<p class="dates">Class of 2017</p>
</div>
</section>

<footer class="foot">
<p>references available upon request.</p>
<p>info about workshops, lectures, and mentoring available upon request.</p>
</footer>
</main>
<!-- Printing from a browser: open "earlier experience" first, then put it back -->
<script>addEventListener("beforeprint",()=>document.querySelectorAll("details").forEach(d=>{{d.dataset.w=d.open;d.open=true}}));addEventListener("afterprint",()=>document.querySelectorAll("details").forEach(d=>{{d.open=d.dataset.w==="true"}}));</script>
</body>
</html>
'''
# Written to build/out/, where pdfs.py and site.py pick it up
open(os.path.join(OUT_DIR,'Mahe_Dewan_Resume.html'),'w',encoding='utf-8').write(html)
print(len(html))
