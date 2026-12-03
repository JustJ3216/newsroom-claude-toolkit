#!/usr/bin/env python3
"""Check and publish an accountability ledger: what an official said, what they did,
the result, and the gap.

Usage:
    python3 build_ledger.py ledger.csv [--html ledger.html] [--md ledger.md]

Each row is one promise or claim. The script refuses to publish a row that is
missing its sources, has an unknown status, or rates a promise without giving
the official a chance to respond, and prints what to fix. Standard library only.
"""
import argparse
import csv
import datetime as dt
import html
import pathlib
import sys

REQUIRED = ["id", "official", "office", "said", "said_date", "said_source", "status", "last_checked"]
STATUSES = {
    "Kept": "Done as promised, shown by a public record",
    "In progress": "Work started and documented, not finished",
    "Compromise": "Partly done, or done in a smaller form",
    "Stalled": "No documented progress for 6+ months",
    "Broken": "Reversed, abandoned, or the deadline passed",
    "Not yet rated": "Too early or not enough records",
}
NEEDS_ACTION = {"Kept", "In progress", "Compromise", "Stalled", "Broken"}
NEEDS_REPLY = {"Stalled", "Broken", "Compromise"}


def parse_date(s):
    try:
        return dt.date.fromisoformat(s.strip())
    except ValueError:
        return None


def check(rows):
    problems = []
    ids = set()
    for n, r in enumerate(rows, 2):
        where = f"row {n} ({r.get('id') or 'no id'})"
        for col in REQUIRED:
            if not (r.get(col) or "").strip():
                problems.append(f"{where}: '{col}' is empty")
        if r.get("id") in ids:
            problems.append(f"{where}: duplicate id")
        ids.add(r.get("id"))
        st = (r.get("status") or "").strip()
        if st and st not in STATUSES:
            problems.append(f"{where}: status '{st}' must be one of: {', '.join(STATUSES)}")
        for col in ("said_date", "did_date", "last_checked", "reply_requested"):
            v = (r.get(col) or "").strip()
            if v and not parse_date(v):
                problems.append(f"{where}: '{col}' must be a date like 2026-12-02")
        if st in NEEDS_ACTION:
            for col in ("did", "did_source"):
                if not (r.get(col) or "").strip():
                    problems.append(f"{where}: status '{st}' needs '{col}' (what they did, with a source)")
        if st in NEEDS_REPLY and not (r.get("reply_requested") or "").strip():
            problems.append(f"{where}: status '{st}' needs 'reply_requested' (date you asked the official to respond)")
        for col in ("said_source", "did_source"):
            v = (r.get(col) or "").strip()
            if v and not (v.startswith("http") or v.lower().startswith("doc:")):
                problems.append(f"{where}: '{col}' should be a link, or 'doc:' plus a document name")
    return problems


def render_md(rows):
    counts = {s: sum(1 for r in rows if r["status"] == s) for s in STATUSES}
    out = ["| Status | Count |\n| --- | --- |\n"] + [f"| {s} | {c} |\n" for s, c in counts.items() if c]
    for r in rows:
        out.append(f"\n### {r['official']}, {r['office']}: {r['status']}\n\n")
        out.append(f"- **Said** ({r['said_date']}): {r['said']} [source]({r['said_source']})\n")
        if r.get("did"):
            out.append(f"- **Did** ({r.get('did_date', '')}): {r['did']} [source]({r['did_source']})\n")
        if r.get("result"):
            out.append(f"- **Result:** {r['result']}\n")
        if r.get("gap"):
            out.append(f"- **Gap:** {r['gap']}\n")
        if r.get("response"):
            out.append(f"- **Response:** {r['response']}\n")
        elif r.get("reply_requested"):
            out.append(f"- **Response:** Asked on {r['reply_requested']}; no response as of {r['last_checked']}.\n")
        out.append(f"- *Last checked {r['last_checked']}.*\n")
    return "".join(out)


def render_html(rows, title):
    e = html.escape
    def link(url):
        return f'<a href="{e(url)}">source</a>' if url.startswith("http") else e(url)
    cards = []
    for r in rows:
        resp = e(r["response"]) if r.get("response") else (
            f"Asked on {e(r['reply_requested'])}; no response as of {e(r['last_checked'])}." if r.get("reply_requested") else "")
        parts = [f'<p class="said"><b>Said</b> <span>{e(r["said_date"])}</span><br>{e(r["said"])} {link(r["said_source"])}</p>']
        if r.get("did"):
            parts.append(f'<p><b>Did</b> <span>{e(r.get("did_date", ""))}</span><br>{e(r["did"])} {link(r["did_source"])}</p>')
        if r.get("result"):
            parts.append(f'<p><b>Result</b><br>{e(r["result"])}</p>')
        if r.get("gap"):
            parts.append(f'<p class="gap"><b>Gap</b><br>{e(r["gap"])}</p>')
        if resp:
            parts.append(f'<p><b>Response</b><br>{resp}</p>')
        cards.append(f'<article><header><h2>{e(r["official"])}</h2><span class="office">{e(r["office"])}</span>'
                     f'<span class="status s-{e(r["status"].lower().replace(" ", "-"))}">{e(r["status"])}</span></header>'
                     + "".join(parts) + f'<footer>Last checked {e(r["last_checked"])}</footer></article>')
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><style>
body{{font:16px/1.5 Georgia,serif;max-width:760px;margin:2rem auto;padding:0 1rem;color:#111}}
h1{{font-family:Arial,sans-serif}} article{{border:1px solid #bbb;border-radius:6px;padding:1rem 1.2rem;margin:1.2rem 0}}
header{{display:flex;flex-wrap:wrap;gap:.5rem;align-items:baseline}} h2{{margin:0;font:700 1.15rem Arial,sans-serif}}
.office{{color:#555;font:.9rem Arial,sans-serif}} .status{{margin-left:auto;font:700 .8rem Arial,sans-serif;padding:.15rem .5rem;border-radius:3px;border:1px solid #111}}
.s-kept{{background:#d9f2d9}} .s-broken{{background:#f8d7d7}} .s-stalled{{background:#fde9c8}} .s-compromise{{background:#eee}}
p b{{font:700 .8rem Arial,sans-serif;text-transform:uppercase;letter-spacing:.05em}} p span{{color:#666;font-size:.85rem}}
.gap{{border-left:3px solid #b8902f;padding-left:.7rem}} footer{{color:#666;font-size:.85rem}}
</style></head><body><h1>{e(title)}</h1>{''.join(cards)}</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--html")
    ap.add_argument("--md")
    ap.add_argument("--title", default="Promise Tracker")
    a = ap.parse_args()
    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]
    problems = check(rows)
    if problems:
        print("Not ready to publish:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK: {len(rows)} rows. " + ", ".join(f"{s}: {sum(1 for r in rows if r['status'] == s)}"
                                                 for s in STATUSES if any(r["status"] == s for r in rows)))
    if a.md:
        pathlib.Path(a.md).write_text(render_md(rows), encoding="utf-8")
        print(a.md)
    if a.html:
        pathlib.Path(a.html).write_text(render_html(rows, a.title), encoding="utf-8")
        print(a.html)
    return 0


if __name__ == "__main__":
    sys.exit(main())
