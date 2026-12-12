# Second Brain Template

A personal knowledge base made of Markdown files, readable in Obsidian, Git, and by your chosen agent. Keep your personal copy private. Source guides describe manual and potential integrations; automated source hookups are not included or verified in this release.

## Get started

You need Git, Python 3, Bash, a GitHub account, and optionally Obsidian or a coding agent.

1. On GitHub, choose **Use this template**, select your personal account, and create a **private** repository. Clone your new repository and open its folder in a terminal.
2. Run `./bootstrap.sh` and answer the prompts. Alternatively, give [START-PROMPT.md](START-PROMPT.md) to your agent for guided onboarding. Review changes before committing; push only when you choose.
3. Open the folder as an Obsidian vault if you like. Start with [Home.md](Home.md), and use `inbox/` to capture notes.
4. Optionally follow the separate [Meeting Corpus guide](docs/meeting-corpus-and-fathom.md) or [research source guide](docs/research-source-setup.md). Raw transcripts belong outside this vault in a separate private corpus. The guides are not runnable integrations.
5. Optionally configure the [librarian prompt and schedule](CRON.md) in your private copy. Both are off by default; the template workflow is manual only. A personal vision is optional, not a setup requirement.

## What's inside

`Home.md` is the entry point; `work/`, `research/`, `plans/`, `knowledge/`, `profile/`, and `inbox/` hold your notes. `templates/` provides note starters. `AGENTS.md` gives agents the filing rules; `scripts/` and `tests/` check the vault. Examples marked `status: example` are synthetic.

Keep credentials, raw exports, transcripts, and private personal details out of notes. Review [security guidance](SECURITY.md) before sharing. The [draft vision](STRATEGY.md#vision) describes the template's direction. See [contributing](CONTRIBUTING.md), [license](LICENSE), and [third-party notice](NOTICE.md).
