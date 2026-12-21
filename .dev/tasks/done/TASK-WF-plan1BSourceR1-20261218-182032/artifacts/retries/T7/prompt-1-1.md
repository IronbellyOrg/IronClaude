87616f299b34e503ceb341723cb7c28fb05bed0b
Review one task for spec compliance.

Task brief: ## Task 7: Strip recommendations from every excerpt kind

Change `build_case` (which calls `strip_recommendation` at the question) and the excerpt builders `_issue_excerpts`, `_file_excerpts` and `_rule_excerpts` in `src/superclaude/cli/review/decide/eval/cases.py`, and add tests to `tests/review/decide/eval/test_cases.py`. `strip_recommendation` already runs over the question and the transcript excerpts (`_transcript_excerpts`); it now also runs over the text of issue and comment excerpts, repository-file excerpts and standing-rule excerpts before their sha256 is computed, so an agent's stated pick or `(recommended)` tag cannot stay in any excerpt of a case. The schema flag `recommendation_stripped: true` that `validate_public` requires therefore holds for every excerpt kind. The per-excerpt sha256 in the public file is of the stripped text.

Acceptance criteria:
- Tests on synthetic inputs show an issue comment, a repository file and a standing-rule file each containing an invented "(recommended)" tag and an invented "I recommend option B" line coming out of `build_case` without them, with sha256 values that match the stripped text, and `load_public` accepting the result.
- The existing case-building tests of `tests/review/decide/eval/test_cases.py` pass and the model-input-path key guard test still passes.

AC ids (in the order of the Acceptance criteria list): T7.AC1, T7.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 87616f299b34e503ceb341723cb7c28fb05bed0b
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index db9762f7b..b36785138 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -454,6 +454,12 @@ def strip_recommendation(text: str) -> str:
     return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
 
 
+def _strip_excerpt(text: str) -> str:
+    """`strip_recommendation`, but a text with no recommendation keeps its exact bytes."""
+    stripped = strip_recommendation(text)
+    return text if stripped == text.strip() else stripped
+
+
 def _secret_hit(text: str) -> bool:
     return any(rx.search(text) for rx in _SECRET_RES)
 
@@ -615,7 +621,7 @@ def _file_excerpts(
             "kind": "file",
             "origin_ref": f"{p}@{sha}",
             "at": when,
-            "text": _git_file(spec["repo"], sha, p),
+            "text": _strip_excerpt(_git_file(spec["repo"], sha, p)),
         }
         for p in paths
     ]
@@ -641,7 +647,12 @@ def _issue_excerpts(
             dropped.append({"what": ref, "reason": "created or edited at or after the cutoff"})
             continue
         out.append(
-            {"kind": kind, "origin_ref": ref, "at": edited_dt, "text": str(item.get("text", ""))}
+            {
+                "kind": kind,
+                "origin_ref": ref,
+                "at": edited_dt,
+                "text": _strip_excerpt(str(item.get("text", ""))),
+            }
         )
     return out
 
@@ -679,7 +690,8 @@ def _rule_excerpts(
             at, ref = parse_utc(dated), f"{path}@{dated}"
         if _six_word_overlap(text, owner_words):
             raise CaseError(f"standing rule {path} records the case's own answer", "E-LEAK")
-        out.append({"kind": "file", "origin_ref": ref, "at": at, "text": text})
+        # the answer-overlap check above ran on the raw text; strip only what is shown
+        out.append({"kind": "file", "origin_ref": ref, "at": at, "text": _strip_excerpt(text)})
     return out
 
 
diff --git a/tests/review/decide/eval/test_cases.py b/tests/review/decide/eval/test_cases.py
index 808daab17..f0fb0078c 100644
--- a/tests/review/decide/eval/test_cases.py
+++ b/tests/review/decide/eval/test_cases.py
@@ -9,6 +9,7 @@ from __future__ import annotations
 
 import ast
 import builtins
+import hashlib
 import importlib
 import inspect
 import io
@@ -216,6 +217,36 @@ def test_recommendation_is_stripped_and_kept_only_in_the_key(built):
     }
 
 
+def test_recommendation_is_stripped_from_issue_comment_file_and_rule_excerpts(tmp_path, repo):
+    tag = "Sliding window (recommended)"
+    pick = "I recommend option B for this."
+    (repo / "notes.md").write_text(f"Notes line.\n{tag}\n{pick}\nLast line.\n", encoding="utf-8")
+    (repo / "CLAUDE.md").write_text(f"{RULE_TEXT}\n{pick}\nRule tail.\n", encoding="utf-8")
+    git(repo, "add", ".")
+    git(repo, "commit", "-q", "-m", "v1b", date="2026-01-20T00:00:00Z")
+    snapshot = git(repo, "rev-parse", "HEAD")
+    comment = {"kind": "comment", "number": 7, "comment_id": 5, "text": f"Comment head.\n{tag}\n{pick}",
+               "created_at": "2026-01-11T00:00:00Z", "updated_at": "2026-01-12T00:00:00Z"}
+    issue = {"kind": "issue", "number": 7, "text": f"Issue head {tag}\n{pick}\nIssue tail.",
+             "created_at": "2026-01-10T00:00:00Z", "updated_at": "2026-01-12T00:00:00Z"}
+    spec = make_spec(tmp_path, repo, files=["notes.md"], commit=snapshot, issues=[issue, comment])
+    root = tmp_path / "private" / "owner30-s1"
+    cases.build_case(spec, root)
+    public = public_of(root)  # load_public checks the schema and every sha256
+    by_ref = {e["origin_ref"]: e for e in public["excerpts"]}
+    expected = {
+        f"notes.md@{snapshot}": "Notes line.\nLast line.",
+        f"CLAUDE.md@{snapshot}": f"{RULE_TEXT}\nRule tail.",
+        "issue 7": "Issue tail.",
+        "issue 7 comment 5": "Comment head.",
+    }
+    for ref, text in expected.items():
+        assert by_ref[ref]["text"] == text
+        assert by_ref[ref]["sha256"] == hashlib.sha256(text.encode("utf-8")).hexdigest()
+    assert "recommend" not in all_text(public).lower()
+    assert public["recommendation_stripped"] is True
+
+
 def test_bundle_files_and_transcript_hash_are_recorded(built):
     root, _ = built
     record = json.loads((root / "keys" / "c07.build.json").read_text(encoding="utf-8"))

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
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
