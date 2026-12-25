e0e445be691c8a5da6aeb2eebc4ae98528bbd3d9
family=layer-exception-too-wide
defect form: the exemption matches any nested import of the eval group
search: grep -n -E 'lazy|LAZY_GROUP' tests/review/test_review_handoff_layers.py
before:
23:LAZY_GROUP = f"{PKG}.handoff.eval.cli"
62:            lazy = where == "handoff_cmd.py" and not top and _inside(name, LAZY_GROUP)
63:            if not lazy and any(_inside(name, p) for p in NEVER_IN_CORE):
coupled sites: src/superclaude/cli/review/handoff_cmd.py class _LazyEval, the one allowed import.
after:
after: 23:LAZY_GROUP = f"{PKG}.handoff.eval.cli"
after: 36:    in_lazy_group = {
after: 55:            yield name, id(node) in in_lazy_group
after: 66:        for name, lazy_group in _imports(path, root):
after: 67:            lazy = (
after: 68:                where == "handoff_cmd.py" and lazy_group and _inside(name, LAZY_GROUP)
after: 70:            if not lazy and any(_inside(name, p) for p in NEVER_IN_CORE):
