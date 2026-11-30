"""Builds the one-page US Letter resume: Mahe_Dewan_Resume_Letter.html.

pdfs.py prints it to Mahe_Dewan_Resume_Letter.pdf, which the website offers
as "resume 1 page (PDF)". It's a condensed version of the full resume in
build.py: the four recent roles with shorter bullets, a compact skills list,
and a pointer to LinkedIn for everything earlier.

The page is laid out as a fixed 8.5 x 11 in sheet, so what you see in the
browser is what prints. If an edit makes it spill onto a second page, trim
words rather than shrinking type or margins.

The website's summary paragraph is read straight out of this file
(site.py finds the paragraph with class "summary"), so edit the summary here and in
build.py together.
"""
import os
from paths import OUT_DIR   # also switches into build/ so the inputs open by name

# Same embedded fonts as build.py: Schibsted Grotesk (ff.css) and the
# Young Serif accents (ys.css). See build.py for details.
ff=open('ff.css').read()
ys=open('ys.css').read()

def job(t,co,d,bs,note=''):
    """One role. `note` prints as a gray label after the company: "(contract)"."""
    n=f' <span class="meta">({note})</span>' if note else ''
    li=''.join(f'<li>{b}</li>' for b in bs)
    return f'<article class="job"><h3>{t} <span class="co">@ {co}</span>{n}</h3><p class="dates">{d}</p><ul>{li}</ul></article>\n'
# ---------------------------------------------------------------- roles -----
J=''
J+=job('Virtual Production Lead','Astucemedia','Jul 2026 – Present',[
 'Lead Unreal Engine and Pixotope virtual environments and AR graphics for CBS News’ 2026 Midterm Elections coverage, including election maps, race boards, seating charts, and data visualizations.',
 'Integrate Unreal scenes into Pixotope for rendering, compositing, scene management, output, and tracking.',
 'Handle installation, rehearsals, and live production support at the client’s New York City facilities.'],'contract')
J+=job('Pipeline Technical Director','Lucid','Sep 2025 – May 2026',[
 'Set standards for multi-layered real-time scenes with multiple Unreal instances and SMPTE 2110; led control software QA.',
 'Configured CI/CD pipelines with custom Python tools triggered by Perforce; set optimization and source control standards and trained new artists.',
 'Integrated Claude agents for IT automation, Python scripting, and Unreal MCP Blueprint documentation.'],'contract')
J+=job('Lead Unreal Technical Artist','Disguise','Jun 2022 – Sep 2025',[
 'Led six artists and partnered with developers on real-time virtual studios, virtual production sets, and broadcast graphics.',
 'Project lead and creator of Nikon Studio Extreme at CES 2025, an AR weather-broadcast booth with real DMX lighting and a DMX-controlled fan that drew about 12,000 visitors.',
 'Delivered real-time graphics for NBC’s 2022 Midterm Elections coverage (about 10 million viewers), earning a News Emmy Award for technical excellence as a named recipient.',
 'Technical director on the Intuit Dome LA Clippers scoreboard, from research through on-site installation; supported TUDN’s Olympics coverage.',
 'Built Unreal Engine automation with REST APIs, WebSockets, OSC, SQL, and CMS databases in Perforce and Git; prototyped generative AI workflows and provided live, on-site client support.'])
J+=job('Virtual Production Technical Director','Silver Spoon','Oct 2019 – Jun 2022',[
 'Led graphics development for CBS Sports’ Super Bowl LV broadcast (96 million viewers across platforms) with a team of three, then served as on-site operator and installer in Tampa.',
 'Technical director for 12+ CBS March Madness mocap shoots on Vicon Shogun and Joji’s “777” music video mocap shoot.',
 'Built the AR workflow, DMX lighting, and AR crowd controls for Netflix’s <em>Iron Chef</em> in Unreal with Stype; supervised on set.',
 'Grew from specialist to client-facing senior/lead, mentoring five interns (three hired full-time) and working with Lucasfilm/ILM, Netflix, HBO, 343 Studios, EA, ESPN, and Fox Sports.'])
# ---------------------------------------------------------------- skills ----
# Four short categories (the full resume has seven)
SK=[('real-time','Unreal Engine, Blueprints, shaders, Pixotope, Disguise, RenderStream'),
('virtual production','AR, virtual sets, LED walls, DMX, VCam, SMPTE 2110, Stype, NCam, Trackmen, Vicon Shogun, OptiTrack, MotionBuilder'),
('pipeline &amp; ai','Perforce, Git, CI/CD, Python, Ansible, REST, WebSockets, OSC, SQL, LLMs, Claude agents, MCP'),
('art &amp; leadership','Maya, Adobe Creative Suite, photography, team leadership, client management, mentoring')]
sk=''.join(f'<div class="skrow"><dt>{a}</dt><dd>{b}</dd></div>' for a,b in SK)
# ---------------------------------------------------------------- page ------
# Doubled braces {{ }} are literal CSS braces inside this f-string.
html=f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mahe Dewan — Resume (Letter)</title>
<style>
{ff}
{ys}
/* Slightly darker gray than the website's, so it holds up on paper */
:root{{--ink:#000;--mute:#8a8a8a;--line:#e3e3e3}}
*{{box-sizing:border-box}}
/* Ligatures off so ATS parsers read plain letters */
html{{font-variant-ligatures:none;font-feature-settings:"liga" 0,"clig" 0,"calt" 0}}
body{{margin:0;background:#ececec;color:var(--ink);font-family:"Schibsted Grotesk",Arial,Helvetica,sans-serif;font-size:9.2pt;line-height:1.32}}
/* The sheet: exactly one Letter page with fixed margins. On screen it sits
   on a gray desk with a soft shadow, like a print preview. */
.sheet{{width:8.5in;height:11in;margin:24px auto;background:#fff;padding:.45in .55in;box-shadow:0 1px 6px rgba(0,0,0,.12);overflow:hidden}}
a{{color:var(--ink);text-decoration:none}}
header{{display:grid;grid-template-columns:1fr auto;align-items:end;gap:8pt 20pt}}
.name{{margin:0;font-weight:600;font-size:31pt;line-height:.92;letter-spacing:-.01em}}
.name span{{display:block}}
.role{{margin:0;text-align:right;font-weight:600;font-size:14pt;line-height:1.08}}
.role span{{display:block}}.role .lt{{font-weight:400}}
.contact{{grid-column:1/-1;margin:4pt 0 0;font-size:9.5pt;display:flex;flex-wrap:wrap;gap:0 14pt}}
.contact,.contact a{{color:var(--mute)}}
.contact .loc{{color:var(--mute)}}
.summary{{margin:8pt 0 0;font-size:9.5pt}}
h2{{margin:10pt 0 5pt;font-weight:600;font-size:13.5pt;line-height:1}}
.job{{display:grid;grid-template-columns:1fr auto;gap:0 16pt;margin:0 0 6pt}}
.job h3{{margin:0;font-weight:600;font-size:10pt}}.job .co{{font-weight:400}}.job .meta{{color:var(--mute);font-weight:400;font-size:8.5pt}}
.dates{{margin:0;text-align:right;white-space:nowrap;font-size:9pt}}
.job ul{{grid-column:1/-1;list-style:none;margin:2.5pt 0 0;padding:0}}
.job li{{position:relative;padding-left:11pt;margin:0 0 1.5pt}}
.job li::before{{content:"–";position:absolute;left:0;color:var(--mute)}}
/* Pointer to LinkedIn for roles before 2024 */
.further{{margin:2pt 0 0;color:var(--mute);font-size:8.8pt}}.further a{{color:var(--mute);text-decoration:underline}}
dl{{margin:0}}.skrow{{display:grid;grid-template-columns:96pt 1fr;gap:0 12pt;margin:0 0 2pt}}
dt{{font-weight:600}}dd{{margin:0}}
.edu{{display:grid;grid-template-columns:1fr auto;gap:0 16pt}}.edu h3{{margin:0;font-size:10pt;font-weight:600}}.edu .co{{font-weight:400}}
.foot{{margin:6pt 0 0;text-align:center;font-size:8.8pt;color:var(--mute)}}.foot p{{margin:0}}
/* Print: no browser margins (the sheet has its own); small screens: drop the
   fixed sheet and let the text flow */
@page{{size:Letter;margin:0}}
@media print{{body{{background:#fff}}.sheet{{margin:0;box-shadow:none}}}}
@media screen and (max-width:860px){{.sheet{{width:auto;height:auto;margin:0;padding:24px 20px;box-shadow:none}}body{{background:#fff}}}}
</style></head><body><main class="sheet">
<header>
<h1 class="name"><span>mahe</span><span>dewan</span></h1>
<p class="role"><span>unreal &amp;</span><span>virtual production</span><span class="lt">specialist</span></p>
<p class="contact"><a href="https://mahe-has-a.website/">mahe-has-a.website</a><a href="mailto:mahedewan@gmail.com">mahedewan@gmail.com</a><a href="https://linkedin.com/in/mahedewan">linkedin.com/in/mahedewan</a><span class="loc">Brooklyn, NY</span></p>
</header>
<p class="summary">Emmy Award-winning technical artist and creative technologist with 10+ years of Unreal Engine experience across real-time 3D, virtual production, motion capture, video games, broadcast, and AR graphics. Has led teams of artists and developers, established pipelines, and show-ran live productions for clients including CBS Sports, CBS News, NBC, Netflix, and Disney. Actively mentoring and teaching emerging artists, developers, and technologists.</p>
<h2>experience</h2>
{J}<p class="further">further experience (2013 – 2024), including VR development, teaching, and art direction, at <a href="https://linkedin.com/in/mahedewan">linkedin.com/in/mahedewan</a></p>
<h2>skills</h2><dl>{sk}</dl>
<h2>education</h2>
<div class="edu"><h3>NYU Tandon School of Engineering <span class="co">| BS in Integrated Digital Media</span></h3><p class="dates">Class of 2017</p></div>
<footer class="foot"><p>references and info about workshops, lectures, and mentoring available upon request.</p></footer>
</main></body></html>'''
# Written to build/out/ for pdfs.py
open(os.path.join(OUT_DIR,'Mahe_Dewan_Resume_Letter.html'),'w',encoding='utf-8').write(html)
