bf4546c1d5e48ff2226991f32bb3c41b45f9f078

## refused-start-takes-lock

defect: a refused start takes the study lock before knowing that a frozen file differs, with the marker's root hash.
search: grep -n -E 'Supervisor\(|freeze\.verify|_marker_root_hash|read_run_state' .dev/eval-workspaces/exp-find-then-disprove/ftd/run.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py
coupled: tests/test_run.py, the two refused-start tests (another reason; changed frozen file)
before:
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:98:        result = freeze.verify(self.repo, self.experiment, self.study, self.root_hash)
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:152:            root_hash = freeze._marker_root_hash(repo, experiment, study)
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:153:            with Supervisor(private, study_id=study, freeze_root=root_hash, deps=deps, upstream=upstream):
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:154:                if not freeze.verify(repo, experiment, study, root_hash)["passed"]:
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:172:    with Supervisor(
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:98:    with Supervisor(
after:
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:99:        result = freeze.verify(self.repo, self.experiment, self.study, self.root_hash)
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:153:            root_hash = freeze._marker_root_hash(repo, experiment, study)
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:155:            if not freeze.verify(repo, experiment, study, root_hash)["passed"]:
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:158:                ran = eval_calls.read_run_state(state)["freeze_root"] if state.is_file() else root_hash
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:159:                with Supervisor(private, study_id=study, freeze_root=ran, deps=deps, upstream=upstream):
.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:177:    with Supervisor(
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:98:    with Supervisor(
