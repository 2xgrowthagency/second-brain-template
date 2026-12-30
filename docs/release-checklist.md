# Release checklist

Before publishing a change, review the diff and current files; use only synthetic examples.

- [ ] Run `python3 scripts/check_links.py`, `python3 tests/test_check_links.py -v`, `bash tests/test_structure.sh`, `python3 scripts/scan_private_data.py`, and `git diff --check`.
- [ ] Review scan findings and manually inspect for secrets, private personal data, transcripts, raw exports, and sensitive paths. The scan is pattern-based and does not prove absence; inspect history and non-text files separately.
- [ ] Check setup instructions with a fresh private personal copy and confirm release claims against runnable, tested behavior.
- [ ] Review layout compatibility, license and third-party notices, changelog, and registered continuous integration checks.
- [ ] Obtain John's own approval for a merge; a relay alone is insufficient.
- [ ] **OPEN: historical commit metadata:** four existing public commits contain an author email that needs a separate owner decision. This task does not rewrite history.

Tags identify releases; creating or moving a tag requires separate authorization.
