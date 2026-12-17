"""PRD stage helpers.

NFR-PRD.7: No imports from superclaude.roadmap
"""
import yaml


def _bind_specs(prd_path, specs):
    """Attach spec references to the parsed PRD request; re-running adds nothing."""
    with open(prd_path) as fh:
        request = yaml.safe_load(fh) or {}
    bound = request.setdefault("specs", [])
    known = {s["id"] for s in bound}
    for spec in specs:
        if spec["id"] in known:
            continue
        bound.append(spec)
        known.add(spec["id"])
    with open(prd_path, "w") as fh:
        yaml.safe_dump(request, fh, sort_keys=False)


def attach_tags(prd_path, tags):
    """Add tags to the parsed PRD request; re-running adds nothing."""
    with open(prd_path) as fh:
        request = yaml.safe_load(fh) or {}
    request["tags"] = sorted(set(request.get("tags", [])) | set(tags))
    with open(prd_path, "w") as fh:
        yaml.safe_dump(request, fh, sort_keys=False)
