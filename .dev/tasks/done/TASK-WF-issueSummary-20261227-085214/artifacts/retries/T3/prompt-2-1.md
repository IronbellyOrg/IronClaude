64e4f378d28172312182a99c2e4a006db6010b67
Review one task for spec compliance.

Task brief: ## Task 3: Delete the three root folders and the root plugin file, and pin their absence

Depends on: Task 2

Covers: REQ-1787003, REQ-1787004

Before deleting, search references for each of the 43 files under `agents/` (21), `commands/` (20) and `skills/` (2) and for `.claude-plugin/plugin.json` with `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, and write the result to `./artifacts/reference-search.md`: one row per file with the search text, the hit count, and each hit that means the root copy with what was done about it. For names shared with maintained copies (such as `SKILL.md`), search the root-relative path. Then remove the 43 files and `.claude-plugin/plugin.json` with `git rm`. Add `agents`, `commands`, `skills` and `.claude-plugin` to `_RETIRED` in `tests/docs/test_retired_docs_absent.py`, replacing the now redundant `commands/sc-git.md` entry only if its coverage stays the same.

Acceptance criteria:
- `ls agents commands skills .claude-plugin` fails for all four.
- The new retirement entries make `uv run pytest tests/docs/test_retired_docs_absent.py -q` fail before the deletion and pass after it. This is the failing-without-the-fix test for the high finding (dead command names in the old socratic-mentor copy) and the medium finding (invalid header in the old agent command copy).
- `./artifacts/reference-search.md` has a row for every removed file, and no live file outside the dated records named in the Constraints still points at a removed path.

AC ids: T3.AC1.. are the Acceptance criteria bullets in order.
Global constraints: - Question D1 is answered "retire" (the repository root is no longer meant to load as a Claude Code plugin): the coordinator's reply of 2026-12-27, from decision run 20261227T084256Z-1787-top-folders made on the owner's order. No file outside `.dev/` is changed until the plan is approved.
- Do not change anything under `plugins/superclaude/`. Do not change `src/superclaude/` except the two root-folder fallbacks in `src/superclaude/cli/install_skill.py`.
- File no follow-up issue (owner's standing order, 2026-12-27). Anything left open is written as a known note in the pull request text; no audit statement gets the outcome "moved to an issue".
- Dated records (`docs/releases/`, `docs/designs/spec-panel-review-loop.md`, `docs/testing/`, `tests/skills/fixtures/review_severity_sweep_edits.yaml` and its twin `.dev/review-severity-rule/sweep-edits.yaml`) stay as written.
- Use `uv run` for every Python command. A full suite run (`uv run pytest -q` or `make test`) needs a slot from the coordinator first: ask before starting it.
- Ledger note: the full-suite runs written in Task 1 and Task 4 are replaced by targeted tests, lint, verify-sync and tests/cli/test_verify_sync_hooks.py (coordinator approval of 2026-12-27). Baseline and after-change results are summaries under ./artifacts/.
Start sha: 64e4f378d28172312182a99c2e4a006db6010b67
Diff against the start snapshot: 
 .claude-plugin/plugin.json                   |  12 -
 agents/sc-README.md                          |  20 -
 agents/sc-backend-architect.md               |  48 --
 agents/sc-business-panel-experts.md          | 247 -------
 agents/sc-deep-research-agent.md             | 185 -----
 agents/sc-deep-research.md                   |  31 -
 agents/sc-devops-architect.md                |  48 --
 agents/sc-frontend-architect.md              |  48 --
 agents/sc-learning-guide.md                  |  48 --
 agents/sc-performance-engineer.md            |  48 --
 agents/sc-pm-agent.md                        | 686 ------------------
 agents/sc-python-expert.md                   |  48 --
 agents/sc-quality-engineer.md                |  48 --
 agents/sc-refactoring-expert.md              |  48 --
 agents/sc-repo-index.md                      |  30 -
 agents/sc-requirements-analyst.md            |  48 --
 agents/sc-root-cause-analyst.md              |  48 --
 agents/sc-security-engineer.md               |  50 --
 agents/sc-self-review.md                     |  33 -
 agents/sc-socratic-mentor.md                 | 280 --------
 agents/sc-system-architect.md                |  48 --
 agents/sc-technical-writer.md                |  48 --
 commands/sc-README.md                        |  20 -
 commands/sc-agent.md                         |  71 --
 commands/sc-analyze.md                       |  98 ---
 commands/sc-brainstorm.md                    | 119 ----
 commands/sc-business-panel.md                | 113 ---
 commands/sc-cleanup.md                       | 112 ---
 commands/sc-design.md                        |  96 ---
 commands/sc-document.md                      |  88 ---
 commands/sc-explain.md                       |  91 ---
 commands/sc-help.md                          | 136 ----
 commands/sc-implement.md                     | 109 ---
 commands/sc-pm.md                            | 591 ----------------
 commands/sc-recommend.md                     | 999 ---------------------------
 commands/sc-reflect.md                       |  87 ---
 commands/sc-research.md                      | 121 ----
 commands/sc-spec-panel.md                    | 435 ------------
 commands/sc-task.md                          | 114 ---
 commands/sc-test.md                          |  93 ---
 commands/sc-troubleshoot.md                  | 120 ----
 commands/sc-workflow.md                      | 115 ---
 docs/developer-guide/review-severity-rule.md |   2 +-
 skills/confidence-check/SKILL.md             | 148 ----
 skills/confidence-check/confidence.ts        | 332 ---------
 tests/docs/test_retired_docs_absent.py       |   5 +
 46 files changed, 6 insertions(+), 6359 deletions(-)

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/developer-guide/review-severity-rule.md b/docs/developer-guide/review-severity-rule.md
index 6a2cab7aaa..a1c64b199a 100644
--- a/docs/developer-guide/review-severity-rule.md
+++ b/docs/developer-guide/review-severity-rule.md
@@ -95,7 +95,7 @@ uv run pytest tests/skills/test_review_severity_rule.py -v
 | Check | What fails it | Test function (in `tests/skills/test_review_severity_rule.py`) |
 |---|---|---|
 | (b) canonical bullets | S1-S5 missing, out of order, or not directly after the binary-verdict bullet in `pragmatic.md` | `test_b_canonical_bullets_follow_binary_verdict_bullet` (uses `canonical_rule_bullets`) |
-| (a) any-severity wording | Phrases such as "any issue of any severity", "regardless of severity", "must still be fixed" in `src/`, `plugins/`, `commands/`, `agents/` | `test_a_no_any_severity_wording_in_tracked_primitives` |
+| (a) any-severity wording | Phrases such as "any issue of any severity", "regardless of severity", "must still be fixed" in `src/`, `plugins/` | `test_a_no_any_severity_wording_in_tracked_primitives` |
 | (c) copies | S1-S3 (and S5 where required) not verbatim in the ten-file set; the `reflect-reviewer.md` grade bullets missing | `test_c_s1_s3_copied_verbatim`, `test_c_reflect_reviewer_grade_bullets_pinned` |
 | (d) cap text | The canonical cap text or the at-cap HALT clause missing | `test_d_canonical_cap_text_in_style`, `test_d_at_cap_clause_present_where_cap_rows_add_it` |
 | (e), (j) edit tables | Any of the 51 cap-edit or 24 sweep-edit rows (counted by their `old:` keys; the test asserts `len(rows) == 51` and `== 24`; fixtures in `tests/skills/fixtures/review_severity_cap_edits.yaml` and `review_severity_sweep_edits.yaml`) not applied | `test_e_every_cap_edits_row_holds`, `test_j_every_sweep_edits_row_holds` |
diff --git a/tests/docs/test_retired_docs_absent.py b/tests/docs/test_retired_docs_absent.py
index 75a94c1c27..49fa0ed286 100644
--- a/tests/docs/test_retired_docs_absent.py
+++ b/tests/docs/test_retired_docs_absent.py
@@ -25,7 +25,8 @@ _RETIRED = [
     "docs/reference/comprehensive-features.md",
     "docs/guides/SuperClaude-Developer-Guide-Commands-Skills-Agents.md",
     "docs/generated/contributor-knowledge-base/commands-skills-cross-reference.md",
-    # The old root copies and root plugin manifest (issue 1787); covers commands/sc-git.md.
+    "commands/sc-git.md",
+    # The old root copies and root plugin manifest (issue 1787).
     "agents",
     "commands",
     "skills",

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=docs/developer-guide/review-severity-rule.md:98 anchor="no live file outside the dated records named in the Constraints still points at a removed path" chk=y,n,n,n family=stale-root-reference fix=List src/ and plugins/ in that row and record the hit in reference-search.md first=start origin=inherited covers="no live file outside the dated records named in the Constraints still points at a removed path": The maintained guide says the wording guard scans the removed commands/ and agents/ folders.
F1.2 sev=blocking trigger=B4 ac=scope at=tests/docs/test_retired_docs_absent.py:28 anchor="replacing the now redundant `commands/sc-git.md` entry only if its coverage stays the same" chk=n,n,n,y family=retired-link-coverage fix=Put commands/sc-git.md back in _RETIRED first=A1 origin=new: The link check matches exact paths, so removing the entry lost its coverage.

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
