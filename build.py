"""Builds the site. Run: python build.py   Then open docs/index.html
Articles: Markdown files in posts/.  About page: about.md.
Privacy: add `visibility: private` to a post's top block. `python build.py` (public site, docs/)
leaves private posts and their images out. `python build.py --private` builds a full copy
with private posts into preview/ (never pushed) for reading on this computer only."""
import re, html, shutil, sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent
SITE_NAME = "Jack"                 # change to your full name
HEADLINE = "A collection of thoughts, ideas, and discoveries."
SUBLINE = "Mathematics, Economics, Literature and Philosophy"
EYEBROW = "Articles and aphorisms"
BUTTONDOWN = "Jackkk0709"                    # your Buttondown username (buttondown.com/<username>). Empty = no subscribe box is built.
GOATCOUNTER = "yhou30"                   # your GoatCounter site code, e.g. "jack" for jack.goatcounter.com. Empty = no counting.


# ---------- markdown ----------
def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "section"


def inline(t):
    """Inline text. `code` spans are kept literal; everything else goes through _inline."""
    out = []
    for part in re.split(r"(`[^`]+`)", t):
        if len(part) > 2 and part.startswith("`") and part.endswith("`"):
            out.append("<code translate=\"no\">" + html.escape(part[1:-1], quote=False) + "</code>")
        else:
            out.append(_inline(part))
    return "".join(out)


def _inline(t):
    maths = []
    def _stash(m):
        maths.append('<span class="imath" translate="no">' + html.escape(m.group(1), quote=False) + '</span>')
        return "@@M%d@@" % (len(maths) - 1)
    t = re.sub(r"\$([^$\n]+?)\$", _stash, t)
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"@@M(\d+)@@", lambda m: maths[int(m.group(1))], t)
    return t


def md(text, poem=False):
    out, para, items, oitems, quote, heads = [], [], [], [], [], []

    def flush():
        nonlocal para, items, oitems, quote
        if para:
            if poem:
                out.append('<p class="stanza">' + "<br>\n".join(inline(l) for l in para) + "</p>")
            else:
                out.append("<p>" + inline(" ".join(para)) + "</p>")
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
        if oitems:
            out.append("<ol>" + "".join(f"<li>{inline(i)}</li>" for i in oitems) + "</ol>")
        if quote:
            out.append("<blockquote><p>" + inline(" ".join(quote)) + "</p></blockquote>")
        para, items, oitems, quote = [], [], [], []

    def emit_math(tex, opts):
        key = " key" if "key" in (opts or "").split() else ""
        out.append(f'<div class="math{key}" translate="no">{html.escape(tex.strip(), quote=False)}</div>')

    mathbuf = codebuf = None
    for line in text.splitlines():
        s = line.strip()
        # Code block: a line starting with three backticks, the code, then three backticks.
        if codebuf is not None:
            if s.startswith("```"):
                out.append("<pre translate=\"no\"><code>" + html.escape("\n".join(codebuf), quote=False) + "</code></pre>")
                codebuf = None
            else:
                codebuf.append(line)
            continue
        if s.startswith("```"):
            flush()
            codebuf = []
            continue
        # Display equations (KaTeX):  $$ tex $$  on one line, or $$ on its own line, tex lines, then $$.
        # Add {key} after the closing $$ to highlight a main result.
        if mathbuf is not None:
            mc = re.match(r"\$\$(?:\{([^}]*)\})?$", s)
            if mc:
                emit_math("\n".join(mathbuf), mc.group(1))
                mathbuf = None
            else:
                mathbuf.append(line)
            continue
        mm = re.match(r"\$\$(.+)\$\$(?:\{([^}]*)\})?$", s)
        if mm:
            flush()
            emit_math(mm.group(1), mm.group(2))
            continue
        if s == "$$":
            flush()
            mathbuf = []
            continue
        if not s:
            flush()
            continue
        # ![alt](images/x.png "optional caption"){eq w=200}   eq = formula or notes image, w = width in pixels
        im = re.match(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?$', s)
        if im:
            flush()
            src = im.group(2)
            if not re.match(r"(https?:)?//|\.\./", src):
                src = "../../" + src      # images/x.jpg is written relative to the site folder
            cap = f"<figcaption>{html.escape(im.group(3))}</figcaption>" if im.group(3) else ""
            opts = (im.group(4) or "").split()
            cls = ' class="eq"' if "eq" in opts else ""
            wm = next((re.fullmatch(r"w=(\d+)", o) for o in opts if re.fullmatch(r"w=\d+", o)), None)
            width = f' width="{wm.group(1)}"' if wm else ""
            out.append(f'<figure{cls}><img src="{html.escape(src)}" alt="{html.escape(im.group(1))}"{width} loading="lazy">{cap}</figure>')
            continue
        m = re.match(r"(#{1,3})\s+(.*)", s)
        if m:
            flush()
            n = max(2, len(m.group(1)))
            sid = slugify(m.group(2))
            heads.append((n, m.group(2), sid))
            out.append(f'<h{n} id="{sid}">{inline(m.group(2))}</h{n}>')
            continue
        if s.startswith("- "):
            if para or quote or oitems:
                flush()
            items.append(s[2:])
            continue
        mo = re.match(r"\d+\.\s+(.*)", s)
        if mo:
            if para or quote or items:
                flush()
            oitems.append(mo.group(1))
            continue
        if s.startswith("> "):
            if para or items or oitems:
                flush()
            quote.append(s[2:])
            continue
        if items or oitems or quote:
            flush()
        para.append(s)
    flush()
    return "\n".join(out), heads


def parse(path):
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    meta, body = {}, raw
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if m:
        for l in m.group(1).splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    return meta, body


def nice_date(d):
    try:
        dt = datetime.strptime(d, "%Y-%m-%d")
        return f"{dt.day} {dt.strftime('%b %Y')}"
    except ValueError:
        return d


# ---------- page shell ----------
def layout(title, body, depth=0, active="", progress=False, math=False):
    up = "../" * depth
    katex_css = f'<link rel="stylesheet" href="{up}vendor/katex/katex.min.css">\n' if math else ""
    katex_js = f'<script src="{up}vendor/katex/katex.min.js"></script>\n' if math else ""

    def nav(href, label, key):
        on = ' class="on"' if active == key else ""
        return f'<a href="{up}{href}"{on}>{label}</a>' if (up or href) else f'<a href="./"{on}>{label}</a>'

    bar = '<div id="progress"></div>' if progress else ""
    gc_attr = f' data-gc="{GOATCOUNTER}"' if GOATCOUNTER else ""
    gc_script = (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async '
                 f'src="//gc.zgo.at/count.js"></script>\n') if GOATCOUNTER else ""
    total = '<span class="views" data-views="TOTAL" hidden> &middot; <b></b> views</span>' if GOATCOUNTER else ""
    return f"""<!doctype html>
<html lang="en"{gc_attr}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
{katex_css}<link rel="stylesheet" href="{up}style.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head><body>
{bar}
<header class="top"><a class="logo" translate="no" href="{up or './'}" aria-label="{html.escape(SITE_NAME)}, home">{html.escape(SITE_NAME.lower())}<span>.</span></a>
<nav>{nav("", "Articles", "home")}{nav("aphorisms/", "Aphorisms", "aphorisms")}{nav("photography/", "Photography", "photography")}{nav("about/", "About", "about")}{nav("contact/", "Contact", "contact")}
<button id="lang" aria-label="Translate this page to Mandarin" translate="no">中文</button>
<button id="theme" translate="no" aria-label="Switch light or dark theme">Dark</button></nav></header>
<div id="google_translate_element" hidden></div>
{body}
<footer>&copy; {html.escape(SITE_NAME)}{total}</footer>
{gc_script}{katex_js}<script src="{up}site.js"></script>
</body></html>"""


def write_redirect(path, target):
    """Old .html address: sends visitors (and the #section they asked for) to the clean URL."""
    path.write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<title>Redirecting</title><meta name="robots" content="noindex">'
        f'<link rel="canonical" href="{target}">'
        f'<meta http-equiv="refresh" content="0; url={target}">'
        f'<script>location.replace("{target}"+location.hash)</script>'
        f'</head><body><p><a href="{target}">Continue</a></p></body></html>', encoding="utf-8")


def visibility(meta, path):
    v = meta.get("visibility", "public").strip().lower()
    if v not in ("public", "private"):
        sys.exit(f"{path.name}: visibility must be 'public' or 'private', not '{v}'. Nothing was built.")
    return v


def images_in(text):
    return set(re.findall(r"images/([^\s)\"']+)", text))


def subscribe_box():
    """Email sign-up form. Buttondown stores the addresses, sends the confirmation and unsubscribe links."""
    if not BUTTONDOWN:
        return ""
    return (f'<section class="subscribe"><h2 class="mono">Subscribe</h2>'
            f'<p class="sub-line">Get an email when a new article is published.</p>'
            f'<form action="https://buttondown.com/api/emails/embed-subscribe/{html.escape(BUTTONDOWN)}" method="post" target="_blank">'
            f'<input type="email" name="email" placeholder="Your email address" aria-label="Your email address" required autocomplete="email" translate="no">'
            f'<button type="submit">Subscribe</button></form>'
            f'<p class="sub-note mono">You will get a confirmation email first. If it does not arrive, check your junk folder. Unsubscribe at any time. '
            f'Addresses are stored by Buttondown and used only for this site.</p></section>')


def build_photos(docs):
    """Photos from originals/photos/ (never published) become resized, metadata-free copies in docs/photos/.
    Captions: photos.txt, one line per photo as `file name | caption`. Unlisted photos still appear, without a caption."""
    src = ROOT / "originals" / "photos"
    caps = {}
    cf = ROOT / "photos.txt"
    if cf.exists():
        for line in cf.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.lstrip().startswith("#"):
                name, _, cap = line.partition("|")
                caps[name.strip()] = cap.strip()
    files = sorted(f for f in src.glob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".heic", ".webp", ".cr2")) if src.exists() else []
    figs = []
    if files:
        from PIL import Image, ImageOps
        (docs / "photos").mkdir(exist_ok=True)
    for i, f in enumerate(files, 1):
        if f.suffix.lower() == ".cr2":     # Canon RAW: develop it with the camera's own settings
            import rawpy
            with rawpy.imread(str(f)) as raw:
                im = Image.fromarray(raw.postprocess(use_camera_wb=True))   # rawpy applies the camera rotation
        else:
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")   # fixes rotation, then drops all EXIF and GPS
        im.thumbnail((1800, 1800))
        out = f"{i:03d}.jpg"
        im.save(docs / "photos" / out, "JPEG", quality=85, optimize=True)   # saved without exif
        cap = caps.get(f.name, "")
        c = f"<figcaption>{html.escape(cap)}</figcaption>" if cap else ""
        figs.append(f'<figure><a href="../photos/{out}" data-cap="{html.escape(cap, quote=True)}">'
                    f'<img src="../photos/{out}" width="{im.width}" height="{im.height}" loading="lazy" alt="{html.escape(cap or "Photograph by Jack")}"></a>{c}</figure>')
    inner = f'<div class="gallery">{"".join(figs)}</div>' if figs else '<p class="empty-note">Photos are coming soon.</p>'
    page = ('<main class="home"><section class="intro"><h1 class="eyebrow">Photography</h1><div class="lede">'
            f'<p>Photographs I have taken.</p></div></section>{inner}</main>')
    (docs / "photography").mkdir(exist_ok=True)
    (docs / "photography" / "index.html").write_text(layout(f"Photography | {SITE_NAME}", page, 1, "photography"), encoding="utf-8")
    return len(figs)


def main(private_preview=False):
    global GOATCOUNTER
    if private_preview:
        GOATCOUNTER = ""               # do not count your own reading
    # Images used only by private posts must not reach the public site.
    sources = sorted((ROOT / "posts").glob("*.md"))
    pub_imgs, priv_imgs = images_in((ROOT / "about.md").read_text(encoding="utf-8")), set()
    for p in sources:
        m, b = parse(p)
        (priv_imgs if visibility(m, p) == "private" else pub_imgs).update(images_in(b))
    docs = ROOT / ("preview" if private_preview else "docs")
    if docs.exists():
        shutil.rmtree(docs)
    (docs / "posts").mkdir(parents=True)
    shutil.copy(ROOT / "style.css", docs / "style.css")
    shutil.copy(ROOT / "site.js", docs / "site.js")
    if (ROOT / "vendor").exists():
        shutil.copytree(ROOT / "vendor", docs / "vendor")

    if (ROOT / "media").exists():
        shutil.copytree(ROOT / "media", docs / "media")

    if (ROOT / "images").exists():
        hide = set() if private_preview else priv_imgs - pub_imgs
        shutil.copytree(ROOT / "images", docs / "images",
                        ignore=lambda d, names: [n for n in names if n in hide])

    posts, pages, skipped = [], [], []
    for p in sources:
        meta, body = parse(p)
        is_private = visibility(meta, p) == "private"
        if is_private and not private_preview:
            skipped.append(p.name)
            continue
        title = meta.get("title", p.stem)
        date = meta.get("date", "")
        tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        poem = meta.get("type", "").lower() == "poem"
        content, heads = md(body, poem)
        words = len(re.findall(r"\w+", body))
        mins = max(1, round(words / 220))
        toc = toc_inline = ""
        if not poem and len([h for h in heads if h[0] == 2]) >= 2:
            links, open_grp = "", False
            for n, t, sid in heads:
                a = f'<a class="l{n}" href="#{sid}">{inline(t)}</a>'
                if n == 2:
                    links += ("</div></div>" if open_grp else "") + f'<div class="grp">{a}<div class="subs">'
                    open_grp = True
                else:
                    links += a
            links += "</div></div>" if open_grp else ""
            toc = f'<aside class="toc"><div class="toc-h">On this page</div>{links}</aside>'
            toc_inline = f'<details class="toc toc-inline"><summary>On this page</summary>{links}</details>'
        tagline = " · ".join(html.escape(t) for t in (["Private"] if is_private else []) + tags)
        cls = " poem" if poem else ""
        wrap = " has-toc" if toc else ""
        art = f"""<div class="post-wrap{wrap}">
<article class="post{cls}">
<div class="tag">{tagline}</div>
<h1>{html.escape(title)}</h1>
<div class="meta">{nice_date(date)} · {mins} min read{'<span class="views" data-views="PAGE" hidden> · <b></b> views</span>' if GOATCOUNTER else ""}</div>
{toc_inline}
<div class="body">{content}</div>
<!--RELATED-->
<p class="back"><a href="../../">&larr; All articles</a><a class="totop" href="#">&uarr; Back to top</a></p>
</article>{toc}</div>"""
        pages.append(dict(slug=p.stem, title=title, art=art, math=('class="math' in content or 'class="imath' in content)))
        posts.append(dict(date=date, title=title, slug=p.stem, tags=tags, mins=mins,
                          summary=meta.get("summary", ""), private=is_private))
    posts.sort(key=lambda x: x["date"], reverse=True)

    # "Keep reading": up to two other articles, those sharing the most tags first, then the newest.
    for pg in pages:
        me = next(x for x in posts if x["slug"] == pg["slug"])
        others = sorted((x for x in posts if x["slug"] != me["slug"]),
                        key=lambda x: (len(set(x["tags"]) & set(me["tags"])), x["date"]), reverse=True)[:2]
        rel = ""
        if others:
            items = "".join(
                f'<a class="rel-item" href="../{x["slug"]}/"><span class="mono">'
                f'{html.escape(" · ".join((["Private"] if x["private"] else []) + x["tags"]))}</span>'
                f'<b>{html.escape(x["title"])}</b><span class="mono">{x["mins"]} min read · {nice_date(x["date"])}</span></a>'
                for x in others)
            rel = f'<section class="rel"><h2 class="mono">Keep reading</h2>{items}</section>'
        (docs / "posts" / pg["slug"]).mkdir(parents=True, exist_ok=True)
        (docs / "posts" / pg["slug"] / "index.html").write_text(
            layout(f"{pg['title']} | {SITE_NAME}", pg["art"].replace("<!--RELATED-->", subscribe_box() + rel), 2,
                   progress=True, math=pg["math"]), encoding="utf-8")
        write_redirect(docs / "posts" / f"{pg['slug']}.html", pg["slug"] + "/")

    alltags = sorted({t for x in posts for t in x["tags"]})
    chips = '<button class="chip on" data-tag="">All</button>' + "".join(
        f'<button class="chip" data-tag="{html.escape(t)}">{html.escape(t)}</button>' for t in alltags)
    items = ""
    for x in posts:
        text = html.escape((x["title"] + " " + x["summary"] + " " + " ".join(x["tags"])).lower())
        summ = f'<p class="sum">{html.escape(x["summary"])}</p>' if x["summary"] else ""
        items += (
            f'<a class="item" href="posts/{x["slug"]}/" data-tags="{html.escape("|".join(x["tags"]))}" data-text="{text}">'
            f'<div class="im mono"><span class="icat">{html.escape(" · ".join((["Private"] if x["private"] else []) + x["tags"]))}</span>'
            f'<span>{nice_date(x["date"])}</span></div>'
            f'<div class="ib"><h3>{html.escape(x["title"])}</h3>{summ}</div>'
            f'<div class="ir mono">{x["mins"]} min read</div></a>')
    if not items:
        items = '<p class="empty">No articles yet.</p>'
    if (ROOT / "media" / "brag.mp4").exists():
        intro_open = '<section class="intro split"><div>'
        intro_close = ('</div><video class="tour" controls preload="metadata" playsinline poster="media/brag.jpg" '
                       'aria-label="A 31 second video tour of this site: articles, dark mode, Mandarin translation, aphorisms, photography and subscribing">'
                       '<source src="media/brag.mp4" type="video/mp4"></video></section>')
    else:
        intro_open, intro_close = '<section class="intro">', '</section>'
    home = f"""<main class="home">
{intro_open}<p class="eyebrow">{html.escape(EYEBROW)}</p>
<h1 class="hero">{HEADLINE}</h1><p class="sub">{html.escape(SUBLINE)}</p>{intro_close}
<section class="listing"><div class="tools"><input id="q" type="search" placeholder="Search articles" aria-label="Search articles"></div>
<div class="chips">{chips}</div>
<div class="list" id="grid">{items}</div>
<p class="none" id="none" role="status" hidden></p></section>{subscribe_box()}</main>"""
    (docs / "index.html").write_text(layout(SITE_NAME, home, 0, "home"), encoding="utf-8")

    def curly(t):
        t = re.sub(r"(?<=\w)'(?=\w)|(?<=s)'(?=\s)", "’", t)
        return re.sub(r'"([^"]*)"', "“\\1”", t)

    qfile = ROOT / "aphorisms.txt"
    qcards, qcats, qwho = "", [], {}
    if qfile.exists():
        for line in qfile.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            if len(parts) < 3:
                continue
            cat, text, who = parts[0], parts[1], parts[2]
            src = parts[3] if len(parts) > 3 else ""
            key = re.sub(r"\s*\(.*\)\s*$", "", who)        # "Plato (Socrates)" filters under "Plato"
            qwho[key] = qwho.get(key, 0) + 1
            if cat not in qcats:
                qcats.append(cat)
            low = html.escape((text + " " + who + " " + src + " " + cat).lower())
            shown = "<br>".join(html.escape(curly(seg), quote=False) for seg in text.split(" / "))
            if not shown.lstrip().startswith("“"):
                shown = "“" + shown + "”"
            srcline = f'<span class="src mono">{html.escape(src)}</span>' if src else ""
            qcards += (f'<figure class="quote" data-tags="{html.escape(cat)}" data-who="{html.escape(key)}" data-text="{low}">'
                       f'<div class="tag mono">{html.escape(cat)}</div>'
                       f'<blockquote><p>{shown}</p></blockquote>'
                       f'<figcaption><span class="who">{html.escape(who)}</span>{srcline}</figcaption></figure>')
    qchips = '<button class="chip on" data-tag="">All</button>' + "".join(
        f'<button class="chip" data-tag="{html.escape(c)}">{html.escape(c)}</button>' for c in qcats)
    qopts = '<option value="">All authors</option>' + "".join(
        f'<option value="{html.escape(k)}">{html.escape(k)} ({n})</option>' for k, n in sorted(qwho.items()))
    if not qcards:
        qcards = '<p class="empty">No aphorisms yet.</p>'
    aph = f"""<main class="home">
<section class="intro"><p class="eyebrow">Collection</p>
<h1 class="hero">Aphorisms</h1><p class="sub">Lines worth keeping, from philosophers, investors and poets.</p></section>
<section class="listing"><div class="tools"><input id="q" type="search" placeholder="Search aphorisms" aria-label="Search aphorisms">
<select id="author" aria-label="Filter by author">{qopts}</select>
<button class="chip" id="rand" type="button">Random one</button><span class="count mono" id="count"></span></div>
<div class="chips">{qchips}</div>
<aside class="pick" id="pick" hidden aria-live="polite"><div id="pick-body"></div>
<div class="pick-actions"><button class="chip" id="again" type="button">Another</button><button class="chip" id="pick-close" type="button">Close</button></div></aside>
<div class="qgrid" id="grid">{qcards}</div>
<p class="none" id="none" role="status" hidden></p></section></main>"""
    (docs / "aphorisms").mkdir(exist_ok=True)
    (docs / "aphorisms" / "index.html").write_text(layout(f"Aphorisms | {SITE_NAME}", aph, 1, "aphorisms"), encoding="utf-8")
    write_redirect(docs / "aphorisms.html", "aphorisms/")

    # About page: the text before the first "## " is the opening; each "## Heading" becomes a labelled section.
    am, ab = parse(ROOT / "about.md")
    chunks = re.split(r"^##[ \t]+(.+)$", ab.strip(), flags=re.M)
    lede, _ = md(chunks[0])
    secs = "".join(
        f'<section class="asec"><h2 class="mono">{html.escape(chunks[i].strip())}</h2>'
        f'<div class="prose">{md(chunks[i + 1])[0]}</div></section>' for i in range(1, len(chunks) - 1, 2))
    tour = ('<section class="asec"><h2 class="mono">A short tour</h2><div class="prose">'
            '<video class="tour" controls preload="metadata" playsinline poster="../media/brag.jpg" '
            'aria-label="A 31 second video tour of this site: articles, dark mode, Mandarin translation, aphorisms, photography and subscribing">'
            '<source src="../media/brag.mp4" type="video/mp4"></video></div></section>') if (ROOT / "media" / "brag.mp4").exists() else ""
    about = (f'<main class="home"><section class="intro"><h1 class="eyebrow">{html.escape(am.get("title", "About"))}</h1>'
             f'<div class="lede">{lede}</div></section>{tour}{secs}</main>')
    (docs / "about").mkdir(exist_ok=True)
    (docs / "about" / "index.html").write_text(layout(f"About | {SITE_NAME}", about, 1, "about"), encoding="utf-8")
    write_redirect(docs / "about.html", "about/")
    contact = ('<main class="home"><section class="intro"><h1 class="eyebrow">Contact</h1><div class="lede">'
               '<p>If you have any questions, want to leave a comment, or would like to publish an article yourself, feel free to shoot an email to '
               '<a href="mailto:ysyyrps4@gmail.com">ysyyrps4@gmail.com</a></p></div></section></main>')
    (docs / "contact").mkdir(exist_ok=True)
    (docs / "contact" / "index.html").write_text(layout(f"Contact | {SITE_NAME}", contact, 1, "contact"), encoding="utf-8")
    nph = build_photos(docs)
    print(f"Built {len(posts)} article(s) and {nph} photo(s) into {docs}")
    if skipped:
        print("Left out (private): " + ", ".join(skipped))
        # The Markdown source and images are in the repo folder too. Warn if git would still publish them.
        import subprocess
        files = [f"posts/{n}" for n in skipped] + [f"images/{i}" for i in sorted(priv_imgs - pub_imgs)]
        try:
            tracked = subprocess.run(["git", "ls-files", "--"] + files, cwd=ROOT, capture_output=True, text=True).stdout.split()
        except OSError:
            tracked = []
        for t in tracked:
            print(f"WARNING: {t} is tracked by git, so it is public on GitHub. Run: git rm --cached {t}  and add it to .gitignore")


main("--private" in sys.argv)
