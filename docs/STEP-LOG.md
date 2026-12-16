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
