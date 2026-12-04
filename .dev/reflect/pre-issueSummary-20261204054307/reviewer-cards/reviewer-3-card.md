persona: refactorer
model_class: opus
model: claude-gw-tier1a (opus alias)

# Reviewer 3: pre-execution plan audit (persona: refactorer)

**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-954
**Plan**: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/TASK-WF-issueSummary-20261204-053637.md
**Source**: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md. The source is a summary, so I also read the full issue text at .dev/issues/954/issue-body.md.
**Timestamp**: 2026-12-04
**Verdict**: FAIL. There are 4 blocking findings (F1, F3, F4, F5).

## Findings

| id | grade | claim | citation |
|----|-------|-------|----------|
| F1 | Blocking (Decision) | **This confirms T1 candidate C1.** Task 8 lists only Task 7 as a dependency, and Task 7 depends only on Task 5. Task 8's report test must still show "the skipped-window coverage text", which only Task 6 writes. Task 6 has a declared stop-as-blocked path, and that path is likely to be taken: `captured-worker-show-1.json` holds `completedAt` but no `worker_done` or admit time to measure a gap against. The other show fixtures show the same single match in a count, which I did not read [INFERRED]. If Task 6 stops blocked, the dependency graph still lets Task 8 run, and Task 8's acceptance check fails. **Affected action:** the Task 8 `Depends on:` line and its acceptance check. **Fix:** add Task 6 to that line. | plan:102-110, plan:128-137; tests/sweep/fixtures/captured-worker-show-1.json:27 |
| F2 | Medium | Task 10 lists Tasks 6, 7 and 9 as dependencies. Following those back never reaches Task 4, which registers `superclaude contract` on the main command line, or Task 8. Yet Task 10 runs `superclaude contract keep` and `superclaude sweep run`. The sentence "a Run created after Tasks 1 to 9" partly covers the gap, but the `Depends on:` line contradicts it. | plan:69-71, plan:158-160 |
| F3 | Blocking (Missing) | Task 9 rewrites the removal bullet so the order becomes: merge, then `contract keep --check`, then remove. The existing rule entry `worktrees` in test_worker_contract.py requires the unbroken phrase "the coordinator merges the child branch into the feature branch, then removes the child". Putting the check between merge and remove breaks that phrase, so Task 9's own acceptance check (`uv run pytest tests/skills/test_worker_contract.py`) fails. The plan protects only the line 293 guard sentence. It never names this pinned phrase and never says whether to keep it or update it. | plan:145, plan:150-151; tests/skills/test_worker_contract.py:488-496; src/superclaude/core/WORKER-CONTRACT.md:292 |
| F4 | Blocking (Decision) | Today `_read_contracts` adds the row `unscanned: worktree removed: contract gone` inside the candidate loop, as soon as it meets a candidate in a removed worktree. Task 5 says "behave exactly as today" only for the case where no kept-copy folder exists. It never says that this row must be left out when a copy is accepted. `_source_flags` turns any `contract <dispatch>` row that has an `unscanned` value into `NOTE_CONTRACT_UNREADABLE`, and `classify_all` then forces the row to "could not determine". An implementation can therefore pass Task 5's acceptance check (one record plus a `read (kept copy)` row) while the spec's "a valid copy with the original gone gives finished" is not met. **Affected action:** Task 5's restructuring of the loop and its acceptance criteria. **Fix:** add "and no `worktree removed: contract gone` row for that dispatch" to the acceptance check. | src/superclaude/cli/sweep/probes.py:2039-2052; src/superclaude/cli/sweep/classify.py:930-934, 1071-1072; plan:88, plan:95-97; issue-body.md:64 |
| F5 | Blocking (Decision) | Task 7 only adds "match `kept_dispatch == orca.dispatch` first" in `_contract_for`. It does not remove kept copies from the existing two attachment paths for other rows: by named path, and by "the only contract under this row's worktree". Kept copies sit under `<sweep root>/.dev/run-contracts/`. So a row whose worktree is the sweep root (the issue records one such worker in the Coordinator checkout) collects every kept copy in `under`. That row then either takes another dispatch's contract, breaking the spec's rule to always look up by dispatch id, or, if it has its own original, finds more than one contract and loses its own (a regression). Task 7's planned test ("two rows in one worktree") never reaches this path, because the fallback already needs exactly one row in the worktree. **Affected action:** the `_contract_for` change and its tests. Kept copies with a `kept_dispatch` for a different row must be excluded from the fallback. | src/superclaude/cli/sweep/classify.py:676-690; plan:118, plan:120; issue-body.md:15, issue-body.md:54 |
| F6 | Medium | The plan does not tell the writer in Task 2 to reuse the reader's parsing (`_yaml_top` / `_contract_from_text`). The reader strips `worker_status` and turns an empty value into None. The writer records `admitted_status` as "the contract's own `worker_status`" with no rule for how to normalize it. A copy the writer accepts can then fail the reader's "status differs from admitted status" check. This duplicated logic can drift. | src/superclaude/cli/sweep/probes.py:824-853; plan:46, plan:90 |
| F7 | Medium | The plan never says how `receipt.yaml` is written. If `kept_at` (`2026-12-04T05:40:03Z`) is written without quotes, `yaml.safe_load` reads it back as a datetime, and `parse_time` returns None for anything that is not a string. Task 6's window check then cannot run. No task tests the path where `contract keep` writes a copy and the sweep reads it: Task 8's accepted-copy run does not say how the copy is made. | src/superclaude/cli/sweep/probes.py:484-491; plan:46, plan:104, plan:132 |
| F8 | Medium | The new rule phrase "bound to" checks nothing, because WORKER-CONTRACT.md already contains it twice. The bound-Run part of the keep-at-admit rule is therefore not actually tested. | src/superclaude/core/WORKER-CONTRACT.md:93, 367; plan:147 |
| F9 | Medium (consumer-unknown) | The new rule says "never run `orca worktree rm` before `--check` exits 0 for that dispatch" and has no exception. The existing text says "a discarded experiment is removed without merging". The plan does not settle whether a discarded or never-admitted child needs a keep and a `--check` first, or is exempt. As written, the two rules conflict. | src/superclaude/core/WORKER-CONTRACT.md:292; plan:145 |
| F10 | Note | The constraint says "Nothing is written under `.dev/issues/` or `.dev/tasks/`" without saying what it covers. Tasks 6 and 10 write `./artifacts/*.md` into the plan package, which is under `.dev/tasks/`. The constraint is meant to cover kept copies only, so this is a wording fix. | plan:21, plan:104, plan:160 |
| F11 | Note | Task 4's `.gitignore` test, "no line ignores `.dev/tasks`", must skip comment lines and lines starting with `!`. The existing lines 83-85 contain `.dev/tasks`, so a plain search for the text would fail. | .gitignore:83-85; plan:73 |
| F12 | Note | The plan does not give the shape of a `RULE_PHRASES` entry, which is `(identifier or None, [phrases])`, and `_check_rule` unpacks it that way. **This settles part of T1 candidate C4:** apart from F3, the planned entry fits once that shape is used. | tests/skills/test_worker_contract.py:24-26, 1252-1258; plan:147 |
| F13 | Note | The skip text always says "dispatch_ended absent", even though the check is also skipped when `dispatch_started` is absent. | plan:104 |

## Correctness gaps (advisory, does not gate)

| # | Correctness gap | Location | Sibling disagreement | Evidence (file:line) |
|---|-----------------|----------|----------------------|----------------------|
| 1 | Orca outcome `partial` | Task 7's stricter rule for kept copies | `_SETTLED_OUTCOMES` counts Orca `partial` as settled, and an original is finished in that case. A kept `partial` copy with Orca `partial` fails `_STATUS_OUTCOME["partial"] == "succeeded"` and becomes a forced conflict. The spec does not say what should happen. | classify.py:103, classify.py:123-128, classify.py:366-378; plan:118 |

## Checked and found sound

- **T1 candidate C2 does not hold.** The sweep package imports nothing from `superclaude.*` (Grep found no match). `main.py` already loads `sweep_group` (and so `sweep.commands`) at start-up. So `contract.py` importing `sweep.commands` and `probes` creates no import loop and no new start-up cost.
- **Reusing `_check_root` is sound.** It raises `click.UsageError` and can be reused as is.
- **T1 candidate C3 holds up.** models.py documents "standard library only" and imports only the standard library and `.scope`. New string constants and a last field with a default keep every existing positional construction valid, including the `contract()` helper at test_classify.py:152-157, which passes `**kw`.
- **Task 5's anchors exist and the named reuse is real.** `_read_contracts` is at probes.py:2015, its one production caller at :1901, `WORKTREE_GONE_REASON` at :2001, and `_inside`, `_stable` and `_contract_from_text` at :674, :692 and :839. Rows are named `contract {obs.dispatch}` (:2027). `_scope_guard` keeps contracts inside `paths`, and the root comes first (:1763, :1968-1970), so an accepted copy survives it.
- **The existing positional test call still works.** It uses `_read_contracts(rows, (root,), NOW_T, sources)` (test_probes_allowlist.py:2547, :2569). A new keyword `root=None` keeps that call valid and leaves the existing removed-worktree test unchanged.
- **The forbidden-word test checks exact equality** against `FORBIDDEN_VERBS` (test_probes_allowlist.py:89-102, :563-572). Phrases like "kept copy refused: ..." do not collide.
- **Task 7's anchors exist.** `_STATUS_OUTCOME`, `_force_unknown` and `NOTE_INCONSISTENT` are present. `contract_problems` already has the commit-refused exception that Task 7 deliberately leaves out for kept copies.
- **Task 4's anchors exist.** The registration block at main.py:585-587 uses the stated deferred-import form, the `.gitignore` rule `.dev/sweeps/` is at line 256, and `tests/cli/test_issue_pipeline_registered.py` exists.
- **Task 8's anchors exist.** test_readonly.py uses `CliRunner`, `patch_orca` and `patch_git`. report.py:305-319 prints `coverage` and `unscanned`.
- **T1 candidate C5 holds up.** Task 10 stops as blocked instead of faking a step.
- **Scope.** The plan has no work outside the source. `--task` and `--root` are additions the plan itself flags, needed to fill the receipt and find the root.

## Self-confidence

0.80. F3 and F4 are certain. F5 depends on a worker having the sweep root as its worktree, which the issue says happened once [the case is INFERRED as recurring]. For F1, I read only one fixture's contents directly.

What I did not check: the full 5,530-line test_worker_contract.py beyond the matched phrases, report.py's JSON rendering at lines 915-917, and the contents of the other captured-worker-show fixtures.

<!-- orchestrator note: saved from the reviewer's reply; absolute path prefixes shortened to repo-relative. Reviewer model self-report: opus alias. -->
