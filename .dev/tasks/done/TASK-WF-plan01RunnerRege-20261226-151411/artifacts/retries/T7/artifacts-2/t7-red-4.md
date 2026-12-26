argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=105 of=106 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t7-red-4-20261226T163600Z-d435c572.log sha256=d435c57274f55f06ac5124ed0afe2b40dbd85fdb422becfa4c625cfbc2e04d7a bytes=7719 lines=106 redactions=0
@@ raw 2-106 sha256=23a0f8597b4ec8654216be9b6b736562ba7ac9a022a375b735c612f54711c3ea
=================================== FAILURES ===================================
_____ test_a_report_path_that_names_no_usable_file_fails_the_check[name0] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:118: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert (None, 'repor...b repository') == (None, 'repor...to a command')
E     
E     At index 1 diff: 'report path is missing or leaves the job repository' != 'report path names no file in the job repository or cannot go into a command'
E     Use -v to get more diff
_____ test_a_report_path_that_names_no_usable_file_fails_the_check[a\x00b] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:118: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert (None, 'repor...b repository') == (None, 'repor...to a command')
E     
E     At index 1 diff: 'report path is missing or leaves the job repository' != 'report path names no file in the job repository or cannot go into a command'
E     Use -v to get more diff
_ test_a_report_path_that_names_no_usable_file_fails_the_check[r.md --waive-plan-review] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:118: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert ({'command': ...eview'}, None) == (None, 'repor...to a command')
E     
E     At index 0 diff: {'command': '/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan', 'worker_status': 'succeeded', 'report_path': 'r.md --waive-plan-review'} != None
E     Use -v to get more diff
_ test_a_report_path_that_names_no_usable_file_fails_the_check[--waive-plan-review] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:118: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert ({'command': ...eview'}, None) == (None, 'repor...to a command')
E     
E     At index 0 diff: {'command': '/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan', 'worker_status': 'succeeded', 'report_path': '--waive-plan-review'} != None
E     Use -v to get more diff
______ test_a_report_path_that_names_no_usable_file_fails_the_check[a\tb] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:118: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert ({'command': ...'a\tb'}, None) == (None, 'repor...to a command')
E     
E     At index 0 diff: {'command': '/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan', 'worker_status': 'succeeded', 'report_path': 'a\tb'} != None
E     Use -v to get more diff
_______________ test_a_contract_too_deep_to_read_fails_the_check _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:126: in test_a_contract_too_deep_to_read_fails_the_check
    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:102: in read_contract
    fields = _mapping(path)
             ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:88: in _mapping
    fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/__init__.py:81: in load
    return loader.get_single_data()
           ^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:49: in get_single_data
    node = self.get_single_node()
           ^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:36: in get_single_node
    document = self.compose_document()
               ^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:55: in compose_document
    node = self.compose_node(None, None)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:82: in compose_node
    node = self.compose_sequence_node(anchor)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:111: in compose_sequence_node
    node.value.append(self.compose_node(node, index))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:82: in compose_node
    node = self.compose_sequence_node(anchor)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/composer.py:110: in compose_sequence_node
    while not self.check_event(SequenceEndEvent):
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/parser.py:98: in check_event
    self.current_event = self.state()
                         ^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/parser.py:474: in parse_flow_sequence_first_entry
    return self.parse_flow_sequence_entry(first=True)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/parser.py:477: in parse_flow_sequence_entry
    if not self.check_token(FlowSequenceEndToken):
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/scanner.py:116: in check_token
    self.fetch_more_tokens()
.venv/lib/python3.12/site-packages/yaml/scanner.py:195: in fetch_more_tokens
    return self.fetch_flow_sequence_start()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/scanner.py:425: in fetch_flow_sequence_start
    self.fetch_flow_collection_start(FlowSequenceStartToken)
.venv/lib/python3.12/site-packages/yaml/scanner.py:433: in fetch_flow_collection_start
    self.save_possible_simple_key()
.venv/lib/python3.12/site-packages/yaml/scanner.py:309: in save_possible_simple_key
    self.index, self.line, self.column, self.get_mark())
                                        ^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/reader.py:116: in get_mark
    return Mark(self.name, self.index, self.line, self.column,
E   RecursionError: maximum recursion depth exceeded
!!! Recursion error detected, but the origin of the recursion could not be located.
  Displaying first and last 10 stack frames out of 970.
  Pass `--full-trace` to see all frames.
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[name0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[a\x00b]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[r.md --waive-plan-review]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[--waive-plan-review]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[a\tb]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_too_deep_to_read_fails_the_check
6 failed, 12 passed in 3.16s
