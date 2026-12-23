d0cd13d385a4295f2c8c391bcf06e18db8572d7e
Review one task for spec compliance.

Task brief: ## Task 9: Write `refs/handoff.md`, the brainstorm and design handoffs

Depends on: Task 8

Serves: REQ-11, REQ-15, REQ-16, REQ-18, REQ-24, REQ-32, REQ-33, REQ-35, REQ-45 (design step 5, second ref).

Covers: REQ-1572001

Create `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md` (loads in waves 2 and 3). It holds: the brainstorm call and the design call with their exact forms and failure rules (section 2.3 rows for `/sc:brainstorm` and `/sc:design`, depth from the rating, no research or codebase flag, `--unattended` only on those callees, retry folders `<run>-<k>`); the filling of `design-input.md` from the intake and the merged requirements (including brainstorm `unresolved_conflicts` into `## Open items from brainstorm`); the wave 3 end checks in the order of section 2.2 (design contract, spec file, topic coverage, `Template use` accounting with Kept, Changed, Dropped and Added and a reasoned none, registration, `Shape: pair`, and the six issue topics each with a home: layout, command and skill pairing, activation, references, tests, install sync); the extension coverage rules and the morning briefing example of section 2.2 "From need to working result (REQ-45)" (intake captures the need, brainstorm finds gaps, reuse, departures and additions independently, design specifies the complete solution and records each addition by a stable reference, Workflow gives each addition a task and measurable acceptance criteria, Reflect compares plan and spec, Implement's evidence and final review show the actual result against the original need, missing coverage is `E-SKC-STEP-FAILED` at the responsible wave, a skipped review cannot establish coverage); the text rules table of section 7 with one added row "Installed text never types a branch name in any form: name the role and read it from `.github/branch-roles.conf`, or name the shared protected-branch list and read it from that source" (F1), checked by `tests/identity/test_no_typed_names.py`, which stays the check although it matches only some forms; the one line that `src/superclaude/templates/documents/skill_template.md` is not the template and is left untouched. Pause wording names the marker by its constant, never by its text.

Acceptance criteria:
- The file exists and holds the call forms of the two rows of section 2.3 exactly (brainstorm with `--depth <d2> --handoff none --unattended --output <run>/brainstorm/`, design with `--output` and `--unattended --report-dir`), no `--research`, `--codebase`, `--interactive` or fixed depth.
- It holds one check line per issue topic (layout, command and skill pairing, activation, references, tests, install sync) and the wave 3 end checks in the stated order, and the extension chain names each stage (intake, brainstorm, design, Workflow tasks and acceptance criteria, Reflect, Implement evidence, final functional result) with the stable-reference rule and the "Added: none" rule.
- The text rules table has the eleven rows of section 7 plus the branch-role row, and the file holds no `DECISION NEEDED:` text and no match of the repository's pause patterns.
- It types no branch name and no `{{` text; `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.

AC ids: T9.AC1, T9.AC2, T9.AC3, T9.AC4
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
Start sha: d0cd13d385a4295f2c8c391bcf06e18db8572d7e
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md b/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md
new file mode 100644
index 000000000..cf488115b
--- /dev/null
+++ b/src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md
@@ -0,0 +1,137 @@
+Loaded in waves 2 (Brainstorm) and 3 (Design) of `/sc:skill-creator`, and only then; read it when the session reaches wave 2 and keep it for wave 3.
+
+Waves 2 and 3 hand the captured need to two other commands and read back what they leave on disk. This file holds the two calls with their exact forms and failure rules, how `<run>/design-input.md` is filled, the checks that end wave 3, the rules that carry every addition no starter covers from intake to a working result, and the text rules every file of the creator and of a generated skill obeys. From the moment `intake.md` reads `Status: complete`, nothing in these waves asks the person anything: both callees run with `--unattended`, and a failure stops the run with a code instead.
+
+The handoffs carry the checkout paths of the four starter templates, which no wave writes from but which the design reads as starting points, not ceilings:
+
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
+- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`
+
+The installed copies are in `~/.claude/skills/sc-skill-creator-protocol/templates/scaffold/` (project copy `.claude/skills/sc-skill-creator-protocol/templates/scaffold/` in a dev checkout), used when the checkout copy is missing.
+
+## Inputs
+
+- Wave 2: `<run>/intake.md` (the `@` file of the brainstorm topic), its `Brainstorm depth:` line (written `<d2>` below) and the description as the command received it.
+- Wave 3: `<run>/intake.md`, the newest `merged-requirements.md` with its `return-contract.yaml` (read `unresolved_conflicts` there), and the stub `<run>/design-input.md`, a copy of `templates/run/design-input.md` made by the session (checkout copy first, installed copy second) and filled in place, one section at a time.
+- A callee folder is the newest of `<run>/<step>/`, `<run>/<step>-2/`, `<run>/<step>-3/` and so on. A retried call never reuses a folder: it goes into the next free `<run>/<step>-<k>/`.
+
+## Procedure
+
+### Wave 2: the brainstorm call
+
+Make this call, with `<d2>` taken unchanged from `intake.md` and nothing else added:
+
+```text
+Skill sc:brainstorm "<description> @<run>/intake.md" --depth <d2> --handoff none --unattended --output <run>/brainstorm/
+```
+
+- The depth always comes from the rating and is never typed by hand. The call carries no research flag, no codebase flag and nothing that makes brainstorm ask a question: brainstorm's own defaults apply, and under `--unattended` it never ends its turn on a question and writes its `return-contract.yaml` on every outcome.
+- Brainstorm refuses an output folder that already holds a `return-contract.yaml`. A retried call replaces `<run>/brainstorm/` with the next free `<run>/brainstorm-<k>/` in both the `--output` value and the report folder.
+- Brainstorm is called through its command entry, `Skill sc:brainstorm`, and nothing else.
+- Nothing in the topic tells brainstorm to follow a starter. The intake carries the whole need; brainstorm must find missing behaviour, reusable work, justified departures and additions on its own and put its findings and reasons into `merged-requirements.md`, also when no starter covers them.
+
+After the call, run:
+
+```bash
+bash <skill base>/scripts/creator.sh wave-check --run <run> --wave 2
+```
+
+`<skill base>` is the folder that holds this skill's `SKILL.md`. The verb prints exactly one line, and the session acts on it:
+
+| Line | Meaning | What the session does |
+|---|---|---|
+| `wave-check: ok 2` | brainstorm's `status: success` and `merged-requirements.md` is in the same folder | Apply the coverage meaning below, then go on to wave 3 |
+| `wave-check: warn 2 W-SKC-BRAINSTORM-PARTIAL ...` | `status: partial` (its proposals converged below the success bar) with `merged-requirements.md` | Put the warning into the result, carry every entry of the contract's `unresolved_conflicts` into `## Open items from brainstorm` of `design-input.md`, and go on |
+| `wave-check: refused 2 E-SKC-STEP-FAILED <status> ...` (exit 1) | `status: failed`, `status: dry-run`, any other value, no contract, or no `merged-requirements.md` | Stop with `E-SKC-STEP-FAILED` naming wave 2, brainstorm's `status` and its `reason`. A rerun calls brainstorm again in the next free folder |
+
+The script reads only mechanical proof fields. Before advancing on `ok` or `warn`, also on a rerun or a transfer, the session reads `merged-requirements.md` against `intake.md` and applies the extension rules below: findings that name gaps, reuse, departures and additions, each with its reason, or a stated reason why none is needed.
+
+### Wave 3: filling `design-input.md`
+
+1. **Copy the template.** On a first run copy `templates/run/design-input.md` to `<run>/design-input.md`. A rerun keeps the file when its first line reads `Status: complete`; otherwise the session fills it, keeping every section already filled.
+2. **Fill `## In plain words`.** Background and Risks come from the intake's own `In plain words` and from `merged-requirements.md`; the line "What each answer does" stays as the template has it. The pull request title and body of wave 7 are taken from this section of the spec, so write it so that a person who has not seen this run can follow it.
+3. **Fill `## What to read`.** Name the newest `merged-requirements.md` and `<run>/intake.md` in the table, and say in the paragraph above it which files design must treat as evidence. Design checks its solution against the intake even where brainstorm missed something.
+4. **Fill `## Name and shape`.** Copy the name, command file, skill folder, skill name and Activation target, code word, shape and complexity rating from the intake's `Proposed name and shape` and `Complexity` sections. The rating is for information only.
+5. **Fill `## Open items from brainstorm`.** One line per entry of the contract's `unresolved_conflicts`, one per open question the intake left unanswered, or `none`.
+6. **Keep three sections word for word:** `## Starter template`, `## What the spec must contain` and `## Registration list`. They are written in full in the template and are not filled in. The `## Starter template` section is the same in both run templates and says that the starters are not ceilings.
+7. **Set `Status: complete`** on the first line only after every other section is filled.
+
+Then make this call, with `<x>` the short name of the intake. A retried call uses the next free `<run>/design-<k>/` in both the `--output` path and the `--report-dir` value:
+
+```text
+Skill sc:design "<run>/design-input.md" --type component --format spec --output <run>/design/<x>-spec.md --unattended --report-dir <run>/design/
+```
+
+Design is called through its command entry, `Skill sc:design`; it is a command with no protocol skill of its own. It has no depth option, so none is passed. After the call, run `bash <skill base>/scripts/creator.sh wave-check --run <run> --wave 3`. `ok` means the mechanical proof is complete and the session still runs the end checks below; a refusal stops `E-SKC-STEP-FAILED` naming wave 3 and what failed, except that a spec with no `Shape: pair` line stops `E-SKC-NOT-A-PAIR`. A rerun calls design again in the next free folder.
+
+### The wave 3 end checks, in this order
+
+Run these on the newest design folder and its spec, also on a rerun. `wave-check --wave 3` reads the mechanical fields of these checks (the contract, the file, the topic headings, the `Template use` rows, the registration lines and the shape line); the session judges what they mean.
+
+1. **The design contract says `worker_status: succeeded`.** Any other value, or no contract, is a failed wave.
+2. **The spec file exists**, as `<x>-spec.md` in that folder (exactly one).
+3. **Topic coverage.** The spec covers the substance of the fifteen topics of `## What the spec must contain` in `design-input.md`, allowing extra components, sections and justified variations. The session cross-checks the spec against the intake and the merged requirements, not just file names.
+4. **`Template use` accounting.** Its table accounts for the four starters by requirement, with a reason for each Kept, Changed, Dropped and Added row. Each Added row has a stable requirement reference, the originating need, the rationale, the component or output, the expected behaviour and the functional test. When no addition is needed the section says `Added: none` and gives the reason, and the session confirms the need is covered by the existing or adapted parts. An addition that is invented to fill the table is a failure of the same size as a missing one.
+5. **Registration.** Every item of the registration list is marked "needed" or "not needed, because ...", with the branch-name row included.
+6. **The shape.** The `## Shape` section holds the line `Shape: pair`; if it does not, stop with `E-SKC-NOT-A-PAIR` and print the planning line given in `refs/capture.md`.
+7. **The six issue topics each have their home.** One check line each:
+   - layout: `Files of the new skill`
+   - command and skill pairing: `Shape` and `Command`
+   - activation: `Name` and `Command`
+   - references: `Files of the new skill` and `Waves`
+   - tests: `Tests`
+   - install sync: `Verify`
+
+Any other failure is `E-SKC-STEP-FAILED` naming wave 3 and the missing part.
+
+## From need to working result: the extension chain
+
+A starter is a starting point, not a ceiling. Only the mandatory repository checks and the owner's instructions bind a generated skill; everything else is the design's to decide and explain. Every accepted addition that no starter covers is carried by one stable requirement reference, with its originating need, its rationale, the component or output, the expected behaviour and its functional test. An existing reference of the design suffices; no prefix or numbering is prescribed. A reasoned `Added: none` is valid; nothing is invented, and no new routine pause, command, review loop, flag or report format comes with the chain.
+
+| Stage | Evidence required | Example: a morning briefing (illustrative reference `ADD-01`) |
+|---|---|---|
+| Intake | Capture the actual goal, inputs, outputs, constraints, failure examples and observable success before comparing with any starter | The same pull request can turn up in two reports. It should appear only once in the briefing |
+| Brainstorm | Independently identify missing behaviour, reusable work, justified departures and additions. Put the findings and reasons into the merged requirements, even when no starter covers them | The starters do not merge duplicate reports. Look for a reusable solution and propose a deduplication script and a test |
+| Design | Specify the whole solution. Record each accepted addition in `Template use` with its stable requirement reference, originating need and reason, component or output, expected behaviour and functional check, and carry it into the relevant files, tests and verification | Added: `ADD-01`. To avoid double counting, the briefing uses a deduplication script before rendering. Test two reports of the same pull request and expect one entry. Neither the script nor this test has a starter |
+| Workflow tasks and acceptance criteria, and Reflect | Workflow uses the spec as its source and gives each addition a task or task coverage with testable acceptance criteria, keeping the reference and the rationale. Workflow's existing Reflect comparison of source and plan checks for omissions or weakened behaviour, the test included. Check the final placed plan and the applicable review evidence after any repairs | The task connects the script to the briefing and includes the test. Its acceptance criteria require one entry from two reports. Review finds a plan that merely lists the script incomplete |
+| Implement evidence | Implement builds and tests what the criteria specify. Its task evidence and its final review show the actual result against the original need for each addition, not just the presence of files | Run the briefing locally with both reports. Record expected one and observed one in the task evidence |
+| Final functional result | Before publication, check that the intended component and its test are among the delivered files and that the functional result meets the original need | Two entries, a missing test or a script that the briefing never uses fails the verification |
+
+The example is an example only: use the design's own references, not this one. The session checks the meaning of these rules at the normal wave boundaries, also on a rerun and on a transfer to another session. The script reads mechanical proof fields only. A status, a heading, a repeated label or a passing structure test alone cannot prove coverage.
+
+- Workflow's normal review and repair path is used as it is. Its Reflect step is advisory: its status does not certify coverage and does not change Workflow's contract. A skipped review cannot establish the coverage of an addition.
+- For an addition, a missing plan, review coverage or functional evidence is an unmet handoff requirement even when a wave ends with `ok` or `warn`. Stop at the responsible wave with `E-SKC-STEP-FAILED`, naming the missing requirement and the missing evidence, before going on.
+- Recheck the saved evidence on every rerun. Never skip a gap, and never repeat finished work only because the session changed.
+- When no addition is needed, the spec explains why the existing or adapted parts cover the need, and the need is still verified at the end.
+
+## Text rules
+
+Written once, here. Every file of the creator and every file of a generated skill obeys these rules; the `## Starter template` section of both run templates points at this table.
+
+| Rule | Scan or check that fails otherwise |
+|---|---|
+| Avoid unnecessary matches of `WRITE_VERB_RE` in prose, fenced code, templates and scripts. Classify every required match, including additions. The creator has five classified lines (four git lines in `refs/submit.md` and the read-only lookup in `scripts/creator.sh`); this file names the pattern, never the verbs | `test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`, which reads every file under skills, commands and agents |
+| Every `gh` command names its repository, in prose, fenced code and scripts | `test_every_gh_line_is_repo_scoped_or_in_the_baseline` in `tests/skills/test_release_testing_baselines.py` for fenced and `.sh` lines; `check_text_rules` for prose; a `gh` call written as a Python argument list is caught by neither (known gap) |
+| Wording that pauses for a person has the sweep's ask-marker line (the `MARKER` constant of `superclaude.cli.sweep.asks`, which the scaffold `ref.md` spells out) within its window (the block plus the next 8 non-blank lines); no `EXEMPT` row is added. The creator's only pause is the intake batch of `refs/capture.md`; its stop lines are not a pause. In this file the row names the marker by that constant, never by its text, because the creator's own test allows the marker text only in `refs/capture.md` | `tests/skills/test_turn_end_marker.py` (reads every `.md` under skills and commands, fenced code included) |
+| No unresolved starter markers in delivered content. Intentional template syntax and literal braces are valid; the creator's `SKILL.md`, refs and command describe the placeholder forms in words and never spell them (only its `templates/` folder holds them) | `check_text_rules` |
+| No `src/superclaude/` path that tells an agent to read another primitive; name its installed path and its project `.claude/` twin. The creator names checkout paths under `src/` only for the files a run creates or edits, because it changes this repository's own source by design (the repository `CLAUDE.md`, "Allowed") | `check_text_rules` (keep the repository's maintainer and checkout exceptions); the repository `CLAUDE.md` rule |
+| Every `~/.claude/skills/<name>/` mention has its `.claude/skills/<name>/` twin on the same line | `check_text_rules` (through `_home_only_skill_lines`) |
+| A direct `mcp__auggie__` or `mcp__tavily__` tool name has its `mcp__litellm__` twin; a body names no Tavily tool its frontmatter does not declare | `tests/skills/test_mcp_proxy_names.py`; `tests/agents/test_tavily_tool_parity.py` |
+| Review-loop wording copies the canonical severity bullets and the cap of 3 fix cycles, and uses none of the banned phrases of the old rule | `tests/skills/test_review_severity_rule.py`, `tests/skills/test_review_old_rule_scan.py`, `tests/skills/test_review_prompt_overrides.py` |
+| A `model:` key, if any, is an alias | `tests/skills/test_model_alias_policy.py` |
+| No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file; name the file and the rule in words | review of the plan's tasks (no scan); the generated skill's Will Not Do |
+| Python files are `ruff format` clean | the CI lint job (`scripts/ruff.sh format --check src/ tests/`); `make lint` runs only the lint check, not the format check |
+| Installed text never types a branch name in any form: name the role and read it from `.github/branch-roles.conf`, or name the shared protected-branch list and read it from that source | `tests/identity/test_no_typed_names.py`, which stays the check although it matches only some forms |
+
+`src/superclaude/templates/documents/skill_template.md` is not the skill template: it describes a removed flow and is left untouched, so neither handoff points at it.
+
+## Output
+
+- Wave 2: a callee folder `<run>/brainstorm/` (or the next free `<run>/brainstorm-<k>/`) holding brainstorm's `return-contract.yaml` and `merged-requirements.md`, and the proof line of `wave-check --wave 2`.
+- Wave 3: `<run>/design-input.md` reading `Status: complete`, and a callee folder `<run>/design/` (or `<run>/design-<k>/`) holding `<x>-spec.md` and design's `return-contract.yaml`, and the proof line of `wave-check --wave 3`.
+
+## Ending check
+
+Wave 2 ends when `wave-check --wave 2` printed `ok` or `warn` and the session has read the merged requirements against the intake. Wave 3 ends when `<run>/design-input.md` reads `Status: complete`, `wave-check --wave 3` printed `ok`, and the end checks above all hold, including the accounting for each addition or the reasoned `Added: none`. A stop in either wave prints the three stop lines of `## Result` in `SKILL.md`: the failing wave and its code with one plain sentence, the run folder, and the one resume line `Resume: /sc:skill-creator <the same command line, exactly as typed>`. The run ends there and asks the person nothing.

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
