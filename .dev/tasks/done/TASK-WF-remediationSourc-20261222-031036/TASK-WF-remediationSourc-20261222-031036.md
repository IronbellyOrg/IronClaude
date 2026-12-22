---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-031036
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Bind the plan gate's publish-ok record to the push destination of origin

Source: ./source.md
Goal: A publish-ok record written for the download repository of origin no longer lifts a failed-plan refusal when a push goes to a different repository, the writer instructions name the same push-side identity, and the plugin copy of the gate stays a byte copy.

## Constraints

- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The git configuration of every new test is isolated: `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are set to `os.devnull`, so a developer's own insteadOf settings cannot change the result.
- The final independent review that `/sc:implement` runs is the off-path review of the pipeline hardening closure: it must consume the whole diff of the branch against origin/integration, including uncommitted work, and check the fail-closed cases (empty output, one unreadable address, addresses naming different repositories). The hardening verdict stays blocked until that review and the red and green logs of Tasks 1 and 2 exist; no step re-greens it.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.

## Phase 1: Prove the defect with a failing test

## Task 1: Add the regression tests and record their failing run against the unmodified gate

Edit these test files and nothing else. In `tests/skills/test_plan_gate.py`, after the last existing test (line 675), add tests built with the existing helpers `make_repo`, `write_pkg`, `write_record`, `with_record` and `git`, each setting `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` to `os.devnull` through `monkeypatch.setenv`. The tests are: a different pushurl (set with `git remote set-url --push origin https://github.com/evil/other.git`) while the record names the fetch repository acme/demo lifts nothing (exit 1, no `approved_by_record`, `record.honoured` false, reason names both repositories); a record for the push repository evil/other is honoured; two pushurls naming different repositories are refused, with "origin cannot be read" in the reason; two pushurls in ssh and https form of acme/demo are honoured; a parametrized test that each push URL form (https with and without `.git`, scp-like `git@github.com:acme/demo.git`, `ssh://git@github.com/acme/demo.git`, `ssh://git@github.com:22/acme/demo`, https with credentials) reduces to acme/demo while the fetch URL names another repository; a parametrized test that an unreadable pushurl (`/srv/demo.git`, `file:///srv/demo.git`, `not-a-github-url`) refuses the record; one unreadable pushurl among several refuses the record; an https fetch address with an ssh push address of the same repository is honoured; a pushInsteadOf rewrite to another owner (`git config url.https://github.com/evil/.pushInsteadOf https://github.com/acme/`) lifts nothing; an insteadOf alias is expanded before the identity is read.

In `tests/skills/test_plan_gate_record_schema.py`, which loads the script as `rm`, add a test that monkeypatches `rm._git` and asserts `_origin_repository` asks for exactly the arguments remote, get-url, --push, --all, origin, and a parametrized test over fake output: empty output and blank lines give None, two forms of one repository give acme/demo, two different repositories give None.

In `tests/skills/test_worker_contract.py`, near the existing pins at lines 7398-7409, add a test that the Publish order bullet of `src/superclaude/core/WORKER-CONTRACT.md` contains `get-url --push --all origin`. In `tests/issue_pipeline/test_publish_ok.py`, add a test that `publish-ok --help` (squash whitespace first) names the push destination; read the current help output first so the assertion fails for the right reason.

Acceptance criteria:
- The new tests exist in the four named test files and each new test that is not a control named in the pass-before bullet below is written to fail for the stated reason before the gate and wording change.
- Running the new tests against the unmodified gate, for example `uv run pytest tests/skills/test_plan_gate.py tests/skills/test_plan_gate_record_schema.py tests/skills/test_worker_contract.py tests/issue_pipeline/test_publish_ok.py -k "pushurl or push_url or push or publish"`, shows the different-pushurl test failing because the gate exits 0 with `approved_by_record` true; the failing output is saved to ./artifacts/t1-red.log and the log names the failing test ids.
- Tests that are expected to pass before and after (for the gate tests, the two pushurls in ssh and https form of acme/demo, an https fetch address with an ssh push address of the same repository, and the insteadOf alias; for the schema tests, empty output, blank lines and two different repositories, which all give None) are marked as such in their docstring.
- No file other than the four test files and ./artifacts/t1-red.log changes.
- Start state: none, launch path unchanged: tests/skills/test_plan_gate.py:604

## Phase 2: Fix the gate

## Task 2: Read every push address in the gate's identity function

Depends on: Task 1

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, change `_origin_repository` (lines 1888-1900) so it runs `_git(root, "remote", "get-url", "--push", "--all", "origin")` instead of `get-url origin`. Split the output into lines, strip each line and skip blank lines. Reduce each line with the four existing patterns (`^ssh://[^/]+/`, `^git@[^:]+:`, `^https?://[^/]+/`, `\.git$`), never the joined text. Return the repository only when there is at least one line, every reduced line matches `_PUBLISH_REPOSITORY`, and all reduced lines are the same string; return None in every other case, including empty output and a `RemediateError`. Update the docstring to say the identity is the push destination. In `_gate_record` (lines 1903-1944) keep the substring "origin cannot be read" in the unreadable reason and extend it to say the push addresses are unreadable or name different repositories; change the mismatch reason to say this checkout pushes to the identity it found; neither reason may contain a raw URL. Update the `_gate_record` docstring where it says "origin" so it says push destination.

Acceptance criteria:
- `_origin_repository` calls `_git` with the arguments remote, get-url, --push, --all, origin and returns None for empty output, for one unreadable line, and for lines that reduce to different repositories.
- With no pushurl configured the gate behaves as before: the existing tests in `tests/skills/test_plan_gate.py` (lines 604-675) and `tests/skills/test_plan_gate_head.py` pass unchanged.
- The new tests of Task 1 for the gate (`tests/skills/test_plan_gate.py` and `tests/skills/test_plan_gate_record_schema.py`) pass; the passing output is saved to ./artifacts/t2-green.log. This is the positive witness that pairs with ./artifacts/t1-red.log.
- The reason strings contain no URL, and "origin cannot be read" is still a substring of the unreadable reason (the assertion at `tests/skills/test_plan_gate.py` line 649 passes).
- The new and changed text in `remediate.py` contains none of the words git push, git add, git commit or gh pr, and `tests/skills/test_worker_contract.py` write-verb classification tests still pass.
- Callers: `_gate_record` is the only caller of `_origin_repository` and `gate` the only caller of `_gate_record`; neither signature changes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54

## Phase 3: Keep the plugin copy identical

## Task 3: Copy the edited gate to the plugin twin

Depends on: Task 2

Make `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` a byte copy of the edited `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (a plain `cp` after the last edit of the source copy, preserving the file mode of the source). Do this after any later change to the source copy.

Acceptance criteria:
- `cmp` of the two files reports no difference and the file mode of the twin equals the source mode.
- `tests/skills/test_workflow_remediation.py::test_remediate_script_plugin_twin_is_byte_equal` (lines 2974-2978) passes.
- No other file under `plugins/` changes.

## Phase 4: Align the writer instructions

## Task 4: Name the push destination in the writer help, docstring and coordinator wording, then run the full gates

Depends on: Task 3

Change three texts, no logic. In `src/superclaude/cli/issue_pipeline/cli.py` change the `--repo` help of `publish-ok` (lines 455-460) so it reads that the value is the owner/repo the checkout pushes to, as `git remote get-url --push --all origin` names it, and that the gate honours the row only there. In `src/superclaude/cli/issue_pipeline/approval_record.py` change the `publish_ok_record` docstring (lines 488-489) the same way; the function body does not change. In `src/superclaude/core/WORKER-CONTRACT.md` change the Publish order bullet (line 491): replace "as that worktree's origin names it" with "as `git -C <that worktree> remote get-url --push --all origin` names it; when those URLs name different repositories, record nothing", and replace "a checkout whose origin is the same repository" with "a checkout whose push destination is the same repository". Keep every phrase pinned at `tests/skills/test_worker_contract.py` lines 7398-7409 intact ("only under that issue's grant row", "records the Ruling line, and never types the run line", "resume at the plan gate step with no new commit", "never lifted by a record"). Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

Acceptance criteria:
- The `--repo` help and the docstring name the push destination; `publish_ok_record` behaves exactly as before (`tests/issue_pipeline/test_publish_ok.py` existing tests pass, including `refused:bad-repo` when `--repo` is missing).
- Line 491 of `src/superclaude/core/WORKER-CONTRACT.md` contains `get-url --push --all origin` and keeps all four pinned phrases; the new pin tests of Task 1 for the wording and the help pass.
- `uv run pytest tests/skills tests/issue_pipeline` passes; its output is saved to ./artifacts/t4-pytest.log.
- `make lint` passes; its output is saved to ./artifacts/t4-lint.log.
- `uv run ruff format --check src/ tests/` passes; its output is saved to ./artifacts/t4-format.log.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` is byte-unchanged and `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is still byte-equal to the source copy.
- Changed files are limited to those named in the Files section of ./source.md.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_pipeline/cli.py:455
