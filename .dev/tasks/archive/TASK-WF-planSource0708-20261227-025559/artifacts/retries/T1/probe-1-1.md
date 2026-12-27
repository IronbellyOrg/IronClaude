99ee85fb92ebc5238f6bdfb9eebc70eef60ee99b
family=symlink-check-after-resolve
form: a refusal that tests a path after resolve(), so it can never be true
command: grep -n -E 'resolve\(\)|is_symlink' .dev/eval-workspaces/exp-finding-followups/freeze.py
39:    repo, out = pathlib.Path(repo).resolve(), pathlib.Path(out_dir).resolve()
42:    if out.exists() or out.is_symlink():
coupled: freeze.py build_export refusals; test_freeze.py refusal test

family=docstring-overclaim
form: a sentence that says the whole export comes from git objects
command: grep -n 'git objects' .dev/eval-workspaces/exp-finding-followups/freeze.py
3:No model is started here. Git is called with argument lists; the export is read from git objects alone.
23:    """The regular files of the commit that match the path specs, read from git objects: {path: bytes}."""
coupled: docstring of _files (states git objects for code files only)
after:
3:No model is started here. Git is called with argument lists; the code of the export is read from git objects, its
24:    """The regular files of the commit that match the path specs, read from git objects: {path: bytes}."""
40:    repo, out = pathlib.Path(repo).resolve(), pathlib.Path(out_dir).resolve()
43:    if out.exists() or pathlib.Path(out_dir).is_symlink():  # a resolved path is never a link
