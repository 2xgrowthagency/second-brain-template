#!/usr/bin/env python3
"""Flag common secrets and personal identifiers in the current Git worktree.

Heuristic only: inspect history, binary files and the diff separately.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
patterns = {
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "phone": re.compile(r"(?<![\d])(?:\+1[ .-]?)?\(?[2-9]\d{2}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "access token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bAKIA[A-Z0-9]{16}\b"),
    "credential assignment": re.compile(r"(?i)\b(?:api[_-]?key|password|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_+/.=-]{16,}['\"]"),
}


def main():
    result = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"], check=True, stdout=subprocess.PIPE)
    found = 0
    skipped = []
    for raw in result.stdout.split(b"\0"):
        if not raw:
            continue
        name = raw.decode("utf-8", "surrogateescape")
        path = root / name
        if not path.is_file() or path.is_symlink():
            continue
        try:
            content = path.read_text(encoding="utf-8")
            if "\0" in content:
                raise UnicodeError("binary")
        except UnicodeError:
            skipped.append(name)
            continue
        for number, line in enumerate(content.splitlines(), 1):
            for label, pattern in patterns.items():
                if pattern.search(line):
                    print(f"{name}:{number}: possible {label}")
                    found += 1
    for name in skipped:
        print(f"{name}: binary or non-UTF-8 file requires manual review")
    print(f"Scan complete: {found} finding(s), {len(skipped)} file(s) requiring manual review. History is not scanned.")
    return 1 if found or skipped else 0


if __name__ == "__main__":
    sys.exit(main())
