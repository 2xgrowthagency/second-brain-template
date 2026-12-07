# Second Brain Template

A ready-to-use second brain: a folder of plain Markdown notes that you, Obsidian, and your AI agent all share. Git keeps the history.

The [draft vision](STRATEGY.md#vision) describes what the template owns and how to evaluate changes.

## The company brain idea

1. **Personal second brain.** Keep your notes, meeting summaries, ideas, and profile in a private copy under your own GitHub account. Keep authorized source transcripts in a separate private [Meeting Corpus](docs/meeting-corpus-and-fathom.md).
2. **Shared company brain.** Promote cleared, durable material (SOPs, client overviews, decisions, and evergreen knowledge) by pull request into the shared company brain. New teammates and their agents read it to get up to speed.

Agents are good at this because it is all text. They can read the rules in `AGENTS.md`, file notes, fix links, and answer questions from your own words.

## Quickstart

1. Click **Use this template** on GitHub, select your personal account as the owner, and choose **Private**. Clone that copy.
2. Open the folder in your agent (Codex, Claude Code, Cursor) and optionally in Obsidian ("Open folder as vault").
3. Run `./bootstrap.sh` (it asks for your name and company), or just paste [START-PROMPT.md](START-PROMPT.md) into your agent. It runs the bootstrap and interviews you for your profile.
4. Set up [Fathom and your Meeting Corpus](docs/meeting-corpus-and-fathom.md) or [bookmarks, newsletters, and research](docs/research-source-setup.md) one source at a time.
5. If you want the inbox filed automatically, see the [optional nightly librarian](CRON.md).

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
