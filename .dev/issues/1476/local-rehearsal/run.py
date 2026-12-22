"""Throwaway driver of the local rehearsal of /sc:release-pipeline (issue 1476).

Not product code and not a test suite. It reuses the stand-ins of tests/skills/release_testing_fakes.py
(ScratchRepo, FakeGh, FakePrepare) and the origin-faking git wrapper of tests/skills/test_release_protocol.py,
builds one throwaway world outside the repository (a bare origin, a work clone, a stand-in gh), and runs the
real stage scripts against it, one step per process, so a stop is the end of a process and a resume is a new one.

Everything is local: git transport is limited to local files (GIT_ALLOW_PROTOCOL=file), gh is a stand-in that
answers reads and logs every call, and the fork URL text is mapped onto the local bare origin. Each step says in
the log whether it ran a REAL stage script or a SIMULATED step (a person, a model or a GitHub write).

Usage (from the repository root; the root must not exist: the driver never deletes or reuses a folder):
  uv run python .dev/issues/1476/local-rehearsal/run.py <new-root> setup
  uv run python .dev/issues/1476/local-rehearsal/run.py <new-root> <step> [args]
Every step appends its commands and outputs to <root>/log.md.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO))

from tests.skills.release_testing_fakes import (  # noqa: E402
    FAKE_PREP,
    FakeGh,
    Roles,
    ScratchRepo,
    version_files,
)
from tests.skills.test_release_protocol import FORK_URL, GIT_WRAPPER  # noqa: E402

SK = REPO / "src/superclaude/skills"
RELEASE = SK / "sc-release-protocol/scripts/release.sh"
TEST_SCRIPTS = SK / "sc-release-testing-protocol/scripts"
ROLES = Roles(development="integration", staging="staging", release="master")
ROLES_FILE = "[roles]\n\tdevelopment = integration\n\tstaging = staging\n\trelease = master\n"
GAP = "fake gh: no response for"

# A gh that answers issue reads from a store of what `gh issue create` made; every other call goes to the FakeGh.
GH_STORE = r'''#!/usr/bin/env python3
import json, os, subprocess, sys

argv = sys.argv[1:]
root = os.environ["REHEARSAL_ROOT"]
store_path = os.path.join(root, "issues.json")
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gh-base")


def load():
    return json.load(open(store_path)) if os.path.exists(store_path) else []


def save(items):
    json.dump(items, open(store_path, "w"))


def flag(name, many=False):
    vals = [argv[i + 1] for i, a in enumerate(argv) if a == name and i + 1 < len(argv)]
    return vals if many else (vals[0] if vals else None)


def log_call():
    with open(os.environ["FAKE_GH_CALLS"], "a") as fh:
        fh.write(json.dumps(argv) + "\n")
    path = flag("--body-file")
    if path:
        try:
            text = open(path).read()
        except OSError:
            text = None
        with open(os.environ["FAKE_GH_BODIES"], "a") as fh:
            fh.write(json.dumps({"argv": argv, "body": text}) + "\n")
        return text
    return flag("--body")


def number(a):
    return int(a) if a and a.isdigit() else None


if argv[:2] == ["issue", "create"]:
    body = log_call()
    items = load()
    n = 101 + len(items)
    items.append({"number": n, "title": flag("--title") or "", "body": body or "", "author": {"login": "rehearsal-person"},
                  "issueType": {"name": flag("--type")} if flag("--type") else None,
                  "labels": [{"name": x} for x in flag("--label", many=True)], "state": "OPEN", "comments": [],
                  "parent": number(flag("--parent")), "user": {"login": "rehearsal-person"},
                  "url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}"})
    save(items)
    print(items[-1]["url"])
    sys.exit(0)
if argv[:2] == ["issue", "view"] and number(argv[2]) and any(i["number"] == number(argv[2]) for i in load()):
    log_call()
    item = [i for i in load() if i["number"] == number(argv[2])][0]
    print(json.dumps(item))
    sys.exit(0)
if argv[:2] == ["issue", "list"]:
    log_call()
    state = flag("--state") or "open"
    items = [i for i in load() if state == "all" or i["state"].lower() == state]
    print(json.dumps(items))
    sys.exit(0)
if argv[:2] in (["issue", "close"], ["issue", "comment"], ["issue", "edit"]) and number(argv[2]):
    text = log_call()
    items = load()
    for i in items:
        if i["number"] == number(argv[2]):
            if argv[1] == "close":
                i["state"] = "CLOSED"
            if argv[1] == "comment":
                i["comments"].append({"body": text or "", "user": {"login": "rehearsal-person"}, "created_at": "2026-12-22T00:40:00Z", "author_association": "OWNER"})
    save(items)
    sys.exit(0)
if argv[:1] == ["api"] and any(a.endswith("/comments") and "/issues/" in a for a in argv):
    # the comments of an issue, as the REST API lists them: a genuine empty list when nothing was posted
    log_call()
    if os.environ.get("REHEARSAL_FAIL_COMMENTS"):  # the negative test of the W2 lookup: this read fails like a broken GitHub read
        sys.stderr.write("gh: HTTP 502 (stand-in failure injected by the driver)\n")
        sys.exit(1)
    n = number([a for a in argv if a.endswith("/comments")][0].split("/")[-2])
    found = [i for i in load() if i["number"] == n]
    if not found:
        sys.stderr.write("gh: Not Found (HTTP 404)\n")
        sys.exit(1)
    print(json.dumps(found[0]["comments"]))
    sys.exit(0)
if argv[:1] == ["api"] and any(a.endswith("/sub_issues") for a in argv):
    log_call()
    parent = number([a for a in argv if a.endswith("/sub_issues")][0].split("/")[-2])
    print(json.dumps([i for i in load() if i.get("parent") == parent]))
    sys.exit(0)
os.execv(base, [base, *argv])
'''


def log(root: Path, text: str) -> None:
    with open(root / "log.md", "a", encoding="utf-8") as fh:
        fh.write(text.rstrip("\n") + "\n")


def attach(root: Path) -> ScratchRepo:
    """Re-open the world of `setup` without rebuilding it (the constructors would wipe the logs)."""
    meta = json.loads((root / "meta.json").read_text(encoding="utf-8"))
    repo = object.__new__(ScratchRepo)
    repo.root = root
    repo.roles = ROLES
    repo.origin, repo.seed, repo.work = root / "origin.git", root / "seed", root / "work"
    repo.bin_dir, repo.home, repo.tmp = root / "bin", root / "home", root / "tmp"
    repo.git_log, repo.uv_log = root / "git-calls.log", root / "uv-calls.log"
    repo.extra_env = meta["extra_env"]
    repo.base, repo.x = meta["base"], meta["x"]
    gh = object.__new__(FakeGh)
    gh.bin_dir = repo.bin_dir
    gh.state_path, gh.calls_path, gh.bodies_path = (
        root / "gh-state.json",
        root / "gh-calls.jsonl",
        root / "gh-bodies.jsonl",
    )
    gh.state = json.loads(gh.state_path.read_text(encoding="utf-8"))
    repo.gh = gh
    return repo


def _commit_all(repo: ScratchRepo, branch: str, start: str | None, files: dict, message: str) -> str:
    """Commit `files` on `branch` of the seed (created at `start`), return the commit."""
    if start:
        repo.git(repo.seed, "checkout", "-q", "-B", branch, start)
    else:
        repo.git(repo.seed, "checkout", "-q", branch)
    repo._write(files)
    repo.git(repo.seed, "add", "-A")
    repo.git(repo.seed, "commit", "-q", "-m", message)
    return repo.git(repo.seed, "rev-parse", "HEAD")


def setup(root: Path) -> None:
    # Never delete or reuse a folder: a new empty location per setup, an existing path is refused.
    if root.exists():
        sys.exit(f"refused: {root} exists; give a new empty location (the driver never deletes or reuses one)")
    root.mkdir(parents=True)
    repo = ScratchRepo(root, ROLES)
    (repo.bin_dir / "git").write_text(GIT_WRAPPER, encoding="utf-8")  # every get-url form of origin answers the fork URL text
    # gh: the store wrapper in front of the FakeGh
    (repo.bin_dir / "gh").rename(repo.bin_dir / "gh-base")
    (repo.bin_dir / "gh").write_text(GH_STORE, encoding="utf-8")
    (repo.bin_dir / "gh").chmod(0o755)
    # the skills of THIS worktree, in the throwaway HOME (the run must not use the installed copy)
    claude = repo.home / ".claude"
    shutil.copytree(SK, claude / "skills")
    (claude / "commands/sc").mkdir(parents=True)
    for md in (REPO / "src/superclaude/commands").glob("*.md"):
        if md.name != "README.md":
            shutil.copy(md, claude / "commands/sc" / md.name)
    gitconfig = root / "gitconfig"  # safety net: the fork URL text, if real git ever sees it, is the local bare origin
    gitconfig.write_text(f'[url "{repo.origin}"]\n\tinsteadOf = {FORK_URL}\n\tinsteadOf = git@github.com:IronbellyOrg/IronClaude.git\n', encoding="utf-8")
    repo.extra_env.update(
        {
            "FAKE_ORIGIN_URL": FORK_URL,
            "GIT_CONFIG_GLOBAL": str(gitconfig),
            "HOME": str(repo.home),
            "GIT_ALLOW_PROTOCOL": "file",  # git transport is local files only, in every process (test checkouts too)
            "REHEARSAL_ROOT": str(root),
        }
    )
    # the world: a release tag v6.1.0 on master, and the development branch ahead of it with unreleased work.
    # The REAL scripts/release_prep.py and its generator are in the tree, so the version pick runs the real script.
    real = {p: (REPO / p).read_text(encoding="utf-8") for p in ("scripts/release_prep.py", "scripts/gen_retired_install_data.py")}
    base_files = {
        **version_files("6.1.0", previous="6.0.0"),
        ".github/branch-roles.conf": ROLES_FILE,
        ".gitignore": "__pycache__/\n",  # the real repository ignores bytecode; without it the real script's own import dirties the tree
        **real,
        # the release test step files the testing stage reads from the candidate commit (the real ones of this tree)
        **{f"docs/testing/release/{p.name}": p.read_text(encoding="utf-8") for p in (REPO / "docs/testing/release").iterdir() if p.is_file()},
        "src/superclaude/commands/alpha.md": "alpha\n",
        "src/superclaude/skills/sc-alpha/SKILL.md": "alpha\n",
        "src/superclaude/agents/alpha.md": "alpha\n",
    }
    base = _commit_all(repo, ROLES.release, None, base_files, "release 6.1.0 base")
    repo.git(repo.seed, "push", "-q", "-f", "origin", f"{base}:refs/heads/{ROLES.release}", f"{base}:refs/heads/{ROLES.staging}")
    repo.git(repo.origin, "tag", "-a", "v6.1.0", "-m", "Release v6.1.0 - rehearsal (parent issue #100)", base)
    changelog_unreleased = (
        "# Changelog\n\n## [Unreleased]\n\n### New: the rehearsal command\n\n- a new command beta for the rehearsal\n\n"
        "## [6.1.0] - 2026-11-18\n\n- the old change\n\n## [6.0.0] - 2026-11-01\n\n- the older change\n"
    )
    tip = _commit_all(repo, "dev-work", base, {"CHANGELOG.md": changelog_unreleased, "src/superclaude/commands/beta.md": "beta\n"}, "feat: the rehearsal command")
    repo.git(repo.seed, "push", "-q", "-f", "origin", f"{tip}:refs/heads/{ROLES.development}")
    # SIMULATED prep commit (a model writes it in the real run): stamp the changelog, bump the versions, and swap
    # in the check stub, because the real check needs a real prep commit. Kept on a fixture branch until the prep
    # step brings it into the prep checkout.
    stamped = changelog_unreleased.replace("## [Unreleased]\n\n### New: the rehearsal command\n\n- a new command beta for the rehearsal\n", "## [Unreleased]\n\n## [6.2.0] - 2026-12-22\n\n### New: the rehearsal command\n\n- a new command beta for the rehearsal\n")
    x = _commit_all(repo, "fixture-prep-commit", tip, {**version_files("6.2.0", previous="6.1.0"), "CHANGELOG.md": stamped, "scripts/release_prep.py": FAKE_PREP}, "prep: version 6.2.0")
    repo.git(repo.seed, "push", "-q", "-f", "origin", f"{x}:refs/heads/fixture-prep-commit")
    repo.git(repo.work, "fetch", "-q", "origin")
    repo.git(repo.work, "checkout", "-q", "-B", ROLES.development, f"origin/{ROLES.development}")
    repo.base, repo.x = base, x
    (root / "meta.json").write_text(json.dumps({"base": base, "tip": tip, "x": x, "extra_env": repo.extra_env}), encoding="utf-8")
    repo.gh.calls_path.write_text("", encoding="utf-8")
    log(root, f"# setup (local world)\nbase={base}\ndevelopment tip={tip}\nsimulated prep commit x={x}\nrefs:\n" + "\n".join(repo.remote_refs()))
    print("refs of the bare origin:", *repo.remote_refs(), sep="\n  ")
    print("tags:", repo.git(repo.origin, "tag", "-l"))
    print("gh calls after setup:", len(repo.gh.calls()))
    env = repo.env()
    for form in (["get-url", "origin"], ["get-url", "--push", "origin"]):
        out = subprocess.run(["git", "remote", *form], cwd=repo.work, env=env, capture_output=True, text=True).stdout.strip()
        print("git remote", *form, "->", out)


def sh(root: Path, repo: ScratchRepo, label: str, argv: list[str], cwd: Path | None = None, timeout: int = 120, env: dict | None = None, kind: str = "REAL", allow_gap: bool = False) -> subprocess.CompletedProcess:
    """Run one command, log it with its kind (REAL stage script, SIMULATED step, READ), and refuse a stand-in gap.

    A stand-in lookup that has no answer ("fake gh: no response for") is a FAILED lookup, never an empty result:
    the driver stops the step unless `allow_gap` is set for a probe.
    """
    began = time.time()
    try:
        res = subprocess.run(argv, cwd=cwd or repo.work, env={**repo.env(), **(env or {})}, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        code, out, err = res.returncode, res.stdout, res.stderr
    except subprocess.TimeoutExpired as exc:
        code = 124
        out = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        err = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
    gap = GAP in out or GAP in err
    stamp = time.strftime("%H:%M:%S", time.gmtime(began))
    log(root, f"\n## [{kind}] {label}  ({stamp} UTC, {time.time() - began:.1f}s)\n$ {' '.join(argv)}\nexit={code}\n```\n{out.rstrip()}\n```" + (f"\nstderr:\n```\n{err.rstrip()}\n```" if err.strip() else "") + ("\n**STAND-IN LOOKUP FAILED (no answer taught): this is a failed lookup, not an empty result**" if gap else ""))
    print(f"--- [{kind}] {label}: exit={code}")
    print(out.rstrip())
    if err.strip():
        print("stderr:", err.rstrip())
    if gap and not allow_gap:
        sys.exit("STOP: a stand-in lookup had no answer (see the log); teach it and run the step again")
    return subprocess.CompletedProcess(argv, code, out, err)


def main() -> None:
    root = Path(sys.argv[1]).resolve()
    step = sys.argv[2]
    if step == "setup":
        setup(root)
        return
    repo = attach(root)
    import steps  # noqa: PLC0415  (the steps module sits next to this file)

    getattr(steps, step.replace("-", "_"))(root, repo, sys.argv[3:])


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
