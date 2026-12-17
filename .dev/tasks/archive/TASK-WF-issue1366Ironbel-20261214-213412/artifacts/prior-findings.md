```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 51
citations_revalidated: 51
citations_dropped: 1
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan for issue 1366, `--worktree` option for /sc:pr-submit

- Plan: .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/TASK-WF-issue1366Ironbel-20261214-205220.md
- Spec: .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md
- Verdict: **FAIL** (5 blocking findings). Tier 2 (two heterogeneous reviewers, haiku and opus class; the executor class sonnet was excluded), two-round debate, invariant probe, hybrid scoring (selected base: reviewer 2, 0.8905 vs 0.7607).
- Finding counts: blocking 5, label HIGH 5, medium 12, note 4.
- Why Tier 2: `coverage_degraded: parsed-sparse` (13 inferred rows against 0 parsed), `S_dev_density` 0.3846, calibrated confidence of the T1 card 0.53, three domains (code, docs, tests). Fired rule 4.

## Degraded components

- `t2_vendor_diversity: single` (all aliases are claude-gw-*); `calibrator_diversity: degraded` (calibrator class sonnet equals the executor class; only three classes exist); panel engine fell back to the legacy rotation (gateway environment, rule D4); codegraph index reported 234410 unresolved references from an interrupted index run (caller rows used as leads only); the debate ended BLOCKED_BY_INVARIANTS (3 HIGH invariants unaddressed in the debate, recorded as findings F-05 and F-13).
- `executor_class_source: log-heuristic` (the session model id equals the sonnet alias; no flag or env var).
- Memory: the tracked docs/memory/reflect/deviation-patterns file was NOT written (it would add a file outside the allowed files of issue 1366); `memory_persist_failed: true` by decision.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | give /sc:pr-submit a `--worktree <path>` option so a coordinator can run it for a branch that is checked out only in another worktree. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to T2 (0.667) |
| INF-002 | Step 1: add --worktree <path> to src/superclaude/commands/pr-submit.md (options table) and to the protocol inputs in src/superclaude/skills/sc-pr-submit-protocol/SKILL.md; validate the path is a worktree of the same repository (git -C <path> rev-parse --git-common-dir equals the current one). | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to T3 (0.667) |
| INF-003 | Step 2: route every git call of the protocol (head binding, fix commit, push, conflict handling) and every script start in src/superclaude/skills/sc-pr-submit-protocol/scripts/ (finish-merge.sh, probe-merge.sh, collect-conflict-evidence.sh and others) through that folder (git -C <path>, scripts started with that folder as working directory). | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | none (best T2 at 0.556; multi-task requirement, see note) |
| INF-004 | Step 3: keep the head binding against the named folder: the run must still halt with pr_head_mismatch when the named folder's branch or commit differs from the pull request head; refuse when another session's uncommitted changes are present there (existing OPERATOR_PENDING rule). | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | none (best T4 at 0.593; multi-task requirement, see note) |
| INF-005 | Do not relax the head binding. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to Constraints (0.667) |
| INF-006 | A supervised worker's brief keeps 'Outward actions: none'; a worker must not run /sc:pr-submit. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to Constraints (0.9) |
| INF-007 | Step 4: reword standing order O3 in src/superclaude/core/WORKER-CONTRACT.md to name `--worktree <the worker's worktree>`, only after the worker has sent worker_done. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to T7 (0.769) |
| INF-008 | Step 5: tests in tests/pr_submit/ pinning that each git step uses the named folder, including a head-binding test where the current folder is on another branch and --worktree names the right one (fails without the change, passes with it); | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | none (best T2 at 0.542; multi-task requirement, see note) |
| INF-009 | update tests/skills/test_worker_contract.py if it pins O3; make sync-dev; mirror to plugins/superclaude/ where the files have copies. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | none (best Constraints at 0.455; multi-task requirement, see note) |
| INF-010 | Allowed files: src/superclaude/commands/pr-submit.md, src/superclaude/skills/sc-pr-submit-protocol/**, src/superclaude/pr_submit/**, src/superclaude/core/WORKER-CONTRACT.md, their plugins/superclaude/ mirrors, tests/pr_submit/**, tests/skills/test_worker_contract.py; keep the diff under 800 changed lines. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to Constraints (0.938) |
| INF-011 | Another session (branch ironbelly/issue-1047-guard) is changing src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md and src/superclaude/pr_submit/merge_guard.py: avoid editing those two files unless needed. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | none (best Constraints at 0.385; multi-task requirement, see note) |
| INF-012 | Done when: uv run pytest tests/pr_submit -q, make test, make lint, make verify-sync pass; only allowed files changed. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to T7 (0.8) |
| INF-013 | Never stage .claude/ or .dev/issues/. | .dev/tasks/to-do/TASK-WF-issue1366Ironbel-20261214-205220/source.md:1 | containment to Constraints (0.75) |

Note: the deterministic matcher scores a requirement against one task, so INF-003, INF-004, INF-008, INF-009 and INF-011 (multi-task or constraint rows) fall below 0.6. Read by hand they are covered: INF-003 by Tasks 2, 4, 5 (with finding F-06), INF-004 by Tasks 1 and 4, INF-008 by Tasks 1, 2, 6, INF-009 by Task 7 and the Constraints line, INF-011 by the Constraints line. `coverage_pct_union` = 0.6154 as computed; `coverage_pct` (parsed only) = null.

## Findings (merged verdict; full text in .dev/reflect/pre-issue1366-20261214205717/adversarial/merged-output.md)

### Blocking

#### F-01: Task 2: The finish-merge.sh `--precheck` test expects `FINISH_FAIL unmerged`; precheck allows unresolved paths and prints `{"precheck":"ok"}`; without `--worktree` the result is `FINISH_FAIL no_merge_head`

- **Grade:** Blocking (Decision): Task 2's `--precheck` test expects `FINISH_FAIL unmerged`, a result the script never prints in precheck mode, so the test cannot pass as written.
- **Evidence:** finish-merge.sh:135-160, 187-194; plan Task 2
- **Surgical repair:** Replace the expectation: no `--worktree` gives `FINISH_FAIL no_merge_head`; with `--worktree` and `--base-sha` equal to the linked worktree's MERGE_HEAD gives `{"precheck":"ok"}`

#### F-02: Task 2: The `--ops-only` probe test expects `head_sha`; ops mode prints only `ok`, `mode`, `foreign_op`, `merge_head`

- **Grade:** Blocking (Decision): Task 2's `--ops-only` probe test expects `head_sha`, which ops mode never prints, so the test cannot pass as written.
- **Evidence:** probe-merge.sh:101-107 (ops output), :196 (full output)
- **Surgical repair:** Check `head_sha` in the full probe only; for ops mode check `merge_head` and `foreign_op` with `--worktree` (a merge started in the linked worktree) and `null` without it

#### F-03: Tasks 4, 6: Task 6 requires `$WT` in the Wave 0 head-binding bullet; Task 4 puts all head-binding text in a new section and never edits that bullet

- **Grade:** Blocking (Decision): Task 6's static test for `$WT` in the Wave 0 head-binding bullet fails against the SKILL.md that Task 4 produces.
- **Evidence:** SKILL.md:309; plan Task 4 and Task 6 acceptance
- **Surgical repair:** Task 4 adds one clause to the Wave 0 head-binding bullet (add, never replace: the pinned tokens at test_static_grep.py:639-653 stay)

#### F-04: Task 7: The contract text has `worker_done` in backticks; the pinned test phrase has none, so the new O3 test fails against the new O3 text

- **Grade:** Blocking (Decision): Task 7's pinned phrase is not inside the O3 text Task 7 writes, so the O3 test fails as written.
- **Evidence:** test_worker_contract.py:5188-5198; plan Task 7
- **Surgical repair:** Pin "after the worker has sent `worker_done`" with the backticks, identical in the contract and the test

#### F-05: Tasks 4, 5, 6: The name `collect-conflict-evidence.sh` may appear only in refs/conflict-intent.md and the script itself; Task 4's section, Task 5's preamble for conflict-mechanical.md and the command-file text must not name it, yet Tasks 4 to 6 require it

- **Grade:** Blocking (Decision): Tasks 4 to 6 require the evidence script's file name in files where test_conflict_sync_protocol.py forbids it, so the existing test fails.
- **Evidence:** test_conflict_sync_protocol.py:567-580 (scans every .md and .sh under the skill folder and commands/pr-submit.md)
- **Surgical repair:** Say "the evidence script" in SKILL.md, conflict-mechanical.md and the command file; Task 5's preamble for conflict-mechanical.md and Task 6's check name probe-merge.sh and finish-merge.sh only; refs/conflict-intent.md carries its own preamble line

### Medium

#### F-06: Tasks 2, 4: The plan leaves five scripts unchanged and says the protocol "always passes --repo"; the spec says every script start uses the named folder; two ref invocations omit --repo

- **Grade:** Medium
- **Evidence:** source.md:1 (Step 2); refs/review-retrigger.md:51; refs/augment-poll.md:126; reply-resolve-thread.sh:48-49
- **Surgical repair:** Label the departure and its reason (the five scripts read git only for the repository-name fallback, and every gh call is pinned to the repository); add `--repo "$REPO"` at the two ref lines; if a launch rule is adopted instead, it names an absolute script path, resolves only --body-file, --manifest, --message-file and --out against the invoking folder (collect-conflict-evidence.sh `--path` stays repository-relative: collect-conflict-evidence.sh:142-146)

#### F-07: Task 1: The real-repository head-binding test fails without the change only because the new function cannot be imported

- **Grade:** Medium
- **Evidence:** plan Task 1 acceptance
- **Surgical repair:** State the fails-without-change evidence: the import, Task 6's bullet pin, Task 2's script tests

#### F-08: Task 1: `build_arg_parser` and `SkillArgs` are not given `--worktree`

- **Grade:** Medium
- **Evidence:** fsm.py:70-87, 95-134, 138-177
- **Surgical repair:** Add the option, the field and its return value, plus a parse test

#### F-09: Task 7: Nothing verifies "only allowed files" and the 800-line cap; the check must exclude `.dev/tasks/` (always staged); `make verify-sync` needs `make sync-dev` first and again after any later skill or command edit

- **Grade:** Medium
- **Evidence:** issue Done-when line 59; INV-010
- **Surgical repair:** Add a `git diff --stat` acceptance bullet excluding `.dev/tasks/`; run `make sync-dev` then `make verify-sync` after the last edit

#### F-10: Tasks 3, 4: "With --monitor 0 the create path never rebases the folder" is a scope addition the spec does not ask for

- **Grade:** Medium
- **Evidence:** SKILL.md:306 (existing level-0 rebase)
- **Surgical repair:** Drop the sentence from Tasks 3 and 4 (the existing level-0 rule then applies to `$WT` like every other git step)

#### F-11: Task 7: The issue's first Done-when item (a live `--pr <N> --worktree <path>` run from another checkout, with the run log under .dev/pr-monitor/) is absent from source.md and the plan

- **Grade:** Medium
- **Evidence:** issue body Done-when item 1
- **Surgical repair:** Add: after merge and install, the coordinator runs it, records the result and the run-log path; the item stays pending until then; the PR body says so

#### F-12: Tasks 4, 5: `uv lock` and `uv lock --check` are not routed to `$WT` (only `uv run` is)

- **Grade:** Medium
- **Evidence:** SKILL.md:240, 363; conflict-mechanical.md:89, 93-94, 132-133, 137
- **Surgical repair:** The rule covers every `uv <subcommand>` as `uv --directory "$WT" ...`; Task 6 pins `uv --directory "$WT" lock`

#### F-13: Tasks 4, 5: The launch rule and the `uv` rule must be prose, not rewrites of pinned lines or fenced commands

- **Grade:** Medium
- **Evidence:** test_conflict_sync_protocol.py:327-331, 131, 248-257, 360-370, 724-767
- **Surgical repair:** Put the rules in the new SKILL.md section and the preambles; leave SKILL.md:240 and every fenced line of the two refs unchanged; no `~/.claude` path in a fenced line

#### F-14: Tasks 2, 5: The two refs and three scripts must not contain `git worktree` or `git rebase`, comments included

- **Grade:** Medium
- **Evidence:** test_conflict_sync_protocol.py:629-695 (:642, :643)
- **Surgical repair:** Write "linked worktree" and "rebase" without a `git` word before them in those files

#### F-15: Task 4: `worktree_same_repo`, `pr_head_ok` and `lock_trust_findings` must run from the coordinator's interpreter, not under `uv --directory "$WT"`

- **Grade:** Medium
- **Evidence:** SKILL.md:252, 363; conflict-mechanical.md:89; INV-005
- **Surgical repair:** State it in the new section: `$WT` is validated first; core calls use the installed interpreter or `uv run --no-sync python` from the invoking folder

#### F-16: Task 2: `--worktree ""` passes argument parsing and, [INFERRED] for the plan's `git -C "${WORKTREE:-.}"` form, would run on the coordinator's own checkout (the cited loops prove only that an empty value gets through parsing)

- **Grade:** Medium
- **Evidence:** finish-merge.sh:78-93; probe-merge.sh:61-75; collect-conflict-evidence.sh:115-130
- **Surgical repair:** Track "was passed" and require a non-empty directory; add an empty-value test

#### F-17: Tasks 1, 2: Fixture facts: `make_repos` pushes only `main`; `coordinator` and `pr` share one commit; helpers hardcode `repos.work`; `run_finish` checks the tmp folder under `repos.work/.git`

- **Grade:** Medium
- **Evidence:** test_conflict_scripts.py:197-199, 242, 656-694
- **Surgical repair:** Make and push a commit on `pr`; start the conflicted merge inside the linked worktree; write helpers that run in the linked worktree

### Note

#### F-18: Task 6: "sits under a preamble or the binding section" is ambiguous

- **Grade:** Note
- **Evidence:** SKILL.md:306, 310
- **Surgical repair:** Cover the SKILL.md starts by the section's general rule; keep the position check for the two refs

#### F-19: Task 4: The new Required Input row must not go between the `--conflict-max-tier` and `--merge-guard` rows (corrected after the evidence gate: the test pins only that adjacency)

- **Grade:** Note
- **Evidence:** SKILL.md:242; test_merge_guard_protocol.py:604-606
- **Surgical repair:** Say in Task 4: the row goes after the `--frozen-head` row (SKILL.md:242), never between those two rows

#### F-20: Task 7: The O3 dependents list omits HOW-WE-WORK.md and its plugin mirror; WORKER-CONTRACT.md:313 and :314 still say `/sc:pr-submit --monitor 3`

- **Grade:** Note
- **Evidence:** test_worker_contract.py:5257-5266
- **Surgical repair:** Add them to the report-only list

#### F-21: Tasks 1, 4: A subfolder path resolves to the repository toplevel; `--path-format=absolute` needs git 2.31 or newer

- **Grade:** Note
- **Evidence:** INV-012
- **Surgical repair:** Print `$WT`; treat a relative common folder as `worktree_invalid`

## Follow-up candidates (Medium, never repaired by this review loop)

F-06 to F-17 above are Medium; the plan owner decides whether to repair them.

## Evidence gate result

The evidence-validator (opus class, read-only) re-read all 51 citations (34 in the finding lists, 13 inferred-requirement rows, 4 written inside finding text): 43 kept, 1 dropped, 1 line drift (WORKER-CONTRACT.md:315 corrected to :314 in F-20), 7 not file citations. The dropped citation was test_merge_guard_protocol.py:598-606 as support for "the new row must go right after `--frozen-head`": the test pins only that `--merge-guard` follows `--conflict-max-tier`; F-19 is rewritten accordingly (title, evidence lines 604-606, repair). F-15 now cites SKILL.md:363 for the `--no-sync` wording, and F-16 is marked [INFERRED]. All 13 INF quotes match source.md. A dropped citation forces `status: partial`. No test or script was run by the validator (reading only).

`confidence_calibrated` 0.79 is the mean of the two blind-calibrated reviewer cards (0.73 and 0.84); the Tier 1 card calibrated at 0.53. Calibrator class sonnet equals the executor class (`calibrator_diversity: degraded`).

## Inferred-claim audit

- [INFERRED] No reviewer, advocate or fault-finder ran a test or script; every verdict rests on reading code.
- [INFERRED] The 650-line estimate for the whole change (INV-010) is not measured.
