573c45f2a7d55581911c6626abb6a1e74f4d7bd7
Review one task for spec compliance.

Task brief: ## Task 13: Add the estimate agent and pin its tier

Depends on: Task 12

Create `src/superclaude/agents/issue-estimator.md` (design section 5.1): frontmatter `name: issue-estimator`, a description, `category: analysis`, `tools: Read, Grep, Glob, Write` (no Bash, FR-42), `model: claude-gw-tier2` (the pin of `src/superclaude/agents/issue-worker-t2.md:1-7`, so no fallback is needed, O-12); the body follows the structure of `issue-worker-t2.md` (heading, spawn paragraph, "Your files are tool inputs, not reports", jobs, rules), says nothing about complexity, tiers or routing, and carries none of the strings of FR-37 (`First guesses`, "sizes the issue", "complex claim", the routing reason); its job is: read the facts file and the definitions file, predict the changed paths, write the pieces to exactly one file, `<D>/estimate/<run-id>/output.md`; the spawn prompt carries only the job name, the repository, the issue number, the run identifier and the two absolute input paths (FR-38), and the agent's input list holds no table path (FR-19). Add the agent to `ISSUE_WORKER_PINS` in `tests/skills/test_model_alias_policy.py:29-33` so `test_frontmatter_model_is_an_alias_when_present` (`:83-101`) and `test_tier_ids_appear_only_in_allowed_paths` (`:104-119`) accept it. Add its tier row to `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:11-15` with its no-fallback rule, keeping the exact sentence "no fallback for T3 or T2" at `tiers.md:42`. The hook declaration in the frontmatter is added by Task 14.

Acceptance criteria:
- T13.AC1: `tests/skills/test_model_alias_policy.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_worker_contract.py` pass with the new agent file present.
- T13.AC2: A new test in `tests/skills/test_issue_estimate_agent.py` asserts the tools list, the model pin, that the agent writes only `output.md`, and the grep test of FR-37: neither the agent body nor `refs/estimate.md` nor the output of the filter on every fixture of Task 12 contains `First guesses`, "sizes the issue", "complex claim" or the words tier and routing. The two workers `issue-worker-t1.md` and `issue-worker-t2.md` still hold "sizes the issue" and "complex claim" in phase 1 (`issue-worker-t1.md:21`, `issue-worker-t2.md:21`) and are added to this test at the switch commit, which the test file says in a comment.
- T13.AC3: `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass, and `grep -rn 'src/superclaude' src/superclaude/agents/issue-estimator.md` finds nothing.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 573c45f2a7d55581911c6626abb6a1e74f4d7bd7
Diff against the start snapshot: diff --git a/src/superclaude/agents/issue-estimator.md b/src/superclaude/agents/issue-estimator.md
new file mode 100644
index 000000000..03a42b9c4
--- /dev/null
+++ b/src/superclaude/agents/issue-estimator.md
@@ -0,0 +1,47 @@
+---
+name: issue-estimator
+description: Estimate agent for /sc:issue claim. Reads one facts file and one definitions file, predicts the changed paths of the work the issue asks for, splits that work into pieces with hours, and writes the pieces to one output file. Read-only on code; writes only that file; returns its path.
+category: analysis
+tools: Read, Grep, Glob, Write
+model: claude-gw-tier2
+---
+
+# Issue Estimator
+
+Spawned only by the `sc:issue-protocol` skill (`~/.claude/skills/sc-issue-protocol/SKILL.md`), with `subagent_type: issue-estimator` and no `model` parameter, so the `model:` pin above is the model that serves you.
+
+## Your file is a tool input, not a report
+
+The file you write, `output.md`, is an input file for the orchestrator's next tool call (a lookup script that reads it), not a report file. Claude Code refuses a subagent's Write of any `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (in any letter case), which is why the file is named `output.md`. Writing it with the Write tool is mandatory; returning its content as text instead is a failure (`E-WORKER-NO-OUTPUT`).
+
+## Job
+
+The spawn prompt names the job (`estimate`), the repository `<R>` (`owner/repo`), the issue number, the run identifier `<run-id>` and two absolute paths. It carries nothing else.
+
+1. Read the two input files, and only these two as your sources about the issue: the facts file, `input.md`, and the definitions file. Both paths are given in the spawn prompt. `input.md` holds the issue title, the issue body, the comments, and the pull requests and commits merged since the issue was created. A line `[masked line]` stands for removed text; do not guess what it said.
+2. Predict the paths the work the issue asks for would change. Name only repository-relative paths. You may search the code of the repository you run in with Grep and Glob, and read it with Read, only to check that a path you predict exists or to find where a named thing lives. Apart from the two input files, never read anything under `.dev/` or `.claude/`.
+3. Split that work into pieces. Each piece is one change that one person could make and check on its own: for example the code of one module, its tests, or a document. An hour means working time as the definitions file defines it.
+4. Write the pieces to exactly one file: `output.md` in the same folder as `input.md`, which is `<D>/estimate/<run-id>/output.md` for the claim folder `<D>`. Write it in this exact grammar:
+
+```text
+- p1 | code | 3.5 hours | src/pkg/module.py, src/pkg/helper.py | Add the parser and its error cases
+- p2 | tests | 1.5 hours | tests/test_module.py | Cover the parser cases
+- Total: 5 hours
+```
+
+Grammar rules:
+
+- One piece per line, in the form `- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>`. Every field is present. The id is a placeholder such as `p1`, `p2`, unique in the file and without spaces or `|`. The kind is one word without spaces or `|` (for example `code`, `tests`, `docs`, `config`). The text is one line and has no line break.
+- The hours are a positive decimal number written with ASCII digits and at most one dot (`0.5`, `3`, `12.25`), then a space and the word `hours`. Never a range, a fraction, a sign, a `~`, or `0`.
+- The paths field lists the predicted paths of that piece, comma separated. Leave it empty when the piece changes no file.
+- Exactly one line `- Total: <hours> hours`, after the pieces. Its number is the exact sum of the piece hours.
+- No other line starts with `- ` and contains `|`. Other lines of plain text, such as one line of assumptions, are allowed.
+
+## Rules
+
+- **Two input files.** Your sources about the issue are `input.md` and the definitions file, nothing else. Never open any other file for facts about the issue, and never look for the files of an earlier run.
+- **Writing only `output.md`.** You write one file, `output.md`, in the folder of `input.md`. You never edit or create any other file and you never edit source code.
+- **No shell, no network.** You have no shell tool. You make no GitHub, ClickUp or git call of any kind.
+- **Write your file.** `output.md` is a tool input, not a report (see "Your file is a tool input, not a report" above): write it with the Write tool and never return its content as text.
+- **No invented facts.** Base each piece on the text of `input.md`. Where it leaves something open, state your assumption in the text field of the piece that depends on it.
+- **Return value.** Return only the path of the file you wrote, on one line, and nothing else.
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/tiers.md b/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
index 4282f2f2f..62176e06e 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
@@ -13,6 +13,7 @@ Workers are the agent files `~/.claude/agents/issue-worker-t3.md`, `~/.claude/ag
 | T3 | `claude-gw-tier2b` | `issue-worker-t3` | the first lookup on every claim and create (B13); quick-depth issue body |
 | T2 | `claude-gw-tier2` | `issue-worker-t2` | accuracy check and summary on simple and medium claims; flag choice at quick depth when a flag is missing; validation of user-given flags at standard depth; standard-depth body. Next-step chains for simple work (B14) |
 | T1 | `claude-gw-tier1b` | `issue-worker-t1` | accuracy check and summary on complex claims; flag choice at standard and deep depth when a flag is missing; the independent flag variant for the deep adversarial check; deep body. Next-step chains for medium and complex work (B14) |
+| T2 | `claude-gw-tier2` | `issue-estimator` | the estimate job of claim Wave 4, step 4b. No fallback: a spawn failure is recorded as `estimate job: <failure cause>`, is never `E-TIER-UNAVAILABLE` and never stops the claim |
 
 Picker IDs are written without the `[1m]` context suffix (default D19). The worker name `issue-worker-t3` is a label, not the ccsession tier: since the 2026-11-12 owner decision (issue 488) it is pinned to ccsession Tier 2b (GPT-6.1 Terra first), the model order it had before Tier 3 was cut to GLM-5.3 and Qwen3.8 Max.
 
diff --git a/tests/skills/test_issue_estimate_agent.py b/tests/skills/test_issue_estimate_agent.py
new file mode 100644
index 000000000..c9b56cf1c
--- /dev/null
+++ b/tests/skills/test_issue_estimate_agent.py
@@ -0,0 +1,310 @@
+"""Static and fixture tests for the estimate agent (FR-19, FR-37, FR-38, FR-42).
+
+Enforcement type: STATIC (agent file text) plus EXECUTABLE for two checks: the
+grammar example in the agent file is run through the lookup script's parser, and
+the estimate filter is run on the fixtures of ``test_issue_estimate_filter.py``.
+
+The agent file is ``src/superclaude/agents/issue-estimator.md``. Its hook
+declaration in the frontmatter is added by a later task; nothing here depends on it.
+"""
+
+import importlib.util
+import re
+from pathlib import Path
+
+import pytest
+
+from tests.skills import test_issue_estimate_filter as filter_fixtures
+from tests.skills.test_model_alias_policy import ISSUE_WORKER_PINS
+
+ROOT = Path(__file__).resolve().parents[2]
+AGENT = ROOT / "src/superclaude/agents/issue-estimator.md"
+WORKER_T2 = ROOT / "src/superclaude/agents/issue-worker-t2.md"
+SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
+ESTIMATE_REF = SKILL / "refs/estimate.md"
+TIERS_REF = SKILL / "refs/tiers.md"
+
+_spec = importlib.util.spec_from_file_location(
+    "estimate_lookup", SKILL / "scripts/estimate_lookup.py"
+)
+lookup = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(lookup)
+
+# The strings and words that no estimate-side text may carry (FR-37).
+FORBIDDEN_STRINGS = ("First guesses", "sizes the issue", "complex claim")
+FORBIDDEN_WORDS = re.compile(r"\b(tiers?|routing)\b", re.IGNORECASE)
+# Words that the agent body must also avoid (the body says nothing about size
+# classes, tiers or routing, and uses no shell).
+BODY_FORBIDDEN_WORDS = re.compile(
+    r"\b(complexity|complex|tiers?|routing|bash)\b", re.IGNORECASE
+)
+# A file name inside the text: a word character, a dot and a known suffix.
+_FILE_TOKEN = re.compile(r"[\w./<>~-]*\w\.(?:md|json|yaml|yml|txt|sh|py)\b")
+
+
+def _split(path: Path) -> tuple[dict[str, str], str]:
+    text = path.read_text(encoding="utf-8")
+    assert text.startswith("---\n")
+    head, body = text[4:].split("\n---\n", 1)
+    fields = {}
+    for line in head.splitlines():
+        key, _, value = line.partition(":")
+        fields[key.strip()] = value.strip()
+    return fields, body
+
+
+FRONT, BODY = _split(AGENT)
+
+
+def _hits(text: str) -> list[str]:
+    found = [s for s in FORBIDDEN_STRINGS if s.lower() in text.lower()]
+    return found + [m.group(0) for m in FORBIDDEN_WORDS.finditer(text)]
+
+
+# --- frontmatter ----------------------------------------------------------------
+
+
+def test_frontmatter_names_the_agent_and_its_category():
+    assert FRONT["name"] == "issue-estimator"
+    assert FRONT["category"] == "analysis"
+    assert FRONT["description"]
+
+
+def test_tools_are_exactly_read_grep_glob_write():
+    tools = [t.strip() for t in FRONT["tools"].split(",")]
+    assert tools == ["Read", "Grep", "Glob", "Write"]
+
+
+def test_model_pin_equals_the_worker_t2_pin():
+    worker_front, _ = _split(WORKER_T2)
+    assert FRONT["model"] == worker_front["model"] == "claude-gw-tier2"
+    pins = ISSUE_WORKER_PINS
+    assert pins["src/superclaude/agents/issue-estimator.md"] == FRONT["model"]
+    assert (
+        pins["src/superclaude/agents/issue-estimator.md"]
+        == pins["src/superclaude/agents/issue-worker-t2.md"]
+    )
+
+
+def test_tier_map_has_a_row_for_the_agent_and_keeps_the_fallback_sentence():
+    text = TIERS_REF.read_text(encoding="utf-8")
+    rows = [line for line in text.splitlines() if "`issue-estimator`" in line]
+    assert len(rows) == 1
+    row = rows[0]
+    assert "`claude-gw-tier2`" in row
+    assert "claim Wave 4, step 4b" in row
+    assert "`estimate job: <failure cause>`" in row
+    assert "never `E-TIER-UNAVAILABLE`" in row
+    assert "never stops the claim" in row
+    assert text.count("There is no fallback for T3 or T2.") == 1
+
+
+# --- the body says nothing about size classes, tiers or routing -------------------
+
+
+@pytest.mark.parametrize("string", FORBIDDEN_STRINGS)
+def test_body_has_none_of_the_fr37_strings(string):
+    assert string.lower() not in BODY.lower()
+
+
+def test_body_has_none_of_the_forbidden_words():
+    assert [m.group(0) for m in BODY_FORBIDDEN_WORDS.finditer(BODY)] == []
+    assert "estimate-table" not in BODY
+
+
+def test_body_has_the_worker_structure():
+    headings = re.findall(r"^#{1,2} .+$", BODY, re.MULTILINE)
+    assert headings == [
+        "# Issue Estimator",
+        "## Your file is a tool input, not a report",
+        "## Job",
+        "## Rules",
+    ]
+    assert "`subagent_type: issue-estimator` and no `model` parameter" in BODY
+
+
+# --- what the agent reads and writes (FR-19, FR-38, FR-42) ------------------------
+
+
+def _file_names(text: str) -> set[str]:
+    """Base names of the files in ``text``, leaving out the installed skill path.
+
+    The fenced grammar example is left out: its paths are sample predictions.
+    """
+    text = re.sub(r"^```.*?^```", "", text, flags=re.DOTALL | re.MULTILINE)
+    names = {m.group(0) for m in _FILE_TOKEN.finditer(text)}
+    return {n.rsplit("/", 1)[-1] for n in names if not n.startswith("~/")}
+
+
+def test_agent_writes_only_output_md():
+    assert "Write" in FRONT["tools"]
+    assert _file_names(BODY) - {"input.md"} == {"output.md"}
+    assert BODY.count("<D>/estimate/<run-id>/output.md") == 1
+    assert not re.search(r"\b(Edit|NotebookEdit|MultiEdit)\b", BODY)
+    # Every sentence that gives a writing instruction names output.md only.
+    for line in BODY.splitlines():
+        if re.search(r"\bwrit(e|es|ing)\b", line, re.IGNORECASE):
+            others = _file_names(line) - {"output.md"}
+            assert others <= {"input.md"}, line
+
+
+def test_agent_has_exactly_two_input_files_and_no_table_path():
+    assert "two input files" in BODY
+    assert "`input.md`" in BODY
+    assert BODY.count("definitions file") >= 2
+    assert not re.search(r"\btables?\b", BODY, re.IGNORECASE)
+    assert ".json" not in BODY
+    assert "data/" not in BODY
+    assert _file_names(BODY) == {"input.md", "output.md"}
+
+
+def test_spawn_prompt_fields_are_the_five_of_fr38():
+    line = next(x for x in BODY.splitlines() if x.startswith("The spawn prompt names"))
+    for field in (
+        "the job",
+        "the repository",
+        "the issue number",
+        "the run identifier",
+        "two absolute paths",
+    ):
+        assert field in line
+    assert "carries nothing else" in line
+
+
+def test_agent_has_no_source_tree_path_and_no_write_verbs():
+    text = AGENT.read_text(encoding="utf-8")
+    assert "src/superclaude" not in text
+    assert filter_fixtures._WRITE_VERBS.findall(text) == []
+    assert "estimate-table" not in text
+
+
+# --- the grammar example passes the lookup script's validator ----------------------
+
+
+def _example() -> str:
+    blocks = re.findall(r"^```text\n(.*?)^```", BODY, re.DOTALL | re.MULTILINE)
+    assert len(blocks) == 1
+    return blocks[0]
+
+
+def test_grammar_example_passes_validate_breakdown(tmp_path):
+    example = tmp_path / "output.md"
+    example.write_text(_example(), encoding="utf-8")
+    result = lookup.validate_breakdown_file(str(example))
+    assert result["valid"] is True and result["cause"] is None
+    assert result["total"] == "5"
+    assert [p["id"] for p in result["pieces"]] == ["p1", "p2"]
+    assert result["pieces"][0]["paths"] == ["src/pkg/module.py", "src/pkg/helper.py"]
+    assert lookup.parse_breakdown(_example())["valid"] is True
+
+
+def test_empty_paths_field_is_valid_as_the_body_says():
+    assert "Leave it empty when the piece changes no file" in BODY
+    text = _example() + "- p3 | docs | 0.5 hours |  | Describe the parser\n"
+    text = text.replace("- Total: 5 hours", "- Total: 5.5 hours")
+    # the Total line must come after the pieces and be unique
+    lines = [x for x in text.splitlines() if not x.startswith("- Total:")]
+    result = lookup.parse_breakdown("\n".join([*lines, "- Total: 5.5 hours"]))
+    assert result["valid"] is True, result["cause"]
+    assert result["pieces"][2]["paths"] == []
+
+
+# --- FR-37: no routing reason on the estimate side ---------------------------------
+#
+# issue-worker-t1.md:21 and issue-worker-t2.md:21 still hold "sizes the issue" and
+# "complex claim" in phase 1 (the accuracy worker still reads the first guess), so
+# the two workers are not in this test yet. They join it at the switch commit,
+# which is the commit that sets `phase` to 2 in refs/estimate.md.
+
+
+def test_agent_body_and_definitions_file_have_no_fr37_text():
+    assert _hits(BODY) == []
+    assert _hits(ESTIMATE_REF.read_text(encoding="utf-8")) == []
+
+
+def _fixture_cases():
+    """The fixtures of the filter tests, by name: (issue, scout, registry)."""
+    f = filter_fixtures
+    other_guess = (
+        "- Complexity: simple: nothing is needed.\n"
+        "- Type: bug: a different guess GUESS-MARKER-0000."
+    )
+    effort_body = f.BODY_TEXT.replace(
+        "- Effort Estimate (hours): 12", "- Effort Estimate (hours): 40.5"
+    )
+    complexity_body = f.BODY_TEXT.replace(
+        "- Complexity: complex, because two subsystems change",
+        "- Complexity: simple, one folder and one test file",
+    )
+    earlier = "## Claimed by @someone\n\n- **Effort estimate:** 9 hours\n" + (
+        "<!-- sc:issue:claim -->"
+    )
+    old_accuracy = "Old check, Complexity: simple\n<!-- sc:issue:accuracy-check -->"
+    hours_review = f.REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
+        "\n- **Effort estimate:** 2 hours\n"
+    )
+    noisy = f._issue(
+        state="CLOSED",
+        labels=[{"name": "complexity:high"}, {"name": "size:XL"}],
+        assignees=[{"login": "Effort-8-hours"}],
+        author={"login": "complex-L"},
+        createdAt="2026-01-01T00:00:00Z",
+        number=721,
+    )
+    return {
+        "default": (f._issue(), f._scout(), True),
+        "no-registry": (f._issue(), f._scout(), False),
+        "other-guess": (f._issue(), f._scout(other_guess), True),
+        "empty-guess-block": (f._issue(), f._scout(""), True),
+        "effort-lines": (f._issue(effort_body), f._scout(), True),
+        "complexity-field": (
+            f._issue(complexity_body, complexity="simple", labels=[{"name": "size:S"}]),
+            f._scout(),
+            True,
+        ),
+        "earlier-marked-comments": (
+            f._issue(extra_comments=[earlier, old_accuracy]),
+            f._scout(),
+            True,
+        ),
+        "original-hours": (f._issue(review=hours_review), f._scout(), True),
+        "issue-fields": (noisy, f._scout(), True),
+        "masked-lines": (
+            f._issue(extra_comments=["\n".join(f.MASKED_LINES)]),
+            f._scout(),
+            True,
+        ),
+        "title-with-hours": (
+            f._issue(title="Cap claim runs at 8 hours"),
+            f._scout(),
+            True,
+        ),
+        "no-tables": (f._issue(), "# Scout report\n\nNothing known yet.\n", True),
+        "empty-issue": ({"body": None, "comments": None}, "# Scout report\n", True),
+    }
+
+
+def _issue_text_lines(issue: dict) -> set[str]:
+    """Every line the issue itself carries, as the filter may keep it."""
+    texts = [issue.get("title") or "", issue.get("body") or ""]
+    texts += [c["body"] for c in issue.get("comments") or []]
+    lines = {line.strip() for text in texts for line in text.splitlines()}
+    return lines | {f"# {issue.get('title')}"}
+
+
+@pytest.mark.parametrize("name", list(_fixture_cases()))
+def test_filter_output_has_no_fr37_text(name, tmp_path, capsys):
+    issue, scout, registry = _fixture_cases()[name]
+    box = filter_fixtures.Setup(tmp_path, capsys)
+    assert box.run(issue, scout, registry=registry)["status"] == "ok"
+    text = box.input_text()
+    # The three strings are absent from the whole file, whatever the fixture.
+    assert [s for s in FORBIDDEN_STRINGS if s.lower() in text.lower()] == []
+    # The words tier and routing are checked on what the filter itself writes: the
+    # headings, the placeholders and the pull request and commit facts. A line that
+    # the issue's own text carries is the issue's wording, which the filter keeps
+    # on purpose (the body of issue 721 has a kept line that says "routing cases"),
+    # so it is not a line of the estimate side.
+    own = _issue_text_lines(issue)
+    mine = [line for line in text.splitlines() if line.strip() not in own]
+    assert [m.group(0) for m in FORBIDDEN_WORDS.finditer("\n".join(mine))] == []
diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 94388f5d8..817656873 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -30,6 +30,7 @@ ISSUE_WORKER_PINS = {
     "src/superclaude/agents/issue-worker-t3.md": "claude-gw-tier2b",
     "src/superclaude/agents/issue-worker-t2.md": "claude-gw-tier2",
     "src/superclaude/agents/issue-worker-t1.md": "claude-gw-tier1b",
+    "src/superclaude/agents/issue-estimator.md": "claude-gw-tier2",
 }
 
 # Allow-list 2: paths that may contain the text "claude-gw-tier". The issue

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t13-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: (1) the implementer let the agent search the repository code with Grep, Glob and Read (only to check that a predicted path exists) beyond its two input files; the design's guard allowlist for Task 14 includes the code roots, and the task text says the agent's job is to predict changed paths; decide whether that conflicts with FR-38 or the task text. (2) The FR-37 word check on the filter output covers the lines the filter itself writes and not text copied verbatim from the issue (the real #721 comment line ending 'routing cases.'); the three FR-37 strings are checked on the whole output. (3) The spawn prompt does not carry the output path; the agent derives output.md from the directory of input.md.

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
