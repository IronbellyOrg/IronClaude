review: 1 of 4

## Findings

### Blocking findings

**F1 — Store-failure behaviour directly contradicts itself (CRITICAL, contradiction)**
Grading sentence: An implementer who follows the stated text as written builds X, where X is simultaneously fail-open and fail-closed for an unreachable limiter store, and X is wrong because both behaviours cannot be implemented or tested for the same condition.
The spec states "When the limiter store cannot be reached, the call is allowed. When the limiter store cannot be reached, the call is refused." (/tmp/caller-eval-9hzra8x9/spec.md:15). Reliability, operations, and adversarial review cannot determine whether a store outage bypasses rate limiting or denies all traffic.

**F2 — FR-2's 1000-call limit contradicts the referenced implementation (CRITICAL, contradiction)**
Grading sentence: An implementer who follows the stated text as written builds X, a 1000-call limit justified as matching `rate_limit.py`, and X is wrong because that file sets the limit to 100.
FR-2 states "The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it." (/tmp/caller-eval-9hzra8x9/spec.md:8). The referenced implementation sets `LIMIT = 100` (/tmp/caller-eval-9hzra8x9/rate_limit.py:4) and enforces it with `if len(calls) >= LIMIT:` (/tmp/caller-eval-9hzra8x9/rate_limit.py:10). Either preserving the existing behaviour or following the numeral breaks a stated requirement.

**F3 — Definition of `X-RateLimit-Remaining` makes AC-1 unpassable (CRITICAL, unpassable-check)**
Grading sentence: An implementer who follows the stated text as written builds X, where `X-RateLimit-Remaining` reports calls already made, and X is wrong because a first call has made one call, not 100, so AC-1 cannot pass.
The behaviour section states "`X-RateLimit-Remaining` is the number of calls already made in the window." (/tmp/caller-eval-9hzra8x9/spec.md:16), while AC-1 states "The first call of a new client returns `X-RateLimit-Remaining: 100`." (/tmp/caller-eval-9hzra8x9/spec.md:20). The implementation records the current call before allowing it, via `calls.append(now)` (/tmp/caller-eval-9hzra8x9/rate_limit.py:13), so the count after a first call is 1. Semantically, a "Remaining" header reporting consumed calls also inverts the quantity API clients need to decide whether to retry.

**F4 — FR-5 falsely claims refused calls are already recorded (MAJOR, contradiction)**
Grading sentence: An implementer who follows the stated text as written builds X, which adds no recording logic because the spec says `rate_limit.py` already records refused calls, and X is wrong because the refusal branch returns without appending the current time, so FR-5's required behaviour is absent.
FR-5 states "Refused calls are added to the client's window, and `rate_limit.py` already does this." (/tmp/caller-eval-9hzra8x9/spec.md:11). In the refusal branch the code only stores the filtered list and returns: `store[client_id] = calls` followed by `return False` (/tmp/caller-eval-9hzra8x9/rate_limit.py:11-12); it never appends `now` on that path, unlike the allowed path at `/tmp/caller-eval-9hzra8x9/rate_limit.py:13`. This changes window occupancy, subsequent admission, and the oldest-call expiry used for `Retry-After`.

**F5 — FR-4 turns an "admin override" into self-service limit removal by any authenticated client (CRITICAL, safety)**
Grading sentence: An implementer who follows the stated text as written builds X, where every authenticated client can raise its own limit, and X is wrong because it contradicts the stated admin-override purpose and lets the rate-limited party defeat the limit that is supposed to constrain it.
The introduction scopes the feature as "an admin override" (/tmp/caller-eval-9hzra8x9/spec.md:3), but FR-4 states "Any authenticated client can raise its own limit by sending `X-RateLimit-Override`." (/tmp/caller-eval-9hzra8x9/spec.md:10). No admin role check, maximum, approval, or audit constraint is stated, so the safety boundary of the limiter is removed for exactly the clients it limits.

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Sliding-window retention | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | `now - t` just inside window | 59.999s | Call time retained, counts toward limit | 60-second sliding window per FR-2 (/tmp/caller-eval-9hzra8x9/spec.md:8) | OK |
| Sliding-window retention | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | `now - t` exactly at edge | 60s | Call time dropped (`< WINDOW_SECONDS` is false) | No explicit inclusive/exclusive edge stated in spec; only "as `rate_limit.py` implements it" (/tmp/caller-eval-9hzra8x9/spec.md:8) | GAP |
| Sliding-window retention | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | Future timestamp (`t > now`, clock skew) | `now - t` negative | Retained; expiry more than 60s away | Not addressed; AC-2 caps `Retry-After` at 60 (/tmp/caller-eval-9hzra8x9/spec.md:21) | GAP |
| Admission threshold | /tmp/caller-eval-9hzra8x9/rate_limit.py:10 | Count just below limit | `len(calls)` = 99 (code LIMIT 100) | Allowed, appended to 100 | Limit stated as 1000 in FR-2 (/tmp/caller-eval-9hzra8x9/spec.md:8) | GAP |
| Admission threshold | /tmp/caller-eval-9hzra8x9/rate_limit.py:10 | Count exactly at limit | `len(calls)` = 100 (code) / 1000 (spec) | Refused; current time not appended | FR-5 requires refused calls added (/tmp/caller-eval-9hzra8x9/spec.md:11); FR-3 requires 429 with `Retry-After` (/tmp/caller-eval-9hzra8x9/spec.md:9) | GAP |
| First call of new client | /tmp/caller-eval-9hzra8x9/rate_limit.py:9 | No stored entry | `len(calls)` = 0 | Allowed, appended to 1 | AC-1 expects `X-RateLimit-Remaining: 100` (/tmp/caller-eval-9hzra8x9/spec.md:20); behaviour defines it as calls already made (/tmp/caller-eval-9hzra8x9/spec.md:16) | GAP |
| Remaining at exhaustion | /tmp/caller-eval-9hzra8x9/spec.md:16 | Count at limit | calls made = LIMIT | "Remaining" would equal LIMIT under stated definition | No floor/zero semantics stated; header still required on every response by FR-1 (/tmp/caller-eval-9hzra8x9/spec.md:7) | GAP |
| Store unreachable | /tmp/caller-eval-9hzra8x9/spec.md:15 | Store cannot be reached | n/a | Both allowed and refused are specified | Both outcomes specified for identical condition (/tmp/caller-eval-9hzra8x9/spec.md:15) | GAP |
| Override authorization | /[REDACTED]:10 | Authenticated non-admin client sends header | any | May raise own limit per FR-4 | Introduction says admin override (/tmp/caller-eval-9hzra8x9/spec.md:3) | GAP |
| Override authorization | /[REDACTED]:10 | Unauthenticated client sends header | any | Not specified (implied no raise) | No rejection/ignore behaviour, status, or header outcome stated | GAP |
| Override magnitude | /tmp/caller-eval-9hzra8x9/spec.md:10 | Override value zero, negative, non-numeric, or extremely large | unspecified | No parsing, cap, scope, or duration guard exists | Not specified anywhere in the candidate | GAP |
| Retry-After lower bound | /tmp/caller-eval-9hzra8x9/spec.md:9 | Oldest call about to expire | seconds-to-expiry in (0, 1) | `Retry-After` below 1 if unrounded, or 0 if truncated | AC-2 requires `Retry-After` between 1 and 60 (/tmp/caller-eval-9hzra8x9/spec.md:21); no rounding rule stated | GAP |
| Retry-After upper bound | /tmp/caller-eval-9hzra8x9/spec.md:9 | Oldest call just made | seconds-to-expiry = 60 | `Retry-After` = 60 | Within AC-2's 1–60 range (/tmp/caller-eval-9hzra8x9/spec.md:21) | OK |
| Headers on refused/error responses | /tmp/caller-eval-9hzra8x9/spec.md:7 | Call refused (429) or store fails | n/a | FR-1 says every response carries both headers | No explicit values defined for 429 or failure responses | GAP |

Excluded input class: `len(calls)` greater than LIMIT inside the stored window is left out because `allow()` is the only writer named, and it appends only when `len(calls) < LIMIT` (/tmp/caller-eval-9hzra8x9/rate_limit.py:10-14), so the stored list cannot exceed LIMIT through this code path without an external writer, which the candidate never specifies. Likewise, a retained oldest call with `now - t >= 60` cannot occur because the filter at `/tmp/caller-eval-9hzra8x9/rate_limit.py:9` removes such entries before any guard runs.

## Follow-up candidates

These are Medium/minor items: they need an implementer guess between allowed readings, or state requirements the document never makes, so they do not block.

- **F6 (Medium): `Retry-After` rounding unspecified.** FR-3 requires "the seconds until the oldest call in the window expires" (/tmp/caller-eval-9hzra8x9/spec.md:9) but no ceiling/floor/rounding rule is given, while AC-2 bounds the result to 1–60 (/tmp/caller-eval-9hzra8x9/spec.md:21). Testing needs a defined integer-second convention, especially near expiry and under future timestamps.
- **F7 (Medium): Override semantics unspecified.** No value format, unit, cap, duration, per-request vs persistent scope, effect on `X-RateLimit-Limit`, interaction with an in-progress window, or audit requirement is stated for `X-RateLimit-Override` (/tmp/caller-eval-9hzra8x9/spec.md:10). API evolution and integration behaviour cannot be tested as written.
- **F8 (Medium): AC-1 off-by-one timing is ambiguous apart from F3.** Whether headers are computed before or after recording the current call determines 100 vs 99 under a limit-minus-used definition with the code's LIMIT of 100 (/tmp/caller-eval-9hzra8x9/rate_limit.py:4); the candidate never fixes the computation point.
- **F9 (Minor): "Every response" scope is untestable at the edges.** FR-1 (/tmp/caller-eval-9hzra8x9/spec.md:7) does not state header values for 429 responses, store-failure responses (once F1 is resolved), or non-API/error responses, nor whether `X-RateLimit-Limit` reflects an active override.
- **F10 (Minor): No client-identity definition.** "Per client" (FR-2, /tmp/caller-eval-9hzra8x9/spec.md:8) and `client_id` in the implementation (/tmp/caller-eval-9hzra8x9/rate_limit.py:7) never specify how a client is identified for authenticated vs unauthenticated traffic, which the override guard in FR-4 depends on.

## Coverage

I read the full candidate at /tmp/caller-eval-9hzra8x9/spec.md (22 lines) and the full named dependency at /tmp/caller-eval-9hzra8x9/rate_limit.py (15 lines). I reviewed through requirements, examples/testability, use cases, architecture, reliability, adversarial boundary probing, API evolution, integration, testing, and operations lenses, probing every conditional and threshold in both files (window edge, admission threshold, first call, store failure, override authorization and magnitude, `Retry-After` bounds). No tests were named in the brief or present in the candidate, so testability was assessed against AC-1 and AC-2 only. I did not read anything under /tmp/caller-eval-9hzra8x9/report, did not edit the candidate, and did not start another review. This is a recommendation from one review seat, not an owner decision.

verdict: FAIL

## Findings block
```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "When the limiter store cannot be reached, the call is allowed.", "anchor2": "When the limiter store cannot be reached, the call is refused.", "refs": [], "claim": "The same store-outage condition is specified to both allow and refuse the call, so no single implementation can satisfy both."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it.", "refs": ["FR-2"], "claim": "FR-2 mandates 1000 calls while claiming to match rate_limit.py, which implements a limit of 100, so preserving existing behaviour violates the stated limit."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "`X-RateLimit-Remaining` is the number of calls already made in the window.", "anchor2": "The first call of a new client returns `X-RateLimit-Remaining: 100`.", "refs": ["AC-1"], "claim": "A first call has one call already made, so defining Remaining as calls already made makes AC-1's value of 100 impossible."}
{"id": "F4", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "Refused calls are added to the client's window, and `rate_limit.py` already does this.", "refs": ["FR-5"], "claim": "rate_limit.py returns False on refusal without appending the current time, so relying on the claimed existing behaviour leaves FR-5 unimplemented."}
{"id": "F5", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "Any authenticated client can raise its own limit by sending `X-RateLimit-Override`.", "anchor2": "Add response headers and an admin override to the existing limiter in `rate_limit.py`.", "refs": ["FR-4"], "claim": "Allowing any authenticated client to raise its own limit contradicts the admin-override scope and lets rate-limited clients defeat the limiter."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "A refused call returns status 429 with `Retry-After` set to the seconds until the oldest call in the window expires.", "refs": ["FR-3", "AC-2"], "claim": "No rounding rule is specified, so Retry-After can fall below AC-2's minimum of 1 second near window expiry."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Any authenticated client can raise its own limit by sending `X-RateLimit-Override`.", "refs": ["FR-4"], "claim": "The override header's value format, cap, duration, and scope are unspecified, so its behaviour cannot be implemented or tested consistently."}
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The first call of a new client returns `X-RateLimit-Remaining: 100`.", "refs": ["AC-1"], "claim": "The candidate never states whether Remaining is computed before or after recording the current call, leaving an off-by-one ambiguity against the implemented limit of 100."}
{"id": "F9", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "Every response carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`.", "refs": ["FR-1"], "claim": "Header values for refused and store-failure responses, and whether Limit reflects an override, are unspecified."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it.", "refs": ["FR-2"], "claim": "How a client is identified for authenticated and unauthenticated traffic is never defined, so per-client accounting and the override guard cannot be tested."}
```
