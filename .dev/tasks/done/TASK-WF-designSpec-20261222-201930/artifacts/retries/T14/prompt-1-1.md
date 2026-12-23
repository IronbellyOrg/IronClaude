6ec7be9e64a95ae38f9c8c1e8e501161699e79e4
Review one task for spec compliance.

Task brief: ## Task 14: Write `tests/skills/test_skill_creator_protocol.py`, part 1: constants, sample instantiation, groups G1 to G4

Depends on: Task 13

Serves: REQ-01, REQ-03, REQ-17, REQ-28 to REQ-32, REQ-34 (design step 9, first part).

Create `tests/skills/test_skill_creator_protocol.py` with the module constants of section 6 (`REPO_ROOT`, `CREATOR_DIR`, `CREATOR_COMMAND`, `SCAFFOLD`, `RUN`) and these groups: G1 `test_self_check[<check>]` over nine of the ten checks (all but `check_tests`, whose case needs both test files and is added by Task 18) with the creator arguments of section 5 (carried scaffold templates, `written_in_full` for the two run templates, `check_codes` prefix `SKC`, `check_text_rules` with `allow_placeholders_in=("templates",)` and `allow_source_paths=True`); G2 `test_scaffold_template_holds_its_written_parts[<file>]`, `test_scaffold_placeholders_are_only_the_three_forms[<file>]` and `test_scaffold_templates_fail_only_on_fill_markers`; G3 the sample instantiation (`SAMPLE_FILLS` with every key asserted to occur as a hint, the sample root under `tmp_path`, `test_sample_skill_passes_every_check`, `test_sample_test_file_passes_then_fails_on_a_planted_defect`, `test_sample_test_file_is_ruff_clean` using the repository's `scripts/ruff.sh` when available, `test_sample_passes_the_root_taking_repo_scans`); G4 `NEGATIVE_CASES` (the 18 cases of the table in section 6) with `test_a_planted_defect_fails_its_check[<case>]` and `test_every_check_has_a_failing_case`. No test writes into the repository tree, calls a model, runs the chain or uses the network. Where the design states a justified variation (a different layout, an additional component), the checks stay obligation based.

Acceptance criteria:
- `uv run pytest tests/skills/test_skill_creator_protocol.py -q` passes for the groups of this task, and removing one ref from a copy of the creator folder makes `test_self_check` fail (the `ref-deleted` negative case proves it).
- Each of the 18 negative cases fails exactly the check named in the table of section 6, and `test_every_check_has_a_failing_case` fails if a name in `skill_checks.__all__` has no case.
- The filled sample passes all ten checks and its own test file runs under pytest in a subprocess, passes, and fails after one planted defect; the sample is formatted and lint clean under the repository's ruff version.
- `scripts/ruff.sh check tests/skills/test_skill_creator_protocol.py` and `scripts/ruff.sh format --check tests/skills/test_skill_creator_protocol.py` exit 0.

AC ids: T14.AC1, T14.AC2, T14.AC3, T14.AC4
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
Start sha: 6ec7be9e64a95ae38f9c8c1e8e501161699e79e4
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md b/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md
index cf488115b..4ac174a03 100644
--- a/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md
+++ b/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md
@@ -122,7 +122,7 @@ Written once, here. Every file of the creator and every file of a generated skil
 | Review-loop wording copies the canonical severity bullets and the cap of 3 fix cycles, and uses none of the banned phrases of the old rule | `tests/skills/test_review_severity_rule.py`, `tests/skills/test_review_old_rule_scan.py`, `tests/skills/test_review_prompt_overrides.py` |
 | A `model:` key, if any, is an alias | `tests/skills/test_model_alias_policy.py` |
 | No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file; name the file and the rule in words | review of the plan's tasks (no scan); the generated skill's Will Not Do |
-| Python files are `ruff format` clean | the CI lint job (`scripts/ruff.sh format --check src/ tests/`); `make lint` runs only the lint check, not the format check |
+| Python files are `ruff format` clean | the CI lint job, which runs the format check of the repository's ruff wrapper script (the `format --check` form, on `src/` and `tests/`); `make lint` runs only the lint check, not the format check |
 | Installed text never types a branch name in any form: name the role and read it from `.github/branch-roles.conf`, or name the shared protected-branch list and read it from that source | `tests/identity/test_no_typed_names.py`, which stays the check although it matches only some forms |
 
 `src/superclaude/templates/documents/skill_template.md` is not the skill template: it describes a removed flow and is left untouched, so neither handoff points at it.
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md b/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md
index f1463e43c..121466cdb 100644
--- a/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md
+++ b/src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md
@@ -89,8 +89,8 @@ A stop prints the three stop lines of `## Result` with the status and its record
 | `terminal_max_rounds` | pr-submit stopped at its round limit with findings still open, and the reason if one is recorded (a held final decision names its hold reason) | the round limit (the default is 4, the hard cap 6) and "round cap reached with residual findings"; the person reads the open findings on the pull request and decides; the creator does not raise the limit |
 | `terminal_halted`, reason `needs_human_decision` or any reason a finding that needs a person records | pr-submit stopped for a decision only a person makes | the "needs_human_decision finding" row of pr-submit's Error Handling table and its rule that this halts at every monitor level, even level 3; the person decides the finding on the pull request |
 | `terminal_halted`, reason `fix_commit_failed`, `pr_head_mismatch`, `push_range_mismatch` or `pr_not_open` | the reason as recorded | pr-submit's own HALT message for that reason, word for word as pr-submit printed it, and its row in the Error Handling table; for `fix_commit_failed`: separate the files by hand (do not discard them), then re-run with `--pr <N>` |
-| `terminal_halted`, a conflict reason (`conflict_tier3`, `late_conflict`, `tier_above_cap`, `github_disagrees`, `probe_failed`, `merge_tree_unsupported`, `sync_cap`, `merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`) | the reason as recorded | the conflict rows of pr-submit's Error Handling table and the HALT message of its `refs/conflict-mechanical.md` |
-| `terminal_halted`, a draft-guard reason (`draft_guard_unavailable`, `draft_guard_release_failed`, `redraft_without_progress`, `auto_merge_armed`, `timeline_unreadable`) | the reason as recorded | the exit table of pr-submit's `refs/merge-guard.md` and the clear command pr-submit printed |
+| `terminal_halted`, a conflict reason (`conflict_tier3`, `late_conflict`, `tier_above_cap`, `github_disagrees`, `probe_failed`, `merge_tree_unsupported`, `sync_cap`, `merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`) | the reason as recorded | the conflict rows of pr-submit's Error Handling table and the HALT message of the mechanical-conflict reference in pr-submit's own refs folder |
+| `terminal_halted`, a draft-guard reason (`draft_guard_unavailable`, `draft_guard_release_failed`, `redraft_without_progress`, `auto_merge_armed`, `timeline_unreadable`) | the reason as recorded | the exit table of the merge-guard reference in pr-submit's own refs folder and the clear command pr-submit printed |
 | `terminal_halted`, any other or no recorded reason | the reason, or `reason: none recorded` | pr-submit's Error Handling table |
 | `terminal_timeout` | no reviewer completed in time, and the reason if recorded (`post_ready_window_timeout`) | the row "Review starts but never completes" of pr-submit's Error Handling table: `terminal_timeout`, no edits, no push |
 | `terminal_augment_no_response` | no configured reviewer answered | the row of pr-submit's Error Handling table that says to check the App trigger mode, the allowlist and the quota, and to comment `augment review` by hand |
diff --git a/tests/skills/skill_checks.py b/tests/skills/skill_checks.py
index e5a43168b..4d3a183d9 100644
--- a/tests/skills/skill_checks.py
+++ b/tests/skills/skill_checks.py
@@ -494,10 +494,12 @@ def check_text_rules(
             if _PLACEHOLDER.search(line) and not allowed:
                 problems.append(f"{label}:{number}: a placeholder is left in")
             if _SOURCE_PATH in line:
-                lookup = (
-                    _PRIMITIVE_SOURCE_PATH.search(line)
-                    and _LOOKUP_VERB.search(line)
-                    and not _INSTALLED_PATH.search(line)
+                # A lookup verb counts only in the `;` clause that holds the path, so a
+                # "do not edit" list whose other item says "check" is not a lookup.
+                lookup = not _INSTALLED_PATH.search(line) and any(
+                    _PRIMITIVE_SOURCE_PATH.search(clause)
+                    and _LOOKUP_VERB.search(clause)
+                    for clause in line.split(";")
                 )
                 if lookup or not allow_source_paths:
                     problems.append(f"{label}:{number}: a source-tree path")
diff --git a/tests/skills/test_skill_creator_protocol.py b/tests/skills/test_skill_creator_protocol.py
new file mode 100644
index 000000000..4ffe65a61
--- /dev/null
+++ b/tests/skills/test_skill_creator_protocol.py
@@ -0,0 +1,631 @@
+"""Static tests for the sc-skill-creator-protocol skill and its /sc:skill-creator command.
+
+Groups in this part: G1 the creator passes the shared checks; G2 the stored scaffold
+starters are real; G3 the scaffold, filled for a sample, passes every check and its own
+test file runs; G4 a planted defect in a copy fails the check that owns it.
+
+Everything a test breaks or fills lives under ``tmp_path``. No test writes into the
+repository tree, calls a model, runs the chain or uses the network.
+"""
+
+from __future__ import annotations
+
+import os
+import re
+import shutil
+import subprocess
+import sys
+from collections.abc import Callable
+from dataclasses import dataclass
+from pathlib import Path
+
+import pytest
+
+from tests.skills import skill_checks
+from tests.skills.skill_checks import (
+    check_codes,
+    check_files_table,
+    check_frontmatter,
+    check_links,
+    check_pair,
+    check_refs,
+    check_templates,
+    check_tests,
+    check_text_rules,
+    check_waves,
+)
+from tests.skills.test_release_testing_baselines import unscoped_gh_lines
+from tests.skills.test_turn_end_marker import scan
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+CREATOR_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-skill-creator-protocol"
+CREATOR_COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "skill-creator.md"
+SCAFFOLD = CREATOR_DIR / "templates" / "scaffold"
+RUN = CREATOR_DIR / "templates" / "run"
+
+CREATOR_NAME = "sc:skill-creator-protocol"
+CREATOR_PREFIX = "SKC"
+# The Waves table does not name the four scaffold files (the Files table does), so the
+# self-check passes them as carried.
+CARRIED = frozenset(
+    {
+        "templates/scaffold/command.md",
+        "templates/scaffold/skill-body.md",
+        "templates/scaffold/ref.md",
+        "templates/scaffold/test_skill.py",
+    }
+)
+# The sections of the two run templates that are written in full, not filled in.
+WRITTEN_IN_FULL = {
+    "templates/run/intake.md": ("Starter template",),
+    "templates/run/design-input.md": (
+        "Starter template",
+        "What the spec must contain",
+        "Registration list",
+    ),
+}
+SCAFFOLD_FILES = ("command.md", "skill-body.md", "ref.md", "test_skill.py")
+
+# Representative generic content of each stored starter: the parts the creator writes
+# in full, so a hollowed-out starter fails. Not a wording or layout for generated skills.
+WRITTEN_PARTS = {
+    "command.md": (
+        "## Triggers",
+        "## Options",
+        "## STOP rules (checked before Activation)",
+        "a standalone `--unattended` token outside any quoted argument",
+        "## Activation",
+        "> Skill sc:{{x}}-protocol",
+        "Do NOT proceed with protocol execution using only this command file.",
+        "## Related Commands",
+    ),
+    "skill-body.md": (
+        "## Files of this skill",
+        "| Wave | Name | Ref | Commands | Template | Ends when |",
+        "A wave starts only after the wave before it reached its",
+        "## Result",
+        "## Error handling",
+        "## Will Do",
+        "## Will Not Do",
+        "Type a branch name in installed text",
+        "## Changing this skill",
+    ),
+    "ref.md": (
+        "## Inputs",
+        "## Procedure",
+        "## Output",
+        "## Ending check",
+        "A step that stops uses a code of the skill's `## Error handling` table",
+    ),
+    "test_skill.py": (
+        "from tests.skills.skill_checks import (",
+        "def test_frontmatter() -> None:",
+        "def test_pair() -> None:",
+        "def test_a_dangling_path_fails_check_links(",
+        "def test_a_missing_test_file_fails(",
+        "No test writes",
+    ),
+}
+
+# The hint text of each fill in the scaffold, to the value the sample takes. A hint
+# that is not here takes "sample text".
+SAMPLE_FILLS = {
+    "the arguments and every flag of the Options table, exactly as the Usage line "
+    "writes them": "<text>",
+    "the arguments and flags, the same as argument-hint": '"<text>"',
+    "`<argument>` or `--flag <value>`, one row per argument and per flag": "`<text>`",
+    "yes or no": "yes",
+    "the tool names its waves use, copied from a sibling skill, for example Read, "
+    "Write, Edit, Bash": "Read, Write, Edit, Bash",
+    "ref file name": "work",
+    "output template name": "result",
+    "wave number, from 1, one row per wave": "1",
+    "`refs/<file>.md`, or none": "`refs/work.md`",
+    "`templates/<file>.md` when the wave writes a file, else none": (
+        "`templates/result.md`"
+    ),
+    "NAME": "STEP",
+    "wave number, or the numbers when several waves read this ref": "1",
+    "one step per line, in order; name the exact command, script, file or template "
+    "each step uses": (
+        "Run the work; stop with `E-SMP-STEP` when it fails, and add `W-SMP-STEP` "
+        "to the warnings when it is slow."
+    ),
+    "the next step; a step that writes a file first copies its template, then fills "
+    "it in place": "Copy `templates/result.md`, then fill it in place.",
+}
+RESULT_STUB = (
+    "Status: incomplete\n\n# Result\n\n## Summary\n\n<!-- fill -->\n\n"
+    '<!-- Stub first: change the first line to "Status: complete" only after every '
+    "section is filled. -->\n"
+)
+_FILL = re.compile(r"\{\{fill: ([^{}\n]*)\}\}")
+_SAMPLE_NAME = "sc:sample-protocol"
+
+
+def _fill_hints(text: str) -> list[str]:
+    return _FILL.findall(text)
+
+
+def _render(text: str, *, fills: bool) -> str:
+    """``{{x}}`` to sample, ``{{X}}`` to SMP, then each fill to its sample value."""
+    text = text.replace("{{x}}", "sample").replace("{{X}}", "SMP")
+    if fills:
+        text = _FILL.sub(lambda m: SAMPLE_FILLS.get(m.group(1), "sample text"), text)
+    return text
+
+
+@dataclass(frozen=True)
+class Tree:
+    """A skill folder, its command and the repository root they sit under."""
+
+    root: Path
+    skill: Path
+    command: Path
+
+
+def build_sample(root: Path, *, fills: bool = True) -> Tree:
+    """Instantiate the scaffold under ``root`` for the sample skill ``sample``."""
+    skill = root / "src" / "superclaude" / "skills" / "sc-sample-protocol"
+    command = root / "src" / "superclaude" / "commands" / "sample.md"
+    test_file = root / "tests" / "skills" / "test_sample_protocol.py"
+    parts = {
+        command: (SCAFFOLD / "command.md").read_text(encoding="utf-8"),
+        skill / "SKILL.md": (SCAFFOLD / "skill-body.md").read_text(encoding="utf-8"),
+        skill / "refs" / "work.md": (SCAFFOLD / "ref.md").read_text(encoding="utf-8"),
+        skill / "templates" / "result.md": RESULT_STUB,
+        test_file: (SCAFFOLD / "test_skill.py").read_text(encoding="utf-8"),
+    }
+    for path, text in parts.items():
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(_render(text, fills=fills), encoding="utf-8")
+    return Tree(root, skill, command)
+
+
+def copy_creator(base: Path) -> Tree:
+    """A copy of the creator's folder and command, laid out so the folder name holds."""
+    skill = base / CREATOR_DIR.name
+    shutil.copytree(CREATOR_DIR, skill, ignore=shutil.ignore_patterns("__pycache__"))
+    command = base / CREATOR_COMMAND.name
+    shutil.copyfile(CREATOR_COMMAND, command)
+    return Tree(base, skill, command)
+
+
+def creator_checks(tree: Tree) -> dict[str, Callable[[], None]]:
+    """The nine checks with the creator's arguments (``check_tests`` is added later)."""
+    skill, command = tree.skill, tree.command
+    return {
+        "check_frontmatter": lambda: check_frontmatter(skill, CREATOR_NAME),
+        "check_files_table": lambda: check_files_table(skill),
+        "check_links": lambda: check_links(skill, command),
+        "check_waves": lambda: check_waves(skill, carried=CARRIED),
+        "check_refs": lambda: check_refs(skill),
+        "check_templates": lambda: check_templates(
+            skill, written_in_full=WRITTEN_IN_FULL
+        ),
+        "check_codes": lambda: check_codes(skill, CREATOR_PREFIX),
+        "check_text_rules": lambda: check_text_rules(
+            skill,
+            command,
+            allow_placeholders_in=("templates",),
+            allow_source_paths=True,
+        ),
+        "check_pair": lambda: check_pair(command, skill),
+    }
+
+
+def sample_checks(tree: Tree) -> dict[str, Callable[[], None]]:
+    """All ten checks with the starter's defaults, for the sample."""
+    skill, command = tree.skill, tree.command
+    return {
+        "check_frontmatter": lambda: check_frontmatter(skill, _SAMPLE_NAME),
+        "check_files_table": lambda: check_files_table(skill),
+        "check_links": lambda: check_links(skill, command),
+        "check_waves": lambda: check_waves(skill),
+        "check_refs": lambda: check_refs(skill),
+        "check_templates": lambda: check_templates(skill),
+        "check_codes": lambda: check_codes(skill, "SMP"),
+        "check_text_rules": lambda: check_text_rules(skill, command),
+        "check_pair": lambda: check_pair(command, skill),
+        "check_tests": lambda: check_tests(tree.root, skill),
+    }
+
+
+@pytest.fixture
+def sample(tmp_path: Path) -> Tree:
+    return build_sample(tmp_path / "root")
+
+
+# -- G1: the creator passes the shared checks ------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "check", [name for name in skill_checks.__all__ if name != "check_tests"]
+)
+def test_self_check(check: str) -> None:
+    creator_checks(Tree(REPO_ROOT, CREATOR_DIR, CREATOR_COMMAND))[check]()
+
+
+def test_self_check_fails_when_a_ref_is_removed_from_a_copy(tmp_path: Path) -> None:
+    tree = copy_creator(tmp_path)
+    checks = creator_checks(tree)
+    for run in checks.values():
+        run()
+    (tree.skill / "refs" / "submit.md").unlink()
+    with pytest.raises(AssertionError, match=r"refs/submit\.md"):
+        checks["check_waves"]()
+
+
+# -- G2: the stored starters are real --------------------------------------------------
+
+
+@pytest.mark.parametrize("name", SCAFFOLD_FILES)
+def test_scaffold_template_holds_its_written_parts(name: str) -> None:
+    text = (SCAFFOLD / name).read_text(encoding="utf-8")
+    missing = [part for part in WRITTEN_PARTS[name] if part not in text]
+    assert not missing, f"{name}: written parts are missing: {missing}"
+
+
+@pytest.mark.parametrize("name", SCAFFOLD_FILES)
+def test_scaffold_placeholders_are_only_the_three_forms(name: str) -> None:
+    text = (SCAFFOLD / name).read_text(encoding="utf-8")
+    rest = _FILL.sub("", text).replace("{{x}}", "").replace("{{X}}", "")
+    assert "{{" not in rest, (
+        f"{name}: a double brace that is not one of the three forms"
+    )
+    assert "{{x}}" in text, f"{name}: the name placeholder is gone"
+
+
+def test_scaffold_templates_fail_only_on_fill_markers(tmp_path: Path) -> None:
+    tree = build_sample(tmp_path / "root", fills=False)
+    with pytest.raises(AssertionError) as raised:
+        check_text_rules(tree.skill, tree.command)
+    reported = set()
+    for problem in str(raised.value).splitlines():
+        label, number, what = problem.split(":", 2)
+        assert what.strip() == "a placeholder is left in", problem
+        path = tree.command if label == tree.command.name else tree.skill / label
+        assert (
+            "{{fill" in path.read_text(encoding="utf-8").splitlines()[int(number) - 1]
+        )
+        reported.add((label, int(number)))
+    labelled = [(tree.command.name, tree.command)] + [
+        (path.relative_to(tree.skill).as_posix(), path)
+        for path in sorted(tree.skill.rglob("*.md"))
+    ]
+    expected = {
+        (label, number)
+        for label, path in labelled
+        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
+        if "{{fill" in line
+    }
+    assert reported == expected
+
+
+# -- G3: the scaffold, filled for the sample --------------------------------------------
+
+
+def test_every_sample_fill_key_is_a_hint_of_the_scaffold() -> None:
+    hints = set()
+    for name in SCAFFOLD_FILES:
+        hints.update(_fill_hints((SCAFFOLD / name).read_text(encoding="utf-8")))
+    stale = sorted(set(SAMPLE_FILLS) - hints)
+    assert not stale, f"SAMPLE_FILLS keys that are no hint of the scaffold: {stale}"
+
+
+def test_sample_skill_passes_every_check(sample: Tree) -> None:
+    checks = sample_checks(sample)
+    assert set(checks) == set(skill_checks.__all__)
+    for run in checks.values():
+        run()
+    leftover = [
+        path.relative_to(sample.root).as_posix()
+        for path in sample.root.rglob("*")
+        if path.is_file() and "{{" in path.read_text(encoding="utf-8")
+    ]
+    assert leftover == []
+
+
+def _run_sample_tests(tree: Tree) -> subprocess.CompletedProcess[str]:
+    test_file = tree.root / "tests" / "skills" / "test_sample_protocol.py"
+    return subprocess.run(
+        [
+            sys.executable,
+            "-m",
+            "pytest",
+            "-q",
+            "-p",
+            "no:cacheprovider",
+            str(test_file),
+        ],
+        cwd=tree.root,
+        env={
+            **os.environ,
+            "PYTHONPATH": str(REPO_ROOT),
+            "PYTHONDONTWRITEBYTECODE": "1",
+        },
+        capture_output=True,
+        text=True,
+        timeout=300,
+        check=False,
+    )
+
+
+def test_sample_test_file_passes_then_fails_on_a_planted_defect(sample: Tree) -> None:
+    first = _run_sample_tests(sample)
+    assert first.returncode == 0, first.stdout + first.stderr
+    (sample.skill / "refs" / "work.md").unlink()
+    second = _run_sample_tests(sample)
+    assert second.returncode != 0, second.stdout + second.stderr
+
+
+def test_sample_test_file_is_ruff_clean(sample: Tree) -> None:
+    script = REPO_ROOT / "scripts" / "ruff.sh"
+    if script.is_file() and shutil.which("uvx"):
+        ruff = [str(script)]
+    elif shutil.which("ruff"):
+        ruff = ["ruff"]
+    else:
+        pytest.skip("neither scripts/ruff.sh with uvx nor ruff is available")
+    test_file = sample.root / "tests" / "skills" / "test_sample_protocol.py"
+    # The repository's own rules. Ruff finds `tests` first-party only when the folder
+    # has a package marker; the sample's must stay a plain folder (a marker would
+    # shadow the repository's `tests` package in the subprocess), so the setting names it.
+    config = [
+        "--config",
+        str(REPO_ROOT / "pyproject.toml"),
+        "--config",
+        'lint.isort.known-first-party = ["tests"]',
+        "--no-cache",
+    ]
+    for args in (["format", "--check"], ["check"]):
+        done = subprocess.run(
+            [*ruff, *args, *config, str(test_file)],
+            cwd=sample.root,
+            capture_output=True,
+            text=True,
+            timeout=300,
+            check=False,
+        )
+        assert done.returncode == 0, f"ruff {args[0]}: {done.stdout}{done.stderr}"
+
+
+def test_sample_passes_the_root_taking_repo_scans(sample: Tree) -> None:
+    assert unscoped_gh_lines(sample.root) == {}
+    assert scan(sample.root) == []
+
+
+# -- G4: a planted defect fails the check that owns it -----------------------------------
+
+
+def _replace(path: Path, old: str, new: str) -> None:
+    text = path.read_text(encoding="utf-8")
+    assert old in text, old
+    path.write_text(text.replace(old, new, 1), encoding="utf-8")
+
+
+def _append(path: Path, line: str) -> None:
+    path.write_text(path.read_text(encoding="utf-8") + line + "\n", encoding="utf-8")
+
+
+def _line(path: Path, start: str) -> str:
+    return next(
+        line
+        for line in path.read_text(encoding="utf-8").splitlines()
+        if line.startswith(start)
+    )
+
+
+@dataclass(frozen=True)
+class Case:
+    id: str
+    check: str
+    base: str  # "sample" or "creator"
+    plant: Callable[[Tree], None]
+    message: str  # a fragment of the failure the planted defect must cause
+
+
+def _duplicate_work_row(tree: Tree) -> None:
+    path = tree.skill / "SKILL.md"
+    row = _line(path, "| `refs/work.md`")
+    _replace(path, row, f"{row}\n{row}")
+
+
+def _empty_first_ending(tree: Tree) -> None:
+    path = tree.skill / "SKILL.md"
+    row = _line(path, "| 0 |")
+    _replace(path, row, row.rsplit("|", 2)[0] + "| |")
+
+
+def _break_description(tree: Tree) -> None:
+    path = tree.skill / "SKILL.md"
+    _replace(path, _line(path, "description:"), "description: [unclosed")
+
+
+def _add_option_row(tree: Tree) -> None:
+    header = "| Argument | Required | Meaning |\n|---|---|---|\n"
+    _replace(tree.command, header, header + "| `--extra` | no | x |\n")
+
+
+def _add_unused_error_row(tree: Tree) -> None:
+    header = "| Code | When | What the session does |\n|---|---|---|\n"
+    _replace(
+        tree.skill / "SKILL.md",
+        header,
+        header + "| `E-SMP-UNUSED` | never | nothing |\n",
+    )
+
+
+def _drop_first_line(path: Path) -> None:
+    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
+    path.write_text("".join(lines[1:]), encoding="utf-8")
+
+
+NEGATIVE_CASES = (
+    Case(
+        "ref-deleted",
+        "check_waves",
+        "sample",
+        lambda t: (t.skill / "refs" / "work.md").unlink(),
+        "refs/work.md does not exist",
+    ),
+    Case(
+        "file-not-listed",
+        "check_files_table",
+        "sample",
+        lambda t: (t.skill / "refs" / "extra.md").write_text(
+            "extra\n", encoding="utf-8"
+        ),
+        "refs/extra.md is on disk but not listed",
+    ),
+    Case(
+        "duplicate-row",
+        "check_files_table",
+        "sample",
+        _duplicate_work_row,
+        "refs/work.md is listed 2 times",
+    ),
+    Case(
+        "nested-template-unlisted",
+        "check_files_table",
+        "creator",
+        lambda t: (t.skill / "templates" / "run" / "extra.md").write_text(
+            "extra\n", encoding="utf-8"
+        ),
+        "templates/run/extra.md is on disk but not listed",
+    ),
+    Case(
+        "dangling-heading-link",
+        "check_links",
+        "sample",
+        lambda t: _append(t.skill / "SKILL.md", "See [the waves](#no-such-heading)."),
+        "link #no-such-heading names no heading",
+    ),
+    Case(
+        "dangling-path",
+        "check_links",
+        "sample",
+        lambda t: _append(t.skill / "SKILL.md", "Read `refs/missing.md` first."),
+        "refs/missing.md does not exist",
+    ),
+    Case(
+        "malformed-frontmatter",
+        "check_frontmatter",
+        "sample",
+        _break_description,
+        "frontmatter is not valid YAML",
+    ),
+    Case(
+        "second-activation",
+        "check_pair",
+        "sample",
+        lambda t: _append(t.command, "## Activation"),
+        "2 ## Activation headings",
+    ),
+    Case(
+        "wrong-skill-name",
+        "check_pair",
+        "sample",
+        lambda t: _replace(
+            t.command, "> Skill sc:sample-protocol", "> Skill sc:other-protocol"
+        ),
+        "activates sc:other-protocol",
+    ),
+    Case(
+        "option-not-in-hint",
+        "check_pair",
+        "sample",
+        _add_option_row,
+        "flag --extra is in the Options table but not in argument-hint",
+    ),
+    Case(
+        "empty-ref",
+        "check_refs",
+        "sample",
+        lambda t: (t.skill / "refs" / "work.md").write_text(" \n\n", encoding="utf-8"),
+        "refs/work.md: empty reference",
+    ),
+    Case(
+        "missing-ending",
+        "check_waves",
+        "sample",
+        _empty_first_ending,
+        "no condition says when the wave ends",
+    ),
+    Case(
+        "missing-test-file",
+        "check_tests",
+        "sample",
+        lambda t: (t.root / "tests" / "skills" / "test_sample_protocol.py").unlink(),
+        "tests/skills/test_sample_protocol.py is missing",
+    ),
+    Case(
+        "unused-error-row",
+        "check_codes",
+        "sample",
+        _add_unused_error_row,
+        "E-SMP-UNUSED is used nowhere outside the table",
+    ),
+    Case(
+        "fill-left",
+        "check_text_rules",
+        "sample",
+        lambda t: _append(t.skill / "refs" / "work.md", "{{fill: x}}"),
+        "refs/work.md:",
+    ),
+    Case(
+        "unscoped-gh-prose",
+        "check_text_rules",
+        "sample",
+        # Joined at run time, so no scan of this file reads it as a real gh command.
+        lambda t: _append(
+            t.skill / "SKILL.md", "Then run gh" + " issue create --title done."
+        ),
+        "a gh command that does not name its repository",
+    ),
+    Case(
+        "run-template-not-stub-first",
+        "check_templates",
+        "creator",
+        lambda t: _replace(
+            t.skill / "templates" / "run" / "intake.md",
+            "Status: incomplete",
+            "Status: complete",
+        ),
+        "templates/run/intake.md: does not begin with Status: incomplete",
+    ),
+    Case(
+        "scaffold-without-frontmatter",
+        "check_templates",
+        "creator",
+        lambda t: _drop_first_line(t.skill / "templates" / "scaffold" / "command.md"),
+        "templates/scaffold/command.md: does not begin with frontmatter",
+    ),
+)
+
+
+@pytest.mark.parametrize("case", NEGATIVE_CASES, ids=lambda case: case.id)
+def test_a_planted_defect_fails_its_check(case: Case, tmp_path: Path) -> None:
+    if case.base == "sample":
+        tree = build_sample(tmp_path / "root")
+        checks = sample_checks(tree)
+    else:
+        tree = copy_creator(tmp_path)
+        checks = creator_checks(tree)
+    run = checks[case.check]
+    run()  # the clean base passes the check
+    case.plant(tree)
+    with pytest.raises(AssertionError) as raised:
+        run()
+    assert case.message in str(raised.value)
+
+
+def test_negative_cases_are_the_eighteen_of_the_design() -> None:
+    assert len(NEGATIVE_CASES) == 18
+    assert len({case.id for case in NEGATIVE_CASES}) == 18
+
+
+def test_every_check_has_a_failing_case() -> None:
+    covered = {case.check for case in NEGATIVE_CASES}
+    missing = [name for name in skill_checks.__all__ if name not in covered]
+    assert not missing, f"checks with no negative case: {missing}"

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
