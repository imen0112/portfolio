#!/usr/bin/env python3
"""Build the portfolio from src/.

Edit content in src/pages/*.html (FR and EN spans side by side) and the project
data below, then run:
    python3 build.py
Pages are written at the repository root (GitHub Pages serves them as-is).
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
SITE = "https://imenketata.ch/"

# Main projects, in display order. Text fields are (fr, en).
PROJECTS = [
    dict(slug="petit-savoir", title="Petit Savoir", color="ps",
         role=("Co-fondatrice", "Co-founder"), period=("Depuis 2023", "Since 2023"),
         sector=("Jeux éducatifs", "Educational games"), site="petitsavoir.com",
         summary=("Une marque de coffrets puzzle qui fait découvrir aux enfants les monuments de la Tunisie. J'en gère la marque, le contenu, le site, les ventes B2B et l'outil de gestion.",
                  "A brand of puzzle boxes introducing children to Tunisia's landmarks. I run its brand, content, website, B2B sales and management tool."),
         points=[("Identité de marque, contenu Instagram et site petitsavoir.com", "Brand identity, Instagram content and the petitsavoir.com website"),
                 ("ERP/CRM sur mesure construit seule avec Claude Code", "Custom ERP/CRM built on my own with Claude Code"),
                 ("Ventes B2B : écoles, librairies, boutiques, duty-free", "B2B sales: schools, bookshops, shops, duty-free")],
         visual=("square", "assets/img/psw-eljem-contenu.webp", "phone", "assets/img/mobile-ps.webp")),
    dict(slug="beauty-pass", title="Beauty-Pass", color="bp",
         role=("Marketing & développement commercial", "Marketing & business development"), period=("Depuis 2024", "Since 2024"),
         sector=("Beauté & bien-être", "Beauty & wellness"), site="beautypass.ch",
         summary=("Le passeport beauté de Suisse romande, avec un réseau de plus de 180 instituts partenaires. Je prospecte de nouveaux instituts et je fais vivre la marque en ligne.",
                  "French-speaking Switzerland's beauty pass, with a network of 180+ partner salons. I prospect new salons and keep the brand alive online."),
         points=[("Prospection et signature d'instituts en Suisse romande", "Prospecting and signing salons across French-speaking Switzerland"),
                 ("Fiches partenaires WordPress optimisées SEO", "SEO-optimised partner pages in WordPress"),
                 ("Carrousels, reels, campagne QoQa et prospection assistée par Claude", "Carousels, reels, a QoQa campaign and Claude-assisted prospecting")],
         visual=("phone", "assets/img/mobile-bp.webp", "post", "assets/img/bp-post-1-couverture.webp")),
    dict(slug="le-raccordement", title="Le Raccordement", color="lr",
         role=("Digital, web & marketing", "Digital, web & marketing"), period=("2025 – 2026", "2025 – 2026"),
         sector=("Industrie", "Industry"), site="leraccordement.com",
         summary=("Un fabricant tunisien de raccords à souder certifié ISO 9001. J'ai créé son site, sa plateforme de devis et je gère ses réseaux sociaux.",
                  "An ISO 9001-certified Tunisian maker of butt-weld fittings. I built its website and quote platform and run its social media."),
         points=[("Site bilingue FR/EN avec un catalogue de 558 références", "Bilingual FR/EN website with a 558-product catalogue"),
                 ("Plateforme interne de devis et de PDF en Django", "Internal quote and PDF platform in Django"),
                 ("Calendrier éditorial sur un an, carrousels techniques, vidéos d'atelier", "A full-year editorial calendar, technical carousels, workshop videos")],
         visual=("browser", "assets/img/shot-lr.webp", "post", "assets/img/lrs-01.webp")),
    dict(slug="alpen-health", title="Alpen Health", color="al",
         role=("Identité de marque & site web", "Brand identity & website"), period=("2025 – 2026", "2025 – 2026"),
         sector=("Santé & pharma", "Health & pharma"), site="alpen-health.com",
         summary=("Un cabinet qui aide les laboratoires pharmaceutiques à s'implanter au Maghreb. J'ai créé son identité visuelle et son site bilingue.",
                  "A firm helping pharmaceutical companies enter North Africa. I created its visual identity and bilingual website."),
         points=[("Logo, palette, typographies, cartes de visite, présentation", "Logo, palette, typefaces, business cards, deck"),
                 ("Site EN/FR : rédaction, design, formulaire de partenariat", "EN/FR website: copy, design, partnership form"),
                 ("Mise en ligne avec déploiement automatique", "Launched with automatic deployment")],
         visual=("browser", "assets/img/shot-alpen.webp", "phone", "assets/img/mobile-alpen.webp")),
    dict(slug="kiarsy", title="Kiarsy", color="ki",
         role=("Série de reels", "Reel series"), period=("2025 – 2026", "2025 – 2026"),
         sector=("Vidéo & réseaux sociaux", "Video & social media"), site="",
         summary=("Des reels réalisés avec l'équipe Kiarsy : le film de campagne de la saison 26 et des reels pour les programmes Flat6Labs et The Dot.",
                  "Reels made with the Kiarsy team: the season 26 campaign film and reels for the Flat6Labs and The Dot programmes."),
         points=[("Concept et script de chaque reel", "Concept and script for each reel"),
                 ("Montage, motion design et étalonnage", "Editing, motion design and colour grading"),
                 ("Voix off, musique et mixage par plateforme", "Voice-over, music and a mix per platform")],
         visual=("reels", "assets/video/kiarsy-s26.jpg", "assets/video/kiarsy-dot.jpg", "assets/video/kiarsy-f6.jpg")),
]

# Secondary pages, shown as small cards.
EXTRAS = [
    dict(slug="recherche", title=("Recherche", "Research"), color="re",
         role=("Mémoire de master · 2026", "Master's thesis · 2026"), period=("2026", "2026"),
         sector=("IA générative & PME suisses", "Generative AI & Swiss SMEs"), site="",
         summary=("L'adoption de l'IA générative dans les PME suisses de l'e-commerce : 12 entretiens, 4 scénarios pour 2040, 7 recommandations. Note 5,4/6.",
                  "Generative AI adoption in Swiss e-commerce SMEs: 12 interviews, 4 scenarios for 2040, 7 recommendations. Grade 5.4/6."),
         img="assets/scenarios/s1.svg"),
    dict(slug="archives", title=("Premiers projets", "Early work"), color="ar",
         role=("Logos, contenus & packaging", "Logos, content & packaging"), period=("2021 – 2025", "2021 – 2025"),
         sector=("Agroalimentaire · études", "Food · study project"), site="",
         summary=("The Bakers, BrandsRoom et Moka Matcha : lancements sur les réseaux, shootings, logos et une marque créée de zéro en master.",
                  "The Bakers, BrandsRoom and Moka Matcha: social launches, shoots, logos and a brand built from scratch during my master's."),
         img="assets/img/bk-c3.webp"),
]

ALL = PROJECTS + EXTRAS

NAV = [
    ("index.html#projets", "Projets", "Work"),
    ("index.html#competences", "Compétences", "Skills"),
    ("parcours.html", "Parcours", "Experience"),
    ("#contact", "Contact", "Contact"),
]


def bi(fr, en=None):
    if isinstance(fr, tuple):
        fr, en = fr
    if en is None or fr == en:
        return fr
    return f'<span lang="fr">{fr}</span><span lang="en">{en}</span>'


def esc(t):
    return t.replace("&", "&amp;") if "&amp;" not in t else t


def header(lang, file):
    items = []
    for href, fr, en in NAV:
        cur = ' aria-current="page"' if href == file else ""
        items.append(f'<a href="{href}"{cur}>{bi(fr, en)}</a>')
    cv = "assets/cv/Imen_Ketata_CV_EN.pdf" if lang == "en" else "assets/cv/Imen_Ketata_CV_FR.pdf"
    other = ("../" + file) if lang == "en" else ("en/" + file)
    olang = "fr" if lang == "en" else "en"
    olabel = "Version française" if lang == "en" else "English version"
    cv = "assets/cv/Imen_Ketata_CV_EN.pdf" if lang == "en" else "assets/cv/Imen_Ketata_CV_FR.pdf"
    letters = "".join(f'<span style="--l:{i}">{ch if ch != " " else "&nbsp;"}</span>' for i, ch in enumerate("Imen Ketata"))
    intro = f'''<div class="intro-screen" aria-hidden="true">
  <div class="is-ink"><p class="is-name">{letters}</p><p class="is-sub">Marketing · Brand · Business development</p><span class="is-line"></span></div>
  <div class="is-bars"><i style="--c:var(--ps)"></i><i style="--c:var(--bp)"></i><i style="--c:var(--ki)"></i><i style="--c:var(--lr)"></i><i style="--c:var(--al)"></i></div>
</div>
'''
    return intro + f'''<a class="skip" href="#main">{bi("Aller au contenu", "Skip to content")}</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html"><span class="mark" aria-hidden="true">IK</span><span>Imen Ketata</span></a>
    <nav class="nav" aria-label="Navigation">
      {"".join(items)}
      <a class="nav-cv" href="{cv}">{bi("Télécharger le CV", "Download CV")} <span aria-hidden="true">↓</span></a>
    </nav>
    <div class="top-act">
      <a class="lang" href="{other}" hreflang="{olang}" aria-label="{olabel}"><span class="l-fr">FR</span><span class="l-en">EN</span></a>
      <a class="btn sm dark" href="{cv}">CV <span aria-hidden="true">↓</span></a>
      <button class="menu-btn" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
    </div>
  </div>
</header>
<main id="main">
<div class="progress" aria-hidden="true"><i></i></div>
'''


FOOTER = '''</main>
<footer class="contact" id="contact">
  <div class="wrap">
    <div class="contact-card rv">
      <div>
        <p class="kicker light">Contact</p>
        <h2>''' + bi("Travaillons <em>ensemble.</em>", "Let's work <em>together.</em>") + '''</h2>
        <p>''' + bi("Basée à Lausanne, je cherche un stage ou un graduate programme en marketing, communication, business development ou digital, partout en Suisse.",
                     "Based in Lausanne, looking for an internship or graduate programme in marketing, communication, business development or digital, anywhere in Switzerland.") + '''</p>
        <p class="permit">''' + bi("Permis B · Diplômée suisse (art. 21 al. 3 LEI) : pas de test de priorité Suisse/UE requis.",
                                   "B permit · Swiss graduate (Art. 21 al. 3 LEI): no Swiss/EU labour-market priority test required.") + '''</p>
      </div>
      <div class="contact-links">
        <a class="cl-main" href="mailto:imen.ketata0112@gmail.com"><small>E-mail</small>imen.ketata0112@gmail.com <span aria-hidden="true">→</span></a>
        <a href="https://www.linkedin.com/in/imen-ketata-0112/"><small>LinkedIn</small>/in/imen-ketata-0112 <span aria-hidden="true">↗</span></a>
        <a href="assets/cv/Imen_Ketata_CV_FR.pdf"><small>CV</small>''' + bi("Version française", "French version") + ''' <span aria-hidden="true">↓</span></a>
        <a href="assets/cv/Imen_Ketata_CV_EN.pdf"><small>CV</small>''' + bi("Version anglaise", "English version") + ''' <span aria-hidden="true">↓</span></a>
      </div>
    </div>
    <p class="wordmark" aria-hidden="true"><span>Imen</span> <em>Ketata</em></p>
    <div class="foot-line">
      <span>© <span id="yr">2026</span> Imen Ketata</span>
      <span class="clock">Lausanne · <b id="clock">--:--</b> ''' + bi("heure locale", "local time") + '''</span>
    </div>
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
        hm = re.search(r'href="([^"]*)"', tag)
        href = hm.group(1) if hm else ""
        external = href.startswith("http") or href.endswith(".pdf")
        tag = re.sub(r'\s+target="_blank"(\s+rel="noopener")?', "", tag)
        if not external:
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener">'
    return re.sub(r'<a\s[^>]*>', fix, html)


def localise(html, lang, file):
    if lang == "en":
        html = html.replace('<html lang="fr"', '<html lang="en"')
        html = html.replace('href="style.css"', 'href="../style.css"').replace('src="main.js"', 'src="../main.js"')
        html = html.replace('"assets/', '"../assets/').replace("url(assets/", "url(../assets/")
    page_url = f"{SITE}{'en/' if lang == 'en' else ''}{file}"
    html = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{page_url}">', html)
    alt = (f'<link rel="canonical" href="{page_url}">\n'
           f'<link rel="alternate" hreflang="fr" href="{SITE}{file}">\n'
           f'<link rel="alternate" hreflang="en" href="{SITE}en/{file}">\n')
    return html.replace("</head>", alt + "</head>", 1)


def clean_urls(html):
    """Extensionless internal links: x.html -> x, index.html -> ./ (GitHub Pages serves x.html at /x)."""
    def fix(m):
        pre, name, frag = m.group(1), m.group(2), m.group(3) or ""
        if name == "index":
            return 'href="%s%s"' % (pre or "./", frag)
        return 'href="%s%s%s"' % (pre, name, frag)
    html = re.sub(r'href="((?:\.\./|en/)?)([a-z0-9-]+)\.html(#[^"]*)?"', fix, html)
    html = re.sub(r'(https://imenketata\.ch/(?:en/)?)index\.html', r'\1', html)
    return re.sub(r'(https://imenketata\.ch/(?:en/)?[a-z0-9-]+)\.html', r'\1', html)


def page(head, body, title, lang, file, cls=""):
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, flags=re.S)
    if cls:
        h = h.replace("<body>", f'<body class="{cls}">', 1)
    out = blank_links(h + header(lang, file) + body + "\n" + FOOTER)
    out = localise(out, lang, file)
    for asset in ("style.css", "main.js"):
        v = hashlib.md5((ROOT / asset).read_bytes()).hexdigest()[:8]
        out = re.sub(r'((?:\.\./)?%s)"' % re.escape(asset), r'\1?v=%s"' % v, out)
    return clean_urls(out)


def emit(head, body, title_fr, title_en, file, cls=""):
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / file).write_text(page(head, body, title_fr, "fr", file, cls))
    (ROOT / "en" / file).write_text(page(head, body, title_en, "en", file, cls))


def visual(v):
    kind = v[0]
    if kind == "reels":
        return '<div class="pv pv-reels">' + "".join(
            f'<span class="dev phone"><img src="{src}" alt="" loading="lazy"></span>' for src in v[1:]) + "</div>"
    main_kind, main_src, side_kind, side_src = v
    def one(k, src, extra):
        if k == "browser":
            return f'<span class="dev browser {extra}"><span class="bar"><i></i><i></i><i></i></span><img src="{src}" alt="" loading="lazy"></span>'
        if k == "phone":
            return f'<span class="dev phone {extra}"><img src="{src}" alt="" loading="lazy"></span>'
        if k == "post":
            return f'<span class="dev post {extra}"><img src="{src}" alt="" loading="lazy"></span>'
        return f'<span class="dev square {extra}"><img src="{src}" alt="" loading="lazy"></span>'
    return f'<div class="pv pv-{main_kind}">{one(main_kind, main_src, "main")}{one(side_kind, side_src, "side")}</div>'


def peek(p):
    if "visual" in p:
        return visual(p["visual"])
    return f'<div class="pv pv-img"><span class="dev post main"><img src="{p["img"]}" alt="" loading="lazy"></span></div>'


def thumb(p):
    if "visual" in p:
        v = p["visual"]
        src = v[3] if v[0] == "browser" else v[1]
    else:
        src = p["img"]
    return f'<span class="row-thumb"><img src="{src}" alt="" loading="lazy"></span>'


def project_index():
    out = []
    for i, p in enumerate(ALL, 1):
        t = p["title"]
        title = bi(*t) if isinstance(t, tuple) else t
        out.append(f'''      <li class="rv"><a class="row" href="{p["slug"]}.html" style="--c:var(--{p["color"]});--cs:var(--{p["color"]}-soft)">
        <span class="row-n">{i:02d}</span>
        {thumb(p)}
        <span class="row-t">{title}</span>
        <span class="row-r">{bi(*p["role"])}<small>{bi(*p["sector"])}</small></span>
        <span class="row-y">{bi(*p["period"])}</span>
        <span class="row-go" aria-hidden="true">→</span>
        <span class="peek" aria-hidden="true">{peek(p)}</span>
      </a></li>''')
    return "\n".join(out)


def extract_div(html, marker):
    """Return (div_html, html_without_it) for the first balanced <div> starting at marker."""
    i = html.find(marker)
    if i < 0:
        return "", html
    depth, j = 0, i
    for m in re.finditer(r"<(/?)div\b", html[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            j = i + m.end()
            j = html.index(">", j) + 1
            break
    return html[i:j], html[:i] + html[j:]


def case_page(i, p, body):
    t = p["title"]
    title = bi(*t) if isinstance(t, tuple) else t
    _, body = extract_div(body, '<div class="p-head rv">')
    pbody, body = extract_div(body, '<div class="p-body">')
    n = 0
    toc = []
    def sub(m):
        nonlocal n
        n += 1
        toc.append(f'<a href="#s{n}">{m.group(2)}</a>')
        return f'<h3 class="sub rv" id="s{n}"{m.group(1)}>{m.group(2)}</h3>'
    body = re.sub(r'<h3 class="sub rv"([^>]*)>(.*?)</h3>', sub, body)
    body = body.replace('<div class="wrap">', '<div class="case-main">', 1)
    rows = [(("Rôle", "Role"), bi(*p["role"])), (("Période", "Period"), bi(*p["period"])), (("Secteur", "Sector"), bi(*p["sector"]))]
    if p["site"]:
        rows.append((("Site", "Website"), f'<a href="https://www.{p["site"]}">{p["site"]} ↗</a>'))
    meta = "".join(f"<div><dt>{bi(*k)}</dt><dd>{v}</dd></div>" for k, v in rows)
    detail = ""
    if pbody:
        ul = re.search(r"<ul>.*?</ul>", pbody, re.S)
        tags = re.search(r'<div class="tags">.*?</div>', pbody, re.S)
        links = re.search(r'<div class="links">.*?</div>', pbody, re.S)
        thesis = re.search(r'<p class="thesis-by">.*?</p>', pbody, re.S)
        did = bi("Ce que j&#39;ai fait", "What I did")
        detail = (f'<p class="aside-k">{did}</p>' + (ul.group(0) if ul else "")
                  + (tags.group(0) if tags else "") + (thesis.group(0) if thesis else "") + (links.group(0) if links else ""))
    tocs = f'<nav class="toc" aria-label="Sommaire"><p class="aside-k">{bi("Sur cette page", "On this page")}</p>{"".join(toc)}</nav>' if toc else ""
    return f'''<div class="wrap case-wrap" style="--c:var(--{p["color"]});--cs:var(--{p["color"]}-soft)">
<aside class="case-aside"><div class="aside-in">
  <a class="back" href="index.html#projets">← {bi("Tous les projets", "All projects")}</a>
  <p class="kicker">{bi("Projet", "Project")} {i:02d} / {len(ALL):02d}</p>
  <h1>{title}</h1>
  <p class="case-lede">{bi(*p["summary"])}</p>
  <dl class="meta">{meta}</dl>
  {detail}
  {tocs}
</div></aside>
{body}
</div>
'''


def strip_head(body):
    _, body = extract_div(body, '<div class="p-head rv">')
    return body


REDIRECTS = {"outils.html": "parcours.html#tools", "engagement.html": "parcours.html#engagement", "contact.html": "index.html#contact"}


def redirect(target):
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><title>Imen Ketata</title></head>
<body><a href="{target}">{target}</a></body></html>
'''


def main():
    head = (SRC / "head.html").read_text()
    pages = SRC / "pages"

    home = (pages / "home.html").read_text()
    home = home.replace("{{PROJECT_INDEX}}", project_index())
    emit(head, home, "Imen Ketata · Marketing, business development & digital", "Imen Ketata · Marketing, business development & digital", "index.html", "pg-home")

    for i, p in enumerate(ALL, 1):
        body = (pages / f'{p["slug"]}.html').read_text()
        n = ALL[i % len(ALL)]
        nt = bi(*n["title"]) if isinstance(n["title"], tuple) else n["title"]
        nxt = f'''<nav class="next-p" style="--c:var(--{n["color"]})">
  <div class="wrap">
    <a href="index.html#projets" class="back">← {bi("Tous les projets", "All projects")}</a>
    <a href="{n["slug"]}.html" class="next"><small>{bi("Projet suivant", "Next project")}</small><span>{nt} →</span></a>
  </div>
</nav>'''
        t = p["title"]
        tfr, ten = (t if isinstance(t, tuple) else (t, t))
        emit(head, case_page(i, p, body) + "\n" + nxt, f"{tfr} · Imen Ketata", f"{ten} · Imen Ketata", f'{p["slug"]}.html', "pg-case")

    body = (pages / "parcours.html").read_text()
    emit(head, body, "Parcours · Imen Ketata", "Experience · Imen Ketata", "parcours.html", "pg-cv")

    for f, target in REDIRECTS.items():
        (ROOT / f).write_text(redirect(target.replace(".html", "")))
        (ROOT / "en" / f).write_text(redirect(target.replace(".html", "")))
    print("built", 2 + len(ALL), "pages +", len(REDIRECTS), "redirects")


if __name__ == "__main__":
    main()
