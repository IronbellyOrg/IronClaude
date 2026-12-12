14a149d351809595080ea197e6d5f809d777c66a
## review r1-1 (A1): blocking family driver-promise-without-code-path (F1.1, F1.2)
defect form: a duty the task text gives the driver (backups on --rebuild, a receipt per verb call) is stated in a comment or docstring but has no code path that does it
command: grep -n -E 'check_overwrite|backup_before|readonly|exit_code in \(0, 1\)' src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
before-output:
   66:    readonly: bool = False       # no receipt and no record line (ruling list, quiet)
   76:    VERBS[name] = Verb(name, run, wave, add_args, needs_run, readonly)
  163:    if run is None or verb.readonly or not run.p("state.json").exists():
  202:        state.write_receipt(...) only when exit_code in (0, 1)
coupled sites: Verb and register() signature, main(), _finish(), build_parser(), test_driver.py receipt tests, module docstring
after:
167:def _finish(run: state.Run | None, verb: Verb, result: Result, held: bool) -> None:
177:    wave = verb.wave if result.exit_code in (0, 1) else None
242:                state.check_overwrite(run, name, rel, args.rebuild)
253:        _finish(run, verb, result, held)
