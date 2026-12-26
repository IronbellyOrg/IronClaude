argv: uv run pytest tests/review/test_review_handoff_cmd.py tests/review/test_review_handoff_publish.py -k test_safe_cleans_again_after_it_joins_the_lines -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=35 of=42 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/t3-safe-red-20261226T170459Z-03f8d35a.log sha256=03f8d35a3eb34bdf0cf8d0b7924e38bcab7a9eff420c6c4e9947494541c83d48 bytes=3071 lines=42 redactions=0
@@ raw 2-30 sha256=ad9837d3daeaf976ded825462daeea988934847f3c0103548513013ba6f65a1f
=================================== FAILURES ===================================
________ test_safe_cleans_again_after_it_joins_the_lines[secret=\n{v}] _________
tests/review/test_review_handoff_cmd.py:371: in test_safe_cleans_again_after_it_joins_the_lines
    assert value not in handoff_cmd._safe(template.format(v=value), 400)
E   AssertionError: assert 'MsYiWkrqAmS...bAOhfLnFXjHD' not in 'secret= MsY...bAOhfLnFXjHD'
E     
E     'MsYiWkrqAmSvcHwNpNbAOhfLnFXjHD' is contained here:
E       secret= MsYiWkrqAmSvcHwNpNbAOhfLnFXjHD
______ test_safe_cleans_again_after_it_joins_the_lines[passphrase: \n{v}] ______
tests/review/test_review_handoff_cmd.py:371: in test_safe_cleans_again_after_it_joins_the_lines
    assert value not in handoff_cmd._safe(template.format(v=value), 400)
E   AssertionError: assert 'mLHtrvzmsWn...aJuGdbbPFjYJ' not in 'passphrase:...aJuGdbbPFjYJ'
E     
E     'mLHtrvzmsWnxOizTdiaJuGdbbPFjYJ' is contained here:
E       passphrase: mLHtrvzmsWnxOizTdiaJuGdbbPFjYJ
________ test_safe_cleans_again_after_it_joins_the_lines[secret=\n{v}] _________
tests/review/test_review_handoff_publish.py:302: in test_safe_cleans_again_after_it_joins_the_lines
    assert value not in safe
E   AssertionError: assert 'hiopMMmCKid...lVpaJnAjXXqh' not in 'secret= hio...lVpaJnAjXXqh'
E     
E     'hiopMMmCKidqhkDUMNlVpaJnAjXXqh' is contained here:
E       secret= hiopMMmCKidqhkDUMNlVpaJnAjXXqh
______ test_safe_cleans_again_after_it_joins_the_lines[passphrase: \n{v}] ______
tests/review/test_review_handoff_publish.py:302: in test_safe_cleans_again_after_it_joins_the_lines
    assert value not in safe
E   AssertionError: assert 'qNIauoHGRtq...GcNySbbesNiX' not in 'passphrase:...GcNySbbesNiX'
E     
E     'qNIauoHGRtqEEuZxwZGcNySbbesNiX' is contained here:
E       passphrase: qNIauoHGRtqEEuZxwZGcNySbbesNiX
@@ raw 37-42 sha256=70337b61a95a0f3af1d102f732902bd3bfc2f7984fb48039a97b2869b26581de
=========================== short test summary info ============================
FAILED tests/review/test_review_handoff_cmd.py::test_safe_cleans_again_after_it_joins_the_lines[secret=\n{v}]
FAILED tests/review/test_review_handoff_cmd.py::test_safe_cleans_again_after_it_joins_the_lines[passphrase: \n{v}]
FAILED tests/review/test_review_handoff_publish.py::test_safe_cleans_again_after_it_joins_the_lines[secret=\n{v}]
FAILED tests/review/test_review_handoff_publish.py::test_safe_cleans_again_after_it_joins_the_lines[passphrase: \n{v}]
4 failed, 60 deselected, 1 warning in 31.48s
