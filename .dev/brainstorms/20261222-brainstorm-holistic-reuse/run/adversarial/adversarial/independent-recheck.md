# Recheck of the two blocking findings

## In plain words

Background: The first independent check (`independent-check.md`) found two blocking defects in the merged requirements (`../merged-output.md`, called M below): a false statement about the installed issue skill, and a scorer definition that could not score the old arm. The merge was corrected once (`merge-log.md`, "Correction pass 1"). This file checks only those two findings and whether the correction broke anything else. Medium findings and notes were not re-reviewed.
What each answer does: No answer needed.
Risks: None new found. The precondition in section 3.2 is a requirement on the installed issue skill, not a fix to it; until the installed copy is updated, the neighbourhood step either does not run on it or must use the number-and-kind-only adapter, as M now says.

## Blocking 1 (installed issue route): FIXED

Checked against M, the repository and the installed copy, read today.

- **Both diffs verified by me, not taken from the log.** `src/superclaude/skills/sc-issue-protocol/refs/create.md:34` says the existing issue's quote "is never kept"; `~/.claude/skills/sc-issue-protocol/refs/create.md:34` says a ruling "keeps its two quotes". In `merge_related_issues.py` the installed `_rebuilt_row` (lines 97-105) returns `new, old` for the four quoted kinds; the repository copy (lines 101-109) returns the new quote and a fixed `-` for the existing-issue cell, and its note names issue 1080. The installed note (lines 29-33) admits that a kept quote can carry an instruction to workers. The two skill folders also differ in other files (`SKILL.md`, `refs/chains.md`, `claim.md`, `labels.md`, `prepare.md`); M claims only the two diffs it names.
- **M states it as a fact with both paths.** Section 3.2, "Precondition (FACT)" (`merged-output.md:130`): repository copy `refs/create.md:34` and `scripts/merge_related_issues.py:19-24` never keeps the existing quote (issue 1080); installed copy `refs/create.md:34` and `scripts/merge_related_issues.py:97-105`, note `:27-33`, keeps both. These line numbers match what I read.
- **Explicit precondition and alternative.** Same bullet: the installed issue skill must carry the issue 1080 fix, or the adapter reads only the issue number and the ruling kind and never the quote cells; otherwise other people's text can reach general agents with a shell.
- **"Run unchanged" removed.** Line 131 now says the waves run "as they are in the version in use (see the precondition above; they are not edited by this change)".
- **Acceptance check is version-aware.** Line 137: the check is made against the version in use; per-group replies carry both quotes; the merged file carries exactly one quote; an installed copy that keeps the existing quote fails it, coverage is recorded as `skipped`, unless the adapter reads only number and kind. Line 138 adds a test: a fixture against an installed skill without the fix must fail the check.
- **Part (k) item 8** (line 507) records that the installed skill lags the repository copy and claims only the two diffs. Accurate.
- **Isolation sentence** (line 132, "no model with Bash reads raw issue text") is about raw issue text, which holds for both copies (`create.md:22`); it no longer stands in for the merged-file claim.

## Blocking 2 (S1 reads only disposition rows): FIXED

- **S1 scope.** Section 4.4 opening (`merged-output.md:254`): the judge scorers S1 and S4 read the whole converted document for both arms, with the reason that arm A writes no `## Reuse decisions` table. The S1 row (line 258) says "Reads the whole converted document, for both arms", and gates "for arm B through `chain_traced`".
- **Rule moved to arm-B attribution.** Line 254 assigns "disposition rows only, a pointer fails" to `required_design_traced` and `chain_traced`. Section 3.4 Tests (line 156) says the same and adds that S1 reads the whole document (section 4.4).
- **All places agree.** A search of M for "S1 reads", "Reads only", "only disposition" and "disposition rows" finds only: line 156 (corrected), line 254 (corrected), line 153 (the Wave 3 check on `merged-requirements.md`, a post-merge check of arm B, not S1) and line 441 (the answer table, a disposition row per design). Section 4.1 (line 209, `chain_traced` ends in a disposition row, applying to arm B) and section 4.6 (line 283, case 1: B passes S1, S2, S4 and `chain_traced`; A at most 1 of 5) need no change: A is scored on S1 by the whole-document judge, B additionally needs the chain. The numbers in 4.6 are unchanged.

## New blocking defects from the correction

None found. I looked for: a contradiction between the new precondition and `create.md:22` (none; different claims), a changed number or threshold (none; 4.6, the 4.4 scorer list and the production inventory read as before), a lost test (the old tests remain; one added), and a conflict between "coverage recorded as `skipped`" and the failure-handling bullet (consistent: both use `quality_tier: skipped`). The precondition adds a dependency on the installed skill that the section 2 change list does not mention; that is a completeness note at most, since it needs no new production file.

Verdict: PASS
