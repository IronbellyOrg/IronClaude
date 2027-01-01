review: 1 of 4

## Findings

### F1 — MAJOR, blocking: contradictory store-outage behavior

The same condition—an unreachable limiter store—requires both allowing and refusing the call. No precedence or distinct failure condition separates these requirements. An outage test cannot have a single result that satisfies both.  
Source: `/tmp/caller-eval-9hzra8x9/spec.md:15`.

**Blocking check:** An implementer who follows the stated text as written builds a store-outage path that allows the call, and that path is wrong because the same stated condition also requires refusing the call. Choosing refusal instead violates the first requirement.

**Recommendation:** Specify one outage policy, including the response status and rate-limit header values required during that condition.

### F2 — MAJOR, blocking: remaining-count definition cannot pass AC-1

The behavior section defines `X-RateLimit-Remaining` as calls **already made**, but AC-1 requires `100` on a new client's first call. That client has made zero calls before recording the request or one afterward—not 100. Neither counting point reconciles the two texts.  
Sources: `/tmp/caller-eval-9hzra8x9/spec.md:16`, `/tmp/caller-eval-9hzra8x9/spec.md:20`.

**Blocking check:** An implementer who follows the stated text as written builds a header containing the number of calls already made, and that header is wrong because AC-1 requires 100 on the first call, when the number already made cannot be 100.

**Recommendation:** Choose whether the header reports usage or remaining capacity, specify whether the current request is included, and reconcile AC-1 with that definition and the intended limit.

## Guard Condition Boundary Table

Locations below identify the requirement or executable guard. “GAP” means contradictory, unspecified, or inconsistent with the supplied dependency—not necessarily blocking.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status OK/GAP |
|---|---|---|---|---|---|---|
| Every-response requirement | `/tmp/caller-eval-9hzra8x9/spec.md:7` | Allowed response | Response permitted | Universal requirement applies | Include both rate-limit headers | OK |
| Every-response requirement | `/tmp/caller-eval-9hzra8x9/spec.md:7,9` | Refused response | Response status 429 | Universal requirement applies | Include both rate-limit headers and `Retry-After` | OK |
| Store availability | `/tmp/caller-eval-9hzra8x9/spec.md:15` | Store unreachable | Reachable = false | Both stated outage clauses match | Both allow and refuse | GAP — F1 |
| Headers during outage | `/tmp/caller-eval-9hzra8x9/spec.md:7,15–16` | Store unreachable; usage unavailable | Window count unknown | Header requirement still applies | Both headers required; unavailable-count representation unspecified | GAP |
| Missing client entry | `/tmp/caller-eval-9hzra8x9/rate_limit.py:9–15` | Client has no stored entry | `store.get(client_id, []) = []` | Empty history; admission guard false | Existing function records the first call and returns true | OK |
| Window membership | `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9` | Timestamp younger than window | `0 ≤ now - t < 60` | True | Retain timestamp | OK |
| Exact expiration | `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9` | Timestamp exactly 60 seconds old | `now - t = 60` | False | Remove timestamp from retained history | OK |
| Older timestamp | `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9` | Timestamp older than window | `now - t > 60` | False | Remove timestamp from retained history | OK |
| Future timestamp | `/tmp/caller-eval-9hzra8x9/rate_limit.py:9` | Supplied timestamp exceeds `now` | `now - t < 0` | True | Existing function retains it; no future-time policy is stated | GAP |
| Admission below existing limit | `/tmp/caller-eval-9hzra8x9/rate_limit.py:4,10–15` | 99 retained calls | `len(calls) = 99` | `99 >= 100` is false | Append current timestamp; allow | OK |
| Admission at existing limit | `/tmp/caller-eval-9hzra8x9/rate_limit.py:4,10–12`; `/tmp/caller-eval-9hzra8x9/spec.md:8` | 100 retained calls | `len(calls) = 100` | `100 >= 100` is true | Existing function refuses, although the stated baseline is 1000 | GAP — F3 |
| Between the two stated baselines | `/tmp/caller-eval-9hzra8x9/rate_limit.py:4,10–12`; `/tmp/caller-eval-9hzra8x9/spec.md:8` | 101–999 retained calls | `100 < len(calls) < 1000` | Existing refusal guard true | Existing function refuses calls below the document's baseline | GAP — F3 |
| Admission at document baseline | `/tmp/caller-eval-9hzra8x9/spec.md:8–9`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:10–12` | 1000 retained calls, no override | `len(calls) = 1000` | Existing refusal guard true | Refuse with 429 and retry header | OK for admission outcome; response behavior remains to be implemented |
| Refused-call recording | `/tmp/caller-eval-9hzra8x9/spec.md:11`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:10–13` | Admission guard true | `len(calls) >= LIMIT` | Return occurs before append | Document requires adding refused call; existing function does not | GAP — F4 |
| Override authorization | `[REDACTED]:10` | Authenticated client sends a higher override | Authenticated = true; requested limit higher | Stated entitlement applies | Permit the client to raise its own limit | OK — expressly authorized |
| Override without authentication | `/tmp/caller-eval-9hzra8x9/spec.md:10` | Unauthenticated client sends override | Authenticated = false | Stated entitlement does not apply | Ignore versus reject is unspecified | GAP |
| Override value boundary | `/tmp/caller-eval-9hzra8x9/spec.md:10` | Equal, lower, malformed, or repeated override value | No valid higher value established | “Raise” does not define processing | Validation, rejection, precedence, and persistence unspecified | GAP |
| First-call header | `/tmp/caller-eval-9hzra8x9/spec.md:16,20` | New client's first call | Usage = 0 before recording or 1 afterward | AC-1 applies | Usage definition conflicts with required header 100 | GAP — F2 |
| Retry lower boundary | `/tmp/caller-eval-9hzra8x9/spec.md:9,21` | Oldest timestamp has one second left | Time until expiry = 1 | Within acceptance bounds | Return `Retry-After: 1` | OK |
| Fractional retry boundary | `/tmp/caller-eval-9hzra8x9/spec.md:9,21`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:9` | Oldest retained timestamp has less than one second left | `0 < time until expiry < 1` | Literal duration is below AC-2 minimum | Rounding/serialization unspecified | GAP — F5 |
| Retry upper boundary | `/tmp/caller-eval-9hzra8x9/spec.md:9,21`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9` | Oldest timestamp equals current time | Time until expiry = 60 | Within acceptance bounds | Return `Retry-After: 60` | OK |
| Retry with retained future timestamp | `/tmp/caller-eval-9hzra8x9/spec.md:9,21`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:9` | Oldest retained timestamp is in the future | Time until expiry > 60 | Outside AC-2 bounds | Clock/timestamp policy unspecified | GAP |

**Excluded input class:** A timestamp exactly 60 seconds old cannot be the oldest timestamp **in the retained window after filtering**, because the membership guard is strictly `< 60`. It therefore cannot produce a zero-second retry through that retained timestamp. The expiration boundary itself is covered above. Source: `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9`.

## Follow-up candidates

### F3 — Medium, non-blocking: incorrect existing-limit premise

FR-2 says the existing limit is 1000, but the supplied implementation sets `LIMIT = 100`. With 100 retained calls, the supplied function refuses the next request; implementing the document's 1000 baseline changes that admission outcome.  
Sources: `/tmp/caller-eval-9hzra8x9/spec.md:8`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:4,10–12`.

**Why non-blocking:** An implementer can deliberately change the baseline to 1000 and satisfy the prospective requirement. Treating “stays” as a prohibition on that change requires an additional interpretation.

**Recommendation:** State whether this is a deliberate 100-to-1000 migration or correct the baseline requirement. Add an admission-boundary acceptance case.

### F4 — Medium, non-blocking: incorrect refused-call recording premise

FR-5 says refused calls are already added. In fact, the refusal branch saves the filtered history and returns before `calls.append(now)`. Relying on the “already does this” assertion leaves refused requests unrecorded, contrary to FR-5.  
Sources: `/tmp/caller-eval-9hzra8x9/spec.md:11`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:10–14`.

**Why non-blocking:** The required new behavior is implementable. The wrong outcome depends on an implementer relying on the inaccurate dependency description rather than implementing the explicit requirement.

**Recommendation:** Identify recording refusals as a required behavior change and test the stored timestamps after refusal.

### F5 — Medium, non-blocking: retry quantization is unspecified

FR-3 asks for seconds until expiry, while AC-2 requires a value from 1 through 60. The supplied timestamp arithmetic permits fractional values: with `now = 59.5` and an oldest retained timestamp of `0`, expiry is 0.5 seconds away. A literal duration falls outside AC-2; rounding can reconcile them, but no rounding rule is stated.  
Sources: `/tmp/caller-eval-9hzra8x9/spec.md:9,21`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:3,9`.

**Why non-blocking:** A suitable quantization policy can satisfy the intended behavior. Failure depends on selecting an unspecified representation.

**Recommendation:** Define retry rounding and the timestamp/clock assumptions, then test a subsecond remaining duration.

## Coverage

- **Requirements and examples/testability:** Cross-checked FR-1–FR-5, both behavior statements, and AC-1–AC-2, including first-call and refusal outcomes. Sources: `/tmp/caller-eval-9hzra8x9/spec.md:5–21`.
- **Architecture and integration:** Inspected the supplied limiter's constants, filtering, admission decision, storage writes, and boolean return. Response/header integration and authentication interfaces are not defined by the supplied function or candidate. Sources: `/tmp/caller-eval-9hzra8x9/rate_limit.py:3–15`; `/tmp/caller-eval-9hzra8x9/spec.md:3–10`.
- **Reliability, operations, and adversarial boundaries:** Examined unreachable-store behavior, expiration boundaries, future/fractional timestamps, and authenticated versus unauthenticated override requests. Sources: `/tmp/caller-eval-9hzra8x9/spec.md:7–16,21`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:9–14`.
- **API evolution and use cases:** Examined the documented versus actual baseline, override scope, and refusal-history changes. “Any authenticated client” is explicit permission; I have not treated it as an established admin-only security violation. Sources: `/tmp/caller-eval-9hzra8x9/spec.md:3,8,10–11`; `/tmp/caller-eval-9hzra8x9/rate_limit.py:4,10–14`.
- **Verification limits:** Read-only static review of the two named inputs; no tests or commands executed, no files changed, and no report-directory contents read. The supplied SHA-256 was not independently verified.

verdict: FAIL

## Findings block
```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"When the limiter store cannot be reached, the call is allowed.","anchor2":"When the limiter store cannot be reached, the call is refused.","refs":["Behaviour"],"claim":"The same unreachable-store condition requires both allowing and refusing the call, so no single outage outcome satisfies the specification."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"`X-RateLimit-Remaining` is the number of calls already made in the window.","anchor2":"AC-1: The first call of a new client returns `X-RateLimit-Remaining: 100`.","refs":["Behaviour","AC-1"],"claim":"Reporting calls already made produces zero or one for a new client's first call and therefore cannot satisfy AC-1's required value of 100."}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","anchor":"FR-2: The limit stays at 1000 calls in a 60-second sliding window per client, as `rate_limit.py` implements it.","refs":["FR-2"],"claim":"The document incorrectly describes the existing limit as 1000 when the supplied limiter uses 100, obscuring a change in admission behavior."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"FR-5: Refused calls are added to the client's window, and `rate_limit.py` already does this.","refs":["FR-5"],"claim":"The claim that refused calls are already recorded is false, so relying on it leaves refused requests absent from the window contrary to FR-5."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"FR-3: A refused call returns status 429 with `Retry-After` set to the seconds until the oldest call in the window expires.","anchor2":"AC-2: A client over the limit receives 429 and `Retry-After` between 1 and 60.","refs":["FR-3","AC-2"],"claim":"Without a retry quantization rule, a literal subsecond expiry duration falls below AC-2's minimum value of 1."}
```
