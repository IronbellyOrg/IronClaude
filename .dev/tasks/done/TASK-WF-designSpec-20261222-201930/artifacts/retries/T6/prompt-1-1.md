7ed64d07d066a87420ebf3796753e51fab52862c
Review one task for spec compliance.

Task brief: ## Task 6: Add the ownership verbs `snapshot`, `build-check` and `stage-plan` to `scripts/creator.sh`

Depends on: Task 5

Serves: REQ-39, REQ-42, REQ-44 (Added: safe start and resume, design step 4, third part).

Extend `scripts/creator.sh` with the build records and the ownership rule of section 2.6: `snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build` (the format of `baseline.txt` plus the `attempt:` and `ledger-lines:` header lines, each file written once and later calls print `snapshot: kept <file>`, the `evidence:` section copied from implement's start trees with `git ls-tree -r`), `build-check --run <run>` (before the first and every later Implement call, including after a transfer or an interruption between planning and execution; compares the branch, HEAD, index and working tree with `baseline.txt` and the authorized planning outputs and checks every planned target; the stretches table; the two checks that use only implement's own records, including `archive_workspace.py --print-state` through `uv` with the installed script first and the project copy second; refusal prints `build-check: refused E-SKC-OWNERSHIP <stretch> <path>...` and writes `conflict.md`), and `stage-plan --run <run> --plan-id <id> --key <key>` (the approved set, the four lists of `stage.txt`, `stage-plan: adopt <40-hex>` for a run commit already at HEAD found by the `Skill-creator-run: <key>` trailer, refusals `E-SKC-OWNERSHIP` and `E-SKC-COMMIT`). Nothing is staged, reverted, reset, stashed or deleted by the script; a path of uncertain ownership is never published and no flag overrides it; the text claims no detection of concurrent edits, only the evidence rule of section 2.6 "Limits of the evidence".

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The three verbs print the one-line forms of section 2.8 and the stretch names `before_run`, `before_build`, `between_attempts`, `unexplained`, `completed_task_changed`, `after_build` and `head_moved` appear exactly as in section 2.6.
- In a temporary repository, `snapshot` run twice for one point prints `snapshot: written <file> <n>` then `snapshot: kept <file>` and leaves the file unchanged; `build-check` on a target changed after the baseline prints `build-check: refused E-SKC-OWNERSHIP before_build <path>` before any snapshot is written, writes `conflict.md` with the three sections of section 2.6, and leaves the file bytes and the index unchanged; `stage-plan` with a file edited after `after-build.txt` prints `stage-plan: refused E-SKC-OWNERSHIP after_build <path>`; the log is `./artifacts/t6-smoke.log`.
- A cut-off attempt with an unfinished task's changes and no end evidence is refused as `unexplained`, and the same tree with no such changes resumes with `build-check: ok`.
- The script contains no `git add`, `git commit`, `git push`, `git restore`, `git reset`, `git stash` or `git clean` command and still types no branch name.

AC ids: T6.AC1, T6.AC2, T6.AC3, T6.AC4, T6.AC5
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
Start sha: 7ed64d07d066a87420ebf3796753e51fab52862c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t6-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t6-smoke.log
new file mode 100644
index 000000000..7a11606aa
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t6-smoke.log
@@ -0,0 +1,426 @@
+################ A. before the first call: a planned target changed after the baseline
+=== a person edits a planned target after the baseline (waves 1 to 4)
+file sha256: 9581962ce2dfc460
+index: 7dfe005a5a4f5978
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/e783af5b819a
+build-check: refused E-SKC-OWNERSHIP before_build src/foo.py
+[exit 1]
+--- no snapshot was written:
+
+$ ls .dev/skill-creator/e783af5b819a
+baseline.txt
+conflict.md
+preflight.md
+workflow
+[exit 0]
+--- conflict.md:
+
+$ cat .dev/skill-creator/e783af5b819a/conflict.md
+Skill creator ownership conflict
+wave: 5
+checked: 2026-12-22T21:20:36Z
+paths:
+- src/foo.py	before_build	baseline.txt
+recovery:
+git status --short -- src/foo.py
+git diff -- src/foo.py
+[exit 0]
+file sha256: 9581962ce2dfc460
+index: 7dfe005a5a4f5978
+=== the person puts the file back: build-check ok, then snapshots
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/e783af5b819a
+build-check: ok checked=2
+[exit 0]
+=== snapshot before-build twice
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/e783af5b819a --at before-build
+snapshot: written .dev/skill-creator/e783af5b819a/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/e783af5b819a --at before-build
+snapshot: kept .dev/skill-creator/e783af5b819a/before-build.txt
+[exit 0]
+
+$ cmp /tmp/skc-t6.K3MG9s/b1.txt .dev/skill-creator/e783af5b819a/before-build.txt
+[exit 0]
+--- before-build.txt:
+
+$ cat .dev/skill-creator/e783af5b819a/before-build.txt
+Skill creator build record
+head: ace7d3ca61190ac22c021b0e3b31d94eb71db53a
+branch: feature/sample
+written: 2026-12-22T21:20:36Z
+attempt: 1
+ledger-lines: 2
+paths:
+??	-	2e9cab6d95d3277823e8223e19bda4e6735b0323	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+??	-	173d79d42f280f0ef076a90a7d67ec1db6faae0c	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+[exit 0]
+=== an unnamed non-target change is left alone
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/e783af5b819a
+build-check: ok checked=3
+[exit 0]
+
+################ B. one attempt, then the person edits between attempts and after the build
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/fb014bfd4336
+build-check: ok checked=2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fb014bfd4336 --at before-build
+snapshot: written .dev/skill-creator/fb014bfd4336/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fb014bfd4336 --at attempt-end
+snapshot: written .dev/skill-creator/fb014bfd4336/build-1-end.txt 3
+[exit 0]
+--- build-1-end.txt (note the evidence: section):
+
+$ cat .dev/skill-creator/fb014bfd4336/build-1-end.txt
+Skill creator build record
+head: 4aa85c8ce1ff81827bdc3bffe5c9cfd621875450
+branch: feature/sample
+written: 2026-12-22T21:20:37Z
+attempt: 1
+ledger-lines: 4
+paths:
+ M	b917a726c93f902e43291d9009d6488385133b67	a4b58db736083f3027b165a160ee0421a698e7e2	src/foo.py
+??	-	2e9cab6d95d3277823e8223e19bda4e6735b0323	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+??	-	990bf123e6d85c9598095cd309082099ba173383	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+evidence:
+eec21047316f6005d6b9669182a4bba919f3b1a6	unchanged	-
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fb014bfd4336 --at attempt-end
+snapshot: kept .dev/skill-creator/fb014bfd4336/build-1-end.txt
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/fb014bfd4336
+build-check: ok checked=2
+[exit 0]
+=== the person edits the delivered file between attempts
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/fb014bfd4336
+build-check: refused E-SKC-OWNERSHIP between_attempts src/foo.py
+[exit 1]
+=== after-build, then a person edit after the build is refused at wave 6
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fb014bfd4336 --at after-build
+snapshot: written .dev/skill-creator/fb014bfd4336/after-build.txt 3
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fb014bfd4336 --at after-build
+snapshot: kept .dev/skill-creator/fb014bfd4336/after-build.txt
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/fb014bfd4336 --plan-id TASK-WF-rehearsal-20261201-000000 --key fb014bfd4336
+stage-plan: ok stage=3 left_out=0
+[exit 0]
+--- stage.txt:
+
+$ cat .dev/skill-creator/fb014bfd4336/stage.txt
+Skill creator stage plan
+plan: TASK-WF-rehearsal-20261201-000000
+ledger: .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+stage:
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+- src/foo.py
+conflicts:
+left out:
+[exit 0]
+file sha256: 623abbbd34ffe594
+index: 7dfe005a5a4f5978
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/fb014bfd4336 --plan-id TASK-WF-rehearsal-20261201-000000 --key fb014bfd4336
+stage-plan: refused E-SKC-OWNERSHIP after_build src/foo.py
+[exit 1]
+file sha256: 623abbbd34ffe594
+index: 7dfe005a5a4f5978
+--- conflict.md:
+
+$ cat .dev/skill-creator/fb014bfd4336/conflict.md
+Skill creator ownership conflict
+wave: 6
+checked: 2026-12-22T21:20:38Z
+paths:
+- src/foo.py	after_build	after-build.txt
+recovery:
+git status --short -- src/foo.py
+git diff -- src/foo.py
+[exit 0]
+
+################ C. a cut-off attempt
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/0674ae6f7b06
+build-check: ok checked=2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/0674ae6f7b06 --at before-build
+snapshot: written .dev/skill-creator/0674ae6f7b06/before-build.txt 2
+[exit 0]
+=== the session was cut off with no change: resumes
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/0674ae6f7b06
+build-check: ok checked=2
+[exit 0]
+=== an unfinished task changed a planned file, no end record
+file sha256: a42611443b15aa3f
+index: 7dfe005a5a4f5978
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/0674ae6f7b06
+build-check: refused E-SKC-OWNERSHIP unexplained src/foo.py
+[exit 1]
+file sha256: a42611443b15aa3f
+index: 7dfe005a5a4f5978
+--- conflict.md:
+
+$ cat .dev/skill-creator/0674ae6f7b06/conflict.md
+Skill creator ownership conflict
+wave: 5
+checked: 2026-12-22T21:20:39Z
+paths:
+- src/foo.py	unexplained	attempt 1 has no end record and no matching FINAL digest covers it
+recovery:
+git status --short -- src/foo.py
+git diff -- src/foo.py
+[exit 0]
+=== the file is put back to the verified start state: resumes
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/0674ae6f7b06
+build-check: ok checked=2
+[exit 0]
+=== attempt 2 starts after the cut-off and carries the evidence
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/0674ae6f7b06 --at attempt-start
+snapshot: written .dev/skill-creator/0674ae6f7b06/build-2-start.txt 2
+[exit 0]
+--- build-2-start.txt:
+
+$ cat .dev/skill-creator/0674ae6f7b06/build-2-start.txt
+Skill creator build record
+head: 65792321ca412e2a821914ebb0abb54703d35a0f
+branch: feature/sample
+written: 2026-12-22T21:20:40Z
+attempt: 2
+ledger-lines: 3
+paths:
+??	-	2e9cab6d95d3277823e8223e19bda4e6735b0323	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+??	-	b865a05ff89120bd5639fa67c482ab11951d4a68	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+evidence:
+eec21047316f6005d6b9669182a4bba919f3b1a6	unchanged	-
+[exit 0]
+
+################ D. completed task changed by a later task; a head that moved
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/2b06b6b188eb --at before-build
+snapshot: written .dev/skill-creator/2b06b6b188eb/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/2b06b6b188eb --at attempt-end
+snapshot: written .dev/skill-creator/2b06b6b188eb/build-1-end.txt 4
+[exit 0]
+--- build-1-end.txt (evidence rows: tree, blob, path; a tree that differs nowhere has one unchanged marker):
+
+$ cat .dev/skill-creator/2b06b6b188eb/build-1-end.txt
+Skill creator build record
+head: 84bbbe966075aa95d21c9d02057dd674a122e5e5
+branch: feature/sample
+written: 2026-12-22T21:20:40Z
+attempt: 1
+ledger-lines: 6
+paths:
+ M	d0e0fd661801c4c3bce1ec217d272b788e2a4955	9582f937f3e89c8c9a61bcc375431f13e5e605d9	src/bar.py
+ M	b917a726c93f902e43291d9009d6488385133b67	4a95091ce0f6c3fc637e8d6b44539af5e7eac572	src/foo.py
+??	-	2e9cab6d95d3277823e8223e19bda4e6735b0323	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+??	-	f6fe7d8362e95f60251cd4db789831fe6c23572e	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+evidence:
+eec21047316f6005d6b9669182a4bba919f3b1a6	unchanged	-
+3ffbe1a01a8e17e8889ee247d7844b5a42347bf5	990bf123e6d85c9598095cd309082099ba173383	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+3ffbe1a01a8e17e8889ee247d7844b5a42347bf5	a4b58db736083f3027b165a160ee0421a698e7e2	src/foo.py
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/2b06b6b188eb
+build-check: refused E-SKC-OWNERSHIP completed_task_changed src/foo.py
+[exit 1]
+=== stage-plan: foo.py was changed by task 2, which does not name it
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/2b06b6b188eb --plan-id TASK-WF-rehearsal-20261201-000000 --key 2b06b6b188eb
+stage-plan: refused E-SKC-OWNERSHIP completed_task_changed src/foo.py
+[exit 1]
+=== a commit lands on the branch during the run
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/2b06b6b188eb
+build-check: refused E-SKC-OWNERSHIP head_moved HEAD
+[exit 1]
+
+################ E. finished build: FINAL digest with a fake uv (cut off before the end record)
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/e/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/964264dd69bd --at before-build
+snapshot: written .dev/skill-creator/964264dd69bd/before-build.txt 2
+[exit 0]
+=== the digest matches: the last stretch is explained
+
+$ env PATH=/tmp/skc-t6.K3MG9s/fakebin:/home/coder/.claude/rm-guard/0dfa9e81064efda69e58af0136d403a5:/home/coder/.config/orca/linux-orca-cli-shim:/home/coder/.local/bin:/opt/nvm/versions/node/v24.24.0/bin:/home/coder/.local/bin:/home/coder/bin:/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games FAKE_STATE=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/e/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/964264dd69bd
+build-check: ok checked=2
+[exit 0]
+=== the digest differs: a change after the final review
+
+$ env PATH=/tmp/skc-t6.K3MG9s/fakebin:/home/coder/.claude/rm-guard/0dfa9e81064efda69e58af0136d403a5:/home/coder/.config/orca/linux-orca-cli-shim:/home/coder/.local/bin:/opt/nvm/versions/node/v24.24.0/bin:/home/coder/.local/bin:/home/coder/bin:/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games FAKE_STATE=bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/e/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/964264dd69bd
+build-check: refused E-SKC-OWNERSHIP after_build src/foo.py
+[exit 1]
+--- conflict.md:
+
+$ cat .dev/skill-creator/964264dd69bd/conflict.md
+Skill creator ownership conflict
+wave: 5
+checked: 2026-12-22T21:20:42Z
+paths:
+- src/foo.py	after_build	FINAL state aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, now bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
+recovery:
+git status --short -- src/foo.py
+git diff -- src/foo.py
+[exit 0]
+
+################ G. start trees pruned from git: the evidence copied into the end record still explains the changes
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fc7bf84771b0 --at before-build
+snapshot: written .dev/skill-creator/fc7bf84771b0/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fc7bf84771b0 --at attempt-end
+snapshot: written .dev/skill-creator/fc7bf84771b0/build-1-end.txt 4
+[exit 0]
+--- build-1-end.txt:
+
+$ cat .dev/skill-creator/fc7bf84771b0/build-1-end.txt
+Skill creator build record
+head: be62dfa5a2550800e99145ed9d41f304a40db649
+branch: feature/sample
+written: 2026-12-22T21:20:43Z
+attempt: 1
+ledger-lines: 6
+paths:
+ M	d0e0fd661801c4c3bce1ec217d272b788e2a4955	9582f937f3e89c8c9a61bcc375431f13e5e605d9	src/bar.py
+ M	b917a726c93f902e43291d9009d6488385133b67	a4b58db736083f3027b165a160ee0421a698e7e2	src/foo.py
+??	-	2e9cab6d95d3277823e8223e19bda4e6735b0323	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+??	-	f6fe7d8362e95f60251cd4db789831fe6c23572e	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+evidence:
+eec21047316f6005d6b9669182a4bba919f3b1a6	unchanged	-
+3ffbe1a01a8e17e8889ee247d7844b5a42347bf5	990bf123e6d85c9598095cd309082099ba173383	.dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+3ffbe1a01a8e17e8889ee247d7844b5a42347bf5	a4b58db736083f3027b165a160ee0421a698e7e2	src/foo.py
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/fc7bf84771b0
+build-check: ok checked=2
+[exit 0]
+=== git drops the unreferenced trees (a throwaway repository only)
+
+$ git gc -q --prune=now
+[exit 0]
+
+$ git cat-file -e 3ffbe1a01a8e17e8889ee247d7844b5a42347bf5^{tree}
+fatal: Not a valid object name 3ffbe1a01a8e17e8889ee247d7844b5a42347bf5^{tree}
+[exit 128]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/fc7bf84771b0
+build-check: ok checked=2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/fc7bf84771b0 --at after-build
+snapshot: written .dev/skill-creator/fc7bf84771b0/after-build.txt 4
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/g/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/fc7bf84771b0 --plan-id TASK-WF-rehearsal-20261201-000000 --key fc7bf84771b0
+stage-plan: ok stage=4 left_out=0
+[exit 0]
+
+################ H. a task changed a path that its record does not name: the conflict names the tree
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/f3aae2227e52 --at before-build
+snapshot: written .dev/skill-creator/f3aae2227e52/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/f3aae2227e52 --at attempt-end
+snapshot: written .dev/skill-creator/f3aae2227e52/build-1-end.txt 4
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh build-check --run .dev/skill-creator/f3aae2227e52
+build-check: refused E-SKC-OWNERSHIP unexplained src/bar.py
+[exit 1]
+--- conflict.md:
+
+$ cat .dev/skill-creator/f3aae2227e52/conflict.md
+Skill creator ownership conflict
+wave: 5
+checked: 2026-12-22T21:20:45Z
+paths:
+- src/bar.py	unexplained	tree 627f34edb4520a1737c91e4808666a0befa93bd5
+recovery:
+git status --short -- src/bar.py
+git diff -- src/bar.py
+git diff 627f34edb4520a1737c91e4808666a0befa93bd5 -- src/bar.py
+[exit 0]
+
+################ I. left-out lists at wave 6 (a person's notes file, a .claude file, another package) and the adopt line
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/1d3ce7dccfd5 --at before-build
+snapshot: written .dev/skill-creator/1d3ce7dccfd5/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/1d3ce7dccfd5 --at attempt-end
+snapshot: written .dev/skill-creator/1d3ce7dccfd5/build-1-end.txt 3
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/1d3ce7dccfd5 --at after-build
+snapshot: written .dev/skill-creator/1d3ce7dccfd5/after-build.txt 3
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/1d3ce7dccfd5 --plan-id TASK-WF-rehearsal-20261201-000000 --key 1d3ce7dccfd5
+stage-plan: ok stage=3 left_out=3
+[exit 0]
+
+$ cat .dev/skill-creator/1d3ce7dccfd5/stage.txt
+Skill creator stage plan
+plan: TASK-WF-rehearsal-20261201-000000
+ledger: .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+stage:
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+- src/foo.py
+conflicts:
+left out:
+- .claude/local.md (not approved)
+- .dev/tasks/to-do/OTHER-PKG/other.md (other package: staged, not committed)
+- notes.txt (during the run)
+[exit 0]
+=== the run commit lands (a commit made by the harness only), commit.md not written: stage-plan adopts it
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/1d3ce7dccfd5 --plan-id TASK-WF-rehearsal-20261201-000000 --key 1d3ce7dccfd5
+stage-plan: adopt 21d0657a9f12526c344c1135fc7e70096757b24a
+[exit 0]
+=== a path outside the checkout in a files= field
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/k/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/1ec7ffee36b3 --at before-build
+snapshot: written .dev/skill-creator/1ec7ffee36b3/before-build.txt 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/k/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/1ec7ffee36b3 --plan-id TASK-WF-rehearsal-20261201-000000 --key 1ec7ffee36b3
+stage-plan: refused E-SKC-COMMIT outside_repo ../outside.txt
+[exit 1]
+
+################ F. usage and the script's own limits
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/k/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh snapshot --run .dev/skill-creator/1ec7ffee36b3 --at nowhere
+creator.sh snapshot: --at takes before-build, attempt-start, attempt-end or after-build
+[exit 2]
+
+$ env HOME=/tmp/skc-t6.K3MG9s/home bash /tmp/skc-t6.K3MG9s/k/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/1ec7ffee36b3 --plan-id TASK-WF-rehearsal-20261201-000000
+creator.sh stage-plan: --plan-id and --key are required
+[exit 2]
+=== the repository stays untouched by the script (git status lists only the run's own files):
+?? .dev/
+tmp: /tmp/skc-t6.K3MG9s
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index 72ae82996..ccf8ba649 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -1104,6 +1104,740 @@ v_wave_check() {
     esac
 }
 
+# ---------------------------------------------------------------------------------------
+# Build records and the ownership rule: snapshot, build-check, stage-plan (design 2.6)
+# The script only reads git and the run files. It never stages, reverts, resets, stashes or
+# deletes. A path whose owner cannot be shown is never published, and no flag overrides it.
+# It claims no detection of edits made while Implement runs: it compares what the records
+# (the baseline, the build records, Implement's own start trees and its FINAL digest) show.
+# ---------------------------------------------------------------------------------------
+
+LEDGER=""
+TASKS_TSV=""
+FILES_ANY=""
+FILES_DONE=""
+PLANNED=""
+NATT=0
+OWN_FIRST=1
+BASE_HEAD=""
+BASE_BRANCH=""
+OWN_STRETCH=""
+OWN_EVIDENCE=""
+CONF=()
+FIN_READY=0
+FIN_STATE=""
+FIN_MATCH=0
+PS_STATE=""
+PS_FILES=""
+
+# find_skill_file <skill> <file in it>: the installed copy first, the project copy second.
+find_skill_file() {
+    local c
+    for c in "${HOME:-/nonexistent}/.claude/skills/$1/$2" "$TOP/.claude/skills/$1/$2"; do
+        if [ -f "$c" ]; then
+            printf '%s' "$c"
+            return 0
+        fi
+    done
+    return 1
+}
+
+# load_run: the baseline values and the branch now (RUN_REL and TOP are set).
+load_run() {
+    [ -f "$RUN_REL/baseline.txt" ] || usage_err "$RUN_REL has no baseline.txt: run baseline first"
+    BASE_HEAD=$(rec_head "$RUN_REL/baseline.txt")
+    BASE_BRANCH=$(sed -n 's/^branch: //p' "$RUN_REL/baseline.txt" | head -n 1)
+    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
+}
+
+# need_package: the one saved package and its ledger path (the ledger may not exist yet).
+need_package() {
+    resolve_package || usage_err "the saved package cannot be resolved: $WC_STATUS $WC_DETAIL"
+    LEDGER="$PKG_DIR/progress.md"
+}
+
+# find_ledger: LEDGER from the saved package id without failing (empty when there is none).
+find_ledger() {
+    local id loc
+    LEDGER=""
+    id=$(saved_package_id)
+    [ -n "$id" ] || return 0
+    for loc in to-do done; do
+        if [ -f ".dev/tasks/$loc/$id/progress.md" ]; then
+            LEDGER=".dev/tasks/$loc/$id/progress.md"
+            break
+        fi
+    done
+    return 0
+}
+
+rec_head() { sed -n 's/^head: //p' "$1" | head -n 1; }
+
+rec_ledger_lines() {
+    local n
+    n=$(sed -n 's/^ledger-lines: //p' "$1" | head -n 1)
+    printf '%s' "${n:-0}"
+}
+
+# head_blob <commit> <path>: the blob id of the path in the commit, or "deleted".
+head_blob() {
+    local b
+    b=$(git ls-tree -r "$1" -- "$2" </dev/null 2>/dev/null | awk -F'[ \t]' 'NR == 1 {print $3}')
+    printf '%s' "${b:-deleted}"
+}
+
+# rec_row <record> <path>: "index blob<TAB>working-tree blob" of a listed path, else nothing.
+rec_row() { awk -F'\t' -v p="$2" 'NF == 4 && $4 == p {print $2 "\t" $3; exit}' "$1"; }
+
+# rec_pair <record> <path>: the same pair; a path the record does not list is clean there,
+# so it holds the blob of the record's HEAD.
+rec_pair() {
+    local r hb
+    r=$(rec_row "$1" "$2")
+    if [ -n "$r" ]; then
+        printf '%s' "$r"
+        return 0
+    fi
+    hb=$(head_blob "$(rec_head "$1")" "$2")
+    if [ "$hb" = deleted ]; then printf -- '-\tdeleted'; else printf '%s\t%s' "$hb" "$hb"; fi
+}
+
+rec_work() {
+    local r
+    r=$(rec_pair "$1" "$2")
+    printf '%s' "${r#*$'\t'}"
+}
+
+cur_pair() { printf '%s\t%s' "$(index_blob "$1")" "$(work_blob "$1")"; }
+
+rec_start() { if [ "$1" = 1 ]; then printf '%s' "$RUN_REL/before-build.txt"; else printf '%s' "$RUN_REL/build-$1-start.txt"; fi; }
+rec_end() { printf '%s' "$RUN_REL/build-$1-end.txt"; }
+
+# count_attempts: NATT is the highest attempt that has a start record (0 before the build).
+count_attempts() {
+    NATT=0
+    [ -f "$RUN_REL/before-build.txt" ] || return 0
+    NATT=1
+    while [ -f "$RUN_REL/build-$((NATT + 1))-start.txt" ]; do NATT=$((NATT + 1)); done
+}
+
+# ledger_tasks: "<line><TAB><kind><TAB><id><TAB><value>" for each start record (value = the
+# tree id) and each complete or blocked record (value = its files= field).
+ledger_tasks() {
+    [ -n "$LEDGER" ] && [ -f "$LEDGER" ] || return 0
+    awk '
+        /^T[0-9A-Za-z.-]+: start sha=/ {
+            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
+            sha = $3; sub(/^sha=/, "", sha)
+            print NR "\tstart\t" id "\t" sha
+            next
+        }
+        /^T[0-9A-Za-z.-]+: (complete|blocked) verdict=/ {
+            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
+            f = $0; sub(/^.* files=/, "", f)
+            print NR "\t" $2 "\t" id "\t" f
+        }
+    ' "$LEDGER"
+}
+
+# latest_files complete|any: "<id><TAB><path>" for each path of the files= field of each
+# task's latest complete record (or latest complete or blocked record).
+latest_files() {
+    awk -F'\t' -v mode="$1" '
+        $2 == "start" || NF < 4 { next }
+        mode == "complete" && $2 != "complete" { next }
+        { last[$3] = $4 }
+        END {
+            for (id in last) {
+                k = split(last[id], f, ",")
+                for (i = 1; i <= k; i++) if (f[i] != "") print id "\t" f[i]
+            }
+        }
+    ' <<<"$TASKS_TSV"
+}
+
+# files_name <table> <path> [<only task>] [<except task>]: success when a files= entry, or a
+# folder entry above the path, names it.
+files_name() {
+    awk -F'\t' -v p="$2" -v only="${3:-}" -v ex="${4:-}" '
+        only != "" && $1 != only { next }
+        ex != "" && $1 == ex { next }
+        { e = $2; sub(/\/+$/, "", e); if (e != "" && (e == p || index(p, e "/") == 1)) f = 1 }
+        END { exit f ? 0 : 1 }
+    ' <<<"$1"
+}
+
+# explained <task> <path>: the task is a real task and its latest record names the path.
+explained() {
+    [ -n "$1" ] && [ "$1" != "?" ] && files_name "$FILES_ANY" "$2" "$1"
+}
+
+# attempt_trees <n>: "<id><TAB><tree>" for each task start record written after the ledger
+# mark of the attempt's start record, in order.
+attempt_trees() {
+    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" '$2 == "start" && $1 + 0 > m {print $3 "\t" $4}' <<<"$TASKS_TSV"
+}
+
+# resumed_task <n>: the task that was started, and not completed, before attempt <n> began.
+resumed_task() {
+    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" '
+        $1 + 0 > m { exit }
+        $2 == "start" { open[$3] = 1; last = $3; next }
+        $2 == "complete" { delete open[$3] }
+        END { if (last != "" && (last in open)) print last }
+    ' <<<"$TASKS_TSV"
+}
+
+# planned_targets: the file paths the plan names in backticks (a path with a slash whose last
+# part has a dot). shortcut: a plan that names a target another way is not seen; the status
+# entries and the files= fields of the ledger still are.
+planned_targets() {
+    local plan="$PKG_DIR/$PKG_ID.md"
+    [ -f "$plan" ] || return 0
+    grep -o '`[^` ]*`' "$plan" | tr -d '`' | sed 's|^\./||' | awk '
+        index($0, "/") == 0 || $0 !~ "^[A-Za-z0-9_.][A-Za-z0-9_./@+-]*$" || $0 ~ /\.\./ || $0 ~ /\/$/ { next }
+        $0 ~ /^\.dev\/(tasks|skill-creator)\// { next }
+        { n = split($0, a, "/"); if (index(a[n], ".") > 0) print }
+    ' | LC_ALL=C sort -u
+}
+
+# tree_blob <tree> <path>: the blob id of the path in the tree, or "deleted".
+tree_blob() {
+    local b
+    b=$(git ls-tree -r "$1" -- "$2" </dev/null 2>/dev/null | awk -F'[ \t]' 'NR == 1 {print $3}')
+    printf '%s' "${b:-deleted}"
+}
+
+# tree_in_evidence <tree>: success when a record's evidence section holds a line for the tree.
+tree_in_evidence() {
+    local f
+    for f in "$RUN_REL"/before-build.txt "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt "$RUN_REL"/after-build.txt; do
+        [ -f "$f" ] || continue
+        awk -F'\t' -v t="$1" 'NF == 3 && $1 == t {f = 1} END {exit f ? 0 : 1}' "$f" && return 0
+    done
+    return 1
+}
+
+evidence_blob() {
+    local f
+    for f in "$RUN_REL"/before-build.txt "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt "$RUN_REL"/after-build.txt; do
+        [ -f "$f" ] || continue
+        awk -F'\t' -v t="$1" -v p="$2" 'NF == 3 && $1 == t && $3 == p {print $2; exit}' "$f"
+    done | head -n 1
+}
+
+# tree_work <tree> <path> <start record of the attempt>: the content of the path in the task
+# start tree: read from git, else from an evidence section (a path with no evidence line is as
+# the attempt's start record has it), else "?" (the tree can no longer be read: never explains).
+tree_work() {
+    local v
+    if [[ "$1" =~ ^[0-9a-f]{40}$ ]] && git cat-file -e "$1^{tree}" </dev/null 2>/dev/null; then
+        tree_blob "$1" "$2"
+    elif tree_in_evidence "$1"; then
+        v=$(evidence_blob "$1" "$2")
+        if [ -n "$v" ]; then printf '%s' "$v"; else rec_work "$3" "$2"; fi
+    else
+        printf '?'
+    fi
+}
+
+# final_prepare: when the build is finished (a passing FINAL and every task complete), read
+# the state digest Implement's own helper prints now and compare it with the FINAL record.
+final_prepare() {
+    local h kind out
+    [ "$FIN_READY" = 0 ] || return 0
+    FIN_READY=1
+    [ -n "$LEDGER" ] && [ -f "$LEDGER" ] || return 0
+    # finished: every task complete and the last FINAL passed (archived or not yet archived)
+    kind=$(ledger_verdict "$LEDGER" "$PKG_LOC")
+    case "$kind" in ok* | warn* | "refused not_archived"*) ;; *) return 0 ;; esac
+    FIN_STATE=$(sed -n 's/^FINAL: pass .* state=\([0-9a-f]*\)$/\1/p' "$LEDGER" | tail -n 1)
+    [ -n "$FIN_STATE" ] || return 0
+    h=$(find_skill_file sc-implement-protocol scripts/archive_workspace.py) ||
+        usage_err "archive_workspace.py is in neither skill folder"
+    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
+    out=$(uv run --no-project python "$h" --root "$TOP" --package "$TOP/$PKG_DIR" --print-state </dev/null 2>/dev/null |
+        tr -d '\n') || usage_err "archive_workspace.py --print-state failed"
+    PS_STATE=$(printf '%s' "$out" | sed -n 's/.*"state": *"\([0-9a-f]*\)".*/\1/p')
+    [ -n "$PS_STATE" ] || usage_err "archive_workspace.py --print-state printed no state"
+    PS_FILES=$(printf '%s' "$out" | sed -n 's/.*"files": *\[\(.*\)\].*/\1/p' | grep -o '"[^"]*"' | tr -d '"' || true)
+    if [ "$PS_STATE" = "$FIN_STATE" ]; then FIN_MATCH=1; fi
+}
+
+# final_covers <path>: a matching FINAL digest covers the path (it is a delivery file).
+final_covers() {
+    final_prepare
+    [ "$FIN_MATCH" = 1 ] && grep -Fxq -- "$1" <<<"$PS_FILES"
+}
+
+walk_fail() {
+    if files_name "$FILES_ANY" "$2" "" "$1"; then OWN_STRETCH=completed_task_changed; else OWN_STRETCH=unexplained; fi
+    OWN_EVIDENCE=$3
+}
+
+# walk_attempt <n> <path>: follow the path through the stretches of attempt <n>: the attempt's
+# start record, each task start tree in turn, then the end record (or the start record of the
+# next attempt, or the tree now). A change is explained when the task running in that stretch
+# names the path in its files= field. After a cut-off (no end record) the last stretch is
+# explained only by a matching FINAL digest that covers the path. Returns 1 and sets
+# OWN_STRETCH and OWN_EVIDENCE when a change is not explained.
+walk_attempt() {
+    local n=$1 p=$2 sa ea nx prev now task tid sha ev
+    sa=$(rec_start "$n")
+    ea=$(rec_end "$n")
+    nx=$(rec_start $((n + 1)))
+    prev=$(rec_work "$sa" "$p")
+    task=$(resumed_task "$n")
+    while IFS=$'\t' read -r tid sha; do
+        [ -n "$tid" ] || continue
+        now=$(tree_work "$sha" "$p" "$sa")
+        if [ "$now" = "?" ]; then
+            task="?"
+            continue
+        fi
+        if [ "$now" != "$prev" ] && ! explained "$task" "$p"; then
+            walk_fail "$task" "$p" "tree $sha"
+            return 1
+        fi
+        prev=$now
+        task=$tid
+    done <<<"$(attempt_trees "$n")"
+    if [ -f "$ea" ]; then
+        now=$(rec_work "$ea" "$p")
+        ev=${ea##*/}
+    elif [ -f "$nx" ]; then
+        # a cut-off attempt that a later start record follows: the check before that record
+        # judged it, and the later record holds its evidence.
+        now=$(rec_work "$nx" "$p")
+        ev=${nx##*/}
+    else
+        now=$(work_blob "$p")
+        if [ "$now" != "$prev" ] && ! final_covers "$p"; then
+            if [ -n "$FIN_STATE" ] && [ "$FIN_MATCH" = 0 ]; then
+                OWN_STRETCH=after_build
+                OWN_EVIDENCE="FINAL state $FIN_STATE, now $PS_STATE"
+            else
+                OWN_STRETCH=unexplained
+                OWN_EVIDENCE="attempt $n has no end record and no matching FINAL digest covers it"
+            fi
+            return 1
+        fi
+        return 0
+    fi
+    if [ "$now" != "$prev" ] && ! explained "$task" "$p"; then
+        walk_fail "$task" "$p" "$ev"
+        return 1
+    fi
+    return 0
+}
+
+# own_stretch <path>: the one function of the ownership rule. OWN_STRETCH stays empty when the
+# path is unchanged or every change is explained; otherwise it names the stretch.
+own_stretch() {
+    local p=$1 a ea
+    OWN_STRETCH=""
+    OWN_EVIDENCE=""
+    if [ -n "$(rec_row "$RUN_REL/baseline.txt" "$p")" ]; then
+        OWN_STRETCH=before_run
+        OWN_EVIDENCE=baseline.txt
+        return 0
+    fi
+    if [ "$NATT" = 0 ]; then
+        if [ "$(cur_pair "$p")" != "$(rec_pair "$RUN_REL/baseline.txt" "$p")" ]; then
+            OWN_STRETCH=before_build
+            OWN_EVIDENCE=baseline.txt
+        fi
+        return 0
+    fi
+    if [ -n "$(rec_row "$RUN_REL/before-build.txt" "$p")" ]; then
+        OWN_STRETCH=before_build
+        OWN_EVIDENCE=before-build.txt
+        return 0
+    fi
+    for ((a = OWN_FIRST; a <= NATT; a++)); do
+        walk_attempt "$a" "$p" || return 0
+        ea=$(rec_end "$a")
+        if [ "$a" -lt "$NATT" ] && [ -f "$ea" ] &&
+            [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$(rec_start $((a + 1)))" "$p")" ]; then
+            OWN_STRETCH=between_attempts
+            OWN_EVIDENCE=${ea##*/}
+            return 0
+        fi
+    done
+    ea=$(rec_end "$NATT")
+    if [ -f "$RUN_REL/after-build.txt" ]; then
+        if [ -f "$ea" ] && [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
+            OWN_STRETCH=between_attempts
+            OWN_EVIDENCE=${ea##*/}
+        elif [ "$(cur_pair "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
+            OWN_STRETCH=after_build
+            OWN_EVIDENCE=after-build.txt
+        fi
+    elif [ -f "$ea" ] && [ "$(cur_pair "$p")" != "$(rec_pair "$ea" "$p")" ]; then
+        OWN_STRETCH=between_attempts
+        OWN_EVIDENCE=${ea##*/}
+    fi
+    return 0
+}
+
+# conflict_add <path> <stretch> <evidence>: one entry per path.
+conflict_add() {
+    local c
+    if [ "${#CONF[@]}" -gt 0 ]; then
+        for c in "${CONF[@]}"; do
+            [ "${c%%$'\t'*}" != "$1" ] || return 0
+        done
+    fi
+    CONF+=("$1"$'\t'"$2"$'\t'"$3")
+}
+
+# final_global_check: a finished build whose FINAL digest no longer matches was changed after
+# its final review (after_build); name the delivery files that differ from the last record.
+final_global_check() {
+    local p last=""
+    final_prepare
+    [ -n "$FIN_STATE" ] && [ "$FIN_MATCH" = 0 ] || return 0
+    if [ -f "$RUN_REL/after-build.txt" ]; then
+        last=$RUN_REL/after-build.txt
+    elif [ -f "$(rec_end "$NATT")" ]; then
+        last=$(rec_end "$NATT")
+    fi
+    if [ -n "$last" ]; then
+        while IFS= read -r p; do
+            [ -n "$p" ] || continue
+            [ "$(work_blob "$p")" = "$(rec_work "$last" "$p")" ] ||
+                conflict_add "$p" after_build "FINAL state $FIN_STATE, now $PS_STATE"
+        done <<<"$PS_FILES"
+    fi
+    if [ "${#CONF[@]}" -eq 0 ]; then
+        conflict_add "$PKG_DIR/$PKG_ID.md" after_build "FINAL state $FIN_STATE, now $PS_STATE"
+    fi
+}
+
+# head_is_run_commit: HEAD is this run's own commit: its only parent is the baseline commit and
+# its message holds the trailer line of the run key.
+head_is_run_commit() {
+    local key parents
+    key=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
+    [ -n "$key" ] || return 1
+    parents=$(git rev-list --parents -n 1 HEAD </dev/null 2>/dev/null) || return 1
+    [ "$parents" = "$(git rev-parse HEAD </dev/null) $BASE_HEAD" ] || return 1
+    git log -1 --format=%B HEAD </dev/null | grep -Fxq "Skill-creator-run: $key"
+}
+
+# conflict_stop <wave>: write conflict.md whole, then print the refusal line (exit 1). The first
+# entry's stretch and every path with that stretch are on the line; the file has them all.
+conflict_stop() {
+    local wave=$1 row p s e first paths="" st="" all="" tf="$RUN_REL/conflict.md.tmp.$$"
+    {
+        printf 'Skill creator ownership conflict\nwave: %s\nchecked: %s\npaths:\n' "$wave" "$(utc_now)"
+        for row in "${CONF[@]}"; do printf -- '- %s\n' "$row"; done
+        printf 'recovery:\n'
+        for row in "${CONF[@]}"; do all+=" ${row%%$'\t'*}"; done
+        printf 'git status --short --%s\n' "$all"
+        printf 'git diff --%s\n' "$all"
+        for row in "${CONF[@]}"; do
+            p=${row%%$'\t'*}
+            e=${row##*$'\t'}
+            case "$e" in "tree "*) printf 'git diff %s -- %s\n' "${e#tree }" "$p" ;; esac
+        done
+    } >"$tf" && mv -f -- "$tf" "$RUN_REL/conflict.md" || usage_err "cannot write $RUN_REL/conflict.md"
+    first=${CONF[0]}
+    st=${first#*$'\t'}
+    st=${st%%$'\t'*}
+    for row in "${CONF[@]}"; do
+        p=${row%%$'\t'*}
+        s=${row#*$'\t'}
+        s=${s%%$'\t'*}
+        [ "$s" = "$st" ] && paths+=" $p"
+    done
+    refuse E-SKC-OWNERSHIP "$st$paths"
+}
+
+# candidates: every path to look at, one per line: the status now, every path a record lists,
+# the planned targets and the files= paths; never the run folder or this run's package folder.
+candidates() {
+    local f
+    {
+        status_entries | cut -f2
+        for f in "$RUN_REL"/baseline.txt "$RUN_REL"/before-build.txt "$RUN_REL"/build-*.txt "$RUN_REL"/after-build.txt; do
+            [ -f "$f" ] && awk -F'\t' 'NF == 4 {print $4} NF == 3 {print $3}' "$f"
+        done
+        printf '%s\n' "$PLANNED"
+        awk -F'\t' '{print $2}' <<<"$FILES_ANY"
+    } | LC_ALL=C sort -u | grep -v -e '^$' -e '^-$' -e '^\.dev/skill-creator/' -e "^\.dev/tasks/to-do/$PKG_ID/" -e "^\.dev/tasks/done/$PKG_ID/" || true
+}
+
+# ---------------------------------------------------------------------------------------
+# snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build
+# ---------------------------------------------------------------------------------------
+
+# evidence_section <attempt>: what Implement recorded in the attempt. For each task start tree
+# written after the attempt's ledger mark: "<tree><TAB><blob or deleted><TAB><path>" for every
+# path whose state in the tree differs from the attempt's start record.
+evidence_section() {
+    local sa head tid sha p tb sb rows=0 trows
+    sa=$(rec_start "$1")
+    head=$(rec_head "$sa")
+    printf 'evidence:\n'
+    while IFS=$'\t' read -r tid sha; do
+        [ -n "$tid" ] || continue
+        [[ "$sha" =~ ^[0-9a-f]{40}$ ]] && git cat-file -e "$sha^{tree}" </dev/null 2>/dev/null || continue
+        trows=$rows
+        while IFS= read -r p; do
+            [ -n "$p" ] || continue
+            [[ "$p" == .dev/skill-creator/* ]] && continue
+            tb=$(tree_blob "$sha" "$p")
+            sb=$(rec_work "$sa" "$p")
+            if [ "$tb" != "$sb" ]; then
+                printf '%s\t%s\t%s\n' "$sha" "$tb" "$p"
+                rows=$((rows + 1))
+            fi
+        done < <({
+            git diff-tree -r --no-renames --name-only -z "$head" "$sha" </dev/null 2>/dev/null | tr '\0' '\n'
+            awk -F'\t' 'NF == 4 {print $4}' "$sa"
+        } | LC_ALL=C sort -u)
+        # A readable tree that differs nowhere gets one marker line, so that a later check can
+        # tell it from a tree that was unreadable when the record was written (no line at all).
+        if [ "$rows" = "$trows" ]; then
+            printf '%s\tunchanged\t-\n' "$sha"
+            rows=$((rows + 1))
+        fi
+    done <<<"$(attempt_trees "$1")"
+    [ "$rows" -gt 0 ] || printf -- '- none\n'
+}
+
+v_snapshot() {
+    local run="" at="" file n evid="" ll=0
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            --at)
+                [ $# -ge 2 ] || usage_err "--at needs a point"
+                at=$2
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    case "$at" in before-build | attempt-start | attempt-end | after-build) ;; *) usage_err "--at takes before-build, attempt-start, attempt-end or after-build" ;; esac
+    init_top
+    parse_run_arg "$run"
+    load_run
+    [ -n "$BRANCH" ] || usage_err "HEAD is not on a branch"
+    find_ledger
+    TASKS_TSV=$(ledger_tasks)
+    [ -z "$LEDGER" ] || ll=$(grep -c '' "$LEDGER" || true)
+    count_attempts
+    case "$at" in
+        before-build)
+            file=before-build.txt
+            n=1
+            ;;
+        attempt-start)
+            [ "$NATT" -ge 1 ] || usage_err "attempt-start needs before-build.txt first"
+            n=$((NATT + 1))
+            file=build-$n-start.txt
+            [ -f "$(rec_end "$NATT")" ] || evid=$NATT
+            ;;
+        attempt-end)
+            [ "$NATT" -ge 1 ] || usage_err "attempt-end needs before-build.txt first"
+            n=$NATT
+            file=build-$n-end.txt
+            evid=$n
+            ;;
+        after-build)
+            [ "$NATT" -ge 1 ] || usage_err "after-build needs before-build.txt first"
+            n=$NATT
+            file=after-build.txt
+            [ -f "$(rec_end "$NATT")" ] || evid=$NATT
+            ;;
+    esac
+    if [ -f "$RUN_REL/$file" ]; then
+        printf 'snapshot: kept %s\n' "$RUN_REL/$file"
+        return 0
+    fi
+    {
+        manifest_text "Skill creator build record" "attempt: $n" "ledger-lines: $ll"
+        [ -z "$evid" ] || evidence_section "$evid"
+    } >"$RUN_REL/$file.tmp.$$" || usage_err "cannot write $RUN_REL/$file"
+    mv -f -- "$RUN_REL/$file.tmp.$$" "$RUN_REL/$file" || usage_err "cannot write $RUN_REL/$file"
+    printf 'snapshot: written %s %s\n' "$RUN_REL/$file" "$MANIFEST_COUNT"
+}
+
+# ---------------------------------------------------------------------------------------
+# build-check --run <run>
+# ---------------------------------------------------------------------------------------
+
+v_build_check() {
+    local run="" p n=0 head
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    init_top
+    parse_run_arg "$run"
+    load_run
+    if [ -z "$BRANCH" ] || [ "$BRANCH" != "$BASE_BRANCH" ]; then
+        refuse E-SKC-BRANCH branch_changed "the run started on $BASE_BRANCH, this is ${BRANCH:-a detached HEAD}"
+    fi
+    need_package
+    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
+    if [ "$head" != "$BASE_HEAD" ] && ! head_is_run_commit; then
+        conflict_add HEAD head_moved "baseline $BASE_HEAD, now $head"
+        conflict_stop 5
+    fi
+    TASKS_TSV=$(ledger_tasks)
+    FILES_ANY=$(latest_files any)
+    PLANNED=$(planned_targets)
+    count_attempts
+    # Before the first call every planned target is compared with the baseline. At a rerun the
+    # latest attempt is followed through its stretches, and every path that is a planned
+    # target or that a task names is checked; a path nobody names is left alone.
+    OWN_FIRST=$NATT
+    [ "$OWN_FIRST" -ge 1 ] || OWN_FIRST=1
+    while IFS= read -r p; do
+        [ -n "$p" ] || continue
+        [ ! -d "$p" ] || [ -L "$p" ] || continue
+        n=$((n + 1))
+        if [ "$NATT" = 0 ]; then
+            grep -Fxq -- "$p" <<<"$PLANNED" || continue
+        else
+            grep -Fxq -- "$p" <<<"$PLANNED" || files_name "$FILES_ANY" "$p" || continue
+        fi
+        own_stretch "$p"
+        [ -z "$OWN_STRETCH" ] || conflict_add "$p" "$OWN_STRETCH" "$OWN_EVIDENCE"
+    done <<<"$(candidates)"
+    [ "$NATT" = 0 ] || final_global_check
+    [ "${#CONF[@]}" -eq 0 ] || conflict_stop 5
+    printf 'build-check: ok checked=%s\n' "$n"
+}
+
+# ---------------------------------------------------------------------------------------
+# stage-plan --run <run> --plan-id <id> --key <key>
+# ---------------------------------------------------------------------------------------
+
+v_stage_plan() {
+    local run="" pid="" key="" pkey xy p id e r head row tf
+    local -a stage=() left=()
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            --plan-id)
+                [ $# -ge 2 ] || usage_err "--plan-id needs an id"
+                pid=$2
+                shift 2
+                ;;
+            --key)
+                [ $# -ge 2 ] || usage_err "--key needs a key"
+                key=$2
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    [ -n "$pid" ] && [ -n "$key" ] || usage_err "--plan-id and --key are required"
+    init_top
+    parse_run_arg "$run"
+    load_run
+    pkey=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
+    [ "$key" = "$pkey" ] || usage_err "--key is not the key of $RUN_REL"
+    need_package
+    [ "$pid" = "$PKG_ID" ] || usage_err "--plan-id $pid is not the saved package $PKG_ID"
+    [ -f "$LEDGER" ] || usage_err "$LEDGER does not exist"
+    TASKS_TSV=$(ledger_tasks)
+    FILES_ANY=$(latest_files any)
+    FILES_DONE=$(latest_files complete)
+    PLANNED=$(planned_targets)
+    count_attempts
+    OWN_FIRST=1
+    # An approved entry that is absolute, holds .. or resolves outside the checkout stops.
+    while IFS=$'\t' read -r id e; do
+        [ -n "$e" ] || continue
+        case "$e" in /* | .. | ../* | */../* | */..) refuse E-SKC-COMMIT outside_repo "$e" ;; esac
+        r=$(realpath -m -- "$TOP/$e") || refuse E-SKC-COMMIT outside_repo "$e"
+        case "$r" in "$TOP"/* | "$TOP") ;; *) refuse E-SKC-COMMIT outside_repo "$e" ;; esac
+    done <<<"$FILES_DONE"
+
+    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
+    if [ "$head" != "$BASE_HEAD" ] && ! head_is_run_commit; then
+        conflict_add HEAD head_moved "baseline $BASE_HEAD, now $head"
+    fi
+    while IFS=$'\t' read -r xy p; do
+        [ -n "$p" ] || continue
+        # added to the index and gone from the tree: the archive move, nothing to commit
+        [ "$xy" != AD ] || continue
+        case "$p" in
+            .dev/tasks/to-do/"$PKG_ID"/* | .dev/tasks/done/"$PKG_ID"/*)
+                stage+=("$p")
+                continue
+                ;;
+            .dev/tasks/*)
+                left+=("$p (other package: staged, not committed)")
+                continue
+                ;;
+            .claude/settings.json) ;;
+            .claude/*)
+                left+=("$p (not approved)")
+                continue
+                ;;
+        esac
+        if files_name "$FILES_DONE" "$p"; then
+            own_stretch "$p"
+            if [ -n "$OWN_STRETCH" ]; then
+                conflict_add "$p" "$OWN_STRETCH" "$OWN_EVIDENCE"
+            else
+                stage+=("$p")
+            fi
+        elif [ -n "$(rec_row "$RUN_REL/baseline.txt" "$p")" ]; then
+            left+=("$p (before the run)")
+        else
+            left+=("$p (during the run)")
+        fi
+    done <<<"$(status_entries | LC_ALL=C sort -u -t$'\t' -k2,2)"
+    final_global_check
+    tf="$RUN_REL/stage.txt.tmp.$$"
+    {
+        printf 'Skill creator stage plan\nplan: %s\nledger: %s\nstage:\n' "$PKG_ID" "$LEDGER"
+        if [ "${#stage[@]}" -gt 0 ]; then printf '%s\n' "${stage[@]}" | LC_ALL=C sort -u | sed 's/^/- /'; fi
+        printf 'conflicts:\n'
+        if [ "${#CONF[@]}" -gt 0 ]; then
+            for row in "${CONF[@]}"; do
+                p=${row%%$'\t'*}
+                e=${row#*$'\t'}
+                printf -- '- %s (%s)\n' "$p" "${e%%$'\t'*}"
+            done
+        fi
+        printf 'left out:\n'
+        if [ "${#left[@]}" -gt 0 ]; then printf '%s\n' "${left[@]}" | LC_ALL=C sort -u | sed 's/^/- /'; fi
+    } >"$tf" && mv -f -- "$tf" "$RUN_REL/stage.txt" || usage_err "cannot write $RUN_REL/stage.txt"
+    [ "${#CONF[@]}" -eq 0 ] || conflict_stop 6
+    if [ "${#stage[@]}" -eq 0 ]; then
+        if [ "$head" != "$BASE_HEAD" ]; then
+            printf 'stage-plan: adopt %s\n' "$head"
+            return 0
+        fi
+        refuse E-SKC-COMMIT nothing_to_commit "no approved path has a change"
+    fi
+    printf 'stage-plan: ok stage=%s left_out=%s\n' \
+        "$(printf '%s\n' "${stage[@]}" | LC_ALL=C sort -u | grep -c .)" \
+        "$(if [ "${#left[@]}" -gt 0 ]; then printf '%s\n' "${left[@]}" | LC_ALL=C sort -u | grep -c .; else printf 0; fi)"
+}
+
 # ---------------------------------------------------------------------------------------
 # Dispatch
 # ---------------------------------------------------------------------------------------
@@ -1122,7 +1856,10 @@ case "$VERB" in
     stage-guard) v_stage_guard "$@" ;;
     name-check) v_name_check "$@" ;;
     wave-check) v_wave_check "$@" ;;
-    next | snapshot | build-check | stage-plan | record-commit | gate | push-check | record-push | pr-lookup)
+    snapshot) v_snapshot "$@" ;;
+    build-check) v_build_check "$@" ;;
+    stage-plan) v_stage_plan "$@" ;;
+    next | record-commit | gate | push-check | record-push | pr-lookup)
         usage_err "the verb is not available in this version of the script"
         ;;
     *) usage_err "unknown verb" ;;

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
