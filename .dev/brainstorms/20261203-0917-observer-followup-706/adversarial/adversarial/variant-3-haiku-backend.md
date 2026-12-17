# SPEC: Observer follow-up for issue 706

## Status and scope
- Persona: backend; contract-first recommendations, not recorded owner approval.
- Recommended bundle: item 1 **a**; item 5 **b**; item 7 **b + d**; read-only rule **b**, with no writes implemented here.
- The owner must confirm this bundle together with the architecture evaluation in issue 727.
- This issue specifies session summaries, issue/PR links and named steps; it does not implement controls.
- Unknown facts remain unknown; missing evidence never means completion, approval or permission.

## Evidence and Orca capability register
- E1: `/home/coder/workspaces/worktrees/IronClaude/issue-706/src/superclaude/cli/sweep/report.py:809-927` defines existing JSON output.
- E2: `/home/coder/workspaces/worktrees/IronClaude/issue-706/src/superclaude/cli/sweep/models.py:226-252` defines session identity and report-only dimensions.
- E3: `/home/coder/workspaces/worktrees/IronClaude/issue-706/src/superclaude/cli/observe/adapter.py:29-50` defines command templates and forbidden tokens.
- E4: `/home/coder/workspaces/worktrees/IronClaude/issue-706/src/superclaude/cli/observe/view.py:44-134` defines existing disclosures and read-only presentation.
- E5: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/enrichment/codebase-context.md:5-28` records the bounded code investigation.
- E6: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/seed-brief.md:13-45` supplies owner history, scope and choices.
- VERIFIED, repository only: E3 contains worker-list, discovery and question-read templates; this verifies adapter definitions, not installed Orca behavior.
- UNVERIFIED: whether those Orca operations work in the installed runtime; no Orca command was executed.
- UNVERIFIED: whether Orca supports session focus, native deep links or a browser route; no opening mechanism is claimed.
- UNVERIFIED: an Orca feed for watcher health, recommendation text, issue/PR associations or named steps.
- VERIFIED, repository only: E2 has local dimensions; these are not evidence of Orca API fields.
- All extensions below are proposed sweep/observer contract fields, never claimed Orca fields.

## Decision 1: data source
- Recommend **a: sweep JSON v1 plus additive keys**, consumed as a completed read-only snapshot.
- Why: E1 already exports classification evidence; E5 records additive-key precedent without a version bump.
- Cost: medium; extend the producer, validate identity joins and test old/new consumer compatibility.
- Risk: strict old consumers may reject added keys; test them and revisit option b if compatibility cannot be preserved.
- Accepting sweep-derived facts explicitly widens the original Orca-only boundary to include sweep's file/git-derived evidence.
- Read-only is not Orca-only; this choice does not authorize observer-side git, transcript or contract collection.
- The observer reads a separately published snapshot; it shall not launch sweep on each refresh.
- Unlocks item 2 with sourced summaries, item 3 with explicit associations and item 4 with explicit steps.
- Choosing a format does not supply missing evidence: unsupported fields remain unknown, not inferred.
- Alternative b: v2 makes breaking changes explicit but adds migration work; reserve it for incompatible semantics.
- Alternative c: report parsing is initially cheap but breaks when wording/layout changes; reject it as a machine contract.
- Alternative d: independent collection duplicates policy and reconciliation; reject it because sweep/view disagreement becomes routine.
- Owner question: “May the dashboard read an extended sweep snapshot, including facts sweep reads from files and git, instead of collecting those facts itself?”
- Answer a — Add fields to sweep version 1 and let the dashboard read them; existing fields keep their meaning.
- Answer b — Create sweep version 2 and migrate the dashboard to a separate breaking contract.
- Answer c — Extract facts from the written report and accept dependence on its wording and layout.
- Answer d — Give the dashboard its own collection logic and pay the extra cost of keeping it aligned with sweep.

## Decision 5: opening a session
- Recommend **b: disclose that this view cannot open sessions** in this release.
- Why: a supported Orca opening mechanism is UNVERIFIED; E3 establishes no opening template.
- Cost: low; show the limitation and selectable session identifiers backed by collected evidence.
- Risk: extra manual navigation; do not compensate with guessed commands or fabricated links.
- Unlocks items 2–4 as inspection features without making opening support a release dependency.
- Alternative a needs documentation evidence and a permitted runtime test of the exact mechanism; both are absent.
- Owner question: “Should this release say it cannot open sessions, or wait for a supported opening method to be proved?”
- Answer a — Enable session opening only after a supported method is verified; until then opening stays unavailable.
- Answer b — Ship session details now and plainly say that opening a session is not supported here.

## Decision 7: recommendation text and watcher state
- Recommend **b: read-only recommendation text**, together with **d: leave watcher state out**.
- Why: explain sweep classifications without adding controls; an Orca watcher-state feed is UNVERIFIED.
- Cost: medium for deterministic text templates and evidence links; low for excluding watcher state.
- Risk: advice may look like permission; every suggestion shall say “Suggestion only; no action taken.”
- Unlocks item 2 by explaining observed conditions and item 4 by explaining recorded steps; item 3 needs no recommendation feature.
- A link to a PR or issue does not prove that changing it is safe.
- Alternative a shows navigation and facts only: less maintenance, but less explanation.
- Alternative c needs a separately verified watcher source, timestamp and scope; otherwise it can show only unavailable.
- Owner question: “Should the dashboard explain suggested next steps without doing them, and should watcher status be included only when a reliable source exists?”
- Answer a — Show navigation and facts only; do not add suggested-next-step text.
- Answer b — Show evidence-backed suggestions as text only; never run or queue them.
- Answer c — Include watcher status when its source and freshness rules are verified; otherwise label it unavailable.
- Answer d — Leave watcher status out of this release, including counters and implied running/stopped claims.
- Choose one of a/b and one of c/d; recommended answer: b + d.

## Decision: read-only now, future interaction
- Recommend **b: prepare for two-way**, limited here to documenting separation between observations and future controls.
- E6 records the owner's two-way direction and issue-727 write gate; this recommendation reverses neither.
- Cost: low; retain the read-model boundary without adding endpoints, queues, credentials or disabled action handlers.
- Risk: “prepare” could hide extra scope; acceptance shall reject any new action execution path.
- Unlocks items 2–4 entirely in the read model; they need neither command permissions nor write contracts.
- Alternative a, if permanent, conflicts with the future direction recorded in E6; it does not reduce current display work.
- Owner question: “Should this release stay read-only with future controls kept separate in the design, or should the dashboard remain permanently read-only?”
- Answer a — Keep the product read-only and do not plan a command side in this specification.
- Answer b — Keep this release read-only, separate future controls in the design, and wait for issue 727 before adding writes.

## Proposed machine contract
- Everything in this section is proposed; existing output lacks the new detail fields (E1).
- FR-1: Preserve `schema_version = 1`, existing keys, types, enum meanings and classification semantics; add optional fields only.
- FR-2: Add `observer_detail` to each row; legacy snapshots without it shall render existing facts and mark new facts unknown.
- FR-3: Its fields shall be `run_id`, `session_id`, `worktree_path`, `summary_text`, `links`, `steps`, `dimensions`, `recommendation_text`, `provenance`.
- FR-4: Identity/text fields shall be strings or null; links/steps shall be arrays or null; dimensions/provenance shall be objects or null.
- FR-5: Absent/null means unknown; empty links/steps means none found only when that field's coverage is complete.
- FR-6: Dimensions shall expose E2's nine fields as strings/null; optional `freshness_age_s` shall be nonnegative numeric/null; retain existing `policy` separately.
- FR-7: Each supplied field shall have provenance: source name, observation timestamp, inert evidence reference and coverage (`complete`, `partial`, `unknown`).
- FR-8: Provenance shall distinguish Orca-, transcript-, contract- and git-derived facts; synthetic fixtures shall say `fixture`.
- FR-9: Row IDs shall be unique within the snapshot; duplicates invalidate the snapshot instead of silently merging sessions.
- FR-10: Match sessions across refreshes by explicit run/session identity, never by list position, directory or similar labels.
- FR-11: A supplied worktree path shall match exactly one worktree entry; absent, unmatched or ambiguous joins shall display unknown.
- FR-12: Install each validated snapshot as one unit; never join a row from one publication to worktrees or steps from another.
- FR-13: Association fields shall not be guessed from branch names or terminal titles; missing identity prevents cross-refresh continuity claims.

## Items 2–4: display requirements
- FR-14: Each session detail shall show summary, observation time and coverage; absent text shall display “Summary unavailable”.
- FR-15: Summary text shall quote or deterministically summarize evidence; no new model call or speculative narrative is required.
- FR-16: A link shall contain `kind` (`issue`/`pull_request`), `url`, `repository`, positive integer `number` and provenance.
- FR-17: Accept only HTTPS GitHub issue/PR URLs matching all explicit association fields; invalid links shall not be activated.
- FR-18: Links shall cause no background fetching or mutation; ordinary web navigation does not establish an Orca session-opening capability, which remains UNVERIFIED.
- FR-19: A step shall contain row-local `step_id`, display `name`, nonnegative integer `order`, `state` and provenance.
- FR-20: Allowed step states: `pending`, `running`, `blocked`, `succeeded`, `failed`, `unknown`; unsupported values map to unknown with a diagnostic.
- FR-21: Order steps by order then ID; duplicate step IDs invalidate that row's steps, not unrelated facts.
- FR-22: Use dim/blue/yellow/green/red/neutral respectively for those states; always print the state word as well as color.
- FR-23: Step success shall not imply acceptance, approval or passing tests; show those independently only when sourced.
- FR-24: Recommendation text shall use supplied evidence or a deterministic classification-rule template; missing/stale support suppresses the suggestion.
- FR-25: Recommendations shall have the no-action disclaimer and no executable buttons, key bindings or queued requests.
- FR-26: Never derive watcher state from report age, source availability or report existence; recommended option d omits it entirely.

## Integrity, idempotency and operations
- FR-27: The producer shall publish by atomic replacement; the consumer shall never install a partly written snapshot.
- FR-28: Enforce a proposed 8 MiB input limit, strict JSON parsing and supported major-version checks; reject duplicate object keys.
- FR-29: Reject invalid timestamps and inconsistent collection windows; isolate malformed optional details with visible warnings.
- FR-30: Re-reading identical bytes shall preserve row identities, order and facts, except displayed age; refresh shall cause no business side effects.
- FR-31: Within the same scope, ignore older collection-end timestamps; equal timestamps with different contents shall report a publication conflict.
- FR-32: On read/validation failure retain last-good data with an error/stale label; without last-good data show unavailable.
- FR-33: Refresh shall fit the 15-second cycle budget reported in E5; permit no overlapping refreshes or unbounded retry loops.
- FR-34: Use collection-end time and a proposed 45-second stale threshold; timestamps over five seconds in the future shall show clock skew.
- FR-35: Diagnostics shall be bounded and identify read/schema/join/freshness errors without logging source bodies or credentials.
- FR-36: Persist/export only allow-listed observer fields, never the raw sweep object: its existing `asks` include question bodies (E1).
- FR-37: Question bodies shall remain screen-only in the observer; exclude them from exports, snapshots, diagnostic logs and new persistent caches.
- FR-38: Preserve the existing gated question display separately; this new session-detail feed shall not add a question collector or copy persisted asks.
- FR-39: Sanitize terminal controls before display; validate identities and URLs before sanitization can conceal differences.
- FR-40: Read only the configured local regular file; reject symlinks/non-regular files and never execute content-supplied paths or commands.

## Constraints and deferred scope
- C-1: No approve, dispatch, retry, merge, message, Run binding, acknowledgement or session-opening implementation here.
- C-2: Owner acceptance of inherited sweep provenance is required before broadening the Orca-only boundary; no direct observer file/git collection.
- C-3: Render at 160, 116 and 80 columns; ASCII and NO_COLOR shall retain state words and unknown/stale meaning.
- C-4: Retain unavailable-fact notices until evidence supports each field; fixtures never establish production capabilities.
- C-5: Scale tests and three guide fixes are independent work, not blocked by these decisions.
- C-6: “Prepare” authorizes no migration, action journal, idempotency-key store or speculative command API.
- C-7: Future writes need issue-727 clearance plus authorization, concurrency and replay/idempotency contracts; none is supplied here.
- C-8: Existing sweep artifacts may already contain asks; this issue prevents new observer copies, not retroactive deletion of producer artifacts.

## Verification and release gates
- V-1: Record four owner choices; generated recommendations or fixtures shall never count as approval.
- V-2: Load legacy and extended v1 fixtures; unchanged existing fields shall produce identical existing facts.
- V-3: Exercise strict existing consumers against added fields; failure requires compatibility repair or renewed owner choice b.
- V-4: Read identical input twice; assert equal identities, summaries, links, step order and zero command-side calls.
- V-5: Test duplicate rows/JSON keys, ambiguous joins, unknown enums and malformed optional fields against the stated rejection rules.
- V-6: Test missing, truncated, oversized, symlink and non-regular inputs; assert bounded failure and visible last-good retention.
- V-7: Test older, equal-but-different and future-dated publications; assert no silent rollback, mixed snapshots or false freshness.
- V-8: Test unsafe URLs and terminal controls; assert no execution, guessed associations or uncontrolled network requests.
- V-9: Export while a question body is visible; assert that exact body is absent from export, snapshot and diagnostics.
- V-10: Test 50/80/100 sessions across 5/8/10 Runs at all three widths, ASCII and NO_COLOR; report cycle time and clipping behavior.
- V-11: Inspect test-double operations; assert no sweep launch during refresh and no new Orca action templates.
- V-12: Show “Opening sessions is unavailable here”; an Orca opening mechanism remains UNVERIFIED until separately proved.
- V-13: Check recommendation disclaimers and watcher omission for b + d; no controls shall be reachable.
- V-14: Items 2–4 may ship explicit unknowns; complete summaries, links and steps remain blocked until producer evidence and contract tests exist.
