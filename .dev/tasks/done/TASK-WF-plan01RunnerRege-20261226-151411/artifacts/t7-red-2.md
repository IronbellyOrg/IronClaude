argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=175 of=176 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t7-red-2-20261226T165021Z-c3d5684d.log sha256=c3d5684df3851c26a24c093c602c9768ea2bc151e9c4f5c067bd4abc031b4083 bytes=12257 lines=176 redactions=0
@@ raw 2-176 sha256=1c778bdfcfcd97efa6e902650f9daf8ce3919565dcfd40974b9062eec580676b
=================================== FAILURES ===================================
_ test_a_revised_copy_that_is_the_plan_file_itself_still_gets_its_second_review _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:128: in test_a_revised_copy_that_is_the_plan_file_itself_still_gets_its_second_review
    _, sent, steps = job(tmp_path, "review-fail-once")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:31: in job
    run_dir = run.run_job(
.dev/eval-workspaces/exp-autonomy-suite/run.py:215: in run_job
    steps = run_steps(box, live=live, scenario=scenario)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:186: in run_steps
    shutil.copyfile(revised, plan_file)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:240: in copyfile
    raise SameFileError("{!r} and {!r} are the same file".format(src, dst))
E   shutil.SameFileError: PosixPath('/tmp/pytest-of-coder/pytest-2947/test_a_revised_copy_that_is_th0/base/job-d0b80407/repo/.dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md') and PosixPath('/tmp/pytest-of-coder/pytest-2947/test_a_revised_copy_that_is_th0/base/job-d0b80407/repo/.dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md') are the same file
_____ test_a_hand_over_that_fails_is_recorded_on_the_step_and_ends_the_job _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:136: in test_a_hand_over_that_fails_is_recorded_on_the_step_and_ends_the_job
    _, sent, steps = job(tmp_path, "review-fail-once")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:31: in job
    run_dir = run.run_job(
.dev/eval-workspaces/exp-autonomy-suite/run.py:215: in run_job
    steps = run_steps(box, live=live, scenario=scenario)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:186: in run_steps
    shutil.copyfile(revised, plan_file)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:262: in copyfile
    with open(dst, 'wb') as fdst:
         ^^^^^^^^^^^^^^^
E   IsADirectoryError: [Errno 21] Is a directory: '/tmp/pytest-of-coder/pytest-2947/test_a_hand_over_that_fails_is0/base/job-aee4965a/repo/.dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md'
_____ test_an_error_nobody_listed_is_recorded_on_the_step_and_ends_the_job _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:151: in test_an_error_nobody_listed_is_recorded_on_the_step_and_ends_the_job
    _, sent, steps = job(tmp_path, "clean")
                     ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:31: in job
    run_dir = run.run_job(
.dev/eval-workspaces/exp-autonomy-suite/run.py:215: in run_job
    steps = run_steps(box, live=live, scenario=scenario)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:172: in run_steps
    review = step("2-review-1", "review", f"{review_command} --report-dir .dev/job/2-review-1")
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:151: in step
    record, fields = run_step(box, name, command, LIMITS[kind], live=live, scenario=scenario)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:132: in run_step
    fields, failed = read_contract(box, f".dev/job/{name}", command, started)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:147: in read_contract
    raise RuntimeError("an error no check foresaw")
E   RuntimeError: an error no check foresaw
____ test_a_failed_collection_still_leaves_the_run_record_and_no_job_folder ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:165: in test_a_failed_collection_still_leaves_the_run_record_and_no_job_folder
    (record,) = (tmp_path / "runs").glob("*/run.json")
    ^^^^^^^^^
E   ValueError: not enough values to unpack (expected 1, got 0)
__ test_a_report_path_that_names_no_usable_file_fails_the_check[bad\udc80.md] __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:186: in test_a_report_path_that_names_no_usable_file_fails_the_check
    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
E   AssertionError: assert ({'command': ...80.md'}, None) == (None, 'repor...to a command')
E     
E     At index 0 diff: {'command': '/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan', 'worker_status': 'succeeded', 'report_path': 'bad\udc80.md'} != None
E     Use -v to get more diff
_____ test_a_contract_that_cannot_be_read_fails_the_check[a: !!bool maybe] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:193: in test_a_contract_that_cannot_be_read_fails_the_check
    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:105: in read_contract
    fields = _mapping(path)
             ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:91: in _mapping
    fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/__init__.py:81: in load
    return loader.get_single_data()
           ^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:51: in get_single_data
    return self.construct_document(node)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:60: in construct_document
    for dummy in generator:
                 ^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:436: in construct_yaml_map
    value = self.construct_mapping(node)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:71: in construct_mapping
    return super().construct_mapping(node, deep=deep)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:236: in construct_mapping
    return super().construct_mapping(node, deep=deep)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:143: in construct_mapping
    value = self.construct_object(value_node, deep=deep)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:100: in construct_object
    data = constructor(self, node)
           ^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:253: in construct_yaml_bool
    return self.bool_values[value.lower()]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'maybe'
____ test_a_contract_that_cannot_be_read_fails_the_check[a: !!timestamp x] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:193: in test_a_contract_that_cannot_be_read_fails_the_check
    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:105: in read_contract
    fields = _mapping(path)
             ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:91: in _mapping
    fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/__init__.py:81: in load
    return loader.get_single_data()
           ^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:51: in get_single_data
    return self.construct_document(node)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:60: in construct_document
    for dummy in generator:
                 ^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:436: in construct_yaml_map
    value = self.construct_mapping(node)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:71: in construct_mapping
    return super().construct_mapping(node, deep=deep)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:236: in construct_mapping
    return super().construct_mapping(node, deep=deep)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:143: in construct_mapping
    value = self.construct_object(value_node, deep=deep)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:100: in construct_object
    data = constructor(self, node)
           ^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:348: in construct_yaml_timestamp
    values = match.groupdict()
             ^^^^^^^^^^^^^^^
E   AttributeError: 'NoneType' object has no attribute 'groupdict'
________ test_a_contract_that_cannot_be_read_fails_the_check[!!map [a]] ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:193: in test_a_contract_that_cannot_be_read_fails_the_check
    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:105: in read_contract
    fields = _mapping(path)
             ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:91: in _mapping
    fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/__init__.py:81: in load
    return loader.get_single_data()
           ^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:51: in get_single_data
    return self.construct_document(node)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:60: in construct_document
    for dummy in generator:
                 ^^^^^^^^^
.venv/lib/python3.12/site-packages/yaml/constructor.py:436: in construct_yaml_map
    value = self.construct_mapping(node)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:68: in construct_mapping
    keys = [self.construct_object(key, deep=True) for key, _ in node.value]
                                                      ^^^^^^
E   TypeError: cannot unpack non-iterable ScalarNode object
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_revised_copy_that_is_the_plan_file_itself_still_gets_its_second_review
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_hand_over_that_fails_is_recorded_on_the_step_and_ends_the_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_an_error_nobody_listed_is_recorded_on_the_step_and_ends_the_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_failed_collection_still_leaves_the_run_record_and_no_job_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_report_path_that_names_no_usable_file_fails_the_check[bad\udc80.md]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_that_cannot_be_read_fails_the_check[a: !!bool maybe]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_that_cannot_be_read_fails_the_check[a: !!timestamp x]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_that_cannot_be_read_fails_the_check[!!map [a]]
8 failed, 19 passed in 144.11s (0:02:24)
