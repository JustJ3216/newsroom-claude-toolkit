---
name: story-to-social
description: Turn one published news story into ready-to-post drafts for X, Threads, Bluesky, Instagram, Facebook and LinkedIn, each within the platform's limits and using only facts from the story. Use when a newsroom wants social posts for an article it has published.
---

# Story to Social

Turns one **published** story into a set of social post drafts, one per platform the newsroom uses. Every fact in every post comes from the story. An editor approves before anything is posted.

## Before starting

1. Get the story: its URL, or the published text plus its URL. If it isn't published yet, stop and say so; drafts link to the live story.
2. Ask (once, then remember for this newsroom):
   - Which platforms they post to, and the account handles
   - House style: tone, whether they use emoji, standard hashtags (for example their town or outlet name)
   - Link rules: Instagram doesn't make caption links clickable, so ask whether to say "link in bio" or skip the link
   - Languages: which languages they post in, and whether each platform gets one language, both in one post, or separate posts per language

## Rules

- **Facts only from the story.** Names, numbers, dates and quotes match the published text exactly. No new claims, no predictions, no "could" or "may" the story doesn't make.
- **No sensational hooks.** The hook is the most useful true fact for a reader, not a tease. No "You won't believe", no all-caps, no outrage bait.
- **Quotes:** use a quote only word for word, attributed the same way the story does.
- **Corrections:** if the story has a correction or update note, the post reflects the corrected facts.
- **Sensitive stories** (crime, deaths, minors, health): no names or photos of minors, victims or people only accused unless the story itself names them, and flag the draft for extra editor review.
- **Opinion pieces** say they are opinion.
- **Labels:** drop "BREAKING" unless the editor asks for it and the news is minutes old.

## Languages

- Write in the language the newsroom publishes the story in. Ask which languages they serve (for example English and Spanish) and keep it in their settings.
- **Translation is a separate, reviewed step.** If the newsroom wants a version in another language, translate from the published story, keep names, numbers, dates and quotes exactly as published (translate quotes faithfully and mark them as translated if the newsroom's style asks for it), and have a fluent editor approve the translation before it is used. Never publish a machine translation unreviewed.
- Link to the story in the same language when the newsroom has one; otherwise say the full story is in English (or the original language).
- Two languages in one post doubles its length; on X and Bluesky, prefer separate posts per language. Run the checker on each version.

## Platform guide

Limits live in `platforms.json`; update them there when a platform changes.

| Platform | Limit | Shape |
| --- | --- | --- |
| X (free account) | 280 (links count as 23, most emoji as 2) | One fact + link. 0–2 hashtags. |
| Threads | 500 | Two-line hook, 2–3 short paragraphs, link. 1 topic tag at most. |
| Bluesky | 300, link included | One or two facts + link. |
| Instagram | 2,200; first ~125 characters show before "more" | Hook in line one, what it means for readers, "link in bio" note. Up to 5 hashtags. Pair with an image or video. |
| Facebook | very long, but first ~125 characters show | 2–3 short paragraphs + link. |
| LinkedIn | 3,000; first ~210 characters show | Only for business, government or policy stories. |

## Steps

1. Read the whole story. Write down the 3–5 facts a reader most needs, with the line each comes from.
2. Draft one post per platform from those facts, shaped as in the guide. Keep each post's lead fact the same across platforms so the story reads consistently.
3. Save the drafts as `posts.json` (platform key → text, keys as in `platforms.json`) and run `python3 scripts/check_posts.py posts.json`. Fix anything marked OVER or "too many hashtags". A first line that runs past the preview is a warning; shorten it if you can.
4. Check every fact in every post against the story one more time.
5. Show the editor the drafts, the character counts, and any flagged sensitive points. Post nothing until they approve. Once approved, hand off to the `social-posting` skill, which posts or schedules them exactly as approved and logs each one.

## Example

`example/article.md` is a made-up story and `example/posts.json` its drafts. Run the checker on it to see the output.
