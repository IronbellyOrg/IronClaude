e303ac1f48ac2dc09a99b2c080f7d718a111b442
family help-config-list (F3.1)
defect form: user-facing text that names the panel configurations with a pattern that also covers one with no panel
search command: grep -n -F -e "quick-*" src/superclaude/cli/review/decide/pipeline/preflight.py src/superclaude/cli/review/decide/pipeline/resolve.py tests/review/decide/test_preflight.py
before-output: src/superclaude/cli/review/decide/pipeline/preflight.py:44
coupled sites: test_help_documents_both_modes in tests/review/decide/test_preflight.py
family model-version-literal (F3.2)
defect form: a test expects a model-named seat from the real tier file
search command: grep -n -F -e "decide-seat-glm-5-4" tests/review/decide/test_preflight.py
before-output: tests/review/decide/test_preflight.py:406, :424, :441, :465, :540
coupled sites: none; :406 to :465 test direct-t3, whose seat file name the task text fixes (decide-seat-glm-5-4), only :540 depends on the tier file
after: grep -n -F -e "quick-*" (preflight.py, resolve.py, test_preflight.py) -> no hits
after: grep -n -F -e "decide-seat-glm-5-4" test_preflight.py -> only the direct-t3 tests
