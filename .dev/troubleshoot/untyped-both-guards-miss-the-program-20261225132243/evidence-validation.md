# Evidence Validation Report (round 1)

Written by the parent on receipt, text as returned by the evidence-validator.

**Report under validation**: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md.draft`
**Timestamp**: 2026-12-25T14:08:08Z
**Verdict**: **FAIL**
**Total citations (Evidence section)**: 19
**Verified**: 18
**Dropped**: 1
**Commands not re-run (by policy)**: 5 (their quoted output was checked against saved files)
**False claims outside the Evidence section**: 2
**Suggested report status**: partial

The diagnosis, the proposed code change and the headline numbers hold up. It fails on one misquoted command and on two "Alternative Fixes Considered" entries that contradict the run's own files.

Path prefixes used below:
- `R` = `/home/coder/workspaces/worktrees/IronClaude/issue-1853`
- `O` = `R/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243`

## Items to drop or correct

| # | Where | Problem | Action |
|---|---|---|---|
| D1 | Evidence 13, the command for the third comparison script (`probe3.py`) | The draft says `timeout 120`. The saved record says it ran with `timeout 550` and wrote to `probe3.out` (`O/tier1-observation.md:56`). The quoted output line itself is correct (`O/probe3.out:93`). | Drop as written. Better: change to `timeout 550`, add the redirect, and validate again. Removing the whole item would also remove 350 of the 613 comparisons. |
| D2 | "Alternative Fixes Considered", first rejected fix (`REPORT.md.draft:120-121`) | See below. | Rewrite from `O/fix-proposals/fix-1.md`, or drop. |
| D3 | Same section, the other rejected fix, "Fix 3" (`:122-123`) | See below. | Rewrite from `O/fix-proposals/fix-3.md`, or drop. |

**D2, three things are wrong:**
- **Source:** the draft credits the quality-engineer analyst. This fix is the first-round (Tier 1) proposal (`O/candidate-fixes.md:7`, `O/fix-proposals/fix-1.md:1`). The quality-engineer's complete card rejects its worktree edit (`O/tier2-quality-engineer-hypothesis.md:129`).
- **Content:** the draft says it only adds the name to the three name tests. It also adds a second flag in the launch guard.
- **Rejection reason:** the draft says it would allow the quoted-message send. It would not. That send stays refused (`O/tier1-hypothesis.md:40`, `O/adversarial/adversarial/debate-transcript.md:37`).
- The second reason given (the worktree guard would start allowing a refused command) is correct.

**D3, three things are wrong:**
- **Source:** the draft credits the security-engineer analyst. This variant was named in the root-cause analyst's card as an option it did not recommend (`O/candidate-fixes.md:9`).
- **"Same measured outcome":** it was never run (`O/fix-proposals/fix-3.md:29`). By reading, its outcome differs: it newly refuses a message that is allowed today.
- **"Behind the chosen fix on every point":** it tied with the chosen fix on the worktree-guard point (`debate-transcript.md:211`).
- The scores 0.7931 and 0.9333 are correct.

## Verified citations

| Evidence item | Type | Location | Verdict |
|---|---|---|---|
| 1 to 7 | file and line | `R/src/superclaude/hooks/scripts/launch-level-guard.sh` lines 546, 554 (and 588), 592, 600, 628, 643, 645 | verified |
| 8, 9 | file and line | `R/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` lines 145, 102 | verified |
| 10, 11 | file and line | `R/src/superclaude/hooks/hooks.json` lines 67 (and 150), 110 | verified |
| 12 | command output | first probe, `O/tier1-observation.md` Run 1; command line matches | verified |
| 14 | command output | `O/probe4.out` | output verified; no saved record of the command line |
| 15 | command output | `O/probe5.out` | output verified; no saved record of this exact command line |
| 16 | command output | `O/probe6.out`; command line matches Run 6 | verified |
| 17 | file and line | `R/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` (the check that uses it is at 1170) | verified |
| 18 | file and line | `R/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1696` | verified |
| 19 | file and line | `R/src/superclaude/hooks/scripts/run-ledger-record.sh:37` | verified |

## Other checks that passed

- **613 comparisons:** 350 + 238 + 15 + 10.
- **127 changed:** 92 + 29 + 6 + 0.
- **Direction:** every changed row read goes from allowed to refused, and all the saved totals show none going the other way.
- **Header date:** 14:06:22Z is earlier than the draft's file time, is not midnight, and matches the start time plus the stated duration of 2619 seconds.
- **Proposed fix:** the line numbers are right. The new variable name is unused and the other one is taken. The scratch copies carry exactly the described edits on lines 584, 600, 628, 645 and 145.
- **Version pins:** the documents state version 6 where the draft says (branch-protection, release-pipeline, freshness-hooks), as does the technical reference at line 230.
- **Tests:** none of the guard tests names `orca-ide` today.
- **Other statements:** the hardening section matches `O/hc-closure.md`, the contract list has 19 rows, and the self-review summary matches `O/self-review.md`.
- **Repository rules:** no violation seen in the draft.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | calibrated scores up to 0.92; the allowed and refused results appear in captured output |
| A2 | skipped | none | none | input absent: diff_path |
| A3 | no | none | none | `REPORT.md.draft:13` against its file time |
| A4 | no | none | none | `REPORT.md.draft:168` says `blocked`, an accepted value |
| A5 | no | none | none | the debate did run (`O/audit.log:33`); no evidence-class line found in the calibration files |
| A6 | no | none | none | the task list has no reference-value column (`O/diagnosability-tasklist.md:17`) |
| A7 | no | none | none | `O/execution-locus.md:4` names a concrete run site |
| A8 | no | none | none | `O/execution-locus.md:6`, same shell, no CI job |
| A9 | no | none | none | no literal reference value to compare |
| A10 | no | none | none | `O/diagnosability-tasklist.md:3` and `:9`, not blocked, one usable route |

No assertion fails.

## Notes (not counted as drops)

- **Status line:** the draft says `success` while its hardening verdict is `blocked`. The report template (`refs/report-template.md:329`) says a blocked verdict may not be shown as plain success. The handoff rules apply that to the next stage's label, so the parent should decide which reading applies.
- **Weak support:** the first follow-up cites Evidence 15 and 18 for names set in the `ORCA_CLI_COMMAND` environment variable, and neither shows that. The claim is true by reading: among the hook scripts, only the run-recording script uses that variable.
- **Unconfirmed:** "The coordinator decided the text stays" (the worktree guard's refusal message). Found only in the draft and `O/remediation-source.md:33`, with no original record.
- **Wording:** "In plain words" says a command is refused when it names `orca-ide` with a word not on the allowed list. A command with no following word, such as `which orca-ide`, is refused too.
- **Display:** the quotes in Evidence 1 and 18 contain backticks, so they will render broken in Markdown. The text itself matches.

**Final verdict: FAIL.** Fix the command in Evidence 13 and the two rejected-fix entries. No assertion fails.

Not done by the validator: no command re-run, calibration report bodies only searched, shells other than bash not checked.

---

# Evidence Validation Report (round 2)

Written by the parent on receipt, text as returned by the evidence-validator.

**Timestamp**: 2026-12-25T14:12:21Z
**Verdict**: **FAIL**, on one false clause in "Follow-up tasks". All Evidence citations pass and the three round-1 problems are fixed.
**Total citations (Evidence section)**: 19
**Verified**: 19
**Dropped**: 0
**Commands not re-run (by policy)**: 5 (their quoted output matches the saved files)
**False claims outside the Evidence section**: 1
**Suggested report status**: partial as the draft stands; success once the clause below is fixed

Short path names: `R` = the repository root, `O` = this output folder.

## The one thing to fix

`REPORT.md.draft:137` says "the variable is read only by the run-recording script". This is false. The variable is `ORCA_CLI_COMMAND`. Python code in the product reads it too:

- `R/src/superclaude/cli/engine/orca.py:106`: `configured = source.get("ORCA_CLI_COMMAND")`
- `R/src/superclaude/cli/engine/worker.py:417`: `orca = out.get("ORCA_CLI_COMMAND")`
- `R/src/superclaude/cli/sweep/probes.py:341`: `return os.environ.get("ORCA_CLI_COMMAND") or ORCA_BINARY_DEFAULT`

The claim is true only for the hook scripts. Replace the clause with: "among the hook scripts, only the run-recording script reads it (`run-ledger-record.sh:38`), by reading". The line that reads the variable is 38; Evidence 19 quotes line 37.

## The three round-1 problems

| Round-1 problem | Result | Checked against |
|---|---|---|
| Wrong time limit in the third comparison command (Evidence 13) | Fixed. Time limit 550, output redirect and last output line all match. | `O/tier1-observation.md:56`, `O/probe3.out:93` |
| First rejected fix misdescribed | Fixed. Source, content, reason and score are correct. | `O/candidate-fixes.md:7`, `O/fix-proposals/fix-1.md`, the debate transcript |
| Other rejected fix misdescribed | Fixed, with one small imprecision below. | `O/fix-proposals/fix-3.md`, `O/tier2-root-cause-analyst-hypothesis.md:28`, `O/adversarial/adversarial/base-selection.md` |

Checks on "Alternative Fixes Considered":
- Scores 0.7604, 0.9333 and 0.7931 match `base-selection.md:95-97` after rounding.
- First fix: `LL_SI` is already used at lines 277, 329, 814, 830, 844 and 849 of the launch guard. The command it would newly allow is refused today (`O/probe6.out:8`).
- Other fix, never run and newly refuses an allowed message: both correct. The message is allowed today (`O/tier1-observation.md:17`).
- Other fix, "did not beat it on any point": correct.

Small imprecision (not counted): `REPORT.md.draft:123` says the other fix "duplicates about 35 lines". The sources say it duplicates or re-indents about 35 lines, because it could also be written as a loop (`fix-3.md:34`).

## Verified citations

| Evidence item | Type | Location | Verdict |
|---|---|---|---|
| 1 to 7 | file and line | launch-level-guard.sh lines 546, 554 (and 588), 592, 600, 628, 643, 645 | verified |
| 8, 9 | file and line | require-orca-worktree-agent.sh lines 145, 102 | verified |
| 10, 11 | file and line | hooks.json lines 67 (and 150), 110 | verified |
| 12 | command output | tier1-observation.md Run 1; command and all five quoted rows match | verified |
| 13 | command output | probe3.out:93 | verified |
| 14 | command output | probe4.out lines 1, 2, 11 | verified |
| 15 | command output | probe5.out lines 1, 3, 7, 15 | verified |
| 16 | command output | probe6.out lines 1, 8, 9; command matches Run 6 | verified |
| 17 | file and line | orca_worktree.py:1022 | verified |
| 18 | file and line | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1696 | verified |
| 19 | file and line | run-ledger-record.sh:37 | verified |

## Dropped citations

None.

## Other changed sentences

- Summary, hardening sentence: supported (`O/hc-closure.md`, `O/remediation-source.md:140`).
- "In plain words": supported by reading (`launch-level-guard.sh:629-633`, `O/probe3.out:28`).
- Grounding Gaps, unsaved command lines of Runs 4 and 5: correct.
- Grounding Gaps, "evidence-validation.md holds both rounds": not true until this round is added to the file.
- Follow-up tasks, coordinator's brief: recorded in `O/remediation-source.md:33`; the pasted brief itself cannot be checked from any file.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | highest calibrated score 0.92; the results appear in captured output |
| A2 | skipped | none | none | input absent: diff_path |
| A3 | no | none | none | `REPORT.md.draft:13` is earlier than the file time |
| A4 | no | none | none | `REPORT.md.draft:170` says `blocked` |
| A5 | no | none | none | the debate ran (`O/audit.log:33`) |
| A6 | no | none | none | `O/diagnosability-tasklist.md:17` has no reference-value column |
| A7 | no | none | none | `O/execution-locus.md:4` |
| A8 | no | none | none | `O/execution-locus.md:6`, same shell, no build job |
| A9 | no | none | none | no single reference value to compare |
| A10 | no | none | none | `O/diagnosability-tasklist.md:3` and `:9` |

## Notes

- The false clause needs only a one-phrase edit, and a recheck of that line is enough.
- The header still says `success` while the hardening verdict is `blocked`; the Summary now says so openly. Not counted.

**Final verdict: FAIL.** 19 citations, 19 verified, 0 dropped, 1 false clause outside the Evidence section.

---

# Parent disposition after round 2

- The false clause was replaced with the validator's own wording, and the line it names (`src/superclaude/hooks/scripts/run-ledger-record.sh:38`) was read by the parent before publication.
- "duplicates about 35 lines" became "duplicates or re-indents about 35 lines".
- No citation was dropped in round 2 and no structural assertion fired in either round. Status after the corrections: success for the diagnosis, with the hardening verdict blocked carried separately.
