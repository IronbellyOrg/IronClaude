bf9f04ca8a01769426ea37a89a466f5b6db4cebc
Review one task for spec compliance.

Task brief: the task below from .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/TASK-WF-issueSummary-20261224-202441.md. Its acceptance criteria are the bullets, ids T3.AC1 onward in order.
## Task 3: Compare the old and new scanner over the saved issues

Depends on: Task 2

Write `./artifacts/compare.py`. It loads the old scanner from commit `f8f076baa31e8f43895010d2448eefe0220ad5f2` (`git show` of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` into a new temporary directory) and the new scanner from the working tree. It runs both over `.dev/issues/1741/candidates.json` in three views, because the trial of issue 1728 scans all of them: each issue's title and body together, each line of that text on its own, and `index_line(record)` of `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`. It writes `./artifacts/t3-compare.log` itself, holding counts only, and prints issue numbers to the screen only.

Read every newly flagged place locally, including new flags of the added check inside a text the old scanner already held. A false alarm is a fault: tighten the added check for it, add a quiet test with a made-up text of the same shape, and run the comparison again. If the saved list is missing, stop and report that the comparison could not run.

Covers: REQ-1741004

Acceptance criteria:
- `./artifacts/t3-compare.log` holds, for each of the three views: the number of texts; held by the old scanner; held by the new scanner; newly held; no longer held (which is zero); texts the added check flags; and totals of verdicts (real secret-like value, false alarm) for anything newly held or newly flagged.
- The log holds no issue number, issue text or value. No false alarm remains. A real live secret, if found, goes to the coordinator, not into any file of the package.
- `uv run --no-project python <package>/artifacts/compare.py` run from the repository root reproduces the figures.

Global constraints:

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- The scope is the source summary plus the coordinator's comment quoted in `./source.md`, section "Scope added by the coordinator after this summary".
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- A quiet test uses a text the existing pattern does not already flag.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

Start sha: bf9f04ca8a01769426ea37a89a466f5b6db4cebc
Diff against the start snapshot:

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/compare.py:
     1	"""Old and new comment scanner over the saved issues of issue 1741.
     2	
     3	Run from the repository root:
     4	
     5	    uv run --no-project python <package>/artifacts/compare.py
     6	
     7	Writes counts only to t3-compare.log beside this file. Issue numbers go to the screen
     8	only; issue text and values are never printed or written.
     9	"""
    10	
    11	import importlib.util
    12	import json
    13	import subprocess
    14	import sys
    15	import tempfile
    16	from pathlib import Path
    17	
    18	BASE = "f8f076baa31e8f43895010d2448eefe0220ad5f2"
    19	SCRIPTS = Path("src/superclaude/skills/sc-issue-protocol/scripts")
    20	SAVED = Path(".dev/issues/1741/candidates.json")
    21	
    22	
    23	def load(name: str, path: Path):
    24	    spec = importlib.util.spec_from_file_location(name, path)
    25	    module = importlib.util.module_from_spec(spec)
    26	    sys.modules[name] = module
    27	    spec.loader.exec_module(module)
    28	    return module
    29	
    30	
    31	def main() -> int:
    32	    if not SAVED.is_file():
    33	        print(f"the saved list {SAVED} is missing: the comparison could not run")
    34	        return 1
    35	    sys.dont_write_bytecode = True
    36	    sys.path.insert(0, str(SCRIPTS.resolve()))
    37	    new = load("comment_scan", SCRIPTS / "comment_scan.py")
    38	    index_line = load("fetch_candidates", SCRIPTS / "fetch_candidates.py").index_line
    39	    with tempfile.TemporaryDirectory() as tmp:
    40	        source = subprocess.run(
    41	            ["git", "show", f"{BASE}:{SCRIPTS / 'comment_scan.py'}"],
    42	            check=True,
    43	            capture_output=True,
    44	        ).stdout
    45	        (Path(tmp) / "comment_scan.py").write_bytes(source)
    46	        old = load("comment_scan_old", Path(tmp) / "comment_scan.py")
    47	
    48	    records = json.loads(SAVED.read_text(encoding="utf-8"))
    49	    whole = [(r["number"], r["title"] + "\n" + (r["body"] or "")) for r in records]
    50	    views = {
    51	        "issues (title and body)": whole,
    52	        "single lines": [(n, line) for n, text in whole for line in text.splitlines()],
    53	        "index lines": [(r["number"], index_line(r)) for r in records],
    54	    }
    55	    out = [f"old scanner: commit {BASE}; new scanner: working tree; counts only"]
    56	    for view, texts in views.items():
    57	        held_old = [bool(old.kinds_found(text)) for _, text in texts]
    58	        held_new = [bool(new.kinds_found(text)) for _, text in texts]
    59	        added = [new._added_assignment(text) for _, text in texts]
    60	        newly = [n for (n, _), a, b in zip(texts, held_old, held_new) if b and not a]
    61	        lost = sum(a and not b for a, b in zip(held_old, held_new))
    62	        # Flagged by the added check where the old assignment pattern saw nothing.
    63	        fresh = [
    64	            n
    65	            for (n, text), hit in zip(texts, added)
    66	            if hit and "assignment" not in old.kinds_found(text)
    67	        ]
    68	        # A verdict is a person's reading: none is needed when nothing is new.
    69	        verdicts = (
    70	            f"unjudged={len(newly) + len(fresh)}"
    71	            if newly or fresh
    72	            else "verdicts_real=0 verdicts_false_alarm=0"
    73	        )
    74	        out += [
    75	            f"{view}: texts={len(texts)} held_old={sum(held_old)} "
    76	            f"held_new={sum(held_new)} newly_held={len(newly)} no_longer_held={lost} "
    77	            f"added_check_flags={sum(added)} "
    78	            f"added_check_flags_without_old_assignment={len(fresh)} {verdicts}"
    79	        ]
    80	        if newly or fresh:
    81	            print(f"{view}: read issues {sorted(set(newly + fresh))}")
    82	    log = Path(__file__).with_name("t3-compare.log")
    83	    log.write_text("\n".join(out) + "\n", encoding="utf-8")
    84	    print("\n".join(out))
    85	    return 0
    86	
    87	
    88	if __name__ == "__main__":
    89	    sys.exit(main())

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t3-compare.log:
     1	old scanner: commit f8f076baa31e8f43895010d2448eefe0220ad5f2; new scanner: working tree; counts only
     2	issues (title and body): texts=687 held_old=10 held_new=10 newly_held=0 no_longer_held=0 added_check_flags=8 added_check_flags_without_old_assignment=0 verdicts_real=0 verdicts_false_alarm=0
     3	single lines: texts=51239 held_old=15 held_new=15 newly_held=0 no_longer_held=0 added_check_flags=10 added_check_flags_without_old_assignment=0 verdicts_real=0 verdicts_false_alarm=0
     4	index lines: texts=687 held_old=0 held_new=0 newly_held=0 no_longer_held=0 added_check_flags=0 added_check_flags_without_old_assignment=0 verdicts_real=0 verdicts_false_alarm=0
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
