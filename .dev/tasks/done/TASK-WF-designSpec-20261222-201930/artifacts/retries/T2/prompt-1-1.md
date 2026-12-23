7882ec165399bd14c4d58a70475c2657fd6ec0f1
Review one task for spec compliance.

Task brief: ## Task 2: Create the four scaffold starter templates

Depends on: Task 1

Serves: REQ-17, REQ-27, REQ-28 (design step 2).

Create the folder `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/` with the four files `command.md`, `skill-body.md`, `ref.md` and `test_skill.py`. Their content is the text of Appendix A.1, A.2, A.3 and A.4 of `./source.md`, byte for byte, with exactly two changes. First, the `## Will Not Do` list of `skill-body.md` gains one line before the closing fill line: a generated skill never types a branch name in its installed text and names the branch role instead, read from `.github/branch-roles.conf` (the line must itself type no branch name). Second, nothing else changes; the test starter keeps its ten shared checks and its planted-defect tests. `skill-body.md` is not named `SKILL.md` on purpose (section 1, row 9). Placeholders are only `{{x}}`, `{{X}}` and `{{fill: <hint>}}`. The scaffold templates are starting points: they carry no size limit and the design may keep, change, drop or add parts.

Acceptance criteria:
- The four files exist under `templates/scaffold/`; `command.md` and `skill-body.md` begin with a `---` frontmatter line; none of the four begins with `Status: incomplete`.
- A diff of each file against its appendix text shows no difference except the one added Will Not Do line in `skill-body.md`; that line names no branch and holds no placeholder form other than the three allowed.
- Every `{{` in the four files is `{{x}}`, `{{X}}` or `{{fill: ...}}` (a Grep for `{{` not followed by `x}}`, `X}}` or `fill:` finds nothing).
- `scripts/ruff.sh format --check src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py` and `scripts/ruff.sh check` on the same file exit 0, because `src/` is formatted by CI.
- `uv run pytest tests/identity/test_no_typed_names.py -q` passes with the four files present.

AC ids: T2.AC1, T2.AC2, T2.AC3, T2.AC4, T2.AC5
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
Start sha: 7882ec165399bd14c4d58a70475c2657fd6ec0f1
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md
new file mode 100644
index 000000000..3f63694be
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md
@@ -0,0 +1,66 @@
+---
+name: {{x}}
+description: "{{fill: one sentence: what the command does, for whom, and the one result it ends with}}"
+category: workflow
+complexity: standard
+mcp-servers: []
+personas: []
+argument-hint: "{{fill: the arguments and every flag of the Options table, exactly as the Usage line writes them}}"
+---
+
+# /sc:{{x}}: {{fill: a short title of what the command does}}
+
+{{fill: one or two sentences: what the command does, who runs it, and the one result block it prints last}}
+
+## Triggers
+
+Explicit only: the user types `/sc:{{x}} ...`.
+
+## Usage
+
+```text
+/sc:{{x}} {{fill: the arguments and flags, the same as argument-hint}}
+```
+
+## Options
+
+| Argument | Required | Meaning |
+|---|---|---|
+| {{fill: `<argument>` or `--flag <value>`, one row per argument and per flag}} | {{fill: yes or no}} | {{fill: what it means, its default, and what it may not hold}} |
+
+## STOP rules (checked before Activation)
+
+Print the usage block and stop, with no write, for: {{fill: the command's own causes, for example a missing or malformed argument}}; an unknown flag; a flag with no value; a flag given twice that the Options table does not mark repeatable; a standalone `--unattended` token outside any quoted argument (this command has no unattended mode). Flag-like text inside a quoted argument is data, not a flag.
+
+## Examples
+
+```text
+/sc:{{x}} {{fill: a realistic first example}}
+/sc:{{x}} {{fill: a second example that uses a flag}}
+```
+
+## Outputs
+
+One result block, printed last and also after a stop of the skill; a usage stop prints only the usage block. {{fill: what the block holds, and every file the skill writes, by path}}
+
+## Boundaries
+
+**Will:** {{fill: the main actions in one line, as the skill's Will Do names them}}
+
+**Will Not:** {{fill: the main limits in one line, as the skill's Will Not Do names them}}
+
+The full lists are the skill's `## Will Do` and `## Will Not Do`; this section never adds an item they lack.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:{{x}}-protocol
+
+Do NOT proceed with protocol execution using only this command file.
+The full behavioral specification is in `~/.claude/skills/sc-{{x}}-protocol/SKILL.md` (the project `.claude/skills/sc-{{x}}-protocol/SKILL.md` copy in a dev checkout).
+
+## Related Commands
+
+| Command | Difference |
+|---|---|
+| {{fill: `/sc:<a nearby command>`, one row per command a person might confuse with this one}} | {{fill: what it does that this command does not}} |
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md
new file mode 100644
index 000000000..4f140fb03
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md
@@ -0,0 +1,22 @@
+Loaded in wave {{fill: wave number, or the numbers when several waves read this ref}} of `/sc:{{x}}`; read only then.
+
+{{fill: one or two sentences: what this wave does and why it is a wave of its own}}
+
+## Inputs
+
+- {{fill: each input, one per line: the file or value, and the wave or argument it comes from}}
+
+## Procedure
+
+1. {{fill: one step per line, in order; name the exact command, script, file or template each step uses}}
+2. {{fill: the next step; a step that writes a file first copies its template, then fills it in place}}
+
+A step that stops uses a code of the skill's `## Error handling` table and then prints the result block. A step that needs the person's answer ends that message with one line that starts exactly `DECISION NEEDED:`, followed by the question.
+
+## Output
+
+{{fill: the file this wave writes, by path, or the value it hands to the next wave}}
+
+## Ending check
+
+{{fill: the proof that the wave finished, in the same words as this wave's "Ends when" cell of the skill's `## Waves` table}}
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md
new file mode 100644
index 000000000..5355e3f09
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md
@@ -0,0 +1,96 @@
+---
+name: sc:{{x}}-protocol
+description: "{{fill: one or two sentences: what the skill does and when to use it}} Not for {{fill: the nearby requests it is not for, and the command to use instead}}."
+allowed-tools: "{{fill: the tool names its waves use, copied from a sibling skill, for example Read, Write, Edit, Bash}}"
+---
+
+# /sc:{{x}} protocol
+
+Runs only through `/sc:{{x}}` (`~/.claude/commands/sc/{{x}}.md`, or `.claude/commands/sc/{{x}}.md` in a dev checkout). The command has already checked the arguments and stopped on a bad line; this skill starts at wave 0.
+
+`<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-{{x}}-protocol/` when installed; the project `.claude/skills/sc-{{x}}-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.
+
+The `allowed-tools` list above pre-approves tools; it forbids nothing and is not a safety boundary. The rules below are what keep a run safe.
+
+{{fill: two to four sentences: what the skill does, its waves in one line, and the result it ends with}}
+
+## Files of this skill
+
+| Path (skill-relative) | Loaded or used |
+|---|---|
+| `refs/{{fill: ref file name}}.md` | {{fill: wave N only: what the session reads it for; one row per file of the folder}} |
+| `templates/{{fill: output template name}}.md` | {{fill: wave N: the stub of the file that wave writes; delete this row when no wave writes a file}} |
+
+Every output file starts as a copy of its template (stub first) and is filled in place.
+
+## Waves
+
+Run the waves in order. A wave starts only after the wave before it reached its "Ends when" state.
+
+| Wave | Name | Ref | Commands | Template | Ends when |
+|---|---|---|---|---|---|
+| 0 | Preflight | none | none | none | the arguments the command passed are read, {{fill: the skill's own checks, for example the checkout, the branch and the tools it needs}} pass, and nothing was written |
+| {{fill: wave number, from 1, one row per wave}} | {{fill: wave name}} | {{fill: `refs/<file>.md`, or none}} | {{fill: the commands or scripts it runs, or none}} | {{fill: `templates/<file>.md` when the wave writes a file, else none}} | {{fill: the proof that the wave finished, naming the file or value that shows it}} |
+
+Each ref is read only when the session reaches that wave.
+
+## Nesting
+
+{{fill: keep this section only when a wave calls another /sc: command; otherwise delete it, heading included}}
+
+| Callee | Wave | Exact call | On failure |
+|---|---|---|---|
+| {{fill: `/sc:<callee>`}} | {{fill: wave number}} | {{fill: the exact call, every flag written out}} | {{fill: stop with which code, or go on with which warning}} |
+
+Each callee is called the way its own file says, with one spelling per callee in the whole skill.
+
+## Result
+
+Print the result block last, also after a stop. It is the only summary: there is no second one. A usage stop of the command prints only the usage block and no result block.
+
+```yaml
+{{x}}:
+  status: complete | partial | stopped
+  stop: <code of the error table, or null>
+  {{fill: one key per line for each value the run reports, with its allowed values}}
+  warnings: [<W- code: one plain sentence>]
+```
+
+`stopped` means a code of the error table fired; the stop names the wave, the code and, in one plain sentence, what to fix before a rerun. {{fill: what complete and partial mean for this skill}}
+
+## Error handling
+
+Codes are `E-{{X}}-<NAME>` stops and `W-{{X}}-<NAME>` warnings; each code appears only in this table and where it is used. Every stop prints its code and one plain sentence, then the result block with `status: stopped`.
+
+| Code | When | What the session does |
+|---|---|---|
+| `E-{{X}}-{{fill: NAME}}` | {{fill: the wave and the condition}} | {{fill: stop before or after which write, and what the person fixes before a rerun}} |
+| `W-{{X}}-{{fill: NAME}}` | {{fill: the wave and the condition}} | {{fill: the warning sentence in the result; the run goes on}} |
+
+## Will Do
+
+- Run the waves in order and read each wave's ref only when the session reaches that wave.
+- Write each output file as a copy of its template first, then fill it in place.
+- Print the result block last, also after a stop.
+- {{fill: what the skill does, one line per action; the command's Will line names the same actions}}
+
+## Will Not Do
+
+- Write a file that its spec does not name; the files its waves write are named in `## Waves`.
+- Stage a `.claude/` path other than `.claude/settings.json`, or stage an ignored path with the force option.
+- Run a `gh` command that does not name its repository.
+- Print or write a secret.
+- Put a change code, a requirement id or a line-number pointer into another skill in shipped text.
+- Tell an agent to read another skill, command or agent through a source-tree path; name its installed path and its project `.claude/` twin instead.
+- Type a branch name in installed text; name the branch role instead, read from `.github/branch-roles.conf`.
+- {{fill: what the skill never does, one line per limit; the command's Will Not line names the same limits}}
+
+## Changing this skill
+
+1. Edit the section that owns the rule, in place. Never append a patch section, a second copy of a list or a lettered step such as 4b; renumber instead.
+2. A file added or removed: update `## Files of this skill` and the wave row that names it.
+3. A wave added: record what it does, its dependencies and its completion check. Include references, templates, scripts or other components as needed, and test the resulting behaviour.
+4. A code added: add its row to `## Error handling` and use it where its wave stops.
+5. A flag added: update Usage, Options and `argument-hint` together, and add a STOP rule when it takes a value.
+6. A line that spells out a git or `gh` write needs a row in the write-verb classification of the worker-contract test; reword it instead where possible.
+7. Run the skill's test file (named after the skill, in the repository's skill tests), which runs the shared skill checks, then `make sync-dev` and `make verify-sync`.
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py
new file mode 100644
index 000000000..17053e9c3
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py
@@ -0,0 +1,221 @@
+"""Static tests for the sc-{{x}}-protocol skill and its /sc:{{x}} command.
+
+Each test names the failure it prevents:
+
+- frontmatter: a SKILL.md that the installer or the lint cannot read (wrong name,
+  wrong folder, missing keys or a description that violates an enforced rule);
+- files table: a file of the skill that no row names, or a row whose file is gone;
+- links: a path or a heading link in the skill or the command that points at nothing;
+- waves: a missing completion condition or a broken dependency;
+- refs: an empty reference instead of usable instructions;
+- templates: a stub-first output template missing its required initial state;
+- codes: an error code used but not in the table, or a row that nothing uses;
+- text rules: a placeholder left in, a source-tree path, an installed skill path
+  without its project twin, or a gh command that does not name its repository;
+- pair: a command whose STOP rules, Activation line or flags disagree with the skill;
+- tests: a missing test file required by the design;
+- own behaviour: a STOP cause or an error row that the spec names and the text lost.
+
+Every check also has a planted-defect test: it copies the skill and the command to a
+temporary folder, breaks one thing and expects the same check to fail. Adapt fixtures
+and assertions to the approved design, not to incidental wording or starter sizes.
+Keep mandatory checks. Add local tests that exercise each new behaviour with real
+inputs and assert the expected output, including any new scripts. No test writes
+into the repository or uses the network.
+"""
+
+from __future__ import annotations
+
+import shutil
+from pathlib import Path
+
+import pytest
+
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
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-{{x}}-protocol"
+COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "{{x}}.md"
+SKILL_NAME = "sc:{{x}}-protocol"
+ERROR_PREFIX = "{{X}}"  # the code word of the E- stops and W- warnings
+
+# Select distinguishing text from this design for each STOP cause and error row.
+# These checks supplement, never replace, functional tests of the actual result.
+OWN_STOP_CAUSES = ("{{fill: a STOP cause of the command, as its STOP rules write it}}",)
+OWN_CODE_ROWS = {
+    "E-{{X}}-{{fill: NAME}}": "{{fill: a phrase its row of the error table holds}}",
+}
+
+
+def _section(path: Path, heading: str) -> str:
+    text = path.read_text(encoding="utf-8")
+    return text.split(heading, 1)[1].split("\n## ", 1)[0]
+
+
+# -- the shared checks on the real skill and command --------------------------------
+
+
+def test_frontmatter() -> None:
+    check_frontmatter(SKILL_DIR, SKILL_NAME)
+
+
+def test_files_table() -> None:
+    check_files_table(SKILL_DIR)
+
+
+def test_links() -> None:
+    check_links(SKILL_DIR, COMMAND)
+
+
+def test_waves() -> None:
+    check_waves(SKILL_DIR)
+
+
+def test_refs() -> None:
+    check_refs(SKILL_DIR)
+
+
+def test_templates() -> None:
+    check_templates(SKILL_DIR)
+
+
+def test_codes() -> None:
+    check_codes(SKILL_DIR, ERROR_PREFIX)
+
+
+def test_text_rules() -> None:
+    check_text_rules(SKILL_DIR, COMMAND)
+
+
+def test_pair() -> None:
+    check_pair(COMMAND, SKILL_DIR)
+
+
+def test_tests() -> None:
+    check_tests(REPO_ROOT, SKILL_DIR)
+
+
+# -- the skill's own behaviour --------------------------------------------------------
+
+
+@pytest.mark.parametrize("cause", OWN_STOP_CAUSES)
+def test_command_stops_on_its_own_cause(cause: str) -> None:
+    assert cause in _section(COMMAND, "## STOP rules")
+
+
+@pytest.mark.parametrize(("code", "phrase"), sorted(OWN_CODE_ROWS.items()))
+def test_own_code_row(code: str, phrase: str) -> None:
+    rows = _section(SKILL_DIR / "SKILL.md", "## Error handling").splitlines()
+    assert any(f"`{code}`" in row and phrase in row for row in rows), code
+
+
+# -- planted defects: break one thing in a copy and the same check fails --------------
+
+
+@pytest.fixture
+def copy(tmp_path: Path) -> tuple[Path, Path]:
+    skill = tmp_path / SKILL_DIR.name
+    shutil.copytree(SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__"))
+    command = tmp_path / COMMAND.name
+    shutil.copyfile(COMMAND, command)
+    return skill, command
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
+def test_a_wrong_name_fails_check_frontmatter(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    _replace(skill / "SKILL.md", f"name: {SKILL_NAME}", "name: sc:other-protocol")
+    with pytest.raises(AssertionError):
+        check_frontmatter(skill, SKILL_NAME)
+
+
+def test_an_unlisted_file_fails_check_files_table(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    (skill / "unlisted.md").write_text("not in the files table\n", encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_files_table(skill)
+
+
+def test_a_dangling_path_fails_check_links(copy: tuple[Path, Path]) -> None:
+    skill, command = copy
+    _append(skill / "SKILL.md", "Read `refs/missing.md` first.")
+    with pytest.raises(AssertionError):
+        check_links(skill, command)
+
+
+def test_a_missing_ending_fails_check_waves(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    path = skill / "SKILL.md"
+    waves = _section(path, "## Waves")
+    row = next(line for line in waves.splitlines() if line.lstrip().startswith("| 0 |"))
+    _replace(path, row, row.rsplit("|", 2)[0] + "| |")
+    with pytest.raises(AssertionError):
+        check_waves(skill)
+
+
+def test_an_empty_ref_fails_check_refs(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    (skill / "refs").mkdir(exist_ok=True)
+    (skill / "refs" / "empty.md").write_text("\n", encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_refs(skill)
+
+
+def test_a_template_that_is_not_stub_first_fails(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    runs = skill / "templates" / "run"
+    runs.mkdir(parents=True, exist_ok=True)
+    stub = "# No status line first\n\n## Part\n\n<!-- fill -->\n"
+    (runs / "broken.md").write_text(stub, encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_templates(skill)
+
+
+def test_an_unused_error_row_fails_check_codes(copy: tuple[Path, Path]) -> None:
+    skill, _ = copy
+    header = "| Code | When | What the session does |\n|---|---|---|\n"
+    row = f"| `E-{ERROR_PREFIX}-UNUSED` | never | nothing |\n"
+    _replace(skill / "SKILL.md", header, header + row)
+    with pytest.raises(AssertionError):
+        check_codes(skill, ERROR_PREFIX)
+
+
+def test_an_unscoped_gh_line_fails_check_text_rules(copy: tuple[Path, Path]) -> None:
+    skill, command = copy
+    # Joined at run time, so no scan of this file reads it as a real gh command.
+    _append(skill / "SKILL.md", "Then run gh" + " issue create --title done.")
+    with pytest.raises(AssertionError):
+        check_text_rules(skill, command)
+
+
+def test_a_second_skill_line_fails_check_pair(copy: tuple[Path, Path]) -> None:
+    skill, command = copy
+    _append(command, "> Skill sc:other-protocol")
+    with pytest.raises(AssertionError):
+        check_pair(command, skill)
+
+
+def test_a_missing_test_file_fails(copy: tuple[Path, Path], tmp_path: Path) -> None:
+    skill, _ = copy
+    with pytest.raises(AssertionError):
+        check_tests(tmp_path, skill)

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
