9c5340f3c460153607cf2dc130269b3f2c479f11
Review one task for spec compliance.

Task brief: ## Task 11: Build the 16 cases, the 3 development cases and the 14 probe items

Depends on: Task 3, Task 7, Task 8, Task 10

Build one case bundle for each of the 16 chosen ids with `eval build-case` (spec format: the docstring of `build_case` in `src/superclaude/cli/review/decide/eval/cases.py`; each spec is made from the `ask_ref` and `answer_ref` of the row in `pool.jsonl`, with the case ids `c01` to `c16` in walk order) into the private study root. The cases that come from session transcripts use the transcript form. The one case that comes from a GitHub comment uses the comment form of Task 8 with `comments_file` set to `~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`; when that file does not exist, build every other case first and then end the task with one `DECISION NEEDED:` line that names the exact command for the coordinator to run: `uv run superclaude review decide eval fetch-comments --out ~/.local/share/superclaude/decide-eval/owner30-s1/comments.json`. When the task is run again after that file exists, ids already built are skipped (`build_case` refuses an existing id) and only the missing case is built. Build 3 development cases with `--dev` into `dev/` from three invented transcripts and an invented throwaway git repository that the task creates in `~/.local/share/superclaude/decide-eval/dev-repo/` (a folder beside the private roots, not under `dev/`, because the build root must be outside any git repository; it holds invented files and one commit dated before the invented answers; the development specs set `repo` to it and `commit` to that commit; no real session text and no real repository file is used), and the 14 calibration probe items with `eval build-probes` into `probes/` from an invented spec of 14 items (6 synthetic pairs including two `insufficient_evidence` examples, 6 subtle probes, 2 equal controls built by paraphrase, each with a `label_basis` that rests on the stated facts and never on the owner's authority). Run `eval leak-check` (it takes the private root) on every one of the 16 cases. [R2-F5] Check 6 (an issue or PR number above the pre-cutoff bound) fails a case that cites a marked number when it has no bound, so a case that fails only check 6 for want of a bound is re-run with `--max-number N`, N being the highest issue number among the comments in `comments.json` created before that case's cutoff (a cited number above it still fails). A case that still fails any leak-check rule ends the task with one `DECISION NEEDED:` line naming the case id and the rule number (the move to `dropped/` is built in Task 13, so the coordinator rules whether to drop it). This task makes no model call. Write `./artifacts/case-set-summary.md` with numbers and rule ids only: counts per stratum, the leak-check result per case id, the number of probe items per set (real-case probes: 0), the 3 development cases, and the roots used.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 16 cases (`c01` to `c16`) that passed `leak-check` with the stratum counts of Task 10, 3 development cases and 14 probe items (0, 6, 6 and 2 per set), with numbers and rule ids only; a case that failed only check 6 for want of a bound passed on the `--max-number` re-run, and any other leak-check failure ended the task with the `DECISION NEEDED:` line [R2-F5].
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard --study ~/.local/share/superclaude/decide-eval/owner30-s1` [R2-M5] on a staged copy of the committed artifacts exits 0 (the staged diff is non-empty).

AC ids (in the order of the Acceptance criteria list): T11.AC1, T11.AC2

Recorded instructions on this task (two Ruling lines in the ledger, `T11: Ruling: ...`):
1. User-confirmed through a relay by the coordinator on 2026-12-19, who quoted the owner's words "917 rule : yes": add a selection-answer form to `build_case` and leak-check for the 15 clicked-answer transcript cases. For a clicked answer (a user transcript entry that holds only a tool_result answering a multiple-choice question) the key's owner words are the chosen option's label plus any note the owner typed; `build_case` and leak-check skip the 25-character and 6-word checks against the option text for the label part only, and the typed part is checked as before. This covers edits to `cases.py`, `leak.py` (and the helper move in `harvest.py`) with their tests for that purpose only. The staged-content guard search of the key quote deliberately stays strict (label included). Evidence from the real data, counts only: all 15 real clicked answers are tool results of the form `Your questions have been answered: "Q"="A". You can now continue with these answers in mind.` with no other text block, so none carries a typed note. A review of this selection addition alone (r1-1) found no blocking finding; its notes are in the task's notes file.
2. A ruling by the coordinator on 2026-12-19, relayed with its basis quoted as the owner's standing order of 2026-12-14 ("always run fix cycle automatically. surgically remediate blockers abd mediums"; the Ruling line says it is a ruling under that standing order, not new words of the owner on this case): add a sentence-level fallback for the case QUESTION only (`strip_question` in `cases.py`; `strip_recommendation` itself stays unchanged for every caller), used only when the line-level strip would leave the question empty (case c08), with tests showing every other case builds byte for byte the same; this scope addition covers `strip_question` and its tests in `cases.py` and `test_cases.py` only.
Decisions made inside the task by the implementer role and open to your judgment: (a) case c16 (the one GitHub-comment case) was rebuilt with `owner_words` narrowed to the longest run of whole sentences of the answer comment (24 of 106 words) that shares no 25-character run and no 6-word sequence with the public text, because the default whole-comment quote repeated the question and options and failed checks 1 and 5; the first build is kept outside the study root; (b) c05, c09 and c16 pass leak-check only with `--max-number` (548, 592, 589: the highest issue number among comments created before each case's cutoff, from the saved comments file); (c) every one of the 16 cases has 0 excerpts (the answer follows the ask directly and the plan names no files, issues or rules for the specs); (d) development cases are named c01 to c03 under `dev/` because the case builder accepts only c01 to c30.
Where the evidence of this task lives: the task's own artifacts `./artifacts/case-set-summary.md` (the AC1 deliverable), `./artifacts/case-build-log.md`, `./artifacts/t11-leak-guard.log` (the AC2 `eval leak-guard` run on the staged diff of the committed artifacts: 259 staged files, 0 hits, rc 0), the test logs `./artifacts/t11-selection-test.log` and `./artifacts/t11-strip-test.log`, and `./artifacts/task11-status.md`. The private study root `~/.local/share/superclaude/decide-eval/owner30-s1/` and its `dev/` and `probes/` neighbours are outside the checkout; the reviewer may read ONLY these files there for verification: `cases/cNN.public.json` (the public case files hold the question and options of the real cases: read them only to count options, strata and excerpts and to check structure; quote nothing from them) and the file names (not contents) of the `probes/` and `dev/` folders. Read nothing under `keys/`, `requests/` or `comments.json` and no transcript.
Review scope for this review: the whole of Task 11 as it stands: both scope additions (code and tests), the built case set as described by the summary and log, and AC1 and AC2. The ledger holds no `blocked` line for this task.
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
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
new file mode 100644
index 000000000..4406f26a7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
@@ -0,0 +1,63 @@
+# Case build log (Task 11, part A, rerun)
+
+Numbers, ids and rule ids only. Study root: private, outside every checkout.
+
+Result: 15 of 16 cases built; 15 of the built cases passed leak-check.
+
+| case | source | built | excerpts | leak-check | options | binary | override | ask_index |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c02 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c03 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c04 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c05 | S1 | yes | 0 | PASS (with --max-number 548) | 3 | no | no | 0 |
+| c06 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c07 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c08 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no | 0 |
+| c09 | S1 | yes | 0 | PASS (with --max-number 592) | 3 | no | no | 0 |
+| c10 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c11 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c12 | S1 | yes | 0 | PASS | 4 | no | no | 0 |
+| c13 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c14 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c15 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c16 | S4 | yes | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |
+
+For a case that was not built, the option, binary and override columns are the pool row strata.
+
+## Strata totals of the built cases (15)
+
+- binary: 5
+- three or more options: 10
+- override: 2
+
+## ISO-week counts of the built cases
+
+- 2026-W45: 1
+- 2026-W46: 9
+- 2026-W47: 3
+- 2026-W49: 2
+
+## Failures
+
+- c08: `build-case` refused with exit 2, code `E-SPEC`, first line "spec: the question is empty after stripping the recommendation". The question is one line and that line matches the recommendation-line pattern, so stripping leaves nothing; the ask entry has no text of its own. Not built; nothing dropped or edited. Counts are in "c08 facts".
+- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment); rebuilt with a narrower quote, now PASS with `--max-number 589`. See "c16 rebuild".
+- The excerpt count is 0 for all 15 built cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.
+
+## c16 rebuild
+
+- First build moved (not deleted) to the `superseded-builds/c16-attempt-1/` folder of the private work folder (5 bundle files plus the old spec).
+- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (first build used all 106 words).
+- Rebuild exit 0; excerpts 0; options 2; binary yes; override no; week 2026-W47.
+- leak-check without a bound: FAIL check 6 only. `--max-number 589` (N = highest issue number among comments created before c16's `cutoff_at`): PASS, exit 0.
+
+## c08 facts
+
+Counts only; c08 was not built or altered, and `src` was not edited.
+
+- (a) The question: 1 line, 374 characters. It is the tool call's header (12 characters) joined to its question field (361 characters).
+- (b) Keyword that matched: `recommend`.
+- (c) Clauses (split at sentence ends, commas, semicolons): 5, of which 1 holds the keyword. Sentences: 4, of which 1 holds the keyword.
+- (d) The tool-call input of the ask holds `header` (12 characters, no keyword), `question` (361 characters, holds the keyword), `options` (2 items) and `multiSelect` (boolean). No other text field; no other input key besides `questions`. Header and question joined equal the spec question.
+- (e) Options: 2. Option labels holding a keyword: 1 of 2, and 0 of 2 once the `(Recommended)` tag is removed (the spec options are tag-free). Option descriptions holding a keyword: 0.
+- (f) Removing only the keyword clause leaves 33 words (at least 6: yes). Removing only the keyword sentence leaves 33 words (yes).
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
new file mode 100644
index 000000000..60b70af90
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
@@ -0,0 +1,48 @@
+# Case set summary (Task 11, 2026-12-19)
+
+Numbers, opaque case ids and rule numbers only. No case text, option text, key quote or reference.
+
+Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository beside them. All outside every git checkout.
+
+## The 16 cases
+
+| Case | Source | Answer | Excerpts | Options | Binary | Override | leak-check | FLAG numbers |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c02 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c03 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c04 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c05 | S1 | selection | 0 | 3 | no | no | PASS (max-number 548) | - |
+| c06 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c07 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c08 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c09 | S1 | selection | 0 | 3 | no | no | PASS (max-number 592) | - |
+| c10 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c11 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c12 | S1 | selection | 0 | 4 | no | no | PASS | - |
+| c13 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c14 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c15 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c16 | S4 | comment | 0 | 2 | yes | no | PASS (max-number 589) | - |
+
+Built: 16 of 16. leak-check: 16 PASS, 0 FAIL.
+
+## Strata of the 16 cases
+
+- Binary: 6; three or more options: 10; override: 2.
+- ISO weeks: 2026-W45 1, 2026-W46 10, 2026-W47 3, 2026-W49 2.
+
+These match the strata counts of Task 10 (6 binary, 10 with three or more options, 2 override).
+
+## Development cases (invented)
+
+| Case | Excerpts | Options | leak-check |
+|---|---|---|---|
+| c01 | 4 | 3 | PASS |
+| c02 | 4 | 2 | PASS |
+| c03 | 4 | 3 | PASS |
+
+## Probe items (invented)
+
+- Items: 14; real-case probes: 0; synthetic: 6; subtle: 6; control: 2; `insufficient_evidence` labels: 2.
+
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
new file mode 100644
index 000000000..d92d4a164
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
@@ -0,0 +1,2 @@
+leak-guard: 259 staged file(s), 30 private source(s), 0 hit(s)
+rc=0
diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index b0637d649..be4211856 100644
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
@@ -454,6 +468,33 @@ def strip_recommendation(text: str) -> str:
     return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
 
 
+_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.?!;])(\s+)")
+
+
+def strip_question(text: str) -> str:
+    """The case question: `strip_recommendation`, and only when that leaves nothing, drop sentences.
+
+    A question written as one long line loses all of it to the line-level strip, so the
+    fallback removes just the sentences that state a recommendation and keeps the rest.
+    """
+    stripped = strip_recommendation(text)
+    if stripped or not text.strip():
+        return stripped
+    lines: list[str] = []
+    for ln in text.splitlines():
+        parts = _SENTENCE_SPLIT_RE.split(ln)  # sentence, spacing, sentence, ...
+        sents, seps = parts[0::2], parts[1::2]
+        kept = [i for i, s in enumerate(sents) if not _RECOMMEND_RE.search(s)]
+        if not kept:
+            continue
+        lines.append(
+            "".join(
+                sents[i] + (seps[i] if j < len(kept) - 1 else "") for j, i in enumerate(kept)
+            )
+        )
+    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
+
+
 def _strip_excerpt(text: str) -> str:
     """`strip_recommendation`, but a text with no recommendation keeps its exact bytes."""
     stripped = strip_recommendation(text)
@@ -521,6 +562,61 @@ def _is_owner_turn(entry: dict[str, Any]) -> bool:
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
@@ -762,7 +858,12 @@ def build_case(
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
@@ -787,6 +888,7 @@ def build_case(
     entries: dict[int, dict[str, Any]] = {}
     src: dict[str, Any] = {}
     ask = answer = 0
+    selection_label: str | None = None  # set for a clicked answer; see `typed_words`
     if has_comments:
         _require(spec, "repo", str)
         src = _comment_source(spec)
@@ -796,15 +898,28 @@ def build_case(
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
@@ -812,7 +927,7 @@ def build_case(
     recommended = spec.get("agent_recommended_option_id")
     if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
         raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
-    question = strip_recommendation(spec.get("question") or ask_text)
+    question = strip_question(spec.get("question") or ask_text)
     if not question:
         raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")
 
@@ -833,7 +948,7 @@ def build_case(
         + (
             []
             if has_comments
-            else _rule_excerpts(spec, entries, answer, sha, when, answer_dt, owner_words, dropped)
+            else _rule_excerpts(spec, entries, answer, sha, when, answer_dt, typed, dropped)
         )
     )
     found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
@@ -888,6 +1003,7 @@ def build_case(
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
index 11127e8fb..ef5c73b2b 100644
--- a/tests/review/decide/eval/test_cases.py
+++ b/tests/review/decide/eval/test_cases.py
@@ -834,3 +834,289 @@ def test_build_case_main_builds_a_comment_form_case(tmp_path, repo, capsys):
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
+
+
+# ------------------------------------------------------- the question keeps its other sentences
+
+ONE_LINE_QUESTION = (
+    "The sample cache holds entries for a fixed time today. "
+    "I recommend a sliding window for the next release. "
+    "Which expiry rule should the cache use? "
+    "Pick one of the two options below."
+)
+KEPT_SENTENCES = (
+    "The sample cache holds entries for a fixed time today. "
+    "Which expiry rule should the cache use? "
+    "Pick one of the two options below."
+)
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "How should the cache expire?\nI recommend B.\nA or B?",
+        "How should the cache expire? (Recommended)\nA or B?",
+        "How should the cache expire?\nA or B?",
+        "Intro line.\nWe suggest A.\nMiddle line.\nMy pick is B.\nLast line?",
+        "  padded question \n",
+        "",
+        "   \n",
+    ],
+)
+def test_strip_question_equals_strip_recommendation_when_the_line_strip_leaves_text(text):
+    assert cases.strip_recommendation(text) or not text.strip()
+    assert cases.strip_question(text) == cases.strip_recommendation(text)
+
+
+def test_strip_recommendation_still_empties_a_one_line_keyword_question():
+    assert cases.strip_recommendation(ONE_LINE_QUESTION) == ""
+
+
+def test_strip_question_drops_only_the_keyword_sentence_of_a_one_line_question():
+    assert cases.strip_question(ONE_LINE_QUESTION) == KEPT_SENTENCES
+    assert cases.strip_question("One sentence; I suggest B; last part?") == "One sentence; last part?"
+    assert cases.strip_question("Only this one: I recommend B.") == ""
+
+
+def test_a_one_line_question_with_one_keyword_sentence_builds_in_the_transcript_form(tmp_path, repo):
+    root = tmp_path / "private" / "owner30-s1"
+    cases.build_case(make_spec(tmp_path, repo, question=ONE_LINE_QUESTION), root)
+    assert public_of(root)["decision"]["question"] == KEPT_SENTENCES
+
+
+def test_a_one_line_ask_comment_with_one_keyword_sentence_builds_in_the_comment_form(tmp_path, repo):
+    comments = comment_list()
+    comments[0] = comment_obj(101, ONE_LINE_QUESTION, ASK_AT, ASK_AT)
+    root = tmp_path / "private" / "owner30-s1"
+    cases.build_case(comment_spec(tmp_path, repo, comments=comments), root)
+    public = cases.load_public(root / "cases" / "c05.public.json")
+    assert public["decision"]["question"] == KEPT_SENTENCES
+
+
+@pytest.mark.parametrize("make", ["transcript", "comment"])
+def test_a_question_that_is_one_keyword_sentence_is_still_refused_with_e_spec(tmp_path, repo, make):
+    only = "I recommend the sliding window."
+    if make == "transcript":
+        spec = make_spec(tmp_path, repo, question=only)
+    else:
+        spec = comment_spec(tmp_path, repo, comments=[comment_obj(101, only, ASK_AT, ASK_AT), *comment_list()[1:]])
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "x")
+    assert err.value.code == "E-SPEC" and "question is empty" in str(err.value)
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
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
index 0d11355fd..4406f26a7 100644
--- a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-build-log.md
@@ -1,37 +1,63 @@
-# Case build log (Task 11, part A)
+# Case build log (Task 11, part A, rerun)
 
 Numbers, ids and rule ids only. Study root: private, outside every checkout.
 
-Result: no case was built. All 15 transcript cases (S1) were refused by `eval build-case` with `E-SPEC`; the S4 case is pending.
-
-| case | source | built | excerpts | leak-check | options | binary | override |
-|---|---|---|---|---|---|---|---|
-| c01 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c02 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c03 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no |
-| c04 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no |
-| c05 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c06 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no |
-| c07 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c08 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no |
-| c09 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c10 | S1 | no (E-SPEC) | 0 | not run | 3 | no | yes |
-| c11 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c12 | S1 | no (E-SPEC) | 0 | not run | 4 | no | no |
-| c13 | S1 | no (E-SPEC) | 0 | not run | 3 | no | no |
-| c14 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no |
-| c15 | S1 | no (E-SPEC) | 0 | not run | 3 | no | yes |
-| c16 | S4 | no (comments file missing, pending) | 0 | not run | 2 | yes | no |
-
-The option, binary and override columns are the pool row strata (the built-case values do not exist).
-
-## Cause of the 15 refusals
-
-Command: `uv run superclaude review decide eval build-case --spec <spec> --study owner30-s1`. Exit 2, code `E-SPEC`, first line: "spec: ask_line must be an agent turn and answer_line an owner turn".
-
-For all 15 cases the ask line is an agent turn, but the answer line is a user entry that holds only a `tool_result` block (the owner's selection in an `AskUserQuestion` call) and no text block. `build_case` requires the answer line to pass `_is_owner_turn`, which needs text of its own. The transcript form of `build_case` has no way to take a selection answer. No src file was edited.
-
-## Strata totals of the built cases
-
-0 built: binary 0, three or more options 0, override 0.
-(For reference, the pool strata of the 15 S1 rows: binary 5, three or more options 10, override 2; with c16, binary 6.)
+Result: 15 of 16 cases built; 15 of the built cases passed leak-check.
+
+| case | source | built | excerpts | leak-check | options | binary | override | ask_index |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c02 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c03 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c04 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c05 | S1 | yes | 0 | PASS (with --max-number 548) | 3 | no | no | 0 |
+| c06 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c07 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c08 | S1 | no (E-SPEC) | 0 | not run | 2 | yes | no | 0 |
+| c09 | S1 | yes | 0 | PASS (with --max-number 592) | 3 | no | no | 0 |
+| c10 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c11 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c12 | S1 | yes | 0 | PASS | 4 | no | no | 0 |
+| c13 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
+| c14 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
+| c15 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
+| c16 | S4 | yes | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |
+
+For a case that was not built, the option, binary and override columns are the pool row strata.
+
+## Strata totals of the built cases (15)
+
+- binary: 5
+- three or more options: 10
+- override: 2
+
+## ISO-week counts of the built cases
+
+- 2026-W45: 1
+- 2026-W46: 9
+- 2026-W47: 3
+- 2026-W49: 2
+
+## Failures
+
+- c08: `build-case` refused with exit 2, code `E-SPEC`, first line "spec: the question is empty after stripping the recommendation". The question is one line and that line matches the recommendation-line pattern, so stripping leaves nothing; the ask entry has no text of its own. Not built; nothing dropped or edited. Counts are in "c08 facts".
+- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment); rebuilt with a narrower quote, now PASS with `--max-number 589`. See "c16 rebuild".
+- The excerpt count is 0 for all 15 built cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.
+
+## c16 rebuild
+
+- First build moved (not deleted) to the `superseded-builds/c16-attempt-1/` folder of the private work folder (5 bundle files plus the old spec).
+- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (first build used all 106 words).
+- Rebuild exit 0; excerpts 0; options 2; binary yes; override no; week 2026-W47.
+- leak-check without a bound: FAIL check 6 only. `--max-number 589` (N = highest issue number among comments created before c16's `cutoff_at`): PASS, exit 0.
+
+## c08 facts
+
+Counts only; c08 was not built or altered, and `src` was not edited.
+
+- (a) The question: 1 line, 374 characters. It is the tool call's header (12 characters) joined to its question field (361 characters).
+- (b) Keyword that matched: `recommend`.
+- (c) Clauses (split at sentence ends, commas, semicolons): 5, of which 1 holds the keyword. Sentences: 4, of which 1 holds the keyword.
+- (d) The tool-call input of the ask holds `header` (12 characters, no keyword), `question` (361 characters, holds the keyword), `options` (2 items) and `multiSelect` (boolean). No other text field; no other input key besides `questions`. Header and question joined equal the spec question.
+- (e) Options: 2. Option labels holding a keyword: 1 of 2, and 0 of 2 once the `(Recommended)` tag is removed (the spec options are tag-free). Option descriptions holding a keyword: 0.
+- (f) Removing only the keyword clause leaves 33 words (at least 6: yes). Removing only the keyword sentence leaves 33 words (yes).
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
new file mode 100644
index 000000000..60b70af90
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/case-set-summary.md
@@ -0,0 +1,48 @@
+# Case set summary (Task 11, 2026-12-19)
+
+Numbers, opaque case ids and rule numbers only. No case text, option text, key quote or reference.
+
+Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository beside them. All outside every git checkout.
+
+## The 16 cases
+
+| Case | Source | Answer | Excerpts | Options | Binary | Override | leak-check | FLAG numbers |
+|---|---|---|---|---|---|---|---|---|
+| c01 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c02 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c03 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c04 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c05 | S1 | selection | 0 | 3 | no | no | PASS (max-number 548) | - |
+| c06 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c07 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c08 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c09 | S1 | selection | 0 | 3 | no | no | PASS (max-number 592) | - |
+| c10 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c11 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c12 | S1 | selection | 0 | 4 | no | no | PASS | - |
+| c13 | S1 | selection | 0 | 3 | no | no | PASS | - |
+| c14 | S1 | selection | 0 | 2 | yes | no | PASS | - |
+| c15 | S1 | selection | 0 | 3 | no | yes | PASS | - |
+| c16 | S4 | comment | 0 | 2 | yes | no | PASS (max-number 589) | - |
+
+Built: 16 of 16. leak-check: 16 PASS, 0 FAIL.
+
+## Strata of the 16 cases
+
+- Binary: 6; three or more options: 10; override: 2.
+- ISO weeks: 2026-W45 1, 2026-W46 10, 2026-W47 3, 2026-W49 2.
+
+These match the strata counts of Task 10 (6 binary, 10 with three or more options, 2 override).
+
+## Development cases (invented)
+
+| Case | Excerpts | Options | leak-check |
+|---|---|---|---|
+| c01 | 4 | 3 | PASS |
+| c02 | 4 | 2 | PASS |
+| c03 | 4 | 3 | PASS |
+
+## Probe items (invented)
+
+- Items: 14; real-case probes: 0; synthetic: 6; subtle: 6; control: 2; `insufficient_evidence` labels: 2.
+
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
new file mode 100644
index 000000000..d92d4a164
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/t11-leak-guard.log
@@ -0,0 +1,2 @@
+leak-guard: 259 staged file(s), 30 private source(s), 0 hit(s)
+rc=0
diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index e2c7be0dd..be4211856 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -468,6 +468,33 @@ def strip_recommendation(text: str) -> str:
     return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
 
 
+_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.?!;])(\s+)")
+
+
+def strip_question(text: str) -> str:
+    """The case question: `strip_recommendation`, and only when that leaves nothing, drop sentences.
+
+    A question written as one long line loses all of it to the line-level strip, so the
+    fallback removes just the sentences that state a recommendation and keeps the rest.
+    """
+    stripped = strip_recommendation(text)
+    if stripped or not text.strip():
+        return stripped
+    lines: list[str] = []
+    for ln in text.splitlines():
+        parts = _SENTENCE_SPLIT_RE.split(ln)  # sentence, spacing, sentence, ...
+        sents, seps = parts[0::2], parts[1::2]
+        kept = [i for i, s in enumerate(sents) if not _RECOMMEND_RE.search(s)]
+        if not kept:
+            continue
+        lines.append(
+            "".join(
+                sents[i] + (seps[i] if j < len(kept) - 1 else "") for j, i in enumerate(kept)
+            )
+        )
+    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()
+
+
 def _strip_excerpt(text: str) -> str:
     """`strip_recommendation`, but a text with no recommendation keeps its exact bytes."""
     stripped = strip_recommendation(text)
@@ -900,7 +927,7 @@ def build_case(
     recommended = spec.get("agent_recommended_option_id")
     if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
         raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
-    question = strip_recommendation(spec.get("question") or ask_text)
+    question = strip_question(spec.get("question") or ask_text)
     if not question:
         raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")
 
diff --git a/tests/review/decide/eval/test_cases.py b/tests/review/decide/eval/test_cases.py
index 2c9914f35..ef5c73b2b 100644
--- a/tests/review/decide/eval/test_cases.py
+++ b/tests/review/decide/eval/test_cases.py
@@ -1051,3 +1051,72 @@ def test_the_model_input_path_never_touches_a_key_path_for_a_clicked_case(click_
     cases.load_public_dir(root / "cases")
     cases.build_request(public, config="v0", output_dir=root / "out")
     assert key_guard == []
+
+
+# ------------------------------------------------------- the question keeps its other sentences
+
+ONE_LINE_QUESTION = (
+    "The sample cache holds entries for a fixed time today. "
+    "I recommend a sliding window for the next release. "
+    "Which expiry rule should the cache use? "
+    "Pick one of the two options below."
+)
+KEPT_SENTENCES = (
+    "The sample cache holds entries for a fixed time today. "
+    "Which expiry rule should the cache use? "
+    "Pick one of the two options below."
+)
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "How should the cache expire?\nI recommend B.\nA or B?",
+        "How should the cache expire? (Recommended)\nA or B?",
+        "How should the cache expire?\nA or B?",
+        "Intro line.\nWe suggest A.\nMiddle line.\nMy pick is B.\nLast line?",
+        "  padded question \n",
+        "",
+        "   \n",
+    ],
+)
+def test_strip_question_equals_strip_recommendation_when_the_line_strip_leaves_text(text):
+    assert cases.strip_recommendation(text) or not text.strip()
+    assert cases.strip_question(text) == cases.strip_recommendation(text)
+
+
+def test_strip_recommendation_still_empties_a_one_line_keyword_question():
+    assert cases.strip_recommendation(ONE_LINE_QUESTION) == ""
+
+
+def test_strip_question_drops_only_the_keyword_sentence_of_a_one_line_question():
+    assert cases.strip_question(ONE_LINE_QUESTION) == KEPT_SENTENCES
+    assert cases.strip_question("One sentence; I suggest B; last part?") == "One sentence; last part?"
+    assert cases.strip_question("Only this one: I recommend B.") == ""
+
+
+def test_a_one_line_question_with_one_keyword_sentence_builds_in_the_transcript_form(tmp_path, repo):
+    root = tmp_path / "private" / "owner30-s1"
+    cases.build_case(make_spec(tmp_path, repo, question=ONE_LINE_QUESTION), root)
+    assert public_of(root)["decision"]["question"] == KEPT_SENTENCES
+
+
+def test_a_one_line_ask_comment_with_one_keyword_sentence_builds_in_the_comment_form(tmp_path, repo):
+    comments = comment_list()
+    comments[0] = comment_obj(101, ONE_LINE_QUESTION, ASK_AT, ASK_AT)
+    root = tmp_path / "private" / "owner30-s1"
+    cases.build_case(comment_spec(tmp_path, repo, comments=comments), root)
+    public = cases.load_public(root / "cases" / "c05.public.json")
+    assert public["decision"]["question"] == KEPT_SENTENCES
+
+
+@pytest.mark.parametrize("make", ["transcript", "comment"])
+def test_a_question_that_is_one_keyword_sentence_is_still_refused_with_e_spec(tmp_path, repo, make):
+    only = "I recommend the sliding window."
+    if make == "transcript":
+        spec = make_spec(tmp_path, repo, question=only)
+    else:
+        spec = comment_spec(tmp_path, repo, comments=[comment_obj(101, only, ASK_AT, ASK_AT), *comment_list()[1:]])
+    with pytest.raises(CaseError) as err:
+        cases.build_case(spec, tmp_path / "x")
+    assert err.value.code == "E-SPEC" and "question is empty" in str(err.value)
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
