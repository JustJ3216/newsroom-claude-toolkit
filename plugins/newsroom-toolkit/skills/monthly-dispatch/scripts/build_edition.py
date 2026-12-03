#!/usr/bin/env python3
"""Build a printable monthly news edition (PDF) from Markdown stories.

Usage:
    python3 build_edition.py path/to/edition.json [--html-only]

Everything is read relative to the folder that holds edition.json.
Output goes to <edition folder>/out/<slug>.pdf (and .html).

Requires: pip install weasyprint markdown qrcode pypdf
"""
import argparse
import base64
import html
import io
import json
import pathlib
import re
import sys
import unicodedata

try:
    import markdown
    import qrcode
    import qrcode.image.svg
    from weasyprint import HTML
except ImportError as exc:  # pragma: no cover
    sys.exit(f"Missing library ({exc.name}). Run: pip install weasyprint markdown qrcode pypdf")

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATES = HERE.parent / "templates"
MD_EXT = ["extra", "sane_lists", "smarty"]
# edition.json "page_size" values (case-insensitive) -> CSS @page size
PAGE_SIZES = {"letter": "Letter", "us letter": "Letter", "a4": "A4"}


def esc(text):
    return html.escape(str(text or ""), quote=True)


def md(text):
    return markdown.markdown(text or "", extensions=MD_EXT)


def qr_svg(url, size_mm=24):
    """Return an inline <img> holding a QR code for url."""
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=1)
    buf = io.BytesIO()
    img.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return (f'<img class="qr" style="width:{size_mm}mm;height:{size_mm}mm" '
            f'src="data:image/svg+xml;base64,{data}" alt="QR code for {esc(url)}">')


def read_story(path):
    """Read a story file: a '---' header of 'key: value' lines, then Markdown."""
    raw = path.read_text(encoding="utf-8")
    meta, body = {}, raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                key, val = line.split(":", 1)
                meta[key.strip().lower()] = val.strip()
        body = m.group(2)
    if "headline" not in meta:
        sys.exit(f"{path}: the header needs at least a 'headline:' line")
    return meta, body


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "story"


def load_strings(lang):
    table = json.loads((TEMPLATES / "strings.json").read_text(encoding="utf-8"))
    langs = sorted(k for k in table if not k.startswith("_"))
    if lang not in table or lang.startswith("_"):
        sys.exit(f"language '{lang}' has no labels yet. Available: {', '.join(langs)}. "
                 "Add it to templates/strings.json.")
    return {**table["en"], **table[lang]}


def story_html(meta, body, sid, url, t):
    kicker = f'<p class="kicker">{esc(meta["kicker"])}</p>' if meta.get("kicker") else ""
    dek = f'<p class="dek">{esc(meta["dek"])}</p>' if meta.get("dek") else ""
    byline = f'<p class="byline">{esc(meta["byline"])}</p>' if meta.get("byline") else ""
    qr = ""
    if url:
        qr = (f'<div class="story-qr">{qr_svg(url, 22)}'
              f'<span>{esc(t["full_story_online"])}</span></div>')
    return (f'<article class="story" id="{sid}">'
            f'<header class="story-head">{qr}{kicker}<h2>{esc(meta["headline"])}</h2>{dek}{byline}</header>'
            f'<div class="story-body">{md(body)}</div></article>')


def build(edition_path, html_only=False):
    edition_path = pathlib.Path(edition_path).resolve()
    root = edition_path.parent
    ed = json.loads(edition_path.read_text(encoding="utf-8"))

    lang = str(ed.get("language", "en")).strip().lower()
    t = load_strings(lang)
    pub = ed.get("publication", "Your Newsroom")
    title = ed.get("edition_title", t["edition_title"])
    issue = f'{t["volume"]} {ed.get("volume", 1)}, {t["number"]} {ed.get("number", 1)} · {ed.get("month", "")}'
    site = ed.get("site_url", "")
    colors = ed.get("colors", {})

    page_size = PAGE_SIZES.get(str(ed.get("page_size", "Letter")).strip().lower())
    if not page_size:
        sys.exit(f'page_size must be one of: {", ".join(sorted(set(PAGE_SIZES.values())))}')

    css = (TEMPLATES / "print.css").read_text(encoding="utf-8")
    css = css.replace("PAGE_SIZE", page_size)
    css = css.replace("--accent-default", colors.get("accent", "#b8902f"))
    css = css.replace("--kicker-default", colors.get("kicker", "#b22222"))
    css = css.replace("PUBLICATION_NAME", pub.replace('"', "'"))

    # Lead stories
    stories, contents = [], []
    for i, item in enumerate(ed.get("lead_stories", [])):
        meta, body = read_story(root / item["file"])
        sid = f"s{i}-{slugify(meta['headline'])}"
        stories.append(story_html(meta, body, sid, item.get("url"), t))
        contents.append(f'<li><a href="#{sid}">{esc(meta["headline"])}</a></li>')
    if not stories:
        sys.exit("edition.json needs at least one entry in lead_stories")

    # Cover: lead is the first story
    lead_meta, _ = read_story(root / ed["lead_stories"][0]["file"])
    front = md((root / ed["front"]).read_text(encoding="utf-8")) if ed.get("front") else ""
    digest = md((root / ed["digest"]).read_text(encoding="utf-8")) if ed.get("digest") else ""
    back = md((root / ed["back"]).read_text(encoding="utf-8")) if ed.get("back") else ""

    back_qrs = "".join(
        f'<figure class="back-qr">{qr_svg(q["url"], 26)}<figcaption>{esc(q["label"])}</figcaption></figure>'
        for q in ed.get("back_qr", []))

    digest_link = f'<li><a href="#digest">{esc(t["also_this_month"])}</a></li>' if digest else ""
    front_note = f'<div class="front-note">{front}</div>' if front else ""
    cover = (f'<section class="cover">'
             f'<div class="masthead"><h1>{esc(pub)}</h1><p class="edition">{esc(title)}</p>'
             f'<p class="issue">{esc(issue)}{(" · " + esc(site)) if site else ""}</p></div>'
             f'<div class="cover-lead"><p class="kicker">{esc(lead_meta.get("kicker", t["this_month"]))}</p>'
             f'<h2>{esc(lead_meta["headline"])}</h2><p class="dek">{esc(lead_meta.get("dek", ""))}</p></div>'
             f'<nav class="contents"><h3>{esc(t["inside"])}</h3><ol>{"".join(contents)}{digest_link}</ol></nav>'
             f'{front_note}</section>')

    body = cover + "".join(stories)
    if digest:
        body += f'<section class="digest" id="digest"><h2>{esc(t["also_this_month"])}</h2>{digest}</section>'
    if back or back_qrs:
        body += f'<section class="back">{back}<div class="back-qrs">{back_qrs}</div></section>'

    doc = (f'<!DOCTYPE html><html lang="{esc(lang)}"><head><meta charset="utf-8">'
           f'<title>{esc(pub)} {esc(title)} — {esc(ed.get("month", ""))}</title>'
           f'<style>{css}</style></head><body>{body}</body></html>')

    out = root / "out"
    out.mkdir(exist_ok=True)
    slug = slugify(f'{pub}-{title}-{ed.get("month", "")}')
    (out / f"{slug}.html").write_text(doc, encoding="utf-8")
    if html_only:
        print(out / f"{slug}.html")
        return
    pdf_path = out / f"{slug}.pdf"
    HTML(string=doc, base_url=str(root)).write_pdf(pdf_path)
    try:
        from pypdf import PdfReader
        pages = len(PdfReader(str(pdf_path)).pages)
        print(f"{pdf_path} ({pages} pages)")
    except ImportError:
        print(pdf_path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edition", help="path to edition.json")
    ap.add_argument("--html-only", action="store_true", help="write the HTML and skip the PDF")
    args = ap.parse_args()
    build(args.edition, args.html_only)
