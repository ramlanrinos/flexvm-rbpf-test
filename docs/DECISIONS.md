# Decision log

**Rule: write the decision here before you build it.** Code for a decision only starts once its status is `Accepted`.

Status words:
- `Proposed`: written down, not agreed yet. Do not build.
- `Accepted`: agreed. OK to build.
- `Replaced by DEC-xxx`: we changed our mind. Keep the old entry, never delete it.
- `Rejected`: we looked at it and said no. Keep it too, it shows we thought about it.

## Index

| ID | Title | Status | Date | Step |
|---|---|---|---|---|
| DEC-001 | Use 64-bit rBPF for now, not a 32-bit version | Accepted | 2026-12-16 | All |
| DEC-002 | Which RIOT release to pin | Proposed | | S1 |
| DEC-003 | CI checks docs and commits now, build and tests after S1 | Accepted | 2026-12-17 | All |
| DEC-004 | How RIOT and Femto-Container are included, and the folder layout | Proposed | 2026-12-17 | S1 |

---

## DEC-001: Use 64-bit rBPF for now, not a 32-bit version

- **Status:** Accepted
- **Date:** 2026-12-16
- **Decided by:** Rayid
- **Step:** All steps

**The question:** Should we build on the normal 64-bit rBPF, or make a 32-bit version first?

**Background:**
- The Femto-Containers paper (arXiv 2106.12553) uses 64-bit rBPF: 11 registers of 64 bits each, and 64-bit instructions. It already runs on 32-bit chips like Cortex-M4, RISC-V32 and ESP32.
- In the Femto-Container code (`src/jumptable.c`) registers are `uint64_t regmap[11]`. 32-bit maths (ALU32) exists but is off by default (`FEMTO_CONTAINER_ENABLE_ALU32 = 0`).
- Other people have done 32-bit work already: Yuan, Besson and Talpin (CAV 2024, a verified JIT with a 32-bit register rBPF variant), and Kubica and Kogias (µBPF, eBPF'24 workshop, a JIT for ARMv7-eM with 32-bit integers only).

**Options we looked at:**
1. **64-bit rBPF as it is.** Matches the paper and the existing code and compilers. Register file is 88 bytes.
2. **32-bit registers.** Register file would be 44 bytes, so there is less to save when we pause. But it changes the instruction set, needs compiler work, and others have already explored it.

**What we chose and why:** Option 1. Our research is about pausing and resuming, not about register size. Staying with 64-bit lets us use the existing code, compilers and tests, so we can start on the real work (S4 onward) sooner.

**What it costs us:** Each saved context is about 44 bytes bigger than it could be. On a small chip with many paused containers this adds up.

**When to look at this again:** If RAM per container in S8 turns out to be a real problem, reopen this and consider 32-bit as an extension.

---

## DEC-002: Which RIOT release to pin

- **Status:** Proposed
- **Date:**
- **Decided by:**
- **Step:** S1

**The question:** Which RIOT release do we build on?

**Options we looked at:** (fill in during S1, for example the latest stable release vs. the `master` branch)

**What we chose and why:**

**What it costs us:**

**When to look at this again:**

---

## DEC-003: CI checks docs and commits now, build and tests after S1

- **Status:** Accepted
- **Date:** 2026-12-17
- **Decided by:** Rinos
- **Step:** All steps

**The question:** What should CI check, and with which tools, while the repo has no code yet?

**Background:**
- Many contributors and their agents work in parallel. The rules in AGENTS.md and docs/README.md (ID numbers, index tables, commit format, no agent tags) are easy to break by accident.
- There is no source code yet, and the RIOT release is not pinned (DEC-002), so a build job has nothing to build.

**Options we looked at:**
1. **Wait until S1 and add CI with the build.** Nothing to maintain now, but nothing catches docs or commit mistakes either.
2. **Docs and commit checks now, using only `actions/checkout` and the Python standard library.** No third-party actions or packages to trust or update. The checks are one script that anyone can run locally.
3. **Docs checks with third-party tools** (markdownlint, lychee, commitlint). More features, but more dependencies, and they don't know our DEC/BUG rules anyway.

**What we chose and why:** Option 2. GitHub Actions runs `scripts/check_repo.py` on every pull request and every push to `main`. It checks that:
- every DEC/BUG entry has a matching row in its index table, with the same status, and no ID is used twice;
- relative links in `.md` files point to files that exist;
- every non-merge commit in a pull request starts with `S1:`–`S8:`, `docs:`, `ci:` or `chore:`, and has no agent attribution (`Co-Authored-By:`, "Generated with ..."). The PR title and description are checked for agent tags too.

**What it costs us:** We maintain our own small script. The checks are only as good as the script; for example it does not check spelling or external links.

**When to look at this again:** At the end of S1, add a job that builds on `native` (and runs the slice test once S4 exists). Write that as a new decision with the pinned RIOT release.

---

## DEC-004: How RIOT and Femto-Container are included, and the folder layout

- **Status:** Proposed
- **Date:** 2026-12-17
- **Decided by:**
- **Step:** S1

**The question:** How do we bring RIOT and the Femto-Container interpreter into this repo, and where do our own files go (BPF programs, tests, changes to upstream code, scripts, results)?

**Background:** (checked on 2026-12-17)
- The RIOT release is chosen in DEC-002. No RIOT release contains Femto-Containers (see DEC-002), so we add them ourselves.
- The interpreter we change in S4–S6 is not in RIOT. It is the small `future-proof-iot/Femto-Container` library (`src/jumptable.c` 11.8 KB, `src/bpf.c`, `src/verify.c`, plus `include/`). Its newest commit is `6987a20c` from 2022-04-14; nothing has changed upstream since. Its `LICENSE` file is MIT.
- RIOT 2026.10 can use code from outside its own tree: `EXTERNAL_PKG_DIRS` (packages) and `EXTERNAL_MODULE_DIRS` (modules) in `Makefile.include`. Its package system applies `pkg/<name>/patches/*.patch` automatically (`pkg/pkg.mk`), and `PKG_SOURCE_LOCAL_<NAME>` points a package at a local checkout for development.
- AGENTS.md section 6: upstream changes stay minimal and marked `/* FlexVM: ... (DEC-xxx) */`; PRs should take about 15 minutes to review.

**Options we looked at:**
1. **RIOT fork as a submodule, our interpreter changes as commits on a branch of that fork.** Bad: the interpreter is not in RIOT, so this does not hold our changes on its own. Every change needs a PR in the fork plus a submodule bump here, so reviewers see a hash change, not code.
2. **RIOT submodule (unchanged) + our own Femto-Container package in this repo, with our changes as `.patch` files in its `patches/` folder.** RIOT applies them on every build, no script needed. Good: upstream code stays untouched and the patches are a clean list of our changes. Bad: reviewers read diffs of patch files, which is hard for a project whose main work is editing the interpreter. Every edit means: change the checkout, `git format-patch`, commit the patch.
3. **Work inside a RIOT fork; this repo only holds docs and tests.** Bad: code and docs in two repos, so the "docs in the same PR as the code" rule cannot work. Same problem as option 1 for the interpreter.
4. **Download script that fetches RIOT at a fixed version** (not tracked in git). Good: nothing big in git. Bad: the pin lives in a script instead of git; our own script to maintain; no gain over a shallow submodule.
5. **RIOT submodule (unchanged) + a copy of the Femto-Container library in this repo, built as a RIOT external module.** First commit: the library at `6987a20c`, unchanged. After that our changes are ordinary commits, marked `/* FlexVM: */`. Good: PRs show plain C diffs of `jumptable.c` next to the slice test that checks them; `git diff <import commit> -- femto-container/` lists every change we made. Bad: a copy of upstream code in our repo; if upstream changes we merge by hand (unlikely, nothing since 2022).

**What we chose and why:** Not decided yet. Proposal: **option 5.** The interpreter is the core of this project, so changes to it should be as easy to review as possible. The library is small and inactive upstream, so the usual cost of keeping a copy is low. RIOT itself stays an unchanged, shallow submodule.

Proposed layout:

```
RIOT/              git submodule at the DEC-002 release, shallow. Never edited.
femto-container/   Femto-Container library copied from upstream 6987a20c (MIT, LICENSE kept).
                   Our changes are marked /* FlexVM: ... (DEC-xxx) */. Built as a RIOT external module.
  UPSTREAM.md      Source URL, commit, date copied, how to list our changes.
tests/<name>/      RIOT test applications, one folder each (Makefile + main.c), e.g. the port of the
                   fork's tests/pkg_femto-container, and later the slice test (S4).
bpf/               BPF container sources (*.c), built with clang into .bin. Build outputs not committed.
scripts/           Repo tools (check_repo.py today; later build and test runners).
docs/              Docs (as now). Measurements and results in docs/results/.
```

If RIOT itself ever needs a change, that needs its own decision first.

**What it costs us:** A copy of upstream code in our repo (`src/` is 16.5 KB, plus headers and build files). We cannot pick up upstream fixes automatically. Developers need `git submodule update --init` after cloning.

**When to look at this again:** If upstream Femto-Container becomes active again, or we need to send our changes upstream, consider option 2 (turn our commits into patch files). If DEC-002 falls back to the 2022 fork (option 3 there), this layout must be checked again.

---

## Template (copy this for a new decision)

```
## DEC-xxx: <short title, written as the choice>

- **Status:** Proposed
- **Date:** YYYY-MM-DD
- **Decided by:**
- **Step:** Sx

**The question:** What do we need to choose?

**Background:** What do we know? Links to code, papers, test results.

**Options we looked at:**
1. Option A: good points, bad points.
2. Option B: good points, bad points.

**What we chose and why:**

**What it costs us:** The downside we accept.

**When to look at this again:** What result would make us change our mind?
```
