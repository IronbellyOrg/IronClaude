---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part2Source-20261227-131739
version: "1"
priority: High
created_date: "2026-12-27"
---

# Make reviewer findings fail `superclaude reflect run`

Source: ./source.md
Goal: A reviewer's grounded regression or drift finding halts the check, and a review that could not be read or could not see the whole change never passes.

## Constraints

- Change only `src/superclaude/cli/reflect/**`, `tests/cli/reflect/**` and the documents named in Task 4.
- Leave `src/superclaude/cli/swarm/**` (including the `reflect-review` lens) and the scorer (`run_adversarial_scorer`, `build_adversarial_prompt`) unchanged.
- No new contract version: existing contract keys keep their names and types.
- Remove or move no file. File no follow-up issue. No paid or live model run.
- Never print, log or send the content of a file excluded as a secret.

## Phase 1: Give reviewers the change

## Task 1: Build the bounded review input

Add `src/superclaude/cli/reflect/review_input.py` with one function that takes a `ReflectConfig` and returns the text of the change, the list of files in it, the list of files left out with the reason, whether anything was cut, and an `incomplete` flag (true when anything was cut, left out or withheld). All git reads run from the repository root (`git rev-parse --show-toplevel`), never from the task file's folder. File names are listed first, NUL-separated so git never quotes them: `git diff --name-only -z --no-relative --no-renames <base> -- :/` for tracked changes (working tree against `config.base`) and `git ls-files -z --others --exclude-standard -- :/` for new files. The names are filtered, then the diff is read only for the allowed tracked files, named as literal pathspecs, with every left-out file also named as an `:(exclude,literal)` pathspec (a left-out path may sit under an allowed name, as when a file `config` became a folder `config/` holding `.env`), and with `--no-renames --no-ext-diff --no-textconv --submodule=short`. A changed submodule is excluded and listed as left out. Output is read as bytes; a file that is not valid UTF-8 is listed as left out, never a crash. Paths are repository-relative. Left out, by file name, matched without regard to case: every name pattern of `SECRET_GLOBS` in `src/superclaude/hooks/scripts/estimate-agent-guard.sh` (`.env*`, `*.pem`, `*.key`, `.npmrc`, `.netrc`, `_netrc`, `.pypirc`, `.git-credentials`, `.htpasswd`, `id_rsa*`, `id_dsa*`, `id_ecdsa*`, `id_ed25519*`, `*.p12`, `*.pfx`, `*.keystore`, `*.jks`, `*.secret`, `*.secrets`, `.dockercfg`, `kubeconfig*`, `*.kdbx`, `*.tfstate`, `*.tfstate.backup`, `*.tfvars`, `*.tfvars.json`, `.vault-token`, `*.env`, `.pgpass`, `.my.cnf`, `.boto`, `.s3cfg`, `*.ovpn`, `*.gpg`, `.bash_history`, `service-account*.json`, `client_secret*.json`, `auth.json`) plus `*secret*`, `*credential*` and `*.tfstate.*`; names ending `.example` are exempt. Every file under a folder named in that script's `SECRET_DIRS`, or under a folder named `secrets` or `private`, is left out too; folder names are matched without regard to case. When a file left out by name or folder that existed at the base, at HEAD, in the index or in any commit between the base and HEAD (`git log -m --no-renames --name-only -z --format= <base>..HEAD`; without `--format=` each commit's first file name is glued to its header) is now gone or changed, no file content is sent at all (tracked or new), and `incomplete` is true. "Changed" compares the base, HEAD, index and working-tree contents. When no tracked file is allowed, no content diff is run, because a diff with no file named returns everything. A symbolic link is never followed: it is listed as left out. A binary file and an unreadable file are listed as left out. The task file is excluded without being listed. Under `<task folder>/reflect/` (earlier and current run output) every file that did not exist at the base is excluded without being listed, whether untracked, staged or committed. Elsewhere under the current output folder, only untracked files are excluded, without listing them; tracked changes there are always sent. An output folder that contains the task file or is the repository root excludes nothing by itself. The text is capped at 200000 characters; a cut is reported.

Acceptance criteria:
- A test with a real temporary git repository shows a committed change, an uncommitted change and a new untracked file in the text, and an ignored file absent.
- A test shows each secret name pattern left out of the text for both tracked and untracked files, with its name in the left-out list and none of its content anywhere in the result.
- A test with the task file in a subfolder shows a new file outside that folder in the text.
- A test reads `SECRET_GLOBS` from the guard script and shows one name per pattern is left out; a change whose only tracked edit is to `.env` sends no content; no file content at all is sent after `git mv .env config.txt`, after a plain `mv .env config.txt`, after a plain `mv .env` over an existing tracked file, after `mv .env old.txt` then `cp .env.example .env`, after `git mv .kube/config cluster.yaml`, after renaming without a commit a secret file that was committed after the base, and after committing that rename (`git mv .env config.txt` then commit), each with `incomplete` true and a degraded verdict; a file `config` replaced by a folder `config/` holding `.env` sends no `.env` content; a submodule holding a changed `.env` sends none of it even with `diff.submodule=diff` set, and is listed; files under `Secrets/`, `private/` and `.AWS/` are left out; a new link to a secret sends none of the target, and `Credentials.json` is left out.
- A test shows `clé.pem`, `prod.env`, `id_ecdsa` and `x.pfx` are left out, a file that is not valid UTF-8 is listed, and a tracked change under `--output src` is still sent.
- A test shows an earlier run's folder under `<task folder>/reflect/` is absent when untracked, staged and committed after the base, and an output folder equal to the task folder removes no code.
- A test where `.env` sorts first among the files of its commit, added after the base and then renamed and committed, shows the history read finds `.env` and no file content is sent.
- A test shows input over the cap is reported as cut.
- A git failure raises a named error and never returns an empty change.
- `tree_unchanged_since_head` and `_audit_tree_dirty` in `config.py` behave as before (`uv run pytest tests/cli/reflect -q`).

## Phase 2: Ask for and read a structured answer

## Task 2: Extend the reviewer brief and parse the answer

Depends on: Task 1

In `src/superclaude/cli/reflect/ensemble.py`, `build_worker_prompt` and `_load_review_target` add the change from Task 1 to the target (passed through `neutralize_target_markers`, inside the existing markers) and append, outside the markers, the request to end with one fenced block labelled `reflect-findings` in YAML: `verdict` (pass or fail), `needs_human_decision` (true or false), `findings` (list of `class`, `file`, `line`, `summary`; class one of regression, drift, necessary, authorized). The request tells reviewers to put each summary in double quotes. The example shown in the request uses placeholders that do not parse as a valid answer. Add `src/superclaude/cli/reflect/findings.py` with a parser that returns either the typed result or "unreadable" with a reason. The block must be the last non-blank content of the answer and closed: an earlier block is never used in its place, and more than one `reflect-findings` block is unreadable. It is read with `yaml.safe_load`. `class` and `verdict` ignore case; `line` may be any value or missing and never makes an answer unreadable. Callers of `build_worker_prompt` that must keep working: `run_tier2_ensemble` and `_preview_text` in `runner.py` (the preview must still create no directory and launch nothing; git reads are allowed).

Acceptance criteria:
- Tests: a valid block parses, also with `line: "40-52"`, `line: null` and `class: Regression`; text after the block, an unclosed block, two blocks, the request's own example, no block, two verdict words, a class outside the four, a non-boolean flag, a non-list `findings`, invalid YAML are all unreadable; a `fail` verdict with no finding and no human flag is readable and keeps its verdict.
- A test shows the brief holds the change between the data markers and that marker text inside a changed file cannot close them.
- The preview tests in `tests/cli/reflect/test_preview_matches_process.py` and `test_cli_smoke.py` pass, and a preview still writes nothing.
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/ensemble.py:340

## Phase 3: Let findings decide

## Task 3: Compute the contract from the reviewers' answers

Depends on: Task 2

In `run_tier2_ensemble`: after `normalize_wave2` and before `run_fallback_ladder`, a successful worker whose answer is unreadable gets status `parse_error` and so does not count. In `fallback.py` apply the same rule to every fallback answer where it is normalised (`run_fallback_ladder` counts any arrived answer as success today), so an unreadable backup neither meets the minimum nor certifies the review, and the next backup is tried. A backup starts only when the readable reviewers miss the existing minimum; one unreadable reviewer out of three with two readable is not replaced. From the readable answers compute in Python: `deviation_count_by_class` (findings that cite a file in the change or the task file, counted once per class, file and line), `regression_present` and `needs_human_decision`. A readable answer whose verdict is `fail` and from which no halt follows (no counted regression or drift finding of its own, and its human flag false) sets `needs_human_decision`. A flag is true when the answers or the scorer's result say so; counts take the larger of the two. Before matching, a cited path is normalised: first strip a trailing `:<line>` or `:<line>-<line>` suffix, then a leading `./`, `a/` or `b/` when the stripped form names a changed file, and accept the absolute or repository-relative form of any changed file and of the task file. Findings citing other files are kept but not counted. Write all findings, counted or not, with the reviewer's model, each unreadable answer with its reason, and the left-out files to `<output>/t2-findings.yaml`, and add the contract key `findings_path`. When the change is empty or the input is `incomplete`, add `review-input-incomplete` to `degraded_components` and to `_DEGRADED_COMPONENTS_HALT_SET` in `contract.py`. A failure to build the input launches no reviewer and leaves no contract (existing `contract-missing` block). The stub transport used by `resolve_t2_transport_factory` and `resolve_t1_fallback_factory` for `--transport stub` must answer with a valid pass block (use `StubTransport(fixtures=...)`; do not edit swarm).

Acceptance criteria:
- A test through `run_tier2_ensemble` and `derive_verdict`: one reviewer of three reports a regression in a changed file, and the verdict is halted with reason `regression`.
- The same for a drift finding (reason `drift`), for a finding that cites the task file, and for `needs_human_decision`.
- A finding citing a file outside the change, in an answer whose verdict is `pass`, does not halt and appears in `t2-findings.yaml`.
- One reviewer of three answering `fail` with no counted finding (none at all, only outside files, or only `necessary`) halts with reason `needs-human-decision`.
- A regression cited as `a/x.py`, `./x.py`, `x.py:12` or the absolute path of a changed `x.py` halts.
- An unreadable first backup leads to the second being tried and is not recorded as certifying.
- An empty change gives a degraded verdict.
- `test_ensemble_stub_integration.py` scorer-reports-regression case still halts.
- Unreadable answers: with fewer than two readable reviewers the verdict is not pass; a readable fallback replaces an unreadable primary.
- Cut or left-out input gives a degraded verdict; a clean change with three pass answers still passes.
- Existing tests in `tests/cli/reflect` pass; a test changed to supply a block, or a fake git setup changed to supply a change, keeps its original assertion.
- With `--fix`, a drift halt ends halted with no apply step (no `remediation_plan_path` exists on this route).

## Phase 4: Say what it now does

## Task 4: Update preview, help and documents

Depends on: Task 3

Update `_preview_text` in `runner.py` (the change is sent to reviewers; files left out), the `--fix` help in `commands.py` (the check now halts on findings; `--fix` still changes nothing), `docs/guides/reflect-cli-tools-guide.md`, `docs/testing/release/guides/D12-reflect.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `src/superclaude/commands/reflect.md` and `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`. State in the guide that the change is sent to the configured external reviewer models, which names are never sent, and that a name filter cannot find a secret written inside an ordinary file, and cannot catch a copied secret or an ignored secret file renamed to an ordinary name.

Acceptance criteria:
- No listed document says the check cannot fail on findings, or that only the task file is sent.
- `make sync-dev && make verify-sync`, `make lint` and `uv run pytest tests/cli/reflect tests/review -q -k reflect` pass.
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/commands.py:442

## After merge

- Task 3: a real run on a change with a planted fault halts; why after merge: needs a paid run with the configured reviewer models; runs: coordinator; check: `superclaude reflect run` on that change; expected: verdict halted and the fault listed in `t2-findings.yaml`
