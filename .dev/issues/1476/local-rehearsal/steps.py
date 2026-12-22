"""The steps of the local rehearsal, one function per driver step (see run.py).

Each step is its own process: a stop is the end of one process and a resume is a new one. Steps tagged REAL run
a stage script of the repository; steps tagged SIMULATED stand in for a person, a model or a GitHub write.
"""

from __future__ import annotations

import json
from pathlib import Path

from run import RELEASE, ROLES, TEST_SCRIPTS, log, sh  # noqa: E402

SLUG = "IronbellyOrg/IronClaude"
PR = 7
PR_URL = f"https://github.com/{SLUG}/pull/{PR}"
ROLE_ARGS = ["--development", "integration", "--staging", "staging", "--release", "master"]
STANDIN_READS = (["label", "list"], ["pr", "list"], ["pr", "view"], ["issue", "list"], ["issue", "view"], ["auth", "status"], ["repo", "view"])


# ---- small helpers -----------------------------------------------------------------------------------


def remember(root: Path, **kw) -> dict:
    path = root / "driver-state.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    data.update(kw)
    path.write_text(json.dumps(data), encoding="utf-8")
    return data


def recall(root: Path) -> dict:
    path = root / "driver-state.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def setenv(root: Path, repo, args: list[str]) -> None:
    """Persist one environment variable of the stand-ins (meta.json)."""
    path = root / "meta.json"
    meta = json.loads(path.read_text(encoding="utf-8"))
    meta["extra_env"][args[0]] = args[1]
    path.write_text(json.dumps(meta), encoding="utf-8")
    repo.extra_env[args[0]] = args[1]
    log(root, f"env of the stand-ins: {args[0]}={args[1]}")


def gh_calls(repo) -> list[list[str]]:
    return repo.gh.calls()


def gh_writes(repo) -> list[list[str]]:
    """Every stand-in gh call that is not a read."""
    out = []
    for c in gh_calls(repo):
        if c[:2] in STANDIN_READS:
            continue
        if c[0] == "api" and not {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"} & set(c):
            continue
        out.append(c)
    return out


def rule(root: Path, repo, args: list[str]) -> None:
    """Add one stand-in rule: `rule <regex> <json stdout>` (later rules win)."""
    repo.gh.on(args[0], stdout=json.loads(args[1]))
    log(root, f"rule taught to the stand-in gh: /{args[0]}/ -> {args[1]}")


def teach_world(root: Path, repo) -> None:
    """The reads every stage makes that the stand-in must answer (the facts of this world)."""
    for pattern, out in (
        (r"^auth status", ""),
        (r"^api user", "rehearsal-person"),
        (rf"^api repos/{SLUG}/issue-types", [{"name": "Task"}, {"name": "Test"}]),
        (r"^label list ", [{"name": "enhancement"}, {"name": "bug"}]),
        (rf"^api repos/{SLUG}/git/ref/heads/staging", ""),
        (r"^pr list .*--base master", []),
        (r"^pr list .*--base staging", []),
        (r"^pr list .*--search", []),  # the prep request lookup of release_prep.py: none open yet
    ):
        repo.gh.on(pattern, stdout=out)


def pr_row(repo, number: int, title: str, head: str, base: str, state="OPEN", review="", merge=None, head_oid=None) -> dict:
    return {
        "number": number,
        "state": state,
        "title": title,
        "headRefName": head,
        "baseRefName": base,
        "headRefOid": head_oid or repo.x,
        "url": f"https://github.com/{SLUG}/pull/{number}",
        "reviewDecision": review,
        "isDraft": False,
        "mergedAt": "2026-12-22T00:30:00Z" if state == "MERGED" else None,
        "mergedBy": {"login": "approver"} if state == "MERGED" else None,
        "mergeCommit": {"oid": merge} if merge else None,
        "commits": [{"oid": head_oid or repo.x}],
    }


def teach_prep_pr(root: Path, repo, **kw) -> None:
    d = recall(root)
    row = pr_row(repo, PR, d["prep_title"], d["branch"], ROLES.development, **kw)
    repo.gh.on(r"^pr list .*--base integration", stdout=[row])
    repo.gh.on(r"^pr list .*--search", stdout=[row])
    repo.gh.on(rf"^pr view {PR} ", stdout=row)


def tscript(name: str) -> list[str]:
    return ["bash", str(TEST_SCRIPTS / name)]


# ---- Task 2: the version pick, the prep checkout, the prep pull request step, the W1 wait ----------------


def prep(root: Path, repo, args: list[str]) -> None:
    teach_world(root, repo)
    cmd = (
        'folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && '
        'git worktree add -b "release-prep-$(date -u +%Y%m%d-%H%M%S)" "$folder" "origin/integration" && '
        'echo "FOLDER=$folder"'
    )
    res = sh(root, repo, "prep checkout (the command of the pipeline skill, Prep and its merge)", ["bash", "-c", cmd])
    folder = [ln for ln in res.stdout.splitlines() if ln.startswith("FOLDER=")][0].split("=", 1)[1]
    branch = sh(root, repo, "branch of the checkout", ["git", "-C", folder, "symbolic-ref", "--short", "HEAD"], kind="READ").stdout.strip()
    remember(root, folder=folder, branch=branch)
    # the version pick: the REAL scripts/release_prep.py of the tree, no version typed, in the prep checkout, BEFORE the prep commit
    pick = sh(
        root,
        repo,
        "version pick: scripts/release_prep.py propose (no version), in the prep checkout, before any prep commit",
        ["uv", "run", "--no-project", "python", "scripts/release_prep.py", "propose"],
        cwd=Path(folder),
    )
    line = [ln for ln in pick.stdout.splitlines() if ln.startswith("RELEASE_PREP")]
    assert line, "release_prep.py printed no RELEASE_PREP line (a failed read is not an empty result)"
    words = dict(w.split("=", 1) for w in line[-1].split() if "=" in w)
    proposed = words.get("version")
    log(root, f"\nVERSION PICK RESULT: {line[-1]}\nproposed version: {proposed}")
    assert " PROPOSED " in line[-1] and proposed, line[-1]
    remember(root, proposed=proposed, prep_title=f"chore(release): prepare {proposed}")
    # SIMULATED prep commit (a model writes it in the real run); the version in it must be the one proposed
    sh(root, repo, "SIMULATED prep stage: bring the prep commit into the checkout", ["git", "-C", folder, "merge", "--ff-only", "origin/fixture-prep-commit"], kind="SIMULATED")
    used = sh(root, repo, "version in the prep commit (pyproject.toml)", ["git", "-C", folder, "show", "HEAD:pyproject.toml"], kind="READ").stdout
    used_version = [ln.split('"')[1] for ln in used.splitlines() if ln.startswith("version")][0]
    log(root, f"\nVERSION CHECK: proposed {proposed} vs version used in the prep commit {used_version}: {'MATCH' if proposed == used_version else 'MISMATCH'}")
    print("version check:", proposed, used_version)
    assert proposed == used_version, "the proposal does not match the version the prep commit uses"
    remember(root, version=proposed)
    # SIMULATED: what /sc:pr-submit does to open the prep request (the one gh write)
    repo.gh.on(r"^pr create ", stdout=PR_URL)
    sh(root, repo, "SIMULATED /sc:pr-submit: open the prep pull request (the one gh write)", ["gh", "pr", "create", "--repo", SLUG, "--base", ROLES.development, "--head", branch, "--title", f"chore(release): prepare {proposed}", "--body", "rehearsal stand-in"], kind="SIMULATED")
    teach_prep_pr(root, repo)
    sh(root, repo, "release.sh state " + proposed, ["bash", str(RELEASE), "state", proposed])
    sh(root, repo, "W1: bounded wait (timeout 5) while the prep request is open", ["timeout", "5", "bash", str(RELEASE), "wait", proposed, "--pr", str(PR)], env={"RELEASE_WAIT_SECONDS": "1"})
    log(root, f"\n## W1 STOP: the bounded wait ended with exit 124 (still waiting), printed no CHECK wait line\nstand-in gh writes so far: {gh_writes(repo)}")
    print("gh writes:", gh_writes(repo))
    sh(root, repo, "worktree list", ["git", "worktree", "list"], kind="READ")


# ---- Task 3: resume at W1 (the resume table of the pipeline skill), the person steps, the prep merge --------

TABLE = (
    "DONE, parent open: Release to finish closeout",
    "MERGED, TAGGED or untagged_merge=: Release to finish publication or merge-back",
    "PR_OPEN for this candidate: Release to resume its request",
    "RECORD ok for this parent, version and staging head: Release now",
    "Open parent without valid GO: Testing with its X",
    "Merged prep without a parent or tag: Testing from the start",
    "Open prep: Prep merge wait only",
    "Prep checkout without a request: Prep in that checkout",
    "DONE, parent closed, pin outstanding: Coder pin only",
    "No unfinished work: Fresh prep",
)


def evidence(root: Path, repo) -> dict:
    """Rebuild progress as the Resume section says: fetch, prep requests in all states, worktrees, release.sh state, candidate lookup."""
    d = recall(root)
    version = d["version"]
    sh(root, repo, "resume: git fetch origin", ["git", "fetch", "-q", "origin"], kind="READ")
    prs = json.loads(sh(root, repo, "resume: prep pull requests, all states", ["gh", "pr", "list", "--repo", SLUG, "--state", "all", "--base", ROLES.development, "--json", "number,state,title,headRefName"], kind="READ").stdout)
    prs = [p for p in prs if p["title"] == d["prep_title"]]
    wt = sh(root, repo, "resume: git worktree list --porcelain", ["git", "worktree", "list", "--porcelain"], kind="READ").stdout
    checkouts = [ln.split("refs/heads/", 1)[1] for ln in wt.splitlines() if ln.startswith("branch refs/heads/release-prep-")]
    st = sh(root, repo, "resume: release.sh state " + version, ["bash", str(RELEASE), "state", version]).stdout
    word = [ln for ln in st.splitlines() if ln.startswith("CHECK state")]
    issues = json.loads(sh(root, repo, "resume: candidate lookup (open issues)", ["gh", "issue", "list", "--repo", SLUG, "--state", "open", "--json", "number,title,body,author"], kind="READ").stdout)
    cands = [i for i in issues if i["title"].startswith("[RELEASE TEST] candidate ")]
    return {"prep_prs": prs, "prep_checkouts": checkouts, "state_line": word[0] if word else "", "candidates": cands}


def pick_row(ev: dict) -> tuple[str, list[str]]:
    """The first applicable row of the table, and why each earlier row is false."""
    word = ev["state_line"]
    open_prep = [p for p in ev["prep_prs"] if p["state"] == "OPEN"]
    merged_prep = [p for p in ev["prep_prs"] if p["state"] == "MERGED"]
    tests = (
        ("word=DONE" in word, "state word is not DONE"),
        (any(w in word for w in ("word=MERGED", "word=TAGGED", "untagged_merge=")), "state word is not MERGED or TAGGED"),
        ("word=PR_OPEN" in word, "state word is not PR_OPEN"),
        (ev.get("record_ok", False), "no RECORD ok for the parent, version and staging head"),
        (bool(ev["candidates"]), "no open candidate parent issue"),
        (bool(merged_prep) and not ev["candidates"], "no merged prep without a parent"),
        (bool(open_prep), "no open prep request"),
        (bool(ev["prep_checkouts"]) and not ev["prep_prs"], "no prep checkout without a request"),
        (False, "no released version with outstanding pin work"),
    )
    why = []
    for (hit, reason), row in zip(tests, TABLE):
        if hit:
            return row, why
        why.append(f"row '{row.split(':')[0]}' is false: {reason}")
    return TABLE[-1], why


def decide(root: Path, repo, label: str) -> tuple[str, dict]:
    ev = evidence(root, repo)
    row, why = pick_row(ev)
    log(root, f"\n## {label}: the resume table\nevidence: {json.dumps(ev)}\nearlier rows false because:\n" + "\n".join("- " + w for w in why) + f"\nCHOSEN ROW: {row}")
    print(f"{label}: chosen row -> {row}")
    print("\n".join("  " + w for w in why))
    return row, ev


def resume_w1(root: Path, repo, args: list[str]) -> None:
    before = len(gh_writes(repo))
    row, ev = decide(root, repo, "W1 resume")
    after = len(gh_writes(repo))
    n_checkouts, n_prs = len(ev["prep_checkouts"]), len(ev["prep_prs"])
    log(root, f"\nNOTHING DONE TWICE (W1): gh writes before the resume {before}, after {after}; prep checkouts {n_checkouts}; prep requests {n_prs}")
    print("gh writes before/after:", before, after, "| checkouts:", n_checkouts, "| prep requests:", n_prs)
    assert row.startswith("Open prep"), row
    assert before == after == 1 and n_checkouts == 1 and n_prs == 1
    sh(root, repo, "W1 resume: wait again (timeout 5)", ["timeout", "5", "bash", str(RELEASE), "wait", recall(root)["version"], "--pr", str(PR)], env={"RELEASE_WAIT_SECONDS": "1"})


def person_approve(root: Path, repo, args: list[str]) -> None:
    teach_prep_pr(root, repo, review="APPROVED")
    log(root, "\n## [SIMULATED] PERSON STEP: the approver approves the prep request")
    sh(root, repo, "wait after the approval (the script merges nothing)", ["timeout", "10", "bash", str(RELEASE), "wait", recall(root)["version"], "--pr", str(PR)], env={"RELEASE_WAIT_SECONDS": "1"})


def person_merge(root: Path, repo, args: list[str]) -> None:
    d = recall(root)
    seed = repo.seed
    repo.git(seed, "fetch", "-q", "origin")
    repo.git(seed, "checkout", "-q", "-B", "tmp-merge", f"origin/{ROLES.development}")
    repo.git(seed, "merge", "--no-ff", "-q", "-m", f"Merge pull request #{PR} from {d['branch']}", repo.x)
    m = repo.git(seed, "rev-parse", "HEAD")
    repo.git(seed, "push", "-q", "origin", f"{m}:refs/heads/{ROLES.development}")
    remember(root, prep_merge=m)
    setenv(root, repo, ["FAKE_PREP_COMMIT", m])
    setenv(root, repo, ["FAKE_PREP_PR", str(PR)])
    teach_prep_pr(root, repo, state="MERGED", review="APPROVED", merge=m)
    log(root, f"\n## [SIMULATED] PERSON STEP: the approver merges the prep request; merge commit {m}")
    sh(root, repo, "wait after the merge", ["timeout", "10", "bash", str(RELEASE), "wait", d["version"], "--pr", str(PR)], env={"RELEASE_WAIT_SECONDS": "1"})
    clean = sh(root, repo, "checkout clean? (git status --porcelain)", ["git", "-C", d["folder"], "status", "--porcelain"], kind="READ").stdout.strip()
    assert clean == "", clean
    sh(root, repo, "remove the prep checkout (no force)", ["git", "worktree", "remove", d["folder"]])
    sh(root, repo, "worktree list after the merge", ["git", "worktree", "list"], kind="READ")
    sh(root, repo, "update the work clone", ["git", "pull", "-q", "--ff-only", "origin", ROLES.development], kind="READ")


def transport_proof(root: Path, repo, args: list[str]) -> None:
    """Evidence that git transport is local files only in the rehearsal environment."""
    log(root, f"\n## transport restriction: GIT_ALLOW_PROTOCOL={repo.env().get('GIT_ALLOW_PROTOCOL')!r}")
    for url in ("https://example.invalid/x.git", "ssh://git@example.invalid/x.git"):
        sh(root, repo, f"git ls-remote {url} (must be refused before any network use)", ["git", "ls-remote", url], kind="READ")
    sh(root, repo, "git ls-remote of the fork URL text resolves to the local bare origin, not to GitHub", ["git", "ls-remote", "--heads", "https://github.com/IronbellyOrg/IronClaude.git"], kind="READ")
    # a checkout made the way run-test.sh makes its test checkout (a shared clone whose origin is set to the fork URL text)
    probe = str(root / "tmp" / "probe-checkout")
    sh(root, repo, "probe checkout like run-test.sh: shared clone of the work clone", ["git", "clone", "-q", "--shared", "--no-checkout", str(repo.work), probe], kind="READ")
    sh(root, repo, "probe checkout: origin set to the fork URL text, as run-test.sh does", ["bash", "-c", f'git -C {probe} remote set-url origin "$(git remote get-url origin)" && git -C {probe} config --get remote.origin.url'], kind="READ")
    sh(root, repo, "probe checkout: what its origin really is (ls-remote goes to the local bare origin, push is local too)", ["git", "-C", probe, "ls-remote", "--heads", "origin"], kind="READ")
    sh(root, repo, "probe checkout: a real push attempt of a throwaway branch lands in the local bare origin", ["bash", "-c", f"git -C {probe} push origin HEAD:refs/heads/transport-proof-branch 2>&1 | tail -2; git --git-dir={repo.origin} branch --list transport-proof-branch; git --git-dir={repo.origin} branch -D transport-proof-branch"], kind="READ", allow_gap=True)


# ---- Task 4: the testing stage (preflight, the candidate parent, the promotion, W2) -------------------------

PROMO = 8


def testing_setup(root: Path, repo, args: list[str]) -> None:
    """Once per world: the settings helper stand-in (FakePrepare) and the CI poll stand-in, persisted into the env."""
    from tests.skills.release_testing_fakes import FakePrepare

    fp = FakePrepare(repo.bin_dir, root)
    for key, value in fp.env().items():
        setenv(root, repo, [key, value])
    m = recall(root)["prep_merge"]
    poll = root / "poll.sh"
    body = json.dumps({"pr": PROMO, "head_sha": m, "source": "ci", "state": "clean", "checks": [{"name": "unit", "state": "SUCCESS", "bucket": "pass", "link": "", "workflow": "Tests"}], "merge_state": {"mergeable": "MERGEABLE", "status": "CLEAN"}})
    poll.write_text(f"#!/bin/bash\nprintf '%s\\n' '{body}'\n", encoding="utf-8")
    poll.chmod(0o755)
    for key, value in (("RELEASE_TESTING_POLL_SCRIPT", str(poll)), ("RELEASE_TESTING_POLL_BOUND", "5"), ("RELEASE_TESTING_POLL_INTERVAL", "0.5")):
        setenv(root, repo, [key, value])
    log(root, "testing_setup: settings helper stand-in and CI poll stand-in installed (SIMULATED: no CI exists locally)")


def preflight(root: Path, repo, args: list[str]) -> None:
    teach_world(root, repo)
    sh(root, repo, "preflight.sh (Wave 0 and the prep check of Wave 1)", [*tscript("preflight.sh")])


def fileopen(root: Path, repo, args: list[str]) -> None:
    m = recall(root)["prep_merge"]
    res = sh(root, repo, "file-tests.sh open --tests fast (the candidate parent issue; one write)", [*tscript("file-tests.sh"), "open", "--commit", m, "--tests", "fast", *ROLE_ARGS])
    parent = [ln for ln in res.stdout.splitlines() if ln.startswith("PARENT ")][-1].split()[1]
    remember(root, parent=parent)
    log(root, f"\nPARENT ISSUE: #{parent}")


def teach_promo(root: Path, repo, state="OPEN", review="REVIEW_REQUIRED", merge=None) -> None:
    m = recall(root)["prep_merge"]
    d = recall(root)
    row = {"number": PROMO, "state": state, "url": f"https://github.com/{SLUG}/pull/{PROMO}"}
    repo.gh.on(r"^pr list .*--head promote-", stdout=[row])
    repo.gh.on(
        rf"^pr view {PROMO} ",
        stdout={"state": state, "headRefOid": m, "reviewDecision": review, "mergeCommit": {"oid": merge} if merge else None, "url": row["url"], "baseRefName": ROLES.staging},
    )


def promote_run(root: Path, repo, label: str) -> object:
    d = recall(root)
    m = d["prep_merge"]
    return sh(root, repo, label, [*tscript("promote.sh"), "run", "--parent", d["parent"], "--commit", m, *ROLE_ARGS])


def promote_open(root: Path, repo, args: list[str]) -> None:
    """promote.sh run to NEXT open_pr, the simulated /sc:pr-submit, promote.sh run to WAITING needs_approval (the W2 stop)."""
    teach_world(root, repo)
    first = promote_run(root, repo, "promote.sh run (bookmark, checkout, then NEXT open_pr)")
    assert "NEXT open_pr" in first.stdout, first.stdout
    repo.gh.on(r"^pr create ", stdout=f"https://github.com/{SLUG}/pull/{PROMO}")
    m = recall(root)["prep_merge"]
    sh(root, repo, "SIMULATED /sc:pr-submit: open the promotion pull request (the one gh write of this step)", ["gh", "pr", "create", "--repo", SLUG, "--base", ROLES.staging, "--head", f"promote-{m[:7]}", "--title", "promotion rehearsal", "--body", "rehearsal stand-in"], kind="SIMULATED")
    teach_promo(root, repo)
    second = promote_run(root, repo, "promote.sh run (W2: waits for the approval)")
    assert f"WAITING needs_approval pr={PROMO}" in second.stdout and second.returncode == 1, second.stdout
    log(root, f"\n## W2 STOP: promote.sh printed WAITING needs_approval pr={PROMO} and exited 1; no approval yet")
    print("gh writes:", gh_writes(repo))


def staging_head(repo) -> str:
    return repo.git(repo.origin, "rev-parse", f"refs/heads/{ROLES.staging}")


def promo_counts(root: Path, repo) -> dict:
    """What exists after a start: candidate parents, promotion branches on the bare origin, promotion requests, gh writes."""
    heads = repo.git(repo.origin, "for-each-ref", "--format=%(refname:short)", "refs/heads/promote-*").split()
    issues = json.loads(sh(root, repo, "count: open candidate parent issues", ["gh", "issue", "list", "--repo", SLUG, "--state", "open", "--json", "number,title"], kind="READ").stdout)
    parents = [i for i in issues if i["title"].startswith("[RELEASE TEST] candidate ")]
    creates = [c for c in gh_calls(repo) if c[:2] == ["issue", "create"] and "--title" in c and c[c.index("--title") + 1].startswith("[RELEASE TEST] candidate ")]
    promo_creates = [c for c in gh_calls(repo) if c[:2] == ["pr", "create"] and ROLES.staging in c]
    return {"candidate_parents_open": len(parents), "candidate_create_calls": len(creates), "promotion_branches": heads, "promotion_pr_create_calls": len(promo_creates), "gh_writes": len(gh_writes(repo))}


def resume_w2(root: Path, repo, args: list[str]) -> None:
    before = promo_counts(root, repo)
    d = recall(root)
    rc = sh(root, repo, "resume: record.sh check (valid GO for this parent, version and staging head?)", [*(["bash", str(TEST_SCRIPTS / "record.sh")]), "check", "--staging", ROLES.staging, "--repo", SLUG, "--head", staging_head(repo)])
    first = record_answer(rc)  # stops the step unless the answer is a valid record or the explicit absence answer
    log(root, f"\nRECORD LOOKUP ANSWER (a successful read): {first}")
    ev0 = evidence(root, repo)
    ev0["record_ok"] = first.startswith("RECORD ok")
    ev0["record_absent_confirmed"] = not ev0["record_ok"]
    row, why = pick_row(ev0)
    log(root, f"\n## W2 resume: the resume table\nrecord check: {rc.stdout.strip() or rc.stderr.strip()}\nevidence: {json.dumps(ev0)}\nearlier rows false because:\n" + "\n".join("- " + w for w in why) + f"\nCHOSEN ROW: {row}")
    print("W2 resume: chosen row ->", row)
    print("\n".join("  " + w for w in why))
    after = promo_counts(root, repo)
    log(root, f"\nNOTHING DONE TWICE (W2): before {before}\nafter {after}")
    print("before:", before, "\nafter: ", after)
    assert row.startswith("Open parent without valid GO"), row
    assert before == after, "a count changed during the resume"
    assert after["candidate_parents_open"] == 1 and len(after["promotion_branches"]) == 1 and after["promotion_pr_create_calls"] == 1
    # the resumed testing stage runs promote.sh again with the same X (still waiting)
    promote_run(root, repo, "W2 resume: promote.sh run again (still waiting for the approval)")
    assert promo_counts(root, repo) == before


def person_approve_promotion(root: Path, repo, args: list[str]) -> None:
    teach_promo(root, repo, review="APPROVED")
    log(root, "\n## [SIMULATED] PERSON STEP: the approver approves the promotion pull request")


def promote_finish(root: Path, repo, args: list[str]) -> None:
    """The approval has been given: promote.sh run again; the SCRIPT merges (a real merge commit lands on the bare staging branch)."""
    d = recall(root)
    m = d["prep_merge"]
    merge = repo.make_merge(second=m)
    remember(root, promo_merge=merge)
    call = rf"^pr merge {PROMO} "
    repo.gh.on(call, stdout="", run=repo.land_commands(merge))
    repo.gh.on(
        rf"^pr view {PROMO} ",
        stdout={"state": "MERGED", "headRefOid": m, "reviewDecision": "APPROVED", "mergeCommit": {"oid": merge}, "url": f"https://github.com/{SLUG}/pull/{PROMO}", "baseRefName": ROLES.staging},
        after=call,
    )
    res = promote_run(root, repo, "promote.sh run (approved: the script merges the pull request, pinned to the head)")
    assert res.stdout.strip().splitlines()[-1].startswith("PROMOTED commit="), res.stdout
    merges = [c for c in gh_calls(repo) if c[:2] == ["pr", "merge"]]
    log(root, f"\nSCRIPT MERGES: gh pr merge calls {merges}")
    print("gh pr merge calls:", merges)
    assert len(merges) == 1
    # what GitHub says after the merge: the promotion request is merged, by the person of the run
    row = {"number": PROMO, "state": "MERGED", "url": f"https://github.com/{SLUG}/pull/{PROMO}", "author": {"login": "rehearsal-person"}, "mergeCommit": {"oid": merge}, "headRefName": f"promote-{m[:7]}"}
    repo.gh.on(r"^pr list .*--head promote-", stdout=[row], after=call)
    # the live staging head the evidence is tied to is now the merge commit (the sha read of the ref)
    repo.gh.on(rf"^api repos/{SLUG}/git/ref/heads/staging .*(-q|--jq)", stdout=merge)


# ---- Task 4 (end): the row issues and the scripted tests -----------------------------------------------------


def rows(root: Path, repo, args: list[str]) -> None:
    d = recall(root)
    res = sh(root, repo, "file-tests.sh rows (one issue per row of the fast catalogue)", [*tscript("file-tests.sh"), "rows", "--parent", d["parent"], "--commit", d["prep_merge"], *ROLE_ARGS], timeout=300)
    filed = [ln for ln in res.stdout.splitlines() if ln.startswith(("FILED", "EXISTS"))]
    remember(root, rows=[ln.split()[1] for ln in filed])
    log(root, f"\nROW ISSUES: {len(filed)} ({[ln.split()[1] for ln in filed][:12]}...)")
    print("row issues:", len(filed))


def run_plan(root: Path, repo, args: list[str]) -> None:
    d = recall(root)
    for row in args:
        sh(root, repo, f"run-test.sh plan --row {row}", [*tscript("run-test.sh"), "plan", "--row", row, "--commit", d["promo_merge"], "--staging", ROLES.staging], allow_gap=True)


def run_row(root: Path, repo, args: list[str]) -> None:
    """run-test.sh run for one cross-cutting row; the gh read of C1 (a CI run) is a SIMULATED answer, no CI exists locally."""
    row = args[0]
    d = recall(root)
    ev_dir = root / "evidence"
    ev_dir.mkdir(exist_ok=True)
    f = ev_dir / f"{row}.md"
    if row == "C1":
        repo.gh.on(r"^run list .*--workflow Tests", stdout=[{"databaseId": 1, "status": "completed", "conclusion": "success"}])
        log(root, "\n[SIMULATED] stand-in answer: the Tests workflow run of the staging commit concluded success (no CI exists locally)")
    res = sh(root, repo, f"run-test.sh run --row {row} (REAL script; its blocks run here)", [*tscript("run-test.sh"), "run", "--row", row, "--commit", d["promo_merge"], "--staging", ROLES.staging, "--file", str(f)], timeout=300)
    print(f.read_text(encoding="utf-8") if f.exists() else "no evidence file")


def judge_and_record(root: Path, repo, args: list[str]) -> None:
    """SIMULATED session judgement: compare the output of C1 with its expected result (exit=0), set PASS, then the REAL record.sh posts it."""
    row = args[0]
    d = recall(root)
    ev = root / "evidence" / f"{row}.md"
    out = (root / "evidence" / f"{row}.md.out" / "row-001.out").read_text(encoding="utf-8")
    verdict = "PASS" if "conclusion=success" in out and out.strip().endswith("exit=0") else "FAIL"
    final = root / "evidence" / f"{row}.final.md"
    final.write_text(ev.read_text(encoding="utf-8").replace("{{VERDICT}}", verdict), encoding="utf-8")
    log(root, f"\n## [SIMULATED] session judgement of row {row}: output {out.strip()!r} against the expected result 'exit=0' -> {verdict}")
    sh(root, repo, f"record.sh result --row {row}", [*tscript("record.sh"), "result", "--row", row, "--file", str(final), "--commit", d["promo_merge"], *ROLE_ARGS])


def build_record(root: Path, repo, args: list[str]) -> None:
    d = recall(root)
    sh(root, repo, "record.sh build (the evidence read into the record and the verdict)", [*tscript("record.sh"), "build", "--parent", d["parent"], "--commit", d["prep_merge"], *ROLE_ARGS], allow_gap=True)


def checkout_origin(root: Path, repo, args: list[str]) -> None:
    """Where do the test checkouts of run-test.sh point? (they must be local)"""
    import glob

    for path in sorted(glob.glob(str(root / "tmp" / "*"))):
        if (Path(path) / ".git").exists():
            sh(root, repo, f"origin of {path}", ["git", "-C", path, "config", "--get", "remote.origin.url"], kind="READ", allow_gap=True)


# ---- full local coverage of the rows: checks, plans, negative tests, and the rows that run offline in the real checkout ----

ALL_ROWS = ("C1", "U1", "U2", "U3", "A1", "A2", "A3", "A4", "A5", "A6")


def _verdict_line(sh_result) -> str:
    return (sh_result.stdout.strip().splitlines() or [""])[0]


def expect_refusal(res, token: str) -> None:
    """An expected refusal counts only as the exact documented answer: first stdout line `REFUSE <token>: ...` and exit 1."""
    first = _verdict_line(res)
    assert res.returncode == 1 and first.startswith(f"REFUSE {token}:"), (token, res.returncode, first)


def promote_check(root: Path, repo, args: list[str]) -> None:
    """promote.sh check of the candidate (REAL), and two EXPECTED REFUSALS (negative tests, not coverage)."""
    m = recall(root)["prep_merge"]
    ok = sh(root, repo, "promote.sh check --commit <candidate> (the six checks)", [*tscript("promote.sh"), "check", "--commit", m, *ROLE_ARGS])
    assert ok.stdout.startswith("CHECK_OK"), ok.stdout
    neg = sh(root, repo, "NEGATIVE TEST (expected refusal, not coverage): promote.sh check of a commit that is already on the staging branch", [*tscript("promote.sh"), "check", "--commit", repo.base, *ROLE_ARGS])
    log(root, f"\nEXPECTED REFUSAL (negative test): {_verdict_line(neg)}  exit={neg.returncode}")
    expect_refusal(neg, "already_on_staging")


def promote_check_after(root: Path, repo, args: list[str]) -> None:
    m = recall(root)["prep_merge"]
    neg = sh(root, repo, "NEGATIVE TEST (expected refusal, not coverage): promote.sh check again after the promotion", [*tscript("promote.sh"), "check", "--commit", m, *ROLE_ARGS])
    log(root, f"\nEXPECTED REFUSAL (negative test): {_verdict_line(neg)}  exit={neg.returncode}")
    expect_refusal(neg, "already_on_staging")


def run_plans(root: Path, repo, args: list[str]) -> None:
    """run-test.sh plan for every row of the fast catalogue and the group example G04 (it runs nothing)."""
    d = recall(root)
    head = d["promo_merge"]
    summary = {}
    for row in (*ALL_ROWS, "G04"):
        res = sh(root, repo, f"run-test.sh plan --row {row} --baseline v6.1.0", [*tscript("run-test.sh"), "plan", "--row", row, "--commit", head, "--staging", ROLES.staging, "--baseline", "v6.1.0"], allow_gap=True)
        summary[row] = _verdict_line(res)
    neg = sh(root, repo, "NEGATIVE TEST (expected refusal, not coverage): plan of A1 without --baseline", [*tscript("run-test.sh"), "plan", "--row", "A1", "--commit", head, "--staging", ROLES.staging], allow_gap=True)
    log(root, f"\nEXPECTED REFUSAL (negative test): {_verdict_line(neg)}  exit={neg.returncode}\nPLAN SUMMARY: {json.dumps(summary)}")
    expect_refusal(neg, "need_baseline")


def negative_record(root: Path, repo, args: list[str]) -> None:
    """record.sh result refusals (EXPECTED, nothing posted): evidence for the candidate instead of the staging head, and a stale head."""
    d = recall(root)
    before = len([c for c in gh_calls(repo) if c[:2] == ["issue", "comment"]])
    final = (root / "evidence" / "C1.final.md").read_text(encoding="utf-8")
    head, cand = d["promo_merge"], d["prep_merge"]
    wrong = root / "evidence" / "C1.final.md"
    r1 = sh(root, repo, "NEGATIVE TEST (expected refusal, not coverage): record.sh result with --commit the candidate while the evidence names the staging head (the mistake of the first development run)", [*tscript("record.sh"), "result", "--row", "C1", "--file", str(wrong), "--commit", cand, *ROLE_ARGS])
    expect_refusal(r1, "bad_form")
    stale = root / "evidence" / "C1.stale-head.md"
    stale.write_text(final.replace(head, repo.base), encoding="utf-8")
    r2 = sh(root, repo, "NEGATIVE TEST (expected refusal, not coverage): record.sh result with evidence for an old staging head", [*tscript("record.sh"), "result", "--row", "C1", "--file", str(stale), "--commit", repo.base, *ROLE_ARGS])
    after = len([c for c in gh_calls(repo) if c[:2] == ["issue", "comment"]])
    log(root, f"\nEXPECTED REFUSALS (negative tests): [{_verdict_line(r1)}] [{_verdict_line(r2)}]; issue comments before {before}, after {after} (nothing posted)")
    expect_refusal(r2, "stale_head")
    assert before == after, (before, after)


def real_checkout_rows(root: Path, repo, args: list[str]) -> None:
    """The rows that run offline, in the REAL checkout of this repository: A6 through run-test.sh, and the offline Tier B block of the group row G04.

    The environment has no fakes: git transport is local files only and uv is offline (cached dependencies only).
    These results are NOT posted to the stand-in record: the stand-in world's staging head is another commit.
    """
    import os
    import subprocess

    from run import REPO

    env = {**os.environ, "GIT_ALLOW_PROTOCOL": "file", "UV_OFFLINE": "1"}
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, env=env, capture_output=True, text=True).stdout.strip()
    ev = root / "evidence-real"
    ev.mkdir(exist_ok=True)

    def run(label: str, argv: list[str], timeout: int = 600):
        began = __import__("time").time()
        res = subprocess.run(argv, cwd=REPO, env=env, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        log(root, f"\n## [REAL, real checkout, offline] {label}  ({__import__('time').time() - began:.1f}s)\n$ {' '.join(argv)}\nexit={res.returncode}\n```\n{res.stdout.rstrip()[-1800:]}\n```" + (f"\nstderr:\n```\n{res.stderr.rstrip()[-600:]}\n```" if res.stderr.strip() else ""))
        print(f"--- {label}: exit={res.returncode}")
        return res

    f = ev / "A6.md"
    run("run-test.sh run --row A6", ["bash", str(TEST_SCRIPTS / "run-test.sh"), "run", "--row", "A6", "--commit", head, "--staging", ROLES.staging, "--file", str(f)])
    out = (ev / "A6.md.out" / "row-001.out").read_text(encoding="utf-8")
    passed = "checkout at head exit=0" in out and out.strip().endswith("exit=0") and " passed" in out
    log(root, f"\n## [SIMULATED session judgement] A6 against its expected result ('checkout at head exit=0' and 'exit=0'): {'PASS' if passed else 'FAIL'}\n{out.strip().splitlines()[-2]}")
    print("A6:", "PASS" if passed else "FAIL")
    assert passed
    # G04 Tier B (offline): the three blocks, as written in the step file; Tier A needs the installed candidate and is not run
    b1 = run("G04 Tier B: full clone", ["bash", "-c", '[ "$(git rev-parse --is-shallow-repository)" = false ]; echo "full clone exit=$?"'])
    b2 = run("G04 Tier B: not root", ["bash", "-c", '[ "$(id -u)" != 0 ]; echo "not root exit=$?"'])
    b3 = run("G04 Tier B: the backtest tests that CI skips", ["uv", "run", "pytest", "tests/troubleshoot/backtest", "-q", "-rs"], timeout=900)
    ok = "full clone exit=0" in b1.stdout and "not root exit=0" in b2.stdout and b3.returncode == 0
    log(root, f"\nG04 Tier B result: {'PASS' if ok else 'FAIL'} ({b3.stdout.strip().splitlines()[-1]}). Tier A of G04 (skill files of the installed candidate) and Step 3 (a session) are NOT run.")
    assert ok


def install_rows_dry(root: Path, repo, args: list[str]) -> None:
    """The install rows U1 to U3 and A1 to A4 cannot run offline: show their dry-run plan (no network) and the line that needs the package index."""
    import os
    import subprocess

    from run import REPO

    env = {**os.environ, "GIT_ALLOW_PROTOCOL": "file", "UV_OFFLINE": "1"}
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, env=env, capture_output=True, text=True).stdout.strip()
    for scen in ("U1", "U2", "U3", "A1", "A2", "A3", "A4"):
        argv = ["bash", "docs/testing/release/e2e-install.sh", "--scenario", scen, "--candidate", head, "--dry-run"]
        if scen in ("U2", "U3", "A1", "A2", "A3", "A4"):
            argv += ["--baseline", "v6.5.0"]
        row_env = env
        if scen == "A4":  # A4 needs the two FAKE values (36 characters each) in the caller's environment; they are made up and never real
            row_env = {**env, "GH_TOKEN": "ghp_" + "q" * 32, "ANTHROPIC_API_KEY": "sk-ant-" + "q" * 29}
        res = subprocess.run(argv, cwd=REPO, env=row_env, capture_output=True, text=True, timeout=300, stdin=subprocess.DEVNULL)
        pipx = [ln for ln in res.stdout.splitlines() if "pipx install" in ln][:2]
        result = [ln for ln in res.stdout.splitlines() if ln.startswith("RESULT")]
        log(root, f"\n## [REAL, dry run, offline] e2e-install.sh --scenario {scen} --dry-run\nexit={res.returncode}; first package install step of the plan: {pipx[:1]}; result lines: {result}\nBLOCKER: the real run installs the candidate with `pipx install` (docs/testing/release/e2e-install.sh:275, function install_from), which resolves dependencies from the package index; offline there is no index and no wheelhouse, the script has no offline option, and `env -i` removes any offline pip setting. Not run, no pass claimed.")
        print(scen, "dry-run exit", res.returncode, "|", (pipx[:1] or ["no pipx line"])[0][:120])


def record_answer(rc) -> str:
    """The one answer the W2 resume accepts from `record.sh check`: a valid record, or the explicit absence answer.

    `RECORD refuse why=none` is the script saying that it read the comments and found no record. Anything else stops
    the step before a table row is chosen: `RECORD refuse why=unreadable` (the comments could not be read), the other
    refusals (a record exists but is not valid for this head), an empty answer, or an unexpected line.
    """
    import re

    # the documented answers of `record.sh check` (record.sh header): one stdout line, with its exit code
    lines = rc.stdout.strip().splitlines()
    first = lines[0] if len(lines) == 1 else ""
    if rc.returncode == 0 and re.fullmatch(r"RECORD ok commit=[0-9a-f]{7,40} version=\S+ parent=\d+", first):
        return first
    if rc.returncode == 1 and first == "RECORD refuse why=none":
        return first
    raise SystemExit(f"STOP: unexpected answer of the record lookup, no table row is chosen: {rc.stdout.strip()[:160]!r} (exit {rc.returncode}, stderr {rc.stderr.strip()[:120]!r}); only `RECORD ok commit=<sha> version=<v> parent=<n>` with exit 0 or exactly `RECORD refuse why=none` with exit 1 is accepted")


def w2_failed_lookup(root: Path, repo, args: list[str]) -> None:
    """NEGATIVE TEST (expected stop, not coverage): the comments read fails, and the W2 resume stops before it selects a row."""
    setenv(root, repo, ["REHEARSAL_FAIL_COMMENTS", "1"])
    log(root, "\n## NEGATIVE TEST (expected stop, not coverage): the comments of the parent cannot be read (failure injected in the stand-in gh)")
    mark = len((root / "log.md").read_text(encoding="utf-8"))
    stopped, message = False, ""
    try:
        resume_w2(root, repo, [])
    except SystemExit as exc:
        stopped, message = True, str(exc)
    finally:
        setenv(root, repo, ["REHEARSAL_FAIL_COMMENTS", ""])
    tail = (root / "log.md").read_text(encoding="utf-8")[mark:]
    chose = "CHOSEN ROW" in tail
    log(root, f"\nEXPECTED STOP: the W2 resume stopped = {stopped} before a row was chosen (a CHOSEN ROW line in this step: {chose})\nmessage: {message}")
    print("stopped:", stopped, "| row chosen:", chose, "|", message[:200])
    assert stopped and not chose and "why=unreadable" in message, (stopped, chose, message)
