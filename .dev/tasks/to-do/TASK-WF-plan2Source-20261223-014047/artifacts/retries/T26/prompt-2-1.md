5901665934defed56b343be2430f318361cfaa84
Review one task for spec compliance.

Task brief: ## Task 26: Build the weekly tally from `integration`

Depends on: Task 2, Task 25

Builds from: `./source.md` head section R5 item 5 and section 4.5 (the scoring table columns and the exit rule SH-3); `.dev/issues/917/owner-direction-20261217-addendum-3.md` decision 2 item 5. Create `src/superclaude/cli/review/decide/invoke/shadow.py` (standard library only; imports no module of the eval or pipeline packages) and replace the `shadow-tally` stub of Task 2. `shadow-tally [--since <date>] [--ref <ref>] [--out <file>]` (default ref `origin/integration`) lists the files under `.dev/decide/shadow/` at that ref with `git ls-tree -r --name-only` and reads each with `git show <ref>:<path>`, reads the lines of Task 25 (a malformed or newer-version line is skipped and counted), keeps lines whose `asked_at` is on or after `--since`, and writes a CSV with a leading `login` column and then exactly the thirteen columns of source section 4.5 (`ask_id` holds the ask hash): `ask_id`, `complexity`, `answer_quick`, `answer_default`, `answer_deep`, `answer_human`, `tokens_quick`, `time_quick_s`, `tokens_default`, `time_default_s`, `tokens_deep`, `time_deep_s`, `time_human_s`; a column of a depth not in the pair is empty and a failed run is written `failed`. It prints a summary per login and for everyone: counts per complexity, agreement of each source with the human answer, medians of tokens and time per source (a failed run is left out of the medians and its count printed; the ledger's seconds is the sum of the per-call `wall_s` and does not include `timings.panel_s`, so it is not the B7 time and not comparable with `time_human_s`) (MF-01), the count of each `state` per source, the number of days the records span and the number of asks with a human answer (the two numbers of the exit rule SH-3: at least seven days and at least 30 answered asks). Add `tests/review/decide/test_shadow_tally.py` with a temporary git repository that holds the results files of two logins on a branch.

Acceptance criteria:
- T26.AC1: The CSV has the fourteen columns in that order, a depth not in the pair leaves its three cells empty, and a failed run is written `failed` and is not counted in the medians (a test each).
- T26.AC2: For 29 asks over 8 days the summary reports the count rule as not met; for 30 asks over 7 days it reports it met (a test each).
- T26.AC3: The command reads only through `git ls-tree` and `git show` and writes only the file named by `--out`; the module imports no module of the eval or pipeline packages; the `shadow-tally` stub text "not built" is gone and `tests/review/decide/test_subcommand_registry.py` still passes unedited.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task. (2) `uv run pytest tests/review/decide` passed when this review was requested. (3) The lines this command reads are written by `asks decide shadow-record` (Task 25, src/superclaude/cli/asks/decision_shadow.py).

Global constraints: the plan's `## Constraints` section, quoted in full:
- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `runner.py` and `calls.py` of the eval package are edited by Task 9 only (`runner.py` in `Run.__init__`, `keys_of` and the dispatch entry, `calls.py` in `read_calls`) (MF-02, MF-03); `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. The ready command of LR-5 and LR-7 includes `eval judge` and the owner's start covers it (LR-6 is outside scoring and has nothing to judge); calibration (`eval calibrate`) is a fourth owner-started step when a study needs it (MF-07). No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.
Start sha: 5901665934defed56b343be2430f318361cfaa84
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T26/full-2-1.diff (it is `git diff` of the start snapshot tree 5901665934defed56b343be2430f318361cfaa84 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/invoke/shadow.py b/src/superclaude/cli/review/decide/invoke/shadow.py
index 3cb735687..17395cb86 100644
--- a/src/superclaude/cli/review/decide/invoke/shadow.py
+++ b/src/superclaude/cli/review/decide/invoke/shadow.py
@@ -51,7 +51,13 @@ class TallyError(ValueError):
 
 
 def _git(*args: str) -> str:
-    done = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
+    done = subprocess.run(  # a bad byte spoils its own line, not the whole tally
+        ["git", *args],
+        capture_output=True,
+        encoding="utf-8",
+        errors="replace",
+        check=False,
+    )
     if done.returncode != 0:
         raise TallyError(f"git {args[0]} failed: {done.stderr.strip()}")
     return done.stdout
@@ -68,16 +74,27 @@ def _line(text: str) -> dict[str, Any] | None:
     runs = data.get("runs")
     if not (isinstance(data.get("ask_hash"), str) and isinstance(runs, list)):
         return None
-    return data if all(isinstance(r, dict) for r in runs) else None
+    if not all(
+        isinstance(r, dict) and isinstance(r.get("pipeline"), str) for r in runs
+    ):
+        return None
+    at = data.get("asked_at")
+    if at is not None:
+        try:
+            date.fromisoformat(str(at)[:10])
+        except ValueError:
+            return None
+    return data
 
 
 def read(ref: str, since: str | None = None) -> tuple[list[dict], int]:
     """`(lines with their login, number of lines skipped)` of the results files at `ref`."""
     if ref.startswith("-"):
         raise TallyError(f"not a ref: {ref}")
-    names = _git("ls-tree", "-r", "--name-only", "--full-tree", ref, "--", FOLDER)
+    # -z: a name with other than plain characters comes as it is, not quoted
+    names = _git("ls-tree", "-r", "-z", "--name-only", "--full-tree", ref, "--", FOLDER)
     lines, skipped = [], 0
-    for path in names.splitlines():
+    for path in names.split("\0"):
         parts = path.split("/")
         if len(parts) != 5 or not path.endswith(".jsonl"):
             continue  # <FOLDER>/<login>/<file>.jsonl
diff --git a/tests/review/decide/test_shadow_tally.py b/tests/review/decide/test_shadow_tally.py
index 4e96833bb..4e4a9bae5 100644
--- a/tests/review/decide/test_shadow_tally.py
+++ b/tests/review/decide/test_shadow_tally.py
@@ -149,6 +149,23 @@ def test_a_bad_or_newer_line_is_counted_and_since_filters(tmp_path, monkeypatch)
     assert [r["ask_id"] for r in rows(out)] == [f"{3:016x}"]
 
 
+def test_a_damaged_line_is_skipped_and_a_name_with_an_accent_is_read(
+    tmp_path, monkeypatch
+):
+    bad_date = line(2, asked_at="garbage")
+    bad_depth = line(3, runs=[{**run("standard"), "pipeline": ["x"]}])
+    repo = repository(tmp_path, monkeypatch, ann=[line(1), bad_date, bad_depth])
+    folder = repo / shadow.FOLDER / "bea"
+    folder.mkdir()
+    text = b"\xff not utf-8\n" + json.dumps(line(4)).encode() + b"\n"
+    (folder / "noissue-h\u00e9l\u00e8ne.jsonl").write_bytes(text)
+    git(repo, "add", "-A")
+    git(repo, "commit", "-q", "-m", "more")
+    code, out = tally()
+    assert code == 0, out
+    assert "lines read: 2; skipped (malformed or newer): 3" in out
+
+
 def test_it_reads_with_ls_tree_and_show_and_writes_only_the_out_file(
     tmp_path, monkeypatch
 ):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/invoke/shadow.py:71 anchor="a malformed or newer-version line is skipped and counted" chk=n,n,n,y family=malformed-line-skip fix=skip a bad date or depth name, and replace a bad byte first=A1 origin=new: some damaged lines stop the whole tally.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/invoke/shadow.py:82 anchor="reads each with `git show <ref>:<path>`" chk=n,n,n,y family=quoted-path-dropped fix=read the names with -z first=A1 origin=new: a file with a non-ASCII name is left out without a word.
Saved-probe re-check hit locations (may be empty): python: _line, read, _git in src/superclaude/cli/review/decide/invoke/shadow.py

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
