#!/usr/bin/env python3
"""Create the general public CV from content.json in the website's Georgia / Arial typography."""
from pathlib import Path
from html import escape
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'content.json').read_text())
projects = {p['slug']: p for p in data['projects']}
background = {b['title']: b for b in data['background']}

FONTS = Path('/System/Library/Fonts/Supplemental')
for name, file in [
    ('Body', 'Arial.ttf'),
    ('BodyBold', 'Arial Bold.ttf'),
    ('BodyItalic', 'Arial Italic.ttf'),
    ('Display', 'Georgia.ttf'),
    ('DisplayItalic', 'Georgia Italic.ttf'),
]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold', italic='BodyItalic', boldItalic='BodyBold')

INK, GREEN, MUTED = [colors.HexColor(c) for c in ['#20352c', '#215f48', '#526458']]
styles = {
    'name': ParagraphStyle('name', fontName='Display', fontSize=28, leading=32, textColor=INK, spaceAfter=5),
    'subtitle': ParagraphStyle('subtitle', fontName='DisplayItalic', fontSize=12.5, leading=16, textColor=GREEN, spaceAfter=5),
    'contact': ParagraphStyle('contact', fontName='Body', fontSize=9.2, leading=12.8, textColor=MUTED),
    'intro': ParagraphStyle('intro', fontName='Body', fontSize=9.6, leading=13.5, textColor=INK, spaceAfter=6),
    'section': ParagraphStyle('section', fontName='Display', fontSize=15, leading=19, textColor=GREEN, spaceBefore=11, spaceAfter=5, keepWithNext=True),
    'heading': ParagraphStyle('heading', fontName='BodyBold', fontSize=9.5, leading=13, textColor=INK),
    'date': ParagraphStyle('date', fontName='Body', fontSize=9, leading=13, textColor=MUTED, alignment=2),
    'body': ParagraphStyle('body', fontName='Body', fontSize=9.2, leading=12.6, textColor=INK, spaceAfter=3.8),
    'meta': ParagraphStyle('meta', fontName='Body', fontSize=8.9, leading=12.2, textColor=MUTED, spaceAfter=4),
    'bullet': ParagraphStyle('bullet', fontName='Body', fontSize=9.2, leading=12.6, textColor=INK, leftIndent=11, firstLineIndent=-11, spaceAfter=3.2),
}

story = []


def clean(text):
    return escape(text).replace('R²', 'R<super>2</super>')


def p(text, style='body'):
    return Paragraph(text, styles[style])


def section(text):
    story.append(p(text, 'section'))


def row(label, date):
    t = Table([[p(label, 'heading'), p(date, 'date')]], colWidths=[370, 137], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    story.append(t)


def bullet(text):
    story.append(p('• ' + text, 'bullet'))


# Page 1: Identity, Education, Current research, Master's thesis
story.append(p(escape(data['name']), 'name'))
story.append(p('Materials science, engineering mathematics, and computing', 'subtitle'))
story.append(p('Japan  |  <link href="mailto:' + data['email'] + '">' + data['email'] + '</link>', 'contact'))
story.append(p(
    '<link href="' + data['url'] + '">dmpoolm.github.io</link>  |  '
    '<link href="' + data['github'] + '">GitHub</link>  |  '
    '<link href="' + data['linkedin'] + '">LinkedIn</link>',
    'contact',
))
story.append(Spacer(1, 9))
story.append(p(clean(data['cv_summary']), 'intro'))

section('Education')
for e in data['education']:
    row(escape(e['school']), escape(e['date']))
    story.append(p(escape(e['degree'].replace('·', '|')) + '  ·  ' + escape(e['detail'])))
story.append(p('Completed the Chalmers MSc in June 2026; began a second MSc focused on computational materials at Science Tokyo in October 2026.', 'meta'))

section('Current research')
row('Institute of Science Tokyo | Tateyama–Ando Lab', 'Oct 2026 – present')
research_summary = data['research']['summary'].replace('I’m developing', 'Developing')
story.append(p(clean(research_summary)))
for item in data['research']['implemented']:
    bullet(clean(item))
story.append(p(clean(data['research']['focus']), 'meta'))

thesis = projects['robot-code-agent']
section('Master\u2019s thesis')
row('Chalmers × Volvo Cars | LLM code agent for industrial robots', escape(thesis['date']))
for item in thesis['methods']:
    bullet(clean(item))

# Page 2: Engineering experience, Research & experimental background, Skills, Publications
story.append(PageBreak())

mc = projects['material-centre']
ss = projects['stress-strain-prediction']
edf = background['Energy & manufacturing']
section('Engineering experience')
row('Volvo Cars | Materials &amp; AI internship', escape(mc['date']))
bullet(clean('Owned “Material Centre” (Streamlit, Plotly, Docker), combining 3,665 polymer grades (18 suppliers) and 75 CAE stress–strain datasets with PCA similarity search (top-5 closest grades); deployed on Volvo\u2019s internal ML platform for user testing by ~100 engineers across 10 teams.'))
bullet(clean(ss['methods'][0] + ' Reached validation R² = 0.89 with Monte Carlo dropout uncertainty estimates and a physics-informed variant (modulus, smoothness, and boundary-condition losses).'))
bullet('Implemented a conditional GAN (TensorFlow) predicting 2D FEM stress fields from microstructure images, evaluated with SSIM and L2 error maps; used Azure for training and data management.')
story.append(Spacer(1, 4))
row('EDF, China R&amp;D Center | R&amp;D Assistant', 'Jun 2024 – Sep 2024')
edf_desc = edf['description'].replace('At EDF’s China R&D Center, contributed', 'Contributed')
story.append(p(clean(edf_desc)))

ed = projects['structure-screening']
gnn = background['GNN catalyst screening']
lab = background['Materials in the lab']
hpc = background['Scientific computing']
section('Research &amp; experimental background')
row('Tohoku University | COLABS research exchange', escape(ed['date']))
bullet(clean(gnn['description']))
bullet('Built a graph-similarity clustering pipeline (RDKit) for 3D electron diffraction structure candidates, achieving a 97.2% average reduction in manual verification across 7 experimental datasets (2,127 structures); compared Morgan-fingerprint classifiers (SVM, XGBoost; 88.7% best CV accuracy).')
story.append(Spacer(1, 4))
row('Undergraduate laboratory research &amp; scientific computing', '2021 – 2024')
bullet(clean('Queen Mary University of London: ' + lab['description']))
bullet(clean('Chalmers University of Technology: ' + hpc['description']))

section('Skills &amp; interests')
for s in data['skills']:
    if s['label'] == 'Languages':
        story.append(p(
            '<b>Languages &amp; interests:</b> ' + clean(s['value'])
            + '  ·  Personal interests: ' + escape(', '.join(x.lower() for x in data['interests'])) + '.'
        ))
    else:
        story.append(p('<b>' + escape(s['label']) + ':</b> ' + clean(s['value'])))

section('Publications')
story.append(p('Collaborative papers from undergraduate study.', 'meta'))
for pub in data['publications']:
    story.append(p(
        escape(pub['authors']) + '. ' + escape(pub['title']) + '. <i>'
        + escape(pub['venue']) + '</i> (' + pub['year'] + '). '
        + '<link href="https://doi.org/' + pub['doi'] + '">doi:' + pub['doi'] + '</link>.'
    ))


def page_frame(canvas, doc):
    w, h = A4
    canvas.saveState()
    canvas.setFillColor(colors.HexColor('#215f48'))
    canvas.rect(0, h - 10, w, 10, fill=1, stroke=0)
    canvas.setStrokeColor(colors.HexColor('#cbd8c5'))
    canvas.line(44, 34, w - 44, 34)
    canvas.setFillColor(MUTED)
    canvas.setFont('Body', 9)
    canvas.drawString(44, 19, 'Fanze Meng | dmpoolm.github.io')
    canvas.drawRightString(w - 44, 19, f'{doc.page} / 2')
    canvas.restoreState()


output = ROOT / 'assets' / 'Fanze_Meng_Resume.pdf'
doc = SimpleDocTemplate(
    str(output),
    pagesize=A4,
    leftMargin=44,
    rightMargin=44,
    topMargin=28,
    bottomMargin=42,
    title='Fanze Meng - Curriculum Vitae',
    author='Fanze Meng',
)
doc.build(story, onFirstPage=page_frame, onLaterPages=page_frame)
print(output)
