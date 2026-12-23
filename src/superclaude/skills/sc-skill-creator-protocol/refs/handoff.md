Loaded in waves 2 (Brainstorm) and 3 (Design) of `/sc:skill-creator`, and only then; read it when the session reaches wave 2 and keep it for wave 3.

Waves 2 and 3 hand the captured need to two other commands and read back what they leave on disk. This file holds the two calls with their exact forms and failure rules, how `<run>/design-input.md` is filled, the checks that end wave 3, the rules that carry every addition no starter covers from intake to a working result, and the text rules every file of the creator and of a generated skill obeys. From the moment `intake.md` reads `Status: complete`, nothing in these waves asks the person anything: both callees run with `--unattended`, and a failure stops the run with a code instead.

The handoffs carry the checkout paths of the four starter templates, which no wave writes from but which the design reads as starting points, not ceilings:

- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`

The installed copies are in `~/.claude/skills/sc-skill-creator-protocol/templates/scaffold/` (project copy `.claude/skills/sc-skill-creator-protocol/templates/scaffold/` in a dev checkout), used when the checkout copy is missing.

## Inputs

- Wave 2: `<run>/intake.md` (the `@` file of the brainstorm topic), its `Brainstorm depth:` line (written `<d2>` below) and the description as the command received it.
- Wave 3: `<run>/intake.md`, the newest `merged-requirements.md` with its `return-contract.yaml` (read `unresolved_conflicts` there), and the stub `<run>/design-input.md`, a copy of `templates/run/design-input.md` made by the session (checkout copy first, installed copy second) and filled in place, one section at a time.
- A callee folder is the newest of `<run>/<step>/`, `<run>/<step>-2/`, `<run>/<step>-3/` and so on. A retried call never reuses a folder: it goes into the next free `<run>/<step>-<k>/`.

## Procedure

### Wave 2: the brainstorm call

Make this call, with `<d2>` taken unchanged from `intake.md` and nothing else added:

```text
Skill sc:brainstorm "<description> @<run>/intake.md" --depth <d2> --handoff none --unattended --output <run>/brainstorm/
```

- The depth always comes from the rating and is never typed by hand. The call carries no research flag, no codebase flag and nothing that makes brainstorm ask a question: brainstorm's own defaults apply, and under `--unattended` it never ends its turn on a question and writes its `return-contract.yaml` on every outcome.
- Brainstorm refuses an output folder that already holds a `return-contract.yaml`. A retried call replaces `<run>/brainstorm/` with the next free `<run>/brainstorm-<k>/` in both the `--output` value and the report folder.
- Brainstorm is called through its command entry, `Skill sc:brainstorm`, and nothing else.
- Nothing in the topic tells brainstorm to follow a starter. The intake carries the whole need; brainstorm must find missing behaviour, reusable work, justified departures and additions on its own and put its findings and reasons into `merged-requirements.md`, also when no starter covers them.

After the call, run:

```bash
bash <skill base>/scripts/creator.sh wave-check --run <run> --wave 2
```

`<skill base>` is the folder that holds this skill's `SKILL.md`. The verb prints exactly one line, and the session acts on it:

| Line | Meaning | What the session does |
|---|---|---|
| `wave-check: ok 2` | brainstorm's `status: success` and `merged-requirements.md` is in the same folder | Apply the coverage meaning below, then go on to wave 3 |
| `wave-check: warn 2 W-SKC-BRAINSTORM-PARTIAL ...` | `status: partial` (its proposals converged below the success bar) with `merged-requirements.md` | Put the warning into the result, carry every entry of the contract's `unresolved_conflicts` into `## Open items from brainstorm` of `design-input.md`, and go on |
| `wave-check: refused 2 E-SKC-STEP-FAILED <status> ...` (exit 1) | `status: failed`, `status: dry-run`, any other value, no contract, or no `merged-requirements.md` | Stop with `E-SKC-STEP-FAILED` naming wave 2, brainstorm's `status` and its `reason`. A rerun calls brainstorm again in the next free folder |

The script reads only mechanical proof fields. Before advancing on `ok` or `warn`, also on a rerun or a transfer, the session reads `merged-requirements.md` against `intake.md` and applies the extension rules below: findings that name gaps, reuse, departures and additions, each with its reason, or a stated reason why none is needed.

### Wave 3: filling `design-input.md`

1. **Copy the template.** On a first run copy `templates/run/design-input.md` to `<run>/design-input.md`. A rerun keeps the file when its first line reads `Status: complete`; otherwise the session fills it, keeping every section already filled.
2. **Fill `## In plain words`.** Background and Risks come from the intake's own `In plain words` and from `merged-requirements.md`; the line "What each answer does" stays as the template has it. The pull request title and body of wave 7 are taken from this section of the spec, so write it so that a person who has not seen this run can follow it.
3. **Fill `## What to read`.** Name the newest `merged-requirements.md` and `<run>/intake.md` in the table, and say in the paragraph above it which files design must treat as evidence. Design checks its solution against the intake even where brainstorm missed something.
4. **Fill `## Name and shape`.** Copy the name, command file, skill folder, skill name and Activation target, code word, shape and complexity rating from the intake's `Proposed name and shape` and `Complexity` sections. The rating is for information only.
5. **Fill `## Open items from brainstorm`.** One line per entry of the contract's `unresolved_conflicts`, one per open question the intake left unanswered, or `none`.
6. **Keep three sections word for word:** `## Starter template`, `## What the spec must contain` and `## Registration list`. They are written in full in the template and are not filled in. The `## Starter template` section is the same in both run templates and says that the starters are not ceilings.
7. **Set `Status: complete`** on the first line only after every other section is filled.

Then make this call, with `<x>` the short name of the intake. A retried call uses the next free `<run>/design-<k>/` in both the `--output` path and the `--report-dir` value:

```text
Skill sc:design "<run>/design-input.md" --type component --format spec --output <run>/design/<x>-spec.md --unattended --report-dir <run>/design/
```

Design is called through its command entry, `Skill sc:design`; it is a command with no protocol skill of its own. It has no depth option, so none is passed. After the call, run `bash <skill base>/scripts/creator.sh wave-check --run <run> --wave 3`. `ok` means the mechanical proof is complete and the session still runs the end checks below; a refusal stops `E-SKC-STEP-FAILED` naming wave 3 and what failed, except that a spec with no `Shape: pair` line stops `E-SKC-NOT-A-PAIR`. A rerun calls design again in the next free folder.

### The wave 3 end checks, in this order

Run these on the newest design folder and its spec, also on a rerun. `wave-check --wave 3` reads the mechanical fields of these checks (the contract, the file, the topic headings, the `Template use` rows, the registration lines and the shape line); the session judges what they mean.

1. **The design contract says `worker_status: succeeded`.** Any other value, or no contract, is a failed wave.
2. **The spec file exists**, as `<x>-spec.md` in that folder (exactly one).
3. **Topic coverage.** The spec covers the substance of the fifteen topics of `## What the spec must contain` in `design-input.md`, allowing extra components, sections and justified variations. The session cross-checks the spec against the intake and the merged requirements, not just file names.
4. **`Template use` accounting.** Its table accounts for the four starters by requirement, with a reason for each Kept, Changed, Dropped and Added row. Each Added row has a stable requirement reference, the originating need, the rationale, the component or output, the expected behaviour and the functional test. When no addition is needed the section says `Added: none` and gives the reason, and the session confirms the need is covered by the existing or adapted parts. An addition that is invented to fill the table is a failure of the same size as a missing one.
5. **Registration.** Every item of the registration list is marked "needed" or "not needed, because ...", with the branch-name row included.
6. **The shape.** The `## Shape` section holds the line `Shape: pair`; if it does not, stop with `E-SKC-NOT-A-PAIR` and print the planning line given in `refs/capture.md`.
7. **The six issue topics each have their home.** One check line each:
   - layout: `Files of the new skill`
   - command and skill pairing: `Shape` and `Command`
   - activation: `Name` and `Command`
   - references: `Files of the new skill` and `Waves`
   - tests: `Tests`
   - install sync: `Verify`

Any other failure is `E-SKC-STEP-FAILED` naming wave 3 and the missing part.

## From need to working result: the extension chain

A starter is a starting point, not a ceiling. Only the mandatory repository checks and the owner's instructions bind a generated skill; everything else is the design's to decide and explain. Every accepted addition that no starter covers is carried by one stable requirement reference, with its originating need, its rationale, the component or output, the expected behaviour and its functional test. An existing reference of the design suffices; no prefix or numbering is prescribed. A reasoned `Added: none` is valid; nothing is invented, and no new routine pause, command, review loop, flag or report format comes with the chain.

| Stage | Evidence required | Example: a morning briefing (illustrative reference `ADD-01`) |
|---|---|---|
| Intake | Capture the actual goal, inputs, outputs, constraints, failure examples and observable success before comparing with any starter | The same pull request can turn up in two reports. It should appear only once in the briefing |
| Brainstorm | Independently identify missing behaviour, reusable work, justified departures and additions. Put the findings and reasons into the merged requirements, even when no starter covers them | The starters do not merge duplicate reports. Look for a reusable solution and propose a deduplication script and a test |
| Design | Specify the whole solution. Record each accepted addition in `Template use` with its stable requirement reference, originating need and reason, component or output, expected behaviour and functional check, and carry it into the relevant files, tests and verification | Added: `ADD-01`. To avoid double counting, the briefing uses a deduplication script before rendering. Test two reports of the same pull request and expect one entry. Neither the script nor this test has a starter |
| Workflow tasks and acceptance criteria, and Reflect | Workflow uses the spec as its source and gives each addition a task or task coverage with testable acceptance criteria, keeping the reference and the rationale. Workflow's existing Reflect comparison of source and plan checks for omissions or weakened behaviour, the test included. Check the final placed plan and the applicable review evidence after any repairs | The task connects the script to the briefing and includes the test. Its acceptance criteria require one entry from two reports. Review finds a plan that merely lists the script incomplete |
| Implement evidence | Implement builds and tests what the criteria specify. Its task evidence and its final review show the actual result against the original need for each addition, not just the presence of files | Run the briefing locally with both reports. Record expected one and observed one in the task evidence |
| Final functional result | Before publication, check that the intended component and its test are among the delivered files and that the functional result meets the original need | Two entries, a missing test or a script that the briefing never uses fails the verification |

The example is an example only: use the design's own references, not this one. The session checks the meaning of these rules at the normal wave boundaries, also on a rerun and on a transfer to another session. The script reads mechanical proof fields only. A status, a heading, a repeated label or a passing structure test alone cannot prove coverage.

- Workflow's normal review and repair path is used as it is. Its Reflect step is advisory: its status does not certify coverage and does not change Workflow's contract. A skipped review cannot establish the coverage of an addition.
- For an addition, a missing plan, review coverage or functional evidence is an unmet handoff requirement even when a wave ends with `ok` or `warn`. Stop at the responsible wave with `E-SKC-STEP-FAILED`, naming the missing requirement and the missing evidence, before going on.
- Recheck the saved evidence on every rerun. Never skip a gap, and never repeat finished work only because the session changed.
- When no addition is needed, the spec explains why the existing or adapted parts cover the need, and the need is still verified at the end.

## Text rules

Written once, here. Every file of the creator and every file of a generated skill obeys these rules; the `## Starter template` section of both run templates points at this table.

| Rule | Scan or check that fails otherwise |
|---|---|
| Avoid unnecessary matches of `WRITE_VERB_RE` in prose, fenced code, templates and scripts. Classify every required match, including additions. The creator has five classified lines (four git lines in `refs/submit.md` and the read-only lookup in `scripts/creator.sh`); this file names the pattern, never the verbs | `test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`, which reads every file under skills, commands and agents |
| Every `gh` command names its repository, in prose, fenced code and scripts | `test_every_gh_line_is_repo_scoped_or_in_the_baseline` in `tests/skills/test_release_testing_baselines.py` for fenced and `.sh` lines; `check_text_rules` for prose; a `gh` call written as a Python argument list is caught by neither (known gap) |
| Wording that pauses for a person has the sweep's ask-marker line (the `MARKER` constant of `superclaude.cli.sweep.asks`, which the scaffold `ref.md` spells out) within its window (the block plus the next 8 non-blank lines); no `EXEMPT` row is added. The creator's only pause is the intake batch of `refs/capture.md`; its stop lines are not a pause. In this file the row names the marker by that constant, never by its text, because the creator's own test allows the marker text only in `refs/capture.md` | `tests/skills/test_turn_end_marker.py` (reads every `.md` under skills and commands, fenced code included) |
| No unresolved starter markers in delivered content. Intentional template syntax and literal braces are valid; the creator's `SKILL.md`, refs and command describe the placeholder forms in words and never spell them (only its `templates/` folder holds them) | `check_text_rules` |
| No `src/superclaude/` path that tells an agent to read another primitive; name its installed path and its project `.claude/` twin. The creator names checkout paths under `src/` only for the files a run creates or edits, because it changes this repository's own source by design (the repository `CLAUDE.md`, "Allowed") | `check_text_rules` (keep the repository's maintainer and checkout exceptions); the repository `CLAUDE.md` rule |
| Every `~/.claude/skills/<name>/` mention has its `.claude/skills/<name>/` twin on the same line | `check_text_rules` (through `_home_only_skill_lines`) |
| A direct `mcp__auggie__` or `mcp__tavily__` tool name has its `mcp__litellm__` twin; a body names no Tavily tool its frontmatter does not declare | `tests/skills/test_mcp_proxy_names.py`; `tests/agents/test_tavily_tool_parity.py` |
| Review-loop wording copies the canonical severity bullets and the cap of 3 fix cycles, and uses none of the banned phrases of the old rule | `tests/skills/test_review_severity_rule.py`, `tests/skills/test_review_old_rule_scan.py`, `tests/skills/test_review_prompt_overrides.py` |
| A `model:` key, if any, is an alias | `tests/skills/test_model_alias_policy.py` |
| No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file; name the file and the rule in words | review of the plan's tasks (no scan); the generated skill's Will Not Do |
| Python files are `ruff format` clean | the CI lint job, which runs the format check of the repository's ruff wrapper script (the `format --check` form, on `src/` and `tests/`); `make lint` runs only the lint check, not the format check |
| Installed text never types a branch name in any form: name the role and read it from `.github/branch-roles.conf`, or name the shared protected-branch list and read it from that source | `tests/identity/test_no_typed_names.py`, which stays the check although it matches only some forms |

`src/superclaude/templates/documents/skill_template.md` is not the skill template: it describes a removed flow and is left untouched, so neither handoff points at it.

## Output

- Wave 2: a callee folder `<run>/brainstorm/` (or the next free `<run>/brainstorm-<k>/`) holding brainstorm's `return-contract.yaml` and `merged-requirements.md`, and the proof line of `wave-check --wave 2`.
- Wave 3: `<run>/design-input.md` reading `Status: complete`, and a callee folder `<run>/design/` (or `<run>/design-<k>/`) holding `<x>-spec.md` and design's `return-contract.yaml`, and the proof line of `wave-check --wave 3`.

## Ending check

Wave 2 ends when `wave-check --wave 2` printed `ok` or `warn` and the session has read the merged requirements against the intake. Wave 3 ends when `<run>/design-input.md` reads `Status: complete`, `wave-check --wave 3` printed `ok`, and the end checks above all hold, including the accounting for each addition or the reasoned `Added: none`. A stop in either wave prints the three stop lines of `## Result` in `SKILL.md`: the failing wave and its code with one plain sentence, the run folder, and the one resume line `Resume: /sc:skill-creator <the same command line, exactly as typed>`. The run ends there and asks the person nothing.
