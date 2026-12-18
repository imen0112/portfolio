#!/usr/bin/env python3
"""Builds the portfolio: index.html (FR) and en/index.html (EN), plus redirect
stubs so every old URL (sent in applications) still lands on the right place."""
import hashlib
from pathlib import Path

from content import (HERO, FIGURES, RIBBON, RIBBON_START, RIBBON_END, YEARS, CATS, CAT, PANELS,
                     VIDEO_CAPTIONS, SCENARIOS, SKILLS, TOOLS, LANGS, CERTS, FLOWS, SHORT, LOGOS, BRAND, CERT_ALL)

PROD_CAPTIONS = {
    "psp-eljem-ferme": ("El Jem · coffret fermé", "El Jem · closed box"),
    "psp-gmo-ouvert": ("Grande Mosquée · coffret ouvert", "Great Mosque · open box"),
    "psp-dougga-contenu": ("Dougga · coffret et son contenu", "Dougga · box and contents"),
    "psp-cal-ouvert": ("Calendrier ouvert · 30 jours", "Calendar open · 30 days"),
    "psp-cal-face": ("Calendrier « Petits gestes, grandes valeurs »", "“Small gestures, big values” calendar"),
}

ROOT = Path(__file__).parent
SITE = "https://imenketata.ch/"
EMAIL = "imen.ketata0112@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/imen-ketata-0112/"
ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13m-5-6 6 6-6 6"/></svg>'


def t(x):
    """(fr, en) -> two language spans; a plain string stays as it is."""
    if isinstance(x, (tuple, list)):
        fr, en = x
        if fr == en:
            return fr
        return f'<span lang="fr">{fr}</span><span lang="en">{en}</span>'
    return x


def plain(x, lang="fr"):
    if isinstance(x, (tuple, list)):
        return x[0] if lang == "fr" else x[1]
    return x


def ver(path):
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


def img(name, alt="", cls=""):
    alt = alt.replace('"', "&quot;")
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/img/{name}.webp" alt="{alt}" loading="lazy" decoding="async"{c}>'


def svg_logo(name):
    s = (ROOT / f"assets/logos/{name}.svg").read_text()
    return s[s.find("<svg"):]


def video(name, wide=False):
    cap = VIDEO_CAPTIONS.get(name, ("", ""))
    return f'''<figure class="vid{' wide' if wide else ''}">
  <div class="vid-box">
    <video preload="none" playsinline poster="assets/video/{name}.jpg" src="assets/video/{name}.mp4"></video>
    <button class="vid-big" type="button" aria-label="Lecture / Play"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></button>
    <div class="vc">
      <button class="vc-play" type="button" aria-label="Lecture / Play"><svg class="i-play" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><svg class="i-pause" viewBox="0 0 24 24"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button>
      <button class="vc-back" type="button" aria-label="-5 s"><svg viewBox="0 0 24 24"><path d="M11 7 6 12l5 5M18 7l-5 5 5 5"/></svg></button>
      <input class="vc-seek" type="range" min="0" max="1000" value="0" step="1" aria-label="Avancer / reculer">
      <button class="vc-fwd" type="button" aria-label="+5 s"><svg viewBox="0 0 24 24"><path d="m13 7 5 5-5 5M6 7l5 5-5 5"/></svg></button>
      <span class="vc-t">0:00</span>
      <button class="vc-mute" type="button" aria-label="Son / Sound"><svg class="i-on" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zm12.5 3a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4z"/></svg><svg class="i-off" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zm15.6 3 2.1-2.1-1.4-1.4-2.1 2.1-2.1-2.1-1.4 1.4 2.1 2.1-2.1 2.1 1.4 1.4 2.1-2.1 2.1 2.1 1.4-1.4z"/></svg></button>
      <button class="vc-fs" type="button" aria-label="Plein écran / Fullscreen"><svg viewBox="0 0 24 24"><path d="M5 5h5v2H7v3H5zm9 0h5v5h-2V7h-3zM5 14h2v3h3v2H5zm12 0h2v5h-5v-2h3z"/></svg></button>
    </div>
  </div>
  <figcaption>{t(cap)}</figcaption>
</figure>'''


def zoom(n, alt=""):
    return f'<button class="z" type="button" data-full="assets/img/{n}.webp" aria-label="Agrandir / Zoom">{img(n, alt)}</button>'


def media(spec):
    if not spec:
        return ""
    out = []
    for part in spec.split("|"):
        kind, _, val = part.partition(":")
        names = [v for v in val.split(",") if v]
        if kind == "videos":
            out.append(f'<div class="vids n{len(names)}" style="--n:{len(names)}">' + "".join(video(n) for n in names) + "</div>")
        elif kind == "video-wide":
            out.append(video(names[0], wide=True))
        elif kind == "imgs-s":
            out.append(f'<div class="gal">' + "".join(zoom(n) for n in names) + "</div>")
        elif kind == "img-wide":
            out.append(f'<div class="shot">{zoom(names[0])}</div>')
        elif kind == "img":
            out.append(f'<div class="shot solo">{zoom(names[0])}</div>')
        elif kind == "brand":
            out.append(f'''<div class="brandboard">
  <div class="bb bb-logo">{img("ps-logo", "Logo Petit Savoir")}<small>Logo</small></div>
  <div class="bb bb-pal"><div><i style="--c:#f1d27a"></i><i style="--c:#e9b7a8"></i><i style="--c:#a9c7c9"></i><i style="--c:#9fb38a"></i><i style="--c:#c9a27e"></i></div><small>Palette</small></div>
  <button class="bb bb-chars" type="button" data-full="assets/img/ps-persos.webp">{img("ps-persos", "Personnages")}<small>{t(("Personnages", "Characters"))}</small></button>
  <button class="bb bb-pat" type="button" data-full="assets/img/ps-pattern.webp"><small>{t(("Motif intérieur", "Inner pattern"))}</small></button>
  <button class="bb bb-photo" type="button" data-full="assets/img/ps-shot-cal.webp">{img("ps-shot-cal", "Calendrier Petit Savoir")}</button>
</div>''')
        elif kind in ("prod", "prod2"):
            out.append(f'<div class="prods {kind}">' + "".join(
                f'<figure>{zoom(n)}<figcaption>{t(PROD_CAPTIONS.get(n, ("", "")))}</figcaption></figure>' for n in names) + "</div>")
        elif kind == "certs":
            out.append(certs_html(CERTS[names[0]]))
        elif kind == "goto":
            nxt = names[0]
            out.append(f'<button class="goto" type="button" data-panel="{nxt}" style="--n:var(--{PANELS[nxt]["color"]})"><span>{t(("Ouvrir le mémoire", "Open the thesis"))}</span>{ARROW}</button>')
        elif kind == "flow":
            steps = FLOWS[names[0]]
            out.append('<ol class="flow">' + "".join(
                f'<li><span class="n">{i + 1}</span><b>{t(a)}</b><p>{t(b)}</p></li>' for i, (a, b) in enumerate(steps)) + "</ol>")
        elif kind == "scen":
            out.append('''<div class="matrix">
  <span class="mx-y">''' + t(("Environnement réglementaire", "Regulatory environment")) + '''</span>
  <span class="mx-x">''' + t(("Intégration de l'IA dans les processus", "AI integration in processes")) + '''</span>
  <div class="mx-g">''' + "".join(
                f'<div class="sc sc-{sid}"><img src="assets/scenarios/{sid}.svg" alt="" loading="lazy"><b><i>{code}</i> {name}</b><p>{t(txt)}</p></div>'
                for sid, code, name, txt in [SCENARIOS[1], SCENARIOS[0], SCENARIOS[3], SCENARIOS[2]]) + "</div></div>")
    return "".join(out)


# ---------------------------------------------------------------------------
def ribbon():
    span = RIBBON_END - RIBBON_START
    years = "".join(f"<span>{y}</span>" for y in range(RIBBON_START, RIBBON_END))
    groups = []
    for cat, rows in RIBBON:
        rs = []
        for row in rows:
            bs = []
            for k, (target, name, a, b, color) in enumerate(row):
                left = (a - RIBBON_START) / span * 100
                width = (b - a) / span * 100
                side = " right" if (k == len(row) - 1 and b < 2025) else ""
                cls = "bar" + (" now" if b >= RIBBON_END else "") + (" out" + side if b - a < 1 else "")
                short = {"recherche": ("Mémoire", "Thesis"), "le-raccordement": "LR"}.get(target) if (b - a < 1 and k > 0) else None
                sh = f'<span class="sh">{t(short)}</span>' if short else ""
                bs.append(f'<a class="{cls}{" has-sh" if short else ""}" href="#{target}" style="--l:{left:.2f}%;--w:{width:.2f}%;--c:var(--{color})" title="{plain(name)}"><span class="lg-l">{t(name)}</span>{sh}</a>')
            rs.append(f'<div class="lane-t">{"".join(bs)}</div>')
        groups.append(f'<div class="lane" data-cat="{cat}"><button class="lane-n" type="button" data-cat-go="{cat}">{t(("Éducation & recherche", "Education & research") if cat == "edu" else CAT[cat])}</button><div class="lane-rows">{"".join(rs)}</div></div>')
    return f'''<div class="ribbon">
  <div class="rb-scroll"><div class="rb-in">
    <div class="rb-years"><span class="lane-n"></span><div>{years}</div></div>
    {"".join(groups)}
  </div></div>
</div>'''


def cover(p):
    c = p.get("cover", "")
    if c.startswith("imgs:"):
        names = c[5:].split(",")
        return '<div class="cv-stack">' + "".join(img(n, cls=f"cs{i}") for i, n in enumerate(names)) + "</div>"
    if c.startswith("img:"):
        return f'<div class="cv-one">{img(c[4:])}</div>'
    if c.startswith("video:"):
        n = c[6:]
        return f'<div class="cv-vid"><video muted loop playsinline preload="none" poster="assets/video/{n}.jpg" data-src="assets/video/{n}.mp4"></video></div>'
    if c == "hesso":
        return f'<div class="cv-logo">{img("hesso-logo", "HES-SO")}<div class="cv-mini">{img("mm-logo")}{img("mm-coffee")}<img src="assets/certificats/Dataiku_ML_Practitioner_2023.webp" alt="" loading="lazy"></div></div>'
    if c == "scen":
        return '<div class="cv-scen">' + "".join(f'<img src="assets/scenarios/{s}.svg" alt="" loading="lazy">' for s, *_ in SCENARIOS) + "</div>"
    return ""


def pages_attr(fid):
    import os
    ps = [f"assets/certificats/{fid}_p{n}.webp" for n in range(2, 10) if os.path.exists(f"assets/certificats/{fid}_p{n}.webp")]
    return f' data-pages="{",".join(ps)}"' if ps else ""


def certs_html(certs):
    out = []
    for fid, label in certs:
        out.append(f'''<button class="cert" type="button" data-full="assets/certificats/{fid}.webp"{pages_attr(fid)}>
  <img src="assets/certificats/{fid}.webp" alt="" loading="lazy"><span>{t(label)}</span></button>''')
    return '<div class="certs">' + "".join(out) + "</div>"


def cert_gallery():
    out = []
    for fid, label, src in CERT_ALL:
        out.append(f'''<button class="cert cg-i rv" type="button" data-full="assets/certificats/{fid}.webp"{pages_attr(fid)}><img src="assets/certificats/{fid}.webp" alt="" loading="lazy"><span>{t(label)}<small>{src}</small></span></button>''')
    return "".join(out)


def entry(e):
    cat = e["cat"]
    when = t(e["when"])
    tag = f'<span class="tag t-{cat}">{t(CAT[cat])}</span>'
    if e.get("panel"):
        big = " big" if e.get("big") else ""
        return f'''<article class="pj{big} rv" id="{e["id"]}" data-cat="{cat}" style="--c:var(--{e["color"]});--cs:var(--{e["color"]}-soft)">
  <button class="pj-hit" type="button" data-panel="{e["id"]}"><span class="sr">{plain(e["title"])}</span></button>
  <div class="pj-media">{cover(e)}</div>
  <div class="pj-body">
    <p class="meta">{tag}<span>{when}</span></p>
    <h3>{t(e["title"])}</h3>
    <p class="org">{t(e["org"])}</p>
    <p class="txt">{t(e["text"])}</p>
    <span class="pj-cta">{t(("Voir le détail", "See the details"))} {ARROW}</span>
  </div>
</article>'''
    extra = ""
    if e.get("imgs"):
        extra += '<div class="mini">' + "".join(zoom(n) for n in e["imgs"]) + "</div>"
    if e.get("certs"):
        extra += certs_html(e["certs"])
    if e.get("link"):
        href, label = e["link"]
        extra += f'<a class="ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    if e.get("link2"):
        href, label = e["link2"]
        extra += f'<a class="ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    return f'''<article class="it rv" id="{e["id"]}" data-cat="{cat}">
  <p class="meta">{tag}<span>{when}</span></p>
  <h3>{t(e["title"])}</h3>
  <p class="org">{t(e["org"])}</p>
  <p class="txt">{t(e["text"])}</p>
  {extra}
</article>'''


def filters():
    chips = [f'<button type="button" class="on" data-filter="all">{t(("Tout", "All"))}</button>']
    chips += [f'<button type="button" data-filter="{c}"><i class="d-{c}"></i>{t(l)}</button>' for c, l in CATS]
    return f'<div class="filters" role="toolbar" aria-label="Filtrer / Filter">{"".join(chips)}</div>'


def timeline():
    out = []
    for year, theme, items in YEARS:
        out.append(f'''<section class="yr" id="y{year}">
  <header class="yr-h"><span class="yr-n">{year}</span><span class="yr-t">{t(theme)}</span></header>
  <div class="yr-items">{"".join(entry(e) for e in items)}</div>
</section>''')
    return "".join(out)


# ---------------------------------------------------------------------------
# The "desktop": a computer screen where every step of the journey is an icon
# that can be dragged and opened in a window. The dock switches category.
# ---------------------------------------------------------------------------
CAT_ICON = {
    "pro": '<path d="M4 8h16v11H4zM9 8V5h6v3"/>',
    "edu": '<path d="M3 9l9-4 9 4-9 4zM7 11v4c0 1.5 2.5 3 5 3s5-1.5 5-3v-4"/>',
    "rech": '<path d="M10 4a6 6 0 1 1 0 12 6 6 0 0 1 0-12zM15 15l5 5"/>',
    "asso": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
}


def items_by_cat():
    flat = [e for _, _, items in YEARS for e in items]
    out = {}
    for c, _ in CATS:
        es = [e for e in flat if e["cat"] == c]
        order = ["beauty-pass", "petit-savoir", "le-raccordement"]
        now = sorted([e for e in es if e.get("now")], key=lambda e: order.index(e["id"]) if e["id"] in order else 9)
        out[c] = now + [e for e in es if not e.get("now")]
    return out


def icon_img(e):
    i = e.get("icon", "")
    if i.startswith("video:"):
        return f'<img src="assets/video/{i[6:]}.jpg" alt="" loading="lazy">'
    if i.startswith("scen:"):
        return f'<img src="assets/scenarios/{i[5:]}.svg" alt="" loading="lazy">'
    if i.startswith("cert:"):
        return f'<img src="assets/certificats/{i[5:]}.webp" alt="" loading="lazy">'
    if i:
        return img(i)
    return f'<b class="glyph">{e.get("glyph", "")}</b>'


def win_media(e):
    c = e.get("cover", "")
    names = []
    if c.startswith("imgs:"):
        names = c[5:].split(",")
    elif c.startswith("img:"):
        names = [c[4:]]
    elif c == "hesso":
        names = ["mm-logo", "mm-coffee", "mm-matcha"]
    if e.get("imgs"):
        names = e["imgs"]
    if names:
        one = " one" if len(names) == 1 else ""
        return f'<div class="ow-media{one}">' + "".join(zoom(n) for n in names[:3]) + "</div>"
    if c.startswith("video:"):
        n = c[6:]
        return f'<div class="ow-media one"><video muted loop playsinline preload="none" poster="assets/video/{n}.jpg" data-src="assets/video/{n}.mp4"></video></div>'
    if c == "scen":
        return '<div class="ow-media scen">' + "".join(f'<img src="assets/scenarios/{sid}.svg" alt="" loading="lazy">' for sid, *_ in SCENARIOS) + "</div>"
    return ""


TODAY_PAIR = ("aujourd'hui", "today")


def spans():
    out = {}
    for _, rows in RIBBON:
        for row in rows:
            for bid, _l, a, b, _c in row:
                out[bid] = (a, b)
    for y, _, items in YEARS:
        for e in items:
            out.setdefault(e["id"], (y + .5, y + .5))
    return out


def year_label(a, b):
    ya, yb = int(a), int(b)
    if b >= 2027:
        return f'{ya} – {t(TODAY_PAIR)}'
    return str(ya) if ya == yb or b - a < .7 else f"{ya} – {yb}"


def pro_card(e, size):
    col = e.get("color", "ar")
    p = PANELS.get(e["id"], {})
    role = p.get("role") or e["title"]
    live = f'<span class="pc-live">{t(("En cours", "Ongoing"))}</span>' if e.get("now") else ""
    name = t(SHORT.get(e["id"], e["title"]))
    if size == "s":
        return f'''<article class="pc pc-s" id="{e["id"]}" style="--c:var(--{col});--cs:var(--{col}-soft)">
  <h4>{name}</h4>
  <p class="pc-role">{t(e["title"])}</p>
  <p class="pc-txt">{t(e["text"])}</p>
  <p class="pc-when">{t(e["when"])}</p>
</article>'''
    return f'''<button class="pc pc-{size}" id="{e["id"]}" type="button" data-panel="{e["id"]}" style="--c:var(--{col});--cs:var(--{col}-soft)">
  <span class="pc-img{" contain" if e.get("contain") else ""}">{icon_img(e)}</span>
  {live}
  <span class="pc-body">
    <span class="pc-name">{name}</span>
    <span class="pc-role">{t(role)}</span>
    <span class="pc-go">{t(("Voir le projet", "See the project"))} {ARROW}</span>
  </span>
</button>'''


def year_row(e, sp):
    col = e.get("color", "ar")
    a, b = sp[e["id"]]
    tag = f'<span class="tag t-{e["cat"]}">{t(CAT[e["cat"]])}</span>' if e["cat"] == "rech" else ""
    extra = certs_html(e["certs"]) if e.get("certs") else ""
    if e.get("link"):
        href, label = e["link"]
        extra += f'<a class="yl-ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    if e.get("link2"):
        href, label = e["link2"]
        extra += f'<a class="yl-ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    cta = (f'<button class="yl-open" type="button" data-panel="{e["id"]}">{t(("Voir le détail", "See the detail"))} {ARROW}</button>'
           if e.get("panel") else "")
    thumb = f'<span class="yl-thumb logo">{logo_mark(e)}</span>' if e["id"] in LOGOS else ""
    return f'''<li class="yl-row rv" id="{e["id"]}" style="--c:var(--{col});--cs:var(--{col}-soft)">
  <span class="yl-y">{year_label(a, b)}</span>
  <div class="yl-card">
    {thumb}
    <div class="yl-body">
      <p class="yl-meta">{tag}<span>{t(e["when"])}</span></p>
      <h4>{t(e["title"])}</h4>
      <p class="yl-org">{t(e["org"])}</p>
      <p class="yl-txt">{t(e["text"])}</p>
      {extra}
      {cta}
    </div>
  </div>
</li>'''


def logo_mark(e):
    spec = LOGOS.get(e["id"], "")
    if spec.startswith("svg:"):
        return f'<span class="mk mk-svg"><img src="assets/logos/{spec[4:]}.svg" alt="" loading="lazy"></span>'
    if spec.startswith("img:"):
        return f'<span class="mk">{img(spec[4:], SHORT.get(e["id"], e["title"]) if isinstance(SHORT.get(e["id"]), str) else "")}</span>'
    return f'<span class="mk mk-glyph">{e.get("glyph", "")}</span>'


def pro_tile(e):
    col = e.get("color", "ar")
    p = PANELS.get(e["id"], {})
    role = p.get("role") or e["title"]
    live = f'<span class="pt-live">{t(("En cours", "Ongoing"))}</span>' if e.get("now") else ""
    bb, bf = BRAND.get(e["id"], ("var(--ink)", "#fff"))
    return f'''<button class="pt" type="button" data-win="{e["id"]}" id="{e["id"]}" style="--c:var(--{col});--cs:var(--{col}-soft);--bb:{bb};--bf:{bf}">
  {live}
  <span class="pt-logo">{logo_mark(e)}</span>
  <span class="pt-body">
    <span class="pt-name">{t(SHORT.get(e["id"], e["title"]))}</span>
    <span class="pt-role">{t(role)}</span>
  </span>
  <span class="pt-plus" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></span>
</button>'''


def pro_window(e, i, n):
    col = e.get("color", "ar")
    live = f'<span class="live">{t(("en cours", "ongoing"))}</span>' if e.get("now") else ""
    since = f'<p class="ow-since"><span>{t(e["since"])}</span><i></i><span>{t(TODAY_PAIR)}</span></p>' if e.get("now") else ""
    extra = ""
    if e.get("link"):
        href, label = e["link"]
        extra += f'<a class="ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    if e.get("link2"):
        href, label = e["link2"]
        extra += f'<a class="ext" href="{href}" target="_blank" rel="noopener">{t(label)} ↗</a>'
    cta = (f'<button class="ow-open" type="button" data-panel="{e["id"]}">{t(("Voir le projet", "See the project"))} {ARROW}</button>'
           if e.get("panel") else "")
    return f'''<article class="pw-card" data-card="{e["id"]}" style="--c:var(--{col});--cs:var(--{col}-soft)" hidden>
  <header class="ow-bar">
    <span class="ow-lg">{logo_mark(e)}</span>
    <span class="ow-t">{t(SHORT.get(e["id"], e["title"]))}</span>
    <span class="ow-nav"><button type="button" data-step="-1" aria-label="Précédent / Previous">‹</button><span>{i + 1} / {n}</span><button type="button" data-step="1" aria-label="Suivant / Next">›</button></span>
    <button class="ow-close" type="button" aria-label="Fermer / Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  </header>
  <div class="ow-body">
    {win_media(e).replace('ow-media', 'ow-media')}
    <p class="meta"><span>{t(e["when"])}</span>{live}</p>
    <h3>{t(e["title"])}</h3>
    <p class="org">{t(e["org"])}</p>
    {since}
    <p class="txt">{t(e["text"])}</p>
    {extra}
    {cta}
  </div>
</article>'''


PRO_ORDER = ["petit-savoir", "beauty-pass", "le-raccordement", "alpen-health", "kiarsy", "the-bakers", "brandsroom", "bovine", "ha"]


def pro_block(pro):
    pro = sorted(pro, key=lambda e: PRO_ORDER.index(e["id"]) if e["id"] in PRO_ORDER else 99)
    tiles = "".join(pro_tile(e) for e in pro)
    wins = "".join(pro_window(e, i, len(pro)) for i, e in enumerate(pro))
    return f'''<div class="pt-grid rv">{tiles}</div>
    <dialog class="pw" id="pwin" aria-label="Projet / Project">{wins}</dialog>'''


def journey_blocks():
    g = items_by_cat()
    sp = spans()
    pro = g["pro"]
    now = [e for e in pro if e.get("now")]
    rest = [e for e in pro if not e.get("now") and e.get("panel")]
    small = [e for e in pro if not e.get("panel")]
    edu = sorted(g["edu"] + g["rech"], key=lambda e: -sp[e["id"]][0])
    asso = sorted(g["asso"], key=lambda e: -sp[e["id"]][0])
    head = lambda n, title, sub, cnt, bid: (f'<header class="blk-h rv" id="b-{bid}"><span class="blk-n">{n}</span>'
                                             f'<h3>{t(title)}</h3><p>{t(sub)}</p><em>{cnt}</em></header>')
    return f'''<div class="blocks">
  <section class="blk blk-pro">
    {head("01", ("Projets professionnels", "Professional projects"), ("Ce que j'ai fait dans chaque entreprise. Ouvre un projet pour voir quand et comment.", "What I did in each company. Open a project to see when and how."), len(pro), "pro")}
    {pro_block(pro)}
  </section>
  <section class="blk blk-edu">
    {head("02", ("Éducation & recherche", "Education & research"), ("Du bachelor au mémoire de master, année par année.", "From the bachelor to the master's thesis, year by year."), len(edu), "edu")}
    <ol class="yl">{"".join(year_row(e, sp) for e in edu)}</ol>
  </section>
  <section class="blk blk-asso">
    {head("03", ("Associatif", "Volunteering"), ("Mes engagements, année par année.", "My commitments, year by year."), len(asso), "asso")}
    <ol class="yl">{"".join(year_row(e, sp) for e in asso)}</ol>
  </section>
</div>'''

def panel(pid, p):
    logo = ""
    if (p.get("logo") or "").startswith("svg:"):
        logo = f'<span class="pn-logo">{svg_logo(p["logo"][4:])}</span>'
    elif (p.get("logo") or "").startswith("img:"):
        logo = f'<span class="pn-logo{" wide" if p.get("logo_wide") else ""}">{img(p["logo"][4:])}</span>'
    site = f'<a class="pn-site" href="{p["site"][0]}" target="_blank" rel="noopener">{p["site"][1]} ↗</a>' if p.get("site") else ""
    links = "".join(f'<a class="pn-site alt" href="{h}" target="_blank" rel="noopener">{t(l)} ↗</a>' for h, l in p.get("links", []))
    hero = ""
    if p.get("hero"):
        hero = f'<div class="pn-hero"><video muted loop playsinline preload="none" poster="assets/video/{p["hero"]}.jpg" data-src="assets/video/{p["hero"]}.mp4"></video></div>'
    facts = "".join(f'<div><b>{n}</b><span>{t(d)}</span></div>' for n, d in p["facts"])
    facts = f'<div class="pn-facts">{facts}</div>' if facts else ""
    blocks = "".join(f'''<section class="pn-b{" feature" if b[3:] else ""}">
  <h3><span class="n">{i + 1:02d}</span>{t(b[0])}</h3>
  <p>{t(b[1])}</p>
  {media(b[2])}
</section>''' for i, b in enumerate(p["blocks"]))
    tools = "".join(f"<li>{x}</li>" for x in p["tools"])
    tools = f'<div class="pn-tools"><small>{t(("Outils utilisés", "Tools used"))}</small><ul class="chips">{tools}</ul></div>' if tools else "<div></div>"
    ids = list(PANELS)
    nxt = ids[(ids.index(pid) + 1) % len(ids)]
    return f'''<dialog class="panel" id="p-{pid}" style="--c:var(--{p["color"]});--cs:var(--{p["color"]}-soft)" aria-labelledby="pt-{pid}">
  <div class="pn">
    <div class="pn-bar"><span class="pn-crumb"><i></i>{t(p["title"])}</span><button class="pn-x" type="button" data-close><span>{t(("Fermer", "Close"))}</span><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>
    <header class="pn-head">
      {logo}
      <p class="pn-when">{t(p["when"])}</p>
      <h2 id="pt-{pid}">{t(p["title"])}</h2>
      <p class="pn-role">{t(p["role"])}</p>
      <p class="pn-intro">{t(p["intro"])}</p>
      <div class="pn-row">{site}{links}</div>
    </header>
    {hero}
    {facts}
    {blocks}
    <footer class="pn-foot">
      {tools}
      <button class="pn-next" type="button" data-panel="{nxt}" style="--n:var(--{PANELS[nxt]["color"]})"><small>{t(("Suivant", "Next"))}</small><b>{t(PANELS[nxt]["title"])}</b>{ARROW}</button>
    </footer>
  </div>
</dialog>'''


def page(lang):
    title = ("Imen Ketata · Marketing, contenu & développement commercial" if lang == "fr"
             else "Imen Ketata · Marketing, content & business development")
    desc = ("Imen Ketata, marketing, contenu et développement commercial à Lausanne. Co-fondatrice de Petit Savoir, Beauty-Pass, sites et identités de marque : mon parcours, mes projets et mes certificats."
            if lang == "fr" else
            "Imen Ketata, marketing, content and business development in Lausanne. Co-founder of Petit Savoir, Beauty-Pass, websites and brand identities: my journey, projects and certificates.")
    url = SITE + ("" if lang == "fr" else "en/")
    base = '<base href="../">' if lang == "en" else ""
    cv = "assets/cv/Imen_Ketata_CV_FR.pdf" if lang == "fr" else "assets/cv/Imen_Ketata_CV_EN.pdf"
    fr_href, en_href = ("./", "en/")

    proj_nav = "".join(
        f'<li><button type="button" data-panel="{pid}" style="--c:var(--{p["color"]})"><i></i><span>{t(p["title"])}</span>{ARROW}</button></li>'
        for pid, p in PANELS.items())
    figures = "".join(f'<div class="fig rv" style="--c:var(--{c})"><b>{n}</b><span>{t(d)}</span></div>' for n, d, c in FIGURES)
    skills = "".join(f'<div class="sk rv" style="--c:var(--{c})"><h3>{t(h)}</h3><p>{t(d)}</p></div>' for h, c, d in SKILLS)
    tools = "".join(f'<div class="tl"><small>{t(h)}</small><ul class="chips">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for h, xs in TOOLS)
    langs = "".join(f'<div class="lg"><span>{t(n)}</span><em>{t(lv)}</em><i style="--v:{v}"></i></div>' for n, lv, v in LANGS)
    letters = "".join(f'<span style="--l:{i}">{ch if ch != " " else "&nbsp;"}</span>' for i, ch in enumerate("Imen Ketata"))

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{base}
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<script>(function(){{try{{var k="ik-lang",p=localStorage.getItem(k),here="{lang}";
document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest(".lng-sw a");if(a)localStorage.setItem(k,a.getAttribute("hreflang"));}});
if(p)return;var w=((navigator.languages&&navigator.languages[0])||navigator.language||"").toLowerCase().slice(0,2)==="fr"?"fr":"en";
if(w!==here){{localStorage.setItem(k,w);location.replace(new URL(w==="en"?"en/":"./",document.baseURI).href+location.hash);}}}}catch(e){{}}}})();</script>

<link rel="alternate" hreflang="fr" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/share/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f5f1">
<link rel="icon" href="assets/logo/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/logo/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/logo/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={ver("style.css")}">
<script>(function(d){{d.classList.add("js");try{{if(!sessionStorage.getItem("ik-intro")&&!matchMedia("(prefers-reduced-motion:reduce)").matches&&!location.hash){{d.classList.add("intro");sessionStorage.setItem("ik-intro","1")}}}}catch(e){{}}}})(document.documentElement)</script>
</head>
<body>
<div class="intro-screen" aria-hidden="true"><img class="is-ik" src="assets/logo/ik-mark.svg" alt="" width="64" height="64"><p class="is-name">{letters}</p><p class="is-sub">{t(("Marketing · contenu · développement commercial", "Marketing · content · business development"))}</p><div class="is-cur"><i style="--c:#f2c14e"></i><i style="--c:#f0895e"></i><i style="--c:#e86aa6"></i><i style="--c:#9b3f7a"></i><i style="--c:#2b2250"></i></div></div>
<a class="skip" href="#parcours">{t(("Aller au contenu", "Skip to content"))}</a>

<div class="shell">
<aside class="side">
  <div class="side-in">
    <div class="side-top">
      <a class="me" href="#top"><img class="ik" src="assets/logo/ik-mark.svg" alt="" width="40" height="40"><span><b>Imen <i>Ketata</i></b></span></a>
      <div class="lng-sw"><a href="{fr_href}" hreflang="fr" class="{"on" if lang == "fr" else ""}">FR</a><a href="{en_href}" hreflang="en" class="{"on" if lang == "en" else ""}">EN</a></div>
    </div>
    <p class="hello">{t(HERO["hello"])}</p>
    <h1>{t(HERO["title"])}</h1>
    <p class="lede">{t(("J'aime tester, essayer, recommencer. Les nouvelles technologies me passionnent, surtout quand je vois comment elles peuvent faire avancer un business.", "I love testing things, trying, starting over. New technology fascinates me, especially when I can see how it moves a business forward."))}</p>
    <nav class="nav" aria-label="Sections">
      <a href="#parcours" data-sec="parcours"><span class="n">01</span>{t(("Parcours & projets", "Journey & projects"))}</a>
      <a href="#savoir-faire" data-sec="savoir-faire"><span class="n">02</span>{t(("Ce que j'apporte", "What I bring"))}</a>
      <a href="#contact" data-sec="contact"><span class="n">03</span>Contact</a>
    </nav>
    <div class="side-proj">
      <small>{t(("En détail", "In detail"))}</small>
      <ul>{proj_nav}</ul>
    </div>
    <div class="side-cta">
      <a class="btn dark" href="mailto:{EMAIL}">{t(("Me contacter", "Get in touch"))}</a>
      <div class="cvw"><button class="btn cv-btn" type="button" aria-haspopup="true" aria-expanded="false">CV <span aria-hidden="true">↓</span></button><span class="cvm" role="menu"><a role="menuitem" href="assets/cv/Imen_Ketata_CV_FR.pdf" data-cv="Imen_Ketata_CV_FR.pdf" target="_blank" rel="noopener"><b>FR</b>{t(("CV en français", "CV in French"))}</a><a role="menuitem" href="assets/cv/Imen_Ketata_CV_EN.pdf" data-cv="Imen_Ketata_CV_EN.pdf" target="_blank" rel="noopener"><b>EN</b>{t(("CV en anglais", "CV in English"))}</a></span></div>
      <a class="btn icon" href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path d="M6.5 8.5h-3V20h3zM5 3.5a1.75 1.75 0 1 0 0 3.5 1.75 1.75 0 0 0 0-3.5zM20.5 13.4c0-3-1.6-5.1-4.4-5.1-1.5 0-2.5.8-2.9 1.6V8.5h-3V20h3v-6c0-1.5.4-2.9 2.2-2.9s1.9 1.6 1.9 3V20h3z"/></svg></a>
    </div>
  </div>
</aside>

<main class="main" id="top">
  <section class="journey" id="parcours">
    <h2 class="sr">{t(("Parcours et projets", "Journey and projects"))}</h2>
    <div class="glance rv">
      <div class="glance-h"><h2>{t(("Mon parcours, de 2017 à aujourd'hui", "My journey, from 2017 to today"))}</h2><p>{t(("Chaque barre mène à son projet.", "Each bar takes you to its project."))}</p></div>
      {ribbon()}
    </div>
    {journey_blocks()}
  </section>

  <section class="skills" id="savoir-faire">
    <h2 class="sec-t rv">{t(("Ce que j'apporte", "What I bring"))}</h2>
    <div class="sks">{skills}</div>
    <div class="tools rv">{tools}</div>
    <div class="langs rv"><small>{t(("Langues", "Languages"))}</small><div>{langs}</div></div>
  </section>

  <section class="certsec" id="certifications">
    <h2 class="sec-t rv">{t(("Diplôme & certifications", "Degree & certificates"))}</h2>
    <div class="cg">{cert_gallery()}</div>
  </section>

  <section class="contact" id="contact">
    <h2 class="rv">{t(("Un projet, un poste,<br><em>une marque à faire grandir ?</em>", "A project, a role,<br><em>a brand to grow?</em>"))}</h2>
    <p class="rv">{t(("Écrivez-moi, je réponds vite, en français comme en anglais.", "Write to me: I reply quickly, in French or English."))}</p>
    <div class="ct rv">
      <a class="ct-main" href="mailto:{EMAIL}"><small>E-mail</small><span>{EMAIL}</span>{ARROW}</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener"><small>LinkedIn</small><span>/in/imen-ketata-0112</span>{ARROW}</a>
      <div class="cvw ct-cv"><button class="cv-btn" type="button" aria-haspopup="true" aria-expanded="false"><small>CV</small><span>{t(("Télécharger le CV", "Download the CV"))}</span>{ARROW}</button><span class="cvm" role="menu"><a role="menuitem" href="assets/cv/Imen_Ketata_CV_FR.pdf" data-cv="Imen_Ketata_CV_FR.pdf" target="_blank" rel="noopener"><b>FR</b>{t(("CV en français", "CV in French"))}</a><a role="menuitem" href="assets/cv/Imen_Ketata_CV_EN.pdf" data-cv="Imen_Ketata_CV_EN.pdf" target="_blank" rel="noopener"><b>EN</b>{t(("CV en anglais", "CV in English"))}</a></span></div>
    </div>
    <p class="foot"><span class="foot-id"><img class="foot-ik" src="assets/logo/ik-mark.svg" alt="" width="26" height="26">© <span id="yr">2026</span> Imen Ketata</span><span>Lausanne · <b id="clock"></b></span></p>
  </section>
</main>
</div>

<nav class="dock" aria-label="Navigation">
  <a href="#parcours" data-sec="parcours"><svg viewBox="0 0 24 24"><path d="M5 5v14M5 7h9M5 12h13M5 17h7"/></svg><span>{t(("Parcours", "Journey"))}</span></a>
  <button type="button" class="dock-proj" aria-haspopup="dialog"><svg viewBox="0 0 24 24"><path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/></svg><span>{t(("Projets", "Projects"))}</span></button>
  <a href="#savoir-faire" data-sec="savoir-faire"><svg viewBox="0 0 24 24"><path d="M12 3.5l2.5 5.3 5.8.7-4.3 4 1.1 5.7L12 16.4l-5.1 2.8 1.1-5.7-4.3-4 5.8-.7z"/></svg><span>{t(("Atouts", "Skills"))}</span></a>
  <a href="#contact" data-sec="contact"><svg viewBox="0 0 24 24"><path d="M3.5 6.5h17v11h-17zM3.5 7l8.5 6 8.5-6"/></svg><span>Contact</span></a>
</nav>
<dialog class="sheet" id="sheet" aria-label="Projets"><div class="sheet-in"><div class="sheet-h"><b>{t(("En détail", "In detail"))}</b><button type="button" data-close aria-label="Fermer"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><ul>{proj_nav}</ul></div></dialog>

{"".join(panel(pid, p) for pid, p in PANELS.items())}

<dialog class="lb" id="lb"><button class="lb-x" type="button" aria-label="Fermer / Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button><button class="lb-p" type="button" aria-label="Précédent / Previous"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><figure><img alt=""><figcaption><a class="lb-pdf" target="_blank" rel="noopener" hidden>PDF ↗</a></figcaption></figure><button class="lb-n" type="button" aria-label="Suivant / Next"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></dialog>

<script src="main.js?v={ver("main.js")}" defer></script>
<script data-goatcounter="https://imen01.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''


# Old URLs -> anchors in the new page (applications were sent with these links)
REDIRECTS = {
    "petit-savoir": "#petit-savoir", "beauty-pass": "#beauty-pass", "le-raccordement": "#le-raccordement",
    "alpen-health": "#alpen-health", "kiarsy": "#kiarsy", "recherche": "#recherche",
    "archives": "#the-bakers", "parcours": "#parcours", "outils": "#savoir-faire",
    "engagement": "#enactus", "hes-so": "#hes-so", "contact": "#contact",
}


def stub(target, en=False):
    dest = ("./" if en else "./") + target
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>Imen Ketata</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{"en/" if en else ""}">
<meta http-equiv="refresh" content="0; url={dest}">
<script>location.replace("{dest}")</script></head>
<body><a href="{dest}">Imen Ketata · portfolio</a></body></html>
'''


def main():
    (ROOT / "index.html").write_text(page("fr"))
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en/index.html").write_text(page("en"))
    for old, target in REDIRECTS.items():
        (ROOT / f"{old}.html").write_text(stub(target))
        (ROOT / f"en/{old}.html").write_text(stub(target, en=True))
    print("built index + en/index +", len(REDIRECTS) * 2, "redirects")


if __name__ == "__main__":
    main()
