26daa13a11c43bd5b79a14b321dc1a3b140cf601

## family nostage-path-form
defect form: a folder named as not to be staged is compared as given, so a form other than the plain repository-relative one matches no changed path and its files are staged
command: grep -n -E "no_stage_under|folders = |held = " src/superclaude/cli/dev_archive/core.py tests/dev_archive/test_listfile.py
before:
  src/superclaude/cli/dev_archive/core.py:512:    held = _members_under(root, item.path)
  src/superclaude/cli/dev_archive/core.py:548:    items, not_folders = [], []
  src/superclaude/cli/dev_archive/core.py:788:    no_stage_under: tuple[str, ...] = (),
  src/superclaude/cli/dev_archive/core.py:793:    A path under a folder of ``no_stage_under`` is left unstaged and returned. No
  src/superclaude/cli/dev_archive/core.py:797:    folders = [folder.rstrip("/") for folder in no_stage_under]
  src/superclaude/cli/dev_archive/core.py:798:    held = [p for p in paths if any(p == f or p.startswith(f + "/") for f in folders)]
  tests/dev_archive/test_listfile.py:175:        repo.root, core.changed_paths(result), no_stage_under=(".dev/issues",)
coupled sites: the only test of that option uses the plain form; no other function of core.py takes such a folder
after:
  src/superclaude/cli/dev_archive/core.py:512:    held = _members_under(root, item.path)
  src/superclaude/cli/dev_archive/core.py:548:    items, not_folders = [], []
  src/superclaude/cli/dev_archive/core.py:802:    no_stage_under: tuple[str, ...] = (),
  src/superclaude/cli/dev_archive/core.py:807:    A path under a folder of ``no_stage_under`` is left unstaged and returned; those
  src/superclaude/cli/dev_archive/core.py:813:    folders = [repo_relative(root, folder) for folder in no_stage_under]
  src/superclaude/cli/dev_archive/core.py:814:    held = [
  tests/dev_archive/test_listfile.py:177:        repo.root, core.changed_paths(result), no_stage_under=(folder,)
  tests/dev_archive/test_listfile.py:266:        core.stage(repo.root, core.changed_paths(result), no_stage_under=("/etc",))
