# Run your brain automatically (optional)

A nightly job can file your inbox, update the indexes, and push the result so you start the day with a tidy brain. Pick one option. Neither is on by default.

## The nightly agent prompt

Use this same prompt in both options.

````text
You are the nightly librarian for this second brain. Follow AGENTS.md.

1. Run: git pull --rebase
2. Look at every note in inbox/ (except README.md). For each note:
   - Give it a clear title and add front matter from the matching template in templates/ if it is missing.
   - Move it to the right place using the filing rule in AGENTS.md (work/, research/, plans/, knowledge/ or profile/).
   - If you can't tell where it goes, leave it in inbox/ and list it in the summary.
   - Do not delete anything. If a note looks like it contains a password, key or private personal data, leave it in inbox/ and flag it.
3. Update the hub README.md of every folder that received a note (add a link to the new note), and refresh the "updated" date on hubs you changed.
4. Run: python3 scripts/check_links.py and fix any broken links you caused.
5. If anything changed: git add -A, commit with the message "nightly: file inbox (<n> notes)", then git push. Confirm the push worked.
6. Print a short summary: what moved where, what was left, anything to review.
````

## Option A: a crontab on your own computer

Your agent CLI must be installed and logged in. First save the prompt above into a file called `.nightly-prompt.txt` in your brain folder (add that name to `.gitignore` if you don't want it committed). Then, with Codex as the example (swap in your own agent's non-interactive command):

```cron
# Every night at 11:30 PM local time. Edit the path first.
30 23 * * * cd /path/to/your-second-brain && codex exec "$(cat .nightly-prompt.txt)" >> .nightly.log 2>&1
```

Install with `crontab -e`. Your computer must be awake at that time.

## Option B: GitHub Actions (off by default)

The file `.github/workflows/nightly-brain.yml` ships with only a manual trigger (`workflow_dispatch`). To turn on nightly runs, uncomment the `schedule:` lines in that file.

What you need, and nothing more:

- A repository secret named `AGENT_API_KEY`: the API key for whichever agent CLI you use. Add it under Settings, Secrets and variables, Actions. Never put it in a file in this repo.
- Workflow permission "Read and write" for the `GITHUB_TOKEN` (Settings, Actions, General, Workflow permissions) so it can push the commit.
- Edit the "Run the agent" step to the command for your agent. It ships as a placeholder that only runs the link check, so the workflow is safe to try before you add a key.
