# Reflect deviation patterns — issue-1273

## pre-issue1273-20261211152509 (UC-1, issue #1273 helper-style plan, 2026-12-11)
- Recurring pattern: a plan that makes a developer target (`make sync-dev`) generate a checked-in file, while CI runs that same target before its drift checks, leaves the checks vacuous; check the CI step order against any "generate, then check" design, and add an acceptance bullet that replays CI's order.
- Recurring pattern: an acceptance check that says a `make` target "exits 1" is unpassable when the recipe's own `exit 1` fails the target (GNU make exits 2); the Makefile's own comment ("exits 1 on drift") invites the slip. Require "nonzero" or 2.
- New pattern: when a plan updates a test guide or doc by path, read the guide's header for `Supersedes`; the newer guide (here D08) is the live one, and a reviewer who guesses "frozen snapshot" without reading line 5 gets it wrong.
- New pattern: a calibrator (blind, card only) caught a fact the Tier 1 author had guessed wrong; the Tier 1 card's UNVERIFIED guesses are worth one direct read before they are graded.
- Process note: the haiku alias served a different vendor (the reviewer's self-report said OpenAI GPT) than its pinned id; `identity_source` stays `requested-pinned`. The clustering tool grouped two different Task 5 findings by overlapping citations and reported 0.99 agreement; do not read that figure as agreement.
