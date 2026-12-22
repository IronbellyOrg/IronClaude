9c5340f3c460153607cf2dc130269b3f2c479f11
Review one task for spec compliance.

Task brief: ## Task 11: Build the 16 cases, the 3 development cases and the 14 probe items

Depends on: Task 3, Task 7, Task 8, Task 10

Build one case bundle for each of the 16 chosen ids with `eval build-case` (spec format: the docstring of `build_case` in `src/superclaude/cli/review/decide/eval/cases.py`; each spec is made from the `ask_ref` and `answer_ref` of the row in `pool.jsonl`, with the case ids `c01` to `c16` in walk order) into the private study root. The cases that come from session transcripts use the transcript form. The one case that comes from a GitHub comment uses the comment form of Task 8 with `comments_file` set to `~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`; when that file does not exist, build every other case first and then end the task with one `DECISION NEEDED:` line that names the exact command for the coordinator to run: `uv run superclaude review decide eval fetch-comments --out ~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`. When the task is run again after that file exists, ids already built are skipped (`build_case` refuses an existing id) and only the missing case is built. Build 3 development cases with `--dev` into `dev/` from three invented transcripts and an invented throwaway git repository that the task creates in `~/.local/share/superclaude/decide-eval/dev-repo/` (a folder beside the private roots, not under `dev/`, because the build root must be outside any git repository; it holds invented files and one commit dated before the invented answers; the development specs set `repo` to it and `commit` to that commit; no real session text and no real repository file is used), and the 14 calibration probe items with `eval build-probes` into `probes/` from an invented spec of 14 items (6 synthetic pairs including two `insufficient_evidence` examples, 6 subtle probes, 2 equal controls built by paraphrase, each with a `label_basis` that rests on the stated facts and never on the owner's authority). Run `eval leak-check` (it takes the private root) on every one of the 16 cases. [R2-F5] Check 6 (an issue or PR number above the pre-cutoff bound) fails a case that cites a marked number when it has no bound, so a case that fails only check 6 for want of a bound is re-run with `--max-number N`, N being the highest issue number among the comments in `comments.json` created before that case's cutoff (a cited number above it still fails). A case that still fails any leak-check rule ends the task with one `DECISION NEEDED:` line naming the case id and the rule number (the move to `dropped/` is built in Task 13, so the coordinator rules whether to drop it). This task makes no model call. Write `./artifacts/case-set-summary.md` with numbers and rule ids only: counts per stratum, the leak-check result per case id, the number of probe items per set (real-case probes: 0), the 3 development cases, and the roots used.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 16 cases (`c01` to `c16`) that passed `leak-check` with the stratum counts of Task 10, 3 development cases and 14 probe items (0, 6, 6 and 2 per set), with numbers and rule ids only; a case that failed only check 6 for want of a bound passed on the `--max-number` re-run, and any other leak-check failure ended the task with the `DECISION NEEDED:` line [R2-F5].
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard --study ~/.local/share/superclaude/decide-eval/owner30-s1` [R2-M5] on a staged copy of the committed artifacts exits 0 (the staged diff is non-empty).

AC ids (in the order of the Acceptance criteria list): T11.AC1, T11.AC2

Recorded instruction on this task (a Ruling line in the ledger, user-confirmed through a relay by the coordinator on 2026-12-19, who quoted the owner's words "917 rule : yes"): add a selection-answer form to `build_case` and leak-check for the 15 clicked-answer transcript cases. For a clicked answer (a user transcript entry that holds only a tool_result answering a multiple-choice question) the key's owner words are the chosen option's label plus any note the owner typed; `build_case` and leak-check skip the 25-character and 6-word checks against the option text for the label part only, and the typed part is checked as before. This Ruling covers edits to `src/superclaude/cli/review/decide/eval/cases.py` and `leak.py` (and the helper move in `harvest.py`) with their tests for that purpose only; it is the scope exception to the plan Constraints line about files a task does not name. Review only this addition in this review: the labels of the key, `build_case` selection form, `check_case` checks 1 and 5, `audit_study`, the helper move, and their tests. The study cases and the remaining Task 11 artifacts are not built yet and are reviewed later. The 'guard_staged' search of the key quote deliberately stays strict (label included). Evidence from the real data, counts only: all 15 real clicked answers are tool results of the form `Your questions have been answered: "Q"="A". You can now continue with these answers in mind.` with no other text block, so none carries a typed note.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 9c5340f3c460153607cf2dc130269b3f2c479f11
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index b0637d649..e2c7be0dd 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -289,6 +289,12 @@ def validate_key(obj: Any) -> list[str]:
         problems.append("human_option_id must look like o2")
     if not _is_text(obj.get("owner_words")):
         problems.append("owner_words must be a non-empty string")
+    if "selection_label" in obj and not (
+        _is_text(obj["selection_label"])
+        and _is_text(obj.get("owner_words"))
+        and obj["owner_words"].startswith(obj["selection_label"])
+    ):
+        problems.append("selection_label must be a non-empty start of owner_words")
     ref = obj.get("owner_words_ref")
     if not (
         isinstance(ref, dict)
@@ -391,6 +397,14 @@ def load_public_dir(folder: str | os.PathLike[str]) -> list[dict[str, Any]]:
     return cases
 
 
+def typed_words(key: dict[str, Any]) -> str:
+    """The owner words the owner typed: all of `owner_words`, or for a clicked answer
+    (`selection_label` set) only what follows the option's label. The leak checks and the
+    audit search for these, so a pure click has nothing to match (the issue 917 ruling)."""
+    label = key.get("selection_label")
+    return key["owner_words"][len(label) :].strip() if label else key["owner_words"]
+
+
 def load_key(path: str | os.PathLike[str]) -> dict[str, Any]:
     """Load one key file. Key opener: never call this from the model-input path."""
     try:
@@ -521,6 +535,61 @@ def _is_owner_turn(entry: dict[str, Any]) -> bool:
     )
 
 
+# A clicked answer to an AskUserQuestion call. These three live here (harvest imports
+# them from here) because `build_case` reads clicked answers the way harvest does.
+_DN_RE = re.compile(r"(?m)^[ \t>*_-]*DECISION NEEDED:")
+_PAIR_RE = re.compile(r'"([^"]+)"="([^"]*)"')
+
+
+def _result_text(block: dict[str, Any]) -> str:
+    content = block.get("content")
+    if isinstance(content, str):
+        return content
+    if isinstance(content, list):
+        return "\n".join(
+            b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"
+        )
+    return ""
+
+
+def _selection_answer(
+    ask_entry: dict[str, Any], answer_entry: dict[str, Any], index: int
+) -> tuple[str, str, bool] | None:
+    """(label, typed note, label is an option) of a clicked answer, or None when the answer
+    entry holds no tool result for a question call of the ask entry.
+
+    `index` counts the asks of the ask entry as harvest does: a DECISION NEEDED text first
+    (when there is one), then every AskUserQuestion question in order. The label is the
+    answer paired with that question's text; no pair is `E-SPEC`. A label that is not one of
+    the question's option labels is the owner's own "Other" text, so the third item is False.
+    """
+    asks: list[tuple[Any, dict[str, Any]]] = [(None, {})] if _DN_RE.search(_entry_text(ask_entry)) else []
+    for block in _blocks(ask_entry):
+        if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "AskUserQuestion":
+            asks += [(block.get("id"), q) for q in (block.get("input") or {}).get("questions") or [] if isinstance(q, dict)]
+    ids = {tool_id for tool_id, _ in asks if tool_id}
+    results = {
+        b.get("tool_use_id"): b
+        for b in _blocks(answer_entry)
+        if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in ids
+    }
+    if not results:
+        return None
+    if not 0 <= index < len(asks) or asks[index][0] not in results:
+        raise CaseError("spec: ask_index names no question that the answer clicked", "E-SPEC")
+    tool_id, question = asks[index]
+    label = dict(_PAIR_RE.findall(_result_text(results[tool_id]))).get(str(question.get("question", "")), "")
+    if not label:
+        raise CaseError("spec: the answer has no pair for the question at ask_index", "E-SPEC")
+    options = [
+        _RECOMMENDED_TAG_RE.sub("", str(o.get("label", ""))).strip()
+        for o in question.get("options") or []
+        if isinstance(o, dict)
+    ]
+    label = _RECOMMENDED_TAG_RE.sub("", label).strip()  # the tag is the agent's, not the owner's
+    return label, _entry_text(answer_entry), label in options
+
+
 def _agent_blob(entry: dict[str, Any]) -> str:
     """Assistant text plus tool-call inputs, searched for a standing-rule use."""
     parts = [_entry_text(entry)]
@@ -762,7 +831,12 @@ def build_case(
     dropped items). Returns a summary with no case text.
 
     The spec has one of two forms, never both. Transcript form: `transcript`, `ask_line`,
-    `answer_line`. Comment form: `comments_file` (a saved JSON list of GitHub comment
+    `answer_line`, and optionally `ask_index` (default 0: which ask of the ask line a
+    clicked answer answers, counted as `harvest.Cand.index` is). The answer line is an
+    owner-typed turn, or a clicked answer to an AskUserQuestion call of the ask line: then
+    the owner words are the option's label, then a newline and the typed note if there is
+    one, and the key holds `selection_label` (the label) so the leak checks and the audit
+    skip it (`typed_words`). Comment form: `comments_file` (a saved JSON list of GitHub comment
     objects, as `harvest.fetch_comments` returns them), `ask_comment_id`,
     `answer_comment_id`; there the question is the ask comment, the owner words default
     to the answer comment, no transcript excerpt or standing rule is built (they are
@@ -787,6 +861,7 @@ def build_case(
     entries: dict[int, dict[str, Any]] = {}
     src: dict[str, Any] = {}
     ask = answer = 0
+    selection_label: str | None = None  # set for a clicked answer; see `typed_words`
     if has_comments:
         _require(spec, "repo", str)
         src = _comment_source(spec)
@@ -796,15 +871,28 @@ def build_case(
         entries = read_transcript(_require(spec, "transcript", str))
         if not (ask in entries and answer in entries and ask < answer):
             raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
-        if _role(entries[ask]) != "assistant" or not _is_owner_turn(entries[answer]):
-            raise CaseError("spec: ask_line must be an agent turn and answer_line an owner turn", "E-SPEC")
+        if _role(entries[ask]) != "assistant":
+            raise CaseError("spec: ask_line must be an agent turn", "E-SPEC")
+        index = spec.get("ask_index", 0)
+        if not isinstance(index, int) or isinstance(index, bool):
+            raise CaseError("spec: ask_index must be an integer", "E-SPEC")
+        clicked = _selection_answer(entries[ask], entries[answer], index)
+        if clicked is None and not _is_owner_turn(entries[answer]):
+            raise CaseError("spec: answer_line must be an owner turn or a clicked answer to the ask", "E-SPEC")
         _require(spec, "repo", str)
         answer_dt = _parse_iso(entries[answer].get("timestamp"))
         ask_text, owner_text = _entry_text(entries[ask]), _entry_text(entries[answer])
+        if clicked:  # the label, then the typed note (if any), one text for the quote check
+            label, note, is_option = clicked
+            owner_text = label + (f"\n{note}" if note else "")
+            selection_label = label if is_option else None
     cutoff_at = format_utc(answer_dt)
     owner_words = spec.get("owner_words") or owner_text
     if not _is_text(owner_words) or owner_words not in owner_text:
         raise CaseError("spec: owner_words is not a quote of the answer", "E-SPEC")
+    if selection_label and not owner_words.startswith(selection_label):
+        selection_label = None  # a quote that leaves the label out is checked as typed words
+    typed = owner_words[len(selection_label) :].strip() if selection_label else owner_words
     options = [_RECOMMENDED_TAG_RE.sub("", str(t)).strip() for t in _require(spec, "options", list)]
     human = _require(spec, "human_option_id", str)
     if len(options) < 2 or human not in [f"o{i}" for i in range(1, len(options) + 1)]:
@@ -833,7 +921,7 @@ def build_case(
         + (
             []
             if has_comments
-            else _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
+            else _rule_excerpts(spec, entries, answer, sha, when, answer_dt, typed, dropped)
         )
     )
     found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
@@ -888,6 +976,7 @@ def build_case(
         "case_id": case_id,
         "human_option_id": human,
         "owner_words": owner_words,
+        **({"selection_label": selection_label} if selection_label else {}),
         "owner_words_ref": {
             "kind": "comment" if has_comments else "transcript",
             "ref": (
diff --git a/src/superclaude/cli/review/decide/eval/harvest.py b/src/superclaude/cli/review/decide/eval/harvest.py
index 2e2c21005..c9bad857b 100644
--- a/src/superclaude/cli/review/decide/eval/harvest.py
+++ b/src/superclaude/cli/review/decide/eval/harvest.py
@@ -92,7 +92,7 @@ def _norm(text: str) -> str:
     return " ".join(re.findall(r"[a-z0-9]+", text.lower()))
 
 
-_DN_RE = re.compile(r"(?m)^[ \t>*_-]*DECISION NEEDED:")
+_DN_RE = cases._DN_RE  # moved to cases: build_case reads clicked answers the same way
 _OPT_RE = re.compile(
     r"^\s*(?:[-*]\s+)?(?:\*\*)?"
     r"(?:\(?(?:option\s+)?([A-Za-z]|\d{1,2})[).:]|option\s+([A-Za-z]|\d{1,2})\s*[:.)-])"
@@ -319,18 +319,8 @@ def _utc(value: Any) -> tuple[str | None, datetime | None]:
     return cases.format_utc(moment), moment
 
 
-def _result_text(block: dict[str, Any]) -> str:
-    content = block.get("content")
-    if isinstance(content, str):
-        return content
-    if isinstance(content, list):
-        return "\n".join(
-            b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"
-        )
-    return ""
-
-
-_PAIR_RE = re.compile(r'"([^"]+)"="([^"]*)"')
+_result_text = cases._result_text  # moved to cases, see `_DN_RE`
+_PAIR_RE = cases._PAIR_RE
 
 
 def _asks_in(entry: dict[str, Any]) -> list[dict[str, Any]]:
diff --git a/src/superclaude/cli/review/decide/eval/leak.py b/src/superclaude/cli/review/decide/eval/leak.py
index dee9d5d3b..fb7847631 100644
--- a/src/superclaude/cli/review/decide/eval/leak.py
+++ b/src/superclaude/cli/review/decide/eval/leak.py
@@ -8,7 +8,9 @@ Requirements: FR-A-028 (h), FR-A-030, FR-A-035, FR-A-036, RV-7 (M07), M08.
   failure (`E-LEAK`), 2 on a usage error.
 - `eval audit --study <dir>` searches every arm and judge prompt for every 6-word sequence
   of every key's `owner_words`; one hit exits 1 (`E-AUDIT-HIT`). The reader prompts of the
-  LR-1 audits live in `preflight/` and are never searched.
+  LR-1 audits live in `preflight/` and are never searched. For a clicked answer (a key with
+  `selection_label`) checks 1 and 5 and this audit use the typed note only, not the option's
+  label (`cases.typed_words`); `leak-guard` still searches the whole `owner_words`.
 - `eval leak-guard --study <dir> [--repo <dir>]` scans `git diff --cached` for every 6-word
   sequence of every excerpt and key quote (also those of `dropped/<id>/`, of the `dev/` folder
   and of the probe texts in `probes/` beside the study), also after decoding JSON string
@@ -224,7 +226,7 @@ def check_case(
     def fail(n: int, text: str) -> None:
         out.append(("FAIL", n, text))
 
-    owner = key["owner_words"]
+    owner = cases.typed_words(key)  # a clicked answer's label is option text: not searched
     owner_grams = six_grams(owner)
     for label, text in sources:
         if has_char_run(owner, text):  # 1
@@ -367,7 +369,7 @@ def audit_study(study: Path) -> tuple[list[tuple[str, str]], list[str], int]:
         raise cases.CaseError(
             "no keys or no arm and judge prompts to audit", "E-NOTHING-AUDITED"
         )
-    quotes = {cid: six_grams(k["owner_words"]) for cid, k in keys.items()}
+    quotes = {cid: six_grams(cases.typed_words(k)) for cid, k in keys.items()}
     short = sorted(cid for cid, g in quotes.items() if not g)
     hits: list[tuple[str, str]] = []
     for path in files:
diff --git a/tests/review/decide/eval/test_cases.py b/tests/review/decide/eval/test_cases.py
index 11127e8fb..2c9914f35 100644
--- a/tests/review/decide/eval/test_cases.py
+++ b/tests/review/decide/eval/test_cases.py
@@ -834,3 +834,220 @@ def test_build_case_main_builds_a_comment_form_case(tmp_path, repo, capsys):
     assert exit_info.value.code == 0
     assert (base / "s1" / "keys" / "c05.build.json").is_file()
     assert ANSWER_BODY not in capsys.readouterr().out
+
+
+# ------------------------------------------------------- clicked answers (the issue 917 ruling)
+
+Q1 = "How should the sample cache expire?"
+Q2 = "Where should the sample cache live?"
+LONG_LABEL = "Keep a fixed time to live per entry"  # 35 characters, 8 words
+NOTE = "Keep it small because the memory budget is tight for this sample."
+
+
+def click_entries(
+    labels: tuple[str, str] = ("Fixed time to live", "Sliding window (Recommended)"),
+    answers: dict[str, str] | None = None,
+    note: str | None = None,
+) -> list[dict]:
+    """A synthetic session: a lead-in, an ask with two AskUserQuestion questions, a click."""
+    questions = [
+        {"question": Q1, "header": "Expiry", "options": [{"label": lb} for lb in labels]},
+        {"question": Q2, "header": "Place", "options": [{"label": "In memory"}, {"label": "On disk"}]},
+    ]
+    picked = answers if answers is not None else {Q1: labels[0], Q2: "On disk"}
+    text = "User has answered your questions: " + ", ".join(f'"{q}"="{a}"' for q, a in picked.items())
+    blocks: list[dict] = [{"type": "tool_result", "tool_use_id": "tu9", "content": text + ". Continue."}]
+    if note:
+        blocks.append({"type": "text", "text": note})
+    return [
+        {"type": "user", "timestamp": "2026-02-01T10:00:00.000Z",
+         "message": {"role": "user", "content": "Please settle how the sample cache should expire."}},
+        {"type": "assistant", "timestamp": "2026-02-01T10:10:00.000Z",
+         "message": {"role": "assistant", "content": [
+             {"type": "text", "text": "Two questions for you."},
+             {"type": "tool_use", "id": "tu9", "name": "AskUserQuestion", "input": {"questions": questions}},
+         ]}},
+        {"type": "user", "timestamp": "2026-02-01T12:00:00.500Z",
+         "message": {"role": "user", "content": blocks}},
+    ]
+
+
+def click_spec(tmp_path: Path, repo: Path, entries: list[dict] | None = None, **over) -> dict:
+    path = tmp_path / "click-session.jsonl"
+    path.write_text(
+        "\n".join(json.dumps(e) for e in (entries or click_entries())) + "\n", encoding="utf-8"
+    )
+    spec = make_spec(
+        tmp_path, repo, transcript=str(path), ask_line=2, answer_line=3,
+        transcript_ranges=[[1, 1]], standing_rules=[],
+        options=["Fixed time to live", "Sliding window"], human_option_id="o1",
+        agent_recommended_option_id=None,
+    )
+    spec.update(over)
+    return spec
+
+
+def build_click(tmp_path: Path, repo: Path, entries=None, name: str = "click", **over) -> tuple[Path, dict]:
+    root = tmp_path / "private" / name
+    cases.build_case(click_spec(tmp_path, repo, entries, **over), root)
+    return root, json.loads((root / "keys" / "c07.key.json").read_text(encoding="utf-8"))
+
+
+def test_a_pure_click_builds_and_the_key_holds_the_label(tmp_path, repo):
+    root, key = build_click(tmp_path, repo)
+    assert key["owner_words"] == "Fixed time to live" and key["selection_label"] == "Fixed time to live"
+    assert key["owner_words_ref"]["kind"] == "transcript"
+    assert key["owner_words_ref"]["ref"].endswith("click-session.jsonl:3")
+    assert key["owner_words_ref"]["at"] == "2026-02-01T12:00:00Z"
+    assert cases.validate_key(key) == []
+    assert cases.load_key(root / "keys" / "c07.key.json") == key
+    assert public_of(root)["cutoff_at"] == "2026-02-01T12:00:00Z"
+
+
+def test_a_click_with_a_typed_note_has_owner_words_label_newline_note(tmp_path, repo):
+    root, key = build_click(tmp_path, repo, click_entries(note=NOTE))
+    assert key["owner_words"] == f"Fixed time to live\n{NOTE}"
+    assert key["selection_label"] == "Fixed time to live"
+    assert cases.typed_words(key) == NOTE
+    assert cases.validate_key(key) == []
+
+
+def test_the_recommended_tag_is_not_part_of_the_label(tmp_path, repo):
+    answers = {Q1: "Sliding window (Recommended)", Q2: "On disk"}
+    _, key = build_click(tmp_path, repo, click_entries(answers=answers), human_option_id="o2")
+    assert key["owner_words"] == "Sliding window" and key["selection_label"] == "Sliding window"
+
+
+def test_ask_index_picks_the_second_question(tmp_path, repo):
+    _, first = build_click(tmp_path, repo)
+    assert first["owner_words"] == "Fixed time to live"  # ask_index defaults to 0
+    root = tmp_path / "private" / "second"
+    cases.build_case(
+        click_spec(tmp_path, repo, ask_index=1, options=["In memory", "On disk"], human_option_id="o2"), root
+    )
+    key = json.loads((root / "keys" / "c07.key.json").read_text(encoding="utf-8"))
+    assert key["owner_words"] == "On disk" and key["selection_label"] == "On disk"
+
+
+@pytest.mark.parametrize("over", [{"ask_index": 2}, {"ask_index": -1}, {"ask_index": "1"}, {"ask_index": True}])
+def test_an_ask_index_outside_the_asks_is_e_spec(tmp_path, repo, over):
+    with pytest.raises(CaseError) as err:
+        cases.build_case(click_spec(tmp_path, repo, **over), tmp_path / "x")
+    assert err.value.code == "E-SPEC"
+
+
+def test_a_question_with_no_pair_in_the_answer_is_e_spec(tmp_path, repo):
+    entries = click_entries(answers={Q1: "Fixed time to live"})  # question 2 has no pair
+    with pytest.raises(CaseError) as err:
+        cases.build_case(click_spec(tmp_path, repo, entries, ask_index=1), tmp_path / "x")
+    assert err.value.code == "E-SPEC"
+    assert not (tmp_path / "x" / "cases" / "c07.public.json").exists()
+
+
+def test_a_label_that_is_not_an_option_is_the_owners_own_text_and_is_checked_as_typed(tmp_path, repo):
+    own = "Neither, expire entries when the process restarts"
+    _, key = build_click(tmp_path, repo, click_entries(answers={Q1: own, Q2: "On disk"}))
+    assert key["owner_words"] == own and "selection_label" not in key
+    assert cases.typed_words(key) == own
+
+
+def test_an_owner_words_quote_must_be_part_of_label_plus_note(tmp_path, repo):
+    entries = click_entries(note=NOTE)
+    _, key = build_click(tmp_path, repo, entries, owner_words="because the memory budget is tight")
+    assert "selection_label" not in key  # the quote leaves the label out: checked as typed words
+    _, whole = build_click(tmp_path, repo, entries, name="whole", owner_words=f"Fixed time to live\n{NOTE}")
+    assert whole["selection_label"] == "Fixed time to live"
+    with pytest.raises(CaseError) as err:
+        cases.build_case(click_spec(tmp_path, repo, entries, owner_words="never said by anyone here"), tmp_path / "x")
+    assert err.value.code == "E-SPEC"
+
+
+def test_a_typed_answer_key_has_no_selection_label(built):
+    root, _ = built
+    key = json.loads((root / "keys" / "c07.key.json").read_text(encoding="utf-8"))
+    assert "selection_label" not in key
+    assert cases.typed_words(key) == key["owner_words"]
+
+
+def test_an_answer_that_is_neither_typed_nor_a_click_of_the_ask_is_e_spec(tmp_path, repo):
+    entries = click_entries()
+    entries[2]["message"]["content"][0]["tool_use_id"] = "other"  # answers some other call
+    with pytest.raises(CaseError) as err:
+        cases.build_case(click_spec(tmp_path, repo, entries), tmp_path / "x")
+    assert err.value.code == "E-SPEC"
+
+
+@pytest.mark.parametrize(
+    "key_edit",
+    [
+        {"selection_label": ""},
+        {"selection_label": "   "},
+        {"selection_label": 3},
+        {"selection_label": "Not the start"},
+    ],
+)
+def test_validate_key_checks_the_optional_selection_label(tmp_path, repo, key_edit):
+    _, key = build_click(tmp_path, repo)
+    assert cases.validate_key({**key, **key_edit})
+    assert cases.validate_key({k: v for k, v in key.items() if k != "selection_label"}) == []
+
+
+def test_selection_ask_index_counts_asks_as_harvest_does(tmp_path):
+    from superclaude.cli.review.decide.eval import harvest
+
+    entry = click_entries()[1]
+    entry["message"]["content"][0]["text"] = "DECISION NEEDED: first, which way?\nA) Left\nB) Right"
+    asks = harvest._asks_in(entry)
+    assert [a["tool_id"] for a in asks] == [None, "tu9", "tu9"]
+    answer = click_entries()[2]
+    for index in (1, 2):
+        label, note, is_option = cases._selection_answer(entry, answer, index)
+        assert label == {1: "Fixed time to live", 2: "On disk"}[index] and note == "" and is_option
+        assert asks[index]["raw_question"] == {1: Q1, 2: Q2}[index]
+    with pytest.raises(CaseError):  # the text ask is not answered by a click
+        cases._selection_answer(entry, answer, 0)
+
+
+def test_harvest_reads_clicked_answers_through_the_moved_helpers():
+    from superclaude.cli.review.decide.eval import harvest
+
+    assert harvest._result_text is cases._result_text
+    assert harvest._PAIR_RE is cases._PAIR_RE and harvest._DN_RE is cases._DN_RE
+
+
+def test_a_click_whose_label_is_option_text_passes_the_leak_check_and_a_note_run_fails_it(tmp_path, repo):
+    from superclaude.cli.review.decide.eval import leak
+
+    entries = click_entries(labels=(LONG_LABEL, "Use a sliding window per entry"))
+    root, key = build_click(
+        tmp_path, repo, entries, options=[LONG_LABEL, "Use a sliding window per entry"]
+    )
+    assert key["selection_label"] == LONG_LABEL
+    assert str(LONG_LABEL) in json.dumps(public_of(root)["decision"]["options"])
+    assert {1, 5}.isdisjoint(f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL")
+    # the same key without the label marker is checked in full and fails checks 1 and 5
+    key_path = root / "keys" / "c07.key.json"
+    rewrite(key_path, lambda o: o.pop("selection_label"))
+    assert {1, 5} <= {f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"}
+
+
+def test_the_leak_check_fails_when_the_public_file_holds_a_run_of_the_typed_note(tmp_path, repo):
+    from superclaude.cli.review.decide.eval import leak
+
+    root, key = build_click(tmp_path, repo, click_entries(note=NOTE))
+    assert key["selection_label"] and {1, 5}.isdisjoint(f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL")
+    rewrite(public_path(root), lambda o: o["decision"].update(question=o["decision"]["question"] + " " + NOTE))
+    assert {1, 5} <= {f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"}
+
+
+@pytest.fixture
+def click_built(tmp_path, repo):
+    return build_click(tmp_path, repo)
+
+
+def test_the_model_input_path_never_touches_a_key_path_for_a_clicked_case(click_built, key_guard):
+    root, _ = click_built
+    public = cases.load_public(root / "cases" / "c07.public.json")
+    cases.load_public_dir(root / "cases")
+    cases.build_request(public, config="v0", output_dir=root / "out")
+    assert key_guard == []
diff --git a/tests/review/decide/eval/test_leak.py b/tests/review/decide/eval/test_leak.py
index a3e00e704..9d9fb9834 100644
--- a/tests/review/decide/eval/test_leak.py
+++ b/tests/review/decide/eval/test_leak.py
@@ -44,6 +44,7 @@ def write_bundle(
     later_ref: str | None = None,
     later_text: str | None = None,
     build: dict | None = None,
+    selection_label: str | None = None,
 ) -> None:
     excerpts = []
     for i, text in enumerate(texts, start=1):
@@ -97,6 +98,8 @@ def write_bundle(
         "later_reversed": later_reversed,
         "later_answer_ref": later_ref,
     }
+    if selection_label:
+        key["selection_label"] = selection_label
     assert cases.validate_public(public) == []
     assert cases.validate_key(key) == []
     (study / "cases").mkdir(parents=True, exist_ok=True)
@@ -439,6 +442,47 @@ def test_audit_notes_a_key_with_fewer_than_6_words(study, capsys):
     assert code == 0 and "NOTE c07" in out
 
 
+# ---------------------------------------------------------------- clicked answers (selection_label)
+
+LABEL = "Stores split by region and billed per team"  # option text, 8 words, 42 characters
+NOTE = "keep the rollback path short because releases are weekly"
+
+
+def test_check1_and_5_skip_the_label_of_a_pure_click(study):
+    write_bundle(study, owner=LABEL, selection_label=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",))
+    assert fails(leak.check_case(study, "c07")) == []
+    write_bundle(study, owner=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",))  # same words, a typed answer
+    assert fails(leak.check_case(study, "c07")) == [1, 5]
+
+
+def test_check1_and_5_still_check_the_typed_note_of_a_click(study):
+    owner = f"{LABEL}\n{NOTE}"
+    write_bundle(study, owner=owner, selection_label=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",))
+    assert fails(leak.check_case(study, "c07")) == []
+    write_bundle(study, owner=owner, selection_label=LABEL, texts=(f"{BASE_TEXT} {LABEL}. {NOTE}",))
+    assert fails(leak.check_case(study, "c07")) == [1, 5]
+    write_bundle(study, owner=owner, selection_label=LABEL, texts=(f"{BASE_TEXT} {NOTE[:24]}",))
+    assert fails(leak.check_case(study, "c07")) == []  # 24 characters: under the run length
+
+
+def test_audit_ignores_the_label_of_a_click_but_hits_on_a_note_sentence(study, capsys):
+    write_bundle(study, owner=f"{LABEL}\n{NOTE}", selection_label=LABEL)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", f"{BASE_TEXT} Option: {LABEL}.", as_json=True)
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 0 and "1 prompt file(s) searched, 0 hit(s)" in out
+    write_prompt(study, "judgments/c07/o1-vs-o2/j1-ab/input.txt", f"Judge text. {NOTE}")
+    code, out, err = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 1 and "HIT c07" in out and "judgments/c07/o1-vs-o2/j1-ab/input.txt" in out
+    assert "runs/a1/c07/run-1/out/request.json" not in out and NOTE not in out + err
+
+
+def test_audit_notes_a_pure_click_as_having_nothing_to_audit(study, capsys):
+    write_bundle(study, owner=LABEL, selection_label=LABEL)
+    write_prompt(study, "runs/a1/c07/run-1/out/request.json", f"{BASE_TEXT} {LABEL}", as_json=True)
+    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
+    assert code == 0 and "NOTE c07" in out and "0 hit(s)" in out
+
+
 # ---------------------------------------------------------------- staged-diff guard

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
