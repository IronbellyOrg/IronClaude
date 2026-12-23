079b792473be82f14e45b406f91d83da8271a1d1
Review one task for spec compliance.

Task brief: ## Task 3: Create the two run templates `intake.md` and `design-input.md`

Depends on: Task 2

Serves: REQ-05, REQ-13, REQ-16, REQ-18, REQ-24, REQ-35, REQ-45 (design step 3).

Covers: REQ-1572001

Create `src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md` and `design-input.md` from Appendix A.5 and A.6 of `./source.md`, byte for byte, with these changes. In `design-input.md`: the gates paragraph of `## What the spec must contain` uses the current tooling (`make sync-dev`; `make verify-sync`; `make lint`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; the targeted pytest line of the paragraph; `make test`), and the `## Registration list` table gains one row "Branch names in installed text | always | name the role, read it from `.github/branch-roles.conf` | `tests/identity/test_no_typed_names.py`". Both files keep `Status: incomplete` as the first line, the complete `## Starter template` section (identical in both files), the fifteen spec topics, the six issue topics line (layout, command and skill pairing, activation, references, tests, install sync) and the extension chain paragraph with the morning briefing example (a worked example for the Added requirement, labelled as an example only).

Acceptance criteria:
- Both files exist under `templates/run/`, begin with the exact line `Status: incomplete`, and end with their stub-first comment.
- The `## Starter template` sections of the two files are identical (a diff of the two sections prints nothing) and hold the four scaffold paths of Task 2.
- `design-input.md` lists the fifteen topics of `What the spec must contain` including `Template use` with Kept, Changed, Dropped and Added with a stable requirement reference per addition and a reasoned "Added: none", and holds the sentence that the same reference and reason go into Workflow tasks and measurable acceptance criteria; it names the design topics for layout, command and skill pairing, activation, references, tests and install sync, each with its home section.
- Every backticked repository path in `## Registration list` that contains a slash, no `<` and no space exists on disk once the plan is complete; at least ten such paths are found (checked by the G11 test of Task 15), and the list holds the new branch-role row.
- `uv run pytest tests/identity/test_no_typed_names.py -q` passes.

AC ids: T3.AC1, T3.AC2, T3.AC3, T3.AC4, T3.AC5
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
Start sha: 079b792473be82f14e45b406f91d83da8271a1d1
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/run/design-input.md b/src/superclaude/skills/sc-skill-creator-protocol/templates/run/design-input.md
new file mode 100644
index 000000000..fbe818063
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/run/design-input.md
@@ -0,0 +1,104 @@
+Status: incomplete
+
+# Design input for a new IronClaude skill
+
+## In plain words
+
+Background: <!-- fill -->
+What each answer does: No answer needed. Design reads this file and writes one component specification; nothing here waits for the person.
+Risks: <!-- fill -->
+
+## What to read
+
+<!-- fill -->
+
+| File | Path | What design takes from it |
+|---|---|---|
+| Brainstorm result | | requirements, gaps, reuse, proposed additions and departures, including reasons |
+| Intake | | original need, steps, evidence, test requests, open questions and complexity rating. Check the solution against these even if brainstorm missed something |
+
+## Starter template
+
+> Starter, not a ceiling. Capture the need first. Read the four starters below for proven patterns, then independently identify gaps, reuse and justified departures. Brainstorm proposes; design decides. Mandatory repository rules and owner instructions still apply. Record Kept, Changed, Dropped and Added with reasons. For each accepted addition link the original need, stable requirement reference, component or output, expected behaviour and functional check. Carry it through planning, review, implementation and verification. If nothing is missing, explain why; do not invent an addition.
+
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`
+
+The text rules every file of the new skill obeys are listed once, in `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md`.
+
+## Name and shape
+
+<!-- fill -->
+
+| Form | Value |
+|---|---|
+| Command | |
+| Skill folder | |
+| Skill name and Activation target | |
+| Code word | |
+| Shape | |
+| Complexity rating | |
+
+<!-- Copied from the Proposed name and shape and Complexity sections of the intake. The rating is for information only: design has no depth option. -->
+
+## What the spec must contain
+
+Write one component specification at `<run>/design/<x>-spec.md`, where `<run>` is this run folder and `<x>` the short name above. The spec stands alone: it points at no file of the run folder, carries no source pointer of the evidence, and words every case taken from the evidence as a reworded example. Specify the complete solution. Cover these topics, adapting the suggested organization to suit the need. Explain justified departures. Do not treat example names, counts, lengths or formatting as requirements. Keep the fields used by the run and all mandatory repository and owner rules.
+
+1. `In plain words`: Background, What each answer does, Risks; the pull request title and body are taken from it.
+2. `Shape`: a line that reads exactly `Shape: pair`, then the signals that decided it (state across turns, waves with refs, mechanical steps, nested calls, size). A spec without that line ends the run.
+3. `Name`: the command, the command file, the skill folder, the skill `name:` and the Activation line (`> Skill sc:<x>-protocol`), the code word if used, and the actual test paths (the starter example uses `tests/skills/test_<x>_protocol.py`).
+4. `Command`: the flags table, the STOP rules, and the fixed line "no `--unattended` in version 1".
+5. `Files of the new skill`: every file by path, purpose and use, including new components without a starter. Identify the starter or existing component used, if any. Consider references, output templates and scripts for repeatable work even if intake did not name them. Explain departures from convention. Keep enforced repository checks; starter sizes are not limits.
+6. `Waves`: explain the steps, dependencies, supporting references and completion checks. Use a table or another clear form, including prose.
+7. `Nesting`: callee, wave, exact call with every flag, and what happens on failure; or "none".
+8. `Error handling`: each `E-` and `W-` code, when it fires, and what the session does.
+9. `Will Do / Will Not Do`.
+10. `Tests`: shared checks, STOP and error cases, planted defects and local behavioural tests. For each accepted addition specify the input, action and observable result by requirement reference. Text matches or file existence alone do not prove behaviour.
+11. `Registration`: every item of the registration list below, one line each, marked "needed" or "not needed, because ...".
+12. `Verify`: the gates below, in order, as the last task of the plan. Include the functional results for the original need and each accepted addition in the existing evidence. Missing or failing results do not pass.
+13. `Evaluation`: the test requests and the regression cases, reworded, and the decisions still missing.
+14. `Template use`: use one table to explain which requirements the four starters cover. Account for the relevant parts of `command.md`, `skill-body.md`, `ref.md` and `test_skill.py` as Kept, Changed or Dropped with reasons. Record each Added part, even without a starter, with its stable requirement reference, original need, rationale, component or output, expected behaviour and functional test. Explain rejected proposals. If none are needed, record Added: none and why. Do not invent additions.
+15. `Open items`: each item of the open-items section below and how the spec settles it.
+
+Carry the same requirement reference and reason into Workflow tasks and measurable acceptance criteria. Workflow's existing Reflect review checks the plan against the spec for each addition and its test. Implement delivers the component and runs the test. Its evidence and final review must show that the result meets the original need. Missing coverage is not success.
+
+Example only: a morning briefing should not repeat a pull request reported by two sources. Added (`ADD-01`): a deduplication script and a functional test, neither supplied by the starters. The plan must connect the script to the briefing. Review checks that connection and the test. Verify that two reports of the same pull request produce one entry. Use the design's own stable references, not a required naming scheme.
+
+The six topics of the issue each have a home: layout in `Files of the new skill`; command and skill pairing in `Shape` and `Command`; activation in `Name` and `Command`; references in `Files of the new skill` and `Waves`; tests in `Tests`; install sync in `Verify`.
+
+Use the actual skill test paths in place of the sample path below, including tests for additions. Keep the repository checks. The gates of `Verify`, in this order: `make sync-dev`; `make verify-sync`; `make lint`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; `uv run pytest tests/skills/test_<x>_protocol.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_step_files.py tests/skills/test_turn_end_marker.py tests/skills/test_review_severity_rule.py tests/agents/test_tavily_tool_parity.py tests/recommend/test_routing_refresh.py tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_worker_contract.py -v`; `make test`. The plan's last task runs each gate and writes one line per gate (the exact command and its exit code) into the package's `artifacts/` folder. A skipped or blocked gate fails that task; a failure that was already there before the change is named apart from new failures and is never recorded as a pass. The `.claude/` output of `make sync-dev` is never staged.
+
+## Registration list
+
+Each item, its condition, where the edit goes and the test that fails when it is missed. The spec's `Registration` section marks each one "needed" or "not needed, because ...".
+
+| Item | Needed when | Where | Fails in |
+|---|---|---|---|
+| Skill folder | always | `src/superclaude/skills/sc-<x>-protocol/` | lint Checks 2, 8 and 9 (`make lint`) |
+| Command with one `## Activation` | always (a pair) | `src/superclaude/commands/<x>.md` | lint Checks 1 and 6 (`make lint`) |
+| Release-testing catalogue: `cmd:<x>` and `skill:sc-<x>-protocol` added to the `covers` cell, and their two paths to the `paths` cell, of one existing group row; never a new row | always | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` | `tests/skills/test_release_testing_coverage.py` (the group and cross-cutting row counts are pinned) |
+| One `#### cmd: <x>` and one `#### skill: sc-<x>-protocol` heading, each with Do, Expected result and Result, and both names on the file's `covers:` line | always | the step file that catalogue row names, under `docs/testing/release/` | `tests/skills/test_release_testing_coverage.py` |
+| `<x>` in `_POST_REFRESH_ADDITIONS` | always (a new command) | `tests/recommend/test_routing_refresh.py` | the same file |
+| A routing row, then a byte copy of the guide | when the command is a routed job (convention) | `src/superclaude/core/HOW-WE-WORK.md`, then `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | `tests/core/test_how_we_work_routing_table.py` (row shape); `tests/commands/test_routing_plugin_parity.py` (copy) |
+| `/sc:<x>` in `_OTHER_COMMANDS` | only for a row in the "Other commands" table | `tests/core/test_how_we_work_routing_table.py` | the same file |
+| An `UNATTENDED_EXPECT` entry | never in version 1 (the Command section fixes "no `--unattended` in version 1") | `tests/skills/test_worker_contract.py` | the same file |
+| A `WRITE_VERB_CLASSIFICATION` row | only when a line that spells out a git or `gh` write cannot be reworded | `tests/skills/test_worker_contract.py` | `test_every_write_verb_hit_is_classified` in the same file |
+| An A6 baseline line | never: give every `gh` line its repository instead | `docs/testing/release/a6-baseline.md` | `tests/skills/test_release_testing_baselines.py` |
+| Name rules: no retired command or skill name, no name starting `issue` (so no folder starting `sc-issue`) | always | the name itself | `tests/cli/test_install_retired_files.py`; `tests/cli/test_issue_body_templates.py` |
+| A `.gitignore` line for the skill's own run folder | only when its waves write a folder under `.dev/` that is never committed | `.gitignore` | none (soft) |
+| CHANGELOG entry whose heading starts `### New:` | always | `CHANGELOG.md`, under `## [Unreleased]` | release prep's heading check (`scripts/release_prep.py`), not CI |
+| User guide: a category-table row and a section | always (a new command; convention) | `docs/user-guide/commands.md` | none (soft) |
+| `NOTICE`, `LICENSE`, `PROVENANCE.md` | only when third-party text is adapted | the repository root and the skill folder | none (soft) |
+| Branch names in installed text | always | name the role, read it from `.github/branch-roles.conf` | `tests/identity/test_no_typed_names.py` |
+
+Not registries (do not edit them for a new skill): the baseline lists of `tests/unit/test_cli_install.py` (they only check that listed files exist); `pyproject.toml` packaging; hook and settings files; the level-table copy in `src/superclaude/core/CLAUDE.md` (only when the level table changes); a plugin copy of the skill (none is made).
+
+## Open items from brainstorm
+
+<!-- fill -->
+<!-- Each entry of brainstorm's unresolved_conflicts, one per line, and each open question the intake left; or "none". -->
+
+<!-- Stub first: copy this file, then fill one section at a time. The Starter template, What the spec must contain and Registration list sections are written in full: keep them word for word. Change the first line to "Status: complete" only after every other section is filled. -->
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md b/src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md
new file mode 100644
index 000000000..1e2712cc2
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md
@@ -0,0 +1,159 @@
+Status: incomplete
+
+# Intake for a new IronClaude skill
+
+## In plain words
+
+Background: <!-- fill -->
+What each answer does: <!-- fill -->
+Risks: <!-- fill -->
+
+## What it does
+
+<!-- fill -->
+<!-- Capture the original need before looking for a starter fit. What must a person be able to do? What result do they need, where and why? Include constraints and examples even when no starter has a place for them (intake question 1). -->
+
+## When to use it, and when not
+
+<!-- fill -->
+<!-- When it is used, and the nearby requests it is not for (intake question 2). -->
+
+## Starting point and sources
+
+<!-- fill -->
+<!-- The path (idea, or repeated work) and every source read: the visible turns of this chat and each file named with --from or in an intake answer, by path. With a single example, write "one example only" here as a risk. -->
+
+## Existing tools
+
+<!-- fill -->
+
+| Tool | File | What it covers |
+|---|---|---|
+
+<!-- From the routing table (without the creator's own row), the description line of every command, and at most three candidate files read in full. Brainstorm weighs them; the intake questions do not ask the person to choose. -->
+
+## Proposed name and shape
+
+<!-- fill -->
+
+| Form | Value |
+|---|---|
+| Command | `/sc:<x>` |
+| Command file | `src/superclaude/commands/<x>.md` |
+| Skill folder | `src/superclaude/skills/sc-<x>-protocol/` |
+| Skill name and Activation target | `sc:<x>-protocol` |
+| Code word | `E-<X>-<NAME>` stops, `W-<X>-<NAME>` warnings |
+| Name check | passed, or the reason it failed |
+
+| Signal | Command only | Pair | This skill |
+|---|---|---|---|
+| State across turns, resume | none | a ledger or proof files | |
+| Structure | one pass | waves, refs read per wave | |
+| Mechanical steps | none | a script where useful | |
+| Nested commands | none | named calls with flags and a failure rule | |
+| Size | fits a clear command | needs separate instructions or supporting files | |
+
+Shape: pair, or not a pair (the run then stops with the ordinary planning line).
+
+## Steps
+
+<!-- fill -->
+
+| # | Step | Tools or commands | Source | Class | Kind |
+|---|---|---|---|---|---|
+
+<!-- Source: a conversation turn or file:line. Class: observed step, reusable rule, one-off value, rejected attempt or uncertainty. Kind: mechanical (the same every time, a scripts/ candidate) or judged (needs reading or deciding). -->
+
+## Inputs
+
+<!-- fill -->
+<!-- Each input and its format; what changed between runs (a flag) and what stayed the same (a fixed step). -->
+
+## Outputs
+
+<!-- fill -->
+<!-- Each file or result the skill produces, by path, and who reads it. -->
+
+## Writes outward?
+
+<!-- fill -->
+
+| Kind | What | Where |
+|---|---|---|
+
+<!-- Repository files it changes, GitHub writes, other repositories or services. Write "none" when it writes nothing outward. -->
+
+## Corrections and failure cases
+
+<!-- fill -->
+<!-- Each correction the person made and each failure seen, with its source; the spec words them as regression cases. -->
+
+## Person decisions
+
+<!-- fill -->
+<!-- Each point where the new skill needs the person's answer, and the question it asks; that message ends with one line that starts DECISION NEEDED:. Write "none" when it needs no answer. -->
+
+## Checks at the end
+
+<!-- fill -->
+<!-- What the person checked at the end of a good run. Brainstorm: derive requirements from these outcomes, inputs and failures independently of the starter files. In the merged requirements identify reusable work, gaps, justified departures and necessary additions, with reasons and examples of how to check them. -->
+
+## Test requests
+
+<!-- fill -->
+
+| A request a person would type | What a good result looks like |
+|---|---|
+
+<!-- Two or three realistic requests (intake question 5). -->
+
+## Open questions and assumptions
+
+<!-- fill -->
+
+| Question | Asked in the intake batch | Answered | Answer, or the assumption brainstorm tests |
+|---|---|---|---|
+
+## Complexity
+
+<!-- fill -->
+
+Each signal is read from the sections named and scored 0, 1 or 2. A signal whose sections give only a range takes the score of the top of the range; a signal they leave unknown scores 1. Either way the Gap column says what was missing.
+
+| Signal | Read from | 0 | 1 | 2 | Value | Score | Gap |
+|---|---|---|---|---|---|---|---|
+| Steps or waves | Steps (numbered) | 1 to 3 | 4 to 6 | 7 or more | | | |
+| Mechanical steps that need a script | Steps (marked mechanical, named as a scripts/ candidate) | none | 1 or 2 | 3 or more | | | |
+| Nested calls to other `/sc:` commands | Steps, Writes outward? | none | 1 | 2 or more | | | |
+| Outward actions (push, pull request, GitHub post, another repository or service) | Writes outward? | none | one kind | two or more kinds | | | |
+| State across turns (resume files, a ledger, a pause for the person) | Steps, Person decisions | none | one of these | two or more | | | |
+| Files expected in the new skill (command, `SKILL.md`, refs, templates, scripts, tests) | Proposed name and shape, Steps | up to 5 | 6 to 12 | 13 or more | | | |
+| Product areas its runs change or read, by the area rule | Inputs, Outputs, Writes outward? | 0 or 1 | 2 or 3 | 4 or more | | | |
+
+Rule: add the seven scores (0 to 14). Simple: 0 to 4. Medium: 5 to 9. Complex: 10 to 14. Any outward action makes a Simple rating Medium.
+
+| Rating | Brainstorm | Workflow |
+|---|---|---|
+| Simple | `--depth quick` | `--depth quick` |
+| Medium | `--depth standard` | `--depth standard` |
+| Complex | `--depth deep` | `--depth deep` |
+
+Sum:
+Rating:
+Brainstorm depth:
+Workflow depth:
+
+The rating is made once, at the end of intake; a rerun reads these lines and never rates again.
+
+## Starter template
+
+> Starter, not a ceiling. Capture the need first. Read the four starters below for proven patterns, then independently identify gaps, reuse and justified departures. Brainstorm proposes; design decides. Mandatory repository rules and owner instructions still apply. Record Kept, Changed, Dropped and Added with reasons. For each accepted addition link the original need, stable requirement reference, component or output, expected behaviour and functional check. Carry it through planning, review, implementation and verification. If nothing is missing, explain why; do not invent an addition.
+
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`
+
+The text rules every file of the new skill obeys are listed once, in `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md`.
+
+<!-- Stub first: copy this file, then fill one section at a time. The Starter template section is written in full: keep it word for word. Change the first line to "Status: complete" only after every other section is filled, the intake questions are answered or recorded as open, and the Complexity lines hold the sum, the rating and both depths. -->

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
