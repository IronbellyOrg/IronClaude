f3fbb0324f7e936319a500896a6b7c8db24e17f0
Review one task for spec compliance.

Task brief: ## Task 9: Add the changelog entries and run the whole check

Depends on: Task 8

Edit `CHANGELOG.md` under `## [Unreleased]`: add `### Changed: /sc:release asks nothing and waits instead of stopping (issue 1469)` with three short bullets (no typed go and no `--go`; it waits in the background for the two merges with `branch-landed.sh`; the typed publish, merge-back and close lines became `release.sh publish`, `back` and `close`, plus `wait`), and `### Removed: the typed go and the REVIEW hand-offs of /sc:release (issue 1469)` with one bullet naming what went (the go prompt and `go merge-back` line, `--go` and `go_mismatch`, the `partial` result of a declined tag, the hand-off text, and the tests that pinned that prose). Plain English, no em or en dashes. Then run `make sync-dev` and `make verify-sync`, `make lint`, `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/release_prep/test_parity.py tests/core/test_how_we_work_routing_table.py -q`, and `git diff --stat origin/integration` to count lines added and removed, code and tests apart, for the pull request body (which also names what was reused: `branch-landed.sh`, `poll-ci-checks.sh`, `record.sh check`, `release_prep.py check`, and `release.sh`'s own readers, `shape`, `checks`, `do_merge` and `tag_message_parent`), and which docs pages beyond the issue's list it edited (`release-pipeline.md`, `commands.md`) and why, and that the two closed-ledger tests were deleted.

Acceptance criteria (ids added by the orchestrator):
- T9.AC1: Both new headings in `CHANGELOG.md` start with one of the five labels.
- T9.AC2: `make verify-sync` and `make lint` pass and the listed pytest files pass; nothing under `.claude/` (except `.claude/settings.json`) is staged.
- T9.AC3: The line counts (code and tests apart, added and removed) are written to `.dev/issues/1469/worker-status.md` for the pull request body.
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: f3fbb0324f7e936319a500896a6b7c8db24e17f0
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index e8ad43878..ec73504ab 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,17 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: `/sc:release` asks nothing and waits instead of stopping (issue 1469)
+
+- There is no typed go. The commit it merges, tags and checks is the record commit that `record.sh check` prints; `release.sh merge` and `tag` no longer take `--go`, and `tag` reads its title from the release notes of that commit.
+- Where it used to stop at a review hand-off, it waits in the background (`release.sh wait`, which reads the pull request with `branch-landed.sh`) for an approval or the release owner's merge, then carries on from `release.sh state`. It does so for the release pull request and for the merge-back.
+- The typed publish, merge-back merge and issue-closing lines of the skill are now the `release.sh` subcommands `publish`, `back` and `close`. Each is safe to rerun. `close` fills `templates/result.md`, posts it once with its marker, reads it back, closes the open row issues as "not planned" and then the parent.
+
+### Removed: the typed go and the review hand-offs of `/sc:release` (issue 1469)
+
+- The go prompt, the declined or unanswered go, the separate `go merge-back` line, the go asked again before closing issues, `--go` with its `go_mismatch` stop, the `partial` result of a declined tag, and the review hand-off text that told a person to merge and run the command again.
+- The tests that only pinned that wording, and the two tests of the closed review ledger of issue 1385 (they named tests that no longer exist).
+
 ### Changed: the iteration planning skill was stripped and finished
 
 - `/sc:iteration-plan` keeps its flow and every script that replaces model work, and loses the machinery around them: the run lock and take-over, install fingerprints, receipts, per-wave hashes, quiet times, the worker guard hook, the review ledger rounds and fix maps, the seven-state apply journal, the watcher-readiness check and the publish wave. A run is now a plain log (`record.md`) and a small `state.json`; the one review has one re-check; `apply` keeps a plain `apply-log.tsv`.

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
