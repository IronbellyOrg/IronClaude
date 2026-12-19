<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Raise the issue watcher's daily claim cap from 6 to 50 launches per rolling 24 hours, by changing the `DAY_CAP` constant and every place that states, documents or tests the number 6.

## Problem Statement

The watcher (`superclaude issue-watch run-all`, run by cron every minute) stops launching claim sessions after `DAY_CAP = 6` launches in a rolling 24 hours. On 2026-12-01 it launched six claims between 05:11 and 05:25 UTC (issues 590, 755, 771, 774, 790, 816) and from then on skipped every other approved issue with the decision reason `day_cap` (about 195 such decisions in the audit log `~/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl`, for issues such as 792, 819, 837 and 409). The next slot would only free at 05:11 UTC the following day. The owner decided in chat on 2026-12-01 to raise the cap to 50.

## User Story

As the repo owner, I want the watcher to launch up to 50 approved claims per rolling 24 hours, so that approved issues are not parked for a whole day after six launches.

## Proposed Solution

Change `DAY_CAP` from 6 to 50 in `src/superclaude/cli/issue_watch/cycle.py:36` and update everything that states or pins the number 6: the design and architecture docs that name the cap, and the tests under `tests/issue_watch/` that assert it. Keep the cap mechanism itself — the rolling 24-hour window (`record.DAY_CAP_WINDOW`, `record.py:478` on `origin/integration`), the `day_cap` skip reason, and `day_cap_count` — unchanged; only the number changes. Do not change how launches are counted (that is the separate "blocked claim counts as a launch" bug).

## Acceptance Criteria

- [ ] `DAY_CAP = 50` in `src/superclaude/cli/issue_watch/cycle.py`, and `_day_cap_reached` (`cycle.py:943` on `origin/integration`) returns true only at 50 counted launches in the rolling 24 hours.
- [ ] The `day_cap` skip reason (`audit.py:78`), the `day_cap_used` status field (`cycle.py:1632`) and the `day cap used: N` output line (`cli.py:159`) still work; only the ceiling moves.
- [ ] `DAY_CAP_WINDOW` stays 24 hours and no counting semantics change (`record.py:734` `day_cap_count` untouched).
- [ ] No doc states the cap as 6: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742`, `docs/designs/issue-watcher-setup.md:215,234,366,443`, `docs/designs/issue-watcher.md:380,794,823`, `docs/designs/issue-watcher-status-pipelines.md:149`.
- [ ] `uv run pytest tests/issue_watch/` passes with the cap at 50 (fixtures that pinned 6 rescaled).

## Out of Scope

- Changing how launches are counted (the "blocked claim counts as a launch" bug, filed separately).
- Making the cap configurable: `docs/designs/issue-watcher-setup.md:234` says the cap is "fixed in the code, not in the configuration file", and the description keeps it that way — only the number changes.
- `MAX_LAUNCHES_PER_CYCLE` (stays 1), `MAX_CANDIDATES`, the timeouts, the 60-minute lease and every other watcher constant.
- The cron schedule.
- Follow-up FU-11 in `docs/designs/issue-watcher-setup.md:679` (store growth "at the day cap"): its per-year estimate assumes 6; noting the new number there is optional wording, not a requirement.

## Components Affected (from `/sc:analyze`)

Quick-depth pass (`/sc:analyze --depth quick` flow, Grep/Glob/Read + `git show origin/integration:<path>`; the checkout is behind `origin/integration`, so every line number below is from `origin/integration`). Codegraph was not used: no readiness check could be run in this worker, so the pass stayed on Grep, Glob and Read. Codegraph: index_state=unknown, checked_at=n/a; degraded: graph:not-checked.

Source (only one line holds the number):

| File:line (`origin/integration`) | Exact line | Change |
|---|---|---|
| `src/superclaude/cli/issue_watch/cycle.py:36` | `DAY_CAP = 6` | to `50` — the only source change |
| `src/superclaude/cli/issue_watch/cycle.py:943-952` | `_day_cap_reached` … `return used >= DAY_CAP` | none (reads the constant) |
| `src/superclaude/cli/issue_watch/cycle.py:1133-1134, 1300-1301` | `raise _Skip("day_cap")` | none |
| `src/superclaude/cli/issue_watch/cycle.py:1632` | `"day_cap_used": record.day_cap_count(doc, now),` | none |
| `src/superclaude/cli/issue_watch/record.py:478` | `DAY_CAP_WINDOW = timedelta(hours=24)` | none |
| `src/superclaude/cli/issue_watch/record.py:734` | `def day_cap_count(doc: StoreDoc, now: datetime) -> int:` | none |
| `src/superclaude/cli/issue_watch/audit.py:78` | `"day_cap": ("skip", 0),` | none |
| `src/superclaude/cli/issue_watch/cli.py:159` | `click.echo(f"day cap used: {report['day_cap_used']}")` | none |
| `src/superclaude/cli/issue_watch/dispatch.py:27` | `` ``DAY_CAP`` stays per repository: the cycle of each child applies it.`` | none |

Docs (exact lines that state the number):

| File:line (`origin/integration`) | Exact line (quote) |
|---|---|
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742` | "`DAY_CAP` 6 launches per rolling 24 hours (`:36,867-876`; window `DAY_CAP_WINDOW`, `record.py:443`)" — the number and its two line references are stale even before this change |
| `docs/designs/issue-watcher.md:380` | "`max_launches_per_cycle` 1; day cap 6 per rolling 24 h" |
| `docs/designs/issue-watcher.md:794` | "for N in {1, 2, 6, 7, 50, 99}: … exactly min(N, 6) launched and the rest `day_cap`" |
| `docs/designs/issue-watcher.md:823` | "\| day cap \| 6 per rolling 24 h \| bounds sessions the owner must review \|" |
| `docs/designs/issue-watcher-setup.md:215` | "At most 6 would-launch decisions are made in any 24 hours; after that the reason is `day_cap`." |
| `docs/designs/issue-watcher-setup.md:234` | "the day cap of 6 launches in 24 hours … are fixed in the code, not in the configuration file" |
| `docs/designs/issue-watcher-setup.md:366` | "\| 0 \| decision, skip \| `day_cap` \| 6 launches already count in the last 24 hours \|" |
| `docs/designs/issue-watcher-setup.md:443` | "\| `day_cap_used` \| int \| Launches that count in the last 24 hours, out of 6 \|" |
| `docs/designs/issue-watcher-status-pipelines.md:149` | "repeated runs of one issue cannot exceed `DAY_CAP = 6` (`cycle.py:36`)" |

Tests (exact lines that pin the number):

| File:line (`origin/integration`) | Exact line (quote) |
|---|---|
| `tests/issue_watch/test_cycle.py:3152-3157` | `[CYCLE_NOW - _HOUR] * 6,` / `ids=["six_in_the_last_day", "oldest_one_second_inside_the_window", "six_now"],` (fixture of `test_six_launches_in_the_rolling_day_skip_day_cap__fr024`, `:3159`) |
| `tests/issue_watch/test_cycle.py:3177` | `_day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 5 + [CYCLE_NOW - _DAY])` (`test_the_day_cap_window_is_half_open_at_24_hours__fr024`, `:3162` — comment `:3179` "5 inside the window") |
| `tests/issue_watch/test_cycle.py:3188-3189` | `_day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 5)` + one `consumed_log` entry = 6 (`test_the_consumed_log_counts_toward_the_day_cap__fr024`, `:3183`) |
| `tests/issue_watch/test_cycle.py:4405` | `assert would == [1, 2, 3, 4, 5, 6, None]  # the 7th is the day cap` (`test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024`, `:4397`; also `:4408` decisions for `(7, 1, 2, 3, 4, 5, 6)` and `:4412` `range(6)` shadow launches) |
| `tests/issue_watch/test_cycle.py:4626,4629` | `# FR-024: no rolling 24 h window holds more than 6 launches.` / `assert len(inside) <= 6` |
| `tests/issue_watch/test_cycle.py:4638-4643` | `@pytest.mark.parametrize("count", [1, 2, 6, 7, 50, 99])` / `"""AC-10, FR-016, FR-024: one launch per cycle and six per rolling day."""` / `capped = min(count, 6)` (`test_acceptance_property`) |
| `tests/issue_watch/test_cycle.py:4674,4677` | `# is 6 per rolling 24 h, so the second day launches min(N - 6, 6) of the rest` / `second_day = min(count - capped, 6)` |
| `tests/issue_watch/test_record.py:1596,1598,1599` | `assert record.day_cap_count(doc, NOW_B) == 6  # at 6 the next issue skips day_cap` and the two `== 6` / `== 7` asserts around it (`test_ac10_day_cap_counts_every_state_plus_consumed_log__fr024`, `:1591`) |
| `tests/issue_watch/test_record.py:1604-1605` | `assert record.day_cap_count(doc, at(13, 0, 0)) == 6` / `== 5  # 11-06 13:00:01 is now 24 h` (`test_ac10_day_cap_count_drops_the_oldest_time_when_it_turns_24h_old__fr024`, `:1602`) |
| `tests/issue_watch/test_record.py:1627-1628,1634` | `assert record.day_cap_count(before, NOW_B) == 6` / `after … == 6` / `== 7` (`test_ac10_reset_keeps_the_day_cap_count_through_consumed_log__fr024_fr026`, `:1616`) |

Tests that mention `day_cap` but pin no number (no change): `tests/issue_watch/test_audit.py:79,143`; `tests/issue_watch/test_slo_helper.py:163,169`; `tests/issue_watch/test_cli.py:907,917,963` (`day_cap_used` = 2) and `:1592` (`test_reset_removes_the_entry_and_keeps_the_day_cap_count__df03` compares before/after counts). Note that other `6`s in `tests/issue_watch/test_cli.py` (exit code 6, "exactly the six commands") and `test_cycle.py` (exit precedence `2, 6, 7, 5, 3, 4`) are unrelated to the day cap and must not be touched.

## Related Issues/PRs

- #770 — the watcher hands each claim to the coordinator: this cap is the throttle on those hand-offs.
- #772 — stage flow through the watcher: claims the cap admits are what move between stages.
- #816 — W8 alert after three bad cycles: a watcher follow-up named in the description; unrelated code, same area.
- #819 — W11 one retry of an unknown launch outcome: its findings note (`.dev/issuecleanup/b/11/819/findings.md:10`) asks whether a retry counts against the six-per-day cap, so this change answers part of that question.
- #820 — W12 seven-day service-level review: will measure launch volume under the new cap.
- #534 — follow-ups from the read-only sweep, named in the description as related.
- #774 — docs refresh for the issue watcher and coordinator: edits the same doc files this change touches (`docs/designs/issue-watcher*.md`), so the two must not contradict each other.
- #717 — watcher features of issue 655 not covered by the current plan: closest open watcher umbrella issue; no issue found that already asks to raise the cap, so this is not a duplicate.

## Priority

Medium: degraded behaviour with a workaround — the cap parks approved issues for up to 24 hours, but a person can claim them by hand (the coordinator did so on 2026-12-01 for 446, 695, 718, 818 and 890), which is the Medium trigger "degraded behaviour with a workaround" in the Priority rule set of `refs/create.md`; it is not High because no documented command or gate fails.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` (plan the change on a feature branch off `origin/integration`), then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Assumption: `/sc:workflow` is the right entry point for a change this size; if the orchestrator prefers to skip planning, `/sc:implement` alone on a branch off `origin/integration` also works, since the steps below are already file-level.

Steps, in order:

- Step 1: Branch off `origin/integration` (`git fetch origin` first; the local checkout is behind).
- Step 2: `src/superclaude/cli/issue_watch/cycle.py:36` — `DAY_CAP = 6` to `DAY_CAP = 50`. This is the only source change: `_day_cap_reached` (`:943-952`), both `_Skip("day_cap")` sites (`:1133`, `:1300`), `day_cap_used` (`:1632`), `record.py` (`DAY_CAP_WINDOW:478`, `day_cap_count:734`), `audit.py:78`, `cli.py:159` and `dispatch.py:27` all read the constant or carry no number.
- Step 3: `tests/issue_watch/test_record.py` — the three `test_ac10_*__fr024` tests (`:1591`, `:1602`, `:1616`). `day_cap_count` has no ceiling, so these count window membership, not the cap: keep the window-boundary asserts as they are where they prove the half-open 24 h window, and change only the counts and comments that state 6 as the cap (`:1596` "at 6 the next issue skips day_cap", `:1604`, `:1627-1628`, `:1634`). Assumption: these fixtures may keep six entries with the comment reworded, since nothing in `record.py` depends on `DAY_CAP`; re-scaling to 50 entries is also acceptable if the reviewer prefers the fixture to mirror the cap.
- Step 4: `tests/issue_watch/test_cycle.py` — rescale the cap-pinning tests: `test_six_launches_in_the_rolling_day_skip_day_cap__fr024` (`:3149-3157`: 50 in-window entries instead of 6; rename the test and its parametrize ids, keeping one boundary case one second inside the window), `test_the_day_cap_window_is_half_open_at_24_hours__fr024` (`:3177`: 49 in-window + one exactly 24 h old, still launches), `test_the_consumed_log_counts_toward_the_day_cap__fr024` (`:3188`: 49 entries + one `consumed_log` = 50, then `day_cap`), `test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024` (`:4397-4412`: 51 cycles, `would` ends with `None` at the 51st, 50 shadow launches), the rolling-window assert (`:4626,4629`: `<= 50`), and `test_acceptance_property` (`:4638-4677`: `capped = min(count, 50)`, `second_day = min(count - capped, 50)`, the docstring and both comments to 50; with the cap at 50 the 99-issue case launches 50 on day one and 49 on day two, so keep 48 cycles per day only if the clock advance still covers 24 h — at one cycle per 30 minutes, 48 cycles is exactly 24 h, so the cycle counts stay and the `count` parametrization `[1, 2, 6, 7, 50, 99]` still exercises under, at and over the cap).
- Step 5: Docs — `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742` ("`DAY_CAP` 50 launches per rolling 24 hours", and refresh its stale `cycle.py:867-876` and `record.py:443` references to the current lines while editing that cell); `docs/designs/issue-watcher.md:380`, `:794` (`min(N, 50)` and the N set), `:823`; `docs/designs/issue-watcher-setup.md:215`, `:234`, `:366`, `:443`; `docs/designs/issue-watcher-status-pipelines.md:149` (`DAY_CAP = 50`).
- Step 6: Grep for leftovers: `git grep -n 'DAY_CAP\|day_cap\|day cap' -- src docs tests` and check every hit that still says 6; also `git grep -n 'six launches\|6 launches' -- docs tests`.
- Step 7: Regression gate (below), then `/sc:pr-submit --monitor 3 --head <branch>` against `integration`, and verify the printed URL is `https://github.com/IronbellyOrg/IronClaude/pull/N`.

## Test plan

- Tests to add or change: no new test file; the existing FR-024 tests already cover the cap and only need rescaling — `tests/issue_watch/test_cycle.py`: `test_six_launches_in_the_rolling_day_skip_day_cap__fr024` (rename, e.g. `test_fifty_launches_in_the_rolling_day_skip_day_cap__fr024`), `test_the_day_cap_window_is_half_open_at_24_hours__fr024`, `test_the_consumed_log_counts_toward_the_day_cap__fr024`, `test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024`, `test_acceptance_property`, and the `len(inside) <= 6` assert in the long-run no-double-launch test; `tests/issue_watch/test_record.py`: `test_ac10_day_cap_counts_every_state_plus_consumed_log__fr024`, `test_ac10_day_cap_count_drops_the_oldest_time_when_it_turns_24h_old__fr024`, `test_ac10_reset_keeps_the_day_cap_count_through_consumed_log__fr024_fr026` (comments and, where they state the cap, counts). Assumption: no test asserts the cap through the CLI `status` output at a value above 2 (`test_cli.py:917,963` use 2), so `test_cli.py` needs no change.
- Regression gate: `uv run pytest tests/issue_watch/ -v` first, then the full `uv run pytest`, `make lint` and `make verify-sync` (the last matters only if a `src/superclaude/` primitive mirror is touched; this change touches package code and docs, so `make verify-sync` should still pass unchanged).
- How a reviewer verifies: run `uv run pytest tests/issue_watch/ -q` — all green, including `test_acceptance_property` at count 50 and 99; run `git grep -n 'DAY_CAP' -- src` and see `DAY_CAP = 50` as the only definition; run `git grep -nE 'day cap of 6|cap 6|out of 6|6 launches|min\(N, 6\)|<= 6' -- docs tests` and get no day-cap hit; optionally `uv run superclaude issue-watch status` still prints `day cap used: N` unchanged.

<!-- sc:issue:create template=issue-feature-simple -->
