## What was tried
The coordinator repeatedly runs automatic conversation compaction during routine worker supervision. The five latest completed actions in the current local session each took about 4-5 minutes. This is an observed performance problem, not an established diagnosis of the underlying compaction implementation.

### Environment and measurement

- Date: 2026-11-24. All timestamps below are UTC.
- Linux 6.8.0-149-generic, Bash, isolated Git worktree.
- Claude Code: 2.1.331. SuperClaude: 6.1.0 (installed CLI version output).
- Source: local session JSONL records with `type=system`, `subtype=compact_boundary`, and their `compactMetadata`. Only timing and token-count fields are included here. No raw conversation, credentials or project source is attached.
- The session contains 16 compaction-boundary records at the measurement cutoff of 17:18:37.833 UTC. All five selected records have `trigger=auto`.
- `durationMs` is the recorded elapsed compaction duration. The timestamp is the recorded boundary time; it is not assumed to be the compaction start time. Intervals are differences between consecutive boundary timestamps, not productive work time.

### Last five compaction actions, oldest first

| Recorded boundary timestamp (UTC) | Recorded duration | Interval since previous boundary | Tokens before | Tokens after |
|---|---:|---:|---:|---:|
| 2026-11-24 16:14:19.439 | 4m 08.527s (248,527 ms) | 6m 49.204s | 459,415 | 83,777 |
| 2026-11-24 16:31:59.741 | 4m 31.799s (271,799 ms) | 17m 40.302s | 467,598 | 61,525 |
| 2026-11-24 16:46:50.013 | 4m 22.847s (262,847 ms) | 14m 50.272s | 462,281 | 80,264 |
| 2026-11-24 17:05:52.030 | 4m 16.919s (256,919 ms) | 19m 02.017s | 472,212 | 71,953 |
| 2026-11-24 17:18:37.833 | 4m 46.951s (286,951 ms) | 12m 45.803s | 462,427 | 67,597 |

The immediately preceding boundary, used only to calculate the first interval, was 16:07:30.235 UTC.

- Total recorded duration of these five actions: **22m 07.043s**.
- Mean recorded duration: **4m 25.409s** (rounded).
- First-to-last selected boundary span: **1h 04m 18.394s**.
- Mean of the four intervals between the selected five boundaries: **16m 04.599s** (rounded). The shortest of these four intervals was 12m 45.803s; the separate preceding interval was only 6m 49.204s.
- The five durations include the action ending at the first selected boundary, so dividing their sum by the first-to-last span would not be a clean overhead percentage. No overhead percentage is claimed.

### What was checked or tried

Extracted only compaction metadata using `jq`, calculated durations and timestamp differences, checked installed versions, measured recent local sweep report sizes, and read the installed coordinator/sweep rules. No threshold, model, policy, pruning tool or installed component was changed. No reproduction tests or benchmark runs were launched.

## Relevant files and links
### Observed context amplification worth investigating

The coordinator was supervising local workers, reading their output files and waiting for progress. Independently of worker execution, it repeatedly loaded large session-sweep reports into its own conversation.

The installed policies require this:

- `~/.claude/WORKER-CONTRACT.md:288-290`: on a coordinator wake or wait timeout, at most once every five minutes, run the liveness checks and `/sc:sweep`, then read its report before acting. The report is an added read, not a replacement for the liveness checks.
- `~/.claude/skills/sc-sweep-protocol/SKILL.md:23-26`: read the entire report in chunks of at most 150 lines until `Report complete`, even though the command already returns the summary counts and report path.

Four recent local report sizes, measured with `wc -lc` (line count and bytes, not model-token measurements):

| Report generation time (UTC, filename stamp) | Lines | Bytes |
|---|---:|---:|
| 16:41:29 | 1,788 | 710,221 |
| 16:53:18 | 1,796 | 712,348 |
| 17:01:02 | 1,796 | 712,348 |
| 17:13:02 | 1,804 | 714,387 |
| **Total** | **7,184** | **2,849,304** |

The latest report's JSON summary classified 816 visible sessions as `could not determine`; the total was a lower bound. Its full read required 13 chunks. The report warned of stale/empty worker-to-transcript matching, partial message coverage and unscanned remote hosts. Unknown sessions must not be mistaken for stopped workers.

The current public `master` source also repeats unknown rows across report sections: [`src/superclaude/cli/sweep/report.py:327-349`](https://github.com/IronbellyOrg/IronClaude/blob/master/src/superclaude/cli/sweep/report.py#L327-L349) emits the unknown rows, and [`report.py:405-439`](https://github.com/IronbellyOrg/IronClaude/blob/master/src/superclaude/cli/sweep/report.py#L405-L439) emits all non-idle rows again in the Sessions table. These source excerpts were read directly. They establish duplicated rendering, not that this is the sole cause of compaction.

**Working hypothesis, not a proven root cause:** repeatedly importing large, largely unchanged sweep tables, combined with retained summaries and repeated harness instructions, rapidly refills the coordinator's context after compaction. The actual trigger threshold, effective context limit, source of every token and role of any pruning integration are unverified. Do not attribute the trigger to a model limit solely from the observed pre-token counts.

Other verified investigation paths in the public source tree:

- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md`
- `src/superclaude/cli/sweep/probes.py`, `commands.py`, `models.py`
- `tests/sweep/` and `tests/commands/test_sweep_command.py`

Related investigations, not established duplicates or fixes:

- https://github.com/IronbellyOrg/IronClaude/issues/574: evaluation of compaction pruning, closed. Its body says it evaluated tooling rather than changing defaults.
- https://github.com/IronbellyOrg/IronClaude/issues/575: evaluation of long tool-output pruning, closed. Its body likewise distinguishes evaluation from default changes.

An all-state exact-title search found no existing issue titled with `Coordinator is compacting` at filing time.

## Done when
- Explain the observed compaction frequency with measured token/output contributors and effective compaction settings, separating IronClaude policy overhead from Claude Code behavior and any optional pruning integration.
- Make routine coordinator monitoring bounded in context cost. Preserve the full local audit report, but avoid repeatedly loading unchanged, unrelated or duplicated rows into the conversation. Any change must update the governing full-read rule explicitly, not teach agents to silently ignore it.
- Preserve safety: FIFO message processing, persistence before acknowledgment, evidence-based worker settlement, no inference of failure from absence, and honest unknown/unscanned coverage must remain intact.
- Add a synthetic regression case with roughly 800 unmatched session records and a small scoped worker set. Check that conversational monitoring output stays within an explicit documented size budget while full evidence remains available on disk and actionable worker changes remain visible.
- Re-run an equivalent bounded coordinator scenario and report compaction count, durations, input-volume growth and useful supervision progress against this baseline. Do not claim improvement from fewer reads alone without checking supervision correctness.

## Pick-up note
This issue requests diagnosis and a bounded context-cost fix, not a blanket increase of the compaction threshold or removal of supervision. The five recorded durations total over 22 minutes; their effect on end-to-end worker latency has not been separately measured. No crash, data loss, context-exhaustion stall or native-test failure is asserted.

The raw session and sweep reports remain private and are not attached. Reproduce with synthetic/public fixtures before considering any external pruning service; this issue grants no permission to upload private sessions to such a service. The issue was explicitly requested by the session owner. Its title preserves their exact spelling. Creating this issue does not authorize implementation, installations, settings changes, paid evaluation, Git pushes or project-status changes.

