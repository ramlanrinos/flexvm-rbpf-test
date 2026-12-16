#!/usr/bin/env python3
"""Repository checks for FYP-FlexVM (see docs/DECISIONS.md, DEC-003).

Uses only the Python standard library, so it runs the same in CI and locally.

    python3 scripts/check_repo.py docs                 # DEC/BUG logs and links
    python3 scripts/check_repo.py commits BASE HEAD    # commit messages in BASE..HEAD
    python3 scripts/check_repo.py pr-text              # PR_TITLE / PR_BODY env vars

Exit code 0 means every check passed; 1 means at least one problem was printed.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Commit subjects: "S4: ...", "docs: ...", "ci: ...", "chore: ..." (AGENTS.md section 5).
SUBJECT_RE = re.compile(r"^(S[1-8]|docs|ci|chore): \S")

# Agent attribution is not allowed in commits or PRs (AGENTS.md section 5).
AGENT_NAMES = r"(claude|anthropic|openai|chatgpt|gpt-\d|codex|copilot|cursor|gemini|aider|devin)"
ATTRIBUTION_RES = [
    re.compile(r"^\s*co-authored-by:.*" + AGENT_NAMES, re.IGNORECASE | re.MULTILINE),
    re.compile(r"generated (with|by)\W+.{0,40}?" + AGENT_NAMES, re.IGNORECASE),
]

FENCE_RE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def strip_code(text):
    """Remove fenced blocks and inline code, so templates and examples are ignored."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


# ---------------------------------------------------------------- docs checks


def check_log(path, prefix):
    """Check one log file (DECISIONS.md or BUGS.md): index table vs. entries."""
    problems = []
    text = strip_code(path.read_text(encoding="utf-8"))
    rel = path.relative_to(ROOT)

    index = {}
    for m in re.finditer(r"^\|\s*(%s-\d{3})\s*\|[^|]*\|\s*([^|]*?)\s*\|" % prefix, text, re.MULTILINE):
        ident, status = m.group(1), m.group(2)
        if ident in index:
            problems.append(f"{rel}: {ident} appears twice in the index table")
        index[ident] = status

    entries = {}
    for m in re.finditer(r"^## (%s-\d{3}):" % prefix, text, re.MULTILINE):
        ident = m.group(1)
        if ident in entries:
            problems.append(f"{rel}: there are two entries for {ident}; every ID must be unique")
        rest = text[m.end():]
        nxt = re.search(r"^## ", rest, re.MULTILINE)
        body = rest[: nxt.start()] if nxt else rest
        sm = re.search(r"^- \*\*Status:\*\*\s*(.+?)\s*$", body, re.MULTILINE)
        entries[ident] = sm.group(1) if sm else None
        if not sm:
            problems.append(f"{rel}: {ident} has no '- **Status:**' line")

    for ident in sorted(set(index) - set(entries)):
        problems.append(f"{rel}: {ident} is in the index table but has no '## {ident}:' entry")
    for ident in sorted(set(entries) - set(index)):
        problems.append(f"{rel}: {ident} has an entry but no row in the index table")
    for ident in sorted(set(index) & set(entries)):
        if entries[ident] is not None and index[ident] != entries[ident]:
            problems.append(
                f"{rel}: {ident} status differs: index says '{index[ident]}', entry says '{entries[ident]}'"
            )
    return problems


def markdown_files():
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.md"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [ROOT / line for line in out.splitlines() if line]


def check_links():
    problems = []
    for path in markdown_files():
        if not path.exists():
            continue
        text = strip_code(path.read_text(encoding="utf-8"))
        for m in LINK_RE.finditer(text):
            target = m.group(1)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("#"):
                continue  # external URL, mailto:, or same-page anchor
            file_part = target.split("#", 1)[0]
            if not (path.parent / file_part).exists():
                problems.append(f"{path.relative_to(ROOT)}: broken link to '{target}'")
    return problems


def cmd_docs(_args):
    problems = []
    problems += check_log(ROOT / "docs" / "DECISIONS.md", "DEC")
    problems += check_log(ROOT / "docs" / "BUGS.md", "BUG")
    problems += check_links()
    return report("docs", problems)


# -------------------------------------------------------------- commit checks


def find_attribution(text):
    return [m.group(0).strip() for r in ATTRIBUTION_RES for m in r.finditer(text)]


def cmd_commits(args):
    if len(args) != 2:
        sys.exit("usage: check_repo.py commits BASE HEAD")
    base, head = args
    out = subprocess.run(
        ["git", "log", "--format=%H%x00%P%x00%B%x1e", f"{base}..{head}"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    problems = []
    count = 0
    for record in out.split("\x1e"):
        record = record.strip("\n")
        if not record:
            continue
        sha, parents, message = record.split("\x00", 2)
        if len(parents.split()) > 1:
            continue  # merge commits are made by GitHub or by `git merge`
        count += 1
        subject = message.splitlines()[0] if message else ""
        if not SUBJECT_RE.match(subject):
            problems.append(
                f"{sha[:7]}: subject '{subject}' must start with S1:-S8:, docs:, ci: or chore:"
            )
        for hit in find_attribution(message):
            problems.append(f"{sha[:7]}: agent attribution is not allowed: '{hit}'")
    print(f"checked {count} commit(s) in {base[:7]}..{head[:7]}")
    return report("commits", problems)


def cmd_pr_text(_args):
    title = os.environ.get("PR_TITLE", "")
    body = os.environ.get("PR_BODY", "")
    problems = []
    if not SUBJECT_RE.match(title):
        problems.append(f"PR title '{title}' must start with S1:-S8:, docs:, ci: or chore:")
    for hit in find_attribution(title + "\n" + body):
        problems.append(f"PR title/description has agent attribution: '{hit}'")
    return report("pr-text", problems)


# ---------------------------------------------------------------------- main


def report(name, problems):
    for p in problems:
        print(f"::error::{p}" if os.environ.get("GITHUB_ACTIONS") else f"ERROR: {p}")
    print(f"{name}: {'FAILED, ' + str(len(problems)) + ' problem(s)' if problems else 'OK'}")
    return 1 if problems else 0


COMMANDS = {"docs": cmd_docs, "commits": cmd_commits, "pr-text": cmd_pr_text}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(f"usage: check_repo.py {{{'|'.join(COMMANDS)}}} [args]")
    sys.exit(COMMANDS[sys.argv[1]](sys.argv[2:]))
