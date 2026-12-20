#!/usr/bin/env python3
"""Validate tool entries against the schema and taxonomy.

Usage:
  validate_entries.py FILE [FILE ...]      validate those files
  validate_entries.py --changed BASE_REF   validate entries added or modified since BASE_REF

Added entries are also checked for duplicates (same link, source or name) against every
other entry in the checkout and, with --changed, every entry on BASE_REF as it is now.

Exit status is 1 when any checked file has problems. Existing entries are only
checked when changed, so legacy values do not block unrelated PRs.
"""
import subprocess
import sys
from pathlib import Path

import kftools as kf


def git_names(base, filt):
    out = subprocess.run(
        ["git", "diff", "--name-only", f"--diff-filter={filt}", f"{base}...HEAD", "--", "content/tools"],
        cwd=kf.ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    return [kf.ROOT / p for p in out if p.endswith(".md") and not Path(p).name.startswith("_")]


def entries_at_ref(ref):
    """[(path, front matter)] for content/tools/*.md at a git ref, read in one cat-file batch."""
    names = subprocess.run(["git", "ls-tree", "--name-only", ref, "content/tools/"], cwd=kf.ROOT,
                           capture_output=True, text=True, check=True).stdout.split()
    names = [n for n in names if n.endswith(".md") and not Path(n).name.startswith("_")]
    if not names:
        return []
    blob = subprocess.run(["git", "cat-file", "--batch"], cwd=kf.ROOT, check=True, capture_output=True,
                          input="".join(f"{ref}:{n}\n" for n in names).encode()).stdout
    out, pos = [], 0
    for n in names:
        header_end = blob.index(b"\n", pos)
        size = int(blob[pos:header_end].split()[2])
        text = blob[header_end + 1: header_end + 1 + size].decode("utf-8", "replace")
        pos = header_end + 1 + size + 1
        out.append((n, kf.parse_front_matter_text(text)))
    return out


def dup_index(base):
    idx = kf.dup_index_from_dir()
    if base:
        for path, fm in entries_at_ref(base):
            idx.add(f"{path} on {base}", fm)  # its own label, so an entry at the same path still counts
    return idx


def main(argv):
    # Added files get the full rules; edited legacy files only the vocabulary and required fields.
    legacy = set()
    if len(argv) == 2 and argv[0] == "--changed":
        added = git_names(argv[1], "A")
        legacy = set(git_names(argv[1], "M"))
        files = added + sorted(legacy)
    else:
        files = [Path(a) for a in argv]
    added_set = set(added) if len(argv) == 2 and argv[0] == "--changed" else set(files)
    idx = None
    failed = 0
    for f in files:
        try:
            fm = kf.read_front_matter(f)
            problems = kf.validate_entry(fm, strict=f not in legacy)
            if f in added_set:
                idx = idx or dup_index(argv[1] if argv[0] == "--changed" else None)
                problems += idx.find(fm, skip=f"content/tools/{Path(f).name}")
        except Exception as e:  # malformed YAML etc.
            problems = [f"cannot parse: {e}"]
        rel = f.relative_to(kf.ROOT) if f.is_absolute() and kf.ROOT in f.parents else f
        if problems:
            failed += 1
            for p in problems:
                print(f"::error file={rel}::{p}")
        else:
            print(f"ok  {rel}")
    print(f"{len(files)} checked, {failed} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
