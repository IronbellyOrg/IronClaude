# Diff Analysis: spec comparison (quick depth)

## Metadata
- Variants: 1 = sonnet:architect (`variant-1-sonnet-architect.md`), 2 = sonnet:analyzer (`variant-2-sonnet-analyzer.md`)
- Note: the spec string named `opus` for the architect. Owner memory 2026-11-24 says no automatic Opus selection, so both advocates ran on sonnet.
- Categories: structural (1), content (5), contradictions (1), unique (3), shared assumptions (4)

## Structural Differences
| # | Area | V1 | V2 | Severity |
|---|---|---|---|---|
| S-001 | Section order | Same 7 sections | Same 7 sections, plus a "Steelman of the runtime check" section | Low |

## Content Differences
| # | Topic | V1 | V2 | Severity |
|---|---|---|---|---|
| C-001 | Shape of the gate | `GOVERNED_LEVELS_OPEN` frozenset, empty, then Worktree, then Full | `OPEN_LEVELS` frozenset, same steps | Low (agree) |
| C-002 | Runtime guard check in the watcher | None; claim-side IR-4 already refuses | `launch.guard_ready(level)`, fail closed, new skip `level_guard_absent` | High |
| C-003 | Second check at launch time | Not needed, `_revalidate` pins the level; callers UNVERIFIED | Repeat the check after `_revalidate` | Medium |
| C-004 | Evidence for Full | OB-H3 Full leg, decide the docs drift | Same, plus the L2 pre-push observation (design 19.5) | Medium |
| C-005 | New skip reason / audit mapping | None (`level_gated` reused) | New reason `level_guard_absent` in `audit.py` | Medium |

## Contradictions
| # | Point | V1 | V2 | Impact |
|---|---|---|---|---|
| X-001 | Is anything missing at launch time | "one check before `_launch` covers the prompt", with a stated UNVERIFIED | "no second gate check" in `_launch` | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V2 | L2 pre-push observation on a disposable bare remote before Full | High |
| U-002 | V2 | Honest limit of any runtime check: same-user writable state cannot prove readiness; the check can only close a level | High |
| U-003 | V1 | Unconditional test that "Full Submit" is never in the open set and the set is a subset of {Worktree, Full} | Medium |

## Shared Assumptions
| # | Assumption | Source agreement | Class | Promoted |
|---|---|---|---|---|
| A-001 | A claim session that the claim-side IR-4 preflight refuses leaves the watcher in a recoverable state | Both rely on IR-4 as the claim-time control | UNSTATED | Yes |
| A-002 | The launched agent runs with the same HOME and settings the preflight saw | Both cite OB-H2 | STATED (UNVERIFIED) | No |
| A-003 | The approver is not the account the agents run as, so an agent cannot approve its own issue | Neither addresses self-approval | UNSTATED | Yes |
| A-004 | Subagent payloads carry the parent session id (identity loss fails open) | Both cite OB-H1 item 1 | STATED (UNVERIFIED) | No |

## Summary
Structural 1, content 5, contradictions 1, unique 3, shared assumptions 4 (UNSTATED 2, STATED 2, CONTRADICTED 0). Highest severity: C-002.
