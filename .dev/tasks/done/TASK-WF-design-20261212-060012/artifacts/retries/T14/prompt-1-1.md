7dfd37b41ad7925b1be391e9f2cd73f08958033f
Review one task for spec compliance.

Task brief: ## Task 14: Add the unreleased changelog entry

Depends on: Task 7

In `CHANGELOG.md`, directly under `## [Unreleased]` (line 5 at read time), add a subsection `### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)` in the style of the neighbouring `### New command-line group: ...` entries, with two or three plain-English bullets: what the command does (runs the prep phase of a release in a fixed order, runs an early check, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge), that the read-only script `scripts/release_prep.py` has the subcommands `propose` and `check` and ends every call with one `RELEASE_PREP <WORD> ... next: <text>` line, and that the command is never a worker and joins the never-as-worker list. Keep every other entry under `## [Unreleased]` in place.

Acceptance criteria (ids added by the orchestrator):
T14.AC1: The new subsection sits first under `## [Unreleased]` and every previous subsection is still present and unchanged.
T14.AC2: The text has no em dash and no en dash.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 7dfd37b41ad7925b1be391e9f2cd73f08958033f
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index ed542eac8..edd2df1af 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,12 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)
+
+- `/sc:release-prep [X.Y.Z] [--pr <n>]` runs the prep phase of a release in a fixed order (version, changelog, release notes, retire data), runs an early check before it commits, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge. With no version it only proposes one and writes nothing; run it again after the merge to get the commit to test.
+- The read-only script `scripts/release_prep.py` has the subcommands `propose` and `check`, and ends every call with one `RELEASE_PREP <WORD> ... next: <text>` line.
+- The command is for a person and is never a worker: it joins the never-as-worker list in the worker contract, and the routing guide, the user guide and the developer guide name it.
+
 ### ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)
 
 - The ccsession model data (`ccsession-models.json`) is now version `2026-12-10.1`. Tier 4 resolves as GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7, in that order, and `muse-ember-1.1` is added to the picker list (after `glm-5.4`), the 1M context list and the display names ("Muse Ember 1.1"). The review tier data (`review-tiers.default.json`) is version 1.4.0 with the same Tier 4 list and a name and class for the new id. Its `review-seat-5c` seat, the default review panel's third reviewer, still names `muse-ember-1.0` and is not changed. The tests, the packaged golden fixture and the docs that name Tier 4 follow.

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
