---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-222717
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Rewrite the developer guide for commands, skills and agents, with checks that keep it true

Source: ./source.md
Goal: The developer guide docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md is rewritten section by section from live source files and the Claude Code documentation; a block of 19 checks in tests/docs/test_post_release_docs.py fails against the old guide and passes against the new one; an evidence ledger in ./artifacts/guide-evidence.md records what was read for each statement.

## Constraints

- Files that may change: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md (called "the guide"), tests/docs/test_post_release_docs.py (the only file that receives new tests), and files under this package's ./artifacts/. tests/skills/test_closeout_protocol.py is read and kept passing but not edited. A task that needs any other repo file stops and asks first; no task edits documentation-index.md, orchestration-cli-internals.md, README.md, a command, a skill, an agent or WORKER-CONTRACT.md.
- Neither pinned test is edited: test_developer_guide_never_as_worker_list_names_post_release (tests/docs/test_post_release_docs.py:101) and test_developer_guide_names_closeout_on_the_never_as_worker_list (tests/skills/test_closeout_protocol.py:4296). The guide keeps exactly one physical line starting with `- The never-as-worker list (`; it holds `/sc:agent`, `/sc:closeout`, `/sc:post-release` and `/sc:iteration-plan` in backticks. No other line, inside or outside a code fence, starts with that text, and no other line holds the phrase "never-as-worker list" together with `/sc:agent` unless it also holds `/sc:closeout`.
- The five anchored headings keep their exact text: `## 3. Commands Deep Dive`, `## 4. Agents Deep Dive`, `## 5. Skills Deep Dive`, `### 7.7 Orca Orchestration: Commands as Workers`, `## 8. Development Workflow`. Subsection numbers 3.1 to 3.6, 4.1 to 4.4 and 7.7 keep their numbers; section 9 numbers may move.
- The guide teaches rules and points at real files. Its running text carries no count of source files (commands, skills, agents, converted commands, templates, functions, hook scripts, phase commands), no version or tag fact base, and no size range that claims to describe all files. A number stays only as a rule quoted with its source (for example the 4-minute limit of rule WC-10, cited by rule id and section heading of WORKER-CONTRACT.md, never by line number) or as Claude Code's 500-line advice for SKILL.md with its documentation link and fetch date.
- Every fenced example in the guide has a label: the first word of the fence info string stays the language (`markdown`, `yaml`, `bash`, `text`) and the second word is the label `command`, `skill`, `agent`, `ref` or `plain`. A four-backtick fence opening with `markdown command` is an example. A block with `---` frontmatter and no label fails the checks.
- Every new test function in tests/docs/test_post_release_docs.py is named with the prefix `test_guide_`, so `-k test_guide_` selects exactly the block. The file already defines `_guide(heading)` (line 119, used by six tests), so the new text helper is named `_guide_text` and reads the module global `ROOT` at call time, because a test at line 198 replaces `ROOT` with monkeypatch. Source files read by the new tests are located with a new constant `REPO = Path(__file__).resolve().parents[2]`, never through `ROOT`, so that `POST_RELEASE_DOCS_ROOT=<folder>` can point the block at a saved copy of the old guide.
- Checking whole-guide tests during the rewrite: every `test_guide_` function reads the whole guide, so a task's criterion is judged by the failure output, which prints heading, line number and matched text through `_hits_message` and must name no hit under that task's headings. The first full pass of each function is where its last old hit goes: size ranges and old wrong sentences in the section 9 task, drift counts in the section 8 task, inline repo paths in the section 10 task, example labels and the table of contents in the appendices task. Every section task ends with a re-read of its ledger rows by a reader who did not write the section.
- Authority: real files under src/superclaude/ (commands, skills, agents, core), the tests, the Makefile and pyproject.toml decide repository conventions; the Claude Code pages https://code.claude.com/docs/en/skills and https://code.claude.com/docs/en/sub-agents decide what Claude Code does. Each section is written from the live source, not from the old guide text. Where the two sources disagree the guide says so and names both.
- Paths in installed-primitive examples never start with `src/superclaude/`; they use `~/.claude/skills/<name>/SKILL.md`, `~/.claude/agents/<name>.md`, `~/.claude/commands/sc/<name>.md` and the project dev copy of the same folders.
- Evidence ledger: ./artifacts/guide-evidence.md has three parts: a claim ledger (columns: guide heading, short quote, claim class, evidence, verifier, result), a corrections table, and a run log. Claim classes: A counts and value sets, B rules a test pins, C Claude Code behaviour, D repository paths, E commands and make targets, F worker-contract rules. Result is `OK`, `FIXED` or `REMOVED`. Evidence is a file and line, the exact read-only command with its output, or a documentation URL with the quoted sentence and fetch date. The first lines state the counting rule: README.md and `__init__.py` are excluded and a skill is a folder that holds a SKILL.md. The ledger is never linked from the guide.
- No task commits, pushes or stages. A later step of the launch makes the commit. Nothing under the gitignored dev copy folder of the commands, skills and agents is ever staged; that copy is refreshed only by `make sync-dev`.
- The branch is behind origin/integration; the rebase happens at submit time. Counts recorded in the ledger are re-run if the base moves.

## Phase 1: Test block and baseline

## Task 1: Save the old guide and add the test helpers

Create ./artifacts/guide-evidence.md with the counting rule on its first lines, the three part headings, and a run-log entry holding the output of `git rev-parse HEAD`. Save the old guide: make a folder with `mktemp -d`, create docs/developer-guide/ inside it and write the output of `git show HEAD:docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` to the same relative path; record the folder name in the run log. Then change tests/docs/test_post_release_docs.py by adding lines only: one `import yaml` line in the import block at the top of the file (ruff E402 allows no import after code), and, at the end of the file after its last existing test (`test_the_changelog_entry_names_the_right_owner_of_the_stop_codes`), the constants `REPO` and `GUIDE` (the guide's repo-relative path), the helpers `_guide_text() -> str` (reads `ROOT / GUIDE` at call time), `_fenced_blocks(text)` (returns each fenced block with its language word, label word, body, start line and the heading it sits under; handles three- and four-backtick fences, and a three-backtick block inside a four-backtick block stays inside it), `_frontmatter(body)` (takes the text between the first two `---` lines, replaces each `<placeholder>` token with a plain string and calls `yaml.safe_load`; raises on malformed input; pyyaml is declared at pyproject.toml:38) `_prose_lines(text)` (returns the line number, the nearest heading of any level (`#` to `###`) each line sits under and the text of every line outside fences (R1:F1); a `##` line inside a fence is never taken as a heading) and `_hits_message(hits)` (formats each hit as heading, line number and matched text, so that every whole-guide test names where it failed). Add `test_guide_example_extraction_handles_boundaries`, which feeds in-memory Markdown with no example, one example, an empty frontmatter map, a missing closing `---`, a four-backtick fence holding a three-backtick block, and a `## ` line inside a fence followed by a prose line, to those helpers; the zero-example case must report a failure for a required kind, the one-example case must pass, and the prose line after the fenced `## ` line keeps the real heading above the fence.

Covers: REQ-1582003

Acceptance criteria:
- tests/docs/test_post_release_docs.py gains the `import yaml` line, the constants, the five helpers and `test_guide_example_extraction_handles_boundaries`; `git diff` shows only added lines in that file and none of the existing functions, `ROOT`, `DASHES` or `_the_one_line_starting` changed; `uv run ruff check tests/docs/test_post_release_docs.py` passes.
- `uv run pytest tests/docs/test_post_release_docs.py -q` passes, including the new boundary test and all pre-existing tests.
- ./artifacts/guide-evidence.md exists with the counting rule, the three part headings and a run-log entry that names the `git rev-parse HEAD` value and the folder that holds the saved old guide; `diff` of the saved copy against the working guide shows no difference at this point.

## Task 2: Add the structure and pinned-line tests

Depends on: Task 1

In tests/docs/test_post_release_docs.py add four functions that use the helpers of Task 1. `test_guide_inbound_anchors_still_resolve` asserts the five headings of the Constraints exist with exactly that text. `test_guide_toc_targets_exist` asserts every link in the guide's table of contents points to a heading that exists (GitHub heading slugs) and that every `## N.` heading and every appendix heading has a table-of-contents entry. `test_guide_never_as_worker_line_matches_the_contract` reads `REPO / "src/superclaude/core/WORKER-CONTRACT.md"`, takes its line starting `- **Never-as-worker list**`, cuts it at the sentence `These are never dispatched as workers`, and asserts (a) every `/sc:` name in the cut part appears on the guide's one `- The never-as-worker list (` line and (b) every `/sc:` name on the guide line appears somewhere on the whole contract line; it does not compare whole lines, because the contract line later names `/sc:pr-submit --monitor 3` and an unquoted `/sc:implement`. `test_guide_never_as_worker_phrase_rules_hold` asserts, over every physical line of the guide including lines inside fences: exactly one line starts with `- The never-as-worker list (`; that line contains `/sc:agent`, `/sc:closeout` and `/sc:post-release` in backticks and does not wrap (the presence of `/sc:iteration-plan` is checked by the contract-line test, which compares the line with the contract); any other line holding the phrase together with `/sc:agent` also holds `/sc:closeout`.

Covers: REQ-1582003

Acceptance criteria:
- The four functions exist in tests/docs/test_post_release_docs.py with exactly those names, and the contract is read through `REPO`, not `ROOT`.
- Run against the current guide, `test_guide_inbound_anchors_still_resolve` and `test_guide_never_as_worker_phrase_rules_hold` pass, and `test_guide_never_as_worker_line_matches_the_contract` fails because the line lacks `/sc:iteration-plan`; the results are noted in the run log of ./artifacts/guide-evidence.md without changing a test to force an outcome.
- The two pinned tests still pass: `uv run pytest tests/docs/test_post_release_docs.py::test_developer_guide_never_as_worker_list_names_post_release tests/skills/test_closeout_protocol.py::test_developer_guide_names_closeout_on_the_never_as_worker_list -q`.

## Task 3: Add the drift and wrong-sentence tests

Depends on: Task 2

In tests/docs/test_post_release_docs.py add four functions. `test_guide_has_no_drifting_counts_or_tag_fact_base` searches the prose lines (outside fences) for a digit followed by `commands`, `skills`, `agents`, `converted`, `templates`, `functions` or `hook scripts`, for the pattern `phase \d+ commands`, and for the tag pattern `\bat tag `?v\d`; a path such as docs/testing/v6.4.0/ is not a hit; it allows only the quoted forms of the Constraints (a rule id with its section heading, or the 500-line advice with its link). `test_guide_has_no_typical_size_ranges` asserts the old whole claims `~80-150`, `~200-500` and `~40-120` are absent, matching the old claim text so that a correction which quotes the wrong claim stays green. `test_guide_old_wrong_sentences_are_gone` asserts these five old phrases are absent: `Every skill MUST have a command`, `primary safety boundary`, `which no command does at P0`, `Each command declares a performance profile`, `the skill never contains usage examples or flag definitions`. `test_guide_allowed_tools_is_described_as_preapproval` asserts section 5 names `disallowed-tools` and contains the URL https://code.claude.com/docs/en/skills. Each of the first three prints its hits through `_hits_message`, so a failure names the heading, the line number and the matched text.

Covers: REQ-1582002

Acceptance criteria:
- The four functions exist with exactly those names in tests/docs/test_post_release_docs.py.
- Run against the current guide, all four fail, and the first three name the heading, line number and text of each hit (for example the count and tag text in the prose lines at old lines 415, 419, 981, 986, 987, 1000, 1002 and 1154; old line 278 sits inside a fence that the prose-only drift test does not read; the size ranges near old lines 53 to 55; and the five phrases); the failing function names are copied into the run log of ./artifacts/guide-evidence.md.
- The two pinned tests of Task 2 still pass.

## Task 4: Add the example tests and record the old-guide run

Depends on: Task 3

In tests/docs/test_post_release_docs.py add ten functions over the labelled fenced blocks. `test_guide_examples_are_labelled`: every fenced block whose body starts with `---` has a label. `test_guide_installed_primitive_examples_use_installed_paths`: no block labelled command, skill, agent or ref contains `src/superclaude/`. `test_guide_agent_examples_state_a_model`: at least one block is labelled agent, and every agent block has a `model:` frontmatter line. `test_guide_command_templates_carry_activation`: every block labelled command that names a backing skill contains `## Activation`, the line `**MANDATORY**: Before executing any protocol steps, invoke:` and a line starting `> Skill sc:`; a block labelled plain is a self-contained command template and is exempt. `test_guide_backed_templates_invoke_their_skill`: the `> Skill sc:<name>-protocol` target of a command block equals the `name:` of the skill block shown with it and its folder form `sc-<name>-protocol`. `test_guide_example_frontmatter_parses`: every labelled block with `---` parses with `_frontmatter`. `test_guide_skill_examples_use_the_repo_naming_form`: a skill example uses the folder form `sc-<name>-protocol` and the frontmatter name `sc:<name>-protocol`, unless the guide names it as an exception (the six real exceptions are ccsession-tag, Confidence Check, sc-bare-review, sc-crash-recovery, sc-recommend and sc-spec-panel-stoprule-protocol). `test_guide_section_10_copies_no_frontmatter`: section 10 holds no fenced block with `---` frontmatter. `test_guide_inline_repo_paths_exist`: every inline-code path outside fences that starts with `src/superclaude/`, `tests/`, `docs/` or `plugins/` and holds none of `<`, `>`, `*`, `{`, `}` and no `...` exists under `REPO` (the guide's own rule text `src/superclaude/...` is a pattern, not a path); paths the reader must create sit in fenced `text` blocks, which the test skips. A fenced block that shows only part of a file (a list of frontmatter keys, an Activation excerpt) is labelled `plain`, and the functions that need a complete command, skill or agent skip `plain` blocks. `test_guide_example_values_exist_in_real_commands`: the `complexity`, `mcp-servers` and `category` values in labelled command examples each occur in at least one file of src/superclaude/commands/. Each function that needs examples fails when it finds zero of the required kind, except `test_guide_example_frontmatter_parses`, which parses what exists and passes when there is no labelled block; every function prints its hits through `_hits_message`. Then run the whole block against the saved old guide: `POST_RELEASE_DOCS_ROOT=<saved folder> uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q`, and run the same selection with no override; write both commands and their complete failing and passing function lists to ./artifacts/t4-old-guide-run.log.

Covers: REQ-1582002, REQ-1582003

Acceptance criteria:
- The ten functions exist with exactly those names; with Tasks 1 to 3 the file holds 19 functions whose names start `test_guide_`.
- ./artifacts/t4-old-guide-run.log lists the functions that fail against the saved old guide; the expected set is the TOC test, the contract-line test, the drift, size-range, wrong-sentence and pre-approval tests, the label, installed-path, agent-model, Activation, skill-link, naming, section 10 copy, inline-path and value tests, with the anchor, phrase-rule and frontmatter-parse tests passing; any difference from this expectation is recorded as found, and no test is changed to force a result.
- The same file records that the `-k test_guide_` run with no override fails on the current guide in the same way, and that the two pinned tests pass.

## Phase 2: Header, introduction and Quick Start

## Task 5: Rewrite the header, table of contents and section 1

Depends on: Task 4

Rewrite the guide's header lines, table of contents and `## 1. Introduction` (subsections 1.1 to 1.6) from live source. Read before writing: src/superclaude/commands/brainstorm.md lines 141 to 146 (the real Activation block), src/superclaude/skills/ccsession-tag/SKILL.md (retired, `user-invocable: false`, `disable-model-invocation: true`), the repository CLAUDE.md rule against hardcoding `src/superclaude/` paths in installed primitives, and a loop over src/superclaude/skills/*/ that checks for src/superclaude/commands/<name>.md (four skills have no command: confidence-check, sc-bare-review and sc-crash-recovery are called by other skills or by Claude, and ccsession-tag is retired and is never used as an example). Header: audience, the "source wins" rule, the statement that the section 10 pointers assume a checkout near the guide's revision, no tag, and a Last Updated date equal to the day of the last full check recorded in the ledger. Table of contents: all ten sections, the 7.7 entry and appendices A to E, each linking to an existing heading. Section 1: command = interface, skill = protocol, agent = executor; when a skill has no command; the Activation pattern quoted from brainstorm.md lines 141 to 146; where files live (source, dev copy, installed copy); the path rules; a short "how to read this guide" (rules here, numbers in source, the contract in WORKER-CONTRACT.md). Remove the size ranges at old lines 53 to 55 and replace them with the rule that a command holds the interface only and a skill moves detail into refs/; replace "Every skill MUST have a command in front of it" (old line 59) with the true statement; remove the sentence "the skill never contains usage examples or flag definitions" (old line 75; the similar tip at old line 1226 is handled in the section 9 task), because src/superclaude/skills/sc-task-protocol/SKILL.md lines 42 to 50 hold a `## Usage` section with flags. Label every fenced example. Add ledger rows (claim classes A, B, D, E) for each checkable statement and a corrections-table row for each of the three fixes.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- `## 1. Introduction` exists with subsections 1.1 to 1.6; the header names no tag; the table of contents lists every `## N.` heading and appendices A to E, and `test_guide_toc_targets_exist` passes once the later headings exist.
- None of the strings `Every skill MUST have a command`, `~200-500` or `~40-120` appears in the guide, and `~80-150` does not appear in the header or sections 1 and 2; the failure output of `test_guide_has_no_typical_size_ranges` and `test_guide_old_wrong_sentences_are_gone` names no hit under the header, section 1 or section 2 (hits under later headings remain until their tasks; the first full pass of these two tests is in the section 9 task).
- Both pinned tests and `test_guide_never_as_worker_phrase_rules_hold` still pass; ./artifacts/guide-evidence.md holds a row for each checkable statement of the header and section 1 with a verifier result of OK or FIXED.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row in ./artifacts/guide-evidence.md before the next task starts.

## Task 6: Rewrite section 2, the Quick Start

Depends on: Task 5

Rewrite `## 2. Quick Start` (2.1 to 2.4) so the three minimal examples fit together and pass the new tests. Read before writing: src/superclaude/commands/brainstorm.md (frontmatter and lines 141 to 146), src/superclaude/skills/sc-task-protocol/SKILL.md lines 1 to 6 (the real name form `sc:task-protocol` in a folder `sc-task-protocol`), one real agent file under src/superclaude/agents/ (for example python-expert.md) for its frontmatter, tests/skills/test_model_alias_policy.py line 190 (`test_every_agent_has_an_explicit_model_outcome`), tests/agents/test_agent_frontmatter_policy.py line 299 (`test_every_agent_file_has_a_body_pin_and_every_pin_a_file`) and the Makefile targets `sync-dev` (line 125) and `verify-sync` (line 191). Content: 2.1 a `hello` command labelled `markdown command` whose frontmatter `complexity` is taken from the real set (advanced, standard, basic, enhanced, moderate, low, high, meta; `simple` is used by no real command) and whose body ends with `## Activation` and `> Skill sc:hello-protocol`; label every fenced example of this section with its kind, and put paths the reader must create in fenced `text` blocks; 2.2 a skill labelled `markdown skill` in folder `sc-hello-protocol` with `name: sc:hello-protocol` that reads `~/.claude/commands/sc/` and the project dev copy of the commands folder, never `src/superclaude/`; 2.3 a greeter agent labelled `markdown agent` with `model: inherit`, a note that a new agent needs a body sha256 pin in tests/agents/test_agent_frontmatter_policy.py and a model line that the model test reads, and tool metadata that matches any read-only claim; 2.4 the sequence `make sync-dev`, add the agent pin, `make verify-sync`, `uv run pytest`. This fixes the old hello example (old lines 132 to 177 and 218 to 247), the minimal agent without `model:` (old lines 183 to 188 and Appendix C) and the Quick Start command that never invoked its skill. Add ledger rows and corrections-table rows for each fix.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- Section 2 holds one block labelled command, one labelled skill and one labelled agent; the command ends with `## Activation` and `> Skill sc:hello-protocol`, the skill is named `sc:hello-protocol` in folder `sc-hello-protocol`, and the agent has `model: inherit`.
- `test_guide_installed_primitive_examples_use_installed_paths`, `test_guide_agent_examples_state_a_model`, `test_guide_backed_templates_invoke_their_skill`, `test_guide_example_frontmatter_parses`, `test_guide_skill_examples_use_the_repo_naming_form` and `test_guide_example_values_exist_in_real_commands` print no hit under the headings of section 2 (they read labelled blocks only); the two pinned tests still pass.
- The ledger holds a row for each checkable statement of section 2 and the corrections table names the hello-example and minimal-agent fixes with the old and new text.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Phase 3: Commands and agents

## Task 7: Rewrite section 3, Commands Deep Dive

Depends on: Task 6

Rewrite `## 3. Commands Deep Dive` (3.1 to 3.6, numbers kept). Read before writing: `grep -h '^category:'` and `grep -h '^mcp-servers'` over src/superclaude/commands/*.md (record the real value sets and counts in the ledger only), `grep -l '^## Unattended mode'` and `grep -L '^## Activation'` over the same files, src/superclaude/commands/business-panel.md lines 5 to 6 (the only `performance-profile`), src/superclaude/commands/help.md and src/superclaude/commands/task.md (the flow that 3.3 may describe), and the registration steps in src/superclaude/core/HOW-WE-WORK.md and tests/skills/test_worker_contract.py (`UNATTENDED_EXPECT`). Content: 3.1 anatomy with a key table that has an Authority column (repo test, seen in real files, Claude Code docs) and the advice "copy values from a neighbouring command of the same kind" instead of closed lists; 3.2 archetypes, each with one real file to read; 3.3 only the flow re-read at authoring time in help.md and task.md, with `$ARGUMENTS` moved to 3.1; 3.4 a key table with an Authority column and no token figure (the old "Each command declares a performance profile" with 5K, 15K and 30K+ budgets is removed, since one command of the set declares one and no Python under src/ reads it); 3.5 one paragraph pointing to section 6.1; 3.6 registering a command (HOW-WE-WORK.md row, plugin copy, tests). The `## Unattended mode` row says only "Only when the command accepts `--unattended`" and drops "which no command does at P0". The lists `context7, playwright, magic, morphllm` and `development, planning, ... special` are replaced by the rule above. Name no example command beside the phrase "never-as-worker list". Label every fenced example with its kind (a block that shows only part of a file, such as a key listing or an Activation excerpt, is labelled `plain`). Add ledger rows (classes A, B, D, E) and corrections-table rows.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- The heading `## 3. Commands Deep Dive` is unchanged and 3.1 to 3.6 exist; the strings `which no command does at P0` and `Each command declares a performance profile` are absent.
- `test_guide_inbound_anchors_still_resolve` and `test_guide_example_values_exist_in_real_commands` pass, and the failure output of `test_guide_has_no_drifting_counts_or_tag_fact_base` and `test_guide_old_wrong_sentences_are_gone` names no hit under the headings of section 3 (hits under later headings remain until their tasks); the two pinned tests still pass.
- The ledger records the real `category` and `mcp-servers` value sets with the commands that carry them, and every key in the 3.1 and 3.4 tables has an Authority entry that names a test, a real file or a documentation page.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Task 8: Rewrite section 4, Agents Deep Dive

Depends on: Task 7

Rewrite `## 4. Agents Deep Dive` (4.1 to 4.4, numbers kept). First fetch https://code.claude.com/docs/en/sub-agents, store each quoted sentence you rely on with the fetch date in the ledger (class C), and drop any claim the page does not support. Read before writing: the frontmatter of every file in src/superclaude/agents/*.md (counts and values go to the ledger only, for example `grep -h '^permissionMode' src/superclaude/agents/*.md`, which shows `plan` and `bypassPermissions` and no `restricted`), tests/agents/test_agent_frontmatter_policy.py (the `disallowedTools` rule, the `omitClaudeMd` rule, the body pin) and tests/skills/test_model_alias_policy.py (`model:` outcome). Content: 4.1 anatomy with a key table (name, description, category where used, tools, disallowedTools, model, maxTurns, permissionMode, omitClaudeMd) in which each row has an Authority column and the values seen in real files and no runtime meaning unless the sub-agents page gives it; the sentence that every agent file states a `model:` and that a new agent needs a body pin; 4.2 patterns with no size figures; 4.3 the agent spec format as used by `--agents` (the model is an alias); 4.4 how agents are started. Remove `permissionMode: restricted` (old line 412), and the claim that agents carry a `## Model Preference` section as a rule (a minority of real agents have one; the `model:` line is what the test reads). Label every fenced example with its kind. Add ledger rows and corrections-table rows.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- The heading `## 4. Agents Deep Dive` is unchanged and 4.1 to 4.4 exist; the string `restricted` does not appear as a `permissionMode` value.
- The ledger holds the fetched sub-agents quotes with their fetch date, and each sentence of 4.1 about Claude Code behaviour has a ledger row that cites one of them or is removed.
- `test_guide_agent_examples_state_a_model` and `test_guide_inbound_anchors_still_resolve` pass, and the failure output of `test_guide_has_no_drifting_counts_or_tag_fact_base` names no hit under the headings of section 4 (the hits under 7.7 and 8.5 remain until the tasks for those sections); the two pinned tests still pass.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Phase 4: Skills

## Task 9: Rewrite section 5, Skills Deep Dive

Depends on: Task 8

Rewrite `## 5. Skills Deep Dive` (5.1 to 5.6). First fetch https://code.claude.com/docs/en/skills and store the quoted sentences with the fetch date in the ledger: `allowed-tools` pre-approves the listed tools ("Claude can still call tools that aren't listed, under your permission settings"), `disallowed-tools` blocks tools, and the advice "Keep SKILL.md under 500 lines. Move detailed reference material to separate files." Read before writing: the first 20 lines of every src/superclaude/skills/*/SKILL.md (which keys appear, counts to the ledger only), src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md lines 1 to 9 (the real full-field example, with `name: sc:cleanup-audit-protocol`), src/superclaude/skills/sc-task-protocol/SKILL.md lines 1 to 6 and 112 to 135, and `wc -l` of every SKILL.md. Content: 5.1 anatomy and naming (folder `sc-<name>-protocol`, frontmatter `name: sc:<name>-protocol`, and the six named exceptions); 5.2 frontmatter in two tables, Claude Code keys and repository-only keys (category, complexity, mcp-servers, personas), each with an Authority column and no claim about what reads a repository-only key unless the ledger holds the source; 5.3 `allowed-tools` pre-approves, `disallowed-tools` blocks, with the URL and fetch date; 5.4 size and the refs/ pattern: the 500-line advice quoted as advice, with the long skills named as exceptions and not as models; 5.5 input and return contracts; 5.6 the authoring checklist without the "under 500 lines" rule. Replace the "Full field set" example (old lines 551 to 557) with the real form of the cleanup-audit skill, remove "~100 lines" for confidence-check (the file has 150 lines) and the contradiction between the old 5.5 and 5.6 tier sizes. The old text calling `allowed-tools` the "primary safety boundary" and saying it "restricts which tools Claude Code can use" (old lines 568 and 592 in this section; old lines 1215 and 1289 in section 9 are replaced by the section 9 task) is replaced. Label every fenced example with its kind. Add ledger rows and corrections-table rows.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- The heading `## 5. Skills Deep Dive` is unchanged and 5.1 to 5.6 exist; the phrase `primary safety boundary` is absent from section 5.
- `test_guide_allowed_tools_is_described_as_preapproval` and `test_guide_skill_examples_use_the_repo_naming_form` pass, and the failure output of `test_guide_old_wrong_sentences_are_gone` and `test_guide_has_no_typical_size_ranges` names no hit under the headings of section 5 (the hits under section 9 remain until the section 9 task); the two pinned tests still pass.
- The ledger holds the skills-page quotes with the fetch date and a corrections-table row for the `allowed-tools` fix, the line-target fix and the required-command fix with old text, new text and evidence.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Phase 5: Multi-phase architecture and integration

## Task 10: Rewrite section 6 and subsections 7.1 to 7.6

Depends on: Task 9

Rewrite `## 6. Multi-Phase Architecture` (6.1 waves, 6.2 compliance tiers) and `## 7. Integration Patterns` subsections 7.1 to 7.6 (composition, MCP servers, codegraph, personas, thinking-depth flags, dynamic context). Read before writing: src/superclaude/commands/task.md and src/superclaude/skills/sc-task-protocol/SKILL.md lines 112 to 135 (the LIGHT tier text conflicts inside the skill: line 130 to 135 table says "Skip verification" while lines 112 to 117 list a scope check and a sanity check, so 6.2 copies no tier detail and points to the command and the skill; the conflict goes to the ledger's follow-up list), src/superclaude/commands/adversarial.md frontmatter (`mcp-servers: [litellm, context7]`, which the old 7.1 text states as `context7` only), `~/.claude/CODEGRAPH.md` (the codegraph pointer), and the persona and flag text of the real commands named. 6.1 says waves and phases are defined by each skill and no score switches them on. Keep no number that counts source files and no tag text in these sections (the old count and tag text of 7.7 and 8.5 is removed by the tasks for those subsections). Label every fenced example with its kind. Add ledger rows (classes A, C, D, E) and follow-up-candidate rows.

Covers: REQ-1582001

Acceptance criteria:
- Sections 6 and 7.1 to 7.6 exist; 6.2 holds no tier step list and names the command and skill it points to; the 7.1 text for `/sc:adversarial` matches the real `mcp-servers` value.
- The failure output of `test_guide_has_no_drifting_counts_or_tag_fact_base` and `test_guide_inline_repo_paths_exist` names no hit under the headings of section 6 and 7.1 to 7.6 (hits under 7.7, 8.5 and section 10 remain until their tasks); the two pinned tests still pass.
- The ledger holds the LIGHT-tier conflict in its follow-up list with both file and line references, and a row for each checkable statement of these sections.
- A reader who did not write these sections has re-read their ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Task 11: Rewrite subsection 7.7 and the pinned never-as-worker line

Depends on: Task 10

Rewrite `### 7.7 Orca Orchestration: Commands as Workers`. First read the whole of `~/.claude/WORKER-CONTRACT.md` (the copy the guide tells readers to open) and the source copy src/superclaude/core/WORKER-CONTRACT.md, which differ by one line from section 3 on; line 24 (the never-as-worker list) is the same in both. Content: one short paragraph per rule group (the worker run and brief guard, command-side rules, worker-session duties, coordinator rules), each citing rules by rule id and section heading and never by line number, copying no rule text longer than one sentence; a pointer to docs/developer-guide/sweep-engine.md and docs/designs/orchestrator-mode.md in place of the old sweep package paragraphs; no count of converted commands, no `ALLOWED_ORCA` or `SECTIONS` counts, no tag text (old lines 981, 986, 987, 1000 and 1002). Keep exactly one line starting `- The never-as-worker list (` that opens with the contract pointer, names every command of the contract's list in backticks including `/sc:iteration-plan` (the old line lacked it), and ends with the pr-submit remark; it is one physical line. Add no example commands beside the phrase "never-as-worker list" anywhere else in the guide. Add ledger rows (class F for each kept rule) and corrections-table rows for the added list entry and the removed counts.

Covers: REQ-1582001, REQ-1582002, REQ-1582003

Acceptance criteria:
- The heading `### 7.7 Orca Orchestration: Commands as Workers` is unchanged; the guide holds exactly one line starting `- The never-as-worker list (`, and it names `/sc:iteration-plan`.
- `uv run pytest tests/docs/test_post_release_docs.py::test_developer_guide_never_as_worker_list_names_post_release tests/skills/test_closeout_protocol.py::test_developer_guide_names_closeout_on_the_never_as_worker_list -q` passes, and `test_guide_never_as_worker_line_matches_the_contract` and `test_guide_never_as_worker_phrase_rules_hold` pass.
- Every kept rule of 7.7 has a class F ledger row that cites the rule id and heading in WORKER-CONTRACT.md; the failure output of `test_guide_has_no_drifting_counts_or_tag_fact_base` names no hit under 7.7 (the hit under 8.5 remains until the next task).
- A reader who did not write this subsection has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Phase 6: Workflow, practices, examples and appendices

## Task 12: Rewrite section 8, Development Workflow

Depends on: Task 11

Rewrite `## 8. Development Workflow` (8.1 to 8.5, `8.4` named "Keeping this guide correct"). Read before writing: Makefile targets `sync-dev` (line 125) and `verify-sync` (line 191), docs/developer-guide/plugin-mirror.md, `.pre-commit-config.yaml` lines 87 to 100 (the markdownlint hook), tests/skills/test_worker_contract.py (`UNATTENDED_EXPECT`, `NEVER_AS_WORKER`), and the tests the guide names. Content: 8.1 source of truth and sync, with a link to plugin-mirror.md in place of plugin counts (the old counts were correct once `__init__.py` is excluded, so no correction is recorded); 8.2 the sync workflow; 8.3 creating a component step by step, including the agent body pin and registration in HOW-WE-WORK.md; 8.4 one table of the tests that guard primitives (test file, what it pins, when to touch it) and a description of the `test_guide_` block in tests/docs/test_post_release_docs.py, the fail-then-pass run with `POST_RELEASE_DOCS_ROOT`, the ledger, and when to update the guide in the same change as a convention; 8.5 the plugin build workflow without counts. 8.4 names no example commands beside the phrase "never-as-worker list". Label every example. Add ledger rows and corrections-table rows.

Covers: REQ-1582001

Acceptance criteria:
- The heading `## 8. Development Workflow` is unchanged and 8.1 to 8.5 exist; 8.4 names the `test_guide_` block, the `POST_RELEASE_DOCS_ROOT` run and the ledger.
- `test_guide_has_no_drifting_counts_or_tag_fact_base` passes in full (its last old hit, in 8.5, is removed here), `test_guide_never_as_worker_phrase_rules_hold` and the two pinned tests pass, and the failure output of `test_guide_inline_repo_paths_exist` names no hit under section 8 (the dead paths in section 10 remain until its task).
- The ledger holds a class E row for every make target named and a class D row for every path named in section 8.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Task 13: Rewrite section 9, Best Practices

Depends on: Task 12

Rewrite `## 9. Best Practices` as 9.1 commands, 9.2 agents, 9.3 skills, 9.4 error handling and 9.5 anti-patterns (the old 9.7, fixed in place). A tip stays only if a real file or test backs it and its ledger row cites that file or test; the old 9.4 token figures and the old 9.6 "Community Tips (from Research)" are removed because they name no source (old lines 1235 to 1250 and 1265 to 1282). Read before writing: the real commands, skills and agents each tip points at, and the tests that pin them. Remove any size range or count in these subsections, and the old wording "Use `allowed-tools` as the primary safety boundary" and the anti-pattern row about unrestricted `Bash` in `allowed-tools` (old lines 1215 and 1289) in favour of the pre-approval rule of section 5. The tip at old line 1226 ("Put flags, usage examples, or CLI interface concerns in SKILL.md") stays only if a real file backs it. Label every fenced example with its kind. Add ledger rows with result REMOVED for each deleted tip and OK or FIXED for each kept tip.

Covers: REQ-1582001

Acceptance criteria:
- Section 9 has 9.1 to 9.5; no subsection title mentions community tips or research; no token budget figure appears.
- Every tip has a ledger row naming the real file or test that backs it, and each removed tip has a REMOVED row.
- `test_guide_has_no_typical_size_ranges` and `test_guide_old_wrong_sentences_are_gone` pass in full (their last old hits, at old lines 1212, 1240, 1287 and 1215, are removed here), `test_guide_has_no_drifting_counts_or_tag_fact_base` still passes, and the two pinned tests pass.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Task 14: Rewrite section 10 as pointer tables

Depends on: Task 13

Rewrite `## 10. Complete Examples` so each example is a pointer table (columns: real file path, what to read in it, which rule of the guide it shows) and not a copy of the file. Example 1 (command plus agent): pick one real command with its agent; Example 2 (command plus skill with compliance): src/superclaude/commands/task.md and src/superclaude/skills/sc-task-protocol/SKILL.md; Example 3 (complex command, skill, agents and refs): src/superclaude/commands/adversarial.md, src/superclaude/skills/sc-adversarial-protocol/SKILL.md, its refs/ files and the agents debate-orchestrator and merge-executor under src/superclaude/agents/. The old Example 3 claimed to be "the full `/sc:adversarial` implementation as it exists in the codebase" but lacked `allowed-tools`, `mcp-servers: [litellm, context7]`, `## Examples`, `## Activation`, `## Unattended mode` and `## Related Commands`, and gave the skill the name `sc:adversarial` without `Skill` in `allowed-tools`; the pointer table replaces it. An excerpt is a prose quote with its path, never a fenced frontmatter copy. State once at the top of section 10 that the pointers assume a checkout near the guide's revision. The old section 10 names files that do not exist (for example `src/superclaude/commands/summary.md` at old line 1312); every path of the new tables is checked against the repository. Label every fenced example with its kind. Add ledger rows (class D for every path, with the line range a reader should open) and the corrections-table row for Example 3.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- Section 10 holds no fenced block with `---` frontmatter; each of the three examples is a table whose first column holds repository paths that exist.
- `test_guide_section_10_copies_no_frontmatter` and `test_guide_inline_repo_paths_exist` pass in full (the last dead inline paths, old lines 1312, 1373, 1425 and 1495, are removed here); the two pinned tests still pass.
- The corrections table records the Example 3 fix with the old claim and the real files and lines that contradict it.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Task 15: Rewrite appendices A to E

Depends on: Task 14

Rewrite Appendix A (a SKILL.md skeleton that passes the new tests, labelled `markdown skill`), Appendix B (two templates: B1, a skill-backed command labelled `markdown command` that carries `## Activation` in the real form from src/superclaude/commands/brainstorm.md lines 141 to 146, naming `~/.claude/skills/sc-<name>-protocol/SKILL.md`; B2, a self-contained command labelled `markdown plain` with no Activation and no invented skill, pointing to one real self-contained command such as src/superclaude/commands/design.md), Appendix C (an agent template labelled `markdown agent` with `model:` and the pin note; the `## Model Preference` heading is not part of the template), Appendix D (source and installed path reference, using the installed forms for primitives) and Appendix E (glossary that defines each acronym and project term on first use and lists no example commands beside the phrase "never-as-worker list"). The old Appendix B template (old lines 2072 to 2138) lacked `## Activation` although the guide's section 1 required it for every command that backs a skill; the ledger names the commands that have no Activation by listing them from `grep -L '^## Activation' src/superclaude/commands/*.md`. Add ledger rows and corrections-table rows for the Appendix B fix and the Appendix C model fix.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- The appendices A to E exist; Appendix B holds a B1 block with `## Activation` and a B2 block labelled plain without it.
- `test_guide_toc_targets_exist` and `test_guide_examples_are_labelled` pass in full for the first time (the appendices hold the last headings and the last unlabelled blocks), and `test_guide_command_templates_carry_activation`, `test_guide_agent_examples_state_a_model`, `test_guide_example_frontmatter_parses` and `test_guide_never_as_worker_phrase_rules_hold` pass; the two pinned tests still pass.
- The corrections table records the Appendix B Activation fix with the old and new text, and the table of contents links each appendix.
- A reader who did not write the appendices has re-read their ledger rows and recorded OK or a mismatch note for each row before the next task starts.

## Phase 7: Evidence ledger and run log

## Task 16: Complete the ledger, run the mutation check and record the run log

Depends on: Task 15

Complete ./artifacts/guide-evidence.md. Before the final pass of Part 1 and before any gate of Part 3, re-fetch https://code.claude.com/docs/en/skills and https://code.claude.com/docs/en/sub-agents, compare every class C ledger quote and its fetch date with the page, update the quote, the fetch date and the guide sentence that rests on it where the page changed, and record "changed" or "unchanged" for each page in the run log (if anything changed, the gates of Part 3 run after the update). Part 1, the claim ledger: confirm every checkable statement of the new guide has a row; a second reader that did not write a section makes a final pass over every row of every section (each section was already re-read in its own task) and sets OK or a mismatch note, and mismatches are fixed in the guide first; then run the `evidence-validator` agent (read-only) over all citations and keep its report as ./artifacts/evidence-validator-report.md, reopening the guide sentence of any dropped row. Part 2: the corrections table with columns (number, old guide lines, old sentence, correct statement, evidence file and line, replacement heading, status VERIFIED or LEAD), titled as this design's list because the issue's own twelve sentences ("study 7 section 1b" of issue 1572) were not found in any checkout; the "kept as written" list of sentences identical to the old guide after a fresh check; the follow-up candidates (the LIGHT-tier conflict in src/superclaude/skills/sc-task-protocol/SKILL.md, `category: "Analysis & Strategic Planning"` and `category: command` values, the unread `performance-profile` and `wave-enabled` keys in src/superclaude/commands/business-panel.md, skill `name: Confidence Check`); and the commands without Activation. Part 3, the run log: the mutation check (first save the new pinned line, the one starting `- The never-as-worker list (`, to a file in the run folder; on a temporary edit of the guide remove `/sc:closeout` from that line, run both pinned tests and confirm that only the closeout test fails, restore the line from the saved copy and run both again; then remove `/sc:post-release`, confirm that only the post-release test fails, restore the line from the saved copy and run both again; the saved copy of Task 1 is the old guide and is not the restore source); the tool check (git, bash and jq each recorded as "ran" or "skipped: <tool> missing", because the closeout test module skips as a whole when one is missing, at tests/skills/test_closeout_protocol.py lines 44 to 51); `make verify-sync` (if red, `make sync-dev` and run it again, and say which result is caused by other work); `uv run pytest tests/docs tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py tests/skills/test_model_alias_policy.py tests/agents -q`; `make test`; `make lint`; the final `-k test_guide_` run with no override; markdownlint through `pre-commit run markdownlint --files docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` only if pre-commit exists (it passes `--fix`, so re-read the diff after it), otherwise "not run: pre-commit absent" and two hand checks recorded as separate run-log lines: the heading-link rule, and the fence-language rule (MD040) for the example labels, that is that the first word of every fence info string is a language word and the second word is the label; and `git diff --name-only`. A skip is recorded as not verified, never as a pass. The source counts of the ledger are re-run if the base moved.

Covers: REQ-1582001, REQ-1582002, REQ-1582003

Acceptance criteria:
- ./artifacts/guide-evidence.md has the three parts; the claim-ledger row count equals the claim count the second reader recorded; no row has an open mismatch; ./artifacts/evidence-validator-report.md exists.
- The run log shows the mutation check failing only the closeout test when `/sc:closeout` is removed and only the post-release test when `/sc:post-release` is removed, with both tests passing after each restore from the saved new pinned line; the page re-fetch result for both Claude Code pages with their fetch dates; the tool check; the two hand-check lines when pre-commit is absent; and each gate with its output tail and a ran or skipped status; `git diff --name-only` lists only the guide, tests/docs/test_post_release_docs.py and files under this package.
- The final `-k test_guide_` run with no override passes all 19 functions, and `uv run pytest tests/docs/test_post_release_docs.py tests/skills/test_closeout_protocol.py -q` passes with neither pinned test edited.
