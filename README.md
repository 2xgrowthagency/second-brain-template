# Second Brain Template

A ready-to-use second brain: a folder of plain Markdown notes that you, Obsidian, and your AI agent all share. Git keeps the history.

## The company brain idea

1. **Personal second brain.** Everyone keeps their own copy of this template: their notes, meetings, ideas, and a profile that tells the agent how they work.
2. **Shared company brain.** The durable parts (SOPs, client overviews, evergreen knowledge) get promoted by pull request into one shared brain repo in the organization. New teammates and their agents read it to get up to speed.

Agents are good at this because it is all text. They can read the rules in `AGENTS.md`, file notes, fix links, and answer questions from your own words.

## Quickstart

1. Click **Use this template** on GitHub (or clone the repo). Keep your copy private.
2. Open the folder in your agent (Codex, Claude Code, Cursor) and optionally in Obsidian ("Open folder as vault").
3. Run `./bootstrap.sh` (it asks for your name and company), or just paste [START-PROMPT.md](START-PROMPT.md) into your agent. It runs the bootstrap and interviews you for your profile.
4. Optional: set up the nightly librarian from [CRON.md](CRON.md).

## What's inside

| Path | What it's for |
|---|---|
| `AGENTS.md` | The rules your agent follows (`CLAUDE.md` just points to it) |
| `Home.md` | The front door of the vault |
| `inbox/` | Quick capture |
| `work/` | Clients, people, meetings, SOPs, ideas |
| `research/` `plans/` `knowledge/` | Evidence, proposals, evergreen ideas |
| `profile/` | Your profile note |
| `templates/` | Note templates |
| `scripts/` `tests/` | Link check and structure check |
| `bootstrap.sh` | One-time (re-runnable) setup |
| `.github/workflows/` | Nightly librarian, off by default |

The example notes (anything marked `status: example`) are fake. Delete them when you have real ones.

## Keep it safe

No passwords, API keys, client phone numbers, or financial account details in notes. When in doubt, leave it out.
