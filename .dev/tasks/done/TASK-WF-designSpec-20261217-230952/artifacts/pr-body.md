Refs IronbellyOrg/IronClaude#1298

## What this changes, in plain words

A question for a person is now written as one block of a set shape, and documents that a person decides on start with a short plain-language section. Three slices, in three commits:

- **The rule and the format (commit A).** `src/superclaude/cli/sweep/ask_format.py` defines the ask block (a first line `DECISION NEEDED:` plus `Category`, `Context`, `Options`, `Recommend`, `Evidence` lines) and checks it; `superclaude asks check` runs the check from the shell. The output style `pragmatic.md` gains the ask block text and a rule for documents a person decides on (an `## In plain words` section with `Background:`, `What each answer does:` and `Risks:`), the helper style gets one sentence, six templates get the section, and the worker contract (WC-20) and the launch prompt point to the ask block.
- **The sweep and the relay (commit B).** The sweep reads a whole `--question` (the old reader cut it at an inner quote), finds asks in `Write` and `Edit` records of files that start with `ask_format: 1`, keeps an announcement and its file together, links a repaired ask to the one it repairs, and reports `source_path`, `quality`, `repairs` and `fields` for each ask. The ledger row and the relay text carry those fields outside the payload hash.
- **The hook (commit C).** `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode: it prints a note before a tool call and only logs at `Stop`. It blocks nothing unless the owner switches `enforce` on, and it fails open when `jq`, `superclaude` or the check is unavailable.

## Evidence

Red then green (the tests of the rule, run with `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`): 22 failed on the tree before the rule and the templates existed, 22 passed after.

Three mutations on a scratch copy outside the repository (the real tree was not touched; each mutation made named tests fail, and the restored copy was green with 75 passed):

| Mutation | Failing tests |
|---|---|
| delete the line `#### Documents a person decides on` from `pragmatic.md` | 14, all in `tests/commands/test_plain_language_rule.py` (the heading rule, the description, the machine-header rule, six covered and five left-out document names) |
| delete the `Risks:` line from the section of the issue summary template | 1: `test_plain_language_template_has_the_section_once_with_its_three_lines[...issue-summary.md]` |
| delete the T1 hard check from `ask_format.py` | 1: `tests/cli/test_ask_format.py::test_each_hard_check_fails_its_case[T1-text0]` |

## Golden tests that changed

`tests/sweep/test_asks.py::test_golden_baseline_of_every_existing_ask_form` records what the unedited sweep returned for every existing ask form. Two cases now differ, and only these two are allowed to (the list `DISPATCH_QUESTION_CUT_ALLOWED`): `dispatch-inner-double-quotes` and `dispatch-apostrophe`. In both, the old reader cut the question at the first inner quote; the shared reader keeps the whole question.

One-time upgrade effect: a pending dispatch row whose stored question the old reader had cut gets a different payload hash when the sweep first reads it again, and is held once as a `conflict`. Rows of the other forms keep their hash (the `payload_hash` of a pre-change row is unchanged, and a test pins that).

## Coverage review (counts only; no log text)

Fifty frozen session logs were read by two readers per batch, and every disagreement was settled from the log text. The design's "whole-log hash" is read here as the SHA-256 of the frozen prefix of each log, as recorded in `selection.tsv`: 50 of 50 prefix hashes were equal at read time, and seven logs only grew past their boundary (growth is not a change).

- 233 real asks in 220 settled rows: 78 marker asks, 9 selection, 8 dispatch, 3 announced file asks, 6 unannounced writes, 129 asks in chat with no marker.
- On the unedited sweep: 97 reported and 136 not reported (every one of the 136 is in a form with no detector: file asks and chat asks with no marker). Among the three existing detectors: 2 invented asks, 3 asks settled wrongly, 8 asks of one decision reported as several, and 2 reported asks that lose an option or a field.
- The hook's unmarked-ask heuristic: 12 of its 16 hits are real asks (precision 0.75, below the 0.8 bar for ever proposing it for blocking); recall is 12 of 129. It only writes a log line.
- Internal codes without a plain explanation (check T8): 87 of 233 asks, a share of 0.37.
- The bounded scan of changed files (FR-040) is not required: every observed file ask was a `Write` or `Edit` record, which the new route reads.
- The three length limits stay at 3 words, 3 words and 600 characters: the review measured no lengths, so it gives no reason to change them.

Every form with no detector on the unedited sweep is named as a failed criterion in the replay test (`FAILED_CRITERIA` in `tests/sweep/test_asks.py`: chat asks with no marker, file writes with no `ask_format: 1` line and no announcement, and file asks announced in prose only); none is skipped.

## Assumptions and open points

- **Built on the recommended answers D1-a and D2-a.** The build assumed the owner answers D1-a (six templates and six document names) and D2-a (the rule lives in `pragmatic.md` plus the helper sentence). Under D1-b only the flags-decision template, the reflect report template and opted-in files keep the section (the other four template edits and the two closeout plugin copies drop); under D1-c the rule, the template sections, the helper sentence and their tests drop and the ask format is unaffected; under D2-b the prose moves to one template or document that the equality test can read and the helper sentence drops; under D2-c a new `~/.claude/ASK-FORMAT.md` needs an entry in `KNOWN_CORE_FILES` and a read instruction in every producer. This is why the pull request references the issue and does not complete it.
- **The hook probe did not run, and every hook route is unproven.** Starting a second session and touching hook settings is blocked for the run that built this, so the probe of the design (a capture-only hook through a throwaway settings file) was not done. Unproven: the fields of the `Stop` payload (`last_assistant_message`, `stop_hook_active`); `SubagentStop`; the `PreToolUse` input for `Write`, `Edit`, `Bash` and `AskUserQuestion`; passing an argument in a hook command string; what a refusal leaves in the transcript; and whether any non-blocking channel back to the model exists at `Stop`. `enforce` must not be switched on before the probe; the procedure is in `artifacts/hook-routes-unproven.md`.
- **Three tests fail in `make test` and are pre-existing.** `tests/cli/eval/test_claude_process_adapter.py` (two tests: no `ruff` module in the environment) and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` (a `git add` in a throwaway repository exits 1 here). All three fail the same way on a clean export of the start commit. The full run otherwise shows 41,253 passed. `make lint`, `make verify-sync` and the helper style check exit 0.
- **Paths outside the plan's allowed list, accepted by a ruling.** Five test or documentation files changed because a change the plan requires forced them: the pinned launch-prompt digest (`tests/skills/test_issue_protocol.py`), the exact report item of one test (`tests/sweep/test_report.py`), the installer tests that list the `Stop` registrations (`tests/cli/test_install_hooks.py`), and the release-testing catalogue row and step file for the new hook (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `docs/testing/release/G16-guard-hooks.md`). Each was accepted by a recorded ruling that relays the owner's words.

## Follow-up issues to propose (none filed here)

1. Relay grouping for a multi-question `AskUserQuestion`.
2. Linked answer evidence for file asks (with issue 989).
3. Installed-copy checks for helper reach.
4. Plugin mirror parity for the hook scripts (the plugin `hooks.json` is not edited here).

## How this pull request is opened

Only through `/sc:pr-submit --monitor 3` against the fork `IronbellyOrg/IronClaude`, never against the upstream parent. The returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`; if it does not, the run stops and reports it. The commits follow `artifacts/commit-plan.md`.
