---
name: accountability-ledger
description: Build and maintain a public accountability ledger (promise tracker) for elected officials and agencies — each entry shows what they Said, what they Did, the Result and the Gap, with a source for every claim, a status rating, and a documented chance to respond. Includes a checker that refuses to publish entries missing sources or right of reply, and builds a web page and print-ready text. Use when a newsroom wants to track promises, campaign pledges or public claims against the record.
---

# Accountability Ledger

A ledger holds officials to their own words. Each entry has four parts:

- **Said:** what they promised or claimed, quoted exactly, with date and source.
- **Did:** what the public record shows they actually did, with date and source.
- **Result:** what happened for the public.
- **Gap:** the difference between Said and Result, in one or two plain sentences.

Plus a **status** and the official's **response**. Fairness is the whole point: every entry must be one the official could read and agree is accurately sourced, even if they dislike the rating.

## Statuses

| Status | Use when |
| --- | --- |
| Kept | Done as promised, shown by a public record |
| In progress | Work started and documented, not finished |
| Compromise | Partly done, or done in a smaller form |
| Stalled | No documented progress for 6+ months |
| Broken | Reversed, abandoned, or the deadline passed |
| Not yet rated | Too early, or not enough records |

The newsroom can rename these, but must define each one publicly and apply them the same way to everyone, regardless of party.

## Steps

1. **Collect promises** from the newsroom's published reporting, meeting video and minutes, campaign materials, press releases and official statements. Quote exactly. Only add a promise that is specific enough to check (a what and a when, or a measurable outcome).
2. **Fill the ledger:** copy `templates/ledger.csv`. One row per promise. Sources are links, or `doc:` plus a document name for records the newsroom holds.
3. **Find what they did** in public records: votes, budgets, contracts, permits, agency reports. A news story is a lead, not proof; link the underlying record where one exists.
4. **Rate it** using the table above. When records are thin, use "Not yet rated" rather than guessing.
5. **Right of reply:** before publishing any Broken, Stalled or Compromise rating, the editor asks the official to respond, with the rating and evidence, and a reasonable deadline. Record the date in `reply_requested` and their words in `response`. The checker refuses those ratings without a request date.
6. **Check and build:**

   ```
   python3 scripts/build_ledger.py ledger.csv --html tracker.html --md tracker.md --title "Our Promise Tracker"
   ```

   Fix everything it lists. The HTML is a ready-to-publish page; the Markdown works for a CMS or the Monthly Dispatch.
7. **Editor review.** An editor approves every rating before anything is published.
8. **Keep it current:** update `last_checked` on each review, and change a status only with new evidence. Note changes publicly ("Rating changed from Stalled to In progress on [date] after [record]").

## Rules

- Quote promises exactly. Paraphrase only in Result and Gap, and keep those factual and neutral; no adjectives like "shameful" or "heroic".
- Same standard for every official and every party. If you track one side's promises on a topic, track the other side's too.
- A rating judges a promise, never a person. No "liar" or "dishonest".
- An official's response is published in their words, even if it disputes the rating.
- Corrections: if a rating was wrong, fix it, say so on the page, and log the date.

## Example

`example/ledger.csv` covers a made-up city with four entries (one Broken, one Compromise, one Stalled, one Not yet rated); `example/ledger.html` and `example/ledger.md` are the built outputs.
