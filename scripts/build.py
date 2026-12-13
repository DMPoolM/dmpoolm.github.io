#!/usr/bin/env python3
"""Build the portfolio with Python's standard library; no package install needed."""
from pathlib import Path
from html import escape as esc
import json
import hashlib
import math
import random
import shutil

from diagrams import case_figure

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public'
DATA = json.loads((ROOT / 'content.json').read_text())
OUT.mkdir(exist_ok=True)
(OUT / 'assets').mkdir(exist_ok=True)
for asset in (ROOT / 'assets').iterdir():
    if asset.is_file():
        shutil.copyfile(asset, OUT / 'assets' / asset.name)

ARROW_EXT = '<span aria-hidden="true">↗</span>'
ARROW_INT = '<span aria-hidden="true">→</span>'
ARROW_DOWN = '<span aria-hidden="true">↓</span>'
EXT = ' target="_blank" rel="noopener noreferrer"'
ASSET_VERSION = hashlib.sha256(
    b''.join((ROOT / 'assets' / name).read_bytes() for name in ['site.css', 'site.js', 'Fanze_Meng_Resume.pdf'])
).hexdigest()[:10]
LATTICE_VERSION = hashlib.sha256((ROOT / 'assets' / 'lattice.js').read_bytes()).hexdigest()[:10]
CV = f'assets/Fanze_Meng_Resume.pdf?v={ASSET_VERSION}'


def tags(items):
    return '<ul class="tags" aria-label="Methods and tools">' + ''.join(f'<li>{esc(x)}</li>' for x in items) + '</ul>'


def layout(title, description, body, path='', prefix='./', extra_head='', canonical_url=None):
    # file:// previews show directories verbatim. Keep same-page anchors local.
    home = '' if prefix == './' else prefix + 'index.html'
    canonical = canonical_url or (DATA['url'] + '/' + path)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#fafaf7">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description, quote=True)}">
  {extra_head}<link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(title, quote=True)}">
  <meta property="og:description" content="{esc(description, quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:site_name" content="Fanze Meng">
  <meta property="og:image" content="{DATA['url']}/assets/social-preview.png?v={ASSET_VERSION}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Fanze Meng — Materials, mathematics, and computing, with an abstract atomic lattice">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title, quote=True)}">
  <meta name="twitter:description" content="{esc(description, quote=True)}">
  <meta name="twitter:image" content="{DATA['url']}/assets/social-preview.png?v={ASSET_VERSION}">
  <meta name="twitter:image:alt" content="Fanze Meng — Materials, mathematics, and computing">
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="alternate icon" href="{prefix}favicon.ico" sizes="16x16 32x32 48x48">
  <link rel="stylesheet" href="{prefix}assets/site.css?v={ASSET_VERSION}">
  <script src="{prefix}assets/site.js?v={ASSET_VERSION}" defer></script>
</head>
<body id="top">
<a class="skip-link" href="#main">Skip to content</a>
<header class="header wrap">
  <a class="wordmark" href="{home or '#top'}" aria-label="Fanze Meng, home"><span class="monogram" aria-hidden="true">fm<span>.</span></span><span>Fanze Meng</span></a>
  <nav aria-label="Main navigation">
    <a href="{home}#research">Research</a><a href="{home}#work">Work</a><a href="{home}#about">About</a><a href="{home}#contact">Contact</a>
  </nav>
</header>
{body}
<footer class="footer wrap"><a href="{home or '#top'}" class="footer-name">Fanze Meng<span>Materials · Mathematics · Computing</span></a><p>© 2026 Fanze Meng · Updated {esc(DATA['updated'])} · <a href="{DATA['repo']}"{EXT}>Source {ARROW_EXT}</a></p><a href="#top">Back to top ↑</a></footer>
</body></html>'''


def svg_start(title, width=640, height=360):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{esc(title)}</title>'


def hero_svg():
    # A deliberately abstract lattice; not a particular chemical structure.
    nodes = []
    for z in range(3):
        for y in range(3):
            for x in range(3):
                nodes.append((x, y, z, 280 + (x - y) * 66, 212 + (x + y) * 30 - z * 78))
    out = [svg_start('Abstract lattice illustration representing computational materials', 560, 520), '''<defs>
      <radialGradient id="atom"><stop stop-color="#e5eee6" offset="0"/><stop stop-color="#b1c7b6" offset=".55"/><stop stop-color="#789a89" offset="1"/></radialGradient>
      <radialGradient id="focus"><stop stop-color="#91c6b2" offset="0"/><stop stop-color="#297e68" offset=".65"/><stop stop-color="#165640" offset="1"/></radialGradient>
      <radialGradient id="terracotta"><stop stop-color="#f5c5a1" offset="0"/><stop stop-color="#c46b38" offset=".65"/><stop stop-color="#a95024" offset="1"/></radialGradient>
      <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#9cafa3" opacity=".33"/></pattern>
      </defs><rect width="560" height="520" fill="url(#dots)"/>
      <ellipse cx="280" cy="378" rx="192" ry="51" fill="#c8d7c9" opacity=".17"/>
      <ellipse cx="280" cy="270" rx="228" ry="177" fill="none" stroke="#b5c8b8" stroke-dasharray="4 7" opacity=".6"/>''']
    for x, y, z, px, py in nodes:
        for nx, ny, nz, qx, qy in nodes:
            if (nx - x, ny - y, nz - z) in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
                out.append(f'<path d="M{px} {py}L{qx} {qy}" stroke="#8ba494" stroke-width="1.3" opacity=".65"/>')
    for x, y, z, px, py in sorted(nodes, key=lambda n: n[4]):
        active = (x + y + z) % 4 == 0
        shade = "focus" if active else "atom"
        if (x, y, z) in {(2, 0, 2), (1, 2, 1)}:
            shade = "terracotta"
        out.append(f'<circle cx="{px}" cy="{py}" r="{13 if active else 9}" fill="url(#{shade})" stroke="#f5faf2" stroke-width="1.5"/>')
    out.append('''<g fill="#335a4d" font-family="Arial,sans-serif" font-size="11" letter-spacing="1.7"><text x="35" y="52">STRUCTURE</text><text x="385" y="442">PROPERTY</text></g>
      <g stroke="#8ca797" fill="none"><path d="M104 61H151L185 100"/><path d="M376 433H341L320 395"/></g>
      </svg>''')
    return ''.join(out)


def project_svg(slug):
    s = [svg_start('Conceptual workflow diagram; illustrative rather than experimental data')]
    s.append('<defs><pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="#b9cdbf" stroke-width=".6" opacity=".5"/></pattern></defs><rect width="640" height="360" fill="#edf2e9"/><rect width="640" height="360" fill="url(#grid)"/>')
    if slug == 'material-centre':
        s.append('''<rect x="68" y="53" width="504" height="251" rx="9" fill="#fffefa" stroke="#9caf9d"/>
        <path d="M68 87H572" stroke="#c8d3c6"/><circle cx="85" cy="71" r="3" fill="#1d6e56"/><circle cx="97" cy="71" r="3" fill="#b5c6b4"/><circle cx="109" cy="71" r="3" fill="#b5c6b4"/>
        <text x="132" y="75" fill="#577265" font-size="10" font-family="monospace">MATERIAL SEARCH / SCHEMATIC</text>
        <g font-family="Arial,sans-serif" fill="#284b3d"><text x="91" y="118" font-size="10">TARGET PROPERTIES</text><text x="281" y="118" font-size="10">SIMILAR CANDIDATES</text></g>
        <path d="M252 106V281" stroke="#d3ddcf"/>
        <g stroke="#cad6c7" stroke-width="4" stroke-linecap="round"><path d="M96 151H221M96 192H221M96 233H221"/></g>
        <g fill="#c46b38"><circle cx="179" cy="151" r="5"/><circle cx="137" cy="192" r="5"/><circle cx="198" cy="233" r="5"/></g>''')
        for i in range(4):
            y = 135 + i * 36
            s.append(f'<rect x="278" y="{y}" width="267" height="27" rx="3" fill="{"#e2ede1" if i == 0 else "#f2f5ed"}"/><text x="290" y="{y + 18}" font-family="monospace" font-size="10" fill="#345848">0{i + 1}</text><path d="M326 {y + 14}H{491 - i * 23}" stroke="{"#c46b38" if i == 0 else "#90b5a0"}" stroke-width="5" stroke-linecap="round"/>')
    elif slug == 'stress-strain-prediction':
        rng = random.Random(12)
        s.append('<rect x="50" y="86" width="164" height="176" rx="4" fill="#d1dfc8" stroke="#aec2aa"/>')
        for _ in range(35):
            x, y = rng.uniform(62, 202), rng.uniform(98, 250)
            s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rng.randint(5, 12)}" ry="{rng.randint(3, 7)}" fill="#7b9c7f" opacity=".6" transform="rotate({rng.randint(0, 180)} {x:.1f} {y:.1f})"/>')
        s.append('''<path d="M232 174H272M264 168L272 174L264 180M365 174H402M394 168L402 174L394 180" stroke="#336a53" fill="none" stroke-width="1.5"/>
        <rect x="286" y="134" width="64" height="80" rx="6" fill="#245f49"/>
        <g fill="#e2ebdf" font-family="monospace" font-size="11" text-anchor="middle"><text x="318" y="165">CNN</text><text x="318" y="185">+ ATT.</text></g>
        <path d="M425 99V250H597" fill="none" stroke="#92ad94"/>
        <path d="M426 246C443 148 456 139 486 132S540 119 582 107L582 141C535 150 519 149 490 158S449 174 426 246" fill="#f3dfcf" opacity=".9"/>
        <path d="M426 246C447 159 459 151 489 145S542 135 582 122" fill="none" stroke="#c46b38" stroke-width="2.5"/>
        <g fill="#53705d" font-family="monospace" font-size="10" text-anchor="middle"><text x="132" y="293">MICROSTRUCTURE</text><text x="318" y="293">MODEL</text><text x="510" y="293">RESPONSE + UNCERTAINTY</text></g>''')
    elif slug == 'structure-screening':
        rng = random.Random(8)
        for cx, cy, col in [(152, 117, '#2f7154'), (171, 235, '#829d72'), (273, 176, '#b0b765')]:
            for _ in range(18):
                x, y = cx + rng.gauss(0, 25), cy + rng.gauss(0, 21)
                s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{col}" opacity=".78"/>')
        s.append('<path d="M343 176H393M385 170L393 176L385 182" fill="none" stroke="#487057" stroke-width="1.5"/>')
        for cx, cy, col in [(470, 110, '#2f7154'), (510, 226, '#829d72'), (448, 245, '#b0b765')]:
            s.append(f'<circle cx="{cx}" cy="{cy}" r="24" fill="none" stroke="{col}" opacity=".4"/><circle cx="{cx}" cy="{cy}" r="9" fill="#c46b38"/>')
        s.append('<g fill="#53705d" font-family="monospace" font-size="10" text-anchor="middle"><text x="200" y="310">STRUCTURE CANDIDATES</text><text x="476" y="310">GROUP + REVIEW</text></g>')
    else:
        for x, y, label, sub in [(58, 124, 'MANUALS', 'Retrieve'), (249, 124, 'LLM AGENT', 'Generate'), (440, 124, 'VALIDATION', 'Evaluate')]:
            s.append(f'<rect x="{x}" y="{y}" width="142" height="102" rx="5" fill="#fffefa" stroke="#9eb7a1"/><text x="{x + 71}" y="{y + 40}" text-anchor="middle" fill="#275c45" font-size="12" font-family="monospace">{label}</text><text x="{x + 71}" y="{y + 64}" text-anchor="middle" fill="#6c806b" font-size="11" font-family="Arial">{sub}</text>')
        s.append('<path d="M210 176H238M230 170L238 176L230 182M401 176H429M421 170L429 176L421 182" fill="none" stroke="#487057" stroke-width="1.5"/><path d="M511 239V275H320V239" stroke="#c46b38" stroke-width="1.6" stroke-dasharray="4 5" fill="none"/>')
    s.append('</svg>')
    return ''.join(s)


(OUT / 'assets' / 'lattice.svg').write_text(hero_svg())
for project in DATA['projects']:
    (OUT / 'assets' / f"{project['slug']}.svg").write_text(project_svg(project['slug']))

# Text labels live in HTML so they remain readable when the diagram reflows.
pdf_curve = [svg_start('Illustrative pair distribution curves, not experimental data', 320, 180), '<path d="M25 15V155H305" fill="none" stroke="#58705e" stroke-width="1.5"/>']
for color, offset in [('#215f48', 0), ('#c46b38', 14)]:
    points = []
    for x in range(28, 302):
        r = (x - 28) / 30
        y = 137 - sum(a * math.exp(-((r - m - offset / 90) / w) ** 2) for a, m, w in [(97, 1.6, .22), (58, 3, .32), (40, 4.5, .45), (25, 6, .58), (13, 7.6, .6)])
        points.append(f'{x},{y:.2f}')
    pdf_curve.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="{"5 3" if offset else "none"}"/>')
pdf_curve.append('</svg>')
(OUT / 'assets' / 'research-input.svg').write_text(''.join(pdf_curve))

rng = random.Random(19)
coords = [(rng.uniform(45, 270), rng.uniform(25, 150)) for _ in range(22)]
structure = [svg_start('Illustrative atomistic structure candidate with periodic cell outline', 320, 180), '<path d="M40 55L215 22L282 66V135L108 164L40 120ZM40 55L108 95L282 66M108 95V164" stroke="#8a9f8c" fill="none"/>']
for i, (x, y) in enumerate(coords):
    for qx, qy in coords[i + 1:]:
        d = math.hypot(qx - x, qy - y)
        if 25 < d < 48:
            structure.append(f'<path d="M{x:.1f} {y:.1f}L{qx:.1f} {qy:.1f}" stroke="#9caf9b"/>')
for i, (x, y) in enumerate(coords):
    structure.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if i % 3 else 8}" fill="{["#215f48", "#c46b38", "#c1c8ac"][i % 3]}" stroke="#fafaf7"/>')
structure.append('</svg>')
(OUT / 'assets' / 'research-output.svg').write_text(''.join(structure))
shutil.copyfile(ROOT / 'assets' / 'favicon.ico', OUT / 'favicon.ico')

def project_evidence(slug):
    if slug == 'structure-screening':
        data = DATA['screening']
        counts = data['datasets']
        bars = ''.join(
            f'<li><span>{esc(name)}</span><span class="track"><i style="width:{count/max(counts.values()):.2%}"></i></span><b>{count}</b></li>'
            for name, count in sorted(counts.items(), key=lambda item: -item[1])
        )
        scores = ' and '.join(f'{score}% for {esc(model)}' for model, score in data['cv_accuracy'].items())
        return f'''<section><h2>Candidate structures by dataset</h2>
        <figure class="evidence"><ul class="counts">{bars}</ul>
        <figcaption>{sum(counts.values()):,} candidates before clustering · Tohoku COLABS research report, Table 1.</figcaption></figure>
        <p>In a separate classification experiment on labelled Rhodamine6G structures, the best cross-validation accuracies were {scores} (Table 3).</p></section>'''
    if slug == 'material-centre':
        return '''<section hidden id="grade-demo"><h2>Try the matching workflow</h2>
        <p>Adjust three properties to see the five nearest matches in each fictional database. Smaller distances in the two-dimensional PCA space indicate closer matches.</p>
        <div class="evidence">
          <label>Density (kg/m³) <b></b><input type="range" min="850" max="1500" step="10" value="1100"></label>
          <label>Tensile modulus (MPa) <b></b><input type="range" min="500" max="5000" step="50" value="2500"></label>
          <label>Melting point (°C) <b></b><input type="range" min="100" max="300" step="5" value="200"></label>
          <div class="rankings" aria-live="polite"><div>Global grades<ol></ol></div><div>CAE grades<ol></ol></div></div>
        </div></section>'''
    if slug == 'stress-strain-prediction':
        return '''<section><h2>How the model predicts a curve</h2>
        <dl class="evidence stages"><dt>Image features</dt><dd>ResNet-101 extracts local features. Spatial attention weights the regions of the microstructure.</dd>
        <dt>Curve prediction</dt><dd>After pooling and positional encoding, a six-layer Transformer processes a sequence of 200 feature vectors. A regression head predicts one stress value per position.</dd>
        <dt>Uncertainty</dt><dd>With image features fixed, ten passes through the Transformer and regression head with dropout enabled yield a mean and standard deviation at each position.</dd></dl></section>'''
    if slug == 'robot-code-agent':
        return '''<section><h2>What the benchmark tested</h2>
        <dl class="evidence stages"><dt>Generation</dt><dd>For each task, the agent retrieved relevant manual sections and used them as context for a RAPID program.</dd>
        <dt>Validation</dt><dd>My HPC framework ran checks on the generated programs across the task set, allowing us to evaluate code separately from retrieval.</dd>
        <dt>Scale</dt><dd>We used the same task set to study how the validation workflow handled multiple jobs.</dd></dl></section>'''
    return ''


cards = []
for p in DATA['projects']:
    cards.append(f'''<article class="project-card">
      <a class="project-image" href="./projects/{p['slug']}/index.html" aria-label="Read case study: {esc(p['title'])}"><img src="./assets/{p['slug']}.svg" alt="Conceptual diagram of {esc(p['title'], quote=True)}" width="640" height="360"><span class="image-index">Case {p['number']}</span><span class="image-link" aria-hidden="true">→</span></a>
      <p class="eyebrow project-category">{esc(p['category'])}</p><h3><a href="./projects/{p['slug']}/index.html">{esc(p['title'])}</a></h3>
      <p class="card-metric"><strong>{esc(p['metric'])}</strong> {esc(p['metric_label'])}</p>
      <p class="card-summary">{esc(p['summary'])}</p>
      {tags(p['tags'][:3])}<a class="text-link" href="./projects/{p['slug']}/index.html">Read case study {ARROW_INT}</a>
    </article>''')

wider_work = ''.join(
    f'<article><h3>{esc(item["title"])}</h3><p>{esc(item["description"])}</p><span>{esc(item["meta"])}</span></article>'
    for item in DATA['background']
)
education = ''.join(
    f'''<li><p class="education-date">{esc(e['date'])}</p><h3>{esc(e['school'])}</h3><p>{esc(e['degree'])}</p><p class="muted">{esc(e['detail'])}</p></li>'''
    for e in DATA['education']
)
publications = ''.join(
    f'''<li><span class="publication-year">{p['year']}</span><div><h3><a href="https://doi.org/{p['doi']}"{EXT}>{esc(p['title'])} {ARROW_EXT}</a></h3><p>{esc(p['authors'])}</p><p class="muted">{esc(p['venue'])}</p></div></li>'''
    for p in DATA['publications']
)
research_progress = ''.join(f'<li>{esc(item)}</li>' for item in DATA['research']['implemented'])
interests = ''.join(f'<li>{esc(item)}</li>' for item in DATA['interests'])

body = f'''
<main id="main">
<section class="hero wrap" aria-labelledby="intro-title">
  <div class="hero-copy"><p class="eyebrow"><span class="status-dot"></span> Materials · Mathematics · Computing</p>
    <h1 id="intro-title">Fanze Meng<span>.</span></h1>
    <p class="hero-statement">Materials, models,<br>and things I <em>build.</em></p>
    <p class="hero-intro">{esc(DATA['intro'])}</p>
    <div class="actions"><a class="button" href="#research">Explore my research {ARROW_DOWN}</a><a class="button button-light" href="./{CV}" download="Fanze_Meng_CV.pdf">Download CV <span class="pdf-label">PDF ↓</span></a></div>
    <div class="hero-social"><a href="{DATA['github']}"{EXT}>GitHub {ARROW_EXT}</a><a href="{DATA['linkedin']}"{EXT}>LinkedIn {ARROW_EXT}</a><a href="mailto:{DATA['email']}">Email {ARROW_EXT}</a></div>
  </div>
  <figure class="hero-figure">
    <div id="crystal" hidden>
      <div class="crystal-heading">
        <div aria-live="polite" aria-atomic="true"><strong></strong><p></p></div>
        <button type="button" id="spin" aria-label="Pause rotation"></button>
      </div>
      <canvas width="560" height="420" tabindex="0" aria-label="3D crystal. Drag or use arrow keys to rotate. Hover or tap an atom to highlight visible neighbours. Press Home to reset."></canvas>
      <div class="crystal-controls">
        <div role="group" aria-label="Crystal structure">
          <button type="button" data-model="fcc">FCC</button>
          <button type="button" data-model="bcc">BCC</button>
          <button type="button" data-model="diamond">Diamond</button>
        </div>
        <span>Drag to rotate</span>
      </div>
    </div>
    <div id="static-lattice"><img src="./assets/lattice.svg" alt="Abstract lattice of connected atoms, representing computational materials" width="560" height="520"><p>From structure to understanding.</p></div>
  </figure>
</section>
<div class="affiliations wrap"><p>Research &amp;<br>engineering experience</p><ul><li>Science Tokyo</li><li>Volvo Cars</li><li>Chalmers</li><li>Tohoku University</li></ul></div>

<section class="research-band" id="research" aria-labelledby="research-title"><div class="wrap research-grid">
  <div><p class="eyebrow">Current research</p><h2 id="research-title">{esc(DATA['research']['question'])}</h2><span class="research-status"><span class="status-dot"></span> MSc research · In progress since October 2026</span><p class="research-intro">{esc(DATA['research']['motivation'])}</p><p>I’m developing an E(3)-equivariant flow-matching model to generate periodic structures from total and partial pair distribution functions.</p><p class="lab-note">Tateyama–Ando Lab<br>Institute of Science Tokyo</p></div>
  <div class="research-progress"><h3>Implemented so far</h3><ul>{research_progress}</ul><p>{esc(DATA['research']['focus'])}</p></div>
  <figure class="research-figure"><div class="research-flow">
    <div class="flow-step"><p class="eyebrow">Pair distribution input</p><img src="./assets/research-input.svg" width="320" height="180" alt="Schematic total and partial pair distribution curves"><p>Local distances, encoded as distributions</p></div>
    <div class="flow-step flow-model"><span class="flow-arrow" aria-hidden="true">→</span><strong>E(3)-equivariant<br> flow matching</strong><p>Composition + physical constraints</p><span class="flow-arrow" aria-hidden="true">→</span></div>
    <div class="flow-step"><p class="eyebrow">3D structure candidates</p><img src="./assets/research-output.svg" width="320" height="180" alt="Schematic periodic atomistic structure candidate"><p>Generate, relax with MLIP, and evaluate</p></div>
  </div><figcaption>PDF means pair distribution function here. This is a conceptual workflow; the curves and structure are illustrative.</figcaption></figure>
</div></section>

<section class="section wrap" id="work" aria-labelledby="work-title">
  <div class="section-heading"><div><p class="eyebrow">Selected work</p><h2 id="work-title">From research questions<br>to working systems.</h2></div><p>Materials modelling, research software,<br>structure analysis, and generative AI.</p></div>
  <div class="project-grid">{''.join(cards)}</div>
  <div class="wider-work"><p class="eyebrow">More of my background</p><div class="wider-grid">{wider_work}</div></div>
</section>

<section class="about-band" id="about" aria-labelledby="about-title"><div class="section wrap about-grid"><div><p class="eyebrow">About me</p><h2 id="about-title">A path through materials,<br>mathematics, and engineering.</h2><p class="about-intro">{esc(DATA['about'][0])}</p><p>{esc(DATA['about'][1])}</p><p>{esc(DATA['about'][2])}</p><a class="text-link" href="./{CV}"{EXT}>Read my CV (PDF) {ARROW_EXT}</a> · <a class="text-link" href="#publications">Two publications ↓</a><div class="beyond-work"><h3>Beyond work</h3><p>Away from research, my interests include hiking, cycling, and driving.</p><ul aria-label="Personal interests">{interests}</ul></div></div><ol class="education-list">{education}</ol></div></section>

<section class="section wrap publications" id="publications" aria-labelledby="publications-title"><div class="section-heading"><div><p class="eyebrow">Publications</p><h2 id="publications-title">Earlier work in materials<br>&amp; chemistry.</h2></div><p>Collaborative papers from my undergraduate years.</p></div><ol class="publication-list">{publications}</ol></section>

<section class="contact-band" id="contact" aria-labelledby="contact-title"><div class="wrap contact-grid"><div><p class="eyebrow">Get in touch</p><h2 id="contact-title">Let’s connect.</h2><p>For a research conversation, a collaboration,<br>an engineering opportunity, or just to say hello.</p></div><div class="contact-links"><a class="email-link" href="mailto:{DATA['email']}">{DATA['email']} {ARROW_EXT}</a><div><a href="{DATA['github']}"{EXT}>GitHub {ARROW_EXT}</a><a href="{DATA['linkedin']}"{EXT}>LinkedIn {ARROW_EXT}</a></div><span>Based in Japan · Chinese / English / Learning Japanese</span></div></div></section>
</main>'''

(OUT / 'index.html').write_text(
    layout(
        'Fanze Meng — Materials, Mathematics & Computing',
        'Computational materials research at Institute of Science Tokyo, machine learning for atomic structures, and scientific software developed at Volvo Cars.',
        body,
        extra_head=f'<script defer src="./assets/lattice.js?v={LATTICE_VERSION}"></script>\n  ',
    )
)

projects_root = OUT / 'projects'
projects_root.mkdir(parents=True, exist_ok=True)
projects_redirect = '''<main id="main" class="wrap error-page"><p class="eyebrow">Selected work</p><h1>Redirecting to selected work.</h1><p>All project case studies are listed on the main portfolio page.</p><a class="button" href="../index.html#work">View selected work →</a></main>'''
(projects_root / 'index.html').write_text(
    layout(
        'Selected work — Fanze Meng',
        'Project case studies in computational materials, research software, and machine learning.',
        projects_redirect,
        'projects/',
        '../',
        extra_head='<meta name="robots" content="noindex">\n  <meta http-equiv="refresh" content="0; url=../index.html#work">\n  ',
        canonical_url=f"{DATA['url']}/#work",
    )
)

for i, p in enumerate(DATA['projects']):
    next_p = DATA['projects'][(i + 1) % len(DATA['projects'])]
    methods = ''.join(f'<li>{esc(m)}</li>' for m in p['methods'])
    detail = f'''<main id="main" class="case-main wrap"><a class="back-link" href="../../index.html#work">← Selected work</a>
    <header class="case-header"><p class="eyebrow">Case study {p['number']} / {esc(p['category'])}</p><h1>{esc(p['title'])}</h1><p class="case-subtitle">{esc(p['subtitle'])}</p>
    <dl class="case-meta"><div><dt>Context</dt><dd>{esc(p['context'])}</dd></div><div><dt>Period</dt><dd>{esc(p['date'])}</dd></div></dl>{tags(p['tags'])}</header>
    {case_figure(p, OUT / 'assets')}
    <div class="case-grid"><aside class="case-highlight"><p class="eyebrow">Project outcome</p><p>{esc(p['result'])}</p></aside>
    <div class="case-copy"><section><h2>The problem</h2><p>{esc(p['problem'])}</p></section><section><h2>My contribution</h2><p>{esc(p['contribution'])}</p></section><section><h2>Methods &amp; implementation</h2><ul>{methods}</ul></section>{project_evidence(p['slug'])}<section><h2>Outcome</h2><p>{esc(p['outcome'])}</p></section></div></div>
    <div class="case-next"><a href="../../index.html#work">← All selected work</a><a href="../{next_p['slug']}/index.html">Next: {esc(next_p['title'])} →</a></div></main>'''
    folder = projects_root / p['slug']
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'index.html').write_text(layout(p['title'] + ' — Fanze Meng', p['summary'], detail, f"projects/{p['slug']}/", '../../'))

# Absolute root paths keep the error page usable for deeply nested unknown URLs.
error = '''<main id="main" class="wrap error-page"><p class="eyebrow">404 / Page not found</p><h1>This page isn’t here.</h1><p>You can return to the portfolio to explore my work.</p><a class="button" href="/">Back to the portfolio →</a></main>'''
(OUT / '404.html').write_text(
    layout(
        'Page not found — Fanze Meng',
        'Return to Fanze Meng’s portfolio.',
        error,
        '404.html',
        '/',
        extra_head='<meta name="robots" content="noindex">\n  ',
    )
)
(OUT / '.nojekyll').touch()
(OUT / 'robots.txt').write_text(f"User-agent: *\nAllow: /\nSitemap: {DATA['url']}/sitemap.xml\n")
urls = [''] + [f"projects/{p['slug']}/" for p in DATA['projects']]
(OUT / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + ''.join(f'<url><loc>{DATA["url"]}/{u}</loc></url>' for u in urls)
    + '</urlset>'
)
print(f"Built {len(urls)} pages, /projects/ redirect, and a 404 page in {OUT}")
