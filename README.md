# Fanze Meng — Personal Portfolio

Source repository for [dmpoolm.github.io](https://dmpoolm.github.io/), a personal research and engineering portfolio covering computational materials, engineering mathematics, machine learning, and scientific software.

## Design & Architecture

- **Zero-dependency static site generator:** Built with Python 3.9+ standard library (`scripts/build.py`), compiling structured data from `content.json` into semantic HTML, programmatic SVG schematics, `sitemap.xml`, `robots.txt`, and a custom `404.html`.
- **Single-source public CV:** `scripts/make_resume.py` generates a two-page public PDF CV (`assets/Fanze_Meng_Resume.pdf`, served for download as `Fanze_Meng_CV.pdf`) directly from `content.json` using matching Georgia / Arial typography and colour palette, without private contact details such as a phone number.
- **Automated pre-deploy verification:** `scripts/check.py` verifies heading hierarchy, required metadata, Open Graph / Twitter cards, local links and fragment anchors, PDF/PNG/ICO asset integrity, and minimum CSS font sizes (`>= 11px`) before GitHub Pages deployment.
- **No external runtime dependencies:** No JavaScript frameworks, third-party fonts, analytics trackers, or cookies. Navigation remains functional with JavaScript disabled.

## Repository Structure

```text
.
├── content.json                  # Single source of truth for bio, research, projects, skills, education, publications
├── assets/
│   ├── site.css                  # Editorial-scientific responsive stylesheet
│   ├── site.js                   # Progressive-enhancement section highlight via IntersectionObserver
│   ├── Fanze_Meng_Resume.pdf     # Generated two-page public CV
│   ├── social-preview.png        # 1200 × 630 Open Graph / Twitter preview card
│   ├── favicon.svg               # Vector monogram favicon
│   └── favicon.ico               # Multi-size fallback favicon
├── scripts/
│   ├── build.py                  # Static site & programmatic SVG generator (outputs to public/)
│   ├── check.py                  # Automated HTML, anchor, asset, and CSS checks
│   ├── make_resume.py            # Regenerates assets/Fanze_Meng_Resume.pdf (requires reportlab)
│   └── make_brand_assets.py      # Regenerates social-preview.png & favicon.ico (requires Pillow)
└── .github/workflows/pages.yml   # GitHub Actions build, check, and GitHub Pages deployment
```

## Local Build & Preview

Requires only Python 3.9+ (no packages to install for building and checking the site):

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000 --directory public --bind 127.0.0.1
```

Then open `http://127.0.0.1:8000/`. `public/` is generated on build and ignored by Git.

To regenerate optional binary assets locally (uses macOS system Georgia / Arial fonts):

```sh
python3 scripts/make_resume.py        # requires reportlab
python3 scripts/make_brand_assets.py  # requires Pillow
```

## Notes on Confidentiality & Schematics

Industrial projects are presented at an architectural and methodological level without hosting proprietary source code, internal screenshots, or confidential datasets. All diagrams on the site are original conceptual schematics generated programmatically in `scripts/build.py`.

## Deployment

Pushing to `main` triggers `.github/workflows/pages.yml`, which runs `scripts/build.py` and `scripts/check.py` before uploading `public/` to GitHub Pages.
