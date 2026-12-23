# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md (149 lines; design spec for issue 1591)
Tasklist: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md (267 lines, 17 tasks, 9 phases, depth deep)
Grounding floor: Grep, Read and sed only (codegraph index_state error / graph:parse_failed; auggie not needed for a plan-versus-spec audit).

## Coverage (deterministic script, artifacts/coverage_map.py; matrix in artifacts/coverage-matrix.md and .json)

- Pass 1 (REQ ids): 4 parsed (REQ-1591001..004, spec lines 145-148), all 4 matched by exact id on `Covers:` lines. coverage_pct = 1.0.
- Pass 2: 36 quote-pinned rows INF-001..036, each verified verbatim on its cited spec line. 33 matched by containment (ratio 0.6 to 1.0), 3 unmatched: INF-005 (candidate-tree re-check, spec line 19; ratio 0.5), INF-018 (`bulky-evidence-cited` stays an owner stop, line 58; ratio 0.4), INF-034 (rollout slice order S4 before S5, line 137; ratio 0.111).
- coverage_pct_union = 37/40 = 0.925. S_dev_density = 3/40 = 0.075. inferred_count (36) > parsed_count (4), so coverage_degraded = parsed-sparse (Step 1B.2b).
- Reading the unmapped rows one by one: INF-005 is covered in substance by Task 9 (plan line 148, "In `plan_ledger` with `candidate=True` run the same check over the blobs of the candidate tree"), and INF-018 by Task 10 (plan line 164, "`bulky-evidence-cited` ... is never retried automatically"); both are lexical misses. INF-034 is a real deviation (finding F3).
- Containment matched some rows that the plan does not really cover (false positives of the lexical rule): INF-029 (spec line 113) matched Task 9 at 0.6 but no task edits the git skill refs (finding F2); INF-035 (spec line 137, every slice passes make test, lint and verify-sync) matched Task 2 at 0.714 but no per-slice gate exists (finding F9); INF-019 (spec line 65, `--limits`) matched Task 6 at 0.875 although Task 6 never names `--limits` (finding F7).

## Structural signals

S_scope = 17 tasks. S_domains = 5 (code: vcs_plan.py, worktree_cleanup.py, new cli/evidence; tests; docs and protocol text under skills/refs; config: pyproject.toml, .gitignore, .pre-commit-config.yaml; infra: .github/workflows/test.yml). S_dev_density = 0.075. implementation_coverage_pct: null (no abstract symbol in a plan).

## Findings (each tagged Grounded with file:line, or [INFERRED])

F1. Task 15 points at a plugin mirror that does not exist, and its acceptance line cannot be met. Plan line 233: "Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` ... and its `plugins/superclaude/` copy"; plan line 239: "both skill copies are byte-identical". `ls plugins/superclaude/skills` lists no pr-submit, reflect, troubleshoot, auggie or post-release directory (artifacts/verify_refs.out lines 64-69: "NOT-TRACKED-IN-PLUGINS skills/sc-pr-submit-protocol/SKILL.md"). Task 16 (plan line 249) correctly says "where a copy is tracked"; Task 15 does not. [Grounded]

F2. A file the design names is edited by no task. Spec line 113: "`skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason". Grep of the plan for `refs/commit.md` and `sc-git-protocol/SKILL` returns no match. Both files exist and both have tracked plugin mirrors (artifacts/verify_refs.out lines 54-55). Task 9 edits only `scripts/` of that skill. [Grounded]

F3. The plan's order contradicts the requirements' rollout order and its stated reason. Requirements line 312-313 (merged-requirements.md): "S4 `/sc:implement` and `/sc:workflow` producers ... S5 Guard wiring. The stage-plan check ... It comes after S4 so that in-flight runs get the helper before they get the refusal." Spec line 137 has the same order (S4 then S5). The plan puts the stage-plan guard (Task 9, plan lines 144-158) and the repairable refusal (Task 10) in Phase 6, before the protocol wording of Tasks 11-13 (Phase 7). Between Task 9 and Task 13 the executor of this very plan still writes raw `.log` evidence under the old wording. [Grounded for the order; the harm to this run is [INFERRED]: it depends on which copy of the git helper the executor loads after `make sync-dev`]

F4. Task 8 misses two `-qq` mentions. `tests/ci_support/test_selection_check.py:661` runs `--collect-only -qq` (it reads `record.json`, not stdout lines, so it still passes) and `docs/developer-guide/test-suite-and-ci.md:89` shows `ARGS="--collect-only -qq"` as the example that Task 8 changes in the Makefile comment (Makefile:25). Plan lines 133-140 name neither. [Grounded; impact on tests is nil, the doc example goes stale]

F5. The design's open fact is never checked. Spec line 141: "Open facts not checked in this design: ... whether `saved-paths.txt` lists each member of `ignored.tar.gz`". Requirements line 314 (S6) asks for "a test confirming that `saved-paths.txt` lists spool members". Grep of the plan for `saved-paths` returns nothing. The summary's `raw:` pointer (REQ-1591002) is only resolvable by a reader if the archive lists the spool members. [Grounded]

F6. Task 3 carries a garbled rule. Plan line 62: "the summary holds no tab-free CR". Requirements line 107 states the rule: "a CR before LF is dropped and any other lone CR is written as the two characters `\r`". The word "tab-free" has no source and an implementer cannot test it. [Grounded]

F7. Task 6 omits `[--limits <file>]` of the `check` verb (spec line 65). The requirements never mention `--limits` (0 hits), so the design added it; with no task naming it, its reader (the policy's limits table) is unspecified. [Grounded]

F8. Task 9 says to allow `cat-file -s` and `--batch-check` in `vcs_rules.py` "only if they are not already allowed"; they already are (`vcs_rules.py:199`: `"cat-file": _spec(["-e", "-t", "-s", "-p", "--batch", "--batch-check", "--buffer"])`). The clause is vacuous. [Grounded]

F9. Gate is only at the end. Requirements line 306: "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own." The plan states `make test` / `make lint` only at Task 8 (plan line 140) and Task 17 (plan line 266); the Constraints (plan line 19) require only `make sync-dev` and `make verify-sync`. [Grounded]

F10. Verified clean: every file named by a task exists (artifacts/verify_refs.out lines 1-50); every cited line matches the file (pyproject.toml:107-111, ci_selection.py:1139-1140, test_serial_guard.py:32, Makefile:25, .gitignore:85-92, .pre-commit-config.yaml:140, vcs_plan.py:1312 and 1317 and 1856 and 2349, worktree_cleanup.py:77-79 and 2966 and 4321, commit-step.md:145 and 152, retry.md:26 and 58 and 69, SKILL.md of implement 140-157, main.py:627); the two pinned test ids of Task 8 exist (test_selection_trials.py:211, test_serial_guard.py:54); the tracked plugin mirrors named for Tasks 2, 3, 9, 10, 11, 12, 13 exist. [Grounded]

F11. The range check of Task 15 may refuse this branch's own history. Plan line 240: "The CI job passes on the current branch history, shown by running the same command locally". Rule E3 (plan line 47: "any `.dev/` file over a calibrated size") and rule E1 (plan line 47) cover every `.dev/` path, and the branch the executor commits will carry `.dev/tasks/` package evidence and any `.dev/` file the run adds. Nothing in the plan says how the executor handles a legitimate large `.dev/` file of this branch. [INFERRED: depends on the limits Task 1 derives]

F12. Task 6 loads the policy from the installed copy before the checkout copy (plan line 105: "looking first in the installed copy ... then the project's synced copy ... then the checkout source folder"). During this run the installed copy can be older than the checkout copy that Tasks 2 and 3 edit, so the new `check` verb can run a stale or absent policy. [INFERRED; the lookup order itself is Grounded at plan line 105 and spec line 68]

## Recommendation

Repair F1, F2 and F3 before `/sc:implement`; add the saved-paths check (F5) and a per-task gate sentence (F9); reword F6; F4, F7 and F8 are notes. Checks after each repair: a Grep of the plan for `sc-git-protocol/refs/commit.md` (F2), for `saved-paths` (F5), for `tab-free` (F6) and for `plugins/superclaude/` in Task 15 (F1); and Task 9 listed after Task 13 in the plan (F3).
