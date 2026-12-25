# Shared context for every audit subagent (written by the orchestrator, 2026-12-25)

Repository root: `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable` (the IronClaude repo, branch `ironbelly/cleanupaudit-fable`).
This audit is READ-ONLY. Never edit, move, delete or create a repository file. You have no Write tool: your final
message IS your report, and the orchestrator saves it to disk. Return the report only, no preamble, no closing chat.

## Scope floor

In scope: every tracked path that does not start with `.` and has no `/.` segment, and is not under `_bmad/`,
`_bmad-output/`, `_planning-input/`. Never classify a hidden path. Hidden paths may be cited as referrers.

## How to grep in this repository (important: it has 60,000 tracked files, most under `.dev/`)

- Search the live tree first: `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/`, the root files
  (`Makefile`, `pyproject.toml`, `package.json`, `*.md`, `*.sh`, `*.toml`, `*.cfg`), `.github/`, `.pre-commit-config.yaml`,
  `.claude/settings.json`, `.gitignore`.
- `.dev/` is a huge archive of past task packages, eval runs and logs. A mention there is HISTORY, not an active
  reference. Do not grep `.dev/` unless you need to know whether a file is a one-time artifact of a past task; never
  count a `.dev/` hit as the reference that justifies KEEP. Never grep `.git/`, `.venv/`, `node_modules/`, `.codegraph/`.
- Always record the exact pattern and the path you searched, and the match count.

## Loading conventions that are NOT visible to a filename grep (dynamic use; do not DELETE on zero grep hits)

- `src/superclaude/` is the source of truth. `superclaude install` and `make sync-dev` copy whole folders by glob:
  `src/superclaude/{skills,agents,commands,hooks,templates,core,output-styles,scripts}` to `~/.claude/` and `.claude/`.
  A skill folder (`SKILL.md`, `refs/`, `rules/`, `templates/`, `scripts/`), an agent `.md`, a command `.md` or a core
  `.md` is loaded by Claude Code by convention (by name), so zero filename references does not prove it unused.
  For these, the question is: is the primitive itself still invoked/documented, does it have a successor, is it listed
  in the install component lists, and is a ref/template file named by its own SKILL.md?
- `plugins/superclaude/` is a second copy (a plugin mirror) of parts of `src/superclaude/`. Tests may pin single files
  to be byte-identical. Drift between the two copies is a finding for Pass 3, not a reason to DELETE in Pass 1.
- Python: package `superclaude` under `src/superclaude/` (entry points in `pyproject.toml`: `[project.scripts]`,
  pytest plugin `pytest11`). A module is used if it is imported (`from superclaude.x.y import`, `from .y import`,
  `import superclaude.x.y`), registered as a Click command, named in an entry point, or loaded with
  `importlib`/`pkgutil`/glob. Check the dotted module name and the bare module name, not only the file name.
- Tests: pytest discovers `tests/**/test_*.py` (`testpaths = ["tests"]`, `python_files = ["test_*.py"]`). A test file
  is KEEP when it is in that path, matches the pattern, and the thing it tests still exists (check the import target).
  `conftest.py`, `__init__.py` are loaded by convention. Fixture/data files are used when a test or module opens them,
  often by directory glob (`Path(...).glob`, `iterdir`, `rglob`, `parametrize` over a folder): check the loader of the
  folder, not only the single file name.
- Eval suites: `src/superclaude/cli/eval/suites/*.yaml` are discovered by stem (`superclaude eval ... --suite <stem>`)
  and by directory listing.
- Docs: `docs/**` are read by people; a doc is not dead just because nothing links to it. For docs, look for: a
  version-pinned test record of an old release, a design doc of a shipped/closed issue, a doc that describes things
  that no longer exist, duplicates.

## Evidence standard

- DELETE needs: the exact grep pattern, where searched, a 0 count, all 5 dynamic-loading patterns ruled out, and a
  successor OR proof it is a transient artifact. When in any doubt: REVIEW (Pass 1) or FLAG (Pass 2/3), never DELETE.
- KEEP needs one active reference as `path:line` (or the loading convention above, named explicitly).
- Be truthful: if you did not check something, say so. Put any file you did not reach under "Remaining / Not Audited".
