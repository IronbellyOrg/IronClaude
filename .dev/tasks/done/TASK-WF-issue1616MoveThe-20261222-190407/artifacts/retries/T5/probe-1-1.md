start=09bc39396f13aefaed1f75c5fdd358af5f2a537c
## family=probe-dry-run
Defect form: probe dispatch drops the dry-run flag and can start a model and write files during a promised preview.
Command: grep -n -E 'dry_run|dry-run|run_probe|cmd_run' src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py tests/skills/test_allowed_files_eval.py
before:
- eval_allowed_files.py:888,905: ordinary runner accepts and implements dry_run.
- eval_allowed_files.py:986,1005: run_probe always calls attributed_call.
- eval_allowed_files.py:1034,1038,1055: cmd_run passes dry_run only to the ordinary runner, not run_probe.
- eval_allowed_files.py:1099: dry-run help promises no writes.
- test_allowed_files_eval.py:913,918: ordinary dry-run test.
- test_allowed_files_eval.py:939: live-probe test uses a fake adapter.
Coupled sites: run_probe signature and return type, its branch before attributed_call, cmd_run's run_probe invocation, and a dispatch regression test that fails if call_model executes or any file changes. Leave ordinary run_eval's preview behavior unchanged.
after:
- eval_allowed_files.py:1038-1044: cmd_run returns the preview before calling run_probe, without changing the helper's signature.
- eval_allowed_files.py:1045,1062: real probe and ordinary run dispatch remain separate.
- test_allowed_files_eval.py:928-977: dispatch test patches call_model to fail, verifies no new files and byte-identical existing files, and checks the displayed log and argv.
- The new regression failed against the previous code at call_model; after repair, 698 targeted tests pass (artifacts/task5-tests.log:44).
