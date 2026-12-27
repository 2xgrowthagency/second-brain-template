# Contributing

Propose focused changes through a pull request against `main`. Explain the problem, the change, compatibility with existing copies, and the checks you ran. Use synthetic examples only; never include credentials, private transcripts, or personal data.

Run from the repository root:

```sh
python3 scripts/check_links.py
python3 tests/test_check_links.py -v
bash tests/test_structure.sh
python3 scripts/scan_private_data.py
git diff --check
```

Review the [release checklist](docs/release-checklist.md). The scan is a limited aid, not proof that content is safe. Layout changes require a reviewed pull request and compatibility with existing copies. John approves and merges changes for now. A later triage crew may review first and escalate uncertain decisions through Donna; a relayed approval alone does not authorize a merge. See [security](SECURITY.md) for private vulnerability reports.

`main` is release-ready. Maintainers record changes in [CHANGELOG.md](CHANGELOG.md), and tagged releases identify published versions; there is no staging branch.
