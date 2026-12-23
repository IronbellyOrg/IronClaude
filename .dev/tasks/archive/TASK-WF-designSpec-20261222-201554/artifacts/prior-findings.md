review: 3 of 4
verdict: FAIL (one blocking finding is open, and it is new)

Saved by the coordinator session from the returned text of the re-reviewer (agent a1bfb21c2cc233aa1, claude-gw-tier1b). Baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261222-195704/TASK-WF-designSpec-20261222-195704.md`. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-200838/TASK-WF-designSpec-20261222-200838.md`. The full changed-line evidence is in `re-review-2-diff.txt` beside this file.

Prior blocker F1 is resolved. The L94 repair that closed it brings in a new check that cannot pass as written (F2).

## Step 1: evidence block

The reviewer used the coordinator's `diff -w` output (`re-review-2-diff.txt`). The `<` lines are BASELINE and the `>` lines are CANDIDATE. Changed sentences only; L6 only changes the slug.

**L24 (Constraints, base adaptation 1)**
- BEFORE: the spec lines that name "the three protected names, master, main and integration"; `"a branch named by a role of the roles file, or the unquoted word main" for the protected-branch refusal (the typed-name test does not match unquoted prose; a role-only rule also refuses the staging branch, which is deliberate)`; `and the rehearsal repository carries a copy of the roles file.`
- AFTER: the spec lines "that name the three protected names, `origin/<name>` and `--base <name>`"; `"a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate)`; `and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.`

**L89 (Task 4, `creator.sh` preflight)**
- BEFORE: `a readable roles file with the three roles, else E-SKC-NOT-IRONCLAUDE; a named branch that no role names and that is not the unquoted word main, else E-SKC-BRANCH`
- AFTER: `a readable roles file with the three roles and a readable shared protected-branch list (F1, as the Constraints locate it), else E-SKC-NOT-IRONCLAUDE; a named branch that no role names and that the list does not report protected, else E-SKC-BRANCH`

**L94 (Task 4 acceptance)**
- BEFORE: `The script types no branch name: none in backticks, none after origin/, refs/heads/, --base or --base-branch (the bare word main is allowed in the refusal pattern), and uv run pytest tests/identity/test_no_typed_names.py -q passes.`
- AFTER: `The script holds no branch name in any form (a search of it for each name that PROTECTED_BRANCHES lists finds none), reads the names beyond the three roles only from the shared protected-branch list (F1), and uv run pytest tests/identity/test_no_typed_names.py -q passes unchanged.`

**L95 (Task 4 acceptance, throwaway repository)**
- BEFORE: `with a copy of the roles file, preflight prints preflight: ok on a feature branch and a refusal line with E-SKC-BRANCH on a branch named by each of the three roles, on a branch named main, and on a detached HEAD`
- AFTER: `with a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1: the helper folder of the git protocol skill in the project .claude/skills/ folder of that repository, with the home folder of the run set to an empty temporary folder so that copy is the one found), preflight prints preflight: ok on a feature branch and a refusal line with E-SKC-BRANCH on a branch named by each of the three roles, on a branch that the shared list names (F1, including the one the case of ./source.md line 835 uses, the refusal coming from the copied list), and on a detached HEAD`

**L134 (Task 7, `push-check`)**
- BEFORE: `refuses a branch named by any role or named main, and prints`
- AFTER: `refuses a branch named by any role or by the shared protected-branch list (F1), and prints`

**L152 (Task 8, `capture.md`)**
- BEFORE: `It names the protected-branch rule as "a branch named by a role of the roles file, or the unquoted word main".`
- AFTER: `It names the protected-branch rule as "a branch named by a role of the roles file or by the shared protected-branch list" (F1), with no branch name typed.`

**L168 (Task 11, `handoff.md`)**
- BEFORE: `one added row "Installed text never types a branch name (in backticks, after origin/ or refs/heads/, or after --base): name the role and read it from .github/branch-roles.conf", checked by tests/identity/test_no_typed_names.py;`
- AFTER: `one added row "Installed text never types a branch name in any form: name the role and read it from .github/branch-roles.conf, or name the shared protected-branch list and read it from that source" (F1), checked by tests/identity/test_no_typed_names.py, which stays the check although it matches only some forms;`

**L202 (SKILL.md, wave 0 cell)**
- BEFORE: `says "a named branch that no role of the roles file names and that is not the unquoted word main".`
- AFTER: `says "a named branch that no role of the roles file or the shared protected-branch list names" (F1).`

**L216 (SKILL.md, error rows)**
- BEFORE: `the first row also covering a missing or invalid roles file, the E-SKC-BRANCH and E-SKC-PUSH rows speaking of "a branch named by a role of the roles file, or the unquoted word main"`
- AFTER: `the first row also covering a missing or invalid roles file and an unreadable shared protected-branch list (F1), the E-SKC-BRANCH and E-SKC-PUSH rows speaking of "a branch named by a role of the roles file or by the shared protected-branch list"`

**L233 (command file)**
- BEFORE: `uses the phrase "a branch named by a role of the roles file, or the unquoted word main".`
- AFTER: `uses the phrase "a branch named by a role of the roles file or by the shared protected-branch list" (F1).`

**L279 (Task 16, rehearsal harness)**
- BEFORE: `a copy of the real .github/branch-roles.conf, a copy of the creator folder`; `Branch values come from the copied roles file, not typed constants, except the case for the word main that test_preflight_refuses_before_any_write[<case>] also holds.`
- AFTER: `a copy of the real .github/branch-roles.conf, a copy of the shared protected-branch list (F1), a copy of the creator folder`; `Branch values come from the copied roles file or the copied shared list, not typed constants, except the case value of ./source.md line 835 that test_preflight_refuses_before_any_write[<case>] also holds; its expected refusal must come from the copied shared list (F1).`

## Prior blocking findings

**F1: resolved.** Checked against the AFTER text and the repository files.
- No shipped phrase (L152, L168, L202, L216, L233) and no instruction for `creator.sh` types a protected name; `test_no_typed_names.py` would not match any of them.
- `PROTECTED_BRANCHES = ("master", "main", "integration", "staging")` is at `vcs_rules.py:36`; `vcs.py:290-295` builds the `protected` object (`protected-name`, `origin-head-target` or `detached-head`); `vcs.py:318-327` returns it, also when `status` is `refused`; `vcs.py` is read-only.
- `test_roles_file.py:27-29` still holds because no key is added; the typed-name test is not edited.
- Spec 197, 281, 293 and 835 still hold (master and integration from the roles, the third name from the list; staging and the origin-head target are marked deliberate in L24).
- The installed-copy-first rule matches `sc-git-protocol/SKILL.md:52-54` and Task 7's rule for `remediate.py`; no `src/superclaude/` path goes into shipped text.

Rehearsal feasibility, checked against the repository: a real `vcs.py preflight` inside a throwaway repository reports `"protected": {"reason": "protected-name", "value": true}` for a listed branch and `detached-head` for a detached HEAD; with an empty HOME the project copy is the one found (`ScratchRepo.env` already sets a temporary HOME, `release_testing_fakes.py:477-479`); `vcs.py` imports `vcs_plan`, `vcs_rules` and `vcs_submodules` from its own folder, so the rehearsal repository must copy the whole helper folder (L95 says "the helper folder"; L279 is looser).

## New findings

### F2. Blocking (Decision), origin=changed: the L94 search for protected names cannot pass for a script that does what Task 4 requires

- **What L94 says.** `creator.sh` must hold "no branch name in any form (a search of it for each name that `PROTECTED_BRANCHES` lists finds none)". The four names are master, main, integration and staging.
- **What L89 requires.** The same file needs `read_role` "modeled on the one in ... preflight.sh", and "a readable roles file with the three roles". The model script calls `read_role staging STG` (`preflight.sh:39`) and reads `roles.staging` (`preflight.sh:29`).
- **Why the search fails.** `staging` is a role key and also a protected name. Any natural `creator.sh` therefore contains the word, so the L94 search finds it. The same search also finds a shell function named `main`, or any comment that uses the word. The old L94 listed forms (backticks, `origin/`, `--base`), which a key name does not trigger.
- **Wrong outcome.** An implementer running the L94 check either fails it, or removes the `staging` role read. Removing it breaks the "three roles" requirement and the deliberate refusal of the staging branch. The implementer could also add a check the plan does not state. L94 is the Task 4 acceptance line that the F1 repair added.
- **Affected action.** The Task 4 acceptance, and with it the completion of Task 4 and everything built on `creator.sh`.
- **Minimal correction.** Word the check by form and not by bare word. For example: "no protected name as a value: not in backticks, quotes, a case pattern, or after `origin/`, `refs/heads/` or `--base`; the role keys of `read_role` are keys and not names."
- **Reading that would avoid the block.** One could read "branch name" as "name used as a branch". The parenthetical gives a mechanical search, so the reviewer grades it as written.

## Follow-up candidates (Medium, not graded again)

- **M-new-1 (origin=changed, Medium).** The rehearsal's fake `uv` is not told to run the copied `vcs.py` for real. Spec line 828 has the test write a fake `uv` "in the shape of `FAKE_UV`" that "answers the plan gate" from a case table; `FAKE_UV` only accepts `run --no-project python ...` (`release_testing_fakes.py:283`) and exits 97 otherwise. For L95 and L279 ("expected refusal must come from the copied shared list") the fake must forward `vcs.py` calls to the real Python. The call form must carry `python`, as `vcs.py:3` and `sc-git-protocol/SKILL.md:54` document; the Constraints say only `uv run --no-project`. The Task 7 smoke (L140-141, with a "fake `uv` answering a refusal") has the same exposure. `vcs.py` calls git with the prefix `--no-optional-locks -c core.fsmonitor=false`, so harness assertions on `git_calls` will see first words that are not verbs.
- **M-new-2 (Note-level).** The copied helper folder under `.claude/skills/` in the throwaway repository is an untracked file unless the harness commits it. `open-run` requires a clean tree, so the harness must commit or ignore it. The plan already has the same issue for the copied roles file and creator folder.
- **M1 (unchanged).** The fourth stop line and the `Run folder: none` rule in Task 12.
- **M2 (unchanged).** The wave 5 "no other writer" reminder in Task 11.
- **M3 (unchanged, slightly wider).** There is no stop code for a roles file that disappears after wave 0. The shared list, which `push-check` reads in wave 6, now has the same gap.

The reviewer did not re-read the M1 to M3 text: the diff has no hunk that touches the sentences they concern.

## What I covered

- All 11 changed hunks, checked against the AFTER text only; every BEFORE quote exists in the baseline diff and every AFTER quote in the candidate.
- Prior blocker F1, against the repair goals.
- Spec lines 197, 214-218, 281, 293 and 824-839.
- Read in full or in the relevant ranges: `vcs.py` (120-340, 640-773, the `preflight` parser), `vcs_rules.py`, `vcs_plan.py` (the `GitRunner` section), `sc-release-testing-protocol/scripts/preflight.sh`, `tests/identity/test_no_typed_names.py`, `tests/identity/test_roles_file.py`, `tests/skills/release_testing_fakes.py` (`GIT_WRAPPER`, `FAKE_UV`, `ScratchRepo`).
- The reviewer ran no commands and edited nothing; it did not run the throwaway-repository smoke or `vcs.py` itself.

No scoped PASS line, because one blocking finding is open.

## Findings block

```findings-v1
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "a search of it for each name that `PROTECTED_BRANCHES` lists finds none", "anchor2": "a `read_role` function modeled on the one in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`", "refs": ["Task 4", "L89", "L94", "preflight.sh:39"], "claim": "The Task 4 acceptance asks for a search of creator.sh for each PROTECTED_BRANCHES name to find none, but the required read_role of the three roles (modeled on preflight.sh, which calls read_role staging) must type the word staging, so the check cannot pass for a script that does what the task requires."}
{"prior": "F1", "status": "resolved"}
```

reviewer_model_self_report: claude-gw-tier1b[1m]
