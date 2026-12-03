# Contributing

Thanks for helping local news. Contributions from working journalists count as much as code.

## Ways to help

- **Share a workflow.** Open an issue describing a repetitive task in your newsroom: what goes in, what comes out, what the editor checks. We can turn it into a skill together.
- **Improve a skill.** Clearer instructions, better defaults, fixes for problems you hit.
- **Add a template.** A print layout, a back page, a social post format.
- **Report a problem.** Open an issue with what you asked Claude, what happened, and what you expected.

## How a skill is laid out

```
plugins/newsroom-toolkit/skills/<skill-name>/
├── SKILL.md        # instructions Claude follows (required)
├── scripts/        # helper scripts, optional
├── templates/      # layouts and formats, optional
└── example/        # a made-up example newsroom, optional but encouraged
```

`SKILL.md` starts with a short header:

```
---
name: skill-name
description: One or two sentences on what it does and when to use it.
---
```

## Rules for every skill

1. Works only from material the newsroom has already published or provided. No invented facts, quotes or numbers.
2. An editor approves before anything is printed, posted or published.
3. Examples use made-up newsrooms and people. Never put real unpublished reporting, sources' contact details, passwords or API keys in this repo.
4. Plain language. Write instructions a busy editor can follow.

## Sending a change

1. Fork the repo and create a branch.
2. Make your change. If you touched a script, run the example build to make sure it still works.
3. Open a pull request saying what changed and why.

New to GitHub? Open an issue instead and describe your idea. We'll help.
