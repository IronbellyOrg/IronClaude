cf252d4eb6512b54254be07c2e3ad5526362de4f
family: paired-equality-coverage
defect form: a paired (full store against compacted store) test that does not compare both rearmed and day_cap_count of the two stores
command: grep -n -E 'rearmed|day_cap_count' tests/issue_watch/test_cycle.py
before (lines after 11150):
11246:    assert after.rearmed == full_state.load().rearmed == {}
11263:    assert a.rearmed == b.rearmed == {9: CYCLE_NOW}
11264:    assert record.day_cap_count(a, CYCLE_NOW) == record.day_cap_count(b, CYCLE_NOW)
coupled sites: the three paired tests, test_a_compacted_tombstone_refuses_like_the_full_one__w13s2, test_a_compacted_claimed_entry_is_not_launched_again__w13s2 and test_the_rearm_after_a_compaction_launches_once_with_the_same_floor__w13s2, all in tests/issue_watch/test_cycle.py
after (lines after 11150):
11220:    assert a.rearmed == b.rearmed == {}
11221:    assert record.day_cap_count(a, CYCLE_NOW) == record.day_cap_count(b, CYCLE_NOW)
11248:    assert after.rearmed == kept.rearmed == {}
11249:    assert record.day_cap_count(after, CYCLE_NOW) == record.day_cap_count(
11268:    assert a.rearmed == b.rearmed == {9: CYCLE_NOW}
11269:    assert record.day_cap_count(a, CYCLE_NOW) == record.day_cap_count(b, CYCLE_NOW)
