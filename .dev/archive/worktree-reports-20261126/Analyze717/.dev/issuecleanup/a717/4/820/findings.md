# Findings: issue 820 (W12, seven-day service-level review, FU-10)

## Relevancy
Real and time-bound, but the four numbers cannot all be produced from the live audit today.
- Built: `slo_numbers` and `SloNumbers` (`src/superclaude/cli/issue_watch/cycle.py:1477-1545`; function at `:1497`), tested in `tests/issue_watch/test_slo_helper.py`. Codegraph callers of `slo_numbers` are only that test file: no production caller and no CLI verb.
- Documented: an owner-run snippet that reads `audit.jsonl*` and the store (`docs/designs/issue-watcher-setup.md:448-471`, section 10.5) and "Review the numbers after the first 7 days live (follow-up FU-10)" (`:471`, `:677`; `issue-watcher.md:869`).
- Timing: the first real cycle was 2026-11-23T21:56:04Z (reviewer read of the live audit, `~/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl`), so the seven days end 2026-11-30T21:56Z. Today is 2026-11-24, so about six days remain. "Created at switch-on" can no longer be met; the review entry must be created now.
- Live data problem (verified read-only with `jq`, 2026-11-24): the IronClaude audit has no decision with reason `launched`. The two real launches were recorded as `launch_unknown` (issues 597 and 751) and then `claimed`. `slo_numbers` builds `approval_to_launch_p95_s` and `claimed_within_lease_share` only from `launched` decisions (`cycle.py:1520-1527`), so running the snippet today gives those two as `None`. `stale_count` would be 0. Only `cycle_exit0_share` has data (about 1373 exit 0, 2 exit 6, 2 exit 7). This follows from the unknown-outcome problem described in #819.
- The approval basis still matches the adopted design: the `Approved` field is the approval (`first_run.py:17-18`).

## Value
- Gives: the owner's evidence to keep the watcher on, and the only planned check of the live service level.
- Depends on it: nothing in code; it feeds the keep-on decision and informs FU-11 (W13, #821, store size; the audit grows about 1.9 MB a day, mostly repeated `level_gated` and `already_dispatched` lines, per the reviewer's read).
- Without it: the live watcher runs without a recorded review. The 2 `lock_missing` cycles are already explained (the first two cycles, before the lock file existed, per the reviewer's read of the audit); the 2 `launch_unknown` cycles are not an alert, they self-healed (see #819).
- Optional extra: a `status` field so the review needs no snippet.

## Contradictions
- "Done when: a written review of the four numbers" cannot be met by running the snippet today (two numbers empty, see Relevancy), and "created at switch-on" is past. Not an architecture conflict.
- With the adopted design: none. The item's plan references (S11-F19, S12-F33) come from the unification plan that PR 729 did not adopt, but the requirement is FU-10 in the adopted docs (`setup.md:677`, `issue-watcher.md:869`).
- WORKER-CONTRACT.md and DECISIONS.md/VERDICT.md: none found (case-sensitive grep for "SLO" and "slo_numbers" in `DECISIONS.md` finds nothing). The owner-decision rule (decisions given in chat, recorded by an agent; WORKER-CONTRACT.md:57) applies to "decides whether to keep it on".

## Conflicts with other open issues
- #819 (W11): blocks the two empty numbers. The parse/launch-reply fix there is what makes `launched` decisions appear; alternatively `slo_numbers` could count an `unknown` entry that later becomes `claimed`.
- #816 (W8): also makes `issue-watch status` read the audit log; an optional W12 `status` field overlaps it. #814 (W6): checks that every cycle ends with exit 0 or a named reason, overlapping the exit-0 share.
- #821 (W13) reads the same store; #818 (W10) shares the live evidence; independent work.
- #777 (map manual pieces to automate) and #757 (coordinator sweep outside the session): a scheduled review could be one of the automated pieces; no duplicate.
- No issue already covers the review itself (checked with `gh issue list --state open`).

## Recommended priority
P2: due 2026-11-30 and the only service-level check, but nothing breaks if it runs a few days late.

## Recommended complexity and size
simple, S: the review is a one-off (run the snippet, write a dated entry), but with the live audit as it is, either `slo_numbers` must change to count unknown-then-claimed (small code change plus tests, S) or the review must wait for the #819 reply-shape fix.

## Suggested action
keep open with changes: (1) replace "created at switch-on" with "created now, due about 2026-11-30" (the owner picks the anchor: enabled at 21:44Z, first cycle 21:56Z, or first exit-0 cycle 21:58Z on 2026-11-23); note that missed cron runs (for example only 41 cycles in the 11:00Z hour of 2026-11-24) leave no audit line, so the exit-0 share cannot see them; (2) say plainly that the review needs an owner choice: count unknown-then-claimed in `slo_numbers`, or accept two empty numbers and wait for the #819 fix; (3) state the dependency on #819; (4) keep the optional `status` field as a separate follow-up, coordinated with #816; (5) drop the unification-plan row references. The owner decides.
