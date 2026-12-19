# Hypothesis: line 9 of the record keeps the runbook's unfiltered `ps -o args= -p <pid>` example, which prints the whole argv and so contradicts the record's own filtered-only method

**Agent**: root-cause-analyst (inline orchestrator formation, bypass of the worker spawn recorded in tier1-observation.md)
**Tier**: 1
**Timestamp**: 2026-12-02T06:26:30Z
**Cause class**: Copied text that was safe in its source context but contradicts the new document's own rule
**Claim class**: `runtime_behavior`: the claim depends on what the `ps` primitive prints
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: not_applicable

## Claim

Task 1 of the plan told the executor to copy the verdict list of runbook section 14.1.2 into the record, so line 9 of `docs/designs/issue-watcher-live-test.md` is byte-identical to line 700 of `docs/designs/issue-watcher-setup.md`, including the example "(for example `ps -o args= -p <pid>`)". That example is a bare `ps` with no filter, which prints the complete argument list of the process, including a `--settings` value when the process has one. The record's method section (lines 26 to 34) says the process read is filtered and never prints the argv, so a reader following line 9's example instead of the method would do the thing the record tells them not to do. The defect is wording only: nothing in the PR runs the example.

## Evidence

- `docs/designs/issue-watcher-live-test.md:9`: "`bypass (at launch)`: the argv of the live `claude` process (for example `ps -o args= -p <pid>`) holds the token ..." (read in full, 284 bytes).
- `docs/designs/issue-watcher-setup.md:700` holds the same 284-byte line (`cmp` of the two lines printed no difference, tier1-observation.md Observation 2).
- Command: `perl -e "sleep 3" demo-arg-one demo-arg-two=demo-value & ps -o args= -p $!` printed `perl -e sleep 3 demo-arg-one demo-arg-two=demo-value`: every argument is printed (tier1-observation.md, Observation 4).
- Command: the same `ps` piped through `tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions'` printed only `0`: the filtered form prints a count, not the argv (same observation).
- `docs/designs/issue-watcher-live-test.md:26` and `:32`: "It prints one line per process ... and never the argv" and "The `ps` output is consumed inside the command and never reaches the terminal."
- A Grep of the whole record for `ps -o`, `ps -ef`, `ps aux`, `args=`, `/proc/`, `pgrep -a` found only lines 9, 29 and 42. Line 29 is the filtered loop and line 42 elides the settings value as `{...}`. So line 9 is the only unfiltered argv read in the record.

## Proposed Fix

Replace only the parenthetical on line 9. Change "(for example `ps -o args= -p <pid>`)" to "(read with the filtered loop below, which prints counts and never the argv)". The five verdict names, the token names and the rest of the sentence stay as they are.

- `docs/designs/issue-watcher-live-test.md` line 9 (the only file to change in this PR)
- Not in this PR: `docs/designs/issue-watcher-setup.md` line 700 holds the same example at its source. It is outside this PR's scope, so list it as a follow-up for the runbook owner.

Test that proves the fix: after the edit, `grep -nE 'ps -o args=' docs/designs/issue-watcher-live-test.md` prints only the line holding the filtered loop (line 29), and `grep -c 'bypass (at launch)' docs/designs/issue-watcher-live-test.md` is still 1 and the token checks of the plan (`--(allow-)?dangerously-skip-permissions=`, the settings JSON check and the secret-shape check) still print nothing.

## Confidence

Self-reported confidence: 0.9

Per-dimension self-assessment:
- Evidence grounding: 1.0: every claim cites a line I read or a command output.
- Runtime check: 1.0: executed reproducer with captured output on a throwaway process.
- Symptom coverage: 1.0: the reviewer's claim (bare `ps` printing the whole argv) is reproduced and its location confirmed.
- Reproducibility fit: 1.0: the command is deterministic.
- Fix directness: 1.0: one parenthetical on one line.
- Domain coherence: 0.5: whether the example is a real exposure for this PR is a judgment, because the text is copied from the runbook and is a definition, not a command the PR runs.

## Risks

The edit makes line 9 differ from runbook line 700, so a later reader who diffs the two will see one intentional difference. No acceptance check of the plan compares line 9 with the runbook (the checks compare the five names and the never-list sentence).

## If I'm wrong, it's probably because...

The reviewer's point may be judged a style preference, because the example is a definition quoted from the runbook and not an instruction this PR gives; in that case the right output is a runbook follow-up, not an edit here.

## Falsification standard

If `grep -nE 'ps -o args=' docs/designs/issue-watcher-live-test.md` after the edit still prints line 9, or if any of the plan's token or secret checks print a line, the fix is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`: what `ps -o args=` prints.
- **Evidence class**: `runtime_repro`: executed reproducer, output in tier1-observation.md Observation 4.
- **Runtime check performed?**: yes
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).
