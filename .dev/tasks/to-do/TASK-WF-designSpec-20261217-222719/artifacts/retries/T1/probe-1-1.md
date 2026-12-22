996f3eda51af3519205e4d9e9c15148edc655740

## family: layer-walker-relative-imports

defect form: `imported_names` builds `base = node.module or ""` and never reads `ImportFrom.level`, so `from .runner import x` (module="runner", level=1) and `from . import runner` (module=None, level=1) never produce `superclaude.cli.review.decide.eval.runner`, and a CORE module could import a LIVE module relatively and pass the layer test.

search: `grep -n -E -e 'ImportFrom|node\.module|\.level|imported_names' -- /home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py /home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py`

before:
```
test_layers.py:54:def imported_names(source: str) -> set[str]:
test_layers.py:60:        elif isinstance(node, ast.ImportFrom):
test_layers.py:61:            base = node.module or ""
test_layers.py:72:        if isinstance(node, ast.ImportFrom) and node.module == "os":
test_layers.py:79:    assert f"{PKG}.runner" in imported_names(f"from {PKG} import runner")
test_layers.py:80:    assert f"{PKG}.runner" in imported_names(f"import {PKG}.runner")
test_layers.py:81:    assert "subprocess" in imported_names("import subprocess")
test_layers.py:92:    bad = imported_names(source) & FORBIDDEN_MODULES
(no hit in _proc.py; no line in either file reads `.level`)
```

coupled sites (same two files):
- test_layers.py:17 PKG constant (the base package a relative import resolves against)
- test_layers.py:31-34 FORBIDDEN_MODULES (the set the walker output is intersected with)
- test_layers.py:78-84 test_import_walker_catches_each_forbidden_form (walker self-test, no relative case)
- test_layers.py:88-94 test_core_module_does_not_import_live_or_subprocess (the only caller of the walker)
- test_layers.py:72 uses_os_system reads `node.module` on ImportFrom (a relative `from .os import system` is not `os`, so it is not affected)

## family: proc-readonly-guard-gaps

defect form: (a) the group word after `gh` and the sub-verb are not checked as pairs, so `gh repo fork`, `gh repo sync`, `gh pr update-branch`, `gh pr checkout`, `gh issue pin` pass; `git remote update|remove|rename|set-head|set-branches` pass because only `remote` is checked; (b) write flags are matched as whole arguments (split on `=`), so `-XPOST`, `-fkey=v`, `-Fkey=v` slip through; (c) the line-29 comment says any write word or flag makes the command a write, which is wider than what is checked.

search: `grep -n -E -e 'WRITE_WORDS|GH_GROUPS|GIT_READ|"remote"|write word|makes it a write' -- /home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py /home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py`

before:
```
_proc.py:13:GIT_READ = frozenset(
_proc.py:24:        "remote",
_proc.py:28:GH_GROUPS = frozenset({"issue", "pr", "repo", "api", "search"})
_proc.py:29:# Any of these words or flags anywhere in a gh or git command makes it a write.
_proc.py:30:WRITE_WORDS = frozenset(
_proc.py:71:        ok = bool(rest) and rest[0] in GIT_READ
_proc.py:73:        ok = bool(rest) and rest[0] in GH_GROUPS
_proc.py:85:        bad = {a.split("=", 1)[0] for a in rest} & WRITE_WORDS
_proc.py:87:            raise ProcRefused(f"write word in command: {sorted(bad)[0]}")
(no hit in test_layers.py)
```

coupled sites (same two files):
- _proc.py:1-7 module docstring (says "leading words must match the allow-list")
- _proc.py:30-57 WRITE_WORDS contents (flags -X -f -F --method --input --field --raw-field --output mixed with words)
- _proc.py:65-87 check_allowed (head/verb checks at 70-73, flag check at 84-87)
- _proc.py:94 run_readonly calls check_allowed first
- test_layers.py:102-120 refusal parametrisation (test_proc_refuses_commands_off_the_allow_list)
- test_layers.py:123-134 acceptance parametrisation (test_proc_accepts_allowed_read_commands)
- test_layers.py:137-142 test_proc_runs_an_allowed_command (git rev-parse path must stay allowed)

## after (same two search commands, run after the fix)

family layer-walker-relative-imports, after:
```
test_layers.py:54:def imported_names(source: str, package: str = PKG) -> set[str]:
test_layers.py:63:        elif isinstance(node, ast.ImportFrom):
test_layers.py:64:            base = node.module or ""
test_layers.py:65:            if node.level:
test_layers.py:67:                parent = ".".join(parts[: len(parts) - node.level + 1])
test_layers.py:79:        if isinstance(node, ast.ImportFrom) and node.module == "os":
test_layers.py:86-91: walker self-test now has three relative cases (.runner, `from . import runner`, ..eval.runner)
test_layers.py:102:    bad = imported_names(source) & FORBIDDEN_MODULES
```
after: `.level` is now read at test_layers.py:65 and :67; relative cases asserted at test_layers.py:89-91.

family proc-readonly-guard-gaps, after:
```
_proc.py:8,12,13 module docstring states the checks
_proc.py:23 GIT_READ, :34 "remote", :50 WRITE_WORDS
_proc.py:90-91 git remote sub-check
_proc.py:116 prefix match with WRITE_SHORT_FLAGS; :119 refusal message
test_layers.py:131-134 git remote refusals; :157-158 git remote acceptances
(no GH_GROUPS and no "makes it a write" comment left)
```
after: GH_GROUPS replaced by the (group, verb) table GH_READ; the line-29 comment now reads "Any argument that equals one of these (before an `=`) makes a gh or git command a write", with short flags handled by prefix in WRITE_SHORT_FLAGS. Log: t1-fix-test.log (855 passed, 1 skipped; ruff All checks passed).
