419296c2b3ffa6d4a2d95d1a7df6830f5b8dd344
Review one task for spec compliance.

Task brief: ## Task 19: Add the routing row and the guide row, and refresh the plugin copy of the guide

Depends on: Task 18

Serves: REQ-36 (design step 10, first part; section 9 R1 to R3).

Edit `src/superclaude/core/HOW-WE-WORK.md`: insert one routing row `new-skill` (cells exactly as section 2.1 "Routing row" gives them: intent, level 3, steps, `-`, `yes`, section `3.13`, notes) in the routing table between the markers `<!-- routing-table:v1 -->` and `<!-- /routing-table -->`, after the row that starts `| tier-validation |`; and insert one table row `Create a new skill or command` in `### 3.13 Specialist deliverables and operations`, after the row that starts `| Tier-rule validation |`, with the three cells of section 9 R2. Neither row types a branch name. Then make `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` a byte copy of the edited guide, as it is byte identical today. Add the G13 test `test_routing_row` to `tests/skills/test_skill_creator_protocol.py` (the `new-skill` row has level 3, section 3.13 and `changes_files` yes, and the 3.13 row is present).

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/identity/test_no_typed_names.py -q` passes, and the new routing row has eight cells with level `3`, section `3.13` and `changes_files` `yes`.
- The edit adds exactly two lines to the guide and no other change (`git diff --stat` for the two guide files shows two insertions each).
- The new rows name `/sc:skill-creator` with its flags and say the person merges and that a worker hands off before an unauthorized step.

AC ids: T19.AC1, T19.AC2, T19.AC3, T19.AC4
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
Start sha: 419296c2b3ffa6d4a2d95d1a7df6830f5b8dd344
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 99cdac8b1..92841a19a 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -239,6 +239,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--fast` files and runs only the tests whose safety column is yes; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks nothing before it files (every issue is filed unassigned). It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, waits for pull requests instead of stopping, loops fixes (at most 2 cycles), files an issue for each Medium finding, then posts the record that `sc:release` checks, with GO when the verdict is PASS; the one stop for the owner is the escalation after two failed fix rounds. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
+| Create a new skill or command | `/sc:skill-creator "<what the skill should do>"` in an IronClaude checkout on a feature branch, from an idea or, with `--capture` or `--from <file>`, from work done by hand again and again. | A pull request on the fork with the new command and protocol skill, built from a checked plan through brainstorm, design, workflow and implement; the person merges. It stops before any write outside an IronClaude checkout. |
 
 If evaluation intent is ambiguous, ask whether the user wants a new suite or a supervised existing-suite run. If tasklist intent is ambiguous, distinguish a checked workflow plan from a plain checklist before selecting. A business review of a PRD, placeholder review of translations and a compile of existing code keep their specialized outcomes; a broken build instead needs diagnosis.
 
@@ -404,6 +405,7 @@ The `changes_files` column is not a zero-write promise: `yes` includes requested
 | release-boundary | assess release split versus intact release; explicit no-split or validated-proposal continuation | - | 1. `/sc:release-split <release-artifact>` with supplied controls<br>2. stop at neutral decision, generated release artifacts and fidelity evidence | - | no | 3.13 | artifact needs identifiable scope; preserve `/sc:release-split --output <dir> --depth <depth> --interactive --no-split --resume-from <validated proposal>` only as applicable, do not combine conflicting branches; no-split is valid, not a failure; no product execution or Git changes; Release 2 planning waits for real Release 1 validation |
 | post-release | bring a release's docs/install/deploy surface current; run by release prep before the merge, and alone it is the repair after a tag | - | 1. `/sc:post-release <existing release tag>` with supplied output<br>2. retain owned scan/consolidate/update/create/verify lifecycle and its approvals<br>3. stop at observed external-surface results and manifest | - | yes | 3.13 | keep exact tag and `/sc:post-release --output <dir>`; anchor evidence to tagged commit; prerequisite tag and consolidated-plan gate remain; real install/deploy validation can affect external state and needs separate outward-action approval; gaps/failing installs are reported, never fabricated success |
 | tier-validation | validate task-tier behavior against YAML expectations, not application coverage | - | 1. verify supplied YAML file/directory or advertised default suite exists<br>2. `/sc:validate-tests <verified target>` with supplied controls only when prerequisites exist<br>3. stop at classification result and requested report | - | no | 3.13, 3.14 | retain `/sc:validate-tests --verbose --summary --category <name> --stop-on-fail --report <path>` only as requested and without conflicting verbosity; advertised tests/sc-task default is absent here, so report missing prerequisite rather than invent a fixture/result; no code/config repairs or fabricated counts |
+| new-skill | create a new IronClaude skill or command, from an idea or from work done by hand again and again | 3 | 1. start in a dedicated clean checkout on a feature branch without unrelated commits; reserve it for the run through resume<br>2. `/sc:skill-creator "<what the skill should do>"`, adding `--capture` or `--from <file>` for repeated work; answer its one batch of intake questions; it then runs `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, the commit and push, and `/sc:pr-submit --monitor 3` with no pause<br>3. if it stops, fix the cause it names and run the same line again; it continues at the first unfinished step<br>4. review the pull request it opened; the person merges | - | yes | 3.13 | IronClaude checkout only; elsewhere it stops before any write. Ends in a pull request on the fork. A worker hands off before any unauthorized step; the authorized coordinator continues the same run. Not for editing an existing skill (use ordinary `/sc:workflow` planning) |
 
 <!-- /routing-table -->
 
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 99cdac8b1..92841a19a 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -239,6 +239,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--fast` files and runs only the tests whose safety column is yes; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks nothing before it files (every issue is filed unassigned). It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, waits for pull requests instead of stopping, loops fixes (at most 2 cycles), files an issue for each Medium finding, then posts the record that `sc:release` checks, with GO when the verdict is PASS; the one stop for the owner is the escalation after two failed fix rounds. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
+| Create a new skill or command | `/sc:skill-creator "<what the skill should do>"` in an IronClaude checkout on a feature branch, from an idea or, with `--capture` or `--from <file>`, from work done by hand again and again. | A pull request on the fork with the new command and protocol skill, built from a checked plan through brainstorm, design, workflow and implement; the person merges. It stops before any write outside an IronClaude checkout. |
 
 If evaluation intent is ambiguous, ask whether the user wants a new suite or a supervised existing-suite run. If tasklist intent is ambiguous, distinguish a checked workflow plan from a plain checklist before selecting. A business review of a PRD, placeholder review of translations and a compile of existing code keep their specialized outcomes; a broken build instead needs diagnosis.
 
@@ -404,6 +405,7 @@ The `changes_files` column is not a zero-write promise: `yes` includes requested
 | release-boundary | assess release split versus intact release; explicit no-split or validated-proposal continuation | - | 1. `/sc:release-split <release-artifact>` with supplied controls<br>2. stop at neutral decision, generated release artifacts and fidelity evidence | - | no | 3.13 | artifact needs identifiable scope; preserve `/sc:release-split --output <dir> --depth <depth> --interactive --no-split --resume-from <validated proposal>` only as applicable, do not combine conflicting branches; no-split is valid, not a failure; no product execution or Git changes; Release 2 planning waits for real Release 1 validation |
 | post-release | bring a release's docs/install/deploy surface current; run by release prep before the merge, and alone it is the repair after a tag | - | 1. `/sc:post-release <existing release tag>` with supplied output<br>2. retain owned scan/consolidate/update/create/verify lifecycle and its approvals<br>3. stop at observed external-surface results and manifest | - | yes | 3.13 | keep exact tag and `/sc:post-release --output <dir>`; anchor evidence to tagged commit; prerequisite tag and consolidated-plan gate remain; real install/deploy validation can affect external state and needs separate outward-action approval; gaps/failing installs are reported, never fabricated success |
 | tier-validation | validate task-tier behavior against YAML expectations, not application coverage | - | 1. verify supplied YAML file/directory or advertised default suite exists<br>2. `/sc:validate-tests <verified target>` with supplied controls only when prerequisites exist<br>3. stop at classification result and requested report | - | no | 3.13, 3.14 | retain `/sc:validate-tests --verbose --summary --category <name> --stop-on-fail --report <path>` only as requested and without conflicting verbosity; advertised tests/sc-task default is absent here, so report missing prerequisite rather than invent a fixture/result; no code/config repairs or fabricated counts |
+| new-skill | create a new IronClaude skill or command, from an idea or from work done by hand again and again | 3 | 1. start in a dedicated clean checkout on a feature branch without unrelated commits; reserve it for the run through resume<br>2. `/sc:skill-creator "<what the skill should do>"`, adding `--capture` or `--from <file>` for repeated work; answer its one batch of intake questions; it then runs `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, the commit and push, and `/sc:pr-submit --monitor 3` with no pause<br>3. if it stops, fix the cause it names and run the same line again; it continues at the first unfinished step<br>4. review the pull request it opened; the person merges | - | yes | 3.13 | IronClaude checkout only; elsewhere it stops before any write. Ends in a pull request on the fork. A worker hands off before any unauthorized step; the authorized coordinator continues the same run. Not for editing an existing skill (use ordinary `/sc:workflow` planning) |
 
 <!-- /routing-table -->
 
diff --git a/tests/skills/test_skill_creator_protocol.py b/tests/skills/test_skill_creator_protocol.py
index 60ff7187b..ff178bbae 100644
--- a/tests/skills/test_skill_creator_protocol.py
+++ b/tests/skills/test_skill_creator_protocol.py
@@ -2398,6 +2398,95 @@ def test_handoff_ref_text_rules() -> None:
     assert "Written once, here." in _read(HANDOFF)
 
 
+GUIDE = REPO_ROOT / "src" / "superclaude" / "core" / "HOW-WE-WORK.md"
+GUIDE_PLUGIN_COPY = (
+    REPO_ROOT / "plugins" / "superclaude" / "skills" / "sc-recommend" / "refs"
+)
+ROUTING_STEP_TOKENS = (
+    "`/sc:skill-creator",
+    "`--capture`",
+    "`--from <file>`",
+    "`/sc:brainstorm`",
+    "`/sc:design`",
+    "`/sc:workflow`",
+    "`/sc:implement`",
+    "`/sc:pr-submit --monitor 3`",
+    "the person merges",
+)
+ROUTING_NOTES = (
+    "IronClaude checkout only; elsewhere it stops before any write.",
+    "Ends in a pull request on the fork.",
+    "A worker hands off before any unauthorized step; "
+    "the authorized coordinator continues the same run.",
+    "Not for editing an existing skill (use ordinary `/sc:workflow` planning)",
+)
+
+
+def _guide_cells(line: str) -> list[str]:
+    return [cell.strip() for cell in line.strip().strip("|").split("|")]
+
+
+def test_routing_row() -> None:
+    guide = GUIDE.read_text(encoding="utf-8")
+    # the plugin copy of the guide is a byte copy of the installed source
+    assert (GUIDE_PLUGIN_COPY / GUIDE.name).read_bytes() == GUIDE.read_bytes()
+    begin, end = "<!-- routing-table:v1 -->", "<!-- /routing-table -->"
+    block = guide[guide.index(begin) : guide.index(end)]
+    lines = [ln for ln in block.splitlines() if ln.startswith("| new-skill |")]
+    assert len(lines) == 1, "the routing table needs exactly one new-skill row"
+    cells = _guide_cells(lines[0])
+    assert len(cells) == 8
+    row = dict(
+        zip(
+            [
+                "id",
+                "intent",
+                "level",
+                "steps",
+                "mandatory_flags",
+                "changes_files",
+                "section",
+                "notes",
+            ],
+            cells,
+            strict=True,
+        )
+    )
+    assert row["level"] == "3"
+    assert row["section"] == "3.13"
+    assert row["changes_files"] == "yes"
+    assert row["mandatory_flags"] == "-"
+    assert row["intent"] == (
+        "create a new IronClaude skill or command, "
+        "from an idea or from work done by hand again and again"
+    )
+    steps = row["steps"].split("<br>")
+    assert [s[:3] for s in steps] == ["1. ", "2. ", "3. ", "4. "]
+    for token in ROUTING_STEP_TOKENS:
+        assert token in row["steps"], f"the steps cell lacks {token}"
+    for sentence in ROUTING_NOTES:
+        assert sentence in row["notes"], f"the notes cell lacks {sentence!r}"
+    # the row sits after the tier-validation row, as the last row of the table
+    table_rows = [ln for ln in block.splitlines() if ln.startswith("| ")]
+    assert table_rows[-1] == lines[0]
+    assert table_rows[-2].startswith("| tier-validation |")
+    # the 3.13 table row: three cells, after the tier-rule validation row
+    section = guide[guide.index("### 3.13 Specialist deliverables and operations") :]
+    section_rows = [ln for ln in section.splitlines() if ln.startswith("| ")]
+    index = next(
+        i
+        for i, ln in enumerate(section_rows)
+        if ln.startswith("| Create a new skill or command |")
+    )
+    assert section_rows[index - 1].startswith("| Tier-rule validation |")
+    cells = _guide_cells(section_rows[index])
+    assert len(cells) == 3
+    assert "`/sc:skill-creator" in cells[1]
+    assert "`--capture`" in cells[1] and "`--from <file>`" in cells[1]
+    assert "the person merges" in cells[2]
+    assert "stops before any write outside an IronClaude checkout" in cells[2]
+
+
 def test_no_plugin_copy_and_old_template_untouched() -> None:
     assert not (
         REPO_ROOT / "plugins" / "superclaude" / "skills" / CREATOR_DIR.name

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
