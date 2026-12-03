---
name: social-posting
description: Post or schedule a newsroom's editor-approved social posts exactly as approved, through whatever posting tool is connected (a scheduler such as Buffer, Metricool or Postiz, or the platform itself), then log every post with its link. Refuses to post anything without a recorded approval. Use after story-to-social drafts are approved, or whenever a newsroom wants approved posts published or scheduled.
---

# Social Posting

The last step: getting **approved** posts out the door, on time, exactly as approved, with a record of what went where.

This skill never writes or edits posts. Drafting is `story-to-social`; this skill only publishes what an editor signed off on.

## The approved plan

Everything starts from an `approved.json` file next to any media files:

```json
{
  "story_url": "https://example.org/news/story",
  "approved_by": "Editor's name",
  "approved_at": "2026-12-02T09:15:00-05:00",
  "posts": [
    { "platform": "threads", "text": "…", "post_at": "2026-12-03T08:30:00-05:00", "language": "en", "media": ["cover.jpg"] },
    { "platform": "x", "text": "…", "post_at": "now" }
  ]
}
```

- `approved_by` and `approved_at` record a real approval the editor gave you in this conversation or in writing. Never fill them in yourself to get past the check.
- `post_at` is `"now"` or a time with its UTC offset (Eastern time in winter is `-05:00`).
- `platform` keys match `platforms.json` (x, threads, bluesky, instagram, facebook, linkedin).

## Steps

1. **Check the plan.** Run `python3 scripts/check_approved.py approved.json`. Fix nothing silently: if it fails, tell the editor what failed. Changing any post's text, even one word, means the editor approves it again.
2. **Find the posting tool.** Use what the newsroom has connected: a scheduling tool, a social media connector, or the platform's own website in a browser where the newsroom is already signed in. Never ask for, type or store passwords; the editor signs in themselves.
3. **Confirm once.** Show the editor the list from the check (platform, time, first line of each post) and the account each will post from. Wait for a clear yes for this batch.
4. **Post or schedule** each post exactly as approved: same text, same media, same time, right account. Prefer scheduling inside the tool over posting by hand at the time. Don't add hashtags, emoji, links or "via" lines.
5. **Verify.** Open each published post (or the tool's scheduled queue) and confirm the text and link look right and the link opens the story.
6. **Log.** Add one row per post to `posting-log.csv` (copy `templates/posting-log.csv` the first time): time, platform, account, the fingerprint the check printed, story URL, post URL, status (posted / scheduled / failed), who approved, and notes.
7. **Report back** in a few lines: what posted, what's scheduled, links, and anything that failed.

## If something goes wrong

- **A post fails:** don't retry more than once. Log it as failed with the error, and tell the editor. Never post it some other way they didn't approve (another account, a shortened version).
- **The story changes after approval** (correction, update, headline change): stop. Unposted posts go back to the editor; for posts already out, tell the editor so they can decide whether to edit, delete or add a correction reply.
- **Breaking news or a tragedy** happens before a scheduled post: tell the editor, who may want to pause scheduled posts.
- **Never** delete or edit a published post, reply to comments, or send direct messages unless the editor asks for that specific action.

## Languages

Each post is published in the language it was approved in. Post the versions for different languages from the accounts the newsroom uses for each, and log them separately.

## Example

`example/approved.json` is a ready plan for the made-up Riverbend Ledger story (dated 2030 so it stays in the future). Run the checker on it to see the output.
