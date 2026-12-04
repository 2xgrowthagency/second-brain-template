# Run your brain automatically (optional)

A nightly librarian can file notes already in `inbox/`, update their indexes, and commit and push the result. Enable it only in your own private copy if you want it. Both options start off. Keep [meeting pulls](docs/meeting-corpus-and-fathom.md) and [research source captures](docs/research-source-setup.md) separate from this job.

## The nightly agent prompt

Use this same prompt in both options.

````text
You are the nightly librarian for this second brain. Follow AGENTS.md.

1. Confirm the working tree is clean and the branch and remote point at my private brain. Run git pull --ff-only. Stop if the tree is dirty or the pull fails.
2. Look at every note in inbox/ (except README.md). For each note:
   - Give it a clear title and add front matter from the matching template in templates/ if it is missing.
   - Move it to the right place using the filing rule in AGENTS.md (work/, research/, plans/, knowledge/ or profile/).
   - If you can't tell where it goes, leave it in inbox/ and list it in the summary.
   - Do not delete anything. If a note looks like it contains a password, key or private personal data, leave it in inbox/ and flag it.
3. Update the hub README.md of every folder that received a note (add a link to the new note), and refresh the "updated" date on hubs you changed.
4. Run: python3 scripts/check_links.py and fix any broken links you caused.
5. Review the diff and stage only the filed notes and their indexes. If anything changed, commit with the message "nightly: file inbox (<n> notes)", then git push if authorized. Confirm the push worked. Report a failed push and keep the local commit for retry.
6. Print a short summary: what moved where, what was left, anything to review.
````

## Option A: a crontab on your own computer

Use an installed agent CLI configured for authorized writes to your private clone. Save the prompt in the runner's private directory outside the vault. Set the repository, prompt, log, and CLI paths for your machine. Run the command manually before adding it to your personal crontab.

```cron
# Every night at 11:30 PM local time. Replace the example paths.
30 23 * * * cd /path/to/private-brain && /path/to/codex exec "$(cat /path/to/private-runner/nightly-prompt.txt)" >> /path/to/private-runner/nightly.log 2>&1
```

If you choose to schedule it after the manual check, install with `crontab -e`. Your computer must be awake at that time. Keep the agent's login and Git credential in their own credential stores.

## Option B: GitHub Actions (off by default)

The workflow in `.github/workflows/nightly-brain.yml` ships with only `workflow_dispatch`. Its link check can run manually and its agent step is a placeholder. Leave the template workflow as shipped.

1. In your private copy, review the job's ability to push to the intended branch. Replace the placeholder with your agent CLI setup and its non-interactive command for the prompt above. Let the prompt or the workflow own commit and push. If the workflow owns it, make that step stage only the reviewed inbox moves and indexes and have the prompt stop before committing.
2. If your chosen CLI needs an API key, put it in **Settings → Secrets and variables → Actions** as the repository secret `AGENT_API_KEY`. Keep the token's workflow permissions limited to the private destination and the required write. Source credentials belong with their separate runners. [GitHub Actions secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).
3. Run **Actions → nightly-brain → Run workflow** manually in your private copy. Once you've verified filing, you can uncomment the `schedule:` block in your copy if you want unattended runs. Scheduled workflows run from the default branch and cron times are UTC unless configured otherwise. [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

## Verify and recover

In a scratch clone or private copy, start with one synthetic draft in `inbox/` marked `status: example` and a clear filing destination. Run manually. Verify that it moved once, the destination index links to it, and the link check passes. Run again and expect no second move or commit. If it failed or only printed the placeholder, inspect the log, branch, and local diff before retrying. Resume a failed push from the existing commit. Pause scheduling while resolving an unexpected edit or access error.
