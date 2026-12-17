# Step log

A short diary. Add one entry at the end of every work session, newest at the top. Five lines is enough.

## Template

```
### YYYY-MM-DD · Sx · <name>
- **Did:** what you worked on
- **Result:** what works now, or what you learned
- **Decisions:** DEC-xxx written or accepted (or "none")
- **Bugs:** BUG-xxx found or fixed (or "none")
- **Next:** what to do next session
```

---

### 2026-12-17 · S1 · Rinos (with Claude Code)
- **Did:** researched which RIOT to pin (#3) and how to include RIOT and Femto-Container (#4).
- **Result:** no RIOT release contains Femto-Containers; they exist only in the author's 2022 fork. The interpreter is the small Femto-Container library, unchanged since 2022.
- **Decisions:** DEC-002 options filled in (proposal: RIOT 2026.10). DEC-004 written (proposal: RIOT submodule + copy of the library). Both still `Proposed`.
- **Bugs:** none
- **Next:** a human accepts or changes DEC-002 and DEC-004; then #7 adds RIOT and ports the package and test.

### 2026-12-17 · S1 planning · Rinos (with Claude Code)
- **Did:** protected `main` with a ruleset; split S1 into 8 issues (#3–#10) with labels and the `S1: Set up` milestone; made the FlexVM Roadmap board; added issue templates.
- **Result:** #3–#6 are Ready (DEC-002, repo layout decision, toolchain guide, .gitignore); #7–#10 wait on them.
- **Decisions:** none new. DEC-002 tracked in #3; repo layout decision tracked in #4.
- **Bugs:** none
- **Next:** pick up #3–#6.

### 2026-12-17 · Tooling · Rinos (with Claude Code)
- **Did:** added AGENTS.md and CLAUDE.md (agent rules); added CI for docs and commit checks, and a PR template.
- **Result:** every PR is checked for DEC/BUG log consistency, broken links, commit format and agent tags.
- **Decisions:** DEC-003 accepted. DEC-002 still proposed.
- **Bugs:** none
- **Next:** S1, decide DEC-002, then add a native build job to CI.

### 2026-12-16 · Planning · Rayid
- **Did:** chose to continue with 64-bit rBPF; wrote the 8-step roadmap; set up this documentation set.
- **Result:** plan ready to start S1.
- **Decisions:** DEC-001 accepted. DEC-002 (RIOT release) proposed.
- **Bugs:** none
- **Next:** S1, install the toolchain and decide DEC-002 before cloning.
