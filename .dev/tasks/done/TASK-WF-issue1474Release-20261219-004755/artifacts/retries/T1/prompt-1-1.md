dee43f77bb0e53abf4962d75e8d8676effbd4c7d
Review one task for spec compliance.

Task brief: ## Task 1: Create scripts/release_prep_write.py with the `edit` call

Create `scripts/release_prep_write.py` (Python 3.10, standard library only, run as `uv run --no-project python scripts/release_prep_write.py <call> X.Y.Z ...`). It starts with `import release_prep as rp`; `scripts/` is on `sys.path` when the file runs as a script, and the tests load `release_prep` under that name in `tests/release_prep/conftest.py`. This task adds the call `edit X.Y.Z`, which does the three fixed edits, in the order of the release page:

- Version: in `pyproject.toml` replace the value of the line `version = "..."`, and in `src/superclaude/__init__.py` the value of the line `__version__ = "..."`; write a file only when its text changed.
- Changelog cut: when `rp._section(text, version)` is `None` and `rp._section(text, "Unreleased")` holds text, move those lines (entries and `###` headings, unchanged line for line) into a new `## [X.Y.Z] - <today as YYYY-MM-DD>` section directly below `## [Unreleased]`, with the line `Read the [X.Y.Z release notes](docs/releases/vX.Y.Z.md).` under the new heading, and leave `## [Unreleased]` empty above it. Older sections are not touched. When the `## [X.Y.Z]` section already exists, leave `CHANGELOG.md` as it is. A missing `[Unreleased]` heading, or one with no text and no `## [X.Y.Z]` section, prints a plain reason on stderr and returns 1.
- Retire data: the tags are the names in the current `SOURCE_TAGS` tuple of `src/superclaude/cli/install_retired_data.py` (read with `re.findall` on the quoted names) plus the newest release tag from `rp._tags()` as `vN.N.N`, sorted by number; run `[sys.executable, "scripts/gen_retired_install_data.py", "--tag", <tag>, ...]` with the path relative to the working directory (the same form `release_prep.py` uses), which writes the file. The generator is deterministic, so a rerun writes the same bytes. A generator exit other than 0 returns 1 with its message.

`edit` prints one plain line saying it is done and returns 0. It does not write the release notes and does not touch git.

Acceptance criteria:
- T1.AC1: `scripts/release_prep_write.py` exists, imports `release_prep` for `_section`, `_tags` and the shared constants, copies none of their logic, and `git diff` shows `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` unchanged.
- T1.AC2: After `edit 6.2.0` on a repository whose `[Unreleased]` holds entries: both version files hold `6.2.0`, `[Unreleased]` is empty, one `## [6.2.0] - <date>` heading sits directly below it with the notes link, every former entry line (repeated lines counted) stands under it, older sections are unchanged, and `SOURCE_TAGS` names the newest release tag. Task 3 proves this through the real `release_prep.py check`.
- T1.AC3: A second `edit 6.2.0` leaves every file byte for byte as it was.
- T1.AC4: Start state: none, reads no runtime id at start: scripts/release_prep.py:1194
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: dee43f77bb0e53abf4962d75e8d8676effbd4c7d
Diff against the start snapshot: 
=== new file scripts/release_prep_write.py (full contents, line numbered) ===
1: #!/usr/bin/env python3
2: """Writer for /sc:release-prep: the fixed edits of a release prep and its two commits.
3: 
4: Calls, each safe to rerun (what is already done stays as it is):
5:   edit X.Y.Z    set the version in two files, cut the changelog, regenerate the retire data
6: 
7: scripts/release_prep.py stays read-only and owns every rule and every check; this script
8: imports it by name and only writes. The release notes are written by the session, not here.
9: Python 3.10, standard library only.
10: """
11: 
12: from __future__ import annotations
13: 
14: import argparse
15: import datetime
16: import re
17: import subprocess
18: import sys
19: from pathlib import Path
20: 
21: import release_prep as rp
22: 
23: PYPROJECT, INIT, CHANGELOG, RETIRE_DATA = rp.PREP_PATHS
24: 
25: 
26: def _fail(text: str) -> int:
27:     print(f"release_prep_write: {text}", file=sys.stderr)
28:     return 1
29: 
30: 
31: def _write(path: str, text: str) -> None:
32:     """Write only when the text changed, so a rerun touches nothing."""
33:     if Path(path).read_text(encoding="utf-8") != text:
34:         Path(path).write_text(text, encoding="utf-8")
35: 
36: 
37: def _set_version(path: str, key: str, version: str) -> bool:
38:     text = Path(path).read_text(encoding="utf-8")
39:     new, found = re.subn(
40:         rf'^({key}\s*=\s*")[^"]+', rf"\g<1>{version}", text, count=1, flags=re.M
41:     )
42:     if found:
43:         _write(path, new)
44:     return bool(found)
45: 
46: 
47: def _cut_changelog(version: str) -> str | None:
48:     """Move [Unreleased] into a new dated section; a text for a refusal, or None when done."""
49:     text = Path(CHANGELOG).read_text(encoding="utf-8")
50:     if rp._section(text, version) is not None:
51:         return None  # already cut: leave it as it is
52:     held = rp._section(text, "Unreleased")
53:     if held is None or not any(line.strip() for line in held):
54:         return "CHANGELOG.md has no [Unreleased] text to cut"
55:     lines = text.splitlines()
56:     start = next(
57:         i for i, line in enumerate(lines) if line.startswith("## [Unreleased]")
58:     )
59:     link = f"Read the [{version} release notes](docs/releases/v{version}.md)."
60:     cut = [
61:         "",
62:         f"## [{version}] - {datetime.date.today()}",
63:         "",
64:         link,
65:         "",
66:         *"\n".join(held).strip("\n").split("\n"),
67:         "",
68:     ]
69:     lines[start + 1 : start + 1 + len(held)] = cut
70:     _write(CHANGELOG, "\n".join(lines) + "\n")
71:     return None
72: 
73: 
74: def _regenerate_retire_data() -> str | None:
75:     """Run the generator with the tags SOURCE_TAGS holds plus the newest release tag."""
76:     listed = re.search(
77:         r"SOURCE_TAGS\s*=\s*\(([^)]*)\)", Path(RETIRE_DATA).read_text(encoding="utf-8")
78:     )
79:     held = re.findall(r'"([^"]+)"', listed.group(1)) if listed else []
80:     tags = rp._tags()
81:     if tags is None:
82:         return "the tag list of origin could not be read"
83:     newest = "v" + ".".join(map(str, tags[-1]))
84:     names = sorted(
85:         (name for name in {*held, newest} if rp._TAG.fullmatch(name)),
86:         key=lambda name: rp._vt(name[1:]),
87:     )
88:     command = [sys.executable, rp.GENERATOR]
89:     for name in names:
90:         command += ["--tag", name]
91:     if subprocess.run(command).returncode:
92:         return "the retire-data generator failed"
93:     return None
94: 
95: 
96: def edit(version: str) -> int:
97:     for path, key in ((PYPROJECT, "version"), (INIT, "__version__")):
98:         if not _set_version(path, key, version):
99:             return _fail(f"{path} has no {key} line")
100:     problem = _cut_changelog(version) or _regenerate_retire_data()
101:     if problem:
102:         return _fail(problem)
103:     print(f"release_prep_write: edit done for {version}")
104:     return 0
105: 
106: 
107: def main(argv: list[str] | None = None) -> int:
108:     parser = argparse.ArgumentParser(
109:         prog="release_prep_write.py", description=__doc__.split("\n\n")[0]
110:     )
111:     sub = parser.add_subparsers(dest="call", required=True)
112:     sub.add_parser("edit").add_argument("version")
113:     args = parser.parse_args(argv)
114:     if not rp._VERSION.fullmatch(args.version):
115:         parser.error(f"{args.version!r} is not N.N.N (no leading v)")
116:     return edit(args.version)
117: 
118: 
119: if __name__ == "__main__":
120:     sys.exit(main())


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: the file is new and nothing imports it yet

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
