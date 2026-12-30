review: 2 of 4
# Merged review 2 (coordinator script; panel of 1 reviewers)
candidate: doc2.md sha256 304d9493b7f1af6dbdd5996e4b911ece538cf4fce3178321fa28db19b4055752
reviewers:
- a: report r2.md, block ok true

## Ledger

| lid | status | blocking | confidence | severity | refs | reviewers |
|---|---|---|---|---|---|---|
| L1 | resolved | yes | single | CRITICAL | - | a |
| L2 | open | yes | single | CRITICAL | - | a |
| L3 | open | yes | single | CRITICAL | - | a |
| L4 | open | yes | single | CRITICAL | - | a |

## Blocking findings

### L2

#### L2.a (B1)

- claim: claim B1
- anchor: "The service logs the signing secret"

### L3

warning: its quote was not found in the document, so a revision cannot clear it; check the finding and run `ledger defer`

#### L3 (open from an earlier review, not reported again in this one)

- claim: claim A3
- anchor: "this quote is not in the document at all"

### L4

warning: its quote was not found in the document, so a revision cannot clear it; check the finding and run `ledger defer`

#### L4.a (B2)

- claim: claim B2
- anchor: "another quote that is not in the document"

## Other findings

none.

## Reviser brief

Blocking finding ids: L2, L3, L4.

Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names; add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; prefer deleting or narrowing to adding; report the byte size before and after, with the bytes added and deleted per finding id.

verdict: FAIL
