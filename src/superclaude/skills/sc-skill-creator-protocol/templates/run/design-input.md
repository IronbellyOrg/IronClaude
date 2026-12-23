Status: incomplete

# Design input for a new IronClaude skill

## In plain words

Background: <!-- fill -->
What each answer does: No answer needed. Design reads this file and writes one component specification; nothing here waits for the person.
Risks: <!-- fill -->

## What to read

<!-- fill -->

| File | Path | What design takes from it |
|---|---|---|
| Brainstorm result | | requirements, gaps, reuse, proposed additions and departures, including reasons |
| Intake | | original need, steps, evidence, test requests, open questions and complexity rating. Check the solution against these even if brainstorm missed something |

## Starter template

> Starter, not a ceiling. Capture the need first. Read the four starters below for proven patterns, then independently identify gaps, reuse and justified departures. Brainstorm proposes; design decides. Mandatory repository rules and owner instructions still apply. Record Kept, Changed, Dropped and Added with reasons. For each accepted addition link the original need, stable requirement reference, component or output, expected behaviour and functional check. Carry it through planning, review, implementation and verification. If nothing is missing, explain why; do not invent an addition.

- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/command.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/skill-body.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/ref.md`
- `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py`

The text rules every file of the new skill obeys are listed once, in `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md`.

## Name and shape

<!-- fill -->

| Form | Value |
|---|---|
| Command | |
| Skill folder | |
| Skill name and Activation target | |
| Code word | |
| Shape | |
| Complexity rating | |

<!-- Copied from the Proposed name and shape and Complexity sections of the intake. The rating is for information only: design has no depth option. -->

## What the spec must contain

Write one component specification at `<run>/design/<x>-spec.md`, where `<run>` is this run folder and `<x>` the short name above. The spec stands alone: it points at no file of the run folder, carries no source pointer of the evidence, and words every case taken from the evidence as a reworded example. Specify the complete solution. Cover these topics, adapting the suggested organization to suit the need. Explain justified departures. Do not treat example names, counts, lengths or formatting as requirements. Keep the fields used by the run and all mandatory repository and owner rules.

1. `In plain words`: Background, What each answer does, Risks; the pull request title and body are taken from it.
2. `Shape`: a line that reads exactly `Shape: pair`, then the signals that decided it (state across turns, waves with refs, mechanical steps, nested calls, size). A spec without that line ends the run.
3. `Name`: the command, the command file, the skill folder, the skill `name:` and the Activation line (`> Skill sc:<x>-protocol`), the code word if used, and the actual test paths (the starter example uses `tests/skills/test_<x>_protocol.py`).
4. `Command`: the flags table, the STOP rules, and the fixed line "no `--unattended` in version 1".
5. `Files of the new skill`: every file by path, purpose and use, including new components without a starter. Identify the starter or existing component used, if any. Consider references, output templates and scripts for repeatable work even if intake did not name them. Explain departures from convention. Keep enforced repository checks; starter sizes are not limits.
6. `Waves`: explain the steps, dependencies, supporting references and completion checks. Use a table or another clear form, including prose.
7. `Nesting`: callee, wave, exact call with every flag, and what happens on failure; or "none".
8. `Error handling`: each `E-` and `W-` code, when it fires, and what the session does.
9. `Will Do / Will Not Do`.
10. `Tests`: shared checks, STOP and error cases, planted defects and local behavioural tests. For each accepted addition specify the input, action and observable result by requirement reference. Text matches or file existence alone do not prove behaviour.
11. `Registration`: every item of the registration list below, one line each, marked "needed" or "not needed, because ...".
12. `Verify`: the gates below, in order, as the last task of the plan. Include the functional results for the original need and each accepted addition in the existing evidence. Missing or failing results do not pass.
13. `Evaluation`: the test requests and the regression cases, reworded, and the decisions still missing.
14. `Template use`: use one table to explain which requirements the four starters cover. Account for the relevant parts of `command.md`, `skill-body.md`, `ref.md` and `test_skill.py` as Kept, Changed or Dropped with reasons. Record each Added part, even without a starter, with its stable requirement reference, original need, rationale, component or output, expected behaviour and functional test. Explain rejected proposals. If none are needed, record Added: none and why. Do not invent additions.
15. `Open items`: each item of the open-items section below and how the spec settles it.

Carry the same requirement reference and reason into Workflow tasks and measurable acceptance criteria. Workflow's existing Reflect review checks the plan against the spec for each addition and its test. Implement delivers the component and runs the test. Its evidence and final review must show that the result meets the original need. Missing coverage is not success.

Example only: a morning briefing should not repeat a pull request reported by two sources. Added (`ADD-01`): a deduplication script and a functional test, neither supplied by the starters. The plan must connect the script to the briefing. Review checks that connection and the test. Verify that two reports of the same pull request produce one entry. Use the design's own stable references, not a required naming scheme.

The six topics of the issue each have a home: layout in `Files of the new skill`; command and skill pairing in `Shape` and `Command`; activation in `Name` and `Command`; references in `Files of the new skill` and `Waves`; tests in `Tests`; install sync in `Verify`.

Use the actual skill test paths in place of the sample path below, including tests for additions. Keep the repository checks. The gates of `Verify`, in this order: `make sync-dev`; `make verify-sync`; `make lint`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; `uv run pytest tests/skills/test_<x>_protocol.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_step_files.py tests/skills/test_turn_end_marker.py tests/skills/test_review_severity_rule.py tests/agents/test_tavily_tool_parity.py tests/recommend/test_routing_refresh.py tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_worker_contract.py -v`; `make test`. The plan's last task runs each gate and writes one line per gate (the exact command and its exit code) into the package's `artifacts/` folder. A skipped or blocked gate fails that task; a failure that was already there before the change is named apart from new failures and is never recorded as a pass. The `.claude/` output of `make sync-dev` is never staged.

## Registration list

Each item, its condition, where the edit goes and the test that fails when it is missed. The spec's `Registration` section marks each one "needed" or "not needed, because ...".

| Item | Needed when | Where | Fails in |
|---|---|---|---|
| Skill folder | always | `src/superclaude/skills/sc-<x>-protocol/` | lint Checks 2, 8 and 9 (`make lint`) |
| Command with one `## Activation` | always (a pair) | `src/superclaude/commands/<x>.md` | lint Checks 1 and 6 (`make lint`) |
| Release-testing catalogue: `cmd:<x>` and `skill:sc-<x>-protocol` added to the `covers` cell, and their two paths to the `paths` cell, of one existing group row; never a new row | always | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` | `tests/skills/test_release_testing_coverage.py` (the group and cross-cutting row counts are pinned) |
| One `#### cmd: <x>` and one `#### skill: sc-<x>-protocol` heading, each with Do, Expected result and Result, and both names on the file's `covers:` line | always | the step file that catalogue row names, under `docs/testing/release/` | `tests/skills/test_release_testing_coverage.py` |
| `<x>` in `_POST_REFRESH_ADDITIONS` | always (a new command) | `tests/recommend/test_routing_refresh.py` | the same file |
| A routing row, then a byte copy of the guide | when the command is a routed job (convention) | `src/superclaude/core/HOW-WE-WORK.md`, then `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | `tests/core/test_how_we_work_routing_table.py` (row shape); `tests/commands/test_routing_plugin_parity.py` (copy) |
| `/sc:<x>` in `_OTHER_COMMANDS` | only for a row in the "Other commands" table | `tests/core/test_how_we_work_routing_table.py` | the same file |
| An `UNATTENDED_EXPECT` entry | never in version 1 (the Command section fixes "no `--unattended` in version 1") | `tests/skills/test_worker_contract.py` | the same file |
| A `WRITE_VERB_CLASSIFICATION` row | only when a line that spells out a git or `gh` write cannot be reworded | `tests/skills/test_worker_contract.py` | `test_every_write_verb_hit_is_classified` in the same file |
| An A6 baseline line | never: give every `gh` line its repository instead | `docs/testing/release/a6-baseline.md` | `tests/skills/test_release_testing_baselines.py` |
| Name rules: no retired command or skill name, no name starting `issue` (so no folder starting `sc-issue`) | always | the name itself | `tests/cli/test_install_retired_files.py`; `tests/cli/test_issue_body_templates.py` |
| A `.gitignore` line for the skill's own run folder | only when its waves write a folder under `.dev/` that is never committed | `.gitignore` | none (soft) |
| CHANGELOG entry whose heading starts `### New:` | always | `CHANGELOG.md`, under `## [Unreleased]` | release prep's heading check (`scripts/release_prep.py`), not CI |
| User guide: a category-table row and a section | always (a new command; convention) | `docs/user-guide/commands.md` | none (soft) |
| `NOTICE`, `LICENSE`, `PROVENANCE.md` | only when third-party text is adapted | the repository root and the skill folder | none (soft) |
| Branch names in installed text | always | name the role, read it from `.github/branch-roles.conf` | `tests/identity/test_no_typed_names.py` |

Not registries (do not edit them for a new skill): the baseline lists of `tests/unit/test_cli_install.py` (they only check that listed files exist); `pyproject.toml` packaging; hook and settings files; the level-table copy in `src/superclaude/core/CLAUDE.md` (only when the level table changes); a plugin copy of the skill (none is made).

## Open items from brainstorm

<!-- fill -->
<!-- Each entry of brainstorm's unresolved_conflicts, one per line, and each open question the intake left; or "none". -->

<!-- Stub first: copy this file, then fill one section at a time. The Starter template, What the spec must contain and Registration list sections are written in full: keep them word for word. Change the first line to "Status: complete" only after every other section is filled. -->
