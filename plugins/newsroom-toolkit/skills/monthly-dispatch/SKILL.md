---
name: monthly-dispatch
description: Build a newsroom's monthly print edition — the month's published stories condensed into a cheap-to-print Letter or A4 PDF with QR codes to the full stories online, a flip-book video for social media, and the posts that announce it. Use when a small or local newsroom wants a monthly print or PDF roundup of its reporting.
---

# Monthly Dispatch

A Monthly Dispatch is a free printed roundup of a newsroom's reporting for readers who don't read news online: seniors, library patrons, people without reliable internet. Each story is condensed for print, and a QR code links to the full story with its sources.

It's built from stories the newsroom **has already published**. This skill never reports, invents or adds facts.

## Before starting

1. Ask the editor (once, then save the answers in their `edition.json` for next month):
   - Publication name, website, and the edition's name (default "Monthly Dispatch")
   - Volume and number: No. 1 is the first edition; count up monthly
   - Paper size: US Letter (default) or A4 (set `"page_size": "A4"` in `edition.json`)
   - Language: English (default), Spanish (`"language": "es"`) or Portuguese (`"language": "pt"`). Printed labels such as "Inside" and "Also This Month" come from `templates/strings.json`; add a language there. For two languages, build two editions.
   - Accent colour and kicker colour, if they have brand colours
   - Where the month's published stories live: a website news page, a folder of files, a CMS export
   - Back-page sections they want: how you report, how you're funded, where to follow, corrections
2. Install the build tools: `pip install weasyprint markdown qrcode pypdf` (add `--break-system-packages` if pip asks). Video needs `ffmpeg` and `pdftoppm`.
3. Copy `example/` (or `example-es/` for Spanish) to a new edition folder such as `ed-2026-11/`. The examples show every file the build reads.

## Format rules (defaults; the editor can change any of them)

- US Letter or A4 PDF, about 12–16 pages, so a copy shop or office printer can run it cheaply.
- Cover: masthead, the lead story's headline and dek, a contents list with page numbers (the build fills them in), and an optional note from the editor.
- Lead stories (about 4–10): each condensed to 600–1,100 words with a kicker, headline, dek and byline. Keep the facts, quotes and numbers exactly as published. No source lists in print; the QR code goes to the full story online.
- Everything else from the month goes in **Also This Month**: a heading, 2–3 sentences, and the story's web address.
- Opinion pieces keep their Opinion label. Drop "BREAKING:" and other time-sensitive labels in print.
- Back page: how you report, how you're funded, where to follow you, with QR codes.

## Languages

- Write in the language the newsroom publishes the story in. Ask which languages they serve (for example English and Spanish) and keep it in their settings.
- **Translation is a separate, reviewed step.** If the newsroom wants a version in another language, translate from the published story, keep names, numbers, dates and quotes exactly as published (translate quotes faithfully and mark them as translated if the newsroom's style asks for it), and have a fluent editor approve the translation before it is used. Never publish a machine translation unreviewed.
- Link to the story in the same language when the newsroom has one; otherwise say the full story is in English (or the original language).

## Steps

1. **Gather.** Collect the month's published stories with their URLs. Propose the cover lead and the lead stories; ask the editor if the choice isn't obvious.
2. **Write the edition folder.**
   - `stories/<key>.md`: a header block (`kicker`, `headline`, `dek`, `byline` between `---` lines), then the condensed story in Markdown. Use `##` subheads, `>` for a highlighted box (for example "What they said / What happened"), and Markdown tables.
   - `front.md` (editor's note), `digest.md` (Also This Month), `back.md` (back page).
   - `edition.json`: publication details, story files with their online URLs, and back-page QR codes.
   - Every fact must trace to the published story. Mark anything date-sensitive (election dates, deadlines) for the editor to recheck.
3. **Build.** `python3 scripts/build_edition.py ed-YYYY-MM/edition.json` writes `ed-YYYY-MM/out/<name>.pdf` and prints the page count.
4. **Check every page.** Render a contact sheet (`pdftoppm -r 50 -png <pdf> preview/p`) and look at it: no stray blank pages, headlines not split from their stories, QR codes present. Scan one QR code to confirm it opens the right story.
5. **Editor review.** Send the PDF to the editor. Nothing is published until they approve it.
6. **Flip-book video (optional).** `bash scripts/flipbook.sh <pdf> vertical` for Reels, TikTok and Threads, and `landscape` for YouTube or Facebook. It shows the real pages, 4 seconds each, silent.
7. **Publish.** Upload the PDF to the newsroom's website as a downloadable file in a post titled "<Edition name>: <Month Year>", with the cover image and a short excerpt. Follow the newsroom's own CMS steps, and ask before anything goes live.
8. **Announce.** Draft one post per platform the newsroom uses: a two-line hook naming the cover story, what's inside, and the link. Respect each platform's length limit and count the characters. The editor posts them, or approves them before you do.
9. **Record.** Save a short note for next month: the edition URL, the page map, the lead choices, and anything to fix.

## Pitfalls

- A blank page usually means a story is shorter than a column; that's fine. An empty page in the middle means a page break got doubled; check the story file for stray `---` lines.
- If the contents page numbers look wrong, rebuild; they're computed from the final layout.
- QR codes need full `https://` URLs.
- Readers will act on dates and deadlines in print weeks later. Recheck them against official sources before publishing.
