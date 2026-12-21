"""Build the GitHub Pages site into _site/.

Run from the repository root:  python scripts/build_site.py
Needs the `markdown` package (pip install markdown).

Sources:
  site/pages/*.html   page bodies (landing pages, hand-written)
  site/style.css      shared stylesheet
  SKILL.md            rendered as the full reference page
  docs/SKILL.es.md    Spanish translation of SKILL.md, rendered at es/skill/
  examples/*.md       rendered as example pages
"""

import html
import re
import shutil
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
BASE = "https://tsu007.github.io/legal-spain-super-skill"
REPO = "https://github.com/tsu007/legal-spain-super-skill"

# Landing pages: source body -> output path, title, description, language, alternate page
PAGES = [
    {
        "src": "site/pages/index.en.html",
        "out": "index.html",
        "lang": "en",
        "title": "Legal Super-Skill — Spain: a Claude skill for Spanish and EU law",
        "desc": "Free, open-source Claude skill for legal work under Spanish and EU law: contract review, NDA triage, RGPD + LOPDGDD, AEPD practice, compliance and Spanish templates.",
        "alt": ("es", "es/index.html"),
    },
    {
        "src": "site/pages/index.es.html",
        "out": "es/index.html",
        "lang": "es",
        "title": "Legal Super-Skill — España: skill de Claude para Derecho español y de la UE",
        "desc": "Skill de Claude gratuita y de código abierto para trabajo jurídico con Derecho español y de la UE: contratos, NDA, RGPD + LOPDGDD, AEPD, compliance y plantillas en español.",
        "alt": ("en", "index.html"),
    },
]

EXAMPLES = {
    "nda-triage": "Example: NDA triage under Ley 1/2019",
    "contract-review": "Example: SaaS contract review (customer side)",
    "breach-response": "Example: ransomware incident — what to notify and when",
    "erasure-request": "Example: erasure request with bloqueo (art. 32 LOPDGDD)",
    "risk-memo": "Example: risk memo — no whistleblowing channel (Ley 2/2023)",
}

EXAMPLES_ES = {
    "nda-triage": "Ejemplo: clasificación de un acuerdo de confidencialidad (Ley 1/2019)",
    "contract-review": "Ejemplo: revisión de un contrato de software como servicio",
    "breach-response": "Ejemplo: ataque de secuestro de datos — qué notificar y cuándo",
    "erasure-request": "Ejemplo: solicitud de supresión con bloqueo (art. 32 LOPDGDD)",
    "risk-memo": "Ejemplo: evaluación de riesgo — empresa sin canal de denuncias (Ley 2/2023)",
}

MD_EXT = ["tables", "fenced_code", "toc", "sane_lists"]


def rel(out_path: str, target: str) -> str:
    """Relative link from one output page to another output path."""
    if out_path == "404.html":  # served at any address, so use absolute links
        return f"{BASE}/{target}"
    depth = out_path.count("/")
    return "../" * depth + target


def layout(out_path, lang, title, desc, body, alt=None):
    canonical = f"{BASE}/{out_path}".replace("/index.html", "/")
    alt_links = ""
    lang_switch = ""
    if alt:
        alt_lang, alt_path = alt
        alt_url = f"{BASE}/{alt_path}".replace("/index.html", "/")
        alt_links = (
            f'<link rel="alternate" hreflang="{lang}" href="{canonical}">\n'
            f'<link rel="alternate" hreflang="{alt_lang}" href="{alt_url}">\n'
        )
        label = "Español" if alt_lang == "es" else "English"
        lang_switch = f'<a href="{rel(out_path, alt_path)}" hreflang="{alt_lang}">{label}</a>'
    home = rel(out_path, "index.html" if lang == "en" else "es/index.html")
    nav_ref = "Reference" if lang == "en" else "Texto de la habilidad"
    nav_ex = "Examples" if lang == "en" else "Ejemplos"
    nav_help = "Contribute" if lang == "en" else "Colaborar"
    disclaimer = (
        "Not legal advice. Drafts for review by an abogado colegiado. Always check the consolidated text on BOE."
        if lang == "en"
        else "No constituye asesoramiento jurídico. Borradores para revisión por un abogado colegiado. Comprueba siempre el texto consolidado en el BOE."
    )
    credits = (
        "MIT · Based on legal-super-skill by get-zeked"
        if lang == "en"
        else "Licencia MIT · Basada en legal-super-skill de get-zeked"
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
{alt_links}<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/social-preview.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{rel(out_path, 'icon.png')}">
<link rel="stylesheet" href="{rel(out_path, 'style.css')}">
</head>
<body>
<header class="top">
  <a class="brand" href="{home}">⚖️ Legal Super-Skill <span>España</span></a>
  <nav>
    <a href="{rel(out_path, 'skill/index.html' if lang == 'en' else 'es/skill/index.html')}">{nav_ref}</a>
    <a href="{home}#examples">{nav_ex}</a>
    <a href="{home}#contribute">{nav_help}</a>
    <a href="{REPO}">GitHub</a>
    {lang_switch}
  </nav>
</header>
<main>
{body}
</main>
<footer>
  <p>{disclaimer}</p>
  <p><a href="{REPO}">github.com/tsu007/legal-spain-super-skill</a> · {credits}</p>
</footer>
</body>
</html>
"""


LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+\.)\s")


def space_lists(text: str) -> str:
    """Python-Markdown needs a blank line before a list; GitHub does not."""
    out, fenced, prev = [], False, ""
    for line in text.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        elif (not fenced and LIST_ITEM.match(line) and prev.strip()
              and not LIST_ITEM.match(prev) and not prev.startswith(("  ", ">", "|"))):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def render_md(text: str) -> str:
    text = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)  # drop front matter
    text = space_lists(text)
    md = markdown.Markdown(extensions=MD_EXT)
    return md.convert(text)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / ".nojekyll").write_text("")
    shutil.copy(ROOT / "site/style.css", OUT / "style.css")
    shutil.copy(ROOT / ".github/social-preview.png", OUT / "social-preview.png")
    shutil.copy(ROOT / ".claude-plugin/icon.png", OUT / "icon.png")

    urls = []

    for p in PAGES:
        body = (ROOT / p["src"]).read_text()
        dest = OUT / p["out"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(layout(p["out"], p["lang"], p["title"], p["desc"], body, p["alt"]))
        urls.append(p["out"])

    # Full reference
    skill_html = render_md((ROOT / "SKILL.md").read_text())
    intro = (
        '<p class="note">This page shows the full <code>SKILL.md</code>, the instructions Claude follows. '
        f'<a href="{REPO}/blob/main/SKILL.md">Edit it on GitHub</a> or '
        f'<a href="{REPO}/issues/new?template=correction.yml">report a correction</a>.</p>'
    )
    out = "skill/index.html"
    (OUT / "skill").mkdir()
    (OUT / out).write_text(
        layout(out, "en", "Full reference — Legal Super-Skill (Spain)",
               "The complete Claude skill for Spanish and EU legal work: contracts, NDAs, RGPD + LOPDGDD, compliance, templates and checklists.",
               f'<article class="doc">{intro}{skill_html}</article>',
               ("es", "es/skill/index.html"))
    )
    urls.append(out)

    # Spanish translation of the reference
    es_md = (ROOT / "docs/SKILL.es.md").read_text()
    es_md = es_md.replace("](../SKILL.md)", f"]({REPO}/blob/main/SKILL.md)")
    intro = (
        '<p class="note">Traducción de consulta de <code>SKILL.md</code>. '
        f'<a href="{REPO}/blob/main/docs/SKILL.es.md">Ver o editar en GitHub</a> · '
        f'<a href="{rel("es/skill/index.html", "skill/index.html")}">versión original en inglés</a>.</p>'
    )
    out = "es/skill/index.html"
    (OUT / "es/skill").mkdir(parents=True)
    (OUT / out).write_text(
        layout(out, "es", "Texto completo de la habilidad — Legal Super-Skill (España)",
               "Traducción al español de la habilidad de Claude para Derecho español y de la UE: contratos, acuerdos de confidencialidad, RGPD + LOPDGDD, cumplimiento normativo, plantillas y listas de comprobación.",
               f'<article class="doc">{intro}{render_md(es_md)}</article>',
               ("en", "skill/index.html"))
    )
    urls.append(out)

    # Examples, in English and Spanish
    (OUT / "examples").mkdir()
    (OUT / "es/examples").mkdir(parents=True, exist_ok=True)
    for slug, title in EXAMPLES.items():
        has_es = slug in EXAMPLES_ES
        body = render_md((ROOT / "examples" / f"{slug}.md").read_text())
        edit = f'<p class="note"><a href="{REPO}/blob/main/examples/{slug}.md">View or edit this example on GitHub</a></p>'
        out = f"examples/{slug}.html"
        (OUT / out).write_text(
            layout(out, "en", f"{title} — Legal Super-Skill (Spain)",
                   f"{title}. Fictional example of the output of a Claude skill for Spanish and EU law.",
                   f'<article class="doc">{body}{edit}</article>',
                   ("es", f"es/examples/{slug}.html") if has_es else None)
        )
        urls.append(out)
        if has_es:
            title_es = EXAMPLES_ES[slug]
            body = render_md((ROOT / "examples/es" / f"{slug}.md").read_text())
            edit = f'<p class="note"><a href="{REPO}/blob/main/examples/es/{slug}.md">Ver o editar este ejemplo en GitHub</a></p>'
            out = f"es/examples/{slug}.html"
            (OUT / out).write_text(
                layout(out, "es", f"{title_es} — Legal Super-Skill (España)",
                       f"{title_es}. Ejemplo ficticio de los resultados de una habilidad de Claude para Derecho español y de la UE.",
                       f'<article class="doc">{body}{edit}</article>',
                       ("en", f"examples/{slug}.html"))
            )
            urls.append(out)

    # SEO files
    today = date.today().isoformat()
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        loc = f"{BASE}/{u}".replace("/index.html", "/")
        sitemap.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod></url>")
    sitemap.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sitemap) + "\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    (OUT / "404.html").write_text(
        layout("404.html", "en", "Page not found — Legal Super-Skill (Spain)", "Page not found.",
               f'<section class="hero"><h1>Page not found</h1><p><a href="{BASE}/">Go to the home page</a></p></section>')
    )
    print(f"Built {len(urls)} pages into {OUT}")


if __name__ == "__main__":
    main()
