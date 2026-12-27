0ae6c387d6f31a7083b789bd45d879b1c1ad2371

## family write-errors
defect form: an error raised while a part is written or given its final name becomes a PackError that names no member, row or part
command: grep -n -E "raise PackError\(str\(error\)\)|match=.boom" src/superclaude/cli/dev_archive/core.py tests/dev_archive/test_core.py
before:
  src/superclaude/cli/dev_archive/core.py:587:        raise PackError(str(error)) from error
  tests/dev_archive/test_core.py:194:    with pytest.raises(core.PackError, match="boom"):
coupled sites: the test of an unexpected write error matches only the word boom; write_part has no error handling of its own
after:

## family pathspec-glob
defect form: an item path or file name is handed to git as a pattern, so a name that holds a wildcard also matches sibling folders
command: grep -n -E "\"--\", (path|name)\)|_lit\(" src/superclaude/cli/dev_archive/core.py
before:
  158:    lines = git(root, "log", "--diff-filter=A", "--format=%cI", "--", path).split()
  414:    out = git(root, "ls-files", "-s", "-z", "--", path)
  430:        for n in git(root, "diff-files", "--name-only", "-z", "--", path).split("\0")
  436:        mode, staged = git(root, "ls-files", "-s", "--", name).split()[:2]
  437:        if git(root, "hash-object", "--", name).strip() != staged:
  448:    if git(root, "ls-files", "-o", "--exclude-standard", "-z", "--", path):
  450:    if git(root, "ls-files", "-o", "-i", "--exclude-standard", "-z", "--", path):
coupled sites: age_date, _tracked, _differs_from_index and _skip_reason pass the path after the double dash; collected_strings passes fixed folders and hash-object takes a file name, so neither is a site
after:
  156:def _lit(path: str) -> str:
  164:        root, "log", "--diff-filter=A", "--format=%cI", "--", _lit(path)
  425:    out = git(root, "ls-files", "-s", "-z", "--", _lit(path))
  441:        for n in git(root, "diff-files", "--name-only", "-z", "--", _lit(path)).split(
  449:        mode, staged = git(root, "ls-files", "-s", "--", _lit(name)).split()[:2]
  450:        if git(root, "hash-object", "--", name).strip() != staged:
  461:    if git(root, "ls-files", "-o", "--exclude-standard", "-z", "--", _lit(path)):
  463:    if git(root, "ls-files", "-o", "-i", "--exclude-standard", "-z", "--", _lit(path)):
