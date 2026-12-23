review: 2 of 4
verdict: FAIL

Saved by the coordinator session from the returned text of the re-reviewer (agent abe168a52e6042eb1, claude-gw-tier1a). The first pass of this review graded F1 a Note (wording). After the coordinator's order (no typed branch literal in shipped text or scripts, protected names from the single branch configuration or an existing shared protection source) and a fresh check of the repository, the same reviewer re-graded F1 as blocking. This file holds the re-graded report.

## Step 1: evidence block (changed sentences only; the slug line on line 6 is left out)

- L24. BEFORE: "name the two protected branches" / AFTER: "name the three protected names, master, main and integration"; "a branch named by a role of the roles file, or the unquoted word main"; "(the typed-name test does not match unquoted prose; a role-only rule also refuses the staging branch, which is deliberate)"
- L29. BEFORE: "appears only in `refs/capture.md` of the creator" / AFTER: "is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none"
- L89. BEFORE: "a named branch that no role names, else" / AFTER: "and that is not the unquoted word main, else"
- L94. BEFORE: "for the two protected branch names and for `origin/` followed by a literal name" / AFTER: "The script types no branch name: none in backticks, none after `origin/`, `refs/heads/`, `--base` or `--base-branch` (the bare word main is allowed in the refusal pattern)"
- L95. BEFORE: "each of the three roles and on a detached HEAD" / AFTER: "on a branch named main, and on a detached HEAD"
- L134. BEFORE: "refuses a branch named by any role, and prints" / AFTER: "refuses a branch named by any role or named main"
- L152, L202, L216, L233. BEFORE: the role-only phrases / AFTER: each adds "or the unquoted word main" (L202: "and that is not the unquoted word main")
- L155. BEFORE: "none in any other file of the creator folder written so far" / AFTER: "none in `scripts/creator.sh`; the only other holders are" the two templates
- L168. BEFORE: "Installed text names branch roles, not branch names" / AFTER: "Installed text never types a branch name (in backticks, after `origin/` or `refs/heads/`, or after `--base`)"
- L266. BEFORE: "none elsewhere, no pause pattern" / AFTER: "or `refs/submit.md`, and no pause pattern in those four"
- L279. BEFORE: "not typed constants." / AFTER: "except the case for the word main"
- L296. BEFORE: "Every named test exists and passes; each person-edit case stops" / AFTER: "each of the three `test_person_edit_to_...` tests whose row names a stop"; the fourth test "prints `build-check: ok`, resumes with no pause"
- L311. BEFORE: "exists and passes offline; the fake" / AFTER: "passes offline, and each asserts the outcome its row"

## Prior blocking findings (unchanged)

- **B1: resolved.** The L155, L29 and L266 changes name the two template holders of the marker (spec lines 1659 and 1994) and scope G6 to the four files of spec line 758, so both checks can pass.
- **B2: resolved.** The L296 change names the three stopping tests (spec rows 883 to 885), gives the fourth test `build-check: ok` (spec 886) and states the told-apart outcomes (spec 848). L311 adds the per-row outcome clause.
- **B3: resolved.** All eleven fix lines now refuse a branch named main. How the name main is obtained is F1 below; it is a new defect, not B3 coming back.

## New findings

### F1. Blocking (Decision), origin=changed: re-graded from a Note

My first pass graded this as wording only. Checking the text and the repository changed that:

1. L24 opens "branch names are not typed in installed text", then has installed text type main. Its stated reason, "(the typed-name test does not match unquoted prose ...)", shows only that the scan misses the word, not that the rule is met. That is an unsupported reason for a named decision.
2. The L94 acceptance check says "The script types no branch name", then "(the bare word main is allowed in the refusal pattern)". The check passes while `creator.sh` carries a literal branch name.
3. A shared source already exists:
   - `PROTECTED_BRANCHES = ("master", "main", "integration", "staging")` at `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py:36`.
   - `refs/safety.md:3` of the same skill calls `vcs_rules.py` "the single source".
   - Both files are safety-floor files that `tests/identity/test_no_typed_names.py` allows, through `_FLOORS` in `tests/identity/test_github_files_and_floors.py:22-27`.
   - `vcs.py:290-291` reports `protected` with the reason `protected-name`.

   The plan makes `creator.sh` keep a second copy of main outside that floor, and the two copies can drift apart.
4. Scope check: `tests/identity/test_roles_file.py:27-29` requires exactly the keys development, staging and release. Adding a key would edit a tenth existing file, outside the L20 scope, and would fail that test. Reading `vcs_rules.py` is a read, so it stays within scope.

The coordinator's reading needs one correction. L168 limits "types" to the four forms the test catches, so the creator's text does not literally break L168. The conflict is with L24's first sentence and L94's first clause. L168 still needs aligning, because it would teach generated skills the same gap.

Spec check: spec lines 197, 281 and 293 refuse master, main and integration, and spec 835 has a case for main. All three names are in `PROTECTED_BRANCHES`, so reading it keeps every refusal the spec requires.

Consequence: following the plan ships a hardcoded protected name in `creator.sh` and in four shipped files, and the L94 check certifies it.

Affected actions: the preflight and push-check refusals (Tasks 4 and 7), the acceptance lines L94, L95 and L279, the shipped phrases (Tasks 8, 9, 11, 12 and 13), and the G5/G13 tests that pin the adapted text (L24).

**Repair** (Edit tool only, on a revised copy of the plan, never in place):
- **L24:** remove the main phrase and its test-misses reason. Say that protected names beyond the three roles come from the shared protected-name source (`PROTECTED_BRANCHES`, or the `protected` result of `vcs.py preflight`). Read it installed copy first and project copy second, as Task 7 does for `remediate.py`, with no `src/superclaude/` path (L29). Say that the roles file gains no key (scope check above). Name the stop when the source cannot be read. Keep the staging refusal marked deliberate, and mark the `origin-head-target` refusal deliberate too if the `vcs.py preflight` result is used.
- **L89 and L134:** refuse a branch named by a role or listed in that source.
- **L152, L202, L216 and L233:** the shipped phrase names the roles file and the shared protected list in words, with no branch name typed.
- **L168:** state the rule without limiting it to the forms the test catches; the test stays the check.
- **Acceptance L94:** drop the allowance for main. Check that `creator.sh` holds no branch name in any form and reads the extra names from the shared source, and that `tests/identity/test_no_typed_names.py` passes unchanged.
- **Acceptance L95:** the throwaway repository carries a copy of the shared source beside the roles file, and a branch named main is still refused with `E-SKC-BRANCH`.
- **Acceptance L279:** the harness copies the shared source. The test may still type main as a case value (L24 lets test files name branches), but the expected refusal must come from the shared source.
- **Not allowed:** a new key in the roles file, any edit of the typed-name test, or an edit of the reviewed package in place.

## Follow-up candidates

- Prior M1, M2, M3, N1, N2 and N3 are unchanged; the revision did not make any of them worse.
- Refusing the staging branch is recorded as deliberate at L24; it is an approved addition beyond the spec, not a deviation.

## What I covered

- All 18 changed hunks and the three prior blockers, checked against the AFTER text only.
- Spec lines 197, 281, 293, 758, 835, 848, 883 to 886, 1659 and 1994.
- `.github/branch-roles.conf`, `test_no_typed_names.py`, `test_roles_file.py`, `test_github_files_and_floors.py` (the `_FLOORS` list), `vcs_rules.py`, `vcs.py` (lines 250 to 329) and `safety.md`.
- Self-check: every BEFORE quote was found in the baseline and every AFTER quote and anchor in the candidate.

There is no scoped PASS line, because one blocking finding is open.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "(the bare word main is allowed in the refusal pattern)", "anchor2": "(the typed-name test does not match unquoted prose; a role-only rule also refuses the staging branch, which is deliberate)", "refs": ["Task 4", "Task 7", "Task 8", "Task 9", "Task 11", "Task 12", "Task 13", "Task 16", "L24", "L94", "L95", "L279"], "claim": "The plan has creator.sh and shipped text type the protected name main because the scan misses it, which contradicts L24's own rule, lets the L94 check pass with a literal present, and duplicates the shared PROTECTED_BRANCHES source."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
```

Not checked: whether `vcs.py preflight` runs cleanly inside the rehearsal's temporary repository, and unchanged plan text outside the hunks. The reviewer ran no commands.

reviewer_model_self_report: claude-gw-tier1a[1m]
