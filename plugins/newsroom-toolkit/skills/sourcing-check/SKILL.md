---
name: sourcing-check
description: Pre-publish sourcing check for a draft news story — lists every factual claim, number, quote and characterization, shows which have a source in the draft or reporter's notes, and flags gaps and people who need a chance to respond. Flags only; never rewrites the story or adds facts. Use when an editor or reporter wants a story checked before it publishes.
---

# Sourcing Check

A second set of eyes before a story publishes. It reads the draft (and the reporter's notes or documents, if provided) and produces a report of what's sourced, what isn't, and who needs a chance to respond.

**It flags; it never fixes.** It doesn't rewrite sentences, add facts, look up sources on its own and treat them as confirmed, or decide whether to publish. Those are the editor's calls.

## Inputs

- **Required:** the draft story.
- **Strongly recommended:** reporter's notes, interview transcripts, documents and links the story relies on. Without them, the check can only say whether the draft *names* a source, not whether the source supports the claim. Say so at the top of the report.
- **Optional:** the newsroom's own checklist or style rules. Follow theirs where it differs from this one.

## What counts as a claim

Check each of these, one row per claim:

- **Facts:** who, what, when, where; votes, decisions, events.
- **Numbers:** money, percentages, counts, dates. Recompute percentages and totals from the source numbers.
- **Quotes:** must match the notes or transcript word for word, attributed to the right person.
- **Characterizations:** words like "furious," "controversial," "slammed," "the highest," "first ever," "always," "never." These often go further than the source.
- **Claims about named people or organizations,** especially anything negative.

## Statuses

| Status | Meaning |
| --- | --- |
| Sourced | A source in the draft or notes supports the claim as written |
| Needs source | No source in the draft or notes |
| Check wording | A source exists but the draft says more, less or something different |
| Needs right of reply | A named person or organization is criticized or accused and the notes don't show they were asked to respond |

## Steps

1. Read the whole draft, then the notes and documents.
2. List every claim in story order, quoting the draft's exact words.
3. For each claim, find its source in the draft or notes and set a status. Recheck every number against its source, including rounding.
4. List every named person or organization the story says something negative about, and whether the notes show they were asked for comment.
5. Watch for internal conflicts: two dates or numbers in the story that can't both be true.
6. Fill in `templates/report.md`: summary counts, the **Needs attention** table first (anything not "Sourced"), then the full list, then right of reply, then what wasn't checked.
7. Give the report to the editor. Don't edit the story file.

## Languages

- Write the report in the editor's language; quote claims exactly as they appear in the draft, in the draft's language.
- If the reporter's notes or a source are in another language than the draft, check that translated quotes keep the meaning and say they're translated. Flag any translated quote you can't match to the original as "Check wording" for a fluent editor.

## Care points

- Stories about crime, courts, minors, health or deaths: flag every name and every accusation for extra review, and check that charges are described as charges, not facts.
- Anonymous sources: note them and whether the editor knows who they are. Don't guess identities.
- If something in the draft could be defamatory, say it needs editor and possibly legal review. Don't give a legal opinion.

## Example

`example/draft.md` (a made-up story), `example/notes.md` (the reporter's notes) and `example/report.md` (the finished check) show the whole process.
