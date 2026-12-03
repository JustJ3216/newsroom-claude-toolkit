#!/usr/bin/env python3
"""Check article summaries against the published story.

Usage:
    python3 check_summaries.py article.md summaries.json

summaries.json maps a format name to its text, e.g.
    {"headline": "...", "short": "...", "standard": "...", "key_facts": ["...", "..."]}

Checks, for every summary:
  * length against the format's word limit (see LIMITS below)
  * every number in the summary also appears in the article
  * every quoted passage ("..." or “...”) appears word for word in the article

A number or quote that isn't found is flagged for a person to check: it may be
a real error, or the same fact written differently (for example "eight" vs "8").
Works in any language. Exit code 1 if anything is flagged.
"""
import json
import pathlib
import re
import sys

LIMITS = {"headline": 15, "short": 50, "standard": 150, "key_facts": 25}  # words (key_facts: per bullet)
NUM_RE = re.compile(r"\d[\d,.]*\d|\d")
QUOTE_RE = re.compile(r"[\"“«]([^\"”»]{3,})[\"”»]")


def norm(text):
    text = text.replace("’", "'").replace("‘", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", text).strip().lower()


def numbers(text):
    return {n.rstrip(".,").replace(",", "") for n in NUM_RE.findall(text)}


def check(name, text, article_norm, article_nums):
    flags = []
    words = len(text.split())
    limit = LIMITS.get(name)
    if limit and words > limit:
        flags.append(f"{words} words, limit {limit}")
    for n in sorted(numbers(text) - article_nums):
        flags.append(f"number {n} not in the article")
    for q in QUOTE_RE.findall(text):
        if norm(q) not in article_norm:
            flags.append(f'quote not found word for word: "{q[:60]}"')
    return words, flags


def main(article_path, summaries_path):
    article = pathlib.Path(article_path).read_text(encoding="utf-8")
    article_norm, article_nums = norm(article), numbers(article)
    summaries = json.loads(pathlib.Path(summaries_path).read_text(encoding="utf-8"))
    flagged = False
    for name, value in summaries.items():
        items = value if isinstance(value, list) else [value]
        for i, text in enumerate(items, 1):
            label = f"{name} #{i}" if isinstance(value, list) else name
            words, flags = check(name, text, article_norm, article_nums)
            flagged |= bool(flags)
            print(f"{label:<14}{words:>4} words  " + ("; ".join(flags) if flags else "OK"))
    return 1 if flagged else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
