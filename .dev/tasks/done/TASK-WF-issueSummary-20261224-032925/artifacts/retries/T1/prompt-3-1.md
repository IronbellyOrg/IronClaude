da345207abe6805747b51d175402367053affda6
Review one task for spec compliance.

Task brief: ## Task 1: Define the six request forms

Write `.dev/issues/1731/research/jevforms.py`: pure functions that turn one new-issue description and an issue list into Jev requests, one set per form. Load `index_line` and `clean` from `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `kinds_found` from `comment_scan.py` beside it, and the four question texts from `.dev/issues/1104/research/manifest.json` (`settings.jev_questions`), all unchanged.

Six forms, and no other may be added later:

- `A` present (reference): the four-copy form of the study. Saved results only; the module builds no request for it.
- `B` one copy: the trial script's form (`build_requests` of the trial script named in ./source.md). State is `{"new_issue": text, "existing_issues": {"i<n>": line}}`; each of the four questions carries `instructions.existing_issue = "existing_issues.i<n>"`; 32 issues a request; ascending issue number.
- `C` three questions: as `B` without `needs_existing`. Why: on the saved four-copy results the other three questions alone keep every matching issue that all four keep.
- `D` shared work first: as `B`, sent in two passes. Pass one asks only `shared_work`. Pass two asks the other three questions only about issues whose first answer is 0.05 or more.
- `E` richer entry: as `B`, but each line is `#<n> [<STATE>] <title> :: <asks> :: names: <names>`. `<asks>` is the body's list-item lines (starting with `-`, `*`, `+` or a number and a period or bracket, then a space), taken after code fences and HTML comments are removed (M11), passed through `clean`, cut at 600 characters. With no list item the line is the plain `index_line`. No model writes anything.
- `F` shorter wording: as `B`, with these four question, true and false texts.

The texts for `F`:

- `shared_work`: "Is any part of what `new_issue` asks for also asked for by `existing_issue`?" / "At least one thing, even a small one, is asked for by both." / "Nothing is asked for by both."
- `same_code`: "Do `new_issue` and `existing_issue` change the same command, file or component?" / "Both change one particular command, file or component." / "No. General words such as issue, agent, skill, test or docs do not count."
- `needs_existing`: "Must `existing_issue` be done before `new_issue` can be?" / "`new_issue` needs something `existing_issue` has yet to build, fix or decide." / "`new_issue` needs nothing from `existing_issue`."
- `needed_by_existing`: "Must `new_issue` be done before `existing_issue` can be?" / "`existing_issue` needs something `new_issue` has yet to build, fix or decide." / "`existing_issue` needs nothing from `new_issue`."

The new-issue text is the case's `description.md` with its template heading removed, as the study's `jev_request` does. A line for which `kinds_found` reports anything secret-like is left out and its number returned, as the trial script does; a richer entry that is flagged falls back to the plain line before that rule applies.

Covers: REQ-1731002

Acceptance criteria:

- `tests/skills/test_issue_jev_forms.py` pins, on small fixtures, the request body of `B` (state keys, the pointer, 32 issues a request, ascending order, at most 128 questions) and that the four question texts of `B` equal `settings.jev_questions` of the study's manifest word for word.
- The same file covers the question set of `C`, both passes of `D` including an answer of exactly 0.05, the entry of `E` with and without list items, with a fenced list and a list inside an HTML comment that must both be ignored, and with a marker that has no space after it, the texts of `F`, and a secret-like line being left out.
- The module opens no network connection and starts no subprocess that calls a model.

AC ids: T1.AC1 = bullet 1; T1.AC2 = bullet 2; T1.AC3 = bullet 3

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)
Global constraints: ## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
Start sha: da345207abe6805747b51d175402367053affda6
Diff against the start snapshot: 
diff --git a/.dev/issues/1731/research/jevforms.py b/.dev/issues/1731/research/jevforms.py
new file mode 100644
index 000000000..8c703a325
--- /dev/null
+++ b/.dev/issues/1731/research/jevforms.py
@@ -0,0 +1,182 @@
+"""The six request forms of the issue 1731 study: pure functions, no network, no model.
+
+``A`` is the present four-copy form of issue 1104; only its saved results are used, so
+nothing is built for it. ``B`` to ``F`` carry each issue line once, in the state.
+"""
+
+from __future__ import annotations
+
+import importlib.util
+import json
+import re
+import sys
+from pathlib import Path
+
+from markdown_it import MarkdownIt
+
+HERE = Path(__file__).resolve().parent
+ROOT = HERE.parents[3]
+STUDY = ROOT / ".dev/issues/1104/research"
+SCRIPTS = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
+
+
+def load(name: str, path: Path):
+    """Import a script by path under a name that no other module uses."""
+    if name in sys.modules:
+        return sys.modules[name]
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[name] = module  # dataclasses look their module up by name
+    spec.loader.exec_module(module)
+    return module
+
+
+fetch = load("jev1731_fetch", SCRIPTS / "fetch_candidates.py")
+scan = load("jev1731_scan", SCRIPTS / "comment_scan.py")
+
+_SETTINGS = json.loads((STUDY / "manifest.json").read_text(encoding="utf-8"))[
+    "settings"
+]
+MODEL = _SETTINGS["jev_model"]
+QUESTIONS = _SETTINGS["jev_questions"]
+ALL = tuple(QUESTIONS)
+
+
+def _texts(ask: str, true: str, false: str) -> dict:
+    return {"ask": ask, "true": true, "false": false}
+
+
+SHORTER = {
+    "shared_work": _texts(
+        "Is any part of what `new_issue` asks for also asked for by `existing_issue`?",
+        "At least one thing, even a small one, is asked for by both.",
+        "Nothing is asked for by both.",
+    ),
+    "same_code": _texts(
+        "Do `new_issue` and `existing_issue` change the same command, file or component?",
+        "Both change one particular command, file or component.",
+        "No. General words such as issue, agent, skill, test or docs do not count.",
+    ),
+    "needs_existing": _texts(
+        "Must `existing_issue` be done before `new_issue` can be?",
+        "`new_issue` needs something `existing_issue` has yet to build, fix or decide.",
+        "`new_issue` needs nothing from `existing_issue`.",
+    ),
+    "needed_by_existing": _texts(
+        "Must `new_issue` be done before `existing_issue` can be?",
+        "`existing_issue` needs something `new_issue` has yet to build, fix or decide.",
+        "`existing_issue` needs nothing from `new_issue`.",
+    ),
+}
+
+FORMS = "BCDEF"  # the candidates; A is the reference
+BATCH = 32
+GATE = 0.05  # form D: pass two asks only about issues whose first answer reaches this
+ASKS_CHARS = 600
+
+# Copied from the study's runner (`_HEADING`), so the new issue reads as it did there.
+_HEADING = re.compile(r"\A\s*#[ \t]+Description given to /sc:issue --create[ \t]*\n")
+_COMMENT = re.compile(r"<!--.*?-->", re.S)
+_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])[ \t]+")
+# Block structure only. "code" and "html_block" are off so that a deeply indented fence,
+# or one right under an HTML tag, still counts as a fence.
+_BLOCKS = MarkdownIt("commonmark").disable(["code", "html_block", "inline"])
+
+
+def new_issue(description: str) -> str:
+    return _HEADING.sub("", description).strip()
+
+
+def outside_fences(text: str) -> list[str]:
+    """The lines outside code fences, as a Markdown parser finds them."""
+    text = text.replace("\r\n", "\n").replace("\r", "\n")  # the parser's line ends
+    fenced: set[int] = set()
+    for token in _BLOCKS.parse(text):
+        if token.type == "fence":
+            fenced.update(range(*token.map))
+    return [line for n, line in enumerate(text.split("\n")) if n not in fenced]
+
+
+def rich_line(record: dict) -> str:
+    """Form E: the body's list items stand where the start of the body stood."""
+    body = _COMMENT.sub(" ", record["body"] or "")
+    # Each item is cleaned on its own: cleaned together, two stray runs of backticks
+    # would take the items between them away.
+    cleaned = (
+        fetch.clean(line)[0] for line in outside_fences(body) if _ITEM.match(line)
+    )
+    asks = " ".join(filter(None, cleaned))[:ASKS_CHARS]
+    if not asks:
+        return fetch.index_line(record)
+    names = fetch.clean(record["body"])[1]
+    title = " ".join(record["title"].split())
+    line = f"#{record['number']} [{record['state']}] {title} :: {asks}"
+    named = " ".join(", ".join(names[: fetch.MAX_NAMES]).split())
+    return line + (f" :: names: {named}" if named else "")
+
+
+def issue_lines(form: str, records: list[dict]) -> tuple[list, list[int]]:
+    """``(number, line)`` pairs in number order, and the numbers held back as secret-like."""
+    lines, withheld = [], []
+    for record in sorted(records, key=lambda r: r["number"]):
+        line = rich_line(record) if form == "E" else fetch.index_line(record)
+        if form == "E" and scan.kinds_found(line):
+            line = fetch.index_line(record)
+        if scan.kinds_found(line):
+            withheld.append(record["number"])
+        else:
+            lines.append((record["number"], line))
+    return lines, withheld
+
+
+def question_names(form: str, stage: int = 1) -> tuple[str, ...]:
+    if form == "C":
+        return tuple(name for name in ALL if name != "needs_existing")
+    if form == "D":
+        return tuple(name for name in ALL if (name == "shared_work") == (stage == 1))
+    return ALL
+
+
+def requests(form: str, description: str, lines: list, stage: int = 1) -> list:
+    """``(state, questions)`` pairs of at most ``BATCH`` issues each."""
+    if form not in FORMS:
+        raise ValueError(f"no request is built for form {form!r}")
+    texts = SHORTER if form == "F" else QUESTIONS
+    names = question_names(form, stage)
+    lines = sorted(lines)
+    built = []
+    for start in range(0, len(lines), BATCH):
+        batch = lines[start : start + BATCH]
+        state = {
+            "new_issue": new_issue(description),
+            "existing_issues": {f"i{n}": line for n, line in batch},
+        }
+        questions = {
+            f"i{n}_{name}": {
+                "type": "noul",
+                "instructions": {
+                    "existing_issue": f"existing_issues.i{n}",
+                    "question": texts[name]["ask"],
+                },
+                "criteria": {
+                    "true": texts[name]["true"],
+                    "false": texts[name]["false"],
+                },
+            }
+            for n, _ in batch
+            for name in names
+        }
+        built.append((state, questions))
+    return built
+
+
+def passed_gate(answers: dict[int, dict]) -> list[int]:
+    """The issues form D asks about again, from the answers of pass one."""
+    return sorted(n for n, by_name in answers.items() if by_name["shared_work"] >= GATE)
+
+
+def body_bytes(state: dict, questions: dict) -> int:
+    """The size of the request body the study's sender posts."""
+    return len(
+        json.dumps({"model": MODEL, "state": state, "questions": questions}).encode()
+    )
diff --git a/tests/skills/test_issue_jev_forms.py b/tests/skills/test_issue_jev_forms.py
new file mode 100644
index 000000000..4ab673bd9
--- /dev/null
+++ b/tests/skills/test_issue_jev_forms.py
@@ -0,0 +1,205 @@
+"""Offline tests of the request forms of issue 1731: small fixtures, no network."""
+
+from __future__ import annotations
+
+import importlib.util
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+RESEARCH = ROOT / ".dev/issues/1731/research"
+
+
+def _load(name: str, path: Path):
+    if name in sys.modules:
+        return sys.modules[name]
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[name] = module
+    spec.loader.exec_module(module)
+    return module
+
+
+forms = _load("jev1731_forms", RESEARCH / "jevforms.py")
+
+DESCRIPTION = "# Description given to /sc:issue --create\n\nAdd a dark theme.\n"
+
+
+def record(number: int, body: str = "Some body.", title: str = "A title") -> dict:
+    return {"number": number, "state": "OPEN", "title": title, "body": body}
+
+
+def lines_for(form: str, count: int) -> list:
+    return forms.issue_lines(form, [record(n) for n in range(count, 0, -1)])[0]
+
+
+def names_asked(questions: dict) -> set[str]:
+    return {qid.split("_", 1)[1] for qid in questions}
+
+
+def test_one_copy_request_shape():
+    built = forms.requests("B", DESCRIPTION, lines_for("B", 33))
+    assert [len(state["existing_issues"]) for state, _ in built] == [32, 1]
+    state, questions = built[0]
+    assert set(state) == {"new_issue", "existing_issues"}
+    assert state["new_issue"] == "Add a dark theme."
+    assert list(state["existing_issues"]) == [f"i{n}" for n in range(1, 33)]
+    assert state["existing_issues"]["i1"].startswith("#1 [OPEN] A title :: ")
+    assert len(questions) == 128
+    one = questions["i7_same_code"]
+    assert one["type"] == "noul"
+    assert one["instructions"]["existing_issue"] == "existing_issues.i7"
+
+
+def test_one_copy_questions_are_the_study_words():
+    manifest = json.loads(
+        (ROOT / ".dev/issues/1104/research/manifest.json").read_text(encoding="utf-8")
+    )
+    study = manifest["settings"]["jev_questions"]
+    _, questions = forms.requests("B", DESCRIPTION, lines_for("B", 1))[0]
+    assert list(questions) == [f"i1_{name}" for name in study]
+    for name, texts in study.items():
+        asked = questions[f"i1_{name}"]
+        assert asked["instructions"]["question"] == texts["ask"]
+        assert asked["criteria"] == {"true": texts["true"], "false": texts["false"]}
+
+
+def test_heading_rule_is_the_study_rule():
+    source = (ROOT / ".dev/issues/1104/research/run.py").read_text(encoding="utf-8")
+    assert f'_HEADING = re.compile(r"{forms._HEADING.pattern}")' in source
+
+
+def test_three_questions_drop_needs_existing():
+    _, questions = forms.requests("C", DESCRIPTION, lines_for("C", 2))[0]
+    assert names_asked(questions) == {
+        "shared_work",
+        "same_code",
+        "needed_by_existing",
+    }
+    assert len(questions) == 6
+
+
+def test_shared_work_first_passes_and_gate():
+    lines = lines_for("D", 3)
+    _, first = forms.requests("D", DESCRIPTION, lines, stage=1)[0]
+    _, second = forms.requests("D", DESCRIPTION, lines, stage=2)[0]
+    assert names_asked(first) == {"shared_work"}
+    assert names_asked(second) == {
+        "same_code",
+        "needs_existing",
+        "needed_by_existing",
+    }
+    answers = {
+        1: {"shared_work": 0.05},
+        2: {"shared_work": 0.04},
+        3: {"shared_work": 0.9},
+    }
+    assert forms.passed_gate(answers) == [1, 3]
+
+
+F_TEXTS = {  # question, true, false
+    "shared_work": (
+        "Is any part of what `new_issue` asks for also asked for by `existing_issue`?",
+        "At least one thing, even a small one, is asked for by both.",
+        "Nothing is asked for by both.",
+    ),
+    "same_code": (
+        "Do `new_issue` and `existing_issue` change the same command, file or component?",
+        "Both change one particular command, file or component.",
+        "No. General words such as issue, agent, skill, test or docs do not count.",
+    ),
+    "needs_existing": (
+        "Must `existing_issue` be done before `new_issue` can be?",
+        "`new_issue` needs something `existing_issue` has yet to build, fix or decide.",
+        "`new_issue` needs nothing from `existing_issue`.",
+    ),
+    "needed_by_existing": (
+        "Must `new_issue` be done before `existing_issue` can be?",
+        "`existing_issue` needs something `new_issue` has yet to build, fix or decide.",
+        "`existing_issue` needs nothing from `new_issue`.",
+    ),
+}
+
+
+def test_shorter_wording_uses_its_own_texts():
+    _, questions = forms.requests("F", DESCRIPTION, lines_for("F", 1))[0]
+    asked = {
+        qid.split("_", 1)[1]: (
+            one["instructions"]["question"],
+            one["criteria"]["true"],
+            one["criteria"]["false"],
+        )
+        for qid, one in questions.items()
+    }
+    assert asked == F_TEXTS
+
+
+def test_richer_entry_uses_list_items():
+    body = "Intro words.\n\n- first ask in `run.py`\n2) second ask\n"
+    line = forms.rich_line(record(5, body))
+    assert line.startswith("#5 [OPEN] A title :: - first ask")
+    assert "second ask" in line
+    assert "Intro words" not in line
+    assert line.endswith(":: names: run.py")
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        "Plain words only.",
+        "```\n- inside a fence\n```\nPlain words.",
+        "~~~\n- inside a tilde fence\n~~~\nPlain words.",
+        "````\n```\n- inside a wrapped fence\n```\n````\nPlain words.",
+        "Plain words.\n```\n- inside a fence that is never closed",
+        "- ```\n  - inside a fence after a list marker\n  ```\nPlain words.",
+        "```\r\n- inside, with Windows line ends\r\n```\r\nPlain words.",
+        "<!--\n- inside a comment\n-->\nPlain words.",
+        "-no space after the marker\n**bold** words",
+    ],
+)
+def test_richer_entry_without_list_items_is_the_plain_line(body):
+    item = record(5, body)
+    assert forms.rich_line(item) == forms.fetch.index_line(item)
+
+
+@pytest.mark.parametrize(
+    ("body", "asks"),
+    [
+        ("```x``` is the flag.\n- real ask\n", "- real ask"),
+        ("- ```\n  - inside\n- real ask\n", "- real ask"),
+        (
+            "- type ``` to open\n- real ask\n- type ``` to close",
+            "- type ``` to open - real ask - type ``` to close",
+        ),
+    ],
+)
+def test_backticks_that_open_no_fence_keep_the_later_items(body, asks):
+    assert forms.rich_line(record(5, body)) == f"#5 [OPEN] A title :: {asks}"
+
+
+def test_richer_entry_is_cut():
+    line = forms.rich_line(record(5, "- " + "word " * 400))
+    assert len(line.split(" :: ")[1]) == forms.ASKS_CHARS
+
+
+def test_secret_like_line_is_left_out():
+    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
+    lines, withheld = forms.issue_lines("B", [record(1), record(2, secretish)])
+    assert [n for n, _ in lines] == [1]
+    assert withheld == [2]
+
+
+def test_flagged_richer_entry_falls_back_to_the_plain_line():
+    secretish = "pass" + "word: " + "abcd1234"
+    body = "A plain start. " * 40 + f"\n\n- {secretish}\n"
+    lines, withheld = forms.issue_lines("E", [record(1, body)])
+    assert withheld == []
+    assert lines == [(1, forms.fetch.index_line(record(1, body)))]
+
+
+def test_no_request_is_built_for_the_present_form():
+    with pytest.raises(ValueError):
+        forms.requests("A", DESCRIPTION, lines_for("B", 1))

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/issues/1731/research/jevforms.py b/.dev/issues/1731/research/jevforms.py
index 09c7cb31e..8c703a325 100644
--- a/.dev/issues/1731/research/jevforms.py
+++ b/.dev/issues/1731/research/jevforms.py
@@ -12,6 +12,8 @@ import re
 import sys
 from pathlib import Path
 
+from markdown_it import MarkdownIt
+
 HERE = Path(__file__).resolve().parent
 ROOT = HERE.parents[3]
 STUDY = ROOT / ".dev/issues/1104/research"
@@ -75,8 +77,10 @@ ASKS_CHARS = 600
 # Copied from the study's runner (`_HEADING`), so the new issue reads as it did there.
 _HEADING = re.compile(r"\A\s*#[ \t]+Description given to /sc:issue --create[ \t]*\n")
 _COMMENT = re.compile(r"<!--.*?-->", re.S)
-_FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
 _ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])[ \t]+")
+# Block structure only. "code" and "html_block" are off so that a deeply indented fence,
+# or one right under an HTML tag, still counts as a fence.
+_BLOCKS = MarkdownIt("commonmark").disable(["code", "html_block", "inline"])
 
 
 def new_issue(description: str) -> str:
@@ -84,25 +88,24 @@ def new_issue(description: str) -> str:
 
 
 def outside_fences(text: str) -> list[str]:
-    """The lines outside code fences; a fence that is never closed runs to the end."""
-    kept, fence = [], ""
-    for line in text.splitlines():
-        mark = _FENCE.match(line)
-        if not fence:
-            if mark:
-                fence = mark[1]
-            else:
-                kept.append(line)
-        elif mark and mark[1].startswith(fence) and not mark[2].strip():
-            fence = ""
-    return kept
+    """The lines outside code fences, as a Markdown parser finds them."""
+    text = text.replace("\r\n", "\n").replace("\r", "\n")  # the parser's line ends
+    fenced: set[int] = set()
+    for token in _BLOCKS.parse(text):
+        if token.type == "fence":
+            fenced.update(range(*token.map))
+    return [line for n, line in enumerate(text.split("\n")) if n not in fenced]
 
 
 def rich_line(record: dict) -> str:
     """Form E: the body's list items stand where the start of the body stood."""
     body = _COMMENT.sub(" ", record["body"] or "")
-    items = "\n".join(line for line in outside_fences(body) if _ITEM.match(line))
-    asks = fetch.clean(items)[0][:ASKS_CHARS]
+    # Each item is cleaned on its own: cleaned together, two stray runs of backticks
+    # would take the items between them away.
+    cleaned = (
+        fetch.clean(line)[0] for line in outside_fences(body) if _ITEM.match(line)
+    )
+    asks = " ".join(filter(None, cleaned))[:ASKS_CHARS]
     if not asks:
         return fetch.index_line(record)
     names = fetch.clean(record["body"])[1]
diff --git a/tests/skills/test_issue_jev_forms.py b/tests/skills/test_issue_jev_forms.py
index 569ed0b3f..4ab673bd9 100644
--- a/tests/skills/test_issue_jev_forms.py
+++ b/tests/skills/test_issue_jev_forms.py
@@ -154,6 +154,8 @@ def test_richer_entry_uses_list_items():
         "~~~\n- inside a tilde fence\n~~~\nPlain words.",
         "````\n```\n- inside a wrapped fence\n```\n````\nPlain words.",
         "Plain words.\n```\n- inside a fence that is never closed",
+        "- ```\n  - inside a fence after a list marker\n  ```\nPlain words.",
+        "```\r\n- inside, with Windows line ends\r\n```\r\nPlain words.",
         "<!--\n- inside a comment\n-->\nPlain words.",
         "-no space after the marker\n**bold** words",
     ],
@@ -163,6 +165,21 @@ def test_richer_entry_without_list_items_is_the_plain_line(body):
     assert forms.rich_line(item) == forms.fetch.index_line(item)
 
 
+@pytest.mark.parametrize(
+    ("body", "asks"),
+    [
+        ("```x``` is the flag.\n- real ask\n", "- real ask"),
+        ("- ```\n  - inside\n- real ask\n", "- real ask"),
+        (
+            "- type ``` to open\n- real ask\n- type ``` to close",
+            "- type ``` to open - real ask - type ``` to close",
+        ),
+    ],
+)
+def test_backticks_that_open_no_fence_keep_the_later_items(body, asks):
+    assert forms.rich_line(record(5, body)) == f"#5 [OPEN] A title :: {asks}"
+
+
 def test_richer_entry_is_cut():
     line = forms.rich_line(record(5, "- " + "word " * 400))
     assert len(line.split(" :: ")[1]) == forms.ASKS_CHARS

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T1.AC2 at=.dev/issues/1731/research/jevforms.py:78 anchor="taken after code fences and HTML comments are removed" chk=n,n,n,y family=code-fence-removal fix=remove fences that start on their own line, both backtick and tilde, ending at a matching fence or the end of the body; add a tilde case and a never-closed case first=A1 origin=new: only closed triple-backtick pairs are removed
F1.2 sev=blocking trigger=B1 ac=T1.AC2 at=tests/skills/test_issue_jev_forms.py:103 anchor="the texts of `F`" chk=y,n,n,n family=shorter-wording-coverage fix=assert every text of form F equals the task text first=A1 origin=new: the test checks 2 of 12 texts
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1731/research/jevforms.py:90 anchor="taken after code fences and HTML comments are removed" chk=n,n,n,y family=code-fence-removal fix=let the opening fence follow a list marker, do not treat a backtick line with another backtick after the opening run as a fence, and add one test case for each first=A2 origin=fix-induced: a fence opened after a list marker is not seen, and a line starting with inline triple backticks is read as an opening fence

Saved-probe re-check hit locations (may be empty): 
.dev/issues/1731/research/jevforms.py:81
.dev/issues/1731/research/jevforms.py:82
.dev/issues/1731/research/jevforms.py:90
.dev/issues/1731/research/jevforms.py:91
.dev/issues/1731/research/jevforms.py:93
.dev/issues/1731/research/jevforms.py:95
.dev/issues/1731/research/jevforms.py:96
.dev/issues/1731/research/jevforms.py:97
.dev/issues/1731/research/jevforms.py:106
tests/skills/test_issue_jev_forms.py:153
tests/skills/test_issue_jev_forms.py:154
tests/skills/test_issue_jev_forms.py:155
tests/skills/test_issue_jev_forms.py:156
tests/skills/test_issue_jev_forms.py:157
tests/skills/test_issue_jev_forms.py:179
.dev/issues/1731/research/jevforms.py:49
.dev/issues/1731/research/jevforms.py:144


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
