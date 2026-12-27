99a55ba220355d744cfb345c1d772a581d474dfd

## family stale-module-docstring
defect form: a sentence in a module of the command that says which commands write files, or where the rules live, and that the new clean command makes false
command: grep -n -i -E "writes or removes|rules themselves live|writes nothing|deletes nothing|writes only" src/superclaude/cli/dev_archive/cli.py src/superclaude/cli/dev_archive/clean.py src/superclaude/cli/dev_archive/core.py
before:
  src/superclaude/cli/dev_archive/cli.py:3:No subcommand writes or removes a file without ``--write``, apart from the list file
  src/superclaude/cli/dev_archive/cli.py:4:that ``plan --list-out`` names. The rules themselves live in ``core.py``.
  src/superclaude/cli/dev_archive/cli.py:497:    Deletes nothing. Writes nothing but --list-out and --hits-out.
  src/superclaude/cli/dev_archive/clean.py:5:reference search. ``plan_clean`` deletes nothing; it writes only the two files its
  src/superclaude/cli/dev_archive/clean.py:422:    """Every candidate with what a clean-up would do; deletes nothing.
coupled sites: the opening comment of cli.py; the opening comment of clean.py; the help text of the clean command
after:
  src/superclaude/cli/dev_archive/cli.py:3:No subcommand writes or removes a file without ``--write``, apart from the list file
  src/superclaude/cli/dev_archive/cli.py:5:``clean --hits-out`` name. The rules themselves live in ``core.py``; those of the
  src/superclaude/cli/dev_archive/cli.py:499:    Deletes nothing. Writes nothing but --list-out and --hits-out.
  src/superclaude/cli/dev_archive/clean.py:5:reference search. ``plan_clean`` deletes nothing; it writes only the two files its
  src/superclaude/cli/dev_archive/clean.py:429:    """Every candidate with what a clean-up would do; deletes nothing.

## family keep-list-filter
defect form: a filter on the collected keep-list strings that drops more than the strings naming only .dev or a first-level folder
command: grep -n -E "count\(./.\)|collected_strings\(" src/superclaude/cli/dev_archive/cli.py src/superclaude/cli/dev_archive/clean.py src/superclaude/cli/dev_archive/core.py
before:
  src/superclaude/cli/dev_archive/clean.py:455:        [(t, w) for t, w in core.collected_strings(root) if t.count("/") >= 2],
  src/superclaude/cli/dev_archive/core.py:196:def collected_strings(root: Path) -> list[tuple[str, str]]:
  src/superclaude/cli/dev_archive/core.py:237:        self.strings = collected_strings(root)
coupled sites: the filter in plan_clean; KeepList in core.py, which pack uses and which is not filtered
after:
  src/superclaude/cli/dev_archive/clean.py:464:            for t, w in core.collected_strings(root)
  src/superclaude/cli/dev_archive/clean.py:465:            if t.count("/") >= 2 or (root / t).is_file()
  src/superclaude/cli/dev_archive/core.py:196:def collected_strings(root: Path) -> list[tuple[str, str]]:
  src/superclaude/cli/dev_archive/core.py:237:        self.strings = collected_strings(root)
