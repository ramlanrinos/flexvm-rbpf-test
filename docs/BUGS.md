# Bugs and fixes

Write a bug here as soon as you find it, even before you know the cause. Fill in the cause and fix when you have them.

Status words: `Open` · `Investigating` · `Fixed` · `Won't fix` (say why)

## Index

| ID | Title | Status | Found | Fixed | Step |
|---|---|---|---|---|---|
| | No bugs yet | | | | |

---

## Template (copy this for a new bug)

```
## BUG-xxx: <short title, what goes wrong>

- **Status:** Open
- **Found:** YYYY-MM-DD, by <name>
- **Step:** Sx
- **Where:** board (native / Renode / nRF52840), file and function if known

**What happens:** What did you see? Paste the error or wrong output.

**What should happen:**

**How to make it happen again:**
1.
2.

**Cause:** (fill in when known) Why did it happen?

**Fix:** (fill in when fixed) What did we change? Commit link or hash.

**How we checked the fix:** Which test now passes? Did the slice test pass?

**Lesson:** (optional) Anything worth putting in the report.
```

### A simple example of a filled-in bug

> **BUG-000 (example only): Resume gives the wrong sum when slice size is 1**
> - **What happens:** Summing 10 numbers in one go gives 55. With slices of 1 it gives 45.
> - **Cause:** On pause we saved the PC of the branch, but the branch had already moved the PC, so one loop step was skipped.
> - **Fix:** Save the PC before the branch runs. Commit `abc1234`.
> - **How we checked:** Slice test passes for sizes 1, 7, 100 and random.
