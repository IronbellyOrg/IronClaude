1644d22c26b8abe04b57b76f112c634ec3904638
family=import-resolution
form: a folder without __init__.py hides the module file beside it
command: grep -n 'is_dir\|__init__.py' .dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py
before:
58:    if not folder.is_dir():
72:    found = path / "__init__.py" if path.is_dir() else path.with_name(f"{path.name}.py")
77:    """The `superclaude` files one Python file imports directly, with the `__init__.py` of their packages."""
101:            package = f"src/{'/'.join(parts[:count])}/__init__.py"
coupled: .dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py _imported (parent packages)

family=docstring
form: a module-wide statement about every function
command: grep -rn 'Each function\|Every function' .dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py
before:
5:is written from the repository folder. Each function takes that folder and the experiment folder.
coupled: none
after:
58:    if not folder.is_dir():
72:    found = path / "__init__.py"
79:    """The `superclaude` files one Python file imports directly, with the `__init__.py` of their packages."""
103:            package = f"src/{'/'.join(parts[:count])}/__init__.py"
