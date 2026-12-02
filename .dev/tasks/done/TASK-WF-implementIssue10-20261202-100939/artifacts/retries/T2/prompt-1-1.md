0e55677cc45ec6e7add1ff3f74328a2a22138e0e
Review one task for spec compliance.

Task brief: ## Task 2: Create the resolution legs of tests/review/test_review_cross_caller.py

Depends on: Task 1

Create `tests/review/test_review_cross_caller.py` with `from __future__ import annotations`, `CliRunner` and `from superclaude.cli.main import main`, following the helper style of `tests/review/test_review_cli.py` (`CliRunner().invoke(main, list(args))`). Make the result independent of the machine: use `monkeypatch` to unset `SUPERCLAUDE_REVIEW_ENV`, `T3Model01`, `SUPERCLAUDE_REVIEW_PANEL` and `SUPERCLAUDE_REVIEW_TIERS`, set `HOME` to a temporary folder and run from a temporary working folder with no `.superclaude/review-panel.json` (the pattern at `tests/review/test_review_default_template.py:16-21` covers part of this; extend it for the other variables). Leg A (spec-panel resolution): read the `superclaude review panel resolve ...` command out of `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" with a regular expression, so the test breaks if the prompt changes its command, fill `--run-id` with a fixed string and `--kind` with `first` (the prompt's `<first or re-review>` is a choice, and `panel_cmd.py` accepts only those two values), then run exactly those arguments through `main`. Leg B (reflect panel engine resolution): read the `superclaude review panel resolve ...` command out of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a (shadow step 1 today, the `panel` engine's step once RP-10 merges), fill `--run-id` with the same fixed string, and omit `--hard-exclude-class` as the skill itself directs when the executor class is unknown (`executor_class_source: unknown`), so every placeholder has a value and the reviewer list does not depend on an executor class. Owner decision d5: both callers must resolve `wonsol`. Leg A asserts that spec-panel's resolution reports the template `wonsol`. Leg B, once the reflect `panel` engine exists (issue 1007), asserts that the resolution its command produces reports the template `wonsol` too, and then compares the two JSON results: `template_sha256` is equal, `tiers_sha256` is equal, the schema is `review-panel-resolution/1` and, only when the two commands carry the same flags, the reviewer list is equal. Read the template name and hash from the resolution output (check the printed field names in `src/superclaude/cli/review/panel.py` before writing the assertions). A reflect `panel` command that resolves anything other than `wonsol` after issue 1007 has merged is a failing assertion that names both template names; it is not a skip, because the answer is settled. Until issue 1007 merges, the reflect side has no `panel` engine step: the only resolve step in reflect is the shadow step, which names `reflect-pre`, and that difference is an RP-10 matter and not this test's, so the test never reads it as a result. Do not call `superclaude.cli.review.panel.resolve` directly from the test for either leg, and do not run one command twice under two labels. If RP-10 has not merged, mark leg B with `pytest.mark.skip(reason="waits for issue 1007 (RP-10 panel engine)")` so the report shows a skip, never a pass.

Acceptance criteria:
- `uv run pytest tests/review/test_review_cross_caller.py -q -rs` runs leg A and passes; leg A asserts `wonsol` for spec-panel; leg B passes only when issue 1007 is merged and the reflect `panel` resolution is also `wonsol` with equal hashes, is skipped with a reason naming issue 1007 while it has not merged, and fails with both template names if it has merged and resolves something else.
- Each leg takes its command from the caller's own instruction file, so editing either file's resolve command changes the test result; the test fails with a clear message when the command line cannot be found.
- Setting `SUPERCLAUDE_REVIEW_ENV` or placing a `.superclaude/review-panel.json` in the real home folder does not change the leg results (the test controls both).
- No file under `src/superclaude/` is modified (`git diff origin/integration --stat -- src/` prints nothing).

AC ids (cite as T2.ACk):
T2.AC1: `uv run pytest tests/review/test_review_cross_caller.py -q -rs` runs leg A and passes; leg A asserts `wonsol` for spec-panel; leg B passes only when issue 1007 is merged and the reflect `panel` resolution is also `wonsol` with equal hashes, is skipped with a reason naming issue 1007 while it has not merged, and fails with both template names if it has merged and resolves something else.
T2.AC2: Each leg takes its command from the caller's own instruction file, so editing either file's resolve command changes the test result; the test fails with a clear message when the command line cannot be found.
T2.AC3: Setting `SUPERCLAUDE_REVIEW_ENV` or placing a `.superclaude/review-panel.json` in the real home folder does not change the leg results (the test controls both).
T2.AC4: No file under `src/superclaude/` is modified (`git diff origin/integration --stat -- src/` prints nothing).
Global constraints: ## Constraints
- Only two repo paths may change: `tests/review/test_review_cross_caller.py` (new) and `docs/reference/review-panel-callers.md` (existing, from pull request 1058). The task package under `.dev/tasks/` and its `./artifacts/` folder are not counted: they are always staged. Nothing under `src/superclaude/` changes. A failure that needs a production change goes back to RP-5 (issue 1002), RP-6 (issue 1003) or RP-10 (issue 1007) and is reported, not fixed here.
- Do not fake the missing pieces and do not build them. At plan time RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073) are open plan-only pull requests; reflect on `origin/integration` rejects `--t2-engine panel` and defaults to `legacy`. A mocked, skipped or text-only check is never reported as completed cross-caller evidence.
- Owner answer D2-b (https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557): workflow keeps calling reflect with defaults. Add no explicit panel flag leg and no Wave 4R change. Issue 520 acceptance item 4 stays "not covered until reflect's default changes".
- Mocks may stand in for model output only. They never replace template resolution or finding parsing, the two boundaries under test.
- Keep reflect's stable contract 1.9.0 and its verdict expectations untouched (`tests/cli/reflect/test_verdict_mapping.py` keeps at least 38 `def test_` lines).
- Every `gh` command in this plan passes `--repo IronbellyOrg/IronClaude` (project rule: a fork's `gh` can default to the upstream parent). Never stage anything under `.claude/`. Post nothing on any issue; delete no worktree or branch.
- `./artifacts/` always means the artifacts folder inside this task package, never the project-root `artifacts/` folder.
- Owner decision d5 "wonsol" (given in chat to the coordinator, 2026-12-02): the cross-caller test asserts that spec-panel and the reflect panel engine both resolve `wonsol`; the reflect shadow's `reflect-pre` difference is an RP-10 matter, not the test's. There is no open template question for this issue.
- Owner approval (via the coordinator, 2026-12-02): live model runs that are part of this plan are always approved, with no extra go needed. This plan contains none. `/sc:implement` waits for the coordinator's send.
Start sha: 0e55677cc45ec6e7add1ff3f74328a2a22138e0e
Diff against the start snapshot: NEW FILE tests/review/test_review_cross_caller.py (full contents, line-numbered):
1: """Cross-caller check (issue 1009, RP-12): spec-panel and the reflect panel engine share one review kernel.
2: 
3: Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. The reflect shadow's
4: ``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
5: that caller's own instruction file, so editing either file changes the result, then run through the real CLI.
6: 
7: Legs that need code that is not built yet are skipped with the issue that builds it:
8: issue 1007 (RP-10, the reflect ``panel`` engine) and issue 1002 (RP-5, the shared finding model and grading).
9: """
10: 
11: from __future__ import annotations
12: 
13: import json
14: import re
15: from pathlib import Path
16: 
17: import pytest
18: from click.testing import CliRunner
19: 
20: from superclaude.cli.main import main
21: 
22: ROOT = Path(__file__).resolve().parents[2]
23: SPEC_PANEL_PROMPT = (
24:     ROOT / "src/superclaude/rules/prompts/document_review_loop_prompts.md"
25: )
26: REFLECT_SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
27: WORKFLOW_SKILL = ROOT / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"
28: 
29: RUN_ID = "cross-caller-1009"
30: EXPECTED_TEMPLATE = "wonsol"  # owner decision d5
31: _RESOLVE = re.compile(r"`superclaude review panel resolve ([^`]+)`")
32: 
33: 
34: def run(*args):
35:     return CliRunner().invoke(main, list(args))
36: 
37: 
38: @pytest.fixture(autouse=True)
39: def _isolated(tmp_path, monkeypatch):
40:     """Nothing on this machine can change what a resolve command returns."""
41:     for name in (
42:         "SUPERCLAUDE_REVIEW_ENV",
43:         "T3Model01",
44:         "SUPERCLAUDE_REVIEW_PANEL",
45:         "SUPERCLAUDE_REVIEW_TIERS",
46:     ):
47:         monkeypatch.delenv(name, raising=False)
48:     monkeypatch.setenv("HOME", str(tmp_path / "home"))
49:     monkeypatch.chdir(tmp_path)
50: 
51: 
52: def _resolve_args(text: str, where: str) -> list[str]:
53:     """The arguments of the first ``superclaude review panel resolve`` command in ``text``, with fixed values."""
54:     found = _RESOLVE.search(text)
55:     assert found, f"no `superclaude review panel resolve ...` command found in {where}"
56:     raw = found.group(1)
57:     raw = re.sub(
58:         r"--hard-exclude-class <[^>]+>", "", raw
59:     )  # the skill omits it when the executor class is unknown
60:     raw = raw.replace("<first or re-review>", "first").replace("<loop id>", RUN_ID)
61:     raw = raw.replace("<reflect run id>", RUN_ID)
62:     assert "<" not in raw, (
63:         f"an unfilled placeholder is left in the command from {where}: {raw}"
64:     )
65:     return raw.split()
66: 
67: 
68: def _resolve(args: list[str]) -> dict:
69:     res = run("review", "panel", "resolve", *args)
70:     assert res.exit_code == 0, res.output
71:     return json.loads(res.output)
72: 
73: 
74: def _flags(args: list[str]) -> list[str]:
75:     """The option names of a command, without values (the run id differs between callers)."""
76:     return sorted(a for a in args if a.startswith("--"))
77: 
78: 
79: def _spec_panel() -> tuple[list[str], dict]:
80:     args = _resolve_args(
81:         SPEC_PANEL_PROMPT.read_text(),
82:         "the spec-panel loop prompt, section 'Review panel'",
83:     )
84:     return args, _resolve(args)
85: 
86: 
87: def _reflect_panel_engine() -> tuple[list[str], dict]:
88:     text = REFLECT_SKILL.read_text()
89:     marker = "**Panel-mode steps"
90:     if marker not in text:
91:         pytest.skip(
92:             "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
93:             "'Panel-mode steps' block yet, only the shadow step"
94:         )
95:     block = text[text.index(marker) :]
96:     args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
97:     return args, _resolve(args)
98: 
99: 
100: def test_leg_a_spec_panel_resolves_the_owner_decided_template():
101:     args, out = _spec_panel()
102:     assert out["schema"] == "review-panel-resolution/1"
103:     assert out["template_id"] == EXPECTED_TEMPLATE, (
104:         f"spec-panel resolves {out['template_id']}, owner decision d5 says {EXPECTED_TEMPLATE}"
105:     )
106:     assert (
107:         "--template" not in args
108:     )  # it gets the packaged default through review-default.json
109: 
110: 
111: def test_leg_b_reflect_panel_engine_resolves_the_same_template():
112:     spec_args, spec = _spec_panel()
113:     reflect_args, reflect = _reflect_panel_engine()
114:     assert reflect["template_id"] == EXPECTED_TEMPLATE, (
115:         f"the reflect panel engine resolves {reflect['template_id']} but spec-panel resolves "
116:         f"{spec['template_id']}; owner decision d5 says both resolve {EXPECTED_TEMPLATE}"
117:     )
118:     assert reflect["template_sha256"] == spec["template_sha256"]
119:     assert reflect["tiers_sha256"] == spec["tiers_sha256"]
120:     assert reflect["schema"] == spec["schema"] == "review-panel-resolution/1"
121:     if _flags(reflect_args) == _flags(
122:         spec_args
123:     ):  # same flags: the reviewer lists must match
124:         assert reflect["reviewers"] == spec["reviewers"]
125: 
126: 
127: def test_a_missing_resolve_command_fails_with_a_clear_message():
128:     with pytest.raises(AssertionError, match="no `superclaude review panel resolve"):
129:         _resolve_args("text with no command in it", "a test text")
130: 
131: 
132: def test_the_reflect_resolve_command_can_be_read_and_run():
133:     """Mechanism check for leg B: the reflect skill's own resolve command is extracted, filled and runs.
134: 
135:     It reads the shadow step only to prove the extraction works; it does not read that step's template
136:     as a result (owner decision d5: that difference is an RP-10 matter).
137:     """
138:     block = REFLECT_SKILL.read_text().split("**Shadow-mode steps", 1)[1]
139:     out = _resolve(_resolve_args(block, "the reflect skill, 'Shadow-mode steps' block"))
140:     assert out["schema"] == "review-panel-resolution/1"
141:     assert out["template_id"] and out["template_sha256"]

NEW FILE .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-100939/artifacts/t2-test.log (full contents, line-numbered):
1: $ uv run pytest tests/review/test_review_cross_caller.py -q -rs
2: ============================= test session starts ==============================
3: platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
4: SuperClaude: 6.1.0
5: rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1009
6: configfile: pyproject.toml
7: plugins: anyio-4.16.0, superclaude-6.1.0
8: collected 4 items
9: 
10: tests/review/test_review_cross_caller.py .s..                            [100%]
11: 
12: =========================== short test summary info ============================
13: SKIPPED [1] tests/review/test_review_cross_caller.py:91: waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no 'Panel-mode steps' block yet, only the shadow step
14: ========================= 3 passed, 1 skipped in 0.98s =========================
15: rc=0
16: $ git diff origin/integration --stat -- src/
17: (empty output: no file under src/ changed)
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
