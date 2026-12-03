---
name: article-summaries
description: Write short, accurate summaries of a published news story in standard lengths (headline, 50-word, 150-word, key facts) for newsletters, homepages, push alerts and roundups, with a checker that flags numbers and quotes not found in the story. An editor approves before use. Use when a newsroom needs summaries of its own published articles.
---

# Article Summaries

Summaries of a newsroom's **own published** stories, for newsletters, homepage blurbs, push alerts, podcast scripts and the Monthly Dispatch's "Also This Month" page. A summary only shortens. It adds nothing, judges nothing and predicts nothing.

## Formats

| Format | Limit | Use |
| --- | --- | --- |
| `headline` | 15 words | Push alerts, link text |
| `short` | 50 words | Newsletters, homepage blurbs, "Also This Month" |
| `standard` | 150 words | Roundups, partner sharing, read-aloud scripts |
| `key_facts` | 3–5 bullets, 25 words each | Quick scan, editor briefings |

The newsroom can ask for only the formats it uses.

## Rules

- **Only what the story says.** Every name, number, date and quote matches the published text. No background from memory, no outside facts, even true ones.
- **Keep the story's attribution.** If the story says "according to the rate study" or "police said," the summary does too. A claim the story attributes must not become a flat statement of fact.
- **Keep the story's certainty.** "Charged with" stays "charged with," not "committed." "Could" stays "could."
- **No added judgment.** No "shocking," "disaster," "finally" or other words the story doesn't use. Opinion pieces are labelled as opinion, and the summary says whose opinion it is.
- **Quotes word for word** or not at all.
- **Corrections:** summarize the corrected story and keep any correction note's facts.
- **Sensitive stories** (crime, minors, deaths, health): follow the story's own choices on names and details, and flag the summary for extra editor review.

## Languages

- Summarize in the story's language unless the newsroom asks for another.
- A summary in another language is a translation: keep names, numbers, dates and quotes exactly, and a fluent editor approves it before use. Never use an unreviewed machine translation.

## Steps

1. Get the published story (URL or final text). If it's still a draft, stop: summaries are for published stories.
2. Note the 3–5 facts a reader most needs, with the line each comes from.
3. Write each requested format. Lead with the newest, most useful fact, not background.
4. Save the story text as `article.md` and the summaries as `summaries.json` (format name → text; `key_facts` is a list). Run `python3 scripts/check_summaries.py article.md summaries.json`. It flags anything over its word limit, any number not in the story, and any quote not found word for word. Fix each flag or confirm it with the story (for example "eight" vs "8").
5. Read every summary against the story yourself. The checker can't catch wrong names, dates written as words, missing attribution or a changed meaning.
6. Give the editor the summaries and anything flagged. Use them only after approval.

## Example

`example/article.md` is a made-up story; `example/summaries.json` passes the checker, and `example/summaries-with-errors.json` shows what it catches.
