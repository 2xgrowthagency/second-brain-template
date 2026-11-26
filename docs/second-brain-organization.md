---
title: Second Brain organization and maintenance
type: guide
status: active
updated: 2000-01-01
---

# Second Brain organization and maintenance

## The idea

A second brain is a folder of plain Markdown notes that you and your AI agents both read and write. Git keeps the history. Obsidian gives you a nice way to browse it. Because it is just files, any agent (Codex, Claude, Cursor) can work in it.

## Canonical roots

| Root | Purpose | Naming default |
|---|---|---|
| `work/` | Company operations: clients, people, meetings, SOPs, ideas | Clear entity names; meetings are date-first |
| `research/` | Time-bound investigations with evidence | `YYYY-MM-DD-subject.md` |
| `plans/` | Proposed changes and builds | Project folder, then dated plan |
| `knowledge/` | Evergreen, reusable ideas | Stable title-first slug |
| `profile/` | Notes about you and how you work | One note per person |
| `inbox/` | Temporary capture | Any clear working title |
| `docs/` | Rules for the vault itself | Stable descriptive name |
| `templates/` | Note templates | Stable descriptive name |

## Lifecycle

```text
capture -> research -> plan -> operating record
                 \-> durable knowledge
```

Each location answers a different question:

- `research/`: what did we learn, from what evidence, and when?
- `plans/`: what should we do?
- `work/`: what is true about our company, clients, people, and ongoing work?
- `knowledge/`: what idea should we be able to reuse later?

## From personal brain to company brain

Start with your own copy of this template. When your notes are useful to the team, share the durable parts (SOPs, client overviews, knowledge) in the shared company brain repo in your GitHub organization. Rules of thumb:

- Personal drafts, 1:1 notes, and your profile stay in your own brain.
- SOPs, client overviews, and evergreen knowledge move to the company brain via a pull request.
- Never share credentials or private personal data in either.

## Maintenance rhythm

- Nightly (optional cron): file the inbox, refresh indexes, commit and push. See `CRON.md`.
- Weekly: skim the inbox, fix broken links, update the relevant hub.
- Monthly: archive finished plans to `plans/archive/`.

## QA commands

```bash
python3 scripts/check_links.py
bash tests/test_structure.sh
git diff --check
```

Return to [[Home]].
