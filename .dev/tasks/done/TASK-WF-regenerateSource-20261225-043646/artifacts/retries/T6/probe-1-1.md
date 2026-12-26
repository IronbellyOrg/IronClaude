dea62615132e2f7a77a843dbd9394693c6076609
family: start-check-wording
defect form: a sentence of the user guide page that says what `--engine-root`, the start check or exit code 6 does in words the code does not support
command: grep -n -o -e 'engine-root[^.|]*' -e '[^.|]*start check[^.|]*' -e '[^.|]*still \(starts\|loads\)[^.|]*' docs/user-guide/cli-groups.md
coupled sites: the `branch-status` and `branch-update` rows (lines 128 and 129) and the exit-code list (line 131) of docs/user-guide/cli-groups.md; the interface page docs/developer-guide/coordinator-standing-interface.md:230 states the same facts and was not changed
before:
129: After a move it checks that the engine still starts from `--engine-root`
129:engine-root` (all three required), `--no-fetch`, `--python`, `--state-home`, `--ledger`
131: `6` `branch-update` moved the branch but the engine start check failed, or the update was interrupted
note: the before lines were written down from the reviewed text, not from a run of the command; the after lines are the command's output, with line 131 cut to its last clause
after:
129:engine-root` folder and the run-ledger lock
129: After a move it checks in a new process, with the `--python` interpreter, that superclaude still loads (`starts`)
129: Exit `6` means the branch was moved but that start check failed, or the update was interrupted; both need a person
129:engine-root` (all three required), `--no-fetch`, `--python`, `--state-home`, `--ledger`
131: `6` `branch-update` moved the branch but the engine start check failed, or the update was interrupted
