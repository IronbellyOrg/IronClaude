# Candidate fixes (Wave 3 step 4)

Calibrated scores come from the calibration reports in this folder, not from the cards' self-reports.

| # | Source card | Calibrated | Fix in one line | Cluster |
|---|---|---|---|---|
| T1 | tier1-hypothesis.md (root-cause-analyst, Tier 1) | 0.30 | read-only verb `keep / extras / resume / create` from the Orca lists plus tab records; paired Coder change | folded into fix-1 (its `resume` answer is replaced by `wait`, because the way to launch a resume is unverified: AL-ARGS) |
| 1 | tier2-devops-architect-hypothesis.md | 0.50 | verb `keep / wait / extras / create / unknown`, pin file written from a record-matched single connected terminal, "creation spent" marker per worktree | consensus on the shared mechanism, differs on details (fix-proposals/fix-1.md) |
| 2 | tier2-system-architect-hypothesis.md | 0.30 | verb with `standing_id`, `wait-restore`, plus a measured `owned` list and ownership levels L0 to L3; ask-net deferred to the Sweep Engine cutover | consensus on the shared mechanism, adds ownership (fix-proposals/fix-2.md) |
| 3 | tier2-root-cause-analyst-hypothesis.md | 0.50 | per-project standing-record file (not derived from tab records), verb `keep / wait / ambiguous / create`, a person names the standing session once | consensus on the shared mechanism, differs on the identity source (fix-proposals/fix-3.md) |

Verdict: consensus on one mechanism (a read-only `superclaude` verb decides from durable evidence, `wait` replaces the timed launch, creation is limited to one, the Coder script calls the verb), with three distinct detail choices that Wave 4 debates because `--depth deep` is set:

1. Identity source: ccsession tab records plus a pin (fix-1) versus a standing-record file written by the verb (fix-2, fix-3). The root-cause card shows tab records are history, so they cannot identify the standing session alone.
2. Ownership of all worktrees: only fix-2 addresses it (levels L0 to L3); fixes 1 and 3 leave it out.
3. Several candidates and no record: `ambiguous` and a person chooses once (fix-3), versus pin from the single connected terminal (fix-1, fix-2).

split-pending: none. The only same-evidence divergence is why Orca restores late (timer versus a person's action): it is the M1-TRIGGER row of diagnosability-tasklist.md, and all three fixes are neutral to it, so no cluster is held back for it.

Not covered by any card and carried to the report as open items: resume by id (AL-ARGS, TL-all), closing extras (owner decision), attaching an existing agent to a Run (L3, not possible with today's Orca CLI), `net.py:44` (`--fresh-session`, a separate one-line change plus a migration of the installed job).
