053aad92156423345a44a4b69305577aa74039c2
Review one task for spec compliance.

Task brief: ## Task 5: Add the proof verbs `wave-check` for waves 1 to 5 to `scripts/creator.sh`

Depends on: Task 4

Serves: REQ-09, REQ-15, REQ-43, REQ-45 (design step 4, second part).

Extend `scripts/creator.sh` with `wave-check --run <run> --wave <n>` for waves 1 to 5, following the table "When a wave counts as finished" in section 2.3, section 2.2 "Inputs, outputs and proof fields per wave", and the saved-package resolution of section 4 ("First unfinished wave"). It prints exactly one line: `wave-check: ok <n>`, `wave-check: warn <n> <W-code> <detail>` or, with exit 1, `wave-check: refused <n> E-SKC-STEP-FAILED <status> [reason=<reason>] [<detail>]`. Wave 1 reads `intake.md` (`Status: complete`, no `<!-- fill -->`, the four Complexity result lines valid). Wave 2 reads the newest `<run>/brainstorm*/return-contract.yaml` (`success` ok; `partial` with `merged-requirements.md` warns `W-SKC-BRAINSTORM-PARTIAL`; anything else refused). Wave 3 reads the design contract (`worker_status: succeeded`), the spec file, the required topics, the `Template use` table with Kept, Changed, Dropped and Added rows or a reasoned none, registration and the exact line `Shape: pair` (missing is `E-SKC-NOT-A-PAIR`). Wave 4 resolves the saved Workflow `report_path` to exactly one package folder named by its id under `.dev/tasks/` in its `to-do` or its `done` state (both, neither or a mismatch is refused without replanning), then reads the package contract `status`, `review_verdict` and `reflect_status` (`W-SKC-REVIEW-SKIPPED` for `partial`, `failed` or `skipped`). Wave 5 reads the resolved package ledger `progress.md`: every task latest status `complete`, the last `FINAL:` record `FINAL: pass` with only `ARCHIVE:` records after it, `W-SKC-ARCHIVE-BLOCKED` for the package still in `to-do/` with `ARCHIVE: failed`. The script reads only mechanical proof fields; the session still checks the section 2.2 coverage meaning before advancing. A missing, unreadable or unlisted proof value counts as refused.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- `wave-check` prints one line of the three shapes above for each case of the table in section 2.3, and the exit code is 0 for `ok` and `warn` and 1 for `refused`.
- Run against hand-made proof folders in a temporary directory, brainstorm contracts with `status: success`, `partial`, `failed`, `dry-run`, no contract and no `merged-requirements.md` give `ok`, `warn W-SKC-BRAINSTORM-PARTIAL` and four refusals; ledgers with all tasks complete and `FINAL: pass`, with `ARCHIVE: failed`, with `FINAL: issues`, with a task record after the last `FINAL: pass`, with no `FINAL:` record and with one incomplete task give `ok`, `warn W-SKC-ARCHIVE-BLOCKED` and four refusals; the log is `./artifacts/t5-smoke.log`.
- An unresolved package identity (both locations, neither, or a mismatched contract) is refused with `E-SKC-STEP-FAILED` and changes no file under `.dev/tasks/`.
- The script still types no branch name and `bash -n` passes.

AC ids: T5.AC1, T5.AC2, T5.AC3, T5.AC4, T5.AC5
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 053aad92156423345a44a4b69305577aa74039c2
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log
new file mode 100644
index 000000000..194d700c5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log
@@ -0,0 +1,258 @@
+# Task 5 smoke log: wave-check for waves 1 to 5 against hand-made proof folders
+# run on 2026-12-22T20:57:04Z with: bash /tmp/t5/smoke.sh (fixtures are built in a temporary repository)
+
+$ bash -n creator.sh
+bash -n: exit 0
+
+temporary repository: /tmp/t5-repo.QRRoEM (created by this script, removed at the end)
+=== wave 1: intake.md
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-ok/ --wave 1
+wave-check: ok 1
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-status/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED intake_unfinished the first line is not Status: complete
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-fill/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED intake_unfinished fill_marker_line=7
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-sum/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED complexity_lines the Sum line is missing or holds a value outside its set
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-rating/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED complexity_lines the Rating line is missing or holds a value outside its set
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-depth/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED complexity_lines the Workflow depth line is missing or holds a value outside its set
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w1-none/ --wave 1
+wave-check: refused 1 E-SKC-STEP-FAILED no_intake .dev/skill-creator/w1-none/intake.md
+exit=1
+  -> as expected
+=== wave 2: brainstorm contracts
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-success/ --wave 2
+wave-check: ok 2
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-partial/ --wave 2
+wave-check: warn 2 W-SKC-BRAINSTORM-PARTIAL .dev/skill-creator/w2-partial/brainstorm
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-failed/ --wave 2
+wave-check: refused 2 E-SKC-STEP-FAILED failed reason=no usable report directory folder=.dev/skill-creator/w2-failed/brainstorm
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-dry/ --wave 2
+wave-check: refused 2 E-SKC-STEP-FAILED dry-run folder=.dev/skill-creator/w2-dry/brainstorm
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-nocontract/ --wave 2
+wave-check: refused 2 E-SKC-STEP-FAILED no_contract .dev/skill-creator/w2-nocontract/brainstorm
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-nomerged/ --wave 2
+wave-check: refused 2 E-SKC-STEP-FAILED no_merged_requirements status=success folder=.dev/skill-creator/w2-nomerged/brainstorm
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-retry/ --wave 2
+wave-check: ok 2
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w2-retry-bad/ --wave 2
+wave-check: refused 2 E-SKC-STEP-FAILED failed folder=.dev/skill-creator/w2-retry-bad/brainstorm-2
+exit=1
+  -> as expected
+=== wave 3: design contract and spec
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-ok/ --wave 3
+wave-check: ok 3
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-none/ --wave 3
+wave-check: ok 3
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nonebare/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_none_unreasoned
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noadded/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_missing
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-emptyrow/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_row_empty
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-notu/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Template use
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-notopic/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Evaluation
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nopair/ --wave 3
+wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-failed/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED worker_failed folder=.dev/skill-creator/w3-failed/design
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nospec/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED no_spec .dev/skill-creator/w3-nospec/design
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nocontract/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED no_contract .dev/skill-creator/w3-nocontract/design
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-retry/ --wave 3
+wave-check: ok 3
+exit=0
+  -> as expected
+=== wave 4: workflow contract and one resolved package
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-ok/ --wave 4
+wave-check: ok 4
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-warn/ --wave 4
+wave-check: warn 4 W-SKC-REVIEW-SKIPPED reflect_status=partial reflect_report_path=/tmp/reflect/REPORT.md
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-skip/ --wave 4
+wave-check: warn 4 W-SKC-REVIEW-SKIPPED reflect_status=skipped reflect_report_path=/tmp/reflect/REPORT.md
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-failrev/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED review_fail open_blockers=[F1, F2]
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-pfail/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED package_status_failed package=.dev/tasks/to-do/P-pfail
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-wpart/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED worker_partial folder=.dev/skill-creator/w4-wpart/workflow
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-stop/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED worker_failed reason=E-NO-SOURCE folder=.dev/skill-creator/w4-stop/workflow
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-null/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED package_unresolved no usable report_path in the newest workflow contract
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-both/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED package_both_locations P-both is in to-do and in done
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-neither/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED package_missing P-gone is in neither to-do nor done
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-mism/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED package_mismatch the package contract names OTHER-ID, the report_path names P-mism
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-arch/ --wave 4
+wave-check: ok 4
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w4-nocontract/ --wave 4
+wave-check: refused 4 E-SKC-STEP-FAILED no_contract .dev/skill-creator/w4-nocontract/workflow
+exit=1
+  -> as expected
+=== wave 5: package ledgers
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-ok/ --wave 5
+wave-check: ok 5
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-warn/ --wave 5
+wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED package=to-do
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-issues/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED final_issues FINAL: issues evidence=./artifacts/f.log:3 state=2222222222222222222222222222222222222222222222222222222222222222
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-stale/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED stale_final FINAL: pass evidence=./artifacts/f.log:3 state=2222222222222222222222222222222222222222222222222222222222222222
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-nofinal/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED no_final no FINAL record
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-incomplete/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED task_not_complete T2=blocked
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-nostart/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED task_not_complete T2=none
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-donefail/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED archive_failed FINAL: pass evidence=./artifacts/f.log:3 state=2222222222222222222222222222222222222222222222222222222222222222
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-notarch/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED not_archived the package is still in to-do and no ARCHIVE: failed record ends the ledger
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-retry/ --wave 5
+wave-check: ok 5
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-noledger/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED no_ledger .dev/tasks/to-do/L-nol/progress.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w5-unresolved/ --wave 5
+wave-check: refused 5 E-SKC-STEP-FAILED package_missing L-zzz is in neither to-do nor done
+exit=1
+  -> as expected
+=== usage errors
+$ creator.sh wave-check --run .dev/skill-creator/w1-ok/ --wave 6  -> exit=2 : creator.sh wave-check: wave 6 is not available in this version of the script
+$ creator.sh wave-check --run .dev/skill-creator/w1-ok/ --wave 0  -> exit=2 : creator.sh wave-check: wave 0 is not available in this version of the script
+$ creator.sh wave-check --run .dev/skill-creator/w1-ok/ --wave x  -> exit=2 : creator.sh wave-check: --wave takes a number from 1 to 7
+$ creator.sh wave-check --run .dev/skill-creator/w1-ok/   -> exit=2 : creator.sh wave-check: --wave takes a number from 1 to 7
+$ creator.sh wave-check --run .dev/skill-creator/nope/ --wave 1 -> exit=2 : creator.sh wave-check: the run folder .dev/skill-creator/nope does not exist
+=== read-only check
+tree under .dev/ and git status identical before and after every wave-check on every case: yes
+=== summary: pass=52 fail=0
+
+# Addendum: wave 3 re-run after the fix to F1.1 (a spec with no Shape heading must give E-SKC-NOT-A-PAIR)
+# run on 2026-12-22T21:03:47Z with: bash /tmp/t5fix/rerun.sh (only the wave 3 Shape cases and their neighbours; the 52 results above are from the first run and are unchanged)
+=== wave 3 re-run after the fix to the Shape check
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-ok/ --wave 3
+wave-check: ok 3
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshapesec/ --wave 3
+wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-noshapesec/design/x-spec.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nopair/ --wave 3
+wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-notopic/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Evaluation
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshape-notopic/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Evaluation
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshape-notu/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Template use
+exit=1
+  -> as expected
+=== summary: pass=6 fail=0
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index 921ccd7bb..72ae82996 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -657,6 +657,453 @@ v_name_check() {
     printf 'name-check: ok %s\n' "$name"
 }
 
+# ---------------------------------------------------------------------------------------
+# wave-check --run <run> --wave <n>   (waves 1 to 5 here; waves 6 and 7 come with the
+# publication verbs). The result of a wave is set by wc_run in WC_KIND (ok|warn|refused),
+# WC_CODE, WC_STATUS, WC_REASON and WC_DETAIL, so that next can reuse it without printing.
+# Only mechanical proof fields are read; the session still checks what they mean.
+# A proof that is missing, unreadable or holds a value not listed counts as refused.
+# ---------------------------------------------------------------------------------------
+
+WC_KIND=""
+WC_CODE=""
+WC_STATUS=""
+WC_REASON=""
+WC_DETAIL=""
+PKG_ID=""
+PKG_DIR=""
+PKG_LOC=""
+
+# oneline <text>: the text on one line, whitespace squeezed.
+oneline() { printf '%s' "$*" | tr '\n\t\r' '   ' | tr -s ' ' | sed -e 's/^ //' -e 's/ $//'; }
+
+# yaml_get <file> <key>: the value of a top-level "key: value" line (quotes and a trailing
+# comment removed); prints nothing when the key is absent.
+yaml_get() {
+    local v
+    v=$(sed -n "s/^$2:[[:space:]]*//p" "$1" 2>/dev/null | head -n 1 | tr -d '\r')
+    printf '%s' "$v" | sed -e 's/[[:space:]]#.*$//' -e 's/[[:space:]]*$//' -e 's/^"\(.*\)"$/\1/' -e "s/^'\(.*\)'\$/\1/"
+}
+
+# section_of <file> <title>: the lines under the first heading whose text starts with the
+# title (any case; a number, backticks or stars before it are ignored), down to the next
+# heading of the same or a higher level. Exit 1 when there is no such heading.
+section_of() {
+    awk -v t="$(printf '%s' "$2" | tr '[:upper:]' '[:lower:]')" '
+        function lvl(s) {
+            if (match(s, /^#+/) && substr(s, RLENGTH + 1, 1) ~ /[ \t]/) return RLENGTH
+            return 0
+        }
+        {
+            l = lvl($0)
+            if (l > 0) {
+                if (on && l <= lv) exit
+                if (!on) {
+                    h = substr($0, l + 1)
+                    sub(/^[ \t]+/, "", h)
+                    sub(/^[0-9]+(\.[0-9]+)*\.?[ \t]+/, "", h)
+                    sub(/^[`*_"]+/, "", h)
+                    if (index(tolower(h), t) == 1) { on = 1; lv = l; found = 1; next }
+                }
+            }
+        }
+        on { print }
+        END { exit found ? 0 : 1 }
+    ' "$1"
+}
+
+wc_fail() {
+    WC_KIND=refused
+    WC_STATUS=$1
+    WC_REASON=${2:-}
+    WC_DETAIL=${3:-}
+}
+
+wc_warn() {
+    WC_KIND=warn
+    WC_CODE=$1
+    WC_DETAIL=${2:-}
+}
+
+# resolve_package: the one package folder of the saved workflow report_path (an id from
+# <id>/<id>.md), in to-do or in done and never in both, holding its plan. Sets PKG_ID,
+# PKG_DIR and PKG_LOC; on a failure it sets the refusal and returns 1. Reads only.
+resolve_package() {
+    local t d slug
+    PKG_ID=$(saved_package_id)
+    if [ -z "$PKG_ID" ] || ! [[ "$PKG_ID" =~ ^[A-Za-z0-9_][A-Za-z0-9._-]*$ ]]; then
+        wc_fail package_unresolved "" "no usable report_path in the newest workflow contract"
+        return 1
+    fi
+    t=".dev/tasks/to-do/$PKG_ID"
+    d=".dev/tasks/done/$PKG_ID"
+    if [ -e "$t" ] && [ -e "$d" ]; then
+        wc_fail package_both_locations "" "$PKG_ID is in to-do and in done"
+        return 1
+    fi
+    if [ -d "$t" ]; then
+        PKG_DIR=$t
+        PKG_LOC=to-do
+    elif [ -d "$d" ]; then
+        PKG_DIR=$d
+        PKG_LOC=done
+    else
+        wc_fail package_missing "" "$PKG_ID is in neither to-do nor done"
+        return 1
+    fi
+    if [ ! -f "$PKG_DIR/$PKG_ID.md" ] || [ ! -r "$PKG_DIR/$PKG_ID.md" ]; then
+        wc_fail no_plan "" "$PKG_DIR/$PKG_ID.md"
+        return 1
+    fi
+    if [ -f "$PKG_DIR/return-contract.yaml" ]; then
+        slug=$(yaml_get "$PKG_DIR/return-contract.yaml" slug)
+        if [ -n "$slug" ] && [ "$slug" != "$PKG_ID" ]; then
+            wc_fail package_mismatch "" "the package contract names $slug, the report_path names $PKG_ID"
+            return 1
+        fi
+    fi
+    return 0
+}
+
+# wave 1: intake.md holds Status: complete, no fill marker and four valid Complexity lines.
+wc_wave1() {
+    local f="$RUN_REL/intake.md" first n label v
+    if [ ! -f "$f" ] || [ ! -r "$f" ]; then
+        wc_fail no_intake "" "$f"
+        return
+    fi
+    first=$(head -n 1 "$f" | tr -d '\r')
+    if [ "$first" != "Status: complete" ]; then
+        wc_fail intake_unfinished "" "the first line is not Status: complete"
+        return
+    fi
+    n=$(grep -nF -m 1 '<!-- fill -->' "$f" | cut -d: -f1)
+    if [ -n "$n" ]; then
+        wc_fail intake_unfinished "" "fill_marker_line=$n"
+        return
+    fi
+    for label in Sum Rating "Brainstorm depth" "Workflow depth"; do
+        v=$(sed -n "s/^$label:[[:space:]]*//p" "$f" | head -n 1 | tr -d '\r' | sed 's/[[:space:]]*$//')
+        case "$label" in
+            Sum) { [[ "$v" =~ ^[0-9]+$ ]] && [ "${#v}" -le 2 ] && [ "$v" -le 14 ]; } || v="" ;;
+            Rating) case "$v" in Simple | Medium | Complex) ;; *) v="" ;; esac ;;
+            *) case "$v" in quick | standard | deep) ;; *) v="" ;; esac ;;
+        esac
+        if [ -z "$v" ]; then
+            wc_fail complexity_lines "" "the $label line is missing or holds a value outside its set"
+            return
+        fi
+    done
+    WC_KIND=ok
+}
+
+# wave 2: the newest brainstorm contract and merged-requirements.md in the same folder.
+wc_wave2() {
+    local f c st
+    f=$(newest_folder brainstorm)
+    c="$f/return-contract.yaml"
+    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
+        wc_fail no_contract "" "${f:-$RUN_REL/brainstorm}"
+        return
+    fi
+    st=$(yaml_get "$c" status)
+    case "$st" in
+        success | partial)
+            if [ ! -f "$f/merged-requirements.md" ] || [ ! -r "$f/merged-requirements.md" ]; then
+                wc_fail no_merged_requirements "$(oneline "$(yaml_get "$c" reason)")" "status=$st folder=$f"
+            elif [ "$st" = success ]; then
+                WC_KIND=ok
+            else
+                wc_warn W-SKC-BRAINSTORM-PARTIAL "$f"
+            fi
+            ;;
+        *)
+            wc_fail "$(oneline "${st:-none}")" "$(oneline "$(yaml_get "$c" reason)")" "folder=$f"
+            ;;
+    esac
+}
+
+# The fourteen topics the spec must cover (a heading whose text starts with each). The
+# fifteenth, Shape, is judged last: no Shape heading or no line Shape: pair is E-SKC-NOT-A-PAIR.
+SPEC_TOPICS=(
+    "In plain words" "Name" "Command" "Files of the new skill" "Waves" "Nesting"
+    "Error handling" "Will Do" "Tests" "Registration" "Verify" "Evaluation" "Template use"
+    "Open items"
+)
+
+# template_use_verdict <text>: one word for the Template use section: ok, added_missing,
+# added_row_empty or added_none_unreasoned. Kept, Changed or Dropped rows must exist too
+# (kept_rows_missing); the four starter files must each be named (starters_missing).
+template_use_verdict() {
+    local text=$1 s
+    for s in command.md skill-body.md ref.md test_skill.py; do
+        grep -qF -- "$s" <<<"$text" || {
+            printf 'starters_missing'
+            return
+        }
+    done
+    awk '
+        function clean(c) { gsub(/[`*_ \t\r]/, "", c); return tolower(c) }
+        /^[ \t]*\|/ {
+            line = $0
+            sub(/^[ \t]*\|/, "", line)
+            sub(/\|[ \t\r]*$/, "", line)
+            k = split(line, cell, "|")
+            sep = 1; filled = 0; dec = ""
+            for (i = 1; i <= k; i++) {
+                c = clean(cell[i])
+                if (c != "" && c !~ /^[-:]+$/) { sep = 0; filled++ }
+                if (c == "kept" || c == "changed" || c == "dropped") dec = "k"
+                if (c ~ /^added/ && (length(c) == 5 || substr(c, 6, 1) !~ /[a-z]/)) dec = "a"
+            }
+            if (sep) next
+            if (dec == "k") kept++
+            if (dec == "a") { if (filled >= 3) added++; else empty++ }
+            next
+        }
+        {
+            low = tolower($0)
+            if (!hold && match(low, /added[*: \t]*none/)) {
+                none = 1; hold = NR; restline = substr($0, RSTART + RLENGTH)
+            } else if (hold && NR > hold && !got && $0 !~ /^[ \t]*$/) {
+                nextline = $0; got = 1
+            }
+        }
+        END {
+            if (!kept) { print "kept_rows_missing"; exit }
+            if (added) { print "ok"; exit }
+            if (none) {
+                t = restline; gsub(/[^A-Za-z0-9 ]/, " ", t); n = split(t, w, " ")
+                if (n < 3) { t = nextline; gsub(/[^A-Za-z0-9 ]/, " ", t); n = split(t, w, " ") }
+                print (n >= 3 ? "ok" : "added_none_unreasoned"); exit
+            }
+            print (empty ? "added_row_empty" : "added_missing")
+        }
+    ' <<<"$text"
+}
+
+# wave 3: the newest design contract, the spec, its topics, Template use, Registration and
+# the line Shape: pair.
+wc_wave3() {
+    local f c ws s t miss tu verdict n rg sh
+    local -a specs=()
+    f=$(newest_folder design)
+    c="$f/return-contract.yaml"
+    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
+        wc_fail no_contract "" "${f:-$RUN_REL/design}"
+        return
+    fi
+    ws=$(yaml_get "$c" worker_status)
+    if [ "$ws" != succeeded ]; then
+        wc_fail "worker_$(oneline "${ws:-none}")" "$(oneline "$(yaml_get "$c" reason)")" "folder=$f"
+        return
+    fi
+    for s in "$f"/*-spec.md; do
+        [ -f "$s" ] && specs+=("$s")
+    done
+    if [ "${#specs[@]}" -eq 0 ]; then
+        wc_fail no_spec "" "$f"
+        return
+    fi
+    if [ "${#specs[@]}" -gt 1 ]; then
+        wc_fail ambiguous_spec "" "${specs[*]}"
+        return
+    fi
+    s=${specs[0]}
+    if [ ! -r "$s" ]; then
+        wc_fail no_spec "" "$s is not readable"
+        return
+    fi
+    miss=""
+    for t in "${SPEC_TOPICS[@]}"; do
+        section_of "$s" "$t" >/dev/null || miss+="${miss:+, }$t"
+    done
+    if [ -n "$miss" ]; then
+        wc_fail spec_topics_missing "" "missing=$miss"
+        return
+    fi
+    tu=$(section_of "$s" "Template use")
+    verdict=$(template_use_verdict "$tu")
+    if [ "$verdict" != ok ]; then
+        wc_fail template_use_incomplete "" "$verdict"
+        return
+    fi
+    rg=$(section_of "$s" Registration)
+    n=$(grep -ci 'needed' <<<"$rg" || true)
+    if [ "${n:-0}" -lt 10 ]; then
+        wc_fail registration_incomplete "" "needed_lines=${n:-0}"
+        return
+    fi
+    sh=$(section_of "$s" Shape)
+    if ! grep -Eq '^Shape: pair[[:space:]]*$' <<<"$sh"; then
+        WC_CODE=E-SKC-NOT-A-PAIR
+        wc_fail no_shape_pair "" "$s"
+        return
+    fi
+    WC_KIND=ok
+}
+
+# wave 4: the newest workflow contract, the one resolved package and its contract.
+wc_wave4() {
+    local f c ws rs pc st rv rf rp
+    f=$(newest_folder workflow)
+    c="$f/return-contract.yaml"
+    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
+        wc_fail no_contract "" "${f:-$RUN_REL/workflow}"
+        return
+    fi
+    ws=$(yaml_get "$c" worker_status)
+    rs=$(oneline "$(yaml_get "$c" reason)")
+    if [ "$ws" != succeeded ]; then
+        wc_fail "worker_$(oneline "${ws:-none}")" "$rs" "folder=$f"
+        return
+    fi
+    case "$rs" in E-*)
+        wc_fail stop_code "$rs" "folder=$f"
+        return
+        ;;
+    esac
+    resolve_package || return
+    pc="$PKG_DIR/return-contract.yaml"
+    if [ ! -f "$pc" ] || [ ! -r "$pc" ]; then
+        wc_fail no_package_contract "" "$pc"
+        return
+    fi
+    st=$(yaml_get "$pc" status)
+    if [ "$st" != success ]; then
+        wc_fail "package_status_$(oneline "${st:-none}")" "" "package=$PKG_DIR"
+        return
+    fi
+    rv=$(yaml_get "$pc" review_verdict)
+    if [ "$rv" = FAIL ]; then
+        wc_fail review_fail "" "open_blockers=$(oneline "$(yaml_get "$pc" open_blockers)")"
+        return
+    fi
+    rf=$(yaml_get "$pc" reflect_status)
+    case "$rf" in
+        success) WC_KIND=ok ;;
+        partial | failed | skipped)
+            rp=$(oneline "$(yaml_get "$pc" reflect_report_path)")
+            wc_warn W-SKC-REVIEW-SKIPPED "reflect_status=$rf reflect_report_path=${rp:-none}"
+            ;;
+        *) wc_fail bad_reflect_status "" "reflect_status=$(oneline "${rf:-none}")" ;;
+    esac
+}
+
+# ledger_verdict <ledger> <location>: one line, "ok", "warn <W-code> <detail>" or
+# "refused <status> <detail>", from the records of the package ledger (grammar of the
+# implement skill ledger reference): the latest status record of every task, the last
+# FINAL record, and what follows it.
+ledger_verdict() {
+    awk -v loc="$2" '
+        function clip(s) { return substr(s, 1, 200) }
+        /^T[0-9A-Za-z.-]+:[ \t]/ {
+            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
+            if (!(id in seen)) { seen[id] = 1; order[++n] = id }
+            if ($2 == "complete" || $2 == "blocked") { if ($3 ~ /^verdict=/) st[id] = $2 }
+            if (final != "") stale = 1
+            next
+        }
+        /^FINAL:/ { final = $0; fkind = $2; stale = 0; arch = 0; lastarch = ""; anyfail = 0; next }
+        /^ARCHIVE:/ {
+            if (final != "") { arch++; lastarch = $2; if ($2 == "failed") anyfail = 1 }
+            next
+        }
+        /^[ \t]*$/ { next }
+        NR == 1 && /^#/ { next }
+        { if (final != "") stale = 1 }
+        END {
+            if (n == 0) { print "refused no_tasks the ledger names no task"; exit }
+            for (i = 1; i <= n; i++) {
+                if (st[order[i]] != "complete") {
+                    print "refused task_not_complete T" order[i] "=" (st[order[i]] == "" ? "none" : st[order[i]]); exit
+                }
+            }
+            if (final == "") { print "refused no_final no FINAL record"; exit }
+            if (stale) { print "refused stale_final " clip(final); exit }
+            if (fkind != "pass") { print "refused final_" fkind " " clip(final); exit }
+            if (loc == "done") {
+                if (anyfail) { print "refused archive_failed " clip(final); exit }
+                print "ok"; exit
+            }
+            if (arch > 0 && lastarch == "failed") { print "warn W-SKC-ARCHIVE-BLOCKED package=" loc; exit }
+            print "refused not_archived the package is still in to-do and no ARCHIVE: failed record ends the ledger"
+        }
+    ' "$1"
+}
+
+# wave 5: the package ledger of the one resolved package.
+wc_wave5() {
+    local led out kind rest
+    resolve_package || return
+    led="$PKG_DIR/progress.md"
+    if [ ! -f "$led" ] || [ ! -r "$led" ]; then
+        wc_fail no_ledger "" "$led"
+        return
+    fi
+    out=$(ledger_verdict "$led" "$PKG_LOC")
+    kind=${out%% *}
+    rest=""
+    [ "$out" = "$kind" ] || rest=${out#* }
+    case "$kind" in
+        ok) WC_KIND=ok ;;
+        warn) wc_warn "${rest%% *}" "${rest#* }" ;;
+        *) wc_fail "${rest%% *}" "" "$([ "$rest" = "${rest%% *}" ] || printf '%s' "${rest#* }")" ;;
+    esac
+}
+
+# wc_run <n>: set the WC_ variables for wave n (1 to 5 here).
+wc_run() {
+    WC_KIND=""
+    WC_CODE=E-SKC-STEP-FAILED
+    WC_STATUS=""
+    WC_REASON=""
+    WC_DETAIL=""
+    case "$1" in
+        1) wc_wave1 ;;
+        2) wc_wave2 ;;
+        3) wc_wave3 ;;
+        4) wc_wave4 ;;
+        5) wc_wave5 ;;
+        *) usage_err "wave $1 is not available in this version of the script" ;;
+    esac
+    [ -n "$WC_KIND" ] || usage_err "wave $1 gave no result"
+}
+
+v_wave_check() {
+    local run="" wave="" line
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            --wave)
+                [ $# -ge 2 ] || usage_err "--wave needs a number"
+                wave=$2
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    [[ "$wave" =~ ^[0-9]$ ]] || usage_err "--wave takes a number from 1 to 7"
+    init_top
+    parse_run_arg "$run"
+    wc_run "$wave"
+    case "$WC_KIND" in
+        ok) printf 'wave-check: ok %s\n' "$wave" ;;
+        warn) printf 'wave-check: warn %s %s %s\n' "$wave" "$WC_CODE" "$WC_DETAIL" ;;
+        *)
+            line="wave-check: refused $wave $WC_CODE $WC_STATUS"
+            [ -z "$WC_REASON" ] || line+=" reason=$WC_REASON"
+            [ -z "$WC_DETAIL" ] || line+=" $WC_DETAIL"
+            printf '%s\n' "$line"
+            exit 1
+            ;;
+    esac
+}
+
 # ---------------------------------------------------------------------------------------
 # Dispatch
 # ---------------------------------------------------------------------------------------
@@ -674,7 +1121,8 @@ case "$VERB" in
     baseline) v_baseline "$@" ;;
     stage-guard) v_stage_guard "$@" ;;
     name-check) v_name_check "$@" ;;
-    next | wave-check | snapshot | build-check | stage-plan | record-commit | gate | push-check | record-push | pr-lookup)
+    wave-check) v_wave_check "$@" ;;
+    next | snapshot | build-check | stage-plan | record-commit | gate | push-check | record-push | pr-lookup)
         usage_err "the verb is not available in this version of the script"
         ;;
     *) usage_err "unknown verb" ;;

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log
index 1d4dd4b70..194d700c5 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log
@@ -227,3 +227,32 @@ $ creator.sh wave-check --run .dev/skill-creator/nope/ --wave 1 -> exit=2 : crea
 === read-only check
 tree under .dev/ and git status identical before and after every wave-check on every case: yes
 === summary: pass=52 fail=0
+
+# Addendum: wave 3 re-run after the fix to F1.1 (a spec with no Shape heading must give E-SKC-NOT-A-PAIR)
+# run on 2026-12-22T21:03:47Z with: bash /tmp/t5fix/rerun.sh (only the wave 3 Shape cases and their neighbours; the 52 results above are from the first run and are unchanged)
+=== wave 3 re-run after the fix to the Shape check
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-ok/ --wave 3
+wave-check: ok 3
+exit=0
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshapesec/ --wave 3
+wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-noshapesec/design/x-spec.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-nopair/ --wave 3
+wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-notopic/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Evaluation
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshape-notopic/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Evaluation
+exit=1
+  -> as expected
+$ bash creator.sh wave-check --run .dev/skill-creator/w3-noshape-notu/ --wave 3
+wave-check: refused 3 E-SKC-STEP-FAILED spec_topics_missing missing=Template use
+exit=1
+  -> as expected
+=== summary: pass=6 fail=0
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index ed01dd175..72ae82996 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -823,9 +823,10 @@ wc_wave2() {
     esac
 }
 
-# The fifteen topics the spec must cover (a heading whose text starts with each).
+# The fourteen topics the spec must cover (a heading whose text starts with each). The
+# fifteenth, Shape, is judged last: no Shape heading or no line Shape: pair is E-SKC-NOT-A-PAIR.
 SPEC_TOPICS=(
-    "In plain words" "Shape" "Name" "Command" "Files of the new skill" "Waves" "Nesting"
+    "In plain words" "Name" "Command" "Files of the new skill" "Waves" "Nesting"
     "Error handling" "Will Do" "Tests" "Registration" "Verify" "Evaluation" "Template use"
     "Open items"
 )

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:827-831,917-923 anchor="wave-check prints one line of the three shapes above for each case of the table in section 2.3" chk=y,n,n,n family=wave3-shape-code fix=take Shape out of SPEC_TOPICS so a spec with no Shape section reaches the final check and prints E-SKC-NOT-A-PAIR, keeping the other topics checked first first=start origin=new: A spec with no ## Shape section stops with E-SKC-STEP-FAILED spec_topics_missing missing=Shape; the table says a missing Shape: pair line is E-SKC-NOT-A-PAIR instead.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:827:# fifteenth, Shape, is judged last: no Shape heading or no line Shape: pair is E-SKC-NOT-A-PAIR.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:886:# the line Shape: pair.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:937:    sh=$(section_of "$s" Shape)
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:938:    if ! grep -Eq '^Shape: pair[[:space:]]*$' <<<"$sh"; then
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:939:        WC_CODE=E-SKC-NOT-A-PAIR
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:940:        wc_fail no_shape_pair "" "$s"
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:100:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:231:# Addendum: wave 3 re-run after the fix to F1.1 (a spec with no Shape heading must give E-SKC-NOT-A-PAIR)
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:232:# run on 2026-12-22T21:03:47Z with: bash /tmp/t5fix/rerun.sh (only the wave 3 Shape cases and their neighbours; the 52 re
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:233:=== wave 3 re-run after the fix to the Shape check
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:239:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-noshapesec/design/x-spec.md
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:243:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
