697366af2603a49bf4506258eb75c9ac5d6456e9
family: test-lock-locations
defect form: a test run of the branch-update command that does not pass --state-home and --ledger under tmp_path
command: grep -n -e 'run_command(' -e '"--state-home"' -e '^    base ' tests/cli/test_coordinator_standing_branch.py
coupled sites: the update_command helper (line 677, passes both options at line 685 on) and the usage-error test's `base` list; the run_command calls at 242 to 287 are branch-status runs, which take no lock option
before:
235:def run_command(*args: str):
242:    result = run_command(
270:    result = run_command(
278:    result = run_command("branch-status", "--worktree-path", str(repos.clone))
287:    result = run_command(
677:    result = run_command(
685:        "--state-home",
736:    base = ["branch-update", "--worktree-path", str(repos.clone)]
737:    no_target = run_command(*base, "--engine-root", str(setup.engine_root))
739:    no_root = run_command(*base, "--target", "master")
741:    missing_root = run_command(
745:    refused_target = run_command(
after:
235:def run_command(*args: str):
242:    result = run_command(
270:    result = run_command(
278:    result = run_command("branch-status", "--worktree-path", str(repos.clone))
287:    result = run_command(
677:    result = run_command(
685:        "--state-home",
736:    base = ["branch-update", "--worktree-path", str(repos.clone)]
737:    base += ["--state-home", str(setup.state_home), "--ledger", str(setup.ledger)]
738:    no_target = run_command(*base, "--engine-root", str(setup.engine_root))
740:    no_root = run_command(*base, "--target", "master")
742:    missing_root = run_command(
746:    refused_target = run_command(
