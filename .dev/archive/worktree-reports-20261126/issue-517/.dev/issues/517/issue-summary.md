# Summary: #517 [BUG] ccsession proxy: a tier whose first model always thinks fails every request with the default effort medium and never falls through to the next model

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/517
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; over 4 and up to 16 hours in the single ccsession routing subsystem, including its tests; no security or data-migration change)
- Effort estimate: 8 hours
- spec-route: design — Medium bug with explicit acceptance criteria: adaptive thinking plus medium effort must recover successfully, never park the incompatible model, and preserve unrelated request-error and cooldown behavior.

## What the issue asks for

Make the shared ccsession proxy recover when a model rejects a request's medium thinking effort even though the tier has another model that could answer. The issue allows either retrying with compatible effort or moving this request to the next model, but requires that the rejection never puts the original model on cooldown: a following high-effort request must still be able to use it. Preserve unrelated first-model HTTP 400 responses, existing oversized-backup handling, and usage/server-error cooldown rules, with regression tests. Current source still returns the supplied effort rejection unchanged; the accuracy verdict is `out_of_date` because code locations, branch context and related-issue details changed, not because the shared defect was fixed. The latest review recommends narrow request-local fallback using the image-error precedent from #738, but that is not an approved choice over the issue's low-effort-retry alternative.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` | Main implementation target. Shared ordered routing loop, error matching, cooldown/failure state, context-window eligibility and terminal error reporting. Image-specific no-parking recovery already exists; effort recovery does not. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tiers.py` | Existing real-proxy/scripted-gateway fixture. Add effort recovery and following-high-effort regressions; preserve unrelated 400, image, size, named-route and cooldown tests. Cover streaming and non-streaming plus all-incompatible/no-backup outcomes. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/models.py` | Resolves tier slots in configured order and supplies per-model/tier windows. Context for routing eligibility, not an expected change target. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/ccsession-models.json` | Tier 3 names the two environment slots in order. Tier membership is explicitly out of scope; no JSON change is needed for the recommended proxy fix. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/issue-worker-t3.md` | Existing workaround: Tier 2b pin and low effort after #516/#518. It is not currently a Tier 3 worker despite its name; leave this workaround alone. |
| Gateway and Claude Code caller | The exact rejection and default-medium behavior are supplied historical evidence. Today's live provider support, installed proxy identity and runtime settings are Not known yet. Provider config and caller-default changes are out of scope. |

The estimate covers 2 hours to settle recovery/error-outcome behavior, 2 hours implementation, 3 hours regressions and 1 hour focused verification/documentation. Scope stays within one subsystem; no new capability cache or general provider-rewrite framework is required. A plain switch-rule addition is insufficient because that path parks the model. A request-local skip also needs truthful exhaustion reporting rather than falsely claiming all models are out of usage or blaming an image.

## Analysis

- [Standard-depth ccsession proxy analysis](analysis/analyze-local-gateway-alias-proxy.md) — absolute path: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/517/analysis/analyze-local-gateway-alias-proxy.md`.
- [Claim-by-claim accuracy check](accuracy-check.md) — absolute path: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/517/accuracy-check.md`.

Verified baseline: `origin/integration` at `4e35750e716ae01fc657b44362629a95e7f8061f`; affected source matches the checkout. #738 supplies adjacent image recovery but not effort recovery; #516/#518 only protect one worker. Codegraph MCP lookups and Auggie were unavailable, so the pass used Glob, Grep and Read after a fresh CLI graph readiness check. No runtime tests, live requests, source changes or private deployment-log inspection were performed. Historical traffic estimates remain unverified; the implementation must be checked against the original no-parking acceptance criterion rather than treating those estimates as current measurements.
