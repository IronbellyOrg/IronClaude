# Round 2 rebuttal: advocate for Variant 1 (analyzer persona)

## Response to criticisms
1. **The narrow "nothing calls it" test should be Blocking.** Strongest form: the plan names that test as the proof of "Not switched on" (plan lines 22 and 135), so repairing it changes a named acceptance check, whether or not a caller exists today. I concede. The merged review should ask for the search to cover `scripts/` and `.github/` too, while still allowing the files that define the command.
2. **"Cannot fail as described" is stronger than an unrun claim supports.** Strongest form: whether `git status` rewrites the index (git's record of tracked files) depends on file timestamps, and nobody ran it. I concede the wording: a freshly built test repository might trigger a rewrite by chance. The defect stands as "no listed case is guaranteed to fail when the protection is removed" (plan lines 66 and 70, source line 62), still Blocking (Decision).
3. **Decision alone is the basis, and Variant 1 labelled the start check two ways.** Strongest form: a check that looks at the wrong copy does not itself destroy data, and one finding should carry one reason. I concede this for the start check: label it Decision. For the engine lock I keep Safety as well, because code changes under a job that may be running. The grade is Blocking either way.
4. **Variant 2 is better on the engine lock (C-001).** Strongest form: its reason follows directly from the named safeguard and from `worker.py:556-562`. The mechanism is the same in both. Variant 2 took the schedule from a review artifact (`coverage-matrix.md:77`), while Variant 1 cites the primary record (`sweep-engine-runbook.md:38`), so I hold "both agree".
5. **Variant 2 is better on the start check (C-003) because it reaches the tests.** Strongest form: an injected or patched check proves exit handling only. Variant 1 says the same thing: "No test runs the default check against broken code" (variant-1-original.md line 26). This is a tie.
6. **Variant 2 separates two index-check failures (C-004).** Strongest form: the one-word count fails on its own, without any git experiment. Variant 2 states this more cleanly, but Variant 1 F5 also says the count "proves only that the word appears". Same finding.

## Updated assessment of Variant 2
- Variant 2 is accurate on almost everything it claims, and its defence of the caller-test grade is correct.
- It now concedes that it missed the merge killed part way, the branch switch during the lock wait, the two outcomes of a fetch timeout and the second stale document. Its findings remain a subset of Variant 1's, apart from the higher caller-test grade and the classification table.
- Its concession that the ledger sentence is wrong goes too far (see X-002 below). Its original verdict on that sentence was right.
- Variant 1 should stay the base of the merged review, with the corrections listed here.

## New evidence
1. `docs/developer-guide/sweep-engine-runbook.md:30` records that the scheduled ledger line was changed on 2026-12-15 to run `/home/coder/.aidev/engine-venv/bin/superclaude sweep ledger`: the full rebuild, not `--add` (which appends one run), from a separate frozen build and not from the Coordinator checkout. It also says a restart puts `/usr/local/bin/superclaude` back. This contradicts `analyze-coordinator-ensure.md:15`, on which Variant 1 F9 rested. The live schedule was not read.
2. So only the engine job is recorded as running the Coordinator checkout's code (runbook line 38), and that line says the arrangement is for a trial planned until 2027-01-06. The command must not hard-code either the scanned folder or the install.
3. `src/superclaude/cli/sweep/probes.py:470-478` shows that the git helper the plan copies uses a 10 second limit with `subprocess.run`, which force-kills git when it expires. A builder following plan line 62 would likely apply that limit to the merge too.
4. A correction against Variant 1 and my Round 1 statement: source line 75 asks for the previous commit when the new code no longer starts, not when a merge is killed. The killed-merge finding rests on source line 76 and plan lines 45, 62 and 126, and stays Blocking (Safety).
5. A second correction: a `--add` call that times out does not lose the run for good. The hook logs the failure and the next rebuild picks the run up (`run-ledger-record.sh:14-17`, `docs/user-guide/run-ledger.md:49`). Variant 1's "fail to record a run" should read "record it late".

## X-002: what is true, and what the merged review should say
- **Scheduled rebuild:** `ledger.py:802-805` reads the old ledger and calls Orca (the tool that manages the agent sessions) with no lock. Only `ledger.py:811-813` locks, to re-read, merge and write. An update holding the lock does not stop the job working; it only delays the final write, and after 10 seconds the job exits 3 and keeps the old file.
- **`--add` path:** `ledger.py:697-719` holds the lock for the whole read and write. An update holding it does keep this call out, and after 10 seconds the call exits 3 (`ledger.py:798-799`, limit at `engine/state.py:25`).
- **Verdict:** plan line 45 says "the run-ledger job", and the job is the rebuild (runbook line 30, `run-ledger.md:30`). The sentence is true. `--add` is a call made by a hook, not the job.
- **Merged review:** drop the claim that the sentence is wrong. Keep one Note: the "Limits" text could add that a `--add` call made during a slow update can time out and is picked up by the next rebuild.

## Final position per diff point
| Id | Better position | Reason |
|---|---|---|
| S-001 | Variant 2 | Its table classifies each finding, although its severity column must be fixed to match its text. |
| C-001 | both agree | Same defect and same test weakness; Variant 1 supplies the stronger schedule source. |
| C-002 | both agree | Plan line 62 rejects the `-c` that plan line 96 puts first. |
| C-003 | both agree | Both show the default check is not tied to the updated code and that no test proves it is. |
| C-004 | both agree | Both show the word count and the listed setups cannot prove the index is left alone. |
| C-005 | Variant 2 | The test is the named proof of a named boundary. |
| C-006 | Variant 1 | It also catches `docs/user-guide/cli-groups.md:119` and the exit-code list at line 129. |
| C-007 | Variant 2 | The sentence is true of the scheduled job; the delayed `--add` record is only a Note. |
| X-001 | Variant 2 | The right grade is Blocking (Decision). |
| X-002 | Variant 2 (original card) | The line 45 sentence is sound for the job it names; Variant 1 F9's charge against it is withdrawn. |
| A-001 | REJECT | Locking the scanned folder is not a complete repair: the command is not told that folder, the `--workspace` job form has no single lock (`engine/workspace.py:4-7`), and a caller's state folder may differ from the scheduled job's (`engine/state.py:138-139`). |
| A-002 | QUALIFY | A checkout-local Python is recorded only for the engine job, so the command must be told or find the interpreter, confirm the imported code is inside the checkout, and say when it cannot. |
