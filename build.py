#!/usr/bin/env python3
"""Build the multi-page portfolio from src/.

Edit content in src/pages/*.html (FR and EN spans side by side), then run:
    python3 build.py
Pages are written at the repository root (GitHub Pages serves them as-is).
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"

PROJECTS = [
    # slug, title, FR role, EN role, cover image, cover class
    ("petit-savoir", "Petit Savoir", "Co-fondatrice · marque, site, ERP/CRM", "Co-founder · brand, website, ERP/CRM", "assets/img/psw-eljem-contenu.webp", "c-ps"),
    ("beauty-pass", "Beauty-Pass", "Marketing, partenaires &amp; automatisations IA", "Marketing, partners &amp; AI automations", "assets/img/mobile-bp.webp", "c-bp"),
    ("le-raccordement", "Le Raccordement", "Site industriel, plateforme &amp; réseaux sociaux", "Industrial website, platform &amp; social", "assets/img/shot-lr.webp", "c-lr"),
    ("alpen-health", "Alpen Health", "Identité de marque &amp; site bilingue", "Brand identity &amp; bilingual website", "assets/img/shot-alpen.webp", "c-al"),
    ("kiarsy", "Kiarsy", "Série de reels", "Reel series", "assets/video/kiarsy-s26.jpg", "c-ki"),
    ("archives", "Premiers projets|Early work", "The Bakers, BrandsRoom, Moka Matcha", "The Bakers, BrandsRoom, Moka Matcha", "assets/img/bk-c3.webp", "c-ar"),
    ("recherche", "Recherche|Research", "Mémoire · IA générative &amp; PME suisses", "Thesis · Generative AI &amp; Swiss SMEs", "", "c-re"),
]

NAV = [
    ("index.html", "Projets", "Work"),
    ("outils.html", "Outils", "Tools"),
    ("parcours.html", "Parcours", "Experience"),
    ("engagement.html", "Engagement", "Involvement"),
    ("contact.html", "Contact", "Contact"),
]


def bi(fr, en=None):
    if en is None or fr == en:
        return fr
    return f'<span lang="fr">{fr}</span><span lang="en">{en}</span>'


def title_html(t):
    return bi(*t.split("|")) if "|" in t else t


def title_text(t):
    return t.split("|")[0]


def header(active, lang="fr", file=None):
    cur = ' aria-current="page"'
    items = []
    for href, fr, en in NAV:
        a = '<a href="%s"%s>%s</a>' % (href, cur if href == active else "", bi(fr, en))
        if href == "index.html":
            sub = "".join(
                '<a href="%s.html"%s><span class="dd-n">%02d</span>%s</a>' % (
                    slug, cur if slug + ".html" == file else "", i, title_html(t))
                for i, (slug, t, *_rest) in enumerate(PROJECTS, 1))
            a = ('<div class="dd">%s<button class="dd-toggle" aria-label="Projets" aria-expanded="false">'
                 '<svg viewBox="0 0 12 12" width="10" height="10"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>'
                 '<div class="dd-menu">%s</div></div>') % (a, sub)
        items.append("      " + a)
    links = "\n".join(items)
    file = file or active
    other = ("../" + file) if lang == "en" else ("en/" + file)
    olang = "fr" if lang == "en" else "en"
    olabel = "Version française" if lang == "en" else "English version"
    return f'''<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html"><svg class="bmark" viewBox="0 0 40 24" aria-hidden="true"><use href="#bow"/></svg>Imen <i>Ketata</i></a>
    <button class="menu-btn" aria-label="Menu">Menu</button>
    <nav class="nav">
{links}
      <a class="lang" href="{other}" hreflang="{olang}" aria-label="{olabel}"><span class="l-fr">FR</span><span class="l-en">EN</span></a>
    </nav>
  </div>
</header>
'''


FOOTER = '''<footer class="site-foot">
  <div class="wrap">
    <span>© <span id="yr">2026</span> Imen Ketata</span>
    <span><a href="mailto:imen.ketata0112@gmail.com">imen.ketata0112@gmail.com</a> · <a href="https://www.linkedin.com/in/imen-ketata-0112/" target="_blank" rel="noopener">LinkedIn</a></span>
  </div>
</footer>
<div class="lb" role="dialog" aria-label="Image"><img alt=""></div>
<script src="main.js"></script>
</body>
</html>
'''


def blank_links(html):
    def fix(m):
        tag = m.group(0)
        m = re.search(r'href="([^"]*)"', tag)
        href = m.group(1) if m else ""
        external = href.startswith("http") or href.endswith(".pdf")
        tag = re.sub(r'\s+target="_blank"(\s+rel="noopener")?', "", tag)
        if not external:
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener">'
    return re.sub(r'<a\s[^>]*>', fix, html)


def localise(html, lang, active):
    if lang == "en":
        html = html.replace('<html lang="fr"', '<html lang="en"')
        html = html.replace('href="style.css"', 'href="../style.css"').replace('src="main.js"', 'src="../main.js"')
        html = html.replace('"assets/', '"../assets/')
    alt = f'<link rel="alternate" hreflang="fr" href="https://imen0112.github.io/portfolio/{active}">\n<link rel="alternate" hreflang="en" href="https://imen0112.github.io/portfolio/en/{active}">\n'
    return html.replace("</head>", alt + "</head>", 1)


def clean_urls(html):
    """Extensionless internal links: x.html -> x, index.html -> ./ (GitHub Pages serves x.html at /x)."""
    def fix(m):
        pre, name, frag = m.group(1), m.group(2), m.group(3) or ""
        if name == "index":
            return 'href="%s%s"' % (pre or "./", frag)
        return 'href="%s%s%s"' % (pre, name, frag)
    html = re.sub(r'href="((?:\.\./|en/)?)([a-z0-9-]+)\.html(#[^"]*)?"', fix, html)
    html = re.sub(r'(https://imen0112\.github\.io/portfolio/(?:en/)?)index\.html', r'\1', html)
    return re.sub(r'(https://imen0112\.github\.io/portfolio/(?:en/)?[a-z0-9-]+)\.html', r'\1', html)


def page(head, body, title, active, desc=None, lang="fr", file=None):
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, flags=re.S)
    if desc:
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h)
    sprite = h.count('id="bow"')
    main_html = blank_links("<main>\n" + body + "\n</main>\n" + FOOTER)
    out = localise(h + header(active, lang, file) + main_html, lang, file or active) if sprite else None
    import hashlib
    for asset in ("style.css", "main.js"):
        v = hashlib.md5((ROOT / asset).read_bytes()).hexdigest()[:8]
        out = re.sub(r'((?:\.\./)?%s)"' % re.escape(asset), r'\1?v=%s"' % v, out)
    return clean_urls(out)


def emit(head, body, title, active, file):
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / file).write_text(page(head, body, title, active, lang="fr", file=file))
    t_en = title.replace("Outils", "Tools").replace("Parcours", "Experience").replace("Premiers projets", "Early work").replace("Recherche", "Research").replace("Engagement & certifications", "Involvement & certifications")
    (ROOT / "en" / file).write_text(page(head, body, t_en, active, lang="en", file=file))


def main():
    head = (SRC / "head.html").read_text()
    pages = SRC / "pages"

    # home: hero + project grid
    cards = []
    for i, (slug, t, rfr, ren, img, cls) in enumerate(PROJECTS, 1):
        media = ('<img src="%s" alt="" loading="%s">' % (img, "eager" if i < 3 else "lazy")) if img else '<span class="card-word">2040</span>'
        cards.append(f'''      <a class="card {cls} rv" href="{slug}.html">
        <span class="card-img">{media}</span>
        <span class="card-meta"><span class="card-n">{i:02d}</span><span class="card-t">{title_html(t)}</span><span class="card-r">{bi(rfr, ren)}</span></span>
      </a>''')
    cards_html = "\n".join(cards)
    grid = f'''<section class="work" id="projets">
  <div class="wrap">
    <div class="work-head rv">
      <h2>{bi("Projets <em>sélectionnés</em>", "Selected <em>work</em>")}</h2>
      <p>{bi("Des marques que j'ai co-fondées, accompagnées ou construites de A à Z, de l'identité visuelle jusqu'au code. Choisissez un projet.", "Brands I co-founded, supported or built end to end, from visual identity all the way to code. Pick a project.")}</p>
    </div>
    <div class="cards">
{cards_html}
    </div>
  </div>
</section>'''
    hero = (pages / "_hero.html").read_text()
    ai = f'''<section class="ai-band">
  <div class="wrap ai-grid">
    <div class="rv">
      <h2>{bi("L'IA au service <em>des process</em>", "AI that serves <em>the process</em>")}</h2>
      <p>{bi("Je m'en sers là où elle fait gagner du temps, et je garde la main sur ce qui compte : rien n'est publié ni envoyé sans ma validation.", "I use it where it saves time and keep control of what matters: nothing is published or sent without my approval.")}</p>
    </div>
    <ol class="ai-list rv">
      <li><b>{bi("Prospection &amp; onboarding", "Prospecting &amp; onboarding")}</b><span>{bi("Chez Beauty-Pass, des agents Claude préparent les listes de prospects, les e-mails et les fiches web. Je relis et valide.", "At Beauty-Pass, Claude agents prepare prospect lists, e-mails and web pages. I review and approve.")}</span><a href="beauty-pass.html">Beauty-Pass →</a></li>
      <li><b>{bi("Outils sur mesure", "Custom tools")}</b><span>{bi("Avec l'IA, j'ai construit seule l'ERP/CRM de Petit Savoir et la plateforme de devis du Raccordement, au lieu de payer un logiciel inadapté.", "With AI I built Petit Savoir's ERP/CRM and Le Raccordement's quote platform on my own, instead of paying for software that didn't fit.")}</span><a href="petit-savoir.html">Petit Savoir →</a></li>
      <li><b>{bi("Contenu", "Content")}</b><span>{bi("Voix off, animation d'illustrations et montage plus rapides pour les reels, avec une direction créative qui reste humaine.", "Faster voice-over, illustration animation and editing for reels, with creative direction that stays human.")}</span><a href="kiarsy.html">Kiarsy →</a></li>
    </ol>
  </div>
</section>'''
    emit(head, hero + "\n" + grid + "\n" + ai, "Imen Ketata · Portfolio", "index.html", "index.html")

    # project pages
    for i, (slug, t, rfr, ren, img, cls) in enumerate(PROJECTS, 1):
        body = (pages / f"{slug}.html").read_text()
        body = re.sub(r'<span class="p-num">\d+</span>', f'<span class="p-num">{i:02d}</span>', body)
        nslug, nt = PROJECTS[i % len(PROJECTS)][:2]
        nxt = f'''<nav class="next-p">
  <div class="wrap">
    <a href="index.html" class="back">← {bi("Tous les projets", "All projects")}</a>
    <a href="{nslug}.html" class="next"><small>{bi("Projet suivant", "Next project")}</small><span>{title_html(nt)} →</span></a>
  </div>
</nav>'''
        emit(head, body + "\n" + nxt, f"{title_text(t)} · Imen Ketata", "index.html", f"{slug}.html")

    for slug, tfr in [("outils", "Outils"), ("parcours", "Parcours"), ("engagement", "Engagement & certifications"), ("contact", "Contact")]:
        body = (pages / f"{slug}.html").read_text()
        emit(head, body, f"{tfr} · Imen Ketata", f"{slug}.html", f"{slug}.html")
    print("built", 4 + len(PROJECTS), "pages")


if __name__ == "__main__":
    main()
