# Position paper: one Orca Run per project (architect view)

## Position

The coordinator uses exactly one Orca Run per repository. It creates that Run only when the project has none. It reuses it for every worker, dispatch and Task. It switches only by binding to the project's existing Run with `run-use` (after a restart), never by creating a second Run. A second Run needs an explicit owner decision recorded in chat.

The rule is a contract rule (in `WORKER-CONTRACT.md`) plus a phrase-pinned test, not new code. The goal is to make the current assumptions true instead of rebuilding the code around many Runs.

## Strongest arguments

1. **The failure that started issue 755 is a many-Run failure.** A session reads only the inbox of the Run it is bound to; with three Runs, a worker question sat unread for about 10 hours (issue-summary.md, "What the issue asks for"; analyze-report.md, table row 1 and "Many Runs" scenario). One Run removes the class of failure rather than detecting it.
2. **The contract already assumes one Run inbox.** `WORKER-CONTRACT.md:106` says a delivery is "shared by every wait on one Run inbox", and `:219` says "the coordinator runs one wait per Run inbox". Many Runs would need one wait per Run, and a terminal binds to only one Run (analyze-report.md, row 1).
3. **Every existing reader is single-Run.** `/sc:sweep` binds the one Run from `run-current` (`cli/sweep/commands.py:266-281`); the observer reads one named Run and never runs `run-use` (`cli/observe/commands.py:75`, `:491`); `/sc:closeout` searches only the bound Run (`settle.sh:1126-1178`) (analyze-report.md rows 3, 5, 7). One Run means all of them give a complete view with zero code changes.
4. **Observation cost stays flat.** The Run ledger and sweep grow with Run count (`ledger.py:310-359`, `probes.py:1337-1373`; analyze-report.md finding 3). Neither reads messages, so more Runs add reads without removing the unread-inbox risk.
5. **Smallest enforceable change.** The launch guard already stops launched agents from `run-create`/`run-use` (`launch-level-guard.sh:499-501`); the gap is the coordinator and a person's own session (analyze-report.md finding 1). A contract rule closes that gap with one document edit and one test; many Runs need a cross-Run read in sweep and observer, a Run-aware closeout and a naming and ownership scheme (analyze-report.md, "Many Runs").
6. **Inference:** a rule with one exception clause (owner-approved second Run) is easier to keep than a rule that must say which Run each of many workers lands in, which the issue pipeline duties do not currently say (analyze-report.md row 9).

## Risks and mitigations

- **One inbox mixing unrelated work.** Mitigation: every message is already checked against the sender's Task ID and Dispatch ID (`WORKER-CONTRACT.md:109`), so work is separable by those ids. Run notes keep one line per message ID (`:107`).
- **A fenced or stuck consumer blocks everything.** `consumer_fenced` is named in the issue-summary but its behavior is not described in the source material: UNVERIFIED. Mitigation: the three-empty-waits rule triggers `worker-list` (`:110`), and the sweep runs at least every 5 minutes (`:113`). Add a rule that a fenced or stuck consumer is reported to the person at once, and that the fix is `run-use` rebind, not a new Run.
- **Shared batches delay all.** A delivery is the whole FIFO batch replayed until `--ack` (`:106`), and the coordinator handles every message before ack (`:107`), so one slow message delays the rest. Mitigation: handle messages quickly and forward long ones to the person or a worker; a slow handler is a coordinator defect to fix, not a reason to split Runs.
- **Blurred per-task history.** The repo has no per-task grouping inside a Run beyond Task names (analyze-report.md finding 5). Mitigation: require descriptive Task names containing the issue number, and keep per-task history in run notes and the ledger.
- **A large Run is hard to close or archive.** The repo has no Run close or archive path, and Orca cannot delete a Run (analyze-report.md finding 6, citing `docs/user-guide/run-ledger.md`). Mitigation: define a rollover trigger (below) rather than a close procedure; the old Run stays readable by the ledger.
- **Restart with `run-use`.** Whether a restart loses queued messages is UNVERIFIED and untested (analyze-report.md finding 4). Mitigation: the issue already requires a disposable test of the switch; make the rule's restart clause depend on it, and have the coordinator run `run-current` first thing and again after every resume.

## When to abandon this position

- The disposable `run-use` test shows messages lost or consumers fenced after a rebind, and no safe procedure exists.
- A single Run's inbox is shown to cause delays that the sweep and contract rules cannot fix (for example, one stuck consumer demonstrably blocking unrelated workers repeatedly).
- Orca gains cross-Run message reads, making many Runs cheap to observe (analyze-report.md recommendation 3 calls this an Orca change).
- Run size makes Orca calls (`worker-list` pagination, up to 50 worker pages per Run, `ledger.py`) too slow for the 5-minute sweep.
- The owner decides on isolation for some project (security or ownership boundaries) that a shared inbox cannot give.

## Unverified claims

- UNVERIFIED: that `run-use` after restart loses no queued messages (analyze-report.md finding 4).
- UNVERIFIED: what `consumer_fenced` does and when it occurs; not described in the source material.
- UNVERIFIED: whether two consumers on one mailbox both get a batch (`WORKER-CONTRACT.md:219`); the one-wait-per-inbox design avoids relying on it.
- UNVERIFIED: how many messages or workers a single Run can hold before Orca slows down.
- UNVERIFIED: that Orca offers no Run close or archive path beyond what `docs/user-guide/run-ledger.md` says (I did not read that file; I rely on the analyze report).
- Inference, not tested: the claim in argument 6 about rule simplicity.
