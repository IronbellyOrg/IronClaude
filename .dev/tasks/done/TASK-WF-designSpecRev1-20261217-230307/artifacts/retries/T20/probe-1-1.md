9347f4ccdb5fe25fb092f423fd9ee5449e8431f4
family: docs-flag-claim
defect form: a document sentence lists which refusals of `asks answer` also leave a `flagged` line, and omits `event_conflict`, which the ledger writer also records as a `flagged` line
command: grep -n -o -E "hash_mismatch.{0,80}context_request|context_request.{0,80}hash_mismatch|refusals? also" docs src tests (md and py files)
before-output (reviewed tree c2b174cc1209cf5ca9b08be139b47f6434af4520):
docs/reference/decision-ledger.md:95: Two refusals also write one `flagged` line holding the owner's words: `hash_mismatch` and `context_request`.
docs/user-guide/cli-groups.md:143: (or only a `flagged` line for `hash_mismatch` and `context_request`)
src/superclaude/cli/asks/decision_commands.py:754: help text lists the exit-2 reasons only and makes no claim about flagged lines
(the other `refusal also` hits are in unrelated files)
coupled sites: docs/reference/decision-ledger.md:95, docs/user-guide/cli-groups.md:143, src/superclaude/cli/asks/decision_store.py:302-305 (the live writer)
