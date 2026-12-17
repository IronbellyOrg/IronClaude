# Refactoring Plan (second reflect run)

## Overview

- Base: variant 3. Incorporated: variant 2 (2 changes), variant 1 (2 changes plus 2 merges). Planned changes: 4. Risk: Low (finding text and grades only).

## Planned Changes

| # | Change | Source | Target | Approach | Rationale | Risk |
|---|--------|--------|--------|----------|-----------|------|
| 1 | Add finding: the Task 5 pytest command `-q` cancels the configured `-v` and gives no skip summary, so skip reasons the acceptance check requires do not appear; fix `-rs`. Grade Medium: the acceptance check stays and a one-flag command change satisfies it (the V2 card's severity column also said MEDIUM) | V2 F1 | append | insert | C-003: V2 won 3 of 3, verified against pyproject.toml and pytest source | Low |
| 2 | Add finding: the coverage matrix is not an exhaustive inventory (the plan covers the work); Medium | V2 F2 | append | insert | C-006: V2 won 2 of 3 | Low |
| 3 | Merge V1 F1 into V3 F2 (cluster inputs; V1 adds that the command writes no ledger rows and an unconsumed `--coverage` makes some cards invalid) and V1 F2 into V3 F3 (runtime skip needed) | V1 F1, F2 | base F2, F3 | merge | C-004 and C-005 | Low |
| 4 | Add notes: leg E invocation line not pinned; leg A alone is not a cross-caller comparison | V1 F3, F4 | append | insert | U-001, U-002: V1 won 3 of 3 | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why |
|---|---|---|
| X-001 / C-002 | V1 reading that the Task 5 check is fine | all advocates verified the archive package exists and staging is required; V3 kept Blocking (Decision) because the acceptance check text itself must change |
| C-003 grade | V2 card's "Blocking (Decision)" text | graded by consequence: the check remains satisfiable by a command correction, so Medium |

## Review Status

Auto-approved (non-interactive).
