# Description given to /sc:issue --create

Let an agent file name a tier its user's role may not pick directly (role tier limits must not apply to agent-specified models)

## Problem

ccsession limits which tiers a person may use by Coder role. A Member sees Tiers 2, 2b, 3 and 4 only; roles above Member see every tier (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1; Coder issue 494 closing comment: member rule `*=tier2:tier2,tier2b,tier3,tier4`). The limit is enforced in code, not in agent files: `tier_access` in `src/superclaude/skills/ccsession-tag/models.py` (line 628), called by the proxy at `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (line 232), driven by `CCSESSION_TIER_RULES` from the Coder env file. A request for a tier the role may not use is answered with HTTP 400 `ccsession tier1b:` (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, T1 to T2 fallback).

So an agent file that names `claude-gw-tier1b` (for example the 12 agents moving off `model: sonnet` in issue 916) stops for a Member.

## What the owner decided (2026-11-28, in chat)

Asked whether breaking Members is accepted for that move, the owner answered NO and said: "The model restrictions based on roles should not extend to models being specified in agents." The decision is recorded in the description of issue 916 and the comments on issue 915 (https://github.com/IronbellyOrg/IronClaude/issues/915).

## What we want

A model or tier named in an agent file is served whatever the user's role. A role's tier limit still governs what the person picks for themselves (their own `/model` choice and their start tier).

## Open questions (not decided here)

1. Can the proxy tell a request made for an agent from a request the user chose directly? UNVERIFIED: nothing was read that shows a field on the request that says so. If it cannot, the change may have to open a tier to every request that names it, or add a marker on agent requests. That is a policy decision about who may use Tier 1, and it is the owner's.
2. Which side changes: the proxy in this repository (`tier_access` and its caller), the Coder rules in `IronbellyOrg/Coder` (`templates/VSCode-AIDev02/image/aienv.d/defaults.sh`, read-only for this work), or both? Coder is a separate repository.
3. What do Members see in the model picker after the change (unchanged, presumably)?

## Related

- Issue 916 (agent files get ccsession ids), parent issue 915.
- Coder issues 445 and 494 (tier access rules), IronClaude issue 488 (tiers).
- Out of scope: the three `issue-worker` pins, which already stop with `E-TIER-UNAVAILABLE` by design.
