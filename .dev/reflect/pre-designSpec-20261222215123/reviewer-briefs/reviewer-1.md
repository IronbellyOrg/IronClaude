## T1 card excerpt

Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md

verdict: "Plan covers all 6 acceptance ids and work packages WP1-WP7 in a sound order that respects the owner gates, but it needs edits before /sc:implement: 1 HIGH (an existing sweep golden test breaks) and 7 MEDIUM findings (size-fit step 2, a render guard test, pin-test scope, the WP2 timing and WP8 checks weakened or missing, Task 6/7 coupling, Task 8 ordering)."
best_practice_grade: 3
coverage_summary: {parsed_count: 6, inferred_count: 32, coverage_pct: 1.0, coverage_pct_union: 0.8158, coverage_degraded: parsed-sparse, coverage_undefined: false, S_scope: 16, S_domains: 4, S_dev_density: 0.1842}
finding_counts: {HIGH: 1, MEDIUM: 7, LOW: 6}

findings:
  - id: F-01
    severity: HIGH
    kind: Grounded
    claim: "Task 9 says the existing to_json callers pass unchanged, but tests/sweep/test_cli_contract.py pins the exact top-level key set of the sweep JSON (15 keys, len == 15) and an exact-key golden map; a new top-level `progress` key makes both tests fail. Neither the plan nor spec section 8 names this file. The plan's own AC also leaves open whether `progress` is omitted when no facts exist (byte-equal wording) or always present (spec D-3)."
    citation:
      - "tests/sweep/test_cli_contract.py:1110-1132 (set(payload) == {15 keys}; len(payload) == 15)"
      - "tests/sweep/test_cli_contract.py:1014 and :1143 (GOLDEN_V1 and _misfits(payload, GOLDEN_V1) == [], exact key set per object, :1085-1107)"
      - "TASK-WF-designSpec-20261222-214430.md:158 (existing callers pass unchanged) and :153 (test files named)"
      - "src/superclaude/cli/sweep/report.py:1070-1071 and :1119-1142 (to_json returns one literal dict; worktrees block)"
    recommended_change: "Task 9: add tests/sweep/test_cli_contract.py to the edited files; extend the 15-key set (to 16, rename the test) and add a `progress` entry to GOLDEN_V1 in the same additive style as the issue 980 and 757 entries; state in the body whether the key is always present or only when some worktree carries facts, and reword AC line 158 to 'every existing assertion passes except the two exact-key pins, which gain `progress`'. AC: `uv run pytest tests/sweep/test_cli_contract.py -q` passes. Also the '48 existing callers' count is a file count of an unscoped name search (195 `to_json(` hits in 48 files, most of them other classes); name the real sweep callers (test_report.py, test_terminal_ask.py, test_classify.py, tests/asks/test_asks.py, sweep/module.py:120,320)."
  - id: F-02
    severity: MEDIUM
    kind: Grounded
    claim: "Spec 4.6 has a second fit step, shrinking the existing worktrees[].packages lists of the sweep section, but no task implements it. Task 5's fit_budget(doc, rest_bytes, limit) receives only the progress document, so it can drop progress rows but cannot shrink the rest of the scan; Task 9's AC (100 worktrees with about 235 packages each under the 2 MiB reader cap) cannot be met by dropping progress rows alone, because the spec itself puts the 29-worktree worktrees key at 643,316 bytes (about 22 KB per worktree, so about 2.2 MB for 100; spec figure, not re-measured by me)."
    citation:
      - "source.md:205 (step 2 and the 643,316 byte figure)"
      - "source.md:99 (fit_budget signature)"
      - "TASK-WF-designSpec-20261222-214430.md:90 (Task 5 fit_budget drops only worktree rows)"
      - "TASK-WF-designSpec-20261222-214430.md:159 (Task 9 AC, 100 worktrees x 235 packages)"
      - "src/superclaude/cli/observe/sweepfile.py:26 (SWEEP_FILE_MAX_BYTES = 2 MiB)"
    recommended_change: "Task 9: add step 2 inside to_json (shrink or cap the packages lists of the worktrees block, keep the session rows and every other key) with the rule stated, and say which existing consumers read worktrees[].packages (test_cli_contract.py:1006 pins its element shape). AC: the 100-worktree fixture is under SWEEP_FILE_MAX_BYTES with progress rows still present for the first worktrees. Task 5: keep fit_budget for step 1 and name the split."
  - id: F-03
    severity: MEDIUM
    kind: Grounded
    claim: "Task 15 changes _framed_ledger and says the existing test at test_render.py:2421 'registers it', but that test is a guard: it reads the source of _framed_ledger, collects every `view.<name>` it uses and asserts the set is inside a fixed allow-list of 15 names. Reading `view.progress` inside _framed_ledger, as spec 6.3 describes, fails it, while Tasks 13 and 15 promise no edit to an existing assertion."
    citation:
      - "tests/observe/test_render.py:2421-2447 (allow-list at :2428-2444, invented-word check at :2445)"
      - "src/superclaude/cli/observe/render.py:1172-1210 (_framed_ledger builds the observation pane from view fields)"
      - "TASK-WF-designSpec-20261222-214430.md:243 ('tests/observe/test_render.py:2421 registers it') and :222 (no edit to an existing assertion)"
    recommended_change: "Task 15: either pass the band lines into _framed_ledger as an argument computed in _compose (the function then reads no new view field) or approve one explicit edit adding the new field to the allow-list at test_render.py:2428-2444 and say so in the AC; also keep the words owner, requester, mapped, SIGNALS and affected out of the function body (test_render.py:2445)."
  - id: F-04
    severity: MEDIUM
    kind: Grounded
    claim: "Task 2's pin test and pattern list are narrower than ledger.md. Only the retry and halt regexes sit after a `ledger-grammar-block` marker (ledger.md:92 and :100). The start (:38), verdict (:57), Ruling (:71), header (:24), PLAN (:242), FINAL (:243) and ARCHIVE (:244) patterns have no marker, so an AC saying the pin test fails when any pattern drifts holds for 2 patterns of 9. Task 2 also lists no header and no ARCHIVE pattern, although spec 4.2 counts both as legal bookkeeping records; a real ledger starts with the header, so an implementation that follows the task text literally would mark it ledger-nonconforming at line 1."
    citation:
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:24,38,57,71,92,100,102-103,242-244"
      - "TASK-WF-designSpec-20261222-214430.md:45 (six patterns listed, markers, pin test)"
      - "source.md:176 (header, PLAN, FINAL and archive markers are bookkeeping records)"
    recommended_change: "Task 2: list all nine patterns (header, start, verdict, Ruling, retry, halt, PLAN, FINAL, ARCHIVE) and make the pin test extract every fenced line that starts with `^` from ledger.md (not only the marker blocks); add AC: a ledger in the shape of ledger.md:255-262 (header, PLAN, start, complete, FINAL, ARCHIVE) is conforming, and editing the start pattern alone makes the pin test fail."
  - id: F-05
    severity: MEDIUM
    kind: Grounded
    claim: "Task 6 and Task 7 are coupled in a way the ACs hide. (a) Task 6's conflict and budget ACs need a bound package, but binding is first written in Task 7. (b) Every unread-worktree path goes through _failed_worktree, which builds the state with _worktree_state(path, None, packages) before read_progress_inputs would run, so `progress` stays None there; Task 6 AC says such a worktree 'comes back with active null and coverage partial' and Task 9 builds the document from result.worktrees[*].progress, but no task says where the unknown row for a None progress is made."
    citation:
      - "src/superclaude/cli/sweep/probes.py:1411,1416,1421,1427 and :1439-1443 (_failed_worktree)"
      - "src/superclaude/cli/sweep/probes.py:1429 (the one place status is read)"
      - "TASK-WF-designSpec-20261222-214430.md:106,113,114 (Task 6 body and ACs) and :121 (binding written in Task 7)"
      - "TASK-WF-designSpec-20261222-214430.md:153 (Task 9 builds from result.worktrees[*].progress)"
    recommended_change: "Task 6: have _failed_worktree attach a WorktreeFacts with active null and a reason, or say in Task 4 that build_document turns progress None into an unknown worktree; move the binding by _package_active into Task 6 (locator and memo stay in Task 7) so each AC can pass on its own. AC: a worktree built by _failed_worktree appears in the document as unknown and in unknownWorktrees."
  - id: F-06
    severity: MEDIUM
    kind: Grounded
    claim: "The spec's done-when for WP2 is one measured sweep on this checkout inside the 90 s budget, 'measurement recorded, not assumed'. The plan replaces it with a timing of read_progress_inputs alone over a synthetic 29-worktree fixture, recorded 'as a design check, not a guarantee', with no pass line, and no other task measures the whole sweep."
    citation:
      - "source.md:306 (WP2 done-when) and :386 (run time on 29 worktrees not measured)"
      - "TASK-WF-designSpec-20261222-214430.md:153 and :161 (Task 9 timing, synthetic, no threshold)"
      - "src/superclaude/cli/sweep/probes.py:196 (Budget total_s = 90.0)"
    recommended_change: "Task 7 or Task 9: AC that a real sweep collect on this checkout (all its worktrees) is run once after the change, its wall time and Budget.spent() result recorded in ./artifacts/t9-timing.md, with a stated limit (under 90 s, and no worktree marked unscanned by the budget)."
  - id: F-07
    severity: LOW
    kind: Grounded
    claim: "Task 5 says `make lint-architecture` passes 'because the schema version and the byte bounds are defined once' in progress.py. The lint (Check 11) only scans src/superclaude/cli/ for names that contracts/__init__.py owns; it cannot see a second definition of SCHEMA_VERSION or the bounds, so the AC passes whatever the code does (several cli modules already define their own SCHEMA_VERSION = 1)."
    citation:
      - "Makefile:519-522 (Check 11 scans cli/ against contracts/__init__.py)"
      - "src/superclaude/tools/arch_lint.py:163-174 (rule 1: names owned by contracts/__init__.py)"
      - "TASK-WF-designSpec-20261222-214430.md:97"
    recommended_change: "Task 5: keep the lint run, and add an AST test in tests/test_progress.py that SCHEMA_VERSION, LEDGER_BOUND_BYTES and STAGE_FILE_BOUND_BYTES are assigned only in contracts/progress.py under src/superclaude (and imported, not redefined, by cli/sweep and cli/observe)."

  - id: F-10
    severity: LOW
    kind: Grounded
    claim: "Task 2 says progress.py 'imports only the standard library', and spec 3.1 calls the module pure with no I/O; Task 5 makes validate_document apply the schema file with the installed jsonschema package inside the same module, which needs a third-party import and a file read."
    citation:
      - "TASK-WF-designSpec-20261222-214430.md:45 (stdlib only) and :90 (validate_document uses jsonschema)"
      - "source.md:76 (pure, no I/O) and :100 (validate_document 'producer and tests')"
      - "pyproject.toml:39 (jsonschema is a runtime dependency)"
    recommended_change: "Task 5: either keep validate_document in tests/test_progress.py (spec says 'producer and tests') or load jsonschema lazily inside the function and read the schema through importlib.resources, and change Task 2's wording to 'no import from cli, skills or observer, no I/O at import time'."
  - id: F-11
    severity: LOW
    kind: Grounded
    claim: "Task 7 wants a per-collect memo shared across worktrees with no module-level state, but the only path into per-worktree reading is _read_worktree(path, budget), reached from the collect loop and from read_worktree (13 test call sites); no task names how the memo gets there."
    citation:
      - "src/superclaude/cli/sweep/probes.py:1402-1404, :1433-1436, :2115-2116"
      - "TASK-WF-designSpec-20261222-214430.md:121"
    recommended_change: "Task 7: add a defaulted memo parameter to _read_worktree and read_worktree (collect creates one dict and passes it), so existing read_worktree(path, budget) calls in tests stay valid."

grounding_check:
  verified_as_named: "models.py:339 WorktreeState, :329 PackageRecord, :355 branch; probes.py:190 Budget, :775 _inside, :783 _check_inside, :793 _stable, :1270 _worktree_state, :1315 _package_active, :1402 _read_worktree, :1429 status call, :1433 read_worktree, :1992 root path, :2050 collect; report.py:1063 to_json, :1119-1142; module.py:99,217,304,406-411; contract.py:50,73; sweepfile.py:26,73,120,268,317; collector.py:244; view.py:373,427,1324; render.py:238,1166-1172,1205-1210,1222-1223,1260,1418,1430,1436; terminal.py:21-24,30,35; archive_workspace.py:68-70,318-363; ledger.md:38,57,71,92; claim.md:134-136; scope.py:15,73; observe/commands.py:103,530; tests test_report.py:219, test_classify.py:2276, test_asks.py:1941, test_sweepfile.py:685, test_collector.py:874, test_render.py:2421 (exists, but see F-03); snapshot.schema.json:6; Makefile:63; jsonschema in pyproject.toml:39 and Draft7Validator in tests/observe/test_snapshot_schema.py:10"
  mismatches:
    - "tasklist:158 '48 existing callers of to_json' is a file count of an unscoped name search, see F-01"
    - "tasklist:243 says test_render.py:2421 'registers' _framed_ledger; it is a field allow-list guard, see F-03"
    - "tasklist:45 'fenced blocks that follow the ledger-grammar-block markers' covers 2 of 9 patterns, see F-04"
    - "tasklist:31 puts the words 'PROPOSED, not an Orca contract' in the schema description; the model file has them in the title (src/superclaude/cli/observe/snapshot.schema.json:3), minor"
  not_verified: "the 1,229,720 and 643,316 byte sweep sizes and the 105 to-do package count (spec figures from an invariant probe); real sweep run time; any test run (nothing was executed beyond one read-only text-matching script)"
owner_gates_check: "respected: no database (Task 16 names it as an open owner decision), no new service, no host-timer install (tasklist:21), no change to sc-implement-protocol or plugins mirror (Tasks 8 and 16 check an empty diff), nothing under .claude/; OD-1..OD-5 stay unanswered and each default is used as the spec names it"

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T21:46:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1099 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1099

### src/superclaude/cli/sweep/probes.py:1270-1319

`````python
def _worktree_state(
    path: Path,
    status: StatusParse | None,
    packages: tuple[PackageRecord, ...],
    origin_repo: str | None = None,
) -> WorktreeState:
    if status is None:
        return WorktreeState(
            path=str(path),
            status_read=False,
            uncommitted=None,
            unpushed=None,
            dev_tasks_unsaved=None,
            changed_paths=(),
            packages=packages,
            shared_package_ids=(),
            frozen=None,
        )
    changed = tuple(p for _, p in status.entries)
    unpushed: bool | None
    if status.ahead is not None and status.ahead > 0:
        unpushed = True
    elif status.has_upstream and status.ahead == 0:
        unpushed = False
    else:
        unpushed = None
    marked = tuple(
        replace(pkg, active=_package_active(pkg, changed)) for pkg in packages
    )
    return WorktreeState(
        path=str(path),
        status_read=True,
        uncommitted=bool(changed),
        unpushed=unpushed,
        dev_tasks_unsaved=any(p.startswith(".dev/tasks/") for p in changed),
        changed_paths=changed,
        packages=marked,
        shared_package_ids=(),
        frozen=None,  # set to True by classify_all from the rows' policy, never here
        upstream_note=status.header_note,
        branch=status.branch,
        origin_repo=origin_repo,
    )


def _package_active(pkg: PackageRecord, changed: tuple[str, ...]) -> bool:
    """GQ-101: active when the one status call lists a path inside the package folder."""
    places = ("to-do", "done") if pkg.location == "both" else (pkg.location,)
    prefixes = tuple(f".dev/tasks/{place}/{pkg.id}/" for place in places)
    return any(p.startswith(prefixes) for p in changed)
`````

### src/superclaude/cli/sweep/probes.py:1402-1443

`````python
def _read_worktree(
    path: Path, budget: Budget
) -> tuple[WorktreeState, tuple[SourceCoverage, ...]]:
    """The state plus its git row and one row per unread package folder or ledger."""
    name = f"git status {path}"
    packages, package_rows = _packages(path, budget)
    try:
        os.stat(path)
    except OSError:
        state, row = _failed_worktree(path, packages, name, "worktree not readable")
        return state, (row, *package_rows)
    timeout = budget.call_timeout()
    if timeout is None:
        reason = _unscanned(budget.budget_reason())
        state, row = _failed_worktree(path, packages, name, reason)
        return state, (row, *package_rows)
    try:
        blocked, origin_repo = _filter_blocks_status(path, timeout)
        if blocked:
            state, row = _failed_worktree(path, packages, name, FILTER_REASON)
            return state, (row, *package_rows)
        raw = _git(path, *ALLOWED_GIT[0], timeout=timeout)
    except GitCallFailed as exc:
        cut = str(exc).startswith("timeout") and budget.cut()
        reason = _unscanned(budget.budget_reason()) if cut else "worktree not readable"
        state, row = _failed_worktree(path, packages, name, reason)
        return state, (row, *package_rows)
    state = _worktree_state(path, parse_status(raw), packages, origin_repo)
    return state, (SourceCoverage(name, "read", None, None), *package_rows)


def read_worktree(path: Path, budget: Budget) -> tuple[WorktreeState, SourceCoverage]:
    """One ``git status`` for ``path`` plus its package folders; never raises."""
    state, rows = _read_worktree(path, budget)
    return state, rows[0]


def _failed_worktree(
    path: Path, packages: tuple[PackageRecord, ...], name: str, reason: str | None
) -> tuple[WorktreeState, SourceCoverage]:
    state = _worktree_state(path, None, packages)
    return state, SourceCoverage(name, "unscanned", None, reason)
`````

### src/superclaude/cli/sweep/report.py:1063-1075

`````python
def to_json(
    result: SweepResult, ctx: SweepContext, report_path: str
) -> dict[str, object]:
    """The JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut."""
    summary = result.summary
    counts = summary["counts"]
    by_path = {_norm_path(w.path): w for w in result.worktrees}
    return {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": _iso(ctx.now),
        "collected": {
            "start": _iso(result.collected_start),
            "end": _iso(result.collected_end),
`````

### src/superclaude/cli/sweep/report.py:1119-1142

`````python
        "worktrees": [
            {
                "path": sanitize(w.path),
                "status_read": w.status_read,
                "uncommitted": w.uncommitted,
                "unpushed": w.unpushed,
                "dev_tasks_unsaved": w.dev_tasks_unsaved,
                "frozen": w.frozen,
                "packages": [
                    {"id": sanitize(p.id), "location": p.location, "state": p.state}
                    for p in w.packages
                ],
                "shared_package_ids": [sanitize(i) for i in w.shared_package_ids],
                "removable": w.removable,
                "removable_reason": (
                    None if w.removable_reason is None else sanitize(w.removable_reason)
                ),
                "branch": None if w.branch is None else sanitize(w.branch),
                "origin_repo": None
                if w.origin_repo is None
                else sanitize(w.origin_repo),
            }
            for w in result.worktrees
        ],
`````

### src/superclaude/cli/sweep/module.py:217-234

`````python
def quiet_step(
    data: dict[str, Any],
    report: Path,
    output_dir: Path,
    now: datetime,
    err: Callable[[str], None],
) -> tuple[str, bool]:
    """A quiet tick: no report pair, ``latest.json`` rewritten in place naming the newest pair."""
    latest_written = True
    try:
        data = {**data, "report_path": str(report)}
        payload = json.dumps(data)
        problem = commands._publish_latest(payload + "\n", output_dir)
        if problem is not None:
            latest_written = False
            err(f"[sweep publish] latest file not written: {problem}")
        else:
            for line in _trim(output_dir, now, True):
`````

### src/superclaude/cli/sweep/module.py:304-345

`````python
    def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
        """Publish through the same stages as ``run``; write nothing to stdout or stderr.

        ``reason`` is ``scope_unknown`` when the project of the root is not known (a scan of a
        folder that is not a checkout), else ``coverage_incomplete`` when ``ask_coverage.complete``
        is not the boolean ``True``, else ``latest_not_written`` when the latest file was not
        written, else None.
        """
        lines: list[str] = []
        # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
        default = result.output_dir == (result.checkout / ".dev" / "sweeps").resolve()
        scan: dict[str, Any] | None = None
        fp: str | None = None
        quiet: Path | None = None
        if default:
            try:  # a scan that cannot be read for its fingerprint just publishes: output_step reports it
                scan = commands.to_json(result.result, result.ctx, "")
                fp = contract.fingerprint(scan)
                quiet = _quiet_report(
                    _read_publish_state(ctx.state_dir),
                    fp,
                    result.now,
                    result.output_dir,
                )
            except Exception:
                scan = fp = quiet = None
        if quiet is not None and scan is not None:
            payload, latest_written = quiet_step(
                scan, quiet, result.output_dir, result.now, lines.append
            )
        else:
            payload, latest_written = output_step(
                result.result,
                result.ctx,
                result.output_dir,
                result.checkout,
                result.now,
                lines.append,
                keep_newest=True,
            )
            if default and fp is not None:
                _write_publish_state(
`````

### src/superclaude/cli/observe/sweepfile.py:268-314

`````python
def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
    """Validate and reduce the bytes of one sweep file; never raises."""
    try:
        doc = json.loads(
            data, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant
        )
    except _DuplicateKey:
        return _fail(UNAVAILABLE, "duplicate-key", file_name)
    except (ValueError, RecursionError):
        return _fail(UNAVAILABLE, "parse", file_name)
    if not isinstance(doc, dict):
        return _fail(UNAVAILABLE, "schema", file_name)
    version = doc.get("schema_version")
    if (
        isinstance(version, bool)
        or not isinstance(version, int)
        or version != 1
        or not isinstance(doc.get("observed_at"), str)
        or not isinstance(doc.get("collected"), dict)
        or not isinstance(doc.get("scope"), dict)
        or not isinstance(doc.get("rows"), list)
    ):
        return _fail(UNAVAILABLE, "schema", file_name)
    doc.pop("asks", None)  # question text is never held past this line
    scope = doc["scope"]
    runs = scope.get("runs")
    summary = _dict(doc.get("summary"))
    net = _dict(doc.get("safety_net"))
    lapsed = net.get("lapsed")
    rows, sweep_rows, bad_rows = _rows(doc["rows"])
    return SweepRead(
        state=OK,
        file_name=file_name,
        report_path=_text(doc.get("report_path")),
        collected_end=_epoch(doc["collected"].get("end")),
        scope_runs=tuple(sanitize(r) for r in runs if isinstance(r, str))
        if isinstance(runs, list)
        else (),
        scope_root=_text(scope.get("root")) or "",
        rows=MappingProxyType(rows),
        sweep_rows=sweep_rows,
        bad_rows=bad_rows,
        cut=bool(summary.get("bound_reached"))
        or summary.get("total_is_lower_bound") is True,
        ask_relay_scan=_text(net.get("last_scan_at")),
        ask_relay_lapsed=lapsed if isinstance(lapsed, bool) else None,
    )
`````

### src/superclaude/cli/observe/render.py:1172-1236

`````python
def _framed_ledger(
    view: View,
    policy: TerminalPolicy,
    title: list[Line],
    tail: list[Line],
    footer_height: int,
) -> tuple[list[Line], object] | None:
    """The ledger screen (no questions panel) as three full-width panes, or ``None`` when the
    framed screen would leave fewer than ``MIN_LEDGER_ROWS`` ledger rows (or overflow the
    height), in which case the caller keeps the plain head.

    Order: the title bar, the attention pane (heavy amber, ``QUESTIONS_TITLE``, the gap notice and
    the historical-hidden note, or the panel summary while nothing is read), the observation pane
    (round slate: ``header2``, the counts lines laid out to the inner width, ``changes_line``),
    ``tail`` (the filter input, notes and the one-off message stay outside the frames), then the
    ledger pane (round slate, border only: the legend, the column heading and the rows). Every
    body is built from those view fields and the ledger rows, nothing else.
    Returns ``(lines above the footer rule, window)``."""
    width = policy.width
    inner = width - 2 * (1 + INNER_PAD)
    panel = view.questions
    hist = view.historical_note
    attention = _wrapped(view.gap_notice, inner, policy, "muted")
    if panel is not None and not panel.replaces_gap:  # questions on, nothing read yet
        attention += _wrapped(panel.summary, inner, policy, "muted")
    if hist:  # shares the gap notice's row when both fit on it, else its own lines
        if (
            len(attention) == 1
            and cell_len(attention[0].plain) + 2 + cell_len(hist) <= inner
        ):
            attention[0] = join(attention[0], seg(f"  {hist}", "muted"))
        else:
            attention += _wrapped(hist, inner, policy, "muted")
    observation = _wrapped(view.screen_header2 or view.header2, inner, policy, "muted")
    observation += counts_line_objects(
        view.screen_counts_tokens or view.counts_tokens, policy, width=inner
    )
    if view.changes_line:
        observation += _wrapped(view.changes_line, inner, policy, "muted")
    above = list(title)
    above += _frame(QUESTIONS_TITLE, attention, width, policy, weight="heavy")
    above += _frame(OBSERVATION_TITLE, observation, width, policy)
    above += tail
    above_len = len(above)

    avail = width - 2  # the ledger frame is border only: no pad, no margin
    if cell_len(view.ledger_title) > avail - 2:  # the title would be cut: keep it whole
        return None
    legend = LEDGER_LEGEND.format(dot=glyph("alive", policy))
    heading = _heading_rows(view, policy)
    capacity = policy.height - above_len - FRAME_ROWS - 1 - heading - footer_height
    if capacity < min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1)):
        return None
    columns, getters = _columns(
        policy,
        avail,
        max((cell_len(_status_text(r)) for r in view.visible_rows), default=None),
        max(
            (cell_len(_alive_text(r, policy)) for r in view.visible_rows), default=None
        ),
        max((cell_len(r.dispatch_id) for r in view.visible_rows), default=None),
    )
    window = view.window(capacity)
    body = [seg(legend, "muted")]
    if heading:
`````

### src/superclaude/cli/observe/render.py:1418-1440

`````python
    top = head + gap_part + tail

    if view.focus == "inspector" and view.inspector is not None:
        footer_lines = [seg(clip(view.inspector_help, width, policy), "muted")]
        body = _inspector_lines(
            view, policy, max(policy.height - len(top) - len(footer_lines), 1)
        )
        return top + body + footer_lines

    framed = (
        None
        if panel_in_gap
        else _framed_ledger(view, policy, title_lines, outside, footer_height)
    )
    if framed is not None:
        top, window = framed
        body: list[Line] = []
    else:  # the plain head and the unframed table
        body, window = _plain_ledger(view, policy, len(top), footer_height)

    footer = view.footer(window)
    if cell_len(footer) <= width:
        footer_lines = [
`````

### tests/sweep/test_cli_contract.py:1105-1145

`````python
            f"{path}: {type(value).__name__} not in {[t.__name__ for t in allowed]}"
        ]
    return []


def test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1(env):
    _captured_world(env)

    payload = _payload(_run(env, "--run", CAPTURED_RUN))

    assert set(payload) == {
        "schema_version",
        "observed_at",
        "collected",
        "scope",
        "window",
        "orca_available",
        "sources",
        "rows",
        "worktrees",
        "waiting",
        "asks",  # issue 980: added after the first twelve; the schema version stays 1
        "safety_net",  # issue 980: the ask safety net's last scan
        "ask_coverage",  # issue 757: added after the first fourteen; the version stays 1
        "summary",
        "report_path",
    }
    assert len(payload) == 15
    assert payload["schema_version"] == 1
    assert type(payload["schema_version"]) is int


def test_golden_v1_keys_and_types_at_every_level(env):
    other = _captured_world(env)
    env.sweep_root.package("pkg-a", worktree=other, ledger="ledger\n")

    payload = _payload(_run(env, "--run", CAPTURED_RUN))

    assert _misfits(payload, GOLDEN_V1) == []
    # An empty list proves nothing about its element shape, so each list that holds an
    # object type must hold at least one here.
`````

### tests/observe/test_render.py:2421-2447

`````python
def test_the_ledger_panes_are_built_from_the_allowed_fields_only():
    import inspect

    source = inspect.getsource(render_module._framed_ledger)
    used = set(re.findall(r"view\.(\w+)", source)) | set(
        re.findall(r"panel\.(\w+)", source)
    )
    assert used <= {
        "gap_notice",
        "historical_note",
        "questions",
        "replaces_gap",
        "summary",
        "screen_header2",
        "header2",
        "screen_counts_tokens",
        "counts_tokens",
        "changes_line",
        "ledger_title",
        "visible_rows",
        "all_rows",
        "ledger_empty",
        "window",
    }, used
    for invented in ("owner", "requester", "mapped", "SIGNALS", "affected"):
        assert invented not in source
        assert invented not in render_module.OBSERVATION_TITLE
`````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1099001 (parsed) | Task 6, Task 7, Task 11, Task 13, Task 14, Task 15 | covered | source.md:396 |
| REQ-1099002 (parsed) | Task 2, Task 3, Task 4, Task 10 | covered | source.md:397 |
| REQ-1099003 (parsed) | Task 2, Task 6, Task 9, Task 12 | covered | source.md:398 |
| REQ-1099004 (parsed) | Task 4, Task 7, Task 9, Task 13, Task 14 | covered | source.md:399 |
| REQ-1099005 (parsed) | Task 16 | covered | source.md:400 |
| REQ-1099006 (parsed) | Task 1, Task 5, Task 8, Task 9, Task 11, Task 13, Task 16 | covered | source.md:401 |
| INF-001 (inferred) | none | unmapped | source.md:28 ARTEFACT: the words split between Task 5 (fit_budget) and Task 9 (to_json call, tasklist:153); Task 9 does apply fit_budget in to_json, so the intent is covered |
| INF-013 (inferred) | none | unmapped | source.md:205 TRUE GAP: Task 5 (tasklist:90) implements only step (1), dropping progress rows; nothing shrinks the sweep section's worktrees[].packages lists, which Task 9 AC |
| INF-016 (inferred) | none | unmapped | source.md:244 ARTEFACT/benign: no task adds a focus mode or key, so the restriction holds by silence; the plan does not record the follow-up" |
| INF-024 (inferred) | none | unmapped | source.md:306 ARTEFACT: WP2 is split over Tasks 6, 7 and 10 by the plan, so no single task passes 0.6; all named parts are present in those tasks" |
| INF-029 (inferred) | none | unmapped | source.md:311 ARTEFACT: Task 16 (tasklist:259, 264-266) states every item; the phrasing differs" |
| INF-030 (inferred) | none | unmapped | source.md:312 TRUE GAP: no task AC runs make test or make lint (grep of the tasklist finds only make lint-architecture at tasklist:97) and none checks a rendered fixture; T15 |
| INF-032 (inferred) | none | unmapped | source.md:392 ARTEFACT: WP1 is Task 1 to 5 (first), the OD-4 dependency is in the Constraints (tasklist:21) and Task 16, and every REQ id sits on a Covers line; the block its |
