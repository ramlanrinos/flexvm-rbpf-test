# CLAUDE.md

The shared rules for all agents are in AGENTS.md. Follow them first; this file only adds Claude Code specifics.

@AGENTS.md

---

## Claude Code specifics

### How to work
- **Plan first for anything in S4–S6** (interpreter loop, context struct, `FC_YIELD`, `resume()`, scheduler, worker thread). Use plan mode, show the plan, and wait for approval before editing.
- For reading large upstream code (e.g. the Femto-Container interpreter in S2), use a subagent and bring back only file:line findings, not file dumps.
- Use the task list for multi-step work, so the human can follow along.
- Do not commit, push or open PRs unless the human asks in this session. When you do commit, use the message format in AGENTS.md section 5.

### Where knowledge goes
- **Project knowledge goes in `docs/`, not in Claude's memory.** Decisions → DECISIONS.md, bugs → BUGS.md, session notes → STEP-LOG.md. Other contributors and other agents cannot see your memory.
- Personal preferences (your editor, local paths, your board's serial port) go in `CLAUDE.local.md`, which is git-ignored. Never put them in this file.

### Settings and permissions
- Shared tool permissions live in `.claude/settings.json` (committed). Personal overrides go in `.claude/settings.local.json` (git-ignored).
- Do not change `.claude/settings.json`, hooks or this file without a PR that a human reviews.

### End of every session
Before you finish, check:
1. Does a STEP-LOG.md entry exist for today's work? If not, draft one and show it.
2. Did you find a bug or need a decision? Is it written down?
3. Did you report real test output, including failures?
