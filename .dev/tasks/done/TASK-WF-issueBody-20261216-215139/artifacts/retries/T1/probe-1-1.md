b6efa154123b6114412c92eca1e0b762941ae673
family: record-block-assertion
defect form: a build test that checks only that the RECORD header line is printed, where the AC asks for a full RECORD block (fenced block with its key: value lines).
command: grep -n -F -e 'RECORD\n" in res.stdout' tests/skills/test_release_testing_record.py
before:
1183:    assert "\nRECORD\n" in res.stdout, res.stdout
3062:    assert "\nRECORD\n" in res.stdout
coupled sites: line 1183 is inside the shared helper record_of (it is the full-block check this fix should call, not a defect); line 3062 is the one defect. The post test of the same task asserts the POSTED line and the single comment call, which the AC names for post, so it has no header-only check.
after:
after:
1183:    assert "\nRECORD\n" in res.stdout, res.stdout
