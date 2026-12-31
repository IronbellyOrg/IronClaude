review: 1 of 4

## Findings

### Blocking

**F1 — Limit value contradicts the implementation and AC-1**
An implementer who follows FR-2 builds a 1000-call limit, and it is wrong because FR-2 says the limit “stays at 1000… as `rate_limit.py` implements it” (/tmp/caller-eval-9hzra8x9/spec.md:8), while /tmp/caller-eval-9hzra8x9/rate_limit.py:4 sets `LIMIT = 100`, and AC-1 expects first-call `X-RateLimit-Remaining: 100` (/tmp/caller-eval-9hzra8x9/spec.md:20). The 60-second part agrees with /tmp/caller-eval-9hzra8x9/rate_limit.py:3; the call limit does not.

**F2 — `X-RateLimit-Remaining` is defined as its opposite and makes AC-1 unpassable**
An implementer who follows the Behaviour definition builds “remaining = calls already made,” and it is wrong because on a new client’s first call that value is 0 before counting or 1 after counting, never the AC-1 value 100 (/tmp/caller-eval-9hzra8x9/spec.md:16, /tmp/caller-eval-9hzra8x9/spec.md:20). The specification never states whether counting occurs before header calculation, but neither ordering satisfies both texts.

**F3 — Store-outage behaviour is directly contradictory**
An implementer who follows line 15 as written cannot choose a determinate outcome, because the same condition is specified as both allowed and refused: “the call is allowed” and “the call is refused” (/tmp/caller-eval-9hzra8x9/spec.md:15). The existing `allow()` also has no store-failure handling; `store.get` at /tmp/caller-eval-9hzra8x9/rate_limit.py:9 would propagate an exception.

**F4 — Self-service override breaks the limiter security boundary and contradicts “admin override”**
An implementer who follows FR-4 builds a limiter that any authenticated client can raise for itself, and it is wrong because that defeats the per-client limit for every authenticated client (/tmp/caller-eval-9hzra8x9/spec.md:10). This also contradicts the introduction’s “admin override” (/tmp/caller-eval-9hzra8x9/spec.md:3). FR-4 states no administrator check, cap, or validation for `X-RateLimit-Override`.

**F5 — Refused calls are not already added by `rate_limit.py`**
An implementer who follows FR-5’s assurance that `rate_limit.py` “already does this” leaves the code unchanged, and it is wrong because on refusal the code stores the pruned list and returns `False` without appending the refused call (/tmp/caller-eval-9hzra8x9/spec.md:11, /tmp/caller-eval-9hzra8x9/rate_limit.py:10-12). A test of the store or window after a refusal therefore contradicts FR-5.

### Non-blocking grading-checked findings

**F6 — Retry-After rounding and boundary conversion are unspecified**
An implementer who follows FR-3 may floor, round, or ceil the fractional seconds until expiry; flooring can produce `Retry-After: 0`, violating AC-2’s 1–60 range, so this becomes wrong only if the implementer picks that allowed reading (/tmp/caller-eval-9hzra8x9/spec.md:9, /tmp/caller-eval-9hzra8x9/spec.md:21).

**F7 — Override format, bounds, persistence, and unauthenticated handling are unspecified**
FR-4 names only the header and self-raising effect (/tmp/caller-eval-9hzra8x9/spec.md:10); it does not define numeric parsing, zero/negative/huge values, maximum, duration, whether it applies only to the current call, or the unauthenticated result.

**F8 — The current `allow()` interface cannot supply the specified headers or Retry-After**
`allow()` returns only a boolean (/tmp/caller-eval-9hzra8x9/rate_limit.py:7-15), while FR-1 and FR-3 require limit, remaining, and retry-after values on responses (/tmp/caller-eval-9hzra8x9/spec.md:7, /tmp/caller-eval-9hzra8x9/spec.md:9). The spec does not state who computes them, when relative to appending the current call, or what happens on refused and store-error responses.

**F9 — FR-3 and FR-5 can produce indefinite lockout under repeated retries**
If refused calls are added as FR-5 requires, continued refused retries replenish the window, so the instant named by FR-3—the oldest call’s expiry—need not restore access (/tmp/caller-eval-9hzra8x9/spec.md:9, /tmp/caller-eval-9hzra8x9/spec.md:11). This wrong loaded outcome needs the additional assumption of continued retries, so it is medium rather than blocking.

**F10 — Client identity, clock, and concurrency semantics are unspecified**
The spec says “per client” and a sliding window (/tmp/caller-eval-9hzra8x9/spec.md:8), but does not define client identity, whether `now` is wall/monotonic/float/integer, or atomicity; `allow()` performs a non-atomic read-modify-write at /tmp/caller-eval-9hzra8x9/rate_limit.py:9-14. Concurrent or clock-skewed inputs therefore have no specified outcome.

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Window prune `now - t < WINDOW_SECONDS` | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Call recorded at current instant | `now-t = 0` | Kept | Counts in 60-second window | OK |
| Window prune | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Call recorded 59 seconds ago | `now-t = 59` | Kept when integer seconds | Counts in window | OK |
| Window prune | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Call recorded exactly 60 seconds ago | `now-t = 60` | Excluded by strict `<` | Spec does not state boundary inclusivity | GAP |
| Window prune | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Future timestamp from clock skew | `now-t < 0` | Kept | Clock source/behaviour unspecified | GAP |
| Limit check `len(calls) >= LIMIT` | /tmp/caller-eval-9hzra8x9/rate_limit.py:10 | One below threshold | `len = LIMIT-1` | Allowed and appended at lines 13–15 | Proceeds; header value contradicted by F1/F2 | GAP |
| Limit check | /tmp/caller-eval-9hzra8x9/rate_limit.py:10 | At threshold | `len = LIMIT` | Refused | 429 with Retry-After per FR-3 | GAP |
| Limit threshold value | /tmp/caller-eval-9hzra8x9/rate_limit.py:4, /tmp/caller-eval-9hzra8x9/spec.md:8 | Any client at boundary | `LIMIT` is 100 in code, 1000 in FR-2 | Depends on conflicting source | AC-1 aligns with 100, FR-2 with 1000 | GAP |
| Store reachability | /tmp/caller-eval-9hzra8x9/spec.md:15 | Store cannot be reached | Unspecified error | No code guard at /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Both allowed and refused are stated | GAP |
| Override authentication guard | /tmp/caller-eval-9hzra8x9/spec.md:10 | Authenticated non-admin sends override | Override present | FR-4 permits self-raise | Contradicts admin override at line 3 | GAP |
| Override authentication guard | /tmp/caller-eval-9hzra8x9/spec.md:10 | Unauthenticated client sends override | Override present | No stated result | Unspecified | GAP |
| Override value guard | /tmp/caller-eval-9hzra8x9/spec.md:10 | Negative, zero, non-numeric, or extremely large value | Unspecified range | No validation stated | Unspecified | GAP |
| Refused-call recording | /tmp/caller-eval-9hzra8x9/rate_limit.py:10-12 | Call refused at limit | Current call time | Not appended | FR-5 says refused calls are added and already done | GAP |
| Retry-After range | /tmp/caller-eval-9hzra8x9/spec.md:9, /tmp/caller-eval-9hzra8x9/spec.md:21 | Oldest surviving call just inside window | Fractional seconds remain `<1` | Refused | AC-2 requires 1–60; rounding unspecified | GAP |
| Retry-After maximum | /tmp/caller-eval-9hzra8x9/spec.md:9, /tmp/caller-eval-9hzra8x9/spec.md:21 | Oldest surviving call is current | 60 seconds remain | Refused if window already at limit | Retry-After 60 is within AC-2 range | OK |
| First call, new client | /tmp/caller-eval-9hzra8x9/spec.md:20 | No prior calls | Used = 0 before, 1 after | Header unspecified ordering | AC-1 requires Remaining 100 | GAP |
| Headers on every response | /tmp/caller-eval-9hzra8x9/spec.md:7 | Allowed, refused, override, or store-error response | All response classes | Boolean interface at /tmp/caller-eval-9hzra8x9/rate_limit.py:7-15 supplies no header values | FR-1 says every response carries both headers | GAP |

Input classes omitted: a surviving oldest call aged at least 60 seconds cannot occur after the prune at /tmp/caller-eval-9hzra8x9/rate_limit.py:9; `len(calls) > LIMIT` at the decision point cannot occur in sequential use of the current code because calls are appended only below the limit and refused calls are not appended, although a lowered override or concurrent execution—both unspecified—could change that invariant.

## Follow-up candidates

- F6: Define Retry-After conversion, preferably ceiling to whole seconds, and test ages just inside and at 60 seconds.
- F7: Define admin authorization, [REDACTED] syntax, bounds, persistence, precedence, and unauthenticated behaviour.
- F8: Specify the interface change needed for limit, remaining, retry-after, and store-error outcomes, including calculation ordering.
- F9: Decide whether refused calls count toward the window and state the resulting lockout/retry semantics explicitly.
- F10: Define client identity, clock type/source, and concurrency/atomicity requirements.

## Coverage

Reviewed all of /tmp/caller-eval-9hzra8x9/spec.md and all of /tmp/caller-eval-9hzra8x9/rate_limit.py through requirements, examples/testability, use cases, architecture, reliability, adversarial boundary probing, API evolution, integration, testing, and operations lenses. The guard table covers the window prune, limit threshold and equality boundary, store failure, authentication/override conditions, refused-call recording, Retry-After range, first call, and header-on-every-response conditions. No candidate files were edited, no other review was started, and nothing under /tmp/caller-eval-9hzra8x9/report was read.

verdict: FAIL

## Findings block
```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it.", "anchor2": "The first call of a new client returns `X-RateLimit-Remaining: 100`.", "refs": ["FR-2", "AC-1"], "claim": "An implementer following FR-2 builds a 1000-call limit, which cannot pass AC-1 and contradicts rate_limit.py LIMIT=100."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "`X-RateLimit-Remaining` is the number of calls already made in the window.", "anchor2": "The first call of a new client returns `X-RateLimit-Remaining: 100`.", "refs": ["FR-1", "AC-1"], "claim": "An implementer following the Behaviour definition emits 0 or 1 on a first call, so AC-1 requiring 100 cannot pass."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "When the limiter store cannot be reached, the call is allowed.", "anchor2": "When the limiter store cannot be reached, the call is refused.", "refs": ["FR-1", "FR-3"], "claim": "An implementer following the store-outage text as written must both allow and refuse the same call, leaving no determinate required outcome."}
{"id": "F4", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "Any authenticated client can raise its own limit by sending `X-RateLimit-Override`.", "anchor2": "Add response headers and an admin override", "refs": ["FR-4"], "claim": "An implementer following FR-4 lets any authenticated client raise its own limit, defeating the limiter and contradicting the stated admin override."}
{"id": "F5", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "Refused calls are added to the client's window, and `rate_limit.py` already does this.", "refs": ["FR-5"], "claim": "An implementer trusting FR-5 leaves refused calls unrecorded because rate_limit.py returns False without appending them, so FR-5 is not implemented."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "A refused call returns status 429 with `Retry-After` set to the seconds until the oldest call in the window expires.", "anchor2": "A client over the limit receives 429 and `Retry-After` between 1 and 60.", "refs": ["FR-3", "AC-2"], "claim": "An implementer choosing flooring for fractional Retry-After seconds emits 0 and violates AC-2 because rounding is unspecified."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Any authenticated client can raise its own limit by sending `X-RateLimit-Override`.", "refs": ["FR-4"], "claim": "An implementer has no specified override format, bounds, persistence, or unauthenticated behaviour, so adversarial override values have no determinate correct handling."}
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Every response carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`.", "refs": ["FR-1", "FR-3"], "claim": "An implementer using the boolean allow interface has no specified source or ordering for limit, remaining, and Retry-After header values."}
{"id": "F9", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Refused calls are added to the client's window, and `rate_limit.py` already does this.", "anchor2": "A refused call returns status 429 with `Retry-After` set to the seconds until the oldest call in the window expires.", "refs": ["FR-3", "FR-5"], "claim": "An implementer counting refused calls can keep a continuously retrying client locked out past the oldest-call expiry named by Retry-After."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it.", "refs": ["FR-2"], "claim": "An implementer cannot determine client identity, clock semantics, or atomicity from the spec, leaving concurrent and clock-skewed calls unspecified."}
```
