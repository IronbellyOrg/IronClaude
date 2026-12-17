24597aed2f31ba17fa0547299ccd942e0b4477f7
Review one task for spec compliance.

Task brief: ## Task 2: Document the same-second export overwrite in the observer guide

Edit `docs/user-guide/observer.md`: the `e` key row (line 103) and the Files table row for the plain-text record (line 123) must say that two exports made in the same second overwrite each other. The code: `record_path` in `src/superclaude/cli/observe/export.py` (line 247) builds the file name from `view.meta.generated_at.replace(":", "-")`, and `write_atomic` (line 257) ends with `os.replace`, which replaces an existing file of the same name. Before writing the sentence, read where `generated_at` is set (the `SnapshotMeta` class at `src/superclaude/cli/observe/view.py` line 204 and its builder `_meta`) and state the real granularity (`format_utc_iso` in `src/superclaude/cli/observe/parse.py` writes whole seconds).

Acceptance criteria:
- T2.AC1: Both `docs/user-guide/observer.md` line 103 and line 123 carry the overwrite note, and the stated granularity matches the format of `generated_at` found in `view.py`.
- T2.AC2: No file other than `docs/user-guide/observer.md` changes.
- T2.AC3: The note is a plain statement of behaviour and does not promise a change to `record_path` or `write_atomic`.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 24597aed2f31ba17fa0547299ccd942e0b4477f7
Diff against the start snapshot: diff --git a/docs/user-guide/observer.md b/docs/user-guide/observer.md
index 0a02b6c70..46ff2a8b1 100644
--- a/docs/user-guide/observer.md
+++ b/docs/user-guide/observer.md
@@ -100,7 +100,7 @@ If the height is too small for the desk, the desk is replaced by a one-line noti
 | `h` | Show or hide historical rows. |
 | `m` | Mark now. Workers that change afterwards are starred and `changed since HH:MM (n)` appears. |
 | `n` / `p` | Select the next or previous question (questions screen only). |
-| `e` | Export: write the plain-text record to a new file. It does not write the JSON snapshot, which a live session rewrites by itself (see [Files](#files-it-writes)). |
+| `e` | Export: write the plain-text record to a new file. It does not write the JSON snapshot, which a live session rewrites by itself (see [Files](#files-it-writes)). The file name carries the time to the whole second, so two exports in the same second overwrite each other. |
 | `q` or Ctrl-C | Quit. The terminal is restored; Ctrl-Z then `fg` also repaints correctly. |
 
 There is no refresh key. The observer reads Orca once every 15 seconds, with at most 5 Orca calls per read, and repaints at least twice a second so ages move.
@@ -120,7 +120,7 @@ The shown key list is shortened to the most used keys; the others still work.
 
 | Trigger | File | Mode |
 |---|---|---|
-| `e` in the live screen | `observe-<timestamp>.txt`, the plain-text record only, under `${XDG_STATE_HOME:-~/.local/state}/superclaude/observe/` | 600 |
+| `e` in the live screen | `observe-<timestamp>.txt`, the plain-text record only, under `${XDG_STATE_HOME:-~/.local/state}/superclaude/observe/`. The time in the name is to the whole second, so two exports in the same second overwrite each other | 600 |
 | A live session (automatic, no key) | `snapshot.json` in that same folder, or at the path given by `--snapshot FILE`. It is overwritten once per read cycle, so it is the latest state, not a copy saved at export time | 600 |
 | A `--fixture` session | A snapshot only when you pass `--snapshot FILE`; no automatic file | 600 |
 | `--once` | The plain-text record on standard output; a snapshot only when you add `--snapshot` | n/a |

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
