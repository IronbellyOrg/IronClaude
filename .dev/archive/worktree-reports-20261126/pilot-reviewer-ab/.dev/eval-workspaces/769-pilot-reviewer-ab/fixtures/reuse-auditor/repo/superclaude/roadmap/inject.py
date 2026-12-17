"""Post-LLM artifact injection for the roadmap stage."""
import yaml


def _inject_provenance(artifact_path, entries):
    """Merge provenance entries into the artifact; safe to run twice."""
    with open(artifact_path) as fh:
        doc = yaml.safe_load(fh) or {}
    have = doc.setdefault("provenance", [])
    seen = {e["key"] for e in have}
    for e in entries:
        if e["key"] not in seen:
            have.append(e)
            seen.add(e["key"])
    with open(artifact_path, "w") as fh:
        yaml.safe_dump(doc, fh, sort_keys=False)


def _inject_gates(artifact_path, gates):
    """Merge gate entries into the artifact; safe to run twice."""
    with open(artifact_path) as fh:
        doc = yaml.safe_load(fh) or {}
    current = doc.setdefault("gates", [])
    names = {g["name"] for g in current}
    for g in gates:
        if g["name"] in names:
            continue
        current.append(g)
        names.add(g["name"])
    with open(artifact_path, "w") as fh:
        yaml.safe_dump(doc, fh, sort_keys=False)
