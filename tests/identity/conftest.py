"""The one shared fake of GitHub for the staging parity script (test T5)."""

import base64
import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
WORKFLOWS = REPO / ".github" / "workflows"
CUT = "a" * 40
PROOF = "b" * 40
LATEST = "c" * 40
CHECKS = ["Test Summary", "Test on Python 3.10"]
SERVER = {
    "id": 0,
    "source": "IronbellyOrg/IronClaude",
    "source_type": "Repository",
    "node_id": "x",
}
GRAPH = {
    "data": {
        "organization": {
            "projectV2": {
                "workflows": {"nodes": [{"name": "auto-add", "enabled": True}]}
            }
        }
    }
}
APPS = ["claude", "augmentcode", "ironbelly-upstream-monitor", "github-actions"]
RULES = [
    {"type": "deletion", "ruleset_id": 1},
    {"type": "pull_request", "parameters": {"n": 1}, "ruleset_id": 1},
]


def _blob(path):
    return {
        "content": base64.b64encode(path.read_bytes()).decode(),
        "sha": "sha-" + path.name,
    }


def _workflow_names():
    return [
        yaml.safe_load(p.read_text())["name"] for p in sorted(WORKFLOWS.glob("*.yml"))
    ]


def run_id(sha, workflow):
    """The id the fake gives the run of `workflow` on head `sha`: it depends on both."""
    return int(sha[:8], 16) * 100 + _workflow_names().index(workflow)


# The head branch of each fake head, and the pull requests GitHub lists on a run of it: an open pull request
# is listed, a merged one is not (a real answer for a merged pull request holds an empty list).
BRANCHES = {PROOF: "proof/staging-setup", LATEST: "feature/latest"}
LISTED = {PROOF: [{"number": 9}], LATEST: []}


def _run(sha, workflow, **fields):
    run = {
        "name": workflow,
        "id": run_id(sha, workflow),
        "event": "pull_request",
        "head_branch": BRANCHES.get(sha, "other"),
        "pull_requests": LISTED.get(sha, []),
    }
    return {**run, **fields}


def fake_world(admin=True, apps=None, overrides=None):
    """A `gh_read` that answers every read of a healthy repository.

    `overrides` maps a substring of a path to the (status, data) answer that replaces the
    healthy one for every path holding it; a key that starts with `=` must equal the whole
    path. The first matching key wins.
    """
    staging = json.loads((REPO / ".github/rulesets/protect-staging.json").read_text())
    listed = [
        {"id": 1, "name": "protect-integration", "enforcement": "active"},
        {"id": 2, "name": "protect-staging", "enforcement": "active"},
        {"id": 3, "name": "protect-master", "enforcement": "active"},
        {"id": 4, "name": "protect-release-tags", "enforcement": "active"},
    ]
    bypass = staging["bypass_actors"] if admin else None
    slugs = apps or APPS
    installations = {
        "installations": [
            {"app_slug": s, "permissions": {"contents": "write"}} for s in slugs
        ]
    }
    repo = {
        "default_branch": "integration",
        "permissions": {"admin": admin},
        "security_and_analysis": {"x": 1} if admin else None,
        "allow_merge_commit": True,
    }

    def healthy(p):
        if p == "repos/IronbellyOrg/IronClaude":
            return 200, repo
        if p.endswith("/rulesets?per_page=100"):
            return 200, listed
        if "/rulesets/" in p:
            return 200, {
                **staging,
                **SERVER,
                "id": int(p.rsplit("/", 1)[1]),
                "bypass_actors": bypass,
            }
        if "/rules/branches/" in p:
            return 200, RULES
        if p.endswith("/protection"):
            return 404, {"message": "Branch not protected"}
        if "/branches/" in p:
            return 200, {"commit": {"sha": CUT}}
        if p.endswith("/commits/" + CUT):
            return 200, {"commit": {"committer": {"date": "2026-12-10T12:00:00Z"}}}
        if p.endswith("/labels?per_page=100"):
            return 200, [{}, {}]
        if "ironclaude-upstream-monitor" in p:
            text = "run: curl https://api.github.com/repos/x/commits/master\n"
            return 200, {"content": base64.b64encode(text.encode()).decode()}
        if "/contents/.github/workflows?ref=" in p:
            files = sorted(WORKFLOWS.iterdir())
            return 200, [
                {"name": f.name, "type": "file", "sha": "sha-" + f.name} for f in files
            ]
        if "/contents/.github/workflows/" in p:
            return 200, _blob(
                WORKFLOWS / p.split("/contents/.github/workflows/")[1].split("?")[0]
            )
        if "/contents/.github/CODEOWNERS" in p:
            return 200, _blob(REPO / ".github" / "CODEOWNERS")
        if "/contents/" in p:
            return 404, {"message": "Not Found"}
        if p.endswith("/actions/permissions"):
            return (
                (200, {"enabled": True, "allowed_actions": "all"})
                if admin
                else (403, None)
            )
        if "/actions/permissions/" in p:
            return (
                (200, {"default_workflow_permissions": "read"})
                if admin
                else (403, None)
            )
        if p.endswith("/hooks?per_page=100") or p.endswith("/keys?per_page=100"):
            return (200, []) if admin else (404, None)
        if "/installations" in p:
            return (200, installations) if admin else (403, None)
        if p.endswith("/environments"):
            return 200, {"total_count": 0, "environments": []}
        if p.startswith("orgs/") and p.endswith("/actions/secrets"):
            return (200, {"total_count": 0}) if admin else (403, None)
        if p.endswith("/actions/secrets"):
            return 200, {"total_count": 0, "secrets": []}
        if p.endswith("/actions/variables"):
            return 200, {"total_count": 0, "variables": []}
        if p.endswith("/pulls/9"):
            return 200, {
                "number": 9,
                "head": {"sha": PROOF, "ref": BRANCHES[PROOF]},
                "base": {"ref": "staging"},
            }
        if p.endswith("/pulls/9/reviews?per_page=100"):
            return 200, [{"user": {"login": "augmentcode[bot]"}}]
        if p.endswith("/issues/9/comments?per_page=100"):
            return 200, [{"user": {"login": "chatgpt-codex-connector[bot]"}}]
        if p.endswith("/pulls/9/comments?per_page=100"):
            return 200, []
        if "/pulls?state=closed" in p:
            merged = {
                "number": 5,
                "merged_at": "2026-12-10",
                "head": {"sha": LATEST, "ref": BRANCHES[LATEST]},
            }
            return 200, [{"merged_at": None, "head": {"sha": "z" * 40}}, merged]
        if "/check-runs" in p:
            return 200, {"check_runs": [{"name": n} for n in CHECKS]}
        if "/actions/runs?head_sha=" in p:
            sha = p.split("head_sha=")[1].split("&")[0]
            return 200, {"workflow_runs": [_run(sha, n) for n in _workflow_names()]}
        if "/actions/runs/" in p and "/jobs" in p:
            ident = int(p.split("/actions/runs/")[1].split("/")[0])
            name = _workflow_names()[ident % 100]
            names = CHECKS if name == "Tests" else ["A job of another workflow"]
            return 200, {"jobs": [{"name": n} for n in names]}
        return 404, None

    def read(path):
        for part, answer in (overrides or {}).items():
            if path == part[1:] if part.startswith("=") else part in path:
                return answer
        return healthy(path)

    return read


@pytest.fixture
def tests_jobs():
    """tests_jobs(sha, names) -> the override that gives the `Tests` run of head `sha` those job names."""

    def entry(sha, names):
        return {
            f"/actions/runs/{run_id(sha, 'Tests')}/jobs": (
                200,
                {"jobs": [{"name": n} for n in names]},
            )
        }

    return entry


@pytest.fixture
def tests_run():
    """tests_run(sha, **fields) -> the override that changes those fields of the `Tests` run of head `sha`."""

    def entry(sha, **fields):
        runs = [
            _run(sha, n, **(fields if n == "Tests" else {})) for n in _workflow_names()
        ]
        return {f"/actions/runs?head_sha={sha}": (200, {"workflow_runs": runs})}

    return entry


@pytest.fixture(scope="session")
def parity():
    """scripts/staging_parity.py under a unique module name (it defines dataclasses)."""
    spec = importlib.util.spec_from_file_location(
        "staging_parity_t5", REPO / "scripts" / "staging_parity.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def hooks_dir(tmp_path, parity):
    """A folder holding copies, made now, of the two source hooks."""
    folder = tmp_path / "hooks"
    folder.mkdir()
    for name, source in parity.HOOKS.items():
        shutil.copy(REPO / source, folder / name)
    return folder


@pytest.fixture
def run_parity(parity, hooks_dir, monkeypatch, capsys):
    """run(*args, admin=True, apps=None, overrides=None) -> (exit code, {item: status}, lines)."""

    def run(*args, admin=True, apps=None, overrides=None):
        monkeypatch.setattr(parity, "gh_read", fake_world(admin, apps, overrides))
        monkeypatch.setattr(parity, "gh_graphql", lambda query: (200, GRAPH))
        code = parity.main(["--hooks-dir", str(hooks_dir), *args])
        lines = capsys.readouterr().out.strip().splitlines()
        statuses = {ln.split()[1].rstrip(":"): ln.split()[0] for ln in lines[:-1]}
        return code, statuses, lines

    return run
