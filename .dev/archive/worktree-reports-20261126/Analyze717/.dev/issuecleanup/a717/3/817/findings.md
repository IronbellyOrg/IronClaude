# Findings: issue #817 (W9, cheaper GitHub reads with conditional requests, FU-5)

Checked 2026-11-24 on branch `ironbelly/Analyze717` at `f2894fc44`. Code path read: `src/superclaude/cli/issue_watch/`.

## Relevancy

Deferred by design and not yet shown needed; the item's "Done when" does not fit the code as it stands.

- Nothing built: `grep` for `ETag`, `If-None-Match`, `etag` in `src/superclaude/cli/issue_watch/` finds nothing (the only ETag code in the repo is `src/superclaude/skills/ccsession-tag/models.py:262-274`, an unrelated model-list fetch). FU-5 is a deferred row "When the call budget is under pressure" (`docs/designs/issue-watcher-setup.md:672`; `docs/designs/issue-watcher.md:864`).
- The budget exists and is counted: `CALL_CAP = 35` with 4 reserved (`github.py:49-53`), `CallBudget` (`github.py:530-560`), `gh_calls` in every cycle audit line (`audit.py:166`, `audit.py:189`, `cycle.py:1283`). So "measure pressure first" is possible today. Real numbers from a live run: UNVERIFIED (not found in the files I read).
- Shape of the reads: discovery is `gh issue list ... --json` (GraphQL, `github.py:256-275`), the event and comment pages are REST (`github.py:270-296`), the edits and Project reads are GraphQL (`github.py:313-340`). Conditional requests work on REST only; GraphQL has no ETag. So the issue-list read the item targets ("an unchanged issue list costs no call budget") cannot be made conditional with the current argv. UNVERIFIED: whether `gh api` surfaces a 304 as an error exit; I did not run it.
- Multi-repo pressure from `run-all` (FR-11, `SPEC.md:201`) is real but unmeasured.
- No PR or other issue builds it (`git log` of `issue_watch/`).

## Value

- Gives: fewer rate-limit-counted calls per cycle when nothing changed (a 304 does not count against GitHub's primary limit per GitHub docs; UNVERIFIED here).
- Depends on it: nothing; it is an optimisation behind a trigger.
- Without it: the poll stays inside the cap of 35 per issue set; if pressure appears, W4 (backoff, #812) and the cap already protect the account. A shared 5,000/hour login is also used by other tools (a rate-limit notice appeared in this very session), which is the real pressure source and is not removed by this item.

## Contradictions

- Against the item's own "Done when": it says the audit line shows `gh_calls` falling, but `CallBudget.spend` counts every call that is made (`github.py:540-552`), including a call that would return 304. `gh_calls` falls only if the call is skipped, not if it is conditional. The text needs a separate counter (for example conditional hits) or a different acceptance check.
- State rules: an ETag per issue needs storage. `NFR-002`/D09 keep GitHub text out of the store and audit (`debates/D09/VERDICT.md:49`); an ETag is an opaque string, not issue text, but cached bodies would break the rule. The store schema is pinned in the plan at S12 (`SPEC.md:496`, FR-67; the 2026-11-24 #717 review calls S12 an unconfirmed reference after PR #729), so new keys need a schema change, and the loader rejects unknown keys (per the S12 rollback note).
- No decision forbids it: `DECISIONS.md`, `SPEC.md` and the VERDICT files hold no row on ETag or conditional reads (grep).

## Conflicts with other open issues

- #812 (W4, backoff for GitHub throttling): overlap. Same file `github.py`, both gated on captured real replies; one live capture serves both. Decide together.
- #813 (W5) and #814 (W6): no blocking link. The #717 backlog review of 2026-11-24 (next step 5, Dependencies) says only that W4/W9 wait for "measured evidence" (captured throttle and call-budget numbers), and that #450's closure changes the earlier view that W5/W6 gate the rollout. The blocker is the measurement, not those issues.
- #822 (W14): none. #809 (W1): none.
- #818 (W10), #819 (W11): none, all are live-test follow-ups.
No duplicate of W9 found among open issue titles.

## Recommended priority

P3: a deferred optimisation with an unmeasured trigger.

## Recommended complexity and size

complex, L: per-read ETag storage in the store (schema change), REST-only coverage, 304 handling in the typed-read layer and budget accounting, plus fixtures captured live.

## Suggested action

keep open with changes: (1) rewrite "Done when" so it does not rely on `gh_calls` falling (add a conditional-hit count, or measure skipped calls); (2) state that GraphQL reads (issue list, edits, Project) are out of scope or need another method; (3) name the measured trigger (for example `gh_calls` above a stated share of `CALL_CAP` over 7 days from the audit log) and keep it blocked behind that measurement (not behind #813 or #814); decide it together with #812.
