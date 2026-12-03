#!/usr/bin/env python3
"""Check an approved posting plan before anything is posted or scheduled.

Usage:
    python3 check_approved.py approved.json

Checks:
  * the plan names who approved it and when (not in the future)
  * every post has a known platform, text, and a post time ("now" or a
    future ISO time with a UTC offset, e.g. 2026-12-03T08:30:00-05:00)
  * every post fits its platform's length and hashtag limits (platforms.json)
  * every media file listed exists next to approved.json
Prints a short fingerprint of each post's text. Record it in the posting log:
if the text is changed after approval, the fingerprint changes and the post
must be approved again.

Exit code 1 if anything fails. No extra libraries needed.
"""
import datetime as dt
import hashlib
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
PLATFORMS = json.loads((HERE.parent / "platforms.json").read_text(encoding="utf-8"))
URL_RE = re.compile(r"https?://\S+")
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")
X_LIGHT = [(0, 4351), (8192, 8205), (8208, 8223), (8242, 8247)]


def length(text, spec):
    mode = spec.get("count", "chars")
    if mode == "x-weighted":
        n = sum(1 if any(lo <= ord(c) <= hi for lo, hi in X_LIGHT) else 2
                for part in URL_RE.split(text) for c in part)
        return n + spec.get("link_cost", 23) * len(URL_RE.findall(text))
    if mode == "graphemes":
        try:
            import regex
            return len(regex.findall(r"\X", text))
        except ImportError:
            return sum(1 for c in text if not unicodedata.combining(c) and c not in "‍️")
    return len(text)


def parse_time(value):
    try:
        t = dt.datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else None


def main(path):
    path = pathlib.Path(path)
    plan = json.loads(path.read_text(encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc)
    problems = []

    if not str(plan.get("approved_by", "")).strip():
        problems.append("plan: 'approved_by' is missing (the editor's name)")
    approved_at = parse_time(plan.get("approved_at"))
    if not approved_at:
        problems.append("plan: 'approved_at' must be an ISO time with offset, e.g. 2026-12-02T15:00:00-05:00")
    elif approved_at > now:
        problems.append("plan: 'approved_at' is in the future")

    posts = plan.get("posts") or []
    if not posts:
        problems.append("plan: no posts")
    print(f'{"#":<3}{"Platform":<18}{"Length":>7}{"Limit":>7}  {"When":<26}Fingerprint')
    for i, post in enumerate(posts, 1):
        key, text = post.get("platform", ""), post.get("text", "")
        spec = PLATFORMS.get(key) if not key.startswith("_") else None
        if not spec:
            problems.append(f"post {i}: unknown platform '{key}'")
            continue
        if not text.strip():
            problems.append(f"post {i}: empty text")
        n = length(text, spec)
        if n > spec["limit"]:
            problems.append(f"post {i} ({spec['name']}): {n} over the {spec['limit']} limit")
        tags = len(HASHTAG_RE.findall(text))
        if tags > spec.get("hashtags_max", 99):
            problems.append(f"post {i} ({spec['name']}): {tags} hashtags, max {spec['hashtags_max']}")
        when = post.get("post_at", "")
        if when != "now":
            t = parse_time(when)
            if not t:
                problems.append(f"post {i}: 'post_at' must be \"now\" or an ISO time with offset")
            elif t <= now:
                problems.append(f"post {i}: 'post_at' {when} is in the past")
        for m in post.get("media", []):
            if not (path.parent / m).exists():
                problems.append(f"post {i}: media file not found: {m}")
        fp = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
        print(f"{i:<3}{spec['name']:<18}{n:>7}{spec['limit']:>7}  {when:<26}{fp}")

    if problems:
        print("\nNot ready to post:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"\nReady: {len(posts)} post(s), approved by {plan['approved_by']}.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
