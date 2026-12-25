# Self-review of the merged fix proposal

Source: troubleshoot-analyst, lens self-review, returned 2026-12-25 about 14:04Z. Written by the parent on receipt, text as returned.

Verdict: FAIL

No Blocking finding. The proposed code edit stands as written, and I could not construct a refused-to-allowed command in either guard. The FAIL rests on two Medium corrections to the test plan only.

Findings:

1. **Medium: two rows in the "stay refused" list are allowed today, by my reading.**
   - The test plan (merged-output.md:70) lists `orca worktree create() orca-ide status` "and its `--agent` and `--help` endings" as refused before and after.
   - Only the bare row was measured (tier1-observation.md Run 2 row 1, probe4.out:7 `old=2 new=2`).
   - Trace of `orca worktree create() orca-ide status --agent` in today's worktree guard (require-orca-worktree-agent.sh):
     - Line 234: the empty `()` sets `need` back to 1 without calling `fin`, so the collection stays pending.
     - Line 145: `orca-ide` does not reset it.
     - Line 117: `status` and `--agent` are tracked, and line 95 sets `hasagent`.
     - Line 102: `!hasagent[o]` is false, so nothing is printed and the exit code is 0.
   - `--help` takes the same route through line 96.
   - After the fix the new clause is false while a collection is pending, so both rows stay allowed. The owner's limit is not touched.
   - Consequence: a test asserting refusal fails before and after. Measure both rows on today's script first; if they are allowed, drop them from the refused list and do not pin them (same reason as merged-output.md:75).

2. **Medium: no row protects the "once `orca`, always `orca`" behaviour of the new variable `LL_PN`.**
   - `LL_PN` picks the program name in the line-645 pattern. The three quoted-message rows end with an `orca` word, so a "last word wins" slip (`LL_PN=$b`) would still pass them.
   - Missing row: `orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"`.
   - It is refused today: the `orca` word sets `LL_SA` at line 628, and the line-645 pattern demands `orca` first.
   - It is refused under the proposal: `LL_PN` becomes `orca` and never goes back.
   - It would be allowed under the slip. The probe3.py corpus (lines 35-41, 52-57) does not hold it.
   - Consequence: one more "stay refused" row, plus a two-call row with both names in each order. No code change.

3. **Note: a search-and-replace of "version: 6" would hit the wrong files.**
   - The pre-push hook stamp is also 6 and must stay: `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`, `orca_worktree.py:1023`, `tests/cli/test_install_hooks.py:1210`.
   - Pins the proposal does not name: `tests/hooks/test_launch_level_guard.py:267`, and `tests/skills/test_issue_orca_worktree.py:1491` and `:2314-2338`.
   - Consequence: the implementation plan lists these explicitly.

4. **Note: "Version line `:10`" is ambiguous.** It sits under the worktree guard bullet (merged-output.md:32), but only the launch guard has a version line. Consequence: wording only.

5. **Note: the refusal code can change for commands that are already refused.** `ESCAPE` comes before `UNKNOWN`, `PUSH` and `COMMIT` in the loop at launch-level-guard.sh:947, so `git commit -m x; orca-ide agent launch` moves from LL-COMMIT to LL-ESCAPE. No existing test names `orca-ide` (grep of tests/hooks: 0 hits). Consequence: none for the owner's limit.

Answers to the four questions:

1. **Tests.** The plan has fail-first rows (probe3.out:6, 13, 85 go `old=0 new=2`) and stay-refused rows. Findings 1 and 2 are the gaps.

2. **Edge cases.** I found no refused-to-allowed command.
   - **Launch guard, classes only added:** the only edits to the classes are appends (514, 627-632, 678), and every class at every level either refuses or passes at 947-971. A new `orca-ide` word can therefore only add a refusal. `LL_W1` and `LL_W2` are read only inside the arm, and later loops set `j` afresh.
   - **Send under both names:** any `orca` send sets `LL_PN=orca`, so line 645 is today's text. If only `orca-ide` sends exist, today's script skips the check entirely.
   - **Repeated words:** `LL_PN` only ever moves from `orca-ide` to `orca`.
   - **Hyphen at line 645:** it sits outside any bracket list, so it is a literal character. The capture groups keep their numbers, so `BASH_REMATCH[3]` at line 650 is unchanged.
   - **Shell options:** line 14 is `set -u -o pipefail`, with no `-e`, so a false `[ "$b" = orca ] &&` cannot end the script. `LL_PN` is set at 584 in the same branch as 645.
   - **Worktree guard, collection pending:** the clause is false and the script is byte-for-byte today's.
   - **Worktree guard, nothing pending:** today's script cannot refuse until a later `orca` or `$` word, whose full reset is unchanged. Line 117 returns either way, so `isorca` steers nothing else.

3. **Requirements.**
   - **REQ-1853001:** recognition and "nothing refused becomes allowed" are met by reading plus Runs 3 and 4. The explanation of why quoted words count (line 546 deletes quotes before the word scan) and the intended policy are left for the diagnosis report.
   - **REQ-1853005:** version, claim-time check and plugin copies are named. The pull request notice and "stage no `.claude/`" are left for implementation.
   - **REQ-1853006:** left for the diagnosis report.
   - **REQ-1853007:** planned, subject to findings 1 and 2.
   - **REQ-1853008:** left for implementation. The "no refused case became allowed" evidence exists (probe3.out:93, probe4.out:11).
   - **REQ-1853009:** planned, including the stale-6 claim-check case.
   - None is unmet.

4. **Follow-up, tracked separately.**
   - The empty `()` hole in the worktree guard, which exists today for two `orca` calls and for the `--agent` ending in finding 1.
   - Other spellings of the program name (upper case, renamed copy, `bash -c`, `eval`, `xargs`).
   - The asymmetry where `orca-ide` stays stricter than `orca` for quoted bodies.
   - The worktree guard has no version stamp, so the claim-time check cannot see a stale copy of it.
   - The worktree guard's header comments (lines 30, 92) still say only `orca`.

Checked:
- adversarial/merged-output.md (all).
- src/superclaude/hooks/scripts/launch-level-guard.sh lines 495-694 and 858-977, against the scratch copy lines 495-699. They differ only at 584, 600, 628 and 645, matching the proposal. Every `orca` in the file was grepped: the name test is only at 600 and 645.
- src/superclaude/hooks/scripts/require-orca-worktree-agent.sh lines 70-358, against the scratch copy. They differ only at line 145.
- tier1-observation.md (Runs 1 to 4), probe3.out, probe4.out and the probe3.py corpus builder, in the same folder.
- .dev/issues/1853/criteria.md.
- Version pins across `*.py` and `*.sh`.

Not checked:
- Nothing was run. Findings 1 and 2 are traces by reading and need a captured exit code.
- Scratch and real launch guard outside lines 495-699 (only grepped for `LL_PN`, `orca-ide` and the version line, which is still 6 in scratch).
- Lines 1-69 of the worktree guard, the plugin copies, probe.py, probe2.py, probe4.py, the test files' contents, the documents that state the version, and the three tier-2 hypothesis files.
- Shells other than bash.

## Parent mapping

Raw verdict FAIL with no Blocking finding. Under the merge-sanity mapping this is not a blocker: the run continues. Findings 1 and 2 are measured in Run 6 and carried into the remediation source as test-plan corrections.
