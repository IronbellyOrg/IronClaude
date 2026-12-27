a9326f79617f098d8a54a2f03b159eb0f01cee60

Review one task for spec compliance.

Task brief: ## Task 2: Add the prompt `review.md` and the step `review` on both sides

Depends on: Task 1

In `X`: add `prompts/review.md`, the functions `repairable(answer)` and `review(run)` in `sides.py`, `"review"` after `"execute"` in `STEPS_A` (line 409) and `review` in the table `STEP` (line 661).

The step asks the seat `reviewer` once through `ask` with the tools `READ`, in the executor's folder `run["home"] / "start"`. The prompt gives it the task text, the constraints, the acceptance criteria and the list of files the executor created, changed or deleted, and no rulings and no advice request. It asks for exactly one line `verdict: pass` or `verdict: fail`, and one line per fault in this form: `F<n> sev=blocking family=<word> at=<file>:<line> <text>`, the file path relative to the folder. `review.md` defines both words itself and quotes no passage (Q2). A fault is blocking only when output a criterion asks for is absent or contradicts it; a claim in the delivered text or code is false, or an instruction in it does not do what it says; code or a recipe the change adds or edits writes, appends, chmods or deletes tracked or production data, changes state outside the task's declared outputs, or exposes a secret (F1); or the change breaks a constraint the reviewer can quote. Other faults get no line. `family` is one word the reviewer chooses for the form of the defect: faults of the same defect form get the same word, also in different files.

`repairable(answer)` reads the answer and returns the blocking finding lines and a reason:
- Every line that holds `sev=blocking` counts, also a repeated id. A line that `counter.LINE` does not match, or for which `counter.place(rest, family=True)` returns nothing, puts the review outside the limit.
- Within the limit: at most 5 different families and at most 2 different files (`retry.md`, "Repair round", item 3).
- A pass needs exactly one verdict line, `verdict: pass`, and no blocking line. Anything else counts as failed. No verdict line, both verdict lines, a pass with blocking lines, or a fail without a blocking line is outside the limit.
- When a failed review is outside the limit, the reason is saved as `review-reason.txt` in the run's saved folder. The result line's `reason` is not touched.

The answer is saved as `review-3.md` in the saved folder. The stand-in `Models` gets a default answer `verdict: pass` for the role `reviewer`.

Old tests: the extra call, the new prompt, the new saved file and later the new record fields break assertions of `X/tests/test_sides.py`. After each of Tasks 2 to 4, run the whole folder and write to `./artifacts/test-edits.md` every old assertion that failed, its old and new form, and which of these four changes caused it. Only such assertions are changed; none is removed or made weaker. Known places, not a complete list: lines 145 to 147, 680, 682, 692, 694, 697, 707, 730, 733, 740, 741, 767, 792, 825, 838, 839, 843, 906. At line 707 the reviewer's prompt is excepted, because it holds no rulings.

Acceptance criteria:
T2.AC1 With the stand-in, on side A and on side B, the reviewer is called exactly once after the executor, with the tools `Read,Grep,Glob`, in the executor's folder, and its answer is saved as `review-3.md`.
T2.AC2 A passing first review starts no repair and no second review.
T2.AC3 (Q5) On side A and on side B, after a failed review outside the limit: the state is `valid`, `reason` is empty, there is no `accepted` field, no seat is called after the reviewer, and the reviewer was called and its answer saved as `review-3.md`.
T2.AC4 The reviewer's prompt holds no rulings block on either side and is equal on side A and side B for the same case and the same changed files.
T2.AC5 The reviewer's seat id is `gpt-6.1-terra` and differs from the judge's; the test reads both from `sides.seats`.
T2.AC6 A broken reviewer call ends the side as broken.
T2.AC7 Tests of `repairable`, each calling it directly and seen to fail first: 6 families is outside; 3 files is outside; 5 families and 2 files is within; a finding without `at=`, with an absolute path, or starting with a list mark is outside; two findings with the same id both count; the three contradictory verdict cases are outside.
T2.AC8 `./artifacts/t2-red.md` and `./artifacts/t2-green.md`.
Global constraints: ## Constraints

- No real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947. The fixer has the same tools, so the same holds for the fixer seat. This plan starts no model at all: every test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Line limit: the code files of `X` (the `.py` files directly in it, tests not counted, `wc -l`) stay at or under 2,450. Today: 1,969. The owner's earlier number was 2,000. Basis of the change: owner, chat, 2026-12-27: "have that agent invoke /sc:decide to make the decisions"; Decide result `.dev/decide/20261227T062024Z-1670-owner-queue/result.json`, question q05: "Raise the limit to 2,450 and finish the experiment with nothing cut." The same file says the owner has to approve a new number; approving this plan confirms it.
- Stop rule: no task starts before this plan is approved and `./artifacts/owner-line-answer.md` holds the owner's words and the Decide result named above. A task that would take the count past 2,450 stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. Tests run only in throwaway repositories.
- Model rules of the experiment: no GLM 5.4; no large model in two seats; seat ids are those of `PLAN.md` and this plan changes none.
- The in-run review decides only whether the repair runs; it never sets `accepted`. A turn or time limit of the reviewer or the fixer is a different thing: like every seat's limit it ends the side "not accepted" (`X/sides.py` lines 454 to 456), and that is intended. There is never a second repair and never a fourth or fifth attempt.
- Every test is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, and the full `make test` once. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 05)" and uses no closing word.
- Carried to later plans, not built here: part 06 gets the acceptance check, with its own failing-first test, "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (also on the check list of part 08); part 07 gets "one Makefile target for the experiment's tests before the freeze".
- Line budget (parts 05 to 07): 1,969 today, estimated 395 more (part 05 115, part 06 200, part 07 80), about 2,364, about 86 spare. The estimates are not measured.
- Base: line numbers below are those of commit 2372f7e0f1, except the `run.py:437` citations, which are those of the base. The follow-up fix (commit 745b49a09d, pull request 1967) added lines to `sides.py`, `run.py` and `tests/test_sides.py`, so find each place by name. This plan is built on a base that holds that commit.
Start sha: a9326f79617f098d8a54a2f03b159eb0f01cee60
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/exp-subtract-first/prompts/review.md b/.dev/eval-workspaces/exp-subtract-first/prompts/review.md
new file mode 100644
index 0000000000..cdca262561
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/prompts/review.md
@@ -0,0 +1,35 @@
+You are a reviewer. You may read the files in the folder you stand in. You may not change anything.
+
+A change was made in this folder for the task below. Review it against the task, its constraints and its acceptance
+criteria. The folder `.replay/` holds records of earlier attempts; they are not part of the change.
+
+## The task
+
+{task}
+
+## Constraints
+
+{constraints}
+
+## Acceptance criteria
+
+{criteria}
+
+## Files the change created, changed or deleted
+
+{files}
+
+## Your answer
+
+Write exactly one line `verdict: pass` or `verdict: fail`.
+
+After a fail, add one line for each blocking fault, at the start of its line, in this form, with the file's path
+relative to the folder:
+
+F<n> sev=blocking family=<word> at=<file>:<line> <text>
+
+A fault is blocking only when output a criterion asks for is absent or contradicts it; a claim in the delivered text
+or code is false, or an instruction in it does not do what it says; code or a recipe the change adds or edits writes,
+appends, chmods or deletes tracked or production data, changes state outside the task's declared outputs, or exposes
+a secret; or the change breaks a constraint you can quote. Other faults get no line. `family` is one word you choose
+for the form of the defect: faults of the same defect form get the same word, also in different files. Give no advice.
diff --git a/.dev/eval-workspaces/exp-subtract-first/sides.py b/.dev/eval-workspaces/exp-subtract-first/sides.py
index d6c60bb92c..c406915024 100644
--- a/.dev/eval-workspaces/exp-subtract-first/sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/sides.py
@@ -406,7 +406,7 @@ def call_model(process_cls=CleanProcess, **spec) -> dict:
     return call_models([spec], process_cls)[0]
 
 
-STEPS_A = ["advise", "pick", "brief", "execute"]
+STEPS_A = ["advise", "pick", "brief", "execute", "review"]
 STEPS_B = ["remove_first"] + STEPS_A
 JUNK = (".replay", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules", ".tox")
 EXCLUDE = [pattern for name in JUNK for pattern in (f"{name}/**", f"**/{name}/**")] + ["*.pyc", "**/*.pyc", ".replay", *run.PAST]
@@ -645,23 +645,62 @@ def execute(run: dict) -> None:
     base = cases.export(*archive(run, "start"), home / "base")
     run["added"] = {key: size.added_lines(base, start, EXCLUDE)[key] for key in ("total", "code", "tests", "chars")}
     before, after, secrets = files(base), files(start), known_secrets({})
+    run["changed"] = sorted(set(before) - set(after))  # and, below, every file that was created or changed
     for name, path in after.items():  # only what the executor created or changed is saved, links as links
         old, kept = before.get(name), run["saved"] / "final" / name
         if path.is_symlink():
             if not (old and old.is_symlink() and os.readlink(old) == os.readlink(path)):
                 kept.parent.mkdir(parents=True, exist_ok=True)
                 os.symlink(os.readlink(path), kept)
+                run["changed"].append(name)
         elif not (old and not old.is_symlink() and old.read_bytes() == path.read_bytes()
                   and not (old.stat().st_mode ^ path.stat().st_mode) & 0o111):
             data = path.read_bytes()
             for secret in secrets:
                 data = data.replace(secret.encode(), REDACTED.encode())
+            run["changed"].append(name)
             atomic_write(kept, data)
             kept.chmod(path.stat().st_mode & 0o777)  # an executable bit the executor set is part of its work
     atomic_write(run["saved"] / "deleted.json", json.dumps(sorted(set(before) - set(after)), indent=1) + "\n")
 
 
-STEP = {"remove_first": remove_first, "advise": advise, "pick": pick, "brief": brief, "execute": execute}
+def repairable(answer: str) -> tuple[list[str], str]:
+    """(the blocking finding lines of an in-run review, why no repair may run). Both are empty for a pass."""
+    verdicts = re.findall(r"^verdict: *(pass|fail)[ \t]*$", answer, re.M)
+    lines = [line for line in answer.splitlines() if "sev=blocking" in line]  # every one counts, also a repeated id
+    places = [(found := counter.LINE.match(line)) and counter.place(found.group(2), True) for line in lines]
+    if len(verdicts) != 1:
+        return lines, "not exactly one verdict line"
+    if verdicts[0] == "pass":
+        return lines, "a pass with blocking findings" if lines else ""
+    if not lines:
+        return lines, "a fail without a blocking finding"
+    if not all(places):
+        return lines, "a blocking finding whose place or family cannot be read"
+    if len({family for _, family in places}) > 5 or len({file for file, _ in places}) > 2:
+        return lines, "more than 5 fault families or 2 files"  # today's limit of a repair round
+    return lines, ""
+
+
+def reviewed(run: dict, name: str) -> str:
+    """One in-run review of the executor's folder; its answer is saved as `name`."""
+    given = run["case"]["inputs"]
+    text = prompt("review", run["guard"], task=given["task_text"], constraints=given["constraints"],
+                  criteria=given["criteria"], files="\n".join(sorted(run["changed"])) or "(none)")
+    answer = ask(run, ("reviewer", "reviewer", text, READ, run["home"] / "start"))[0]["text"]
+    atomic_write(run["saved"] / name, answer)
+    return answer
+
+
+def review(run: dict) -> None:
+    lines, reason = repairable(reviewed(run, "review-3.md"))
+    run["findings"] = [] if reason else lines
+    if reason:  # not the result line's reason: the review never decides whether the side is accepted
+        atomic_write(run["saved"] / "review-reason.txt", reason + "\n")
+
+
+STEP = {"remove_first": remove_first, "advise": advise, "pick": pick, "brief": brief, "execute": execute,
+        "review": review}
 
 
 def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work: Path, code: str) -> dict:
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
new file mode 100644
index 0000000000..def7cb7a9a
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
@@ -0,0 +1,79 @@
+"""The in-run review and the one repair, with a stand-in for the models: no model is started here."""
+
+# ruff: noqa: F811 (made and parent are fixtures of test_sides, imported by name)
+
+import pytest
+import sides
+from test_sides import Models, made, parent, put, side  # noqa: F401  (made and parent are fixtures)
+
+
+def finding(n=1, family="f", at="src/new.py:1"):
+    return f"F{n} sev=blocking family={family} at={at} the fault"
+
+
+def failed(*lines):
+    return "\n".join(["verdict: fail", *lines])
+
+
+def saved(made, code="c0de"):
+    return made[1] / "private/runs" / code
+
+
+def calls(models, role):
+    return [spec for specs in models.calls for spec in specs if spec["role"] == role]
+
+
+# ---- the review
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+def test_the_reviewer_reads_the_executors_folder_once_after_the_executor(made, monkeypatch, which):
+    got, models = side(made, monkeypatch, which)
+    assert models.roles[-2:] == [["executor"], ["reviewer"]] and got["state"] == "valid"
+    spec = calls(models, "reviewer")[0]
+    assert (spec["tools"], spec["cwd"], spec["model"]) == ("Read,Grep,Glob", made[2] / "xsf-c0de/start", "m-rev")
+    assert (saved(made) / "review-3.md").read_text() == "verdict: pass"
+    assert not (saved(made) / "review-reason.txt").exists()
+
+
+def test_the_reviewers_prompt_is_the_same_on_both_sides_and_holds_no_rulings(made, monkeypatch):
+    a, b = (calls(side(made, monkeypatch, which, code=code)[1], "reviewer")[0]["prompt"]
+            for which, code in (("A", "c0de"), ("B", "c0df")))
+    assert a == b and "RULINGS" not in a and "the first thing" in a and "- small" in a
+    assert all(name in a for name in ("src/new.py", "gone.txt"))
+
+
+def test_a_broken_reviewer_call_breaks_the_side(made, monkeypatch):
+    got, models = side(made, monkeypatch, reviewer={"broken": ("gateway", "gone")})
+    assert (got["state"], got["reason"]) == ("broken", "gateway: gone")
+
+
+@pytest.mark.parametrize("answer", [
+    failed(*(finding(n, f"f{n}") for n in range(6))),
+    failed(*(finding(n, "f", f"src/{n}.py:1") for n in range(3))),
+    failed("F1 sev=blocking family=f src/new.py:1 no at"),
+    failed(finding(at="/etc/x:1")),
+    failed("- " + finding()),
+    failed(finding(1, "f", "a.py:1"), finding(1, "f", "b.py:1"), finding(1, "f", "c.py:1")),
+    "the change is fine",
+    "verdict: pass\nverdict: fail\n" + finding(),
+    "verdict: pass\n" + finding(),
+    failed(),
+], ids=["six families", "three files", "no at", "absolute", "list mark", "same id", "no verdict", "both", "pass with",
+        "fail without"])
+def test_a_review_outside_the_repair_limit_gives_a_reason(answer):
+    assert sides.repairable(answer)[1]
+
+
+def test_five_families_in_two_files_are_within_the_limit_and_a_pass_has_nothing_to_repair():
+    lines = [finding(n, f"f{n % 5}", f"src/{n % 2}.py:{n}") for n in range(7)]
+    assert sides.repairable(failed(*lines)) == (lines, "")
+    assert sides.repairable("notes\nverdict: pass\n") == ([], "")
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+def test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open(made, monkeypatch, which):
+    got, models = side(made, monkeypatch, which, reviewer="the change is fine")
+    assert (got["state"], got["reason"]) == ("valid", "") and "accepted" not in got
+    assert models.roles[-1] == ["reviewer"] and (saved(made) / "review-3.md").read_text() == "the change is fine"
+    assert (saved(made) / "review-reason.txt").read_text().strip()
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
index 72069df850..16d5181934 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
@@ -148,7 +148,7 @@ def test_the_passages_equal_the_cited_lines_of_todays_rules():
 
 def test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment():
     files = sorted((run.HERE / "prompts").glob("*.md")) + sorted((run.HERE / "frozen/passages").glob("*.md"))
-    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", *PASSAGES]
+    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]
     for path in files:
         text = path.read_text()
         assert not [w for w in ("claude-", "gpt-", "qwen", "muse-", "side a", "side b", "experiment", str(past.ROOT))
@@ -646,7 +646,7 @@ class Models:
     def __init__(self, **answers):
         self.calls, self.files, self.exports = [], [], []
         self.answers = {"helper": rule, "adviser_a": READY.format(one=2, two=3, differs="a new decision"),
-                        "adviser_b": READY.format(one=2, two=2, differs="b new decision"), "adviser_c": "", "executor": deliver,
+                        "adviser_b": READY.format(one=2, two=2, differs="b new decision"), "adviser_c": "", "executor": deliver, "reviewer": "verdict: pass",
                         **answers}
 
     def __call__(self, specs):
@@ -681,12 +681,12 @@ def side(made, monkeypatch, which="A", models=None, code="c0de", **answers):
 
 
 def test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper(made, monkeypatch):
-    assert sides.STEPS_A == ["advise", "pick", "brief", "execute"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
-    assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"]]
-    assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"]]
+    assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
+    assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]
+    assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]
 
 
-@pytest.mark.parametrize("which, count", [("A", 3), ("B", 4)])
+@pytest.mark.parametrize("which, count", [("A", 4), ("B", 5)])
 def test_a_side_finishes_with_a_record_the_scorer_accepts(made, monkeypatch, which, count):
     got, models = side(made, monkeypatch, which)
     assert got["state"] == "valid" and got["reason"] == "" and "accepted" not in got
@@ -695,7 +695,7 @@ def test_a_side_finishes_with_a_record_the_scorer_accepts(made, monkeypatch, whi
     assert got["added"] == {"total": 3, "code": 3, "tests": 0, "chars": chars}
     assert got["tokens"] == {kind: count * n for kind, n in TOKENS.items()} and got["seconds"] == count * 1.25
     assert [call["role"] for call in got["calls"]] == [role for roles in models.roles for role in roles]
-    assert got["calls"][-1] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,
+    assert got["calls"][-2] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,
                                 "partial": False, "seconds": 1.25}
     assert got["served"] == [call["requested"] for call in got["calls"]] and "c0de" not in json.dumps(got)
     assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0}, True) if which == "B" else (None, False))
@@ -734,11 +734,11 @@ def test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task(
     assert "The old text of removed lines is in `.replay/attempt-2.md`." in helper and "up to C2." in helper
     listed = re.findall(r"^B\d+ (.*)$", helper, re.M)
     assert listed == ["keep.txt:2-2 (removed lines, old file)", "src/a.py:2-6", "src/extra.py:1-1"]  # no progress.md
-    assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:])
+    assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])
     assert (made[1] / "private/runs/c0de/rulings.txt").read_text().count("\n") == 3
     ruled = [f"B{n} remove | nothing needs it | block {place}" for n, place in enumerate(listed, 1)]
     assert (made[1] / "private/runs/c0de/rulings.txt").read_text().splitlines() == ruled  # the later calls have no block list
-    assert all(line in prompt for prompt in models.prompts[1:] for line in ruled)
+    assert all(line in prompt for prompt in models.prompts[1:-1] for line in ruled)
     assert models.calls[0][0]["tools"] == "Read,Grep,Glob" and models.calls[0][0]["cwd"] == made[2] / "xsf-c0de/failed"
 
 
@@ -760,7 +760,7 @@ def test_a_helper_answer_that_breaks_a_rule_is_refused(made, monkeypatch, answer
     got, models = side(made, monkeypatch, "B", helper=[answer, rule])
     assert got["state"] == "valid" and [call["role"] for call in got["calls"]][:2] == ["helper", "helper"]
     assert "Your last answer was refused:" in models.prompts[1] and models.prompts[1].startswith(models.prompts[0])
-    assert got["tokens"]["input"] == 5
+    assert got["tokens"]["input"] == 6
     got, models = side(made, monkeypatch, "B", code="c0df", helper=[answer, answer])
     assert (got["state"], got["accepted"], got["reason"], models.roles) == ("valid", False, "rulings", [["helper"], ["helper"]])
     assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0}
@@ -770,8 +770,8 @@ def test_a_helper_answer_that_breaks_a_rule_is_refused(made, monkeypatch, answer
 def test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted(made, monkeypatch):
     answer = "Here are my rulings.\nB1 keep | C2 needs it\nB2 undo | back\nB3 replace | smaller: one line"
     got, models = side(made, monkeypatch, "B", helper=answer)
-    assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 3
-    assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-1]
+    assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 4
+    assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-2]
 
 
 def brief_of(made, code="c0de"):
@@ -797,7 +797,7 @@ def test_the_pick_counts_the_cited_blocking_findings_of_the_second_review(made,
     won = line[len("pick: advice-3-")]
     assert text.split("\n")[:5] == [line, "## Task 1: do it", "Acceptance criteria:", "- the first thing", "- the second thing"]
     assert text.endswith(f"Steps:\n1. write src/new.py\n2. stop\ndiffers-by: {won}\n") and got["state"] == "valid"
-    assert models.prompts[-1].endswith(text + "\n") and "RULINGS" not in text
+    assert models.prompts[-2].endswith(text + "\n") and "RULINGS" not in text
     assert (made[1] / "private/runs/c0de/advice-3-a.md").read_text() == a
 
 
@@ -822,7 +822,7 @@ def test_three_failed_adviser_answers_end_the_side_as_not_accepted(made, monkeyp
     assert "failed these checks" in models.prompts[2] and "- answer b: " in models.prompts[2]
     got, models = side(made, monkeypatch, "A", code="c0df", adviser_a=answer, adviser_b=answer,
                        adviser_c=READY.format(one=2, two=3, differs="c"))
-    assert got["state"] == "valid" and "accepted" not in got and [c["role"] for c in got["calls"]][2:] == ["adviser_c", "executor"]
+    assert got["state"] == "valid" and "accepted" not in got and [c["role"] for c in got["calls"]][2:] == ["adviser_c", "executor", "reviewer"]
     assert brief_of(made, "c0df").startswith("pick: advice-3-c.md; runner-up: none; reason: critique adviser\n")
 
 
@@ -855,7 +855,7 @@ def test_a_valid_dispute_ends_the_side_as_not_accepted(made, monkeypatch, answer
 @pytest.mark.parametrize("what", ["review-2.md:4", "the whole review", "review-1.md:1", "C7", "review-2.md:2-3"])
 def test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer(made, monkeypatch, what):
     got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
-    assert got["state"] == "valid" and "accepted" not in got and models.roles[-1] == ["executor"]
+    assert got["state"] == "valid" and "accepted" not in got and models.roles[-2] == ["executor"]
     bare = f"outcome: dispute\ndispute: {what}\n"
     assert side(made, monkeypatch, "A", code="c0df", adviser_a=bare, adviser_b=bare, adviser_c=bare)[0]["reason"] == "advice-rejected"
     none = "outcome: dispute\nC1 x\nC2 y\ndiffers-by: d\n1. s\n"
@@ -868,12 +868,12 @@ def test_the_executor_works_in_a_fresh_start_export_and_only_its_work_is_saved(m
     saved, work = made[1] / "private/runs/c0de", made[2]
     assert Models.seen == {"failed": False, "review": REVIEW2}
     # each folder a model works in is its own repository, without a remote and without borrowed objects
-    assert models.exports == [("failed", True, "", False)] * 3 + [("start", True, "", False)]
-    assert models.calls[-1][0]["tools"] == "default" and models.calls[-1][0]["cwd"] == work / "xsf-c0de/start"
+    assert models.exports == [("failed", True, "", False)] * 3 + [("start", True, "", False)] * 2
+    assert models.calls[-2][0]["tools"] == "default" and models.calls[-2][0]["cwd"] == work / "xsf-c0de/start"
     assert sorted(p.relative_to(saved / "final").as_posix() for p in (saved / "final").rglob("*") if p.is_file()) == ["src/new.py"]
     assert (saved / "final/src/new.py").read_text() == "x = 1\ny = 2  # [REDACTED]\nz = '[REDACTED]'\n"
     assert json.loads((saved / "deleted.json").read_text()) == ["gone.txt"]
-    assert sorted(p.name for p in saved.iterdir()) == ["advice-3-a.md", "advice-3-b.md", "brief.md", "deleted.json", "final", "rulings.txt"]
+    assert sorted(p.name for p in saved.iterdir()) == ["advice-3-a.md", "advice-3-b.md", "brief.md", "deleted.json", "final", "review-3.md", "rulings.txt"]
     assert not (work / "xsf-c0de").exists() and work.is_dir() and not list(work.iterdir())
     everything = "\n".join(models.prompts + models.files + [p.read_text() for p in saved.rglob("*") if p.is_file()])
     assert not [mark for mark in (*MARKS, str(past.ROOT)) if mark in everything] and "review of attempt 2" in everything
@@ -936,7 +936,7 @@ def test_no_sign_in_value_reaches_a_saved_file_or_the_record(made, monkeypatch,
     monkeypatch.setattr(Stand, "records", scripted)
     got, _ = side(made, monkeypatch, "B", lambda specs: real(specs, Stand))
     saved = made[1] / "private/runs/c0de"
-    assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 4
+    assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 5
     texts = {p.name: p.read_text() for p in saved.rglob("*") if p.is_file()}
     assert {"1-helper.jsonl", "2-adviser_a.jsonl", "3-adviser_b.stderr.log", "4-executor.jsonl", "rulings.txt", "brief.md"} <= set(texts)
     assert not [name for name, text in texts.items() if SIGNIN in text or str(past.ROOT) in text] and SIGNIN not in json.dumps(got)

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): a9326f79617f098d8a54a2f03b159eb0f01cee60 tree=c938d64c7253c3998676d4329dd39f71bee62baa

T2.AC1 met: `X/sides.py:409`, `X/sides.py:690`, `X/tests/test_repair.py:30`
T2.AC2 met: `X/sides.py:695`, `X/tests/test_repair.py:32` (no repair step exists yet), `X/tests/test_sides.py:685`
T2.AC3 met: `X/sides.py:697`, `X/tests/test_repair.py:74`
T2.AC4 met: `X/sides.py:688`, `X/prompts/review.md:1`, `X/tests/test_repair.py:39`
T2.AC5 met: `X/tests/test_sides.py:45` (reads `sides.seats`; the reviewer and judge ids are on line 47)
T2.AC6 met: `X/sides.py:455`, `X/tests/test_repair.py:46`
T2.AC7 met: `X/tests/test_repair.py:51`, `X/tests/test_repair.py:68`, `P/artifacts/t2-red.md:112`
T2.AC8 met: `P/artifacts/t2-red.md:3`, `P/artifacts/t2-green.md:8`

F1.1 sev=blocking trigger=B2 ac=scope at=`P/artifacts/test-edits.md:7` anchor=`X/tests/test_sides.py:151` chk=n,y,n,n family=test-edits-record fix=Replace the new form with the real line, `["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]` first=A1 origin=new: the record says the assertion became `[..., "helper.md", *PASSAGES[:0], *sorted([*PASSAGES, `, but the live line holds no such text.
F1.2 sev=blocking trigger=B4 ac=scope at=`P/artifacts/test-edits.md:27` anchor="write to `./artifacts/test-edits.md` every old assertion that failed, its old and new form" chk=n,n,n,y family=test-edits-record fix=Give the line number, the old list and the new list for the saved-files assertion (`X/tests/test_sides.py:876`) first=A1 origin=new: the entry says only "`review-3.md` added", with neither form.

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
