"""Responsive, standalone case-study figures. Geometry is illustrative throughout."""
from html import escape
from math import dist
from random import Random

INK = '#203c32'
GREEN = '#22624c'
SAGE = '#87aa94'
PALE = '#dce8dc'
PAPER = '#fffffb'
COPPER = '#ab5428'


def line(d, color=GREEN, width=1.6, fill='none', extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def box(x, y, w, h, fill=PAPER, stroke=SAGE, radius=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'


def dot(x, y, radius=4, fill=GREEN, stroke='none'):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'


def text(x, y, label, size, color=INK, font='Arial, sans-serif', anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-family="{font}" text-anchor="{anchor}" {extra}>{escape(label)}</text>'


# Each illustration occupies 220 × 140 units. No industrial samples are loaded.
def materials():
    sources = ''
    for x, label, count in [(16, 'Global', '3,665'), (119, 'CAE', '75')]:
        sources += box(x, 21, 85, 79, PALE) + box(x, 16, 85, 79)
        sources += text(x+42, 41, label, 15, GREEN) + text(x+42, 74, count, 24, INK, 'Georgia, serif')
    sources += line('M58 105v13h104v-13', SAGE) + dot(110, 118, 5, COPPER)

    projection = line('M22 10V122H204', SAGE)
    for x,y in [(37,101),(48,76),(63,95),(66,65),(84,72),(90,44),(110,68),(126,32),
                (136,57),(152,40),(159,68),(172,27),(184,49),(190,17)]:
        projection += dot(x,y,4.6,SAGE)
    projection += line('M26 112L195 21M84 21L137 120', GREEN, 1.6, extra='stroke-dasharray="5 5"')
    projection += dot(110,70,7,COPPER,PAPER)

    target = (110,70)
    grades = [(23,35),(35,78),(59,116),(65,41),(71,79),(86,58),(103,20),(114,99),
              (132,47),(136,83),(145,121),(170,29),(186,60),(195,98)]
    nearest = sorted(grades, key=lambda p: dist(p, target))[:5]
    ranking = dot(*target, 44, PALE, SAGE)
    for x,y in grades:
        if (x,y) in nearest:
            ranking += line(f'M110 70L{x} {y}') + dot(x,y,6,GREEN,PAPER)
        else:
            ranking += dot(x,y,4,SAGE)
    ranking += dot(*target,8,COPPER,PAPER)

    curves = line('M21 14V119H201', SAGE)
    for i, color in enumerate([SAGE, GREEN, '#b6c4a3', '#649780', COPPER]):
        curves += line(f'M22 118C{36+i*4} {55+i*7} 65 {40+i*10} 101 {38+i*8}S165 {21+i*14} 193 {12+i*13}', color, 2.7)
    return sources, projection, ranking, curves


def prediction():
    rng = Random(101)
    features = '<clipPath id="micro"><rect x="12" y="17" width="106" height="106"/></clipPath>'
    features += box(12,17,106,106,PALE) + '<g clip-path="url(#micro)">'
    for _ in range(39):
        x,y = rng.randrange(12,118),rng.randrange(17,123)
        features += f'<ellipse cx="{x}" cy="{y}" rx="11" ry="4" transform="rotate({rng.randrange(180)} {x} {y})" fill="{rng.choice([GREEN,SAGE])}" opacity=".72"/>'
    features += '</g>' + line('M120 17L183 38M120 123L183 102',SAGE)
    for i in range(3):
        x = 142+i*12
        features += line(f'M{x} 42l37 -14v70l-37 14Z', GREEN, 1.3, (PAPER,PALE,SAGE)[i])

    tokens = ''
    for i in range(9):
        x = 22+20*i
        tokens += box(x,23,15,76,PALE,SAGE,1)
        for j in range(5):
            tokens += box(x+2,26+j*14,11,11,rng.choice([GREEN,SAGE,PAPER,'#bed6c5']),'none',0)
    tokens += line('M22 109v6h175v-6',GREEN) + dot(110,115,4,COPPER)

    encoder = ''
    for i in range(6):
        y = 102-i*16
        encoder += line(f'M29 {y}l40 -14h122l-40 14Z',GREEN,1.3,PAPER if i else PALE)
        encoder += line(f'M29 {y}v10h122v-10ZM151 {y}l40 -14v10l-40 14Z',GREEN,1.3,SAGE if i else GREEN)
    for i in range(4):
        encoder += line(f'M{51+i*27} 22l40 -14',SAGE,1)
    encoder += line('M17 113H8V22h9',COPPER,2)

    curve = line('M20 12V120H202',SAGE)
    curve += line('M21 119C38 43 67 25 103 29S156 16 194 8L194 56C148 62 146 75 101 69S41 79 21 119Z','none',0,'#f1d9c4')
    curve += line('M21 119C35 55 65 44 101 49S151 40 194 32',COPPER,3)
    curve += line('M174 13h9m-4 0v45m-5 0h9',COPPER)
    curve += dot(179,35,5,COPPER,PAPER)
    return features, tokens, encoder, curve


def screening():
    candidates = ''
    for dx,dy in [(0,0),(28,14),(56,28)]:
        candidates += f'<g transform="translate({dx} {dy})">' + box(24,9,112,92)
        candidates += line('M34 71L100 20L122 54L75 88Z M34 71L122 54M75 88L100 20',SAGE)
        for x,y in [(34,71),(100,20),(122,54),(75,88),(78,61)]:
            candidates += dot(x,y,6,GREEN if y!=61 else COPPER,PAPER)
        candidates += '</g>'

    nodes = [(23,85),(63,52),(115,74),(164,40),(195,79),(145,113),(62,12),(76,118)]
    graph = ''
    for a,b in [(0,1),(1,6),(1,2),(2,3),(3,4),(4,5),(5,2),(2,7)]:
        graph += line('M{} {}L{} {}'.format(*nodes[a],*nodes[b]), GREEN,2.6)
    for i,(x,y) in enumerate(nodes):
        graph += dot(x,y,10 if i==2 else 8,COPPER if i==2 else GREEN,PAPER)

    # The distance matrix and cluster sketch use the same synthetic points.
    groups = [[(33,36),(54,26),(53,51)],[(100,108),(114,86),(125,110)],[(156,40),(185,43),(172,62)]]
    points = sum(groups, [])
    matrix = ''
    for i,a in enumerate(points):
        for j,b in enumerate(points):
            shade = [GREEN,'#54866e','#8db19c','#b4cfbd',PALE][min(4, int(dist(a,b)/24))]
            matrix += box(52+13*i,12+13*j,12,12,shade,'none',0)
    clusters = ''
    for i,(x,y) in enumerate([(46,38),(113,101),(171,48)]):
        clusters += dot(x,y,33,PALE,SAGE)
        for j,point in enumerate(groups[i]):
            clusters += dot(*point,7 if j==1 else 5,COPPER if j==1 else GREEN,PAPER)
    return candidates, graph, matrix, clusters


def agent():
    manuals = ''
    for i in range(3):
        x,y = 44+i*15,8+i*9
        manuals += box(x,y,102,105,PAPER)
        manuals += line(f'M{x+14} {y+17}h39',GREEN,4)
        for j in range(5):
            manuals += line(f'M{x+14} {y+35+j*13}h{62 if j==4 else 72}',SAGE,2)
    manuals += box(82,68,86,12,'#f3dbc4','none',1) + line('M88 74h72',COPPER,2)

    retrieval = ''
    for i in range(4):
        y = 15+i*30
        retrieval += box(16,y,83,21,PALE if i!=1 else PAPER)
        retrieval += line(f'M25 {y+10}h{52+i*4}',COPPER if i==1 else GREEN,2.4)
    retrieval += line('M100 55H127L149 72M100 115H127L149 84',COPPER,2)
    retrieval += dot(168,77,26,PAPER,GREEN) + line('M187 96l19 19',GREEN,5)
    retrieval += line('M155 72h26M155 82h17',COPPER,3)

    program = box(23,14,174,112)
    program += line('M24 37H196',SAGE)
    for i in range(3):
        program += dot(37+i*12,26,3,[COPPER,SAGE,GREEN][i])
    for i,(indent,w) in enumerate([(0,87),(15,99),(15,72),(15,107),(0,46)]):
        program += line(f'M{40+indent} {53+i*15}h{w}',COPPER if i in (0,4) else GREEN,4)

    jobs = line('M24 70H57V25H87M57 70H87M57 70V115H87',GREEN,2)
    jobs += dot(24,70,8,COPPER)
    for y in [9,54,99]:
        jobs += box(86,y,107,32)
        for x in [98,108,118,128]:
            jobs += line(f'M{x} {y+10}v12',GREEN,3)
        jobs += dot(178,y+16,4,SAGE)
    return manuals, retrieval, program, jobs


# Lines are kept short enough for both the landscape and portrait figures.
FIGURES = {
    'material-centre': (materials, [
        ('Inputs', 'Two catalogues', '3,665 polymer grades.', '75 CAE materials.', 'One target profile'),
        ('Transform', 'Shared PCA space', 'Fit scaling and PCA on', 'the global grades. Keep', 'up to two components.'),
        ('Search', 'Nearest matches', 'Rank each catalogue by', 'Euclidean distance to', 'the target in PCA space.'),
        ('Compare', 'Two shortlists', 'Show five matches per', 'catalogue. Compare', 'available CAE curves.'),
    ]),
    'stress-strain-prediction': (prediction, [
        ('Image', 'ResNet-101', '512 × 512 image.', '2,048 feature channels.', 'Spatial attention'),
        ('Sequence', 'Feature projection', 'Pool to 1 × 200, project', 'to 256 features per step', 'and add position codes.'),
        ('Prediction', 'Transformer', '6 layers · 16 heads each.', 'Regression head with', 'one output per step'),
        ('Inference', 'Curve and spread', '10 dropout passes.', 'Pointwise mean and', 'standard deviation'),
    ]),
    'structure-screening': (screening, [
        ('Diffraction', '3D candidates', '2,127 structures from', 'seven experimental', 'diffraction datasets'),
        ('Connectivity', 'Atomic graphs', 'Represent atoms as', 'nodes and their bonds', 'as edges.'),
        ('Similarity', 'Pairwise distances', 'Compare graph features.', 'Darker cells indicate', 'smaller distances.'),
        ('Screening', 'Manual review', 'Group similar structures', 'and select examples for', 'expert inspection.'),
    ]),
    'robot-code-agent': (agent, [
        ('Source', 'ABB manuals', 'Parse documentation', 'on RAPID syntax and', 'API usage.'),
        ('Retrieval', 'Task context', 'Retrieve sections that', 'match the requested', 'manufacturing task.'),
        ('Generation', 'RAPID program', 'The LLM uses the task', 'and retrieved material', 'to draft robot code.'),
        ('Validation', 'HPC benchmark', 'Run code checks across', 'about 50 tasks to study', 'performance at scale.'),
    ]),
}


def render(stages, illustrations, columns, title, description):
    compact = columns == 1
    w, h = (360, 174) if compact else (300, 374)
    rows = len(stages) // columns
    width, height = w * columns, h * rows
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">',
        f'<title>{escape(title)}</title><desc>{escape(description)}</desc>',
        '<defs><pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r=".8" fill="#c0d3c4"/></pattern></defs>',
        '<rect width="100%" height="100%" fill="#f0f5ed"/>',
    ]
    for i, ((section, heading, *lines), art) in enumerate(zip(stages, illustrations)):
        row, col = divmod(i, columns)
        parts.append(f'<g transform="translate({col*w} {row*h})">')
        if row:
            parts.append(line(f'M12 0H{w-12}', '#ccdacd', 1))
        x = 148 if compact else 28
        parts.append(text(x, 32 if compact else 38, f'{i+1:02}   /   {section.upper()}',
                          12 if compact else 14, COPPER, anchor='start', extra='font-weight="bold" letter-spacing="1.2"'))
        if col < columns-1:
            parts.append(line('M194 33H294m-7 -5l7 5 -7 5', SAGE))
        elif not compact:
            parts.append(line('M194 33H266', SAGE))
            parts.append(dot(270,33,4,COPPER))
        placement = 'translate(5 42) scale(.62)' if compact else 'translate(40 71)'
        parts.append(f'<g transform="{placement}"><rect width="220" height="140" fill="url(#dots)"/>{art}</g>')
        parts.append(text(x, 65 if compact else 258, heading, 21 if compact else 26, INK, 'Georgia, serif', 'start'))
        for j, label in enumerate(lines):
            parts.append(text(x, (94+23*j) if compact else (291+25*j), label,
                              16 if compact else 18, '#415e50', anchor='start'))
        parts.append('</g>')
    parts.append('</svg>')
    return '\n'.join(parts)


def case_figure(project, folder):
    slug = project['slug']
    illustrate, stages = FIGURES[slug]
    illustrations = illustrate()
    assert len(illustrations) == len(stages) == 4
    description = ' '.join(f'{stage[1]}. {" ".join(stage[2:]).rstrip(".")}.' for stage in stages)
    for columns, suffix in [(4, ''), (2, '-tablet'), (1, '-mobile')]:
        svg = render(stages, illustrations, columns, project['title'], description + ' ' + project['figure_caption'])
        (folder / f'{slug}-workflow{suffix}.svg').write_text(svg)
    base = f'../../assets/{slug}-workflow'
    return f'''<figure class="case-figure">
      <picture>
        <source media="(max-width: 549px)" srcset="{base}-mobile.svg" width="360" height="696">
        <source media="(max-width: 979px)" srcset="{base}-tablet.svg" width="600" height="748">
        <img src="{base}.svg" width="1200" height="374" alt="{escape(description)}">
      </picture>
      <figcaption><span>{escape(project['figure_caption'])}</span><a href="{base}.svg" target="_blank" rel="noopener">Open figure (SVG) ↗</a></figcaption>
    </figure>'''
