#!/usr/bin/env python3
"""Compare the staging branch with the development and release branches, one item at a time.

Read-only: every GitHub read goes through ``gh_read`` (a GET path only) and the one
project query through ``gh_graphql``; any other ``gh`` form is refused. The three branch
names come from ``.github/branch-roles.conf``, so this script types no branch name.

Usage:
  uv run python scripts/staging_parity.py [--cut-from SHA] [--pr N] [--hooks-dir DIR]

One line per item: PASS, FAIL, NEEDS-ADMIN (the read was refused, or showed nothing where
an admin would see data) or NEEDS-PR (the item needs --pr). The last line is
``PARITY_OK items=<n>`` with exit 0 only when every line is PASS, else
``PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>`` with exit 1.
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from superclaude.cli.branch_roles import roles
from superclaude.cli.issue_watch.defaults import APPROVERS_BRANCH

ROOT = Path(__file__).resolve().parent.parent
REPO = "IronbellyOrg/IronClaude"
API = f"repos/{REPO}"
ORG = REPO.split("/")[0]
KNOWN_APPS = ("claude", "augmentcode", "ironbelly-upstream-monitor", "github-actions")
REVIEW_BOTS = ("augmentcode[bot]", "chatgpt-codex-connector[bot]")
PASS, FAIL, NEEDS_ADMIN, NEEDS_PR = "PASS", "FAIL", "NEEDS-ADMIN", "NEEDS-PR"
_PATH = re.compile(r"(?:repos|orgs)/[A-Za-z0-9_./:@?&=%,+-]+")
_RULE_META = ("ruleset_id", "ruleset_source", "ruleset_source_type")
# The workflow files whose branch lists must hold the staging value, and the events that
# have such a list (only test.yml has a push list).
WORKFLOWS = {
    "test.yml": ("push", "pull_request"),
    "boundary-guard.yml": ("pull_request",),
    "contract3-generator-constraint-lint.yml": ("pull_request",),
}
# Installed hook file -> its source file in this checkout.
HOOKS = {
    "launch-level-guard.sh": "src/superclaude/hooks/scripts/launch-level-guard.sh",
    "launch-level-pre-push.sh": "src/superclaude/hooks/scripts/launch-level-pre-push.sh",
}
_STAMP = re.compile(r"# launch-level-(?:guard|pre-push)-version: \d+")
CODER_MONITOR = "IronbellyOrg/Coder"
CODER_MONITOR_FILE = ".github/workflows/ironclaude-upstream-monitor.yml"
BOT_FILES = (".github/dependabot.yml", "renovate.json", ".github/renovate.json")


# --- the only two places that run gh --------------------------------------------------


def gh_read(path: str) -> tuple[int, Any]:
    """GET one API path. Returns (HTTP status, parsed JSON or None); status 0 = no answer.

    Refuses everything but a plain `repos/...` or `orgs/...` path, so no method, field or
    input flag can reach gh.
    """
    if not isinstance(path, str) or not _PATH.fullmatch(path) or "graphql" in path:
        raise ValueError(f"gh_read takes one plain GET path, got {path!r}")
    done = subprocess.run(
        ["gh", "api", "--include", path], capture_output=True, text=True, check=False
    )
    status = _status(done.stdout)
    body, parsed = _json(done.stdout)
    # A 2xx answer that gh cut off (non-zero exit) or whose body does not parse is no answer at all.
    # A 4xx or 5xx keeps its status and body: items read a 404 as an ordinary answer.
    if (status == 0 or 200 <= status < 300) and (done.returncode != 0 or not parsed):
        return 0, None
    return status, body


def _status(text: str) -> int:
    match = re.match(r"HTTP/\S+ (\d{3})", text)
    return int(match.group(1)) if match else 0


def _json(text: str) -> tuple[Any, bool]:
    """(parsed body or None, whether the body was readable): an absent body is not readable.

    Every read this script makes answers with a JSON body, so an empty 2xx answer is no answer.
    """
    parts = re.split(r"\r?\n\r?\n", text, maxsplit=1)
    if len(parts) != 2 or not parts[1].strip():
        return None, False
    try:
        return json.loads(parts[1]), True
    except ValueError:
        return None, False


PROJECT_QUERY = 'query{organization(login:"IronbellyOrg"){projectV2(number:2){workflows(first:20){nodes{name enabled}}}}}'


def gh_graphql(query: str) -> tuple[int, Any]:
    """Run the one allowed read-only GraphQL query (the project automations)."""
    if query != PROJECT_QUERY:
        raise ValueError("gh_graphql runs only the project automations query")
    done = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True,
        text=True,
        check=False,
    )
    try:
        return (200 if done.returncode == 0 else 0), json.loads(done.stdout)
    except ValueError:
        return (403 if "403" in done.stderr else 0), None


# --- the items --------------------------------------------------------------------------


@dataclass
class Ctx:
    dev: str
    stg: str
    rel: str
    cut_from: str | None
    pr: int | None
    hooks_dir: Path

    @property
    def branches(self) -> tuple[str, str, str]:
        return (self.dev, self.stg, self.rel)


def _applier():
    """scripts/apply_org_rulesets.py (render_branch, compare_bodies) under a unique name."""
    spec = importlib.util.spec_from_file_location(
        "apply_org_rulesets_parity", ROOT / "scripts" / "apply_org_rulesets.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _bad(status: int, what: str) -> tuple[str, str]:
    """A read that did not give data: a refusal (401, 403) needs an admin, anything else fails."""
    return (NEEDS_ADMIN if status in (401, 403) else FAIL), f"{what} (HTTP {status})"


def _is_admin() -> bool:
    status, data = gh_read(API)
    return status == 200 and bool(((data or {}).get("permissions") or {}).get("admin"))


def _rulesets() -> tuple[int, list[dict]]:
    status, data = gh_read(f"{API}/rulesets?per_page=100")
    return status, (data if status == 200 and isinstance(data, list) else [])


def _ruleset_ids() -> tuple[int, dict[str, int]]:
    status, listed = _rulesets()
    return status, {r["name"]: r["id"] for r in listed}


def _effective(branch: str) -> tuple[int, Any]:
    status, data = gh_read(f"{API}/rules/branches/{branch}")
    if status != 200 or not isinstance(data, list):
        return status, None
    rules = [{k: v for k, v in r.items() if k not in _RULE_META} for r in data]
    return 200, sorted(rules, key=lambda r: json.dumps(r, sort_keys=True))


def branch_exists(c: Ctx):
    seen = []
    for name in c.branches:
        status, data = gh_read(f"{API}/branches/{name}")
        if status != 200:
            return _bad(status, f"{name} unreadable")
        sha = ((data or {}).get("commit") or {}).get("sha", "")
        if not sha:
            return FAIL, f"{name} answered with no commit"
        seen.append(sha)
    if c.cut_from and not seen[1].startswith(c.cut_from):
        return FAIL, f"{c.stg} tip {seen[1][:12]} is not the cut-from {c.cut_from[:12]}"
    return PASS, f"{', '.join(c.branches)} exist" + (
        " at the cut-from" if c.cut_from else ""
    )


def default_branch(c: Ctx):
    status, data = gh_read(API)
    if status != 200:
        return _bad(status, "repository unreadable")
    got = (data or {}).get("default_branch")
    return (
        PASS if got == c.dev else FAIL
    ), f"default branch {got!r}, development {c.dev!r}"


def ruleset_rules(c: Ctx):
    sets = []
    for name in c.branches:
        status, rules = _effective(name)
        if rules is None:
            return _bad(status, f"{name}: effective rules unreadable")
        sets.append(rules)
    if not (sets[0] == sets[1] == sets[2]):
        counts = [len(s) for s in sets]
        return (
            FAIL,
            f"effective rules differ across {', '.join(c.branches)} (counts {counts})",
        )
    status, listed = _rulesets()
    tag = [r for r in listed if r.get("name") == "protect-release-tags"]
    if status != 200:
        return _bad(status, "rulesets unreadable")
    if not tag or tag[0].get("enforcement") != "active":
        return FAIL, "the tag ruleset protect-release-tags is not listed and active"
    return PASS, f"{len(sets[0])} rules equal on three branches; tag ruleset active"


def ruleset_file(c: Ctx):
    if not _is_admin():
        return NEEDS_ADMIN, "the login is not a repository admin"
    listed, named = _ruleset_ids()
    if listed != 200:
        return _bad(listed, "rulesets unreadable")
    name = f"protect-{c.stg}"
    if name not in named:
        return FAIL, f"no ruleset named {name}"
    status, live = gh_read(f"{API}/rulesets/{named[name]}")
    if status != 200 or not isinstance(live, dict):
        return _bad(status, f"{name} unreadable")
    if live.get("bypass_actors") is None:
        return NEEDS_ADMIN, "bypass_actors is null: not an admin read"
    want = json.loads(
        (ROOT / ".github" / "rulesets" / f"{name}.json").read_text("utf-8")
    )
    diffs = _applier().compare_bodies(want, live)
    return (
        (FAIL, "; ".join(diffs)[:300]) if diffs else (PASS, f"{name} equals its file")
    )


def ruleset_bypass(c: Ctx):
    if not _is_admin():
        return NEEDS_ADMIN, "the login is not a repository admin"
    listed, named = _ruleset_ids()
    if listed != 200:
        return _bad(listed, "rulesets unreadable")
    actors = []
    for branch in c.branches:
        name = f"protect-{branch}"
        if name not in named:
            return FAIL, f"no ruleset named {name}"
        status, live = gh_read(f"{API}/rulesets/{named[name]}")
        if status != 200 or not isinstance(live, dict):
            return _bad(status, f"{name} unreadable")
        if live.get("bypass_actors") is None:
            return NEEDS_ADMIN, f"{name}: bypass actors not visible"
        actors.append(json.dumps(live["bypass_actors"], sort_keys=True))
    if len(set(actors)) != 1:
        return FAIL, "bypass actors differ across the three branch rulesets"
    return PASS, "bypass actors equal on the three branch rulesets"


def _without_urls(value: Any) -> Any:
    """`value` without its `url` and `*_url` fields, which name the branch they were read from."""
    if isinstance(value, dict):
        return {
            k: _without_urls(v)
            for k, v in value.items()
            if k != "url" and not k.endswith("_url")
        }
    if isinstance(value, list):
        return [_without_urls(v) for v in value]
    return value


def classic_protection(c: Ctx):
    answers = [gh_read(f"{API}/branches/{b}/protection") for b in c.branches]
    codes = [code for code, _ in answers]
    if any(code in (401, 403) for code in codes):
        return NEEDS_ADMIN, f"classic protection HTTP {codes}"
    if len(set(codes)) != 1 or codes[0] not in (200, 404):
        return FAIL, f"classic protection HTTP {codes}"
    if codes[0] == 200:
        bodies = {
            json.dumps(_without_urls(body), sort_keys=True) for _, body in answers
        }
        if len(bodies) != 1:
            return FAIL, "classic protection settings differ across the three branches"
    return PASS, f"classic protection HTTP {codes}"


def required_checks(c: Ctx):
    for name in c.branches:
        status, rules = _effective(name)
        if rules is None:
            return _bad(status, f"{name}: effective rules unreadable")
        if any(r.get("type") == "required_status_checks" for r in rules):
            return FAIL, f"{name} requires status checks"
        status, classic = gh_read(f"{API}/branches/{name}/protection")
        if status not in (200, 404):
            return _bad(status, f"{name}: classic protection unreadable")
        if status == 200 and (classic or {}).get("required_status_checks"):
            return FAIL, f"{name} requires status checks in its classic protection"
    return PASS, "no required status checks on the three branches"


def repo_wide_settings(c: Ctx):
    status, data = gh_read(API)
    if status != 200 or not isinstance(data, dict):
        return _bad(status, "repository unreadable")
    keys = (
        "allow_merge_commit",
        "allow_squash_merge",
        "allow_rebase_merge",
        "allow_auto_merge",
        "delete_branch_on_merge",
        "allow_update_branch",
        "web_commit_signoff_required",
    )
    shown = ", ".join(f"{k}={data.get(k)}" for k in keys)
    ls, labels = gh_read(f"{API}/labels?per_page=100")
    if ls != 200 or not isinstance(labels, list):
        return _bad(ls, "labels unreadable")
    return PASS, f"{shown}, labels={len(labels)}"


def _word(text: str, name: str) -> bool:
    """`name` as a whole name: delimited by anything but letters, digits, `_` and `-`."""
    return bool(
        re.search(rf"(?<![A-Za-z0-9_-]){re.escape(name)}(?![A-Za-z0-9_-])", text)
    )


def _decoded(data: Any) -> str | None:
    """The text of a `contents` answer (base64), or None when it holds none."""
    if not isinstance(data, dict) or not isinstance(data.get("content"), str):
        return None
    return base64.b64decode(data["content"]).decode("utf-8", "replace")


def _listing(ref: str) -> tuple[int, dict[str, str]]:
    """The files of the workflow folder on `ref`: (status, name -> blob sha)."""
    status, data = gh_read(f"{API}/contents/.github/workflows?ref={ref}")
    if status != 200 or not isinstance(data, list):
        return status, {}
    return 200, {f["name"]: f.get("sha", "") for f in data if f.get("type") == "file"}


def workflows(c: Ctx):
    status, on_stg = _listing(c.stg)
    if status != 200:
        return _bad(status, f"workflow folder on {c.stg} unreadable")
    # With --cut-from the fixed snapshot is the reference, so a later merge into the development
    # branch cannot fail the run; without it the development tip is.
    where = c.cut_from[:12] if c.cut_from else c.dev
    status, ref = _listing(c.cut_from or c.dev)
    if status != 200:
        return _bad(status, f"workflow folder at {where} unreadable")
    problems = [f"{n} is missing" for n in sorted(set(ref) - set(on_stg))]
    if c.cut_from:
        problems += [
            f"{n} differs from its blob at the cut-from"
            for n, sha in sorted(ref.items())
            if n in on_stg and on_stg[n] != sha
        ]
        problems += [
            f"{n} is not in the cut-from" for n in sorted(set(on_stg) - set(ref))
        ]
    for name in sorted(n for n in on_stg if n.endswith(".yml")):
        status, data = gh_read(f"{API}/contents/.github/workflows/{name}?ref={c.stg}")
        text = _decoded(data) if status == 200 else None
        if text is None:
            return _bad(status, f"{name} unreadable")
        doc = yaml.safe_load(text)
        on = doc.get(True, doc.get("on")) if isinstance(doc, dict) else None
        if isinstance(on, dict) and "schedule" in on:
            problems.append(f"{name} has a schedule trigger")
        for event in WORKFLOWS.get(name, ()):
            branches = ((on or {}).get(event) or {}).get("branches") or []
            if c.stg not in branches:
                problems.append(f"{name} {event}.branches lacks {c.stg}")
    problems += [f"{n} is not on {c.stg}" for n in WORKFLOWS if n not in on_stg]
    if problems:
        return FAIL, "; ".join(problems)[:300]
    return (
        PASS,
        f"{len(on_stg)} workflow files, lists hold {c.stg}, no schedule trigger",
    )


def codeowners(c: Ctx):
    status, data = gh_read(f"{API}/contents/.github/CODEOWNERS?ref={c.stg}")
    if status != 200 or not isinstance(data, dict):
        return _bad(status, f"CODEOWNERS on {c.stg} unreadable")
    if c.cut_from:
        status, cut = gh_read(f"{API}/contents/.github/CODEOWNERS?ref={c.cut_from}")
        if status != 200 or not isinstance(cut, dict):
            return _bad(status, "CODEOWNERS at the cut-from unreadable")
        if cut.get("sha") != data.get("sha"):
            return FAIL, "CODEOWNERS differs from its blob at the cut-from"
    return PASS, f"CODEOWNERS exists on {c.stg}" + (
        " and equals the cut-from" if c.cut_from else ""
    )


def issue_watcher(c: Ctx):
    same = APPROVERS_BRANCH == c.dev
    return (
        PASS if same else FAIL
    ), f"APPROVERS_BRANCH {APPROVERS_BRANCH!r}, development {c.dev!r}"


def _stamp(path: Path) -> str | None:
    """The version stamp line within the first lines of a hook file, or None."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()[:12]
    except OSError:
        return None
    return next((ln for ln in lines if _STAMP.fullmatch(ln)), None)


def installed_hooks(c: Ctx):
    for name, source in HOOKS.items():
        installed = c.hooks_dir / name
        want = _stamp(ROOT / source)
        if want is None or _stamp(installed) != want:
            return FAIL, f"{installed}: stamp {_stamp(installed)!r}, source {want!r}"
        tagged = [
            ln
            for ln in installed.read_text(encoding="utf-8").splitlines()
            if "identity-floor" in ln
        ]
        if not tagged or not all(_word(ln, c.stg) for ln in tagged):
            return FAIL, f"{installed}: an identity-floor line lacks {c.stg}"
    return (
        PASS,
        f"both installed hooks carry the source stamp and {c.stg} on every floor line",
    )


def coder_monitor(c: Ctx):
    status, data = gh_read(f"repos/{CODER_MONITOR}/contents/{CODER_MONITOR_FILE}")
    text = _decoded(data) if status == 200 else None
    if text is None:
        return _bad(status, "the Coder monitor workflow unreadable")
    if f"commits/{c.rel}" not in text or _word(text, c.stg):
        return FAIL, f"the monitor must poll commits/{c.rel} and never name {c.stg}"
    return PASS, f"the Coder monitor polls commits/{c.rel} and does not name {c.stg}"


def project_automations(c: Ctx):
    status, data = gh_graphql(PROJECT_QUERY)
    project = (((data or {}).get("data") or {}).get("organization") or {}).get(
        "projectV2"
    )
    nodes = ((project or {}).get("workflows") or {}).get("nodes")
    if status != 200 or not isinstance(nodes, list):
        return _bad(status, "project automations unreadable")
    off = [n.get("name") for n in nodes if not n.get("enabled")]
    if not nodes or off:
        return FAIL, f"automations off or none: {off or 'none listed'}"
    return PASS, f"{len(nodes)} project automations, all enabled"


def dependency_bots(c: Ctx):
    status, _ = gh_read(f"{API}/branches/{c.stg}")
    if status != 200:
        return _bad(status, f"{c.stg} unreadable")
    for ref in (c.dev, c.stg):
        for path in BOT_FILES:
            status, _ = gh_read(f"{API}/contents/{path}?ref={ref}")
            if status == 200:
                return FAIL, f"{path} exists on {ref}"
            if status != 404:
                return _bad(status, f"{path} on {ref} unreadable")
    status, repo = gh_read(API)
    if status != 200 or not isinstance(repo, dict):
        return _bad(status, "repository unreadable")
    if repo.get("security_and_analysis") is None:
        return NEEDS_ADMIN, "security_and_analysis is null: not an admin read"
    return (
        PASS,
        "no dependabot or renovate file on either branch; security settings read",
    )


def actions_settings(c: Ctx):
    status, perms = gh_read(f"{API}/actions/permissions")
    if status != 200 or not isinstance(perms, dict):
        return _bad(status, "actions permissions unreadable")
    shown = [f"allowed_actions={perms.get('allowed_actions')}"]
    more = [("workflow", "actions/permissions/workflow")]
    if perms.get("allowed_actions") == "selected":
        more.append(("selected-actions", "actions/permissions/selected-actions"))
    more.append(("fork-pr", "actions/permissions/fork-pr-contributor-approval"))
    for label, path in more:
        status, data = gh_read(f"{API}/{path}")
        if status != 200 or not isinstance(data, dict):
            return _bad(status, f"{label} unreadable")
        shown.append(f"{label}={json.dumps(data, sort_keys=True)[:80]}")
    return PASS, ", ".join(shown)


def hooks_and_keys(c: Ctx):
    counts = {}
    for name in ("hooks", "keys"):
        status, data = gh_read(f"{API}/{name}?per_page=100")
        if status in (401, 403, 404):  # a non-admin login is answered 404 for hooks
            return NEEDS_ADMIN, f"{name}: HTTP {status}"
        if status != 200 or not isinstance(data, list):
            return _bad(status, f"{name} unreadable")
        counts[name] = len(data)
    if any(counts.values()):
        return FAIL, f"expected 0 webhooks and 0 deploy keys, found {counts}"
    return PASS, "0 webhooks and 0 deploy keys"


def installed_apps(c: Ctx):
    status, data = gh_read(f"orgs/{ORG}/installations?per_page=100")
    if status in (403, 404):
        return NEEDS_ADMIN, f"organization installations: HTTP {status}"
    apps = (data or {}).get("installations") if isinstance(data, dict) else None
    if status != 200 or not isinstance(apps, list):
        return _bad(status, "organization installations unreadable")
    writers = sorted(
        a.get("app_slug", "")
        for a in apps
        if (a.get("permissions") or {}).get("contents") == "write"
    )
    others = [slug for slug in writers if slug not in KNOWN_APPS]
    if others:
        return FAIL, f"apps with contents write that are not expected: {others}"
    return PASS, f"{len(apps)} apps; contents write only for {writers}"


def secrets_and_environments(c: Ctx):
    reads = {}
    for label, path in (
        ("environments", f"{API}/environments"),
        ("secrets", f"{API}/actions/secrets"),
        ("variables", f"{API}/actions/variables"),
    ):
        status, data = gh_read(path)
        if status != 200 or not isinstance(data, dict):
            return _bad(status, f"{label} unreadable")
        reads[label] = data
    status, org_secrets = gh_read(f"orgs/{ORG}/actions/secrets")
    if status in (401, 403, 404):
        return NEEDS_ADMIN, f"organization secrets: HTTP {status}"
    if status != 200 or not isinstance(org_secrets, dict):
        return _bad(status, "organization secrets unreadable")
    policy = [
        e.get("name")
        for e in reads["environments"].get("environments") or []
        if e.get("deployment_branch_policy")
    ]
    if policy:
        return FAIL, f"environments with a branch policy: {policy}"
    counts = {
        k: reads[k].get("total_count") for k in ("environments", "secrets", "variables")
    }
    return PASS, f"no environment with a branch policy; counts {counts}"


def _workflow_names(ref: str) -> tuple[int, list[str]]:
    """The `name:` of every .yml workflow on `ref`: (status, names)."""
    status, files = _listing(ref)
    if status != 200:
        return status, []
    names = []
    for file in sorted(n for n in files if n.endswith(".yml")):
        status, data = gh_read(f"{API}/contents/.github/workflows/{file}?ref={ref}")
        text = _decoded(data) if status == 200 else None
        if text is None:
            return status, []
        doc = yaml.safe_load(text)
        names.append(str(doc.get("name", file)) if isinstance(doc, dict) else file)
    return 200, names


TESTS_WORKFLOW = "Tests"


def _started_by(run: dict, branch: str, number: Any, merged: bool) -> bool:
    """Whether `run` is the `Tests` run that pull request `number` (head branch `branch`) started.

    The workflow also starts by hand (`workflow_dispatch`), and another branch or pull request can sit on
    the same commit, so none of those proves that CI ran for this pull request. GitHub lists the pull
    requests of a run while the pull request is open and lists none once it is merged: the run of an open
    pull request must list its number, and only a merged pull request's run may list none (the head branch
    alone decides then).
    """
    if run.get("name") != TESTS_WORKFLOW or run.get("event") != "pull_request":
        return False
    if run.get("head_branch") != branch:
        return False
    listed = {p.get("number") for p in (run.get("pull_requests") or [])}
    return number in listed or (merged and not listed)


def _run_jobs(
    sha: str, branch: str, number: Any, merged: bool
) -> tuple[int, set[str], set[str]]:
    """(status, names of the workflows that ran on `sha`, job names of the `Tests` run of the pull request)."""
    status, runs = gh_read(f"{API}/actions/runs?head_sha={sha}&per_page=100")
    listed = runs.get("workflow_runs") if isinstance(runs, dict) else None
    if status != 200 or not isinstance(listed, list):
        return status, set(), set()
    jobs: set[str] = set()
    for run in listed:
        if not _started_by(run, branch, number, merged):
            continue
        status, data = gh_read(f"{API}/actions/runs/{run.get('id')}/jobs?per_page=100")
        found = data.get("jobs") if isinstance(data, dict) else None
        if status != 200 or not isinstance(found, list):
            return status, set(), set()
        jobs |= {j.get("name", "") for j in found}
    return 200, {r.get("name") for r in listed}, jobs


def review_bots(c: Ctx):
    if c.pr is None:
        return NEEDS_PR, "give --pr N, the proof pull request"
    seen = set()
    for path in ("pulls/{n}/reviews", "issues/{n}/comments", "pulls/{n}/comments"):
        status, data = gh_read(f"{API}/{path.format(n=c.pr)}?per_page=100")
        if status != 200 or not isinstance(data, list):
            return _bad(status, f"{path.format(n=c.pr)} unreadable")
        seen |= {(item.get("user") or {}).get("login") for item in data}
    missing = [bot for bot in REVIEW_BOTS if bot not in seen]
    if missing:
        return FAIL, f"no review or comment by {missing} on pull request {c.pr}"
    return (
        PASS,
        f"{', '.join(REVIEW_BOTS)} both reviewed or commented on pull request {c.pr}",
    )


def ci_checks(c: Ctx):
    if c.pr is None:
        return NEEDS_PR, "give --pr N, the proof pull request"
    status, pull = gh_read(f"{API}/pulls/{c.pr}")
    if status != 200 or not isinstance(pull, dict):
        return _bad(status, f"pull request {c.pr} unreadable")
    sha, base = pull["head"]["sha"], pull["base"]["ref"]
    if base != c.stg:
        return FAIL, f"pull request {c.pr} targets {base}, not {c.stg}"
    status, ran, got = _run_jobs(sha, pull["head"].get("ref"), c.pr, merged=False)
    if status != 200:
        return _bad(status, "runs or jobs of the proof head unreadable")
    status, closed = gh_read(
        f"{API}/pulls?state=closed&base={c.dev}&sort=updated&direction=desc&per_page=30"
    )
    # `sort=updated` is not merge order: take the newest merge in the window by `merged_at`.
    merges = [
        p for p in (closed if isinstance(closed, list) else []) if p.get("merged_at")
    ]
    if c.cut_from and status == 200:
        # Development may have moved on since the cut: use the newest merge the cut already holds.
        got_commit, commit = gh_read(f"{API}/commits/{c.cut_from}")
        committer = ((commit or {}).get("commit") or {}).get("committer") or {}
        if not committer.get("date"):
            return _bad(got_commit, "the cut-from commit is unreadable")
        merges = [
            p
            for p in merges
            if p["merged_at"] <= committer["date"]
            or str(p.get("merge_commit_sha")).startswith(c.cut_from)
        ]
    merged = max(merges, key=lambda p: p["merged_at"], default=None)
    if status != 200 or merged is None:
        return _bad(status, "no merged pull request into the development branch found")
    status, _, want = _run_jobs(
        merged["head"]["sha"],
        merged["head"].get("ref"),
        merged.get("number"),
        merged=True,
    )
    if status != 200:
        return _bad(status, "runs or jobs of the latest merged pull request unreadable")
    if not want:
        return FAIL, f"the latest merged pull request has no {TESTS_WORKFLOW} jobs"
    if not got:
        return FAIL, f"the proof head has no {TESTS_WORKFLOW} jobs"
    status, names = _workflow_names(c.stg)
    if status != 200:
        return _bad(status, f"workflow names on {c.stg} unreadable")
    lacking, extra = sorted(want - got), sorted(got - want)
    silent = sorted(set(names) - ran)
    if lacking or extra or silent:
        return FAIL, (
            f"{TESTS_WORKFLOW} job names missing from the proof head {lacking}; "
            f"only on the proof head {extra}; workflows with no run {silent}"
        )
    return (
        PASS,
        f"{len(got)} job names of the {TESTS_WORKFLOW} workflow, the same on both heads; "
        "every workflow ran",
    )


ITEMS = [
    ("branch-exists", branch_exists),
    ("default-branch", default_branch),
    ("ruleset-rules", ruleset_rules),
    ("ruleset-file", ruleset_file),
    ("ruleset-bypass", ruleset_bypass),
    ("classic-protection", classic_protection),
    ("required-checks", required_checks),
    ("repo-wide-settings", repo_wide_settings),
    ("actions-settings", actions_settings),
    ("workflows", workflows),
    ("codeowners", codeowners),
    ("issue-watcher", issue_watcher),
    ("hooks-and-keys", hooks_and_keys),
    ("installed-apps", installed_apps),
    ("secrets-and-environments", secrets_and_environments),
    ("dependency-bots", dependency_bots),
    ("project-automations", project_automations),
    ("coder-monitor", coder_monitor),
    ("installed-hooks", installed_hooks),
    ("review-bots", review_bots),
    ("ci-checks", ci_checks),
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--cut-from", help="the development tip sha that R1 printed")
    parser.add_argument("--pr", type=int, help="the proof pull request number")
    parser.add_argument(
        "--hooks-dir", default="~/.claude/hooks", help="the installed hooks folder"
    )
    args = parser.parse_args(argv)
    found = roles(ROOT, "development", "staging", "release")
    ctx = Ctx(
        found["development"],
        found["staging"],
        found["release"],
        args.cut_from,
        args.pr,
        Path(args.hooks_dir).expanduser(),
    )
    counts = {FAIL: 0, NEEDS_ADMIN: 0, NEEDS_PR: 0}
    for name, item in ITEMS:
        try:
            status, detail = item(ctx)
        except Exception as exc:  # an item that cannot run is never a pass
            status, detail = FAIL, f"{type(exc).__name__}: {exc}"
        if status != PASS:
            counts[status] += 1
        print(f"{status} {name}: {detail}")
    if not any(counts.values()):
        print(f"PARITY_OK items={len(ITEMS)}")
        return 0
    print(
        f"PARITY_FAIL fail={counts[FAIL]} needs_admin={counts[NEEDS_ADMIN]} "
        f"needs_pr={counts[NEEDS_PR]}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
