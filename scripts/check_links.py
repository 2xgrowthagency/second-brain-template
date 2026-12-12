#!/usr/bin/env python3
"""Check that relative Markdown links and [[wikilinks]] point at real notes."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# Angle brackets can enclose spaces and parentheses. Leave any title out.
MD_LINK = re.compile(
    r"(?<!!)\[[^\]\n]+\]\(\s*(?:<(?P<angle>[^>\n]*)>|(?P<bare>[^\s)]+))(?:\s[^)\n]*)?\)"
)
WIKILINK = re.compile(r"\[\[([^\]|#\n]+)(?:#[^\]|\n]*)?(?:\|[^\]\n]*)?\]\]")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
SKIP_DIRS = {".git", ".obsidian", "templates", "node_modules"}


def notes(root: Path, skip: set[str] = SKIP_DIRS) -> list[Path]:
    return [p for p in sorted(root.glob("**/*.md")) if not (set(p.relative_to(root).parts) & skip)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo-root", default=".")
    args = ap.parse_args(argv)
    root = Path(args.repo_root).resolve()
    all_notes = notes(root)
    # Templates are valid link targets even though they are not scanned.
    targets = notes(root, SKIP_DIRS - {"templates"})
    by_path = {p.relative_to(root).with_suffix("").as_posix() for p in targets}
    by_name = {p.stem for p in targets}
    problems: list[str] = []

    for src in all_notes:
        rel = src.relative_to(root)
        for n, line in enumerate(src.read_text(encoding="utf-8").splitlines(), 1):
            for m in MD_LINK.finditer(line):
                dest = m.group("angle") or m.group("bare")
                if not dest or dest.startswith(("#", "//")) or SCHEME.match(dest):
                    continue
                # Encoded delimiters such as %23 belong to the filename.
                path = unquote(dest.split("#", 1)[0].split("?", 1)[0])
                target = (src.parent / path).resolve()
                if not target.exists():
                    problems.append(f"{rel}:{n}: missing link target: {dest}")
            for m in WIKILINK.finditer(line):
                name = m.group(1).strip()
                if name.startswith("{{"):
                    continue
                if name not in by_path and name not in by_name and not (root / name).exists():
                    problems.append(f"{rel}:{n}: unresolved wikilink: [[{name}]]")

    if problems:
        print("broken links:", file=sys.stderr)
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"links ok ({len(all_notes)} notes checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
