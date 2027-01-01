"""The ``project-setup`` verbs: printing, exit codes, confirmations and the sign-off record.

Exit codes: 0 every required GitHub row is present or confirmed, 1 one is missing or in conflict
(or ``apply`` refused before any write), 2 bad arguments, 3 a read failed, 4 a write failed or its
result is uncertain.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import click

from superclaude.cli.engine import atomic
from superclaude.cli.issue_watch.cycle import ConfigError
from superclaude.cli.issue_watch.defaults import load_defaults
from superclaude.cli.issue_watch.first_run import failed_step
from superclaude.cli.issue_watch.runner import Runner, SubprocessRunner

from . import apply as writer
from . import files, github
from .check import (
    Findings,
    Paths,
    SetupRefused,
    Target,
    confirmed_rows,
    inspect,
    signoff,
    target_repo,
)
from .requirements import BY_ID, State, fingerprint, github_required_ids

_CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")
_NOT_DONE = (State.MISSING, State.CONFLICT, State.UNREADABLE)

APPROVAL_NOTE = "Do not approve issues until the watcher is enabled. Approve again anything approved earlier."
FIRST_ISSUE = (
    "First issue: (1) it is on the Project; (2) its only assignee is the watcher's login; "
    "(3) it has the trigger label; (4) its Status is Research, Spec, Plan, Debug or Ready "
    "(one placed straight in Implement is skipped); (5) its Pipeline is above None for Ready "
    "and Implement; (6) last, a person with the maintain or admin role sets Approved to Yes."
)
RUNBOOK_NOTES = (
    "Existing issues reach the Project through its 'Add item from repository' button.",
    APPROVAL_NOTE,
    FIRST_ISSUE,
    "Do not edit the Project's fields while `apply` runs.",
    "Creating the organization field Approved removes a block for every eligible repository "
    "of the organization at once.",
    "The branch rule script refuses a repository with a direct push in the last 90 days and "
    "needs one approval and a code-owner review.",
    writer.WARNING,
)


def _runner() -> Runner:
    return SubprocessRunner()


def _is_terminal() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


def _paths() -> Paths:
    return Paths.default()


def _say(text: str) -> None:
    click.echo(_CONTROL.sub("", text))


def _target(runner: Runner, repo_dir: str, project: int | None) -> Target:
    checkout = Path(repo_dir).resolve()
    try:
        repo = target_repo(runner, checkout)
    except SetupRefused as exc:
        _say(f"refused: {exc}")
        raise SystemExit(1) from exc
    return Target(repo, checkout, project)


def _exit_code(found: Findings, paths: Paths) -> int:
    confirmed = confirmed_rows(found, paths)
    states = {
        rid: found.state(rid) for rid in github_required_ids() if rid not in confirmed
    }
    if State.UNREADABLE in states.values():
        return 3
    return 0 if all(s is State.PRESENT for s in states.values()) else 1


def _report(found: Findings, paths: Paths, made: writer.Plan) -> None:
    confirmed = confirmed_rows(found, paths)
    obs = found.observed
    _say(f"Repository: {obs.repo}")
    for rid, row in found.rows.items():
        state = "confirmed by a person" if rid in confirmed else row.state.value
        need = "required" if BY_ID[rid].required else "recommended"
        detail = f" ({row.detail})" if row.detail and rid not in confirmed else ""
        _say(f"  {rid:<5} {need:<11} {state:<13} {BY_ID[rid].title}{detail}")
    left = [
        rid
        for rid, row in found.rows.items()
        if row.state is not State.PRESENT and rid not in confirmed
    ]
    _say("\nRunbook")
    signable = github_required_ids()
    for rid in left:
        rule = BY_ID[rid]
        state = found.rows[rid].state
        if state is not State.BY_HAND:
            then = "then run `check` again"
        elif rid in signable:
            then = "then confirm it with `project-setup finish`"
        else:
            then = "this cannot be read: a person checks it by hand"
        _say(f"  {rid} {rule.title}: {state.value}")
        _say(f"       without it: {rule.fails_without}")
        _say(f"       fix: {rule.fix}; {then}")
    if not [r for r in left if r in signable]:
        _say("  Nothing required is outstanding on GitHub.")
    _say("\nBefore you start")
    for note in RUNBOOK_NOTES:
        _say(f"  - {note}")
    record = signoff(paths, obs.repo)
    if record and record.get("fingerprint") != fingerprint():
        _say("The last sign-off is older than the requirement list.")
    _say(_defaults_line(paths))
    for note in made.notes:
        _say(f"note: {note}")
    if made.stop:
        _say(f"apply would refuse: {made.stop}")
    elif made.writes:
        _say("\nPlanned writes")
        for write in made.writes:
            _say(f"  {write.kind} {write.target}")
        _say(f"digest: {made.digest}")
    else:
        _say("\nPlanned writes: none")
        _say(f"digest: {made.digest}")


_repo_dir = click.option(
    "--repo-dir", default=".", show_default=True, help="The checkout."
)
_project = click.option(
    "--project", "project", type=click.IntRange(min=1), help="Project number."
)


@click.group("project-setup")
def project_setup_group() -> None:
    """Check and set up a repository for the IronClaude agent workflows."""


@project_setup_group.command("check")
@_repo_dir
@_project
@click.option("--json", "as_json", is_flag=True, help="Print the findings as JSON.")
def check_command(repo_dir: str, project: int | None, as_json: bool) -> None:
    """Report what is missing. Writes nothing."""
    runner, paths = _runner(), _paths()
    found = inspect(_target(runner, repo_dir, project), runner, paths)
    made = writer.plan(found)
    if as_json:
        click.echo(
            json.dumps(
                {
                    "repository": found.observed.repo,
                    "rows": {
                        r: {
                            "state": f.state.value,
                            "detail": _CONTROL.sub("", f.detail),
                        }
                        for r, f in found.rows.items()
                    },
                    "writes": [f"{w.kind} {w.target}" for w in made.writes],
                    "digest": None if made.stop else made.digest,
                    "warning": writer.WARNING,
                },
                indent=2,
            )
        )
    else:
        _report(found, paths, made)
    raise SystemExit(_exit_code(found, paths))


@project_setup_group.command("apply")
@_repo_dir
@_project
@click.option("--confirm", "digest", help="The digest `check` printed.")
@click.option(
    "--files", "write_starters", is_flag=True, help="Write starter files only."
)
@click.option("--development", help="Development branch name (with --files).")
@click.option("--staging", help="Staging branch name (with --files).")
@click.option("--release", "release_branch", help="Release branch name (with --files).")
def apply_command(
    repo_dir: str,
    project: int | None,
    digest: str | None,
    write_starters: bool,
    development: str | None,
    staging: str | None,
    release_branch: str | None,
) -> None:
    """Create what is missing on GitHub (--confirm), or write starter files (--files)."""
    if bool(digest) == write_starters:
        raise click.UsageError("give exactly one of --confirm and --files")
    if write_starters:
        if not development:
            raise click.UsageError("--files needs --development")
        try:
            roles = files.roles_text(development, staging, release_branch)
        except ValueError as exc:
            raise click.UsageError(str(exc)) from exc
    elif development or staging or release_branch:
        raise click.UsageError("branch names go with --files only")
    runner, paths = _runner(), _paths()
    target = _target(runner, repo_dir, project)
    if write_starters:
        if not (target.checkout / ".git").exists():
            _say(
                "refused: run --files at the top folder of the checkout; nothing was written"
            )
            raise SystemExit(1)
        owner = target.repo.split("/")[0]
        files.write_files(target.checkout, owner, roles, runner, _say)
        return

    if not _is_terminal():
        _say("refused: apply --confirm needs a terminal; nothing was written")
        raise SystemExit(1)
    found = inspect(target, runner, paths)
    made = writer.plan(found)
    _report(found, paths, made)
    if made.stop:
        raise SystemExit(1)
    if not made.writes:
        _say("Nothing to write.")
        if digest != made.digest:
            _say("refused: the digest does not match; nothing was written")
            raise SystemExit(1)
        raise SystemExit(_exit_code(found, paths))
    _confirm(found, target, made)
    found = inspect(target, runner, paths)
    made = writer.plan(found)
    if made.stop or made.digest != digest:
        _say(
            "refused: the state differs from the digest; run `check` again. Nothing was written."
        )
        raise SystemExit(1)
    try:
        writer.execute(made, found, runner, paths, _say)
    except writer.WriteFailed as exc:
        _say(f"stopped: {exc}")
        raise SystemExit(4) from exc
    after = inspect(target, runner, paths)
    for note in writer.plan(after).notes:
        _say(f"note: {note}")
    _say("Run `check` to see what a person still has to do.")


def _confirm(found: Findings, target: Target, made: writer.Plan) -> None:
    """The typed confirmation; it always names the Project that will be written to."""
    obs = found.observed
    _say("\n" + writer.WARNING)
    chosen = obs.project
    if chosen is None and not any(w.kind == "create_project" for w in made.writes):
        _say(f"No Project will be written to; the writes go to {obs.repo}.")
        answer, wanted = (
            click.prompt("Type apply", default="", show_default=False),
            "apply",
        )
    elif chosen is None:
        _say(
            f"A new Project titled {obs.repo.split('/')[1]} will be created for {obs.repo}."
        )
        _say(
            "Type apply only if you know of no Project for it that this login cannot see."
        )
        answer, wanted = (
            click.prompt("Type apply", default="", show_default=False),
            "apply",
        )
    else:
        items = (obs.detail or {}).get("items", "unknown")
        owner = (chosen.get("owner") or {}).get("login") or obs.owner
        _say(
            f"Project: {chosen.get('title')} (number {chosen.get('number')}, owner {owner}, "
            f"{items} items)"
        )
        if target.project_number is not None and not obs.project_linked:
            wanted = str(chosen.get("number"))
            answer = click.prompt(
                "Type the Project number", default="", show_default=False
            )
        else:
            answer, wanted = (
                click.prompt("Type apply", default="", show_default=False),
                "apply",
            )
    if answer.strip() != wanted:
        _say("refused: not confirmed; nothing was written")
        raise SystemExit(1)


def _watcher_config(paths: Paths, repo: str) -> Path:
    """The config whose ``repo`` is this one; else the one named after the repository."""
    folder = paths.config_dir / "issue-watch.d"
    for path in sorted(folder.glob("*.json")):
        try:
            raw = json.loads(path.read_text("utf-8"))
        except (OSError, ValueError):
            continue
        if (
            isinstance(raw, dict)
            and str(raw.get("repo", "")).casefold() == repo.casefold()
        ):
            return path
    return folder / f"{repo.split('/')[1]}.json"


def _defaults_line(paths: Paths) -> str:
    path = paths.config_dir / "issue-watch-defaults.json"
    try:
        load_defaults(paths.config_dir)
        how = "read" if path.exists() else "absent, so built-in values are used"
    except ConfigError:
        how = "invalid, so built-in values are used"
    return (
        f"Trigger label and Project choice come from {path} on this computer ({how}); "
        "not verified for the watcher's computer."
    )


def watcher_state(found: Findings, runner: Runner, paths: Paths) -> str:
    """``enabled``, ``failed at <step>``, ``not started`` or ``not checked on this computer``."""
    config = _watcher_config(paths, found.observed.repo)
    name = (
        config.stem
    )  # the watcher names the file and its dry-run line after Orca's name
    if found.state("C-4") is not State.PRESENT and not config.exists():
        return "not checked on this computer"
    failed = failed_step(config)
    if failed is not None:
        return f"failed at {failed[0]}"
    try:
        raw = json.loads(config.read_text("utf-8"))
    except (OSError, ValueError):
        return "not started"
    if not isinstance(raw, dict) or raw.get("enabled") is not True:
        return "not started"
    exe = shutil.which("superclaude") or "superclaude"
    result = github.read(runner, [exe, "issue-watch", "run-all", "--dry-run"])
    # Only this repository's own line counts: the exit code covers every repository.
    line = next(
        (ln for ln in result.stdout.splitlines() if ln.startswith(f"{name}: ")), ""
    )
    linked = (found.observed.project or {}).get("id")
    if line != f"{name}: would_run":
        return f"not started (dry run: {line or 'no line for this repository'})"
    if raw.get("project_id") != linked:
        return "not started (the watcher config names another Project)"
    return "enabled"


def _login(runner: Runner) -> str:
    result = github.read(runner, ["gh", "auth", "status"])
    match = re.search(r"account (\S+)", result.stdout + result.stderr)
    return match.group(1) if match else "unknown"


@project_setup_group.command("finish")
@_repo_dir
@_project
def finish_command(repo_dir: str, project: int | None) -> None:
    """Read everything again, confirm what cannot be read and sign off. No GitHub write."""
    if not _is_terminal():
        _say("refused: finish needs a terminal; no sign-off written")
        raise SystemExit(1)
    runner, paths = _runner(), _paths()
    found = inspect(_target(runner, repo_dir, project), runner, paths)
    required = github_required_ids()
    blocked = [r for r in required if found.state(r) in _NOT_DONE]
    if blocked:
        for rid in blocked:
            _say(
                f"{rid} {BY_ID[rid].title}: {found.state(rid).value} {found.rows[rid].detail}"
            )
        _say("No sign-off: fix these rows and run `finish` again.")
        raise SystemExit(3 if _exit_code(found, paths) == 3 else 1)
    login = _login(runner)
    asked = [r for r in required if found.state(r) is State.BY_HAND]
    for rid in asked:
        if not click.confirm(
            f"{rid}: is this true? {BY_ID[rid].title}. {BY_ID[rid].fix}"
        ):
            _say(f"No sign-off: {rid} was not confirmed.")
            raise SystemExit(1)
    if not click.confirm(f"Sign off {found.observed.repo}?"):
        _say("No sign-off.")
        raise SystemExit(1)
    folder = paths.state_dir(found.observed.repo)
    folder.mkdir(parents=True, exist_ok=True)
    record = {
        "time": datetime.now(timezone.utc).isoformat(),
        "login": login,
        "repository": found.observed.repo,
        "project_id": (found.observed.project or {}).get("id"),
        "rows": {r: f.state.value for r, f in found.rows.items()},
        "confirmed": asked,
        "confirmed_note": f"confirmed by {login}, not verified",
        "fingerprint": fingerprint(),
    }
    atomic.write_bytes(
        folder / "signoff.json",
        (json.dumps(record, indent=2) + "\n").encode("utf-8"),
        mode=0o600,
        exact_mode=0o600,
    )
    _say("GitHub side ready for a first approved issue.")
    _say(f"Watcher: {watcher_state(found, runner, paths)}")
    computer = [
        r for r in found.rows if r.startswith("C-") and found.state(r) in _NOT_DONE
    ]
    if computer:
        _say("Computer rows still open: " + ", ".join(computer))
    _say(_defaults_line(paths))
    _say(APPROVAL_NOTE)
    _say(FIRST_ISSUE)
