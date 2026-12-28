review: coordinator changes (message msg_d59734dc03dd), recorded by the worker

The coordinator read the plan and did not approve it. F is `.dev/eval-workspaces/exp-find-then-disprove/`. The required changes, each with the fix to apply to the plan:

1. Blocking (Decision): the final checks cannot fail. Task 4 says "A failure is recorded and reported". `F/SPEC.md:220` asks for passing runs. Fix: `uv run pytest F -q` (named because the default test run skips this folder), `make lint`, `make verify-sync` and `uv run ruff check F` must each exit 0, or Task 4 is not complete. When `make verify-sync` fails only because the local installed copies are stale, run `make sync-dev` (it writes ignored local copies only) and run it again; if it still fails or the command is refused, stop and tell the coordinator. `make test` is run by the hosted checks of the pull request, which must pass (coordinator message msg_ecaebc9d578e).

2. Blocking (Decision): a pilot over the token limit or with too few readable replies relies on a person. `F/SPEC.md:92` and `:421`. Fix: the scored run refuses, with nothing written and nothing launched, a pilot report whose token ratio is over 1.5 or missing, or whose share of replies read at the first ask is under 90 percent. The pilot still writes such a report and says which limit is missed.

3. Blocking (Missing): the prompt-size report before paid calls (`F/SPEC.md:200`). Fix: before its first call the pilot writes `results/<study>/sizes.json` with the size in bytes of every filled arm A prompt and every filled find prompt of the 30 scored cases, without a model call, and refuses to start, with nothing written, unless exactly 30 scored cases load. A new task or a clear part of Task 1 delivers it with a test. The size report therefore leaves change 4.

4. Blocking (Safety): GLM 5.4 is not refused (`F/SPEC.md:96`). Fix: the pilot and the scored run refuse, before anything is written, a `--model` whose letters and digits, lower-cased, contain `glm54`, with exit code 1. This is the one model name the code and its tests may hold, and the model-name rule in Constraints says so.

5. Blocking (Decision): the input hash leaves out the case list's start snapshot and the imported `src/` code. Fix: the hash of P3 also covers the case-list records of the pilot cases (they hold the start snapshot) and the files of `src/` the experiment uses, found the way the freeze finds them (`freeze.FIXED` and `freeze._imported` in `F/ftd/freeze.py`).

Also take in the three notes of the last review: the scored run checks the pilot report after the freeze start check; the hash function accepts missing pilot files, so the made-up study of `F/tests/test_run.py` can compute it; a test covers a pilot with no disprove call (report not usable, exit 1).
