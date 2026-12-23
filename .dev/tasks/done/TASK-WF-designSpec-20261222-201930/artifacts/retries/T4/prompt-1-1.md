56aeabd9981744556ad1a80d440d483013843ff5
Review one task for spec compliance.

Task brief: ## Task 4: Create `scripts/creator.sh` with the shared helpers and the wave 0 and name verbs

Depends on: Task 3

Serves: REQ-09, REQ-10, REQ-21, REQ-22, REQ-26, REQ-38, REQ-39 (design step 4, first part).

Create `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh` (mode 755) per sections 2.8, 2.2 (the wave 0 bullet and the partial-staging guard bullet) and 4 (run-folder key). Write the header (purpose, the fifteen verbs, the exit-code table 0, 1, 2), `set -u -o pipefail`, `LC_ALL=C`, the `refuse` helper (one stdout line `<verb>: refused <code> <reason>`), a `read_role` function modeled on the one in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`, and these verbs: `preflight` (checkout markers `src/superclaude/skills/`, `src/superclaude/commands/`, the `lint-architecture:` line of the Makefile and a readable roles file with the three roles and a readable shared protected-branch list (F1, as the Constraints locate it), else `E-SKC-NOT-IRONCLAUDE`; a named branch that no role names and that the list does not report protected, else `E-SKC-BRANCH`; each `--from` file readable, regular, at most 2,000 lines and 1,048,576 bytes, else `E-SKC-FROM-MISSING`; the six templates found in the checkout copy then the installed copy, else `E-SKC-TEMPLATE-MISSING`; the stale-install warning), `open-run` (the key from the normalised description, capture flag and sorted `--from` paths with `sha256sum | cut -c1-12`; symlink and writability checks; the fresh-start rules with the base `origin/<development role>`: clean tree, no commits outside the base, partial-stage check first; a matching rerun uses saved records and appends its time; collision stops `E-SKC-RUN-FOLDER`; branch change stops `E-SKC-BRANCH`), `baseline` (written once), `stage-guard --at start|plan|build|commit` (the intersection of `git diff --name-only -z` and `git diff --cached --name-only -z`, with the run's own recorded package transitions told apart, never an exempt location; never writes the index) and `name-check` (pattern, retired names from `src/superclaude/cli/install_retired_data.py`, no `issue` prefix, taken in the working tree, index or HEAD). Add the one `gh pr list` line of section 2.8 later in Task 7, not here. The script writes only inside the run folder and never stages, commits, pushes, restores, resets or deletes.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The file exists, is executable, `bash -n` passes, and the header names all fifteen verbs of the table in section 2.8 and the exit codes 0, 1 and 2.
- No protected branch name is used in the script as a branch value (F2): a search of it for each name that `PROTECTED_BRANCHES` lists finds no hit that is quoted or in backticks as a branch to use, in a comparison or `case` pattern, or after `origin/`, `refs/heads/`, `--base` or `--base-branch`, and each remaining hit is a role key (the key argument of `read_role`, the `roles.<role>` key path) or a comment about role keys; the names beyond the three roles are read only from the shared protected-branch list (F1); and `uv run pytest tests/identity/test_no_typed_names.py -q` passes unchanged.
- In a throwaway repository created under a temporary folder with a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1: the helper folder of the git protocol skill in the project `.claude/skills/` folder of that repository, with the home folder of the run set to an empty temporary folder so that copy is the one found), `preflight` prints `preflight: ok` on a feature branch and a refusal line with `E-SKC-BRANCH` on a branch named by each of the three roles, on a branch that the shared list names (F1, including the one the case of `./source.md` line 835 uses, the refusal coming from the copied list), and on a detached HEAD; `open-run` prints `open-run: <run> first` and then `open-run: <run> rerun` for the same description with other spacing and capitals, and `E-SKC-RUN-FOLDER` for a saved `preflight.md` holding another command line; the commands and outputs are written to `./artifacts/t4-smoke.log`.
- The script contains no `gh` line, no `{{` text and none of the five classified write-verb lines; its only `git` writes are none (it never runs `git add`, `commit`, `push`, `reset`, `restore`, `stash`, `rm` or `clean`).

AC ids: T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5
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
Start sha: 56aeabd9981744556ad1a80d440d483013843ff5
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t4-smoke.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t4-smoke.log
new file mode 100644
index 000000000..a12db0ca5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t4-smoke.log
@@ -0,0 +1,215 @@
+# Task 4 smoke log: creator.sh in a throwaway repository (local bare origin, roles file copy, protected-list helper copy under the repository's .claude/skills/sc-git-protocol/scripts/, HOME set to an empty folder)
+# Harness: /tmp/impl/t4-smoke.sh (run as: bash /tmp/impl/t4-smoke.sh). Output follows.
+
+=== preflight on a feature branch
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: ok
+[exit 0]
+=== preflight on the three role branches, a list-only branch and a detached HEAD
+
+# on branch integration
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: refused E-SKC-BRANCH role_branch integration is named by a role of the roles file: use a feature branch
+[exit 1]
+
+# on branch staging
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: refused E-SKC-BRANCH role_branch staging is named by a role of the roles file: use a feature branch
+[exit 1]
+
+# on branch master
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: refused E-SKC-BRANCH role_branch master is named by a role of the roles file: use a feature branch
+[exit 1]
+
+# on branch main
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: refused E-SKC-BRANCH protected_branch main is protected (protected-name): use a feature branch
+[exit 1]
+
+# detached HEAD
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight
+preflight: refused E-SKC-BRANCH detached_head HEAD is not on a branch
+[exit 1]
+=== preflight, other refusals
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight --from nosuchfile.md
+preflight: refused E-SKC-FROM-MISSING not_a_readable_file nosuchfile.md
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight --from big-lines.txt
+preflight: refused E-SKC-FROM-MISSING too_many_lines big-lines.txt lines=2001
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh preflight --from src
+preflight: refused E-SKC-FROM-MISSING not_a_readable_file src
+[exit 1]
+=== preflight writes nothing
+
+$ ls .dev
+ls: cannot access '.dev': No such file or directory
+[exit 2]
+=== open-run first, then rerun with other spacing and capitals
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<Make\ a\ Skill\ \ \ for\ X
+open-run: .dev/skill-creator/f7158fba42bf first
+[exit 0]
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<\ \ make\ a\ skill\ for\ x\ \ 
+open-run: .dev/skill-creator/f7158fba42bf rerun
+[exit 0]
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<make\ a\ skill\ for\ y
+open-run: .dev/skill-creator/a4a46def96de first
+[exit 0]
+=== --from: --capture yes --from a and --capture no --from a (a path spelled two ways) give one run
+
+$ env HOME=<empty> bash creator.sh open-run --capture yes --from /tmp/skc-smoke.6ylkhp/notes.md <<<from\ run
+open-run: .dev/skill-creator/51267789037e first
+[exit 0]
+
+$ env HOME=<empty> bash creator.sh open-run --capture no --from /tmp/skc-smoke.6ylkhp/../skc-smoke.6ylkhp/notes.md <<<from\ run
+open-run: .dev/skill-creator/51267789037e rerun
+[exit 0]
+1
+=== a saved preflight.md that holds another command line under the same key
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<make\ a\ skill\ for\ x
+open-run: refused E-SKC-RUN-FOLDER key_collision .dev/skill-creator/f7158fba42bf/preflight.md holds another command line
+[exit 1]
+
+$ cat .dev/skill-creator/f7158fba42bf/preflight.md
+Skill creator preflight
+key: f7158fba42bf
+description: other words
+capture: no
+from: none
+branch: feature/sample
+started: 2026-12-22T20:46:24Z
+reruns:
+- 2026-12-22T20:46:24Z
+[exit 0]
+=== baseline written once, then kept
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh baseline --run .dev/skill-creator/f7158fba42bf
+baseline: written 0
+[exit 0]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh baseline --run .dev/skill-creator/f7158fba42bf/
+baseline: kept
+[exit 0]
+
+$ cat .dev/skill-creator/f7158fba42bf/baseline.txt
+Skill creator baseline
+head: d651befb70f52f34f38eb297577b81ef230a82d5
+branch: feature/sample
+written: 2026-12-22T20:46:25Z
+paths:
+- none
+[exit 0]
+=== stage-guard
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-guard --run .dev/skill-creator/f7158fba42bf --at start
+stage-guard: ok
+[exit 0]
+=== name-check
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh name-check --run .dev/skill-creator/f7158fba42bf --name good-name
+name-check: ok good-name
+[exit 0]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh name-check --run .dev/skill-creator/f7158fba42bf --name Bad_Name
+name-check: refused E-SKC-NAME-TAKEN malformed Bad_Name
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh name-check --run .dev/skill-creator/f7158fba42bf --name issue-thing
+name-check: refused E-SKC-NAME-TAKEN issue_prefix issue-thing
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh name-check --run .dev/skill-creator/f7158fba42bf --name roadmap
+name-check: refused E-SKC-NAME-TAKEN retired roadmap
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh name-check --run .dev/skill-creator/f7158fba42bf --name taken
+name-check: refused E-SKC-NAME-TAKEN taken src/superclaude/skills/sc-taken-protocol is in the working tree
+[exit 1]
+=== a symlinked .dev/skill-creator
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<another\ one
+open-run: refused E-SKC-RUN-FOLDER symlink .dev/skill-creator
+[exit 1]
+=== a rerun on another branch, a dirty fresh start, a partly staged package
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<make\ a\ skill\ for\ x
+open-run: refused E-SKC-BRANCH branch_changed the run started on feature/sample, this is feature/other
+[exit 1]
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<a\ fresh\ run
+open-run: refused E-SKC-BRANCH dirty_checkout entries=1 first=stray.txt
+[exit 1]
+
+$ env HOME=<empty> bash creator.sh open-run --capture no <<<a\ partial\ fresh\ run
+open-run: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/pkg/a.md (before the run)
+[exit 1]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-guard --run .dev/skill-creator/f7158fba42bf --at start
+stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/pkg/a.md (during the run)
+[exit 1]
+MM .dev/tasks/to-do/pkg/a.md
+=== the run's own package move is told apart from a person's partial stage
+AD .dev/tasks/to-do/pkgrun/a.md
+?? .dev/tasks/done/
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-guard --run .dev/skill-creator/f7158fba42bf --at build
+stage-guard: ok
+[exit 0]
+
+$ env HOME=/tmp/skc-smoke.6ylkhp/home bash /tmp/skc-smoke.6ylkhp/work/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh stage-guard --run .dev/skill-creator/f7158fba42bf --at build
+stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/pkg/a.md (during the run)
+[exit 1]
+=== done
+/tmp/skc-smoke.6ylkhp
+
+# Static checks on the script in this checkout
+$ ls -l src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+-rwxr-xr-x 1 coder coder 27541 Dec 22 20:45 src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+$ bash -n src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+[exit 0]
+$ grep -nwE 'master|main|integration|staging' src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh   (every hit must be a role key or a comment about role keys)
+37:#           roles.staging, roles.release) and from the shared protected-branch list of the
+149:    read_role staging STG
+$ grep -nE '\{\{|\bgh\b' src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh   (no hit expected)
+[exit 1 ; 1 = no hit]
+$ uv run pytest tests/identity/test_no_typed_names.py -q
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 35 passed, 1 warning in 1.46s =========================
+$ uv run pytest tests/skills/test_worker_contract.py -k 'write_verb or classified' -q
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================ 3 passed, 1637 deselected, 1 warning in 0.83s =================
+# header names all fifteen verbs and the exit codes:
+preflight: 1
+open-run: 1
+baseline: 1
+stage-guard: 1
+name-check: 1
+next: 1
+wave-check: 1
+snapshot: 1
+build-check: 1
+stage-plan: 1
+record-commit: 1
+gate: 1
+push-check: 1
+record-push: 1
+pr-lookup: 1
+# Exit    : 0 the verb did its job (its line says what);
+#           1 refused (the line names the E-SKC- code; the session stops with that code);
+#           2 a usage or tool error (bad arguments, a missing tool, an unreadable run file;
+#             stderr says which; the session stops E-SKC-STEP-FAILED naming the verb).
+# Contract: no prompt; the only stdin read is the description of open-run; the branch names
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
new file mode 100755
index 000000000..921ccd7bb
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -0,0 +1,681 @@
+#!/usr/bin/env bash
+#
+# creator.sh: the mechanical decisions of /sc:skill-creator. The session runs one verb,
+# reads its one stdout line and acts on it; no verb asks anything and no verb needs a model.
+#
+# Purpose : Decide, from files and from git reads, whether a run may start, which run
+#           folder it uses, what the person had before the run, whether the index holds a
+#           path that is staged only in part, and whether a proposed name is free. Later
+#           verbs read the proof of each wave, record the build, plan the commit and
+#           check the push and the pull request. The four writes to git are NOT here: the
+#           session runs them as plain commands, with every value written out.
+# Usage   : creator.sh preflight [--from <p>]...
+#           creator.sh open-run --capture yes|no [--from <p>]...   (description on stdin)
+#           creator.sh baseline --run <run>
+#           creator.sh stage-guard --run <run> --at start|plan|build|commit
+#           creator.sh name-check --run <run> --name <x>
+#           creator.sh next --run <run>
+#           creator.sh wave-check --run <run> --wave <n>
+#           creator.sh snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build
+#           creator.sh build-check --run <run>
+#           creator.sh stage-plan --run <run> --plan-id <id> --key <key>
+#           creator.sh record-commit --run <run> --key <key> [--adopt]
+#           creator.sh gate --run <run>
+#           creator.sh push-check --run <run>
+#           creator.sh record-push --run <run>
+#           creator.sh pr-lookup --run <run>
+#           <run> is .dev/skill-creator/<key> (a trailing slash is accepted).
+# Output  : exactly one stdout line per verb, "<verb>: ok ...", "<verb>: written ..." and so
+#           on for the success forms, or "<verb>: refused <code> <reason> [<details>]" where
+#           <code> is a row of the error table of SKILL.md. Details go to stderr.
+# Exit    : 0 the verb did its job (its line says what);
+#           1 refused (the line names the E-SKC- code; the session stops with that code);
+#           2 a usage or tool error (bad arguments, a missing tool, an unreadable run file;
+#             stderr says which; the session stops E-SKC-STEP-FAILED naming the verb).
+# Contract: no prompt; the only stdin read is the description of open-run; the branch names
+#           come from the roles file .github/branch-roles.conf (roles.development,
+#           roles.staging, roles.release) and from the shared protected-branch list of the
+#           git protocol helper; no branch name is typed here.
+# Writes  : only inside the run folder (preflight.md, baseline.txt and the later records).
+#           It never stages, commits, pushes, restores, resets, stashes or deletes, and it
+#           runs no write against GitHub.
+
+set -u -o pipefail
+
+export LC_ALL=C
+# Reads must not refresh the index, and a path is never a pathspec pattern.
+export GIT_OPTIONAL_LOCKS=0 GIT_LITERAL_PATHSPECS=1
+
+SKILL_NAME=sc-skill-creator-protocol
+VERB=""
+TOP=""
+DEV=""
+STG=""
+REL=""
+BRANCH=""
+PROT_VALUE=""
+PROT_REASON=""
+RUN_REL=""
+GUARD_BAD=()
+
+# The six templates, relative to the skill folder; each is found in the checkout copy first,
+# then in the installed copy, then in the project copy.
+TEMPLATES=(
+    templates/scaffold/command.md
+    templates/scaffold/skill-body.md
+    templates/scaffold/ref.md
+    templates/scaffold/test_skill.py
+    templates/run/intake.md
+    templates/run/design-input.md
+)
+
+# shortcut: a path that holds a newline or a tab is not supported (the verbs read git's
+# path lists line by line); upgrade when such a path appears in a run.
+
+# ---------------------------------------------------------------------------------------
+# Shared helpers
+# ---------------------------------------------------------------------------------------
+
+# refuse <code> <reason> [details...]: the one refusal line on stdout, then exit 1.
+refuse() {
+    local code=$1 line
+    shift
+    line="$VERB: refused $code $*"
+    printf '%s\n' "${line% }"
+    exit 1
+}
+
+# usage_err <message>: a usage or tool error on stderr, then exit 2.
+usage_err() {
+    printf 'creator.sh %s: %s\n' "$VERB" "$*" >&2
+    exit 2
+}
+
+utc_now() { date -u +%Y-%m-%dT%H:%M:%SZ; }
+
+need_tools() {
+    local t
+    for t in git sha256sum realpath; do
+        command -v "$t" >/dev/null 2>&1 || usage_err "$t is not installed"
+    done
+}
+
+# init_top: find the git top level and work from it.
+init_top() {
+    TOP=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) ||
+        refuse E-SKC-NOT-IRONCLAUDE not_a_checkout "this is not a git checkout"
+    cd "$TOP" || usage_err "cannot enter $TOP"
+}
+
+# read_role <role> <variable>: the plain branch name of roles.<role>, else a stop.
+read_role() {
+    local v
+    v=$(git config -f "$TOP/.github/branch-roles.conf" --get "roles.$1" </dev/null 2>/dev/null) || v=""
+    [[ "$v" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$v" != -* ]] && [[ "$v" != *..* ]] ||
+        refuse E-SKC-NOT-IRONCLAUDE roles_file "roles.$1 is missing or is not a plain branch name in .github/branch-roles.conf"
+    printf -v "$2" '%s' "$v"
+}
+
+# read_protected: ask the shared protected-branch list (the preflight verb of the git
+# protocol helper) whether the current branch is protected. Sets PROT_VALUE (true|false)
+# and PROT_REASON. A list that cannot be read is a stop.
+read_protected() {
+    local vcs="" c out parsed
+    for c in "${HOME:-/nonexistent}/.claude/skills/sc-git-protocol/scripts/vcs.py" "$TOP/.claude/skills/sc-git-protocol/scripts/vcs.py"; do
+        if [ -f "$c" ]; then
+            vcs=$c
+            break
+        fi
+    done
+    [ -n "$vcs" ] || refuse E-SKC-NOT-IRONCLAUDE protected_list "the git protocol helper vcs.py is in neither skill folder"
+    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
+    out=$(uv run --no-project python "$vcs" preflight --cwd "$TOP" </dev/null 2>/dev/null) ||
+        refuse E-SKC-NOT-IRONCLAUDE protected_list "the helper did not answer"
+    parsed=$(printf '%s\n' "$out" |
+        sed -n 's/.*"protected": {"reason": "\([^"]*\)", "value": \(true\|false\)}.*/\2 \1/p')
+    [ -n "$parsed" ] || refuse E-SKC-NOT-IRONCLAUDE protected_list "the helper answer holds no protected object"
+    PROT_VALUE=${parsed%% *}
+    PROT_REASON=${parsed#* }
+}
+
+# check_checkout: the checkout markers, the roles, the protected list and the branch rule.
+# Sets DEV, STG, REL, BRANCH.
+check_checkout() {
+    [ -d "$TOP/src/superclaude/skills" ] || refuse E-SKC-NOT-IRONCLAUDE no_skills_folder
+    [ -d "$TOP/src/superclaude/commands" ] || refuse E-SKC-NOT-IRONCLAUDE no_commands_folder
+    grep -q '^lint-architecture:' "$TOP/Makefile" 2>/dev/null ||
+        refuse E-SKC-NOT-IRONCLAUDE no_lint_architecture_line
+    read_role development DEV
+    read_role staging STG
+    read_role release REL
+    read_protected
+    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
+    [ -n "$BRANCH" ] || refuse E-SKC-BRANCH detached_head "HEAD is not on a branch"
+    if [ "$BRANCH" = "$DEV" ] || [ "$BRANCH" = "$STG" ] || [ "$BRANCH" = "$REL" ]; then
+        refuse E-SKC-BRANCH role_branch "$BRANCH is named by a role of the roles file: use a feature branch"
+    fi
+    if [ "$PROT_VALUE" = true ]; then
+        refuse E-SKC-BRANCH protected_branch "$BRANCH is protected ($PROT_REASON): use a feature branch"
+    fi
+}
+
+# parse_run_arg <value>: set RUN_REL (relative to the top level, no trailing slash).
+parse_run_arg() {
+    local v=$1 rel
+    [ -n "$v" ] || usage_err "--run needs a folder"
+    rel=$(realpath -m --relative-base="$TOP" -- "$v") || usage_err "cannot resolve --run $v"
+    case "$rel" in
+        .dev/skill-creator/*) ;;
+        *) usage_err "--run $v is not a folder under .dev/skill-creator/" ;;
+    esac
+    RUN_REL=${rel%/}
+    [ -d "$TOP/$RUN_REL" ] || usage_err "the run folder $RUN_REL does not exist"
+    [ ! -L "$TOP/$RUN_REL" ] || usage_err "the run folder $RUN_REL is a symlink"
+}
+
+# status_entries: one "XY<TAB>path" line per entry of git status (staged, unstaged and
+# untracked alike; both sides of a rename), never a path under .dev/skill-creator/.
+status_entries() {
+    local out line xy p pending=""
+    out=$(git status --porcelain=v1 -z --untracked-files=all </dev/null | tr '\0' '\n') ||
+        usage_err "git status failed"
+    while IFS= read -r line; do
+        [ -n "$line" ] || continue
+        if [ -n "$pending" ]; then
+            # the source side of a rename or copy: the line after its target
+            xy=$pending
+            p=$line
+            pending=""
+        else
+            xy=${line:0:2}
+            p=${line:3}
+            case "$xy" in *R* | *C*) pending=$xy ;; esac
+        fi
+        [[ "$p" == .dev/skill-creator/* ]] || printf '%s\t%s\n' "$xy" "$p"
+    done <<<"$out"
+}
+
+# index_blob <path>: the stage 0 blob id of the path in the index, or "-".
+index_blob() {
+    local b
+    b=$(git ls-files -s -- "$1" </dev/null 2>/dev/null | awk -F'[ \t]' '$3 == 0 {print $2; exit}')
+    printf '%s' "${b:--}"
+}
+
+# work_blob <path>: the blob id git hash-object gives the working-tree file, or "deleted".
+work_blob() {
+    local p=$1
+    if [ -L "$p" ]; then
+        printf '%s' "$(readlink -- "$p")" | git hash-object --stdin
+    elif [ -d "$p" ]; then
+        git -C "$p" rev-parse -q --verify HEAD 2>/dev/null || printf 'dir'
+    elif [ -e "$p" ]; then
+        git hash-object -- "$p"
+    else
+        printf 'deleted'
+    fi
+}
+
+# manifest_text <title> [extra header line]...: the text of baseline.txt and of the build
+# records: a title, head, branch, written, the extra lines, then one paths: line per entry.
+manifest_text() {
+    local title=$1 head xy p n=0 rows="" entries
+    shift
+    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
+    entries=$(status_entries) || exit 2
+    while IFS=$'\t' read -r xy p; do
+        [ -n "$p" ] || continue
+        rows+=$(printf '%s\t%s\t%s\t%s' "$xy" "$(index_blob "$p")" "$(work_blob "$p")" "$p")$'\n'
+        n=$((n + 1))
+    done <<<"$entries"
+    printf '%s\nhead: %s\nbranch: %s\nwritten: %s\n' "$title" "$head" "$BRANCH" "$(utc_now)"
+    for p in "$@"; do printf '%s\n' "$p"; done
+    printf 'paths:\n'
+    if [ "$n" = 0 ]; then printf -- '- none\n'; else printf '%s' "$rows"; fi
+    MANIFEST_COUNT=$n
+}
+
+# newest_folder <step>: the newest of <run>/<step>/, <run>/<step>-2/, ... (the bare name is
+# k = 1); prints nothing when none exists.
+newest_folder() {
+    local step=$1 k=1 best="" d
+    while :; do
+        if [ "$k" = 1 ]; then d="$RUN_REL/$step"; else d="$RUN_REL/$step-$k"; fi
+        if [ -d "$d" ]; then best=$d; elif [ "$k" -gt 1 ]; then break; fi
+        k=$((k + 1))
+        [ "$k" -gt 200 ] && break
+    done
+    printf '%s' "$best"
+}
+
+# saved_package_id: the package id of the newest workflow call, from its saved report_path
+# (a value that ends in <id>/<id>.md); prints nothing when there is none.
+saved_package_id() {
+    local f rp dir id
+    f=$(newest_folder workflow)
+    [ -n "$f" ] && [ -f "$f/return-contract.yaml" ] || return 0
+    rp=$(sed -n 's/^[[:space:]]*report_path:[[:space:]]*//p' "$f/return-contract.yaml" | head -n 1)
+    rp=${rp%\"}
+    rp=${rp#\"}
+    rp=${rp%\'}
+    rp=${rp#\'}
+    dir=$(dirname -- "$rp")
+    id=$(basename -- "$dir")
+    [ "$(basename -- "$rp")" = "$id.md" ] && printf '%s' "$id"
+    return 0
+}
+
+# latest_record: the newest build record of the run that exists (after-build, then the end
+# or start record of the highest attempt, then before-build); prints nothing when none.
+latest_record() {
+    local f n best=0 pick=""
+    if [ -f "$RUN_REL/after-build.txt" ]; then
+        printf '%s' "$RUN_REL/after-build.txt"
+        return 0
+    fi
+    for f in "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt; do
+        [ -f "$f" ] || continue
+        n=${f##*/build-}
+        n=${n%%-*}
+        [[ "$n" =~ ^[0-9]+$ ]] || continue
+        if [ "$n" -gt "$best" ]; then
+            best=$n
+        fi
+    done
+    if [ "$best" -gt 0 ]; then
+        pick="$RUN_REL/build-$best-end.txt"
+        [ -f "$pick" ] || pick="$RUN_REL/build-$best-start.txt"
+        printf '%s' "$pick"
+    elif [ -f "$RUN_REL/before-build.txt" ]; then
+        printf '%s' "$RUN_REL/before-build.txt"
+    fi
+    return 0
+}
+
+# own_transition <path>: success when the path is the run's own recorded package change
+# (never a whole package by location): the saved package id names the folder the path is
+# in, and either the path is an archive move (added to the index, gone from the tree, its
+# twin present under the done folder) or the latest build record holds the same index and
+# working-tree blob ids as now.
+own_transition() {
+    local p=$1 id rest twin rec row
+    [ -n "$RUN_REL" ] || return 1
+    id=$(saved_package_id)
+    [ -n "$id" ] || return 1
+    case "$p" in
+        .dev/tasks/to-do/"$id"/*) rest=${p#.dev/tasks/to-do/"$id"/} ;;
+        .dev/tasks/done/"$id"/*) rest=${p#.dev/tasks/done/"$id"/} ;;
+        *) return 1 ;;
+    esac
+    twin=".dev/tasks/done/$id/$rest"
+    if ! git cat-file -e "HEAD:$p" </dev/null 2>/dev/null &&
+        git ls-files --error-unmatch -- "$p" </dev/null >/dev/null 2>&1 &&
+        [ ! -e "$p" ] && [ ! -L "$p" ] && [ -e "$twin" ]; then
+        return 0
+    fi
+    rec=$(latest_record)
+    [ -n "$rec" ] || return 1
+    row=$(awk -F'\t' -v p="$p" 'NF == 4 && $4 == p {print $2 "\t" $3; exit}' "$rec")
+    [ -n "$row" ] || return 1
+    [ "$row" = "$(index_blob "$p")"$'\t'"$(work_blob "$p")" ]
+}
+
+# stage_list: the approved paths of <run>/stage.txt (the lines under "stage:").
+stage_list() {
+    awk '/^stage:$/ {f = 1; next} /^[a-z ]+:$/ {f = 0} f && /^- / {sub(/^- /, ""); print}' "$RUN_REL/stage.txt"
+}
+
+# guard_scan <at>: fill GUARD_BAD with "<path> (<when>)" for each path that is staged only
+# in part (in both diff name lists) under .dev/tasks/ and, at commit, in the approved set,
+# unless it is the run's own recorded package change. It never writes the index.
+guard_scan() {
+    local at=$1 a b both p approved="" when
+    GUARD_BAD=()
+    a=$(git diff --name-only --no-renames -z </dev/null | tr '\0' '\n' | sort) ||
+        usage_err "git diff failed"
+    b=$(git diff --cached --name-only --no-renames -z </dev/null | tr '\0' '\n' | sort) ||
+        usage_err "git diff --cached failed"
+    both=$(comm -12 <(printf '%s\n' "$a") <(printf '%s\n' "$b") | sed '/^$/d')
+    if [ "$at" = commit ]; then
+        [ -f "$RUN_REL/stage.txt" ] || usage_err "stage.txt is missing: run stage-plan first"
+        approved=$(stage_list)
+    fi
+    while IFS= read -r p; do
+        [ -n "$p" ] || continue
+        case "$p" in
+            .dev/tasks/*) ;;
+            *)
+                [ "$at" = commit ] && [ -n "$approved" ] && printf '%s\n' "$approved" | grep -Fxq -- "$p" || continue
+                ;;
+        esac
+        if own_transition "$p"; then continue; fi
+        when="during the run"
+        if [ -z "$RUN_REL" ] || [ ! -f "$RUN_REL/baseline.txt" ]; then
+            when="before the run"
+        elif awk -F'\t' -v p="$p" 'NF == 4 && $4 == p && substr($1, 1, 1) !~ /[ ?]/ && substr($1, 2, 1) !~ /[ ?]/ {f = 1} END {exit f ? 0 : 1}' "$RUN_REL/baseline.txt"; then
+            when="before the run"
+        fi
+        GUARD_BAD+=("$p ($when)")
+    done <<<"$both"
+}
+
+# fresh_start_checks: the rules of a new run: no path staged only in part under .dev/tasks/
+# (first), a clean working tree and index, a known base, and no commit outside the base.
+fresh_start_checks() {
+    local n first c entries
+    guard_scan start
+    if [ "${#GUARD_BAD[@]}" -gt 0 ]; then
+        refuse E-SKC-PARTIAL-STAGE "${GUARD_BAD[*]}"
+    fi
+    entries=$(status_entries) || exit 2
+    if [ -n "$entries" ]; then
+        n=$(printf '%s\n' "$entries" | grep -c .)
+        first=$(printf '%s\n' "$entries" | head -n 1 | cut -f2)
+        refuse E-SKC-BRANCH dirty_checkout "entries=$n first=$first"
+    fi
+    git rev-parse --verify --quiet "refs/remotes/origin/$DEV^{commit}" </dev/null >/dev/null 2>&1 ||
+        refuse E-SKC-BRANCH unknown_base "origin/$DEV is not known here"
+    c=$(git rev-list --count "origin/$DEV..HEAD" </dev/null 2>/dev/null) ||
+        refuse E-SKC-BRANCH unknown_base "origin/$DEV cannot be compared with HEAD"
+    [ "$c" = 0 ] || refuse E-SKC-BRANCH unrelated_commits "count=$c base=origin/$DEV"
+}
+
+# ---------------------------------------------------------------------------------------
+# preflight [--from <p>]...
+# ---------------------------------------------------------------------------------------
+
+# check_from_files: every --from file is a readable regular file of at most 2,000 lines and
+# at most 1,048,576 bytes.
+check_from_files() {
+    local i f bytes lines
+    for ((i = 0; i < ${#FROM_ABS[@]}; i++)); do
+        f=${FROM_ABS[i]}
+        if [ ! -f "$f" ] || [ ! -r "$f" ]; then
+            refuse E-SKC-FROM-MISSING not_a_readable_file "${FROM_TYPED[i]}"
+        fi
+        bytes=$(wc -c <"$f" | tr -d ' ')
+        if [ "$bytes" -gt 1048576 ]; then
+            refuse E-SKC-FROM-MISSING too_many_bytes "${FROM_TYPED[i]} bytes=$bytes"
+        fi
+        lines=$(grep -c '' "$f" 2>/dev/null || true)
+        if [ "${lines:-0}" -gt 2000 ]; then
+            refuse E-SKC-FROM-MISSING too_many_lines "${FROM_TYPED[i]} lines=$lines"
+        fi
+    done
+}
+
+# check_templates: each template is in the checkout copy, else the installed copy, else the
+# project copy of the skill folder.
+check_templates() {
+    local t b found
+    for t in "${TEMPLATES[@]}"; do
+        found=0
+        for b in "$TOP/src/superclaude/skills/$SKILL_NAME" "${HOME:-/nonexistent}/.claude/skills/$SKILL_NAME" "$TOP/.claude/skills/$SKILL_NAME"; do
+            if [ -f "$b/$t" ] && [ -r "$b/$t" ]; then
+                found=1
+                break
+            fi
+        done
+        [ "$found" = 1 ] || refuse E-SKC-TEMPLATE-MISSING "$t"
+    done
+}
+
+parse_from_args() {
+    FROM_TYPED=()
+    FROM_ABS=()
+    CAPTURE=""
+    local abs
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --from)
+                [ $# -ge 2 ] || usage_err "--from needs a path"
+                abs=$(realpath -m -- "$2" 2>/dev/null) || abs=""
+                FROM_TYPED+=("$2")
+                FROM_ABS+=("$abs")
+                shift 2
+                ;;
+            --capture)
+                [ "$VERB" = open-run ] || usage_err "unknown argument $1"
+                [ $# -ge 2 ] || usage_err "--capture needs yes or no"
+                case "$2" in yes | no) CAPTURE=$2 ;; *) usage_err "--capture takes yes or no" ;; esac
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+}
+
+v_preflight() {
+    local warn="" inst
+    parse_from_args "$@"
+    init_top
+    check_checkout
+    check_from_files
+    check_templates
+    inst="${HOME:-/nonexistent}/.claude/skills/$SKILL_NAME/SKILL.md"
+    if [ -f "$TOP/src/superclaude/skills/$SKILL_NAME/SKILL.md" ] && [ -f "$inst" ] &&
+        ! cmp -s "$TOP/src/superclaude/skills/$SKILL_NAME/SKILL.md" "$inst"; then
+        warn=" W-SKC-STALE-INSTALL"
+    fi
+    printf 'preflight: ok%s\n' "$warn"
+}
+
+# ---------------------------------------------------------------------------------------
+# open-run --capture yes|no [--from <p>]...   (the description on standard input)
+# ---------------------------------------------------------------------------------------
+
+v_open_run() {
+    local desc d cap p i keyfile key pf a rel saved want sbranch stamp
+    local -a lines=()
+    parse_from_args "$@"
+    [ -n "$CAPTURE" ] || usage_err "--capture yes|no is required"
+    [ -t 0 ] && usage_err "the description comes on standard input"
+    desc=$(cat)
+    d=$(printf '%s' "$desc" | LC_ALL=C tr '[:upper:]' '[:lower:]' | LC_ALL=C tr -s '[:space:]' ' ' | sed -e 's/^ //' -e 's/ $//')
+    [ -n "$d" ] || usage_err "the description is empty"
+    # --from implies --capture.
+    cap=$CAPTURE
+    [ "${#FROM_ABS[@]}" -gt 0 ] && cap=yes
+    init_top
+    for ((i = 0; i < ${#FROM_ABS[@]}; i++)); do
+        a=${FROM_ABS[i]}
+        [ -n "$a" ] || usage_err "cannot resolve --from ${FROM_TYPED[i]}"
+        rel=$(realpath -m --relative-base="$TOP" -- "$a") || usage_err "cannot resolve --from ${FROM_TYPED[i]}"
+        lines+=("$rel")
+    done
+    if [ "${#lines[@]}" -gt 0 ]; then
+        mapfile -t lines < <(printf '%s\n' "${lines[@]}" | LC_ALL=C sort -u)
+    fi
+    keyfile=$(
+        printf 'skill-creator key v1\ndescription: %s\ncapture: %s\n' "$d" "$cap"
+        if [ "${#lines[@]}" -eq 0 ]; then
+            printf 'from: none\n'
+        else
+            for p in "${lines[@]}"; do printf 'from: %s\n' "$p"; done
+        fi
+    )
+    key=$(printf '%s\n' "$keyfile" | LC_ALL=C sha256sum | cut -c1-12)
+    RUN_REL=".dev/skill-creator/$key"
+    pf="$RUN_REL/preflight.md"
+
+    check_checkout
+    for p in .dev .dev/skill-creator "$RUN_REL"; do
+        if [ -L "$p" ]; then refuse E-SKC-RUN-FOLDER symlink "$p"; fi
+        if [ -e "$p" ] && [ ! -d "$p" ]; then refuse E-SKC-RUN-FOLDER not_a_folder "$p"; fi
+    done
+    a=$RUN_REL
+    while [ ! -e "$a" ]; do a=$(dirname -- "$a"); done
+    if [ ! -w "$a" ] || [ ! -x "$a" ]; then refuse E-SKC-RUN-FOLDER not_writable "$a"; fi
+
+    want=$(
+        printf 'key: %s\ndescription: %s\ncapture: %s\n' "$key" "$d" "$cap"
+        if [ "${#lines[@]}" -eq 0 ]; then
+            printf 'from: none\n'
+        else
+            for p in "${lines[@]}"; do printf 'from: %s\n' "$p"; done
+        fi
+    )
+    if [ -f "$pf" ]; then
+        saved=$(grep -E '^(key|description|capture|from): ' "$pf" || true)
+        [ "$saved" = "$want" ] ||
+            refuse E-SKC-RUN-FOLDER key_collision "$RUN_REL/preflight.md holds another command line"
+        sbranch=$(sed -n 's/^branch: //p' "$pf" | head -n 1)
+        [ "$sbranch" = "$BRANCH" ] ||
+            refuse E-SKC-BRANCH branch_changed "the run started on $sbranch, this is $BRANCH"
+        # Interrupted before the baseline exists: the first conditions are tested again.
+        [ -f "$RUN_REL/baseline.txt" ] || fresh_start_checks
+        printf -- '- %s\n' "$(utc_now)" >>"$pf" || refuse E-SKC-RUN-FOLDER not_writable "$pf"
+        printf 'open-run: %s rerun\n' "$RUN_REL"
+        return 0
+    fi
+
+    fresh_start_checks
+    mkdir -p "$RUN_REL" 2>/dev/null && [ -w "$RUN_REL" ] ||
+        refuse E-SKC-RUN-FOLDER cannot_create "$RUN_REL"
+    stamp=$(utc_now)
+    {
+        printf 'Skill creator preflight\n%s\nbranch: %s\nstarted: %s\nreruns:\n' "$want" "$BRANCH" "$stamp"
+    } >"$pf.tmp.$$" && mv -f -- "$pf.tmp.$$" "$pf" ||
+        refuse E-SKC-RUN-FOLDER not_writable "$RUN_REL"
+    printf 'open-run: %s first\n' "$RUN_REL"
+}
+
+# ---------------------------------------------------------------------------------------
+# baseline --run <run>
+# ---------------------------------------------------------------------------------------
+
+v_baseline() {
+    local run="" bf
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
+    bf="$RUN_REL/baseline.txt"
+    if [ -f "$bf" ]; then
+        printf 'baseline: kept\n'
+        return 0
+    fi
+    [ -f "$RUN_REL/preflight.md" ] || usage_err "$RUN_REL has no preflight.md: run open-run first"
+    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || usage_err "HEAD is not on a branch"
+    manifest_text "Skill creator baseline" >"$bf.tmp.$$" || usage_err "cannot write the baseline"
+    mv -f -- "$bf.tmp.$$" "$bf" || usage_err "cannot write $bf"
+    printf 'baseline: written %s\n' "$MANIFEST_COUNT"
+}
+
+# ---------------------------------------------------------------------------------------
+# stage-guard --run <run> --at start|plan|build|commit
+# ---------------------------------------------------------------------------------------
+
+v_stage_guard() {
+    local run="" at=""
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
+    case "$at" in start | plan | build | commit) ;; *) usage_err "--at takes start, plan, build or commit" ;; esac
+    init_top
+    parse_run_arg "$run"
+    guard_scan "$at"
+    if [ "${#GUARD_BAD[@]}" -gt 0 ]; then
+        refuse E-SKC-PARTIAL-STAGE "${GUARD_BAD[*]}"
+    fi
+    printf 'stage-guard: ok\n'
+}
+
+# ---------------------------------------------------------------------------------------
+# name-check --run <run> --name <x>
+# ---------------------------------------------------------------------------------------
+
+# retired_key <x>: success when <x> is a key of RETIRED_COMMANDS or RETIRED_SKILLS.
+retired_key() {
+    local data="$TOP/src/superclaude/cli/install_retired_data.py"
+    [ -r "$data" ] || usage_err "the retired names file is not readable"
+    awk -v k="    \"$1\": " '
+        /^RETIRED_COMMANDS = \{/ || /^RETIRED_SKILLS = \{/ {inside = 1; next}
+        /^\}/ {inside = 0}
+        inside && index($0, k) == 1 {found = 1}
+        END {exit found ? 0 : 1}
+    ' "$data"
+}
+
+v_name_check() {
+    local run="" name="" p where
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --run)
+                [ $# -ge 2 ] || usage_err "--run needs a folder"
+                run=$2
+                shift 2
+                ;;
+            --name)
+                [ $# -ge 2 ] || usage_err "--name needs a name"
+                name=$2
+                shift 2
+                ;;
+            *) usage_err "unknown argument $1" ;;
+        esac
+    done
+    [ -n "$name" ] || usage_err "--name is required"
+    init_top
+    parse_run_arg "$run"
+    [[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]] ||
+        refuse E-SKC-NAME-TAKEN malformed "$name"
+    if retired_key "$name" || retired_key "sc-$name-protocol"; then
+        refuse E-SKC-NAME-TAKEN retired "$name"
+    fi
+    case "$name" in issue*) refuse E-SKC-NAME-TAKEN issue_prefix "$name" ;; esac
+    for p in "src/superclaude/commands/$name.md" "src/superclaude/skills/sc-$name-protocol"; do
+        where=""
+        if [ -e "$p" ] || [ -L "$p" ]; then
+            where="working tree"
+        elif git ls-files --error-unmatch -- "$p" </dev/null >/dev/null 2>&1; then
+            where="index"
+        elif git cat-file -e "HEAD:$p" </dev/null 2>/dev/null; then
+            where="HEAD"
+        fi
+        [ -z "$where" ] || refuse E-SKC-NAME-TAKEN taken "$p is in the $where"
+    done
+    printf 'name-check: ok %s\n' "$name"
+}
+
+# ---------------------------------------------------------------------------------------
+# Dispatch
+# ---------------------------------------------------------------------------------------
+
+VERB=${1:-}
+[ $# -ge 1 ] || {
+    VERB=usage
+    usage_err "a verb is required (see the header of this script)"
+}
+shift
+need_tools
+case "$VERB" in
+    preflight) v_preflight "$@" ;;
+    open-run) v_open_run "$@" ;;
+    baseline) v_baseline "$@" ;;
+    stage-guard) v_stage_guard "$@" ;;
+    name-check) v_name_check "$@" ;;
+    next | wave-check | snapshot | build-check | stage-plan | record-commit | gate | push-check | record-push | pr-lookup)
+        usage_err "the verb is not available in this version of the script"
+        ;;
+    *) usage_err "unknown verb" ;;
+esac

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
