8214c316596d86c73cf22d971e3263dfb854ae81
family test-name-prefix: a test of this task must start with test_state_, test_merge_, test_tag_ or test_before_
command: grep -nE "^def test_(open|harness|release)_" tests/skills/test_release_protocol.py | grep -n "window"
before:
(the --limit 20 test)  def test_open_the_open_list_is_read_through_a_window_of_twenty
coupled sites: the other new tests of Task 6 (all four prefixes already)
after:
3180:def test_state_the_open_list_of_open_is_read_through_a_window_of_twenty(
