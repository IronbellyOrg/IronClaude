271a4389513aaf1932ea1a60df6edce5617a51ad
family: nested-objects-unscanned
defect form: files under a nested repository's `.git/objects/` that `git cat-file --batch-all-objects` does not resolve (an orphan or half-written pack with no index, a stray file, a loose file with a malformed name) are published by the save without any content scan.
command: grep -n -F -e 'objects' -- scripts/worktree_cleanup.py
before-output (lines that name `objects` near the nested scan): scripts/worktree_cleanup.py:2487 (docstring of scan_nested_repos says every file of the nested .git except objects/ is scanned), scripts/worktree_cleanup.py:2500 (refusal when modules, worktrees or objects/info/alternates exist); expand_nested (2415 to 2450) lists every file under the nested .git including objects/.
coupled sites: expand_nested (lists the files that are published), scan_nested_repos (the scan that must cover every published file), the tests for the nested repository refusals in tests/worktree_cleanup/test_archive.py.
