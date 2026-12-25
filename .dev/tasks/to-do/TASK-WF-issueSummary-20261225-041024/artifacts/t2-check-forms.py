"""Task 2 check: each issue form parses as YAML and keeps the id values it has at HEAD."""
import subprocess

import yaml

FORMS = ["feature_request.yml", "other.yml", "bug_report.yml"]
BASE = ".github/ISSUE_TEMPLATE/"


def ids(doc):
    return [item["id"] for item in doc["body"] if "id" in item]


for name in FORMS:
    path = BASE + name
    now = yaml.safe_load(open(path, encoding="utf-8"))
    old = yaml.safe_load(subprocess.run(["git", "show", "HEAD:" + path], capture_output=True, text=True, check=True).stdout)
    assert ids(now) == ids(old), (name, ids(now), ids(old))
    intro = now["body"][0]["attributes"]["value"]
    for phrase in ("cancels the approval", "do not cancel it", "To approve again"):
        assert phrase in intro, (name, phrase)
    print(f"{name}: parses, ids unchanged {ids(now)}, opening text holds all three statements")
print("forms ok")
