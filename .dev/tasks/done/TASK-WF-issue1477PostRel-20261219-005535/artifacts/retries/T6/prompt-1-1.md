a9ec4cb868d82bff12060552eaa13aa69e19a58c
Review one task for spec compliance.

Task brief: ## Task 6: Add one CHANGELOG entry under Unreleased

Depends on: Task 5

In `CHANGELOG.md`, under `## [Unreleased]`, add one heading starting with `### Changed:` (one of the five allowed labels) that says in plain English, with issue 1477, that post-release now starts its helper agents everywhere and leaves `.dev/` files out of its change lists, followed by two short lines: the helper-agent rule is removed, and the additive diff and the `drift` call skip `.dev/`. Follow the format of the existing entries below it.

Acceptance criteria (ids T6.AC1, T6.AC2, ... in bullet order):
- `CHANGELOG.md` holds the new heading under `## [Unreleased]` and above `## [6.5.0]`, and it starts with `### Changed:`.
- Task 6 runs `make sync-dev` first (its output under `.claude/` stays unstaged, never `git add`ed), then `make verify-sync` and `make lint` pass, and `git diff --stat` shows only the files named in Tasks 1 to 6.
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: a9ec4cb868d82bff12060552eaa13aa69e19a58c
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index b1f2a65b9..9a70534bc 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,11 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: post-release starts its helper agents everywhere and leaves `.dev/` out of its change lists (issue 1477)
+
+- The rule that stopped the reading helpers when any `.claude/agents` folder held a file is removed, so a post-release run in IronClaude starts its helpers when a workstream needs them.
+- The additive diff command and `scripts/resolve.py drift` skip every path under `.dev/`, so working records no longer fill the change list or its counts.
+
 ## [6.5.0] - 2026-12-18
 
 Minor release. Read the [6.5.0 release notes](docs/releases/v6.5.0.md).


Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
