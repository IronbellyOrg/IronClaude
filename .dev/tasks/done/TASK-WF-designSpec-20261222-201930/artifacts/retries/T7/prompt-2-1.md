27f61ec3f82b95c429eba5fef57c416612752072
Review one task for spec compliance.

Task brief: ## Task 7: Add the publication verbs, `pr-lookup`, wave 6 and 7 proofs and `next` to `scripts/creator.sh`

Depends on: Task 6

Serves: REQ-19, REQ-20, REQ-38, REQ-40, REQ-42, REQ-43 (design step 4, last part).

Complete `scripts/creator.sh` with the verbs `record-commit --run <run> --key <key> [--adopt]`, `gate --run <run>`, `push-check --run <run>`, `record-push --run <run>`, `pr-lookup --run <run>`, the wave 6 and wave 7 parts of `wave-check`, and `next --run <run>` (sections 2.3, 2.6 "Wave 6 procedure" and "Wave 7 procedure", 2.8, and the resume rule of section 4). `gate` runs `uv run --no-project` on the installed `remediate.py` (project copy second) with `gate --root . --base origin/<development role>`, keeps `gate.json` and writes `plan gate:` of `commit.md`. `push-check` refuses `E-SKC-PUSH` with `branch_moved`, `commit_gone` or `head_moved`, refuses a branch named by any role or by the shared protected-branch list (F1), stops `E-SKC-NOT-IRONCLAUDE` when it can no longer read the roles file or that list (R1:F4), and prints `push-check: done` when the remote tip already equals the recorded commit, else `needed <branch>`. `pr-lookup` takes no base argument: it resolves the base from `roles.development`, makes the one read-only lookup using exactly the `gh pr list` line of section 2.8 (alone on its line, so its classification row matches), and applies the identification rule of section 2.3 (same repository, same pull request, same head branch, same revision by `git ls-remote` and `git merge-base --is-ancestor`, written after the failure by event timestamps and `run_id`, never by file time) for a recorded failure. Wave 7 is finished only on `terminal_clean`; `terminal_max_rounds`, `terminal_halted`, `terminal_timeout`, `terminal_augment_no_response`, `terminal_failed`, a log with no terminal event and no log are not. A recorded failure is never retried by the creator. `next` prints `next: <wave> <folder or ->` using the same function as `wave-check`. Every command line the script prints for the session is a form of section 2.3 (create, attach, resume).

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The script holds the fifteen verbs of section 2.8 and `pr-lookup` prints `pr: done <N> <url>`, `pr: done <N> <url> person-run=<log>`, `pr: resume <log>`, `pr: create <F>`, `pr: attach <N> <F>` or a refusal `pr: refused E-SKC-PR-LOOKUP ...` or `pr: refused E-SKC-STEP-FAILED <status> reason=<reason> ...`, exactly as section 2.6 "Wave 7 procedure" describes.
- The classified lookup line of section 2.8 appears once, byte for byte, alone on its line in the script, and a Grep of the script and of `refs/` for `WRITE_VERB_RE` matches finds only that line in the script (the four git lines of `refs/submit.md` come in Task 10).
- In a temporary repository with a fake `gh`, a log fixture ending `terminal_clean` gives `wave-check: ok 7`; fixtures ending in each of the other five terminal events, in no terminal event and in no log give a refusal that names the status; a person-run clean log that passes all five identification checks completes the wave with `W-SKC-PR-ATTACHED`; the same log failing any one check does not; the log is `./artifacts/t7-smoke.log`.
- `gate` with a fake `uv` answering a refusal prints `gate: refused E-SKC-PLAN-GATE`, and `push-check` then refuses. The fake `uv` forwards a call whose command is `vcs.py` (in the call form `run --no-project python <path to vcs.py> ...`) to the real Python, so a refusal of a listed branch by `push-check` comes from the copied shared list (R1:F3).
- The script types no branch name, `bash -n` passes, and `uv run pytest tests/identity/test_no_typed_names.py -q` passes.

AC ids: T7.AC1, T7.AC2, T7.AC3, T7.AC4, T7.AC5, T7.AC6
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
Start sha: 27f61ec3f82b95c429eba5fef57c416612752072
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log
new file mode 100644
index 000000000..d319af399
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log
@@ -0,0 +1,901 @@
+# Task 7 smoke log: creator.sh publication verbs in throwaway repositories (local bare origin, roles file copy, copy of the shared protected-branch helper under the repository .claude/skills/sc-git-protocol/scripts/, HOME set to an empty folder)
+# A fake gh (answers only the one read-only list call from a rows file, records every call and any other call as an attempted write) and a fake uv (answers the plan gate; forwards the call form "run --no-project python <path>/vcs.py" to the real uv) are first on PATH. Section I runs the real uv and the real plan gate script.
+# Harness: /tmp/impl/t7-smoke.sh (run as: bash /tmp/impl/t7-smoke.sh). Output follows.
+
+################ A. record-commit, gate, push-check, record-push, wave 6
+--- stage.txt (the approved set the commit must equal):
+
+$ cat .dev/skill-creator/e783af5b819a/stage.txt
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
+=== record-commit before any commit exists, with a wrong key
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/e783af5b819a --key deadbeefdead
+creator.sh record-commit: --key is not the key of .dev/skill-creator/e783af5b819a
+[exit 2]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/e783af5b819a --key e783af5b819a
+record-commit: refused E-SKC-COMMIT no_commit HEAD is still the baseline commit
+[exit 1]
+=== wave-check 6 before commit.md
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 6
+wave-check: refused 6 E-SKC-COMMIT no_commit_record .dev/skill-creator/e783af5b819a/commit.md
+[exit 1]
+=== the session stages and commits (plain git lines), then record-commit
+
+$ git log --oneline -n 2
+1ef166b feat: add x
+975f10a seed
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/e783af5b819a --key e783af5b819a
+record-commit: ok 1ef166b32c92f58b10b414d4db30c199eb15895b
+[exit 0]
+
+$ cat .dev/skill-creator/e783af5b819a/commit.md
+Skill creator commit
+commit: 1ef166b32c92f58b10b414d4db30c199eb15895b
+branch: feature/sample
+base: 975f10acb65c8dd85ead762193df49fab4742d2e
+key: e783af5b819a
+plan gate: not run
+pushed: no
+paths:
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+- src/foo.py
+left out:
+[exit 0]
+=== record-commit again keeps the record
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/e783af5b819a --key e783af5b819a
+record-commit: ok 1ef166b32c92f58b10b414d4db30c199eb15895b
+[exit 0]
+
+$ cmp /tmp/skc-t7.R5ayKX/commit.before .dev/skill-creator/e783af5b819a/commit.md
+[exit 0]
+=== wave-check 6 with plan gate: not run
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 6
+wave-check: refused 6 E-SKC-PLAN-GATE plan_gate_not_run .dev/skill-creator/e783af5b819a/commit.md
+[exit 1]
+=== push-check before the gate
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/e783af5b819a
+push-check: refused E-SKC-PLAN-GATE plan_gate_not_run
+[exit 1]
+=== gate ok, then kept
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh gate --run .dev/skill-creator/e783af5b819a
+gate: ok
+[exit 0]
+
+$ cat .dev/skill-creator/e783af5b819a/gate.json
+{"status": "ok", "base": "x", "packages": [], "refusals": [], "unreviewed": []}
+[exit 0]
+
+$ grep -n ^plan gate .dev/skill-creator/e783af5b819a/commit.md
+6:plan gate: ok
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh gate --run .dev/skill-creator/e783af5b819a
+gate: kept
+[exit 0]
+
+$ grep -c  /tmp/skc-t7.R5ayKX/fake/uv-calls.log
+3
+[exit 0]
+=== push-check: needed, then the session pushes, then done
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/e783af5b819a
+push-check: needed feature/sample
+[exit 0]
+--- record-push before the push:
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-push --run .dev/skill-creator/e783af5b819a
+record-push: refused E-SKC-PUSH not_on_origin remote tip none, recorded 1ef166b32c92f58b10b414d4db30c199eb15895b
+[exit 1]
+
+$ git push -q -u origin feature/sample
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/e783af5b819a
+push-check: done
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-push --run .dev/skill-creator/e783af5b819a
+record-push: ok
+[exit 0]
+
+$ grep -n ^pushed .dev/skill-creator/e783af5b819a/commit.md
+7:pushed: yes
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 6
+wave-check: ok 6
+[exit 0]
+=== next: no intake in this repository, so wave 1 is the first unfinished (every proof is built in section J)
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 1 -
+[exit 0]
+
+################ B. gate refused by the plan gate, then push-check refuses
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh gate --run .dev/skill-creator/fb014bfd4336
+gate: refused E-SKC-PLAN-GATE
+[exit 1]
+
+$ grep -n ^plan gate .dev/skill-creator/fb014bfd4336/commit.md
+6:plan gate: refused
+[exit 0]
+
+$ cat .dev/skill-creator/fb014bfd4336/gate.json
+{"status": "refused", "base": "x", "packages": [], "refusals": [{"package": "P1", "code": "E-PLAN-GATE", "message": "m"}], "unreviewed": []}
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/fb014bfd4336
+push-check: refused E-SKC-PLAN-GATE plan_gate_refused
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/fb014bfd4336 --wave 6
+wave-check: refused 6 E-SKC-PLAN-GATE plan_gate_refused .dev/skill-creator/fb014bfd4336/commit.md
+[exit 1]
+=== the gate ran only through uv (the call form):
+
+$ grep remediate /tmp/skc-t7.R5ayKX/fake/uv-calls.log
+uv run --no-project /tmp/skc-t7.R5ayKX/a/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --base origin/integration
+uv run --no-project /tmp/skc-t7.R5ayKX/b/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --base origin/integration
+[exit 0]
+=== gate is rerun after the refusal and now answers ok
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh gate --run .dev/skill-creator/fb014bfd4336
+gate: ok
+[exit 0]
+
+################ C. push-check refusals: moved branch, later commit, lost commit, role and listed branches, unreadable roles and list
+=== a later commit on the branch
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH head_moved recorded 8c973d5a43ce0b30c224189a524f6000df161883, HEAD 716ac10d643eb94c7cd0344fea23a1f93501f92f
+[exit 1]
+=== the branch moves back (reset): the recorded commit is no longer in the history
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH commit_gone recorded 8c973d5a43ce0b30c224189a524f6000df161883 is not in the history of HEAD
+[exit 1]
+=== another branch
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH branch_moved recorded feature/sample, now feature/other
+[exit 1]
+=== commit.md recorded on a role branch and on a branch only the shared list names
+
+# on integration
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH protected_branch integration is named by a role or by the protected list
+[exit 1]
+
+# on staging
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH protected_branch staging is named by a role or by the protected list
+[exit 1]
+
+# on master
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH protected_branch master is named by a role or by the protected list
+[exit 1]
+
+# on main
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-PUSH protected_branch main is named by a role or by the protected list
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: needed feature/sample
+[exit 0]
+=== the roles file can no longer be read
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-NOT-IRONCLAUDE roles_file roles.development is missing or is not a plain branch name in .github/branch-roles.conf
+[exit 1]
+=== the shared protected list can no longer be read
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: refused E-SKC-NOT-IRONCLAUDE protected_list the git protocol helper vcs.py is in neither skill folder
+[exit 1]
+=== the remote already has the commit, then the remote moved (record-push refuses)
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: needed feature/sample
+[exit 0]
+
+$ git push -q -u origin feature/sample
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/c/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh push-check --run .dev/skill-creator/0674ae6f7b06
+push-check: done
+[exit 0]
+--- the write verbs of the script ran no git write and no gh write:
+
+$ cat /tmp/skc-t7.R5ayKX/fake/gh-writes.log
+[exit 0]
+
+################ D. record-commit refusals and adopt
+=== no trailer
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/2b06b6b188eb --key 2b06b6b188eb
+record-commit: refused E-SKC-COMMIT no_trailer the commit message holds no line Skill-creator-run: 2b06b6b188eb
+[exit 1]
+=== the commit holds one more file than the stage list
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/2b06b6b188eb --key 2b06b6b188eb
+record-commit: refused E-SKC-COMMIT file_list_differs src/extra.txt
+[exit 1]
+=== two commits on top of the baseline
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/2b06b6b188eb --key 2b06b6b188eb
+record-commit: refused E-SKC-COMMIT parent_not_baseline the only parent of HEAD must be 2d0cb1d28d86ccc3f2158580dd16efabf0103ebd
+[exit 1]
+=== adopt: a run commit already at HEAD, commit.md never written
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-plan --run .dev/skill-creator/2b06b6b188eb --plan-id TASK-WF-rehearsal-20261201-000000 --key 2b06b6b188eb
+stage-plan: adopt 280c0e4a8515e2cd95e41cdc42cf8a5c8b46ac61
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/2b06b6b188eb --key 2b06b6b188eb --adopt
+record-commit: ok 280c0e4a8515e2cd95e41cdc42cf8a5c8b46ac61
+[exit 0]
+
+$ cat .dev/skill-creator/2b06b6b188eb/commit.md
+Skill creator commit
+commit: 280c0e4a8515e2cd95e41cdc42cf8a5c8b46ac61
+branch: feature/sample
+base: 2d0cb1d28d86ccc3f2158580dd16efabf0103ebd
+key: 2b06b6b188eb
+plan gate: not run
+pushed: no
+paths:
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/TASK-WF-rehearsal-20261201-000000.md
+- .dev/tasks/to-do/TASK-WF-rehearsal-20261201-000000/progress.md
+- src/foo.py
+left out:
+[exit 0]
+=== adopt of a commit that holds a path outside the approved set
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/d/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh record-commit --run .dev/skill-creator/2b06b6b188eb --key 2b06b6b188eb --adopt
+record-commit: refused E-SKC-COMMIT outside_approved_set src/outside.txt
+[exit 1]
+
+################ E. wave 7: wave-check fixtures, pr-lookup, next (repository A, branch pushed, tip = recorded commit)
+=== no pr-submit folder at all
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED no_run_log folder=none
+[exit 1]
+=== an empty folder
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED no_run_log folder=.dev/skill-creator/e783af5b819a/pr-submit
+[exit 1]
+=== a log ending terminal_clean
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: ok 7
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7
+[exit 0]
+--- the same, the lookup unreadable: the number alone
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 #7
+[exit 0]
+=== each of the other five terminal events (a reason at the top level of the event, one in the payload)
+
+# terminal_max_rounds
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_max_rounds reason=needs_human_decision unmatched none_found
+[exit 1]
+
+# terminal_halted
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+
+# terminal_timeout
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_timeout reason=needs_human_decision unmatched none_found
+[exit 1]
+
+# terminal_augment_no_response
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_augment_no_response reason=needs_human_decision unmatched none_found
+[exit 1]
+
+# terminal_failed
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_failed reason=needs_human_decision unmatched none_found
+[exit 1]
+
+# terminal_halted with the reason in the payload
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=fix_commit_failed unmatched none_found
+[exit 1]
+
+# no reason recorded
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=none unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 1 -
+[exit 0]
+=== a log with no terminal event
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED no_terminal_event log=.dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: resume .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 1 -
+[exit 0]
+=== a terminal_clean followed by a later terminal event: the last terminal event counts
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_failed reason=none unmatched none_found
+[exit 1]
+=== a log that is not JSON lines, and two logs in the folder
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED unreadable_log reason=none .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-PR-LOOKUP ambiguous_log .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-8.jsonl
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP ambiguous_log .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-8.jsonl
+[exit 1]
+
+################ F. the identification rule: a recorded failure and a later person-run log
+=== one later log that passes all five checks
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7 person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 1 -
+[exit 0]
+=== the same log in pr-submit's default folder
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 0]
+=== the same log failing one check at a time
+--- 1 other repository
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_repository
+[exit 1]
+--- 2 other pull request number in the events
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_pull_request
+[exit 1]
+--- 3a other head branch in the events
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- 3b the lookup finds a pull request with another base
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- 3c the lookup finds a fork pull request
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- 3d the lookup finds two pull requests / the read fails
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- 4a the log records a revision the remote tip does not have
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_revision
+[exit 1]
+--- 4b the remote branch moved on (tip is not the recorded revision)
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_revision
+[exit 1]
+--- 5a the log is older than the failure
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:written_after
+[exit 1]
+--- 5b the same run id
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:written_after
+[exit 1]
+--- 5c the first timestamp is null
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:written_after
+[exit 1]
+--- 5d the failure's terminal event has no timestamp
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=none unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:written_after
+[exit 1]
+=== no later log at all
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+=== two logs that pass: ambiguous
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision ambiguous_person_runs .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl .dev/pr-monitor/pr-7-x/monitor-run-7.jsonl
+[exit 1]
+=== the one that passes has no terminal event, or a failure of its own
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run_unfinished .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_max_rounds reason=round_cap unmatched .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl:written_after
+[exit 1]
+=== the one that passes, in the default folder, ends with a failure of its own
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run terminal_max_rounds reason=round_cap
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run terminal_max_rounds reason=round_cap
+[exit 1]
+=== a candidate log that cannot be read
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED unreadable_log reason=none .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 1]
+=== no commit.md: the identification rule cannot run
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision no_commit_record
+[exit 1]
+
+################ G. pr-lookup with no log in the newest folder
+=== no pull request: create, in the next free folder
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: create .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 1 -
+[exit 0]
+--- the lookup call the script made (read-only, names its repository):
+
+$ tail -n 1 /tmp/skc-t7.R5ayKX/fake/gh-calls.log
+gh pr list --repo skc-t7.R5ayKX/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+=== an empty first folder: the next free one is -2
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: create .dev/skill-creator/e783af5b819a/pr-submit-2
+[exit 0]
+=== one open pull request and no log of it: attach
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: attach 7 .dev/skill-creator/e783af5b819a/pr-submit-2
+[exit 0]
+=== one pull request with another head / another repository / a fork flag
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP mismatch pr=7 head=feature/other base=integration cross_repository=false https://github.com/skc-t7.R5ayKX/a-origin/pull/7
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP mismatch pr=7 head=feature/sample base=integration cross_repository=false https://github.com/else/where/pull/7
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP mismatch pr=7 head=feature/sample base=integration cross_repository=true https://github.com/skc-t7.R5ayKX/a-origin/pull/7
+[exit 1]
+=== closed and merged
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP closed CLOSED pr=7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP closed MERGED pr=7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7
+[exit 1]
+=== two pull requests
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP ambiguous numbers=7,9
+[exit 1]
+=== the read fails
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+=== an open pull request whose log is only in pr-submit's default folder (not this run's)
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
+[exit 1]
+=== an open pull request whose log is in an older folder of this run, newest folder empty
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/skill-creator/e783af5b819a/pr-submit/monitor-run-7.jsonl
+[exit 1]
+=== pr-lookup without commit.md
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+creator.sh pr-lookup: .dev/skill-creator/e783af5b819a/commit.md is missing: wave 6 is not finished
+[exit 2]
+=== every gh call of the whole run: only the list call; attempted writes:
+
+$ sort -u /tmp/skc-t7.R5ayKX/fake/gh-calls.log
+gh pr list --repo skc-t7.R5ayKX/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+
+$ cat /tmp/skc-t7.R5ayKX/fake/gh-writes.log
+[exit 0]
+
+################ H. next over the proofs (a run whose waves 1 to 7 are in different states)
+--- nothing yet: wave 1, unfinished intake
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/f3aae2227e52
+next: 1 -
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/f3aae2227e52
+next: 2 .dev/skill-creator/f3aae2227e52/brainstorm
+[exit 0]
+--- a failed brainstorm: the next free folder
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/f3aae2227e52
+next: 2 .dev/skill-creator/f3aae2227e52/brainstorm-2
+[exit 0]
+--- brainstorm done, design not started
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/h/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/f3aae2227e52
+next: 3 .dev/skill-creator/f3aae2227e52/design
+[exit 0]
+
+################ J. next over a run whose waves 1 to 6 are finished (repository A: the commit is pushed and recorded)
+--- each wave 1 to 6 is ok or warn; the first unfinished wave is 7, and no folder exists yet
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 1
+wave-check: ok 1
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 2
+wave-check: ok 2
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 3
+wave-check: ok 3
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 4
+wave-check: ok 4
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 5
+wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED package=to-do
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 6
+wave-check: ok 6
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- a log with no terminal event: the folder to resume in
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- a recorded failure: no call at all
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 7 -
+[exit 0]
+--- a clean log: every wave is finished
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 8 -
+[exit 0]
+--- a failed planning call (package contract status failed) in wave 4, and an unresolved package
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 4 .dev/skill-creator/e783af5b819a/workflow-2
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh next --run .dev/skill-creator/e783af5b819a
+next: 4 -
+[exit 0]
+
+################ I. the real plan gate through the real uv (call form: uv run --no-project remediate.py gate --root . --base origin/<development>)
+
+$ env HOME=/tmp/skc-t7.R5ayKX/home bash /tmp/skc-t7.R5ayKX/i/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh gate --run .dev/skill-creator/1d3ce7dccfd5
+gate: refused E-SKC-PLAN-GATE
+[exit 1]
+
+$ cat .dev/skill-creator/1d3ce7dccfd5/gate.json
+{"status": "refused", "base": "origin/integration", "packages": [{"id": "TASK-WF-rehearsal-20261201-000000", "state": "to-do", "verdict": null, "open_blockers": [], "reviewed_plan_sha256": null, "refused": true}], "refusals": [{"package": "TASK-WF-rehearsal-20261201-000000", "state": "to-do", "code": "E-PLAN-CONTRACT", "key": "return-contract.yaml", "message": "TASK-WF-rehearsal-20261201-000000: return-contract.yaml: missing"}], "unreviewed": []}
+[exit 0]
+
+$ grep -n ^plan gate .dev/skill-creator/1d3ce7dccfd5/commit.md
+6:plan gate: refused
+[exit 0]
+
+# done; scratch folder /tmp/skc-t7.R5ayKX
+
+
+################ RE-RUN AFTER THE FIX (review-1 findings F1.1 and F1.2): this section was appended after the fix; the sections above are the first run and are unchanged
+# Change: creator.sh pr_list_rows refuses a lookup row that is not six tab-separated fields with a numeric first field as read_failed (F1.2); v_pr_lookup applies the identification rule with a log found only in pr-submit default folders as the recorded failure (F1.1).
+# Harness: /tmp/impl/t7-rerun.sh (new cases R1 and R2, repository A built quietly through record-push) and the unchanged /tmp/impl/t7-smoke.sh run again in full (PYTHONDONTWRITEBYTECODE=1).
+# Full first-run harness re-run: 689 lines of output as before; after normalising temp-folder names, run keys and commit ids the only difference to the first run is one line, the case "an open pull request whose log is only in pr-submit default folder, log ends terminal_clean":
+#   before: pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
+#   after:  pr: refused E-SKC-STEP-FAILED terminal_clean reason=none unmatched none_found
+# Every wave 7 fixture of sections E and F (wave-check ok / warn / refused, pr-lookup done / resume / create / attach) printed the same lines as in the first run.
+
+# re-run after the fix (F1.1 default-folder log, F1.2 lookup row parse); harness /tmp/impl/t7-rerun.sh
+
+################ R1. F1.1: one OPEN row, no log in the run's folders, a log only in .dev/pr-monitor/pr-7-<time>/
+--- default-folder log ends terminal_halted (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_max_rounds (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_timeout (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_timeout reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_timeout reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_augment_no_response (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_augment_no_response reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_augment_no_response reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_failed (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_failed reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_failed reason=needs_human_decision unmatched none_found
+[exit 1]
+--- terminal_halted with no recorded reason
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=none unmatched none_found
+[exit 1]
+--- that folder absent: the lost-create attach still works
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: attach 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- default-folder log with no terminal event
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 1]
+--- default-folder log that is not JSON lines
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED unreadable_log reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 1]
+--- default-folder log ends terminal_clean (nothing else): the log is taken as the recorded result, no later person run
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_clean reason=none unmatched none_found
+[exit 1]
+--- failed default-folder log F and a later passing person-run log L in another default folder: done person-run
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl
+[exit 0]
+--- failed default-folder log F and a later log L that passes but ends terminal_failed with its own reason
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run terminal_failed reason=own_reason
+[exit 1]
+--- F failed, a later log L of another repository
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl:same_repository
+[exit 1]
+--- closed row with a default-folder log: closed comes first (unchanged)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP closed CLOSED pr=7 https://github.com/skc-t7.wKw14B/a-origin/pull/7
+[exit 1]
+--- a log in the run's own older folder (unchanged path): halted
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+--- wave-check 7 on a run folder with a default-folder log only (reads the run's folders only, unchanged)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED no_run_log folder=none
+[exit 1]
+--- no pull request call other than the list call:
+
+$ sort -u /tmp/skc-t7.wKw14B/fake/gh-calls.log
+gh pr list --repo skc-t7.wKw14B/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+
+$ cat /tmp/skc-t7.wKw14B/fake/gh-writes.log
+[exit 0]
+
+################ R2. F1.2: lookup rows that do not parse
+--- a line that is not a row (garbage line)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- five fields
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- seven fields
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- six fields, the number is not digits
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- one good row and one bad row
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- the gh read itself fails (exit 1)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- a good row and an empty answer still work
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: attach 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: create .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- a bad row also stops with a log present: clean log of the run, then 'done' falls back to #7 (the read failed)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 #7
+[exit 0]
+--- a bad row, a failed log and a later passing log: the identification rule cannot check the head, so it does not pass
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- the same with a good row: the person run passes (control)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+--- every gh call of this run: only the list call; attempted writes:
+
+$ sort -u /tmp/skc-t7.wKw14B/fake/gh-calls.log
+gh pr list --repo skc-t7.wKw14B/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+
+$ cat /tmp/skc-t7.wKw14B/fake/gh-writes.log
+[exit 0]
+# done; scratch folder /tmp/skc-t7.wKw14B
+
+# checks after the fix
+$ bash -n src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+[exit 0]
+$ uv run pytest tests/identity/test_no_typed_names.py -q
+35 passed, 1 warning
+$ uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classified" -q
+1 failed, 2 passed: test_every_write_verb_hit_is_classified fails only on the one classified gh pr list line (src ... creator.sh:2306), as before the fix; Task 10 adds its classification row
+$ grep -nwE "master|main|integration|staging" creator.sh
+lines 37, 153 and 2020 only (roles.staging comment and read_role staging); no typed branch name
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index ccf8ba649..a81d2c2fc 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -48,6 +48,7 @@ export GIT_OPTIONAL_LOCKS=0 GIT_LITERAL_PATHSPECS=1
 
 SKILL_NAME=sc-skill-creator-protocol
 VERB=""
+OUT_PREFIX=""
 TOP=""
 DEV=""
 STG=""
@@ -76,11 +77,14 @@ TEMPLATES=(
 # Shared helpers
 # ---------------------------------------------------------------------------------------
 
-# refuse <code> <reason> [details...]: the one refusal line on stdout, then exit 1.
+# refuse <code> <reason> [details...]: the one refusal line on stdout, then exit 1. A first
+# argument that is not a code (the verb word of the lookup line) is dropped; the line starts
+# with OUT_PREFIX when a verb sets one (pr-lookup prints "pr:"), else with the verb.
 refuse() {
     local code=$1 line
+    case "$code" in E-* | W-*) ;; *) shift && code=$1 ;; esac
     shift
-    line="$VERB: refused $code $*"
+    line="${OUT_PREFIX:-$VERB}: refused $code $*"
     printf '%s\n' "${line% }"
     exit 1
 }
@@ -658,8 +662,8 @@ v_name_check() {
 }
 
 # ---------------------------------------------------------------------------------------
-# wave-check --run <run> --wave <n>   (waves 1 to 5 here; waves 6 and 7 come with the
-# publication verbs). The result of a wave is set by wc_run in WC_KIND (ok|warn|refused),
+# wave-check --run <run> --wave <n>   (waves 1 to 7; the proofs of waves 6 and 7 are read by
+# wc_wave6 and wc_wave7 further down). The result of a wave is set by wc_run in WC_KIND (ok|warn|refused),
 # WC_CODE, WC_STATUS, WC_REASON and WC_DETAIL, so that next can reuse it without printing.
 # Only mechanical proof fields are read; the session still checks what they mean.
 # A proof that is missing, unreadable or holds a value not listed counts as refused.
@@ -1052,7 +1056,7 @@ wc_wave5() {
     esac
 }
 
-# wc_run <n>: set the WC_ variables for wave n (1 to 5 here).
+# wc_run <n>: set the WC_ variables for wave n (1 to 7).
 wc_run() {
     WC_KIND=""
     WC_CODE=E-SKC-STEP-FAILED
@@ -1065,7 +1069,9 @@ wc_run() {
         3) wc_wave3 ;;
         4) wc_wave4 ;;
         5) wc_wave5 ;;
-        *) usage_err "wave $1 is not available in this version of the script" ;;
+        6) wc_wave6 ;;
+        7) wc_wave7 ;;
+        *) usage_err "wave $1 has no proof to read: --wave takes a number from 1 to 7" ;;
     esac
     [ -n "$WC_KIND" ] || usage_err "wave $1 gave no result"
 }
@@ -1837,6 +1843,848 @@ v_stage_plan() {
         "$(printf '%s\n' "${stage[@]}" | LC_ALL=C sort -u | grep -c .)" \
         "$(if [ "${#left[@]}" -gt 0 ]; then printf '%s\n' "${left[@]}" | LC_ALL=C sort -u | grep -c .; else printf 0; fi)"
 }
+# ---------------------------------------------------------------------------------------
+# Publication: record-commit, gate, push-check, record-push (the commit.md record)
+# The four writes to git are run by the session as plain commands; these verbs decide and
+# record. commit.md is rewritten whole by record-commit; gate sets its plan gate line and
+# record-push its pushed line; nothing else changes it.
+# ---------------------------------------------------------------------------------------
+
+# commit_get <label>: the value of a "<label>: value" line of commit.md.
+commit_get() { sed -n "s/^$1: //p" "$RUN_REL/commit.md" 2>/dev/null | head -n 1; }
+
+# commit_set <label> <value>: replace the first "<label>: " line of commit.md, written whole.
+commit_set() {
+    local tf="$RUN_REL/commit.md.tmp.$$"
+    awk -v l="$1: " -v v="$2" 'index($0, l) == 1 && !d {print l v; d = 1; next} {print}' "$RUN_REL/commit.md" >"$tf" &&
+        mv -f -- "$tf" "$RUN_REL/commit.md" || usage_err "cannot write $RUN_REL/commit.md"
+}
+
+# remote_tip <branch>: the 40-hex id of refs/heads/<branch> on origin (one read), else nothing.
+remote_tip() {
+    git ls-remote origin "refs/heads/$1" </dev/null 2>/dev/null | awk -v r="refs/heads/$1" '$2 == r {print $1; exit}'
+}
+
+# stage_section <label>: the "- " entries under "<label>:" of stage.txt.
+stage_section() {
+    awk -v want="$1:" '$0 == want {f = 1; next} /^[a-z ]+:$/ {f = 0} f && /^- / {sub(/^- /, ""); print}' "$RUN_REL/stage.txt" 2>/dev/null
+}
+
+# approved_path <path>: the path is in the approved set (files= of the latest complete record
+# of each task, or under this run's package folder), never a .claude path other than the
+# settings file and never under the run folder tree.
+approved_path() {
+    case "$1" in
+        .dev/skill-creator/*) return 1 ;;
+        .claude/settings.json) ;;
+        .claude/*) return 1 ;;
+        .dev/tasks/to-do/"$PKG_ID"/* | .dev/tasks/done/"$PKG_ID"/*) return 0 ;;
+    esac
+    files_name "$FILES_DONE" "$1"
+}
+
+# only_run_arg <verb args...>: the one --run argument of a verb that takes nothing else (ONLY_RUN).
+only_run_arg() {
+    local run=""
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
+    ONLY_RUN=$run
+}
+
+v_record_commit() {
+    local run="" key="" adopt=0 pkey sbranch head parents c p files stage left
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            --key)
+                [ $# -ge 2 ] || usage_err "--key needs a key"
+                key=$2
+                shift 2
+                ;;
+            --adopt)
+                adopt=1
+                shift
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    [ -n "$key" ] || usage_err "--key is required"
+    init_top
+    parse_run_arg "$run"
+    load_run
+    pkey=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
+    [ "$key" = "$pkey" ] || usage_err "--key is not the key of $RUN_REL"
+    sbranch=$(sed -n 's/^branch: //p' "$RUN_REL/preflight.md" | head -n 1)
+    [ -n "$BRANCH" ] && [ "$BRANCH" = "$sbranch" ] ||
+        refuse E-SKC-COMMIT branch_moved "the run is on $sbranch, this is ${BRANCH:-a detached HEAD}"
+    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
+    if [ -f "$RUN_REL/commit.md" ]; then
+        # a rerun: the record of this commit is kept as it is (its gate and push lines stay)
+        c=$(commit_get commit)
+        [ "$c" = "$head" ] || refuse E-SKC-COMMIT recorded_commit_differs "recorded $c, HEAD $head"
+        printf 'record-commit: ok %s\n' "$head"
+        return 0
+    fi
+    [ "$head" != "$BASE_HEAD" ] || refuse E-SKC-COMMIT no_commit "HEAD is still the baseline commit"
+    parents=$(git rev-list --parents -n 1 HEAD </dev/null 2>/dev/null) || usage_err "git rev-list failed"
+    [ "$parents" = "$head $BASE_HEAD" ] ||
+        refuse E-SKC-COMMIT parent_not_baseline "the only parent of HEAD must be $BASE_HEAD"
+    git log -1 --format=%B HEAD </dev/null | grep -Fxq "Skill-creator-run: $key" ||
+        refuse E-SKC-COMMIT no_trailer "the commit message holds no line Skill-creator-run: $key"
+    files=$(git diff-tree --no-commit-id --name-only --no-renames -r -z HEAD </dev/null | tr '\0' '\n' | LC_ALL=C sort -u | sed '/^$/d') ||
+        usage_err "git diff-tree failed"
+    if [ "$adopt" = 1 ]; then
+        need_package
+        TASKS_TSV=$(ledger_tasks)
+        FILES_DONE=$(latest_files complete)
+        while IFS= read -r p; do
+            [ -n "$p" ] || continue
+            approved_path "$p" || refuse E-SKC-COMMIT outside_approved_set "$p"
+        done <<<"$files"
+    else
+        [ -f "$RUN_REL/stage.txt" ] || usage_err "$RUN_REL/stage.txt is missing: run stage-plan first"
+        stage=$(stage_section stage | LC_ALL=C sort -u)
+        if [ "$files" != "$stage" ]; then
+            p=$(comm -3 <(printf '%s\n' "$files") <(printf '%s\n' "$stage") | sed -e '/^$/d' -e 's/^[[:space:]]*//' | head -n 1)
+            refuse E-SKC-COMMIT file_list_differs "$p"
+        fi
+    fi
+    left=$(stage_section 'left out')
+    {
+        printf 'Skill creator commit\ncommit: %s\nbranch: %s\nbase: %s\nkey: %s\nplan gate: not run\npushed: no\npaths:\n' \
+            "$head" "$BRANCH" "$BASE_HEAD" "$key"
+        if [ -n "$files" ]; then printf '%s\n' "$files" | sed 's/^/- /'; fi
+        printf 'left out:\n'
+        if [ -n "$left" ]; then printf '%s\n' "$left" | sed 's/^/- /'; fi
+    } >"$RUN_REL/commit.md.tmp.$$" && mv -f -- "$RUN_REL/commit.md.tmp.$$" "$RUN_REL/commit.md" ||
+        usage_err "cannot write $RUN_REL/commit.md"
+    printf 'record-commit: ok %s\n' "$head"
+}
+
+v_gate() {
+    local rem out rc st
+    only_run_arg "$@"
+    init_top
+    parse_run_arg "$ONLY_RUN"
+    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
+    if [ "$(commit_get 'plan gate')" = ok ]; then
+        printf 'gate: kept\n'
+        return 0
+    fi
+    read_role development DEV
+    rem=$(find_skill_file sc-workflow-protocol scripts/remediate.py) ||
+        usage_err "remediate.py is in neither skill folder"
+    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
+    out=$(uv run --no-project "$rem" gate --root . --base "origin/$DEV" </dev/null 2>/dev/null)
+    rc=$?
+    st=$(printf '%s' "$out" | tr -d '\n' | grep -o '"status": *"[a-z]*"' | head -n 1 | sed 's/.*"\([a-z]*\)"$/\1/')
+    printf '%s\n' "$out" >"$RUN_REL/gate.json.tmp.$$" && mv -f -- "$RUN_REL/gate.json.tmp.$$" "$RUN_REL/gate.json" ||
+        usage_err "cannot write $RUN_REL/gate.json"
+    if [ "$rc" = 0 ] && [ "$st" = ok ]; then
+        commit_set 'plan gate' ok
+        printf 'gate: ok\n'
+    elif [ "$rc" = 1 ] || [ "$st" = refused ]; then
+        commit_set 'plan gate' refused
+        refuse E-SKC-PLAN-GATE
+    else
+        usage_err "the plan gate gave no answer (exit $rc)"
+    fi
+}
+
+# push-check: reads commit.md and the branch rules; it refuses and gives the values the push needs. It
+# reads the roles and the shared protected
+# list again, so a list that can no longer be read stops before anything is pushed.
+v_push_check() {
+    local g head tip
+    only_run_arg "$@"
+    init_top
+    parse_run_arg "$ONLY_RUN"
+    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
+    PUSH_COMMIT=$(commit_get commit)
+    PUSH_BRANCH=$(commit_get branch)
+    g=$(commit_get 'plan gate')
+    [[ "$PUSH_COMMIT" =~ ^[0-9a-f]{40}$ ]] && [ -n "$PUSH_BRANCH" ] || usage_err "commit.md holds no commit or branch"
+    read_role development DEV
+    read_role staging STG
+    read_role release REL
+    read_protected
+    [ "$g" = ok ] || refuse E-SKC-PLAN-GATE "plan_gate_${g// /_}"
+    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
+    [ "$BRANCH" = "$PUSH_BRANCH" ] ||
+        refuse E-SKC-PUSH branch_moved "recorded $PUSH_BRANCH, now ${BRANCH:-a detached HEAD}"
+    if [ "$BRANCH" = "$DEV" ] || [ "$BRANCH" = "$STG" ] || [ "$BRANCH" = "$REL" ] || [ "$PROT_VALUE" = true ]; then
+        refuse E-SKC-PUSH protected_branch "$BRANCH is named by a role or by the protected list"
+    fi
+    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
+    if [ "$head" != "$PUSH_COMMIT" ]; then
+        if git merge-base --is-ancestor "$PUSH_COMMIT" "$head" </dev/null 2>/dev/null; then
+            refuse E-SKC-PUSH head_moved "recorded $PUSH_COMMIT, HEAD $head"
+        fi
+        refuse E-SKC-PUSH commit_gone "recorded $PUSH_COMMIT is not in the history of HEAD"
+    fi
+    tip=$(remote_tip "$BRANCH") || tip=""
+    if [ -n "$tip" ] && [ "$tip" = "$PUSH_COMMIT" ]; then
+        printf 'push-check: done\n'
+    else
+        printf 'push-check: needed %s\n' "$BRANCH"
+    fi
+}
+
+v_record_push() {
+    local c b tip
+    only_run_arg "$@"
+    init_top
+    parse_run_arg "$ONLY_RUN"
+    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
+    c=$(commit_get commit)
+    b=$(commit_get branch)
+    [[ "$c" =~ ^[0-9a-f]{40}$ ]] && [ -n "$b" ] || usage_err "commit.md holds no commit or branch"
+    tip=$(remote_tip "$b") || tip=""
+    if [ -n "$tip" ] && [ "$tip" = "$c" ]; then
+        commit_set pushed yes
+        printf 'record-push: ok\n'
+    else
+        refuse E-SKC-PUSH not_on_origin "remote tip ${tip:-none}, recorded $c"
+    fi
+}
+
+# wave 6: commit.md holds a commit id, plan gate: ok and pushed: yes. A missing part is the
+# refusal of the verb that makes it, never the wave-failed code.
+wc_wave6() {
+    local f="$RUN_REL/commit.md" c g p
+    if [ ! -f "$f" ] || [ ! -r "$f" ]; then
+        WC_CODE=E-SKC-COMMIT
+        wc_fail no_commit_record "" "$f"
+        return
+    fi
+    c=$(commit_get commit)
+    g=$(commit_get 'plan gate')
+    p=$(commit_get pushed)
+    if ! [[ "$c" =~ ^[0-9a-f]{40}$ ]]; then
+        WC_CODE=E-SKC-COMMIT
+        wc_fail no_commit "" "$f"
+    elif [ "$g" != ok ]; then
+        WC_CODE=E-SKC-PLAN-GATE
+        wc_fail "plan_gate_$(oneline "${g:-none}" | tr ' ' '_')" "" "$f"
+    elif [ "$p" != yes ]; then
+        WC_CODE=E-SKC-PUSH
+        wc_fail not_pushed "" "$f"
+    else
+        WC_KIND=ok
+    fi
+}
+
+# ---------------------------------------------------------------------------------------
+# Wave 7 and pr-lookup: the run logs of the review tool, the one read-only pull request
+# lookup and the rule that recognises a later review the person ran. Everything here only
+# reads; the creator never starts a new review of a pull request whose review ended without
+# a clean result, never picks a log by file time and never guesses.
+# ---------------------------------------------------------------------------------------
+
+W7_REPO=""
+W7_BRANCH=""
+W7_BASE=""
+W7_COMMIT=""
+W7_FDIR=""
+W7_LOG=""
+W7_N=""
+W7_PERSON=""
+W7_TIP=""
+W7_TIP_READ=0
+W7_KIND=""
+W7_CODE=""
+W7_STATUS=""
+W7_REASON=""
+W7_DETAIL=""
+W7_LOGS=()
+LK_DONE=0
+LK_OK=0
+LK_ROWS=""
+LK_ERR=""
+F_TERM=""
+F_REASON=""
+F_TS=""
+F_RUN=""
+F_PUSH=""
+JS_BAD=0
+JS_EVENTS=0
+JS_RUN_ID=""
+JS_FIRST_TS=""
+JS_TERM=""
+JS_TERM_REASON=""
+JS_TERM_TS=""
+JS_PUSH_SHA=""
+JS_REPO_N=0
+JS_REPO_BAD=0
+JS_NUM_N=0
+JS_NUM_BAD=0
+JS_HEAD_N=0
+JS_HEAD_BAD=0
+
+# jl_summary <log> <repo> <number> <head>: key=value lines about one run log (JSON lines):
+# bad (the first line that is not a JSON object with an event_type, else 0), events, run_id,
+# first_ts, the last terminal event (term, term_reason, term_ts), push_sha (target_sha of the
+# last push_completed event), and for pr.repo, pr.number and pr.head the count of events that
+# carry it (n) and of those that differ from the expected value (bad). The reason is read at
+# the top level of an event, else in its payload.
+# shortcut: values inside arrays are not read, upgrade if a log ever carries these fields there.
+jl_summary() {
+    JL_REPO=$2 JL_NUM=$3 JL_HEAD=$4 awk '
+        function scan(s,    i, n, c, j, cc, val, isstr, k, arr, path) {
+            delete V
+            delete IS
+            err = ""
+            n = length(s); i = 1; d = 0; pend = ""
+            while (i <= n) {
+                c = substr(s, i, 1)
+                if (c == " " || c == "\t" || c == "\r") { i++; continue }
+                if (c == "{" || c == "[") {
+                    d++; ct[d] = c; ck[d] = pend; pend = ""
+                    expk[d] = (c == "{") ? 1 : 0
+                    i++; continue
+                }
+                if (c == "}" || c == "]") {
+                    if (d < 1 || (c == "}" && ct[d] != "{") || (c == "]" && ct[d] != "[")) { err = "close"; return }
+                    d--; i++; continue
+                }
+                if (c == ",") { if (d >= 1 && ct[d] == "{") expk[d] = 1; i++; continue }
+                if (c == ":") { i++; continue }
+                if (c == "\"") {
+                    j = i + 1; val = ""
+                    while (j <= n) {
+                        cc = substr(s, j, 1)
+                        if (cc == "\\") { val = val substr(s, j, 2); j += 2; continue }
+                        if (cc == "\"") break
+                        val = val cc; j++
+                    }
+                    if (j > n) { err = "unterminated"; return }
+                    i = j + 1; isstr = 1
+                } else {
+                    j = i
+                    while (j <= n && substr(s, j, 1) !~ /[],} \t\r]/) j++
+                    val = substr(s, i, j - i); i = j; isstr = 0
+                }
+                if (d < 1) { err = "toplevel"; return }
+                if (ct[d] == "{" && expk[d]) { pend = val; cur[d] = val; expk[d] = 0; continue }
+                arr = 0; path = ""
+                for (k = 1; k <= d; k++) if (ct[k] == "[") arr = 1
+                if (!arr) {
+                    for (k = 2; k <= d; k++) path = path ck[k] "."
+                    path = path cur[d]
+                    V[path] = val; IS[path] = isstr
+                }
+                pend = ""
+            }
+            if (d != 0) err = "open"
+        }
+        function str(p) { return ((p in V) && IS[p]) ? V[p] : "" }
+        {
+            line = $0
+            if (line ~ /^[ \t\r]*$/) next
+            scan(line)
+            sub(/^[ \t\r]+/, "", line)
+            if (err != "" || substr(line, 1, 1) != "{" || !("event_type" in V)) { bad = NR; exit }
+            events++
+            et = V["event_type"]
+            ts = str("timestamp")
+            if (events == 1) first_ts = ts
+            if (run_id == "" && ("run_id" in V)) run_id = V["run_id"]
+            if ("pr.repo" in V) { repo_n++; if (tolower(V["pr.repo"]) != tolower(ENVIRON["JL_REPO"])) repo_bad++ }
+            if ("pr.number" in V) { num_n++; if (V["pr.number"] != ENVIRON["JL_NUM"]) num_bad++ }
+            if ("pr.head" in V) { head_n++; if (V["pr.head"] != ENVIRON["JL_HEAD"]) head_bad++ }
+            if (et ~ /^terminal_(clean|max_rounds|halted|timeout|failed|augment_no_response)$/) {
+                term = et; term_ts = ts
+                term_reason = str("reason")
+                if (term_reason == "") term_reason = str("payload.reason")
+            }
+            if (et == "push_completed") {
+                sha = str("target_sha")
+                if (sha == "") sha = str("payload.target_sha")
+                if (sha != "") push_sha = sha
+            }
+        }
+        END {
+            printf "bad=%d\nevents=%d\nrun_id=%s\nfirst_ts=%s\n", bad + 0, events + 0, run_id, first_ts
+            printf "term=%s\nterm_reason=%s\nterm_ts=%s\npush_sha=%s\n", term, term_reason, term_ts, push_sha
+            printf "repo_n=%d\nrepo_bad=%d\nnum_n=%d\nnum_bad=%d\nhead_n=%d\nhead_bad=%d\n", repo_n + 0, repo_bad + 0, num_n + 0, num_bad + 0, head_n + 0, head_bad + 0
+        }
+    ' "$1"
+}
+
+# jl_load <log> <repo> <number> <head>: sets the JS_ variables from jl_summary; returns 1 when
+# the log cannot be read as JSON lines.
+jl_load() {
+    local out k v
+    out=$(jl_summary "$@" 2>/dev/null) || return 1
+    while IFS== read -r k v; do
+        case "$k" in
+            bad) JS_BAD=$v ;;
+            events) JS_EVENTS=$v ;;
+            run_id) JS_RUN_ID=$v ;;
+            first_ts) JS_FIRST_TS=$v ;;
+            term) JS_TERM=$v ;;
+            term_reason) JS_TERM_REASON=$(oneline "$v") ;;
+            term_ts) JS_TERM_TS=$v ;;
+            push_sha) JS_PUSH_SHA=$v ;;
+            repo_n) JS_REPO_N=$v ;;
+            repo_bad) JS_REPO_BAD=$v ;;
+            num_n) JS_NUM_N=$v ;;
+            num_bad) JS_NUM_BAD=$v ;;
+            head_n) JS_HEAD_N=$v ;;
+            head_bad) JS_HEAD_BAD=$v ;;
+        esac
+    done <<<"$out"
+    [ "$JS_BAD" = 0 ]
+}
+
+# ts_epoch <timestamp>: nanoseconds since the epoch of an ISO 8601 time, else nothing (the
+# logs cannot be ordered). File times are never used.
+ts_epoch() {
+    [[ "$1" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?(Z|[+-][0-9]{2}:?[0-9]{2})?$ ]] || return 1
+    date -u -d "$1" +%s%N 2>/dev/null
+}
+
+# owner_repo <remote url>: "owner/repo" of origin (https, ssh and path forms alike).
+owner_repo() {
+    local u=${1%/} o r
+    u=${u%.git}
+    r=${u##*[/:]}
+    u=${u%[/:]*}
+    o=${u##*[/:]}
+    [ -n "$r" ] && [ -n "$o" ] && printf '%s/%s' "$o" "$r"
+}
+
+# free_folder <step>: the next free <run>/<step>-<k>/ folder (the bare name when none exists).
+free_folder() {
+    local n k
+    n=$(newest_folder "$1")
+    if [ -z "$n" ]; then
+        printf '%s' "$RUN_REL/$1"
+    elif [ "$n" = "$RUN_REL/$1" ]; then
+        printf '%s' "$RUN_REL/$1-2"
+    else
+        k=${n##*-}
+        printf '%s' "$RUN_REL/$1-$((k + 1))"
+    fi
+}
+
+# w7_ctx: the facts every lookup needs, from commit.md and the roles file and origin; returns
+# 1 when commit.md holds no branch or commit.
+w7_ctx() {
+    local url
+    [ -z "$W7_BRANCH" ] || return 0
+    [ -f "$RUN_REL/commit.md" ] || return 1
+    W7_BRANCH=$(commit_get branch)
+    W7_COMMIT=$(commit_get commit)
+    if [ -z "$W7_BRANCH" ] || ! [[ "$W7_COMMIT" =~ ^[0-9a-f]{40}$ ]]; then
+        W7_BRANCH=""
+        return 1
+    fi
+    read_role development W7_BASE
+    url=$(git remote get-url origin </dev/null 2>/dev/null) || url=""
+    W7_REPO=$(owner_repo "$url") || W7_REPO=""
+    return 0
+}
+
+# pr_list_rows: the one read-only pull request lookup, one tab separated row per pull request.
+# A caller reads it inside $( ), so a failed read arrives as the refusal text and an exit
+# status of 1.
+pr_list_rows() {
+    local repo=$W7_REPO branch=$W7_BRANCH base=$W7_BASE out
+    out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq '.[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv' </dev/null 2>/dev/null) || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
+    # a row that is not six tab separated fields with a numeric number is a read that did not parse
+    printf '%s\n' "$out" | awk -F'\t' 'NF && (NF != 6 || $1 !~ /^[0-9]+$/) { bad = 1 } END { exit bad }' || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
+    printf '%s\n' "$out"
+}
+
+# lk_load: make the lookup once; LK_OK is 1 when it was read.
+lk_load() {
+    [ "$LK_DONE" = 0 ] || return 0
+    LK_DONE=1
+    if LK_ROWS=$(pr_list_rows); then
+        LK_OK=1
+        LK_ROWS=$(printf '%s\n' "$LK_ROWS" | sed '/^$/d')
+    else
+        LK_OK=0
+        LK_ERR=$LK_ROWS
+        LK_ROWS=""
+    fi
+}
+
+# lk_match <number>: success when the lookup found exactly one row, number <number>, with this
+# run's head branch, base, repository (the owner/repo of its URL) and no fork.
+lk_match() {
+    lk_load
+    [ "$LK_OK" = 1 ] || return 1
+    awk -F'\t' -v n="$1" -v h="$W7_BRANCH" -v b="$W7_BASE" -v r="$W7_REPO" '
+        function repo_of(u,    a) {
+            sub(/^[A-Za-z]+:\/\/[^\/]+\//, "", u)
+            split(u, a, "/")
+            return tolower(a[1] "/" a[2])
+        }
+        { rows++; if ($1 == n && $4 == h && $5 == b && repo_of($3) == tolower(r) && $6 == "false") ok = 1 }
+        END { exit (rows == 1 && ok) ? 0 : 1 }
+    ' <<<"$LK_ROWS"
+}
+
+# lk_url <number>: the URL the lookup gives for the pull request, else "#<number>".
+lk_url() {
+    local u=""
+    if w7_ctx; then
+        lk_load
+        [ "$LK_OK" != 1 ] || u=$(awk -F'\t' -v n="$1" '$1 == n {print $3; exit}' <<<"$LK_ROWS")
+    fi
+    printf '%s' "${u:-#$1}"
+}
+
+# w7_refuse <code> <status> <reason> [detail]: the refusal result of wave 7.
+w7_refuse() {
+    W7_KIND=refused
+    W7_CODE=$1
+    W7_STATUS=$2
+    W7_REASON=${3:-none}
+    W7_DETAIL=${4:-}
+}
+
+# w7_scan: the logs of the newest <run>/pr-submit*/ folder.
+w7_scan() {
+    local f
+    W7_LOGS=()
+    W7_FDIR=$(newest_folder pr-submit)
+    [ -n "$W7_FDIR" ] || return 0
+    for f in "$W7_FDIR"/monitor-run-*.jsonl; do
+        [ -f "$f" ] && W7_LOGS+=("$f")
+    done
+    return 0
+}
+
+# w7_ident: the identification rule. F_ holds the recorded failure of log W7_LOG (number
+# W7_N). A candidate log counts only when it names the same repository and pull request and
+# head branch (and the lookup finds that one pull request), records the same revision as the
+# remote branch tip, and was written after the failure by event timestamps and run id.
+w7_ident() {
+    local c n=$W7_N fails te le rev line="" npass=0 detail="" i
+    local -a cands=() passed=()
+    if ! w7_ctx; then
+        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" no_commit_record
+        return
+    fi
+    for c in "$RUN_REL"/pr-submit*/monitor-run-"$n".jsonl .dev/pr-monitor/pr-"$n"-*/monitor-run-"$n".jsonl; do
+        if [ -f "$c" ] && [ "$c" != "$W7_LOG" ]; then cands+=("$c"); fi
+    done
+    if [ "$W7_TIP_READ" = 0 ]; then
+        W7_TIP_READ=1
+        W7_TIP=$(remote_tip "$W7_BRANCH") || W7_TIP=""
+    fi
+    for c in ${cands[@]+"${cands[@]}"}; do
+        if ! jl_load "$c" "$W7_REPO" "$n" "$W7_BRANCH"; then
+            w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "unreadable_log $c"
+            return
+        fi
+        fails=""
+        { [ "$JS_REPO_N" -gt 0 ] && [ "$JS_REPO_BAD" = 0 ]; } || fails+="${fails:+,}same_repository"
+        { [ "$JS_NUM_N" -gt 0 ] && [ "$JS_NUM_BAD" = 0 ]; } || fails+="${fails:+,}same_pull_request"
+        { [ "$JS_HEAD_N" -gt 0 ] && [ "$JS_HEAD_BAD" = 0 ] && lk_match "$n"; } || fails+="${fails:+,}same_head_branch"
+        rev=${JS_PUSH_SHA:-${F_PUSH:-$W7_COMMIT}}
+        if ! { [ -n "$W7_TIP" ] && [ "$W7_TIP" = "$rev" ] && git merge-base --is-ancestor "$W7_COMMIT" "$W7_TIP" </dev/null 2>/dev/null; }; then
+            fails+="${fails:+,}same_revision"
+        fi
+        te=$(ts_epoch "$F_TS") || te=""
+        le=$(ts_epoch "$JS_FIRST_TS") || le=""
+        if ! { [ -n "$JS_RUN_ID" ] && [ -n "$F_RUN" ] && [ "$JS_RUN_ID" != "$F_RUN" ] && [ -n "$te" ] && [ -n "$le" ] && [ "$le" -gt "$te" ]; }; then
+            fails+="${fails:+,}written_after"
+        fi
+        if [ -z "$fails" ]; then
+            passed+=("$c")
+        else
+            detail+=" $c:$fails"
+        fi
+    done
+    npass=${#passed[@]}
+    if [ "$npass" = 0 ]; then
+        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "unmatched${detail:- none_found}"
+    elif [ "$npass" -gt 1 ]; then
+        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "ambiguous_person_runs ${passed[*]}"
+    else
+        jl_load "${passed[0]}" "$W7_REPO" "$n" "$W7_BRANCH" || true
+        case "$JS_TERM" in
+            terminal_clean)
+                W7_KIND=person_done
+                W7_PERSON=${passed[0]}
+                ;;
+            "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0]}" ;;
+            *) w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run $JS_TERM reason=${JS_TERM_REASON:-none}" ;;
+        esac
+    fi
+}
+
+# w7_with_log: the newest folder holds exactly one log (W7_LOGS[0]). Sets W7_KIND to ok_clean,
+# unfinished (no terminal event), person_done or refused.
+w7_with_log() {
+    local n
+    W7_LOG=${W7_LOGS[0]}
+    n=${W7_LOG##*/monitor-run-}
+    n=${n%.jsonl}
+    W7_N=$n
+    if ! [[ "$n" =~ ^[0-9]+$ ]] || ! jl_load "$W7_LOG" "" "" ""; then
+        w7_refuse E-SKC-STEP-FAILED unreadable_log none "$W7_LOG"
+        return
+    fi
+    F_TERM=$JS_TERM
+    F_REASON=$JS_TERM_REASON
+    F_TS=$JS_TERM_TS
+    F_RUN=$JS_RUN_ID
+    F_PUSH=$JS_PUSH_SHA
+    case "$F_TERM" in
+        terminal_clean | "")
+            # A recorded failure of this pull request in an older folder of this run means
+            # that this log is a later run of the person (the creator never starts a second
+            # review): it must pass the identification rule, and its own clean end is not enough.
+            prior_failure "$W7_LOG" "$n"
+            case $? in
+                0)
+                    W7_LOG=$W7_PRIOR
+                    F_TERM=$JS_TERM
+                    F_REASON=$JS_TERM_REASON
+                    F_TS=$JS_TERM_TS
+                    F_RUN=$JS_RUN_ID
+                    F_PUSH=$JS_PUSH_SHA
+                    w7_ident
+                    return
+                    ;;
+                2)
+                    w7_refuse E-SKC-STEP-FAILED unreadable_log none "$W7_PRIOR"
+                    return
+                    ;;
+            esac
+            ;;
+    esac
+    case "$F_TERM" in
+        terminal_clean) W7_KIND=ok_clean ;;
+        "") W7_KIND=unfinished ;;
+        *) w7_ident ;;
+    esac
+}
+
+# prior_failure <log> <number>: succeeds (W7_PRIOR is that log and the JS_ variables hold it)
+# when the newest older folder of this run that holds a log of the same pull request holds one
+# whose last terminal event is not terminal_clean; returns 2 when that log cannot be read.
+prior_failure() {
+    local d=${1%/*} base k f
+    W7_PRIOR=""
+    base=${d##*/}
+    case "$base" in
+        pr-submit-[0-9]*) k=${base#pr-submit-} ;;
+        *) return 1 ;;
+    esac
+    [[ "$k" =~ ^[0-9]+$ ]] || return 1
+    while [ "$k" -gt 1 ]; do
+        k=$((k - 1))
+        if [ "$k" = 1 ]; then d="$RUN_REL/pr-submit"; else d="$RUN_REL/pr-submit-$k"; fi
+        f="$d/monitor-run-$2.jsonl"
+        [ -f "$f" ] || continue
+        W7_PRIOR=$f
+        jl_load "$f" "" "" "" || return 2
+        case "$JS_TERM" in terminal_clean | "") return 1 ;; esac
+        return 0
+    done
+    return 1
+}
+
+# own_log <number>: the log of the pull request in the run's own newest folder that has one.
+own_log() {
+    local k=1 d best=""
+    while [ "$k" -le 200 ]; do
+        if [ "$k" = 1 ]; then d="$RUN_REL/pr-submit"; else d="$RUN_REL/pr-submit-$k"; fi
+        [ -f "$d/monitor-run-$1.jsonl" ] && best="$d/monitor-run-$1.jsonl"
+        k=$((k + 1))
+    done
+    printf '%s' "$best"
+}
+
+# wave 7: the one log of the newest folder and its last terminal event.
+wc_wave7() {
+    w7_scan
+    if [ "${#W7_LOGS[@]}" -gt 1 ]; then
+        WC_CODE=E-SKC-PR-LOOKUP
+        wc_fail ambiguous_log "" "${W7_LOGS[*]}"
+        return
+    fi
+    if [ "${#W7_LOGS[@]}" = 0 ]; then
+        wc_fail no_run_log "" "folder=${W7_FDIR:-none}"
+        return
+    fi
+    w7_with_log
+    case "$W7_KIND" in
+        ok_clean) WC_KIND=ok ;;
+        person_done) wc_warn W-SKC-PR-ATTACHED "person-run=$W7_PERSON" ;;
+        unfinished) wc_fail no_terminal_event "" "log=$W7_LOG" ;;
+        *)
+            WC_CODE=$W7_CODE
+            wc_fail "$W7_STATUS" "$W7_REASON" "$W7_DETAIL"
+            ;;
+    esac
+}
+
+v_pr_lookup() {
+    local nrows num state url head bse cross log f own detail
+    only_run_arg "$@"
+    init_top
+    parse_run_arg "$ONLY_RUN"
+    OUT_PREFIX=pr
+    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: wave 6 is not finished"
+    w7_ctx || usage_err "commit.md holds no branch or commit"
+    w7_scan
+    if [ "${#W7_LOGS[@]}" -gt 1 ]; then
+        refuse E-SKC-PR-LOOKUP ambiguous_log "${W7_LOGS[*]}"
+    fi
+    if [ "${#W7_LOGS[@]}" = 1 ]; then
+        w7_with_log
+        case "$W7_KIND" in
+            ok_clean)
+                lk_load
+                printf 'pr: done %s %s\n' "$W7_N" "$(lk_url "$W7_N")"
+                ;;
+            person_done)
+                lk_load
+                printf 'pr: done %s %s person-run=%s\n' "$W7_N" "$(lk_url "$W7_N")" "$W7_PERSON"
+                ;;
+            unfinished) printf 'pr: resume %s\n' "$W7_LOG" ;;
+            *)
+                detail=$W7_DETAIL
+                refuse "$W7_CODE" "$W7_STATUS" "reason=$W7_REASON${detail:+ $detail}"
+                ;;
+        esac
+        return 0
+    fi
+    # No log in the newest folder: the one read-only lookup decides.
+    lk_load
+    if [ "$LK_OK" != 1 ]; then
+        printf '%s\n' "$LK_ERR"
+        exit 1
+    fi
+    nrows=$(printf '%s\n' "$LK_ROWS" | grep -c . || true)
+    f=$(free_folder pr-submit)
+    if [ "$nrows" = 0 ]; then
+        printf 'pr: create %s\n' "$f"
+        return 0
+    fi
+    if [ "$nrows" -gt 1 ]; then
+        refuse E-SKC-PR-LOOKUP ambiguous "numbers=$(cut -f1 <<<"$LK_ROWS" | paste -sd, -)"
+    fi
+    IFS=$'\t' read -r num state url head bse cross <<<"$LK_ROWS"
+    if [ "$head" != "$W7_BRANCH" ] || [ "$bse" != "$W7_BASE" ] || [ "$cross" != false ] ||
+        [ "$(owner_repo_of_url "$url")" != "$(printf '%s' "$W7_REPO" | tr '[:upper:]' '[:lower:]')" ]; then
+        refuse E-SKC-PR-LOOKUP mismatch "pr=$num head=$head base=$bse cross_repository=$cross $url"
+    fi
+    if [ "$state" != OPEN ]; then
+        refuse E-SKC-PR-LOOKUP closed "$state pr=$num $url"
+    fi
+    own=$(own_log "$num")
+    log=""
+    for log in "$RUN_REL"/pr-submit*/monitor-run-"$num".jsonl .dev/pr-monitor/pr-"$num"-*/monitor-run-"$num".jsonl; do
+        [ -f "$log" ] && break
+        log=""
+    done
+    if [ -z "$log" ]; then
+        printf 'pr: attach %s %s\n' "$num" "$f"
+        return 0
+    fi
+    # A log of this pull request exists: the identification rule decides, never a new review.
+    if [ -z "$own" ]; then
+        # the log is only in pr-submit's default folders: it is the recorded failure of the rule
+        W7_LOG=$log
+        W7_N=$num
+        if ! jl_load "$log" "" "" ""; then
+            w7_refuse E-SKC-STEP-FAILED unreadable_log none "$log"
+        elif [ -z "$JS_TERM" ]; then
+            w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$log"
+        else
+            F_TERM=$JS_TERM F_REASON=$JS_TERM_REASON F_TS=$JS_TERM_TS F_RUN=$JS_RUN_ID F_PUSH=$JS_PUSH_SHA
+            w7_ident
+        fi
+    else
+        W7_LOGS=("$own")
+        w7_with_log
+        # the newest folder is empty, so a log with no terminal event here is never resumed
+        [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
+    fi
+    case "$W7_KIND" in
+        ok_clean) printf 'pr: done %s %s\n' "$num" "$url" ;;
+        person_done) printf 'pr: done %s %s person-run=%s\n' "$num" "$url" "$W7_PERSON" ;;
+        *)
+            detail=$W7_DETAIL
+            refuse "$W7_CODE" "$W7_STATUS" "reason=$W7_REASON${detail:+ $detail}"
+            ;;
+    esac
+}
+
+# owner_repo_of_url <pull request url>: the lower case owner/repo of the URL.
+owner_repo_of_url() {
+    local u=${1#*://}
+    u=${u#*/}
+    printf '%s' "$u" | awk -F/ '{print tolower($1 "/" $2)}'
+}
+
+# ---------------------------------------------------------------------------------------
+# next --run <run>: the first wave 1 to 7 whose wave-check result is neither ok nor warn,
+# and the folder it uses (a callee folder is the next free one; "-" when no call is made)
+# ---------------------------------------------------------------------------------------
+
+next_folder() {
+    case "$1" in
+        2) free_folder brainstorm ;;
+        3)
+            if [ "$WC_CODE" = E-SKC-NOT-A-PAIR ]; then printf '%s' -; else free_folder design; fi
+            ;;
+        4)
+            case "$WC_STATUS" in
+                package_unresolved | package_both_locations | package_missing | package_mismatch | no_plan | no_package_contract)
+                    # an unresolved saved package is never planned again
+                    printf '%s' -
+                    ;;
+                *) free_folder workflow ;;
+            esac
+            ;;
+        7)
+            case "$WC_STATUS" in
+                no_run_log) free_folder pr-submit ;;
+                no_terminal_event) printf '%s' "$W7_FDIR" ;;
+                *) printf '%s' - ;;
+            esac
+            ;;
+        *) printf '%s' - ;;
+    esac
+}
+
+v_next() {
+    local w
+    only_run_arg "$@"
+    init_top
+    parse_run_arg "$ONLY_RUN"
+    for w in 1 2 3 4 5 6 7; do
+        wc_run "$w"
+        case "$WC_KIND" in
+            ok | warn) continue ;;
+        esac
+        printf 'next: %s %s\n' "$w" "$(next_folder "$w")"
+        return 0
+    done
+    printf 'next: 8 -\n'
+}
+
 
 # ---------------------------------------------------------------------------------------
 # Dispatch
@@ -1859,8 +2707,11 @@ case "$VERB" in
     snapshot) v_snapshot "$@" ;;
     build-check) v_build_check "$@" ;;
     stage-plan) v_stage_plan "$@" ;;
-    next | record-commit | gate | push-check | record-push | pr-lookup)
-        usage_err "the verb is not available in this version of the script"
-        ;;
+    record-commit) v_record_commit "$@" ;;
+    gate) v_gate "$@" ;;
+    push-check) v_push_check "$@" ;;
+    record-push) v_record_push "$@" ;;
+    pr-lookup) v_pr_lookup "$@" ;;
+    next) v_next "$@" ;;
     *) usage_err "unknown verb" ;;
 esac

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log
index 92f892615..d319af399 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log
@@ -691,3 +691,211 @@ $ grep -n ^plan gate .dev/skill-creator/1d3ce7dccfd5/commit.md
 [exit 0]
 
 # done; scratch folder /tmp/skc-t7.R5ayKX
+
+
+################ RE-RUN AFTER THE FIX (review-1 findings F1.1 and F1.2): this section was appended after the fix; the sections above are the first run and are unchanged
+# Change: creator.sh pr_list_rows refuses a lookup row that is not six tab-separated fields with a numeric first field as read_failed (F1.2); v_pr_lookup applies the identification rule with a log found only in pr-submit default folders as the recorded failure (F1.1).
+# Harness: /tmp/impl/t7-rerun.sh (new cases R1 and R2, repository A built quietly through record-push) and the unchanged /tmp/impl/t7-smoke.sh run again in full (PYTHONDONTWRITEBYTECODE=1).
+# Full first-run harness re-run: 689 lines of output as before; after normalising temp-folder names, run keys and commit ids the only difference to the first run is one line, the case "an open pull request whose log is only in pr-submit default folder, log ends terminal_clean":
+#   before: pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is not in a folder of this run
+#   after:  pr: refused E-SKC-STEP-FAILED terminal_clean reason=none unmatched none_found
+# Every wave 7 fixture of sections E and F (wave-check ok / warn / refused, pr-lookup done / resume / create / attach) printed the same lines as in the first run.
+
+# re-run after the fix (F1.1 default-folder log, F1.2 lookup row parse); harness /tmp/impl/t7-rerun.sh
+
+################ R1. F1.1: one OPEN row, no log in the run's folders, a log only in .dev/pr-monitor/pr-7-<time>/
+--- default-folder log ends terminal_halted (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_max_rounds (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_timeout (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_timeout reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_timeout reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_augment_no_response (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_augment_no_response reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_augment_no_response reason=needs_human_decision unmatched none_found
+[exit 1]
+--- default-folder log ends terminal_failed (reason needs_human_decision)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_failed reason=needs_human_decision unmatched none_found
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_failed reason=needs_human_decision unmatched none_found
+[exit 1]
+--- terminal_halted with no recorded reason
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=none unmatched none_found
+[exit 1]
+--- that folder absent: the lost-create attach still works
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: attach 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- default-folder log with no terminal event
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 1]
+--- default-folder log that is not JSON lines
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED unreadable_log reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
+[exit 1]
+--- default-folder log ends terminal_clean (nothing else): the log is taken as the recorded result, no later person run
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_clean reason=none unmatched none_found
+[exit 1]
+--- failed default-folder log F and a later passing person-run log L in another default folder: done person-run
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl
+[exit 0]
+--- failed default-folder log F and a later log L that passes but ends terminal_failed with its own reason
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run terminal_failed reason=own_reason
+[exit 1]
+--- F failed, a later log L of another repository
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/pr-monitor/pr-7-20261222-b/monitor-run-7.jsonl:same_repository
+[exit 1]
+--- closed row with a default-folder log: closed comes first (unchanged)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP closed CLOSED pr=7 https://github.com/skc-t7.wKw14B/a-origin/pull/7
+[exit 1]
+--- a log in the run's own older folder (unchanged path): halted
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched none_found
+[exit 1]
+--- wave-check 7 on a run folder with a default-folder log only (reads the run's folders only, unchanged)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED no_run_log folder=none
+[exit 1]
+--- no pull request call other than the list call:
+
+$ sort -u /tmp/skc-t7.wKw14B/fake/gh-calls.log
+gh pr list --repo skc-t7.wKw14B/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+
+$ cat /tmp/skc-t7.wKw14B/fake/gh-writes.log
+[exit 0]
+
+################ R2. F1.2: lookup rows that do not parse
+--- a line that is not a row (garbage line)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- five fields
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- seven fields
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- six fields, the number is not digits
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- one good row and one bad row
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- the gh read itself fails (exit 1)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-PR-LOOKUP read_failed
+[exit 1]
+--- a good row and an empty answer still work
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: attach 7 .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: create .dev/skill-creator/e783af5b819a/pr-submit
+[exit 0]
+--- a bad row also stops with a log present: clean log of the run, then 'done' falls back to #7 (the read failed)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 #7
+[exit 0]
+--- a bad row, a failed log and a later passing log: the identification rule cannot check the head, so it does not pass
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl:same_head_branch
+[exit 1]
+--- the same with a good row: the person run passes (control)
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh wave-check --run .dev/skill-creator/e783af5b819a --wave 7
+wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+
+$ env HOME=/tmp/skc-t7.wKw14B/home bash /tmp/skc-t7.wKw14B/a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh pr-lookup --run .dev/skill-creator/e783af5b819a
+pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/skill-creator/e783af5b819a/pr-submit-2/monitor-run-7.jsonl
+[exit 0]
+--- every gh call of this run: only the list call; attempted writes:
+
+$ sort -u /tmp/skc-t7.wKw14B/fake/gh-calls.log
+gh pr list --repo skc-t7.wKw14B/a-origin --head feature/sample --base integration --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq .[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv
+[exit 0]
+
+$ cat /tmp/skc-t7.wKw14B/fake/gh-writes.log
+[exit 0]
+# done; scratch folder /tmp/skc-t7.wKw14B
+
+# checks after the fix
+$ bash -n src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+[exit 0]
+$ uv run pytest tests/identity/test_no_typed_names.py -q
+35 passed, 1 warning
+$ uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classified" -q
+1 failed, 2 passed: test_every_write_verb_hit_is_classified fails only on the one classified gh pr list line (src ... creator.sh:2306), as before the fix; Task 10 adds its classification row
+$ grep -nwE "master|main|integration|staging" creator.sh
+lines 37, 153 and 2020 only (roles.staging comment and read_role staging); no typed branch name
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index 01ba54390..a81d2c2fc 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -2304,6 +2304,8 @@ w7_ctx() {
 pr_list_rows() {
     local repo=$W7_REPO branch=$W7_BRANCH base=$W7_BASE out
     out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq '.[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv' </dev/null 2>/dev/null) || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
+    # a row that is not six tab separated fields with a numeric number is a read that did not parse
+    printf '%s\n' "$out" | awk -F'\t' 'NF && (NF != 6 || $1 !~ /^[0-9]+$/) { bad = 1 } END { exit bad }' || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
     printf '%s\n' "$out"
 }
 
@@ -2600,14 +2602,25 @@ v_pr_lookup() {
         printf 'pr: attach %s %s\n' "$num" "$f"
         return 0
     fi
+    # A log of this pull request exists: the identification rule decides, never a new review.
     if [ -z "$own" ]; then
-        refuse E-SKC-PR-LOOKUP log_unattributed "pr=$num log=$log is not in a folder of this run"
+        # the log is only in pr-submit's default folders: it is the recorded failure of the rule
+        W7_LOG=$log
+        W7_N=$num
+        if ! jl_load "$log" "" "" ""; then
+            w7_refuse E-SKC-STEP-FAILED unreadable_log none "$log"
+        elif [ -z "$JS_TERM" ]; then
+            w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$log"
+        else
+            F_TERM=$JS_TERM F_REASON=$JS_TERM_REASON F_TS=$JS_TERM_TS F_RUN=$JS_RUN_ID F_PUSH=$JS_PUSH_SHA
+            w7_ident
+        fi
+    else
+        W7_LOGS=("$own")
+        w7_with_log
+        # the newest folder is empty, so a log with no terminal event here is never resumed
+        [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
     fi
-    # A log of this pull request exists: the identification rule decides, never a new review.
-    W7_LOGS=("$own")
-    w7_with_log
-    # the newest folder is empty, so a log with no terminal event here is never resumed
-    [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
     case "$W7_KIND" in
         ok_clean) printf 'pr: done %s %s\n' "$num" "$url" ;;
         person_done) printf 'pr: done %s %s person-run=%s\n' "$num" "$url" "$W7_PERSON" ;;

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC2 at=src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2604 anchor="exactly as section 2.6 \"Wave 7 procedure\" describes" chk=y,n,n,n family=wave7-identification fix=When the one OPEN row has a log only in the default folders, run the identification rule with that log as the recorded failure, so a halted log prints pr: refused E-SKC-STEP-FAILED terminal_halted reason=<reason> unmatched; do not refuse with an invented reason first=start origin=new: With no log in the run's folders and one in .dev/pr-monitor/pr-7-*/ ending terminal_halted, the script prints pr: refused E-SKC-PR-LOOKUP log_unattributed; the design (source.md:491, test row source.md:872) expects E-SKC-STEP-FAILED terminal_halted reason=<reason> unmatched. log_unattributed is not in the design.
F1.2 sev=blocking trigger=B1 ac=T7.AC2 at=src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2585 anchor="exactly as section 2.6 \"Wave 7 procedure\" describes" chk=y,n,n,n family=lookup-parse fix=Check the lookup rows where they are loaded: a row without six tab-separated fields, or whose number is not digits, refuses E-SKC-PR-LOOKUP read_failed so lk_match and lk_url get the same rows first=start origin=new: A fake gh printing "garbage line" gives pr: refused E-SKC-PR-LOOKUP mismatch ...; a five-field row gives mismatch with an empty fork flag; the design (source.md:491, test row source.md:871) requires read_failed for both.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2373:# w7_ident: the identification rule. F_ holds the recorded failure of log W7_LOG (number
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2377:w7_ident() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2384:    for c in "$RUN_REL"/pr-submit*/monitor-run-"$n".jsonl .dev/pr-monitor/pr-"$n"-*/monitor-run-"$n".jsonl;
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2427:            "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2433:# w7_with_log: the newest folder holds exactly one log (W7_LOGS[0]). Sets W7_KIND to ok_clean,
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2435:w7_with_log() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2455:            prior_failure "$W7_LOG" "$n"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2464:                    w7_ident
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2477:        *) w7_ident ;;
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2481:# prior_failure <log> <number>: succeeds (W7_PRIOR is that log and the JS_ variables hold it)
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2484:prior_failure() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2506:# own_log <number>: the log of the pull request in the run's own newest folder that has one.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2507:own_log() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2529:    w7_with_log
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2554:        w7_with_log
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2595:    own=$(own_log "$num")
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2597:    for log in "$RUN_REL"/pr-submit*/monitor-run-"$num".jsonl .dev/pr-monitor/pr-"$num"-*/monitor-run-"$num
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2613:            w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$log"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2616:            w7_ident
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2620:        w7_with_log
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2622:        [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:404:wave-check: warn 7 W-SKC-PR-ATTACHED person-run=.dev/pr-monitor/pr-7-20261222/monitor-run-7.jsonl
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:408:pr: done 7 https://github.com/skc-t7.R5ayKX/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222/
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:487:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision ambiguous_person_
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:492:wave-check: refused 7 E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision person_run_unfini
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:578:pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-7.jsonl is n
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:587:pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/skill-creator/e783af5b819a/pr-su
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:700:#   before: pr: refused E-SKC-PR-LOOKUP log_unattributed pr=7 log=.dev/pr-monitor/pr-7-x/monitor-run-
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:706:################ R1. F1.1: one OPEN row, no log in the run's folders, a log only in .dev/pr-monitor/p
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:765:pr: refused E-SKC-STEP-FAILED person_run_unfinished reason=none .dev/pr-monitor/pr-7-20261222/monitor
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:770:pr: refused E-SKC-STEP-FAILED unreadable_log reason=none .dev/pr-monitor/pr-7-20261222/monitor-run-7.
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:780:pr: done 7 https://github.com/skc-t7.wKw14B/a-origin/pull/7 person-run=.dev/pr-monitor/pr-7-20261222-
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:790:pr: refused E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched .dev/pr-monitor/p
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2114:LK_ROWS=""
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2301:# pr_list_rows: the one read-only pull request lookup, one tab separated row per pull request.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2304:pr_list_rows() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2306:    out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,st
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2308:    printf '%s\n' "$out" | awk -F'\t' 'NF && (NF != 6 || $1 !~ /^[0-9]+$/) { bad = 1 } END { exit bad }' ||
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2312:# lk_load: make the lookup once; LK_OK is 1 when it was read.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2313:lk_load() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2316:    if LK_ROWS=$(pr_list_rows); then
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2318:        LK_ROWS=$(printf '%s\n' "$LK_ROWS" | sed '/^$/d')
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2321:        LK_ERR=$LK_ROWS
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2322:        LK_ROWS=""
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2326:# lk_match <number>: success when the lookup found exactly one row, number <number>, with this
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2328:lk_match() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2329:    lk_load
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2339:    ' <<<"$LK_ROWS"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2342:# lk_url <number>: the URL the lookup gives for the pull request, else "#<number>".
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2343:lk_url() {
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2346:        lk_load
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2347:        [ "$LK_OK" != 1 ] || u=$(awk -F'\t' -v n="$1" '$1 == n {print $3; exit}' <<<"$LK_ROWS")
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2399:        { [ "$JS_HEAD_N" -gt 0 ] && [ "$JS_HEAD_BAD" = 0 ] && lk_match "$n"; } || fails+="${fails:+,}same_h
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2557:                lk_load
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2558:                printf 'pr: done %s %s\n' "$W7_N" "$(lk_url "$W7_N")"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2561:                lk_load
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2562:                printf 'pr: done %s %s person-run=%s\n' "$W7_N" "$(lk_url "$W7_N")" "$W7_PERSON"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2573:    lk_load
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2578:    nrows=$(printf '%s\n' "$LK_ROWS" | grep -c . || true)
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2585:        refuse E-SKC-PR-LOOKUP ambiguous "numbers=$(cut -f1 <<<"$LK_ROWS" | paste -sd, -)"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:2587:    IFS=$'\t' read -r num state url head bse cross <<<"$LK_ROWS"
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:573:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:697:# Change: creator.sh pr_list_rows refuses a lookup row that is not six tab-separated fields with a nu
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:820:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:825:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:830:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:835:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:839:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:844:pr: refused E-SKC-PR-LOOKUP read_failed
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t7-smoke.log:849:pr: refused E-SKC-PR-LOOKUP read_failed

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
