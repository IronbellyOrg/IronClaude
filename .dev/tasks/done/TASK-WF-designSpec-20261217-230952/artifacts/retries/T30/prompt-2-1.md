76342b6900d417991ae28080dd22676aa1519e0c
Review one task for spec compliance.

Task brief: ## Task 30: Write the pull request body

Depends on: Task 28, Task 29

Write `./artifacts/pr-body.md`, the text the submit step will use for the pull request that `/sc:pr-submit --monitor 3` opens against the fork `IronbellyOrg/IronClaude`. Contents, from design section 7: what changed in plain words; the red-then-green and mutation evidence quoted from `./artifacts/mutation-runs.md`; the golden-test fixtures that changed, by test id, with the one-time upgrade effect of the shared reader; the coverage-review numbers from `.dev/issues/1298/coverage/summary.md` (counts only, no log text; the design's whole-log hash is read as a hash of the frozen prefix recorded in `selection.tsv`, and the body says so); a statement that the build assumed the owner answers D1-a and D2-a and which tasks move under another answer; a statement that the hook ships in `warn`, that the probe did not run and that every hook route is unproven (link `./artifacts/hook-routes-unproven.md` content); the follow-up issues to propose (relay grouping for multi-question `AskUserQuestion`, linked answer evidence for file asks with issue 989, installed-copy checks for helper reach, plugin mirror parity for the hook scripts). The body names issue 1298 on exactly one line, as `Refs IronbellyOrg/IronClaude#1298` because the owner's two decisions and the unrun probe are open; it uses none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved next to that issue, and none of them in a commit message. Also write `./artifacts/commit-plan.md`. The submit step follows this commit plan. It assigns every path of the allowed list of Task 29 and `.dev/tasks` to exactly one of three code commits: A (the rule and format slice), B (the sweep and relay slice, with `src/superclaude/cli/sweep/probes.py` when Task 23 built it) and C (the hook slice). It states where the constants freeze of Task 27 goes and holds no commit of coverage data. `tests/asks/test_asks.py` is split by hunk between A (the check command tests) and B (the ledger and relay tests). The last commit holds exactly `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py` and the two hook test files, with Task 27's edit to a hook test; the check `git show --name-only --format= HEAD` run after it must list exactly that set. The revert set of the hook is defined by those paths, and a review fix to a hook file is its own hook-only commit. The file also gives each commit message, free of the words listed above.

Covers: REQ-1298004

Acceptance criteria:
- `./artifacts/pr-body.md` exists, names the issue on exactly one line with `Refs`, and contains the statements listed above.
- `./artifacts/commit-plan.md` exists and partitions all 35 allowed paths (36 with `src/superclaude/cli/sweep/probes.py`) and `.dev/tasks` over commits A, B and C, with no path in two commits except the named hunk split of `tests/asks/test_asks.py`, and its last commit lists exactly the five hook paths.
- The body says the pull request is opened only through the submit step with the monitor level 3 against `IronbellyOrg/IronClaude`, never against the upstream parent, and that its URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- No secret, token or personal data appears in the body.

AC ids (source order):
T30.AC1: `./artifacts/pr-body.md` exists, names the issue on exactly one line with `Refs`, and contains the statements listed above.
T30.AC2: `./artifacts/commit-plan.md` exists and partitions all 35 allowed paths (36 with `src/superclaude/cli/sweep/probes.py`) and `.dev/tasks` over commits A, B and C, with no path in two commits except the named hunk split of `tests/asks/test_asks.py`, and its last commit lists exactly the five hook paths.
T30.AC3: The body says the pull request is opened only through the submit step with the monitor level 3 against `IronbellyOrg/IronClaude`, never against the upstream parent, and that its URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
T30.AC4: No secret, token or personal data appears in the body.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 76342b6900d417991ae28080dd22676aa1519e0c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
new file mode 100644
index 000000000..8b127d5f9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
@@ -0,0 +1,103 @@
+# Commit plan (Task 30)
+
+The submit step follows this plan: three code commits on the branch `ironbelly/issue-1298`, in the order A, B, C. Staging is by explicit path. Nothing under `.claude/` and nothing under `.dev/issues/` or `.dev/brainstorms/` is staged (they are gitignored copies and private working files). `.dev/tasks` is staged with commit A (`git add .dev/tasks`), because commit C may hold only hook paths. Each commit message is written to a file and passed with `-F`, and ends with the co-author line.
+
+All 35 paths of the allowed list of Task 29 are assigned once below, with `.dev/tasks`. Task 23 built no file scan, so `src/superclaude/cli/sweep/probes.py` is in no commit (the list has 35 paths, not 36). No coverage data is committed: the files of the slice 0 review stay under `.dev/issues/1298/coverage/`, which is never staged. The constants freeze of Task 27 changed no value (`LIMITS` in `src/superclaude/cli/sweep/ask_format.py` stays 3, 3 and 600), so it adds no code edit; the record is `artifacts/limits-freeze.md`, staged with `.dev/tasks` in commit A.
+
+Five paths outside the allowed list also changed; each was accepted by a recorded Ruling (`artifacts/gates/changed-files.md`) and is assigned to the commit of the code it pins:
+- `tests/skills/test_issue_protocol.py` (the pinned launch-prompt digest): commit A.
+- `tests/sweep/test_report.py` (the exact `asks[]` item of one test and one new test): commit B.
+- `tests/cli/test_install_hooks.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md`: commit C. They cannot go earlier: the installer tests expect the new `Stop` registration and the catalogue lists the new hook script, so a commit that holds them without the hook goes red, and a revert of the hook commit alone would leave them red. This is why commit C holds eight paths and not the five that the task text names; the coordinator's relay of the owner's words (2026-12-18) accepted the eight-path commit, and the ledger line `T30: Ruling:` records it. The submit step checks for exactly these eight paths after commit C.
+
+## Commit A: the rule and format slice
+
+Paths:
+- `src/superclaude/output-styles/pragmatic.md`
+- `src/superclaude/output-styles/pragmatic-helper.md`
+- `src/superclaude/core/WORKER-CONTRACT.md`
+- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
+- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`
+- `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`
+- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`
+- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`
+- `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
+- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
+- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
+- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
+- `src/superclaude/cli/sweep/ask_format.py`
+- `src/superclaude/cli/asks/commands.py`
+- `tests/commands/test_plain_language_rule.py`
+- `tests/cli/test_ask_format.py`
+- `tests/skills/test_worker_contract.py`
+- `tests/skills/test_launch_prompt_handoff.py`
+- `tests/engine/test_import_boundaries.py`
+- `tests/skills/test_issue_protocol.py` (outside the allowed list; ruled)
+- `tests/asks/test_asks.py`, the first three hunks of `git diff -U0` (the command list, the help test and the `asks check` tests, lines 747 to 921 of the new file)
+- `.dev/tasks`
+
+Message:
+
+```
+feat(asks): add the ask block, its checker and the plain-language rule for documents (Refs #1298)
+
+Adds the ask format module and the `superclaude asks check` command, the ask block text and
+the rule for documents a person decides on in the pragmatic style, the helper sentence, an
+`## In plain words` section for six templates, and the WC-20 wording that points to the ask
+block. The sweep does not use the module yet.
+```
+
+## Commit B: the sweep and relay slice
+
+Paths:
+- `src/superclaude/cli/sweep/asks.py`
+- `src/superclaude/cli/sweep/models.py`
+- `src/superclaude/cli/sweep/report.py`
+- `src/superclaude/cli/sweep/contract.py`
+- `src/superclaude/cli/asks/store.py`
+- `src/superclaude/cli/asks/relay.py`
+- `tests/sweep/test_asks.py`
+- `tests/sweep/test_relay_contract.py`
+- `tests/sweep/test_cli_contract.py`
+- `tests/sweep/test_report.py` (outside the allowed list; ruled)
+- `tests/sweep/fixtures/ask-format-coverage.jsonl`
+- `tests/asks/test_asks.py`, the last hunk of `git diff -U0` (the ledger and relay tests of Task 21, from line 1328 of the new file)
+
+How the one file is split: write the first three hunks of `git diff -U0 -- tests/asks/test_asks.py` to a patch file and apply it to the index with `git apply --cached --unidiff-zero` for commit A, then stage the whole file for commit B.
+
+Message:
+
+```
+feat(sweep): read ask blocks in files, link repairs, and carry the new fields to the ledger and relay (Refs #1298)
+
+The sweep reads a whole `--question`, finds asks in `Write` and `Edit` records of files that
+start with `ask_format: 1`, keeps an announcement and its file together, links a repair to its
+ask, and reports the quality of each ask. The ledger row and the relay text carry the new
+fields outside the payload hash. A pending dispatch row whose stored question the old reader
+had cut is held once as a conflict.
+```
+
+## Commit C: the hook slice (last and alone, so one revert removes it)
+
+Paths, exactly this set (the check `git show --name-only --format= HEAD` after the commit must list these eight paths and no other):
+- `src/superclaude/hooks/scripts/ask-format-check.sh`
+- `src/superclaude/hooks/hooks.json`
+- `src/superclaude/cli/install_hooks.py`
+- `tests/hooks/test_ask_format_check.py`
+- `tests/hooks/test_ask_format_check_registration.py`
+- `tests/cli/test_install_hooks.py` (outside the allowed list; ruled)
+- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (outside the allowed list; ruled)
+- `docs/testing/release/G16-guard-hooks.md` (outside the allowed list; ruled)
+
+The revert set of the hook is defined by those paths. A later review change to a hook file is its own hook-only commit.
+
+Message:
+
+```
+feat(hooks): warn when an ask does not follow the ask block, and log it at stop (Refs #1298)
+
+Registers `ask-format-check.sh` on PreToolUse, Stop and SubagentStop. The default mode is
+warn: it prints a note before a tool call and only logs at stop. It blocks nothing unless the
+owner switches enforce on, and it fails open when `jq`, `superclaude` or the check is
+unavailable. The hook routes are unproven because the probe did not run. Updates the installer
+tests and the release-testing catalogue for the new hook.
+```
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/pr-body.md
new file mode 100644
index 000000000..2ac848fbe
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/pr-body.md
@@ -0,0 +1,58 @@
+Refs IronbellyOrg/IronClaude#1298
+
+## What this changes, in plain words
+
+A question for a person is now written as one block of a set shape, and documents that a person decides on start with a short plain-language section. Three slices, in three commits:
+
+- **The rule and the format (commit A).** `src/superclaude/cli/sweep/ask_format.py` defines the ask block (a first line `DECISION NEEDED:` plus `Category`, `Context`, `Options`, `Recommend`, `Evidence` lines) and checks it; `superclaude asks check` runs the check from the shell. The output style `pragmatic.md` gains the ask block text and a rule for documents a person decides on (an `## In plain words` section with `Background:`, `What each answer does:` and `Risks:`), the helper style gets one sentence, six templates get the section, and the worker contract (WC-20) and the launch prompt point to the ask block.
+- **The sweep and the relay (commit B).** The sweep reads a whole `--question` (the old reader cut it at an inner quote), finds asks in `Write` and `Edit` records of files that start with `ask_format: 1`, keeps an announcement and its file together, links a repaired ask to the one it repairs, and reports `source_path`, `quality`, `repairs` and `fields` for each ask. The ledger row and the relay text carry those fields outside the payload hash.
+- **The hook (commit C).** `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode: it prints a note before a tool call and only logs at `Stop`. It blocks nothing unless the owner switches `enforce` on, and it fails open when `jq`, `superclaude` or the check is unavailable.
+
+## Evidence
+
+Red then green (the tests of the rule, run with `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`): 22 failed on the tree before the rule and the templates existed, 22 passed after.
+
+Three mutations on a scratch copy outside the repository (the real tree was not touched; each mutation made named tests fail, and the restored copy was green with 75 passed):
+
+| Mutation | Failing tests |
+|---|---|
+| delete the line `#### Documents a person decides on` from `pragmatic.md` | 14, all in `tests/commands/test_plain_language_rule.py` (the heading rule, the description, the machine-header rule, six covered and five left-out document names) |
+| delete the `Risks:` line from the section of the issue summary template | 1: `test_plain_language_template_has_the_section_once_with_its_three_lines[...issue-summary.md]` |
+| delete the T1 hard check from `ask_format.py` | 1: `tests/cli/test_ask_format.py::test_each_hard_check_fails_its_case[T1-text0]` |
+
+## Golden tests that changed
+
+`tests/sweep/test_asks.py::test_golden_baseline_of_every_existing_ask_form` records what the unedited sweep returned for every existing ask form. Two cases now differ, and only these two are allowed to (the list `DISPATCH_QUESTION_CUT_ALLOWED`): `dispatch-inner-double-quotes` and `dispatch-apostrophe`. In both, the old reader cut the question at the first inner quote; the shared reader keeps the whole question.
+
+One-time upgrade effect: a pending dispatch row whose stored question the old reader had cut gets a different payload hash when the sweep first reads it again, and is held once as a `conflict`. Rows of the other forms keep their hash (the `payload_hash` of a pre-change row is unchanged, and a test pins that).
+
+## Coverage review (counts only; no log text)
+
+Fifty frozen session logs were read by two readers per batch, and every disagreement was settled from the log text. The design's "whole-log hash" is read here as the SHA-256 of the frozen prefix of each log, as recorded in `selection.tsv`: 50 of 50 prefix hashes were equal at read time, and seven logs only grew past their boundary (growth is not a change).
+
+- 233 real asks in 220 settled rows: 78 marker asks, 9 selection, 8 dispatch, 3 announced file asks, 6 unannounced writes, 129 asks in chat with no marker.
+- On the unedited sweep: 97 reported and 136 not reported (every one of the 136 is in a form with no detector: file asks and chat asks with no marker). Among the three existing detectors: 2 invented asks, 3 asks settled wrongly, 8 asks of one decision reported as several, and 2 reported asks that lose an option or a field.
+- The hook's unmarked-ask heuristic: 12 of its 16 hits are real asks (precision 0.75, below the 0.8 bar for ever proposing it for blocking); recall is 12 of 129. It only writes a log line.
+- Internal codes without a plain explanation (check T8): 87 of 233 asks, a share of 0.37.
+- The bounded scan of changed files (FR-040) is not required: every observed file ask was a `Write` or `Edit` record, which the new route reads.
+- The three length limits stay at 3 words, 3 words and 600 characters: the review measured no lengths, so it gives no reason to change them.
+
+Every form with no detector on the unedited sweep is named as a failed criterion in the replay test (`FAILED_CRITERIA` in `tests/sweep/test_asks.py`: chat asks with no marker, file writes with no `ask_format: 1` line and no announcement, and file asks announced in prose only); none is skipped.
+
+## Assumptions and open points
+
+- **Built on the recommended answers D1-a and D2-a.** The build assumed the owner answers D1-a (six templates and six document names) and D2-a (the rule lives in `pragmatic.md` plus the helper sentence). Under D1-b only the flags-decision template, the reflect report template and opted-in files keep the section (the other four template edits and the two closeout plugin copies drop); under D1-c the rule, the template sections, the helper sentence and their tests drop and the ask format is unaffected; under D2-b the prose moves to one template or document that the equality test can read and the helper sentence drops; under D2-c a new `~/.claude/ASK-FORMAT.md` needs an entry in `KNOWN_CORE_FILES` and a read instruction in every producer. This is why the pull request references the issue and does not complete it.
+- **The hook probe did not run, and every hook route is unproven.** Starting a second session and touching hook settings is blocked for the run that built this, so the probe of the design (a capture-only hook through a throwaway settings file) was not done. Unproven: the fields of the `Stop` payload (`last_assistant_message`, `stop_hook_active`); `SubagentStop`; the `PreToolUse` input for `Write`, `Edit`, `Bash` and `AskUserQuestion`; passing an argument in a hook command string; what a refusal leaves in the transcript; and whether any non-blocking channel back to the model exists at `Stop`. `enforce` must not be switched on before the probe; the procedure is in `artifacts/hook-routes-unproven.md`.
+- **Three tests fail in `make test` and are pre-existing.** `tests/cli/eval/test_claude_process_adapter.py` (two tests: no `ruff` module in the environment) and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` (a `git add` in a throwaway repository exits 1 here). All three fail the same way on a clean export of the start commit. The full run otherwise shows 41,253 passed. `make lint`, `make verify-sync` and the helper style check exit 0.
+- **Paths outside the plan's allowed list, accepted by a ruling.** Five test or documentation files changed because a change the plan requires forced them: the pinned launch-prompt digest (`tests/skills/test_issue_protocol.py`), the exact report item of one test (`tests/sweep/test_report.py`), the installer tests that list the `Stop` registrations (`tests/cli/test_install_hooks.py`), and the release-testing catalogue row and step file for the new hook (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `docs/testing/release/G16-guard-hooks.md`). Each was accepted by a recorded ruling that relays the owner's words.
+
+## Follow-up issues to propose (none filed here)
+
+1. Relay grouping for a multi-question `AskUserQuestion`.
+2. Linked answer evidence for file asks (with issue 989).
+3. Installed-copy checks for helper reach.
+4. Plugin mirror parity for the hook scripts (the plugin `hooks.json` is not edited here).
+
+## How this pull request is opened
+
+Only through `/sc:pr-submit --monitor 3` against the fork `IronbellyOrg/IronClaude`, never against the upstream parent. The returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`; if it does not, the run stops and reports it. The commits follow `artifacts/commit-plan.md`.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass for F1.1. The only file change is one sentence added at `commit-plan.md:10`: the coordinator's relay of the owner's words (2026-12-18) accepted the eight-path commit C, the ledger line `T30: Ruling:` records it (the Ruling line itself is written when the task completes, as for Task 14 and Task 29), and the submit step checks for exactly those eight paths after commit C. The commit plan still gives commit C eight paths (the five hook paths plus `tests/cli/test_install_hooks.py`, the catalogue template and the G16 step file), because moving the three paths anywhere else makes a commit red and makes a revert of the hook commit leave the tests red; the choice between the eight-path commit and a literal five-path commit is the owner's, and the relay chose the eight-path commit. The pull-request text is unchanged. The parse script `/tmp/sc-implement-review/check30.py` still shows A 22 entries, B 12, C 8, all 35 allowed paths in a commit and only `tests/asks/test_asks.py` in two commits.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
index 5306d309d..8b127d5f9 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md
@@ -7,7 +7,7 @@ All 35 paths of the allowed list of Task 29 are assigned once below, with `.dev/
 Five paths outside the allowed list also changed; each was accepted by a recorded Ruling (`artifacts/gates/changed-files.md`) and is assigned to the commit of the code it pins:
 - `tests/skills/test_issue_protocol.py` (the pinned launch-prompt digest): commit A.
 - `tests/sweep/test_report.py` (the exact `asks[]` item of one test and one new test): commit B.
-- `tests/cli/test_install_hooks.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md`: commit C. They cannot go earlier: the installer tests expect the new `Stop` registration and the catalogue lists the new hook script, so a commit that holds them without the hook goes red, and a revert of the hook commit alone would leave them red. This is why commit C holds eight paths and not the five that the task text names.
+- `tests/cli/test_install_hooks.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md`: commit C. They cannot go earlier: the installer tests expect the new `Stop` registration and the catalogue lists the new hook script, so a commit that holds them without the hook goes red, and a revert of the hook commit alone would leave them red. This is why commit C holds eight paths and not the five that the task text names; the coordinator's relay of the owner's words (2026-12-18) accepted the eight-path commit, and the ledger line `T30: Ruling:` records it. The submit step checks for exactly these eight paths after commit C.
 
 ## Commit A: the rule and format slice
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T30.AC2 at=.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/commit-plan.md:79-89 anchor="its last commit lists exactly the five hook paths" chk=y,n,n,n family=commit-c-path-set fix=make commit C exactly the five hook paths and move `tests/cli/test_install_hooks.py`, the catalogue template and the G16 step file into commit B (B and C are then red until C lands), or get a recorded Ruling that amends the AC and the task text to the eight-path set, then update the "must list these eight paths" check and the statement of the reason covers="The last commit holds exactly `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py` and the two hook test files" first=start origin=new: commit-plan.md puts three more paths in commit C and tells the submit step to expect eight paths from `git show --name-only --format= HEAD`; the Task 29 Ruling accepted these three paths as changed files, but no Ruling accepts putting them in the last commit.
Saved-probe re-check hit locations (may be empty): family commit-c-path-set (grep -n -F -e "eight paths" artifacts/commit-plan.md): hit locations: 10 and the commit C paths list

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
