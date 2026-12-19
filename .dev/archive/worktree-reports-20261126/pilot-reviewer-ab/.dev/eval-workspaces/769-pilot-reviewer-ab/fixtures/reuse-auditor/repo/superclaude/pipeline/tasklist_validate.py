"""Tasklist checks."""


def validate_tasklist_config(cfg):
    """Return a list of problems: unknown dependencies and dependency cycles."""
    deps = {t["id"]: list(t.get("needs", [])) for t in cfg.get("tasks", [])}
    problems = [f"{t}: unknown dependency {d}"
                for t, ds in deps.items() for d in ds if d not in deps]
    state = {}

    def visit(node, path):
        if state.get(node) == "done":
            return
        if state.get(node) == "open":
            problems.append("cycle: " + " -> ".join(path + [node]))
            return
        state[node] = "open"
        for d in deps.get(node, []):
            if d in deps:
                visit(d, path + [node])
        state[node] = "done"

    for t in deps:
        visit(t, [])
    return problems
