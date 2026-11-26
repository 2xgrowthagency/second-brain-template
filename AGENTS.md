# Second Brain project instructions

## Purpose

This repository is {{YOUR_NAME}}'s human-readable Obsidian knowledge base at {{COMPANY}}. It stores
curated notes, research, plans, meeting notes, and durable reference material. Credentials, raw
exports, private runtime files, and agent execution state belong elsewhere.

First time here? If `.brain-config` does not exist, run `./bootstrap.sh` and follow `START-PROMPT.md`.

## Start here

Read `Home.md`, `docs/second-brain-organization.md`, and the README in the target section
before editing. Use the templates in `templates/` and keep the folder, frontmatter, filename,
and link conventions.

## Hard invariants

- Commit only material {{YOUR_NAME}} is happy to open and read in Obsidian.
- Never add credentials, API keys, passwords, authentication state, raw data exports, or generated logs.
- Do not put client personal data (phone numbers, private addresses, financial account details) in notes.
- Preserve history: supersede a claim (say what changed and when) instead of silently erasing it.
- Keep internal links portable and repository-relative. No local machine paths.
- A local file is not in the shared brain until it is committed, pushed, and confirmed remotely.

## Where things go (the filing rule)

- About the company, a client, a teammate, or an internal meeting -> `work/`
- Answers a question at a point in time and keeps the evidence -> `research/`
- Describes what should change or be built -> `plans/`
- Still useful after the project is forgotten -> `knowledge/`
- Your own role, preferences, and working style -> `profile/`
- Not sure yet -> `inbox/` (cleared weekly, or nightly by the cron agent)

## Scope and authority

Filing notes, fixing links, updating indexes, and improving templates are safe on a branch or on
`main` for a personal brain. Stop and ask before deleting substantive notes, rewriting history,
sending anything outside the repo, or publishing private material.

## Verification

Run `python3 scripts/check_links.py` and `bash tests/test_structure.sh` before committing.
Check `git diff` contains only the intended notes and nothing sensitive.

## Maintaining this file

Keep this file between 150 and 500 words and useful in almost every session. Point to docs
for detail and prune before you add.
