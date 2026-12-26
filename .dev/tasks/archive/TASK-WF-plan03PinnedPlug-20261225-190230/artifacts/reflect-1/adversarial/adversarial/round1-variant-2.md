model_observed: claude-sonnet-5-6
## Position summary
Variant 2 is right that the unassigned fresh-install check blocks, and it alone caught that the plan weakens the source's isolation rule. Variant 1 is the better card on the broken opt-out test, test line ranges and proposed fixes, although one of those fixes is wrong.

Short names below: **P** = the plan, **S** = `source.md`, **T** = `tests/cli/test_install_user_setup.py`, **C** = `src/superclaude/cli/install_user_setup.py`. **V1** and **V2** are the two cards.

## Steelman of Variant 1
V1 reads the real code and finds what breaks. It shows that the opt-out test runs to T:323 and fails on that last line, so the plan's cited range `:282-303` (P:105) stops short of it. It gives a concrete fix. It asks whether Claude Code records the pinned commit for a plugin in a subfolder, without which every run updates again (C:462-469, 516-518). It finds documents that will go stale. On the fresh-install check, it fairly says that P:34 discloses it was not run and that the source forbids running it here (S:66).

## Strengths claimed
1. **Fresh-install check (S:66).** No task or named person performs it. P:169 runs only the settings merge, and P:34 pastes that as "the by-hand result". S:90 requires "the result of the by-hand check" to close the issue. I infer that means the fresh install.
2. **Isolation (S:83).** The source requires a temporary `HOME` and all path overrides set before import. P:23 and P:169 only require passing a home argument, and `tests/conftest.py:121-210` does not set `HOME`.
3. **Stated verdict** (V2:12-13).

## Weaknesses in Variant 1
1. It grades the missing fresh-install check non-blocking, although disclosing an omission does not perform the step.
2. It misses the isolation rule.
3. Its filter fix, `and not playwright` without parentheses (V1:33), does not work.
4. Its labels conflict: one row is "Regression" but the summary counts zero (V1:17, 27), and rows marked "Medium" in the text are "LOW" in the table (V1:20-21).

## Concessions
- V2 counts the notice test (selected through "unpinned") as part of the filter defect, but P:105 already allows it to fail.
- It states no fixes.
- It labels every row Drift and MEDIUM while its machine-readable block says MAJOR.
- It calls the broken test "Missing". "Decision" (an acceptance check must change) fits better, since S:80 does not name that test edit.
- It misses the stale documents (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2075`, `docs/designs/issue-watcher.md:106`) and the recorded-commit question. All three points are real.

## Per-point positions
- **S-001 (verdict line):** Variant 2, because it states FAIL plainly; Note.
- **S-002 (labels and fixes):** Variant 1, because it gives fixes, despite its label conflicts; Note.
- **C-001 (fresh-install check):** Variant 2, because a source-named acceptance check has no performer; **Blocking (Missing)**.
- **C-002 (isolation):** Variant 2, because correcting P:23 changes a required behaviour; **Blocking (Decision)**. It is not a Safety finding, since no planned step reaches the real home.
- **C-003 (review method):** QUALIFY, because code reading and requirement matching each found things the other missed; no finding.
- **X-001 (does the unassigned check block):** Variant 2; **Blocking (Missing)**.
- **X-002 (extent of the filter defect):** Variant 1, because only the browser test makes the check unpassable; **Blocking (Decision)**.
- **A-001 (shared assumption):** ACCEPT; **Blocking (Decision)**. Case 0 sets only the old Ponytail key to false (T:287). The new key is then added as true, because its old key is absent (C:266-271). T:309-311 switches off only TypeSafe. C:474-478 therefore writes the catalogue folder, and T:323 fails.

## Extra points
**E1.** The calibrator is right. Without parentheses, `and not playwright` applies only to `skill_creator`, so `pin` still selects the browser test. Use:

`-k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"`

It still needs the opt-out test fix, and the notice test stays allowed to fail.

**E2.** P:34 does omit naming the safety tests. I grade it **Medium**, not Blocking. S:87's duty applies when a shared file writer or the shared program-starting function is edited, and the planned edits touch neither. P:31 runs the tests anyway and seems to treat the rule as applying, so add their names to P:34.

**E3.** At import time, no: C:40-74 holds only constants, and C's two local imports read no home at import. With a home passed explicitly, yes:
- C:563-566 reads `PLAYWRIGHT_BROWSERS_PATH` and `XDG_CACHE_HOME`.
- C:321-327 and C:359-365 start Orca with the inherited environment, including the real `HOME`.
- C:533-534 and C:599 replace `HOME` but pass other variables through.

The planned tests replace program calls (P:63), and the browser fixture clears both variables (T:1122-1123). The by-hand merge (C:243-307) reads none of them. So V2's finding holds as a rule gap, not as a demonstrated exposure.

Not checked: I ran nothing, and I did not check import-time behaviour in the rest of the `superclaude.cli` package. The main risk is that the reading of "by-hand check" in S:90 is my inference.
