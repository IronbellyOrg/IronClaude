review: 1 of 4
# Merged review 1 (coordinator script; panel of 1 reviewers)
candidate: doc1.md sha256 c355a3b1437f1175c5ea29603e7f012e8474a490972db72a0ce41a7c38fce017
reviewers:
- a: report r1.md, block ok true

## Ledger

| lid | status | blocking | confidence | severity | refs | reviewers |
|---|---|---|---|---|---|---|
| L1 | open | yes | single | CRITICAL | - | a |
| L2 | open | yes | single | CRITICAL | - | a |
| L3 | open | yes | single | CRITICAL | - | a |

## Blocking findings

### L1

#### L1.a (A1)

- claim: claim A1
- anchor: "The worker retries eight times at most"

### L2

#### L2.a (A2)

- claim: claim A2
- anchor: "The service logs the signing secret"

### L3

warning: its quote was not found in the document, so a revision cannot clear it; check the finding and run `ledger defer`

#### L3.a (A3)

- claim: claim A3
- anchor: "this quote is not in the document at all"

## Other findings

none.

## Reviser brief

Blocking finding ids: L1, L2, L3.

Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; prefer deleting or narrowing to adding; report the byte size before and after, with the bytes added and deleted per finding id.

verdict: FAIL
