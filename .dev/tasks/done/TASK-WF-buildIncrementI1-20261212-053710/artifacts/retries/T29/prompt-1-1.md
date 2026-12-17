59fd5fc9ee0d6f010b47022797a8d722130b190d
Review one task for spec compliance.

Task brief: ## Task 29: Create the command file and its test

Depends on: Task 28

Create `src/superclaude/commands/iteration-plan.md` of at most 100 lines in the section order of `src/superclaude/commands/coordinator.md`: frontmatter opening with `---`, Triggers (explicit only), Usage (`--config`, `--iteration`, `--resume`, `--refresh`, `--status`, `--take-over`, `--amend-config`; no `--wave`, no `--unattended`), Outputs, Boundaries with Will and Will Not bullets equal word for word to the skill's Will Do and Will Not Do (`[REQ 1.2]` with the DV6 and DV9 changes), `## Activation` (`> Skill sc:iteration-plan-protocol`, "Do NOT proceed with protocol execution using only this command file", naming both the installed copy of `sc-iteration-plan-protocol/SKILL.md` in the user-level skills folder and the project copy in the project's skills folder, as `src/superclaude/commands/coordinator.md` names its own two paths), `## STOP rules (checked after Activation)` (any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`: usage and stop with no write; started as a worker: `E-ITER-NOT-A-PERSON-SESSION`, no block), and Related Commands. Create `tests/commands/test_iteration_plan_command.py` modeled on `tests/commands/test_coordinator_command.py`.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py` passes: section order, size cap, both activation paths, boundaries equal to the skill's, and the usage stops.
- The command file has no protocol logic and names no branch, login or repository.

AC ids (source order):
T29.AC1: `uv run pytest tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py` passes: section order, size cap, both activation paths, boundaries equal to the skill's, and the usage stops.
T29.AC2: The command file has no protocol logic and names no branch, login or repository.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 59fd5fc9ee0d6f010b47022797a8d722130b190d
Diff against the start snapshot: diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
new file mode 100644
index 000000000..a87bbb612
--- /dev/null
+++ b/src/superclaude/commands/iteration-plan.md
@@ -0,0 +1,78 @@
+---
+name: iteration-plan
+version: "1.0.0"
+description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version stops at the approval brief and writes nothing to GitHub"
+category: workflow
+complexity: advanced
+mcp-servers: []
+personas: [architect]
+argument-hint: "[--config <path>] [--iteration \"<title>\"] | --resume <run-id> | --status <run-id>"
+---
+
+# /sc:iteration-plan: Plan the Next Iteration
+
+`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.
+
+This version builds waves 0 to 7, the plan review, the live check, the approval brief and the close. Waves 8, 11 and 12 and the refresh are not built, and nothing is written to GitHub.
+
+## Triggers
+
+Explicit only: a person types `/sc:iteration-plan`, or a coordinator session starts it on the person's recorded authorization. A wake file, an assignment or a message from another session is not a trigger.
+
+## Usage
+
+```text
+/sc:iteration-plan [--config <path>] [--iteration "<title>"]
+/sc:iteration-plan --resume <run-id> [--take-over] [--amend-config] [--refresh]
+/sc:iteration-plan --status <run-id>
+```
+
+`--config` names the team file (default: the install default). `--iteration` names the target iteration (default: the next one by start date). `--resume` continues a run at its first unfinished or stale wave; `--take-over` moves the run lock to this session; `--amend-config` loads an edited team file; `--refresh` is not built in this version. `--status` is read-only.
+
+## Outputs
+
+A run folder with a record, the plan files, the review ledgers and `approval-brief.md`. Every run file starts as a stub with all its headers. One result block is printed last, also after a stop.
+
+## Boundaries
+
+**Will:**
+- Read the team file and live GitHub, and record every fact in the run folder.
+- Start one `iterplan-worker` per job and read only the stub it filled.
+- Let the checker verbs, not the session, decide whether a wave ended.
+- Record every person's ruling as an appended row with their own words.
+- Build the approval brief from run files and show it with the plan code.
+- End each wait with one `DECISION NEEDED:` line.
+- Print the result block last on every stop.
+
+**Will Not:**
+- Write to GitHub, ClickUp or any board in this version.
+- Run an Orca command, a git write or a pull request command.
+- Edit a worker's stub, a script, a hook or the team file.
+- Approve a plan, set `Approved` or answer a wait in the person's place.
+- Start a worker for a wave whose preflight refused.
+- Name a person, repository, organization or branch in any file of the skill.
+- Run as a worker or read another session's run.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:iteration-plan-protocol
+
+Do NOT proceed with protocol execution using only this command file.
+The full behavioral specification is in `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout). The skill's waves run in order and each ref is read only when its wave starts.
+
+## STOP rules (checked after Activation)
+
+The skill is loaded first, so no output comes before it. Then:
+
+- Started as a worker: stop with `E-ITER-NOT-A-PERSON-SESSION`, print no block.
+- Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`: print the usage block and stop, with no write and no block.
+- An unknown run id: stop with `E-ITER-RUN-NOT-FOUND`.
+
+## Related Commands
+
+| Command | Difference |
+|---|---|
+| `/sc:coordinator` | Opens the session of one project that starts workers; this command plans an iteration and starts none of that |
+| `/sc:issue` | Claims or files one issue; this command plans many issues at once |
+| `/sc:closeout` | Settles one merged pull request; its not-done note is read here as carry-over |
diff --git a/tests/commands/test_iteration_plan_command.py b/tests/commands/test_iteration_plan_command.py
new file mode 100644
index 000000000..bf456edf6
--- /dev/null
+++ b/tests/commands/test_iteration_plan_command.py
@@ -0,0 +1,261 @@
+"""Static tests for the /sc:iteration-plan command file (design sections 3 and 13, rules R1, R5, R7, R8, R14, R22).
+
+Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
+so these tests read the command. Each check is a function of the command and skill text, so a negative test breaks one
+thing in a copy of the text and asserts that the same check raises.
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES
+
+ROOT = Path(__file__).resolve().parents[2]
+COMMAND = ROOT / "src/superclaude/commands/iteration-plan.md"
+SKILL = ROOT / "src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md"
+
+SECTIONS = [
+    "Triggers",
+    "Usage",
+    "Outputs",
+    "Boundaries",
+    "Activation",
+    "STOP rules (checked after Activation)",
+    "Related Commands",
+]
+USAGE_FLAGS = {"--config", "--iteration", "--resume", "--refresh", "--status", "--take-over", "--amend-config"}
+MAX_LINES = 100
+
+
+def _command() -> str:
+    return COMMAND.read_text(encoding="utf-8")
+
+
+def _skill() -> str:
+    return SKILL.read_text(encoding="utf-8")
+
+
+def _frontmatter(text: str) -> dict:
+    head = text.split("\n---\n", 1)[0]
+    assert head.startswith("---\n")
+    fields = {}
+    for line in head[4:].splitlines():
+        key, _, value = line.partition(":")
+        fields[key.strip()] = value.strip()
+    return fields
+
+
+def _bullets(text: str, start: str, end: str) -> list[str]:
+    block = text.split(start, 1)[1].split(end, 1)[0]
+    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]
+
+
+def _section(text: str, heading: str) -> str:
+    head = text.index(f"\n## {heading}\n") + 1
+    tail = text.find("\n## ", head)
+    return text[head : tail if tail != -1 else len(text)]
+
+
+# -- the checks --------------------------------------------------------------------
+
+
+def check_frontmatter(text: str) -> None:
+    assert text.startswith("---\n"), "the file must open with ---"
+    fields = _frontmatter(text)
+    assert fields["name"] == "iteration-plan"
+    assert fields["version"] and fields["description"]
+    assert fields["category"] == "workflow"
+    assert fields["complexity"]
+    assert "mcp-servers" in fields and "personas" in fields
+    assert fields["argument-hint"]
+
+
+def check_section_order(text: str) -> None:
+    headings = re.findall(r"^## (.+)$", text, re.M)
+    assert headings == SECTIONS, f"sections are {headings}"
+
+
+def check_activation(text: str) -> None:
+    assert "\n## Activation\n" in text, "the command has no Activation section"
+    activation = _section(text, "Activation")
+    assert "> Skill sc:iteration-plan-protocol" in activation
+    assert "Do NOT proceed with protocol execution using only this command file" in activation
+    assert "~/.claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation, "the installed path"
+    assert ".claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation.replace("~/.claude/skills/sc-iteration-plan-protocol/SKILL.md", ""), "the project path"
+
+
+def check_usage(text: str) -> None:
+    usage = _section(text, "Usage")
+    block = usage.split("```text", 1)[1].split("```", 1)[0]
+    assert re.findall(r"^/sc:iteration-plan\b", block, re.M), "usage lines start with the command"
+    assert set(re.findall(r"--[a-z-]+", block)) == USAGE_FLAGS, "the usage block names the seven flags and no other"
+    assert "--wave" not in text and "--unattended" not in text, "no --wave and no --unattended"
+
+
+def check_stop_rules_after_activation(text: str) -> None:
+    assert text.index("## Activation") < text.index("## STOP rules"), "the usage stop comes after Activation"
+    rules = _section(text, "STOP rules (checked after Activation)")
+    for needle in (
+        "E-ITER-NOT-A-PERSON-SESSION",
+        "print no block",
+        "Any other flag",
+        "`--refresh` or `--status` without a run id",
+        "`--resume` with `--config`",
+        "`--take-over` or `--amend-config` without `--resume`",
+        "usage block",
+        "no write",
+    ):
+        assert needle in rules, f"STOP rules lack: {needle}"
+
+
+def check_boundaries(command: str, skill: str) -> None:
+    will = _bullets(command, "**Will:**", "**Will Not:**")
+    will_not = _bullets(command, "**Will Not:**", "## Activation")
+    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
+    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
+    assert will and will_not
+    assert will == skill_will, "Will bullets differ from the skill's Will Do"
+    assert will_not == skill_will_not, "Will Not bullets differ from the skill's Will Not Do"
+
+
+def check_text_rules(text: str) -> None:
+    assert len(text.splitlines()) <= MAX_LINES, "more than 100 lines"
+    assert "src/superclaude/" not in text
+    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
+    assert "never a worker" in text
+    assert "Triggers" in text and "Explicit only" in _section(text, "Triggers")
+    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
+    assert not names.search(text), "a name of the deny list"
+    assert not re.search(r"`(?:%s)`|\borigin/\w+|--repo[ =]+[\w.-]+/[\w.-]+" % "|".join(DENY_BRANCHES), text), "a branch or repository literal"
+    assert not re.search(r"(?<![\w.-])\d{5}(?![\w.-])", text), "a run of five digits"
+
+
+# -- positive tests -----------------------------------------------------------------
+
+
+def test_frontmatter_fields():
+    check_frontmatter(_command())
+
+
+def test_the_sections_are_in_the_order_of_the_coordinator_command():
+    check_section_order(_command())
+
+
+def test_activation_names_the_skill_and_both_paths():
+    check_activation(_command())
+
+
+def test_usage_names_the_seven_flags_and_no_wave_or_unattended_flag():
+    check_usage(_command())
+
+
+def test_the_usage_stops_come_after_activation_and_name_every_case():
+    check_stop_rules_after_activation(_command())
+
+
+def test_boundaries_match_the_skill_will_do_and_will_not_do():
+    check_boundaries(_command(), _skill())
+
+
+def test_size_worker_rule_and_no_literal():
+    check_text_rules(_command())
+
+
+def test_the_trigger_allows_a_coordinator_on_recorded_authorization():
+    triggers = _section(_command(), "Triggers")
+    assert "on the person's recorded authorization" in triggers
+
+
+# -- negative tests: break one thing and the check raises -----------------------------
+
+
+def test_removing_the_activation_section_fails():
+    text = _command()
+    broken = text.split("## Activation", 1)[0] + "## STOP rules" + text.split("## STOP rules", 1)[1]
+    with pytest.raises(AssertionError):
+        check_activation(broken)
+
+
+def test_a_missing_project_path_fails_the_activation_check():
+    broken = _command().replace(" (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout)", "")
+    with pytest.raises(AssertionError, match="project path"):
+        check_activation(broken)
+
+
+def test_a_missing_installed_path_fails_the_activation_check():
+    broken = _command().replace("`~/.claude/skills/sc-iteration-plan-protocol/SKILL.md`", "`SKILL.md`")
+    with pytest.raises(AssertionError):
+        check_activation(broken)
+
+
+def test_swapped_sections_fail_the_order_check():
+    text = _command()
+    broken = text.replace("## Outputs", "## Usagex", 1)
+    with pytest.raises(AssertionError, match="sections are"):
+        check_section_order(broken)
+
+
+def test_changing_one_boundary_bullet_fails():
+    command = _command()
+    will = _bullets(command, "**Will:**", "**Will Not:**")
+    with pytest.raises(AssertionError, match="Will bullets"):
+        check_boundaries(command.replace(will[0], will[0] + " now", 1), _skill())
+    will_not = _bullets(command, "**Will Not:**", "## Activation")
+    with pytest.raises(AssertionError, match="Will Not bullets"):
+        check_boundaries(command.replace(will_not[-1], will_not[-1] + " now", 1), _skill())
+
+
+@pytest.mark.parametrize("flag", ["--wave 3", "--unattended"])
+def test_a_wave_or_unattended_flag_fails_the_usage_check(flag):
+    with pytest.raises(AssertionError):
+        check_usage(_command().replace("--status <run-id>\n```", f"--status <run-id> {flag}\n```", 1))
+
+
+def test_a_dropped_flag_fails_the_usage_check():
+    with pytest.raises(AssertionError, match="seven flags"):
+        check_usage(_command().replace(" [--amend-config]", "", 1))
+
+
+@pytest.mark.parametrize(
+    "case",
+    [
+        "`--refresh` or `--status` without a run id",
+        "`--resume` with `--config`",
+        "`--take-over` or `--amend-config` without `--resume`",
+        "E-ITER-NOT-A-PERSON-SESSION",
+    ],
+)
+def test_dropping_a_usage_stop_fails(case):
+    with pytest.raises(AssertionError, match="STOP rules lack"):
+        check_stop_rules_after_activation(_command().replace(case, "x", 1))
+
+
+def test_stop_rules_before_activation_fail():
+    text = _command()
+    head, tail = text.split("## Activation", 1)
+    stop = tail.split("## STOP rules", 1)[1].split("## Related Commands", 1)[0]
+    activation = tail.split("## STOP rules", 1)[0]
+    broken = head + "## STOP rules" + stop + "## Activation" + activation + "## Related Commands" + tail.split("## Related Commands", 1)[1]
+    with pytest.raises(AssertionError, match="after Activation"):
+        check_stop_rules_after_activation(broken)
+
+
+@pytest.mark.parametrize(
+    "extra",
+    ["\n## Unattended mode\n", "\nsrc/superclaude/skills/x\n", "\nAsk Clay first.\n", "\nUse `integration` as the base.\n", "\nrun with --repo some-org/some-repo\n", "\n" + "x\n" * 100],
+)
+def test_an_unattended_section_a_source_path_a_literal_or_a_long_file_fails(extra):
+    with pytest.raises(AssertionError):
+        check_text_rules(_command() + extra)
+
+
+def test_a_missing_never_a_worker_line_fails():
+    with pytest.raises(AssertionError):
+        check_text_rules(_command().replace("never a worker", "free to run as anything"))
+
+
+def test_a_frontmatter_that_does_not_open_with_dashes_fails():
+    with pytest.raises(AssertionError, match="open with"):
+        check_frontmatter(_command().replace("---\n", "--\n", 1))


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
