# FYP-FlexVM documentation set

This folder is the written record of the project: preemptible, resumable 64-bit rBPF (Femto-Containers) on RIOT.

When we make a git repo, copy this whole folder into it as `docs/` and keep updating it there, in the same commits as the code.

## The four documents

| File | What it holds | When you write in it |
|---|---|---|
| [ROADMAP.md](ROADMAP.md) | The 8 steps, their goals, tests and status | When a step starts, finishes or changes |
| [DECISIONS.md](DECISIONS.md) | Every design choice, why we made it, and what it costs | **Before** you build anything that depends on the choice |
| [BUGS.md](BUGS.md) | Every bug: what went wrong, why, and how it was fixed | As soon as you find a bug, then again when it is fixed |
| [STEP-LOG.md](STEP-LOG.md) | A short diary of what was done in each work session | At the end of every work session |

## The three rules

1. **Decide, write, then build.** No code is written for a choice until it has an entry in DECISIONS.md with status `Accepted`. If you are unsure, write it as `Proposed` and talk to the team first.
2. **Every step leaves a trace.** Each work session adds an entry to STEP-LOG.md. Each finished step updates its status in ROADMAP.md.
3. **Every bug gets a number.** Even small ones. A bug that teaches us something about the interpreter is useful for the final report.

## How the documents link to each other

Each item has an ID, so we can point between files and from git commits:

- Decisions: `DEC-001`, `DEC-002`, ...
- Bugs: `BUG-001`, `BUG-002`, ...
- Roadmap steps: `S1` to `S8`

Example: a commit message `S4: save regs on yield (DEC-004, fixes BUG-002)` tells anyone exactly why the change was made.

Simple example of the whole flow:
1. In Step 4 we need to choose where to save registers. We write `DEC-004: Save context in a struct owned by the caller`, status `Proposed`.
2. The team agrees. Status becomes `Accepted`. Now we write the code.
3. The slice test fails for slice size 1. We write `BUG-002`.
4. We fix it, fill in the cause and fix in BUG-002, and add a line to STEP-LOG.md.
5. When Step 4 is done, we mark `S4` as `Done` in ROADMAP.md.
