# Newsroom Claude Toolkit

Free [Claude](https://claude.ai) skills for small and local newsrooms.

Local newsrooms run on a handful of people. This toolkit gives them Claude skills for the production work that eats their week, so more of their time goes to reporting. Every skill works only from reporting the newsroom has already published, and nothing goes out without an editor's approval.

It was built at [Florida Man News Network](https://floridamannewsnetwork.com), an independent Florida newsroom, and generalized so any newsroom can use it.

## Skills

| Skill | What it does | Status |
| --- | --- | --- |
| [Monthly Dispatch](plugins/newsroom-toolkit/skills/monthly-dispatch/SKILL.md) | Turns a month of published stories into a cheap-to-print PDF edition (US Letter or A4) with QR codes to the full stories, plus a flip-book video for social media | Ready |
| [Story to social](plugins/newsroom-toolkit/skills/story-to-social/SKILL.md) | Turns one published story into post drafts for X, Threads, Bluesky, Instagram, Facebook and LinkedIn, with a checker for each platform's limits | Ready |
| [Sourcing check](plugins/newsroom-toolkit/skills/sourcing-check/SKILL.md) | Lists every claim, number and quote in a draft, shows which are sourced, and flags who needs a chance to respond. Flags only, never rewrites | Ready |
| [Article summaries](plugins/newsroom-toolkit/skills/article-summaries/SKILL.md) | Headline, 50-word, 150-word and key-fact summaries of a published story, with a checker that flags numbers and quotes not found in the story | Ready |
| [Social posting](plugins/newsroom-toolkit/skills/social-posting/SKILL.md) | Posts or schedules editor-approved posts exactly as approved through the newsroom's connected tool, and logs each one. Refuses anything without a recorded approval | Ready |
| [Accountability ledger](plugins/newsroom-toolkit/skills/accountability-ledger/SKILL.md) | A Said / Did / Result / Gap promise tracker for officials, with a source for every claim and a recorded chance to respond. Builds a web page; refuses entries missing sources or right of reply | Ready |

**Languages:** every skill works in the newsroom's language and treats translation as a separate step a fluent editor approves. The Monthly Dispatch prints its labels in English, Spanish or Portuguese, and more languages are one file away ([help wanted](../../issues)).

## Install

**Claude Code**

```
/plugin marketplace add JustJ3216/newsroom-claude-toolkit
/plugin install newsroom-toolkit@newsroom-claude-toolkit
```

**Claude apps (web, desktop)**

1. Download this repo (green **Code** button → **Download ZIP**).
2. Zip the skill folder you want, for example `plugins/newsroom-toolkit/skills/monthly-dispatch`.
3. Upload the zip in the Skills section of Claude's settings.

Then ask Claude something like *"Build this month's Monthly Dispatch from our published stories,"* *"Write social posts for this story,"* *"Summarize this article for the newsletter,"* or *"Run a sourcing check on this draft."*

## Try the example

The Monthly Dispatch skill ships with a made-up newsroom, the Riverbend Ledger, so you can see the output before using your own stories:

```
pip install weasyprint markdown qrcode pypdf
cd plugins/newsroom-toolkit/skills/monthly-dispatch
python3 scripts/build_edition.py example/edition.json
```

The PDF lands in `example/out/`.

## Principles

- **Published facts only.** Skills condense, format and distribute reporting. They don't report, guess or fill gaps.
- **An editor approves everything** before it's printed, posted or published.
- **Cheap to run.** Plain files, free tools, and print layouts that are cheap to copy.

## Contributing

Newsrooms, reporters and developers are all welcome. You don't need to write code: a clearly written workflow from your own newsroom can become a skill. See [CONTRIBUTING.md](CONTRIBUTING.md) and the issues labeled [`good first issue`](../../issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

## License

[MIT](LICENSE). Free to use, change and share.
