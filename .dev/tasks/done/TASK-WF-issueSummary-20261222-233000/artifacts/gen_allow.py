"""Print the allowlist literal for the refused-name guard (run with uv run python -I)."""

import hashlib
import sys

sys.path.insert(0, "tests/skills")
import test_issue_worker_agents as t  # noqa: E402

WHY = {
    "report-template.md": "reads the report template file, not a file the helper creates",
    "report_templating.md": "names an existing rules file, not a file the helper creates",
    "summary.md": "script-written file that the agent only reads",
    "REPORT.md": "reads or describes the published report; the helper writes the draft only",
}
seen = set()
out = []
for label, text in t.instruction_surface_texts().items():
    for _, name, line in t.scan_text_for_refused_names(text):
        digest = hashlib.sha256(line.encode()).hexdigest()[:16]
        if (label, digest) in seen:
            continue
        seen.add((label, digest))
        why = WHY[name]
        excerpt = line[:28].replace('"', "'")
        out.append(f'    ("{label}", "{digest}"): "{why} [{excerpt}]",')
print("REFUSED_NAME_ALLOWLIST: dict[tuple[str, str], str] = {")
print("\n".join(out))
print("}")
