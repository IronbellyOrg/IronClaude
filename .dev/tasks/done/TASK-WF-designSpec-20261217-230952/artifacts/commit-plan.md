# Commit plan (Task 30)

The submit step follows this plan: three code commits on the branch `ironbelly/issue-1298`, in the order A, B, C. Staging is by explicit path. Nothing under `.claude/` and nothing under `.dev/issues/` or `.dev/brainstorms/` is staged (they are gitignored copies and private working files). `.dev/tasks` is staged with commit A (`git add .dev/tasks`), because commit C may hold only hook paths. Each commit message is written to a file and passed with `-F`, and ends with the co-author line.

All 35 paths of the allowed list of Task 29 are assigned once below, with `.dev/tasks`. Task 23 built no file scan, so `src/superclaude/cli/sweep/probes.py` is in no commit (the list has 35 paths, not 36). No coverage data is committed: the files of the slice 0 review stay under `.dev/issues/1298/coverage/`, which is never staged. The constants freeze of Task 27 changed no value (`LIMITS` in `src/superclaude/cli/sweep/ask_format.py` stays 3, 3 and 600), so it adds no code edit; the record is `artifacts/limits-freeze.md`, staged with `.dev/tasks` in commit A.

Five paths outside the allowed list also changed; each was accepted by a recorded Ruling (`artifacts/gates/changed-files.md`) and is assigned to the commit of the code it pins:
- `tests/skills/test_issue_protocol.py` (the pinned launch-prompt digest): commit A.
- `tests/sweep/test_report.py` (the exact `asks[]` item of one test and one new test): commit B.
- `tests/cli/test_install_hooks.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md`: commit C. They cannot go earlier: the installer tests expect the new `Stop` registration and the catalogue lists the new hook script, so a commit that holds them without the hook goes red, and a revert of the hook commit alone would leave them red. This is why commit C holds eight paths and not the five that the task text names; the coordinator's relay of the owner's words (2026-12-18) accepted the eight-path commit, and the ledger line `T30: Ruling:` records it. The submit step checks for exactly these eight paths after commit C.

## Commit A: the rule and format slice

Paths:
- `src/superclaude/output-styles/pragmatic.md`
- `src/superclaude/output-styles/pragmatic-helper.md`
- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`
- `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`
- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `src/superclaude/cli/sweep/ask_format.py`
- `src/superclaude/cli/asks/commands.py`
- `tests/commands/test_plain_language_rule.py`
- `tests/cli/test_ask_format.py`
- `tests/skills/test_worker_contract.py`
- `tests/skills/test_launch_prompt_handoff.py`
- `tests/engine/test_import_boundaries.py`
- `tests/skills/test_issue_protocol.py` (outside the allowed list; ruled)
- `tests/asks/test_asks.py`, the first three hunks of `git diff -U0` (the command list, the help test and the `asks check` tests, lines 747 to 921 of the new file)
- `.dev/tasks`

Message:

```
feat(asks): add the ask block, its checker and the plain-language rule for documents (Refs #1298)

Adds the ask format module and the `superclaude asks check` command, the ask block text and
the rule for documents a person decides on in the pragmatic style, the helper sentence, an
`## In plain words` section for six templates, and the WC-20 wording that points to the ask
block. The sweep does not use the module yet.
```

## Commit B: the sweep and relay slice

Paths:
- `src/superclaude/cli/sweep/asks.py`
- `src/superclaude/cli/sweep/models.py`
- `src/superclaude/cli/sweep/report.py`
- `src/superclaude/cli/sweep/contract.py`
- `src/superclaude/cli/asks/store.py`
- `src/superclaude/cli/asks/relay.py`
- `tests/sweep/test_asks.py`
- `tests/sweep/test_relay_contract.py`
- `tests/sweep/test_cli_contract.py`
- `tests/sweep/test_report.py` (outside the allowed list; ruled)
- `tests/sweep/fixtures/ask-format-coverage.jsonl`
- `tests/asks/test_asks.py`, the last hunk of `git diff -U0` (the ledger and relay tests of Task 21, from line 1328 of the new file)

How the one file is split: write the first three hunks of `git diff -U0 -- tests/asks/test_asks.py` to a patch file and apply it to the index with `git apply --cached --unidiff-zero` for commit A, then stage the whole file for commit B.

Message:

```
feat(sweep): read ask blocks in files, link repairs, and carry the new fields to the ledger and relay (Refs #1298)

The sweep reads a whole `--question`, finds asks in `Write` and `Edit` records of files that
start with `ask_format: 1`, keeps an announcement and its file together, links a repair to its
ask, and reports the quality of each ask. The ledger row and the relay text carry the new
fields outside the payload hash. A pending dispatch row whose stored question the old reader
had cut is held once as a conflict.
```

## Commit C: the hook slice (last and alone, so one revert removes it)

Paths, exactly this set (the check `git show --name-only --format= HEAD` after the commit must list these eight paths and no other):
- `src/superclaude/hooks/scripts/ask-format-check.sh`
- `src/superclaude/hooks/hooks.json`
- `src/superclaude/cli/install_hooks.py`
- `tests/hooks/test_ask_format_check.py`
- `tests/hooks/test_ask_format_check_registration.py`
- `tests/cli/test_install_hooks.py` (outside the allowed list; ruled)
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (outside the allowed list; ruled)
- `docs/testing/release/G16-guard-hooks.md` (outside the allowed list; ruled)

The revert set of the hook is defined by those paths. A later review change to a hook file is its own hook-only commit.

Message:

```
feat(hooks): warn when an ask does not follow the ask block, and log it at stop (Refs #1298)

Registers `ask-format-check.sh` on PreToolUse, Stop and SubagentStop. The default mode is
warn: it prints a note before a tool call and only logs at stop. It blocks nothing unless the
owner switches enforce on, and it fails open when `jq`, `superclaude` or the check is
unavailable. The hook routes are unproven because the probe did not run. Updates the installer
tests and the release-testing catalogue for the new hook.
```
