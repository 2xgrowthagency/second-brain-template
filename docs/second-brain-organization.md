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

Start with a private copy of this template under your personal GitHub account. When your notes are useful to the team, share cleared, durable material in the shared company brain in your GitHub organization.

- Personal drafts, HR and 1:1 notes, and your profile stay private.
- SOPs, client overviews, durable decisions, and evergreen knowledge go to the company brain via a pull request after a privacy review.
- Authorized meeting transcripts stay in a separate, private personal Meeting Corpus. Keep credentials and private personal data out of brain notes.

## Source setup

- [Meeting Corpus and Fathom](meeting-corpus-and-fathom.md) explains where transcripts, summaries, and recording links go.
- [Bookmarks, newsletters, and research](research-source-setup.md) explains capture, recurring reads, and how to turn a collection of links into a dated investigation.

## Maintenance rhythm

- Nightly (optional): file notes already in the inbox and refresh their indexes. See the [nightly librarian](../CRON.md) for private setup, verification, and delivery.
- Weekly: skim the inbox, fix broken links, update the relevant hub.
- Monthly: archive finished plans to `plans/archive/`.

## QA commands

```bash
python3 scripts/check_links.py
bash tests/test_structure.sh
git diff --check
```

Return to [[Home]].
