78971baacc196d60811f1cb0cf649bcd52263ddb
Review one task for spec compliance.

Task brief: ## Task 11: Classify the write-verb lines of the new skill and command in test_worker_contract.py

Depends on: Task 10

The write-verb audit in `tests/skills/test_worker_contract.py` (`AUDIT_ROOTS` covers the skills, commands and agents folders; `_check_all_classified` fails on any hit not keyed in `WRITE_VERB_CLASSIFICATION`) will report the lines of `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` and `src/superclaude/commands/release-prep.md` that hold `git add`, `git commit`, `git push`, `gh pr` or `gh api`. Run the audit, then add one row per reported hit to `WRITE_VERB_CLASSIFICATION`, keyed `(repo-relative path, verbs, stripped line)` with the value `("never-worker", <reason>)` where the reason is a module constant in the style of `_CLOSEOUT_REASON`, for example "/sc:release-prep is on the never-as-worker list; its stage and commit lines run only in a person's session and the skill never pushes or merges". The design expects about 2 rows (the stage line and the commit line); record the real count. Prose lines that forbid a verb should be reworded in Task 6 or 7 to drop the prefix instead of getting a row, unless a row is simpler.

Acceptance criteria (ids added by the orchestrator):
T11.AC1: `uv run pytest tests/skills/test_worker_contract.py -v` passes with no unclassified write-verb hit and no stale row for the new files.
T11.AC2: Every new row uses the category `never-worker` or `read-only` as the file's `_CATEGORY_RE` allows, with a non-empty reason.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 78971baacc196d60811f1cb0cf649bcd52263ddb
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b5c734dba..3c11e250a 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -2906,6 +2906,11 @@ _CLOSEOUT_REASON = (
     "/sc:closeout is on the never-as-worker list; its pull request and issue reads "
     "and writes run only in the coordinator or person session"
 )
+_RELEASE_PREP_SKILL = "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
+_RELEASE_PREP_REASON = (
+    "/sc:release-prep is on the never-as-worker list; its stage and commit lines run only "
+    "in a person's own session, after the check, and it never pushes or merges"
+)
 _IMPLEMENT_COMMIT_STEP_REASON = (
     "the per-task commit step is off under --unattended (WC-9); "
     "/sc:implement is converted in P4"
@@ -4324,6 +4329,18 @@ WRITE_VERB_CLASSIFICATION = {
         "gh pr",
         'pj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || term_out kept why=lookup_failed',
     ): ("never-worker", _CLOSEOUT_REASON),
+    # /sc:release-prep (issue 1321): the stage line and the commit line of the skill, run
+    # only in a person's own session after the early check (the skill pushes and merges nothing).
+    (
+        _RELEASE_PREP_SKILL,
+        "git add",
+        "- Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`",
+    ): ("never-worker", _RELEASE_PREP_REASON),
+    (
+        _RELEASE_PREP_SKILL,
+        "git commit",
+        '- and commit with `git commit -m "chore(release): prepare X.Y.Z"`',
+    ): ("never-worker", _RELEASE_PREP_REASON),
 }
 
 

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
