# Round 2.5 fault-finder findings

Paths are relative to the repo root `/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names`. Plan = `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md`. Script = `scripts/staging_parity.py`. Implement = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`. Every cited line was re-read in this round. No test was run; outcomes "before the fix" are derived from the source, not from a test run.

## Category 6: sufficiency challenge

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: Repairing C-001 by moving the PASS-text assertion of the equal-sets case into a defect case and stating one rule for driving the fake makes Task 5's acceptance (Plan:123, "The defect cases fail before the change and pass after it; the preservation cases pass before and after it ... both runs are saved") passable.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Source enumeration of every Task 5 case (Plan:116, :120) against the unchanged script. The unchanged `ci_checks` reads only `commits/<sha>/check-runs` (Script:576-581, called at :611 and :636), compares one way (`lacking = sorted(want - got)`, Script:639), fails on an unreadable proof read through `_bad` (Script:612-613) and prints the old PASS text (Script:652-655). The healthy fake gives one check-runs answer for every sha (tests/identity/conftest.py:155-156) and answers no `actions/runs/<id>/jobs` path (it falls through to `return 404, None`, conftest.py:159).

| Case (Plan:116, :120) | Plan label | Rule A: drive only the new jobs answer | Rule B: drive the jobs answer and the matching check-runs answer |
|---|---|---|---|
| extra job name on the proof head | defect | old script PASS, case fails before: label holds | proof check-runs gain the extra name; `want - got` is empty (Script:639), PASS, case fails before: label holds |
| empty reference set | defect | PASS before: label holds | reference check-runs empty, `want` empty, PASS: label holds |
| empty set on the proof head | defect | PASS before: label holds | `got` empty, `lacking == want`, FAIL before (Script:650-651): the case passes before unless it also asserts a message the old script cannot print; label breaks |
| unreadable job answers | defect | PASS before: label holds | unreadable check-runs give `_bad` FAIL before (Script:612-613): case passes before; label breaks |
| equal sets, new PASS text | preservation | old text (Script:652-655): fails before | same: fails before (the C-001 core; the repair moves it) |
| job name missing from the proof head | preservation | PASS before, case expects FAIL: label breaks | old one-way check FAILs and names it: label holds |
| latest merge by `merged_at` (moved) | preservation | asserts only PASS (tests/identity/test_staging_parity.py:183-184): passes before | passes before |
| cut-from cut-off (moved) | preservation | if moved before the before-run, the second half (test_staging_parity.py:216-217) gets PASS, not FAIL: breaks | holds |
| P2 runbook pin | defect | see below | see below |

So "one rule" alone is not sufficient: Rule A still leaves the missing-job case and (with an early move) the cut-from case failing before; Rule B still leaves the empty-proof and unreadable-jobs defect cases passing before. The repair must also relabel the cases the chosen rule flips (Round 2 of the Variant 1 advocate says this, round2-v1.md:69, but the emerging consensus repair does not carry it).

Downstream condition the consensus does not name at all: the P2 runbook pin. Plan:116 ends "Save the run as `./artifacts/t5-before.log`." The P2 pin is only introduced two paragraphs later, after "Then change `ci_checks`" (Plan:118): "Update the evidence row P2 ... and add one pin for that sentence ... (a defect case)" (Plan:120). Unlike Task 14, which says its pin is "a defect case, written first; output at `./artifacts/t14-before.log`" (Plan:282), Task 5 never says to write the P2 pin before the saved run. This is a dilemma for the debate's own reading: if the text order is binding (the Variant 2 advocate's argument that the cut-from move happens after the before-run, round2-v2.md:17), the P2 defect pin is absent from `t5-before.log` and Plan:123 cannot be evidenced for it; if the order is not binding, nothing stops the cut-from move before the saved run, and the cut-from preservation case fails before (round2-v1.md:67). Either reading leaves one part of Plan:123 unmet after the implied repair.

## Category 1: state variables

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: Every task's acceptance criteria can be checked when that task finishes (neither card examined Task 12's third criterion).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Task 12's third acceptance criterion (Plan:241) reads: "No text produced by this plan describes a reference-model result as proof of a live model run: Task 17 states in its comparison that no live run of a frozen pull request exists, and `grep` of `./artifacts/` and the pull request body text finds no sentence that calls the reference-model tests a live run." Task 17's comparison file is written five tasks later (Plan:317-327). No task writes a pull request body: pull requests are opened outside the tasks (Plan:23). The declared executor runs tasks one at a time in source order (Implement:115) and reviews each task's own criteria before the next task starts: "For each Ti.ACk: met | unmet + citation" (Implement:146-148); "Q8 NEXT Only if complete" (Implement:156). Its QA reference says an AC "not observable from the diff and no check/log/test added → `cannot-verify`", and "`cannot-verify` is not a pass" (`/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:121`); a `cannot-verify` goes to the fix pass and then the retry ladder (Implement:151). The fixer cannot produce Task 17's file inside Task 12 without a drive-by edit (Implement:138). So Task 12 cannot reach `complete` on its own criteria as written; the run stops for an operator ruling. Repair: move that criterion to Task 17 or to the final check, and drop "the pull request body text" or name the task that writes it.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: Task 6's mutation proof (weaken a check in `installed_hooks`, run, then leave the script unchanged) cannot disturb earlier tasks' edits to the same file.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan:137 says each Task 6 case "fails when the matching check in `installed_hooks` is temporarily weakened; the weakened-run output is saved as `./artifacts/t6-mutation.log` and the script itself is left unchanged", and names no way to restore. Tasks 4 and 5 edit the same file, `scripts/staging_parity.py` (Plan:99, :118), and Task 6 runs after them (Plan:130, "Depends on: Task 5"). The executor commits nothing per task unless `--commit-tasks` is given (Implement:18), so the Task 4 and 5 edits are uncommitted working-tree changes when Task 6 runs. The obvious restore, `git checkout -- scripts/staging_parity.py` or `git restore`, would silently discard the Task 4 `gh_read` fix and the Task 5 `ci_checks` rewrite, and Task 6's own criteria (Plan:136-138) would still pass, because they test `installed_hooks` only. Repair: say to weaken a copy (for example load a patched copy in `tmp_path`, as Task 7 does for the hook text, Plan:146) or to restore by reverting only the hunk the mutation added.

ID: INV-004
CATEGORY: state_variables
ASSUMPTION: Task 12's new input `recorded_frozen_head` (Plan:234) makes the reference model of a resumed run treat the run as frozen everywhere the typed flag does.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The typed flag is applied in two places of the model. `parse_args` caps `--monitor` and forces `conflict_max_tier` to 0 only when the flag is typed (src/superclaude/pr_submit/fsm.py:160-163), and the merge-guard tests take the level from that result (`effective = parse_args([... "--frozen-head"]).monitor`, then `engage(ordinal=effective)` is a no-op; tests/pr_submit/test_merge_guard.py:1088-1095). `RunConfig` holds neither the conflict tier nor the guard (fsm.py:974-1020), and Task 12 changes only `_effective_ordinal` and `_proposal` (Plan:234; fsm.py:1023-1032) and forbids a public clamp helper. So in the model a resumed run that recorded the freeze but is resumed with `--monitor 3` and without the typed flag still gets monitor 3 from `parse_args`, and with the default guard `draft` (fsm.py:45) the guard's `engage` at level 3 acts (test_merge_guard.py:1100-1102 shows it acts at an unclamped 3). The freeze forbids any draft change (SKILL.md:242). Task 12's defect case even asks for zero "draft calls" (Plan:236), but `RunConfig` has no draft seam: "`RunConfig` has no draft-toggle seam: the draft guard is covered in test_merge_guard.py" (tests/pr_submit/test_autonomy_gates.py:227-228). The skill text of Task 13 may still clamp correctly in prose, so no acceptance check fails; the gap is that the reference model and the tests prove only half of the resumed freeze.

## Category 2: guard conditions

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: Task 13's one preservation case can pass in the saved before-run (the same mechanism as C-001, in a task neither card examined).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan:258 names the preservation case: "the `flags.md` row for `--frozen-head` still contains `--resume`, `--monitor 3` and `no value`, as `test_the_user_guides_document_the_frozen_head_flag` requires." That requirement is one assertion inside that existing test function (tests/pr_submit/test_merge_guard_protocol.py:1087). The same function pins the retype sentence of `commands.md` (test_merge_guard_protocol.py:1081), and Task 13 says to write the pins first (Plan:249, "Write the pins first ... update the pins that name the removed `again with --resume` wording") and requires that line 1081 "is replaced by a pin of the new sentence" (Plan:269). Once that pin is replaced before the saved run (Plan:258, "Save the before-run as `./artifacts/t13-before.log`"), the whole function fails before the guides are edited, because the new sentence is absent (docs/user-guide/commands.md:635 still holds the retype sentence). pytest reports per function, so `t13-before.log` shows the preservation case failing, against Plan:267 ("the preservation case passes before and after it") and Plan:26. Repair: write the preservation case as its own test, or replace line 1081 only after the before-run.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: Task 12's preservation cases pass before the fix.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan:236 lists as preservation "a run with neither input behaves exactly as before" and "the typed `frozen_head=True` still freezes a run whose recorded input is false". `RunConfig` is a plain `@dataclass` with no `recorded_frozen_head` field today (src/superclaude/pr_submit/fsm.py:974-1020). A test that states the false recorded input explicitly (`RunConfig(..., frozen_head=True, recorded_frozen_head=False)`) raises `TypeError: unexpected keyword argument` before the fix, so the named preservation case fails in `t12-before.log`. It passes before only if the test omits the new keyword and relies on the default, which the wording "whose recorded input is false" does not say. The defect cases rely on exactly this TypeError (Plan:236, "they fail before the fix, because the field does not exist"), so the plan treats the keyword's presence as the defect signal without telling the preservation cases to avoid it.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: `/sc:issue --create` in Task 14 makes exactly one GitHub write, the new issue, as Constraint 23 says ("The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15", Plan:23), and always creates an issue (Task 14's criterion "The issue exists", Plan:285).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The create path of `/sc:issue` can make other writes and can create no issue: (a) with all flags given at standard depth and a worker disagreement in Wave 2 it posts a pushback comment with `gh issue comment` (src/superclaude/skills/sc-issue-protocol/refs/create.md:118); Task 14 gives all three flags at standard depth (`--mode feature --type cli --depth standard`, Plan:280), and the slice 2 work spans skills text, a CLI default and a test (Plan:280), so a disagreement with `--type cli` is plausible; (b) it writes the Complexity field and, for every Blocked by or Blocks ruling, POSTs a dependency, for a Blocks pair on the other issue (create.md:115-116); (c) a Duplicate ruling stops with no issue (`E-DUPLICATE`), and an unattended Overlap whose recommendation is "comment on #<M> instead" posts a comment on another issue and creates no issue (create.md:103, :109). A read-only search of the fork for "typed branch names installed text" returned issue 1388 first (this review's own issue, which carries CR-07, the missing slice 2 issue), so an Overlap ruling against 1388 is a live possibility. In case (c) Plan:285 fails and the runbook sentence of Plan:282 has no issue number to cite.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: The `@./artifacts/slice2-issue-description.md` argument of Task 14 (Plan:280) reaches the file Task 14 wrote.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The plan uses `./artifacts/` to mean its own package folder (Plan:26, "`./artifacts/t<N>-before.log`"), that is `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/artifacts/`. `/sc:issue` reads an `@path` description "from that file" (src/superclaude/skills/sc-issue-protocol/refs/create.md:16) with no base folder named, so it resolves against the session folder, the repo root, where no `artifacts/` folder exists (`ls -d artifacts` at the repo root: no such file). A missing `@path` file is a STOP ("--create needs a description", src/superclaude/commands/issue.md:59). The failure is loud and cheap to fix, hence LOW; the global rule also says the project-root `artifacts/` is a different folder (user CLAUDE.md, Core Rules item 4).

ID: INV-009
CATEGORY: guard_conditions
ASSUMPTION: Only the Task 9 parenthetical "(`gh pr create --head` pushes nothing)" can trip a pinned test if copied into the skill (C-003).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Task 9's other rationale parentheticals carry `src/superclaude/...` paths: "(`_run_fallback` in `src/superclaude/pr_submit/fsm.py`, ...)" (Plan:182) and "matching `should_arm_ci_wait` in `src/superclaude/pr_submit/ci.py`, the skip rule in `src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md`" (Plan:186). `test_the_new_skill_lines_name_no_gh_write_no_python_and_no_second_ref_rule` asserts `"src/superclaude" not in text` for the whole SKILL.md (tests/pr_submit/test_merge_guard_protocol.py:655-669); SKILL.md holds no such path today (grep count 0). Copying either gloss fails Task 9's criterion that the whole `tests/pr_submit` folder passes (Plan:191) and breaks the repo rule against `src/superclaude/` paths in installed primitives (project CLAUDE.md, "Never Hardcode `src/superclaude/` Paths"). Same class and grade as C-003: a gloss that must not be written, loud failure.

ID: INV-010
CATEGORY: guard_conditions
ASSUMPTION: Task 13's defect pin "the same removal of the retype instruction holds in `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`" (Plan:256) can pass after the edit.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The plan gives no exact phrase for this pin. The generic retype phrase stays legitimately in two of the three files after the edit: `src/superclaude/commands/pr-submit.md:59` (`--worktree` Options row) and `:118` ("type it again with `--resume`") must stay (Plan:264, :270), and the `flags.md` row must keep the token `--resume` (Plan:258, :264). A pin written as "`again with --resume` not in the file" therefore never passes. SKILL.md has the same trap: line 243 (`--worktree` row) holds the identical sentence "Type it again with `--resume`: nothing in the run log records it." that Plan:251 removes from line 242; Plan:251 scopes that pin to the `--frozen-head` row, but Plan:256 does not scope its pin. The pin must name the `--frozen-head` text (for example pr-submit.md:58's "Type it with `--monitor 3` (the repo rule) and again with `--resume`.").

ID: INV-011
CATEGORY: guard_conditions
ASSUMPTION: The lines Tasks 9, 10 and 13 edit are not whole-line keys of the write-verb registry, and no other whole-line pin covers them (checked because a changed key line fails `test_every_write_verb_hit_is_classified`).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `WRITE_VERB_RE` matches only `git add|commit|push|merge|stash|update-ref|worktree add/remove` and `gh pr|api` (tests/skills/test_worker_contract.py:3137-3140). Running that pattern over the edited files finds hits in SKILL.md only at lines 251, 304, 322, 323, 325, 326, 336, 341 and 377, and in the command only at lines 30 and 94; none of the edited lines (SKILL.md 242, 299, 315, 328, 334, 338, 376; pr-submit.md 58, 117, 127) is a hit, and `auggie-fallback.md`, `state-machine.md` and `loop-guard.md` have none. The plan gate bullet (line 323) is the whole-line key at test_worker_contract.py:3329, and Tasks 9 and 13 leave it alone (Plan:185, :191). The `- **Wave 6b` prefix that three tests split on (tests/pr_submit/test_static_grep.py:671, :880; tests/pr_submit/test_conflict_sync_protocol.py:778) survives the heading change of Plan:182. The E12 whole-row fragment (test_conflict_sync_protocol.py:441-445) is left alone (Plan:187). No test checks the `mc:rev` hashes at SKILL.md:407 (grep of `tests/`, `scripts/` for `mc:rev`: none).

## Category 3: count divergence

ID: INV-012
CATEGORY: count_divergence
ASSUMPTION: The counts the plan quotes agree with the files.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Checked each against the source. 23 callers of `gh_read` (Plan:103): 23 distinct functions call it in Script (32 call sites), and the plan's list of names matches them. 21 items and `PARITY_OK items=21` (Plan:104, :124): `ITEMS` has 21 entries (Script:658-680), `test_every_item_passes_in_a_healthy_world` asserts 21 (tests/identity/test_staging_parity.py:43-46). `len(EventType)` 45 (Plan:216): pinned at tests/pr_submit/test_codex_reviews.py:441 and also at tests/pr_submit/test_run_log.py:175 (the plan names only the first; both stay true because no event type is added). `_NEW_KEY_DEFAULTS` lines 350-356, the docstring 438-439 and assertions 442-443 (Plan:220): exact. `run_log.py` lines 214-217 (Plan:218): exact. `RunConfig` near 976, `resume` at 983, the two reads at 1023-1032 (Plan:234): exact (src/superclaude/pr_submit/fsm.py:975-1032). conftest lines 157-158 and 161-164 (Plan:114): exact. 17 ledger rows (Plan:335, :340): CR-01 to CR-16 plus OI-1. Six edited non-test files (Plan:270): SKILL.md, state-machine.md, loop-guard.md, pr-submit.md, commands.md, flags.md. Six design places (Plan:293): the identity design on `origin/clayphi/release-identity-file` holds the size words at lines 19, 34, 38 ("Nothing here comes near that ceiling"), 210, 212 and 323; line 337 is the proof line and line 352 holds "if it would push one" (Plan:306). D19.2 is at line 540 of the release-testing design on `origin/clayphi/release-testing-skill` and of the tracked `docs/designs/sc-release-testing.md` (C-005). Five choices of the Constraints section (Plan:25, :342): CR-02, CR-03, CR-04, CR-05, CR-09. Eight top skills (Plan:323): all eight `SKILL.md` files exist under `src/superclaude/skills/`. Hook stamps (runbook R0, docs/developer-guide/branch-protection.md:90): guard version 6 at line 10, pre-push version 4 at line 2 of the source hooks.

ID: INV-013
CATEGORY: count_divergence
ASSUMPTION: "The 50 callers of `rebuild_state` keep working" (Plan:226) counts callers the listed test files exercise.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The code graph reports exactly 50 callers, but 5 of them are helper scripts in `.dev/issues/1102/evidence/run2/` (`helper-push.py`, two in `helper-guard.py`, `helper-gate.py`, `helper-retrigger.py`), which no test runs. The callers in `src/` and `tests/` number 45, all inside `src/superclaude/pr_submit/run_log.py`, `recovery.py` and the seven test files Plan:226 lists. The figure is right as a graph count and harmless; the criterion simply cannot "keep working" the 5 evidence helpers, which nobody checks.

ID: INV-014
CATEGORY: count_divergence
ASSUMPTION: Every FIXED row of the ledger can name "the test that fails without the fix" (the status definition, Plan:335).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan:335 defines `FIXED` as "name the file and the test that fails without the fix, or the read with its line", and assigns FIXED to CR-08 (Task 6) and CR-09 (Task 7). Both tasks add only preservation cases that pass before any change (Plan:137, :149); their proof of failure is a mutation run or a changed copy, not "without the fix". The ledger criterion itself is weaker ("every FIXED row names a file and a test (or a read with its line) that exists in the diff", Plan:340) and can pass, so no check fails; the definition and the two rows disagree in wording only.

## Category 4: collection boundaries

ID: INV-015
CATEGORY: collection_boundaries
ASSUMPTION: Task 4's new rule (a body that does not parse, or a non-zero exit, is a failed read only when the status is 2xx or missing; Plan:99) does not break a caller that legitimately receives a 2xx answer with an empty body.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Under the new rule a `204 No Content` answer, which `_json` reads as `None` (Script:84-89, `json.loads("")` raises), would become status 0. Every path the 23 callers read was checked (Script:145-655): repository, rulesets, effective rules, branches, protection, contents, labels, workflow files, hooks, keys, installations, environments, secrets, variables, Actions permissions, pulls, reviews, comments, check-runs and workflow runs. None is a 204 endpoint. A JSON `null` body parses (status kept, body `None`) and every caller already refuses a non-dict or non-list body. The empty-output case (status missing, Plan:95) keeps `(0, None)` before and after.

ID: INV-016
CATEGORY: collection_boundaries
ASSUMPTION: Task 5 covers the empty cases of the job comparison and Task 6 the single-element cases of the hook folder.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Task 5 names both empty sets (empty reference, empty proof set) and the unreadable answer (Plan:116); a head with no run named `Tests` yields an empty set, and on the proof head the existing "every workflow ran" check also fails it (Script:643-651). Task 6: each source hook has exactly one `identity-floor` line (grep count 1 in each of `src/superclaude/hooks/scripts/launch-level-guard.sh` and `launch-level-pre-push.sh`), so removing the staging name from that line, or the whole line, both end in the message the plan expects (`an identity-floor line lacks staging`, Script:428-429, via `not tagged or not all(...)`). The stamps sit within the first 12 lines that `_stamp` reads (Script:411; guard line 10, pre-push line 2), and the mismatch message prints both stamps (Script:422). A removed file gives `_stamp` `None` through `OSError` (Script:412-413) and the message names the installed path.

## Category 5: interaction effects

ID: INV-017
CATEGORY: interaction_effects
ASSUMPTION: Task 5's alternative way to drive the fake, "each case overrides the runs answer keyed on the head sha through the existing substring override" (Plan:114), only changes the job comparison.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The same `actions/runs?head_sha=<proof sha>&per_page=100` answer also feeds the existing "every workflow ran" check: `ran` is the set of run names of the proof head and `silent = sorted(set(names) - ran)` must be empty (Script:643-651). The healthy answer lists all three workflow names (tests/identity/conftest.py:157-158; the three `name:` values are `Tests`, `Boundary Guards (mechanical-merge)` and `Contract #3 — Generator-Constraint Considered`). An override that returns only the run named `Tests` for the proof sha makes `silent` non-empty, so the case ends `FAIL` both before and after the fix for a reason unrelated to job names: a defect case that asserts only the status passes before (label breaks), and an equal-sets case expecting `PASS` fails after. Overrides keyed on the reference sha do not touch `ran`. The plan does not warn that a proof-sha runs override must keep all three workflow runs.

ID: INV-018
CATEGORY: interaction_effects
ASSUMPTION: Task 5's changes to the shared fake (tests/identity/conftest.py) do not break the Task 4 and Task 6 tests or the existing override keys, and Task 6's criterion "`tests/identity/conftest.py` fixtures other than test-local edits are unchanged" (Plan:138) survives Task 5.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `fake_world` is used only by `tests/identity/test_staging_parity.py` (grep of `tests/`). No existing override key (`/rules/branches/staging`, `/actions/permissions`, `/hooks?`, `/installations`, `orgs/IronbellyOrg/actions/secrets`, `/actions/permissions/workflow`, `/rulesets/`, `=repos/IronbellyOrg/IronClaude`, `ref=staging`, `/branches/staging`, `workflows?ref=...`, `/pulls?state=closed`, `/commits/<sha>/check-runs`, the `_classic` keys; tests/identity/test_staging_parity.py:28-213) is a substring of an `actions/runs/<id>/jobs` path, and no earlier branch of `healthy` matches that path (conftest.py:82-159). Task 5 extends the helper function `fake_world` (conftest.py:54), not a pytest fixture; the fixtures `parity`, `hooks_dir` and `run_parity` (conftest.py:170-204) stay as they are, so Plan:138 can hold if "fixtures" is read literally. Task 4's run-parity defect case touches only `secrets-and-environments`, and Task 6's cases assert only `installed-hooks`.

ID: INV-019
CATEGORY: interaction_effects
ASSUMPTION: Task 13's later rewrite of the Wave 0 frozen head bullet cannot undo what Task 9 made consistent in the same bullet.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Task 9 makes the bullet's Wave 6b sentence agree with the Wave 6b bullet (`L1+`, one review comment, `--no-remediation-offer`; Plan:186) and checks the agreement only in its own criterion (Plan:192). Task 13 edits the same single line again (SKILL.md:328; Plan:261) and none of its criteria (Plan:266-270) re-checks the Wave 6b agreement. The Task 8 pins stay in `tests/pr_submit/test_static_grep.py` and the folder must pass at Task 13 (Plan:269), and the existing test keeps exactly one bullet line (test_static_grep.py:904-907), so the pinned phrases are protected; the unpinned agreement sentence is not.

ID: INV-020
CATEGORY: interaction_effects
ASSUMPTION: Task 2's "passing run" (Plan:68, saved as `./artifacts/t2-after.log`) can be a passing run of the test file Task 1 extended.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Task 1 puts the R5 and R6 pins in the same file as the proof and R3 pins (Plan:35-43), and only Task 3 makes the R5 and R6 pins pass (Plan:81). At Task 2 those two pins still fail: today R5 and R6 lack "on the machine that runs the agents" (docs/developer-guide/branch-protection.md:95-96; the phrase is only in the Preconditions line, :86). Plan:68 scopes its check to "every test added in Task 1 for the proof section and the R3 row", so the criterion can pass, but a whole-file run saved as the "passing run" shows two failures. The run must be selected by test name.

## Summary

Total findings: 20. By status: UNADDRESSED 15, ADDRESSED 5 (INV-011, INV-012, INV-015, INV-016, INV-018). By severity: HIGH 2 (INV-001, INV-002), MEDIUM 6 (INV-003, INV-004, INV-005, INV-006, INV-007, INV-017), LOW 12. UNADDRESSED by severity: HIGH 2, MEDIUM 6, LOW 7; every ADDRESSED finding is LOW. Not checked: no test was run, so every "fails before" outcome comes from reading the source; whether `tests/skills/test_worker_contract.py` passes on today's base is UNVERIFIED; the only network reads were two read-only `gh` calls (issue search; issue 1379 is open).
