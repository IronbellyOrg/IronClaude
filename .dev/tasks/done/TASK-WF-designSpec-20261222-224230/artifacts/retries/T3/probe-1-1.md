df244170d294adfdcfacfa687c1424bb694451f3
family ac3-isolation-lines
defect form: a failure test of the precedent step that does not compare the ISSUE, TASK and TERMINAL lines with a control run
command: grep -n -E 'TERMINAL|term_run|_flow_lines' tests/skills/test_closeout_protocol.py
before-output (reviewed tree 5b8d8c0f8063b68636bfc0fa0e6027e3ff569eb4, new tests only):
coupled sites: test_precedent_failed_post_is_failed_and_posts_nothing_more, test_precedent_unknown_post_result_that_landed_is_read_not_retried, test_precedent_failed_comment_read_is_failed, test_precedent_failure_leaves_the_issue_and_task_lines_to_the_check
after:
185:def _flow_lines(s: Scratch, inject: str | None) -> tuple[list[str], str | None]:
186:    """The ISSUE, TASK and TERMINAL lines of one closeout run, and the PRECEDENT line.
220:    terminal = term_run(s, receipts=[issue.line, task.line, audit.line])
233:    control, none = _flow_lines(Scratch(tmp_path / "control"), None)
236:    assert control[3].startswith("TERMINAL released")
237:    lines, precedent = _flow_lines(scratch, inject)
