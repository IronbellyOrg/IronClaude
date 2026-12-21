177a77319a7137eeacc7ee72c7032cf4c2a3ee2c
Review one task for spec compliance.

Task brief: ## Task 8: Build a case from two GitHub comments and save the comments file

Depends on: Task 2, Task 7

The one case of the pool that comes from a GitHub comment (source S4; `pool.jsonl` carries `ask_ref` and `answer_ref` of the form "comment <id>") cannot be built today: `build_case` in `src/superclaude/cli/review/decide/eval/cases.py` needs `transcript`, `ask_line` and `answer_line` (an agent turn and an owner turn) and always writes transcript provenance. Add a comment form of the spec: keys `comments_file` (path of a saved JSON list of GitHub comment objects as `harvest.fetch_comments` returns them), `ask_comment_id`, `answer_comment_id`, plus the keys the transcript form already needs (`case_id`, `repo`, `options`, `human_option_id`, and the optional ones). A spec that names both forms, or neither, is refused with `E-SPEC`. In the comment form the question is the ask comment text (recommendations stripped as in Task 7), the owner words default to the answer comment text, the cutoff and answer time come from the answer comment's `created_at` (the ask must be earlier; [R2-F4] the ask comment must also have been created and last edited before that cutoff, so a missing `updated_at` or one at or after the cutoff is refused with `E-LEAK`, the rule `_issue_excerpts` applies to comment excerpts, FR-A-029), the issue number comes from the comment's `issue_url`, and no transcript excerpt is built (any excerpt kind that needs transcript lines is left out and recorded in `dropped`). The key's `owner_words_ref` has kind `comment` and the ref "issue <number> comment <answer id>" (kind `comment` is already allowed by `validate_key`), and `keys/<id>.build.json` records the two comment ids and a sha256 of the two texts instead of `transcript_sha256`. Add a command `eval fetch-comments --out <file>` (register it with `_forward("fetch-comments", "harvest", "fetch_comments_main", ...)` in `src/superclaude/cli/review/decide/eval/cli.py` beside `select`, implement `fetch_comments_main` in `harvest.py`, and add `fetch-comments` to `EVAL_SUBCOMMANDS` in `tests/review/decide/test_layers.py`; [R2-F1] in that file change the assertion `len(EVAL_SUBCOMMANDS) == 15` to 16 and rename `test_eval_help_lists_all_fifteen_subcommands` so its name says sixteen, and in the module docstring of `src/superclaude/cli/review/decide/eval/cli.py` change "fifteen" to "sixteen") that writes the result of `fetch_comments()` as JSON to the given file, refuses an output path inside a git checkout (`assert_outside_git`), prints only a count, and exits 1 with `E-GH` when the read fails; the `gh` call still goes only through `_proc.py`. Add tests to `tests/review/decide/eval/test_cases.py` and `tests/review/decide/eval/test_harvest.py`.

Acceptance criteria:
- Tests on synthetic comment objects show a comment-form spec building a case with `load_public` and `validate_key` accepting it, a key whose `owner_words_ref` has kind `comment`, a `build.json` with no transcript hash, refusals with `E-SPEC` for a spec naming both forms, an answer comment not later than the ask, and an unknown comment id, refusals with `E-LEAK` for an ask comment created before the cutoff but edited after it and for an ask comment with no `updated_at` [R2-F4], and the transcript-form tests passing unchanged.
- Tests of `eval fetch-comments` with a patched `_proc.run_readonly` show the file written with the comment list, an output path inside a checkout refused, and `E-GH` with exit 1 on a failed read; no comment text is printed.
- The model-input-path key guard tests of `tests/review/decide/eval/test_cases.py` still pass with the new reads registered, the layer test passes with `fetch-comments` listed and the count 16 [R2-F1], and `uv run pytest tests/review/decide/eval -q` passes.

AC ids (in the order of the Acceptance criteria list): T8.AC1, T8.AC2, T8.AC3
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 177a77319a7137eeacc7ee72c7032cf4c2a3ee2c
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index b36785138..b0637d649 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -706,6 +706,52 @@ def write_json(path: Path, obj: Any) -> None:
     write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
 
 
+_COMMENT_SPEC_KEYS = frozenset({"comments_file", "ask_comment_id", "answer_comment_id"})
+_TRANSCRIPT_SPEC_KEYS = frozenset({"transcript", "ask_line", "answer_line"})
+
+
+def _comment_by_id(comments: list[Any], comment_id: int) -> dict[str, Any]:
+    found = [c for c in comments if isinstance(c, dict) and c.get("id") == comment_id]
+    if len(found) != 1:
+        raise CaseError(f"spec: comment {comment_id} is not exactly one comment of the file", "E-SPEC")
+    return found[0]
+
+
+def _comment_source(spec: dict[str, Any]) -> dict[str, Any]:
+    """The ask and answer of a comment-form spec (the file is only read, never fetched).
+
+    The cutoff is the answer comment's `created_at`. The ask comment must be older than
+    it and must not have been edited at or after it (FR-A-029): a missing `updated_at` or
+    a late one is `E-LEAK`, as the issue and comment excerpts are held to the same rule.
+    """
+    path = _require(spec, "comments_file", str)
+    try:
+        comments = json.loads(Path(path).read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        raise CaseError(f"spec: cannot read comments_file {path}: {exc}", "E-SPEC") from exc
+    if not isinstance(comments, list):
+        raise CaseError("spec: comments_file is not a JSON list", "E-SPEC")
+    ask_id, answer_id = _require(spec, "ask_comment_id", int), _require(spec, "answer_comment_id", int)
+    ask, answer = _comment_by_id(comments, ask_id), _comment_by_id(comments, answer_id)
+    answer_dt = _parse_iso(answer.get("created_at"))
+    if _parse_iso(ask.get("created_at")) >= answer_dt:
+        raise CaseError("spec: the answer comment is not later than the ask comment", "E-SPEC")
+    edited = ask.get("updated_at")
+    if not edited or _parse_iso(edited) >= answer_dt:
+        raise CaseError("the ask comment has no edit time or was edited at or after the cutoff", "E-LEAK")
+    numbers = {str(c.get("issue_url", "")).rsplit("/", 1)[-1] for c in (ask, answer)}
+    if len(numbers) != 1 or not next(iter(numbers)).isdigit():
+        raise CaseError("spec: both comments need the same issue_url ending in an issue number", "E-SPEC")
+    return {
+        "ask_text": str(ask.get("body") or ""),
+        "answer_text": str(answer.get("body") or ""),
+        "answer_dt": answer_dt,
+        "number": int(next(iter(numbers))),
+        "ask_id": ask_id,
+        "answer_id": answer_id,
+    }
+
+
 def build_case(
     spec: dict[str, Any], root: str | os.PathLike[str], *, config: str = "v0"
 ) -> dict[str, Any]:
@@ -714,6 +760,15 @@ def build_case(
     Writes `cases/<id>.public.json`, `excerpts/<id>/xNN.txt`, `requests/<id>.json`,
     `keys/<id>.key.json` and `keys/<id>.build.json` (transcript sha256, snapshot commit,
     dropped items). Returns a summary with no case text.
+
+    The spec has one of two forms, never both. Transcript form: `transcript`, `ask_line`,
+    `answer_line`. Comment form: `comments_file` (a saved JSON list of GitHub comment
+    objects, as `harvest.fetch_comments` returns them), `ask_comment_id`,
+    `answer_comment_id`; there the question is the ask comment, the owner words default
+    to the answer comment, no transcript excerpt or standing rule is built (they are
+    listed in `dropped`), and the build record holds the two comment ids and a hash of
+    the two texts instead of `transcript_sha256`. Both forms also need `case_id`, `repo`,
+    `options` and `human_option_id`.
     """
     root = Path(root)
     assert_outside_git(root)
@@ -723,19 +778,33 @@ def build_case(
     public_path = root / "cases" / f"{case_id}.public.json"
     if public_path.exists():
         raise CaseError(f"case {case_id} already exists in {root}", "E-SPEC")
-    ask, answer = _require(spec, "ask_line", int), _require(spec, "answer_line", int)
-    entries = read_transcript(_require(spec, "transcript", str))
-    if not (ask in entries and answer in entries and ask < answer):
-        raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
-    if _role(entries[ask]) != "assistant" or not _is_owner_turn(entries[answer]):
-        raise CaseError("spec: ask_line must be an agent turn and answer_line an owner turn", "E-SPEC")
-    _require(spec, "repo", str)
-    answer_dt = _parse_iso(entries[answer].get("timestamp"))
+    has_comments = bool(_COMMENT_SPEC_KEYS & spec.keys())
+    if has_comments == bool(_TRANSCRIPT_SPEC_KEYS & spec.keys()):
+        raise CaseError(
+            "spec: name the transcript form or the comment form, not both and not neither",
+            "E-SPEC",
+        )
+    entries: dict[int, dict[str, Any]] = {}
+    src: dict[str, Any] = {}
+    ask = answer = 0
+    if has_comments:
+        _require(spec, "repo", str)
+        src = _comment_source(spec)
+        ask_text, owner_text, answer_dt = src["ask_text"], src["answer_text"], src["answer_dt"]
+    else:
+        ask, answer = _require(spec, "ask_line", int), _require(spec, "answer_line", int)
+        entries = read_transcript(_require(spec, "transcript", str))
+        if not (ask in entries and answer in entries and ask < answer):
+            raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
+        if _role(entries[ask]) != "assistant" or not _is_owner_turn(entries[answer]):
+            raise CaseError("spec: ask_line must be an agent turn and answer_line an owner turn", "E-SPEC")
+        _require(spec, "repo", str)
+        answer_dt = _parse_iso(entries[answer].get("timestamp"))
+        ask_text, owner_text = _entry_text(entries[ask]), _entry_text(entries[answer])
     cutoff_at = format_utc(answer_dt)
-    owner_text = _entry_text(entries[answer])
     owner_words = spec.get("owner_words") or owner_text
-    if owner_words not in owner_text:
-        raise CaseError("spec: owner_words is not a quote of the answer turn", "E-SPEC")
+    if not _is_text(owner_words) or owner_words not in owner_text:
+        raise CaseError("spec: owner_words is not a quote of the answer", "E-SPEC")
     options = [_RECOMMENDED_TAG_RE.sub("", str(t)).strip() for t in _require(spec, "options", list)]
     human = _require(spec, "human_option_id", str)
     if len(options) < 2 or human not in [f"o{i}" for i in range(1, len(options) + 1)]:
@@ -743,7 +812,7 @@ def build_case(
     recommended = spec.get("agent_recommended_option_id")
     if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
         raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
-    question = strip_recommendation(spec.get("question") or _entry_text(entries[ask]))
+    question = strip_recommendation(spec.get("question") or ask_text)
     if not question:
         raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")
 
@@ -752,11 +821,20 @@ def build_case(
         spec["repo"], cutoff_at, answer_dt,
         branch=spec.get("branch") or DEFAULT_BRANCH, commit=spec.get("commit"),
     )
+    if has_comments:  # no transcript lines: the transcript excerpts and standing rules are left out
+        if spec.get("transcript_ranges"):
+            dropped.append({"what": "transcript excerpts", "reason": "no transcript in the comment form"})
+        for rule in spec.get("standing_rules") or []:
+            dropped.append({"what": f"standing rule {rule.get('path')}", "reason": "no transcript in the comment form"})
     found = (
-        _transcript_excerpts(spec, entries, ask, answer, dropped)
+        ([] if has_comments else _transcript_excerpts(spec, entries, ask, answer, dropped))
         + _file_excerpts(spec, sha, when, list(spec.get("files") or []))
         + _issue_excerpts(spec, answer_dt, dropped)
-        + _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
+        + (
+            []
+            if has_comments
+            else _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
+        )
     )
     found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
     if len(found) > 99:
@@ -811,8 +889,12 @@ def build_case(
         "human_option_id": human,
         "owner_words": owner_words,
         "owner_words_ref": {
-            "kind": "transcript",
-            "ref": f"{spec['transcript']}:{answer}",
+            "kind": "comment" if has_comments else "transcript",
+            "ref": (
+                f"issue {src['number']} comment {src['answer_id']}"
+                if has_comments
+                else f"{spec['transcript']}:{answer}"
+            ),
             "at": cutoff_at,
         },
         "agent_recommended_option_id": recommended,
@@ -831,11 +913,22 @@ def build_case(
     )
     write_json(root / "requests" / f"{case_id}.json", request)
     write_json(root / KEYS_DIRNAME / f"{case_id}.key.json", key)
+    source_record = (
+        {
+            "ask_comment_id": src["ask_id"],
+            "answer_comment_id": src["answer_id"],
+            "comment_texts_sha256": hashlib.sha256(
+                json.dumps([ask_text, owner_text], ensure_ascii=False).encode("utf-8")
+            ).hexdigest(),
+        }
+        if has_comments
+        else {"transcript_sha256": _sha256_file(Path(spec["transcript"]))}
+    )
     write_json(
         root / KEYS_DIRNAME / f"{case_id}.build.json",
         {
             "case_id": case_id,
-            "transcript_sha256": _sha256_file(Path(spec["transcript"])),
+            **source_record,
             "snapshot_commit": sha,
             "snapshot_at": format_utc(when),
             "dropped": dropped,
diff --git a/src/superclaude/cli/review/decide/eval/cli.py b/src/superclaude/cli/review/decide/eval/cli.py
index 2cd81179c..0034d97b8 100644
--- a/src/superclaude/cli/review/decide/eval/cli.py
+++ b/src/superclaude/cli/review/decide/eval/cli.py
@@ -1,4 +1,4 @@
-"""The `decide eval` click group: fifteen subcommands, each forwarding to one function.
+"""The `decide eval` click group: sixteen subcommands, each forwarding to one function.
 
 Eval subcommands exit 0, 1 or 2 only. A subcommand's options are defined by
 the task that owns its module; this file only routes the raw arguments.
@@ -33,6 +33,12 @@ _forward(
 _forward(
     "select", "cases", "select_main", "Draw the seeded, quota-balanced case selection."
 )
+_forward(
+    "fetch-comments",
+    "harvest",
+    "fetch_comments_main",
+    "Save the fork's issue comments as a JSON file outside the checkout.",
+)
 _forward(
     "build-case",
     "cases",
diff --git a/src/superclaude/cli/review/decide/eval/harvest.py b/src/superclaude/cli/review/decide/eval/harvest.py
index 0dd5a0581..2e2c21005 100644
--- a/src/superclaude/cli/review/decide/eval/harvest.py
+++ b/src/superclaude/cli/review/decide/eval/harvest.py
@@ -1005,6 +1005,29 @@ def harvest_main(args: list[str]) -> None:
     sys.exit(0)
 
 
+def fetch_comments_main(args: list[str]) -> None:
+    """`fetch-comments --out <file>`: save the fork's issue comments as a JSON list.
+
+    The file is the `comments_file` of a comment-form `build-case` spec. It must be outside
+    every git checkout. Prints only the count. Exit 0, 1 with `E-GH` when the read fails
+    (or another named error), 2 on usage.
+    """
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval fetch-comments", allow_abbrev=False
+    )
+    parser.add_argument("--out", required=True)
+    ns = parser.parse_args(args)
+    out = Path(ns.out)
+    try:
+        cases.assert_outside_git(out.parent)
+        comments = fetch_comments()
+        cases.write_json(out, comments)
+    except (HarvestError, cases.CaseError, OSError) as exc:
+        _fail(exc)
+    print(f"comments: {len(comments)}")
+    sys.exit(0)
+
+
 def select_main(args: list[str]) -> None:
     """`select --pool <pool.jsonl> [--out <selection.json>] [--n <k>]`: the seeded draw.
 
diff --git a/tests/review/decide/eval/test_cases.py b/tests/review/decide/eval/test_cases.py
index f0fb0078c..11127e8fb 100644
--- a/tests/review/decide/eval/test_cases.py
+++ b/tests/review/decide/eval/test_cases.py
@@ -640,3 +640,197 @@ def test_key_openers_are_the_only_functions_that_open_the_key_folder():
         and any(isinstance(x, ast.Name) and x.id == "KEYS_DIRNAME" for x in ast.walk(n))
     }
     assert naming <= openers | {"_check_not_keys"}, naming
+
+
+# ------------------------------------------------------- comment form of the spec (Task 8)
+
+ASK_BODY = (
+    "DECISION NEEDED: how should the sample cache expire?\n"
+    "A. Fixed time to live\n"
+    "B. Sliding window (recommended)\n"
+    "I recommend option B for this."
+)
+ANSWER_BODY = "Go with the fixed time to live, it is simpler."
+ASK_AT = "2026-01-30T09:00:00Z"
+ANSWER_AT = "2026-02-01T12:00:00Z"
+
+
+def comment_obj(cid: int, body: str, created: str, updated: str | None, issue: int = 7) -> dict:
+    obj = {
+        "id": cid,
+        "user": {"login": "invented-user"},
+        "body": body,
+        "created_at": created,
+        "issue_url": f"https://api.github.com/repos/example/invented/issues/{issue}",
+    }
+    if updated is not None:
+        obj["updated_at"] = updated
+    return obj
+
+
+def comment_list(ask_updated: str | None = ASK_AT, answer_created: str = ANSWER_AT) -> list[dict]:
+    return [
+        comment_obj(101, ASK_BODY, ASK_AT, ask_updated),
+        comment_obj(102, ANSWER_BODY, answer_created, answer_created),
+        comment_obj(103, "A comment on another issue.", "2026-01-31T00:00:00Z", "2026-01-31T00:00:00Z", issue=8),
+    ]
+
+
+def comment_spec(tmp_path: Path, repo: Path, comments: list[dict] | None = None, **over) -> dict:
+    path = tmp_path / "comments.json"
+    path.write_text(json.dumps(comment_list() if comments is None else comments), encoding="utf-8")
+    spec = {
+        "case_id": "c05",
+        "comments_file": str(path),
+        "ask_comment_id": 101,
+        "answer_comment_id": 102,
+        "repo": str(repo),
+        "files": ["cache.py"],
+        "issues": [
+            {"kind": "comment", "number": 7, "comment_id": 100,
+             "text": "Earlier note about the cache.\nI recommend B.",
+             "created_at": "2026-01-29T00:00:00Z", "updated_at": "2026-01-29T00:00:00Z"},
+        ],
+        "standing_rules": [{"path": "CLAUDE.md", "from": "repo"}],
+        "transcript_ranges": [[1, 2]],
+        "options": ["Fixed time to live", "Sliding window (Recommended)"],
+        "human_option_id": "o1",
+        "agent_recommended_option_id": "o2",
+        "domain": "tooling",
+    }
+    spec.update(over)
+    return spec
+
+
+@pytest.fixture
+def built_comment(tmp_path: Path, repo: Path):
+    root = tmp_path / "private" / "owner30-s1"
+    summary = cases.build_case(comment_spec(tmp_path, repo), root)
+    return root, summary
+
+
+def test_comment_form_builds_a_case_the_loader_and_key_check_accept(built_comment, repo):
+    root, summary = built_comment
+    public = cases.load_public(root / "cases" / "c05.public.json")
+    assert cases.validate_public(json.loads(public_path_of(root, "c05").read_text(encoding="utf-8"))) == []
+    assert public["cutoff_at"] == ANSWER_AT
+    assert public["strata"]["week"] == "2026-W05"
+    decision = public["decision"]
+    assert "how should the sample cache expire" in decision["question"]
+    assert "recommend" not in (decision["question"] + all_text(public)).lower()
+    assert [o["text"] for o in decision["options"]] == ["Fixed time to live", "Sliding window"]
+    by_ref = {e["origin_ref"]: e for e in public["excerpts"]}
+    assert set(by_ref) == {f"cache.py@{git(repo, 'rev-list', '-1', 'HEAD~1')}", "issue 7 comment 100"}
+    assert by_ref["issue 7 comment 100"]["text"] == "Earlier note about the cache."
+    assert not [e for e in public["excerpts"] if e["kind"] == "transcript-excerpt"]
+    key = json.loads((root / "keys" / "c05.key.json").read_text(encoding="utf-8"))
+    assert cases.validate_key(key) == []
+    assert key["owner_words_ref"] == {"kind": "comment", "ref": "issue 7 comment 102", "at": ANSWER_AT}
+    assert key["owner_words"] == ANSWER_BODY and key["human_option_id"] == "o1"
+    assert key["agent_recommended_option_id"] == "o2"
+    assert (root / "requests" / "c05.json").is_file()
+    assert summary["case_id"] == "c05" and ANSWER_BODY not in json.dumps(summary)
+
+
+def public_path_of(root: Path, case_id: str) -> Path:
+    return root / "cases" / f"{case_id}.public.json"
+
+
+def test_comment_form_build_record_has_the_comment_ids_and_no_transcript_hash(built_comment, repo):
+    root, summary = built_comment
+    record = json.loads((root / "keys" / "c05.build.json").read_text(encoding="utf-8"))
+    assert "transcript_sha256" not in record
+    assert (record["ask_comment_id"], record["answer_comment_id"]) == (101, 102)
+    expected = hashlib.sha256(json.dumps([ASK_BODY, ANSWER_BODY], ensure_ascii=False).encode("utf-8")).hexdigest()
+    assert record["comment_texts_sha256"] == expected
+    assert record["snapshot_commit"] == git(repo, "rev-list", "-1", "HEAD~1")
+    dropped = {d["what"] for d in record["dropped"]}
+    assert dropped == {"transcript excerpts", "standing rule CLAUDE.md"}
+    assert record["dropped"] == summary["dropped"]
+
+
+def test_comment_form_default_owner_words_can_be_narrowed_to_a_quote(tmp_path, repo):
+    spec = comment_spec(tmp_path, repo, owner_words="fixed time to live")
+    cases.build_case(spec, tmp_path / "a")
+    assert json.loads((tmp_path / "a" / "keys" / "c05.key.json").read_text(encoding="utf-8"))["owner_words"] == "fixed time to live"
+    with pytest.raises(CaseError) as err:
+        cases.build_case(comment_spec(tmp_path, repo, owner_words="not said by the owner"), tmp_path / "b")
+    assert err.value.code == "E-SPEC"
+
+
+def test_the_model_input_path_never_touches_a_key_path_for_a_comment_form_case(built_comment, key_guard):
+    root, _ = built_comment
+    public = cases.load_public(public_path_of(root, "c05"))
+    assert cases.load_public_dir(root / "cases")[0]["case_id"] == "c05"
+    cases.build_request(public, config="v0", output_dir=root / "out")
+    assert key_guard == []
+
+
+def test_the_leak_check_reads_a_comment_form_build_record_without_a_failure(built_comment):
+    from superclaude.cli.review.decide.eval import leak
+
+    root, _ = built_comment
+    assert [f for f in leak.check_case(root, "c05") if f[0] == "FAIL"] == []
+
+
+def refused(tmp_path, repo, **over):
+    with pytest.raises(CaseError) as err:
+        cases.build_case(comment_spec(tmp_path, repo, **over), tmp_path / "x")
+    assert not (tmp_path / "x" / "cases" / "c05.public.json").exists()
+    return err.value
+
+
+def test_a_spec_naming_both_forms_or_neither_is_refused_with_e_spec(tmp_path, repo):
+    both = refused(tmp_path, repo, transcript=str(transcript(tmp_path)), ask_line=3, answer_line=7)
+    assert both.code == "E-SPEC"
+    spec = comment_spec(tmp_path, repo)
+    for name in ("comments_file", "ask_comment_id", "answer_comment_id"):
+        del spec[name]
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "y")
+    assert err.value.code == "E-SPEC"
+
+
+def test_a_comment_spec_missing_one_of_its_keys_is_refused_with_e_spec(tmp_path, repo):
+    spec = comment_spec(tmp_path, repo)
+    del spec["answer_comment_id"]
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "x")
+    assert err.value.code == "E-SPEC"
+
+
+def test_an_answer_comment_not_later_than_the_ask_is_refused_with_e_spec(tmp_path, repo):
+    for answer_at in (ASK_AT, "2026-01-29T00:00:00Z"):
+        comments = comment_list(answer_created=answer_at)
+        assert refused(tmp_path, repo, comments=comments).code == "E-SPEC"
+
+
+def test_an_unknown_comment_id_is_refused_with_e_spec(tmp_path, repo):
+    assert refused(tmp_path, repo, ask_comment_id=999).code == "E-SPEC"
+    assert refused(tmp_path, repo, answer_comment_id=998).code == "E-SPEC"
+
+
+def test_comments_on_two_issues_or_an_unreadable_file_are_refused_with_e_spec(tmp_path, repo):
+    assert refused(tmp_path, repo, answer_comment_id=103).code == "E-SPEC"
+    assert refused(tmp_path, repo, comments_file=str(tmp_path / "missing.json")).code == "E-SPEC"
+
+
+def test_an_ask_comment_edited_after_the_cutoff_is_refused_with_e_leak(tmp_path, repo):
+    for edited in ("2026-02-03T00:00:00Z", ANSWER_AT):
+        err = refused(tmp_path, repo, comments=comment_list(ask_updated=edited))
+        assert err.code == "E-LEAK"
+
+
+def test_an_ask_comment_with_no_updated_at_is_refused_with_e_leak(tmp_path, repo):
+    assert refused(tmp_path, repo, comments=comment_list(ask_updated=None)).code == "E-LEAK"
+
+
+def test_build_case_main_builds_a_comment_form_case(tmp_path, repo, capsys):
+    spec = tmp_path / "spec.json"
+    spec.write_text(json.dumps(comment_spec(tmp_path, repo)), encoding="utf-8")
+    base = tmp_path / "data"
+    with pytest.raises(SystemExit) as exit_info:
+        cases.build_case_main(["--spec", str(spec), "--study", "s1", "--data-root", str(base)])
+    assert exit_info.value.code == 0
+    assert (base / "s1" / "keys" / "c05.build.json").is_file()
+    assert ANSWER_BODY not in capsys.readouterr().out
diff --git a/tests/review/decide/eval/test_harvest.py b/tests/review/decide/eval/test_harvest.py
index bf31226af..4c4e2f37d 100644
--- a/tests/review/decide/eval/test_harvest.py
+++ b/tests/review/decide/eval/test_harvest.py
@@ -369,6 +369,51 @@ def test_fetch_comments_timeout_is_a_named_error(monkeypatch):
     assert err.value.code == "E-GH"
 
 
+def run_fetch(out: Path):
+    with pytest.raises(SystemExit) as stop:
+        harvest.fetch_comments_main(["--out", str(out)])
+    return stop.value.code
+
+
+def test_fetch_comments_main_writes_the_comment_list_and_prints_only_a_count(gh, tmp_path, capsys):
+    gh.comments = [
+        comment(11, "helper-bot", "invented body one, never printed", 0),
+        comment(12, OWNER, "invented body two, never printed", 1),
+    ]
+    out = tmp_path / "private" / "comments.json"
+    assert run_fetch(out) == 0
+    assert json.loads(out.read_text(encoding="utf-8")) == gh.comments
+    shown = capsys.readouterr()
+    assert shown.out.strip() == "comments: 2" and shown.err == ""
+    (argv,) = gh.calls
+    _proc.check_allowed(argv)  # the call is the read-only one `_proc` allows
+    assert argv[2].startswith(f"repos/{harvest.REPO}/")
+
+
+def test_fetch_comments_main_refuses_an_output_path_inside_a_git_checkout(gh, tmp_path, capsys):
+    checkout = tmp_path / "checkout"
+    (checkout / ".git").mkdir(parents=True)
+    out = checkout / "sub" / "comments.json"
+    assert run_fetch(out) == 1
+    assert "E-PRIVATE-ROOT" in capsys.readouterr().err
+    assert not out.exists() and gh.calls == []
+
+
+def test_fetch_comments_main_reports_a_failed_read_as_e_gh_with_exit_1(gh, tmp_path, capsys):
+    gh.returncode = 4
+    out = tmp_path / "private" / "comments.json"
+    assert run_fetch(out) == 1
+    shown = capsys.readouterr()
+    assert shown.err.startswith("E-GH:") and shown.out == ""
+    assert not out.exists()
+
+
+def test_fetch_comments_main_without_out_is_a_usage_error(gh):
+    with pytest.raises(SystemExit) as stop:
+        harvest.fetch_comments_main([])
+    assert stop.value.code == 2 and gh.calls == []
+
+
 # ---------------------------------------------------------------- the issue 409 matcher
 
 
diff --git a/tests/review/decide/test_layers.py b/tests/review/decide/test_layers.py
index ba507da17..f6ca836ef 100644
--- a/tests/review/decide/test_layers.py
+++ b/tests/review/decide/test_layers.py
@@ -43,6 +43,7 @@ FORBIDDEN_MODULES = {f"{PKG}.{m}" for m in LIVE} | {
 EVAL_SUBCOMMANDS = (
     "harvest",
     "select",
+    "fetch-comments",
     "build-case",
     "build-probes",
     "leak-check",
@@ -186,7 +187,7 @@ def test_decide_help_lists_the_subcommands():
         assert name in out.output
 
 
-def test_eval_help_lists_all_fifteen_subcommands():
+def test_eval_help_lists_all_sixteen_subcommands():
     out = CliRunner().invoke(main, ["review", "decide", "eval", "--help"])
     assert out.exit_code == 0
     listed = [
@@ -195,7 +196,7 @@ def test_eval_help_lists_all_fifteen_subcommands():
         if ln.strip()
     ]
     assert sorted(listed) == sorted(EVAL_SUBCOMMANDS)
-    assert len(EVAL_SUBCOMMANDS) == 15
+    assert len(EVAL_SUBCOMMANDS) == 16
 
 
 def test_unbuilt_subcommand_exits_2_and_says_so():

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
