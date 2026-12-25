67d764899a540d70b745b6fe226173d73c6c7c27
Review one task for spec compliance.

Task brief: 
## Task 1: Write `schema.py` with the six row shapes, and its tests

Create `.dev/eval-workspaces/exp-finding-followups/test_schema.py` first, then `.dev/eval-workspaces/exp-finding-followups/schema.py`, and a `.dev/eval-workspaces/exp-finding-followups/.gitignore` holding the one line `local/`.

`schema.py` holds one constant tuple of field names per row type, exactly as in section 4 of `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md`:

- finding: `id, package, task, line, grade, text, path_raw, path, path_rule, lines, landing_commit, owner`
- issue: `number, title, state, body, url`
- answer: `finding_id, stage, answer, reason, fix_kind, commit, quote_path, quote, how, problem, consequence, same_as, issue_number, issue_quote, serious_list, serious_model, proof, final_answer, group_id`
- draft: `draft_id, stage, package, source_ids, title, problem, consequence, path, line, quote, owner, due, scan`
- rating: `item_id, stage, reader, kind, real, real_path, real_quote, worth_filing, serious, concern, trigger, serious_quote, repeats_issue, repeats_quote, secret_text, minutes, check_answer, check_quote, check_reason`
- usage: `call_id, stage, role, packet, requested_model, served_model, input_tokens, cache_read_tokens, cache_write_tokens, output_tokens, first_ts, last_ts, status`

It also holds one function `make_row(kind, /, **values)`. The row type `kind` is a position-only argument (the `/` in the signature), so a field that is itself called `kind`, as in the rating row, can be passed by name. The function returns a plain dictionary with every field of that row type in the fixed order (a field not given is the empty string) and raises `ValueError` naming the field when a key is not a field of that row type or the row type is unknown. Rows stay plain dictionaries; no class with behaviour.

Acceptance criteria:
- `make_row("finding", id="p/T1:2", grade="note")` returns a dictionary whose keys are the twelve finding fields in the listed order, with the empty string for the fields not given.
- `make_row("rating", kind="check", item_id="x")` returns a rating row whose `kind` field is `check`; the same call with `kind="rating"` gives `rating`.
- For each of the six row types, a test shows that `make_row` raises `ValueError` for a renamed field (for example `finding` with `landing` in place of `landing_commit`) and for an unknown row type.
- A test pins the six field tuples literally, so a later rename or reorder fails the test.
- `.dev/eval-workspaces/exp-finding-followups/.gitignore` exists with the line `local/`.
- `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass; the test file was created before `schema.py` (the first test run, saved as `./artifacts/t1-red.log`, fails on the missing module).

AC ids (in source order):
T1.AC1: `make_row("finding", id="p/T1:2", grade="note")` returns a dictionary whose keys are the twelve finding fields in the listed order, with the empty string for the fields not given.
T1.AC2: `make_row("rating", kind="check", item_id="x")` returns a rating row whose `kind` field is `check`; the same call with `kind="rating"` gives `rating`.
T1.AC3: For each of the six row types, a test shows that `make_row` raises `ValueError` for a renamed field (for example `finding` with `landing` in place of `landing_commit`) and for an unknown row type.
T1.AC4: A test pins the six field tuples literally, so a later rename or reorder fails the test.
T1.AC5: `.dev/eval-workspaces/exp-finding-followups/.gitignore` exists with the line `local/`.
T1.AC6: `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass; the test file was created before `schema.py` (the first test run, saved as `./artifacts/t1-red.log`, fails on the missing module).

Global constraints: 
## Constraints

- Build only what `.dev/issues/1674/sub-issues/01-notes-reader-and-draw.md` (GitHub issue 1863) lists. That file is not part of the change. Nothing of parts 2 to 8: no issue lookup, no answering packets, no drafts, no collector, no reader packets, no scorer, no freeze, no `run.py`.
- All new code is in `.dev/eval-workspaces/exp-finding-followups/`. No file under `src/`, `tests/`, `.claude/` or any installed command, skill, agent or hook changes.
- The change holds files in three places only: `.dev/eval-workspaces/exp-finding-followups/`, `.dev/brainstorms/20261225-140602-finding-followups-experiment/` and `.dev/tasks/`. `.dev/issues/` is not one of them. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`) are left alone: never staged, never deleted, never moved.
- Python standard library only. Git is called through `subprocess.run` with an argument list, never through a shell string. Every git call that prints paths passes `-c core.quotePath=false`. No network, no GitHub call, no model call.
- The pool commit is the constant `74166bceb2780e625b227a91e27f94e844af838e`. The notes files are read from the git tree of that commit (`git ls-tree`, `git show`), never from the working folder.
- Tests are written before the code they test and build a small made-up git repository in a pytest temporary directory; they never depend on this repository's history.
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and the lint command is `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `make test` and `make lint` do not cover this folder (`pyproject.toml` sets `testpaths = ["tests"]` and excludes `.dev/` from the linter unless the folder is named).
- The specification files `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` and `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md` are part of the same change as written; no task edits them. No other file of that folder is part of the change: they stay untracked and untouched. This narrows the staging command of source line 10 to what acceptance check 6 of the sub-issue (GitHub issue 1863) names. (M1)
- No generated file in the change exceeds 1,000 lines or 200,000 bytes. Code, tests, prompts and plan of the whole experiment (all 8 parts) together stay under 2,000 changed lines (merged requirements NFR-1); Task 4 records this part's share.
- `.dev/tasks/` is always staged. No task of this plan commits or pushes. The commit, and `uv run superclaude evidence check --range origin/integration...HEAD` before the push, belong to the submit step that follows this plan; that step stages the same paths again and repeats the scope check of Task 4 before it commits.

Start sha: 67d764899a540d70b745b6fe226173d73c6c7c27
Diff against the start snapshot: 
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/test_schema.py ===
   1	"""Tests for the six row shapes of the finding follow-ups experiment."""
   2	
   3	import pytest
   4	import schema
   5	
   6	EXPECTED = {
   7	    "finding": (
   8	        "id", "package", "task", "line", "grade", "text", "path_raw", "path",
   9	        "path_rule", "lines", "landing_commit", "owner",
  10	    ),
  11	    "issue": ("number", "title", "state", "body", "url"),
  12	    "answer": (
  13	        "finding_id", "stage", "answer", "reason", "fix_kind", "commit",
  14	        "quote_path", "quote", "how", "problem", "consequence", "same_as",
  15	        "issue_number", "issue_quote", "serious_list", "serious_model", "proof",
  16	        "final_answer", "group_id",
  17	    ),
  18	    "draft": (
  19	        "draft_id", "stage", "package", "source_ids", "title", "problem",
  20	        "consequence", "path", "line", "quote", "owner", "due", "scan",
  21	    ),
  22	    "rating": (
  23	        "item_id", "stage", "reader", "kind", "real", "real_path", "real_quote",
  24	        "worth_filing", "serious", "concern", "trigger", "serious_quote",
  25	        "repeats_issue", "repeats_quote", "secret_text", "minutes",
  26	        "check_answer", "check_quote", "check_reason",
  27	    ),
  28	    "usage": (
  29	        "call_id", "stage", "role", "packet", "requested_model", "served_model",
  30	        "input_tokens", "cache_read_tokens", "cache_write_tokens",
  31	        "output_tokens", "first_ts", "last_ts", "status",
  32	    ),
  33	}
  34	
  35	# One renamed field per row type: the right-hand name is not a field.
  36	RENAMED = {
  37	    "finding": "landing",
  38	    "issue": "html_url",
  39	    "answer": "final",
  40	    "draft": "id",
  41	    "rating": "item",
  42	    "usage": "model",
  43	}
  44	
  45	
  46	def test_field_tuples_are_pinned():
  47	    assert schema.FIELDS == EXPECTED
  48	    assert schema.FINDING_FIELDS == EXPECTED["finding"]
  49	    assert schema.ISSUE_FIELDS == EXPECTED["issue"]
  50	    assert schema.ANSWER_FIELDS == EXPECTED["answer"]
  51	    assert schema.DRAFT_FIELDS == EXPECTED["draft"]
  52	    assert schema.RATING_FIELDS == EXPECTED["rating"]
  53	    assert schema.USAGE_FIELDS == EXPECTED["usage"]
  54	
  55	
  56	def test_finding_row_has_all_fields_in_order():
  57	    row = schema.make_row("finding", id="p/T1:2", grade="note")
  58	    assert type(row) is dict
  59	    assert tuple(row) == EXPECTED["finding"]
  60	    assert len(row) == 12
  61	    assert row["id"] == "p/T1:2"
  62	    assert row["grade"] == "note"
  63	    assert all(row[k] == "" for k in EXPECTED["finding"] if k not in ("id", "grade"))
  64	
  65	
  66	def test_rating_row_takes_a_field_called_kind():
  67	    row = schema.make_row("rating", kind="check", item_id="x")
  68	    assert tuple(row) == EXPECTED["rating"]
  69	    assert row["kind"] == "check"
  70	    assert row["item_id"] == "x"
  71	    assert schema.make_row("rating", kind="rating", item_id="x")["kind"] == "rating"
  72	
  73	
  74	@pytest.mark.parametrize("kind", sorted(EXPECTED))
  75	def test_every_row_type_builds_an_empty_row(kind):
  76	    assert schema.make_row(kind) == dict.fromkeys(EXPECTED[kind], "")
  77	
  78	
  79	@pytest.mark.parametrize("kind", sorted(EXPECTED))
  80	def test_renamed_field_is_refused(kind):
  81	    wrong = RENAMED[kind]
  82	    assert wrong not in EXPECTED[kind]
  83	    with pytest.raises(ValueError, match=wrong):
  84	        schema.make_row(kind, **{wrong: "x"})
  85	
  86	
  87	def test_unknown_row_type_is_refused():
  88	    with pytest.raises(ValueError, match="findings"):
  89	        schema.make_row("findings", id="x")
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/schema.py ===
   1	"""Row shapes of the finding follow-ups experiment (issue 1674, design spec section 4).
   2	
   3	Rows are plain dictionaries; make_row is the only way the parts build one.
   4	"""
   5	
   6	FINDING_FIELDS = (
   7	    "id", "package", "task", "line", "grade", "text", "path_raw", "path",
   8	    "path_rule", "lines", "landing_commit", "owner",
   9	)
  10	ISSUE_FIELDS = ("number", "title", "state", "body", "url")
  11	ANSWER_FIELDS = (
  12	    "finding_id", "stage", "answer", "reason", "fix_kind", "commit",
  13	    "quote_path", "quote", "how", "problem", "consequence", "same_as",
  14	    "issue_number", "issue_quote", "serious_list", "serious_model", "proof",
  15	    "final_answer", "group_id",
  16	)
  17	DRAFT_FIELDS = (
  18	    "draft_id", "stage", "package", "source_ids", "title", "problem",
  19	    "consequence", "path", "line", "quote", "owner", "due", "scan",
  20	)
  21	RATING_FIELDS = (
  22	    "item_id", "stage", "reader", "kind", "real", "real_path", "real_quote",
  23	    "worth_filing", "serious", "concern", "trigger", "serious_quote",
  24	    "repeats_issue", "repeats_quote", "secret_text", "minutes",
  25	    "check_answer", "check_quote", "check_reason",
  26	)
  27	USAGE_FIELDS = (
  28	    "call_id", "stage", "role", "packet", "requested_model", "served_model",
  29	    "input_tokens", "cache_read_tokens", "cache_write_tokens",
  30	    "output_tokens", "first_ts", "last_ts", "status",
  31	)
  32	
  33	FIELDS = {
  34	    "finding": FINDING_FIELDS,
  35	    "issue": ISSUE_FIELDS,
  36	    "answer": ANSWER_FIELDS,
  37	    "draft": DRAFT_FIELDS,
  38	    "rating": RATING_FIELDS,
  39	    "usage": USAGE_FIELDS,
  40	}
  41	
  42	
  43	def make_row(kind, /, **values):
  44	    """Return a row of type `kind` with every field in the fixed order.
  45	
  46	    `kind` is position-only so that a field called `kind` (rating rows) can be
  47	    passed by name. A field not given is the empty string.
  48	    """
  49	    if kind not in FIELDS:
  50	        raise ValueError(f"unknown row type: {kind}")
  51	    fields = FIELDS[kind]
  52	    for key in values:
  53	        if key not in fields:
  54	            raise ValueError(f"{key} is not a field of a {kind} row")
  55	    return {field: values.get(field, "") for field in fields}
=== new file (not in the base tree): .dev/eval-workspaces/exp-finding-followups/.gitignore ===
   1	local/
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-red.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q   (before schema.py exists)
   2	
   3	==================================== ERRORS ====================================
   4	__ ERROR collecting .dev/eval-workspaces/exp-finding-followups/test_schema.py __
   5	ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/test_schema.py'.
   6	Hint: make sure your test modules/packages have valid Python names.
   7	Traceback:
   8	/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
   9	    return _bootstrap._gcd_import(name[level:], package, level)
  10	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  11	.dev/eval-workspaces/exp-finding-followups/test_schema.py:4: in <module>
  12	    import schema
  13	E   ModuleNotFoundError: No module named 'schema'
  14	=========================== short test summary info ============================
  15	ERROR .dev/eval-workspaces/exp-finding-followups/test_schema.py
  16	!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
  17	1 error in 0.13s
  18	rc=2
=== new file (not in the base tree): .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-160535/artifacts/t1-green.log ===
   1	$ uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
   2	................                                                         [100%]
   3	16 passed in 0.04s
   4	rc=0
   5	$ uv run ruff check .dev/eval-workspaces/exp-finding-followups/
   6	All checks passed!
   7	rc=0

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
