72b46eaaa75af368a8b7bf01183271bbe9dfaba1
Review one task for spec compliance.

Task brief: ## Task 3: Resolve a blocker's repository from `repository_url` in the QA reads

In `<skill>/scripts/lib/qa.py`, `_blocked_by` (line 431) takes the blocker repository from `(blk.get("repository") or {}).get("full_name")` and falls back to the story's own repository, so a blocker whose payload carries only `repository_url` is attributed to the wrong repository. Use `snapshot.blocker_repo(blk, default)` (`lib/snapshot.py` line 131; `snapshot.py` line 300 already uses it) and keep the formatting: a blocker in a configured repository becomes its key through `keymod.format_key`, any other becomes `<owner/name>#<number>` (through `render.untrusted_title` as before).

Failing-first test in `<tests>/test_review_loop.py` (its qa live fixture is at lines 378 to 387; `test_external_blockers.py` and `test_blocked_by_read.py` have no such fixture): a blocker payload with only `repository_url` of another configured repository is written to `qa/live/links/issues.tsv` as that repository's key; one with a repository outside the config is written as `owner/name#N`; one with neither field keeps the story's own repository.

Acceptance criteria:
- The three cases pass after the change and the first fails on the base commit.
- `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_external_blockers.py <tests>/test_blocked_by_read.py -q` passes and `<tests>/test_untrusted_sites.py` still passes.

AC ids (source order):
T3.AC1: The three cases pass after the change and the first fails on the base commit.
T3.AC2: `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_external_blockers.py <tests>/test_blocked_by_read.py -q` passes and `<tests>/test_untrusted_sites.py` still passes.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 72b46eaaa75af368a8b7bf01183271bbe9dfaba1
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
index 874636e60..c00c9bca3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
@@ -437,15 +437,22 @@ def _blocked_by(r: _Reads) -> None:
             continue
         names = []
         for blk in got:
-            brepo = str(
-                (blk.get("repository") or {}).get("full_name") or r.repos[prefix]
-            ).lower()
+            brepo = snapshot.blocker_repo(
+                blk, r.repos[prefix]
+            )  # the REST list names the repository by `repository_url` only
             names.append(
                 keymod.format_key(r.repo_keys[brepo], int(blk["number"]))
                 if brepo in r.repo_keys
-                else f"{brepo}#{blk['number']}"
+                else render.untrusted_title(f"{brepo}#{blk['number']}")
             )
-        r.row(key)["blocked_by"] = ",".join(sorted(names, key=links.order_key))
+        if not all(
+            keymod.RE_EXTERNAL.fullmatch(n) or KEY_RX.fullmatch(n) for n in names
+        ):  # a repository name that is not an owner/name pair cannot be named: unknown, never no blocker
+            r.row(key)["blocked_by"] = "unknown"
+            continue
+        r.row(key)["blocked_by"] = ",".join(
+            sorted(names, key=keymod.sort_key)
+        )  # display keys first, then external ones (`<owner>/<name>#<number>`)
 
 
 def _parent(r: _Reads) -> None:
diff --git a/tests/skills/iteration_plan/test_review_loop.py b/tests/skills/iteration_plan/test_review_loop.py
index 24a782df8..5e33e53e3 100644
--- a/tests/skills/iteration_plan/test_review_loop.py
+++ b/tests/skills/iteration_plan/test_review_loop.py
@@ -389,6 +389,69 @@ def test_the_live_reads_of_the_links_target_hold_state_assignees_blockers_parent
     )
 
 
+def test_a_blocker_that_carries_only_repository_url_is_read_in_its_own_repository(
+    plan_box, capsys
+):
+    link_box(plan_box)
+    plan_box.world.blocked[("sample-org/web", 13)] = [
+        {  # another configured repository, named only by the REST url
+            "number": 12,
+            "state": "open",
+            "repository_url": "https://api.github.com/repos/sample-org/docs",
+        },
+        {  # a repository outside the team file
+            "number": 7,
+            "state": "open",
+            "repository_url": "https://api.github.com/repos/other-org/lib",
+        },
+        {"number": 5, "state": "open"},  # neither field: the story's own repository
+        {  # the nested form still works
+            "number": 3,
+            "state": "open",
+            "repository": {"full_name": "sample-org/docs"},
+        },
+    ]
+    code, line, _ = plan_box.qa(capsys, "links")
+    assert code == 0, line
+    rows = {
+        r["key"]: r
+        for r in tables.read(
+            plan_box.run.p("qa", "live", "links", "issues.tsv"), "qa-issues.tsv"
+        )
+    }
+    assert set(rows["WEB-13"]["blocked_by"].split(",")) == {
+        "DOCS-12",
+        "other-org/lib#7",
+        "WEB-5",
+        "DOCS-3",
+    }
+    assert (
+        rows["WEB-13"]["blocked_by"].split(",")[-1] == "other-org/lib#7"
+    )  # external last
+
+
+def test_a_blocker_repository_that_is_not_an_owner_and_name_makes_the_read_unknown(
+    plan_box, capsys
+):
+    link_box(plan_box)
+    plan_box.world.blocked[("sample-org/web", 13)] = [
+        {
+            "number": 9,
+            "state": "open",
+            "repository_url": "https://api.github.com/repos/a b/c d",
+        }
+    ]
+    code, line, _ = plan_box.qa(capsys, "links")
+    assert code == 0, line
+    rows = {
+        r["key"]: r
+        for r in tables.read(
+            plan_box.run.p("qa", "live", "links", "issues.tsv"), "qa-issues.tsv"
+        )
+    }
+    assert rows["WEB-13"]["blocked_by"] == "unknown"  # never read as no blocker
+
+
 def test_reads_only(plan_box, capsys):
     link_box(plan_box)
     plan_box.qa(capsys)


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `_blocked_by` is registered only in the READERS table of lib/qa.py (`blocked-by-links-of-every-key-a-link-report-names`); `snapshot.blocker_repo` already serves lib/snapshot.py line 300 and is unchanged. The `blocked_by` column it writes is read by later code through keys.sort_key / the qa-issues.tsv schema; the sort now uses `keymod.sort_key` (display keys first, then `<owner>/<name>#<n>`) because `links.order_key` raises on an external name (a latent crash of the old code for any blocker outside the team file). No dependent outside the diff.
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
