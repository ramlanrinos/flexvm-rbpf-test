# Roadmap

Goal: make 64-bit rBPF (Femto-Containers) on RIOT able to **pause** a running container, **save** its state, and **resume** it later, so long programs can share the CPU instead of being killed.

Status words: `Not started` · `In progress` · `Done` · `Blocked` · `Changed` (see the decision that changed it)

Last updated: 2026-12-16

## Overview

| Step | Name | Weeks | Status | Decisions | Bugs |
|---|---|---|---|---|---|
| S1 | Set up | 1 | Not started | DEC-001 | |
| S2 | Read the interpreter | 1–2 | Not started | | |
| S3 | Baseline | 2 | Not started | | |
| S4 | Pause and save state | 3–4 | Not started | | |
| S5 | Scheduler | 5–6 | Not started | | |
| S6 | Worker thread | 7 | Not started | | |
| S7 | Cortex-M in Renode | 8 | Not started | | |
| S8 | Real hardware | 9+ | Not started | | |

---

## S1: Set up (week 1)

**Goal:** a working build of RIOT with Femto-Containers on `native`.

Tasks:
- [ ] Install the RIOT toolchain on Linux, plus `clang`/`llvm` for compiling BPF programs.
- [ ] Clone RIOT and pin one release. Record which one in a decision (DEC-002).
- [ ] Build and run `tests/pkg/femto-container` (or a similar example) on `native`.

**Done when:** the example prints a result.

**Decisions to write first:** which RIOT release to pin (DEC-002).

## S2: Read the interpreter (weeks 1–2)

**Goal:** understand exactly where the interpreter loop counts branches and stops.

Tasks:
- [ ] Open the interpreter loop in `src/jumptable.c` (or `interpreter.c` in RIOT's version).
- [ ] Find where the 11 registers and the PC live.
- [ ] Find where `branches_remaining` goes down.
- [ ] Find where it returns an error when it reaches 0.
- [ ] Draw a small diagram of this flow (reuse it in the report).

**Done when:** the diagram is saved in this folder and the three places are written down with file and line numbers.

## S3: Baseline (week 2)

**Goal:** a "before" picture of how stock code behaves.

Tasks:
- [ ] Write a short container (sums 10 numbers).
- [ ] Write a long container (a loop of 1 million).
- [ ] Write a container that calls a helper.
- [ ] Run them on stock code and record results.

**Done when:** results are saved. The long container is expected to abort.

## S4: Pause and save state (weeks 3–4)

**Goal:** the interpreter can stop at a backward branch, save everything, and carry on later.

Tasks:
- [ ] Add a new return code like `FC_YIELD` next to the error code.
- [ ] When the budget hits 0 at a backward branch, save registers, PC and stack into a context struct, then return `FC_YIELD`.
- [ ] Add `resume()` that loads the struct and carries on.

**Test (slice test):** run a container in one go, then again in slices of 1, 7, 100 and random sizes. Results and memory must match exactly.

**Decisions to write first:** where the context struct lives and who owns it; what counts as a "safe point" to pause; whether the stack is copied or kept in place.

## S5: Scheduler (weeks 5–6)

**Goal:** many paused containers take turns.

Tasks:
- [ ] Keep a list of paused containers.
- [ ] Give each one a budget per turn (round-robin to start).

**Test:** 3 containers together give the same results as each one run alone.

**Decisions to write first:** scheduling policy; budget size per turn.

## S6: Worker thread (week 7)

**Goal:** resuming happens in a RIOT thread, safely.

Tasks:
- [ ] Move resume into a RIOT thread.
- [ ] Use a mutex or message queue so the same hook does not start twice while paused.
- [ ] Optional: a timer sets a "please yield" flag that the interpreter checks at backward branches (real preemption).

**Decisions to write first:** mutex or message queue; whether to do the timer flag.

## S7: Cortex-M in Renode (week 8)

**Goal:** the same tests pass on an emulated Cortex-M board.

Tasks:
- [ ] Build for a board RIOT supports in Renode.
- [ ] Run all tests from S3 to S6.
- [ ] Look for alignment faults and stack overflows.

**Decisions to write first:** which board.

## S8: Real hardware (week 9 onward)

**Goal:** real numbers for the report.

Tasks:
- [ ] Run on a board such as the nRF52840 DK.
- [ ] Measure time per instruction.
- [ ] Measure pause and resume cost.
- [ ] Measure RAM per container.
- [ ] Measure how fast an urgent task gets the CPU.

**Decisions to write first:** which board; how each number is measured.

---

## Throughout

- Use a git branch for each step (for example `s4-yield`).
- Run the slice test on every commit once S4 exists.
- Update this file when a step starts or finishes.

## Change history

| Date | Change | Why |
|---|---|---|
| 2026-12-16 | First version of the roadmap | Project start, 64-bit chosen (DEC-001) |
