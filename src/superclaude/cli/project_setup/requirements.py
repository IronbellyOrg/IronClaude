"""The requirement rows as data (design section 2). Runs no command and reads no file.

Names the code already holds are imported; the Status order and the Complexity and Priority
words are kept here and a test compares them with their sources.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from enum import Enum

from superclaude.cli.issue_watch.defaults import BUILTIN_TRIGGER_LABEL
from superclaude.cli.issue_watch.launch import PIPELINE_ARGS
from superclaude.cli.issue_watch.predicates import (
    APPROVAL_FIELD_NAME,
    APPROVAL_FIELD_VALUE,
)


class State(str, Enum):
    PRESENT = "present"
    MISSING = "missing"
    CONFLICT = "conflict"
    UNREADABLE = "unreadable"
    NOT_AVAILABLE = "not available"
    BY_HAND = "by hand"


@dataclass(frozen=True)
class Requirement:
    id: str
    required: bool
    setup: str  # "create", "file" or "report"
    title: str
    wanted: tuple[str, ...]
    fix: str
    fails_without: str


# Board order matters; tests require these to equal ``claim_status.STATUS_WORDS``.
STATUS_OPTIONS = (
    "Backlog",
    "Ready",
    "Research",
    "Spec",
    "Plan",
    "Implement",
    "Debug",
    "In progress",
    "In review",
    "Done",
)
PIPELINE_OPTIONS = tuple(k for k in PIPELINE_ARGS if k)
# The Status names the installed issue skill writes (row C-3).
ISSUE_STATUS_OPTIONS = ("Backlog", "Research", "Spec", "Plan", "Debug", "Ready")
COMPLEXITY_OPTIONS = ("Simple", "Medium", "Complex")
PRIORITY_OPTIONS = ("Urgent", "High", "Medium", "Low")
ISSUE_TYPES = ("Bug", "Feature", "Test")
TRIGGER_LABEL = BUILTIN_TRIGGER_LABEL

_PR = "Anyone, by pull request; run `project-setup apply --files`, review and open a pull request"
_WEB = "A person, in the Project's web page"
_HOST = "The operator (or the Coder workspace template)"
_HANDOFF = "docs/designs/issue-watcher-zero-setup-coder-handoff.md in the IronClaude repository"
_FIELD_PAGE = "organization Settings, Planning, Issue fields, New field (single select)"


def _r(rid, required, setup, title, wanted, fix, fails):
    return Requirement(rid, required, setup, title, tuple(wanted), fix, fails)


REQUIREMENTS: tuple[Requirement, ...] = (
    _r("O-1", True, "report", "Owner is IronbellyOrg or IronbellyGroup", (),
       "The repository owner: move it under one of those owners", "the watcher refuses any other owner"),
    _r("O-2", True, "report", f"Organization issue field {APPROVAL_FIELD_NAME}",
       (APPROVAL_FIELD_VALUE,),
       f"An organization owner: {_FIELD_PAGE}; it affects every repository of the organization",
       "no issue can be approved"),
    _r("O-3", True, "report", "Organization issue field Complexity", COMPLEXITY_OPTIONS,
       f"An organization owner: {_FIELD_PAGE}", "/sc:issue cannot set the complexity"),
    _r("O-4", True, "report", "Organization issue field Priority", PRIORITY_OPTIONS,
       f"An organization owner: {_FIELD_PAGE}", "/sc:issue cannot set the priority"),
    _r("O-5", True, "report", "Issue types", ISSUE_TYPES,
       "An organization owner: organization Settings, Planning, Issue types, Create new type",
       "issues get no type and release testing stops"),
    _r("R-1", True, "create", "Trigger label", (TRIGGER_LABEL,),
       "The person setting up: `project-setup apply` creates it", "the watcher does not see issues"),
    _r("R-2", True, "create", "Label bug", ("bug",),
       "The person setting up: `project-setup apply` creates it", "bug issues get no mode label"),
    _r("R-3", True, "create", "Label enhancement", ("enhancement",),
       "The person setting up: `project-setup apply` creates it", "feature issues get no mode label"),
    _r("R-4", True, "report", "A person with the maintain or admin role", (),
       "A repository admin, in Settings, Collaborators", "nobody can approve an issue"),
    _r("R-5", True, "report", "A default branch with a commit", (),
       "Anyone with write access: push a first commit", "no file can be added"),
    _r("R-6", True, "file", ".github/branch-roles.conf", (),
       f"{_PR} with --development <branch>", "release and pull request skills stop"),
    _r("R-7", False, "file", ".github/ISSUE_TEMPLATE/bug_report.yml", (), _PR,
       "bug reports have no form"),
    _r("R-8", False, "file", ".github/ISSUE_TEMPLATE/feature_request.yml", (), _PR,
       "feature requests have no form"),
    _r("R-9", False, "file", ".github/ISSUE_TEMPLATE/config.yml", (), _PR,
       "the form chooser has no settings"),
    _r("R-10", False, "file", ".github/PULL_REQUEST_TEMPLATE.md", (), _PR,
       "pull requests have no description layout"),
    _r("R-11", False, "file", ".github/workflows/pull-request-check.yml", (), _PR,
       "an empty pull request description is not caught"),
    _r("R-12", False, "report", "A workflow that runs the project's tests", (),
       "The project's developers add it", "nothing tests a pull request"),
    _r("R-13", False, "report", "Branch protection rules", (),
       "A repository admin; in an IronClaude checkout see scripts/apply_org_rulesets.py "
       "(it refuses a repository with a direct push in the last 90 days and asks for one "
       "approval and a code-owner review)",
       "anyone can push to the main branches"),
    _r("P-1", True, "create", "One open Project linked to the repository", (),
       "The person setting up: `project-setup apply` creates one when none is linked; with "
       "several, name one in issue-watch-defaults.json", "the watcher skips the repository"),
    _r("P-2", True, "create", "Project Status options", STATUS_OPTIONS,
       f"{_WEB}: add the missing Status options (a new Project gets them from `apply`)",
       "issues cannot move through the stages"),
    _r("P-3", True, "create", "Project field Pipeline", PIPELINE_OPTIONS,
       "The person setting up: `apply` creates the field. " + _WEB + " adds missing options",
       "an approved issue starts with no worktree level"),
    _r("P-4", True, "create", "Project field Priority", PRIORITY_OPTIONS,
       "The person setting up: `apply` creates the field. " + _WEB + " adds missing options",
       "the priority is not shown on the board"),
    _r("P-5", False, "report", "Project field Iteration", (),
       f"{_WEB}: add it with the team's dates", "no iteration can be set"),
    _r("P-6", True, "report", "New issues reach the Project", (),
       f"{_WEB}: Workflows, switch on 'Auto-add to project' for this repository with a filter "
       "that keeps new issues, or add issues by hand. "
       "Add existing issues with the Project's 'Add item from repository'",
       "the watcher never sees an issue"),
    _r("P-7", False, "report", "Closed issues move to Done", (),
       f"{_WEB}: Workflows, switch on 'Item closed'", "the board goes stale"),
    _r("C-1", True, "report", "gh login with repo, project and read:org", (),
       "The operator: `gh auth refresh -s project,read:org` (add -s workflow for workflow files)",
       "setup and the watcher cannot read the Project"),
    _r("C-2", True, "report", "superclaude release containing pull request 1733", (),
       "The operator: install a release that has it", "the watcher needs a per-project file"),
    _r("C-3", True, "report", "Installed issue skill uses the same names", (),
       "The operator: run `superclaude install`", "/sc:issue writes different names"),
    _r("C-4", True, "report", "Orca knows the checkout, not under /tmp", (),
       f"{_HOST}: add a checkout outside /tmp to Orca as a repository; see {_HANDOFF}, section 1",
       "the watcher does not serve this repository"),
    _r("C-5", True, "report", "A Coordinator worktree of this repository", (),
       f"{_HOST}: `orca worktree create --name Coordinator --agent claude`; see {_HANDOFF}, section 4",
       "no worker can be started"),
    _r("C-6", True, "report", "Timer entry that runs the watcher", (),
       f"{_HOST}: the crontab line in {_HANDOFF}, section 2", "the watcher never runs"),
    _r("C-7", True, "report", "A running coordinator session named COORD-<RepoName>", (),
       f"{_HOST}: start it in the Coordinator worktree; see {_HANDOFF}, section 5",
       "claimed issues are not started"),
    _r("C-8", True, "report", "A projects entry in issue-watch-defaults.json", (),
       f'{_HOST}: add {{"projects": {{"<owner>/<repo>": "<Project id>"}}}} to '
       "~/.config/superclaude/issue-watch-defaults.json",
       "the watcher cannot choose between several Projects"),
    _r("C-9", True, "report", "The login has write access to the repository", (),
       "A repository admin: Settings, Collaborators and teams, give the login write access",
       "the watcher cannot write"),
    _r("T-1", False, "report", "Decide review refuses other repositories", (),
       "A maintainer of IronClaude (cli/review/decide/contract.py); not changed by setup",
       "Decide serves IronClaude only"),
    _r("T-2", False, "report", "Worker questions to Decide name IronClaude", (),
       "A maintainer of IronClaude (cli/asks/decision_decide.py); not changed by setup",
       "Decide serves IronClaude only"),
    _r("T-3", False, "report", "Decide reads cited comments from IronClaude", (),
       "A maintainer of IronClaude (cli/review/decide/pipeline/evidence.py); not changed by setup",
       "Decide serves IronClaude only"),
    _r("T-4", False, "report", "Status sweep reads IronClaude pull requests", (),
       "The operator: set SUPERCLAUDE_SWEEP_REPOS",
       "the sweep misses this repository's pull requests"),
    _r("T-5", False, "report", "A watcher config without a repository means IronClaude", (),
       "Whoever writes a config by hand: name the repository (generated ones do)",
       "a hand-written config may point elsewhere"),
)  # fmt: skip

BY_ID = {r.id: r for r in REQUIREMENTS}


def github_required_ids() -> tuple[str, ...]:
    """Rows that decide the GitHub sign-off (computer rows are reported apart)."""
    return tuple(r.id for r in REQUIREMENTS if r.required and r.id[0] in "ORP")


def fingerprint() -> str:
    rows = [(r.id, r.required, r.setup, r.wanted) for r in REQUIREMENTS]
    return hashlib.sha256(json.dumps(rows).encode("utf-8")).hexdigest()
