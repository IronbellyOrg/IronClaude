# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261217-205926

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.70          # mean of the two blind-calibrated reviewer cards (0.77, 0.62); the Tier 1 card calibrated at 0.65
citations_total: 37                  # 27 file:line citations (C01-C27) plus 10 inferred-requirement rows (C28)
citations_revalidated: 37
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread  # more than 20 citations, but the validator re-read every one
coverage_degraded: parsed-sparse
```

Why `partial`: the adversarial merge returned `status: partial` (agreement 85.7% of diff points, threshold 80%, but convergence is BLOCKED_BY_INVARIANTS: INV-001, INV-002, INV-003 are HIGH and unaddressed, and depth standard has no Round 3). Also recorded, not gating: reviewer 1's first findings block failed validation (two claims over 300 characters) and its single re-ask fixed one of the two, so its block stayed invalid for the panel pre-check; its findings still reached the debate through the legacy card. The evidence validator dropped nothing out of 37 (`zero-drop-flag: true`, logged as an audit flag, not a clean signal).

Tier route: Tier 1 card calibrated at 0.65 (rule 6) and the parse-density guard fired (inferred 10 above parsed 4), with S_dev_density 0.2857 (rule 5), so the run escalated (`artifacts/tier_decision.yaml`). Tier 2 engine: panel (default), template `@wonsol`, anthropic-only: 2 reviewers (sonnet analyzer, haiku qa); the third seat had no model left. Calibrator class opus (full diversity). Executor class unknown. Reviewer 2 self-reported "OpenAI GPT" against the pinned haiku seat (`identity_mismatch_suspected: true`).

## Inferred requirements (Pass 2)

Coverage (UC-1): parsed requirements 4 (REQ-1444001 to REQ-1444004), all exactly matched to a `Covers:` line; `coverage_pct` 1.0. Inferred rows 10; union coverage `coverage_pct_union` 0.7143; `S_dev_density` 0.2857. The four rows the word-overlap rule left unmatched (INF-003, INF-004, INF-005, INF-010) are lexical misses: the qa reviewer found them covered in substance by Tasks 8, 9, 2/4 and 3. All ten quotes were re-read against their spec lines by the evidence validator: none dropped, so the three union figures stand.

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | Replace the model `gpt-6-astra` with `gpt-6.3-astra` (display name "GPT 6.3 Astra") in the same place it holds today: second in Tier 0 after Claude Fable 5.1, same 850000 window, same `xhigh` effort setting. | source.md:15 | containment 0.71, Task 6 |
| INF-002 | No tier is added or reordered and no other model changes. | source.md:15 | containment 0.60, Task 3 |
| INF-003 | The work is two pull requests merged in order: IronClaude first (...), then a separate Coder pull request that changes two lines of `defaults.sh` plus the checksum, `VERSION` and `CHANGELOG.md`. | source.md:15 | none by wording (0.50); covered by Tasks 1-8 |
| INF-004 | Real-model proof is required: a ccsession launch on Astra 6.3 must show Astra 6.3 answered and that the 850000 window and effort setting work. | source.md:15 | none by wording (0.57); Task 9 (see MF-1, MF-2) |
| INF-005 | Old model IDs stay in historical evidence and the old explicit alias stays routable while the gateway lists it. | source.md:15 | none by wording (0.50); Constraints, Tasks 2 and 4 |
| INF-006 | Part B's pull request is a separate Coder issue and worktree, and this issue stays open until both are merged. | source.md:15 | containment 0.77, Task 8 |
| INF-007 | `version` (line 3, `2026-12-10.1`) must increase so the update beats cached data | source.md:21 | containment 0.67, Task 1 |
| INF-008 | No code change proposed | source.md:22 | containment 0.67, Task 1 |
| INF-009 | update status, keep old evidence, invent no scores or prices | source.md:23 | containment 0.88, Task 6 |
| INF-010 | some Astra inputs outside the quoted ranges (for example tiers `:682-686`, `:3905-3948`) need a keep-or-change decision | source.md:26 | none by wording (0.25); Constraints and Task 3 |

## Verdict and findings

**Verdict: the plan is not ready to implement as written: 2 blocking findings (MF-1, MF-2), both in how the plan handles the real-model proof (spec requirement REQ-1444003). Every other requirement is covered.** Counts: blocking 2, label_high 0, medium 4, note 4. Merged document: `adversarial/merged-verdict.md` (machine form `adversarial/merged-verdict.yaml`); base card reviewer-1 (combined score 0.8625 against 0.7239; scoring validated by `validate_scoring.py`).

Paths below are repo-relative. PLAN = `.dev/tasks/to-do/TASK-WF-issueSummary-20261217-205926/TASK-WF-issueSummary-20261217-205926.md`, SPEC = `.dev/tasks/to-do/TASK-WF-issueSummary-20261217-205926/source.md`.

### Finding MF-1 (Blocking): no gate between the proof and the rollout

- **Location:** PLAN:127-130 (Task 8), PLAN:137-144 (Task 9)
- **Spec section:** SPEC:40 "Confirm compatibility with the unchanged 850000 window and carried-over effort setting before rollout"; SPEC:28 "distribution installs the release in running workspaces after merge"
- **Evidence:** Task 8 lists the merge order "exactly as listed" and nothing stops the Coder merge until the proof exists. Task 9 says its launch "needs both pull requests merged and the workspace updated". `tier_env()` reads the workspace env fresh on every launch (`src/superclaude/skills/ccsession-tag/models.py:459-471`), so a test workspace with a slot override can run the launch before any Coder merge.
- **Classification:** Blocking (changes a named decision: the hand-off order and Task 9's precondition)
- **Remediation:** Add to Task 8 "do not merge the Coder pull request until Task 9's launch file reads `works`, or the owner accepts the risk in writing on issue 1444", make Task 8 depend on Task 9, and replace Task 9's precondition with "a test workspace holding the slot override and the Task 5 key".

### Finding MF-2 (Blocking): Task 9's `works` cannot be established as written

- **Location:** PLAN:139-144
- **Evidence:** the `works` file only has to list the requested and served ids, any substitute, the window and the effort observation; there is no pass condition and no `failed` state. In tier requests the proxy switches silently to the next Tier 0 model on "unknown provider for model" and on usage errors (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:399-410`, log line `:957`), and the repository says response ids are not provider-identity proof (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:367-368`); the window on a launch is the configured slot value (`models.py:741-742`). [INFERRED] Whether a `--model gpt-6.3-astra` launch also switches silently was not verified; the proxy log line and the gateway request log are the observations to name either way.
- **Classification:** Blocking (changes the acceptance check the requirement rests on: a substituted answer or a config echo would be recorded as `works`)
- **Remediation:** define `works` as served id equal to requested id (source: proxy log and gateway request log), no substitute, window 850000 observed from the slot source `T0Model02`, effort accepted; add `failed`; the inventory file needs the same three states.

### Medium findings (MF-3 to MF-6)

- **MF-3** PLAN:78 with PLAN:23: the red-green check reverts Task 1's edit temporarily but names no method, and no commit is allowed. Use the existing `monkeypatch.setattr(models, "BUNDLED", ...)` pattern (`tests/unit/test_ccsession_tiers.py:384`) or `git show HEAD:<path>`, and add a restore step.
- **MF-4** PLAN:73-77, SPEC:15, `models.py:741-745`: the retired id is pinned to window 200000 with the "not in any tier" warning; the spec only says the alias stays routable, so the owner should confirm. Also pin the third window outcome: the new id with no slot resolves 1,000,000.
- **MF-5** `models.py:59-62` and `:303`, PLAN:127-130: the picker data is fetched from the master raw URL, so the picker entry reaches non-tier users at the person-run integration-to-master release, which the hand-off should name as a rollout step (the fault-finder graded this HIGH; it is Medium here because the pull request itself does not release the data).
- **MF-6** PLAN:88, 94, 100, 127, 139-144 and `src/superclaude/cli/install_user_setup.py:253-259`: no path exists if Task 9 ends `failed`; Task 8's between-merges note omits that the new id resolves 1,000,000 before the slot changes; the test workspace conflicts with Task 5's "do not edit any installed user settings file".

### Notes (MF-7 to MF-10, form only)

- **MF-7** PLAN:100: say "per issue 1444, read 2026-12-17" instead of presenting the gateway check as the plan's own; the dated claim is in `.dev/issues/1444/description.md:3` (Variant 1's blocking finding was downgraded after the debate).
- **MF-8** MODEL-TIERS table 2a intro and the position of an `n/a` row (`MODEL-TIERS.md:144-147`).
- **MF-9** the Task 2 cite "line 1108" is the list opener; the Astra entry is at `tests/unit/test_ccsession_tag.py:1110`.
- **MF-10** the plan hard-codes 2026-12-17 in the Task 6 footnote and the version value.

### Unaddressed invariants (convergence blocked)

INV-001 (IronClaude's own data release is ungated; carried as MF-5), INV-002 (substitute not observable; carried in MF-2), INV-003 (observed window equals configured window; carried in MF-2). All HIGH, UNADDRESSED, listed in `adversarial/adversarial/invariant-probe.md`; the other nine probe findings are folded into MF-1 to MF-10.

### Not verified

The live gateway, the Coder repository, Claude Code's handling of per-model effort for an id installed only through user settings, and whether a named-model launch switches silently. The reviewers and the fault-finder did not check them either.

## Inferred-claim audit

- `citations_inferred: 1` (the MF-2 scope note about named-model launches)
- Inferred-fraction: `1 / 37` = 0.03

No WARN: below the inference threshold.

## Recommendations

### Recommendation R-001: Add a proof gate to the Coder hand-off (fixes MF-1, MF-5, MF-6)

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261217-205926/TASK-WF-issueSummary-20261217-205926.md`, Task 8
- **Change:** add the line "Do not merge the Coder pull request until `./artifacts/t9-real-model-launch.md` reads `works`, or the owner accepts the risk in writing on issue 1444"; add `Depends on: Task 9`; add that the IronClaude data release to master is itself a rollout step and that before the slot changes `--model gpt-6.3-astra` resolves 1,000,000.
- **Verifier:** re-read Task 8 and its acceptance bullets; the merge-order bullet names the gate; the plan gate passes again (`E-GATE` would fire on a `Depends on` naming a higher task, so Task 9 must be moved before Task 8 or the dependency expressed in Task 8's text only).
- **Linked deviation(s):** MF-1, MF-5, MF-6
- **Priority:** P0

### Recommendation R-002: Define `works`, `failed` and `not run` for both Task 9 evidence files (fixes MF-2)

- **File:** same plan, Task 9
- **Change:** `works` requires served id equal to requested id (evidence: proxy log line and gateway request log), no substitute, window 850000 from slot source `T0Model02`, effort accepted; add `failed` (any of these false) and keep `not run` for no attempt; apply the same three states to the inventory file; replace the precondition "both pull requests merged" with "a test workspace holding the slot override and the Task 5 key, built without editing an installed user settings file".
- **Verifier:** re-read PLAN Task 9 acceptance bullets; each state is defined and no `works` can hold with a substitute.
- **Linked deviation(s):** MF-2, MF-6
- **Priority:** P0

### Recommendation R-003: Name a safe revert method and the window outcomes in Task 4 (fixes MF-3, MF-4)

- **File:** same plan, Task 4
- **Change:** name the `models.BUNDLED` monkeypatch (or `git show HEAD:<path>`) for the red-green check plus a restore step; ask the owner to confirm the 200000 window for the retired id, and add a test for the new id with no slot (1,000,000).
- **Verifier:** re-read Task 4 acceptance bullets; `uv run pytest tests/unit/test_ccsession_tiers.py` passes after the edit.
- **Linked deviation(s):** MF-3, MF-4
- **Priority:** P1

### Recommendation R-004: Fix the form-only items (MF-7 to MF-10)

- **File:** same plan, Tasks 2 and 6
- **Change:** word the Task 6 footnote "per issue 1444, read 2026-12-17"; update the table 2a intro for the score-less row; cite line 1110 in Task 2; do not hard-code the date.
- **Verifier:** re-read the named plan lines.
- **Linked deviation(s):** MF-7, MF-8, MF-9, MF-10
- **Priority:** P2
