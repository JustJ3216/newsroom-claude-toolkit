#!/usr/bin/env python3
"""Check social post drafts against each platform's length and hashtag limits.

Usage:
    python3 check_posts.py posts.json

posts.json maps a platform key from platforms.json to the post text, e.g.
    {"x": "...", "threads": "...", "bluesky": "..."}

Exit code 1 if any post is over its limit. No extra libraries needed
(install the optional `regex` package for exact Bluesky grapheme counts).
"""
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
PLATFORMS = json.loads((HERE.parent / "platforms.json").read_text(encoding="utf-8"))
URL_RE = re.compile(r"https?://\S+")
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")
# X counts these code-point ranges as weight 1; everything else (most emoji, CJK) as 2.
X_LIGHT = [(0, 4351), (8192, 8205), (8208, 8223), (8242, 8247)]


def x_weight(text, link_cost):
    total = 0
    for part in URL_RE.split(text):
        for ch in part:
            cp = ord(ch)
            total += 1 if any(lo <= cp <= hi for lo, hi in X_LIGHT) else 2
    return total + link_cost * len(URL_RE.findall(text))


def graphemes(text):
    try:
        import regex
        return len(regex.findall(r"\X", text))
    except ImportError:  # close approximation: skip combining marks and joiners
        return sum(1 for ch in text if not unicodedata.combining(ch) and ch not in "‍️")


def count(text, spec):
    mode = spec.get("count", "chars")
    if mode == "x-weighted":
        return x_weight(text, spec.get("link_cost", 23))
    if mode == "graphemes":
        return graphemes(text)
    return len(text)


def main(path):
    posts = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    failed = False
    print(f'{"Platform":<18}{"Count":>8}{"Limit":>8}  Hashtags  Result')
    for key, text in posts.items():
        spec = PLATFORMS.get(key)
        if not spec or key.startswith("_"):
            print(f"{key:<18}  unknown platform (add it to platforms.json)")
            failed = True
            continue
        n, limit = count(text, spec), spec["limit"]
        tags = len(HASHTAG_RE.findall(text))
        notes = []
        if n > limit:
            notes.append(f"OVER by {n - limit}")
            failed = True
        if tags > spec.get("hashtags_max", 99):
            notes.append(f"too many hashtags (max {spec['hashtags_max']})")
            failed = True
        if spec.get("preview_chars") and len(text.split("\n")[0]) > spec["preview_chars"]:
            notes.append(f"first line runs past the {spec['preview_chars']}-character preview")
        print(f'{spec["name"]:<18}{n:>8}{limit:>8}  {tags:>8}  {"; ".join(notes) or "OK"}')
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
