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
HEADLINE = "Writing about what I am <i>learning</i> and what I can't stop thinking about."
SUBLINE = "Reading poems until they start talking back."
GOATCOUNTER = "yhou30"                   # your GoatCounter site code, e.g. "jack" for jack.goatcounter.com. Empty = no counting.


# ---------- markdown ----------
def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "section"


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", t)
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
        out.append(f'<div class="math{key}">{html.escape(tex.strip(), quote=False)}</div>')

    mathbuf = None
    for line in text.splitlines():
        s = line.strip()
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
                src = "../" + src      # images/x.jpg is written relative to the site folder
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
        return f'<a href="{up}{href}"{on}>{label}</a>'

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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,500;0,7..72,600;1,7..72,400&display=swap" rel="stylesheet">
{katex_css}<link rel="stylesheet" href="{up}style.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head><body>
{bar}
<header class="top"><a class="logo" href="{up}index.html">{html.escape(SITE_NAME)}</a>
<nav>{nav("index.html", "Articles", "home")}{nav("aphorisms.html", "Aphorisms", "aphorisms")}{nav("about.html", "About", "about")}
<button id="theme" aria-label="Switch light or dark theme">Dark</button></nav></header>
{body}
<footer>&copy; {html.escape(SITE_NAME)}{total}</footer>
{gc_script}{katex_js}<script src="{up}site.js"></script>
</body></html>"""


def visibility(meta, path):
    v = meta.get("visibility", "public").strip().lower()
    if v not in ("public", "private"):
        sys.exit(f"{path.name}: visibility must be 'public' or 'private', not '{v}'. Nothing was built.")
    return v


def images_in(text):
    return set(re.findall(r"images/([^\s)\"']+)", text))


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

    if (ROOT / "images").exists():
        hide = set() if private_preview else priv_imgs - pub_imgs
        shutil.copytree(ROOT / "images", docs / "images",
                        ignore=lambda d, names: [n for n in names if n in hide])

    posts, skipped = [], []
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
                a = f'<a class="l{n}" href="#{sid}">{html.escape(t)}</a>'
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
<p class="back"><a href="../index.html">&larr; All articles</a><a class="totop" href="#">&uarr; Back to top</a></p>
</article>{toc}</div>"""
        (docs / "posts" / f"{p.stem}.html").write_text(
            layout(f"{title} | {SITE_NAME}", art, 1, progress=True, math='class="math' in content), encoding="utf-8")
        posts.append(dict(date=date, title=title, slug=p.stem, tags=tags, mins=mins,
                          summary=meta.get("summary", ""), private=is_private))
    posts.sort(key=lambda x: x["date"], reverse=True)

    alltags = sorted({t for x in posts for t in x["tags"]})
    chips = '<button class="chip on" data-tag="">All</button>' + "".join(
        f'<button class="chip" data-tag="{html.escape(t)}">{html.escape(t)}</button>' for t in alltags)
    cards = ""
    for x in posts:
        text = html.escape((x["title"] + " " + x["summary"] + " " + " ".join(x["tags"])).lower())
        summ = f'<p class="sum">{html.escape(x["summary"])}</p>' if x["summary"] else ""
        cards += (
            f'<a class="card" href="posts/{x["slug"]}.html" data-tags="{html.escape("|".join(x["tags"]))}" data-text="{text}">'
            f'<div class="tag">{html.escape(" · ".join((["Private"] if x["private"] else []) + x["tags"]))}</div><h3>{html.escape(x["title"])}</h3>{summ}'
            f'<div class="meta">{x["mins"]} min read · {nice_date(x["date"])}</div></a>')
    if not cards:
        cards = '<p class="none">No articles yet.</p>'
    home = f"""<main class="home">
<h1 class="hero">{HEADLINE}</h1><p class="sub">{html.escape(SUBLINE)}</p>
<input id="q" type="search" placeholder="Search articles" aria-label="Search articles">
<div class="chips">{chips}</div>
<div class="grid" id="grid">{cards}</div>
<p class="none" id="none" hidden>Nothing matches that.</p></main>"""
    (docs / "index.html").write_text(layout(SITE_NAME, home, 0, "home"), encoding="utf-8")

    qfile = ROOT / "aphorisms.txt"
    qcards, qcats = "", []
    if qfile.exists():
        for line in qfile.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            if len(parts) < 3:
                continue
            cat, text, who = parts[0], parts[1], parts[2]
            src = parts[3] if len(parts) > 3 else ""
            if cat not in qcats:
                qcats.append(cat)
            low = html.escape((text + " " + who + " " + src + " " + cat).lower())
            srcline = f'<div class="src">{html.escape(src)}</div>' if src else ""
            qcards += (f'<figure class="card quote" data-tags="{html.escape(cat)}" data-text="{low}">'
                       f'<div class="tag">{html.escape(cat)}</div>'
                       f'<blockquote><p>{html.escape(text)}</p></blockquote>'
                       f'<figcaption><span class="who">{html.escape(who)}</span>{srcline}</figcaption></figure>')
    qchips = '<button class="chip on" data-tag="">All</button>' + "".join(
        f'<button class="chip" data-tag="{html.escape(c)}">{html.escape(c)}</button>' for c in qcats)
    if not qcards:
        qcards = '<p class="none">No aphorisms yet.</p>'
    aph = f"""<main class="home">
<h1 class="hero">Aphorisms</h1><p class="sub">Lines worth keeping, from philosophers, investors and poets.</p>
<input id="q" type="search" placeholder="Search aphorisms" aria-label="Search aphorisms">
<div class="chips">{qchips}</div>
<div class="grid" id="grid">{qcards}</div>
<p class="none" id="none" hidden>Nothing matches that.</p></main>"""
    (docs / "aphorisms.html").write_text(layout(f"Aphorisms | {SITE_NAME}", aph, 0, "aphorisms"), encoding="utf-8")

    am, ab = parse(ROOT / "about.md")
    acontent, _ = md(ab)
    about = (f'<main class="home"><article class="post"><h1>{html.escape(am.get("title", "About"))}</h1>'
             f'<div class="body">{acontent}</div></article></main>')
    (docs / "about.html").write_text(layout(f"About | {SITE_NAME}", about, 0, "about"), encoding="utf-8")
    print(f"Built {len(posts)} article(s) into {docs}")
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
