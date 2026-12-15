db37337fd9e4356416b1b621c497568300ef9c29
family: closed-requires-reason
defect form: a row whose required action ended skipped-closed takes the detail "the issue is closed" and never "requires <id>".
command: grep -n "skipped-closed" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
before: the closed check at the top of Applier._execute notes the row with detail "the issue is closed" before the requires check runs.
coupled sites: Applier.requires (INHERIT_REQUIRES), and test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call.
after (closed-requires-reason): a later row of a closed story whose required action ended skipped-closed carries 'requires <action id>' (test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call asserts it); the other two review notes (connection errors re-read, SnapshotError caught) are fixed in the same pass.
