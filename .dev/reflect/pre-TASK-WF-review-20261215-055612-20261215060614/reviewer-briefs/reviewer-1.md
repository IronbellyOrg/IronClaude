## T1 card excerpt

```yaml
card_version: "1"
mode: pre
tier: 1
claim_class: static_defect        # every claim below is about text of the plan and the spec, checkable by Read
evidence_class: source_static
confidence_self_reported: 0.86    # signal only; to be re-graded blind
subject: "Plan .dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md (18 tasks, 6 phases) against its spec .dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md (the conformance review of --frozen-head and the branch-names and staging set-up)"

findings:
  - id: R1
    severity: medium
    claim: "The plan maps each of the 17 findings to a task by exact id. CR-01 is in Tasks 1, 2, 16 and 18; CR-02 in Tasks 11, 12, 13, 16 and 18; CR-12 in Tasks 1, 3 and 18."
    cite: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md:30,51,71,201,213,228,274,306"
  - id: R2
    severity: medium
    claim: "Tasks 14 and 15 are outward writes: Task 14 files a GitHub issue and Task 15 posts a comment on issue 1379. The Constraints say nothing was created for OI-1, but they do not state that these two writes are the only ones."
    cite: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md:249-275"
  - id: R3
    severity: low
    claim: "Task 9 holds a conditional ('if --no-remediation-offer is not declared ...'). The flag is declared at src/superclaude/commands/auggie-review.md lines 8 and 54, so the branch is dead and could be removed."
    cite: "src/superclaude/commands/auggie-review.md:8,54"
  - id: R4
    severity: medium
    claim: "The ordering protects shared files: Tasks 2, 3, 5 and 14 all edit docs/developer-guide/branch-protection.md and are ordered by number, but Task 5 lists only Task 4 as its dependency, so the order relies on the executor running tasks in number order."
    cite: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md:99-103"
  - id: R5
    severity: medium
    claim: "Regression risk is concentrated in four changes: gh_read has 23 callers in scripts/staging_parity.py (Task 4); rebuild_state has 50 callers (Task 11); fsm._effective_ordinal feeds run_skill and _run_fallback (Task 12); the pr-submit SKILL.md Wave 4 and Wave 6b edits are held by pins in tests/pr_submit/test_static_grep.py (Tasks 8 and 9). Each task names its dependents and runs the folder that holds them."
    cite: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/artifacts/codegraph-grounding.md:45-52"
  - id: R6
    severity: low
    claim: "The plan makes no mirror task for plugins/superclaude: the pr-submit skill and command have no plugin copy (ls of plugins/superclaude/skills/sc-pr-submit-protocol fails), so make sync-dev and make verify-sync in Task 13 are enough."
    cite: "Makefile:110,176"
  - id: R7
    severity: medium
    claim: "Two review findings are only half repaired in the repository by design: CR-01's identity-design copy and issue 1268 body, and CR-10's release-testing design sentence live on branches other than integration. Task 16 hands the patch text to their owners and Task 18 marks those halves OWNER-GATED."
    cite: ".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md:276-289"

risk_register:
  - "R5 above: four blast-radius concentrations, each with named dependents and a folder-level test run."
  - "CR-02 reverses a line of issue 1276 ('No new state or rebase guard is needed'); the plan records it as an answered point and hands the reversal note to the owner (Task 16)."
  - "No live model run of a frozen pull request exists; the plan says the reference-model tests are not proof of one (Task 12 acceptance, Task 17)."

```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T05:56:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names projectPath=/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names

### scripts/staging_parity.py:65-90

```python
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
    return _status(done.stdout), _json(done.stdout)


def _status(text: str) -> int:
    match = re.match(r"HTTP/\S+ (\d{3})", text)
    return int(match.group(1)) if match else 0


def _json(text: str) -> Any:
    parts = re.split(r"\r?\n\r?\n", text, maxsplit=1)
    try:
        return json.loads(parts[1]) if len(parts) == 2 else None
    except ValueError:
        return None

```

### scripts/staging_parity.py:531-557

```python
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
    status, _ = gh_read(f"orgs/{ORG}/actions/secrets")
    if status in (401, 403, 404):
        return NEEDS_ADMIN, f"organization secrets: HTTP {status}"
    if status != 200:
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
```

### scripts/staging_parity.py:576-581

```python
def _check_names(sha: str) -> tuple[int, set[str]]:
    status, data = gh_read(f"{API}/commits/{sha}/check-runs?per_page=100")
    runs = (data or {}).get("check_runs") if isinstance(data, dict) else None
    if status != 200 or not isinstance(runs, list):
        return status, set()
    return 200, {r.get("name", "") for r in runs}
```

### scripts/staging_parity.py:602-655

```python
def ci_checks(c: Ctx):
    if c.pr is None:
        return NEEDS_PR, "give --pr N, the proof pull request"
    status, pull = gh_read(f"{API}/pulls/{c.pr}")
    if status != 200 or not isinstance(pull, dict):
        return _bad(status, f"pull request {c.pr} unreadable")
    sha, base = pull["head"]["sha"], pull["base"]["ref"]
    if base != c.stg:
        return FAIL, f"pull request {c.pr} targets {base}, not {c.stg}"
    status, got = _check_names(sha)
    if status != 200:
        return _bad(status, "check runs of the proof head unreadable")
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
    status, want = _check_names(merged["head"]["sha"])
    if status != 200:
        return _bad(status, "check runs of the latest merged pull request unreadable")
    lacking = sorted(want - got)
    status, names = _workflow_names(c.stg)
    if status != 200:
        return _bad(status, f"workflow names on {c.stg} unreadable")
    status, runs = gh_read(f"{API}/actions/runs?head_sha={sha}&per_page=100")
    ran = (
        {r.get("name") for r in (runs or {}).get("workflow_runs", [])}
        if status == 200
        else set()
    )
    silent = sorted(set(names) - ran)
    if lacking or silent:
        return FAIL, f"missing check names {lacking}; workflows with no run {silent}"
    return (
        PASS,
        f"{len(got)} checks, the same names as the latest merged pull request; every workflow ran",
    )
```

### src/superclaude/pr_submit/run_log.py:219-240

```python
        state = {
            "pr_number": self.pr_number,
            "state": None,
            "round_counter": 0,
            "push_count": 0,
            "reply_count": 0,
            # V1.1 (addendum §6.3): re-trigger count (INV-R1) and the monotone-min
            # effective_max_rounds clamp (INV-R3; None = never clamped).
            "rereview_request_count": 0,
            "effective_max_rounds": None,
            "silence_rerequested_at": None,
            "absent_reviewers": [],
            "last_event_id": 0,
            **{s: [] for s in IDEMPOTENCY_SETS},
            # Issue #305 (design section 6.3): push kinds and conflict cycles.
            "sync_push_count": 0,
            "conflict_cycles": [],
            "open_conflict_cycle": None,
            "push_rejected": False,
            # Issue #375: the folded merge-guard record (None until a guard event).
            "draft_guard": None,
        }
```

### src/superclaude/pr_submit/run_log.py:282-293

```python
            elif (
                et == EventType.MAX_ROUNDS_CLAMPED.value
                and ev.get("effective_max_rounds") is not None
            ):
                # IDIOM C (monotone-min fold) — INV-R3: one-way non-increasing clamp.
                # A later higher value never raises the rebuilt value; None means
                # never-clamped, so the first clamp seeds it.
                prev = state["effective_max_rounds"]
                clamp = ev["effective_max_rounds"]
                state["effective_max_rounds"] = (
                    clamp if prev is None else min(prev, clamp)
                )
```

### src/superclaude/pr_submit/fsm.py:1018-1033

```python
    # `--frozen-head` (issue 1276): the requested ordinal is capped at 1 wherever it is
    # read (see `_effective_ordinal`) and the proposal is the frozen report.
    frozen_head: bool = False


def _effective_ordinal(config: RunConfig) -> int:
    """The ordinal the gates compare: the requested one, capped when the head is frozen."""
    if config.frozen_head:
        return min(config.monitor_ordinal, FROZEN_HEAD_MAX_MONITOR)
    return config.monitor_ordinal


def _proposal(config: RunConfig) -> str:
    """What the L1 ceiling reports: the fix prompt, or the frozen report."""
    return FROZEN_HEAD_REPORT if config.frozen_head else PROPOSE_PROMPT

```

### src/superclaude/pr_submit/fsm.py:1087-1113

```python
    ordinal = _effective_ordinal(config)
    fallback_findings = list(config.fallback_findings)
    result.findings = fallback_findings

    # needs_human_decision pre-gate (FR-4.4 / EC-7) — mirror the main loop, which gates
    # on the full cycle_findings BEFORE verify. A human-decision finding HALTs regardless
    # of verification status AND before the no-verified→TERMINAL_CLEAN path below;
    # otherwise an unverified human-decision fallback finding would be silently auto-
    # defaulted to clean (a needs_human_decision item must HALT, never auto-default).
    if ordinal >= 3 and any(f.needs_human_decision for f in fallback_findings):
        result.state = MonitorState.HALT_HUMAN
        return

    # verify-before-remediate (FR-9.4): fallback findings are NOT trusted verbatim.
    verified = [f for f in fallback_findings if config.verify(f)]
    if not verified:
        # Nothing grounded to remediate → the fallback converges clean.
        result.fallback_round_counter += 1
        result.state = MonitorState.TERMINAL_CLEAN
        result.summary_posted = True
        return

    if not gate_edit(ordinal):
        result.state = MonitorState.PROPOSED
        result.applied_edits = 0
        result.proposal = _proposal(config)
        return
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:242-242

```markdown
| `--frozen-head` | No (default off, takes no value) | The PR head must not change. It applies before Wave 0: the requested `--monitor` is capped at 1 and `--conflict-max-tier` is forced to 0, and the Wave 0 plan gate is skipped (see the Wave 0 frozen head bullet). The run never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state, and its end report says the head is frozen. Type it again with `--resume`: nothing in the run log records it. `--monitor 0` stays 0 (its create path is unchanged). |
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:315-315

```markdown
Wave 6b: (L3) decline → auggie fallback           ← loads refs/auggie-fallback.md (S5b, strict-once)
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:328-328

```markdown
- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets above run):** when the flag is set, cap the requested ordinal at 1 and force `--conflict-max-tier` to 0 first (level 0 stays 0), and use those clamped values for every ordinal and conflict-tier test in this skill and its refs. The plan gate bullet above is skipped, because the commits of a promotion were gated when they entered the development branch (item PS-1b of the design, separable); without this skip a refusal would stop the run with `plan_gate_refused` for a person to decide. At the clamped level 1 the run arms, polls both reviewers, classifies, verifies, diagnoses with `/sc:troubleshoot` and reports. It waits for CI only when the review outcome arms Wave 8 (`should_arm_ci_wait`), so a run that ends `proposed` with verified findings does not wait for CI. A requested `--monitor 0` stays 0: it opens the PR and returns, with no arming, polling or CI wait. The run makes no edit, commit, push, reply, resolve, re-trigger, draft change or conflict merge. Its end report says the head is frozen and the fixes belong in a separate pull request or a new commit on the source branch; it replaces the level-1 "fix these? y/n" offer of Wave 4, and the findings stay in the run log (`finding_verified`, `route_decision`). When Augment declines a very large pull request, the Wave 6b fallback review may still run at the clamped level and post one review comment; the head does not change, and this run does not act on any remediation offer that review prints. Type `--frozen-head` again with `--resume`.
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:334-334

```markdown
- **Wave 4:** load `refs/troubleshoot-dispatch.md`; for VERIFIED findings only, `> Skill sc:troubleshoot-protocol` for diagnosis, once per dedup group with every verified member's body in the seed and each body naming its reviewer; the group gets one diagnosis and one set of edits (no double fix), and `fix_applied` is recorded for **every** member's `fix_key`. **At L1 (G-edit `ordinal < 2`): PROPOSE "fix these? y/n" and apply NO edits.** At L2+ the skill applies the diagnosed edits ITSELF in the working tree (troubleshoot does NOT auto-apply — `sc:pr-submit` owns edit application in `S3_FIXING`). Before the cycle's first edit, record the operator's pending files (`git status --porcelain=v1 -z --untracked-files=all`: every modified, staged and untracked file, both sides of a rename) as `OPERATOR_PENDING`; the Wave 6 fix commit refuses any of them. Before the cycle's first edit, also run the impact warning of `refs/troubleshoot-dispatch.md` ("Impact warning before a fix").
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338-338

```markdown
- **Wave 6b (L2+ decline fallback, FR-9/FR-10):** load `refs/auggie-fallback.md`. When the classifier returns `declined` (an Augment "abnormally large" decline observed at the initial S2 poll OR the S5 re-trigger poll), append a **`decline_detected`** run-log event, then engage the single-shot fallback: gate **strict-once** on the durable `auggie_review_invoked` idempotency record (comment-independent, survives resume — INV-R2; on engage, append an **`auggie_fallback_invoked{pr_number}`** event, the producer folded into that set), clamp the effective budget `effective_max_rounds := min(effective_max_rounds, 1)` (the `clamp_max_rounds` helper, recorded once via the **`max_rounds_clamped{effective_max_rounds}`** event — INV-R3 monotone-min fold), then invoke `> Skill sc:auggie-review-protocol --depth quick --remediation-offer` and re-enter Waves 2-6 ONCE under the clamp, with the fallback's findings plus any merged Codex `findings` of the same round (verify-before-remediate still applies — fallback findings are NOT trusted verbatim, FR-9.4). At L2 this can apply and validate local fixes but still halts before push/reply per Wave 5; only L3 performs push, reply, resolve, and re-trigger side effects. NO second invoke, NO second re-trigger (for either reviewer), NO loop-back; `push_count <= max_rounds + 1` for the whole run. This is `sc:pr-submit` invoking its OWN review — do **NOT** "take the App's bait" by treating the App's `augment review` decline comment as our operator re-trigger. (`--depth quick` here targets `/sc:auggie-review` — a review, no `--fix` — so it does NOT conflict with the severity-routing STOP on `--depth quick --fix`.)
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:376-376

```markdown
- With `--frozen-head`, at any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head.
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:387-387

```markdown
| Behind base branch (create path at L1+, or `--pr`) | Tier 0 report ("<N> commits behind"); no rebase, no halt. At L0 the create path still rebases. |
```

### docs/developer-guide/branch-protection.md:93-93

```markdown
| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account) and run R6 again | the owner, only if needed | only the vendor settings, and those need the app owner |
```

### docs/developer-guide/branch-protection.md:129-129

```markdown
Open and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. The body must hold the exact heading line `## Generator-Constraint Considered` followed by one sentence (for example "Proof pull request only: the comment line changes no behaviour"), because the proof commit touches a gate file and the Contract workflow fails a body without that heading; a red Contract check from a missing heading is a defect of the proof, not a result. Cut the head branch from the staging tip with one trivial commit: append the comment line `# staging-setup proof, do not merge` to `src/superclaude/cli/swarm/merge.py` (it matches the Boundary Guards path filter) and to `src/superclaude/cli/pipeline/gates.py` (it matches the Contract workflow's `**/gates.py` filter). The pull request cannot merge without a code-owner approval or the admin bypass; nobody gives or uses either, and the agent never merges. If `--monitor 3` proposes a fix for a comment line, stop the run and record why.
```

### tests/pr_submit/test_static_grep.py:900-927

```python
def test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped():
    """Issue 1276 (item PS-1b): the new Wave 0 bullet says the clamp applies before any
    wave and that the plan gate is skipped when the head is frozen."""
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    bullets = [
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 frozen head")
    ]
    assert len(bullets) == 1
    bullet = bullets[0]
    assert "`--frozen-head`" in bullet
    assert "the clamp applies before any wave" in bullet
    assert (
        "cap the requested ordinal at 1 and force `--conflict-max-tier` to 0" in bullet
    )
    assert "The plan gate bullet above is skipped" in bullet
    assert "`plan_gate_refused`" in bullet
    # the end report replaces the level-1 offer, and the head never changes
    assert 'replaces the level-1 "fix these? y/n" offer' in bullet
    assert "the head does not change" in bullet
    # it sits after the Wave 0 plan gate and merge-guard bullets and before Wave 1
    assert skill.index("- **Wave 0 plan gate") < skill.index(bullet)
    assert skill.index("- **Wave 0 merge-guard hook") < skill.index(bullet)
    assert skill.index(bullet) < skill.index("- **Wave 1 (L1+):**")
    # the pinned plan gate bullet is unchanged by the new bullet
    gate = next(
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 plan gate")
    )
    assert "a convergence point, not a deterministic layer" in gate
```

### tests/pr_submit/test_merge_guard_protocol.py:1065-1095

```python
def test_the_user_guides_document_the_frozen_head_flag():
    """Issue 1276: both user guides document `--frozen-head`: the syntax line, the typed
    command, what it clamps and skips, that fixes go elsewhere, and the resume caveat."""
    commands = " ".join((GUIDES / "commands.md").read_text(encoding="utf-8").split())
    flags = (GUIDES / "flags.md").read_text(encoding="utf-8")
    assert "[--frozen-head]" in commands
    assert "**Frozen head:**" in commands
    assert (
        "/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>"
        in commands
    )
    assert "caps the effective monitor at 1 (0 stays 0)" in commands
    assert "forces `--conflict-max-tier` to 0 and skips the plan gate" in commands
    assert "Its report says the head is frozen" in commands
    assert "A fix goes in a separate pull request" in commands
    assert "a rule the model follows, not a mechanical push block" in commands
    assert "type `--frozen-head` again with `--resume`" in commands
    row = next(
        line for line in flags.splitlines() if line.startswith("| `--frozen-head`")
    )
    assert "caps the effective monitor at `1`" in row
    assert "skips the plan gate" in row
    assert "no value" in row and "`--monitor 3`" in row and "`--resume`" in row
    names = [
        line.split("|")[1].strip()
        for line in flags.splitlines()
        if line.startswith("| `--")
    ]
    # the new row follows `--merge-guard`, which keeps its place after the conflict cap
    assert names.index("`--frozen-head`") == names.index("`--merge-guard`") + 1

```

### tests/identity/conftest.py:144-160

```python
        if p.endswith("/pulls/9"):
            return 200, {"head": {"sha": PROOF}, "base": {"ref": "staging"}}
        if p.endswith("/pulls/9/reviews?per_page=100"):
            return 200, [{"user": {"login": "augmentcode[bot]"}}]
        if p.endswith("/issues/9/comments?per_page=100"):
            return 200, [{"user": {"login": "chatgpt-codex-connector[bot]"}}]
        if p.endswith("/pulls/9/comments?per_page=100"):
            return 200, []
        if "/pulls?state=closed" in p:
            merged = {"merged_at": "2026-12-10", "head": {"sha": LATEST}}
            return 200, [{"merged_at": None, "head": {"sha": "z" * 40}}, merged]
        if "/check-runs" in p:
            return 200, {"check_runs": [{"name": n} for n in CHECKS]}
        if "/actions/runs?head_sha=" in p:
            return 200, {"workflow_runs": [{"name": n} for n in _workflow_names()]}
        return 404, None

```

### tests/identity/test_staging_parity.py:172-217

```python
def test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order(run_parity):
    old, new = "d" * 40, "c" * 40
    closed = [
        {"merged_at": "2026-12-01", "head": {"sha": old}},
        {"merged_at": "2026-12-10", "head": {"sha": new}},
    ]
    only_old = (200, {"check_runs": [{"name": "Only the old one"}]})
    overrides = {
        "/pulls?state=closed": (200, closed),
        f"/commits/{old}/check-runs": only_old,
    }
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"


def test_a_status_check_named_after_its_branch_is_a_difference_not_a_url(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(1, own_context=True))
    assert statuses["classic-protection"] == "FAIL"


def test_a_status_check_required_by_classic_protection_is_found(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(1))
    assert statuses["classic-protection"] == "PASS"
    assert statuses["required-checks"] == "FAIL"


def test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run(
    run_parity,
):
    later = {
        "merged_at": "2026-12-11T09:00:00Z",
        "merge_commit_sha": "f" * 40,
        "head": {"sha": "e" * 40},
    }
    cut = {"merged_at": "2026-12-10", "head": {"sha": "c" * 40}}
    overrides = {
        "/pulls?state=closed": (200, [later, cut]),
        f"/commits/{'e' * 40}/check-runs": (
            200,
            {"check_runs": [{"name": "A job added after the cut"}]},
        ),
    }
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"
    _, statuses, _ = run_parity("--pr", "9", overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
```

## Coverage slice

| Requirement | Finding or change | Card ID | Status | Grounding |
|---|---|---|---|---|
| INF-001 | CR-01 | T1-001 | covered | source.md:193; best task 2 (ratio 0.8636); tasks naming the id: [1, 2, 16, 18] |
| INF-002 | CR-02 | T1-002 | unmapped by containment | source.md:194; best task 12 (ratio 0.4706); tasks naming the id: [11, 12, 13, 16, 18] |
| INF-003 | CR-03 | T1-003 | covered | source.md:195; best task 9 (ratio 0.6923); tasks naming the id: [8, 9, 18] |
| INF-004 | CR-04 | T1-004 | unmapped by containment | source.md:196; best task 9 (ratio 0.5789); tasks naming the id: [8, 9, 18] |
| INF-005 | CR-05 | T1-005 | covered | source.md:197; best task 5 (ratio 0.6786); tasks naming the id: [5, 18] |
| INF-006 | CR-06 | T1-006 | covered | source.md:198; best task 4 (ratio 0.6818); tasks naming the id: [4, 18] |
| INF-007 | CR-07 | T1-007 | covered | source.md:199; best task 14 (ratio 0.8235); tasks naming the id: [14, 18] |
| INF-008 | CR-08 | T1-008 | covered | source.md:200; best task 6 (ratio 0.9091); tasks naming the id: [6, 18] |
| INF-009 | CR-09 | T1-009 | unmapped by containment | source.md:201; best task 18 (ratio 0.4286); tasks naming the id: [7, 18] |
| INF-010 | CR-10 | T1-010 | unmapped by containment | source.md:202; best task 16 (ratio 0.5714); tasks naming the id: [8, 9, 16, 18] |
| INF-011 | CR-11 | T1-011 | covered | source.md:203; best task 9 (ratio 0.7895); tasks naming the id: [8, 9, 10, 18] |
| INF-012 | CR-12 | T1-012 | covered | source.md:204; best task 3 (ratio 0.9231); tasks naming the id: [1, 3, 18] |
| INF-013 | CR-13 | T1-013 | covered | source.md:205; best task 2 (ratio 0.875); tasks naming the id: [8, 10, 18] |
| INF-014 | CR-14 | T1-014 | unmapped by containment | source.md:206; best task 9 (ratio 0.5882); tasks naming the id: [8, 9, 18] |
| INF-015 | CR-15 | T1-015 | covered | source.md:207; best task 15 (ratio 1.0); tasks naming the id: [15, 18] |
| INF-016 | CR-16 | T1-016 | covered | source.md:208; best task 2 (ratio 0.7778); tasks naming the id: [1, 2, 18] |
| INF-017 | OI-1 | T1-017 | covered | source.md:209; best task 16 (ratio 0.8421); tasks naming the id: [16, 18] |
