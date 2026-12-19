start=9347f4ccdb5fe25fb092f423fd9ee5449e8431f4 tree=c2b174cc1209cf5ca9b08be139b47f6434af4520
T20.AC1 met tests/asks/test_decision_authority.py:1265 [none]
T20.AC2 met src/superclaude/cli/asks/decision_commands.py:584 [none]
T20.AC3 met tests/asks/test_decision_authority.py:1562 [none]
T20.AC4 met tests/asks/test_decision_authority.py:1386 [none]
T20.AC5 met tests/asks/test_decision_authority.py:1618 [none]
F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/decision-ledger.md:95 anchor=src/superclaude/cli/asks/decision_store.py:302-305 chk=n,y,n,n family=docs-flag-claim fix=Say that `event_conflict` also writes one `flagged event_conflict` line (written by `append`, not by the command's own words) in `docs/reference/decision-ledger.md:95` and in the `docs/user-guide/cli-groups.md:143` sentence first=start origin=new: the document says only `hash_mismatch` and `context_request` leave a `flagged` line; the live `append` writes a conflict flag when the same `event_id` has a different body (parent Read-back: the anchor lines hold that write, so the answer stands).
(non-blocking notes of the reviewer: _owner_record opens the transcript with O_NOFOLLOW but not O_NONBLOCK, so a named pipe given as the path would block before the regular-file check; the ledger read and the append are not under one lock, retries stay safe through the event_id check)
