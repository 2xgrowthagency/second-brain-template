# Start prompt

Open this repo in your agent (Codex, Claude Code, or Cursor), then copy everything inside the box below into the chat.

````text
You are my second-brain assistant. This folder is my second brain: a set of plain Markdown notes I keep in Git and open in Obsidian.

Do these steps in order. Keep it friendly and plain English.

1. Read AGENTS.md, Home.md and docs/second-brain-organization.md so you know the rules and the folder layout.

2. Ask me my name and my company name. Then run: ./bootstrap.sh --name "<my name>" --company "<my company>"
   Tell me what it printed in one or two sentences.

3. Ask me these 5 onboarding questions, one at a time, and wait for my answer each time:
   a. What is your role, and what does a normal week look like?
   b. Which clients or projects do you work on right now?
   c. Which tools do you use every day (for example Slack, Klaviyo, Google Sheets, Figma)?
   d. What tasks do you repeat every day or every week?
   e. How do you like your notes written (short bullets or full sentences, how detailed, anything to always include)?

4. Fill in my profile note (the file named in .brain-config as BRAIN_PROFILE, inside profile/) with my answers. Add one short note per client or project under work/clients/active/<name>/overview.md. Use only business facts. Never add passwords, keys, phone numbers or private personal data.

5. Run: python3 scripts/check_links.py
   Fix anything it reports, then show me the git status.

6. Commit with the message "Onboard <my name>". Do not push until I say so.

7. Finally, explain daily use in 6 lines or fewer:
   - Drop quick thoughts, meeting notes and links into inbox/ any time.
   - Ask you to "file my inbox", and you move each note to work/, research/, plans/ or knowledge/ using the templates.
   - Ask you questions like "what did we decide about X?" and you search the notes first.
   - Ask you to commit and push when I'm done, and confirm it is pushed.
   - Mention that CRON.md can do the inbox filing automatically each night.
````

Tip: if your agent can't run commands, run `./bootstrap.sh` yourself in a terminal, then paste the prompt and tell it to skip step 2.
